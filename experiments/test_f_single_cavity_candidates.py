"""TEST F — Single-cavity vertex differentiation across top candidates.

Tests 4 single cavities (no chain) at all 5 decoherence levels x 3 frequencies:
  - bicone (Test D winner: 248x at decoh=0.5)
  - trigonal_pyramidal (cipher selectivity champion: 4.24)
  - square_planar (cipher anisotropy champion: 28.79)
  - octahedron (surprisingly selective per cipher: 3.25)

Each shape gets full vertex sampling at 128^3 with R_cells=29 (Test A scale).

Output: results_test_f/test_f_results.json
- per shape per (decoh, freq): vertex intensities, on/off ratio,
  vertex distribution shape, max intensity (propagation check)
- ranking by best on/off across all configs

Goal: definitively identify which (shape, decoh) combination produces
the highest on/off ratio AND cleanest N-port vertex separation.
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
    get_octahedron_faces,
    build_polyhedral_cavity, get_vertex_positions,
    injection_pulsed_ft,
)


SHAPE_VERTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "cipher_candidate_verts.json")

CANDIDATES = ["bicone", "trigonal_pyramidal", "square_planar", "octahedron"]

NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 5

DECOH_LEVELS = [0.10, 0.30, 0.50, 0.70, 0.90]
DRIVE_FREQS = [F_FUNDAMENTAL * 0.75, F_FUNDAMENTAL * 1.0, F_FUNDAMENTAL * 1.5]

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_f")
os.makedirs(OUT_DIR, exist_ok=True)


def load_shape(shape_name):
    """Return (verts, faces) for a candidate shape."""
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


def run_single(shape_name, decoh, freq):
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape(shape_name)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    vtx_pos = get_vertex_positions(verts, center, R_CELLS)

    state_accum = {name: 0.0 for name in vtx_pos}
    n_samples = 0
    duty = 1.0 - decoh

    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_pulsed_ft(t, freq, duty=duty)
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(center[0] + R_CELLS * 0.5 * math.cos(angle))
            sy = int(center[1] + R_CELLS * 0.5 * math.sin(angle))
            sz = center[2]
            sx = max(1, min(NX-2, sx)); sy = max(1, min(NY-2, sy))
            sim.Ez[sx, sy, sz] += sa
        sim.step()
        if step >= STEPS // 2 and step % SAMPLE_EVERY == 0:
            n_samples += 1
            for name, (vx, vy, vz) in vtx_pos.items():
                vx = max(0, min(NX-1, vx)); vy = max(0, min(NY-1, vy)); vz = max(0, min(NZ-1, vz))
                state_accum[name] += sim.field_magnitude_at(vx, vy, vz) ** 2

    elapsed = time.monotonic() - t0

    intensities = {}
    for name in sorted(vtx_pos):
        intensities[name] = math.sqrt(state_accum[name] / max(n_samples, 1))

    vals = list(intensities.values())
    i_max = max(vals)
    nonzero = [v for v in vals if v > 1e-15]
    i_min = min(nonzero) if nonzero else 0
    on_off = i_max / i_min if i_min > 0 else float("inf")
    mean = sum(vals) / len(vals)
    sorted_desc = sorted(vals, reverse=True)

    # N-port readout cleanliness: how separated are the top vertices?
    # Compute consecutive gap ratios in sorted intensities
    gap_ratios = []
    for i in range(len(sorted_desc) - 1):
        if sorted_desc[i + 1] > 1e-15:
            gap_ratios.append(sorted_desc[i] / sorted_desc[i + 1])

    # Anisotropy proxy: how much do top-half vs bottom-half differ?
    n_v = len(vals)
    if n_v >= 2:
        top_half = sorted_desc[:n_v // 2]
        bot_half = sorted_desc[n_v // 2:]
        bot_mean = sum(bot_half) / max(len(bot_half), 1)
        top_mean = sum(top_half) / max(len(top_half), 1)
        top_bot_ratio = top_mean / bot_mean if bot_mean > 0 else float("inf")
    else:
        top_bot_ratio = float("inf")

    return {
        "shape": shape_name,
        "decoh": decoh,
        "duty": duty,
        "freq_hz": freq,
        "freq_normalized": freq / F_FUNDAMENTAL,
        "n_vertices": n_v,
        "interior_cells": n_int,
        "wall_time_s": elapsed,
        "vertex_intensities": intensities,
        "vertex_intensities_sorted_desc": sorted_desc,
        "on_off_ratio": on_off,
        "max_intensity": i_max,
        "min_intensity_nonzero": i_min,
        "mean_intensity": mean,
        "top_half_bot_half_ratio": top_bot_ratio,
        "gap_ratios": gap_ratios,
        "max_gap_ratio": max(gap_ratios) if gap_ratios else 1.0,
    }


def main():
    print(f"TEST F — Single-cavity candidate sweep at {NX}^3, R_cells={R_CELLS}")
    print(f"  Candidates: {CANDIDATES}")
    print(f"  Decoh: {DECOH_LEVELS}, Freqs: {[f/1e9 for f in DRIVE_FREQS]} GHz")
    print(f"  Total runs: {len(CANDIDATES) * len(DECOH_LEVELS) * len(DRIVE_FREQS)}")
    print()

    all_results = []
    run_count = 0
    total = len(CANDIDATES) * len(DECOH_LEVELS) * len(DRIVE_FREQS)
    for shape in CANDIDATES:
        for decoh in DECOH_LEVELS:
            for freq in DRIVE_FREQS:
                run_count += 1
                r = run_single(shape, decoh, freq)
                all_results.append(r)
                print(f"  [{run_count}/{total}] {shape:<22} decoh={decoh:.2f} f={freq/1e9:.3f} GHz  "
                      f"on/off={r['on_off_ratio']:>8.2f}  top/bot={r['top_half_bot_half_ratio']:>7.2f}  "
                      f"max={r['max_intensity']:.2e}  ({r['wall_time_s']:.0f}s)")

    out_path = os.path.join(OUT_DIR, "test_f_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "F", "date": "2026-05-09",
            "config": {
                "grid": [NX, NY, NZ], "R_cells": R_CELLS,
                "fundamental_hz": F_FUNDAMENTAL,
                "candidates": CANDIDATES,
                "decoh_levels": DECOH_LEVELS,
                "drive_freqs_hz": DRIVE_FREQS,
                "steps": STEPS,
            },
            "results": all_results,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")

    # Summary: best on/off per shape
    print("\n=== BEST ON/OFF RATIO PER SHAPE ===")
    print(f"{'shape':<22}{'best_on/off':<14}{'@decoh':<10}{'@freq_x':<10}{'top/bot':<10}{'max_intensity'}")
    for shape in CANDIDATES:
        shape_results = [r for r in all_results if r['shape'] == shape]
        finite = [r for r in shape_results if r['on_off_ratio'] != float('inf')]
        if finite:
            best = max(finite, key=lambda r: r['on_off_ratio'])
            print(f"{shape:<22}{best['on_off_ratio']:<14.2f}{best['decoh']:<10.2f}"
                  f"{best['freq_normalized']:<10.3f}{best['top_half_bot_half_ratio']:<10.2f}"
                  f"{best['max_intensity']:.2e}")


if __name__ == "__main__":
    main()
