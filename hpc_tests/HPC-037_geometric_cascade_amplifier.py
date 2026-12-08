#!/usr/bin/env python3
"""
HPC-037: GEOMETRIC CASCADE AMPLIFIER — DIMENSIONAL STAGING
==========================================================================
Date: 2026-04-04
Depends on: HPC-033 (lattice resonance engine), HPC-034 (property mechanisms),
            HPC-035 (bicone-torus hybrids), Cipher v9 (archetype eigenvalues)
Protocol: [Test Description First] — pre-registered before coding

QUESTION: Can a multi-stage cascade of progressively larger geometric cavities
amplify an input signal by staging energy up in scale, analogous to the
dimensional progression (1D->2D->3D)?

Each stage is a 3D cavity (void enclosed by conducting walls).
Stages arranged along x-axis, connected by bicone concentrators.

Stage geometries (Wigner-Seitz approximations):
  DIAMOND: Truncated tetrahedron void. Small. 1 dominant eigenvalue.
  BCC: Truncated octahedron void. Medium. 9 eigenvalues.
  FCC: Rhombic dodecahedron void. Large. 5 eigenvalues.

Scaling laws:
  Fibonacci: stages sized ratio 1 : 2 : 3 (F3:F4:F5)
  Golden: stages sized ratio 1 : phi : phi^2

18 priority configurations tested.

Usage:
    python3 HPC-037_geometric_cascade_amplifier.py
    python3 HPC-037_geometric_cascade_amplifier.py --grid 128 --steps 10000
    python3 HPC-037_geometric_cascade_amplifier.py --grid 64 --steps 3000
    python3 HPC-037_geometric_cascade_amplifier.py --configs "F_G1_J1,G_G1_J1"
"""

import argparse
import json
import math
import os
import sys
import time as time_mod
import traceback
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

# ==============================================================================
# IMPORT EMFDTD3D ENGINE FROM HPC-033 (exec pattern, same as HPC-035)
# ==============================================================================

SCRIPT_DIR = Path(__file__).parent
RESULTS_DIR = SCRIPT_DIR / "results_hpc037"
RESULTS_DIR.mkdir(exist_ok=True)

hpc033_path = SCRIPT_DIR / "HPC-033_lattice_resonance.py"
if not hpc033_path.exists():
    hpc033_path = Path("/root/HPC-033_lattice_resonance.py")
assert hpc033_path.exists(), f"Cannot find HPC-033 at {hpc033_path}"

with open(hpc033_path) as f:
    hpc033_source = f.read()

hpc033_defs = hpc033_source.split("if __name__")[0]
hpc033_defs = hpc033_defs.replace("Path(__file__).parent", f"Path('{SCRIPT_DIR}')")
hpc033_defs = hpc033_defs.replace("__file__", f"'{hpc033_path}'")

hpc033_ns = {"__name__": "hpc033_imported", "__builtins__": __builtins__}
exec(compile(hpc033_defs, str(hpc033_path), "exec"), hpc033_ns)

EMFDTD3D = hpc033_ns["EMFDTD3D"]
C_LIGHT = hpc033_ns.get("C_LIGHT", 3.0e8)
MU_0 = hpc033_ns.get("MU_0", 4 * np.pi * 1e-7)
EPS_0 = hpc033_ns.get("EPS_0", 8.854e-12)
compute_fft_spectrum = hpc033_ns["compute_fft_spectrum"]
find_peaks = hpc033_ns["find_peaks"]
compute_q_factor = hpc033_ns["compute_q_factor"]
compute_phase_coherence = hpc033_ns["compute_phase_coherence"]
_sphere_mask = hpc033_ns["_sphere_mask"]

PHI = (1 + math.sqrt(5)) / 2

# ==============================================================================
# PHYSICAL PARAMETERS
# ==============================================================================

DEVICE_LENGTH_M = 0.30       # total device ~30 cm along x-axis
HALF_ANGLE_DEG = 35.0        # bicone concentrator half-angle
WALL_CELLS = 2               # PEC wall thickness in grid cells


# ==============================================================================
# HELPER FUNCTIONS
# ==============================================================================

def _clamp(val, lo, hi):
    """Clamp integer to [lo, hi]."""
    return max(lo, min(hi, int(round(val))))


def _convex_hull_interior(N, vertices):
    """Build interior mask from convex hull of vertices in grid coords.

    Returns boolean mask (True = inside hull).
    """
    from scipy.spatial import ConvexHull

    verts = np.array(vertices, dtype=float)
    if len(verts) < 4:
        return np.zeros((N, N, N), dtype=bool)

    try:
        hull = ConvexHull(verts)
    except Exception:
        return np.zeros((N, N, N), dtype=bool)

    centroid = np.mean(verts, axis=0)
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
        if np.dot(normal, centroid) > d:
            normal = -normal
            d = -d
        face_normals.append(normal)
        face_dists.append(d)

    zz, yy, xx = np.mgrid[0:N, 0:N, 0:N]
    cx = xx.astype(np.float32)
    cy = yy.astype(np.float32)
    cz = zz.astype(np.float32)

    inside = np.ones((N, N, N), dtype=bool)
    for i in range(len(face_normals)):
        n = face_normals[i]
        sd = n[0] * cx + n[1] * cy + n[2] * cz
        inside &= (sd <= face_dists[i] + 0.5)  # half-cell tolerance

    return inside


# ==============================================================================
# POLYHEDRON VERTEX GENERATORS (unit scale, centered at origin)
# ==============================================================================

def _truncated_tetrahedron_vertices():
    """Truncated tetrahedron: 12 vertices. Wigner-Seitz-like for Diamond."""
    # Vertices of a truncated tetrahedron with edge length 1:
    # Permutations of (1, 1, 3) with even permutations having all-positive
    # and odd permutations having appropriate signs.
    verts = []
    base = [
        (1, 1, 3), (1, 3, 1), (3, 1, 1),
        (-1, -1, 3), (-1, -3, 1), (-3, -1, 1),
        (-1, 1, -3), (-1, 3, -1), (-3, 1, -1),
        (1, -1, -3), (1, -3, -1), (3, -1, -1),
    ]
    verts = np.array(base, dtype=float)
    # Normalize to unit sphere
    maxr = np.max(np.linalg.norm(verts, axis=1))
    return verts / maxr


