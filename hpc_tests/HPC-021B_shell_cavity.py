#!/usr/bin/env python3
"""
HPC-021B: Dimensional Shell Cavity Test — Concentric Polytope Architecture
==========================================================================
Date: 2026-03-25
Test description: HPC-021B_test_description.txt (pre-registered)

Novel architecture: outer polytope shell + crystal lattice between shells +
inner polytope cavity (same shape, smaller). The inner cavity is the compute
space; its vertices are exit gates.

Signal path:
  1. INJECTION at outer surface (3 sources, 120 deg)
  2. FILTERING through crystal lattice in the shell gap
  3. MIXING in inner open cavity (resonant medium)
  4. READOUT at inner cavity vertices (dimensional decomposition)

Configurations (12 total):
  C01-C03: 6D/4D/5D shell, ratio 0.5, single f0
  C04-C06: 6D/4D/5D shell, ratio 0.5, 3-freq (1:3/2:2)
  C07-C09: 6D/4D/5D shell, ratio 0.618, single f0
  C10-C12: 6D/4D/5D control (no inner cavity, full lattice = HPC-020 replicas)

Uses PhononicFDTD3D engine (real acoustic physics).

Usage:
    python3 HPC-021B_shell_cavity.py                     # Quick (128^3, 15K steps)
    python3 HPC-021B_shell_cavity.py --grid 200 --steps 30000  # Production
    python3 HPC-021B_shell_cavity.py --config C01        # Single config
"""

import argparse
import json
import math
import os
import sys
import time as time_mod
from datetime import datetime
from pathlib import Path

import numpy as np

# Add engine paths
_script_dir = Path(__file__).parent.resolve()
_reg_dir = _script_dir.parent.parent / "resonant_energy_generator"
sys.path.insert(0, str(_reg_dir))
sys.path.insert(0, str(_reg_dir / "lattice_sim"))

from lattice_sim.engine3d import PhononicFDTD3D
from lattice_sim.engine import CWSource, PulsedSource, PulsedHarmonicSource

RESULTS_DIR = _script_dir / "results_hpc021b"
RESULTS_DIR.mkdir(exist_ok=True)

PHI = (1 + math.sqrt(5)) / 2
SQRT2 = math.sqrt(2)
SQRT3 = math.sqrt(3)


# ==============================================================================
# POLYTOPE PROJECTIONS -> 3D ENCLOSURE VERTICES
# ==============================================================================

def get_24cell_hull_vertices():
    """24-cell projected to 3D via drop-w.
    Convex hull = cuboctahedron (14 faces: 8 tri + 6 square)."""
    verts = []
    # Shell 1: cube corners (from half-integer 4D vertices with w=+/-0.5)
    for sx in [-0.5, 0.5]:
        for sy in [-0.5, 0.5]:
            for sz in [-0.5, 0.5]:
                verts.append([sx, sy, sz])
    # Shell 2: octahedron corners (from axis-aligned 4D vertices with w=0)
    for axis in range(3):
        for sign in [-1.0, 1.0]:
            v = [0.0, 0.0, 0.0]
            v[axis] = sign * 1.0
            verts.append(v)
    return np.array(verts)


def get_5simplex_hull_vertices():
    """5-simplex (6 vertices) projected to 3D.
    Projection preserves the 3-pair structure -> trigonal antiprism.
    Two staggered equilateral triangles = A7 unit cell geometry."""
    verts = []
    h = 0.5  # Half-height of antiprism
    r = 1.0  # Equatorial radius

    # Upper triangle: 3 vertices at z=+h, 120 deg apart
    for k in range(3):
        angle = 2 * math.pi * k / 3
        verts.append([r * math.cos(angle), r * math.sin(angle), h])

    # Lower triangle: 3 vertices at z=-h, rotated 60 deg
    for k in range(3):
        angle = 2 * math.pi * k / 3 + math.pi / 3  # 60 deg offset
        verts.append([r * math.cos(angle), r * math.sin(angle), -h])

    return np.array(verts)


def get_6orthoplex_hull_vertices():
    """6-orthoplex (12 vertices) projected to 3D via icosahedral mapping.
    Maps 6 antipodal pairs to 6 axes of an icosahedron -> icosahedral hull.
    {5} becomes structural at 6D; icosahedron IS the {5}-symmetric 3D shape."""
    verts = []

    # Top and bottom poles
    verts.append([0.0, 0.0, 1.0])
    verts.append([0.0, 0.0, -1.0])

    # Upper ring of 5 vertices
    theta_upper = math.atan(0.5)  # ~26.57 deg
    z_u = math.sin(theta_upper)
    r_u = math.cos(theta_upper)
    for k in range(5):
        angle = 2 * math.pi * k / 5
        verts.append([r_u * math.cos(angle), r_u * math.sin(angle), z_u])

    # Lower ring of 5 vertices (rotated 36 deg = pi/5)
    z_l = -z_u
    for k in range(5):
        angle = 2 * math.pi * k / 5 + math.pi / 5
        verts.append([r_u * math.cos(angle), r_u * math.sin(angle), z_l])

    return np.array(verts)


# ==============================================================================
# CONVEX HULL UTILITIES
# ==============================================================================

def _point_in_convex_hull_approx(point, hull_verts, normals, offsets):
    """Check if point is inside convex hull using precomputed half-planes."""
    for n, d in zip(normals, offsets):
        if np.dot(point, n) > d + 1e-10:
            return False
    return True


def _compute_hull_planes(hull_verts):
    """Compute face normals and offsets for a convex hull.
    Uses scipy ConvexHull if available, otherwise brute-force for small vertex sets."""
    try:
        from scipy.spatial import ConvexHull
        hull = ConvexHull(hull_verts)
        normals = hull.equations[:, :3]
        offsets = -hull.equations[:, 3]
        return normals, offsets
    except ImportError:
        # Fallback: centroid-based approach
        centroid = hull_verts.mean(axis=0)
        normals = []
        offsets = []
        n = len(hull_verts)
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    v0, v1, v2 = hull_verts[i], hull_verts[j], hull_verts[k]
                    normal = np.cross(v1 - v0, v2 - v0)
                    norm = np.linalg.norm(normal)
                    if norm < 1e-10:
                        continue
                    normal = normal / norm
                    d = np.dot(normal, v0)
                    if np.dot(normal, centroid) > d:
                        normal = -normal
                        d = -d
                    is_face = True
                    for m in range(n):
                        if m in (i, j, k):
                            continue
                        if np.dot(normal, hull_verts[m]) > d + 1e-8:
                            is_face = False
                            break
                    if is_face:
                        normals.append(normal)
                        offsets.append(d)
        return np.array(normals), np.array(offsets)


