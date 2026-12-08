"""TEST M — Source vs cavity contribution to the duty=0.5 dip (Patent 6 risk).

A duty-cycled square-modulated sine wave has Fourier content `sinc(π·d·n)`
for harmonic n. At d=0.5 the even harmonics vanish — the source itself
has fewer spectral lines at d=0.5 than at d=0.3 or d=0.7. So the F-2
"dip in unique peak count at d=0.5" *could be a property of the source
spectrum*, not the cavity transfer function. If true, Patent 6's
"discrete two-regime selector" claim is claiming a property of the drive
waveform, not the cavity, and is invalid.

Protocol: three configurations at the F-2 duty levels (0.10, 0.30, 0.50,
0.70, 0.90):
  (a) ANALYTIC — FFT of the bare injected pulse train (no FDTD), count
      unique peaks. This is the source spectrum.
  (b) FREE-SPACE FDTD — same injection in an empty cube with absorbing
      boundaries (no PEC walls). Probe at adjacent point. This is the
      drive convolved with free-space (~no resonance).
  (c) CAVITY FDTD — bicone PEC cavity, same injection. F-2 protocol.

Pass criteria for cavity-dependent claim:
  - If (a) shows the dip → claim is a source artifact, Patent 6 invalid.
  - If (b) shows the dip but (c) shows it more strongly → claim is mostly
    source with small cavity amplification.
  - If (a) and (b) are flat across duty but (c) shows the dip → claim is
    cavity-dependent, Patent 6 valid.

~5 duty × 3 conditions = 15 runs (analytic is free; FDTD ~83s × 10 = 14 min).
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
DUTY_LEVELS = [0.10, 0.30, 0.50, 0.70, 0.90]

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_m")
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


def count_unique_peaks(spec, freqs, top_n=10, noise_floor_db=-30, min_sep_hz=5e7):
    spec = np.asarray(spec)
    if spec.max() <= 0:
        return 0, []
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
    return len(accepted), [float(freqs[i]) for i in accepted]


def analytic_source_spectrum(decoh, duration_s, sample_dt):
    """FFT of the injected pulse-train waveform itself (no FDTD)."""
    duty = 1.0 - decoh
    n = int(duration_s / sample_dt)
    t = np.arange(n) * sample_dt
    cycle = (t * DRIVE_FREQ) % 1.0
    pulse = np.where(cycle < duty, 1.0, 0.0)
    sig = pulse * np.sin(2 * math.pi * DRIVE_FREQ * t)
    skip = n // 2
    sig = sig[skip:] - np.mean(sig[skip:])
    sig = sig * np.hanning(len(sig))
    spec = np.abs(np.fft.rfft(sig)) ** 2
    freqs = np.fft.rfftfreq(len(sig), d=sample_dt)
    return spec, freqs


def run_freespace(decoh):
    """Drive in empty cube (no PEC), measure adjacent probe."""
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    duty = 1.0 - decoh

    # Drive at one source position, probe at adjacent point
    src = (center[0], center[1], center[2])
    probe = (center[0] + 5, center[1] + 5, center[2])  # 5 cells away

    series = np.zeros(STEPS // SAMPLE_EVERY + 1, dtype=np.float64)
    si = 0

    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_pulsed_ft(t, DRIVE_FREQ, duty=duty)
        sim.Ez[src] += sa
        sim.step()
        if step % SAMPLE_EVERY == 0:
            series[si] = sim.field_magnitude_at(*probe)
            si += 1
    elapsed = time.monotonic() - t0

    sample_dt = sim.dt * SAMPLE_EVERY
    sig = series[: si]
    skip = len(sig) // 2
    sig = sig[skip:] - np.mean(sig[skip:])
    if len(sig) < 4:
        return {"decoh": decoh, "n_unique_peaks": 0, "wall_time_s": elapsed}
    sig = sig * np.hanning(len(sig))
    spec = np.abs(np.fft.rfft(sig)) ** 2
    freqs = np.fft.rfftfreq(len(sig), d=sample_dt)
    n_peaks, peak_list = count_unique_peaks(spec, freqs)

    return {
        "decoh": decoh, "duty": duty,
        "n_unique_peaks": n_peaks,
        "peaks_hz": peak_list,
        "wall_time_s": elapsed,
    }


def run_cavity(decoh):
    """Bicone PEC cavity, F-2 protocol."""
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape(SHAPE)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    vtx_pos = get_vertex_positions(verts, center, R_CELLS)
    duty = 1.0 - decoh

    vtx_series = {name: [] for name in vtx_pos}
    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_pulsed_ft(t, DRIVE_FREQ, duty=duty)
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(center[0] + R_CELLS * 0.5 * math.cos(angle))
            sy = int(center[1] + R_CELLS * 0.5 * math.sin(angle))
            sz = center[2]
            sx = max(1, min(NX - 2, sx)); sy = max(1, min(NY - 2, sy))
            sim.Ez[sx, sy, sz] += sa
        sim.step()
        if step % SAMPLE_EVERY == 0:
            for name, (vx, vy, vz) in vtx_pos.items():
                vx = max(0, min(NX - 1, vx)); vy = max(0, min(NY - 1, vy)); vz = max(0, min(NZ - 1, vz))
                vtx_series[name].append(sim.field_magnitude_at(vx, vy, vz))
    elapsed = time.monotonic() - t0

    sample_dt = sim.dt * SAMPLE_EVERY
    all_peaks = []
    for name, ts in vtx_series.items():
        sig = np.array(ts, dtype=np.float64)
        skip = len(sig) // 2
        sig = sig[skip:]
        if len(sig) < 4:
            continue
        sig = sig - np.mean(sig)
        sig = sig * np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig)) ** 2
        freqs = np.fft.rfftfreq(len(sig), d=sample_dt)
        n_peaks, peak_list = count_unique_peaks(spec, freqs)
        all_peaks.extend(peak_list)

    n_unique = len(set(round(f / 1e8) for f in all_peaks))
    return {
        "decoh": decoh, "duty": duty,
        "n_unique_peaks_100mhz_bins": n_unique,
        "wall_time_s": elapsed,
    }


def main():
    print(f"TEST M — Source vs cavity dip attribution")
    print(f"  Shape: {SHAPE}; drive freq: {DRIVE_FREQ/1e9:.2f} GHz")
    print(f"  Decoh levels: {DUTY_LEVELS}")
    print()

    results = {"analytic": [], "freespace": [], "cavity": []}

    # Estimate same effective sampling as FDTD for fair comparison
    duration = STEPS * 1e-12  # placeholder; will recompute below
    # Use same dt as FDTD
    sim_probe = EMFDTD3D(8, 8, 8, DX)
    sample_dt = sim_probe.dt * SAMPLE_EVERY
    duration = STEPS * sim_probe.dt

    print("=== ANALYTIC (source spectrum) ===")
    for d in DUTY_LEVELS:
        spec, freqs = analytic_source_spectrum(d, duration, sample_dt)
        n_peaks, peak_list = count_unique_peaks(spec, freqs)
        results["analytic"].append({"decoh": d, "n_unique_peaks": n_peaks, "peaks_hz": peak_list})
        print(f"  decoh={d:.2f}  n_unique_peaks={n_peaks}")

    print("\n=== FREE-SPACE FDTD ===")
    for d in DUTY_LEVELS:
        r = run_freespace(d)
        results["freespace"].append(r)
        print(f"  decoh={d:.2f}  n_unique_peaks={r['n_unique_peaks']}  wall={r['wall_time_s']:.0f}s")

    print("\n=== CAVITY FDTD (bicone) ===")
    for d in DUTY_LEVELS:
        r = run_cavity(d)
        results["cavity"].append(r)
        print(f"  decoh={d:.2f}  n_unique_peaks={r['n_unique_peaks_100mhz_bins']}  wall={r['wall_time_s']:.0f}s")

    # Verdict
    a = [r["n_unique_peaks"] for r in results["analytic"]]
    f = [r["n_unique_peaks"] for r in results["freespace"]]
    c = [r["n_unique_peaks_100mhz_bins"] for r in results["cavity"]]

    def dip_strength(arr):
        if len(arr) < 3:
            return 0
        mid = arr[len(arr) // 2]
        baseline = (arr[0] + arr[-1]) / 2
        return (baseline - mid) / max(baseline, 1)

    dip_a = dip_strength(a)
    dip_f = dip_strength(f)
    dip_c = dip_strength(c)

    print(f"\n=== DIP STRENGTH (frac drop at d=0.5 vs edges) ===")
    print(f"  Analytic source : {100*dip_a:+.1f}%")
    print(f"  Free-space FDTD : {100*dip_f:+.1f}%")
    print(f"  Cavity FDTD     : {100*dip_c:+.1f}%")

    if dip_a >= 0.3 and dip_c < dip_a + 0.1:
        verdict = "SOURCE ARTIFACT — Patent 6 claim invalid in current form"
    elif dip_c >= dip_a + 0.2 and dip_c >= dip_f + 0.15:
        verdict = "CAVITY-DEPENDENT — Patent 6 claim supported"
    else:
        verdict = "MIXED — both source and cavity contribute; claim language must reflect this"
    print(f"\nVerdict: {verdict}")

    out_path = os.path.join(OUT_DIR, "test_m_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "M", "date": "2026-05-10",
            "config": {
                "shape": SHAPE, "grid": [NX, NY, NZ], "R_cells": R_CELLS,
                "steps": STEPS, "drive_freq_hz": DRIVE_FREQ,
                "duty_levels": DUTY_LEVELS,
            },
            "results": results,
            "dip_strength": {"analytic": dip_a, "freespace": dip_f, "cavity": dip_c},
            "verdict": verdict,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
