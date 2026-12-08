#!/usr/bin/env python3
"""
HPC-038: HIDDEN GEOMETRY — INTERFACE RESONANCE & DEEP INTERNAL VOID STRUCTURE
==========================================================================
Date: 2026-04-04
Depends on: HPC-033 (lattice resonance engine), HPC-030 (WS cell resonance),
            HPC-032 (sphere family), Cipher v9 (eigenvalue hierarchy)
Protocol: [Test Description First]

Part A: Interface resonance where different crystal archetypes meet.
        12 interface configurations (I1-I12) testing the THIRD geometry
        that emerges at phase boundaries between different archetypes.

Part B: Deep internal void structure of individual element lattices.
        7 elements + 3 controls (D1-D7, C1-C3) with explicit tracking
        of tetrahedral voids, octahedral voids, and channels.

Usage:
    python3 HPC-038_hidden_geometry.py
    python3 HPC-038_hidden_geometry.py --grid 128 --steps 8000
    python3 HPC-038_hidden_geometry.py --part A --grid 96 --steps 4000
    python3 HPC-038_hidden_geometry.py --part B --configs D1,D4
    python3 HPC-038_hidden_geometry.py --part AB --configs I1,I5,D1,D4
"""

import argparse
import json
import math
import time as time_mod
import traceback
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

# ==============================================================================
# IMPORT EMFDTD3D ENGINE FROM HPC-033
# ==============================================================================

SCRIPT_DIR = Path(__file__).parent
RESULTS_DIR = SCRIPT_DIR / "results_hpc038"
RESULTS_DIR.mkdir(exist_ok=True)
(RESULTS_DIR / "interfaces").mkdir(exist_ok=True)
(RESULTS_DIR / "deep_geometry").mkdir(exist_ok=True)

hpc033_path = SCRIPT_DIR / "HPC-033_lattice_resonance.py"
if not hpc033_path.exists():
    hpc033_path = Path("/root/HPC-033_lattice_resonance.py")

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
PHI = (1 + math.sqrt(5)) / 2
compute_fft_spectrum = hpc033_ns["compute_fft_spectrum"]
find_peaks = hpc033_ns["find_peaks"]
compute_q_factor = hpc033_ns["compute_q_factor"]
compute_phase_coherence = hpc033_ns["compute_phase_coherence"]
_sphere_mask = hpc033_ns["_sphere_mask"]


# ==============================================================================
# HELPER: place a sphere on a grid (with bounds checking)
# ==============================================================================

def place_sphere(mask, N, center, radius):
    """OR a sphere into mask at center with given radius. Clips to grid."""
    c = np.array(center, dtype=float)
    r = float(radius)
    lo = np.maximum(np.floor(c - r - 1).astype(int), 0)
    hi = np.minimum(np.ceil(c + r + 2).astype(int), N)
    z, y, x = np.ogrid[lo[2]:hi[2], lo[1]:hi[1], lo[0]:hi[0]]
    dist2 = (x - c[0])**2 + (y - c[1])**2 + (z - c[2])**2
    mask[lo[2]:hi[2], lo[1]:hi[1], lo[0]:hi[0]] |= (dist2 <= r**2)


def sphere_test(N, center, radius):
    """Return boolean mask for a single sphere (for void tracking)."""
    mask = np.zeros((N, N, N), dtype=bool)
    place_sphere(mask, N, center, radius)
    return mask


def clamp_probe(pos, N):
    """Clamp probe position to valid grid range."""
    return tuple(max(2, min(N - 3, int(round(p)))) for p in pos)


# ==============================================================================
# PART A: REGION BUILDERS — each archetype can fill an arbitrary region
# ==============================================================================

def _fcc_atom_positions_fractional():
    """FCC atom positions within one unit cell (fractional coordinates)."""
    return [(0, 0, 0), (0.5, 0.5, 0), (0.5, 0, 0.5), (0, 0.5, 0.5)]


def _bcc_atom_positions_fractional():
    """BCC atom positions within one unit cell (fractional coordinates)."""
    return [(0, 0, 0), (0.5, 0.5, 0.5)]


def _hcp_atom_positions_fractional(c_over_a=1.633):
    """HCP atom positions (fractional in hex cell). Returns (frac_pos, basis_vecs)."""
    # Two atoms per unit cell in fractional coords of hex cell
    return [(0, 0, 0), (1.0/3.0, 2.0/3.0, 0.5)]


def _diamond_atom_positions_fractional():
    """Diamond atom positions in one cubic unit cell (fractional)."""
    fcc = _fcc_atom_positions_fractional()
    offset = [(fx + 0.25, fy + 0.25, fz + 0.25) for fx, fy, fz in fcc]
    return fcc + offset


def _a7_atom_positions_fractional():
    """A7 (rhombohedral/layered) atom positions in rectangular cell (fractional)."""
    # Simplified: 2 layers with puckering
    return [(0, 0, 0), (0.5, 0.5, 0.0),
            (1.0/3.0, 1.0/6.0, 0.5), (5.0/6.0, 2.0/3.0, 0.5)]


def build_fcc_region(N, mask_region, a_lattice, atom_radius):
    """Place FCC atoms within mask_region. Returns wall_mask for this region."""
    wall = np.zeros((N, N, N), dtype=bool)
    frac_pos = _fcc_atom_positions_fractional()
    n_cells = int(N / a_lattice) + 1
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                for fx, fy, fz in frac_pos:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * a_lattice
                    cz = (iz + fz) * a_lattice
                    ci = int(round(cx))
                    cj = int(round(cy))
                    ck = int(round(cz))
                    if 0 <= ci < N and 0 <= cj < N and 0 <= ck < N:
                        if mask_region[ck, cj, ci]:
                            place_sphere(wall, N, (cx, cy, cz), atom_radius)
    wall &= mask_region
    return wall


def build_bcc_region(N, mask_region, a_lattice, atom_radius):
    """Place BCC atoms within mask_region."""
    wall = np.zeros((N, N, N), dtype=bool)
    frac_pos = _bcc_atom_positions_fractional()
    n_cells = int(N / a_lattice) + 1
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                for fx, fy, fz in frac_pos:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * a_lattice
                    cz = (iz + fz) * a_lattice
                    ci = int(round(cx))
                    cj = int(round(cy))
                    ck = int(round(cz))
                    if 0 <= ci < N and 0 <= cj < N and 0 <= ck < N:
                        if mask_region[ck, cj, ci]:
                            place_sphere(wall, N, (cx, cy, cz), atom_radius)
    wall &= mask_region
    return wall


def build_hcp_region(N, mask_region, a_lattice, atom_radius, c_over_a=1.633):
    """Place HCP atoms within mask_region."""
    wall = np.zeros((N, N, N), dtype=bool)
    c_lat = c_over_a * a_lattice
    # Hex lattice vectors in grid coords
    # a1 = (a, 0, 0), a2 = (a/2, a*sqrt(3)/2, 0), a3 = (0, 0, c)
    frac_pos = [(0, 0, 0), (1.0/3.0, 2.0/3.0, 0.5)]
    n_a = int(N / a_lattice) + 2
    n_c = int(N / c_lat) + 2
    for iz in range(n_c):
        for ix in range(-1, n_a):
            for iy in range(-1, n_a):
                for fa, fb, fc in frac_pos:
                    # Cartesian from hex fractional
                    cx = (ix + fa) * a_lattice + (iy + fb) * a_lattice * 0.5
                    cy = (iy + fb) * a_lattice * math.sqrt(3) / 2.0
                    cz = (iz + fc) * c_lat
                    ci = int(round(cx))
                    cj = int(round(cy))
                    ck = int(round(cz))
                    if 0 <= ci < N and 0 <= cj < N and 0 <= ck < N:
                        if mask_region[ck, cj, ci]:
                            place_sphere(wall, N, (cx, cy, cz), atom_radius)
    wall &= mask_region
    return wall


def build_diamond_region(N, mask_region, a_lattice, atom_radius):
    """Place diamond cubic atoms within mask_region."""
    wall = np.zeros((N, N, N), dtype=bool)
    frac_pos = _diamond_atom_positions_fractional()
    n_cells = int(N / a_lattice) + 1
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                for fx, fy, fz in frac_pos:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * a_lattice
                    cz = (iz + fz) * a_lattice
                    ci = int(round(cx))
                    cj = int(round(cy))
                    ck = int(round(cz))
                    if 0 <= ci < N and 0 <= cj < N and 0 <= ck < N:
                        if mask_region[ck, cj, ci]:
                            place_sphere(wall, N, (cx, cy, cz), atom_radius)
    wall &= mask_region
    return wall


def build_a7_region(N, mask_region, a_lattice, atom_radius):
    """Place A7 (rhombohedral/layered) atoms within mask_region."""
    wall = np.zeros((N, N, N), dtype=bool)
    frac_pos = _a7_atom_positions_fractional()
    # A7 has shorter c (layer spacing ~ 0.6a)
    c_lat = 0.6 * a_lattice
    n_a = int(N / a_lattice) + 1
    n_c = int(N / c_lat) + 1
    for ix in range(n_a):
        for iy in range(n_a):
            for iz in range(n_c):
                for fx, fy, fz in frac_pos:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * a_lattice
                    cz = (iz + fz) * c_lat
                    ci = int(round(cx))
                    cj = int(round(cy))
                    ck = int(round(cz))
                    if 0 <= ci < N and 0 <= cj < N and 0 <= ck < N:
                        if mask_region[ck, cj, ci]:
                            place_sphere(wall, N, (cx, cy, cz), atom_radius)
    wall &= mask_region
    return wall


REGION_BUILDERS = {
    "BCC": build_bcc_region,
    "FCC": build_fcc_region,
    "HCP": build_hcp_region,
    "Diamond": build_diamond_region,
    "A7": build_a7_region,
}


# ==============================================================================
# PART A: INTERFACE CONFIGURATION BUILDERS
# ==============================================================================

def _half_mask(N, side):
    """Return boolean mask for left (x < N/2) or right (x >= N/2) half."""
    mask = np.zeros((N, N, N), dtype=bool)
    mid = N // 2
    if side == "left":
        mask[:, :, :mid] = True
    else:
        mask[:, :, mid:] = True
    return mask


def _interface_zone_mask(N, width=3):
    """Mask for the interface zone (a few cells centered at x = N/2)."""
    mask = np.zeros((N, N, N), dtype=bool)
    mid = N // 2
    hw = width // 2
    mask[:, :, mid - hw:mid + hw + 1] = True
    return mask


