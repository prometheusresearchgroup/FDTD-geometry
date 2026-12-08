#!/usr/bin/env python3
"""
HPC-020: Dimensional Crystal Resonance — 4D/5D/6D Enclosure + Lattice
======================================================================
Date: 2026-03-24
Test description: HPC-020_test_description.txt (pre-registered)

Tests how 4D, 5D, and 6D geometries process the same {2,3} frequency
input through their native crystal lattices. Observes center behavior.

Enclosures:
  4D → 24-cell projection (cuboctahedron hull) + BCC lattice
  5D → 5-simplex projection (trigonal antiprism) + A7 lattice
  6D → 6-orthoplex projection (icosahedron hull) + FCC lattice

All configs use 3 sources at 120° on the equatorial plane.
Round 1: single f0 pulsed.  Round 2: three frequencies (6:4:3) pulsed.

Uses PhononicFDTD3D engine (real acoustic physics).

Usage:
    python3 HPC-020_dimensional_crystal_resonance.py                # Quick (128^3)
    python3 HPC-020_dimensional_crystal_resonance.py --grid 200 --steps 30000  # Production
    python3 HPC-020_dimensional_crystal_resonance.py --config C03    # Single config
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

RESULTS_DIR = _script_dir / "results_hpc020"
RESULTS_DIR.mkdir(exist_ok=True)

PHI = (1 + math.sqrt(5)) / 2
SQRT2 = math.sqrt(2)
SQRT3 = math.sqrt(3)


# ══════════════════════════════════════════════════════════════════════════════
# POLYTOPE PROJECTIONS → 3D ENCLOSURE VERTICES
# ══════════════════════════════════════════════════════════════════════════════

def get_24cell_hull_vertices():
    """24-cell projected to 3D via drop-w.
    Convex hull = cuboctahedron (14 faces: 8 tri + 6 square)."""
    verts = []
    # Shell 1: cube corners (from half-integer 4D vertices with w=±0.5)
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
    Projection preserves the 3-pair structure → trigonal antiprism.
    Two staggered equilateral triangles = A7 unit cell geometry."""
    verts = []
    h = 0.5  # Half-height of antiprism
    r = 1.0  # Equatorial radius

    # Upper triangle: 3 vertices at z=+h, 120° apart
    for k in range(3):
        angle = 2 * math.pi * k / 3
        verts.append([r * math.cos(angle), r * math.sin(angle), h])

    # Lower triangle: 3 vertices at z=-h, rotated 60°
    for k in range(3):
        angle = 2 * math.pi * k / 3 + math.pi / 3  # 60° offset
        verts.append([r * math.cos(angle), r * math.sin(angle), -h])

    return np.array(verts)


def get_6orthoplex_hull_vertices():
    """6-orthoplex (12 vertices) projected to 3D via icosahedral mapping.
    Maps 6 antipodal pairs to 6 axes of an icosahedron → icosahedral hull.
    {5} becomes structural at 6D; icosahedron IS the {5}-symmetric 3D shape."""
    # Icosahedron has 6 axes through antipodal vertex pairs.
    # The 12 icosahedron vertices at unit radius:
    verts = []

    # Top and bottom poles
    verts.append([0.0, 0.0, 1.0])
    verts.append([0.0, 0.0, -1.0])

    # Upper ring of 5 vertices
    theta_upper = math.atan(0.5)  # ~26.57°, latitude of upper ring
    z_u = math.sin(theta_upper)
    r_u = math.cos(theta_upper)
    for k in range(5):
        angle = 2 * math.pi * k / 5
        verts.append([r_u * math.cos(angle), r_u * math.sin(angle), z_u])

    # Lower ring of 5 vertices (rotated 36° = pi/5)
    z_l = -z_u
    for k in range(5):
        angle = 2 * math.pi * k / 5 + math.pi / 5
        verts.append([r_u * math.cos(angle), r_u * math.sin(angle), z_l])

    return np.array(verts)


# ══════════════════════════════════════════════════════════════════════════════
# ENCLOSURE MASK BUILDERS
# ══════════════════════════════════════════════════════════════════════════════

