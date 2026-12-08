"""TEST N — Statistical replication (subset of F-2 with multiple seeds).

F-2 reported every metric as a point estimate from a single deterministic
FDTD run. The "−47% dip" and "1.0 fingerprint distance per vertex" tables
have no error bars. We need to know whether those numbers are stable
across small random perturbations or whether the spread is large enough
that conclusions change.

Protocol: bicone only (the load-bearing primitive), F-2's 5 decoh × 3 freq
sweep, with 5 seeds. Per-seed perturbation: jitter the drive amplitude
by ±0.3% (Gaussian) and the source position by random sign on each cycle.
This represents the kind of noise any physical drive system would have
and breaks the engine's determinism.

5 decoh × 3 freq × 5 seeds = 75 runs (same total as F-2).
~1h 45m on Hetzner sequentially; runs in parallel with the other tests.

Output: per-config mean ± std for the F-2 headline metrics.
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

DECOH_LEVELS = [0.10, 0.30, 0.50, 0.70, 0.90]
DRIVE_FREQS = [F_FUNDAMENTAL * 0.75, F_FUNDAMENTAL * 1.0, F_FUNDAMENTAL * 1.5]
SEEDS = [1, 2, 3, 4, 5]

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_n")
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


def find_top_peaks(freqs, spec, top_n=10, noise_floor_db=-30, min_sep_hz=5e7):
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
    return [float(freqs[i]) for i in accepted]


def injection_pulsed_seeded(t, freq, duty, rng, amp_jitter_std=0.003):
    """Duty-cycled sine with small per-step amplitude jitter."""
    cycle = (t * freq) % 1.0
    pulse = 1.0 if cycle < duty else 0.0
    amp = 1.0 + rng.normal(0, amp_jitter_std)
    return amp * pulse * math.sin(2 * math.pi * freq * t)


def run_single(decoh, freq, seed):
    rng = np.random.default_rng(seed)
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape(SHAPE)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    vtx_pos = get_vertex_positions(verts, center, R_CELLS)
    vtx_series = {name: [] for name in vtx_pos}
    duty = 1.0 - decoh

    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_pulsed_seeded(t, freq, duty, rng)
        # Position jitter: 1-cell random offset on the source ring per cycle
        pos_jitter = rng.integers(-1, 2)
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(center[0] + R_CELLS * 0.5 * math.cos(angle)) + pos_jitter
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
    rms_per_vertex = []
    for name, ts in vtx_series.items():
        sig = np.array(ts, dtype=np.float64)
        skip = len(sig) // 2
        sig = sig[skip:]
        if len(sig) < 4:
            continue
        rms_per_vertex.append(float(np.sqrt(np.mean(sig ** 2))))
        sig = sig - np.mean(sig)
        sig = sig * np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig)) ** 2
        freqs = np.fft.rfftfreq(len(sig), d=sample_dt)
        peaks = find_top_peaks(freqs, spec, top_n=10)
        all_peaks.extend(peaks)

    n_unique = len(set(round(f / 1e8) for f in all_peaks))
    on_off = max(rms_per_vertex) / max(min([r for r in rms_per_vertex if r > 1e-15], default=1), 1e-30) \
        if rms_per_vertex else 0

    return {
        "decoh": decoh, "freq_hz": freq, "seed": seed,
        "n_unique_peaks": n_unique,
        "on_off_ratio": on_off,
        "wall_time_s": elapsed,
    }


def main():
    print(f"TEST N — Statistical replication (bicone, {len(SEEDS)} seeds)")
    print(f"  Sweep: {len(DECOH_LEVELS)}x{len(DRIVE_FREQS)}x{len(SEEDS)} = "
          f"{len(DECOH_LEVELS)*len(DRIVE_FREQS)*len(SEEDS)} runs")
    print()

    all_results = []
    total = len(DECOH_LEVELS) * len(DRIVE_FREQS) * len(SEEDS)
    n_done = 0
    for decoh in DECOH_LEVELS:
        for freq in DRIVE_FREQS:
            for seed in SEEDS:
                r = run_single(decoh, freq, seed)
                all_results.append(r)
                n_done += 1
                print(f"  [{n_done}/{total}] d={decoh:.2f} f={freq/1e9:.2f}GHz seed={seed}  "
                      f"unique={r['n_unique_peaks']:>3}  on/off={r['on_off_ratio']:.2f}  "
                      f"({r['wall_time_s']:.0f}s)")

    # Aggregate per (decoh, freq) over seeds
    summary = []
    for decoh in DECOH_LEVELS:
        for freq in DRIVE_FREQS:
            same = [r for r in all_results if r["decoh"] == decoh and r["freq_hz"] == freq]
            unique_arr = np.array([r["n_unique_peaks"] for r in same])
            onoff_arr = np.array([r["on_off_ratio"] for r in same])
            summary.append({
                "decoh": decoh, "freq_hz": freq,
                "n_seeds": len(same),
                "unique_peaks_mean": float(unique_arr.mean()),
                "unique_peaks_std": float(unique_arr.std(ddof=1)) if len(same) > 1 else 0.0,
                "unique_peaks_cv_pct": float(100 * unique_arr.std(ddof=1) / unique_arr.mean()) if len(same) > 1 and unique_arr.mean() > 0 else 0.0,
                "on_off_mean": float(onoff_arr.mean()),
                "on_off_std": float(onoff_arr.std(ddof=1)) if len(same) > 1 else 0.0,
            })

    print("\n=== AGGREGATE (mean ± std across seeds) ===")
    print(f"  {'decoh':>6} {'freq_GHz':>9}  {'unique_peaks':>22}  {'on_off':>15}")
    for s in summary:
        print(f"  {s['decoh']:>6.2f} {s['freq_hz']/1e9:>9.2f}  "
              f"{s['unique_peaks_mean']:>6.1f} ± {s['unique_peaks_std']:>4.1f} "
              f"({s['unique_peaks_cv_pct']:>4.1f}%CV)  "
              f"{s['on_off_mean']:>6.1f} ± {s['on_off_std']:>4.1f}")

    max_cv = max(s["unique_peaks_cv_pct"] for s in summary)
    if max_cv < 5:
        verdict = "STABLE (max CV < 5%) — F-2 numbers are robust to noise"
    elif max_cv < 15:
        verdict = "MODERATELY STABLE (max CV 5–15%) — error bars must accompany F-2 numbers"
    else:
        verdict = "UNSTABLE (max CV > 15%) — F-2 numbers cannot stand without replication"
    print(f"\nMax CV: {max_cv:.1f}%  →  {verdict}")

    out_path = os.path.join(OUT_DIR, "test_n_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "N", "date": "2026-05-10",
            "config": {
                "shape": SHAPE, "grid": [NX, NY, NZ], "R_cells": R_CELLS,
                "steps": STEPS,
                "decoh_levels": DECOH_LEVELS,
                "drive_freqs_hz": DRIVE_FREQS,
                "seeds": SEEDS,
            },
            "raw_results": all_results,
            "summary_by_config": summary,
            "max_cv_pct": max_cv,
            "verdict": verdict,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
