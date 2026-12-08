#!/usr/bin/env python3
"""
HPC-032: Sphere Family Resonance Sweep — EM FDTD
==================================================
Date: 2026-04-03
Depends on: HPC-030 (engine validated), HPC-024/026 (geometry functions)

Tests the Archimedean solids (sphere-family polyhedra) as EM cavities.
These are the geometries that tile the sphere with mixed polygon types —
the intermediate forms between Platonic solids and the sphere itself.

Key question: How does mixing polygon types ({3},{4},{5},{6}) at vertices
affect resonance concentration, uniformity, and differentiation?

Geometries tested:
  - Sphere control (42 Fibonacci-spaced points)
  - Icosahedron (12 verts, {5}-symmetric, Platonic)
  - Dodecahedron (20 verts, {5}-symmetric, Platonic)
  - Truncated octahedron (24 verts, BCC Wigner-Seitz)
  - Cuboctahedron (12 verts, triangles + squares)
  - Rhombicuboctahedron (24 verts, squares + triangles)
  - Icosidodecahedron (30 verts, triangles + pentagons)
  - Truncated icosahedron (60 verts, C60, pentagons + hexagons)
  - Rhombicosidodecahedron (60 verts, squares + triangles + pentagons)

Engine: EMFDTD3D (Yee FDTD, Maxwell's curl equations)
Fields: Ex, Ey, Ez, Hx, Hy, Hz (6-component vector)

Usage:
    python3 HPC-032_sphere_family_resonance.py
    python3 HPC-032_sphere_family_resonance.py --grid 96 --steps 2000
"""

import argparse
import json
import math
import time as time_mod
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

C_LIGHT = 3.0e8
MU_0 = 4 * np.pi * 1e-7
EPS_0 = 8.854e-12
PHI = (1 + math.sqrt(5)) / 2

RESULTS_DIR = Path(__file__).parent / "results_hpc032"
RESULTS_DIR.mkdir(exist_ok=True)


# ==============================================================================
# EM FDTD ENGINE — Yee Algorithm (Maxwell's Equations)
# Same validated engine as HPC-025/026/027/028/029/030
# ==============================================================================

class EMFDTD3D:
    """3D EM FDTD — Yee algorithm solving Maxwell's curl equations."""

    def __init__(self, N, dx, dt=None):
        self.N = N
        self.dx = dx
        self.dt = dt or (0.99 * dx / (C_LIGHT * np.sqrt(3)))
        self.eps_r = np.ones((N, N, N), dtype=np.float32)
        self.sigma = np.zeros((N, N, N), dtype=np.float32)
        self.Ex = np.zeros((N, N, N), dtype=np.float32)
        self.Ey = np.zeros((N, N, N), dtype=np.float32)
        self.Ez = np.zeros((N, N, N), dtype=np.float32)
        self.Hx = np.zeros((N, N, N), dtype=np.float32)
        self.Hy = np.zeros((N, N, N), dtype=np.float32)
        self.Hz = np.zeros((N, N, N), dtype=np.float32)
        self._compute_coefficients()

    def _compute_coefficients(self):
        dt = self.dt
        eps = self.eps_r * EPS_0
        self.Ca = (1 - self.sigma * dt / (2 * eps)) / (1 + self.sigma * dt / (2 * eps))
        self.Cb = (dt / eps) / (1 + self.sigma * dt / (2 * eps)) / self.dx

    def set_conductor(self, mask):
        self.sigma[mask] = 1e7
        self._compute_coefficients()

    def step(self):
        dt, dx = self.dt, self.dx
        coeff_h = dt / (MU_0 * dx)
        self.Hx[:, :-1, :-1] -= coeff_h * (
            (self.Ez[:, 1:, :-1] - self.Ez[:, :-1, :-1]) -
            (self.Ey[:, :-1, 1:] - self.Ey[:, :-1, :-1]))
        self.Hy[:-1, :, :-1] -= coeff_h * (
            (self.Ex[:-1, :, 1:] - self.Ex[:-1, :, :-1]) -
            (self.Ez[1:, :, :-1] - self.Ez[:-1, :, :-1]))
        self.Hz[:-1, :-1, :] -= coeff_h * (
            (self.Ey[1:, :-1, :] - self.Ey[:-1, :-1, :]) -
            (self.Ex[:-1, 1:, :] - self.Ex[:-1, :-1, :]))
        Ca, Cb = self.Ca, self.Cb
        self.Ex[:, 1:, 1:] = (Ca[:, 1:, 1:] * self.Ex[:, 1:, 1:] +
            Cb[:, 1:, 1:] * ((self.Hz[:, 1:, 1:] - self.Hz[:, :-1, 1:]) -
                              (self.Hy[:, 1:, 1:] - self.Hy[:, 1:, :-1])))
        self.Ey[1:, :, 1:] = (Ca[1:, :, 1:] * self.Ey[1:, :, 1:] +
            Cb[1:, :, 1:] * ((self.Hx[1:, :, 1:] - self.Hx[1:, :, :-1]) -
                              (self.Hz[1:, :, 1:] - self.Hz[:-1, :, 1:])))
        self.Ez[1:, 1:, :] = (Ca[1:, 1:, :] * self.Ez[1:, 1:, :] +
            Cb[1:, 1:, :] * ((self.Hy[1:, 1:, :] - self.Hy[:-1, 1:, :]) -
                              (self.Hx[1:, 1:, :] - self.Hx[1:, :-1, :])))

    def field_at(self, ix, iy, iz):
        return float(np.sqrt(
            self.Ex[ix, iy, iz]**2 + self.Ey[ix, iy, iz]**2 + self.Ez[ix, iy, iz]**2))

    def total_energy(self):
        E_e = 0.5 * EPS_0 * np.sum(self.eps_r * (self.Ex**2 + self.Ey**2 + self.Ez**2))
        E_h = 0.5 * MU_0 * np.sum(self.Hx**2 + self.Hy**2 + self.Hz**2)
        return float(E_e + E_h)


