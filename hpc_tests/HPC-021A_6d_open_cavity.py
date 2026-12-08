#!/usr/bin/env python3
"""
HPC-021A: 6D Open Cavity Dedicated Test — Isolating {5}-Family Conversion
=========================================================================
Date: 2026-03-25
Test description: HPC-021A_test_description.txt (pre-registered)

Follow-up to HPC-020. Isolates whether the {5}-family frequency conversion
observed in HPC-020 C05 (6D FCC) comes from:
  (a) the icosahedral ENCLOSURE shape,
  (b) the FCC LATTICE inside it, or
  (c) their combination.

Configurations:
  C01: Icosahedron, OPEN interior, single f0 pulsed
  C02: Icosahedron, OPEN interior, 3-freq (1:3/2:2) pulsed
  C03: Icosahedron, FCC lattice (standard impedance), single f0 (control)
  C04: Icosahedron, FCC lattice (reduced impedance), single f0
  C05: Icosahedron, FCC lattice (reduced impedance), 3-freq pulsed
  C06: Sphere (same volume), OPEN interior, single f0 (shape control)

All use 3 sources at 120 deg on equatorial plane, 128^3 grid, 15000 steps.

Usage:
    python3 HPC-021A_6d_open_cavity.py                    # Full sweep
    python3 HPC-021A_6d_open_cavity.py --grid 200 --steps 30000  # Production
    python3 HPC-021A_6d_open_cavity.py --config C01       # Single config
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

RESULTS_DIR = _script_dir / "results_hpc021a"
RESULTS_DIR.mkdir(exist_ok=True)

PHI = (1 + math.sqrt(5)) / 2
SQRT2 = math.sqrt(2)
SQRT3 = math.sqrt(3)


# ==============================================================================
# ICOSAHEDRON GEOMETRY (reused from HPC-020)
# ==============================================================================

def get_icosahedron_vertices():
    """6-orthoplex (12 vertices) projected to 3D via icosahedral mapping.
    Maps 6 antipodal pairs to 6 axes of an icosahedron -> icosahedral hull.
    {5} becomes structural at 6D; icosahedron IS the {5}-symmetric 3D shape."""
    verts = []

    # Top and bottom poles
    verts.append([0.0, 0.0, 1.0])
    verts.append([0.0, 0.0, -1.0])

    # Upper ring of 5 vertices
    theta_upper = math.atan(0.5)  # ~26.57 deg, latitude of upper ring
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


def get_icosahedron_face_centers():
    """Compute the 20 face centers of the icosahedron.
    Returns array of shape (20, 3) with unit-normalized face center positions.

    Uses the known icosahedron face connectivity to compute centroids of
    each triangular face from the 12 vertices.
    """
    verts = get_icosahedron_vertices()

    # Icosahedron faces: 20 triangular faces
    # Build from connectivity: top cap (5 faces), bottom cap (5 faces),
    # upper belt (5 faces), lower belt (5 faces)
    faces = []

    # Top cap: pole 0 connected to upper ring (indices 2-6)
    for k in range(5):
        faces.append([0, 2 + k, 2 + (k + 1) % 5])

    # Bottom cap: pole 1 connected to lower ring (indices 7-11)
    for k in range(5):
        faces.append([1, 7 + k, 7 + (k + 1) % 5])

    # Upper belt: upper ring vertex k, upper ring vertex k+1, lower ring vertex k
    for k in range(5):
        faces.append([2 + k, 2 + (k + 1) % 5, 7 + k])

    # Lower belt: lower ring vertex k, lower ring vertex k+1, upper ring vertex k+1
    for k in range(5):
        faces.append([7 + k, 7 + (k + 1) % 5, 2 + (k + 1) % 5])

    centers = []
    for f in faces:
        center = (verts[f[0]] + verts[f[1]] + verts[f[2]]) / 3.0
        centers.append(center)

    centers = np.array(centers)
    # Normalize to unit sphere
    norms = np.linalg.norm(centers, axis=1, keepdims=True)
    centers = centers / norms

    return centers


# ==============================================================================
# CONVEX HULL UTILITIES (reused from HPC-020)
# ==============================================================================

def _point_in_convex_hull_approx(point, hull_verts, normals, offsets):
    """Check if point is inside convex hull using precomputed half-planes."""
    for n, d in zip(normals, offsets):
        if np.dot(point, n) > d + 1e-10:
            return False
    return True


def _compute_hull_planes(hull_verts):
    """Compute face normals and offsets for a convex hull."""
    try:
        from scipy.spatial import ConvexHull
        hull = ConvexHull(hull_verts)
        normals = hull.equations[:, :3]
        offsets = -hull.equations[:, 3]
        return normals, offsets
    except ImportError:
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

    Vectorized numpy for performance (128^3 = 2M cells).
    """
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

    # For each face plane, check all points at once
    pts_flat = coords.reshape(3, -1).T  # (N^3, 3)
    dots = pts_flat @ normals.T  # (N^3, n_faces)
    inside = np.all(dots <= offsets[np.newaxis, :] + 1e-10, axis=1)
    mask = inside.reshape(N, N, N)

    return mask, hull_norm


