"""TEST G — Numerical convergence study.

For the primitive shape chosen by Test F (default bicone), run identical
single-cavity FDTD at 4 grid resolutions and verify on/off ratio converges.

This is the #1 question any senior FDTD engineer will ask: does the result
hold as you increase resolution, or is it a numerical artifact?

Resolutions: 64^3, 96^3, 128^3, 192^3
Same drive: decoh=0.5, freq=0.75x fundamental (Test D's optimal for bicone)
Same R/dx ratio across resolutions (cavity radius scales with grid)

Output: results_test_g/test_g_results.json
- on/off ratio at each resolution
- convergence verdict (within 5%? within 10%?)
- vertex intensity distributions for visual comparison

Memory: 192^3 = 256 MB per sim. ~25 min total wall time.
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
    get_octahedron_faces,
    build_polyhedral_cavity, get_vertex_positions,
    injection_pulsed_ft,
)


SHAPE_VERTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "cipher_candidate_verts.json")

# Defaults (overridable by CLI args once Test F results are in)
DEFAULT_SHAPE = "bicone"
DEFAULT_DECOH = 0.50
DEFAULT_FREQ_X = 0.75   # x fundamental

CAVITY_RADIUS_M = 0.05
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
RESOLUTIONS = [64, 96, 128, 192]
STEPS_PER_RES = {64: 1500, 96: 2200, 128: 3000, 192: 4500}  # roughly proportional to N

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_g")
os.makedirs(OUT_DIR, exist_ok=True)


def load_shape(shape_name):
    if shape_name == "octahedron":
        return get_octahedron_faces()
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


def run_at_resolution(shape_name, N, decoh, freq):
    """Run cavity at given grid resolution. dx scales so cavity stays at 50mm physical."""
    dx = 2.2 * CAVITY_RADIUS_M / N * 2
    R_cells = int(CAVITY_RADIUS_M / dx)
    steps = STEPS_PER_RES.get(N, 3000)

    sim = EMFDTD3D(N, N, N, dx)
    center = (N // 2, N // 2, N // 2)
    verts, faces = load_shape(shape_name)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_cells)
    vtx_pos = get_vertex_positions(verts, center, R_cells)

    state_accum = {name: 0.0 for name in vtx_pos}
    n_samples = 0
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
            sx = max(1, min(N-2, sx)); sy = max(1, min(N-2, sy))
            sim.Ez[sx, sy, sz] += sa
        sim.step()
        if step >= steps // 2 and step % 5 == 0:
            n_samples += 1
            for name, (vx, vy, vz) in vtx_pos.items():
                vx = max(0, min(N-1, vx)); vy = max(0, min(N-1, vy)); vz = max(0, min(N-1, vz))
                state_accum[name] += sim.field_magnitude_at(vx, vy, vz) ** 2

    elapsed = time.monotonic() - t0
    intensities = {n: math.sqrt(state_accum[n] / max(n_samples, 1)) for n in sorted(vtx_pos)}
    vals = list(intensities.values())
    i_max = max(vals)
    nonzero = [v for v in vals if v > 1e-15]
    i_min = min(nonzero) if nonzero else 0
    on_off = i_max / i_min if i_min > 0 else float("inf")

    return {
        "resolution": N,
        "dx": dx,
        "R_cells": R_cells,
        "interior_cells": n_int,
        "n_vertices": len(vals),
        "steps": steps,
        "wall_time_s": elapsed,
        "vertex_intensities": intensities,
        "vertex_intensities_sorted_desc": sorted(vals, reverse=True),
        "on_off_ratio": on_off,
        "max_intensity": i_max,
        "min_intensity_nonzero": i_min,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--shape", default=DEFAULT_SHAPE)
    parser.add_argument("--decoh", type=float, default=DEFAULT_DECOH)
    parser.add_argument("--freq-x", type=float, default=DEFAULT_FREQ_X)
    args = parser.parse_args()

    freq = F_FUNDAMENTAL * args.freq_x
    print(f"TEST G — Convergence study")
    print(f"  shape={args.shape}, decoh={args.decoh}, freq={freq/1e9:.3f} GHz ({args.freq_x}x fund)")
    print(f"  Resolutions: {RESOLUTIONS}")
    print()

    results = []
    for N in RESOLUTIONS:
        print(f"  Running at {N}^3 (steps={STEPS_PER_RES[N]})...")
        r = run_at_resolution(args.shape, N, args.decoh, freq)
        results.append(r)
        print(f"    R_cells={r['R_cells']}, interior={r['interior_cells']}, "
              f"on/off={r['on_off_ratio']:.2f}, wall={r['wall_time_s']:.0f}s")

    # Convergence verdict
    on_off_values = [r['on_off_ratio'] for r in results]
    finite_values = [v for v in on_off_values if v != float('inf')]
    if finite_values:
        max_v = max(finite_values)
        min_v = min(finite_values)
        spread_pct = 100 * (max_v - min_v) / max_v
        if spread_pct < 5:
            verdict = "CONVERGED (<5% spread)"
        elif spread_pct < 10:
            verdict = "MARGINALLY CONVERGED (5-10% spread)"
        elif spread_pct < 25:
            verdict = "DRIFTING (10-25% spread) — needs higher resolution"
        else:
            verdict = "NOT CONVERGED (>25% spread) — result is grid-dependent"
    else:
        verdict = "INDETERMINATE"
        spread_pct = float('inf')

    print(f"\n=== CONVERGENCE VERDICT ===")
    print(f"  on/off across resolutions: {[f'{v:.2f}' for v in on_off_values]}")
    print(f"  Spread: {spread_pct:.2f}%")
    print(f"  Verdict: {verdict}")

    out_path = os.path.join(OUT_DIR, "test_g_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "G", "date": "2026-05-09",
            "config": {
                "shape": args.shape, "decoh": args.decoh,
                "freq_x_fund": args.freq_x, "freq_hz": freq,
                "resolutions": RESOLUTIONS,
            },
            "results": results,
            "convergence_spread_pct": spread_pct,
            "verdict": verdict,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
