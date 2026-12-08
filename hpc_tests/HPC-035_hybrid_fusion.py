#!/usr/bin/env python3
"""
HPC-035: HYBRID FUSION CONFINEMENT GEOMETRIES
==========================================================================
Date: 2026-04-04
Depends on: HPC-034 (concentration vs coherence trade-off),
            HPC-033 (lattice resonance engine),
            Patent 1 (TPU chain), Patent 2 (bicone 35 deg),
            HPC-027 (bicone optimal angle)
Protocol: [Test Description First] -- pre-registered before coding

QUESTION: Which hybrid geometry maximizes the FUSION MERIT FIGURE
(concentration x coherence x Q-factor) by combining the torus's
11,039x concentration with the 24-cell's 0.995 coherence?

FIVE HYBRID CONFIGURATIONS:
  C1: Torus + 6 bicone injectors (tips inward)
  C2: 24-cell shell + 6 bicone vertices (octahedral subset)
  C3: Polyhedral chain ring (6 x ico-channel-tetra)
  C4: Torus + internal baffles at 70.53 deg
  C5: Torus + connected bicone chain (C1 + channels)

FOUR REFERENCES (single shapes):
  R1: Plain torus
  R2: Plain 24-cell projection (cuboctahedron-like, 14 vertices)
  R3: Plain sphere (42 sampled vertices)
  R4: Single bicone (35 deg half-angle)

MERIT FIGURE = concentration x coherence x Q_max

Usage:
    python3 HPC-035_hybrid_fusion.py
    python3 HPC-035_hybrid_fusion.py --grid 128 --steps 5000
    python3 HPC-035_hybrid_fusion.py --grid 64 --steps 2000
"""

import argparse
import json
import math
import time as time_mod
import traceback
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from scipy.ndimage import binary_dilation
from scipy.spatial import ConvexHull

# ==============================================================================
# IMPORT EMFDTD3D ENGINE FROM HPC-033 (same exec approach as HPC-033B / HPC-034)
# ==============================================================================

SCRIPT_DIR = Path(__file__).parent
RESULTS_DIR = SCRIPT_DIR / "results_hpc035"
RESULTS_DIR.mkdir(exist_ok=True)

hpc033_path = SCRIPT_DIR / "HPC-033_lattice_resonance.py"
with open(hpc033_path) as f:
    hpc033_source = f.read()

hpc033_defs = hpc033_source.split("if __name__")[0]
hpc033_defs = hpc033_defs.replace("Path(__file__).parent", f"Path('{SCRIPT_DIR}')")
hpc033_defs = hpc033_defs.replace("__file__", f"'{hpc033_path}'")

hpc033_ns = {"__name__": "hpc033_imported", "__builtins__": __builtins__}
exec(compile(hpc033_defs, str(hpc033_path), "exec"), hpc033_ns)

# Extract engine and analysis functions
EMFDTD3D = hpc033_ns["EMFDTD3D"]
C_LIGHT = hpc033_ns.get("C_LIGHT", 3.0e8)
MU_0 = hpc033_ns.get("MU_0", 4 * np.pi * 1e-7)
EPS_0 = hpc033_ns.get("EPS_0", 8.854e-12)
compute_fft_spectrum = hpc033_ns["compute_fft_spectrum"]
find_peaks = hpc033_ns["find_peaks"]
compute_q_factor = hpc033_ns["compute_q_factor"]
compute_phase_coherence = hpc033_ns["compute_phase_coherence"]
_sphere_mask = hpc033_ns["_sphere_mask"]


# ==============================================================================
# GEOMETRY PRIMITIVES
# ==============================================================================

def _clamp(val, lo, hi):
    """Clamp integer to [lo, hi]."""
    return max(lo, min(hi, int(round(val))))


def _torus_interior_mask(N, major_frac=0.4, minor_frac=0.15):
    """Return boolean mask for torus interior (free space inside torus tube).

    The torus lies in the z=center plane, with the ring axis along z.
    major_frac, minor_frac are fractions of N.
    """
    center = N // 2
    R_major = major_frac * N
    R_minor = minor_frac * N

    z, y, x = np.ogrid[0:N, 0:N, 0:N]
    dx = x.astype(float) - center
    dy = y.astype(float) - center
    dz = z.astype(float) - center
    rho = np.sqrt(dx**2 + dy**2)  # distance from z-axis

    d_torus = np.sqrt((rho - R_major)**2 + dz**2)
    interior = d_torus <= R_minor

    return interior, R_major, R_minor


def _torus_wall_mask(N, major_frac=0.4, minor_frac=0.15, wall_cells=2):
    """Return (wall_mask, interior_mask, R_major, R_minor)."""
    center = N // 2
    R_major = major_frac * N
    R_minor = minor_frac * N

    z, y, x = np.ogrid[0:N, 0:N, 0:N]
    dx = x.astype(float) - center
    dy = y.astype(float) - center
    dz = z.astype(float) - center
    rho = np.sqrt(dx**2 + dy**2)

    d_torus = np.sqrt((rho - R_major)**2 + dz**2)
    interior = d_torus <= R_minor
    outer = d_torus <= (R_minor + wall_cells)
    wall = outer & ~interior

    return wall, interior, R_major, R_minor


def _bicone_mask(N, apex_pos, direction, half_angle_deg=35.0, height=None):
    """Build a bicone (double cone) mask.

    Parameters:
        N: grid size
        apex_pos: (x, y, z) position of the apex (tip) in grid coords
        direction: unit vector pointing FROM apex TOWARD the base (axis direction)
        half_angle_deg: half-angle of the cone
        height: total height of bicone along axis. If None, defaults to N/8.

    Returns: boolean mask (True = bicone interior / free space region)
    """
    if height is None:
        height = N / 8.0

    half_angle = math.radians(half_angle_deg)
    tan_ha = math.tan(half_angle)

    apex = np.array(apex_pos, dtype=float)
    d = np.array(direction, dtype=float)
    d = d / np.linalg.norm(d)

    # Build coordinate arrays
    zz, yy, xx = np.mgrid[0:N, 0:N, 0:N]
    px = xx.astype(float) - apex[0]
    py = yy.astype(float) - apex[1]
    pz = zz.astype(float) - apex[2]

    # Project onto axis: distance along axis from apex
    proj = px * d[0] + py * d[1] + pz * d[2]

    # Perpendicular distance from axis
    perp_x = px - proj * d[0]
    perp_y = py - proj * d[1]
    perp_z = pz - proj * d[2]
    perp_dist = np.sqrt(perp_x**2 + perp_y**2 + perp_z**2)

    # Bicone: two cones sharing apex, opening in both directions
    # Along positive direction: cone opens from apex with half_angle
    # Along negative direction: mirror cone
    # At distance |proj| from apex, the radius is |proj| * tan(half_angle)
    allowed_radius = np.abs(proj) * tan_ha

    # Inside bicone if: perpendicular distance <= allowed radius AND within height
    inside = (perp_dist <= allowed_radius) & (np.abs(proj) <= height / 2.0)

    return inside