def _truncated_octahedron_vertices():
    """Truncated octahedron: 24 vertices. Wigner-Seitz cell of BCC."""
    verts = []
    # All permutations of (0, +-1, +-2)
    coords = [0.0, 1.0, 2.0]
    from itertools import permutations
    for perm in permutations(coords):
        for s1 in [1, -1]:
            for s2 in [1, -1]:
                v = [perm[0], s1 * perm[1], s2 * perm[2]]
                # Only include if perm[0] == 0 (the zero component)
                # Full set: all permutations of (0, +-1, +-2)
                pass
    # More direct construction:
    verts = []
    import itertools
    for p in itertools.permutations([0, 1, 2]):
        for s1 in [1, -1]:
            for s2 in [1, -1]:
                v = [0.0, 0.0, 0.0]
                v[p[0]] = 0.0
                v[p[1]] = s1 * 1.0
                v[p[2]] = s2 * 2.0
                verts.append(v)
    # Deduplicate
    unique = []
    for v in verts:
        found = False
        for u in unique:
            if all(abs(v[i] - u[i]) < 0.01 for i in range(3)):
                found = True
                break
        if not found:
            unique.append(v)
    verts = np.array(unique, dtype=float)
    maxr = np.max(np.linalg.norm(verts, axis=1))
    return verts / maxr if maxr > 0 else verts


def _rhombic_dodecahedron_vertices():
    """Rhombic dodecahedron: 14 vertices. Wigner-Seitz cell of FCC."""
    verts = []
    # 8 vertices at (+-1, +-1, +-1)
    for sx in [1, -1]:
        for sy in [1, -1]:
            for sz in [1, -1]:
                verts.append([sx, sy, sz])
    # 6 vertices at permutations of (+-2, 0, 0)
    for axis in range(3):
        for sign in [1, -1]:
            v = [0.0, 0.0, 0.0]
            v[axis] = sign * 2.0
            verts.append(v)
    verts = np.array(verts, dtype=float)
    maxr = np.max(np.linalg.norm(verts, axis=1))
    return verts / maxr


# ==============================================================================
# BICONE AND CHANNEL MASKS
# ==============================================================================

def _bicone_mask_region(N, apex_pos, direction, half_angle_deg, height):
    """Build a bicone interior mask between apex and a point along direction.

    The bicone consists of two cones sharing a common apex, opening along
    +direction and -direction. Here we use a SINGLE cone opening from apex
    toward direction, with given height and half-angle.

    Returns boolean mask (True = inside cone).
    """
    tan_ha = math.tan(math.radians(half_angle_deg))
    apex = np.array(apex_pos, dtype=float)
    d = np.array(direction, dtype=float)
    d = d / (np.linalg.norm(d) + 1e-30)

    zz, yy, xx = np.mgrid[0:N, 0:N, 0:N]
    px = xx.astype(np.float32) - apex[0]
    py = yy.astype(np.float32) - apex[1]
    pz = zz.astype(np.float32) - apex[2]

    # Project onto axis
    proj = px * d[0] + py * d[1] + pz * d[2]
    # Perpendicular distance
    perp_x = px - proj * d[0]
    perp_y = py - proj * d[1]
    perp_z = pz - proj * d[2]
    perp_dist = np.sqrt(perp_x**2 + perp_y**2 + perp_z**2)

    # Double-cone: opens in both directions from apex
    allowed_radius = np.abs(proj) * tan_ha
    inside = (perp_dist <= allowed_radius) & (np.abs(proj) <= height / 2.0)

    return inside


def _cylinder_mask(N, p1, p2, radius):
    """Build a cylinder mask between two points. True = inside."""
    p1 = np.array(p1, dtype=float)
    p2 = np.array(p2, dtype=float)
    axis = p2 - p1
    length = np.linalg.norm(axis)
    if length < 0.5:
        return np.zeros((N, N, N), dtype=bool)
    d = axis / length

    zz, yy, xx = np.mgrid[0:N, 0:N, 0:N]
    px = xx.astype(np.float32) - p1[0]
    py = yy.astype(np.float32) - p1[1]
    pz = zz.astype(np.float32) - p1[2]

    proj = px * d[0] + py * d[1] + pz * d[2]
    perp_x = px - proj * d[0]
    perp_y = py - proj * d[1]
    perp_z = pz - proj * d[2]
    perp_dist = np.sqrt(perp_x**2 + perp_y**2 + perp_z**2)

    inside = (perp_dist <= radius) & (proj >= 0) & (proj <= length)
    return inside


def _channel_ring_mask(N, center_pos, axis_direction, ring_radius, tube_radius):
    """Build a circumferential channel ring (torus-like) around the bicone joint.

    center_pos: center of the ring
    axis_direction: normal to the ring plane (along cascade axis)
    ring_radius: radius from center to tube center
    tube_radius: radius of the tube cross-section
    """
    c = np.array(center_pos, dtype=float)
    ax = np.array(axis_direction, dtype=float)
    ax = ax / (np.linalg.norm(ax) + 1e-30)

    zz, yy, xx = np.mgrid[0:N, 0:N, 0:N]
    dx = xx.astype(np.float32) - c[0]
    dy = yy.astype(np.float32) - c[1]
    dz = zz.astype(np.float32) - c[2]

    # Component along axis
    proj = dx * ax[0] + dy * ax[1] + dz * ax[2]
    # Radial component (perpendicular to axis)
    rx = dx - proj * ax[0]
    ry = dy - proj * ax[1]
    rz = dz - proj * ax[2]
    rho = np.sqrt(rx**2 + ry**2 + rz**2)

    # Distance from torus tube center
    d_torus = np.sqrt((rho - ring_radius)**2 + proj**2)
    inside = d_torus <= tube_radius

    return inside


# ==============================================================================
# SCALING LAWS
# ==============================================================================

def get_stage_ratios(scaling_name, n_stages):
    """Return list of n_stages size ratios.

    Fibonacci: F3=2, F4=3, F5=5, F6=8 -> normalized to start at 1
    Golden: 1, phi, phi^2, phi^3
    """
    if scaling_name == "fibonacci":
        fib_seq = [1, 1, 2, 3, 5, 8, 13]
        # Start from F(3)=2: gives {2, 3, 5, 8}
        # Normalize so first = 1: {1, 1.5, 2.5, 4}
        raw = fib_seq[2:2 + n_stages]  # [2, 3, 5, 8]
        if len(raw) < n_stages:
            raw.extend(fib_seq[2 + len(raw):2 + n_stages])
        # Normalize to first stage = 1
        base = raw[0]
        return [r / base for r in raw]
    elif scaling_name == "golden":
        return [PHI ** i for i in range(n_stages)]
    else:
        raise ValueError(f"Unknown scaling: {scaling_name}")


# ==============================================================================
# GEOMETRY SEQUENCE DEFINITIONS
# ==============================================================================

GEOMETRY_SEQUENCES = {
    "G1": {  # Diamond -> BCC -> FCC -> FCC (cipher archetype progression)
        "name": "Diamond->BCC->FCC",
        "shapes": ["diamond", "bcc", "fcc", "fcc"],
    },
    "G3": {  # All BCC control
        "name": "All-BCC",
        "shapes": ["bcc", "bcc", "bcc", "bcc"],
    },
    "G4": {  # All Diamond control
        "name": "All-Diamond",
        "shapes": ["diamond", "diamond", "diamond", "diamond"],
    },
}