def build_sphere_mask(N, cavity_radius_frac=0.35):
    """Build boolean mask for a sphere with equivalent volume to the icosahedron.

    The icosahedron with circumradius R_ico has volume:
      V_ico = (5/12) * (3 + sqrt(5)) * a^3  where a is edge length
    For icosahedron with circumradius 1: a = 2/phi ≈ 1.236
      V_ico ≈ 2.1817 * (2/phi)^3 ≈ 2.1817 * 1.8856 ≈ 4.114... wait

    Simpler: compute the icosahedron volume from its convex hull mask cell count
    and match sphere radius to give same volume.
    We use the analytic formula: for a regular icosahedron with circumradius R,
      V = (5/12) * (3 + sqrt(5)) * (R/phi * 2)^3  ... complex.

    Actually, for circumradius R = 1:
      edge length a = 2 / phi = 2 / ((1+sqrt(5))/2) = 4 / (1+sqrt(5))
      V = (5 * a^3 / 12) * (3 + sqrt(5))

    Let's just match numerically: the icosahedron mask at cavity_radius_frac
    occupies some fraction of the grid. We compute that, then find the sphere
    radius that gives the same volume.

    For a quick estimate: icosahedron inscribed in sphere of radius R has
    volume approximately 0.605 * (4/3)*pi*R^3.
    So R_sphere = R_ico * (0.605)^(1/3) ≈ R_ico * 0.846.

    We use this analytic ratio.
    """
    center = N // 2
    R_ico = cavity_radius_frac * N

    # Icosahedron-to-sphere volume ratio
    # V_ico / V_sphere = (5*(2/phi)^3 * (3+sqrt(5)) / 12) / (4*pi/3)
    # For circumradius 1: a = 2/phi
    phi = PHI
    a_unit = 2.0 / phi
    V_ico_unit = (5.0 * a_unit**3 / 12.0) * (3.0 + math.sqrt(5.0))
    V_sphere_unit = (4.0 / 3.0) * math.pi  # radius=1

    # R_sphere such that V_sphere(R_sphere) = V_ico(R_ico)
    # (4/3)*pi*R_sphere^3 = V_ico_unit * R_ico^3
    # R_sphere = R_ico * (V_ico_unit / ((4/3)*pi))^(1/3)
    volume_ratio = V_ico_unit / V_sphere_unit
    R_sphere = R_ico * (volume_ratio ** (1.0 / 3.0))

    # Build sphere mask
    coords = np.mgrid[0:N, 0:N, 0:N].astype(np.float64)
    coords[0] -= center
    coords[1] -= center
    coords[2] -= center
    r_sq = coords[0]**2 + coords[1]**2 + coords[2]**2
    mask = r_sq <= R_sphere**2

    return mask, R_sphere


# ==============================================================================
# FCC LATTICE GENERATOR (reused from HPC-020)
# ==============================================================================

def generate_fcc_lattice(spacing_factor=4):
    """Generate FCC lattice points within a unit sphere.
    Coordination 12 = 2^2 x 3.

    Returns array of (x, y, z) positions (normalized to [-1, 1]).
    """
    a = 1.0 / spacing_factor
    points = []

    n_cells = spacing_factor + 1
    for ix in range(-n_cells, n_cells + 1):
        for iy in range(-n_cells, n_cells + 1):
            for iz in range(-n_cells, n_cells + 1):
                # Corner atom
                p = np.array([ix * a, iy * a, iz * a])
                if np.linalg.norm(p) <= 1.0:
                    points.append(p)
                # Face-center atoms (3 per unit cell)
                for face in [(0.5, 0.5, 0), (0.5, 0, 0.5), (0, 0.5, 0.5)]:
                    p_fcc = np.array([(ix + face[0]) * a,
                                      (iy + face[1]) * a,
                                      (iz + face[2]) * a])
                    if np.linalg.norm(p_fcc) <= 1.0:
                        points.append(p_fcc)

    return np.array(points) if points else np.empty((0, 3))


# ==============================================================================
# MATERIAL BUILDERS
# ==============================================================================

def build_materials_icosahedron_open(N, cavity_radius_frac=0.35):
    """Build materials for open icosahedron (no lattice). Configs C01, C02."""
    center = N // 2
    R = cavity_radius_frac * N

    hull_verts = get_icosahedron_vertices()
    print(f"  Building 6D icosahedron enclosure ({hull_verts.shape[0]} vertices)...")
    mask, hull_norm = build_enclosure_mask(N, hull_verts, cavity_radius_frac)

    # Rigid walls everywhere, resonant medium inside
    rho = np.full((N, N, N), 10.0, dtype=np.float64)
    K = np.full((N, N, N), 100.0, dtype=np.float64)
    rho[mask] = 1.0
    K[mask] = 1.0

    n_cavity = int(mask.sum())
    print(f"  Icosahedron enclosure: {n_cavity:,} cavity cells "
          f"({100*n_cavity/N**3:.1f}% of grid)")
    print(f"  Interior: OPEN (no lattice)")

    info = {
        "enclosure": "icosahedron",
        "interior": "open",
        "lattice": "none",
        "hull_vertices": hull_verts.shape[0],
        "cavity_cells": n_cavity,
        "scatterer_cells": 0,
    }
    return rho, K, mask, hull_norm, info