def _cylinder_mask(N, p1, p2, radius):
    """Build a cylinder mask between two points.

    Returns boolean mask (True = inside cylinder).
    """
    p1 = np.array(p1, dtype=float)
    p2 = np.array(p2, dtype=float)
    axis = p2 - p1
    length = np.linalg.norm(axis)
    if length < 0.5:
        return np.zeros((N, N, N), dtype=bool)
    d = axis / length

    zz, yy, xx = np.mgrid[0:N, 0:N, 0:N]
    px = xx.astype(float) - p1[0]
    py = yy.astype(float) - p1[1]
    pz = zz.astype(float) - p1[2]

    proj = px * d[0] + py * d[1] + pz * d[2]

    perp_x = px - proj * d[0]
    perp_y = py - proj * d[1]
    perp_z = pz - proj * d[2]
    perp_dist = np.sqrt(perp_x**2 + perp_y**2 + perp_z**2)

    inside = (perp_dist <= radius) & (proj >= 0) & (proj <= length)
    return inside


def _convex_hull_interior(N, vertices, center_offset=None, scale=None):
    """Build interior mask from convex hull of vertices (already in grid coords).

    vertices: Nx3 array of grid-coordinate positions.
    Returns boolean mask (True = inside hull).
    """
    if len(vertices) < 4:
        return np.zeros((N, N, N), dtype=bool)

    verts = np.array(vertices, dtype=float)
    if scale is not None:
        centroid = np.mean(verts, axis=0)
        verts = centroid + (verts - centroid) * scale

    try:
        hull = ConvexHull(verts)
    except Exception:
        return np.zeros((N, N, N), dtype=bool)

    # Build half-plane intersection
    face_normals = []
    face_dists = []
    for simplex in hull.simplices:
        v0, v1, v2 = verts[simplex[0]], verts[simplex[1]], verts[simplex[2]]
        normal = np.cross(v1 - v0, v2 - v0)
        norm_len = np.linalg.norm(normal)
        if norm_len < 1e-10:
            continue
        normal = normal / norm_len
        d = np.dot(v0, normal)
        # Make sure normal points outward (centroid is inside)
        centroid = np.mean(verts, axis=0)
        if np.dot(normal, centroid) > d:
            normal = -normal
            d = -d
        face_normals.append(normal)
        face_dists.append(d)

    zz, yy, xx = np.mgrid[0:N, 0:N, 0:N]
    coords_x = xx.astype(float)
    coords_y = yy.astype(float)
    coords_z = zz.astype(float)

    inside = np.ones((N, N, N), dtype=bool)
    for i in range(len(face_normals)):
        n = face_normals[i]
        sd = n[0] * coords_x + n[1] * coords_y + n[2] * coords_z
        inside &= (sd <= face_dists[i])

    return inside


def _baffle_mask(N, plane_point, plane_normal, thickness=1.5):
    """Build a thin PEC plane (baffle) mask.

    plane_point: a point on the plane (grid coords)
    plane_normal: normal to the plane
    thickness: half-thickness in grid cells

    Returns boolean mask (True = wall).
    """
    pp = np.array(plane_point, dtype=float)
    pn = np.array(plane_normal, dtype=float)
    pn = pn / np.linalg.norm(pn)

    zz, yy, xx = np.mgrid[0:N, 0:N, 0:N]
    dx = xx.astype(float) - pp[0]
    dy = yy.astype(float) - pp[1]
    dz = zz.astype(float) - pp[2]

    dist = np.abs(dx * pn[0] + dy * pn[1] + dz * pn[2])
    return dist <= thickness


# ==============================================================================
# REFERENCE R1: PLAIN TORUS
# ==============================================================================

def build_R1_torus(N):
    """R1: Plain torus -- major_radius=0.4N, minor_radius=0.15N."""
    wall, interior, R_major, R_minor = _torus_wall_mask(N, 0.4, 0.15, wall_cells=2)
    center = N // 2

    probes = []
    probe_labels = []

    # 12 equatorial probes around the torus ring
    for k in range(12):
        angle = 2 * math.pi * k / 12
        px = _clamp(center + R_major * math.cos(angle), 1, N - 2)
        py = _clamp(center + R_major * math.sin(angle), 1, N - 2)
        probes.append((px, py, center))
        probe_labels.append(f"ring_{k:02d}")

    # Center probe
    probes.append((center, center, center))
    probe_labels.append("center")

    return wall, probes, probe_labels, interior


# ==============================================================================
# REFERENCE R2: PLAIN 24-CELL PROJECTION
# ==============================================================================

def build_R2_24cell(N):
    """R2: Plain 24-cell projection (14 unique vertices after dedup)."""
    raw = []
    # 8 vertices from permutations of (+-1, 0, 0, 0), drop 4th coord
    for axis in range(4):
        for sign in [1, -1]:
            v4d = [0.0, 0.0, 0.0, 0.0]
            v4d[axis] = sign
            raw.append([v4d[0], v4d[1], v4d[2]])

    # 16 vertices from (+-0.5)^4 with even number of minus signs
    for s0 in [1, -1]:
        for s1 in [1, -1]:
            for s2 in [1, -1]:
                for s3 in [1, -1]:
                    n_neg = sum(1 for s in [s0, s1, s2, s3] if s < 0)
                    if n_neg % 2 == 0:
                        raw.append([s0 * 0.5, s1 * 0.5, s2 * 0.5])

    # Deduplicate and remove origin
    unique = []
    for v in raw:
        is_dup = False
        for u in unique:
            if np.linalg.norm(np.array(v) - np.array(u)) < 0.01:
                is_dup = True
                break
        if not is_dup and np.linalg.norm(v) > 0.01:
            unique.append(v)

    verts = np.array(unique, dtype=float)
    max_r = np.max(np.linalg.norm(verts, axis=1))
    verts = verts / max_r  # normalize to unit sphere

    center = N // 2
    R_cells = int(0.35 * N)  # cavity radius in cells

    # Scale vertices to grid positions
    grid_verts = np.array([[center + v[0] * R_cells,
                            center + v[1] * R_cells,
                            center + v[2] * R_cells] for v in verts])

    # Build convex hull shell
    hull_interior = _convex_hull_interior(N, grid_verts)
    # Make wall by dilating and subtracting
    dilated = binary_dilation(hull_interior, iterations=2)
    wall = dilated & ~hull_interior

    probes = []
    probe_labels = []
    for i, gv in enumerate(grid_verts):
        # Place probe at 85% radius toward vertex
        direction = gv - np.array([center, center, center], dtype=float)
        probe_pos = np.array([center, center, center], dtype=float) + direction * 0.85
        px = _clamp(probe_pos[0], 1, N - 2)
        py = _clamp(probe_pos[1], 1, N - 2)
        pz = _clamp(probe_pos[2], 1, N - 2)
        probes.append((px, py, pz))
        probe_labels.append(f"v{i:02d}")

    probes.append((center, center, center))
    probe_labels.append("center")

    return wall, probes, probe_labels, hull_interior


# ==============================================================================
# REFERENCE R3: PLAIN SPHERE
# ==============================================================================

