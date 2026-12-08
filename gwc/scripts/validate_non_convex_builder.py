"""
T-16 validation harness — runs the five pre-registered checks V1-V5.

Usage: python3 validate_non_convex_builder.py
Output: prints results + writes stella_audit.npy + summary JSON.

Pre-registered in physics/non_convex_fdtd_builder.md.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(THIS_DIR))

# v1 builder for the convex sanity check
sys.path.insert(0, str(THIS_DIR.parent.parent.parent
                        / "data_archive" / "hetzner_scripts"))

from non_convex_cavity_builder import (  # noqa: E402
    _SimShim,
    build_polyhedral_cavity_nonconvex,
    build_stella_octangula_via_decomposition,
    stella_octangula_verts_and_faces,
)
from tpu_resim_engine import build_polyhedral_cavity, get_tetrahedron_faces  # noqa: E402


OUT_DIR = (
    THIS_DIR.parent
    / "data"
    / "analyses"
    / "non_convex_validation"
)
OUT_DIR.mkdir(parents=True, exist_ok=True)


def slice_ascii(mask3d, axis=2, idx=None, downsample=1, crop_to_bbox=True):
    """ASCII art mid-plane slice for quick eyeball check."""
    if idx is None:
        idx = mask3d.shape[axis] // 2
    if axis == 0:
        sl = mask3d[idx, :, :]
    elif axis == 1:
        sl = mask3d[:, idx, :]
    else:
        sl = mask3d[:, :, idx]
    if crop_to_bbox and sl.any():
        rows = np.where(sl.any(axis=1))[0]
        cols = np.where(sl.any(axis=0))[0]
        r0, r1 = max(rows.min() - 2, 0), min(rows.max() + 3, sl.shape[0])
        c0, c1 = max(cols.min() - 2, 0), min(cols.max() + 3, sl.shape[1])
        sl = sl[r0:r1, c0:c1]
    sl = sl[::downsample, ::downsample]
    lines = []
    for row in sl:
        lines.append("".join("#" if v else "." for v in row))
    return "\n".join(lines)


def run_validation():
    results = {}
    N = 64
    radius = 20
    wall = 2
    center = (N / 2.0, N / 2.0, N / 2.0)

    # ----- V1 — convex sanity check (tetrahedron) -----
    print("\n=== V1 — Convex sanity check (tetrahedron) ===")
    v_tet, f_tet = get_tetrahedron_faces()

    sim_a = _SimShim(N, N, N)
    inside_a, _, count_a = build_polyhedral_cavity_nonconvex(
        sim_a, v_tet, f_tet, center, radius, wall_cells=wall
    )

    sim_b = _SimShim(N, N, N)
    inside_b, _, count_b = build_polyhedral_cavity(
        sim_b, v_tet, f_tet, center, radius, wall_cells=wall
    )

    diff = abs(count_a - count_b) / max(count_b, 1)
    print(f"  ray-cast cells:    {count_a}")
    print(f"  v1 (half-space):   {count_b}")
    print(f"  relative diff:     {diff:.4%}  (pass <= 1%)")
    v1_pass = diff <= 0.01
    results["V1_convex_sanity"] = {
        "ray_cast_cells": int(count_a),
        "v1_cells": int(count_b),
        "rel_diff": float(diff),
        "pass": bool(v1_pass),
    }

    # ----- V2 — Stella vs convex hull -----
    print("\n=== V2 — Stella vs convex hull (cells_nonconvex < cells_hull) ===")
    verts_s, faces_s = stella_octangula_verts_and_faces(ext=1.0)

    sim_nc = _SimShim(N, N, N)
    inside_nc, wall_nc, count_nc = build_polyhedral_cavity_nonconvex(
        sim_nc, verts_s, faces_s, center, radius, wall_cells=wall
    )

    sim_hull = _SimShim(N, N, N)
    # v1 builder fed the same 14 vertices — should collapse to convex hull
    # (which is the cube, since the 8 stella verts are cube corners).
    inside_hull, _, count_hull = build_polyhedral_cavity(
        sim_hull, verts_s, faces_s, center, radius, wall_cells=wall
    )
    print(f"  non-convex stella: {count_nc} cells")
    print(f"  convex hull:       {count_hull} cells")
    print(f"  ratio nc/hull:     {count_nc / max(count_hull, 1):.4f}")
    v2_pass = count_nc < count_hull
    results["V2_stella_vs_hull"] = {
        "nonconvex_cells": int(count_nc),
        "hull_cells": int(count_hull),
        "ratio": float(count_nc / max(count_hull, 1)),
        "pass": bool(v2_pass),
    }

    # ----- V3 — Ray-cast vs convex-decomposition cross-check -----
    print("\n=== V3 — Ray-cast vs convex-decomposition (Option A vs C) ===")
    sim_dec = _SimShim(N, N, N)
    inside_dec, _, count_dec = build_stella_octangula_via_decomposition(
        sim_dec, center, radius, wall_cells=wall, ext=1.0
    )
    agree = (inside_nc == inside_dec).sum()
    total = inside_nc.size
    agree_pct = agree / total
    sym_diff = int(np.logical_xor(inside_nc, inside_dec).sum())
    print(f"  agreement:         {agree_pct:.4%}  ({agree}/{total})")
    print(f"  sym-diff cells:    {sym_diff}")
    print(f"  decomp cells:      {count_dec}")
    print(f"  ray-cast cells:    {count_nc}")
    v3_pass = agree_pct >= 0.99
    results["V3_cross_check"] = {
        "agree_fraction": float(agree_pct),
        "sym_diff_cells": int(sym_diff),
        "ray_cast_cells": int(count_nc),
        "decomp_cells": int(count_dec),
        "pass": bool(v3_pass),
    }

    # ----- V4 — Audit geometry rendering -----
    print("\n=== V4 — Audit geometry slices ===")
    # Pick a z slice off the geometric center plane (stella has a measure-
    # zero zero-thickness cross-section exactly at z=Nz/2 because both
    # tetrahedra share a face plane through the cube center). Use Nz/2 + 1.
    z_pick = N // 2 + 1
    print(f"  z = {z_pick} slice:")
    ascii_z = slice_ascii(inside_nc, axis=2, idx=z_pick, downsample=1,
                          crop_to_bbox=True)
    print(ascii_z)
    print(f"\n  y = {z_pick} slice:")
    ascii_y = slice_ascii(inside_nc, axis=1, idx=z_pick, downsample=1,
                          crop_to_bbox=True)
    print(ascii_y)

    # Save the mask
    audit_path = OUT_DIR / "stella_audit.npy"
    np.save(audit_path, inside_nc)
    print(f"\n  saved: {audit_path}")

    # Also save convex-hull mask for direct comparison
    hull_path = OUT_DIR / "stella_audit_convex_hull.npy"
    np.save(hull_path, inside_hull)
    decomp_path = OUT_DIR / "stella_audit_decomposition.npy"
    np.save(decomp_path, inside_dec)
    print(f"  saved: {hull_path}")
    print(f"  saved: {decomp_path}")
    results["V4_audit"] = {
        "saved_to": str(audit_path),
        "hull_path": str(hull_path),
        "decomp_path": str(decomp_path),
        "midplane_z_str": ascii_z,
    }

    # ----- V5 — Bounding box -----
    print("\n=== V5 — Bounding box check ===")
    # Stella verts are cube corners at (+/-1, +/-1, +/-1); max norm = sqrt(3).
    # After normalize-to-max-norm-1 + scale by radius_cells, cube corners sit
    # at distance radius_cells from origin along the (1,1,1)/sqrt(3) diagonal.
    # Each Cartesian coordinate of an outer corner is radius_cells/sqrt(3).
    # So the cube bounding box has side 2*radius_cells/sqrt(3).
    expected = 2.0 * radius / np.sqrt(3.0)
    idxs = np.argwhere(inside_nc)
    bbox_min = idxs.min(axis=0)
    bbox_max = idxs.max(axis=0)
    bbox_dim = bbox_max - bbox_min + 1
    bbox_diffs = np.abs(bbox_dim - expected)
    v5_pass = bool((bbox_diffs <= wall + 2).all())
    print(f"  bbox dims:         {bbox_dim.tolist()}")
    print(f"  expected (cube):   {expected:.2f}")
    print(f"  diffs:             {bbox_diffs.tolist()}")
    print(f"  pass (<= wall+2):  {v5_pass}")
    results["V5_bbox"] = {
        "bbox_dim": bbox_dim.tolist(),
        "expected": float(expected),
        "diffs": bbox_diffs.tolist(),
        "pass": v5_pass,
    }

    # Summary
    all_pass = all(v.get("pass", False) for v in results.values()
                   if isinstance(v, dict) and "pass" in v)
    print("\n=== SUMMARY ===")
    for k, v in results.items():
        if isinstance(v, dict) and "pass" in v:
            print(f"  {k}: {'PASS' if v['pass'] else 'FAIL'}")
    print(f"  OVERALL: {'PASS' if all_pass else 'FAIL'}")

    summary_path = OUT_DIR / "validation_summary.json"
    with open(summary_path, "w") as fh:
        json.dump(results, fh, indent=2)
    print(f"  summary written: {summary_path}")
    return results, all_pass


if __name__ == "__main__":
    results, ok = run_validation()
    sys.exit(0 if ok else 1)