def build_enclosure_mask(N, hull_verts, cavity_radius_frac=0.35):
    """Build boolean mask for the convex hull of projected polytope vertices.
    Vectorized numpy implementation for 128^3 grids."""
    center = N // 2
    R = cavity_radius_frac * N

    # Normalize hull vertices to unit sphere
    max_r = np.max(np.linalg.norm(hull_verts, axis=1))
    hull_norm = hull_verts / max_r

    # Compute hull face equations
    normals, offsets = _compute_hull_planes(hull_norm)

    # Vectorized coordinate arrays
    coords = np.mgrid[0:N, 0:N, 0:N].astype(np.float64)
    coords[0] = (coords[0] - center) / R
    coords[1] = (coords[1] - center) / R
    coords[2] = (coords[2] - center) / R

    # Check all points against all face planes
    pts_flat = coords.reshape(3, -1).T  # (N^3, 3)
    dots = pts_flat @ normals.T  # (N^3, n_faces)
    inside = np.all(dots <= offsets[np.newaxis, :] + 1e-10, axis=1)
    mask = inside.reshape(N, N, N)

    return mask, hull_norm


# ==============================================================================
# CRYSTAL LATTICE GENERATORS
# ==============================================================================

def generate_bcc_lattice(enclosure_radius, spacing_factor=4):
    """Generate BCC lattice points within a sphere of given radius.
    Coordination 8 = 2^3 (pure {2,3})."""
    a = 1.0 / spacing_factor
    points = []
    n_cells = spacing_factor + 1
    for ix in range(-n_cells, n_cells + 1):
        for iy in range(-n_cells, n_cells + 1):
            for iz in range(-n_cells, n_cells + 1):
                p = np.array([ix * a, iy * a, iz * a])
                if np.linalg.norm(p) <= 1.0:
                    points.append(p)
                p_bcc = np.array([(ix + 0.5) * a, (iy + 0.5) * a, (iz + 0.5) * a])
                if np.linalg.norm(p_bcc) <= 1.0:
                    points.append(p_bcc)
    return np.array(points) if points else np.empty((0, 3))


def generate_a7_lattice(enclosure_radius, spacing_factor=3):
    """Generate A7 rhombohedral (puckered bilayer) lattice points.
    Coordination 6 = 2 x 3. Two interleaved triangular sublattices."""
    a = 1.0 / spacing_factor
    pucker = 0.15
    points = []
    n_cells = int(spacing_factor) + 2

    for ix in range(-n_cells, n_cells + 1):
        for iy in range(-n_cells, n_cells + 1):
            for layer in range(2):
                x = ix * a + (iy * 0.5 * a if layer == 0 else (iy + 0.5) * 0.5 * a)
                y = iy * a * SQRT3 / 2
                z = pucker if layer == 0 else -pucker
                if layer == 1:
                    x += a / 3.0
                    y += a * SQRT3 / 6.0
                p = np.array([x, y, z])
                if np.linalg.norm(p) <= 1.0:
                    points.append(p)

    # Stack bilayers vertically
    all_points = []
    n_bilayers = int(1.0 / (2 * pucker)) + 1
    for bl in range(-n_bilayers, n_bilayers + 1):
        z_offset = bl * 2 * pucker * 2.0
        for p in points:
            p_shifted = p.copy()
            p_shifted[2] += z_offset
            if np.linalg.norm(p_shifted) <= 1.0:
                all_points.append(p_shifted)

    if all_points:
        all_points = np.array(all_points)
        _, idx = np.unique(np.round(all_points, 3), axis=0, return_index=True)
        all_points = all_points[idx]

    return np.array(all_points) if len(all_points) > 0 else np.empty((0, 3))


def generate_fcc_lattice(enclosure_radius, spacing_factor=4):
    """Generate FCC lattice points within a sphere of given radius.
    Coordination 12 = 2^2 x 3."""
    a = 1.0 / spacing_factor
    points = []
    n_cells = spacing_factor + 1
    for ix in range(-n_cells, n_cells + 1):
        for iy in range(-n_cells, n_cells + 1):
            for iz in range(-n_cells, n_cells + 1):
                p = np.array([ix * a, iy * a, iz * a])
                if np.linalg.norm(p) <= 1.0:
                    points.append(p)
                for face in [(0.5, 0.5, 0), (0.5, 0, 0.5), (0, 0.5, 0.5)]:
                    p_fcc = np.array([(ix + face[0]) * a,
                                      (iy + face[1]) * a,
                                      (iz + face[2]) * a])
                    if np.linalg.norm(p_fcc) <= 1.0:
                        points.append(p_fcc)
    return np.array(points) if points else np.empty((0, 3))


# ==============================================================================
# SOURCE PLACEMENT: 3 x 120 deg ON EQUATORIAL PLANE
# ==============================================================================

def get_source_positions_120(hull_norm):
    """Find 3 source positions at 120 deg on the enclosure's equatorial plane.
    Returns list of 3 normalized positions (on the hull surface)."""
    hull_normals, hull_offsets = _compute_hull_planes(hull_norm)

    source_positions = []
    for k in range(3):
        angle = 2 * math.pi * k / 3
        direction = np.array([math.cos(angle), math.sin(angle), 0.0])

        r_max = 0.0
        for r in np.linspace(0, 1.5, 300):
            pt = direction * r
            if _point_in_convex_hull_approx(pt, hull_norm,
                                            hull_normals, hull_offsets):
                r_max = r
            elif r_max > 0:
                break

        # Place source at 90% of max radius (inside the wall)
        source_positions.append(direction * r_max * 0.90)

    return source_positions


# ==============================================================================
# MATERIAL BUILDER: CONCENTRIC SHELL + LATTICE + INNER CAVITY
# ==============================================================================