def build_R3_sphere(N):
    """R3: Plain sphere with 42 sampled vertex probes."""
    center = N // 2
    R_cells = int(0.35 * N)

    # Sphere wall
    zz, yy, xx = np.mgrid[0:N, 0:N, 0:N]
    r2 = (xx.astype(float) - center)**2 + (yy.astype(float) - center)**2 + (zz.astype(float) - center)**2
    interior = r2 <= R_cells**2
    outer = r2 <= (R_cells + 2)**2
    wall = outer & ~interior

    # 42 Fibonacci sphere probes
    probes = []
    probe_labels = []
    n_pts = 42
    for i in range(n_pts):
        theta = math.acos(1 - 2 * (i + 0.5) / n_pts)
        phi = math.pi * (1 + math.sqrt(5)) * i
        px = _clamp(center + R_cells * 0.85 * math.sin(theta) * math.cos(phi), 1, N - 2)
        py = _clamp(center + R_cells * 0.85 * math.sin(theta) * math.sin(phi), 1, N - 2)
        pz = _clamp(center + R_cells * 0.85 * math.cos(theta), 1, N - 2)
        probes.append((px, py, pz))
        probe_labels.append(f"v{i:02d}")

    probes.append((center, center, center))
    probe_labels.append("center")

    return wall, probes, probe_labels, interior


# ==============================================================================
# REFERENCE R4: SINGLE BICONE (35 deg)
# ==============================================================================

def build_R4_bicone(N):
    """R4: Single bicone, 35 deg half-angle, centered, axis along z."""
    center = N // 2
    height = int(0.6 * N)
    half_angle = math.radians(35.0)
    tan_ha = math.tan(half_angle)

    # Build bicone interior directly (axis along z)
    zz, yy, xx = np.mgrid[0:N, 0:N, 0:N]
    dz = zz.astype(float) - center
    dx = xx.astype(float) - center
    dy = yy.astype(float) - center
    rho = np.sqrt(dx**2 + dy**2)

    # Bicone: two cones meeting at apex (center), opening upward and downward
    allowed_r = np.abs(dz) * tan_ha
    interior = (rho <= allowed_r) & (np.abs(dz) <= height / 2.0)

    # Wall by dilation
    dilated = binary_dilation(interior, iterations=2)
    wall = dilated & ~interior

    # Probes: at apex, at various heights along axis, and at max radius
    probes = []
    probe_labels = []

    # Apex (center)
    probes.append((center, center, center))
    probe_labels.append("apex")

    # Along axis at various heights
    for frac in [0.2, 0.4, 0.6, 0.8]:
        h = int(frac * height / 2)
        probes.append((_clamp(center, 1, N - 2), _clamp(center, 1, N - 2),
                        _clamp(center + h, 1, N - 2)))
        probe_labels.append(f"z_up_{frac:.1f}")
        probes.append((_clamp(center, 1, N - 2), _clamp(center, 1, N - 2),
                        _clamp(center - h, 1, N - 2)))
        probe_labels.append(f"z_dn_{frac:.1f}")

    # Equatorial ring (at max radius for some z offset)
    z_off = int(0.3 * height / 2)
    r_at_z = z_off * tan_ha * 0.7
    for k in range(6):
        angle = 2 * math.pi * k / 6
        px = _clamp(center + r_at_z * math.cos(angle), 1, N - 2)
        py = _clamp(center + r_at_z * math.sin(angle), 1, N - 2)
        probes.append((px, py, _clamp(center + z_off, 1, N - 2)))
        probe_labels.append(f"eq_up_{k}")
        probes.append((px, py, _clamp(center - z_off, 1, N - 2)))
        probe_labels.append(f"eq_dn_{k}")

    return wall, probes, probe_labels, interior


# ==============================================================================
# C1: TORUS + 6 BICONE INJECTORS
# ==============================================================================

def build_C1_torus_bicone_injectors(N):
    """C1: Torus with 6 bicone cavities on the inner wall, tips pointing inward.

    The torus lies in z=center plane. The 6 bicones are at evenly spaced
    toroidal angles, placed on the inner wall (closest to the z-axis).
    Each bicone tip points radially inward toward the torus center axis.
    """
    center = N // 2
    major_frac = 0.4
    minor_frac = 0.15
    R_major = major_frac * N
    R_minor = minor_frac * N

    # Build torus interior
    interior_torus, _, _ = _torus_interior_mask(N, major_frac, minor_frac)

    # Build 6 bicones on inner wall
    bicone_height = N / 8.0
    half_angle = 35.0

    probes = []
    probe_labels = []
    bicone_interiors = np.zeros((N, N, N), dtype=bool)

    bicone_tip_positions = []
    bicone_base_positions = []

    for k in range(6):
        angle = 2 * math.pi * k / 6

        # Position on inner torus wall: at radius (R_major - R_minor) from center
        # The inner wall of the torus touches rho = R_major - R_minor
        inner_r = R_major - R_minor

        # Bicone apex tip at the inner surface, pointing inward (toward z-axis)
        tip_x = center + inner_r * math.cos(angle)
        tip_y = center + inner_r * math.sin(angle)
        tip_z = center  # in the equatorial plane

        # Direction: pointing radially inward (toward z-axis)
        direction = np.array([-math.cos(angle), -math.sin(angle), 0.0])

        bicone_tip_positions.append((tip_x, tip_y, tip_z))

        # Base center is at tip + direction * height
        base_x = tip_x + direction[0] * bicone_height
        base_y = tip_y + direction[1] * bicone_height
        bicone_base_positions.append((base_x, base_y, tip_z))

        bc = _bicone_mask(N, (tip_x, tip_y, tip_z), direction,
                          half_angle_deg=half_angle, height=bicone_height)
        bicone_interiors |= bc

        # Probe at bicone tip
        probes.append((_clamp(tip_x, 1, N - 2),
                       _clamp(tip_y, 1, N - 2),
                       _clamp(tip_z, 1, N - 2)))
        probe_labels.append(f"tip_{k}")

    # Union of torus interior + bicone interiors = total free space
    total_interior = interior_torus | bicone_interiors

    # Build wall by dilating total interior
    dilated = binary_dilation(total_interior, iterations=2)
    wall = dilated & ~total_interior

    # Additional probes: torus center + midpoints between tips
    probes.append((center, center, center))
    probe_labels.append("torus_center")

    for k in range(6):
        k_next = (k + 1) % 6
        mx = (bicone_tip_positions[k][0] + bicone_tip_positions[k_next][0]) / 2
        my = (bicone_tip_positions[k][1] + bicone_tip_positions[k_next][1]) / 2
        probes.append((_clamp(mx, 1, N - 2), _clamp(my, 1, N - 2), center))
        probe_labels.append(f"mid_{k}_{k_next}")

    # Probes at torus ring positions (on ring, between bicones)
    for k in range(6):
        angle = 2 * math.pi * (k + 0.5) / 6
        px = _clamp(center + R_major * math.cos(angle), 1, N - 2)
        py = _clamp(center + R_major * math.sin(angle), 1, N - 2)
        probes.append((px, py, center))
        probe_labels.append(f"ring_{k}")

    return wall, probes, probe_labels, total_interior


# ==============================================================================
# C2: 24-CELL SHELL + 6 BICONE VERTICES
# ==============================================================================

