"""TEST D — 5-shape cipher candidate chain at 128^3, multi-decoherence sweep.

Chain (left-to-right along x-axis):
  bicone -> prism_13fold -> dipyramid_12fold -> 120cell -> antiprism_8fold

Per memory `project_internal_geometry_discovery.md`: each decoherence level
produces a distinct internal geometry. So we sweep duty cycle [0.10, 0.30,
0.50, 0.70, 0.90] x 3 driving frequencies = 15 runs.

Geometries pulled from cipher's shape library at:
  /root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/shape_verts.json
Faces auto-computed via scipy.spatial.ConvexHull.

Resolution note: 5 cavities along x=128 means R_cells~10 each. For 1.5 GHz
in 50mm cavity, dx~5mm gives 40 cells per wavelength (excellent for signal).
But 120-cell has 56 vertices — vertices may alias at this resolution.
Flagged in output if so.

Output: results_test_d/test_d_results.json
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


# Geometry source (extracted from cipher master library; stays local to this dir)
SHAPE_VERTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "cipher_candidate_verts.json")
CANDIDATE_IDS = {
    "bicone":           "232",
    "prism_13fold":     "454",
    "dipyramid_12fold": "302",
    "120cell":          "430",
    "antiprism_8fold":  "320",
}
CHAIN_ORDER = ["bicone", "prism_13fold", "dipyramid_12fold", "120cell", "antiprism_8fold"]

# Sim parameters
NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2          # match Test A scale
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)  # 1.5 GHz
R_CELLS = 10                                  # 5 cavities x 26 cells along x = 130 (fits 128)
STEPS = 3000

# Sweep
DECOH_LEVELS = [0.10, 0.30, 0.50, 0.70, 0.90]   # = 1 - pulse_fraction
DRIVE_FREQS = [F_FUNDAMENTAL * 0.75,             # below fundamental
               F_FUNDAMENTAL * 1.0,              # at fundamental
               F_FUNDAMENTAL * 1.5]              # above fundamental
SAMPLE_EVERY = 5

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_d")
os.makedirs(OUT_DIR, exist_ok=True)


def load_geometry(shape_name):
    """Load vertex coords from cipher library, normalize to unit, build faces.

    The verts file has shape names as keys (extracted from cipher master library).
    """
    with open(SHAPE_VERTS_PATH) as f:
        sv = json.load(f)
    verts = np.array(sv[shape_name], dtype=float)
    # Normalize to unit sphere
    max_norm = max(np.linalg.norm(v) for v in verts)
    verts = verts / max_norm

    # Auto-compute faces. For non-convex/degenerate shapes, fall back gracefully.
    try:
        hull = ConvexHull(verts)
        faces = [tuple(s) for s in hull.simplices]
    except Exception as e:
        # Degenerate (coplanar / lower-dim). Try with small perturbation.
        verts_p = verts + np.random.normal(0, 1e-6, verts.shape)
        hull = ConvexHull(verts_p)
        faces = [tuple(s) for s in hull.simplices]
    return verts, faces


def build_chain_5(sim):
    """Place 5 cavities along x-axis. Returns centers and per-cavity vertex maps."""
    cy, cz = NY // 2, NZ // 2
    spacing = NX // 6  # 5 cavities at positions ~21, 42, 64, 85, 106
    centers = [(spacing * (i + 1), cy, cz) for i in range(5)]

    cavity_info = []
    all_vtx = {}
    for i, shape_name in enumerate(CHAIN_ORDER):
        verts, faces = load_geometry(shape_name)
        n_orig = len(verts)
        c = centers[i]
        try:
            interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, c, R_CELLS)
        except Exception as e:
            print(f"  ERROR building {shape_name}: {e}")
            n_int = 0
        vp = get_vertex_positions(verts, c, R_CELLS, frac=0.85)
        cavity_info.append({
            "shape": shape_name,
            "id": CANDIDATE_IDS[shape_name],
            "center": c,
            "n_vertices": n_orig,
            "n_interior_cells": n_int,
            "vertex_positions": {k: list(v) for k, v in vp.items()},
        })
        for vname, pos in vp.items():
            all_vtx[f"cav{i}_{shape_name}_{vname}"] = pos

    # Resolution warning if 120cell has vertices closer than ~1 cell
    cell_120 = next(c for c in cavity_info if c["shape"] == "120cell")
    positions_120 = list(cell_120["vertex_positions"].values())
    min_sep = float("inf")
    for i in range(len(positions_120)):
        for j in range(i+1, len(positions_120)):
            d = math.sqrt(sum((a-b)**2 for a,b in zip(positions_120[i], positions_120[j])))
            min_sep = min(min_sep, d)
    print(f"  120cell min vertex separation: {min_sep:.2f} cells "
          f"({'ALIASED' if min_sep < 1.5 else 'OK'})")

    return centers, all_vtx, cavity_info, min_sep


def run_chain(decoh, freq):
    """Run 5-shape chain at given decoherence level and drive freq."""
    sim = EMFDTD3D(NX, NY, NZ, DX)
    centers, all_vtx, cavity_info, sep_120 = build_chain_5(sim)

    state_accum = {name: 0.0 for name in all_vtx}
    n_samples = 0

    duty = 1.0 - decoh
    c0 = centers[0]
    t0 = time.monotonic()

    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_pulsed_ft(t, freq, duty=duty)

        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(c0[0] + R_CELLS * 0.4 * math.cos(angle))
            sy = int(c0[1] + R_CELLS * 0.4 * math.sin(angle))
            sz = c0[2]
            sx = max(1, min(NX-2, sx)); sy = max(1, min(NY-2, sy))
            sim.Ez[sx, sy, sz] += sa

        sim.step()

        if step >= STEPS // 2 and step % SAMPLE_EVERY == 0:
            n_samples += 1
            for name, (vx, vy, vz) in all_vtx.items():
                vx = max(0, min(NX-1, vx)); vy = max(0, min(NY-1, vy)); vz = max(0, min(NZ-1, vz))
                state_accum[name] += sim.field_magnitude_at(vx, vy, vz) ** 2

    elapsed = time.monotonic() - t0

    per_cavity_stats = {}
    for cav in cavity_info:
        vnames = [f"cav{cavity_info.index(cav)}_{cav['shape']}_{vn}" for vn in cav['vertex_positions']]
        intensities = []
        for n in vnames:
            rms = math.sqrt(state_accum[n] / max(n_samples, 1))
            intensities.append(rms)

        if intensities:
            i_max = max(intensities)
            i_min = min(i for i in intensities if i > 0) if any(i > 0 for i in intensities) else 0
            on_off = i_max / i_min if i_min > 0 else float("inf")
            mean = sum(intensities) / len(intensities)
            per_cavity_stats[cav["shape"]] = {
                "max_vertex_intensity": i_max,
                "min_vertex_intensity": i_min,
                "mean_intensity": mean,
                "on_off_ratio": on_off,
                "propagated": i_max > 1e-12,
                "n_vertices_sampled": len(intensities),
                "intensities_sorted_desc": sorted(intensities, reverse=True),
            }
        else:
            per_cavity_stats[cav["shape"]] = {"error": "no intensities"}

    return {
        "decoh": decoh,
        "duty": duty,
        "freq_hz": freq,
        "freq_normalized": freq / F_FUNDAMENTAL,
        "wall_time_s": elapsed,
        "per_cavity": per_cavity_stats,
        "_120cell_min_sep": sep_120,
    }


def main():
    print(f"TEST D — 5-shape cipher candidate chain")
    print(f"  Grid {NX}^3, R_cells={R_CELLS} per cavity, fundamental={F_FUNDAMENTAL/1e9:.3f} GHz")
    print(f"  Chain order: {' -> '.join(CHAIN_ORDER)}")
    print(f"  Sweep: {len(DECOH_LEVELS)} decoh x {len(DRIVE_FREQS)} freqs = {len(DECOH_LEVELS)*len(DRIVE_FREQS)} runs")
    print()

    all_results = []
    for decoh in DECOH_LEVELS:
        for freq in DRIVE_FREQS:
            print(f"\n=== decoh={decoh:.2f}, freq={freq/1e9:.3f} GHz ===")
            r = run_chain(decoh, freq)
            all_results.append(r)
            print(f"  Wall: {r['wall_time_s']:.1f}s")
            for shape, stats in r["per_cavity"].items():
                if "on_off_ratio" in stats:
                    print(f"  {shape:<22} on/off={stats['on_off_ratio']:>8.2f}  "
                          f"max={stats['max_vertex_intensity']:.2e}  "
                          f"propagated={stats['propagated']}")

    out_path = os.path.join(OUT_DIR, "test_d_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "D", "date": "2026-05-09",
            "config": {
                "grid": [NX, NY, NZ], "R_cells": R_CELLS,
                "cavity_radius_m": CAVITY_RADIUS_M,
                "fundamental_hz": F_FUNDAMENTAL,
                "decoh_levels": DECOH_LEVELS,
                "drive_freqs_hz": DRIVE_FREQS,
                "chain_order": CHAIN_ORDER,
                "candidate_ids": CANDIDATE_IDS,
            },
            "results": all_results,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")

    # Quick summary table
    print("\n=== SUMMARY TABLE (on/off ratio per cavity per config) ===")
    print(f"{'decoh':<8}{'freq_x':<10}", end="")
    for s in CHAIN_ORDER: print(f"{s[:14]:<16}", end="")
    print()
    for r in all_results:
        print(f"{r['decoh']:<8.2f}{r['freq_normalized']:<10.3f}", end="")
        for s in CHAIN_ORDER:
            stats = r["per_cavity"].get(s, {})
            v = stats.get("on_off_ratio", "?")
            v_str = f"{v:.2f}" if isinstance(v, (int, float)) and v != float("inf") else str(v)[:14]
            print(f"{v_str:<16}", end="")
        print()


if __name__ == "__main__":
    main()
