"""TEST Q — Drive paradigm comparison (Patent 6 salvage claim backing).

Test M established that the d=0.5 spectral dip is a property of the
duty-cycled square-modulated source waveform, not the cavity. So the
original Patent 6 claim ("discrete two-regime selector") cannot be
claimed as a cavity invention. Salvage angle from Test M data:

  cavity at d=0.10 → 76 peaks; source at d=0.10 → 8 peaks  → 9.5× amp
  cavity at d=0.30 → 79 peaks; source at d=0.30 → 10 peaks → 7.9× amp
  cavity at d=0.50 → 44 peaks; source at d=0.50 → 4 peaks  → 11.0× amp

Cavity provides ~8-11× modal amplification regardless of duty. Salvage
claim: "polyhedral cavity provides ~10× modal-density amplification of
structured drive sources."

Test Q stresses that claim with three drive paradigms (orthogonal in
spectral structure) — same bicone, same readout protocol:

  (1) Duty-cycled square-modulated sine (decoh=0.10) — F-2 baseline
  (2) Wideband Gaussian noise — white-noise input with energy across
      all frequencies; output should reveal ALL cavity modes (upper bound)
  (3) Sinusoidal CW at fundamental — single-frequency input; cavity
      should ring at f_drive plus (weak) higher harmonics
  (4) Broadband Gaussian pulse — short impulse + ring-down, like Test J

Pass criteria for amplification claim:
  - All four drive paradigms produce ≥ 50 unique peaks at 100MHz binning
  - The cavity's intrinsic mode count (from white noise) is the upper
    bound; structured drives should be at or below that
  - "Amplification" measured as cavity_peaks / source_peaks is ≥ 5× for
    every structured drive paradigm

If white-noise drive produces FEWER peaks than duty-cycled drive, the
amplification framing is wrong (something nonlinear happening). If all
four produce nearly identical peak counts, the cavity dominates and the
claim is "cavity has N intrinsic modes, drive subset"-style rather than
amplification.

4 drives × ~83s solo at 128³ → ~15 min wall under 4-way contention.
"""

import json
import math
import os
import sys
import time
import numpy as np
from scipy.spatial import ConvexHull

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tpu_resim_engine import (
    EMFDTD3D, C_LIGHT,
    build_polyhedral_cavity, get_vertex_positions,
    injection_pulsed_ft,
)


SHAPE_VERTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "cipher_candidate_verts.json")
SHAPE = "bicone"

NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2

DRIVE_FREQ = 0.75 * F_FUNDAMENTAL
DUTY_CYCLE = 0.90  # decoh = 0.10 → duty = 0.90 (F-2's default config)

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_q")
os.makedirs(OUT_DIR, exist_ok=True)


def load_shape(shape_name):
    with open(SHAPE_VERTS_PATH) as f:
        sv = json.load(f)
    verts = np.array(sv[shape_name], dtype=float)
    max_norm = max(np.linalg.norm(v) for v in verts)
    if max_norm > 0:
        verts = verts / max_norm
    try:
        hull = ConvexHull(verts)
        faces = [tuple(s) for s in hull.simplices]
    except Exception:
        verts_p = verts + np.random.normal(0, 1e-6, verts.shape)
        hull = ConvexHull(verts_p)
        faces = [tuple(s) for s in hull.simplices]
    return verts, faces


def find_top_peaks(spec, freqs, top_n=10, noise_floor_db=-30, min_sep_hz=5e7):
    spec = np.asarray(spec)
    if spec.max() <= 0:
        return []
    db = 10 * np.log10(spec / spec.max() + 1e-30)
    is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > noise_floor_db)
    cand = np.where(is_peak)[0] + 1
    cand = sorted(cand, key=lambda i: -spec[i])
    accepted = []
    for c in cand:
        if all(abs(freqs[c] - freqs[a]) > min_sep_hz for a in accepted):
            accepted.append(c)
        if len(accepted) >= top_n:
            break
    return [{"freq_hz": float(freqs[i]), "amp": float(np.sqrt(spec[i]))} for i in accepted]


def run_with_drive(drive_fn, label, drive_kwargs=None):
    """drive_fn(t, step, rng) -> drive amplitude (scalar)."""
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape(SHAPE)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    vtx_pos = get_vertex_positions(verts, center, R_CELLS)
    rng = np.random.default_rng(42)

    series = {n: [] for n in vtx_pos}
    drive_log = []  # log the source waveform for analysis
    src_pts = []
    for k in range(3):
        ang = 2 * math.pi * k / 3
        sx = int(center[0] + R_CELLS * 0.5 * math.cos(ang))
        sy = int(center[1] + R_CELLS * 0.5 * math.sin(ang))
        sz = center[2]
        sx = max(1, min(NX - 2, sx)); sy = max(1, min(NY - 2, sy))
        src_pts.append((sx, sy, sz))

    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = drive_fn(t, step, rng)
        drive_log.append(sa)
        for sx, sy, sz in src_pts:
            sim.Ez[sx, sy, sz] += sa
        sim.step()
        if step % SAMPLE_EVERY == 0:
            for name, (vx, vy, vz) in vtx_pos.items():
                vx = max(0, min(NX - 1, vx)); vy = max(0, min(NY - 1, vy)); vz = max(0, min(NZ - 1, vz))
                series[name].append(sim.field_magnitude_at(vx, vy, vz))
    elapsed = time.monotonic() - t0

    sample_dt = sim.dt * SAMPLE_EVERY

    # Cavity output spectrum (aggregate unique peaks across vertices, F-2 metric)
    all_peak_freqs = []
    for name, ts in series.items():
        sig = np.array(ts, dtype=np.float64)
        skip = len(sig) // 2
        sig = sig[skip:]
        if len(sig) < 4:
            continue
        sig = (sig - np.mean(sig)) * np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig)) ** 2
        freqs = np.fft.rfftfreq(len(sig), d=sample_dt)
        peaks = find_top_peaks(spec, freqs, top_n=10)
        all_peak_freqs.extend(p["freq_hz"] for p in peaks)
    cavity_unique = len(set(round(f / 1e8) for f in all_peak_freqs))

    # Source spectrum: FFT of drive_log directly (full duration, post-transient half)
    src_arr = np.array(drive_log, dtype=np.float64)
    skip = len(src_arr) // 2
    src_post = src_arr[skip:]
    src_post = (src_post - np.mean(src_post)) * np.hanning(len(src_post))
    src_spec = np.abs(np.fft.rfft(src_post)) ** 2
    src_freqs = np.fft.rfftfreq(len(src_post), d=sim.dt)  # full sample rate, not sub-sampled
    src_peaks = find_top_peaks(src_spec, src_freqs, top_n=20)
    source_unique = len(set(round(p["freq_hz"] / 1e8) for p in src_peaks))

    amplification = cavity_unique / max(source_unique, 1)

    return {
        "label": label,
        "wall_time_s": elapsed,
        "cavity_unique_peaks": cavity_unique,
        "source_unique_peaks": source_unique,
        "amplification_ratio": amplification,
        "source_top_peaks": src_peaks[:10],
        "drive_kwargs": drive_kwargs,
    }