def build_C2_24cell_bicone(N):
    """C2: 24-cell projected shell with bicone concentrators at 6 octahedral vertices.

    The 24-cell projection has ~14 vertices. The 6 octahedral-subset vertices
    (the ones from axis permutations: +/-x, +/-y, +/-z) get bicone cavities
    carved inward from the shell surface.
    """
    center = N // 2
    R_cells = int(0.35 * N)

    # Build 24-cell vertices (same as R2)
    raw = []
    for axis in range(4):
        for sign in [1, -1]:
            v4d = [0.0, 0.0, 0.0, 0.0]
            v4d[axis] = sign
            raw.append([v4d[0], v4d[1], v4d[2]])

    for s0 in [1, -1]:
        for s1 in [1, -1]:
            for s2 in [1, -1]:
                for s3 in [1, -1]:
                    n_neg = sum(1 for s in [s0, s1, s2, s3] if s < 0)
                    if n_neg % 2 == 0:
                        raw.append([s0 * 0.5, s1 * 0.5, s2 * 0.5])

    unique = []
    for v in raw:
        is_dup = False
        for u in unique:
            if np.linalg.norm(np.array(v) - np.array(u)) < 0.01:
                is_dup = True
                break
        if not is_dup and np.linalg.norm(v) > 0.01:
            unique.append(v)

    verts = np.array(unique, dtype=float)
    max_r = np.max(np.linalg.norm(verts, axis=1))
    verts = verts / max_r

    grid_verts = np.array([[center + v[0] * R_cells,
                            center + v[1] * R_cells,
                            center + v[2] * R_cells] for v in verts])

    # Build 24-cell shell interior
    hull_interior = _convex_hull_interior(N, grid_verts)

    # Identify 6 octahedral vertices (those with only one nonzero component)
    # These are the ones from axis permutations: (+/-1, 0, 0) etc.
    oct_indices = []
    for i, v in enumerate(verts):
        n_nonzero = np.sum(np.abs(v) > 0.1)
        if n_nonzero == 1:
            oct_indices.append(i)

    # Build bicone cavities at octahedral vertices, pointing inward
    bicone_height = N / 8.0
    bicone_interiors = np.zeros((N, N, N), dtype=bool)

    probes = []
    probe_labels = []

    for idx in oct_indices:
        gv = grid_verts[idx]
        # Direction: inward (toward center)
        direction = np.array([center, center, center], dtype=float) - gv
        direction = direction / np.linalg.norm(direction)

        # Apex at the shell surface vertex position
        bc = _bicone_mask(N, tuple(gv), direction,
                          half_angle_deg=35.0, height=bicone_height)
        bicone_interiors |= bc

        # Probe at bicone tip
        tip_pos = gv  # tip is at vertex
        probes.append((_clamp(tip_pos[0], 1, N - 2),
                       _clamp(tip_pos[1], 1, N - 2),
                       _clamp(tip_pos[2], 1, N - 2)))
        probe_labels.append(f"oct_tip_{idx}")

    # Total interior = hull + bicone extensions
    total_interior = hull_interior | bicone_interiors

    dilated = binary_dilation(total_interior, iterations=2)
    wall = dilated & ~total_interior

    # Center probe
    probes.append((center, center, center))
    probe_labels.append("shell_center")

    # Additional probes at non-octahedral vertices (85% radius)
    for i, gv in enumerate(grid_verts):
        if i not in oct_indices:
            direction = gv - np.array([center, center, center], dtype=float)
            probe_pos = np.array([center, center, center], dtype=float) + direction * 0.85
            probes.append((_clamp(probe_pos[0], 1, N - 2),
                           _clamp(probe_pos[1], 1, N - 2),
                           _clamp(probe_pos[2], 1, N - 2)))
            probe_labels.append(f"shell_v{i}")

    return wall, probes, probe_labels, total_interior


# ==============================================================================
# C3: POLYHEDRAL CHAIN RING
# ==============================================================================

def build_C3_chain_ring(N):
    """C3: Ring of 6 pairs (icosahedron -> channel -> tetrahedron) in a circle.

    6 icosahedral cavities + 6 tetrahedral cavities at evenly spaced positions
    on a ring, connected by cylindrical channels.
    """
    center = N // 2
    ring_radius = 0.3 * N
    cavity_scale = N / 12.0  # size of each polyhedron

    # Golden ratio for icosahedron
    phi = (1 + math.sqrt(5)) / 2.0

    # Icosahedron vertices (unit)
    ico_unit = np.array([
        [-1,  phi, 0], [ 1,  phi, 0], [-1, -phi, 0], [ 1, -phi, 0],
        [0, -1,  phi], [0,  1,  phi], [0, -1, -phi], [0,  1, -phi],
        [ phi, 0, -1], [ phi, 0,  1], [-phi, 0, -1], [-phi, 0,  1],
    ], dtype=float)
    ico_unit = ico_unit / np.max(np.linalg.norm(ico_unit, axis=1))

    # Regular tetrahedron vertices (unit)
    tet_unit = np.array([
        [1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]
    ], dtype=float)
    tet_unit = tet_unit / np.max(np.linalg.norm(tet_unit, axis=1))

    total_interior = np.zeros((N, N, N), dtype=bool)
    probes = []
    probe_labels = []

    channel_radius = max(2.0, N / 25.0)

    ico_centers = []
    tet_centers = []

    for k in range(6):
        # Icosahedron position: at angle (k * 60 deg)
        ico_angle = 2 * math.pi * k / 6
        ico_cx = center + ring_radius * math.cos(ico_angle)
        ico_cy = center + ring_radius * math.sin(ico_angle)
        ico_cz = center
        ico_centers.append((ico_cx, ico_cy, ico_cz))

        # Tetrahedron position: midway between this ico and the next
        tet_angle = 2 * math.pi * (k + 0.5) / 6
        tet_cx = center + ring_radius * math.cos(tet_angle)
        tet_cy = center + ring_radius * math.sin(tet_angle)
        tet_cz = center
        tet_centers.append((tet_cx, tet_cy, tet_cz))

        # Build icosahedron cavity
        ico_grid_verts = ico_unit * cavity_scale + np.array([ico_cx, ico_cy, ico_cz])
        ico_interior = _convex_hull_interior(N, ico_grid_verts)
        total_interior |= ico_interior

        # Build tetrahedron cavity
        tet_grid_verts = tet_unit * cavity_scale + np.array([tet_cx, tet_cy, tet_cz])
        tet_interior = _convex_hull_interior(N, tet_grid_verts)
        total_interior |= tet_interior

        # Probe at ico center
        probes.append((_clamp(ico_cx, 1, N - 2),
                       _clamp(ico_cy, 1, N - 2),
                       _clamp(ico_cz, 1, N - 2)))
        probe_labels.append(f"ico_{k}")

        # Probes at tetra vertices (concentration points)
        for vi, tv in enumerate(tet_grid_verts):
            probes.append((_clamp(tv[0], 1, N - 2),
                           _clamp(tv[1], 1, N - 2),
                           _clamp(tv[2], 1, N - 2)))
            probe_labels.append(f"tet_{k}_v{vi}")

    # Connect each ico to next tetra, and each tetra to next ico
    for k in range(6):
        # Channel: ico[k] -> tet[k]
        p1 = np.array(ico_centers[k])
        p2 = np.array(tet_centers[k])
        cyl = _cylinder_mask(N, p1, p2, channel_radius)
        total_interior |= cyl

        # Channel: tet[k] -> ico[(k+1)%6]
        p1 = np.array(tet_centers[k])
        p2 = np.array(ico_centers[(k + 1) % 6])
        cyl = _cylinder_mask(N, p1, p2, channel_radius)
        total_interior |= cyl

    # Wall from dilation
    dilated = binary_dilation(total_interior, iterations=2)
    wall = dilated & ~total_interior

    # Center probe (ring center)
    probes.append((center, center, center))
    probe_labels.append("ring_center")

    return wall, probes, probe_labels, total_interior