def _point_in_convex_hull_approx(point, hull_verts, normals, offsets):
    """Check if point is inside convex hull using precomputed half-planes."""
    # point · normal_i <= offset_i for all faces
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
        # Fallback: use the centroid-based approach
        # For each face (triplet), compute outward normal
        # This is expensive but only runs once
        centroid = hull_verts.mean(axis=0)
        normals = []
        offsets = []
        n = len(hull_verts)
        # Brute force: for each triplet, check if it's a face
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
                    # Ensure outward-pointing (away from centroid)
                    if np.dot(normal, centroid) > d:
                        normal = -normal
                        d = -d
                    # Check all other vertices are on the inside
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

    The hull vertices are normalized to [-1, 1] range and scaled to fill
    cavity_radius_frac of the grid.

    Uses vectorized numpy for performance (128^3 = 2M cells).
    """
    center = N // 2
    R = cavity_radius_frac * N

    # Normalize hull vertices to unit sphere
    max_r = np.max(np.linalg.norm(hull_verts, axis=1))
    hull_norm = hull_verts / max_r  # Now all within unit sphere

    # Compute hull face equations
    normals, offsets = _compute_hull_planes(hull_norm)

    # Vectorized: build coordinate arrays
    coords = np.mgrid[0:N, 0:N, 0:N].astype(np.float64)
    # Shape: (3, N, N, N) → transform to normalized coordinates
    coords[0] = (coords[0] - center) / R
    coords[1] = (coords[1] - center) / R
    coords[2] = (coords[2] - center) / R

    # For each face plane, check all points at once
    # point · normal_i <= offset_i for ALL faces → inside hull
    # Reshape coords to (N*N*N, 3) for matrix multiply
    pts_flat = coords.reshape(3, -1).T  # (N^3, 3)

    # dots[i, f] = point_i · normal_f
    dots = pts_flat @ normals.T  # (N^3, n_faces)

    # Point is inside if ALL face constraints are satisfied
    inside = np.all(dots <= offsets[np.newaxis, :] + 1e-10, axis=1)

    mask = inside.reshape(N, N, N)

    return mask, hull_norm


# ══════════════════════════════════════════════════════════════════════════════
# CRYSTAL LATTICE GENERATORS
# ══════════════════════════════════════════════════════════════════════════════

def generate_bcc_lattice(enclosure_radius, spacing_factor=4):
    """Generate BCC lattice points within a sphere of given radius.
    Coordination 8 = 2^3 (pure {2,3}).

    Returns list of (x, y, z) positions (normalized to [-1, 1]).
    """
    a = 1.0 / spacing_factor  # Lattice constant (normalized)
    points = []

    # Simple cubic grid
    n_cells = spacing_factor + 1
    for ix in range(-n_cells, n_cells + 1):
        for iy in range(-n_cells, n_cells + 1):
            for iz in range(-n_cells, n_cells + 1):
                # Corner atom
                p = np.array([ix * a, iy * a, iz * a])
                if np.linalg.norm(p) <= 1.0:
                    points.append(p)
                # Body-center atom
                p_bcc = np.array([(ix + 0.5) * a, (iy + 0.5) * a, (iz + 0.5) * a])
                if np.linalg.norm(p_bcc) <= 1.0:
                    points.append(p_bcc)

    return np.array(points) if points else np.empty((0, 3))


def generate_a7_lattice(enclosure_radius, spacing_factor=3.5):
    """Generate A7 rhombohedral (puckered bilayer) lattice points.
    Coordination 6 = 2 × 3. Two interleaved triangular sublattices.

    The A7 structure: upper triangle + lower triangle, offset by pucker
    height and rotated 60°. This IS the 5-simplex projection.

    Returns list of (x, y, z) positions (normalized to [-1, 1]).
    """
    a = 1.0 / spacing_factor  # In-plane spacing
    pucker = 0.15  # Pucker height (fraction of enclosure, from Bi scaling)
    points = []

    n_cells = int(spacing_factor) + 2

    for ix in range(-n_cells, n_cells + 1):
        for iy in range(-n_cells, n_cells + 1):
            for layer in range(2):
                # Triangular lattice positions
                x = ix * a + (iy * 0.5 * a if layer == 0 else (iy + 0.5) * 0.5 * a)
                y = iy * a * SQRT3 / 2
                z = pucker if layer == 0 else -pucker

                # Layer 1 (upper): shifted by 1/3 of lattice vector for A7
                if layer == 1:
                    x += a / 3.0
                    y += a * SQRT3 / 6.0

                p = np.array([x, y, z])
                if np.linalg.norm(p) <= 1.0:
                    points.append(p)

    # Stack multiple bilayers vertically
    all_points = []
    n_bilayers = int(1.0 / (2 * pucker)) + 1
    for bl in range(-n_bilayers, n_bilayers + 1):
        z_offset = bl * 2 * pucker * 2.0  # Bilayer repeat distance
        for p in points:
            p_shifted = p.copy()
            p_shifted[2] += z_offset
            if np.linalg.norm(p_shifted) <= 1.0:
                all_points.append(p_shifted)

    # Deduplicate close points
    if all_points:
        all_points = np.array(all_points)
        # Simple dedup: round to 3 decimals
        _, idx = np.unique(np.round(all_points, 3), axis=0, return_index=True)
        all_points = all_points[idx]

    return np.array(all_points) if len(all_points) > 0 else np.empty((0, 3))


def generate_fcc_lattice(enclosure_radius, spacing_factor=4):
    """Generate FCC lattice points within a sphere of given radius.
    Coordination 12 = 2^2 × 3.

    Returns list of (x, y, z) positions (normalized to [-1, 1]).
    """
    a = 1.0 / spacing_factor  # Lattice constant (normalized)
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


# ══════════════════════════════════════════════════════════════════════════════
# MATERIAL BUILDER: ENCLOSURE + LATTICE
# ══════════════════════════════════════════════════════════════════════════════

def build_materials(N, dx, geometry_name, cavity_radius_frac=0.35):
    """Build rho and K arrays for enclosure + internal crystal lattice.

    Returns: rho, K, mask, lattice_info dict
    """
    center = N // 2
    R = cavity_radius_frac * N

    # Get enclosure and lattice based on geometry
    if geometry_name == "4D":
        hull_verts = get_24cell_hull_vertices()
        lattice_points = generate_bcc_lattice(1.0, spacing_factor=4)
        lattice_name = "BCC"
        coord_num = 8
    elif geometry_name == "5D":
        hull_verts = get_5simplex_hull_vertices()
        lattice_points = generate_a7_lattice(1.0, spacing_factor=3)
        lattice_name = "A7"
        coord_num = 6
    elif geometry_name == "6D":
        hull_verts = get_6orthoplex_hull_vertices()
        lattice_points = generate_fcc_lattice(1.0, spacing_factor=4)
        lattice_name = "FCC"
        coord_num = 12
    else:
        raise ValueError(f"Unknown geometry: {geometry_name}")

    # Build enclosure mask
    print(f"  Building {geometry_name} enclosure ({hull_verts.shape[0]} vertices)...")
    mask, hull_norm = build_enclosure_mask(N, hull_verts, cavity_radius_frac)

    # Start with rigid walls everywhere
    rho = np.full((N, N, N), 10.0, dtype=np.float64)
    K = np.full((N, N, N), 100.0, dtype=np.float64)

    # Inside enclosure: resonant medium
    rho[mask] = 1.0
    K[mask] = 1.0

    # Place crystal lattice scatterers inside the enclosure
    rod_radius = 0.04  # Fraction of enclosure radius
    rod_radius_cells = max(1, int(rod_radius * R))
    n_lattice_placed = 0

    # Precompute hull planes once for lattice filtering
    hull_normals, hull_offsets = _compute_hull_planes(hull_norm)

    # Filter lattice points to those inside the hull
    for lp in lattice_points:
        # Check if lattice point is inside hull
        if not _point_in_convex_hull_approx(lp, hull_norm,
                                            hull_normals, hull_offsets):
            continue

        # Convert to grid coordinates
        gi = int(center + lp[0] * R)
        gj = int(center + lp[1] * R)
        gk = int(center + lp[2] * R)

        # Skip if too close to center (leave center clear for observation)
        if abs(gi - center) <= 2 and abs(gj - center) <= 2 and abs(gk - center) <= 2:
            continue

        # Place spherical scatterer
        for di in range(-rod_radius_cells, rod_radius_cells + 1):
            for dj in range(-rod_radius_cells, rod_radius_cells + 1):
                for dk in range(-rod_radius_cells, rod_radius_cells + 1):
                    if di*di + dj*dj + dk*dk <= rod_radius_cells * rod_radius_cells:
                        ii, jj, kk = gi + di, gj + dj, gk + dk
                        if 0 <= ii < N and 0 <= jj < N and 0 <= kk < N:
                            if mask[ii, jj, kk]:  # Only inside enclosure
                                rho[ii, jj, kk] = 15.0
                                K[ii, jj, kk] = 15.0
                                n_lattice_placed += 1

    n_cavity = mask.sum()
    n_total = N ** 3
    print(f"  {geometry_name} enclosure: {n_cavity:,} cavity cells "
          f"({100*n_cavity/n_total:.1f}% of grid)")
    print(f"  {lattice_name} lattice: {len(lattice_points)} points generated, "
          f"{n_lattice_placed:,} scatterer cells placed")

    lattice_info = {
        "geometry": geometry_name,
        "lattice": lattice_name,
        "coordination": coord_num,
        "hull_vertices": hull_verts.shape[0],
        "lattice_points_total": len(lattice_points),
        "scatterer_cells": n_lattice_placed,
        "cavity_cells": int(n_cavity),
    }

    return rho, K, mask, lattice_info


# ══════════════════════════════════════════════════════════════════════════════
# SOURCE PLACEMENT: 3 × 120° ON EQUATORIAL PLANE
# ══════════════════════════════════════════════════════════════════════════════

def get_source_positions_120(hull_verts, hull_norm):
    """Find 3 source positions at 120° on the enclosure's equatorial plane.

    Procedure: find the equatorial cross-section (z≈0), then inscribe the
    largest equilateral triangle. The 3 vertices, projected onto the
    enclosure wall, become the source positions.

    Returns list of 3 normalized positions.
    """
    # Precompute hull planes once
    hull_normals, hull_offsets = _compute_hull_planes(hull_norm)

    source_positions = []

    for k in range(3):
        angle = 2 * math.pi * k / 3  # 0°, 120°, 240°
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

        # Place source at 90% of max radius (inside the wall)
        source_positions.append(direction * r_max * 0.90)

    return source_positions


# ══════════════════════════════════════════════════════════════════════════════
# DETECTOR PLACEMENT
# ══════════════════════════════════════════════════════════════════════════════

def get_detector_positions(source_positions):
    """Detector positions for HPC-020.

    18 detectors total:
      1 center
      6 face midpoints (±x, ±y, ±z at 0.7 radius)
      8 body diagonals (at 0.35 radius)
      3 source-adjacent (0.1 radius inward from each source)
    """
    detectors = []

    # 1. Center (the primary observation point)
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
                     f"diag_{'+' if sx>0 else '-'}"
                     f"{'+' if sy>0 else '-'}"
                     f"{'+' if sz>0 else '-'}"))

    # 4. Three source-adjacent detectors
    for i, sp in enumerate(source_positions):
        # 0.1 radius inward from source toward center
        direction = sp / (np.linalg.norm(sp) + 1e-10)
        det_pos = sp - direction * 0.15  # Slightly inward
        detectors.append((det_pos.tolist(), f"src_adj_{i}"))

    return detectors


# ══════════════════════════════════════════════════════════════════════════════
# CONFIGURATION DEFINITIONS
# ══════════════════════════════════════════════════════════════════════════════

def get_configs():
    """Define all 6 test configurations."""
    configs = {}

    # C01: 4D single-freq
    configs["C01"] = {
        "geometry": "4D",
        "drive": "single",
        "desc": "4D (24-cell + BCC), single f0 pulsed",
    }

    # C02: 4D three-freq
    configs["C02"] = {
        "geometry": "4D",
        "drive": "three_freq",
        "desc": "4D (24-cell + BCC), 6:4:3 three-freq pulsed",
    }

    # C03: 5D single-freq
    configs["C03"] = {
        "geometry": "5D",
        "drive": "single",
        "desc": "5D (5-simplex + A7), single f0 pulsed",
    }

    # C04: 5D three-freq
    configs["C04"] = {
        "geometry": "5D",
        "drive": "three_freq",
        "desc": "5D (5-simplex + A7), 6:4:3 three-freq pulsed",
    }

    # C05: 6D single-freq
    configs["C05"] = {
        "geometry": "6D",
        "drive": "single",
        "desc": "6D (6-orthoplex + FCC), single f0 pulsed",
    }

    # C06: 6D three-freq
    configs["C06"] = {
        "geometry": "6D",
        "drive": "three_freq",
        "desc": "6D (6-orthoplex + FCC), 6:4:3 three-freq pulsed",
    }

    return configs


# ══════════════════════════════════════════════════════════════════════════════
# ENGINE SETUP AND RUN
# ══════════════════════════════════════════════════════════════════════════════

def run_config(config_name, config, N=128, n_steps=15000):
    """Run a single configuration."""
    print(f"\n{'='*70}")
    print(f"  CONFIG {config_name}: {config['desc']}")
    print(f"  Grid: {N}^3, Steps: {n_steps}")
    print(f"{'='*70}")

    dx = 1.0 / N
    cavity_frac = 0.35

    # Build enclosure + lattice
    geometry = config["geometry"]
    rho, K, mask, lattice_info = build_materials(N, dx, geometry, cavity_frac)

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

    # ── Get enclosure hull for source placement ──
    if geometry == "4D":
        hull_verts = get_24cell_hull_vertices()
    elif geometry == "5D":
        hull_verts = get_5simplex_hull_vertices()
    else:
        hull_verts = get_6orthoplex_hull_vertices()

    max_r = np.max(np.linalg.norm(hull_verts, axis=1))
    hull_norm = hull_verts / max_r

    # ── Place 3 sources at 120° ──
    source_positions = get_source_positions_120(hull_verts, hull_norm)

    def pos_to_grid(pos_norm):
        """Convert normalized position to grid index."""
        return [int(center + p * R) for p in pos_norm]

    n_sources = 0
    for i, spos in enumerate(source_positions):
        gpos = pos_to_grid(spos)
        # Clamp to grid
        gpos = [max(1, min(g, N - 2)) for g in gpos]

        if config["drive"] == "single":
            # Single frequency pulsed
            wf = PulsedSource(freq=f0, t_ratio=0.3)
        else:
            # Three frequencies: 6:4:3 ratio = f0, (4/3)*f0, (3/2)*f0
            # Each source gets a different frequency from the set
            freq_ratios = [1.0, 4.0/3.0, 3.0/2.0]
            freq = f0 * freq_ratios[i]
            wf = PulsedSource(freq=freq, t_ratio=0.3)

        engine.add_source(gpos[0], gpos[1], gpos[2],
                         waveform=wf, amplitude=1.0)
        n_sources += 1

    print(f"  Sources placed: {n_sources} at 120° separation")
    for i, sp in enumerate(source_positions):
        gp = pos_to_grid(sp)
        if config["drive"] == "three_freq":
            freq_ratios = [1.0, 4.0/3.0, 3.0/2.0]
            print(f"    Source {i}: grid ({gp[0]},{gp[1]},{gp[2]}), "
                  f"freq={f0 * freq_ratios[i]:.2f} ({freq_ratios[i]:.3f}×f0)")
        else:
            print(f"    Source {i}: grid ({gp[0]},{gp[1]},{gp[2]}), freq={f0:.2f}")

    # ── Place detectors ──
    det_positions = get_detector_positions(source_positions)
    for pos_norm, label in det_positions:
        if isinstance(pos_norm, list):
            pos = pos_norm
        else:
            pos = pos_norm.tolist()
        gpos = pos_to_grid(pos)
        gpos = [max(1, min(g, N - 2)) for g in gpos]
        engine.add_detector(gpos[0], gpos[1], gpos[2], label=label)

    print(f"  Detectors placed: {len(det_positions)}")

    # ── Run simulation ──
    t_start = time_mod.monotonic()

    for step in range(n_steps):
        engine.step()

        if step > 0 and step % (n_steps // 10) == 0:
            pct = 100 * step / n_steps
            elapsed = time_mod.monotonic() - t_start
            p_max = float(np.max(np.abs(engine.p)))
            # Energy at center
            ci, cj, ck = center, center, center
            p_center = float(engine.p[ci, cj, ck])
            print(f"    {pct:.0f}% (step {step}, p_max={p_max:.4e}, "
                  f"p_center={p_center:.4e}, {elapsed:.1f}s)")

    elapsed = time_mod.monotonic() - t_start
    print(f"  Complete: {elapsed:.1f}s ({elapsed/60:.1f} min)")

    # ── Collect results ──
    result = collect_results(engine, config_name, config, f0, elapsed,
                            lattice_info, source_positions)

    return result


# ══════════════════════════════════════════════════════════════════════════════
# RESULTS COLLECTION AND ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════

def collect_results(engine, config_name, config, f0, elapsed,
                   lattice_info, source_positions):
    """Collect and analyze detector data with focus on center behavior."""

    result = {
        "config": config_name,
        "description": config["desc"],
        "geometry": config["geometry"],
        "drive": config["drive"],
        "elapsed_seconds": round(elapsed, 2),
        "f0": f0,
        "lattice_info": lattice_info,
        "source_positions": [sp.tolist() for sp in source_positions],
        "detectors": {},
    }

    center_data = None
    all_coherences = []
    all_peak_freqs = []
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
        peak_intensity = float(np.max(ts ** 2))  # |p|^2

        all_coherences.append(autocorr)
        all_rms.append(rms_pressure)

        # Check for {5}-family frequencies in peaks
        five_family = []
        for p in peaks:
            r = p["freq_ratio"]
            # Check if close to a {5}-family multiple
            for mult in [5, 10, 5/2, 5/3, 15, 20, 25]:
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
            "peak_frequencies": peaks[:30],  # Top 30
            "five_family_peaks": five_family,
        }

        result["detectors"][det.label] = det_result
        all_peak_freqs.extend([p["freq_ratio"] for p in peaks])

        if det.label == "center":
            center_data = det_result

    # ── Summary metrics ──
    # Diagonal detector average (for focusing ratio)
    diag_rms = [result["detectors"][k]["rms_pressure"]
                for k in result["detectors"]
                if k.startswith("diag_")]
    diag_rms_mean = float(np.mean(diag_rms)) if diag_rms else 0

    center_rms = center_data["rms_pressure"] if center_data else 0
    focusing_ratio = (center_rms / diag_rms_mean) if diag_rms_mean > 0 else 0

    result["summary"] = {
        "geometry": config["geometry"],
        "drive": config["drive"],
        "mean_coherence": float(np.mean(all_coherences)) if all_coherences else 0,
        "center_coherence": center_data["coherence"] if center_data else 0,
        "center_rms": center_rms,
        "center_peak_intensity": center_data["peak_intensity"] if center_data else 0,
        "center_spectral_centroid_ratio": (
            center_data["spectral_centroid_ratio"] if center_data else 0),
        "center_peak_count": (
            center_data["n_spectral_peaks"] if center_data else 0),
        "diag_rms_mean": diag_rms_mean,
        "focusing_ratio": focusing_ratio,
        "total_spectral_peaks": len(all_peak_freqs),
        "unique_freq_ratios": len(set(round(f, 1) for f in all_peak_freqs)),
        "has_five_family": any(
            len(d.get("five_family_peaks", [])) > 0
            for d in result["detectors"].values()
        ),
        "center_five_family_count": (
            len(center_data["five_family_peaks"]) if center_data else 0),
    }

    return result


# ══════════════════════════════════════════════════════════════════════════════
# PREDICTION CHECKING
# ══════════════════════════════════════════════════════════════════════════════

def check_predictions(all_results):
    """Check pre-registered predictions against results."""
    print(f"\n{'='*70}")
    print("  HPC-020 PRE-REGISTERED PREDICTION CHECK")
    print(f"{'='*70}")

    # Organize by geometry and drive
    by_geo = {}
    for r in all_results:
        if "error" in r:
            continue
        key = (r["geometry"], r["drive"])
        by_geo[key] = r["summary"]

    # ── P1: Center focusing in all geometries ──
    print("\n  P1: CENTER FOCUSING (|p|^2_center > 2× mean diagonal)")
    for geo in ["4D", "5D", "6D"]:
        for drive in ["single", "three_freq"]:
            key = (geo, drive)
            if key in by_geo:
                s = by_geo[key]
                ratio = s["focusing_ratio"]
                status = "PASS" if ratio > 2.0 else "FAIL"
                print(f"    {geo} {drive:>10}: focusing={ratio:.2f}x [{status}]")

    # ── P2: 4D strongest coherence ──
    print("\n  P2: 4D STRONGEST COHERENCE")
    for drive in ["single", "three_freq"]:
        cohs = {}
        for geo in ["4D", "5D", "6D"]:
            key = (geo, drive)
            if key in by_geo:
                cohs[geo] = by_geo[key]["center_coherence"]
        if len(cohs) == 3:
            best = max(cohs, key=cohs.get)
            status = "PASS" if best == "4D" else "FAIL"
            print(f"    {drive:>10}: 4D={cohs.get('4D',0):.4f}, "
                  f"5D={cohs.get('5D',0):.4f}, 6D={cohs.get('6D',0):.4f} [{status}]")

    # ── P3: 5D simplest spectrum ──
    print("\n  P3: 5D SIMPLEST SPECTRUM (fewest peaks)")
    for drive in ["single", "three_freq"]:
        peaks = {}
        for geo in ["4D", "5D", "6D"]:
            key = (geo, drive)
            if key in by_geo:
                peaks[geo] = by_geo[key]["center_peak_count"]
        if len(peaks) == 3:
            simplest = min(peaks, key=peaks.get)
            status = "PASS" if simplest == "5D" else "FAIL"
            print(f"    {drive:>10}: 4D={peaks.get('4D',0)}, "
                  f"5D={peaks.get('5D',0)}, 6D={peaks.get('6D',0)} [{status}]")

    # ── P4: 6D richest spectrum + {5}-family ──
    print("\n  P4: 6D RICHEST SPECTRUM + {5}-FAMILY")
    for drive in ["single", "three_freq"]:
        peaks = {}
        fives = {}
        for geo in ["4D", "5D", "6D"]:
            key = (geo, drive)
            if key in by_geo:
                peaks[geo] = by_geo[key]["center_peak_count"]
                fives[geo] = by_geo[key]["center_five_family_count"]
        if len(peaks) == 3:
            richest = max(peaks, key=peaks.get)
            status_rich = "PASS" if richest == "6D" else "FAIL"
            status_five = "PASS" if fives.get("6D", 0) > 0 else "FAIL"
            print(f"    {drive:>10}: richest={richest} [{status_rich}], "
                  f"6D {5}-family={fives.get('6D',0)} [{status_five}]")

    # ── P5: Three-freq > single-freq ──
    print("\n  P5: THREE-FREQ > SINGLE-FREQ (center intensity)")
    for geo in ["4D", "5D", "6D"]:
        single_key = (geo, "single")
        three_key = (geo, "three_freq")
        if single_key in by_geo and three_key in by_geo:
            s1 = by_geo[single_key]["center_rms"]
            s3 = by_geo[three_key]["center_rms"]
            ratio = s3 / s1 if s1 > 0 else 0
            status = "PASS" if ratio > 1.0 else "FAIL"
            print(f"    {geo}: single={s1:.6f}, three={s3:.6f}, "
                  f"ratio={ratio:.2f}x [{status}]")

    # ── P6: Distinct spectral fingerprints ──
    print("\n  P6: DISTINCT SPECTRAL FINGERPRINTS")
    for drive in ["single", "three_freq"]:
        centroids = {}
        for geo in ["4D", "5D", "6D"]:
            key = (geo, drive)
            if key in by_geo:
                centroids[geo] = by_geo[key]["center_spectral_centroid_ratio"]
        if len(centroids) == 3:
            vals = list(centroids.values())
            mean_c = np.mean(vals)
            max_diff = max(abs(a - b) for a in vals for b in vals)
            pct_diff = max_diff / mean_c * 100 if mean_c > 0 else 0
            status = "PASS" if pct_diff > 10 else "FAIL"
            print(f"    {drive:>10}: 4D={centroids.get('4D',0):.2f}, "
                  f"5D={centroids.get('5D',0):.2f}, 6D={centroids.get('6D',0):.2f} "
                  f"(max diff={pct_diff:.1f}%) [{status}]")

    # ── P7: Energy ordering ──
    print("\n  P7: CENTER ENERGY ORDERING (exploratory)")
    for drive in ["single", "three_freq"]:
        energies = {}
        for geo in ["4D", "5D", "6D"]:
            key = (geo, drive)
            if key in by_geo:
                energies[geo] = by_geo[key]["center_peak_intensity"]
        if len(energies) == 3:
            ordering = sorted(energies, key=energies.get, reverse=True)
            print(f"    {drive:>10}: {' > '.join(ordering)} "
                  f"({', '.join(f'{g}={energies[g]:.6f}' for g in ordering)})")


# ══════════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="HPC-020: Dimensional Crystal Resonance — 4D/5D/6D")
    parser.add_argument("--grid", type=int, default=128,
                       help="Grid size N (N^3)")
    parser.add_argument("--steps", type=int, default=15000,
                       help="Simulation steps")
    parser.add_argument("--config", type=str, default=None,
                       help="Run single config (C01-C06)")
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
                   f"hpc020_{args.config}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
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
                    "drive": configs[cname]["drive"],
                    "error": str(e),
                })

        total_elapsed = time_mod.monotonic() - t_total

        # Save all results
        outfile = (RESULTS_DIR /
                   f"hpc020_sweep_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        with open(outfile, "w") as f:
            json.dump(all_results, f, indent=2)

        # Print summary table
        print(f"\n{'='*70}")
        print(f"HPC-020 SWEEP COMPLETE — {total_elapsed/60:.1f} minutes")
        print(f"{'='*70}")
        print(f"{'Config':>6} {'Geometry':>4} {'Drive':>10} "
              f"{'CtrRMS':>10} {'CtrCoh':>8} {'Peaks':>6} "
              f"{'Focus':>6} {'{5}Fam':>6} {'Time(s)':>8}")
        print("-" * 76)
        for r in all_results:
            if "error" in r:
                print(f"{r['config']:>6} {r['geometry']:>4}  "
                      f"ERROR: {r['error'][:40]}")
            else:
                s = r["summary"]
                print(f"{r['config']:>6} {s['geometry']:>4} "
                      f"{s['drive']:>10} "
                      f"{s['center_rms']:>10.6f} "
                      f"{s['center_coherence']:>8.4f} "
                      f"{s['center_peak_count']:>6} "
                      f"{s['focusing_ratio']:>6.2f} "
                      f"{s['center_five_family_count']:>6} "
                      f"{r['elapsed_seconds']:>8.1f}")

        # Check predictions
        check_predictions(all_results)

        print(f"\nResults saved: {outfile}")
