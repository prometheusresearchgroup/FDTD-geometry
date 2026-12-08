#!/usr/bin/env python3
"""
HPC-026: EM Angular Deficit Concentration Sweep
=================================================
Date: 2026-03-28
Depends on: HPC-024 (acoustic concentration), HPC-025 (EM engine)

Same 7 geometries as HPC-024, but using EM FDTD (Maxwell's equations)
instead of acoustic FDTD. Confirms whether geometric concentration
ratios hold in the electromagnetic domain.

Critical for: resonant geometric generator energy budget validation.

Usage:
    python3 HPC-026_em_concentration_sweep.py
    python3 HPC-026_em_concentration_sweep.py --grid 96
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

RESULTS_DIR = Path(__file__).parent / "results_hpc026"
RESULTS_DIR.mkdir(exist_ok=True)


# ==============================================================================
# EM FDTD ENGINE (from HPC-025)
# ==============================================================================

class EMFDTD3D:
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
# GEOMETRY DEFINITIONS (same as HPC-024)
# ==============================================================================

def get_sphere_points(n=42):
    pts = []
    for i in range(n):
        theta = math.acos(1 - 2 * (i + 0.5) / n)
        phi_a = math.pi * (1 + math.sqrt(5)) * i
        pts.append([math.sin(theta) * math.cos(phi_a),
                     math.sin(theta) * math.sin(phi_a), math.cos(theta)])
    return np.array(pts)

def get_tetrahedron():
    v = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]], dtype=float)
    v /= np.linalg.norm(v[0])
    f = [(0,1,2),(0,2,3),(0,3,1),(1,3,2)]
    return v, f

def get_cube():
    v = np.array([[-1,-1,-1],[-1,-1,1],[-1,1,-1],[-1,1,1],
                   [1,-1,-1],[1,-1,1],[1,1,-1],[1,1,1]], dtype=float)
    v /= np.linalg.norm(v[0])
    f = [(0,1,3),(0,3,2),(4,6,7),(4,7,5),(0,4,5),(0,5,1),
         (2,3,7),(2,7,6),(0,2,6),(0,6,4),(1,5,7),(1,7,3)]
    return v, f

def get_octahedron():
    v = np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]], dtype=float)
    f = [(4,0,2),(4,2,1),(4,1,3),(4,3,0),(5,2,0),(5,1,2),(5,3,1),(5,0,3)]
    return v, f

def get_icosahedron():
    v = []
    v.append([0, 0, 1]); v.append([0, 0, -1])
    theta = math.atan(0.5); z_u = math.sin(theta); r_u = math.cos(theta)
    for k in range(5):
        a = 2 * math.pi * k / 5
        v.append([r_u * math.cos(a), r_u * math.sin(a), z_u])
    for k in range(5):
        a = 2 * math.pi * k / 5 + math.pi / 5
        v.append([r_u * math.cos(a), r_u * math.sin(a), -z_u])
    v = np.array(v)
    f = [(0,2,3),(0,3,4),(0,4,5),(0,5,6),(0,6,2),
         (1,8,7),(1,9,8),(1,10,9),(1,11,10),(1,7,11),
         (2,7,3),(3,7,8),(3,8,4),(4,8,9),(4,9,5),(5,9,10),(5,10,6),(6,10,11),(6,11,2),(2,11,7)]
    return v, f

def get_dodecahedron():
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
    v = np.array(v, dtype=float)
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    # Triangulate using convex hull
    from scipy.spatial import ConvexHull
    hull = ConvexHull(v)
    f = hull.simplices.tolist()
    return v, f

def get_bicone(half_angle=30, n_eq=12):
    ha = math.radians(half_angle)
    v = [[0, 0, 1.0 / math.cos(ha)], [0, 0, -1.0 / math.cos(ha)]]
    r_eq = math.tan(ha)
    for k in range(n_eq):
        a = 2 * math.pi * k / n_eq
        v.append([r_eq * math.cos(a), r_eq * math.sin(a), 0])
    v = np.array(v, dtype=float)
    v /= np.max(np.linalg.norm(v, axis=1))
    from scipy.spatial import ConvexHull
    hull = ConvexHull(v)
    f = hull.simplices.tolist()
    return v, f

GEOMETRIES = [
    ("Sphere",       0,   True,  get_sphere_points, None),
    ("Dodecahedron", 36,  False, *get_dodecahedron()),
    ("Icosahedron",  60,  False, *get_icosahedron()),
    ("Cube",         90,  False, *get_cube()),
    ("Octahedron",   120, False, *get_octahedron()),
    ("Tetrahedron",  180, False, *get_tetrahedron()),
    ("Bicone",       330, False, *get_bicone()),
]

# Fix: unpack properly
def get_geometries():
    geos = []
    geos.append(("Sphere", 0, True, get_sphere_points(42), None))
    for name, deficit, fn in [
        ("Dodecahedron", 36, get_dodecahedron),
        ("Icosahedron", 60, get_icosahedron),
        ("Cube", 90, get_cube),
        ("Octahedron", 120, get_octahedron),
        ("Tetrahedron", 180, get_tetrahedron),
        ("Bicone", 330, get_bicone),
    ]:
        v, f = fn()
        geos.append((name, deficit, False, v, f))
    return geos


# ==============================================================================
# BUILD EM CAVITY
# ==============================================================================

def build_em_cavity(sim, verts, faces, R_cells, wall_cells=2, is_sphere=False):
    """Build metallic polyhedral cavity for EM simulation."""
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

    # Polyhedral cavity via half-space intersection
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

def run_geometry(name, deficit, is_sphere, verts, faces, N=64, steps=1500):
    """Run EM cavity concentration test for one geometry."""
    print(f"\n  {name} (deficit={deficit}°)")

    cavity_radius_m = 0.05
    dx = 2.2 * cavity_radius_m / N * 2
    R_cells = int(cavity_radius_m / dx)
    freq = C_LIGHT / (4 * cavity_radius_m)  # fundamental

    sim = EMFDTD3D(N, dx)
    n_interior = build_em_cavity(sim, verts, faces, R_cells, is_sphere=is_sphere)
    print(f"    Interior: {n_interior} cells")

    center = N // 2
    omega = 2 * np.pi * freq
    t_width = 5.0 / freq

    # Vertex positions (at 85% of radius, inside walls)
    vtx_pos = {}
    max_r = np.max(np.linalg.norm(verts, axis=1)) if not is_sphere else 1.0
    for i, v in enumerate(verts):
        vn = v / max_r * R_cells * 0.85
        ix = max(1, min(N-2, int(center + vn[0])))
        iy = max(1, min(N-2, int(center + vn[1])))
        iz = max(1, min(N-2, int(center + vn[2])))
        vtx_pos[f"v{i:02d}"] = (ix, iy, iz)

    # Equatorial midpoints (for baseline)
    eq_pos = {}
    for k in range(3):
        angle = 2 * math.pi * k / 3 + math.pi / 6
        r = R_cells * 0.5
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

        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = max(1, min(N-2, int(center + R_cells * 0.5 * math.cos(angle))))
            sy = max(1, min(N-2, int(center + R_cells * 0.5 * math.sin(angle))))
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

    # Analyze
    vtx_rms = {}
    for vname, series in vtx_series.items():
        arr = np.array(series[len(series)//5:])
        vtx_rms[vname] = float(np.sqrt(np.mean(arr**2))) if len(arr) > 0 else 0

    eq_rms_vals = []
    for ename, series in eq_series.items():
        arr = np.array(series[len(series)//5:])
        eq_rms_vals.append(float(np.sqrt(np.mean(arr**2))) if len(arr) > 0 else 0)

    max_vtx_rms = max(vtx_rms.values()) if vtx_rms else 0
    mean_eq_rms = np.mean(eq_rms_vals) if eq_rms_vals else 0
    concentration = max_vtx_rms / mean_eq_rms if mean_eq_rms > 0 else 0

    # Volume-normalized
    pi_per_cell = max_vtx_rms**2 / max(n_interior, 1)

    result = {
        "geometry": name,
        "deficit": deficit,
        "n_vertices": len(verts),
        "n_interior": n_interior,
        "max_vertex_rms": max_vtx_rms,
        "mean_equatorial_rms": mean_eq_rms,
        "concentration_ratio": concentration,
        "pi_per_cell": pi_per_cell,
        "elapsed_s": round(elapsed, 1),
    }

    print(f"    Concentration: {concentration:.1f}x, "
          f"PI/cell: {pi_per_cell:.3e}, {elapsed:.1f}s")

    return result


# ==============================================================================
# MAIN
# ==============================================================================

def main():
    parser = argparse.ArgumentParser(description="HPC-026: EM Concentration Sweep")
    parser.add_argument("--grid", type=int, default=64)
    parser.add_argument("--steps", type=int, default=1500)
    args = parser.parse_args()

    print("=" * 60)
    print("HPC-026: EM ANGULAR DEFICIT CONCENTRATION SWEEP")
    print(f"  Grid: {args.grid}³, Steps: {args.steps}")
    print(f"  Date: {datetime.now(timezone.utc).isoformat()}")
    print("  Validates: geometric concentration in EM domain")
    print("  For: resonant geometric generator energy budget")
    print("=" * 60)

    geos = get_geometries()
    results = []

    for name, deficit, is_sphere, verts, faces in geos:
        result = run_geometry(name, deficit, is_sphere, verts, faces,
                            N=args.grid, steps=args.steps)
        results.append(result)

    # Summary
    print(f"\n{'='*60}")
    print("EM CONCENTRATION SWEEP RESULTS")
    print(f"{'='*60}")
    print(f"{'Geometry':>14} {'Deficit':>8} {'Conc.':>8} {'PI/cell':>12} {'Verts':>6}")
    print("-" * 52)
    for r in results:
        print(f"{r['geometry']:>14} {r['deficit']:>7}° "
              f"{r['concentration_ratio']:>7.1f}x "
              f"{r['pi_per_cell']:>12.3e} {r['n_vertices']:>6}")

    # Compare to HPC-024 acoustic
    print(f"\n{'='*60}")
    print("COMPARISON: EM vs ACOUSTIC CONCENTRATION")
    print(f"{'='*60}")

    acoustic_pi = {
        "Sphere": 8.343e-16, "Dodecahedron": 2.267e-15,
        "Icosahedron": 4.688e-15, "Cube": 3.273e-15,
        "Octahedron": 3.314e-14, "Tetrahedron": 3.179e-14,
        "Bicone": 4.292e-13,
    }

    sphere_em = next((r["pi_per_cell"] for r in results
                      if r["geometry"] == "Sphere"), 1)

    print(f"{'Geometry':>14} {'EM PI/cell':>12} {'EM/Sphere':>10} {'Acoustic/Sphere':>16}")
    print("-" * 55)
    for r in results:
        em_ratio = r["pi_per_cell"] / sphere_em if sphere_em > 0 else 0
        ac_ratio = acoustic_pi.get(r["geometry"], 0) / acoustic_pi["Sphere"]
        print(f"{r['geometry']:>14} {r['pi_per_cell']:>12.3e} {em_ratio:>9.1f}x {ac_ratio:>15.1f}x")

    # Save
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out_path = RESULTS_DIR / f"hpc026_em_concentration_{timestamp}.json"
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nResults: {out_path}")


if __name__ == "__main__":
    main()