# ==============================================================================
# C4: TORUS + INTERNAL BAFFLES AT 70.53 deg
# ==============================================================================

def build_C4_torus_baffles(N):
    """C4: Torus with 4 flat PEC baffles inside at 70.53 deg to the torus axis.

    The torus lies in the z=center plane. Baffles are thin PEC planes that
    partially cross the torus interior, creating resonant sub-chambers.

    4 baffles at evenly spaced toroidal angles (0, 90, 180, 270),
    each tilted at 70.53 deg from the torus axis (z-axis).
    """
    center = N // 2
    major_frac = 0.4
    minor_frac = 0.15
    R_major = major_frac * N
    R_minor = minor_frac * N

    # Build torus
    wall, interior, _, _ = _torus_wall_mask(N, major_frac, minor_frac, wall_cells=2)

    # The baffle angle: 70.53 deg from z-axis
    baffle_angle = math.radians(70.53)

    probes = []
    probe_labels = []

    # 4 baffles at toroidal positions 0, 90, 180, 270 degrees
    baffle_mask = np.zeros((N, N, N), dtype=bool)

    for k in range(4):
        tor_angle = 2 * math.pi * k / 4

        # Point on torus ring where baffle is centered
        bx = center + R_major * math.cos(tor_angle)
        by = center + R_major * math.sin(tor_angle)
        bz = center

        # Baffle normal: tilted 70.53 deg from z-axis, in the radial plane
        # The radial direction at this toroidal angle
        radial = np.array([math.cos(tor_angle), math.sin(tor_angle), 0.0])
        z_hat = np.array([0.0, 0.0, 1.0])

        # Normal = cos(70.53)*z + sin(70.53)*radial
        # This makes the plane tilted 70.53 deg from z
        normal = math.cos(baffle_angle) * z_hat + math.sin(baffle_angle) * radial
        normal = normal / np.linalg.norm(normal)

        # Build baffle plane, but ONLY inside the torus
        bm = _baffle_mask(N, (bx, by, bz), normal, thickness=1.0)

        # Restrict baffle to torus interior only (partial blocking)
        # Only keep the baffle within R_minor * 0.7 of the baffle center
        # to leave gaps for energy flow
        zz, yy, xx = np.mgrid[0:N, 0:N, 0:N]
        dist_from_baffle_center = np.sqrt(
            (xx.astype(float) - bx)**2 +
            (yy.astype(float) - by)**2 +
            (zz.astype(float) - bz)**2
        )
        restricted = bm & (dist_from_baffle_center <= R_minor * 0.7)
        baffle_mask |= restricted

    # Add baffles as wall inside the torus interior
    # Interior with baffles carved out
    interior_with_baffles = interior & ~baffle_mask
    # Wall = original torus wall + baffle walls inside torus
    wall_total = wall | (baffle_mask & interior)

    # Probes: in each sub-chamber and at baffle edges
    # Sub-chambers are between baffles around the torus ring
    for k in range(4):
        angle_mid = 2 * math.pi * (k + 0.5) / 4  # midpoint between baffles
        px = _clamp(center + R_major * math.cos(angle_mid), 1, N - 2)
        py = _clamp(center + R_major * math.sin(angle_mid), 1, N - 2)
        probes.append((px, py, center))
        probe_labels.append(f"chamber_{k}")

        # Probe slightly above and below mid-plane in each chamber
        probes.append((px, py, _clamp(center + R_minor * 0.3, 1, N - 2)))
        probe_labels.append(f"chamber_{k}_up")
        probes.append((px, py, _clamp(center - R_minor * 0.3, 1, N - 2)))
        probe_labels.append(f"chamber_{k}_dn")

    # Probes at baffle edges
    for k in range(4):
        angle = 2 * math.pi * k / 4
        bx = _clamp(center + R_major * math.cos(angle), 1, N - 2)
        by = _clamp(center + R_major * math.sin(angle), 1, N - 2)
        # Edge = at top of minor cross section near baffle
        probes.append((bx, by, _clamp(center + R_minor * 0.5, 1, N - 2)))
        probe_labels.append(f"baffle_edge_{k}_up")
        probes.append((bx, by, _clamp(center - R_minor * 0.5, 1, N - 2)))
        probe_labels.append(f"baffle_edge_{k}_dn")

    # Center
    probes.append((center, center, center))
    probe_labels.append("center")

    return wall_total, probes, probe_labels, interior_with_baffles


# ==============================================================================
# C5: TORUS + CONNECTED BICONE CHAIN
# ==============================================================================

def build_C5_torus_bicone_chain(N):
    """C5: Same as C1 (torus + 6 bicones) but with connecting channels between
    adjacent bicone bases along the inner torus wall.
    """
    center = N // 2
    major_frac = 0.4
    minor_frac = 0.15
    R_major = major_frac * N
    R_minor = minor_frac * N

    interior_torus, _, _ = _torus_interior_mask(N, major_frac, minor_frac)

    bicone_height = N / 8.0
    half_angle = 35.0
    channel_radius = max(2.0, N / 20.0)

    bicone_interiors = np.zeros((N, N, N), dtype=bool)
    channel_interiors = np.zeros((N, N, N), dtype=bool)

    probes = []
    probe_labels = []

    tip_positions = []
    base_positions = []
    inner_r = R_major - R_minor

    for k in range(6):
        angle = 2 * math.pi * k / 6

        # Bicone apex at inner torus wall
        tip_x = center + inner_r * math.cos(angle)
        tip_y = center + inner_r * math.sin(angle)
        tip_z = center

        direction = np.array([-math.cos(angle), -math.sin(angle), 0.0])

        tip_positions.append((tip_x, tip_y, tip_z))

        # Base center
        base_x = tip_x + direction[0] * bicone_height
        base_y = tip_y + direction[1] * bicone_height
        base_positions.append((base_x, base_y, tip_z))

        bc = _bicone_mask(N, (tip_x, tip_y, tip_z), direction,
                          half_angle_deg=half_angle, height=bicone_height)
        bicone_interiors |= bc

        # Probe at tip
        probes.append((_clamp(tip_x, 1, N - 2),
                       _clamp(tip_y, 1, N - 2),
                       _clamp(tip_z, 1, N - 2)))
        probe_labels.append(f"tip_{k}")

    # Connecting channels between adjacent bicone bases along inner wall
    for k in range(6):
        k_next = (k + 1) % 6
        # Channel runs along inner torus wall between base positions
        # Use the base positions (further inward from tips)
        p1 = np.array(base_positions[k])
        p2 = np.array(base_positions[k_next])
        cyl = _cylinder_mask(N, p1, p2, channel_radius)
        channel_interiors |= cyl

        # Probe at channel midpoint
        mid = (p1 + p2) / 2
        probes.append((_clamp(mid[0], 1, N - 2),
                       _clamp(mid[1], 1, N - 2),
                       _clamp(mid[2], 1, N - 2)))
        probe_labels.append(f"channel_{k}_{k_next}")

    # Total interior
    total_interior = interior_torus | bicone_interiors | channel_interiors

    dilated = binary_dilation(total_interior, iterations=2)
    wall = dilated & ~total_interior

    # Additional probes
    probes.append((center, center, center))
    probe_labels.append("torus_center")

    # Ring probes
    for k in range(6):
        angle = 2 * math.pi * (k + 0.5) / 6
        px = _clamp(center + R_major * math.cos(angle), 1, N - 2)
        py = _clamp(center + R_major * math.sin(angle), 1, N - 2)
        probes.append((px, py, center))
        probe_labels.append(f"ring_{k}")

    return wall, probes, probe_labels, total_interior