def build_shell_cavity_materials(N, dx, geometry_name, inner_ratio,
                                  cavity_radius_frac=0.35):
    """Build rho and K arrays for the concentric polytope shell architecture.

    Architecture:
      - OUTER SHELL: polytope hull (rigid boundary)
      - SHELL GAP: crystal lattice between outer and inner hulls
      - INNER CAVITY: same polytope, scaled by inner_ratio (open, resonant)

    If inner_ratio is None or 0, builds full-lattice (no inner cavity) for controls.

    Returns: rho, K, outer_mask, inner_mask, lattice_info dict
    """
    center = N // 2
    R = cavity_radius_frac * N
    has_inner = inner_ratio is not None and inner_ratio > 0

    # Get enclosure geometry
    if geometry_name == "6D":
        hull_verts = get_6orthoplex_hull_vertices()
        lattice_points = generate_fcc_lattice(1.0, spacing_factor=4)
        lattice_name = "FCC"
        coord_num = 12
    elif geometry_name == "4D":
        hull_verts = get_24cell_hull_vertices()
        lattice_points = generate_bcc_lattice(1.0, spacing_factor=4)
        lattice_name = "BCC"
        coord_num = 8
    elif geometry_name == "5D":
        hull_verts = get_5simplex_hull_vertices()
        lattice_points = generate_a7_lattice(1.0, spacing_factor=3)
        lattice_name = "A7"
        coord_num = 6
    else:
        raise ValueError(f"Unknown geometry: {geometry_name}")

    # Build OUTER enclosure mask
    print(f"  Building {geometry_name} outer enclosure "
          f"({hull_verts.shape[0]} vertices)...")
    outer_mask, hull_norm = build_enclosure_mask(N, hull_verts, cavity_radius_frac)

    # Build INNER cavity mask (same shape, scaled)
    inner_mask = np.zeros((N, N, N), dtype=bool)
    inner_hull_norm = None
    if has_inner:
        # Inner hull = same vertices * inner_ratio
        inner_hull_verts = hull_verts * inner_ratio
        print(f"  Building {geometry_name} inner cavity "
              f"(ratio={inner_ratio}, {inner_hull_verts.shape[0]} vertices)...")
        inner_mask, inner_hull_norm = build_enclosure_mask(
            N, inner_hull_verts, cavity_radius_frac)

    # Start with rigid walls everywhere (outside enclosure)
    rho = np.full((N, N, N), 10.0, dtype=np.float64)
    K = np.full((N, N, N), 100.0, dtype=np.float64)

    # Inside outer enclosure: resonant medium (base layer)
    rho[outer_mask] = 1.0
    K[outer_mask] = 1.0

    # Compute hull planes for lattice point filtering
    hull_normals, hull_offsets = _compute_hull_planes(hull_norm)
    if has_inner and inner_hull_norm is not None:
        inner_normals, inner_offsets = _compute_hull_planes(inner_hull_norm)

    # Place crystal lattice scatterers in the SHELL GAP only
    rod_radius = 0.04
    rod_radius_cells = max(1, int(rod_radius * R))
    n_lattice_placed = 0
    n_lattice_in_gap = 0

    for lp in lattice_points:
        # Must be inside outer hull
        if not _point_in_convex_hull_approx(lp, hull_norm,
                                            hull_normals, hull_offsets):
            continue

        # If shell architecture: must NOT be inside inner hull
        if has_inner and inner_hull_norm is not None:
            if _point_in_convex_hull_approx(lp, inner_hull_norm,
                                            inner_normals, inner_offsets):
                continue

        n_lattice_in_gap += 1

        # Convert to grid coordinates
        gi = int(center + lp[0] * R)
        gj = int(center + lp[1] * R)
        gk = int(center + lp[2] * R)

        # For control configs (no inner cavity): skip center region for observation
        if not has_inner:
            if (abs(gi - center) <= 2 and abs(gj - center) <= 2
                    and abs(gk - center) <= 2):
                continue

        # Place spherical scatterer
        for di in range(-rod_radius_cells, rod_radius_cells + 1):
            for dj in range(-rod_radius_cells, rod_radius_cells + 1):
                for dk in range(-rod_radius_cells, rod_radius_cells + 1):
                    if di*di + dj*dj + dk*dk <= rod_radius_cells * rod_radius_cells:
                        ii, jj, kk = gi + di, gj + dj, gk + dk
                        if 0 <= ii < N and 0 <= jj < N and 0 <= kk < N:
                            if outer_mask[ii, jj, kk]:
                                # Only place in gap (not inside inner cavity)
                                if has_inner and inner_mask[ii, jj, kk]:
                                    continue
                                rho[ii, jj, kk] = 15.0
                                K[ii, jj, kk] = 15.0
                                n_lattice_placed += 1

    # Inner cavity is guaranteed open (resonant medium, no scatterers)
    # It was set to rho=1, K=1 when we set outer_mask, and scatterers
    # were excluded from inner_mask cells above.

    n_outer = outer_mask.sum()
    n_inner = inner_mask.sum() if has_inner else 0
    n_gap = n_outer - n_inner
    n_total = N ** 3
    print(f"  Outer enclosure: {n_outer:,} cells ({100*n_outer/n_total:.1f}%)")
    if has_inner:
        print(f"  Inner cavity: {n_inner:,} cells ({100*n_inner/n_total:.1f}%)")
        print(f"  Shell gap: {n_gap:,} cells ({100*n_gap/n_total:.1f}%)")
    print(f"  {lattice_name} lattice: {len(lattice_points)} generated, "
          f"{n_lattice_in_gap} in gap, {n_lattice_placed:,} scatterer cells")

    lattice_info = {
        "geometry": geometry_name,
        "lattice": lattice_name,
        "coordination": coord_num,
        "hull_vertices": hull_verts.shape[0],
        "inner_ratio": inner_ratio if has_inner else None,
        "has_inner_cavity": has_inner,
        "lattice_points_total": len(lattice_points),
        "lattice_points_in_gap": n_lattice_in_gap,
        "scatterer_cells": n_lattice_placed,
        "outer_cells": int(n_outer),
        "inner_cells": int(n_inner),
        "gap_cells": int(n_gap),
    }

    return rho, K, outer_mask, inner_mask, hull_norm, inner_hull_norm, lattice_info


# ==============================================================================
# DETECTOR PLACEMENT
# ==============================================================================

def get_inner_vertex_positions(geometry_name, inner_ratio):
    """Get the inner cavity vertex positions (normalized to outer hull).
    These are the exit gates."""
    if geometry_name == "6D":
        verts = get_6orthoplex_hull_vertices()
    elif geometry_name == "4D":
        verts = get_24cell_hull_vertices()
    elif geometry_name == "5D":
        verts = get_5simplex_hull_vertices()
    else:
        raise ValueError(f"Unknown geometry: {geometry_name}")

    max_r = np.max(np.linalg.norm(verts, axis=1))
    verts_norm = verts / max_r  # Normalize to unit sphere
    inner_verts = verts_norm * inner_ratio  # Scale to inner cavity

    return inner_verts