def get_shape_vertices(shape_name):
    """Return unit-sphere-normalized vertices for a cavity shape."""
    if shape_name == "diamond":
        return _truncated_tetrahedron_vertices()
    elif shape_name == "bcc":
        return _truncated_octahedron_vertices()
    elif shape_name == "fcc":
        return _rhombic_dodecahedron_vertices()
    else:
        raise ValueError(f"Unknown shape: {shape_name}")


# ==============================================================================
# CASCADE GEOMETRY BUILDER
# ==============================================================================

def build_cascade_geometry(N, n_stages, scaling_name, geometry_key, junction_type):
    """Build the full multi-stage cascade geometry.

    Returns:
        wall_mask: (N, N, N) boolean, True = PEC conductor
        stage_interiors: list of (N, N, N) boolean masks per stage
        probes: list of (x, y, z) positions
        probe_labels: list of label strings
        probe_stage_map: dict mapping probe_label -> stage_index (0-based)
        stage_info: list of dicts with per-stage geometry metadata
    """
    from scipy.ndimage import binary_dilation

    ratios = get_stage_ratios(scaling_name, n_stages)
    geom_def = GEOMETRY_SEQUENCES[geometry_key]
    shapes = geom_def["shapes"][:n_stages]

    # Base stage radius = N/8 grid cells
    base_radius = N / 8.0
    stage_radii = [base_radius * r for r in ratios]

    # Compute x-positions for each stage center along x-axis.
    # Stages are placed left-to-right. Gap between stages = bicone connector.
    # Bicone height = min(radius_left, radius_right) (proportional connector)
    stage_centers_x = []
    bicone_info = []

    cx = N * 0.05 + stage_radii[0]  # start with small left margin
    stage_centers_x.append(cx)

    for i in range(1, n_stages):
        r_prev = stage_radii[i - 1]
        r_curr = stage_radii[i]
        bicone_h = min(r_prev, r_curr) * 0.8  # connector height
        gap = r_prev + bicone_h + r_curr
        cx += gap
        stage_centers_x.append(cx)
        bicone_info.append({
            "height": bicone_h,
            "x_start": stage_centers_x[i - 1] + r_prev,
            "x_end": cx - r_curr,
        })

    # Check if geometry fits in grid. If not, rescale everything.
    total_extent = stage_centers_x[-1] + stage_radii[-1] + N * 0.05
    if total_extent > N - 2:
        scale_factor = (N - 4) / total_extent
        stage_radii = [r * scale_factor for r in stage_radii]
        stage_centers_x = [c * scale_factor + 2 for c in stage_centers_x]
        for bi in bicone_info:
            bi["height"] *= scale_factor
            bi["x_start"] = bi["x_start"] * scale_factor + 2
            bi["x_end"] = bi["x_end"] * scale_factor + 2
        base_radius *= scale_factor

    cy = N // 2  # all stages centered in y-z
    cz = N // 2

    # Build stage cavities
    total_interior = np.zeros((N, N, N), dtype=bool)
    stage_interiors = []
    probes = []
    probe_labels = []
    probe_stage_map = {}
    stage_info = []

    for s in range(n_stages):
        shape = shapes[s]
        r = stage_radii[s]
        sx = stage_centers_x[s]

        # Get unit vertices and scale to grid
        unit_verts = get_shape_vertices(shape)
        grid_verts = unit_verts * r + np.array([sx, cy, cz])

        interior = _convex_hull_interior(N, grid_verts)
        stage_interiors.append(interior)
        total_interior |= interior

        n_int = int(np.sum(interior))

        # Probes for this stage
        # 1. Center probe
        pcx = _clamp(sx, 1, N - 2)
        pcy = _clamp(cy, 1, N - 2)
        pcz = _clamp(cz, 1, N - 2)
        label = f"S{s}_center"
        probes.append((pcx, pcy, pcz))
        probe_labels.append(label)
        probe_stage_map[label] = s

        # 2. Entry face (left side, -x direction)
        entry_x = _clamp(sx - r * 0.7, 1, N - 2)
        label = f"S{s}_entry"
        probes.append((entry_x, pcy, pcz))
        probe_labels.append(label)
        probe_stage_map[label] = s

        # 3. Exit face (right side, +x direction)
        exit_x = _clamp(sx + r * 0.7, 1, N - 2)
        label = f"S{s}_exit"
        probes.append((exit_x, pcy, pcz))
        probe_labels.append(label)
        probe_stage_map[label] = s

        # 4. Wall probe - top (+y)
        wall_y = _clamp(cy + r * 0.8, 1, N - 2)
        label = f"S{s}_wall_top"
        probes.append((_clamp(sx, 1, N - 2), wall_y, pcz))
        probe_labels.append(label)
        probe_stage_map[label] = s

        # 5. Wall probe - side (+z)
        wall_z = _clamp(cz + r * 0.8, 1, N - 2)
        label = f"S{s}_wall_side"
        probes.append((pcx, pcy, wall_z))
        probe_labels.append(label)
        probe_stage_map[label] = s

        # Predicted fundamental frequency
        diameter_m = 2 * r * (DEVICE_LENGTH_M / N)
        f_fund = C_LIGHT / (4 * diameter_m) if diameter_m > 0 else 0

        stage_info.append({
            "stage": s,
            "shape": shape,
            "radius_cells": round(r, 2),
            "center_x": round(sx, 2),
            "center_y": cy,
            "center_z": cz,
            "n_interior_cells": n_int,
            "diameter_m": round(diameter_m, 6),
            "predicted_f_fund_Hz": round(f_fund, 2),
            "scaling_ratio": round(ratios[s], 4),
        })

    # Build bicone connectors between stages
    bicone_interiors = np.zeros((N, N, N), dtype=bool)
    channel_interiors = np.zeros((N, N, N), dtype=bool)

    for j in range(n_stages - 1):
        bi = bicone_info[j]
        # Bicone apex at midpoint between stages
        mid_x = (bi["x_start"] + bi["x_end"]) / 2.0
        apex = np.array([mid_x, cy, cz], dtype=float)
        direction = np.array([1.0, 0.0, 0.0])  # along x-axis

        bc_mask = _bicone_mask_region(
            N, apex, direction,
            half_angle_deg=HALF_ANGLE_DEG,
            height=bi["height"]
        )
        bicone_interiors |= bc_mask

        # Probe at bicone tips (both ends)
        tip_left_x = _clamp(bi["x_start"], 1, N - 2)
        tip_right_x = _clamp(bi["x_end"], 1, N - 2)
        label_l = f"J{j}_tip_left"
        label_r = f"J{j}_tip_right"
        probes.append((tip_left_x, _clamp(cy, 1, N - 2), _clamp(cz, 1, N - 2)))
        probe_labels.append(label_l)
        probe_stage_map[label_l] = j  # assign to source stage

        probes.append((tip_right_x, _clamp(cy, 1, N - 2), _clamp(cz, 1, N - 2)))
        probe_labels.append(label_r)
        probe_stage_map[label_r] = j + 1  # assign to destination stage

        # J3: add circumferential channel ring at bicone midpoint
        if junction_type == "J3":
            ring_radius = min(stage_radii[j], stage_radii[j + 1]) * 0.3
            tube_radius = max(2.0, ring_radius * 0.35)
            ch_mask = _channel_ring_mask(
                N, center_pos=[mid_x, cy, cz],
                axis_direction=[1.0, 0.0, 0.0],
                ring_radius=ring_radius,
                tube_radius=tube_radius
            )
            channel_interiors |= ch_mask

            label_ch = f"J{j}_channel"
            ch_y = _clamp(cy + ring_radius, 1, N - 2)
            probes.append((_clamp(mid_x, 1, N - 2), ch_y, _clamp(cz, 1, N - 2)))
            probe_labels.append(label_ch)
            probe_stage_map[label_ch] = j

    # Combine all interiors
    all_interior = total_interior | bicone_interiors | channel_interiors

    # Build wall: dilate interior and subtract
    dilated = binary_dilation(all_interior, iterations=WALL_CELLS)
    wall_mask = dilated & ~all_interior

    # Recompute per-stage interiors to exclude wall overlap
    # (stage interiors stay as their original convex hull regions)

    return wall_mask, stage_interiors, probes, probe_labels, probe_stage_map, stage_info


