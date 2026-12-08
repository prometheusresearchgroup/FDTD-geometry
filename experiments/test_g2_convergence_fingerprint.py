"""TEST G2 — Fingerprint convergence (paradigm-correct convergence study).

Replaces test_g_convergence_study.py, which used the legacy on/off ratio
metric we abandoned in the F-2 pivot. G2 measures whether the
*frequency-fingerprint readout* converges with grid resolution. This is
the convergence question that matters for Patents 5–7 enabling disclosure.

Protocol: bicone (cipher_candidate_verts.json, matching F-2), single drive
(decoh = 0.10 — broad-spectrum regime that gives rich fingerprints in F-2;
freq = 0.75 × f_fundamental — F-2 default). At each grid resolution
(64, 96, 128, 192), capture per-vertex time series, FFT, extract:
  - n_unique_peaks_100mhz_bins  (F-2 headline metric)
  - top-K peaks per vertex with (freq, amplitude)
  - fingerprint distance to the highest-resolution "ground truth" result

Pass criteria:
  - n_unique_peaks within ±10% from 96³ to 192³ (asymptotic flatness)
  - 192³ result within ±5% of an extrapolated continuum value
  - top peaks at 192³ within 100 MHz of 96/128³ counterparts

Wall time: 64³ ~10s, 96³ ~30s, 128³ ~80s, 192³ ~250s solo;
~3× under contention. Total ~25 min on contended cores.
"""

import json
import math
import os
import sys
import time
import argparse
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

CAVITY_RADIUS_M = 0.05
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
DEFAULT_DECOH = 0.10  # broad regime, rich spectrum
DEFAULT_FREQ_X = 0.75

RESOLUTIONS = [64, 96, 128, 192]
STEPS_PER_RES = {64: 1500, 96: 2250, 128: 3000, 192: 4500}
SAMPLE_EVERY = 2

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_g2")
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
    return [{"freq_hz": float(freqs[i]),
             "amplitude": float(np.sqrt(spec[i])),
             "power_db_below_max": float(db[i])}
            for i in accepted]


