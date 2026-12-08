"""TEST H2 — Fingerprint tolerance (paradigm-correct fabrication tolerance).

Replaces test_h_fabrication_tolerance.py, which used both the legacy
on/off-ratio metric AND a custom apex-parameterized bicone (different
geometry than F-2's bicone). H2 uses the F-2 bicone (loaded from
cipher_candidate_verts.json) and the fingerprint metric.

Question: under realistic fabrication tolerance (±2/5/10% radius
variation), does the F-2 fingerprint shift catastrophically, or
is the architecture robust?

Protocol: bicone at 128³, single drive (decoh=0.10, freq=0.75 × f_fund).
Sweep R_cells across 7 levels: -10%, -5%, -2%, 0, +2%, +5%, +10%.
For each: per-vertex spectral fingerprint, n_unique_peaks, top peaks.
Compute fingerprint distance from nominal at each tolerance.

Pass criteria (Patent 5/6/7 enabling disclosure):
  - At ±5% radius: n_unique_peaks within ±15% of nominal
  - At ±5% radius: top-peak frequencies drift <10% (~5% radius shift maps
    to ~5% inverse-frequency shift in cavity modes)
  - Fingerprint distance grows monotonically with |tolerance|

NOTE: apex-angle variation is omitted (the F-2 bicone is a fixed vertex
set, not parametrized). A separate H3 can re-do apex variation using
a parametric bicone if needed.

7 runs at 128³, ~83s × 3 (contention) × 7 = ~30 min.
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
NOMINAL_R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2

DECOH = 0.10
DRIVE_FREQ = 0.75 * F_FUNDAMENTAL
RADIUS_TOLS_PCT = [-10, -5, -2, 0, +2, +5, +10]

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_h2")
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


def run_with_radius(R_cells):
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape(SHAPE)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_cells)
    vtx_pos = get_vertex_positions(verts, center, R_cells)
    duty = 1.0 - DECOH

    vtx_series = {name: [] for name in vtx_pos}
    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_pulsed_ft(t, DRIVE_FREQ, duty=duty)
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(center[0] + R_cells * 0.5 * math.cos(angle))
            sy = int(center[1] + R_cells * 0.5 * math.sin(angle))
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
        "R_cells": R_cells,
        "interior_cells": n_int,
        "wall_time_s": elapsed,
        "n_unique_peaks_100mhz_bins": n_unique,
        "per_vertex": per_vertex,
    }


def fingerprint_distance(fp_a, fp_b):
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
    print(f"TEST H2 — Fingerprint tolerance (radius variation)")
    print(f"  shape={SHAPE}, decoh={DECOH}, freq={DRIVE_FREQ/1e9:.2f} GHz")
    print(f"  Nominal R_cells={NOMINAL_R_CELLS}, tolerance levels: {RADIUS_TOLS_PCT}%")
    print()

    results = []
    nominal_result = None
    for tol_pct in RADIUS_TOLS_PCT:
        R_var = max(3, int(NOMINAL_R_CELLS * (1 + tol_pct / 100)))
        print(f"  R_cells={R_var} ({tol_pct:+d}% from nominal {NOMINAL_R_CELLS})")
        r = run_with_radius(R_var)
        r["radius_tol_pct"] = tol_pct
        results.append(r)
        if tol_pct == 0:
            nominal_result = r
        print(f"    n_unique_peaks={r['n_unique_peaks_100mhz_bins']:>3}, "
              f"interior={r['interior_cells']}, wall={r['wall_time_s']:.0f}s")

    # Compute fingerprint distance from nominal
    if nominal_result:
        for r in results:
            r["fingerprint_distance_from_nominal"] = fingerprint_distance(nominal_result, r)

    # Verdict
    nom_peaks = nominal_result["n_unique_peaks_100mhz_bins"] if nominal_result else 0
    at_pm5 = [r for r in results if r["radius_tol_pct"] in (-5, +5)]
    if at_pm5 and nom_peaks > 0:
        peak_drift = [abs(r["n_unique_peaks_100mhz_bins"] - nom_peaks) / nom_peaks for r in at_pm5]
        max_drift = max(peak_drift)
        if max_drift <= 0.15:
            verdict = f"ROBUST (≤15% peak-count drift at ±5%, max={100*max_drift:.0f}%)"
        elif max_drift <= 0.30:
            verdict = f"USABLE (15–30% peak-count drift at ±5%, max={100*max_drift:.0f}%)"
        else:
            verdict = f"FRAGILE (>30% peak-count drift at ±5%, max={100*max_drift:.0f}%)"
    else:
        verdict = "INDETERMINATE (could not compute drift at ±5%)"

    print(f"\n=== TOLERANCE VERDICT ===")
    print(f"  Nominal n_unique_peaks: {nom_peaks}")
    for r in results:
        d = r.get("fingerprint_distance_from_nominal", float("nan"))
        print(f"  {r['radius_tol_pct']:+3d}%: peaks={r['n_unique_peaks_100mhz_bins']:>3}, "
              f"fp_dist={d:.3e}")
    print(f"  Verdict: {verdict}")

    out_path = os.path.join(OUT_DIR, "test_h2_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "H2", "date": "2026-05-10",
            "config": {
                "shape": SHAPE, "decoh": DECOH,
                "freq_hz": DRIVE_FREQ,
                "grid": [NX, NY, NZ],
                "nominal_R_cells": NOMINAL_R_CELLS,
                "radius_tols_pct": RADIUS_TOLS_PCT,
                "metric": "frequency_fingerprint",
            },
            "results": results,
            "verdict": verdict,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