# ==============================================================================
# ANGULAR DEFICIT COMPUTATION
# ==============================================================================

def compute_angular_deficit(verts, faces):
    """Compute angular deficit per vertex from the convex hull faces.

    Angular deficit = 2*pi - sum(face angles at vertex).
    Returns dict mapping vertex index to deficit in degrees.
    """
    n_verts = len(verts)
    angle_sum = np.zeros(n_verts)

    for face in faces:
        # Each face is a triangle (from ConvexHull simplices)
        i0, i1, i2 = face[0], face[1], face[2]
        v0, v1, v2 = verts[i0], verts[i1], verts[i2]

        # Angle at i0
        e1 = v1 - v0
        e2 = v2 - v0
        cos_a = np.dot(e1, e2) / (np.linalg.norm(e1) * np.linalg.norm(e2) + 1e-15)
        angle_sum[i0] += np.arccos(np.clip(cos_a, -1, 1))

        # Angle at i1
        e1 = v0 - v1
        e2 = v2 - v1
        cos_a = np.dot(e1, e2) / (np.linalg.norm(e1) * np.linalg.norm(e2) + 1e-15)
        angle_sum[i1] += np.arccos(np.clip(cos_a, -1, 1))

        # Angle at i2
        e1 = v0 - v2
        e2 = v1 - v2
        cos_a = np.dot(e1, e2) / (np.linalg.norm(e1) * np.linalg.norm(e2) + 1e-15)
        angle_sum[i2] += np.arccos(np.clip(cos_a, -1, 1))

    deficits = {}
    for i in range(n_verts):
        deficits[i] = math.degrees(2 * math.pi - angle_sum[i])
    return deficits


# ==============================================================================
# GEOMETRY DEFINITIONS — REFERENCE (from HPC-024/026/030)
# ==============================================================================

def get_sphere_points(n=42):
    """Sphere control — Fibonacci spiral sampling."""
    pts = []
    for i in range(n):
        theta = math.acos(1 - 2 * (i + 0.5) / n)
        phi_a = math.pi * (1 + math.sqrt(5)) * i
        pts.append([math.sin(theta) * math.cos(phi_a),
                     math.sin(theta) * math.sin(phi_a), math.cos(theta)])
    return np.array(pts), None, ["uniform"] * n