# ==============================================================================
# ENERGY MEASUREMENT
# ==============================================================================

def compute_stage_energy(sim, stage_interior):
    """Compute EM energy within a stage's interior mask."""
    m = stage_interior
    E_e = 0.5 * EPS_0 * np.sum(
        sim.eps_r[m] * (sim.Ex[m]**2 + sim.Ey[m]**2 + sim.Ez[m]**2)
    )
    E_h = 0.5 * MU_0 * np.sum(sim.Hx[m]**2 + sim.Hy[m]**2 + sim.Hz[m]**2)
    return float(E_e + E_h)


# ==============================================================================
# CONFIGURATION DEFINITIONS
# ==============================================================================

def build_config_list():
    """Build the 18 priority configurations.

    Naming: {scaling}_{geometry}_{junction}[_N{stages}]
    """
    configs = []

    # Fibonacci x {G1, G3, G4} x {J1, J3} x N3 = 6
    for g in ["G1", "G3", "G4"]:
        for j in ["J1", "J3"]:
            configs.append({
                "name": f"F_{g}_{j}",
                "scaling": "fibonacci",
                "geometry": g,
                "junction": j,
                "n_stages": 3,
            })

    # Golden x {G1, G3, G4} x {J1, J3} x N3 = 6
    for g in ["G1", "G3", "G4"]:
        for j in ["J1", "J3"]:
            configs.append({
                "name": f"G_{g}_{j}",
                "scaling": "golden",
                "geometry": g,
                "junction": j,
                "n_stages": 3,
            })

    # Stage count sweep: Fibonacci x G1 x J1 x {N2, N3, N4}
    # N3 already exists as F_G1_J1, so just add N2 and N4
    configs.append({
        "name": "F_G1_J1_N2",
        "scaling": "fibonacci",
        "geometry": "G1",
        "junction": "J1",
        "n_stages": 2,
    })
    configs.append({
        "name": "F_G1_J1_N4",
        "scaling": "fibonacci",
        "geometry": "G1",
        "junction": "J1",
        "n_stages": 4,
    })

    # Stage count sweep: Golden x G1 x J1 x {N2, N3, N4}
    configs.append({
        "name": "G_G1_J1_N2",
        "scaling": "golden",
        "geometry": "G1",
        "junction": "J1",
        "n_stages": 2,
    })
    configs.append({
        "name": "G_G1_J1_N4",
        "scaling": "golden",
        "geometry": "G1",
        "junction": "J1",
        "n_stages": 4,
    })

    return configs


# ==============================================================================
# SIMULATION RUNNER — ONE CONFIGURATION
# ==============================================================================