def build_materials_icosahedron_fcc(N, cavity_radius_frac=0.35,
                                     rod_rho=15.0, rod_K=15.0):
    """Build materials for icosahedron + FCC lattice. Configs C03, C04, C05."""
    center = N // 2
    R = cavity_radius_frac * N

    hull_verts = get_icosahedron_vertices()
    impedance_label = "standard" if rod_rho >= 10 else "reduced"
    print(f"  Building 6D icosahedron + FCC lattice ({impedance_label} impedance)...")
    mask, hull_norm = build_enclosure_mask(N, hull_verts, cavity_radius_frac)

    # Rigid walls everywhere, resonant medium inside
    rho = np.full((N, N, N), 10.0, dtype=np.float64)
    K = np.full((N, N, N), 100.0, dtype=np.float64)
    rho[mask] = 1.0
    K[mask] = 1.0

    # Place FCC lattice scatterers
    lattice_points = generate_fcc_lattice(spacing_factor=4)
    rod_radius = 0.04
    rod_radius_cells = max(1, int(rod_radius * R))
    n_lattice_placed = 0

    hull_normals, hull_offsets = _compute_hull_planes(hull_norm)

    for lp in lattice_points:
        if not _point_in_convex_hull_approx(lp, hull_norm,
                                            hull_normals, hull_offsets):
            continue

        gi = int(center + lp[0] * R)
        gj = int(center + lp[1] * R)
        gk = int(center + lp[2] * R)

        # Skip center region (keep clear for observation)
        if abs(gi - center) <= 2 and abs(gj - center) <= 2 and abs(gk - center) <= 2:
            continue

        for di in range(-rod_radius_cells, rod_radius_cells + 1):
            for dj in range(-rod_radius_cells, rod_radius_cells + 1):
                for dk in range(-rod_radius_cells, rod_radius_cells + 1):
                    if di*di + dj*dj + dk*dk <= rod_radius_cells * rod_radius_cells:
                        ii, jj, kk = gi + di, gj + dj, gk + dk
                        if 0 <= ii < N and 0 <= jj < N and 0 <= kk < N:
                            if mask[ii, jj, kk]:
                                rho[ii, jj, kk] = rod_rho
                                K[ii, jj, kk] = rod_K
                                n_lattice_placed += 1

    n_cavity = int(mask.sum())
    print(f"  Icosahedron enclosure: {n_cavity:,} cavity cells "
          f"({100*n_cavity/N**3:.1f}% of grid)")
    print(f"  FCC lattice: {len(lattice_points)} points generated, "
          f"{n_lattice_placed:,} scatterer cells placed")
    print(f"  Rod impedance: rho={rod_rho}, K={rod_K}")

    info = {
        "enclosure": "icosahedron",
        "interior": "FCC_lattice",
        "lattice": "FCC",
        "coordination": 12,
        "hull_vertices": hull_verts.shape[0],
        "lattice_points_total": len(lattice_points),
        "scatterer_cells": n_lattice_placed,
        "cavity_cells": n_cavity,
        "rod_rho": rod_rho,
        "rod_K": rod_K,
    }
    return rho, K, mask, hull_norm, info


def build_materials_sphere_open(N, cavity_radius_frac=0.35):
    """Build materials for open sphere (shape control). Config C06."""
    print(f"  Building sphere enclosure (equivalent volume to icosahedron)...")

    mask, R_sphere = build_sphere_mask(N, cavity_radius_frac)

    # Rigid walls everywhere, resonant medium inside
    rho = np.full((N, N, N), 10.0, dtype=np.float64)
    K = np.full((N, N, N), 100.0, dtype=np.float64)
    rho[mask] = 1.0
    K[mask] = 1.0

    n_cavity = int(mask.sum())
    print(f"  Sphere enclosure: {n_cavity:,} cavity cells "
          f"({100*n_cavity/N**3:.1f}% of grid), R_sphere={R_sphere:.1f} cells")
    print(f"  Interior: OPEN (no lattice)")

    info = {
        "enclosure": "sphere",
        "interior": "open",
        "lattice": "none",
        "cavity_cells": n_cavity,
        "scatterer_cells": 0,
        "sphere_radius_cells": float(R_sphere),
    }
    return rho, K, mask, None, info


# ==============================================================================
# SOURCE PLACEMENT: 3 x 120 deg ON EQUATORIAL PLANE
# ==============================================================================