def get_icosahedron():
    """Regular icosahedron: 12 vertices, 20 triangular faces.
    Angular deficit: 60 deg per vertex. Pure {5}-symmetry."""
    verts = []
    verts.append([0.0, 0.0, 1.0])
    verts.append([0.0, 0.0, -1.0])
    theta_upper = math.atan(0.5)
    z_u = math.sin(theta_upper)
    r_u = math.cos(theta_upper)
    for k in range(5):
        angle = 2 * math.pi * k / 5
        verts.append([r_u * math.cos(angle), r_u * math.sin(angle), z_u])
    z_l = -z_u
    for k in range(5):
        angle = 2 * math.pi * k / 5 + math.pi / 5
        verts.append([r_u * math.cos(angle), r_u * math.sin(angle), z_l])
    verts = np.array(verts, dtype=float)
    verts /= np.max(np.linalg.norm(verts, axis=1))
    from scipy.spatial import ConvexHull
    hull = ConvexHull(verts)
    return verts, hull.simplices.tolist(), ["ico_vertex"] * 12


def get_dodecahedron():
    """Regular dodecahedron: 20 vertices, 12 pentagonal faces.
    Angular deficit: 36 deg per vertex. Pure {5}-symmetry."""
    v = []
    for sx in [-1, 1]:
        for sy in [-1, 1]:
            for sz in [-1, 1]:
                v.append([sx, sy, sz])
    for s1 in [-1, 1]:
        for s2 in [-1, 1]:
            v.append([0, s1 / PHI, s2 * PHI])
    for s1 in [-1, 1]:
        for s2 in [-1, 1]:
            v.append([s1 / PHI, s2 * PHI, 0])
    for s1 in [-1, 1]:
        for s2 in [-1, 1]:
            v.append([s1 * PHI, 0, s2 / PHI])
    verts = np.array(v, dtype=float)
    verts /= np.max(np.linalg.norm(verts, axis=1))
    from scipy.spatial import ConvexHull
    hull = ConvexHull(verts)
    return verts, hull.simplices.tolist(), ["dodec_vertex"] * 20


def get_truncated_octahedron():
    """BCC Wigner-Seitz cell: truncated octahedron.
    14 faces (8 hexagons + 6 squares), 24 vertices, 36 edges.
    Angular deficit: 30 deg per vertex (uniform).
    Vertices at permutations of (0, +/-1, +/-2) normalized to unit sphere."""
    verts = []
    for perm in [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]:
        for s1 in [1, -1]:
            for s2 in [1, -1]:
                v = [0.0, 0.0, 0.0]
                v[perm[0]] = 0.0
                v[perm[1]] = s1 * 1.0
                v[perm[2]] = s2 * 2.0
                verts.append(v)
    unique = []
    for v in verts:
        is_dup = False
        for u in unique:
            if all(abs(v[i] - u[i]) < 0.01 for i in range(3)):
                is_dup = True
                break
        if not is_dup:
            unique.append(v)
    verts = np.array(unique, dtype=float)
    verts /= np.max(np.linalg.norm(verts, axis=1))
    from scipy.spatial import ConvexHull
    hull = ConvexHull(verts)
    return verts, hull.simplices.tolist(), ["trunc_oct_vertex"] * len(verts)


# ==============================================================================
# GEOMETRY DEFINITIONS — ARCHIMEDEAN SOLIDS (new for HPC-032)
# ==============================================================================

def _unique_verts(verts_list, tol=1e-8):
    """De-duplicate vertex list, return numpy array."""
    unique = []
    for v in verts_list:
        is_dup = False
        for u in unique:
            if all(abs(v[i] - u[i]) < tol for i in range(3)):
                is_dup = True
                break
        if not is_dup:
            unique.append(list(v))
    return np.array(unique, dtype=float)


def get_cuboctahedron():
    """Cuboctahedron: 12 vertices, 14 faces (8 triangles + 6 squares).
    Angular deficit: 60 deg per vertex.
    Vertex figure: triangle-square-triangle-square.
    Vertices from all permutations of (+/-1, +/-1, 0)."""
    verts = []
    # All permutations of (±1, ±1, 0)
    base_coords = [
        (1, 1, 0), (1, -1, 0), (-1, 1, 0), (-1, -1, 0),
        (1, 0, 1), (1, 0, -1), (-1, 0, 1), (-1, 0, -1),
        (0, 1, 1), (0, 1, -1), (0, -1, 1), (0, -1, -1),
    ]
    verts = np.array(base_coords, dtype=float)
    verts /= np.max(np.linalg.norm(verts, axis=1))

    from scipy.spatial import ConvexHull
    hull = ConvexHull(verts)
    return verts, hull.simplices.tolist(), ["3.4.3.4"] * 12