def _probes_in_region(N, wall_mask, region_mask, count=3, seed=42):
    """Find void-center probe positions inside a region."""
    free = (~wall_mask) & region_mask
    coords = np.argwhere(free)
    if len(coords) == 0:
        # Fallback: just use region center
        cz, cy, cx = np.argwhere(region_mask).mean(axis=0).astype(int)
        return [clamp_probe((cx, cy, cz), N)] * count
    rng = np.random.RandomState(seed)
    # Sample from the interior (avoid edges)
    margin = max(3, N // 16)
    interior = coords[
        (coords[:, 0] > margin) & (coords[:, 0] < N - margin) &
        (coords[:, 1] > margin) & (coords[:, 1] < N - margin) &
        (coords[:, 2] > margin) & (coords[:, 2] < N - margin)
    ]
    if len(interior) < count:
        interior = coords
    indices = rng.choice(len(interior), size=min(count, len(interior)), replace=False)
    probes = []
    for idx in indices:
        cz, cy, cx = interior[idx]
        probes.append(clamp_probe((cx, cy, cz), N))
    while len(probes) < count:
        probes.append(probes[-1])
    return probes


def _probes_at_interface(N, wall_mask, width=3, count=5, seed=99):
    """Probe positions along the interface zone."""
    izone = _interface_zone_mask(N, width)
    free = (~wall_mask) & izone
    coords = np.argwhere(free)
    if len(coords) == 0:
        mid = N // 2
        return [clamp_probe((mid, N // 4 + i * N // (count + 1), N // 2), N)
                for i in range(count)]
    rng = np.random.RandomState(seed)
    # Spread probes along the interface (different y,z positions)
    indices = rng.choice(len(coords), size=min(count, len(coords)), replace=False)
    probes = []
    for idx in indices:
        cz, cy, cx = coords[idx]
        probes.append(clamp_probe((cx, cy, cz), N))
    while len(probes) < count:
        probes.append(probes[-1])
    return probes


def _probes_in_interface_voids(N, wall_mask, width=5, count=2, seed=77):
    """Find the largest void pockets at the interface."""
    izone = _interface_zone_mask(N, width)
    free = (~wall_mask) & izone
    coords = np.argwhere(free)
    if len(coords) < count:
        mid = N // 2
        return [clamp_probe((mid, N // 3, N // 3), N),
                clamp_probe((mid, 2 * N // 3, 2 * N // 3), N)]
    # Use the point farthest from any wall as the void center
    from scipy.ndimage import distance_transform_edt
    dist_map = distance_transform_edt(~wall_mask) * izone
    # Find top-k maxima
    flat = dist_map.ravel()
    top_indices = np.argpartition(flat, -count)[-count:]
    probes = []
    for idx in top_indices:
        cz, cy, cx = np.unravel_index(idx, (N, N, N))
        probes.append(clamp_probe((cx, cy, cz), N))
    return probes


def build_interface_split(N, arch_a, arch_b, a_lattice, atom_radius):
    """Build a left/right split interface between two archetypes.

    Returns: wall_mask, probes_dict, labels_dict
    """
    mask_left = _half_mask(N, "left")
    mask_right = _half_mask(N, "right")

    wall_a = REGION_BUILDERS[arch_a](N, mask_left, a_lattice, atom_radius)
    wall_b = REGION_BUILDERS[arch_b](N, mask_right, a_lattice, atom_radius)
    wall_mask = wall_a | wall_b

    probes_a = _probes_in_region(N, wall_mask, mask_left, count=3, seed=10)
    probes_b = _probes_in_region(N, wall_mask, mask_right, count=3, seed=20)
    probes_iface = _probes_at_interface(N, wall_mask, width=3, count=5, seed=30)
    probes_ivoid = _probes_in_interface_voids(N, wall_mask, width=5, count=2, seed=40)

    all_probes = probes_a + probes_b + probes_iface + probes_ivoid
    labels = (["region_A"] * len(probes_a) +
              ["region_B"] * len(probes_b) +
              ["interface"] * len(probes_iface) +
              ["interface_void"] * len(probes_ivoid))

    return wall_mask, all_probes, labels


def build_interface_rotated(N, archetype, a_lattice, atom_radius, rotation_deg=45):
    """I7/I8: Same archetype, rotated or mirrored. Returns wall_mask, probes, labels."""
    mask_left = _half_mask(N, "left")
    mask_right = _half_mask(N, "right")

    # Left side: normal
    wall_a = REGION_BUILDERS[archetype](N, mask_left, a_lattice, atom_radius)

    # Right side: we shift the lattice by half a unit cell (grain boundary)
    # Implemented by offsetting the region mask
    offset = int(a_lattice * 0.5)
    mask_right_shifted = np.zeros((N, N, N), dtype=bool)
    if offset < N:
        mask_right_shifted[:, offset:, :] = mask_right[:, :-offset or None, :]
        mask_right_shifted[:, :offset, :] = mask_right[:, -offset:, :]
    else:
        mask_right_shifted = mask_right

    wall_b = REGION_BUILDERS[archetype](N, mask_right_shifted, a_lattice, atom_radius)
    # Shift wall_b back to align with right half
    wall_b_aligned = np.zeros((N, N, N), dtype=bool)
    wall_b_aligned[:, :, N // 2:] = wall_b[:, :, N // 2:]
    wall_mask = wall_a | wall_b_aligned

    probes_a = _probes_in_region(N, wall_mask, mask_left, count=3, seed=50)
    probes_b = _probes_in_region(N, wall_mask, mask_right, count=3, seed=60)
    probes_iface = _probes_at_interface(N, wall_mask, count=5, seed=70)
    probes_ivoid = _probes_in_interface_voids(N, wall_mask, count=2, seed=80)

    all_probes = probes_a + probes_b + probes_iface + probes_ivoid
    labels = (["region_A"] * 3 + ["region_B"] * 3 +
              ["interface"] * 5 + ["interface_void"] * 2)
    return wall_mask, all_probes, labels


def build_core_shell(N, arch_core, arch_shell, a_lattice, atom_radius):
    """I9: Sphere of archetype A in center, shell of archetype B around it."""
    center = N / 2.0
    r_core = N * 0.2
    r_shell_outer = N * 0.42

    # Core region: sphere
    z, y, x = np.ogrid[0:N, 0:N, 0:N]
    dist2 = (x - center)**2 + (y - center)**2 + (z - center)**2
    mask_core = dist2 <= r_core**2
    mask_shell = (dist2 > r_core**2) & (dist2 <= r_shell_outer**2)

    wall_core = REGION_BUILDERS[arch_core](N, mask_core, a_lattice, atom_radius)
    wall_shell = REGION_BUILDERS[arch_shell](N, mask_shell, a_lattice, atom_radius)
    wall_mask = wall_core | wall_shell

    # Interface: thin shell at r_core boundary
    mask_iface = (dist2 > (r_core - 2)**2) & (dist2 <= (r_core + 2)**2)

    probes_a = _probes_in_region(N, wall_mask, mask_core, count=3, seed=90)
    probes_b = _probes_in_region(N, wall_mask, mask_shell, count=3, seed=91)
    probes_iface = _probes_in_region(N, wall_mask, mask_iface, count=5, seed=92)
    probes_ivoid = _probes_in_region(N, wall_mask, mask_iface, count=2, seed=93)

    all_probes = probes_a + probes_b + probes_iface + probes_ivoid
    labels = (["region_A"] * 3 + ["region_B"] * 3 +
              ["interface"] * 5 + ["interface_void"] * 2)
    return wall_mask, all_probes, labels


def build_alternating_layers(N, a_lattice, atom_radius, n_layers=4):
    """I10: Alternating FCC/HCP layers along z-axis."""
    wall_mask = np.zeros((N, N, N), dtype=bool)
    layer_h = N // n_layers
    for i in range(n_layers):
        z_lo = i * layer_h
        z_hi = min((i + 1) * layer_h, N)
        layer_mask = np.zeros((N, N, N), dtype=bool)
        layer_mask[z_lo:z_hi, :, :] = True
        arch = "FCC" if i % 2 == 0 else "HCP"
        wall_layer = REGION_BUILDERS[arch](N, layer_mask, a_lattice, atom_radius)
        wall_mask |= wall_layer

    # Probes: in first FCC layer, first HCP layer, and at a boundary
    mid_fcc = layer_h // 2
    mid_hcp = layer_h + layer_h // 2
    mid = N // 2

    probes_a = [clamp_probe((mid, mid, p), N) for p in
                [N // 4, N // 3, N * 2 // 5]]  # deep in FCC layers
    probes_b = [clamp_probe((mid, mid, p), N) for p in
                [mid_hcp, mid_hcp + 2, mid_hcp - 2]]  # deep in HCP layers
    probes_iface = [clamp_probe((mid, y, layer_h), N) for y in
                    range(N // 4, 3 * N // 4, N // 5)][:5]
    probes_ivoid = [clamp_probe((mid, N // 3, layer_h), N),
                    clamp_probe((mid, 2 * N // 3, layer_h), N)]

    all_probes = probes_a + probes_b + probes_iface + probes_ivoid
    labels = (["region_A"] * 3 + ["region_B"] * 3 +
              ["interface"] * len(probes_iface) + ["interface_void"] * 2)
    return wall_mask, all_probes, labels


def build_icosahedral_cluster_in_bcc(N, a_lattice, atom_radius):
    """I11: 13-atom icosahedron at center, BCC lattice surrounding."""
    wall_mask = np.zeros((N, N, N), dtype=bool)
    center = N / 2.0
    r_ico = a_lattice * 0.8  # icosahedral cluster radius

    # 13-atom Mackay icosahedron: 1 center + 12 vertices
    ico_positions = [(center, center, center)]  # central atom
    # 12 vertices of icosahedron
    for i in range(12):
        if i < 5:
            theta = 2 * math.pi * i / 5
            phi_ang = math.atan(0.5)  # arctan(1/2)
            x = center + r_ico * math.sin(phi_ang) * math.cos(theta)
            y = center + r_ico * math.sin(phi_ang) * math.sin(theta)
            z = center + r_ico * math.cos(phi_ang)
        elif i < 10:
            theta = 2 * math.pi * (i - 5) / 5 + math.pi / 5
            phi_ang = math.pi - math.atan(0.5)
            x = center + r_ico * math.sin(phi_ang) * math.cos(theta)
            y = center + r_ico * math.sin(phi_ang) * math.sin(theta)
            z = center + r_ico * math.cos(phi_ang)
        elif i == 10:
            x, y, z = center, center, center + r_ico
        else:
            x, y, z = center, center, center - r_ico
        ico_positions.append((x, y, z))

    # Place icosahedral cluster atoms
    ico_wall = np.zeros((N, N, N), dtype=bool)
    for pos in ico_positions:
        place_sphere(ico_wall, N, pos, atom_radius * 0.9)

    # BCC matrix everywhere except near the cluster
    z_g, y_g, x_g = np.ogrid[0:N, 0:N, 0:N]
    dist2_center = (x_g - center)**2 + (y_g - center)**2 + (z_g - center)**2
    mask_outer = dist2_center > (r_ico * 1.5)**2
    bcc_wall = build_bcc_region(N, mask_outer, a_lattice, atom_radius)

    wall_mask = ico_wall | bcc_wall

    # Probes
    mask_inner = dist2_center <= (r_ico * 1.5)**2
    mask_iface_ring = (dist2_center > (r_ico * 1.2)**2) & (dist2_center <= (r_ico * 1.8)**2)

    probes_a = _probes_in_region(N, wall_mask, mask_inner, count=3, seed=110)
    probes_b = _probes_in_region(N, wall_mask, mask_outer, count=3, seed=111)
    probes_iface = _probes_in_region(N, wall_mask, mask_iface_ring, count=5, seed=112)
    probes_ivoid = _probes_in_region(N, wall_mask, mask_iface_ring, count=2, seed=113)

    all_probes = probes_a + probes_b + probes_iface + probes_ivoid
    labels = (["region_A"] * 3 + ["region_B"] * 3 +
              ["interface"] * 5 + ["interface_void"] * 2)
    return wall_mask, all_probes, labels


def build_five_archetype_junction(N, a_lattice, atom_radius):
    """I12: Grid divided into 5 angular wedges, each a different archetype."""
    wall_mask = np.zeros((N, N, N), dtype=bool)
    center_x = N / 2.0
    center_y = N / 2.0
    archetypes = ["BCC", "FCC", "HCP", "Diamond", "A7"]

    # Precompute angle grid (vectorized, no Python loops over pixels)
    iy_grid, ix_grid = np.mgrid[0:N, 0:N]
    angle_grid = np.arctan2(iy_grid - center_y, ix_grid - center_x)
    angle_grid[angle_grid < 0] += 2 * math.pi

    # 5 wedges in x-y plane (full z extent)
    for wi, arch in enumerate(archetypes):
        angle_lo = 2 * math.pi * wi / 5
        angle_hi = 2 * math.pi * (wi + 1) / 5
        wedge_2d = (angle_grid >= angle_lo) & (angle_grid < angle_hi)
        wedge_mask = np.broadcast_to(wedge_2d[np.newaxis, :, :],
                                     (N, N, N)).copy()
        wall_wedge = REGION_BUILDERS[arch](N, wedge_mask, a_lattice, atom_radius)
        wall_mask |= wall_wedge

    # Junction probes: near center where all 5 meet
    mid = int(center_x)
    probes_a = [clamp_probe((N // 4, N // 4, N // 2), N),
                clamp_probe((3 * N // 4, N // 4, N // 2), N),
                clamp_probe((N // 4, 3 * N // 4, N // 2), N)]
    probes_b = [clamp_probe((3 * N // 4, 3 * N // 4, N // 2), N),
                clamp_probe((mid, N // 4, N // 2), N),
                clamp_probe((mid, 3 * N // 4, N // 2), N)]
    probes_iface = [clamp_probe((mid + d, mid, N // 2), N)
                    for d in range(-4, 5, 2)][:5]
    probes_ivoid = [clamp_probe((mid, mid, N // 3), N),
                    clamp_probe((mid, mid, 2 * N // 3), N)]

    all_probes = probes_a + probes_b + probes_iface + probes_ivoid
    labels = (["region_A"] * 3 + ["region_B"] * 3 +
              ["interface"] * 5 + ["interface_void"] * 2)
    return wall_mask, all_probes, labels


# ==============================================================================
# PART A: INTERFACE CONFIGURATION TABLE
# ==============================================================================

INTERFACE_CONFIGS = {
    "I1":  ("BCC_FCC",       "BCC",     "FCC",     "split"),
    "I2":  ("FCC_Diamond",   "FCC",     "Diamond", "split"),
    "I3":  ("HCP_BCC",       "HCP",     "BCC",     "split"),
    "I4":  ("BCC_HCP",       "BCC",     "HCP",     "split"),
    "I5":  ("FCC_HCP",       "FCC",     "HCP",     "split"),
    "I6":  ("Diamond_A7",    "Diamond", "A7",      "split"),
    "I7":  ("BCC_BCC_rot",   "BCC",     "BCC",     "rotated"),
    "I8":  ("FCC_FCC_twin",  "FCC",     "FCC",     "rotated"),
    "I9":  ("BCC_core_FCC_shell", "BCC", "FCC",    "core_shell"),
    "I10": ("FCC_HCP_layers", "FCC",    "HCP",     "layers"),
    "I11": ("Ico_in_BCC",    "Ico",     "BCC",     "icosahedral"),
    "I12": ("All5_junction",  None,      None,      "five_junction"),
}


def build_interface_config(config_id, N, a_lattice, atom_radius):
    """Build one interface configuration. Returns (wall_mask, probes, labels)."""
    name, arch_a, arch_b, mode = INTERFACE_CONFIGS[config_id]

    if mode == "split":
        return build_interface_split(N, arch_a, arch_b, a_lattice, atom_radius)
    elif mode == "rotated":
        return build_interface_rotated(N, arch_a, a_lattice, atom_radius)
    elif mode == "core_shell":
        return build_core_shell(N, arch_a, arch_b, a_lattice, atom_radius)
    elif mode == "layers":
        return build_alternating_layers(N, a_lattice, atom_radius)
    elif mode == "icosahedral":
        return build_icosahedral_cluster_in_bcc(N, a_lattice, atom_radius)
    elif mode == "five_junction":
        return build_five_archetype_junction(N, a_lattice, atom_radius)
    else:
        raise ValueError(f"Unknown interface mode: {mode}")


# ==============================================================================
# PART B: DEEP INTERNAL GEOMETRY BUILDERS
# ==============================================================================

def build_deep_fcc(N, a_lattice, atom_radius):
    """Build FCC with explicit tetrahedral and octahedral void tracking.

    Returns: wall_mask, probes, probe_labels, void_masks dict
    """
    wall_mask = np.zeros((N, N, N), dtype=bool)
    void_tet = np.zeros((N, N, N), dtype=bool)
    void_oct = np.zeros((N, N, N), dtype=bool)
    void_channel = np.zeros((N, N, N), dtype=bool)

    nn_dist = a_lattice / math.sqrt(2)  # nearest neighbor distance in FCC
    tet_r = max(2.0, 0.225 * nn_dist)
    oct_r = max(3.0, 0.414 * nn_dist)
    chan_r = max(1.5, tet_r * 0.5)

    n_cells = int(N / a_lattice) + 1
    fcc_fracs = _fcc_atom_positions_fractional()

    # FCC atoms at (0,0,0), (0.5,0.5,0), (0.5,0,0.5), (0,0.5,0.5)
    atom_positions = []
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                for fx, fy, fz in fcc_fracs:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * a_lattice
                    cz = (iz + fz) * a_lattice
                    if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                        atom_positions.append((cx, cy, cz))
                        place_sphere(wall_mask, N, (cx, cy, cz), atom_radius)

    # Tetrahedral void positions: (0.25,0.25,0.25), (0.75,0.75,0.25), etc.
    tet_fracs = [
        (0.25, 0.25, 0.25), (0.75, 0.75, 0.25),
        (0.75, 0.25, 0.75), (0.25, 0.75, 0.75),
        (0.75, 0.75, 0.75), (0.25, 0.25, 0.75),
        (0.25, 0.75, 0.25), (0.75, 0.25, 0.25),
    ]
    tet_positions = []
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                for fx, fy, fz in tet_fracs:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * a_lattice
                    cz = (iz + fz) * a_lattice
                    if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                        tet_positions.append((cx, cy, cz))
                        place_sphere(void_tet, N, (cx, cy, cz), tet_r)

    # Octahedral void positions: (0.5,0,0), (0,0.5,0), (0,0,0.5), (0.5,0.5,0.5)
    oct_fracs = [
        (0.5, 0.0, 0.0), (0.0, 0.5, 0.0), (0.0, 0.0, 0.5),
        (0.5, 0.5, 0.5),
    ]
    oct_positions = []
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                for fx, fy, fz in oct_fracs:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * a_lattice
                    cz = (iz + fz) * a_lattice
                    if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                        oct_positions.append((cx, cy, cz))
                        place_sphere(void_oct, N, (cx, cy, cz), oct_r)

    # Channels: connect adjacent tet-oct pairs (small spheres at midpoints)
    chan_positions = []
    for tp in tet_positions[:50]:  # limit for performance
        best_dist = 1e9
        best_oct = None
        for op in oct_positions:
            d = math.sqrt(sum((a - b)**2 for a, b in zip(tp, op)))
            if d < best_dist:
                best_dist = d
                best_oct = op
        if best_oct is not None and best_dist < a_lattice * 0.5:
            mid = tuple((a + b) / 2 for a, b in zip(tp, best_oct))
            chan_positions.append(mid)
            place_sphere(void_channel, N, mid, chan_r)

    # Void masks should not overlap with walls
    void_tet &= ~wall_mask
    void_oct &= ~wall_mask
    void_channel &= ~wall_mask

    # Build probes: 3 tet, 3 oct, 2 channel, 2 wall-adjacent, 1 grid center
    probes = []
    labels = []

    for i, tp in enumerate(tet_positions[:3]):
        probes.append(clamp_probe(tp, N))
        labels.append("tet_void")
    for i, op in enumerate(oct_positions[:3]):
        probes.append(clamp_probe(op, N))
        labels.append("oct_void")
    for i, cp in enumerate(chan_positions[:2]):
        probes.append(clamp_probe(cp, N))
        labels.append("channel")
    # Wall-adjacent probes: just outside an atom
    if atom_positions:
        ap = atom_positions[0]
        probes.append(clamp_probe((ap[0] + atom_radius + 2, ap[1], ap[2]), N))
        labels.append("wall_adjacent")
        probes.append(clamp_probe((ap[0], ap[1] + atom_radius + 2, ap[2]), N))
        labels.append("wall_adjacent")
    # Grid center
    probes.append(clamp_probe((N / 2, N / 2, N / 2), N))
    labels.append("bulk")

    void_masks = {"tet": void_tet, "oct": void_oct, "channel": void_channel}

    # Flag small voids
    if tet_r < 3:
        print(f"  WARNING: FCC tet void radius {tet_r:.1f} cells < 3 (may not support mode)")
    if oct_r < 3:
        print(f"  WARNING: FCC oct void radius {oct_r:.1f} cells < 3 (may not support mode)")

    return wall_mask, probes, labels, void_masks


def build_deep_bcc(N, a_lattice, atom_radius):
    """Build BCC with explicit distorted tet and oct void tracking."""
    wall_mask = np.zeros((N, N, N), dtype=bool)
    void_tet = np.zeros((N, N, N), dtype=bool)
    void_oct = np.zeros((N, N, N), dtype=bool)
    void_channel = np.zeros((N, N, N), dtype=bool)

    nn_dist = a_lattice * math.sqrt(3) / 2  # BCC nearest neighbor
    tet_r = max(2.0, 0.291 * nn_dist / 2)
    oct_r = max(1.5, 0.155 * nn_dist / 2)
    chan_r = max(1.0, oct_r * 0.5)

    n_cells = int(N / a_lattice) + 1
    bcc_fracs = _bcc_atom_positions_fractional()

    atom_positions = []
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                for fx, fy, fz in bcc_fracs:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * a_lattice
                    cz = (iz + fz) * a_lattice
                    if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                        atom_positions.append((cx, cy, cz))
                        place_sphere(wall_mask, N, (cx, cy, cz), atom_radius)

    # BCC tetrahedral voids: 12 per unit cell (distorted)
    # Positions: (0.5,0.25,0), (0.5,0.75,0), (0.25,0,0.5), (0.75,0,0.5),
    #            (0,0.5,0.25), (0,0.5,0.75) and permutations
    tet_fracs = [
        (0.5, 0.25, 0.0), (0.5, 0.75, 0.0), (0.5, 0.0, 0.25), (0.5, 0.0, 0.75),
        (0.25, 0.0, 0.5), (0.75, 0.0, 0.5), (0.0, 0.25, 0.5), (0.0, 0.75, 0.5),
        (0.0, 0.5, 0.25), (0.0, 0.5, 0.75), (0.25, 0.5, 0.0), (0.75, 0.5, 0.0),
    ]
    tet_positions = []
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                for fx, fy, fz in tet_fracs:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * a_lattice
                    cz = (iz + fz) * a_lattice
                    if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                        tet_positions.append((cx, cy, cz))
                        place_sphere(void_tet, N, (cx, cy, cz), tet_r)

    # BCC octahedral voids: 6 per unit cell (distorted, smaller than tet!)
    oct_fracs = [
        (0.5, 0.0, 0.0), (0.0, 0.5, 0.0), (0.0, 0.0, 0.5),
        (0.5, 0.5, 0.0), (0.5, 0.0, 0.5), (0.0, 0.5, 0.5),
    ]
    oct_positions = []
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                for fx, fy, fz in oct_fracs:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * a_lattice
                    cz = (iz + fz) * a_lattice
                    if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                        oct_positions.append((cx, cy, cz))
                        place_sphere(void_oct, N, (cx, cy, cz), oct_r)

    # Channels
    chan_positions = []
    for tp in tet_positions[:40]:
        best_dist = 1e9
        best_oct = None
        for op in oct_positions:
            d = math.sqrt(sum((a - b)**2 for a, b in zip(tp, op)))
            if d < best_dist:
                best_dist = d
                best_oct = op
        if best_oct is not None and best_dist < a_lattice * 0.5:
            mid = tuple((a + b) / 2 for a, b in zip(tp, best_oct))
            chan_positions.append(mid)
            place_sphere(void_channel, N, mid, chan_r)

    void_tet &= ~wall_mask
    void_oct &= ~wall_mask
    void_channel &= ~wall_mask

    probes, labels = [], []
    for tp in tet_positions[:3]:
        probes.append(clamp_probe(tp, N))
        labels.append("tet_void")
    for op in oct_positions[:3]:
        probes.append(clamp_probe(op, N))
        labels.append("oct_void")
    for cp in chan_positions[:2]:
        probes.append(clamp_probe(cp, N))
        labels.append("channel")
    if atom_positions:
        ap = atom_positions[0]
        probes.append(clamp_probe((ap[0] + atom_radius + 2, ap[1], ap[2]), N))
        labels.append("wall_adjacent")
        probes.append(clamp_probe((ap[0], ap[1] + atom_radius + 2, ap[2]), N))
        labels.append("wall_adjacent")
    probes.append(clamp_probe((N / 2, N / 2, N / 2), N))
    labels.append("bulk")

    if tet_r < 3:
        print(f"  WARNING: BCC tet void radius {tet_r:.1f} cells < 3")
    if oct_r < 3:
        print(f"  WARNING: BCC oct void radius {oct_r:.1f} cells < 3")

    return wall_mask, probes, labels, {"tet": void_tet, "oct": void_oct, "channel": void_channel}


def build_deep_hcp(N, a_lattice, atom_radius, c_over_a=1.633):
    """Build HCP with explicit tet and oct void tracking."""
    wall_mask = np.zeros((N, N, N), dtype=bool)
    void_tet = np.zeros((N, N, N), dtype=bool)
    void_oct = np.zeros((N, N, N), dtype=bool)
    void_channel = np.zeros((N, N, N), dtype=bool)

    c_lat = c_over_a * a_lattice
    nn_dist = a_lattice  # HCP nearest neighbor = a
    tet_r = max(2.0, 0.225 * nn_dist)
    oct_r = max(3.0, 0.414 * nn_dist)
    chan_r = max(1.5, tet_r * 0.5)

    # Hex lattice vectors
    a1 = np.array([a_lattice, 0, 0])
    a2 = np.array([a_lattice / 2, a_lattice * math.sqrt(3) / 2, 0])
    a3 = np.array([0, 0, c_lat])

    n_a = int(N / a_lattice) + 2
    n_c = int(N / c_lat) + 2

    atom_positions = []
    hcp_basis = [(0, 0, 0), (1.0 / 3.0, 2.0 / 3.0, 0.5)]

    for iz in range(n_c):
        for ix in range(-1, n_a):
            for iy in range(-1, n_a):
                for fa, fb, fc in hcp_basis:
                    pos = (ix + fa) * a1 + (iy + fb) * a2 + (iz + fc) * a3
                    cx, cy, cz = pos[0], pos[1], pos[2]
                    if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                        atom_positions.append((cx, cy, cz))
                        place_sphere(wall_mask, N, (cx, cy, cz), atom_radius)

    # Tetrahedral voids in HCP: 4 per unit cell
    tet_basis = [
        (1.0 / 3.0, 1.0 / 3.0, 0.125),
        (2.0 / 3.0, 2.0 / 3.0, 0.125),
        (1.0 / 3.0, 1.0 / 3.0, 0.375),
        (2.0 / 3.0, 2.0 / 3.0, 0.375),
    ]
    tet_positions = []
    for iz in range(n_c):
        for ix in range(-1, n_a):
            for iy in range(-1, n_a):
                for fa, fb, fc in tet_basis:
                    pos = (ix + fa) * a1 + (iy + fb) * a2 + (iz + fc) * a3
                    cx, cy, cz = pos[0], pos[1], pos[2]
                    if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                        tet_positions.append((cx, cy, cz))
                        place_sphere(void_tet, N, (cx, cy, cz), tet_r)

    # Octahedral voids in HCP: 2 per unit cell
    oct_basis = [(0.0, 0.0, 0.25), (1.0 / 3.0, 2.0 / 3.0, 0.75)]
    oct_positions = []
    for iz in range(n_c):
        for ix in range(-1, n_a):
            for iy in range(-1, n_a):
                for fa, fb, fc in oct_basis:
                    pos = (ix + fa) * a1 + (iy + fb) * a2 + (iz + fc) * a3
                    cx, cy, cz = pos[0], pos[1], pos[2]
                    if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                        oct_positions.append((cx, cy, cz))
                        place_sphere(void_oct, N, (cx, cy, cz), oct_r)

    # Channels
    chan_positions = []
    for tp in tet_positions[:40]:
        best_dist = 1e9
        best_oct = None
        for op in oct_positions:
            d = math.sqrt(sum((a - b)**2 for a, b in zip(tp, op)))
            if d < best_dist:
                best_dist = d
                best_oct = op
        if best_oct is not None and best_dist < a_lattice * 0.8:
            mid = tuple((a + b) / 2 for a, b in zip(tp, best_oct))
            chan_positions.append(mid)
            place_sphere(void_channel, N, mid, chan_r)

    void_tet &= ~wall_mask
    void_oct &= ~wall_mask
    void_channel &= ~wall_mask

    probes, labels = [], []
    for tp in tet_positions[:3]:
        probes.append(clamp_probe(tp, N))
        labels.append("tet_void")
    for op in oct_positions[:3]:
        probes.append(clamp_probe(op, N))
        labels.append("oct_void")
    for cp in chan_positions[:2]:
        probes.append(clamp_probe(cp, N))
        labels.append("channel")
    if atom_positions:
        ap = atom_positions[0]
        probes.append(clamp_probe((ap[0] + atom_radius + 2, ap[1], ap[2]), N))
        labels.append("wall_adjacent")
    probes.append(clamp_probe((N / 2, N / 2, N / 2), N))
    labels.append("bulk")

    return wall_mask, probes, labels, {"tet": void_tet, "oct": void_oct, "channel": void_channel}


def build_deep_diamond(N, a_lattice, atom_radius):
    """Build Diamond with explicit large tetrahedral voids (66% void!)."""
    wall_mask = np.zeros((N, N, N), dtype=bool)
    void_tet = np.zeros((N, N, N), dtype=bool)
    void_channel = np.zeros((N, N, N), dtype=bool)

    nn_dist = a_lattice * math.sqrt(3) / 4  # diamond nearest neighbor
    tet_r = max(3.0, 0.225 * a_lattice)  # large voids in diamond
    chan_r = max(2.0, tet_r * 0.4)

    n_cells = int(N / a_lattice) + 1
    diamond_fracs = _diamond_atom_positions_fractional()

    atom_positions = []
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                for fx, fy, fz in diamond_fracs:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * a_lattice
                    cz = (iz + fz) * a_lattice
                    if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                        atom_positions.append((cx, cy, cz))
                        place_sphere(wall_mask, N, (cx, cy, cz), atom_radius)

    # Unoccupied tetrahedral sites in diamond:
    # Diamond occupies 4 out of 8 tet sites; the other 4 are large voids
    # Void positions: (0.75,0.75,0.75), (0.25,0.75,0.25),
    #                 (0.75,0.25,0.25), (0.25,0.25,0.75)
    void_fracs = [
        (0.75, 0.75, 0.75), (0.25, 0.75, 0.25),
        (0.75, 0.25, 0.25), (0.25, 0.25, 0.75),
    ]
    tet_positions = []
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                for fx, fy, fz in void_fracs:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * a_lattice
                    cz = (iz + fz) * a_lattice
                    if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                        tet_positions.append((cx, cy, cz))
                        place_sphere(void_tet, N, (cx, cy, cz), tet_r)

    # Channels between voids
    chan_positions = []
    for i, tp in enumerate(tet_positions[:30]):
        for j, tp2 in enumerate(tet_positions):
            if i >= j:
                continue
            d = math.sqrt(sum((a - b)**2 for a, b in zip(tp, tp2)))
            if d < a_lattice * 0.5:
                mid = tuple((a + b) / 2 for a, b in zip(tp, tp2))
                chan_positions.append(mid)
                place_sphere(void_channel, N, mid, chan_r)
                break  # one channel per void

    void_tet &= ~wall_mask
    void_channel &= ~wall_mask

    probes, labels = [], []
    for tp in tet_positions[:4]:
        probes.append(clamp_probe(tp, N))
        labels.append("tet_void")
    for cp in chan_positions[:2]:
        probes.append(clamp_probe(cp, N))
        labels.append("channel")
    if atom_positions:
        ap = atom_positions[0]
        probes.append(clamp_probe((ap[0] + atom_radius + 2, ap[1], ap[2]), N))
        labels.append("wall_adjacent")
    probes.append(clamp_probe((N / 2, N / 2, N / 2), N))
    labels.append("bulk")

    return wall_mask, probes, labels, {"tet": void_tet, "oct": np.zeros((N, N, N), dtype=bool),
                                        "channel": void_channel}


def build_deep_a7(N, a_lattice, atom_radius):
    """Build A7 (Bi) with inter-layer and intra-layer void tracking."""
    wall_mask = np.zeros((N, N, N), dtype=bool)
    void_inter = np.zeros((N, N, N), dtype=bool)  # between layers
    void_intra = np.zeros((N, N, N), dtype=bool)  # within layers
    void_channel = np.zeros((N, N, N), dtype=bool)

    c_lat = 0.6 * a_lattice
    inter_r = max(3.0, c_lat * 0.3)
    intra_r = max(2.0, a_lattice * 0.15)
    chan_r = max(1.5, intra_r * 0.5)

    n_a = int(N / a_lattice) + 1
    n_c = int(N / c_lat) + 1

    atom_positions = []
    a7_fracs = _a7_atom_positions_fractional()

    for ix in range(n_a):
        for iy in range(n_a):
            for iz in range(n_c):
                for fx, fy, fz in a7_fracs:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * a_lattice
                    cz = (iz + fz) * c_lat
                    if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                        atom_positions.append((cx, cy, cz))
                        place_sphere(wall_mask, N, (cx, cy, cz), atom_radius)

    # Inter-layer voids: midpoints between layers
    inter_positions = []
    for ix in range(n_a):
        for iy in range(n_a):
            for iz in range(n_c):
                cx = (ix + 0.5) * a_lattice
                cy = (iy + 0.5) * a_lattice
                cz = (iz + 0.5) * c_lat
                if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                    inter_positions.append((cx, cy, cz))
                    place_sphere(void_inter, N, (cx, cy, cz), inter_r)

    # Intra-layer voids: within each layer, gaps between atoms
    intra_positions = []
    for ix in range(n_a):
        for iy in range(n_a):
            for iz in range(n_c):
                cx = (ix + 0.25) * a_lattice
                cy = (iy + 0.75) * a_lattice
                cz = iz * c_lat
                if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                    intra_positions.append((cx, cy, cz))
                    place_sphere(void_intra, N, (cx, cy, cz), intra_r)

    # Channels connecting inter-layer voids
    chan_positions = []
    for i, ip in enumerate(inter_positions[:30]):
        for j, ip2 in enumerate(inter_positions):
            if i >= j:
                continue
            d = math.sqrt(sum((a - b)**2 for a, b in zip(ip, ip2)))
            if d < c_lat * 1.2:
                mid = tuple((a + b) / 2 for a, b in zip(ip, ip2))
                chan_positions.append(mid)
                place_sphere(void_channel, N, mid, chan_r)
                break

    void_inter &= ~wall_mask
    void_intra &= ~wall_mask
    void_channel &= ~wall_mask

    probes, labels = [], []
    for ip in inter_positions[:3]:
        probes.append(clamp_probe(ip, N))
        labels.append("tet_void")  # use tet_void as proxy for inter-layer
    for ip in intra_positions[:3]:
        probes.append(clamp_probe(ip, N))
        labels.append("oct_void")  # use oct_void as proxy for intra-layer
    for cp in chan_positions[:2]:
        probes.append(clamp_probe(cp, N))
        labels.append("channel")
    if atom_positions:
        ap = atom_positions[0]
        probes.append(clamp_probe((ap[0] + atom_radius + 2, ap[1], ap[2]), N))
        labels.append("wall_adjacent")
    probes.append(clamp_probe((N / 2, N / 2, N / 2), N))
    labels.append("bulk")

    return wall_mask, probes, labels, {"tet": void_inter, "oct": void_intra,
                                        "channel": void_channel}


def build_deep_mn(N, a_lattice, atom_radius):
    """Build alpha-Mn (I-43m, 58 atoms/cell) — simplified model.

    Uses approximate Wyckoff positions for the 58-atom cell:
    2a: (0, 0, 0)
    8c: (x, x, x) with x ~ 0.317
    24g: (x, x, z) with x ~ 0.357, z ~ 0.034
    24g': (x, x, z) with x ~ 0.089, z ~ 0.282
    """
    wall_mask = np.zeros((N, N, N), dtype=bool)
    void_primary = np.zeros((N, N, N), dtype=bool)
    void_secondary = np.zeros((N, N, N), dtype=bool)
    void_channel = np.zeros((N, N, N), dtype=bool)

    void_r = max(2.0, a_lattice * 0.06)
    chan_r = max(1.5, void_r * 0.5)

    # Generate 58 positions per unit cell
    def mn_positions_fractional():
        """Generate alpha-Mn 58-atom fractional positions."""
        positions = []
        # 2a: (0,0,0) + BCC translation (0.5,0.5,0.5)
        positions.append((0, 0, 0))
        positions.append((0.5, 0.5, 0.5))

        # 8c: (x,x,x) and symmetry equivalents, x=0.317
        x8 = 0.317
        for s1 in [x8, -x8]:
            for s2 in [x8, -x8]:
                for s3 in [x8, -x8]:
                    positions.append(((s1 % 1), (s2 % 1), (s3 % 1)))
                    positions.append(((s1 + 0.5) % 1, (s2 + 0.5) % 1, (s3 + 0.5) % 1))

        # 24g: (x,x,z) permutations, x=0.357, z=0.034
        xg, zg = 0.357, 0.034
        for x_val in [xg, -xg]:
            for z_val in [zg, -zg]:
                # Permutations of (x,x,z)
                positions.append(((x_val % 1), (x_val % 1), (z_val % 1)))
                positions.append(((x_val % 1), (z_val % 1), (x_val % 1)))
                positions.append(((z_val % 1), (x_val % 1), (x_val % 1)))
                # BCC translations
                positions.append(((x_val + 0.5) % 1, (x_val + 0.5) % 1, (z_val + 0.5) % 1))
                positions.append(((x_val + 0.5) % 1, (z_val + 0.5) % 1, (x_val + 0.5) % 1))
                positions.append(((z_val + 0.5) % 1, (x_val + 0.5) % 1, (x_val + 0.5) % 1))

        # 24g': (x,x,z), x=0.089, z=0.282
        xg2, zg2 = 0.089, 0.282
        for x_val in [xg2, -xg2]:
            for z_val in [zg2, -zg2]:
                positions.append(((x_val % 1), (x_val % 1), (z_val % 1)))
                positions.append(((x_val % 1), (z_val % 1), (x_val % 1)))
                positions.append(((z_val % 1), (x_val % 1), (x_val % 1)))
                positions.append(((x_val + 0.5) % 1, (x_val + 0.5) % 1, (z_val + 0.5) % 1))
                positions.append(((x_val + 0.5) % 1, (z_val + 0.5) % 1, (x_val + 0.5) % 1))
                positions.append(((z_val + 0.5) % 1, (x_val + 0.5) % 1, (x_val + 0.5) % 1))

        # Remove duplicates (within tolerance)
        unique = []
        for p in positions:
            p_mod = (p[0] % 1, p[1] % 1, p[2] % 1)
            is_dup = False
            for u in unique:
                if all(abs(a - b) < 0.01 for a, b in zip(p_mod, u)):
                    is_dup = True
                    break
            if not is_dup:
                unique.append(p_mod)
        return unique[:58]  # Cap at 58

    mn_fracs = mn_positions_fractional()
    n_cells = max(1, int(N / a_lattice))
    # With 58 atoms per cell, limit to 2x2x2 for performance
    n_cells = min(n_cells, 2)

    atom_positions = []
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                for fx, fy, fz in mn_fracs:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * a_lattice
                    cz = (iz + fz) * a_lattice
                    if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                        atom_positions.append((cx, cy, cz))
                        place_sphere(wall_mask, N, (cx, cy, cz), atom_radius * 0.7)

    # Find voids: use distance transform on free space
    from scipy.ndimage import distance_transform_edt
    dist_map = distance_transform_edt(~wall_mask)
    # Primary voids: local maxima with distance > void_r
    void_positions = []
    step = max(2, int(void_r))
    for iz in range(step, N - step, step):
        for iy in range(step, N - step, step):
            for ix in range(step, N - step, step):
                val = dist_map[iz, iy, ix]
                if val > void_r:
                    # Check if local maximum
                    local = dist_map[iz - 1:iz + 2, iy - 1:iy + 2, ix - 1:ix + 2]
                    if val >= local.max() - 0.1:
                        void_positions.append((ix, iy, iz, val))
                        place_sphere(void_primary, N, (ix, iy, iz), min(val, void_r * 2))

    # Sort by void size
    void_positions.sort(key=lambda v: -v[3])
    primary_voids = void_positions[:len(void_positions) // 2]
    secondary_voids = void_positions[len(void_positions) // 2:]

    for vp in secondary_voids:
        place_sphere(void_secondary, N, (vp[0], vp[1], vp[2]), min(vp[3], void_r))

    void_primary &= ~wall_mask
    void_secondary &= ~wall_mask

    probes, labels = [], []
    for vp in primary_voids[:4]:
        probes.append(clamp_probe((vp[0], vp[1], vp[2]), N))
        labels.append("tet_void")
    for vp in secondary_voids[:3]:
        probes.append(clamp_probe((vp[0], vp[1], vp[2]), N))
        labels.append("oct_void")
    if atom_positions:
        ap = atom_positions[0]
        probes.append(clamp_probe((ap[0] + atom_radius + 2, ap[1], ap[2]), N))
        labels.append("wall_adjacent")
    probes.append(clamp_probe((N / 2, N / 2, N / 2), N))
    labels.append("bulk")

    # Ensure we have enough probes
    while len(probes) < 8:
        probes.append(clamp_probe((N / 2, N / 2, N / 2), N))
        labels.append("bulk")

    return wall_mask, probes, labels, {"tet": void_primary, "oct": void_secondary,
                                        "channel": void_channel}


def build_deep_ga(N, a_lattice, atom_radius):
    """Build Ga (orthorhombic, Cmca, 8 atoms/cell) with CN=7 void structure.

    Ga is orthorhombic: a=4.52, b=7.66, c=4.53 A (nearly square in a-c, elongated b).
    Each atom has 1 nearest neighbor at 2.44 A and 6 at 2.71-2.79 A.
    The void structure creates the 7-fold coordination.
    """
    wall_mask = np.zeros((N, N, N), dtype=bool)
    void_primary = np.zeros((N, N, N), dtype=bool)
    void_secondary = np.zeros((N, N, N), dtype=bool)
    void_channel = np.zeros((N, N, N), dtype=bool)

    # Orthorhombic cell: b/a ~ 1.695, c/a ~ 1.002
    b_over_a = 1.695
    c_over_a = 1.002
    b_lat = a_lattice * b_over_a
    c_lat = a_lattice * c_over_a

    void_r = max(2.0, a_lattice * 0.12)
    chan_r = max(1.5, void_r * 0.5)

    # 8 atoms per cell (Cmca): approximate Wyckoff 8f positions
    ga_fracs = [
        (0.0, 0.155, 0.081), (0.0, 0.845, 0.919),
        (0.0, 0.655, 0.581), (0.0, 0.345, 0.419),
        (0.5, 0.655, 0.081), (0.5, 0.345, 0.919),
        (0.5, 0.155, 0.581), (0.5, 0.845, 0.419),
    ]

    n_a = int(N / a_lattice) + 1
    n_b = int(N / b_lat) + 1
    n_c = int(N / c_lat) + 1

    atom_positions = []
    for ix in range(n_a):
        for iy in range(n_b):
            for iz in range(n_c):
                for fx, fy, fz in ga_fracs:
                    cx = (ix + fx) * a_lattice
                    cy = (iy + fy) * b_lat
                    cz = (iz + fz) * c_lat
                    if 0 <= cx < N and 0 <= cy < N and 0 <= cz < N:
                        atom_positions.append((cx, cy, cz))
                        place_sphere(wall_mask, N, (cx, cy, cz), atom_radius)

    # Use distance transform to find voids
    from scipy.ndimage import distance_transform_edt
    dist_map = distance_transform_edt(~wall_mask)

    void_positions = []
    step = max(2, int(void_r))
    for iz in range(step, N - step, step):
        for iy in range(step, N - step, step):
            for ix in range(step, N - step, step):
                val = dist_map[iz, iy, ix]
                if val > void_r:
                    local = dist_map[max(0, iz - 1):iz + 2,
                                     max(0, iy - 1):iy + 2,
                                     max(0, ix - 1):ix + 2]
                    if val >= local.max() - 0.1:
                        void_positions.append((ix, iy, iz, val))
                        place_sphere(void_primary, N, (ix, iy, iz), min(val, void_r * 2))

    void_positions.sort(key=lambda v: -v[3])
    for vp in void_positions[len(void_positions) // 2:]:
        place_sphere(void_secondary, N, (vp[0], vp[1], vp[2]), min(vp[3], void_r))

    void_primary &= ~wall_mask
    void_secondary &= ~wall_mask

    probes, labels = [], []
    for vp in void_positions[:4]:
        probes.append(clamp_probe((vp[0], vp[1], vp[2]), N))
        labels.append("tet_void")
    for vp in void_positions[4:7]:
        probes.append(clamp_probe((vp[0], vp[1], vp[2]), N))
        labels.append("oct_void")
    if atom_positions:
        ap = atom_positions[0]
        probes.append(clamp_probe((ap[0] + atom_radius + 2, ap[1], ap[2]), N))
        labels.append("wall_adjacent")
    probes.append(clamp_probe((N / 2, N / 2, N / 2), N))
    labels.append("bulk")

    while len(probes) < 8:
        probes.append(clamp_probe((N / 2, N / 2, N / 2), N))
        labels.append("bulk")

    return wall_mask, probes, labels, {"tet": void_primary, "oct": void_secondary,
                                        "channel": void_channel}


def build_simple_control(N, archetype, a_lattice, atom_radius):
    """Build HPC-033-style simple lattice (no explicit void tracking). Control config."""
    full_mask = np.ones((N, N, N), dtype=bool)
    wall_mask = REGION_BUILDERS[archetype](N, full_mask, a_lattice, atom_radius)

    # Simple probes: just grid center and a few void-center guesses
    mid = N // 2
    probes = [
        clamp_probe((mid, mid, mid), N),
        clamp_probe((mid + int(a_lattice * 0.25), mid + int(a_lattice * 0.25), mid), N),
        clamp_probe((mid - int(a_lattice * 0.25), mid, mid + int(a_lattice * 0.25)), N),
        clamp_probe((mid, mid + int(a_lattice * 0.5), mid + int(a_lattice * 0.5)), N),
        clamp_probe((mid + int(a_lattice * 0.5), mid, mid), N),
        clamp_probe((mid, mid - int(a_lattice * 0.5), mid), N),
    ]
    labels = ["bulk"] * len(probes)

    # No explicit void masks
    void_masks = {
        "tet": np.zeros((N, N, N), dtype=bool),
        "oct": np.zeros((N, N, N), dtype=bool),
        "channel": np.zeros((N, N, N), dtype=bool),
    }
    return wall_mask, probes, labels, void_masks


# ==============================================================================
# PART B: DEEP GEOMETRY CONFIGURATION TABLE
# ==============================================================================

DEEP_CONFIGS = {
    "D1": ("Cu_FCC_deep",        "FCC",     build_deep_fcc),
    "D2": ("Fe_BCC_deep",        "BCC",     build_deep_bcc),
    "D3": ("Ti_HCP_deep",        "HCP",     build_deep_hcp),
    "D4": ("C_Diamond_deep",     "Diamond", build_deep_diamond),
    "D5": ("Bi_A7_deep",         "A7",      build_deep_a7),
    "D6": ("Mn_complex_deep",    "complex", build_deep_mn),
    "D7": ("Ga_CN7_deep",        "ortho",   build_deep_ga),
    "C1": ("Cu_FCC_simple",      "FCC",     None),
    "C2": ("Fe_BCC_simple",      "BCC",     None),
    "C3": ("Ti_HCP_simple",      "HCP",     None),
}


# ==============================================================================
# FULL 118-ELEMENT SWEEP — maps every element to its archetype builder
# Archetype assignments from Cipher v9 (Section IX, Coordinate 2)
# c/a ratios from crystallographic data for HCP elements
# ==============================================================================

# Format: Z -> (symbol, archetype, c_over_a or None)
# Archetypes: FCC, BCC, HCP, Diamond, A7, complex, molecular, noble_gas
ELEMENT_ARCHETYPE_MAP = {
    1: ("H", "molecular", None),    2: ("He", "HCP", 1.633),
    3: ("Li", "BCC", None),         4: ("Be", "HCP", 1.568),
    5: ("B", "molecular", None),    6: ("C", "Diamond", None),
    7: ("N", "molecular", None),    8: ("O", "molecular", None),
    9: ("F", "molecular", None),    10: ("Ne", "FCC", None),
    11: ("Na", "BCC", None),        12: ("Mg", "HCP", 1.624),
    13: ("Al", "FCC", None),        14: ("Si", "Diamond", None),
    15: ("P", "molecular", None),   16: ("S", "molecular", None),
    17: ("Cl", "molecular", None),  18: ("Ar", "FCC", None),
    19: ("K", "BCC", None),         20: ("Ca", "FCC", None),
    21: ("Sc", "HCP", 1.594),       22: ("Ti", "HCP", 1.588),
    23: ("V", "BCC", None),         24: ("Cr", "BCC", None),
    25: ("Mn", "complex", None),    26: ("Fe", "BCC", None),
    27: ("Co", "HCP", 1.623),       28: ("Ni", "FCC", None),
    29: ("Cu", "FCC", None),        30: ("Zn", "HCP", 1.856),
    31: ("Ga", "complex", None),    32: ("Ge", "Diamond", None),
    33: ("As", "A7", None),         34: ("Se", "A7", None),
    35: ("Br", "molecular", None),  36: ("Kr", "FCC", None),
    37: ("Rb", "BCC", None),        38: ("Sr", "FCC", None),
    39: ("Y", "HCP", 1.571),        40: ("Zr", "HCP", 1.593),
    41: ("Nb", "BCC", None),        42: ("Mo", "BCC", None),
    43: ("Tc", "HCP", 1.604),       44: ("Ru", "HCP", 1.582),
    45: ("Rh", "FCC", None),        46: ("Pd", "FCC", None),
    47: ("Ag", "FCC", None),        48: ("Cd", "HCP", 1.886),
    49: ("In", "FCC", None),        50: ("Sn", "Diamond", None),
    51: ("Sb", "A7", None),         52: ("Te", "A7", None),
    53: ("I", "molecular", None),   54: ("Xe", "FCC", None),
    55: ("Cs", "BCC", None),        56: ("Ba", "BCC", None),
    57: ("La", "HCP", 1.619),       58: ("Ce", "FCC", None),
    59: ("Pr", "HCP", 1.614),       60: ("Nd", "HCP", 1.614),
    61: ("Pm", "HCP", 1.611),       62: ("Sm", "HCP", 1.611),
    63: ("Eu", "BCC", None),        64: ("Gd", "HCP", 1.590),
    65: ("Tb", "HCP", 1.581),       66: ("Dy", "HCP", 1.573),
    67: ("Ho", "HCP", 1.570),       68: ("Er", "HCP", 1.570),
    69: ("Tm", "HCP", 1.571),       70: ("Yb", "FCC", None),
    71: ("Lu", "HCP", 1.585),       72: ("Hf", "HCP", 1.581),
    73: ("Ta", "BCC", None),        74: ("W", "BCC", None),
    75: ("Re", "HCP", 1.615),       76: ("Os", "HCP", 1.579),
    77: ("Ir", "FCC", None),        78: ("Pt", "FCC", None),
    79: ("Au", "FCC", None),        80: ("Hg", "A7", None),
    81: ("Tl", "HCP", 1.599),       82: ("Pb", "FCC", None),
    83: ("Bi", "A7", None),         84: ("Po", "complex", None),
    85: ("At", "molecular", None),  86: ("Rn", "FCC", None),
    87: ("Fr", "BCC", None),        88: ("Ra", "BCC", None),
    89: ("Ac", "FCC", None),        90: ("Th", "FCC", None),
    91: ("Pa", "complex", None),    92: ("U", "complex", None),
    93: ("Np", "complex", None),    94: ("Pu", "complex", None),
    95: ("Am", "HCP", 1.620),       96: ("Cm", "HCP", 1.621),
    97: ("Bk", "HCP", 1.620),       98: ("Cf", "HCP", 1.620),
    99: ("Es", "FCC", None),        100: ("Fm", "FCC", None),
    101: ("Md", "FCC", None),       102: ("No", "FCC", None),
    103: ("Lr", "HCP", 1.600),      104: ("Rf", "HCP", 1.580),
    105: ("Db", "BCC", None),       106: ("Sg", "BCC", None),
    107: ("Bh", "BCC", None),       108: ("Hs", "HCP", 1.580),
    109: ("Mt", "FCC", None),       110: ("Ds", "FCC", None),
    111: ("Rg", "FCC", None),       112: ("Cn", "HCP", 1.600),
    113: ("Nh", "HCP", 1.600),      114: ("Fl", "FCC", None),
    115: ("Mc", "HCP", 1.600),      116: ("Lv", "FCC", None),
    117: ("Ts", "molecular", None), 118: ("Og", "FCC", None),
}

# Map archetype string to builder function
ARCHETYPE_TO_BUILDER = {
    "FCC": build_deep_fcc,
    "BCC": build_deep_bcc,
    "HCP": build_deep_hcp,
    "Diamond": build_deep_diamond,
    "A7": build_deep_a7,
    "complex": build_deep_mn,     # use Mn-style complex builder for all complex
    "molecular": build_deep_fcc,  # molecular elements: use FCC as van der Waals packing
    "noble_gas": build_deep_fcc,  # noble gases condense into FCC
}


def generate_full_sweep_configs():
    """Generate DEEP_CONFIGS entries for all 118 elements."""
    configs = {}
    for z in range(1, 119):
        sym, arch, c_over_a = ELEMENT_ARCHETYPE_MAP[z]
        config_id = f"Z{z:03d}"
        name = f"{sym}_Z{z}_{arch}_deep"
        builder = ARCHETYPE_TO_BUILDER.get(arch, build_deep_fcc)
        configs[config_id] = (name, arch, builder, c_over_a)
    return configs


# ==============================================================================
# SIMULATION RUNNER (shared by Part A and Part B)
# ==============================================================================

def run_simulation(wall_mask, probes, labels, N, steps, config_name,
                   void_masks=None, part="A"):
    """Run FDTD simulation and collect all measurements.

    Args:
        wall_mask: boolean array of conducting walls
        probes: list of (x, y, z) probe positions
        labels: list of region labels for each probe
        N: grid size
        steps: number of FDTD steps
        config_name: string identifier
        void_masks: dict of {type: bool_mask} (Part B only)
        part: "A" or "B"

    Returns: result dict
    """
    print(f"\n{'='*60}")
    print(f"  Running {config_name} (Part {part})")
    print(f"  Grid: {N}^3 | Steps: {steps} | Probes: {len(probes)}")
    n_wall = int(np.sum(wall_mask))
    n_free = N**3 - n_wall
    print(f"  Wall cells: {n_wall:,} | Free cells: {n_free:,} "
          f"({100*n_free/N**3:.1f}% void)")
    print(f"{'='*60}")

    # Physical parameters
    dx = 1e-10  # 1 Angstrom per cell
    sim = EMFDTD3D(N, dx)
    sim.set_conductor(wall_mask)

    # Source: Gaussian-enveloped broadband pulse
    f_fundamental = C_LIGHT / (2.0 * N * dx)  # fundamental mode of the box
    omega = 2 * np.pi * f_fundamental
    t_width = 5.0 / f_fundamental

    # Sample every 10 steps as specified
    sample_every = 10
    dt_sample = sim.dt * sample_every

    # Time series storage
    probe_series = [[] for _ in probes]

    t_start = time_mod.monotonic()

    for step in range(steps):
        t = step * sim.dt

        # Broadband Gaussian pulse at grid center
        envelope = np.exp(-0.5 * ((t - 3 * t_width) / t_width) ** 2)
        source_val = float(envelope * np.sin(omega * t))

        # Inject at center of grid
        src = N // 2
        if 0 < src < N - 1:
            sim.Ez[src, src, src] += source_val

        sim.step()

        # Record probes
        if step % sample_every == 0:
            for i, (px, py, pz) in enumerate(probes):
                probe_series[i].append(sim.field_at(px, py, pz))

        # Progress
        if step > 0 and step % (steps // 4) == 0:
            elapsed = time_mod.monotonic() - t_start
            rate = step / elapsed
            eta = (steps - step) / rate
            print(f"    Step {step}/{steps} ({100*step/steps:.0f}%) "
                  f"- {rate:.0f} steps/s - ETA {eta:.0f}s")

    elapsed = time_mod.monotonic() - t_start
    print(f"  Completed in {elapsed:.1f}s ({steps/elapsed:.0f} steps/s)")

    # ---- SPECTRAL ANALYSIS ----
    print(f"  Analyzing spectra...")

    # Group probes by label
    label_set = sorted(set(labels))
    region_series = {lbl: [] for lbl in label_set}
    region_probes_idx = {lbl: [] for lbl in label_set}
    for i, lbl in enumerate(labels):
        region_series[lbl].append(probe_series[i])
        region_probes_idx[lbl].append(i)

    # Transient skip: first 20% of samples
    def clean_series(s):
        skip = len(s) // 5
        return s[skip:]

    # Composite spectrum: average of all probes
    all_clean = [clean_series(s) for s in probe_series if len(s) > 10]
    if all_clean:
        min_len = min(len(s) for s in all_clean)
        composite = np.mean([np.array(s[:min_len]) for s in all_clean], axis=0)
        comp_freqs, comp_amps = compute_fft_spectrum(list(composite), dt_sample)
        comp_peaks = find_peaks(comp_freqs, comp_amps, threshold_frac=0.08)
    else:
        comp_freqs, comp_amps = np.array([]), np.array([])
        comp_peaks = []

    # Per-region spectra
    per_region_spectra = {}
    per_region_peaks = {}
    per_region_series_clean = {}
    for lbl in label_set:
        series_list = region_series[lbl]
        clean_list = [clean_series(s) for s in series_list if len(s) > 10]
        per_region_series_clean[lbl] = clean_list
        if clean_list:
            min_len = min(len(s) for s in clean_list)
            avg = np.mean([np.array(s[:min_len]) for s in clean_list], axis=0)
            rfreqs, ramps = compute_fft_spectrum(list(avg), dt_sample)
            rpeaks = find_peaks(rfreqs, ramps, threshold_frac=0.08)
            per_region_spectra[lbl] = [{"frequency": round(f, 4), "amplitude": round(a, 8)}
                                       for f, a in rpeaks[:20]]
            per_region_peaks[lbl] = rpeaks
        else:
            per_region_spectra[lbl] = []
            per_region_peaks[lbl] = []

    # Hidden mode identification: composite peaks NOT in any individual region
    hidden_modes = []
    if len(comp_peaks) > 0 and len(per_region_peaks) > 0:
        for cf, ca in comp_peaks:
            # Check each region: what is the max amplitude near this frequency?
            max_individual = 0.0
            for lbl, rpeaks in per_region_peaks.items():
                for rf, ra in rpeaks:
                    if abs(rf - cf) / max(cf, 1e-30) < 0.05:
                        max_individual = max(max_individual, ra)
            # Hidden mode: composite amplitude > 2x any individual region's peak
            if max_individual > 0 and ca > 2.0 * max_individual:
                hidden_modes.append({
                    "frequency": round(cf, 4),
                    "amplitude": round(ca, 8),
                    "ratio_to_max_individual": round(ca / max_individual, 3),
                })

    # Mode counts
    mode_counts = {"composite": len(comp_peaks)}
    for lbl in label_set:
        mode_counts[lbl] = len(per_region_peaks.get(lbl, []))

    # Phase coherence within each region
    coherence = {}
    for lbl in label_set:
        clean_list = per_region_series_clean.get(lbl, [])
        if len(clean_list) >= 2:
            coherence[f"within_{lbl}"] = round(compute_phase_coherence(clean_list), 6)
        else:
            coherence[f"within_{lbl}"] = 1.0

    # Cross-region coherence (Part A: region_A vs region_B; Part B: tet vs oct)
    if part == "A":
        pair_a, pair_b = "region_A", "region_B"
    else:
        pair_a, pair_b = "tet_void", "oct_void"

    if pair_a in per_region_series_clean and pair_b in per_region_series_clean:
        cross_series = per_region_series_clean[pair_a] + per_region_series_clean[pair_b]
        if len(cross_series) >= 2:
            coherence["cross_AB"] = round(compute_phase_coherence(cross_series), 6)
        else:
            coherence["cross_AB"] = 0.0
    else:
        coherence["cross_AB"] = 0.0

    # Energy distribution across regions
    total_energy = sim.total_energy()
    energy_dist = {}
    if void_masks and total_energy > 0:
        E_field_sq = sim.Ex**2 + sim.Ey**2 + sim.Ez**2
        H_field_sq = sim.Hx**2 + sim.Hy**2 + sim.Hz**2
        field_energy = 0.5 * EPS_0 * E_field_sq + 0.5 * MU_0 * H_field_sq
        for vtype, vmask in void_masks.items():
            if np.any(vmask):
                energy_dist[vtype] = round(float(np.sum(field_energy[vmask])) /
                                           max(float(np.sum(field_energy)), 1e-30), 6)
            else:
                energy_dist[vtype] = 0.0
        wall_energy = float(np.sum(field_energy[wall_mask]))
        energy_dist["wall"] = round(wall_energy / max(float(np.sum(field_energy)), 1e-30), 6)
        free_mask = ~wall_mask
        for vtype in void_masks:
            free_mask = free_mask & ~void_masks[vtype]
        energy_dist["unclassified_void"] = round(
            float(np.sum(field_energy[free_mask])) /
            max(float(np.sum(field_energy)), 1e-30), 6)
    elif part == "A":
        # For interfaces: energy in left, right, and interface zones
        E_field_sq = sim.Ex**2 + sim.Ey**2 + sim.Ez**2
        H_field_sq = sim.Hx**2 + sim.Hy**2 + sim.Hz**2
        field_energy = 0.5 * EPS_0 * E_field_sq + 0.5 * MU_0 * H_field_sq
        total_fe = max(float(np.sum(field_energy)), 1e-30)
        mask_l = _half_mask(N, "left")
        mask_r = _half_mask(N, "right")
        mask_i = _interface_zone_mask(N, width=5)
        energy_dist["region_A"] = round(float(np.sum(field_energy[mask_l])) / total_fe, 6)
        energy_dist["region_B"] = round(float(np.sum(field_energy[mask_r])) / total_fe, 6)
        energy_dist["interface"] = round(float(np.sum(field_energy[mask_i])) / total_fe, 6)

    # Concentration metric
    if part == "A":
        # Interface energy concentration: interface_energy_density / bulk_energy_density
        mask_i = _interface_zone_mask(N, width=5)
        n_iface = max(int(np.sum(mask_i)), 1)
        n_bulk = max(N**3 - n_iface, 1)
        E_field_sq = sim.Ex**2 + sim.Ey**2 + sim.Ez**2
        iface_density = float(np.sum(E_field_sq[mask_i])) / n_iface
        bulk_density = float(np.sum(E_field_sq[~mask_i])) / n_bulk
        concentration = round(iface_density / max(bulk_density, 1e-30), 4)
    else:
        # Per-void-type concentration
        concentration = {}
        if void_masks:
            E_field_sq = sim.Ex**2 + sim.Ey**2 + sim.Ez**2
            total_density = float(np.sum(E_field_sq)) / max(N**3, 1)
            for vtype, vmask in void_masks.items():
                n_v = max(int(np.sum(vmask)), 1)
                v_density = float(np.sum(E_field_sq[vmask])) / n_v
                concentration[vtype] = round(v_density / max(total_density, 1e-30), 4)
        else:
            concentration = {"tet": 0, "oct": 0, "channel": 0}

    # Q-factors for top composite peaks
    q_factors = []
    if len(comp_peaks) > 0 and len(comp_freqs) > 0:
        for pf, pa in comp_peaks[:10]:
            q = compute_q_factor(comp_freqs, comp_amps, pf, pa)
            q_factors.append(round(float(q), 2))

    # Merit figure: mode_count * coherence_mean * max_Q
    coherence_vals = [v for v in coherence.values() if isinstance(v, (int, float))]
    mean_coherence = float(np.mean(coherence_vals)) if coherence_vals else 0.0
    max_q = max(q_factors) if q_factors else 0.0
    merit = round(len(comp_peaks) * abs(mean_coherence) * max_q, 4)

    # Format composite spectrum
    composite_spectrum = [
        {"frequency": round(f, 4), "amplitude": round(a, 8)}
        for f, a in comp_peaks[:20]
    ]

    result = {
        "test": "HPC-038",
        "part": part,
        "config_name": config_name,
        "grid": N,
        "steps": steps,
        "n_wall_cells": n_wall,
        "n_free_cells": n_free,
        "void_fraction": round(n_free / N**3, 4),
        "n_probes": len(probes),
        "probe_labels": labels,
        "composite_spectrum": composite_spectrum,
        "per_region_spectra": per_region_spectra,
        "hidden_modes": hidden_modes,
        "n_hidden_modes": len(hidden_modes),
        "mode_counts": mode_counts,
        "coherence": coherence,
        "energy_distribution": energy_dist,
        "concentration_at_interface": concentration if part == "A" else None,
        "concentration_per_void": concentration if part == "B" else None,
        "q_factors": q_factors,
        "merit": merit,
        "total_energy_final": sim.total_energy(),
        "elapsed_s": round(elapsed, 1),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

    return result


# ==============================================================================
# MAIN RUNNERS
# ==============================================================================

def run_part_a(N, steps, selected_configs=None):
    """Run all Part A interface configurations."""
    print("\n" + "=" * 70)
    print("  HPC-038 PART A: INTERFACE GEOMETRIES")
    print("=" * 70)

    a_lattice = N / 6.0  # ~6 unit cells across
    atom_radius = 0.3 * a_lattice / 2.0

    print(f"  Lattice constant: {a_lattice:.1f} grid cells")
    print(f"  Atom radius: {atom_radius:.1f} grid cells")

    configs_to_run = selected_configs or list(INTERFACE_CONFIGS.keys())
    results = []

    for config_id in configs_to_run:
        if config_id not in INTERFACE_CONFIGS:
            print(f"  WARNING: Unknown interface config {config_id}, skipping")
            continue

        name = INTERFACE_CONFIGS[config_id][0]
        full_name = f"{config_id}_{name}"

        try:
            wall_mask, probes, labels = build_interface_config(
                config_id, N, a_lattice, atom_radius)

            result = run_simulation(
                wall_mask, probes, labels, N, steps, full_name, part="A")

            results.append(result)

            # Save per-config
            out_path = RESULTS_DIR / "interfaces" / f"{full_name}.json"
            with open(out_path, "w") as f:
                json.dump(result, f, indent=2, default=str)
            print(f"  Saved: {out_path}")

        except Exception as e:
            print(f"  ERROR on {full_name}: {e}")
            traceback.print_exc()
            results.append({
                "test": "HPC-038", "part": "A", "config_name": full_name,
                "error": str(e),
                "timestamp": datetime.now(timezone.utc).isoformat(),
            })

    return results


def run_part_b(N, steps, selected_configs=None, full_sweep=False):
    """Run Part B deep geometry configurations.

    If full_sweep=True, runs all 118 elements instead of just the 7+3 key set.
    """
    print("\n" + "=" * 70)
    print("  HPC-038 PART B: DEEP INTERNAL GEOMETRY")
    if full_sweep:
        print("  MODE: FULL 118-ELEMENT SWEEP")
    print("=" * 70)

    a_lattice = N / 5.0  # ~5 unit cells across (need more resolution for voids)
    atom_radius = 0.3 * a_lattice / 2.0

    print(f"  Lattice constant: {a_lattice:.1f} grid cells")
    print(f"  Atom radius: {atom_radius:.1f} grid cells")

    # Determine which configs to run
    if full_sweep:
        sweep_configs = generate_full_sweep_configs()
        if selected_configs:
            # Filter sweep by selected Z numbers or config IDs
            configs_to_run = [c for c in selected_configs if c in sweep_configs]
        else:
            configs_to_run = list(sweep_configs.keys())
        active_configs = sweep_configs
        print(f"  Elements to run: {len(configs_to_run)}")
    else:
        configs_to_run = selected_configs or list(DEEP_CONFIGS.keys())
        active_configs = DEEP_CONFIGS

    results = []

    for config_id in configs_to_run:
        if full_sweep and config_id in active_configs:
            name, archetype, builder_fn, c_over_a = active_configs[config_id]
        elif config_id in DEEP_CONFIGS:
            name, archetype, builder_fn = DEEP_CONFIGS[config_id]
            c_over_a = None
        else:
            print(f"  WARNING: Unknown config {config_id}, skipping")
            continue

        full_name = f"{config_id}_{name}"

        try:
            if builder_fn is not None:
                # Detailed builder — pass c_over_a for HCP elements
                if archetype == "HCP" and c_over_a is not None:
                    wall_mask, probes, labels, void_masks = builder_fn(
                        N, a_lattice, atom_radius, c_over_a=c_over_a)
                else:
                    wall_mask, probes, labels, void_masks = builder_fn(
                        N, a_lattice, atom_radius)
            else:
                # Control: simple lattice
                wall_mask, probes, labels, void_masks = build_simple_control(
                    N, archetype, a_lattice, atom_radius)

            result = run_simulation(
                wall_mask, probes, labels, N, steps, full_name,
                void_masks=void_masks, part="B")

            # Add element metadata for full sweep
            if full_sweep:
                z_num = int(config_id[1:])
                sym = ELEMENT_ARCHETYPE_MAP[z_num][0]
                result["Z"] = z_num
                result["symbol"] = sym
                result["archetype"] = archetype
                result["c_over_a"] = c_over_a

            results.append(result)

            # Save per-config
            out_path = RESULTS_DIR / "deep_geometry" / f"{full_name}.json"
            with open(out_path, "w") as f:
                json.dump(result, f, indent=2, default=str)
            print(f"  Saved: {out_path}")

        except Exception as e:
            print(f"  ERROR on {full_name}: {e}")
            traceback.print_exc()
            results.append({
                "test": "HPC-038", "part": "B", "config_name": full_name,
                "error": str(e),
                "timestamp": datetime.now(timezone.utc).isoformat(),
            })

    return results


def print_summary(results_a, results_b):
    """Print summary comparison tables."""
    print("\n" + "=" * 70)
    print("  HPC-038 SUMMARY")
    print("=" * 70)

    if results_a:
        print("\n  PART A: INTERFACE GEOMETRIES")
        print(f"  {'Config':<25} {'Modes':>6} {'Hidden':>7} {'Coherence':>10} "
              f"{'Concentration':>14} {'Merit':>8}")
        print("  " + "-" * 72)
        for r in results_a:
            if "error" in r:
                print(f"  {r['config_name']:<25} ERROR: {r['error'][:40]}")
                continue
            modes = r.get("mode_counts", {}).get("composite", 0)
            hidden = r.get("n_hidden_modes", 0)
            coh = r.get("coherence", {})
            coh_vals = [v for v in coh.values() if isinstance(v, (int, float))]
            mean_coh = float(np.mean(coh_vals)) if coh_vals else 0
            conc = r.get("concentration_at_interface", 0)
            if isinstance(conc, dict):
                conc = sum(conc.values()) / max(len(conc), 1)
            merit = r.get("merit", 0)
            print(f"  {r['config_name']:<25} {modes:>6d} {hidden:>7d} "
                  f"{mean_coh:>10.4f} {conc:>14.4f} {merit:>8.2f}")

    if results_b:
        print("\n  PART B: DEEP INTERNAL GEOMETRY")
        print(f"  {'Config':<25} {'Modes':>6} {'Hidden':>7} {'Tet E%':>8} "
              f"{'Oct E%':>8} {'Chan E%':>8} {'Merit':>8}")
        print("  " + "-" * 72)
        for r in results_b:
            if "error" in r:
                print(f"  {r['config_name']:<25} ERROR: {r['error'][:40]}")
                continue
            modes = r.get("mode_counts", {}).get("composite", 0)
            hidden = r.get("n_hidden_modes", 0)
            edist = r.get("energy_distribution", {})
            tet_e = edist.get("tet", 0) * 100
            oct_e = edist.get("oct", 0) * 100
            chan_e = edist.get("channel", 0) * 100
            merit = r.get("merit", 0)
            print(f"  {r['config_name']:<25} {modes:>6d} {hidden:>7d} "
                  f"{tet_e:>7.2f}% {oct_e:>7.2f}% {chan_e:>7.2f}% {merit:>8.2f}")

        # Compare detailed vs control
        print("\n  DETAILED vs CONTROL COMPARISON:")
        pairs = [("D1", "C1", "Cu FCC"), ("D2", "C2", "Fe BCC"), ("D3", "C3", "Ti HCP")]
        results_by_name = {}
        for r in results_b:
            cn = r.get("config_name", "")
            for cfg_id in DEEP_CONFIGS:
                if cn.startswith(cfg_id + "_"):
                    results_by_name[cfg_id] = r
        for d_id, c_id, label in pairs:
            d_r = results_by_name.get(d_id)
            c_r = results_by_name.get(c_id)
            if d_r and c_r and "error" not in d_r and "error" not in c_r:
                d_modes = d_r.get("mode_counts", {}).get("composite", 0)
                c_modes = c_r.get("mode_counts", {}).get("composite", 0)
                d_hidden = d_r.get("n_hidden_modes", 0)
                print(f"    {label}: detailed={d_modes} modes, "
                      f"simple={c_modes} modes, "
                      f"hidden={d_hidden} new modes from void structure")


# ==============================================================================
# MAIN
# ==============================================================================

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="HPC-038: Hidden Geometry — Interface Resonance & Deep Internal Voids")
    parser.add_argument("--grid", type=int, default=128,
                        help="Grid size N (default: 128)")
    parser.add_argument("--steps", type=int, default=8000,
                        help="FDTD steps (default: 8000)")
    parser.add_argument("--part", type=str, default="AB",
                        choices=["A", "B", "AB"],
                        help="Which part to run (default: AB = both)")
    parser.add_argument("--configs", type=str, default=None,
                        help="Comma-separated config IDs (e.g., I1,I5,D1,D4,Z001,Z029)")
    parser.add_argument("--full-sweep", action="store_true",
                        help="Run all 118 elements with deep void geometry (Part B)")
    parser.add_argument("--z-range", type=str, default=None,
                        help="Element range for full sweep (e.g., '1-36' or '26,29,79')")
    args = parser.parse_args()

    N = args.grid
    steps = args.steps

    # Parse selected configs
    selected_a = None
    selected_b = None
    if args.configs:
        config_list = [c.strip() for c in args.configs.split(",")]
        selected_a = [c for c in config_list if c.startswith("I")]
        selected_b = [c for c in config_list
                      if c.startswith(("D", "C", "Z"))]
        if not selected_a:
            selected_a = None
        if not selected_b:
            selected_b = None

    # Parse z-range for full sweep
    if args.full_sweep and args.z_range:
        z_list = []
        for part in args.z_range.split(","):
            part = part.strip()
            if "-" in part:
                lo, hi = part.split("-")
                z_list.extend(range(int(lo), int(hi) + 1))
            else:
                z_list.append(int(part))
        selected_b = [f"Z{z:03d}" for z in z_list]

    print(f"HPC-038: Hidden Geometry")
    print(f"  Grid: {N}^3 = {N**3:,} cells")
    print(f"  Steps: {steps}")
    print(f"  Part: {args.part}")
    print(f"  Full sweep: {args.full_sweep}")
    if args.z_range:
        print(f"  Z range: {args.z_range}")
    print(f"  Configs: {args.configs or 'all'}")
    print(f"  Started: {datetime.now(timezone.utc).isoformat()}")

    t_total_start = time_mod.monotonic()
    results_a = []
    results_b = []

    if "A" in args.part and not args.full_sweep:
        results_a = run_part_a(N, steps, selected_configs=selected_a)

    if "B" in args.part:
        results_b = run_part_b(N, steps, selected_configs=selected_b,
                               full_sweep=args.full_sweep)

    # Print summary
    print_summary(results_a, results_b)

    # Save combined summary
    summary = {
        "test": "HPC-038",
        "grid": N,
        "steps": steps,
        "part": args.part,
        "n_configs_a": len(results_a),
        "n_configs_b": len(results_b),
        "total_elapsed_s": round(time_mod.monotonic() - t_total_start, 1),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "results_a": results_a,
        "results_b": results_b,
    }

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    summary_path = RESULTS_DIR / f"hpc038_summary_{ts}.json"
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2, default=str)

    print(f"\n  Summary saved: {summary_path}")
    print(f"  Total elapsed: {summary['total_elapsed_s']:.1f}s")
    print(f"  Done.")