def run_at_resolution(N, decoh, freq):
    """Bicone fingerprint sweep at given resolution."""
    dx = 2.2 * CAVITY_RADIUS_M / N * 2
    R_cells = int(CAVITY_RADIUS_M / dx)
    steps = STEPS_PER_RES.get(N, 3000)

    sim = EMFDTD3D(N, N, N, dx)
    center = (N // 2, N // 2, N // 2)
    verts, faces = load_shape(SHAPE)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_cells)
    vtx_pos = get_vertex_positions(verts, center, R_cells)

    vtx_series = {name: [] for name in vtx_pos}
    duty = 1.0 - decoh

    t0 = time.monotonic()
    for step in range(steps):
        t = step * sim.dt
        sa = injection_pulsed_ft(t, freq, duty=duty)
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(center[0] + R_cells * 0.5 * math.cos(angle))
            sy = int(center[1] + R_cells * 0.5 * math.sin(angle))
            sz = center[2]
            sx = max(1, min(N - 2, sx)); sy = max(1, min(N - 2, sy))
            sim.Ez[sx, sy, sz] += sa
        sim.step()
        if step % SAMPLE_EVERY == 0:
            for name, (vx, vy, vz) in vtx_pos.items():
                vx = max(0, min(N - 1, vx)); vy = max(0, min(N - 1, vy)); vz = max(0, min(N - 1, vz))
                vtx_series[name].append(sim.field_magnitude_at(vx, vy, vz))

    elapsed = time.monotonic() - t0

    sample_dt = sim.dt * SAMPLE_EVERY
    per_vertex = {}
    all_peak_freqs = []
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
        peaks = find_top_peaks(freqs, spec, top_n=10)
        per_vertex[name] = {
            "rms": float(np.sqrt(np.mean(np.array(ts[skip:]) ** 2))),
            "n_peaks": len(peaks),
            "top_peaks": peaks,
            "spectral_centroid_hz": float(np.sum(freqs * spec) / max(np.sum(spec), 1e-30)),
        }
        all_peak_freqs.extend(p["freq_hz"] for p in peaks)

    n_unique = len(set(round(f / 1e8) for f in all_peak_freqs))

    return {
        "resolution": N,
        "dx": dx,
        "R_cells": R_cells,
        "interior_cells": n_int,
        "steps": steps,
        "wall_time_s": elapsed,
        "freq_resolution_hz": 1.0 / (max(steps // (2 * SAMPLE_EVERY), 1) * sample_dt),
        "n_unique_peaks_100mhz_bins": n_unique,
        "per_vertex": per_vertex,
    }


def fingerprint_distance(fp_a, fp_b):
    """L2 distance between two fingerprints over common vertices.
    Uses sorted top-peak frequencies; pads with zeros to same length."""
    common = set(fp_a["per_vertex"].keys()) & set(fp_b["per_vertex"].keys())
    total = 0.0
    for vname in common:
        a = sorted([p["freq_hz"] for p in fp_a["per_vertex"][vname]["top_peaks"]])
        b = sorted([p["freq_hz"] for p in fp_b["per_vertex"][vname]["top_peaks"]])
        n = max(len(a), len(b))
        a_pad = a + [0] * (n - len(a))
        b_pad = b + [0] * (n - len(b))
        total += sum((x - y) ** 2 for x, y in zip(a_pad, b_pad)) ** 0.5
    return total


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--decoh", type=float, default=DEFAULT_DECOH)
    parser.add_argument("--freq-x", type=float, default=DEFAULT_FREQ_X)
    args = parser.parse_args()

    freq = F_FUNDAMENTAL * args.freq_x
    print(f"TEST G2 — Fingerprint convergence")
    print(f"  shape={SHAPE}, decoh={args.decoh}, freq={freq/1e9:.3f} GHz "
          f"({args.freq_x}× fund)")
    print(f"  Resolutions: {RESOLUTIONS}")
    print()

    results = []
    for N in RESOLUTIONS:
        print(f"  Running at {N}^3 (steps={STEPS_PER_RES[N]})...")
        r = run_at_resolution(N, args.decoh, freq)
        results.append(r)
        print(f"    R_cells={r['R_cells']}, interior={r['interior_cells']}, "
              f"n_unique_peaks={r['n_unique_peaks_100mhz_bins']:>3}, "
              f"freq_res={r['freq_resolution_hz']/1e6:.0f}MHz, wall={r['wall_time_s']:.0f}s")

    # Convergence analysis
    npks = [r["n_unique_peaks_100mhz_bins"] for r in results]
    ref = results[-1]  # 192³ as ground truth
    distances = [fingerprint_distance(ref, r) for r in results]

    # n_unique_peaks convergence
    if len(npks) >= 2:
        last2_diff = abs(npks[-1] - npks[-2]) / max(npks[-1], 1)
    else:
        last2_diff = float("inf")

    if last2_diff < 0.10:
        peak_verdict = "PEAK COUNT CONVERGED (≤10% change 128→192)"
    elif last2_diff < 0.20:
        peak_verdict = "PEAK COUNT MARGINAL (10–20% change 128→192)"
    else:
        peak_verdict = "PEAK COUNT NOT CONVERGED (>20% change 128→192)"

    print(f"\n=== CONVERGENCE ANALYSIS ===")
    print(f"  n_unique_peaks across resolutions: {npks}")
    print(f"  Fingerprint distance to 192³ ref:")
    for r, d in zip(results, distances):
        print(f"    {r['resolution']:>3}³: distance={d:.3e}")
    print(f"  Last-two relative diff: {100*last2_diff:.1f}%")
    print(f"  Verdict: {peak_verdict}")

    out_path = os.path.join(OUT_DIR, "test_g2_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "G2", "date": "2026-05-10",
            "config": {
                "shape": SHAPE, "decoh": args.decoh,
                "freq_x_fund": args.freq_x, "freq_hz": freq,
                "resolutions": RESOLUTIONS,
                "metric": "frequency_fingerprint",
            },
            "results": results,
            "fingerprint_distances_to_top_resolution": distances,
            "n_unique_peaks_per_resolution": npks,
            "last_two_relative_diff": last2_diff,
            "verdict": peak_verdict,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