def get_rhombicuboctahedron():
    """Rhombicuboctahedron: 24 vertices, 26 faces (8 triangles + 18 squares).
    Angular deficit: 30 deg per vertex.
    Vertex figure: triangle-square-square-square (3.4.4.4).
    Vertices from all permutations of (+/-1, +/-1, +/-(1+sqrt(2)))."""
    r = 1 + math.sqrt(2)
    verts_list = []
    # All even permutations of (±1, ±1, ±(1+√2))
    coords = [1.0, r]
    for perm in [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]:
        for s0 in [-1, 1]:
            for s1 in [-1, 1]:
                for s2 in [-1, 1]:
                    vals = [0.0, 0.0, 0.0]
                    raw = [1.0, 1.0, r]
                    vals[perm[0]] = s0 * raw[0]
                    vals[perm[1]] = s1 * raw[1]
                    vals[perm[2]] = s2 * raw[2]
                    verts_list.append(vals)

    verts = _unique_verts(verts_list)
    verts /= np.max(np.linalg.norm(verts, axis=1))

    from scipy.spatial import ConvexHull
    hull = ConvexHull(verts)
    return verts, hull.simplices.tolist(), ["3.4.4.4"] * len(verts)


def get_icosidodecahedron():
    """Icosidodecahedron: 30 vertices, 32 faces (20 triangles + 12 pentagons).
    Angular deficit: 24 deg per vertex.
    Vertex figure: triangle-pentagon-triangle-pentagon (3.5.3.5).
    Vertices from:
      permutations of (0, 0, +/-phi)
      permutations of (+/-1/2, +/-phi/2, +/-(1+phi)/2)
    """
    verts_list = []

    # Type 1: permutations of (0, 0, ±φ) — 6 vertices
    for perm in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
        for s in [-1, 1]:
            v = [0.0, 0.0, 0.0]
            v[perm[2]] = s * PHI
            verts_list.append(v)

    # Type 2: all sign combinations of (±1/2, ±φ/2, ±(1+φ)/2)
    # with even permutations only (3 of the 6 permutations)
    half = 0.5
    phi_half = PHI / 2.0
    phi_plus_half = (1 + PHI) / 2.0
    for perm in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
        for s0 in [-1, 1]:
            for s1 in [-1, 1]:
                for s2 in [-1, 1]:
                    v = [0.0, 0.0, 0.0]
                    v[perm[0]] = s0 * half
                    v[perm[1]] = s1 * phi_half
                    v[perm[2]] = s2 * phi_plus_half
                    verts_list.append(v)

    verts = _unique_verts(verts_list)
    verts /= np.max(np.linalg.norm(verts, axis=1))

    from scipy.spatial import ConvexHull
    hull = ConvexHull(verts)
    return verts, hull.simplices.tolist(), ["3.5.3.5"] * len(verts)


def get_truncated_icosahedron():
    """Truncated icosahedron (C60 / soccer ball):
    60 vertices, 32 faces (12 pentagons + 20 hexagons).
    Angular deficit: 12 deg per vertex.
    Vertex figure: pentagon-hexagon-hexagon (5.6.6).

    Vertices from even permutations of:
      (0, ±1, ±3φ)
      (±2, ±(1+2φ), ±φ)
      (±1, ±(2+φ), ±2φ)
    where φ = (1+√5)/2.
    """
    verts_list = []
    phi = PHI

    # Coordinate sets: (a, b, c) with even permutations and sign changes
    coord_sets = [
        (0.0, 1.0, 3 * phi),
        (2.0, 1 + 2 * phi, phi),
        (1.0, 2 + phi, 2 * phi),
    ]

    for (a, b, c) in coord_sets:
        # Even permutations of (x, y, z): (0,1,2), (1,2,0), (2,0,1)
        for perm in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
            # All sign combinations
            signs_a = [1] if a == 0 else [-1, 1]
            signs_b = [1] if b == 0 else [-1, 1]
            signs_c = [1] if c == 0 else [-1, 1]
            for sa in signs_a:
                for sb in signs_b:
                    for sc in signs_c:
                        v = [0.0, 0.0, 0.0]
                        v[perm[0]] = sa * a
                        v[perm[1]] = sb * b
                        v[perm[2]] = sc * c
                        verts_list.append(v)

    verts = _unique_verts(verts_list)
    verts /= np.max(np.linalg.norm(verts, axis=1))

    from scipy.spatial import ConvexHull
    hull = ConvexHull(verts)
    return verts, hull.simplices.tolist(), ["5.6.6"] * len(verts)