def run_configuration(cfg, N, steps):
    """Run one cascade configuration. Returns result dict."""
    name = cfg["name"]
    scaling = cfg["scaling"]
    geometry = cfg["geometry"]
    junction = cfg["junction"]
    n_stages = cfg["n_stages"]

    print(f"\n{'='*70}")
    print(f"CONFIG: {name}")
    print(f"  Scaling={scaling}, Geometry={geometry} "
          f"({GEOMETRY_SEQUENCES[geometry]['name']}), "
          f"Junction={junction}, Stages={n_stages}")
    print(f"  Grid={N}^3, Steps={steps}")
    print(f"{'='*70}")

    t0 = time_mod.monotonic()

    # Build geometry
    try:
        wall_mask, stage_interiors, probes, probe_labels, probe_stage_map, stage_info = \
            build_cascade_geometry(N, n_stages, scaling, geometry, junction)
    except Exception as e:
        print(f"  GEOMETRY BUILD FAILED: {e}")
        traceback.print_exc()
        return None

    n_wall = int(np.sum(wall_mask))
    total_interior = int(sum(np.sum(si) for si in stage_interiors))
    print(f"  Wall cells: {n_wall:,}, Total interior: {total_interior:,}")
    for si in stage_info:
        print(f"    Stage {si['stage']}: {si['shape']} r={si['radius_cells']:.1f} "
              f"cells, {si['n_interior_cells']:,} interior, "
              f"f_pred={si['predicted_f_fund_Hz']:.2e} Hz")

    if total_interior < 20:
        print("  SKIP: too few interior cells")
        return None

    # Physical scale
    dx = DEVICE_LENGTH_M / N

    # Set up FDTD
    sim = EMFDTD3D(N, dx)
    sim.set_conductor(wall_mask)

    # Source frequency: fundamental mode of Stage 1
    s1_diameter_m = stage_info[0]["diameter_m"]
    f_source = C_LIGHT / (4 * s1_diameter_m) if s1_diameter_m > 0 else 1e9
    omega = 2 * np.pi * f_source
    t_width = 5.0 / f_source
    print(f"  Source freq: {f_source:.3e} Hz (Stage 1 fundamental)")

    # Clamp probes
    probes = [(_clamp(p[0], 1, N - 2),
               _clamp(p[1], 1, N - 2),
               _clamp(p[2], 1, N - 2)) for p in probes]

    # Time series storage
    sample_every = max(1, steps // 500)
    dt_sample = sim.dt * sample_every
    energy_record_every = 20

    probe_series = [[] for _ in probes]
    stage_energy_series = [[] for _ in range(n_stages)]
    total_energy_series = []
    energy_timesteps = []

    # Source position: center of Stage 1
    src_x = _clamp(stage_info[0]["center_x"], 2, N - 3)
    src_y = _clamp(stage_info[0]["center_y"], 2, N - 3)
    src_z = _clamp(stage_info[0]["center_z"], 2, N - 3)

    # Input energy tracking
    input_energy_cumulative = 0.0

    print(f"  Running {steps} steps...")
    t_sim_start = time_mod.monotonic()

    for step in range(steps):
        t = step * sim.dt

        # Gaussian-enveloped sinusoidal source at Stage 1 center
        envelope = np.exp(-0.5 * ((t - 3 * t_width) / t_width) ** 2)
        source_val = envelope * np.sin(omega * t)

        # Inject at Stage 1 center (small cross-section)
        sim.Ez[src_x, src_y, src_z] += source_val
        # Also inject at 2 adjacent cells for better coupling
        if src_y + 1 < N:
            sim.Ez[src_x, src_y + 1, src_z] += source_val * 0.5
        if src_z + 1 < N:
            sim.Ez[src_x, src_y, src_z + 1] += source_val * 0.5

        input_energy_cumulative += 0.5 * EPS_0 * source_val**2 * dx**3

        sim.step()

        # Record probe time series
        if step % sample_every == 0:
            for i, (px, py, pz) in enumerate(probes):
                probe_series[i].append(sim.field_at(px, py, pz))

        # Record per-stage energy
        if step % energy_record_every == 0:
            energy_timesteps.append(step)
            for s in range(n_stages):
                e = compute_stage_energy(sim, stage_interiors[s])
                stage_energy_series[s].append(e)
            total_energy_series.append(sim.total_energy())

        # Progress
        if step > 0 and step % (steps // 5) == 0:
            elapsed_so_far = time_mod.monotonic() - t_sim_start
            pct = 100 * step // steps
            tot_e = sim.total_energy()
            stage_e_str = " | ".join(
                f"S{s}={stage_energy_series[s][-1]:.2e}"
                for s in range(n_stages)
            )
            print(f"    {pct}% t={elapsed_so_far:.1f}s E_tot={tot_e:.3e} [{stage_e_str}]")

    elapsed_sim = time_mod.monotonic() - t_sim_start
    print(f"  Simulation done in {elapsed_sim:.1f}s")

    # ==========================================================================
    # ANALYSIS
    # ==========================================================================

    # --- Per-stage energy analysis ---
    peak_stage_energy = []
    for s in range(n_stages):
        arr = np.array(stage_energy_series[s])
        peak_stage_energy.append(float(np.max(arr)) if len(arr) > 0 else 0.0)

    # Stage gains: energy_in_stage_N / energy_in_stage_1
    stage_gains = []
    s1_peak = peak_stage_energy[0] if peak_stage_energy[0] > 0 else 1e-30
    for s in range(n_stages):
        stage_gains.append(peak_stage_energy[s] / s1_peak)

    # Cascade gain: final stage peak / input energy
    cascade_gain = peak_stage_energy[-1] / max(input_energy_cumulative, 1e-30)

    # --- Overflow timing ---
    overflow_timing = []
    overflow_fraction = []
    for s in range(n_stages - 1):
        arr_src = np.array(stage_energy_series[s])
        arr_dst = np.array(stage_energy_series[s + 1])
        src_peak = float(np.max(arr_src)) if len(arr_src) > 0 else 0
        threshold = 0.01 * src_peak  # 1% of source stage peak

        overflow_step = -1
        overflow_frac = 0.0
        for k in range(len(arr_dst)):
            if arr_dst[k] > threshold and threshold > 0:
                overflow_step = energy_timesteps[k]
                # What fraction of source energy when overflow began
                overflow_frac = arr_src[k] / src_peak if src_peak > 0 else 0
                break

        overflow_timing.append(overflow_step)
        overflow_fraction.append(round(overflow_frac, 4))

    # --- Per-stage FFT and frequency analysis ---
    stage_spectra = {}
    stage_fundamentals = []
    transient_frac = 5  # skip first 20%

    for s in range(n_stages):
        # Use center probe for spectral analysis
        center_label = f"S{s}_center"
        center_idx = probe_labels.index(center_label) if center_label in probe_labels else -1
        if center_idx < 0 or len(probe_series[center_idx]) < 10:
            stage_spectra[s] = {"peaks": [], "q_factors": []}
            stage_fundamentals.append(0.0)
            continue

        series = probe_series[center_idx]
        skip = len(series) // transient_frac
        series_clean = series[skip:]

        freqs, amps = compute_fft_spectrum(series_clean, dt_sample)
        if len(freqs) == 0:
            stage_spectra[s] = {"peaks": [], "q_factors": []}
            stage_fundamentals.append(0.0)
            continue

        peaks = find_peaks(freqs, amps, threshold_frac=0.10)
        q_factors = []
        for pf, pa in peaks:
            q = compute_q_factor(freqs, amps, pf, pa)
            q_factors.append(round(float(q), 2))

        stage_spectra[s] = {
            "peaks": [(round(f, 4), round(a, 8)) for f, a in peaks[:15]],
            "q_factors": q_factors[:15],
        }

        # Fundamental = lowest significant peak
        if peaks:
            sorted_by_freq = sorted(peaks, key=lambda x: x[0])
            stage_fundamentals.append(round(sorted_by_freq[0][0], 4))
        else:
            stage_fundamentals.append(0.0)

    # --- Phase coherence between stages ---
    stage_center_series = []
    for s in range(n_stages):
        label = f"S{s}_center"
        idx = probe_labels.index(label) if label in probe_labels else -1
        if idx >= 0 and len(probe_series[idx]) > 10:
            skip = len(probe_series[idx]) // transient_frac
            stage_center_series.append(probe_series[idx][skip:])

    inter_stage_coherence = compute_phase_coherence(stage_center_series)

    # --- Per-stage merit figure ---
    stage_merits = []
    for s in range(n_stages):
        # Concentration: center probe RMS / wall probe mean RMS
        center_label = f"S{s}_center"
        wall_labels = [f"S{s}_wall_top", f"S{s}_wall_side"]

        cidx = probe_labels.index(center_label) if center_label in probe_labels else -1
        if cidx < 0 or len(probe_series[cidx]) < 10:
            stage_merits.append(0.0)
            continue

        skip = len(probe_series[cidx]) // transient_frac
        center_rms = float(np.sqrt(np.mean(np.array(probe_series[cidx][skip:])**2)))

        wall_rms_vals = []
        for wl in wall_labels:
            widx = probe_labels.index(wl) if wl in probe_labels else -1
            if widx >= 0 and len(probe_series[widx]) > 10:
                arr = np.array(probe_series[widx][skip:])
                wall_rms_vals.append(float(np.sqrt(np.mean(arr**2))))
        mean_wall_rms = float(np.mean(wall_rms_vals)) if wall_rms_vals else 1e-30

        concentration = center_rms / max(mean_wall_rms, 1e-30)

        # Coherence: use all probes for this stage
        stage_probe_series = []
        for lbl in probe_labels:
            if probe_stage_map.get(lbl) == s:
                idx = probe_labels.index(lbl)
                if len(probe_series[idx]) > 10:
                    stage_probe_series.append(probe_series[idx][skip:])
        coherence = compute_phase_coherence(stage_probe_series) if len(stage_probe_series) >= 2 else 1.0

        # Q from stage spectrum
        q_max = max(stage_spectra[s]["q_factors"]) if stage_spectra[s]["q_factors"] else 0

        merit = concentration * coherence * q_max
        stage_merits.append(round(merit, 4))

    # --- Compile time series for JSON output (downsample for storage) ---
    max_ts_points = 200
    ds_factor = max(1, len(energy_timesteps) // max_ts_points)

    stage_energy_ts = {}
    for s in range(n_stages):
        stage_energy_ts[f"stage_{s}"] = [
            round(stage_energy_series[s][k], 10)
            for k in range(0, len(stage_energy_series[s]), ds_factor)
        ]
    stage_energy_ts["timesteps"] = [
        energy_timesteps[k]
        for k in range(0, len(energy_timesteps), ds_factor)
    ]
    stage_energy_ts["total"] = [
        round(total_energy_series[k], 10)
        for k in range(0, len(total_energy_series), ds_factor)
    ]

    # --- Stage gain time series ---
    stage_gain_ts = {}
    for s in range(n_stages):
        arr = np.array(stage_energy_series[s])
        arr_s1 = np.array(stage_energy_series[0])
        gains = []
        for k in range(0, len(arr), ds_factor):
            g = arr[k] / max(arr_s1[k], 1e-30) if k < len(arr_s1) else 0
            gains.append(round(g, 6))
        stage_gain_ts[f"stage_{s}"] = gains

    elapsed_total = time_mod.monotonic() - t0

    # --- Build result dict ---
    result = {
        "config_name": name,
        "scaling": scaling,
        "geometry_key": geometry,
        "geometry_name": GEOMETRY_SEQUENCES[geometry]["name"],
        "junction": junction,
        "n_stages": n_stages,
        "grid_N": N,
        "steps": steps,
        "dx_m": round(dx, 8),
        "dt_s": round(sim.dt, 15),
        "f_source_Hz": round(f_source, 4),
        "input_energy_cumulative": round(input_energy_cumulative, 12),
        "stage_info": stage_info,
        "n_wall_cells": n_wall,
        "n_interior_total": total_interior,
        # Per-stage peak energy
        "peak_stage_energy": [round(e, 12) for e in peak_stage_energy],
        # Stage gains (relative to Stage 1)
        "stage_gains": [round(g, 6) for g in stage_gains],
        # Cascade gain (final / input)
        "cascade_gain": round(cascade_gain, 8),
        # Overflow timing
        "overflow_timing_steps": overflow_timing,
        "overflow_fraction_at_trigger": overflow_fraction,
        # Frequency analysis
        "stage_fundamentals_Hz": stage_fundamentals,
        "stage_spectra": {
            str(s): {
                "peaks": stage_spectra[s]["peaks"],
                "q_factors": stage_spectra[s]["q_factors"],
            } for s in range(n_stages)
        },
        # Coherence
        "inter_stage_coherence": round(inter_stage_coherence, 6),
        # Merit
        "stage_merits": stage_merits,
        # Time series (downsampled)
        "energy_time_series": stage_energy_ts,
        "gain_time_series": stage_gain_ts,
        # Timing
        "elapsed_s": round(elapsed_total, 1),
    }

    # Save per-config JSON
    out_path = RESULTS_DIR / f"{name}.json"
    with open(out_path, "w") as f:
        json.dump(result, f, indent=2)
    print(f"  Saved: {out_path}")

    return result


# ==============================================================================
# SUMMARY TABLES
# ==============================================================================

def print_cascade_gain_table(results):
    """Print cascade gain comparison across configs."""
    print(f"\n{'='*90}")
    print("CASCADE GAIN BY CONFIGURATION")
    print(f"{'='*90}")
    print(f"{'Config':<20} {'Scaling':<10} {'Geom':<18} {'Junct':<6} "
          f"{'Stages':<7} {'CascGain':>12} {'S1->S2':>10} {'S2->S3':>10} {'Merit':>10}")
    print("-" * 90)

    for r in sorted(results, key=lambda x: -x["cascade_gain"]):
        sg = r["stage_gains"]
        s12 = sg[1] if len(sg) > 1 else 0
        s23 = sg[2] if len(sg) > 2 else 0
        merit_sum = sum(r["stage_merits"])
        print(f"{r['config_name']:<20} {r['scaling']:<10} "
              f"{r['geometry_name']:<18} {r['junction']:<6} "
              f"{r['n_stages']:<7} {r['cascade_gain']:>12.6f} "
              f"{s12:>10.4f} {s23:>10.4f} {merit_sum:>10.2f}")


def print_overflow_timing_table(results):
    """Print overflow timing comparison."""
    print(f"\n{'='*80}")
    print("OVERFLOW TIMING (step when stage N+1 energy > 1% of stage N peak)")
    print(f"{'='*80}")
    print(f"{'Config':<20} ", end="")
    max_junctions = max(r["n_stages"] - 1 for r in results)
    for j in range(max_junctions):
        print(f"{'J'+str(j)+' step':>10} {'J'+str(j)+' frac':>10} ", end="")
    print()
    print("-" * 80)

    for r in sorted(results, key=lambda x: x["config_name"]):
        print(f"{r['config_name']:<20} ", end="")
        for j in range(max_junctions):
            if j < len(r["overflow_timing_steps"]):
                step = r["overflow_timing_steps"][j]
                frac = r["overflow_fraction_at_trigger"][j]
                step_str = str(step) if step >= 0 else "NONE"
                print(f"{step_str:>10} {frac:>10.4f} ", end="")
            else:
                print(f"{'---':>10} {'---':>10} ", end="")
        print()


def print_frequency_ratio_table(results):
    """Print frequency ratio analysis (does f decrease with stage size?)."""
    print(f"\n{'='*80}")
    print("FREQUENCY RATIOS (should decrease with increasing stage size)")
    print(f"{'='*80}")
    print(f"{'Config':<20} ", end="")
    max_stages = max(r["n_stages"] for r in results)
    for s in range(max_stages):
        print(f"{'S'+str(s)+' f(Hz)':>14} ", end="")
    for s in range(1, max_stages):
        print(f"{'f'+str(s)+'/f0':>10} ", end="")
    print()
    print("-" * 80)

    for r in sorted(results, key=lambda x: x["config_name"]):
        print(f"{r['config_name']:<20} ", end="")
        funds = r["stage_fundamentals_Hz"]
        for s in range(max_stages):
            if s < len(funds):
                print(f"{funds[s]:>14.4e} ", end="")
            else:
                print(f"{'---':>14} ", end="")
        f0 = funds[0] if funds and funds[0] > 0 else 1e-30
        for s in range(1, max_stages):
            if s < len(funds) and funds[s] > 0:
                ratio = funds[s] / f0
                print(f"{ratio:>10.4f} ", end="")
            else:
                print(f"{'---':>10} ", end="")
        print()


def print_scaling_comparison(results):
    """Compare Fibonacci vs Golden scaling directly."""
    print(f"\n{'='*80}")
    print("SCALING LAW COMPARISON: FIBONACCI vs GOLDEN")
    print(f"{'='*80}")

    # Group by scaling
    fib_results = [r for r in results if r["scaling"] == "fibonacci"]
    gold_results = [r for r in results if r["scaling"] == "golden"]

    if fib_results and gold_results:
        fib_avg_gain = np.mean([r["cascade_gain"] for r in fib_results])
        gold_avg_gain = np.mean([r["cascade_gain"] for r in gold_results])
        fib_avg_merit = np.mean([sum(r["stage_merits"]) for r in fib_results])
        gold_avg_merit = np.mean([sum(r["stage_merits"]) for r in gold_results])

        print(f"  Fibonacci: avg cascade gain = {fib_avg_gain:.8f}, "
              f"avg merit = {fib_avg_merit:.4f}")
        print(f"  Golden:    avg cascade gain = {gold_avg_gain:.8f}, "
              f"avg merit = {gold_avg_merit:.4f}")
        winner = "FIBONACCI" if fib_avg_gain > gold_avg_gain else "GOLDEN"
        ratio = max(fib_avg_gain, gold_avg_gain) / max(min(fib_avg_gain, gold_avg_gain), 1e-30)
        print(f"  Winner: {winner} (by {ratio:.2f}x)")

    # Group by geometry
    print(f"\n  Geometry comparison:")
    for gk in ["G1", "G3", "G4"]:
        subset = [r for r in results if r["geometry_key"] == gk and r["n_stages"] == 3]
        if subset:
            avg_gain = np.mean([r["cascade_gain"] for r in subset])
            avg_coher = np.mean([r["inter_stage_coherence"] for r in subset])
            print(f"    {gk} ({GEOMETRY_SEQUENCES[gk]['name']}): "
                  f"avg gain={avg_gain:.8f}, avg coherence={avg_coher:.4f}")

    # Stage count progression
    print(f"\n  Stage count progression (G1, J1):")
    for sc in ["fibonacci", "golden"]:
        prefix = "F" if sc == "fibonacci" else "G"
        for ns in [2, 3, 4]:
            candidates = [r for r in results
                          if r["scaling"] == sc
                          and r["geometry_key"] == "G1"
                          and r["junction"] == "J1"
                          and r["n_stages"] == ns]
            if candidates:
                r = candidates[0]
                print(f"    {prefix}_G1_J1 N{ns}: cascade_gain={r['cascade_gain']:.8f}, "
                      f"coherence={r['inter_stage_coherence']:.4f}")


def print_prediction_check(results):
    """Check pre-registered predictions against data."""
    print(f"\n{'='*80}")
    print("PREDICTION CHECK (pre-registered)")
    print(f"{'='*80}")

    # P1: Fibonacci/Golden beat Linear/Quadratic (not tested, only F and G run)
    print("\n  P1: Fibonacci and Golden outperform Linear/Quadratic")
    print("      -> Not directly testable (Linear/Quadratic not in priority set)")

    # P2: G1 (mixed) outperforms G3/G4 (single archetype)
    g1_results = [r for r in results if r["geometry_key"] == "G1" and r["n_stages"] == 3]
    g3_results = [r for r in results if r["geometry_key"] == "G3" and r["n_stages"] == 3]
    g4_results = [r for r in results if r["geometry_key"] == "G4" and r["n_stages"] == 3]

    if g1_results and (g3_results or g4_results):
        g1_gain = np.mean([r["cascade_gain"] for r in g1_results])
        ctrl_gains = []
        if g3_results:
            ctrl_gains.extend([r["cascade_gain"] for r in g3_results])
        if g4_results:
            ctrl_gains.extend([r["cascade_gain"] for r in g4_results])
        ctrl_gain = np.mean(ctrl_gains)
        status = "CONFIRMED" if g1_gain > ctrl_gain else "FALSIFIED"
        print(f"  P2: Mixed archetype (G1) vs controls: {status}")
        print(f"      G1 avg gain={g1_gain:.8f}, control avg={ctrl_gain:.8f}")

    # P3: Bicone (J1) outperforms channel (J3) -- compare
    j1_results = [r for r in results if r["junction"] == "J1" and r["n_stages"] == 3]
    j3_results = [r for r in results if r["junction"] == "J3" and r["n_stages"] == 3]
    if j1_results and j3_results:
        j1_gain = np.mean([r["cascade_gain"] for r in j1_results])
        j3_gain = np.mean([r["cascade_gain"] for r in j3_results])
        better = "J1 (bicone)" if j1_gain > j3_gain else "J3 (bicone+channel)"
        print(f"  P3: Junction comparison: {better} wins")
        print(f"      J1 avg gain={j1_gain:.8f}, J3 avg gain={j3_gain:.8f}")

    # P4: N4 >> N3 >> N2 (exponential staging)
    for sc in ["fibonacci", "golden"]:
        prefix = "F" if sc == "fibonacci" else "G"
        gains_by_n = {}
        for ns in [2, 3, 4]:
            candidates = [r for r in results
                          if r["scaling"] == sc
                          and r["geometry_key"] == "G1"
                          and r["junction"] == "J1"
                          and r["n_stages"] == ns]
            if candidates:
                gains_by_n[ns] = candidates[0]["cascade_gain"]
        if len(gains_by_n) >= 2:
            ns_list = sorted(gains_by_n.keys())
            ratios = []
            for i in range(1, len(ns_list)):
                r = gains_by_n[ns_list[i]] / max(gains_by_n[ns_list[i-1]], 1e-30)
                ratios.append(r)
            is_exp = all(r > 1.5 for r in ratios) if ratios else False
            status = "EXPONENTIAL" if is_exp else "SUB-EXPONENTIAL"
            print(f"  P4 ({prefix}): Stage count gain progression: {status}")
            for ns in ns_list:
                print(f"      N{ns}: gain={gains_by_n[ns]:.8f}")

    # P5: Overflow near 29%
    all_fracs = []
    for r in results:
        for f in r["overflow_fraction_at_trigger"]:
            if f > 0:
                all_fracs.append(f)
    if all_fracs:
        mean_frac = np.mean(all_fracs)
        std_frac = np.std(all_fracs)
        near_29 = abs(mean_frac - 0.29) < 0.15
        status = "NEAR 29%" if near_29 else f"OFF ({mean_frac:.2f})"
        print(f"  P5: Overflow fraction: {status} (mean={mean_frac:.4f} +/- {std_frac:.4f})")

    # P6: Frequency decreases with stage size
    freq_decreasing_count = 0
    freq_total_count = 0
    for r in results:
        funds = r["stage_fundamentals_Hz"]
        for i in range(1, len(funds)):
            if funds[i] > 0 and funds[i-1] > 0:
                freq_total_count += 1
                if funds[i] < funds[i-1]:
                    freq_decreasing_count += 1
    if freq_total_count > 0:
        frac = freq_decreasing_count / freq_total_count
        status = "CONFIRMED" if frac > 0.7 else "MIXED"
        print(f"  P6: Frequency decreases with size: {status} "
              f"({freq_decreasing_count}/{freq_total_count} = {frac:.1%})")

    # P7: Frequency downshift
    print(f"  P7: Frequency downshift (high-f in -> low-f out):")
    for r in results:
        funds = r["stage_fundamentals_Hz"]
        if len(funds) >= 2 and funds[0] > 0 and funds[-1] > 0:
            ratio = funds[-1] / funds[0]
            direction = "DOWNSHIFT" if ratio < 1 else "UPSHIFT"
            print(f"      {r['config_name']}: f_last/f_first = {ratio:.4f} ({direction})")


# ==============================================================================
# MAIN
# ==============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="HPC-037: Geometric Cascade Amplifier — Dimensional Staging"
    )
    parser.add_argument("--grid", type=int, default=128,
                        help="Grid size N (default: 128)")
    parser.add_argument("--steps", type=int, default=10000,
                        help="FDTD steps (default: 10000)")
    parser.add_argument("--configs", type=str, default=None,
                        help="Comma-separated config names to run (default: all 18)")
    args = parser.parse_args()

    N = args.grid
    steps = args.steps

    print("=" * 70)
    print("HPC-037: GEOMETRIC CASCADE AMPLIFIER — DIMENSIONAL STAGING")
    print("=" * 70)
    print(f"Grid: {N}^3, Steps: {steps}")
    print(f"Device length: {DEVICE_LENGTH_M} m, dx: {DEVICE_LENGTH_M/N:.4e} m")
    print(f"Scaling laws: Fibonacci, Golden (phi={PHI:.6f})")
    print(f"Bicone half-angle: {HALF_ANGLE_DEG} deg")
    print(f"Results dir: {RESULTS_DIR}")
    print(f"Started: {datetime.now(timezone.utc).isoformat()}")

    all_configs = build_config_list()

    # Filter configs if specified
    if args.configs:
        requested = set(c.strip() for c in args.configs.split(","))
        all_configs = [c for c in all_configs if c["name"] in requested]
        if not all_configs:
            print(f"ERROR: No matching configs. Available: "
                  f"{[c['name'] for c in build_config_list()]}")
            sys.exit(1)

    print(f"Configurations to run: {len(all_configs)}")
    for c in all_configs:
        print(f"  {c['name']}: {c['scaling']} / "
              f"{GEOMETRY_SEQUENCES[c['geometry']]['name']} / "
              f"{c['junction']} / N{c['n_stages']}")

    # Run all configurations
    results = []
    for i, cfg in enumerate(all_configs):
        print(f"\n[{i+1}/{len(all_configs)}] Running {cfg['name']}...")
        try:
            result = run_configuration(cfg, N, steps)
            if result is not None:
                results.append(result)
        except Exception as e:
            print(f"  FAILED: {e}")
            traceback.print_exc()

    if not results:
        print("\nNo results collected. Check grid size and geometry parameters.")
        sys.exit(1)

    # Print summary tables
    print_cascade_gain_table(results)
    print_overflow_timing_table(results)
    print_frequency_ratio_table(results)
    print_scaling_comparison(results)
    print_prediction_check(results)

    # Save summary JSON
    summary = {
        "test": "HPC-037",
        "title": "Geometric Cascade Amplifier — Dimensional Staging",
        "date": datetime.now(timezone.utc).isoformat(),
        "grid_N": N,
        "steps": steps,
        "device_length_m": DEVICE_LENGTH_M,
        "bicone_half_angle_deg": HALF_ANGLE_DEG,
        "n_configs_run": len(results),
        "scaling_laws": ["fibonacci", "golden"],
        "geometry_sequences": {k: v["name"] for k, v in GEOMETRY_SEQUENCES.items()},
        "results_ranked_by_cascade_gain": [
            {
                "config": r["config_name"],
                "cascade_gain": r["cascade_gain"],
                "stage_gains": r["stage_gains"],
                "inter_stage_coherence": r["inter_stage_coherence"],
                "stage_merits": r["stage_merits"],
                "overflow_fraction": r["overflow_fraction_at_trigger"],
                "stage_fundamentals_Hz": r["stage_fundamentals_Hz"],
                "elapsed_s": r["elapsed_s"],
            }
            for r in sorted(results, key=lambda x: -x["cascade_gain"])
        ],
        "predictions": {
            "P1_fibonacci_golden_beat_others": "NOT DIRECTLY TESTED",
            "P2_mixed_archetype_wins": None,
            "P3_bicone_beats_channel": None,
            "P4_exponential_staging": None,
            "P5_overflow_near_29pct": None,
            "P6_frequency_decreases": None,
            "P7_frequency_downshift": None,
        },
    }

    # Fill in prediction results
    g1_3 = [r for r in results if r["geometry_key"] == "G1" and r["n_stages"] == 3]
    ctrl_3 = [r for r in results if r["geometry_key"] in ("G3", "G4") and r["n_stages"] == 3]
    if g1_3 and ctrl_3:
        g1_avg = np.mean([r["cascade_gain"] for r in g1_3])
        ctrl_avg = np.mean([r["cascade_gain"] for r in ctrl_3])
        summary["predictions"]["P2_mixed_archetype_wins"] = bool(g1_avg > ctrl_avg)

    j1_3 = [r for r in results if r["junction"] == "J1" and r["n_stages"] == 3]
    j3_3 = [r for r in results if r["junction"] == "J3" and r["n_stages"] == 3]
    if j1_3 and j3_3:
        summary["predictions"]["P3_bicone_beats_channel"] = bool(
            np.mean([r["cascade_gain"] for r in j1_3]) >
            np.mean([r["cascade_gain"] for r in j3_3])
        )

    all_fracs = [f for r in results for f in r["overflow_fraction_at_trigger"] if f > 0]
    if all_fracs:
        summary["predictions"]["P5_overflow_near_29pct"] = bool(
            abs(np.mean(all_fracs) - 0.29) < 0.15
        )

    summary_path = RESULTS_DIR / "summary_hpc037.json"
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\nSummary saved: {summary_path}")

    total_time = sum(r["elapsed_s"] for r in results)
    print(f"\nTotal elapsed: {total_time:.1f}s ({total_time/60:.1f} min)")
    print(f"Configs completed: {len(results)}/{len(all_configs)}")
    print(f"\nHPC-037 COMPLETE.")


if __name__ == "__main__":
    main()