def get_source_positions_icosahedron(hull_norm):
    """Find 3 source positions at 120 deg on the icosahedron equatorial plane.
    Returns list of 3 normalized positions on the enclosure surface."""
    hull_normals, hull_offsets = _compute_hull_planes(hull_norm)

    source_positions = []
    for k in range(3):
        angle = 2 * math.pi * k / 3
        direction = np.array([math.cos(angle), math.sin(angle), 0.0])

        # Walk outward along direction until we leave the hull
        r_max = 0.0
        for r in np.linspace(0, 1.5, 300):
            pt = direction * r
            if _point_in_convex_hull_approx(pt, hull_norm,
                                            hull_normals, hull_offsets):
                r_max = r
            elif r_max > 0:
                break

        # Place source at 90% of max radius (on/near the wall surface)
        source_positions.append(direction * r_max * 0.90)

    return source_positions


def get_source_positions_sphere(R_sphere_frac):
    """Find 3 source positions at 120 deg on the sphere equatorial plane.
    R_sphere_frac is the sphere radius as a fraction of grid_size/2."""
    source_positions = []
    for k in range(3):
        angle = 2 * math.pi * k / 3
        direction = np.array([math.cos(angle), math.sin(angle), 0.0])
        # Place at 90% of sphere radius (on the surface)
        source_positions.append(direction * 0.90)

    return source_positions


# ==============================================================================
# DETECTOR PLACEMENT
# ==============================================================================

def get_detector_positions_icosahedron(source_positions, has_lattice=False):
    """Detector positions for icosahedron configs.

    ~22 detectors:
      12 icosahedron vertices (on wall for open, inner surface for lattice)
      6 face-center positions
      1 geometric center (0,0,0)
      3 source-adjacent points
    """
    detectors = []

    # 1. Geometric center
    detectors.append(([0.0, 0.0, 0.0], "center"))

    # 2. All 12 icosahedron vertices
    ico_verts = get_icosahedron_vertices()
    max_r = np.max(np.linalg.norm(ico_verts, axis=1))
    ico_norm = ico_verts / max_r

    for i, v in enumerate(ico_norm):
        if has_lattice:
            # Inner surface: 85% of vertex radius
            det_pos = v * 0.85
        else:
            # On the wall: 95% of vertex radius (inside wall boundary)
            det_pos = v * 0.95
        detectors.append((det_pos.tolist(), f"vertex_{i:02d}"))

    # 3. Six face-center positions (sample 6 of the 20 faces for symmetry diversity)
    face_centers = get_icosahedron_face_centers()
    # Select 6 faces: pick every 3rd face to get good angular coverage
    # plus ensure we sample top, bottom, and equatorial regions
    selected_indices = [0, 3, 6, 10, 13, 17]  # Diverse positions
    for idx_i, fi in enumerate(selected_indices):
        if fi < len(face_centers):
            fc = face_centers[fi]
            if has_lattice:
                det_pos = fc * 0.80
            else:
                det_pos = fc * 0.90
            detectors.append((det_pos.tolist(), f"face_{idx_i:02d}"))

    # 4. Three source-adjacent detectors
    for i, sp in enumerate(source_positions):
        direction = sp / (np.linalg.norm(sp) + 1e-10)
        det_pos = sp - direction * 0.15  # Slightly inward from source
        detectors.append((det_pos.tolist(), f"src_adj_{i}"))

    return detectors


def get_detector_positions_sphere(source_positions):
    """Detector positions for sphere config (C06).

    ~16 detectors:
      12 evenly-distributed surface points (icosahedron vertex positions on sphere)
      1 geometric center (0,0,0)
      3 source-adjacent points
    """
    detectors = []

    # 1. Geometric center
    detectors.append(([0.0, 0.0, 0.0], "center"))

    # 2. Twelve evenly-distributed surface points (using icosahedron vertex directions)
    ico_verts = get_icosahedron_vertices()
    max_r = np.max(np.linalg.norm(ico_verts, axis=1))
    ico_norm = ico_verts / max_r

    for i, v in enumerate(ico_norm):
        # Normalize to unit sphere and place at 95% radius
        v_unit = v / np.linalg.norm(v)
        det_pos = v_unit * 0.90
        detectors.append((det_pos.tolist(), f"sph_pt_{i:02d}"))

    # 3. Three source-adjacent detectors
    for i, sp in enumerate(source_positions):
        direction = sp / (np.linalg.norm(sp) + 1e-10)
        det_pos = sp - direction * 0.15
        detectors.append((det_pos.tolist(), f"src_adj_{i}"))

    return detectors


# ==============================================================================
# CONFIGURATION DEFINITIONS
# ==============================================================================