def get_rhombicosidodecahedron():
    """Rhombicosidodecahedron:
    60 vertices, 62 faces (20 triangles + 30 squares + 12 pentagons).
    Angular deficit: 12 deg per vertex.
    Vertex figure: triangle-square-pentagon-square (3.4.5.4).

    Vertices from even permutations of:
      (±1, ±1, ±φ³)
      (±φ², ±φ, ±2φ)
      (±(2+φ), 0, ±φ²)
    where φ = (1+√5)/2, φ² = φ+1, φ³ = 2φ+1.
    """
    verts_list = []
    phi = PHI
    phi2 = phi * phi      # φ² = φ + 1
    phi3 = phi2 * phi      # φ³ = 2φ + 1

    coord_sets = [
        (1.0, 1.0, phi3),
        (phi2, phi, 2 * phi),
        (2 + phi, 0.0, phi2),
    ]

    for (a, b, c) in coord_sets:
        # Even permutations: (0,1,2), (1,2,0), (2,0,1)
        for perm in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
            signs_a = [1] if a == 0 else [-1, 1]
            signs_b = [1] if b == 0 else [-1, 1]
            signs_c = [1] if c == 0 else [-1, 1]
            for sa in signs_a:
                for sb in signs_b:
                    for sc in signs_c:
                        v = [0.0, 0.0, 0.0]
                        v[perm[0]] = sa * a
                        v[perm[1]] = sb * b
                        v[perm[2]] = sc * c
                        verts_list.append(v)

    verts = _unique_verts(verts_list)
    verts /= np.max(np.linalg.norm(verts, axis=1))

    from scipy.spatial import ConvexHull
    hull = ConvexHull(verts)
    return verts, hull.simplices.tolist(), ["3.4.5.4"] * len(verts)


# ==============================================================================
# BUILD CAVITY FROM CONVEX HULL
# ==============================================================================

def build_cavity(sim, verts, faces, R_cells, wall_cells=2, is_sphere=False):
    """Build PEC cavity from vertex/face geometry."""
    N = sim.N
    center = N // 2
    R_inner = R_cells
    R_outer = R_cells + wall_cells

    if is_sphere:
        coords = np.mgrid[0:N, 0:N, 0:N].astype(np.float32)
        coords[0] -= center; coords[1] -= center; coords[2] -= center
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
        norm = np.linalg.norm(normal)
        if norm < 1e-10:
            continue
        normal /= norm
        d = np.dot(v0, normal)
        if d < 0:
            normal = -normal
            d = -d
        face_normals.append(normal)
        face_dist_inner.append(d * R_inner)
        face_dist_outer.append(d * R_outer)

    face_normals = np.array(face_normals)
    coords = np.mgrid[0:N, 0:N, 0:N].astype(np.float32)
    coords[0] -= center; coords[1] -= center; coords[2] -= center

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
# RUN ONE GEOMETRY
# ==============================================================================