def drive_duty_cycled(t, step, rng):
    return injection_pulsed_ft(t, DRIVE_FREQ, duty=DUTY_CYCLE)


def drive_white_noise(t, step, rng):
    return float(rng.normal(0, 1.0))


def drive_sine_cw(t, step, rng):
    return math.sin(2 * math.pi * DRIVE_FREQ * t)


def drive_gaussian_pulse(t, step, rng):
    """Single broadband Gaussian pulse at start, then quiet ring-down."""
    t_width = 5.0 / DRIVE_FREQ
    t_peak = 4 * t_width
    if t < 8 * t_width:
        envelope = math.exp(-0.5 * ((t - t_peak) / t_width) ** 2)
        return envelope * math.sin(2 * math.pi * DRIVE_FREQ * t)
    return 0.0


def main():
    print(f"TEST Q — Drive paradigm comparison")
    print(f"  Shape: {SHAPE}, grid {NX}^3, R_cells={R_CELLS}")
    print(f"  Drive freq (when applicable): {DRIVE_FREQ/1e9:.2f} GHz")
    print(f"  Drive paradigms: duty-cycled, white-noise, sinusoidal-CW, gaussian-pulse")
    print()

    drives = [
        ("duty_cycled_d0.10", drive_duty_cycled, {"decoh": 0.10, "duty": DUTY_CYCLE, "freq_hz": DRIVE_FREQ}),
        ("white_noise", drive_white_noise, {"sigma": 1.0}),
        ("sine_CW", drive_sine_cw, {"freq_hz": DRIVE_FREQ}),
        ("gaussian_pulse", drive_gaussian_pulse, {"f_center_hz": DRIVE_FREQ}),
    ]

    results = []
    for label, fn, kwargs in drives:
        print(f"  Running {label}...")
        r = run_with_drive(fn, label, kwargs)
        results.append(r)
        print(f"    cavity={r['cavity_unique_peaks']:>3} peaks  "
              f"source={r['source_unique_peaks']:>3} peaks  "
              f"amp={r['amplification_ratio']:>5.1f}×  "
              f"wall={r['wall_time_s']:.0f}s")

    # Verdict
    print(f"\n=== AMPLIFICATION ANALYSIS ===")
    cavity_peaks = [r["cavity_unique_peaks"] for r in results]
    print(f"  Cavity peaks across drives: {dict(zip([r['label'] for r in results], cavity_peaks))}")
    intrinsic_modes_estimate = max(cavity_peaks)  # white noise should reveal upper bound
    print(f"  Cavity intrinsic mode estimate (max across drives): {intrinsic_modes_estimate}")

    structured_amps = [r["amplification_ratio"] for r in results
                       if r["label"] in ("duty_cycled_d0.10", "sine_CW", "gaussian_pulse")]
    if structured_amps:
        min_amp = min(structured_amps)
        max_amp = max(structured_amps)
        print(f"  Amplification across structured drives: {min_amp:.1f}× to {max_amp:.1f}×")
        if min_amp >= 5:
            verdict = (f"AMPLIFICATION CLAIM SUPPORTED — cavity provides ≥5× modal "
                       f"amplification across all structured drives ({min_amp:.1f}–{max_amp:.1f}×)")
        elif min_amp >= 2:
            verdict = (f"WEAK AMPLIFICATION — only {min_amp:.1f}× minimum; cavity "
                       f"adds modes but not by 10×. Patent 6 salvage claim needs softer language.")
        else:
            verdict = (f"AMPLIFICATION CLAIM FAILS — minimum {min_amp:.1f}×; cavity "
                       f"may be filtering rather than amplifying. Patent 6 unsalvageable in this form.")
    else:
        verdict = "INDETERMINATE"
    print(f"\n  VERDICT: {verdict}")

    out_path = os.path.join(OUT_DIR, "test_q_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "Q", "date": "2026-05-10",
            "config": {
                "shape": SHAPE, "grid": [NX, NY, NZ], "R_cells": R_CELLS,
                "steps": STEPS, "drive_freq_hz": DRIVE_FREQ,
                "duty_cycle": DUTY_CYCLE,
            },
            "results": results,
            "intrinsic_modes_estimate": intrinsic_modes_estimate,
            "verdict": verdict,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
