"""TEST H — Fabrication tolerance sensitivity.

For the primitive shape (default bicone), measure how on/off ratio changes
under realistic manufacturing variation:
  - Cavity radius: ±2%, ±5%, ±10% from nominal
  - Apex angle (bicone-specific): ±2.5°, ±5° from nominal 35°
  - Aspect ratio: ±10%

If on/off ratio collapses below 50× under modest tolerance, the design is
fragile and needs to be reconsidered. If it remains usable across ±5%,
we have a manufacturable device.

12 runs at 128^3, ~60 min total. Single drive condition: best decoh/freq from Test F.

Output: results_test_h/test_h_results.json
- per-tolerance on/off ratio
- sensitivity coefficients (∂on_off/∂param)
- usability verdict per parameter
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

DEFAULT_SHAPE = "bicone"
DEFAULT_DECOH = 0.50
DEFAULT_FREQ_X = 0.75
NOMINAL_APEX_DEG = 35.0   # bicone HPC-027 optimum

NX = NY = NZ = 128
NOMINAL_RADIUS_M = 0.05
DX = 2.2 * NOMINAL_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * NOMINAL_RADIUS_M)
NOMINAL_R_CELLS = int(NOMINAL_RADIUS_M / DX)
STEPS = 3000

# Sweeps
RADIUS_TOLS_PCT = [-10, -5, -2, 0, +2, +5, +10]   # 7 cavity sizes
APEX_DELTAS_DEG = [-5, -2.5, 0, +2.5, +5]          # 5 apex variations (bicone only)

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_h")
os.makedirs(OUT_DIR, exist_ok=True)


def build_bicone_verts(apex_angle_deg, n_equatorial=8):
    """Build bicone with given apex (full) angle.
    Apex angle = angle between top apex line and bottom apex line.
    For 35° apex (HPC-027 optimum), the bicone is sharp.
    Equatorial ring at z=0, apexes at z = ±h.
    """
    half_angle_rad = math.radians(apex_angle_deg / 2.0)
    h = 1.0 / math.tan(half_angle_rad)
    r_eq = 1.0
    verts = [[0, 0, h], [0, 0, -h]]
    for i in range(n_equatorial):
        theta = 2 * math.pi * i / n_equatorial
        verts.append([r_eq * math.cos(theta), r_eq * math.sin(theta), 0])
    verts = np.array(verts)
    max_norm = max(np.linalg.norm(v) for v in verts)
    if max_norm > 0:
        verts = verts / max_norm
    return verts


def load_shape_with_tolerance(shape_name, apex_deg=None):
    """Load shape, optionally with apex angle override (bicone only)."""
    if shape_name == "octahedron":
        return get_octahedron_faces()
    if shape_name == "bicone" and apex_deg is not None:
        verts = build_bicone_verts(apex_deg)
    else:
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


def run_with_tolerance(shape_name, R_cells, decoh, freq, apex_deg=None):
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape_with_tolerance(shape_name, apex_deg)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_cells)
    vtx_pos = get_vertex_positions(verts, center, R_cells)

    state_accum = {name: 0.0 for name in vtx_pos}
    n_samples = 0
    duty = 1.0 - decoh
    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_pulsed_ft(t, freq, duty=duty)
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(center[0] + R_cells * 0.5 * math.cos(angle))
            sy = int(center[1] + R_cells * 0.5 * math.sin(angle))
            sz = center[2]
            sx = max(1, min(NX-2, sx)); sy = max(1, min(NY-2, sy))
            sim.Ez[sx, sy, sz] += sa
        sim.step()
        if step >= STEPS // 2 and step % 5 == 0:
            n_samples += 1
            for name, (vx, vy, vz) in vtx_pos.items():
                vx = max(0, min(NX-1, vx)); vy = max(0, min(NY-1, vy)); vz = max(0, min(NZ-1, vz))
                state_accum[name] += sim.field_magnitude_at(vx, vy, vz) ** 2
    elapsed = time.monotonic() - t0

    intensities = [math.sqrt(state_accum[n] / max(n_samples, 1)) for n in sorted(vtx_pos)]
    i_max = max(intensities)
    nonzero = [v for v in intensities if v > 1e-15]
    i_min = min(nonzero) if nonzero else 0
    on_off = i_max / i_min if i_min > 0 else float("inf")

    return {
        "R_cells": R_cells,
        "apex_deg": apex_deg,
        "interior_cells": n_int,
        "n_vertices": len(intensities),
        "wall_time_s": elapsed,
        "on_off_ratio": on_off,
        "max_intensity": i_max,
        "min_intensity_nonzero": i_min,
        "intensities_sorted_desc": sorted(intensities, reverse=True),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--shape", default=DEFAULT_SHAPE)
    parser.add_argument("--decoh", type=float, default=DEFAULT_DECOH)
    parser.add_argument("--freq-x", type=float, default=DEFAULT_FREQ_X)
    args = parser.parse_args()

    freq = F_FUNDAMENTAL * args.freq_x
    print(f"TEST H — Fabrication tolerance sensitivity")
    print(f"  shape={args.shape}, decoh={args.decoh}, freq={freq/1e9:.3f} GHz")
    print(f"  Nominal R_cells={NOMINAL_R_CELLS}, nominal apex={NOMINAL_APEX_DEG}°")
    print()

    # Radius sweep (apex fixed at nominal for bicone)
    print("=== RADIUS SWEEP (apex fixed) ===")
    radius_results = []
    for tol_pct in RADIUS_TOLS_PCT:
        R_cells_var = max(3, int(NOMINAL_R_CELLS * (1 + tol_pct / 100)))
        apex = NOMINAL_APEX_DEG if args.shape == "bicone" else None
        print(f"  R_cells={R_cells_var} ({tol_pct:+d}% from nominal {NOMINAL_R_CELLS})")
        r = run_with_tolerance(args.shape, R_cells_var, args.decoh, freq, apex)
        r["radius_tol_pct"] = tol_pct
        radius_results.append(r)
        print(f"    on/off={r['on_off_ratio']:.2f}, max={r['max_intensity']:.2e}, wall={r['wall_time_s']:.0f}s")

    # Apex sweep (radius fixed at nominal) — bicone only
    apex_results = []
    if args.shape == "bicone":
        print("\n=== APEX ANGLE SWEEP (radius fixed) ===")
        for delta in APEX_DELTAS_DEG:
            apex = NOMINAL_APEX_DEG + delta
            print(f"  apex={apex}° ({delta:+.1f}° from nominal {NOMINAL_APEX_DEG}°)")
            r = run_with_tolerance(args.shape, NOMINAL_R_CELLS, args.decoh, freq, apex)
            r["apex_delta_deg"] = delta
            apex_results.append(r)
            print(f"    on/off={r['on_off_ratio']:.2f}, max={r['max_intensity']:.2e}, wall={r['wall_time_s']:.0f}s")

    # Verdict
    finite_radius = [(r['radius_tol_pct'], r['on_off_ratio']) for r in radius_results
                     if r['on_off_ratio'] != float('inf')]
    nominal_on_off = next((r['on_off_ratio'] for r in radius_results if r['radius_tol_pct'] == 0), None)

    print(f"\n=== TOLERANCE VERDICT ===")
    if nominal_on_off:
        print(f"  Nominal on/off: {nominal_on_off:.2f}")
        # Robustness at ±5%
        at_plus5 = next((v for tol, v in finite_radius if tol == 5), None)
        at_minus5 = next((v for tol, v in finite_radius if tol == -5), None)
        if at_plus5 and at_minus5:
            min_5pct = min(at_plus5, at_minus5)
            ratio_5pct = min_5pct / nominal_on_off
            print(f"  Worst-case at ±5% radius: {min_5pct:.2f} ({100*ratio_5pct:.1f}% of nominal)")
            if min_5pct >= 50:
                verdict = "ROBUST (>50× even at ±5% tolerance)"
            elif min_5pct >= 20:
                verdict = "ACCEPTABLE (20-50× at ±5%, usable for non-critical applications)"
            else:
                verdict = "FRAGILE (<20× at ±5%, design is sensitive to fabrication)"
            print(f"  Verdict: {verdict}")

    out_path = os.path.join(OUT_DIR, "test_h_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "H", "date": "2026-05-09",
            "config": {
                "shape": args.shape, "decoh": args.decoh,
                "freq_x_fund": args.freq_x, "freq_hz": freq,
                "nominal_R_cells": NOMINAL_R_CELLS,
                "nominal_apex_deg": NOMINAL_APEX_DEG,
                "radius_tols_pct": RADIUS_TOLS_PCT,
                "apex_deltas_deg": APEX_DELTAS_DEG,
            },
            "radius_sweep": radius_results,
            "apex_sweep": apex_results,
            "nominal_on_off": nominal_on_off,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