def get_shell_detector_positions(geometry_name, inner_ratio, source_positions):
    """Detector positions for shell configurations.

    INNER CAVITY:
      - All vertices of the inner polytope (exit gates)
      - Inner cavity center (0, 0, 0)
      - 3 mid-cavity points (midway between inner wall and center)

    OUTER/LATTICE:
      - 3 source-adjacent points (just inside outer wall)
      - 3 lattice-midpoint detectors (halfway between outer and inner walls)
    """
    detectors = []

    # 1. Inner cavity center
    detectors.append(([0.0, 0.0, 0.0], "inner_center"))

    # 2. All inner vertices (exit gates)
    inner_verts = get_inner_vertex_positions(geometry_name, inner_ratio)
    for vi, v in enumerate(inner_verts):
        detectors.append((v.tolist(), f"inner_v{vi:02d}"))

    # 3. Three mid-cavity points (midway between inner wall and center)
    #    at 120 deg on equatorial plane, at inner_ratio * 0.5 radius
    mid_r = inner_ratio * 0.5
    for k in range(3):
        angle = 2 * math.pi * k / 3
        pos = [mid_r * math.cos(angle), mid_r * math.sin(angle), 0.0]
        detectors.append((pos, f"mid_cav_{k}"))

    # 4. Three source-adjacent points (just inside outer wall)
    for i, sp in enumerate(source_positions):
        direction = sp / (np.linalg.norm(sp) + 1e-10)
        det_pos = sp - direction * 0.15  # Slightly inward
        detectors.append((det_pos.tolist(), f"src_adj_{i}"))

    # 5. Three lattice-midpoint detectors (halfway between outer and inner walls)
    #    On equatorial plane at 120 deg, at radius = (1 + inner_ratio) / 2
    lat_mid_r = (0.9 + inner_ratio) / 2  # Midway between source pos and inner wall
    for k in range(3):
        angle = 2 * math.pi * k / 3
        pos = [lat_mid_r * math.cos(angle), lat_mid_r * math.sin(angle), 0.0]
        detectors.append((pos, f"lat_mid_{k}"))

    return detectors


def get_control_detector_positions(source_positions):
    """Detector positions for control configs (no inner cavity).
    Same as HPC-020: center + 6 face + 8 diagonal + 3 source-adjacent = 18."""
    detectors = []

    # 1. Center
    detectors.append(([0.0, 0.0, 0.0], "center"))

    # 2. Six face midpoints
    for axis in range(3):
        for sign in [1, -1]:
            v = [0.0, 0.0, 0.0]
            v[axis] = sign * 0.7
            label = f"face_{'xyz'[axis]}{'+' if sign > 0 else '-'}"
            detectors.append((v, label))

    # 3. Eight body-diagonal midpoints
    for sx in [1, -1]:
        for sy in [1, -1]:
            for sz in [1, -1]:
                detectors.append(
                    ([sx * 0.35, sy * 0.35, sz * 0.35],
                     f"diag_{'+' if sx > 0 else '-'}"
                     f"{'+' if sy > 0 else '-'}"
                     f"{'+' if sz > 0 else '-'}"))

    # 4. Source-adjacent
    for i, sp in enumerate(source_positions):
        direction = sp / (np.linalg.norm(sp) + 1e-10)
        det_pos = sp - direction * 0.15
        detectors.append((det_pos.tolist(), f"src_adj_{i}"))

    return detectors


# ==============================================================================
# CONFIGURATION DEFINITIONS
# ==============================================================================

def get_configs():
    """Define all 12 test configurations."""
    configs = {}

    # --- Ratio 0.5 configs ---
    configs["C01"] = {
        "geometry": "6D", "inner_ratio": 0.5, "drive": "single",
        "desc": "6D (ico + FCC) shell r=0.5, single f0",
    }
    configs["C02"] = {
        "geometry": "4D", "inner_ratio": 0.5, "drive": "single",
        "desc": "4D (cubo + BCC) shell r=0.5, single f0",
    }
    configs["C03"] = {
        "geometry": "5D", "inner_ratio": 0.5, "drive": "single",
        "desc": "5D (anti + A7) shell r=0.5, single f0",
    }
    configs["C04"] = {
        "geometry": "6D", "inner_ratio": 0.5, "drive": "three_freq",
        "desc": "6D (ico + FCC) shell r=0.5, 3-freq pulsed",
    }
    configs["C05"] = {
        "geometry": "4D", "inner_ratio": 0.5, "drive": "three_freq",
        "desc": "4D (cubo + BCC) shell r=0.5, 3-freq pulsed",
    }
    configs["C06"] = {
        "geometry": "5D", "inner_ratio": 0.5, "drive": "three_freq",
        "desc": "5D (anti + A7) shell r=0.5, 3-freq pulsed",
    }

    # --- Ratio 0.618 configs ---
    configs["C07"] = {
        "geometry": "6D", "inner_ratio": 0.618, "drive": "single",
        "desc": "6D (ico + FCC) shell r=0.618, single f0",
    }
    configs["C08"] = {
        "geometry": "4D", "inner_ratio": 0.618, "drive": "single",
        "desc": "4D (cubo + BCC) shell r=0.618, single f0",
    }
    configs["C09"] = {
        "geometry": "5D", "inner_ratio": 0.618, "drive": "single",
        "desc": "5D (anti + A7) shell r=0.618, single f0",
    }

    # --- Control configs (no inner cavity, full lattice) ---
    configs["C10"] = {
        "geometry": "6D", "inner_ratio": None, "drive": "single",
        "desc": "6D (ico + FCC) CONTROL full lattice, single f0 (= HPC-020 C05)",
    }
    configs["C11"] = {
        "geometry": "4D", "inner_ratio": None, "drive": "single",
        "desc": "4D (cubo + BCC) CONTROL full lattice, single f0 (= HPC-020 C01)",
    }
    configs["C12"] = {
        "geometry": "5D", "inner_ratio": None, "drive": "single",
        "desc": "5D (anti + A7) CONTROL full lattice, single f0 (= HPC-020 C03)",
    }

    return configs


# ==============================================================================
# ENGINE SETUP AND RUN
# ==============================================================================

