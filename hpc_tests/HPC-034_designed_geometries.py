#!/usr/bin/env python3
"""
HPC-034: DESIGNED GEOMETRIES -- SUPERCONDUCTOR, MAGNET, CONDUCTOR, FUSION
==========================================================================
Date: 2026-04-04
Depends on: HPC-033 (lattice resonance), HPC-030 (single-cavity approach)
Protocol: [Test Description First] -- pre-registered before coding

QUESTION: Can we DESIGN geometries that outperform natural elements for
specific properties? Run the same FDTD lattice resonance on DESIGNED voids
and compare fingerprints against known element benchmarks.

ENGINE: EMFDTD3D (Yee FDTD, Maxwell's curl equations)
METHOD: Single-cavity resonance (like HPC-030), not lattice arrays.
        3 Gaussian-enveloped sinusoidal sources at 120 deg, vertex + center
        probes, full FFT analysis (modes, Q, coherence, concentration).

GEOMETRIES:
  GROUP A (Superconductor):  A1 Truncated cube, A2 Cuboctahedron, A3 Truncated tetrahedron
  GROUP B (Magnet):          B1 Distorted truncated octahedron, B2 Mixed-void BCC
  GROUP C (Conductor):       C1 2D hexagonal sheet, C2 Sharpened rhombic dodecahedron
  GROUP D (Fusion):          D1 24-cell projection, D2 Torus, D3 70.53 deg rhombohedron
  REFERENCE:                 Truncated octahedron (BCC), Rhombic dodecahedron (FCC),
                             Regular tetrahedron (Diamond), Sphere (control)

Usage:
    python3 HPC-034_designed_geometries.py
    python3 HPC-034_designed_geometries.py --grid 96 --steps 5000
    python3 HPC-034_designed_geometries.py --grid 64 --steps 2000
"""

import argparse
import json
import math
import time as time_mod
import traceback
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from scipy.spatial import ConvexHull

# ==============================================================================
# IMPORT EMFDTD3D ENGINE FROM HPC-033 (same approach as HPC-033B)
# ==============================================================================

SCRIPT_DIR = Path(__file__).parent
RESULTS_DIR = SCRIPT_DIR / "results_hpc034"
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
# UTILITY: Deduplicate vertices
# ==============================================================================

def _deduplicate_vertices(verts, tol=1e-6):
    """Remove duplicate vertices within tolerance."""
    unique = []
    for v in verts:
        is_dup = False
        for u in unique:
            if np.linalg.norm(np.array(v) - np.array(u)) < tol:
                is_dup = True
                break
        if not is_dup:
            unique.append(list(v))
    return np.array(unique, dtype=float)


def _normalize_to_unit(verts):
    """Normalize vertices so the maximum distance from origin is 1.0."""
    max_r = np.max(np.linalg.norm(verts, axis=1))
    if max_r > 0:
        verts = verts / max_r
    return verts


# ==============================================================================
# GROUP A: SUPERCONDUCTOR CANDIDATES
# ==============================================================================

def get_truncated_cube():
    """A1: Truncated cube -- 14 faces (8 equilateral triangles + 6 regular octagons).

    Vertices from all permutations of (+/-xi, +/-1, +/-1) where xi = sqrt(2) - 1.
    """
    xi = math.sqrt(2) - 1.0
    raw = []
    base_coords = [xi, -xi, 1.0, -1.0]

    # Permutations of (+-xi, +-1, +-1)
    for sx in [1, -1]:
        for sy in [1, -1]:
            for sz in [1, -1]:
                raw.append([sx * xi, sy * 1.0, sz * 1.0])
                raw.append([sy * 1.0, sx * xi, sz * 1.0])
                raw.append([sy * 1.0, sz * 1.0, sx * xi])

    verts = _deduplicate_vertices(raw)
    verts = _normalize_to_unit(verts)
    hull = ConvexHull(verts)

    vertex_types = ["trunc_cube"] * len(verts)
    return "A1_Truncated_Cube", verts, hull.simplices.tolist(), vertex_types


def get_cuboctahedron():
    """A2: Cuboctahedron -- 14 faces (8 triangles + 6 squares).

    Vertices from all permutations of (+/-1, +/-1, 0).
    """
    raw = []
    for s1 in [1, -1]:
        for s2 in [1, -1]:
            raw.append([s1, s2, 0])
            raw.append([s1, 0, s2])
            raw.append([0, s1, s2])

    verts = _deduplicate_vertices(raw)
    verts = _normalize_to_unit(verts)
    hull = ConvexHull(verts)

    vertex_types = ["cuboctahedron"] * len(verts)
    return "A2_Cuboctahedron", verts, hull.simplices.tolist(), vertex_types


def get_truncated_tetrahedron():
    """A3: Truncated tetrahedron -- 8 faces (4 hexagons + 4 triangles).

    Vertices from even permutations of (+/-1, +/-1, +/-3) with an even number
    of minus signs applied to each permutation.
    """
    raw = []
    # Even permutations of (a, b, c): (a,b,c), (b,c,a), (c,a,b)
    base_values = [1, 1, 3]
    even_perms = [
        (0, 1, 2),  # (a, b, c)
        (1, 2, 0),  # (b, c, a)
        (2, 0, 1),  # (c, a, b)
    ]

    for perm in even_perms:
        a, b, c = base_values[perm[0]], base_values[perm[1]], base_values[perm[2]]
        # Even number of minus signs: 0 or 2 negatives
        # 0 negatives
        raw.append([a, b, c])
        # 2 negatives (choose 2 of 3 positions)
        raw.append([-a, -b, c])
        raw.append([-a, b, -c])
        raw.append([a, -b, -c])

    verts = _deduplicate_vertices(raw)
    verts = _normalize_to_unit(verts)
    hull = ConvexHull(verts)

    vertex_types = ["trunc_tet"] * len(verts)
    return "A3_Truncated_Tetrahedron", verts, hull.simplices.tolist(), vertex_types


# ==============================================================================
# GROUP B: MAGNET CANDIDATES
# ==============================================================================

def get_distorted_truncated_octahedron():
    """B1: Distorted truncated octahedron -- hexagonal faces pushed outward to 1.2x.

    Start from standard truncated octahedron vertices at permutations of (0, +-1, +-2),
    then scale vertices that participate in hexagonal faces outward by 1.2x radially.

    In the truncated octahedron, the hexagonal faces sit on planes perpendicular
    to the <111> directions. Vertices closer to those face normals get pushed out.
    """
    # Build standard truncated octahedron
    raw = []
    for perm in [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]:
        for s1 in [1, -1]:
            for s2 in [1, -1]:
                v = [0.0, 0.0, 0.0]
                v[perm[0]] = 0.0
                v[perm[1]] = s1 * 1.0
                v[perm[2]] = s2 * 2.0
                raw.append(v)

    verts = _deduplicate_vertices(raw)

    # Hexagonal face normals are along <111> directions
    hex_normals = np.array([
        [1, 1, 1], [1, 1, -1], [1, -1, 1], [1, -1, -1],
        [-1, 1, 1], [-1, 1, -1], [-1, -1, 1], [-1, -1, -1],
    ], dtype=float)
    hex_normals = hex_normals / np.linalg.norm(hex_normals[0])

    # Push vertices that are part of hexagonal faces outward by 1.2x
    # A vertex belongs to a hexagonal face if it has high projection onto a <111> normal
    for i in range(len(verts)):
        v = verts[i]
        r = np.linalg.norm(v)
        if r < 0.01:
            continue
        v_hat = v / r
        # Check maximum alignment with any hex normal
        max_alignment = max(abs(np.dot(v_hat, hn)) for hn in hex_normals)
        # Vertices on hex faces have high alignment (close to the face plane normal)
        # For truncated octahedron, hex-face vertices have alignment ~0.7-0.9
        if max_alignment > 0.6:
            # Scale radially outward by 1.2x
            verts[i] = v * 1.2

    verts = _normalize_to_unit(verts)
    hull = ConvexHull(verts)

    vertex_types = ["distorted_trunc_oct"] * len(verts)
    return "B1_Distorted_Trunc_Oct", verts, hull.simplices.tolist(), vertex_types