def run_geometry(name, verts, faces, vertex_types, N=96, steps=2000,
                 is_sphere=False):
    """Run EM cavity resonance test for one geometry."""
    print(f"\n  {name} ({len(verts)} vertices)")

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
        ix = max(1, min(N-2, int(center + vn[0])))
        iy = max(1, min(N-2, int(center + vn[1])))
        iz = max(1, min(N-2, int(center + vn[2])))
        vtx_pos[f"v{i:02d}"] = (ix, iy, iz)

    # Equatorial midpoints for baseline
    eq_pos = {}
    for k in range(6):
        angle = 2 * math.pi * k / 6
        r = R_cells * 0.4
        ix = max(1, min(N-2, int(center + r * math.cos(angle))))
        iy = max(1, min(N-2, int(center + r * math.sin(angle))))
        eq_pos[f"eq{k}"] = (ix, iy, center)

    vtx_series = {name: [] for name in vtx_pos}
    eq_series = {name: [] for name in eq_pos}

    t_start = time_mod.monotonic()

    for step in range(steps):
        t = step * sim.dt
        envelope = np.exp(-0.5 * ((t - 3 * t_width) / t_width) ** 2)
        source = envelope * np.sin(omega * t)

        # 3 sources at 120 deg in equatorial plane
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = max(1, min(N-2, int(center + R_cells * 0.3 * math.cos(angle))))
            sy = max(1, min(N-2, int(center + R_cells * 0.3 * math.sin(angle))))
            sim.Ez[sx, sy, center] += source

        sim.step()

        if step % 10 == 0:
            for vname, (vx, vy, vz) in vtx_pos.items():
                vtx_series[vname].append(sim.field_at(vx, vy, vz))
            for ename, (ex, ey, ez) in eq_pos.items():
                eq_series[ename].append(sim.field_at(ex, ey, ez))

        if step > 0 and step % (steps // 5) == 0:
            print(f"    {100*step//steps}% E={sim.total_energy():.3e}")

    elapsed = time_mod.monotonic() - t_start

    # Analyze vertex RMS (skip first 20% for transient)
    vtx_rms = {}
    for vname, series in vtx_series.items():
        arr = np.array(series[len(series)//5:])
        vtx_rms[vname] = float(np.sqrt(np.mean(arr**2))) if len(arr) > 0 else 0

    eq_rms_vals = []
    for ename, series in eq_series.items():
        arr = np.array(series[len(series)//5:])
        eq_rms_vals.append(float(np.sqrt(np.mean(arr**2))) if len(arr) > 0 else 0)

    max_vtx_rms = max(vtx_rms.values()) if vtx_rms else 0
    min_vtx_rms = min(vtx_rms.values()) if vtx_rms else 0
    mean_vtx_rms = np.mean(list(vtx_rms.values())) if vtx_rms else 0
    std_vtx_rms = np.std(list(vtx_rms.values())) if vtx_rms else 0
    mean_eq_rms = np.mean(eq_rms_vals) if eq_rms_vals else 0

    concentration = max_vtx_rms / mean_eq_rms if mean_eq_rms > 0 else 0
    uniformity = 1.0 - (std_vtx_rms / mean_vtx_rms) if mean_vtx_rms > 0 else 0
    differentiation = max_vtx_rms / min_vtx_rms if min_vtx_rms > 0 else float('inf')

    # Angular deficit computation
    ang_deficit_per_vertex = {}
    mean_angular_deficit = None
    if faces is not None:
        deficits = compute_angular_deficit(verts, faces)
        ang_deficit_per_vertex = {f"v{k:02d}": round(v, 2) for k, v in deficits.items()}
        mean_angular_deficit = float(np.mean(list(deficits.values())))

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

    result = {
        "geometry": name,
        "n_vertices": len(verts),
        "n_interior": n_interior,
        "max_vertex_rms": max_vtx_rms,
        "min_vertex_rms": min_vtx_rms,
        "mean_vertex_rms": float(mean_vtx_rms),
        "std_vertex_rms": float(std_vtx_rms),
        "mean_equatorial_rms": float(mean_eq_rms),
        "concentration_ratio": concentration,
        "uniformity": uniformity,
        "differentiation_ratio": differentiation,
        "mean_angular_deficit_deg": mean_angular_deficit,
        "angular_deficit_per_vertex": ang_deficit_per_vertex,
        "vertex_type_summary": type_summary,
        "total_energy_final": sim.total_energy(),
        "elapsed_s": round(elapsed, 1),
        "per_vertex_rms": {k: round(v, 8) for k, v in vtx_rms.items()},
    }

    print(f"    Concentration: {concentration:.1f}x")
    print(f"    Uniformity: {uniformity:.3f} (1.0=perfectly uniform)")
    print(f"    Differentiation: {differentiation:.1f}x (max/min vertex)")
    if mean_angular_deficit is not None:
        print(f"    Mean angular deficit: {mean_angular_deficit:.1f} deg/vertex")
    for vtype, summary in type_summary.items():
        print(f"    {vtype}: mean={summary['mean_rms']:.3e} "
              f"+/-{summary['std_rms']:.3e} (n={summary['count']})")
    print(f"    {elapsed:.1f}s")

    return result


# ==============================================================================
# MAIN
# ==============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="HPC-032: Sphere Family Resonance Sweep (EM)")
    parser.add_argument("--grid", type=int, default=96)
    parser.add_argument("--steps", type=int, default=2000)
    args = parser.parse_args()

    print("=" * 78)
    print("HPC-032: SPHERE FAMILY RESONANCE SWEEP — EM FDTD")
    print(f"  Grid: {args.grid}^3, Steps: {args.steps}")
    print(f"  Date: {datetime.now(timezone.utc).isoformat()}")
    print(f"  Engine: EMFDTD3D (Yee algorithm, Maxwell's equations)")
    print(f"  Purpose: Compare Archimedean solids as EM cavities")
    print(f"  Question: How does mixed polygon tiling ({'{3},{4},{5},{6}'})")
    print(f"            affect resonance concentration and uniformity?")
    print("=" * 78)

    # Build all geometries
    # Format: (name, verts, faces, vertex_types, is_sphere)
    GEOMETRIES = [
        ("Sphere_control", *get_sphere_points(42), True),
        ("Icosahedron_12v", *get_icosahedron(), False),
        ("Dodecahedron_20v", *get_dodecahedron(), False),
        ("Truncated_octahedron_24v", *get_truncated_octahedron(), False),
        ("Cuboctahedron_12v", *get_cuboctahedron(), False),
        ("Rhombicuboctahedron_24v", *get_rhombicuboctahedron(), False),
        ("Icosidodecahedron_30v", *get_icosidodecahedron(), False),
        ("Truncated_icosahedron_60v", *get_truncated_icosahedron(), False),
        ("Rhombicosidodecahedron_60v", *get_rhombicosidodecahedron(), False),
    ]

    # Validate vertex counts before running
    print("\nGeometry validation:")
    for name, verts, faces, vtx_types, is_sphere in GEOMETRIES:
        n_v = len(verts)
        n_f = len(faces) if faces is not None else 0
        print(f"  {name}: {n_v} vertices, {n_f} faces")

    results = []
    for name, verts, faces, vtx_types, is_sphere in GEOMETRIES:
        result = run_geometry(name, verts, faces, vtx_types,
                             N=args.grid, steps=args.steps,
                             is_sphere=is_sphere)
        if result:
            results.append(result)

    # ==================================================================
    # SUMMARY TABLE
    # ==================================================================
    print(f"\n{'='*78}")
    print("SPHERE FAMILY RESONANCE COMPARISON")
    print(f"{'='*78}")
    print(f"{'Geometry':>35} {'Verts':>6} {'Deficit':>8} {'Uniform':>8} "
          f"{'Diff.':>7} {'Conc.':>7}")
    print(f"{'':>35} {'':>6} {'deg/v':>8} {'':>8} "
          f"{'ratio':>7} {'ratio':>7}")
    print("-" * 78)
    for r in results:
        deficit_str = (f"{r['mean_angular_deficit_deg']:.1f}"
                       if r['mean_angular_deficit_deg'] is not None else "N/A")
        print(f"{r['geometry']:>35} {r['n_vertices']:>6} "
              f"{deficit_str:>8} {r['uniformity']:>7.3f} "
              f"{r['differentiation_ratio']:>6.1f}x "
              f"{r['concentration_ratio']:>6.1f}x")

    # ==================================================================
    # ANALYSIS: Trends across the sphere family
    # ==================================================================
    print(f"\n{'='*78}")
    print("ANALYSIS: SPHERE FAMILY TRENDS")
    print(f"{'='*78}")

    # Sort by vertex count for trend analysis
    polyhedral = [r for r in results if r['mean_angular_deficit_deg'] is not None]
    polyhedral.sort(key=lambda r: r['n_vertices'])

    if len(polyhedral) >= 3:
        deficits = [r['mean_angular_deficit_deg'] for r in polyhedral]
        uniforms = [r['uniformity'] for r in polyhedral]
        concentrations = [r['concentration_ratio'] for r in polyhedral]
        verts_counts = [r['n_vertices'] for r in polyhedral]

        # Correlation: deficit vs concentration
        if len(set(deficits)) > 1:
            corr_def_conc = np.corrcoef(deficits, concentrations)[0, 1]
            print(f"\n  Deficit vs Concentration correlation: {corr_def_conc:+.3f}")
        # Correlation: vertex count vs uniformity
        if len(set(verts_counts)) > 1:
            corr_v_uni = np.corrcoef(verts_counts, uniforms)[0, 1]
            print(f"  Vertex count vs Uniformity correlation: {corr_v_uni:+.3f}")

        print(f"\n  Deficit ordering (high to low concentration expected):")
        by_conc = sorted(polyhedral, key=lambda r: r['concentration_ratio'], reverse=True)
        for i, r in enumerate(by_conc):
            print(f"    {i+1}. {r['geometry']:>35}: "
                  f"deficit={r['mean_angular_deficit_deg']:.1f} deg, "
                  f"conc={r['concentration_ratio']:.1f}x")

    # ==================================================================
    # COMPARE: {5}-symmetric vs {4}-symmetric families
    # ==================================================================
    fivefold = [r for r in results if any(s in r['geometry'] for s in
                ['Icosa', 'Dodec', 'icosa', 'dodec', 'Truncated_icosahedron',
                 'Rhombicosidodecahedron'])]
    fourfold = [r for r in results if any(s in r['geometry'] for s in
                ['octahedron', 'Cuboctahedron', 'Rhombicuboctahedron'])]

    if fivefold and fourfold:
        mean_conc_5 = np.mean([r['concentration_ratio'] for r in fivefold])
        mean_conc_4 = np.mean([r['concentration_ratio'] for r in fourfold])
        mean_uni_5 = np.mean([r['uniformity'] for r in fivefold])
        mean_uni_4 = np.mean([r['uniformity'] for r in fourfold])

        print(f"\n  {5}-FOLD vs {4}-FOLD SYMMETRY:")
        print(f"    {5}-fold ({len(fivefold)} geometries): "
              f"avg concentration = {mean_conc_5:.1f}x, "
              f"avg uniformity = {mean_uni_5:.3f}")
        print(f"    {4}-fold ({len(fourfold)} geometries): "
              f"avg concentration = {mean_conc_4:.1f}x, "
              f"avg uniformity = {mean_uni_4:.3f}")

    # ==================================================================
    # C60 SPECIFIC CHECK
    # ==================================================================
    c60 = next((r for r in results if "Truncated_icosahedron" in r["geometry"]), None)
    if c60:
        print(f"\n  C60 (TRUNCATED ICOSAHEDRON) SPECIFIC:")
        print(f"    Vertices: {c60['n_vertices']}")
        print(f"    Mean angular deficit: {c60['mean_angular_deficit_deg']:.1f} deg/vertex")
        print(f"    Concentration: {c60['concentration_ratio']:.1f}x")
        print(f"    Uniformity: {c60['uniformity']:.3f}")
        print(f"    Differentiation: {c60['differentiation_ratio']:.1f}x")
        print(f"    (12 pentagons + 20 hexagons = mixed {5}+{6} tiling)")

    # ==================================================================
    # SAVE RESULTS
    # ==================================================================
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out_path = RESULTS_DIR / f"hpc032_sphere_family_{timestamp}.json"
    with open(out_path, "w") as f:
        json.dump({
            "metadata": {
                "test": "HPC-032",
                "title": "Sphere Family Resonance Sweep",
                "date": datetime.now(timezone.utc).isoformat(),
                "grid": args.grid,
                "steps": args.steps,
                "engine": "EMFDTD3D (Yee algorithm)",
                "n_geometries": len(results),
            },
            "results": results,
        }, f, indent=2, default=float)
    print(f"\nResults saved: {out_path}")


if __name__ == "__main__":
    main()