def get_configs():
    """Define all 6 test configurations."""
    configs = {}

    configs["C01"] = {
        "enclosure": "icosahedron",
        "interior": "open",
        "drive": "single",
        "rod_rho": None,
        "rod_K": None,
        "desc": "6D icosahedron, OPEN interior, single f0 pulsed",
    }

    configs["C02"] = {
        "enclosure": "icosahedron",
        "interior": "open",
        "drive": "three_freq",
        "rod_rho": None,
        "rod_K": None,
        "desc": "6D icosahedron, OPEN interior, 3-freq (1:3/2:2) pulsed",
    }

    configs["C03"] = {
        "enclosure": "icosahedron",
        "interior": "fcc_standard",
        "drive": "single",
        "rod_rho": 15.0,
        "rod_K": 15.0,
        "desc": "6D icosahedron, FCC lattice (standard), single f0 (HPC-020 C05 control)",
    }

    configs["C04"] = {
        "enclosure": "icosahedron",
        "interior": "fcc_reduced",
        "drive": "single",
        "rod_rho": 5.0,
        "rod_K": 5.0,
        "desc": "6D icosahedron, FCC lattice (reduced impedance), single f0",
    }

    configs["C05"] = {
        "enclosure": "icosahedron",
        "interior": "fcc_reduced",
        "drive": "three_freq",
        "rod_rho": 5.0,
        "rod_K": 5.0,
        "desc": "6D icosahedron, FCC lattice (reduced impedance), 3-freq pulsed",
    }

    configs["C06"] = {
        "enclosure": "sphere",
        "interior": "open",
        "drive": "single",
        "rod_rho": None,
        "rod_K": None,
        "desc": "Sphere (equiv volume), OPEN interior, single f0 (shape control)",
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

    # Build enclosure + materials based on config
    enclosure = config["enclosure"]
    interior = config["interior"]

    if enclosure == "icosahedron" and interior == "open":
        rho, K, mask, hull_norm, mat_info = build_materials_icosahedron_open(
            N, cavity_frac)
    elif enclosure == "icosahedron" and interior.startswith("fcc"):
        rho, K, mask, hull_norm, mat_info = build_materials_icosahedron_fcc(
            N, cavity_frac, rod_rho=config["rod_rho"], rod_K=config["rod_K"])
    elif enclosure == "sphere":
        rho, K, mask, hull_norm, mat_info = build_materials_sphere_open(
            N, cavity_frac)
    else:
        raise ValueError(f"Unknown enclosure/interior: {enclosure}/{interior}")

    # Create engine
    engine = PhononicFDTD3D(
        nx=N, ny=N, nz=N, dx=dx,
        rho=rho, bulk_mod=K,
        pml_width=15,
    )

    center = N // 2
    R = cavity_frac * N

    # Fundamental frequency of cavity
    c_sound = 1.0
    L_cavity = 2 * R * dx
    f0 = c_sound / (2 * L_cavity)

    print(f"  Cavity radius: {R:.0f} cells, L={L_cavity:.4f}, f0={f0:.2f}")

    # -- Place 3 sources at 120 deg --
    if enclosure == "icosahedron":
        # Need hull_norm for source placement
        if hull_norm is None:
            hull_verts = get_icosahedron_vertices()
            max_r = np.max(np.linalg.norm(hull_verts, axis=1))
            hull_norm = hull_verts / max_r
        source_positions = get_source_positions_icosahedron(hull_norm)
    else:
        # Sphere
        source_positions = get_source_positions_sphere(cavity_frac)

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
            # Three frequencies: 1 : 3/2 : 2 (= 6:4:3 wavelength)
            freq_ratios = [1.0, 3.0/2.0, 2.0]
            freq = f0 * freq_ratios[i]
            wf = PulsedSource(freq=freq, t_ratio=0.3)

        engine.add_source(gpos[0], gpos[1], gpos[2],
                         waveform=wf, amplitude=1.0)
        n_sources += 1

    print(f"  Sources placed: {n_sources} at 120 deg separation")
    for i, sp in enumerate(source_positions):
        gp = pos_to_grid(sp)
        if config["drive"] == "three_freq":
            freq_ratios = [1.0, 3.0/2.0, 2.0]
            print(f"    Source {i}: grid ({gp[0]},{gp[1]},{gp[2]}), "
                  f"freq={f0 * freq_ratios[i]:.2f} ({freq_ratios[i]:.3f}xf0)")
        else:
            print(f"    Source {i}: grid ({gp[0]},{gp[1]},{gp[2]}), freq={f0:.2f}")

    # -- Place detectors --
    has_lattice = interior.startswith("fcc")
    if enclosure == "icosahedron":
        det_positions = get_detector_positions_icosahedron(
            source_positions, has_lattice=has_lattice)
    else:
        det_positions = get_detector_positions_sphere(source_positions)

    for pos_norm, label in det_positions:
        if isinstance(pos_norm, list):
            pos = pos_norm
        else:
            pos = pos_norm.tolist()
        gpos = pos_to_grid(pos)
        gpos = [max(1, min(g, N - 2)) for g in gpos]
        engine.add_detector(gpos[0], gpos[1], gpos[2], label=label)

    print(f"  Detectors placed: {len(det_positions)}")

    # -- Run simulation --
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

    # -- Collect results --
    result = collect_results(engine, config_name, config, f0, elapsed,
                            mat_info, source_positions, det_positions)

    return result


# ==============================================================================
# RESULTS COLLECTION AND ANALYSIS
# ==============================================================================

def collect_results(engine, config_name, config, f0, elapsed,
                   mat_info, source_positions, det_positions):
    """Collect and analyze detector data with focus on {5}-family detection."""

    result = {
        "config": config_name,
        "description": config["desc"],
        "enclosure": config["enclosure"],
        "interior": config["interior"],
        "drive": config["drive"],
        "elapsed_seconds": round(elapsed, 2),
        "f0": f0,
        "material_info": mat_info,
        "source_positions": [sp.tolist() if hasattr(sp, 'tolist') else sp
                            for sp in source_positions],
        "n_detectors": len(det_positions),
        "detectors": {},
    }

    center_data = None
    vertex_data = {}
    all_rms = []

    for det in engine.detectors:
        ts = np.array(det.history)
        if len(ts) < 10:
            continue

        # FFT analysis
        dt = engine.dt
        n_samples = len(ts)
        freqs = np.fft.rfftfreq(n_samples, d=dt)
        spectrum = np.abs(np.fft.rfft(ts))

        # Normalize spectrum
        spec_max = spectrum.max()
        if spec_max > 0:
            spec_norm = spectrum / spec_max
        else:
            spec_norm = spectrum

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
        all_rms.append(rms_pressure)

        # Check for {5}-family frequencies in peaks
        five_family = []
        for p in peaks:
            r = p["freq_ratio"]
            # {5}-family multiples: ratios involving 5
            for mult in [5.0/3.0, 5.0/2.0, 5.0, 5.0/4.0, 10.0,
                         15.0/2.0, 10.0/3.0, 20.0/3.0, 25.0/3.0,
                         15.0, 20.0, 25.0]:
                if abs(r - mult) < 0.15:
                    five_family.append({
                        "freq_ratio": r,
                        "nearest_5_family": mult,
                        "magnitude": p["magnitude"],
                        "magnitude_dB": p["magnitude_dB"],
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
            "peak_frequencies": peaks[:30],
            "five_family_peaks": five_family,
        }

        result["detectors"][det.label] = det_result

        if det.label == "center":
            center_data = det_result

        if det.label.startswith("vertex_"):
            vertex_data[det.label] = det_result

    # -- Summary metrics --
    # Vertex detector statistics (for P5: each vertex shows different pattern)
    vertex_centroids = [vertex_data[k]["spectral_centroid_ratio"]
                       for k in sorted(vertex_data.keys())]
    vertex_rms_values = [vertex_data[k]["rms_pressure"]
                        for k in sorted(vertex_data.keys())]
    vertex_peak_counts = [vertex_data[k]["n_spectral_peaks"]
                         for k in sorted(vertex_data.keys())]

    if vertex_centroids:
        vertex_centroid_mean = float(np.mean(vertex_centroids))
        vertex_centroid_std = float(np.std(vertex_centroids))
        vertex_centroid_range = float(max(vertex_centroids) - min(vertex_centroids))
        vertex_centroid_cv = (vertex_centroid_std / vertex_centroid_mean
                             if vertex_centroid_mean > 0 else 0)
    else:
        vertex_centroid_mean = 0
        vertex_centroid_std = 0
        vertex_centroid_range = 0
        vertex_centroid_cv = 0

    # All non-source, non-center detectors for reference
    non_center_rms = [result["detectors"][k]["rms_pressure"]
                     for k in result["detectors"]
                     if k != "center" and not k.startswith("src_adj")]
    non_center_rms_mean = float(np.mean(non_center_rms)) if non_center_rms else 0

    center_rms = center_data["rms_pressure"] if center_data else 0
    focusing_ratio = (center_rms / non_center_rms_mean) if non_center_rms_mean > 0 else 0

    result["summary"] = {
        "config": config_name,
        "enclosure": config["enclosure"],
        "interior": config["interior"],
        "drive": config["drive"],
        "center_rms": center_rms,
        "center_peak_intensity": center_data["peak_intensity"] if center_data else 0,
        "center_coherence": center_data["coherence"] if center_data else 0,
        "center_spectral_centroid_ratio": (
            center_data["spectral_centroid_ratio"] if center_data else 0),
        "center_peak_count": (
            center_data["n_spectral_peaks"] if center_data else 0),
        "center_five_family_count": (
            len(center_data["five_family_peaks"]) if center_data else 0),
        "has_five_family": any(
            len(d.get("five_family_peaks", [])) > 0
            for d in result["detectors"].values()
        ),
        "total_five_family_detectors": sum(
            1 for d in result["detectors"].values()
            if len(d.get("five_family_peaks", [])) > 0
        ),
        "focusing_ratio": focusing_ratio,
        "non_center_rms_mean": non_center_rms_mean,
        "n_vertex_detectors": len(vertex_data),
        "vertex_centroid_mean": vertex_centroid_mean,
        "vertex_centroid_std": vertex_centroid_std,
        "vertex_centroid_range": vertex_centroid_range,
        "vertex_centroid_cv": vertex_centroid_cv,
        "vertex_peak_count_range": (
            f"{min(vertex_peak_counts)}-{max(vertex_peak_counts)}"
            if vertex_peak_counts else "N/A"),
        "vertex_rms_range": (
            f"{min(vertex_rms_values):.6f}-{max(vertex_rms_values):.6f}"
            if vertex_rms_values else "N/A"),
    }

    return result


# ==============================================================================
# PREDICTION CHECKING
# ==============================================================================

def check_predictions(all_results):
    """Check pre-registered predictions against results."""
    print(f"\n{'='*70}")
    print("  HPC-021A PRE-REGISTERED PREDICTION CHECK")
    print(f"{'='*70}")

    # Index results by config name
    by_config = {}
    for r in all_results:
        if "error" not in r:
            by_config[r["config"]] = r

    # ── P1: Open icosahedron still produces {5}-family peaks ──
    print("\n  P1: OPEN ICOSAHEDRON PRODUCES {5}-FAMILY PEAKS")
    if "C01" in by_config:
        s = by_config["C01"]["summary"]
        n_five = s["center_five_family_count"]
        has_any = s["has_five_family"]
        total_det_five = s["total_five_family_detectors"]
        status = "PASS" if n_five > 0 else ("PARTIAL" if has_any else "FAIL")
        print(f"    C01 (open icos): center {5}-family={n_five}, "
              f"detectors with {5}-family={total_det_five} [{status}]")
        if "C01" in by_config:
            # Show the actual {5}-family peaks found
            cd = by_config["C01"]["detectors"].get("center", {})
            five_peaks = cd.get("five_family_peaks", [])
            if five_peaks:
                for fp in five_peaks[:5]:
                    print(f"      ratio={fp['freq_ratio']:.3f} "
                          f"(near {fp['nearest_5_family']:.3f}), "
                          f"{fp['magnitude_dB']:.1f} dB")
            else:
                print(f"      No {5}-family peaks at center")
    else:
        print("    C01 not available")

    # ── P2: Open icos higher center RMS than lattice version ──
    print("\n  P2: OPEN ICOS CENTER RMS > LATTICE ICOS CENTER RMS")
    if "C01" in by_config and "C03" in by_config:
        rms_open = by_config["C01"]["summary"]["center_rms"]
        rms_fcc = by_config["C03"]["summary"]["center_rms"]
        ratio = rms_open / rms_fcc if rms_fcc > 0 else 0
        status = "PASS" if rms_open > rms_fcc else "FAIL"
        print(f"    C01 (open): {rms_open:.6f}, C03 (FCC): {rms_fcc:.6f}, "
              f"ratio={ratio:.2f}x [{status}]")
    else:
        print("    C01 or C03 not available")

    # ── P3: Sphere produces NO {5}-family peaks ──
    print("\n  P3: SPHERE PRODUCES NO {5}-FAMILY PEAKS")
    if "C06" in by_config:
        s = by_config["C06"]["summary"]
        n_five = s["center_five_family_count"]
        has_any = s["has_five_family"]
        status = "PASS" if n_five == 0 and not has_any else "FAIL"
        print(f"    C06 (sphere): center {5}-family={n_five}, "
              f"any detector={has_any} [{status}]")
        # Compare with C01
        if "C01" in by_config:
            n_five_c01 = by_config["C01"]["summary"]["center_five_family_count"]
            print(f"    Compare: C01 (icos) {5}-family={n_five_c01}, "
                  f"C06 (sphere) {5}-family={n_five}")
    else:
        print("    C06 not available")

    # ── P4: Reduced-impedance lattice higher center energy ──
    print("\n  P4: REDUCED-IMPEDANCE LATTICE > STANDARD IMPEDANCE (center energy)")
    if "C03" in by_config and "C04" in by_config:
        rms_std = by_config["C03"]["summary"]["center_rms"]
        rms_red = by_config["C04"]["summary"]["center_rms"]
        ratio = rms_red / rms_std if rms_std > 0 else 0
        status = "PASS" if rms_red > rms_std else "FAIL"
        print(f"    C03 (standard): {rms_std:.6f}, "
              f"C04 (reduced): {rms_red:.6f}, ratio={ratio:.2f}x [{status}]")
    else:
        print("    C03 or C04 not available")

    # ── P5: Each vertex detector shows different spectral pattern ──
    print("\n  P5: VERTEX DETECTORS SHOW DIFFERENT SPECTRAL PATTERNS")
    if "C01" in by_config:
        s = by_config["C01"]["summary"]
        cv = s["vertex_centroid_cv"]
        centroid_range = s["vertex_centroid_range"]
        mean_centroid = s["vertex_centroid_mean"]
        pct_range = (centroid_range / mean_centroid * 100
                    if mean_centroid > 0 else 0)
        status = "PASS" if pct_range > 10 else "FAIL"
        print(f"    C01 vertex centroids: mean={mean_centroid:.3f}, "
              f"range={centroid_range:.3f} ({pct_range:.1f}%), "
              f"CV={cv:.3f} [{status}]")
        print(f"    Vertex peak counts: {s['vertex_peak_count_range']}")
        print(f"    Vertex RMS range: {s['vertex_rms_range']}")
    else:
        print("    C01 not available")

    # ── Bonus: Cross-config comparison table ──
    print(f"\n  CROSS-CONFIG {5}-FAMILY COMPARISON:")
    print(f"  {'Config':>6} {'Enclosure':>12} {'Interior':>12} {'Drive':>10} "
          f"{'Ctr5Fam':>7} {'AnyDet5':>7} {'CtrRMS':>10}")
    print(f"  {'-'*72}")
    for cname in sorted(by_config.keys()):
        r = by_config[cname]
        s = r["summary"]
        print(f"  {cname:>6} {s['enclosure']:>12} {s['interior']:>12} "
              f"{s['drive']:>10} "
              f"{s['center_five_family_count']:>7} "
              f"{'YES' if s['has_five_family'] else 'NO':>7} "
              f"{s['center_rms']:>10.6f}")


def by_name(results, config_name):
    """Find a result by config name."""
    for r in results:
        if r.get("config") == config_name:
            return r
    return None


# ==============================================================================
# MAIN
# ==============================================================================

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="HPC-021A: 6D Open Cavity Dedicated Test")
    parser.add_argument("--grid", type=int, default=128,
                       help="Grid size N (N^3)")
    parser.add_argument("--steps", type=int, default=15000,
                       help="Simulation steps")
    parser.add_argument("--config", type=str, default=None,
                       help="Run single config (C01-C06)")
    args = parser.parse_args()

    configs = get_configs()

    print(f"{'='*70}")
    print(f"  HPC-021A: 6D OPEN CAVITY DEDICATED TEST")
    print(f"  Isolating {{5}}-family frequency conversion")
    print(f"  Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  Grid: {args.grid}^3, Steps: {args.steps}")
    print(f"{'='*70}")

    if args.config:
        # Single config
        if args.config not in configs:
            print(f"Unknown config: {args.config}. "
                  f"Available: {list(configs.keys())}")
            sys.exit(1)
        result = run_config(args.config, configs[args.config],
                           N=args.grid, n_steps=args.steps)
        outfile = (RESULTS_DIR /
                   f"hpc021a_{args.config}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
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
                    "enclosure": configs[cname]["enclosure"],
                    "interior": configs[cname]["interior"],
                    "drive": configs[cname]["drive"],
                    "error": str(e),
                })

        total_elapsed = time_mod.monotonic() - t_total

        # Save all results
        outfile = (RESULTS_DIR /
                   f"hpc021a_sweep_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        with open(outfile, "w") as f:
            json.dump(all_results, f, indent=2)

        # Print summary table
        print(f"\n{'='*70}")
        print(f"  HPC-021A SWEEP COMPLETE — {total_elapsed/60:.1f} minutes")
        print(f"{'='*70}")
        print(f"  {'Config':>6} {'Enclosure':>10} {'Interior':>12} {'Drive':>10} "
              f"{'CtrRMS':>10} {'CtrCoh':>8} {'Peaks':>6} "
              f"{'Focus':>6} {'{{5}}Fam':>6} {'Time(s)':>8}")
        print(f"  {'-'*88}")
        for r in all_results:
            if "error" in r:
                print(f"  {r['config']:>6} {r['enclosure']:>10}  "
                      f"ERROR: {r['error'][:40]}")
            else:
                s = r["summary"]
                print(f"  {r['config']:>6} {s['enclosure']:>10} "
                      f"{s['interior']:>12} "
                      f"{s['drive']:>10} "
                      f"{s['center_rms']:>10.6f} "
                      f"{s['center_coherence']:>8.4f} "
                      f"{s['center_peak_count']:>6} "
                      f"{s['focusing_ratio']:>6.2f} "
                      f"{s['center_five_family_count']:>6} "
                      f"{r['elapsed_seconds']:>8.1f}")

        # Vertex analysis for C01
        print(f"\n  VERTEX ANALYSIS (C01 — Open Icosahedron):")
        c01 = by_name(all_results, "C01")
        if c01 and "error" not in c01:
            print(f"  {'Vertex':>10} {'RMS':>10} {'Centroid':>10} "
                  f"{'Peaks':>6} {'{{5}}Fam':>6}")
            print(f"  {'-'*48}")
            for k in sorted(c01["detectors"].keys()):
                if k.startswith("vertex_"):
                    d = c01["detectors"][k]
                    print(f"  {k:>10} {d['rms_pressure']:>10.6f} "
                          f"{d['spectral_centroid_ratio']:>10.3f} "
                          f"{d['n_spectral_peaks']:>6} "
                          f"{len(d.get('five_family_peaks', [])):>6}")

        # Check predictions
        check_predictions(all_results)

        print(f"\n  Results saved: {outfile}")