def get_mixed_void_bcc(N, sphere_radius_frac=0.30):
    """B2: Mixed-void BCC -- two sizes of spheres at BCC lattice points.

    Alternating r1=0.3, r2=0.25 (as fractions of half-cell-size).
    Returns (wall_mask, cell_centers) directly since this is not a convex hull geometry.
    """
    n_cells = 3
    margin = N // 8
    lattice_span = N - 2 * margin
    cell_size = lattice_span / n_cells
    r1 = 0.30 * cell_size / 2.0  # larger spheres
    r2 = 0.25 * cell_size / 2.0  # smaller spheres

    wall_mask = np.zeros((N, N, N), dtype=bool)
    atom_idx = 0

    # Place atoms at BCC positions with alternating sizes
    for ix in range(n_cells + 1):
        for iy in range(n_cells + 1):
            for iz in range(n_cells + 1):
                # Corner atoms
                cx = margin + ix * cell_size
                cy = margin + iy * cell_size
                cz = margin + iz * cell_size
                r = r1 if (atom_idx % 2 == 0) else r2
                sm = _sphere_mask((N, N, N), (cx, cy, cz), r)
                wall_mask |= sm
                atom_idx += 1

                # Body center atoms
                if ix < n_cells and iy < n_cells and iz < n_cells:
                    bx = margin + (ix + 0.5) * cell_size
                    by = margin + (iy + 0.5) * cell_size
                    bz = margin + (iz + 0.5) * cell_size
                    r = r2 if (atom_idx % 2 == 0) else r1
                    sm = _sphere_mask((N, N, N), (bx, by, bz), r)
                    wall_mask |= sm
                    atom_idx += 1

    # Cell centers = void centers
    cell_centers = []
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                cx = margin + (ix + 0.5) * cell_size
                cy = margin + (iy + 0.5) * cell_size
                cz = margin + (iz + 0.5) * cell_size
                cell_centers.append((int(cx), int(cy), int(cz)))

    return wall_mask, cell_centers


# ==============================================================================
# GROUP C: CONDUCTOR CANDIDATES
# ==============================================================================