# ==============================================================================
# UNIFIED SIMULATION RUNNER (mask-based geometries)
# ==============================================================================

def run_hybrid_geometry(name, wall_mask, probes, probe_labels, interior_mask,
                        N, steps, group=""):
    """Run EM FDTD on a mask-based compound geometry.

    Parameters:
        name: geometry name string
        wall_mask: boolean (N,N,N) array, True = PEC wall
        probes: list of (ix, iy, iz) probe positions
        probe_labels: list of string labels for each probe
        interior_mask: boolean mask for free-space interior (for statistics)
        N: grid size
        steps: FDTD steps
        group: group label string

    Returns: result dict with all metrics.
    """
    print(f"\n  {name} ({len(probes)} probes, group={group})")

    # Physical parameters
    cavity_radius_m = 0.05
    dx = 2.2 * cavity_radius_m / N * 2
    freq = C_LIGHT / (4 * cavity_radius_m)

    sim = EMFDTD3D(N, dx)

    # Apply walls
    sim.set_conductor(wall_mask)
    n_wall = int(np.sum(wall_mask))
    n_interior = int(np.sum(interior_mask)) if interior_mask is not None else 0
    print(f"    Interior: {n_interior:,} cells, Wall: {n_wall:,} cells")

    if n_interior < 10:
        print(f"    SKIP: too few interior cells")
        return None

    center = N // 2
    omega = 2 * np.pi * freq
    t_width = 5.0 / freq
    R_major = 0.4 * N  # used for torus-based source placement

    # Clamp probes
    clamped_probes = []
    for (px, py, pz) in probes:
        clamped_probes.append((_clamp(px, 1, N - 2),
                               _clamp(py, 1, N - 2),
                               _clamp(pz, 1, N - 2)))
    probes = clamped_probes

    # Time series
    probe_series = [[] for _ in probes]
    sample_every = max(1, steps // 500)
    dt_sample = sim.dt * sample_every

    t_start = time_mod.monotonic()

    for step in range(steps):
        t = step * sim.dt
        envelope = np.exp(-0.5 * ((t - 3 * t_width) / t_width) ** 2)
        source = envelope * np.sin(omega * t)

        # 3 sources at 120 deg on equatorial plane
        # Place them at ~0.3 of torus ring for torus-based geometries,
        # or at ~0.25*N from center for non-torus geometries
        src_r = min(R_major, 0.25 * N)
        for ks in range(3):
            angle = 2 * math.pi * ks / 3
            sx = _clamp(center + src_r * math.cos(angle), 1, N - 2)
            sy = _clamp(center + src_r * math.sin(angle), 1, N - 2)
            sim.Ez[sx, sy, center] += source

        sim.step()

        if step % sample_every == 0:
            for i, (px, py, pz) in enumerate(probes):
                probe_series[i].append(sim.field_at(px, py, pz))

        if step > 0 and step % (steps // 5) == 0:
            print(f"    {100 * step // steps}% E={sim.total_energy():.3e}")

    elapsed = time_mod.monotonic() - t_start

    # ---- ANALYSIS ----
    transient_frac = 5  # skip first 20%

    # Probe RMS values
    probe_rms = {}
    for i, label in enumerate(probe_labels):
        series = probe_series[i]
        arr = np.array(series[len(series) // transient_frac:])
        probe_rms[label] = float(np.sqrt(np.mean(arr**2))) if len(arr) > 0 else 0.0

    rms_vals = list(probe_rms.values())
    max_rms = max(rms_vals) if rms_vals else 0
    min_rms = min(rms_vals) if rms_vals else 0
    mean_rms = float(np.mean(rms_vals)) if rms_vals else 0
    std_rms = float(np.std(rms_vals)) if rms_vals else 0

    # Separate "vertex/tip" probes from "non-vertex" probes for concentration
    tip_labels = [l for l in probe_labels if any(k in l for k in
                  ["tip", "apex", "tet_", "oct_tip", "baffle_edge"])]
    non_tip_labels = [l for l in probe_labels if l not in tip_labels]

    tip_rms_vals = [probe_rms[l] for l in tip_labels] if tip_labels else rms_vals
    non_tip_rms_vals = [probe_rms[l] for l in non_tip_labels] if non_tip_labels else rms_vals

    max_tip_rms = max(tip_rms_vals) if tip_rms_vals else 0
    mean_non_tip_rms = float(np.mean(non_tip_rms_vals)) if non_tip_rms_vals else 0

    concentration = max_tip_rms / mean_non_tip_rms if mean_non_tip_rms > 0 else 0

    # ---- FFT / SPECTRAL ANALYSIS ----
    all_peaks = []
    all_q_factors = []
    spectra_for_coherence = []
    total_spectral_density = 0.0

    for i, series in enumerate(probe_series):
        if len(series) < 10:
            continue
        transient_skip = len(series) // transient_frac
        series_clean = series[transient_skip:]
        spectra_for_coherence.append(series_clean)

        freqs, amps = compute_fft_spectrum(series_clean, dt_sample)
        if len(freqs) == 0:
            continue

        peaks = find_peaks(freqs, amps, threshold_frac=0.10)
        for pf, pa in peaks:
            q = compute_q_factor(freqs, amps, pf, pa)
            all_peaks.append((pf, pa))
            all_q_factors.append(q)

        total_spectral_density += float(np.sum(amps**2))

    # Phase coherence
    phase_coherence = compute_phase_coherence(spectra_for_coherence)

    # Deduplicate peaks (merge within 5%)
    unique_peaks = []
    used = set()
    for i, (pf, pa) in enumerate(all_peaks):
        if i in used:
            continue
        cluster_f = [pf]
        cluster_a = [pa]
        for j in range(i + 1, len(all_peaks)):
            if j in used:
                continue
            if abs(all_peaks[j][0] - pf) / max(pf, 1e-30) < 0.05:
                cluster_f.append(all_peaks[j][0])
                cluster_a.append(all_peaks[j][1])
                used.add(j)
        unique_peaks.append((float(np.mean(cluster_f)), float(np.max(cluster_a))))
    unique_peaks.sort(key=lambda x: -x[1])

    mode_count = len(unique_peaks)

    spectral_width = 0.0
    if unique_peaks:
        peak_freqs_arr = np.array([p[0] for p in unique_peaks])
        spectral_width = float(peak_freqs_arr.max() - peak_freqs_arr.min())

    peak_q_factors = [round(float(q), 2) for q in all_q_factors[:10]]
    q_max = max(peak_q_factors) if peak_q_factors else 0

    resonance_spectrum = [
        {"frequency": round(f, 4), "amplitude": round(a, 8)}
        for f, a in unique_peaks[:20]
    ]

    # MERIT FIGURE = concentration x coherence x Q_max
    merit = concentration * phase_coherence * q_max

    result = {
        "geometry": name,
        "group": group,
        "n_probes": len(probes),
        "n_interior": n_interior,
        "n_wall": n_wall,
        "grid_N": N,
        "steps": steps,
        # Concentration
        "max_tip_rms": max_tip_rms,
        "mean_non_tip_rms": mean_non_tip_rms,
        "concentration_ratio": round(concentration, 4),
        "max_rms": max_rms,
        "mean_rms": mean_rms,
        "std_rms": std_rms,
        # Spectral
        "resonance_spectrum": resonance_spectrum,
        "mode_count": mode_count,
        "spectral_width": round(spectral_width, 4),
        "peak_Q_factors": peak_q_factors,
        "Q_max": q_max,
        "phase_coherence": round(phase_coherence, 6),
        "total_spectral_density": round(total_spectral_density, 6),
        # Merit
        "merit_figure": round(merit, 4),
        # Energy / timing
        "total_energy_final": sim.total_energy(),
        "elapsed_s": round(elapsed, 1),
        # Per-probe detail
        "per_probe_rms": {k: round(v, 8) for k, v in probe_rms.items()},
    }

    print(f"    Concentration: {concentration:.1f}x | Coherence: {phase_coherence:.3f}")
    print(f"    Modes: {mode_count} | Q_max: {q_max:.1f}")
    print(f"    MERIT = {concentration:.1f} x {phase_coherence:.3f} x {q_max:.1f} = {merit:.1f}")
    print(f"    {elapsed:.1f}s")

    return result


# ==============================================================================
# COMPARISON TABLE
# ==============================================================================

def print_comparison_table(results):
    """Print ranked comparison table with merit figure."""
    print(f"\n{'=' * 140}")
    print("HPC-035: HYBRID FUSION CONFINEMENT -- COMPARISON TABLE")
    print(f"{'=' * 140}")
    print(f"{'Rank':>4} {'Geometry':>40} {'Group':>10} {'Probes':>6} "
          f"{'Conc':>8} {'Coher':>7} {'Qmax':>7} {'Modes':>6} "
          f"{'SpDens':>12} {'MERIT':>12} {'Time':>6}")
    print("-" * 140)

    # Sort by merit figure (descending)
    ranked = sorted(results, key=lambda r: r.get("merit_figure", 0), reverse=True)

    # Print references first, then hybrids
    refs = [r for r in ranked if r.get("group") == "Reference"]
    hybrids = [r for r in ranked if r.get("group") == "Hybrid"]

    print("  --- REFERENCE GEOMETRIES ---")
    for i, r in enumerate(refs):
        _print_result_row(i + 1, r)

    print(f"\n  --- HYBRID GEOMETRIES ---")
    for i, r in enumerate(hybrids):
        _print_result_row(i + 1, r)

    # Overall ranking
    print(f"\n  --- OVERALL RANKING (by Merit Figure) ---")
    for i, r in enumerate(ranked):
        _print_result_row(i + 1, r)

    # Winner
    if ranked:
        winner = ranked[0]
        print(f"\n  WINNER: {winner['geometry']} with MERIT = {winner.get('merit_figure', 0):.1f}")
        print(f"    (concentration={winner.get('concentration_ratio', 0):.1f}x, "
              f"coherence={winner.get('phase_coherence', 0):.3f}, "
              f"Q_max={winner.get('Q_max', 0):.1f})")


def _print_result_row(rank, r):
    """Print a single row of the comparison table."""
    conc = r.get("concentration_ratio", 0)
    coher = r.get("phase_coherence", 0)
    q_max = r.get("Q_max", 0)
    modes = r.get("mode_count", 0)
    spdens = r.get("total_spectral_density", 0)
    merit = r.get("merit_figure", 0)
    elapsed = r.get("elapsed_s", 0)
    n_probes = r.get("n_probes", 0)

    print(f"{rank:>4} {r['geometry']:>40} {r.get('group', ''):>10} {n_probes:>6} "
          f"{conc:>7.1f}x {coher:>7.3f} {q_max:>7.1f} {modes:>6} "
          f"{spdens:>12.4e} {merit:>12.1f} {elapsed:>5.1f}s")


def print_hybrid_vs_reference(results):
    """Print hybrid vs reference delta analysis."""
    refs = {r["geometry"]: r for r in results if r.get("group") == "Reference"}
    hybrids = [r for r in results if r.get("group") == "Hybrid"]

    if not refs or not hybrids:
        return

    # Use the best reference as baseline
    ref_list = list(refs.values())
    best_ref_merit = max(r.get("merit_figure", 0) for r in ref_list)
    best_ref = [r for r in ref_list if r.get("merit_figure", 0) == best_ref_merit][0]

    print(f"\n{'=' * 120}")
    print(f"HYBRID vs BEST REFERENCE ({best_ref['geometry']}, merit={best_ref_merit:.1f})")
    print(f"{'=' * 120}")
    print(f"{'Geometry':>40} {'dConc':>10} {'dCoher':>10} {'dQmax':>10} "
          f"{'dMerit':>12} {'Merit Ratio':>12}")
    print("-" * 120)

    for r in sorted(hybrids, key=lambda x: x.get("merit_figure", 0), reverse=True):
        d_conc = r.get("concentration_ratio", 0) - best_ref.get("concentration_ratio", 0)
        d_coher = r.get("phase_coherence", 0) - best_ref.get("phase_coherence", 0)
        d_q = r.get("Q_max", 0) - best_ref.get("Q_max", 0)
        d_merit = r.get("merit_figure", 0) - best_ref_merit
        ratio = r.get("merit_figure", 0) / best_ref_merit if best_ref_merit > 0 else 0

        print(f"{r['geometry']:>40} {d_conc:>+9.1f}x {d_coher:>+9.3f} "
              f"{d_q:>+9.1f} {d_merit:>+11.1f} {ratio:>11.2f}x")

    # Compare C1 vs R1 (torus), C2 vs R2 (24-cell), etc.
    print(f"\n{'=' * 120}")
    print("DIRECT COMPARISONS (hybrid vs its component reference)")
    print(f"{'=' * 120}")

    pairs = [
        ("C1_Torus_Bicone_Injectors", "R1_Plain_Torus", "Torus + bicones vs plain torus"),
        ("C2_24Cell_Bicone_Vertices", "R2_Plain_24Cell", "24-cell + bicones vs plain 24-cell"),
        ("C4_Torus_Baffles_70deg", "R1_Plain_Torus", "Torus + baffles vs plain torus"),
        ("C5_Torus_Bicone_Chain", "R1_Plain_Torus", "Torus + bicone chain vs plain torus"),
        ("C5_Torus_Bicone_Chain", "C1_Torus_Bicone_Injectors", "Chain vs non-chain bicones"),
    ]

    result_dict = {r["geometry"]: r for r in results}
    for hybrid_name, ref_name, desc in pairs:
        h = result_dict.get(hybrid_name)
        r = result_dict.get(ref_name)
        if h and r:
            h_merit = h.get("merit_figure", 0)
            r_merit = r.get("merit_figure", 0)
            ratio = h_merit / r_merit if r_merit > 0 else float('inf')
            print(f"  {desc}:")
            print(f"    {hybrid_name}: merit={h_merit:.1f} "
                  f"(conc={h.get('concentration_ratio', 0):.1f}x, "
                  f"coher={h.get('phase_coherence', 0):.3f}, "
                  f"Q={h.get('Q_max', 0):.1f})")
            print(f"    {ref_name}: merit={r_merit:.1f} "
                  f"(conc={r.get('concentration_ratio', 0):.1f}x, "
                  f"coher={r.get('phase_coherence', 0):.3f}, "
                  f"Q={r.get('Q_max', 0):.1f})")
            print(f"    Ratio: {ratio:.2f}x")


# ==============================================================================
# MAIN
# ==============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="HPC-035: Hybrid Fusion Confinement Geometries")
    parser.add_argument("--grid", type=int, default=128,
                        help="Grid size N for NxNxN FDTD (default: 128)")
    parser.add_argument("--steps", type=int, default=5000,
                        help="FDTD time steps per geometry (default: 5000)")
    args = parser.parse_args()

    N = args.grid
    steps = args.steps

    print("=" * 80)
    print("HPC-035: HYBRID FUSION CONFINEMENT GEOMETRIES")
    print("=" * 80)
    print(f"  Grid: {N}^3 = {N**3:,} cells")
    print(f"  Steps: {steps} per geometry")
    print(f"  Date: {datetime.now(timezone.utc).isoformat()}")
    print(f"  Engine: EMFDTD3D (Yee algorithm, Maxwell's equations)")
    print(f"  Method: Compound cavity resonance (mask-based)")
    print(f"  Geometries: 5 hybrid + 4 reference = 9 total")
    print(f"  Merit: concentration x coherence x Q_max")
    print("=" * 80)

    est_per_geom = 60 * (N / 64) ** 3 * (steps / 3000)
    print(f"  Estimated runtime: 9 geometries x ~{est_per_geom:.0f}s = ~{9 * est_per_geom / 60:.0f} min")
    print()

    results = []
    total_start = time_mod.monotonic()

    # =========================================================================
    # PHASE 1: REFERENCE GEOMETRIES
    # =========================================================================
    print("=" * 60)
    print("PHASE 1: REFERENCE GEOMETRIES (R1-R4)")
    print("=" * 60)

    # R1: Plain torus
    try:
        print("\n--- R1: Plain Torus ---")
        wall, probes, labels, interior = build_R1_torus(N)
        r = run_hybrid_geometry("R1_Plain_Torus", wall, probes, labels, interior,
                                N, steps, group="Reference")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # R2: Plain 24-cell
    try:
        print("\n--- R2: Plain 24-Cell ---")
        wall, probes, labels, interior = build_R2_24cell(N)
        r = run_hybrid_geometry("R2_Plain_24Cell", wall, probes, labels, interior,
                                N, steps, group="Reference")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # R3: Plain sphere
    try:
        print("\n--- R3: Plain Sphere ---")
        wall, probes, labels, interior = build_R3_sphere(N)
        r = run_hybrid_geometry("R3_Plain_Sphere", wall, probes, labels, interior,
                                N, steps, group="Reference")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # R4: Single bicone
    try:
        print("\n--- R4: Single Bicone 35deg ---")
        wall, probes, labels, interior = build_R4_bicone(N)
        r = run_hybrid_geometry("R4_Single_Bicone_35deg", wall, probes, labels, interior,
                                N, steps, group="Reference")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # =========================================================================
    # PHASE 2: HYBRID GEOMETRIES
    # =========================================================================
    print(f"\n{'=' * 60}")
    print("PHASE 2: HYBRID GEOMETRIES (C1-C5)")
    print("=" * 60)

    # C1: Torus + 6 bicone injectors
    try:
        print("\n--- C1: Torus + 6 Bicone Injectors ---")
        wall, probes, labels, interior = build_C1_torus_bicone_injectors(N)
        r = run_hybrid_geometry("C1_Torus_Bicone_Injectors", wall, probes, labels, interior,
                                N, steps, group="Hybrid")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # C2: 24-cell + bicone vertices
    try:
        print("\n--- C2: 24-Cell + 6 Bicone Vertices ---")
        wall, probes, labels, interior = build_C2_24cell_bicone(N)
        r = run_hybrid_geometry("C2_24Cell_Bicone_Vertices", wall, probes, labels, interior,
                                N, steps, group="Hybrid")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # C3: Polyhedral chain ring
    try:
        print("\n--- C3: Polyhedral Chain Ring ---")
        wall, probes, labels, interior = build_C3_chain_ring(N)
        r = run_hybrid_geometry("C3_Polyhedral_Chain_Ring", wall, probes, labels, interior,
                                N, steps, group="Hybrid")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # C4: Torus + baffles at 70.53 deg
    try:
        print("\n--- C4: Torus + Baffles 70.53deg ---")
        wall, probes, labels, interior = build_C4_torus_baffles(N)
        r = run_hybrid_geometry("C4_Torus_Baffles_70deg", wall, probes, labels, interior,
                                N, steps, group="Hybrid")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # C5: Torus + connected bicone chain
    try:
        print("\n--- C5: Torus + Connected Bicone Chain ---")
        wall, probes, labels, interior = build_C5_torus_bicone_chain(N)
        r = run_hybrid_geometry("C5_Torus_Bicone_Chain", wall, probes, labels, interior,
                                N, steps, group="Hybrid")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # =========================================================================
    # RESULTS
    # =========================================================================
    total_elapsed = time_mod.monotonic() - total_start

    print(f"\n{'=' * 80}")
    print(f"COMPLETED: {len(results)}/9 geometries in "
          f"{total_elapsed / 60:.1f} min ({total_elapsed:.0f}s)")
    print(f"{'=' * 80}")

    if results:
        print_comparison_table(results)
        print_hybrid_vs_reference(results)

    # Save results
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out_path = RESULTS_DIR / f"hpc035_hybrid_fusion_{timestamp}.json"
    output = {
        "test": "HPC-035",
        "description": "Hybrid Fusion Confinement Geometries",
        "date": datetime.now(timezone.utc).isoformat(),
        "parameters": {
            "grid": N,
            "steps": steps,
            "n_geometries": len(results),
        },
        "total_elapsed_s": round(total_elapsed, 1),
        "results": results,
    }
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"\nResults saved: {out_path}")

    # Per-geometry files
    per_geom_dir = RESULTS_DIR / "per_geometry"
    per_geom_dir.mkdir(exist_ok=True)
    for r in results:
        geom_path = per_geom_dir / f"{r['geometry']}.json"
        with open(geom_path, "w") as f:
            json.dump(r, f, indent=2, default=str)
    print(f"Per-geometry files: {per_geom_dir}/")

    print(f"\nOUTPUT-AGNOSTIC. DATA SHOWS WHAT IT SHOWS.")


if __name__ == "__main__":
    main()