def run_config(config_name, config, N=128, n_steps=15000):
    """Run a single configuration."""
    print(f"\n{'='*70}")
    print(f"  CONFIG {config_name}: {config['desc']}")
    print(f"  Grid: {N}^3, Steps: {n_steps}")
    print(f"{'='*70}")

    dx = 1.0 / N
    cavity_frac = 0.35

    geometry = config["geometry"]
    inner_ratio = config.get("inner_ratio")
    has_inner = inner_ratio is not None and inner_ratio > 0

    # Build materials
    rho, K, outer_mask, inner_mask, hull_norm, inner_hull_norm, lattice_info = \
        build_shell_cavity_materials(N, dx, geometry, inner_ratio, cavity_frac)

    # Create engine
    engine = PhononicFDTD3D(
        nx=N, ny=N, nz=N, dx=dx,
        rho=rho, bulk_mod=K,
        pml_width=15,
    )

    center = N // 2
    R = cavity_frac * N

    # Fundamental frequency of outer cavity
    c_sound = 1.0
    L_cavity = 2 * R * dx
    f0 = c_sound / (2 * L_cavity)

    print(f"  Cavity radius: {R:.0f} cells, L={L_cavity:.4f}, f0={f0:.2f}")
    if has_inner:
        inner_R = inner_ratio * R
        L_inner = 2 * inner_R * dx
        f_inner = c_sound / (2 * L_inner)
        print(f"  Inner cavity: R={inner_R:.0f} cells, L={L_inner:.4f}, "
              f"f_inner={f_inner:.2f}")

    # --- Place 3 sources at 120 deg on OUTER surface ---
    source_positions = get_source_positions_120(hull_norm)

    def pos_to_grid(pos_norm):
        """Convert normalized position to grid index."""
        return [int(center + p * R) for p in pos_norm]

    n_sources = 0
    for i, spos in enumerate(source_positions):
        gpos = pos_to_grid(spos)
        gpos = [max(1, min(g, N - 2)) for g in gpos]

        if config["drive"] == "single":
            wf = PulsedSource(freq=f0, t_ratio=0.3)
        else:
            # Three frequencies: 1 : 3/2 : 2 (all {2,3} products)
            freq_ratios = [1.0, 3.0 / 2.0, 2.0]
            freq = f0 * freq_ratios[i]
            wf = PulsedSource(freq=freq, t_ratio=0.3)

        engine.add_source(gpos[0], gpos[1], gpos[2],
                         waveform=wf, amplitude=1.0)
        n_sources += 1

    print(f"  Sources placed: {n_sources} at 120 deg separation")
    for i, sp in enumerate(source_positions):
        gp = pos_to_grid(sp)
        if config["drive"] == "three_freq":
            freq_ratios = [1.0, 3.0 / 2.0, 2.0]
            print(f"    Source {i}: grid ({gp[0]},{gp[1]},{gp[2]}), "
                  f"freq={f0 * freq_ratios[i]:.2f} ({freq_ratios[i]:.3f}*f0)")
        else:
            print(f"    Source {i}: grid ({gp[0]},{gp[1]},{gp[2]}), freq={f0:.2f}")

    # --- Place detectors ---
    if has_inner:
        det_positions = get_shell_detector_positions(
            geometry, inner_ratio, source_positions)
    else:
        det_positions = get_control_detector_positions(source_positions)

    for pos_norm, label in det_positions:
        if isinstance(pos_norm, list):
            pos = pos_norm
        else:
            pos = pos_norm.tolist()
        gpos = pos_to_grid(pos)
        gpos = [max(1, min(g, N - 2)) for g in gpos]
        engine.add_detector(gpos[0], gpos[1], gpos[2], label=label)

    print(f"  Detectors placed: {len(det_positions)}")

    # --- Run simulation ---
    t_start = time_mod.monotonic()

    for step in range(n_steps):
        engine.step()

        if step > 0 and step % (n_steps // 10) == 0:
            pct = 100 * step / n_steps
            elapsed = time_mod.monotonic() - t_start
            p_max = float(np.max(np.abs(engine.p)))
            ci, cj, ck = center, center, center
            p_center = float(engine.p[ci, cj, ck])
            print(f"    {pct:.0f}% (step {step}, p_max={p_max:.4e}, "
                  f"p_center={p_center:.4e}, {elapsed:.1f}s)")

    elapsed = time_mod.monotonic() - t_start
    print(f"  Complete: {elapsed:.1f}s ({elapsed/60:.1f} min)")

    # --- Collect results ---
    result = collect_results(engine, config_name, config, f0, elapsed,
                            lattice_info, source_positions)

    return result


# ==============================================================================
# RESULTS COLLECTION AND ANALYSIS
# ==============================================================================

def collect_results(engine, config_name, config, f0, elapsed,
                   lattice_info, source_positions):
    """Collect and analyze detector data for shell cavity architecture."""
    has_inner = (config.get("inner_ratio") is not None
                 and config.get("inner_ratio", 0) > 0)

    result = {
        "config": config_name,
        "description": config["desc"],
        "geometry": config["geometry"],
        "inner_ratio": config.get("inner_ratio"),
        "drive": config["drive"],
        "has_inner_cavity": has_inner,
        "elapsed_seconds": round(elapsed, 2),
        "f0": f0,
        "lattice_info": lattice_info,
        "source_positions": [sp.tolist() for sp in source_positions],
        "detectors": {},
    }

    inner_vertex_data = []
    all_coherences = []
    all_peak_freqs = []

    for det in engine.detectors:
        ts = np.array(det.history)
        if len(ts) < 10:
            continue

        # FFT analysis
        dt = engine.dt
        n_samples = len(ts)
        freqs = np.fft.rfftfreq(n_samples, d=dt)
        spectrum = np.abs(np.fft.rfft(ts))

        spec_max = spectrum.max()
        spec_norm = spectrum / spec_max if spec_max > 0 else spectrum

        # Find peaks (above 10% of max and local maxima)
        peaks = []
        for i in range(1, len(spec_norm) - 1):
            if (spec_norm[i] > spec_norm[i-1] and
                spec_norm[i] > spec_norm[i+1] and
                    spec_norm[i] > 0.1):
                peaks.append({
                    "freq": float(freqs[i]),
                    "freq_ratio": float(freqs[i] / f0) if f0 > 0 else 0,
                    "magnitude": float(spec_norm[i]),
                    "magnitude_dB": float(20 * np.log10(spec_norm[i] + 1e-30)),
                })

        # Spectral centroid
        if spectrum.sum() > 0:
            spectral_centroid = float(np.sum(freqs * spectrum) / np.sum(spectrum))
        else:
            spectral_centroid = 0.0

        # Coherence: autocorrelation at lag=1
        if np.std(ts) > 1e-20:
            autocorr = float(np.corrcoef(ts[:-1], ts[1:])[0, 1])
        else:
            autocorr = 0.0

        # Energy metrics
        rms_pressure = float(np.sqrt(np.mean(ts ** 2)))
        peak_intensity = float(np.max(ts ** 2))

        # Modulation depth (for pulsing prediction)
        if len(ts) > 100:
            # Compute envelope via Hilbert-like approach (window RMS)
            win = max(10, len(ts) // 50)
            env = np.array([np.sqrt(np.mean(ts[max(0, j-win):j+win]**2))
                            for j in range(0, len(ts), win)])
            if len(env) > 2 and env.max() > 1e-20:
                mod_depth = float((env.max() - env.min()) / (env.max() + env.min()))
            else:
                mod_depth = 0.0
        else:
            mod_depth = 0.0

        all_coherences.append(autocorr)
        all_peak_freqs.extend([p["freq_ratio"] for p in peaks])

        # Check for {5}-family frequencies in peaks
        five_family = []
        for p in peaks:
            r = p["freq_ratio"]
            for mult in [5, 10, 5/2, 5/3, 15, 20, 25, 5/4, 15/2]:
                if abs(r - mult) < 0.2:
                    five_family.append({
                        "freq_ratio": r,
                        "nearest_5_multiple": mult,
                        "magnitude": p["magnitude"],
                    })
                    break

        det_result = {
            "label": det.label,
            "n_spectral_peaks": len(peaks),
            "coherence": autocorr,
            "spectral_centroid": spectral_centroid,
            "spectral_centroid_ratio": spectral_centroid / f0 if f0 > 0 else 0,
            "rms_pressure": rms_pressure,
            "peak_intensity": peak_intensity,
            "modulation_depth": mod_depth,
            "peak_frequencies": peaks[:30],
            "five_family_peaks": five_family,
        }

        result["detectors"][det.label] = det_result

        # Track inner vertex data
        if det.label.startswith("inner_v"):
            inner_vertex_data.append(det_result)

    # --- Summary metrics ---
    # For shell configs: focus on inner vertex behavior
    if has_inner and inner_vertex_data:
        iv_rms = [d["rms_pressure"] for d in inner_vertex_data]
        iv_coherence = [d["coherence"] for d in inner_vertex_data]
        iv_peaks = [d["n_spectral_peaks"] for d in inner_vertex_data]
        iv_centroids = [d["spectral_centroid_ratio"] for d in inner_vertex_data]
        iv_five = sum(len(d["five_family_peaks"]) for d in inner_vertex_data)
        iv_mod = [d["modulation_depth"] for d in inner_vertex_data]

        # Inner center data
        ic = result["detectors"].get("inner_center", {})
        ic_rms = ic.get("rms_pressure", 0)

        # Lattice midpoint data
        lat_rms = [result["detectors"][k]["rms_pressure"]
                    for k in result["detectors"]
                    if k.startswith("lat_mid_")]
        lat_rms_mean = float(np.mean(lat_rms)) if lat_rms else 0

        # Source-adjacent data
        src_rms = [result["detectors"][k]["rms_pressure"]
                   for k in result["detectors"]
                   if k.startswith("src_adj_")]
        src_rms_mean = float(np.mean(src_rms)) if src_rms else 0

        # Shell focusing ratio: inner vertex energy / lattice midpoint energy
        shell_focusing = (float(np.mean(iv_rms)) / lat_rms_mean
                         if lat_rms_mean > 0 else 0)

        # Spectral centroid variance across inner vertices
        centroid_variance = (float(np.std(iv_centroids) / (np.mean(iv_centroids) + 1e-20))
                            if iv_centroids else 0)

        result["summary"] = {
            "geometry": config["geometry"],
            "inner_ratio": config.get("inner_ratio"),
            "drive": config["drive"],
            "has_inner_cavity": True,
            "n_inner_vertices": len(inner_vertex_data),
            # Inner vertex aggregate
            "iv_mean_rms": float(np.mean(iv_rms)),
            "iv_max_rms": float(np.max(iv_rms)),
            "iv_min_rms": float(np.min(iv_rms)),
            "iv_mean_coherence": float(np.mean(iv_coherence)),
            "iv_mean_peaks": float(np.mean(iv_peaks)),
            "iv_centroid_mean": float(np.mean(iv_centroids)),
            "iv_centroid_variance": centroid_variance,
            "iv_five_family_total": iv_five,
            "iv_mean_mod_depth": float(np.mean(iv_mod)),
            # Inner center
            "inner_center_rms": ic_rms,
            "inner_center_coherence": ic.get("coherence", 0),
            "inner_center_peaks": ic.get("n_spectral_peaks", 0),
            # Lattice / outer
            "lat_mid_mean_rms": lat_rms_mean,
            "src_adj_mean_rms": src_rms_mean,
            "shell_focusing": shell_focusing,
            # Lattice attenuation: how much energy the lattice reduces
            "lattice_attenuation": (src_rms_mean / lat_rms_mean
                                   if lat_rms_mean > 0 else 0),
        }

    else:
        # Control config: same metrics as HPC-020
        center_data = result["detectors"].get("center", {})
        diag_rms = [result["detectors"][k]["rms_pressure"]
                    for k in result["detectors"]
                    if k.startswith("diag_")]
        diag_rms_mean = float(np.mean(diag_rms)) if diag_rms else 0
        center_rms = center_data.get("rms_pressure", 0)
        focusing_ratio = (center_rms / diag_rms_mean) if diag_rms_mean > 0 else 0

        result["summary"] = {
            "geometry": config["geometry"],
            "inner_ratio": None,
            "drive": config["drive"],
            "has_inner_cavity": False,
            "center_rms": center_rms,
            "center_coherence": center_data.get("coherence", 0),
            "center_peak_count": center_data.get("n_spectral_peaks", 0),
            "center_peak_intensity": center_data.get("peak_intensity", 0),
            "center_spectral_centroid_ratio": center_data.get(
                "spectral_centroid_ratio", 0),
            "diag_rms_mean": diag_rms_mean,
            "focusing_ratio": focusing_ratio,
            "center_five_family_count": len(
                center_data.get("five_family_peaks", [])),
        }

    return result


# ==============================================================================
# PREDICTION CHECKING
# ==============================================================================

def check_predictions(all_results):
    """Check pre-registered predictions against results."""
    print(f"\n{'='*70}")
    print("  HPC-021B PRE-REGISTERED PREDICTION CHECK")
    print(f"{'='*70}")

    # Organize results
    shell_by_key = {}   # (geometry, ratio, drive) -> summary
    control_by_geo = {} # geometry -> summary
    for r in all_results:
        if "error" in r:
            continue
        s = r["summary"]
        if s.get("has_inner_cavity"):
            key = (r["geometry"], r.get("inner_ratio"), r["drive"])
            shell_by_key[key] = s
        else:
            control_by_geo[r["geometry"]] = s

    # ---- P1: Shell architecture > full lattice for inner-vertex energy ----
    print("\n  P1: SHELL > FULL-LATTICE (inner vertex energy vs control center)")
    for geo in ["6D", "4D", "5D"]:
        shell_key = (geo, 0.5, "single")
        if shell_key in shell_by_key and geo in control_by_geo:
            iv_rms = shell_by_key[shell_key]["iv_mean_rms"]
            ctrl_rms = control_by_geo[geo]["center_rms"]
            ratio = iv_rms / ctrl_rms if ctrl_rms > 0 else 0
            status = "PASS" if ratio > 1.0 else "FAIL"
            print(f"    {geo}: shell IV={iv_rms:.6f}, ctrl center={ctrl_rms:.6f}, "
                  f"ratio={ratio:.2f}x [{status}]")

    # ---- P2: Each inner vertex shows different spectral signature ----
    print("\n  P2: VERTEX SPECTRAL DIVERSITY (centroid variance > 10%)")
    for geo in ["6D", "4D", "5D"]:
        key = (geo, 0.5, "single")
        if key in shell_by_key:
            cv = shell_by_key[key]["iv_centroid_variance"]
            pct = cv * 100
            status = "PASS" if pct > 10 else "FAIL"
            print(f"    {geo}: centroid variance={pct:.1f}% [{status}]")

    # ---- P3: 6D shows strongest {5}-family content ----
    print("\n  P3: 6D STRONGEST {5}-FAMILY CONTENT")
    fives = {}
    for geo in ["6D", "4D", "5D"]:
        key = (geo, 0.5, "single")
        if key in shell_by_key:
            fives[geo] = shell_by_key[key]["iv_five_family_total"]
    if len(fives) == 3:
        best = max(fives, key=fives.get)
        status = "PASS" if best == "6D" else "FAIL"
        print(f"    6D={fives.get('6D',0)}, 4D={fives.get('4D',0)}, "
              f"5D={fives.get('5D',0)} (best={best}) [{status}]")

    # ---- P4: Ratio 0.5 more coherent than 0.618 ----
    print("\n  P4: RATIO 0.5 MORE COHERENT THAN 0.618")
    all_pass = True
    for geo in ["6D", "4D", "5D"]:
        k05 = (geo, 0.5, "single")
        k06 = (geo, 0.618, "single")
        if k05 in shell_by_key and k06 in shell_by_key:
            c05 = shell_by_key[k05]["iv_mean_coherence"]
            c06 = shell_by_key[k06]["iv_mean_coherence"]
            status = "PASS" if c05 > c06 else "FAIL"
            if status == "FAIL":
                all_pass = False
            print(f"    {geo}: r=0.5 coh={c05:.4f}, r=0.618 coh={c06:.4f} [{status}]")
    if all_pass and len(shell_by_key) >= 6:
        print(f"    OVERALL: {'PASS' if all_pass else 'FAIL'}")

    # ---- P5: 4D shows strongest temporal pulsing ----
    print("\n  P5: 4D STRONGEST TEMPORAL PULSING (modulation depth)")
    mods = {}
    for geo in ["6D", "4D", "5D"]:
        key = (geo, 0.5, "single")
        if key in shell_by_key:
            mods[geo] = shell_by_key[key]["iv_mean_mod_depth"]
    if len(mods) == 3:
        best = max(mods, key=mods.get)
        status = "PASS" if best == "4D" else "FAIL"
        print(f"    6D={mods.get('6D',0):.4f}, 4D={mods.get('4D',0):.4f}, "
              f"5D={mods.get('5D',0):.4f} (best={best}) [{status}]")

    # ---- P6: 5D fewest peaks + highest sustained energy ----
    print("\n  P6: 5D FEWEST PEAKS + HIGHEST SUSTAINED ENERGY")
    peaks_map = {}
    rms_map = {}
    for geo in ["6D", "4D", "5D"]:
        key = (geo, 0.5, "single")
        if key in shell_by_key:
            peaks_map[geo] = shell_by_key[key]["iv_mean_peaks"]
            rms_map[geo] = shell_by_key[key]["iv_mean_rms"]
    if len(peaks_map) == 3:
        fewest = min(peaks_map, key=peaks_map.get)
        highest = max(rms_map, key=rms_map.get)
        status_pk = "PASS" if fewest == "5D" else "FAIL"
        status_rms = "PASS" if highest == "5D" else "FAIL"
        print(f"    Peaks: 6D={peaks_map.get('6D',0):.1f}, "
              f"4D={peaks_map.get('4D',0):.1f}, "
              f"5D={peaks_map.get('5D',0):.1f} "
              f"(fewest={fewest}) [{status_pk}]")
        print(f"    RMS:   6D={rms_map.get('6D',0):.6f}, "
              f"4D={rms_map.get('4D',0):.6f}, "
              f"5D={rms_map.get('5D',0):.6f} "
              f"(highest={highest}) [{status_rms}]")

    # ---- P7: Three-freq > single-freq coupling ----
    print("\n  P7: THREE-FREQ > SINGLE-FREQ (inner vertex energy)")
    for geo in ["6D", "4D", "5D"]:
        k1 = (geo, 0.5, "single")
        k3 = (geo, 0.5, "three_freq")
        if k1 in shell_by_key and k3 in shell_by_key:
            rms1 = shell_by_key[k1]["iv_mean_rms"]
            rms3 = shell_by_key[k3]["iv_mean_rms"]
            ratio = rms3 / rms1 if rms1 > 0 else 0
            status = "PASS" if ratio > 1.0 else "FAIL"
            print(f"    {geo}: single={rms1:.6f}, 3-freq={rms3:.6f}, "
                  f"ratio={ratio:.2f}x [{status}]")


# ==============================================================================
# SUMMARY PRINTOUT
# ==============================================================================

def print_summary(all_results, total_elapsed):
    """Print comparison summary for all configurations."""
    print(f"\n{'='*80}")
    print(f"  HPC-021B SWEEP COMPLETE -- {total_elapsed/60:.1f} minutes")
    print(f"{'='*80}")

    # --- Shell configs ---
    shell_results = [r for r in all_results
                     if "error" not in r and r["summary"].get("has_inner_cavity")]
    control_results = [r for r in all_results
                       if "error" not in r and not r["summary"].get("has_inner_cavity")]

    if shell_results:
        print(f"\n  SHELL CONFIGURATIONS (inner cavity architecture)")
        print(f"  {'Cfg':>4} {'Geo':>3} {'Ratio':>5} {'Drive':>7} "
              f"{'IV_RMS':>10} {'IV_Coh':>8} {'IV_Pk':>6} "
              f"{'5Fam':>5} {'Mod':>6} {'ShFoc':>6} {'Time':>7}")
        print(f"  {'-'*76}")
        for r in shell_results:
            s = r["summary"]
            print(f"  {r['config']:>4} {s['geometry']:>3} "
                  f"{s['inner_ratio']:>5.3f} {s['drive']:>7} "
                  f"{s['iv_mean_rms']:>10.6f} "
                  f"{s['iv_mean_coherence']:>8.4f} "
                  f"{s['iv_mean_peaks']:>6.1f} "
                  f"{s['iv_five_family_total']:>5} "
                  f"{s['iv_mean_mod_depth']:>6.4f} "
                  f"{s['shell_focusing']:>6.2f} "
                  f"{r['elapsed_seconds']:>7.1f}")

    if control_results:
        print(f"\n  CONTROL CONFIGURATIONS (full lattice, no inner cavity)")
        print(f"  {'Cfg':>4} {'Geo':>3} {'Drive':>7} "
              f"{'CtrRMS':>10} {'CtrCoh':>8} {'Peaks':>6} "
              f"{'Focus':>6} {'5Fam':>5} {'Time':>7}")
        print(f"  {'-'*62}")
        for r in control_results:
            s = r["summary"]
            print(f"  {r['config']:>4} {s['geometry']:>3} "
                  f"{s['drive']:>7} "
                  f"{s['center_rms']:>10.6f} "
                  f"{s['center_coherence']:>8.4f} "
                  f"{s['center_peak_count']:>6} "
                  f"{s['focusing_ratio']:>6.2f} "
                  f"{s['center_five_family_count']:>5} "
                  f"{r['elapsed_seconds']:>7.1f}")

    # --- Cross-comparison: shell vs control ---
    if shell_results and control_results:
        print(f"\n  SHELL vs CONTROL COMPARISON")
        print(f"  {'Geo':>3} | {'Shell IV_RMS':>12} | {'Ctrl CtrRMS':>12} | "
              f"{'Shell/Ctrl':>10} | {'Shell Coh':>9} | {'Ctrl Coh':>9}")
        print(f"  {'-'*68}")
        ctrl_map = {r["geometry"]: r["summary"] for r in control_results}
        for r in shell_results:
            if r["summary"]["inner_ratio"] == 0.5 and r["drive"] == "single":
                geo = r["geometry"]
                if geo in ctrl_map:
                    sv = r["summary"]["iv_mean_rms"]
                    cv = ctrl_map[geo]["center_rms"]
                    ratio = sv / cv if cv > 0 else 0
                    sc = r["summary"]["iv_mean_coherence"]
                    cc = ctrl_map[geo]["center_coherence"]
                    print(f"  {geo:>3} | {sv:>12.6f} | {cv:>12.6f} | "
                          f"{ratio:>10.2f}x | {sc:>9.4f} | {cc:>9.4f}")

    # --- Ratio comparison ---
    print(f"\n  RATIO COMPARISON (0.5 vs 0.618, single-freq)")
    print(f"  {'Geo':>3} | {'r=0.5 IV_RMS':>13} | {'r=0.618 IV_RMS':>14} | "
          f"{'r=0.5 Coh':>9} | {'r=0.618 Coh':>11}")
    print(f"  {'-'*60}")
    for geo in ["6D", "4D", "5D"]:
        r05 = None
        r06 = None
        for r in shell_results:
            s = r["summary"]
            if (r["geometry"] == geo and r["drive"] == "single"):
                if s["inner_ratio"] == 0.5:
                    r05 = s
                elif abs(s["inner_ratio"] - 0.618) < 0.01:
                    r06 = s
        if r05 and r06:
            print(f"  {geo:>3} | {r05['iv_mean_rms']:>13.6f} | "
                  f"{r06['iv_mean_rms']:>14.6f} | "
                  f"{r05['iv_mean_coherence']:>9.4f} | "
                  f"{r06['iv_mean_coherence']:>11.4f}")

    # --- Error report ---
    errors = [r for r in all_results if "error" in r]
    if errors:
        print(f"\n  ERRORS ({len(errors)} configs failed):")
        for r in errors:
            print(f"    {r['config']}: {r['error'][:60]}")


# ==============================================================================
# MAIN
# ==============================================================================

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="HPC-021B: Dimensional Shell Cavity Test")
    parser.add_argument("--grid", type=int, default=128,
                       help="Grid size N (N^3)")
    parser.add_argument("--steps", type=int, default=15000,
                       help="Simulation steps")
    parser.add_argument("--config", type=str, default=None,
                       help="Run single config (C01-C12)")
    args = parser.parse_args()

    configs = get_configs()

    if args.config:
        # Single config
        if args.config not in configs:
            print(f"Unknown config: {args.config}. "
                  f"Available: {list(configs.keys())}")
            sys.exit(1)
        result = run_config(args.config, configs[args.config],
                           N=args.grid, n_steps=args.steps)
        outfile = (RESULTS_DIR /
                   f"hpc021b_{args.config}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        with open(outfile, "w") as f:
            json.dump(result, f, indent=2)
        print(f"\nResult saved: {outfile}")
    else:
        # Full sweep
        all_results = []
        t_total = time_mod.monotonic()

        for cname in sorted(configs.keys()):
            try:
                result = run_config(cname, configs[cname],
                                   N=args.grid, n_steps=args.steps)
                all_results.append(result)
            except Exception as e:
                import traceback
                traceback.print_exc()
                print(f"  FAILED: {e}")
                all_results.append({
                    "config": cname,
                    "geometry": configs[cname]["geometry"],
                    "inner_ratio": configs[cname].get("inner_ratio"),
                    "drive": configs[cname]["drive"],
                    "error": str(e),
                })

        total_elapsed = time_mod.monotonic() - t_total

        # Save all results
        outfile = (RESULTS_DIR /
                   f"hpc021b_sweep_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        with open(outfile, "w") as f:
            json.dump(all_results, f, indent=2)

        # Print summary
        print_summary(all_results, total_elapsed)

        # Check predictions
        check_predictions(all_results)

        print(f"\nResults saved: {outfile}")