def get_2d_hexagonal_sheet(N, sphere_radius_frac=0.30):
    """C1: 2D hexagonal sheet -- graphene-like flat lattice in z=N/2 plane.

    Sphere walls in a hexagonal pattern on the z=N/2 plane, free space above
    and below. This is a 2D lattice in a 3D simulation.
    Returns (wall_mask, cell_centers).
    """
    margin = N // 8
    lattice_span = N - 2 * margin
    n_hex = 4  # 4x4 hexagonal cells
    a = lattice_span / n_hex
    sphere_r = sphere_radius_frac * a / 2.0
    z_plane = N // 2

    wall_mask = np.zeros((N, N, N), dtype=bool)
    atom_positions = []

    # Hexagonal lattice: a1 = (a, 0), a2 = (a/2, a*sqrt(3)/2)
    # Two-atom basis for honeycomb: (0,0) and (a/2, a*sqrt(3)/6)
    for ix in range(-1, n_hex + 2):
        for iy in range(-1, n_hex + 2):
            # Atom A
            px = margin + ix * a + iy * a * 0.5
            py = margin + iy * a * math.sqrt(3) / 2.0
            if 0 <= px < N and 0 <= py < N:
                atom_positions.append((px, py, z_plane))

            # Atom B (honeycomb offset)
            bx = px + a * 0.5
            by = py + a * math.sqrt(3) / 6.0
            if 0 <= bx < N and 0 <= by < N:
                atom_positions.append((bx, by, z_plane))

    # Place cylindrical walls (spheres in the z-plane, extend a few cells in z)
    wall_thickness = max(2, int(sphere_r * 0.5))
    for (ax, ay, az) in atom_positions:
        for dz in range(-wall_thickness, wall_thickness + 1):
            zz = az + dz
            if 0 <= zz < N:
                sm = _sphere_mask((N, N, N), (ax, ay, zz), sphere_r)
                wall_mask |= sm

    # Cell centers: hexagonal void centers at z_plane and above/below
    cell_centers = []
    for ix in range(n_hex):
        for iy in range(n_hex):
            cx = margin + (ix + 0.5) * a + iy * a * 0.5
            cy = margin + (iy + 0.5) * a * math.sqrt(3) / 2.0
            cx = int(max(1, min(N - 2, cx)))
            cy = int(max(1, min(N - 2, cy)))
            # Probe at the plane, and above/below
            cell_centers.append((cx, cy, z_plane))
            cell_centers.append((cx, cy, min(N - 2, z_plane + N // 6)))
            cell_centers.append((cx, cy, max(1, z_plane - N // 6)))

    return wall_mask, cell_centers


def get_sharpened_rhombic_dodecahedron():
    """C2: Sharpened rhombic dodecahedron -- FCC void with 3-valent vertices
    pushed outward by 20%.

    Start from standard rhombic dodecahedron, identify 3-valent vertices
    (the 8 cube-corner positions), push them 20% further from center.
    """
    # 8 three-valent vertices (cube vertices)
    verts_3v = []
    for sx in [-1, 1]:
        for sy in [-1, 1]:
            for sz in [-1, 1]:
                verts_3v.append([sx, sy, sz])

    # 6 four-valent vertices (octahedron vertices)
    verts_4v = [
        [2, 0, 0], [-2, 0, 0],
        [0, 2, 0], [0, -2, 0],
        [0, 0, 2], [0, 0, -2],
    ]

    verts = np.array(verts_3v + verts_4v, dtype=float)

    # Push the 3-valent vertices outward by 20%
    for i in range(8):  # first 8 are 3-valent
        verts[i] *= 1.20

    verts = _normalize_to_unit(verts)
    hull = ConvexHull(verts)

    vertex_types = (["3v_sharpened"] * 8) + (["4v_standard"] * 6)
    return "C2_Sharpened_Rhombic_Dodec", verts, hull.simplices.tolist(), vertex_types


# ==============================================================================
# GROUP D: FUSION CONFINEMENT
# ==============================================================================

def get_24cell_projection():
    """D1: 24-cell projection into 3D.

    The 24-cell has 24 vertices in 4D:
      8 from permutations of (+/-1, 0, 0, 0) -- project to 3D by dropping 4th coord
      16 from (+/-0.5, +/-0.5, +/-0.5, +/-0.5) with even number of minus signs --
         project to 3D by dropping 4th coord

    Note: dropping the 4th coordinate collapses some vertices.
    """
    raw = []

    # 8 vertices from permutations of (+-1, 0, 0, 0)
    # When projected to 3D (drop 4th coord):
    # (1,0,0,0) -> (1,0,0)
    # (-1,0,0,0) -> (-1,0,0)
    # (0,1,0,0) -> (0,1,0)
    # (0,-1,0,0) -> (0,-1,0)
    # (0,0,1,0) -> (0,0,1)
    # (0,0,-1,0) -> (0,0,-1)
    # (0,0,0,1) -> (0,0,0)  -- collapses to origin
    # (0,0,0,-1) -> (0,0,0) -- collapses to origin
    for axis in range(4):
        for sign in [1, -1]:
            v4d = [0.0, 0.0, 0.0, 0.0]
            v4d[axis] = sign
            raw.append([v4d[0], v4d[1], v4d[2]])  # drop 4th coordinate

    # 16 vertices from (+-0.5, +-0.5, +-0.5, +-0.5) with even number of minus signs
    for s0 in [1, -1]:
        for s1 in [1, -1]:
            for s2 in [1, -1]:
                for s3 in [1, -1]:
                    # Count negatives
                    n_neg = sum(1 for s in [s0, s1, s2, s3] if s < 0)
                    if n_neg % 2 == 0:  # even number of minus signs
                        raw.append([s0 * 0.5, s1 * 0.5, s2 * 0.5])

    verts = _deduplicate_vertices(raw, tol=0.01)

    # Remove origin if present (collapsed vertex)
    non_origin = []
    for v in verts:
        if np.linalg.norm(v) > 0.01:
            non_origin.append(v)
    verts = np.array(non_origin, dtype=float)

    verts = _normalize_to_unit(verts)
    hull = ConvexHull(verts)

    vertex_types = ["24cell_proj"] * len(verts)
    return "D1_24cell_Projection", verts, hull.simplices.tolist(), vertex_types


def build_torus_mask(N, major_frac=0.4, minor_frac=0.15, wall_cells=2):
    """D2: Torus -- toroidal cavity (tokamak geometry).

    PEC walls forming a torus: major radius = major_frac * N,
    minor radius = minor_frac * N.
    Returns (wall_mask, probe_positions).
    """
    center = N // 2
    R_major = major_frac * N  # major radius in grid cells
    R_minor = minor_frac * N  # minor radius in grid cells

    wall_mask = np.zeros((N, N, N), dtype=bool)

    z, y, x = np.ogrid[0:N, 0:N, 0:N]
    # Distance from the central axis (z-axis through center)
    dx = x - center
    dy = y - center
    dz = z - center
    rho = np.sqrt(dx.astype(float)**2 + dy.astype(float)**2)  # distance from z-axis

    # Distance from the torus ring
    # d_torus = sqrt((rho - R_major)^2 + dz^2)
    d_torus = np.sqrt((rho - R_major)**2 + dz.astype(float)**2)

    inner = d_torus <= R_minor
    outer = d_torus <= (R_minor + wall_cells)
    wall_mask = outer & ~inner

    n_interior = int(inner.sum())

    # Probe positions around the torus
    probes = []
    for k in range(12):
        angle = 2 * math.pi * k / 12
        # Point on the torus center ring
        px = int(center + R_major * math.cos(angle))
        py = int(center + R_major * math.sin(angle))
        pz = center
        px = max(1, min(N - 2, px))
        py = max(1, min(N - 2, py))
        probes.append((px, py, pz))

    # Also probes at top and bottom of the minor cross-section
    for k in range(4):
        angle = 2 * math.pi * k / 4
        px = int(center + R_major * math.cos(angle))
        py = int(center + R_major * math.sin(angle))
        pz_top = min(N - 2, int(center + R_minor * 0.5))
        pz_bot = max(1, int(center - R_minor * 0.5))
        px = max(1, min(N - 2, px))
        py = max(1, min(N - 2, py))
        probes.append((px, py, pz_top))
        probes.append((px, py, pz_bot))

    return wall_mask, probes, n_interior


def get_70_53_rhombohedron():
    """D3: 70.53 degree rhombohedron -- face angles at arccos(1/3) = 70.53 deg.

    A rhombohedron is a parallelepiped with all edges equal and all face angles
    equal. For the 70.53 degree angle (the tetrahedral angle / 24-cell angle):

    Edge vectors from one vertex:
      a1 = (1, 0, 0)  (normalized later)
      a2 = (cos(alpha), sin(alpha), 0)
      a3 chosen so that angle(a1,a3) = angle(a2,a3) = alpha

    where alpha = 70.53 degrees = arccos(1/3).
    """
    alpha = math.acos(1.0 / 3.0)  # 70.53 degrees
    ca = math.cos(alpha)
    sa = math.sin(alpha)

    # Edge vectors
    a1 = np.array([1.0, 0.0, 0.0])
    a2 = np.array([ca, sa, 0.0])
    # a3 must satisfy: a3.a1 = ca, a3.a2 = ca
    # a3 = (ca, a3y, a3z) where ca*ca + sa*a3y = ca => a3y = ca*(1-ca)/sa
    a3y = ca * (1.0 - ca) / sa
    a3z = math.sqrt(max(0, 1.0 - ca**2 - a3y**2))
    a3 = np.array([ca, a3y, a3z])

    # 8 vertices of the parallelepiped
    raw = []
    for i in [0, 1]:
        for j in [0, 1]:
            for k in [0, 1]:
                v = i * a1 + j * a2 + k * a3
                raw.append(v.tolist())

    verts = np.array(raw, dtype=float)
    # Center at origin
    centroid = np.mean(verts, axis=0)
    verts = verts - centroid
    verts = _normalize_to_unit(verts)

    hull = ConvexHull(verts)
    vertex_types = ["rhombohedron_70"] * len(verts)
    return "D3_Rhombohedron_70deg", verts, hull.simplices.tolist(), vertex_types


# ==============================================================================
# REFERENCE GEOMETRIES (from HPC-030, for comparison)
# ==============================================================================

def get_ref_truncated_octahedron():
    """BCC Wigner-Seitz cell: truncated octahedron (Nb/Fe benchmark)."""
    raw = []
    for perm in [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]:
        for s1 in [1, -1]:
            for s2 in [1, -1]:
                v = [0.0, 0.0, 0.0]
                v[perm[0]] = 0.0
                v[perm[1]] = s1 * 1.0
                v[perm[2]] = s2 * 2.0
                raw.append(v)
    verts = _deduplicate_vertices(raw)
    verts = _normalize_to_unit(verts)
    hull = ConvexHull(verts)
    return "REF_Truncated_Octahedron_BCC", verts, hull.simplices.tolist(), ["uniform"] * len(verts)


def get_ref_rhombic_dodecahedron():
    """FCC Wigner-Seitz cell: rhombic dodecahedron (Cu benchmark)."""
    verts_3v = [[sx, sy, sz] for sx in [-1, 1] for sy in [-1, 1] for sz in [-1, 1]]
    verts_4v = [[2, 0, 0], [-2, 0, 0], [0, 2, 0], [0, -2, 0], [0, 0, 2], [0, 0, -2]]
    verts = np.array(verts_3v + verts_4v, dtype=float)
    verts = _normalize_to_unit(verts)
    hull = ConvexHull(verts)
    return "REF_Rhombic_Dodecahedron_FCC", verts, hull.simplices.tolist(), \
        (["3-valent"] * 8) + (["4-valent"] * 6)


def get_ref_regular_tetrahedron():
    """Diamond void: regular tetrahedron (insulator benchmark)."""
    v = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], dtype=float)
    v = _normalize_to_unit(v)
    hull = ConvexHull(v)
    return "REF_Regular_Tetrahedron_Diamond", v, hull.simplices.tolist(), ["tet_vertex"] * 4


def get_ref_sphere():
    """Sphere control."""
    n = 42
    pts = []
    for i in range(n):
        theta = math.acos(1 - 2 * (i + 0.5) / n)
        phi_a = math.pi * (1 + math.sqrt(5)) * i
        pts.append([math.sin(theta) * math.cos(phi_a),
                     math.sin(theta) * math.sin(phi_a), math.cos(theta)])
    verts = np.array(pts, dtype=float)
    return "REF_Sphere_Control", verts, None, ["uniform"] * n


# ==============================================================================
# BUILD CAVITY FROM CONVEX HULL (adapted from HPC-030)
# ==============================================================================

def build_cavity(sim, verts, faces, R_cells, wall_cells=2, is_sphere=False):
    """Build PEC cavity from vertex/face geometry.
    Returns n_interior (count of interior cells).
    """
    N = sim.N
    center = N // 2
    R_inner = R_cells
    R_outer = R_cells + wall_cells

    if is_sphere:
        coords = np.mgrid[0:N, 0:N, 0:N].astype(np.float32)
        coords[0] -= center
        coords[1] -= center
        coords[2] -= center
        r2 = coords[0]**2 + coords[1]**2 + coords[2]**2
        inside_inner = r2 <= R_inner**2
        inside_outer = r2 <= R_outer**2
        wall = inside_outer & ~inside_inner
        sim.set_conductor(wall)
        return int(inside_inner.sum())

    face_normals = []
    face_dist_inner = []
    face_dist_outer = []
    for f in faces:
        v0, v1, v2 = verts[f[0]], verts[f[1]], verts[f[2]]
        normal = np.cross(v1 - v0, v2 - v0)
        norm_len = np.linalg.norm(normal)
        if norm_len < 1e-10:
            continue
        normal = normal / norm_len
        d = np.dot(v0, normal)
        if d < 0:
            normal = -normal
            d = -d
        face_normals.append(normal)
        face_dist_inner.append(d * R_inner)
        face_dist_outer.append(d * R_outer)

    face_normals = np.array(face_normals)
    coords = np.mgrid[0:N, 0:N, 0:N].astype(np.float32)
    coords[0] -= center
    coords[1] -= center
    coords[2] -= center

    inside_outer = np.ones((N, N, N), dtype=bool)
    inside_inner = np.ones((N, N, N), dtype=bool)
    for i in range(len(face_normals)):
        n = face_normals[i]
        sd = n[0] * coords[0] + n[1] * coords[1] + n[2] * coords[2]
        inside_outer &= (sd <= face_dist_outer[i])
        inside_inner &= (sd <= face_dist_inner[i])

    wall = inside_outer & ~inside_inner
    sim.set_conductor(wall)
    return int(inside_inner.sum())


# ==============================================================================
# RUN ONE GEOMETRY (single-cavity approach like HPC-030, with FFT from HPC-033)
# ==============================================================================

def run_single_cavity(name, verts, faces, vertex_types, N, steps,
                      is_sphere=False, group="", benchmark=""):
    """Run EM cavity resonance for one designed geometry.

    Same protocol as HPC-030:
      - Build cavity from convex hull
      - 3 sources at 120 deg in equatorial plane
      - Probes at each vertex (85% radius) and center
      - Full FFT analysis

    Returns result dict with complete resonance fingerprint.
    """
    print(f"\n  {name} ({len(verts)} vertices, group={group})")

    # Physical parameters
    cavity_radius_m = 0.05
    dx = 2.2 * cavity_radius_m / N * 2
    R_cells = int(cavity_radius_m / dx)
    freq = C_LIGHT / (4 * cavity_radius_m)

    sim = EMFDTD3D(N, dx)
    n_interior = build_cavity(sim, verts, faces, R_cells, is_sphere=is_sphere)
    print(f"    Interior: {n_interior} cells")

    if n_interior < 10:
        print(f"    SKIP: too few interior cells")
        return None

    center = N // 2
    omega = 2 * np.pi * freq
    t_width = 5.0 / freq

    # Place probes at each vertex (85% radius to stay inside wall)
    vtx_pos = {}
    max_r = np.max(np.linalg.norm(verts, axis=1))
    for i, v in enumerate(verts):
        vn = v / max_r * R_cells * 0.85
        ix = max(1, min(N - 2, int(center + vn[0])))
        iy = max(1, min(N - 2, int(center + vn[1])))
        iz = max(1, min(N - 2, int(center + vn[2])))
        vtx_pos[f"v{i:02d}"] = (ix, iy, iz)

    # Center probe
    center_pos = (center, center, center)

    # Equatorial midpoints for baseline
    eq_pos = {}
    for k in range(6):
        angle = 2 * math.pi * k / 6
        r = R_cells * 0.4
        ix = max(1, min(N - 2, int(center + r * math.cos(angle))))
        iy = max(1, min(N - 2, int(center + r * math.sin(angle))))
        eq_pos[f"eq{k}"] = (ix, iy, center)

    # Time series storage
    vtx_series = {name_v: [] for name_v in vtx_pos}
    center_series = []
    eq_series = {name_e: [] for name_e in eq_pos}

    sample_every = max(1, steps // 500)  # aim for ~500 samples
    dt_sample = sim.dt * sample_every

    t_start = time_mod.monotonic()

    for step in range(steps):
        t = step * sim.dt
        envelope = np.exp(-0.5 * ((t - 3 * t_width) / t_width) ** 2)
        source = envelope * np.sin(omega * t)

        # 3 sources at 120 deg in equatorial plane
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = max(1, min(N - 2, int(center + R_cells * 0.3 * math.cos(angle))))
            sy = max(1, min(N - 2, int(center + R_cells * 0.3 * math.sin(angle))))
            sim.Ez[sx, sy, center] += source

        sim.step()

        # Record time series at sample intervals
        if step % sample_every == 0:
            for vname, (vx, vy, vz) in vtx_pos.items():
                vtx_series[vname].append(sim.field_at(vx, vy, vz))
            center_series.append(sim.field_at(*center_pos))
            for ename, (ex, ey, ez) in eq_pos.items():
                eq_series[ename].append(sim.field_at(ex, ey, ez))

        if step > 0 and step % (steps // 5) == 0:
            print(f"    {100 * step // steps}% E={sim.total_energy():.3e}")

    elapsed = time_mod.monotonic() - t_start

    # ---- VERTEX RMS ANALYSIS (HPC-030 style) ----
    transient_skip_frac = 5  # skip first 20%

    vtx_rms = {}
    for vname, series in vtx_series.items():
        arr = np.array(series[len(series) // transient_skip_frac:])
        vtx_rms[vname] = float(np.sqrt(np.mean(arr**2))) if len(arr) > 0 else 0

    eq_rms_vals = []
    for ename, series in eq_series.items():
        arr = np.array(series[len(series) // transient_skip_frac:])
        eq_rms_vals.append(float(np.sqrt(np.mean(arr**2))) if len(arr) > 0 else 0)

    center_arr = np.array(center_series[len(center_series) // transient_skip_frac:])
    center_rms = float(np.sqrt(np.mean(center_arr**2))) if len(center_arr) > 0 else 0

    max_vtx_rms = max(vtx_rms.values()) if vtx_rms else 0
    min_vtx_rms = min(vtx_rms.values()) if vtx_rms else 0
    mean_vtx_rms = float(np.mean(list(vtx_rms.values()))) if vtx_rms else 0
    std_vtx_rms = float(np.std(list(vtx_rms.values()))) if vtx_rms else 0
    mean_eq_rms = float(np.mean(eq_rms_vals)) if eq_rms_vals else 0

    concentration = max_vtx_rms / mean_eq_rms if mean_eq_rms > 0 else 0
    uniformity = 1.0 - (std_vtx_rms / mean_vtx_rms) if mean_vtx_rms > 0 else 0
    differentiation = max_vtx_rms / min_vtx_rms if min_vtx_rms > 0 else float('inf')

    # Group by vertex type
    type_groups = {}
    for i, vtype in enumerate(vertex_types[:len(verts)]):
        vname = f"v{i:02d}"
        if vtype not in type_groups:
            type_groups[vtype] = []
        type_groups[vtype].append(vtx_rms.get(vname, 0))

    type_summary = {}
    for vtype, rms_list in type_groups.items():
        type_summary[vtype] = {
            "count": len(rms_list),
            "mean_rms": float(np.mean(rms_list)),
            "std_rms": float(np.std(rms_list)),
            "max_rms": float(np.max(rms_list)),
            "min_rms": float(np.min(rms_list)),
        }

    # ---- FFT / SPECTRAL ANALYSIS (HPC-033 style) ----
    all_peaks = []
    all_q_factors = []
    cell_spectra = []
    total_spectral_density = 0.0

    # Analyze vertex time series
    for vname, series in vtx_series.items():
        if len(series) < 10:
            continue
        transient_skip = len(series) // 5
        series_clean = series[transient_skip:]
        cell_spectra.append(series_clean)

        freqs, amps = compute_fft_spectrum(series_clean, dt_sample)
        if len(freqs) == 0:
            continue

        peaks = find_peaks(freqs, amps, threshold_frac=0.10)
        for pf, pa in peaks:
            q = compute_q_factor(freqs, amps, pf, pa)
            all_peaks.append((pf, pa))
            all_q_factors.append(q)

        total_spectral_density += float(np.sum(amps**2))

    # Also analyze center probe
    if len(center_series) > 10:
        transient_skip = len(center_series) // 5
        center_clean = center_series[transient_skip:]
        center_freqs, center_amps = compute_fft_spectrum(center_clean, dt_sample)
        if len(center_freqs) > 0:
            center_peaks = find_peaks(center_freqs, center_amps, threshold_frac=0.10)
            for pf, pa in center_peaks:
                q = compute_q_factor(center_freqs, center_amps, pf, pa)
                all_peaks.append((pf, pa))
                all_q_factors.append(q)
            total_spectral_density += float(np.sum(center_amps**2))

    # Phase coherence across vertex probes
    phase_coherence = compute_phase_coherence(cell_spectra)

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

    # Spectral width
    if unique_peaks:
        peak_freqs_arr = np.array([p[0] for p in unique_peaks])
        spectral_width = float(peak_freqs_arr.max() - peak_freqs_arr.min())
    else:
        spectral_width = 0.0

    # Q-factors for top peaks
    peak_q_factors = [round(float(q), 2) for q in all_q_factors[:10]]

    # Resonance spectrum (top 20 peaks)
    resonance_spectrum = [
        {"frequency": round(f, 4), "amplitude": round(a, 8)}
        for f, a in unique_peaks[:20]
    ]

    # Doublet analysis: check for two dominant peaks close together
    doublet_gap = None
    doublet_ratio = None
    if len(unique_peaks) >= 2:
        f1, a1 = unique_peaks[0]
        f2, a2 = unique_peaks[1]
        doublet_gap = abs(f1 - f2)
        doublet_ratio = a2 / a1 if a1 > 0 else 0
        # Normalize gap by fundamental
        if freq > 0:
            doublet_gap_normalized = doublet_gap / freq
        else:
            doublet_gap_normalized = 0
    else:
        doublet_gap_normalized = None

    result = {
        "geometry": name,
        "group": group,
        "benchmark": benchmark,
        "n_vertices": len(verts),
        "n_interior": n_interior,
        "grid_N": N,
        "steps": steps,
        # Vertex concentration (HPC-030 metrics)
        "max_vertex_rms": max_vtx_rms,
        "min_vertex_rms": min_vtx_rms,
        "mean_vertex_rms": mean_vtx_rms,
        "std_vertex_rms": std_vtx_rms,
        "mean_equatorial_rms": mean_eq_rms,
        "center_rms": center_rms,
        "concentration_ratio": round(concentration, 4),
        "uniformity": round(uniformity, 4),
        "differentiation_ratio": round(differentiation, 4),
        "vertex_type_summary": type_summary,
        # Spectral (HPC-033 metrics)
        "resonance_spectrum": resonance_spectrum,
        "mode_count": mode_count,
        "spectral_width": round(spectral_width, 4),
        "peak_Q_factors": peak_q_factors,
        "phase_coherence": round(phase_coherence, 6),
        "total_spectral_density": round(total_spectral_density, 6),
        "doublet_gap_normalized": round(doublet_gap_normalized, 6) if doublet_gap_normalized is not None else None,
        "doublet_ratio": round(doublet_ratio, 6) if doublet_ratio is not None else None,
        # Energy
        "total_energy_final": sim.total_energy(),
        "elapsed_s": round(elapsed, 1),
        "per_vertex_rms": {k: round(v, 8) for k, v in vtx_rms.items()},
    }

    q_max = max(peak_q_factors) if peak_q_factors else 0
    print(f"    Concentration: {concentration:.1f}x | Uniformity: {uniformity:.3f}")
    print(f"    Modes: {mode_count} | Q_max: {q_max:.1f} | Coherence: {phase_coherence:.3f}")
    print(f"    Doublet gap (norm): {doublet_gap_normalized}" if doublet_gap_normalized is not None else "    No doublet")
    for vtype, summary in type_summary.items():
        print(f"    {vtype}: mean={summary['mean_rms']:.3e} "
              f"+/-{summary['std_rms']:.3e} (n={summary['count']})")
    print(f"    {elapsed:.1f}s")

    return result


def run_lattice_geometry(name, build_fn, N, steps, group="", benchmark=""):
    """Run EM resonance for lattice-based geometries (B2, C1) that are
    defined as wall masks rather than convex hulls.

    build_fn(N) -> (wall_mask, probe_positions)

    Same analysis pipeline: 3 sources at 120 deg, FFT, peaks, Q, coherence.
    """
    print(f"\n  {name} (lattice geometry, group={group})")

    cavity_radius_m = 0.05
    dx = 2.2 * cavity_radius_m / N * 2
    freq = C_LIGHT / (4 * cavity_radius_m)
    R_cells = int(cavity_radius_m / dx)

    sim = EMFDTD3D(N, dx)

    wall_mask, cell_centers = build_fn(N)

    # Apply walls
    sim.set_conductor(wall_mask)
    n_void = int(np.sum(~wall_mask))
    n_wall = int(np.sum(wall_mask))
    print(f"    Void cells: {n_void}, Wall cells: {n_wall}")

    if not cell_centers:
        print(f"    SKIP: no probe positions")
        return None

    center = N // 2
    omega = 2 * np.pi * freq
    t_width = 5.0 / freq

    # Clamp probes
    probe_positions = []
    for (cx, cy, cz) in cell_centers:
        px = max(1, min(N - 2, int(cx)))
        py = max(1, min(N - 2, int(cy)))
        pz = max(1, min(N - 2, int(cz)))
        probe_positions.append((px, py, pz))

    # Center probe
    center_pos = (center, center, center)

    # Time series storage
    cell_series = [[] for _ in probe_positions]
    center_series = []

    sample_every = max(1, steps // 500)
    dt_sample = sim.dt * sample_every

    t_start = time_mod.monotonic()

    for step in range(steps):
        t = step * sim.dt
        envelope = np.exp(-0.5 * ((t - 3 * t_width) / t_width) ** 2)
        source = envelope * np.sin(omega * t)

        # 3 sources at 120 deg
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = max(1, min(N - 2, int(center + R_cells * 0.3 * math.cos(angle))))
            sy = max(1, min(N - 2, int(center + R_cells * 0.3 * math.sin(angle))))
            sim.Ez[sx, sy, center] += source

        sim.step()

        if step % sample_every == 0:
            for i, (px, py, pz) in enumerate(probe_positions):
                cell_series[i].append(sim.field_at(px, py, pz))
            center_series.append(sim.field_at(*center_pos))

        if step > 0 and step % (steps // 5) == 0:
            print(f"    {100 * step // steps}% E={sim.total_energy():.3e}")

    elapsed = time_mod.monotonic() - t_start

    # ---- SPECTRAL ANALYSIS ----
    all_peaks = []
    all_q_factors = []
    spectra_for_coherence = []
    total_spectral_density = 0.0

    for i, series in enumerate(cell_series):
        if len(series) < 10:
            continue
        transient_skip = len(series) // 5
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

    # Center probe analysis
    if len(center_series) > 10:
        transient_skip = len(center_series) // 5
        center_clean = center_series[transient_skip:]
        center_freqs, center_amps = compute_fft_spectrum(center_clean, dt_sample)
        if len(center_freqs) > 0:
            center_peaks = find_peaks(center_freqs, center_amps, threshold_frac=0.10)
            for pf, pa in center_peaks:
                q = compute_q_factor(center_freqs, center_amps, pf, pa)
                all_peaks.append((pf, pa))
                all_q_factors.append(q)
            total_spectral_density += float(np.sum(center_amps**2))

    center_arr = np.array(center_series[len(center_series) // 5:])
    center_rms = float(np.sqrt(np.mean(center_arr**2))) if len(center_arr) > 0 else 0

    # Probe RMS
    probe_rms_vals = []
    for series in cell_series:
        arr = np.array(series[len(series) // 5:])
        probe_rms_vals.append(float(np.sqrt(np.mean(arr**2))) if len(arr) > 0 else 0)

    mean_probe_rms = float(np.mean(probe_rms_vals)) if probe_rms_vals else 0
    max_probe_rms = max(probe_rms_vals) if probe_rms_vals else 0
    min_probe_rms = min(probe_rms_vals) if probe_rms_vals else 0
    std_probe_rms = float(np.std(probe_rms_vals)) if probe_rms_vals else 0

    concentration = max_probe_rms / center_rms if center_rms > 0 else 0
    uniformity = 1.0 - (std_probe_rms / mean_probe_rms) if mean_probe_rms > 0 else 0

    phase_coherence = compute_phase_coherence(spectra_for_coherence)

    # Deduplicate peaks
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
    resonance_spectrum = [
        {"frequency": round(f, 4), "amplitude": round(a, 8)}
        for f, a in unique_peaks[:20]
    ]

    doublet_gap_normalized = None
    doublet_ratio = None
    if len(unique_peaks) >= 2:
        f1, a1 = unique_peaks[0]
        f2, a2 = unique_peaks[1]
        doublet_gap = abs(f1 - f2)
        doublet_ratio = round(a2 / a1 if a1 > 0 else 0, 6)
        doublet_gap_normalized = round(doublet_gap / freq if freq > 0 else 0, 6)

    result = {
        "geometry": name,
        "group": group,
        "benchmark": benchmark,
        "n_probes": len(probe_positions),
        "n_void_cells": n_void,
        "n_wall_cells": n_wall,
        "grid_N": N,
        "steps": steps,
        "max_probe_rms": max_probe_rms,
        "min_probe_rms": min_probe_rms,
        "mean_probe_rms": mean_probe_rms,
        "std_probe_rms": std_probe_rms,
        "center_rms": center_rms,
        "concentration_ratio": round(concentration, 4),
        "uniformity": round(uniformity, 4),
        "resonance_spectrum": resonance_spectrum,
        "mode_count": mode_count,
        "spectral_width": round(spectral_width, 4),
        "peak_Q_factors": peak_q_factors,
        "phase_coherence": round(phase_coherence, 6),
        "total_spectral_density": round(total_spectral_density, 6),
        "doublet_gap_normalized": doublet_gap_normalized,
        "doublet_ratio": doublet_ratio,
        "total_energy_final": sim.total_energy(),
        "elapsed_s": round(elapsed, 1),
    }

    q_max = max(peak_q_factors) if peak_q_factors else 0
    print(f"    Concentration: {concentration:.1f}x | Uniformity: {uniformity:.3f}")
    print(f"    Modes: {mode_count} | Q_max: {q_max:.1f} | Coherence: {phase_coherence:.3f}")
    print(f"    Doublet gap (norm): {doublet_gap_normalized}" if doublet_gap_normalized is not None else "    No doublet")
    print(f"    {elapsed:.1f}s")

    return result


def run_torus_geometry(N, steps):
    """Run the torus (D2) as a special case with its own mask builder."""
    name = "D2_Torus"
    print(f"\n  {name} (toroidal cavity, group=D_Fusion)")

    cavity_radius_m = 0.05
    dx = 2.2 * cavity_radius_m / N * 2
    freq = C_LIGHT / (4 * cavity_radius_m)
    R_cells = int(cavity_radius_m / dx)

    sim = EMFDTD3D(N, dx)

    wall_mask, probes, n_interior = build_torus_mask(N, major_frac=0.4, minor_frac=0.15, wall_cells=2)
    sim.set_conductor(wall_mask)

    print(f"    Interior: {n_interior} cells, Probes: {len(probes)}")

    if n_interior < 10:
        print(f"    SKIP: too few interior cells")
        return None

    center = N // 2
    omega = 2 * np.pi * freq
    t_width = 5.0 / freq
    R_major = 0.4 * N

    # Time series
    probe_series = [[] for _ in probes]
    center_series = []

    sample_every = max(1, steps // 500)
    dt_sample = sim.dt * sample_every

    t_start = time_mod.monotonic()

    for step in range(steps):
        t = step * sim.dt
        envelope = np.exp(-0.5 * ((t - 3 * t_width) / t_width) ** 2)
        source = envelope * np.sin(omega * t)

        # 3 sources at 120 deg ON the torus ring
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = max(1, min(N - 2, int(center + R_major * math.cos(angle))))
            sy = max(1, min(N - 2, int(center + R_major * math.sin(angle))))
            sim.Ez[sx, sy, center] += source

        sim.step()

        if step % sample_every == 0:
            for i, (px, py, pz) in enumerate(probes):
                probe_series[i].append(sim.field_at(px, py, pz))
            center_series.append(sim.field_at(center, center, center))

        if step > 0 and step % (steps // 5) == 0:
            print(f"    {100 * step // steps}% E={sim.total_energy():.3e}")

    elapsed = time_mod.monotonic() - t_start

    # Analysis
    all_peaks = []
    all_q_factors = []
    spectra_for_coherence = []
    total_spectral_density = 0.0

    probe_rms_vals = []
    for i, series in enumerate(probe_series):
        if len(series) < 10:
            probe_rms_vals.append(0)
            continue
        transient_skip = len(series) // 5
        series_clean = series[transient_skip:]
        spectra_for_coherence.append(series_clean)

        arr = np.array(series_clean)
        probe_rms_vals.append(float(np.sqrt(np.mean(arr**2))))

        freqs, amps = compute_fft_spectrum(series_clean, dt_sample)
        if len(freqs) == 0:
            continue
        peaks = find_peaks(freqs, amps, threshold_frac=0.10)
        for pf, pa in peaks:
            q = compute_q_factor(freqs, amps, pf, pa)
            all_peaks.append((pf, pa))
            all_q_factors.append(q)
        total_spectral_density += float(np.sum(amps**2))

    center_arr = np.array(center_series[len(center_series) // 5:])
    center_rms = float(np.sqrt(np.mean(center_arr**2))) if len(center_arr) > 0 else 0

    mean_probe_rms = float(np.mean(probe_rms_vals)) if probe_rms_vals else 0
    max_probe_rms = max(probe_rms_vals) if probe_rms_vals else 0
    concentration = max_probe_rms / center_rms if center_rms > 0 else 0
    uniformity = (1.0 - float(np.std(probe_rms_vals)) / mean_probe_rms
                  if mean_probe_rms > 0 else 0)

    phase_coherence = compute_phase_coherence(spectra_for_coherence)

    # Deduplicate peaks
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
        pfa = np.array([p[0] for p in unique_peaks])
        spectral_width = float(pfa.max() - pfa.min())

    peak_q_factors = [round(float(q), 2) for q in all_q_factors[:10]]
    resonance_spectrum = [
        {"frequency": round(f, 4), "amplitude": round(a, 8)}
        for f, a in unique_peaks[:20]
    ]

    doublet_gap_normalized = None
    doublet_ratio = None
    if len(unique_peaks) >= 2:
        f1, a1 = unique_peaks[0]
        f2, a2 = unique_peaks[1]
        doublet_gap_normalized = round(abs(f1 - f2) / freq if freq > 0 else 0, 6)
        doublet_ratio = round(a2 / a1 if a1 > 0 else 0, 6)

    result = {
        "geometry": name,
        "group": "D_Fusion",
        "benchmark": "REF_Sphere_Control",
        "n_probes": len(probes),
        "n_interior": n_interior,
        "grid_N": N,
        "steps": steps,
        "mean_probe_rms": mean_probe_rms,
        "max_probe_rms": max_probe_rms,
        "center_rms": center_rms,
        "concentration_ratio": round(concentration, 4),
        "uniformity": round(uniformity, 4),
        "resonance_spectrum": resonance_spectrum,
        "mode_count": mode_count,
        "spectral_width": round(spectral_width, 4),
        "peak_Q_factors": peak_q_factors,
        "phase_coherence": round(phase_coherence, 6),
        "total_spectral_density": round(total_spectral_density, 6),
        "doublet_gap_normalized": doublet_gap_normalized,
        "doublet_ratio": doublet_ratio,
        "total_energy_final": sim.total_energy(),
        "elapsed_s": round(elapsed, 1),
    }

    q_max = max(peak_q_factors) if peak_q_factors else 0
    print(f"    Concentration: {concentration:.1f}x | Uniformity: {uniformity:.3f}")
    print(f"    Modes: {mode_count} | Q_max: {q_max:.1f} | Coherence: {phase_coherence:.3f}")
    print(f"    {elapsed:.1f}s")

    return result


# ==============================================================================
# COMPARISON TABLE
# ==============================================================================

def print_comparison_table(results):
    """Print comparison table: each designed geometry vs its benchmark."""
    print(f"\n{'=' * 130}")
    print("HPC-034: DESIGNED GEOMETRIES -- COMPARISON TABLE")
    print(f"{'=' * 130}")
    print(f"{'Geometry':>35} {'Group':>8} {'Verts':>6} {'Conc':>7} {'Unif':>7} "
          f"{'Modes':>6} {'Qmax':>7} {'Coher':>7} {'SpDens':>12} {'DblGap':>8} "
          f"{'Time':>6}")
    print("-" * 130)

    # Group results
    refs = [r for r in results if r["geometry"].startswith("REF_")]
    designed = [r for r in results if not r["geometry"].startswith("REF_")]

    # Print references first
    print("  --- REFERENCE GEOMETRIES ---")
    for r in refs:
        q_max = max(r.get("peak_Q_factors", [0])) if r.get("peak_Q_factors") else 0
        conc = r.get("concentration_ratio", 0)
        unif = r.get("uniformity", 0)
        modes = r.get("mode_count", 0)
        coher = r.get("phase_coherence", 0)
        spdens = r.get("total_spectral_density", 0)
        dbl = r.get("doublet_gap_normalized")
        dbl_str = f"{dbl:.4f}" if dbl is not None else "   N/A"
        elapsed = r.get("elapsed_s", 0)
        print(f"{r['geometry']:>35} {'REF':>8} "
              f"{r.get('n_vertices', r.get('n_probes', 0)):>6} "
              f"{conc:>6.1f}x {unif:>7.3f} "
              f"{modes:>6} {q_max:>7.1f} {coher:>7.3f} "
              f"{spdens:>12.4e} {dbl_str:>8} "
              f"{elapsed:>5.1f}s")

    # Print designed geometries by group
    for group_label in ["A_Superconductor", "B_Magnet", "C_Conductor", "D_Fusion"]:
        group_results = [r for r in designed if r.get("group", "") == group_label]
        if not group_results:
            continue
        print(f"\n  --- {group_label} ---")
        for r in group_results:
            q_max = max(r.get("peak_Q_factors", [0])) if r.get("peak_Q_factors") else 0
            conc = r.get("concentration_ratio", 0)
            unif = r.get("uniformity", 0)
            modes = r.get("mode_count", 0)
            coher = r.get("phase_coherence", 0)
            spdens = r.get("total_spectral_density", 0)
            dbl = r.get("doublet_gap_normalized")
            dbl_str = f"{dbl:.4f}" if dbl is not None else "   N/A"
            elapsed = r.get("elapsed_s", 0)
            print(f"{r['geometry']:>35} {group_label[:5]:>8} "
                  f"{r.get('n_vertices', r.get('n_probes', 0)):>6} "
                  f"{conc:>6.1f}x {unif:>7.3f} "
                  f"{modes:>6} {q_max:>7.1f} {coher:>7.3f} "
                  f"{spdens:>12.4e} {dbl_str:>8} "
                  f"{elapsed:>5.1f}s")

    # Delta comparisons
    print(f"\n{'=' * 130}")
    print("DESIGNED vs BENCHMARK DELTAS")
    print(f"{'=' * 130}")
    print(f"{'Geometry':>35} {'Benchmark':>35} {'dConc':>8} {'dQ':>8} "
          f"{'dModes':>8} {'dCoher':>8} {'dSpDens':>12}")
    print("-" * 130)

    ref_dict = {r["geometry"]: r for r in refs}

    for r in designed:
        bm_name = r.get("benchmark", "")
        bm = ref_dict.get(bm_name)
        if bm is None:
            continue

        d_conc = r.get("concentration_ratio", 0) - bm.get("concentration_ratio", 0)
        r_q = max(r.get("peak_Q_factors", [0])) if r.get("peak_Q_factors") else 0
        bm_q = max(bm.get("peak_Q_factors", [0])) if bm.get("peak_Q_factors") else 0
        d_q = r_q - bm_q
        d_modes = r.get("mode_count", 0) - bm.get("mode_count", 0)
        d_coher = r.get("phase_coherence", 0) - bm.get("phase_coherence", 0)
        d_spdens = r.get("total_spectral_density", 0) - bm.get("total_spectral_density", 0)

        print(f"{r['geometry']:>35} {bm_name:>35} "
              f"{d_conc:>+7.1f}x {d_q:>+7.1f} "
              f"{d_modes:>+8} {d_coher:>+7.3f} "
              f"{d_spdens:>+12.4e}")


def print_group_summaries(results):
    """Print group-specific analysis summaries."""
    refs = {r["geometry"]: r for r in results if r["geometry"].startswith("REF_")}
    designed = [r for r in results if not r["geometry"].startswith("REF_")]

    print(f"\n{'=' * 100}")
    print("GROUP ANALYSIS SUMMARIES")
    print(f"{'=' * 100}")

    # GROUP A: Superconductor -- key metrics: doublet gap, Q, mode count
    a_results = [r for r in designed if r.get("group") == "A_Superconductor"]
    bcc_ref = refs.get("REF_Truncated_Octahedron_BCC")
    if a_results and bcc_ref:
        print(f"\n  GROUP A: SUPERCONDUCTOR CANDIDATES (benchmark: BCC truncated octahedron)")
        print(f"    Nb/Fe void fingerprint: Q={max(bcc_ref.get('peak_Q_factors', [0])) if bcc_ref.get('peak_Q_factors') else 0:.1f}, "
              f"modes={bcc_ref.get('mode_count', 0)}, "
              f"doublet_gap={bcc_ref.get('doublet_gap_normalized', 'N/A')}")
        for r in a_results:
            q = max(r.get("peak_Q_factors", [0])) if r.get("peak_Q_factors") else 0
            bm_q = max(bcc_ref.get("peak_Q_factors", [0])) if bcc_ref.get("peak_Q_factors") else 0
            verdict = "BETTER" if q > bm_q * 1.1 else ("SIMILAR" if q > bm_q * 0.9 else "WORSE")
            print(f"    {r['geometry']}: Q={q:.1f} ({verdict}), "
                  f"modes={r.get('mode_count', 0)}, "
                  f"doublet_gap={r.get('doublet_gap_normalized', 'N/A')}, "
                  f"coherence={r.get('phase_coherence', 0):.3f}")

    # GROUP B: Magnet -- key: compressed doublet, concentration
    b_results = [r for r in designed if r.get("group") == "B_Magnet"]
    if b_results and bcc_ref:
        print(f"\n  GROUP B: MAGNET CANDIDATES (benchmark: BCC truncated octahedron)")
        for r in b_results:
            print(f"    {r['geometry']}: concentration={r.get('concentration_ratio', 0):.1f}x, "
                  f"doublet_gap={r.get('doublet_gap_normalized', 'N/A')}, "
                  f"modes={r.get('mode_count', 0)}")

    # GROUP C: Conductor -- key: vertex deficit difference, channels
    c_results = [r for r in designed if r.get("group") == "C_Conductor"]
    fcc_ref = refs.get("REF_Rhombic_Dodecahedron_FCC")
    if c_results and fcc_ref:
        print(f"\n  GROUP C: CONDUCTOR CANDIDATES (benchmark: FCC rhombic dodecahedron)")
        for r in c_results:
            diff = r.get("differentiation_ratio", "N/A")
            print(f"    {r['geometry']}: concentration={r.get('concentration_ratio', 0):.1f}x, "
                  f"differentiation={diff}, "
                  f"uniformity={r.get('uniformity', 0):.3f}")

    # GROUP D: Fusion -- key: concentration at center, Q
    d_results = [r for r in designed if r.get("group") == "D_Fusion"]
    sphere_ref = refs.get("REF_Sphere_Control")
    if d_results and sphere_ref:
        print(f"\n  GROUP D: FUSION CONFINEMENT (benchmark: sphere)")
        for r in d_results:
            q = max(r.get("peak_Q_factors", [0])) if r.get("peak_Q_factors") else 0
            print(f"    {r['geometry']}: concentration={r.get('concentration_ratio', 0):.1f}x, "
                  f"Q_max={q:.1f}, coherence={r.get('phase_coherence', 0):.3f}, "
                  f"modes={r.get('mode_count', 0)}")


# ==============================================================================
# MAIN
# ==============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="HPC-034: Designed Geometries -- Superconductor, Magnet, Conductor, Fusion")
    parser.add_argument("--grid", type=int, default=96,
                        help="Grid size N for NxNxN FDTD (default: 96)")
    parser.add_argument("--steps", type=int, default=5000,
                        help="FDTD time steps per geometry (default: 5000)")
    args = parser.parse_args()

    N = args.grid
    steps = args.steps

    print("=" * 80)
    print("HPC-034: DESIGNED GEOMETRIES -- PRESCRIPTIVE MATERIALS")
    print(f"  Grid: {N}^3 = {N**3:,} cells")
    print(f"  Steps: {steps} per geometry")
    print(f"  Date: {datetime.now(timezone.utc).isoformat()}")
    print(f"  Engine: EMFDTD3D (Yee algorithm, Maxwell's equations)")
    print(f"  Method: Single-cavity resonance (HPC-030 style)")
    print(f"  Geometries: 11 designed + 4 reference = 15 total")
    print("=" * 80)

    est_per_geom = 30 * (N / 64) ** 3 * (steps / 3000)
    print(f"  Estimated runtime: 15 geometries x ~{est_per_geom:.0f}s = ~{15 * est_per_geom / 60:.0f} min")
    print()

    results = []
    total_start = time_mod.monotonic()

    # ---- REFERENCE GEOMETRIES ----
    print("=" * 60)
    print("PHASE 1: REFERENCE GEOMETRIES")
    print("=" * 60)

    # REF1: Truncated octahedron (BCC)
    try:
        ref_name, ref_verts, ref_faces, ref_vtypes = get_ref_truncated_octahedron()
        r = run_single_cavity(ref_name, ref_verts, ref_faces, ref_vtypes, N, steps,
                              group="Reference", benchmark="")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # REF2: Rhombic dodecahedron (FCC)
    try:
        ref_name, ref_verts, ref_faces, ref_vtypes = get_ref_rhombic_dodecahedron()
        r = run_single_cavity(ref_name, ref_verts, ref_faces, ref_vtypes, N, steps,
                              group="Reference", benchmark="")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # REF3: Regular tetrahedron (Diamond)
    try:
        ref_name, ref_verts, ref_faces, ref_vtypes = get_ref_regular_tetrahedron()
        r = run_single_cavity(ref_name, ref_verts, ref_faces, ref_vtypes, N, steps,
                              group="Reference", benchmark="")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # REF4: Sphere (control)
    try:
        ref_name, ref_verts, ref_faces, ref_vtypes = get_ref_sphere()
        r = run_single_cavity(ref_name, ref_verts, ref_faces, ref_vtypes, N, steps,
                              is_sphere=True, group="Reference", benchmark="")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # ---- GROUP A: SUPERCONDUCTOR CANDIDATES ----
    print(f"\n{'=' * 60}")
    print("PHASE 2: GROUP A -- SUPERCONDUCTOR CANDIDATES")
    print("=" * 60)

    # A1: Truncated cube
    try:
        g_name, g_verts, g_faces, g_vtypes = get_truncated_cube()
        r = run_single_cavity(g_name, g_verts, g_faces, g_vtypes, N, steps,
                              group="A_Superconductor",
                              benchmark="REF_Truncated_Octahedron_BCC")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # A2: Cuboctahedron
    try:
        g_name, g_verts, g_faces, g_vtypes = get_cuboctahedron()
        r = run_single_cavity(g_name, g_verts, g_faces, g_vtypes, N, steps,
                              group="A_Superconductor",
                              benchmark="REF_Truncated_Octahedron_BCC")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # A3: Truncated tetrahedron
    try:
        g_name, g_verts, g_faces, g_vtypes = get_truncated_tetrahedron()
        r = run_single_cavity(g_name, g_verts, g_faces, g_vtypes, N, steps,
                              group="A_Superconductor",
                              benchmark="REF_Truncated_Octahedron_BCC")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # ---- GROUP B: MAGNET CANDIDATES ----
    print(f"\n{'=' * 60}")
    print("PHASE 3: GROUP B -- MAGNET CANDIDATES")
    print("=" * 60)

    # B1: Distorted truncated octahedron
    try:
        g_name, g_verts, g_faces, g_vtypes = get_distorted_truncated_octahedron()
        r = run_single_cavity(g_name, g_verts, g_faces, g_vtypes, N, steps,
                              group="B_Magnet",
                              benchmark="REF_Truncated_Octahedron_BCC")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # B2: Mixed-void BCC (lattice geometry)
    try:
        r = run_lattice_geometry(
            "B2_Mixed_Void_BCC",
            lambda n: get_mixed_void_bcc(n),
            N, steps,
            group="B_Magnet",
            benchmark="REF_Truncated_Octahedron_BCC")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # ---- GROUP C: CONDUCTOR CANDIDATES ----
    print(f"\n{'=' * 60}")
    print("PHASE 4: GROUP C -- CONDUCTOR CANDIDATES")
    print("=" * 60)

    # C1: 2D hexagonal sheet (lattice geometry)
    try:
        r = run_lattice_geometry(
            "C1_2D_Hexagonal_Sheet",
            lambda n: get_2d_hexagonal_sheet(n),
            N, steps,
            group="C_Conductor",
            benchmark="REF_Rhombic_Dodecahedron_FCC")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # C2: Sharpened rhombic dodecahedron (convex hull)
    try:
        g_name, g_verts, g_faces, g_vtypes = get_sharpened_rhombic_dodecahedron()
        r = run_single_cavity(g_name, g_verts, g_faces, g_vtypes, N, steps,
                              group="C_Conductor",
                              benchmark="REF_Rhombic_Dodecahedron_FCC")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # ---- GROUP D: FUSION CONFINEMENT ----
    print(f"\n{'=' * 60}")
    print("PHASE 5: GROUP D -- FUSION CONFINEMENT")
    print("=" * 60)

    # D1: 24-cell projection (convex hull)
    try:
        g_name, g_verts, g_faces, g_vtypes = get_24cell_projection()
        r = run_single_cavity(g_name, g_verts, g_faces, g_vtypes, N, steps,
                              group="D_Fusion",
                              benchmark="REF_Sphere_Control")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # D2: Torus (special mask builder)
    try:
        r = run_torus_geometry(N, steps)
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # D3: 70.53 deg rhombohedron (convex hull)
    try:
        g_name, g_verts, g_faces, g_vtypes = get_70_53_rhombohedron()
        r = run_single_cavity(g_name, g_verts, g_faces, g_vtypes, N, steps,
                              group="D_Fusion",
                              benchmark="REF_Sphere_Control")
        if r:
            results.append(r)
    except Exception as e:
        print(f"    ERROR: {e}")
        traceback.print_exc()

    # ---- RESULTS ----
    total_elapsed = time_mod.monotonic() - total_start

    print(f"\n{'=' * 80}")
    print(f"COMPLETED: {len(results)}/15 geometries in "
          f"{total_elapsed / 60:.1f} min ({total_elapsed:.0f}s)")
    print(f"{'=' * 80}")

    if results:
        print_comparison_table(results)
        print_group_summaries(results)

    # Save results
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out_path = RESULTS_DIR / f"hpc034_designed_geometries_{timestamp}.json"
    output = {
        "test": "HPC-034",
        "description": "Designed Geometries -- Superconductor, Magnet, Conductor, Fusion",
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
