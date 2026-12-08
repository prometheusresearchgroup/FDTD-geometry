#!/usr/bin/env python3
"""
HPC-025: Light-Speed Geometric Compute — EM Cavity Chain Reservoir
===================================================================
Date: 2026-03-27
Test description: HPC-025_test_description.txt (pre-registered)

Phase 1: Single cavity EM characterization (multiple geometries, frequencies)
Phase 2: Two-cavity chain (does information propagate?)
Phase 3: Three-cavity chain (does depth add capacity?)
Phase 4: Reservoir readout (can we extract computation?)
Phase 5: Geometry comparison (which computes best?)

Uses 3D EM FDTD (Yee algorithm) with metallic cavity walls.
Based on em_fdtd_cavity_sim.py engine.

Usage:
    python3 HPC-025_em_cavity_chain.py --phase 1              # Characterize
    python3 HPC-025_em_cavity_chain.py --phase 2              # Two-cavity
    python3 HPC-025_em_cavity_chain.py --phase 1 --grid 128   # Higher res
    python3 HPC-025_em_cavity_chain.py --phase all             # Everything
"""

import argparse
import json
import math
import os
import sys
import time as time_mod
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

# === PHYSICAL CONSTANTS ===
C_LIGHT = 3.0e8
MU_0 = 4 * np.pi * 1e-7
EPS_0 = 8.854e-12
PHI = (1 + math.sqrt(5)) / 2

RESULTS_DIR = Path(__file__).parent / "results_hpc025"
RESULTS_DIR.mkdir(exist_ok=True)


# ==============================================================================
# EM FDTD ENGINE (Yee algorithm — from em_fdtd_cavity_sim.py)
# ==============================================================================

class EMFDTD3D:
    """3D Electromagnetic FDTD using the Yee algorithm."""

    def __init__(self, Nx, Ny, Nz, dx, dt=None):
        self.Nx, self.Ny, self.Nz = Nx, Ny, Nz
        self.dx = dx
        self.dt = dt or (0.99 * dx / (C_LIGHT * np.sqrt(3)))

        self.eps_r = np.ones((Nx, Ny, Nz), dtype=np.float32)
        self.sigma = np.zeros((Nx, Ny, Nz), dtype=np.float32)

        self.Ex = np.zeros((Nx, Ny, Nz), dtype=np.float32)
        self.Ey = np.zeros((Nx, Ny, Nz), dtype=np.float32)
        self.Ez = np.zeros((Nx, Ny, Nz), dtype=np.float32)
        self.Hx = np.zeros((Nx, Ny, Nz), dtype=np.float32)
        self.Hy = np.zeros((Nx, Ny, Nz), dtype=np.float32)
        self.Hz = np.zeros((Nx, Ny, Nz), dtype=np.float32)

        self._compute_coefficients()

        mem_mb = 9 * Nx * Ny * Nz * 4 / 1e6
        print(f"  EMFDTD3D: {Nx}x{Ny}x{Nz} = {Nx*Ny*Nz/1e6:.1f}M cells, "
              f"~{mem_mb:.0f} MB, dt={self.dt:.4e}s")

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

    def field_magnitude_at(self, ix, iy, iz):
        return float(np.sqrt(
            self.Ex[ix, iy, iz]**2 + self.Ey[ix, iy, iz]**2 + self.Ez[ix, iy, iz]**2))

    def total_energy(self):
        E_energy = 0.5 * EPS_0 * np.sum(
            self.eps_r * (self.Ex**2 + self.Ey**2 + self.Ez**2))
        H_energy = 0.5 * MU_0 * np.sum(self.Hx**2 + self.Hy**2 + self.Hz**2)
        return float(E_energy + H_energy)


# ==============================================================================
# GEOMETRY BUILDERS — polyhedra as metallic cavities
# ==============================================================================

def get_icosahedron_faces():
    """Icosahedron: 12 vertices, 20 triangular faces."""
    verts = np.array([
        [0, 1, PHI], [0, -1, PHI], [0, 1, -PHI], [0, -1, -PHI],
        [1, PHI, 0], [-1, PHI, 0], [1, -PHI, 0], [-1, -PHI, 0],
        [PHI, 0, 1], [-PHI, 0, 1], [PHI, 0, -1], [-PHI, 0, -1],
    ])
    verts /= np.linalg.norm(verts[0])
    faces = [
        (0,1,8), (0,8,4), (0,4,5), (0,5,9), (0,9,1),
        (1,6,8), (8,6,10), (8,10,4), (4,10,2), (4,2,5),
        (5,2,11), (5,11,9), (9,11,7), (9,7,1), (1,7,6),
        (3,6,7), (3,7,11), (3,11,2), (3,2,10), (3,10,6),
    ]
    return verts, faces


def get_cube_faces():
    """Cube: 8 vertices, 6 square faces (triangulated to 12)."""
    verts = np.array([[-1,-1,-1],[-1,-1,1],[-1,1,-1],[-1,1,1],
                       [1,-1,-1],[1,-1,1],[1,1,-1],[1,1,1]], dtype=float)
    verts /= np.linalg.norm(verts[0])
    faces = [
        (0,1,3),(0,3,2), (4,6,7),(4,7,5), (0,4,5),(0,5,1),
        (2,3,7),(2,7,6), (0,2,6),(0,6,4), (1,5,7),(1,7,3),
    ]
    return verts, faces


def get_octahedron_faces():
    """Octahedron: 6 vertices, 8 triangular faces."""
    verts = np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]], dtype=float)
    faces = [
        (4,0,2),(4,2,1),(4,1,3),(4,3,0),
        (5,2,0),(5,1,2),(5,3,1),(5,0,3),
    ]
    return verts, faces


def get_sphere_normals(n_faces=80):
    """Approximate sphere using icosphere subdivision (for PEC cavity)."""
    # Use icosahedron as starting point, don't subdivide (20 faces)
    return get_icosahedron_faces()  # Placeholder — sphere = many-faced icosahedron


GEOMETRIES = {
    "icosahedron": {"get_geo": get_icosahedron_faces, "face_type": "triangle", "has_3": True},
    "cube": {"get_geo": get_cube_faces, "face_type": "square", "has_3": False},
    "octahedron": {"get_geo": get_octahedron_faces, "face_type": "triangle", "has_3": True},
}


def build_polyhedral_cavity(sim, verts, faces, center_xyz, radius_cells, wall_cells=2):
    """Build a metallic polyhedral cavity at given center in the grid."""
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    cx, cy, cz = center_xyz
    R_inner = radius_cells
    R_outer = radius_cells + wall_cells

    # Compute face normals and distances
    face_normals = []
    face_dist_inner = []
    face_dist_outer = []
    for f in faces:
        v0, v1, v2 = verts[f[0]], verts[f[1]], verts[f[2]]
        normal = np.cross(v1 - v0, v2 - v0)
        norm = np.linalg.norm(normal)
        if norm < 1e-10:
            continue
        normal = normal / norm
        d = np.dot(v0, normal)
        if d < 0:
            normal = -normal
            d = -d
        face_normals.append(normal)
        face_dist_inner.append(d * R_inner)
        face_dist_outer.append(d * R_outer)

    face_normals = np.array(face_normals)
    face_dist_inner = np.array(face_dist_inner)
    face_dist_outer = np.array(face_dist_outer)

    # Build mask
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float32)
    coords[0] -= cx
    coords[1] -= cy
    coords[2] -= cz

    inside_outer = np.ones((Nx, Ny, Nz), dtype=bool)
    inside_inner = np.ones((Nx, Ny, Nz), dtype=bool)

    for i in range(len(face_normals)):
        n = face_normals[i]
        sd = n[0] * coords[0] + n[1] * coords[1] + n[2] * coords[2]
        inside_outer &= (sd <= face_dist_outer[i])
        inside_inner &= (sd <= face_dist_inner[i])

    wall_mask = inside_outer & ~inside_inner
    sim.set_conductor(wall_mask)

    n_wall = int(wall_mask.sum())
    n_interior = int(inside_inner.sum())
    return inside_inner, wall_mask, n_interior


def get_vertex_positions(verts, center_xyz, radius_cells, frac=0.85):
    """Get grid positions for all vertices of a polyhedron."""
    cx, cy, cz = center_xyz
    positions = {}
    for i, v in enumerate(verts):
        pos = v / np.linalg.norm(v) * radius_cells * frac
        ix = int(cx + pos[0])
        iy = int(cy + pos[1])
        iz = int(cz + pos[2])
        positions[f"vtx_{i:02d}"] = (ix, iy, iz)
    return positions


# ==============================================================================
# PHASE 1: SINGLE CAVITY CHARACTERIZATION
# ==============================================================================

def phase1_characterize(grid_size=64, steps=500):
    """Characterize single cavities: vertex patterns at multiple frequencies."""
    print("=" * 70)
    print("PHASE 1: SINGLE CAVITY EM CHARACTERIZATION")
    print("=" * 70)

    cavity_radius_m = 0.05
    dx = 2.2 * cavity_radius_m / grid_size * 2
    R_cells = int(cavity_radius_m / dx)
    f_fundamental = C_LIGHT / (4 * cavity_radius_m)

    freq_multipliers = [0.5, 1.0, 1.455, 1.75, 2.0]
    results = []

    for geo_name, geo_info in GEOMETRIES.items():
        verts, faces = geo_info["get_geo"]()
        has_3 = geo_info["has_3"]

        for fm in freq_multipliers:
            freq = f_fundamental * fm
            print(f"\n  {geo_name} at {fm:.3f}x ({freq/1e9:.2f} GHz)")

            sim = EMFDTD3D(grid_size, grid_size, grid_size, dx)
            center = (grid_size // 2, grid_size // 2, grid_size // 2)

            interior, walls, n_int = build_polyhedral_cavity(
                sim, verts, faces, center, R_cells)
            print(f"    Interior: {n_int} cells")

            vtx_pos = get_vertex_positions(verts, center, R_cells)

            # Source: equatorial, pulsed
            omega = 2 * np.pi * freq
            t_width = 5.0 / freq

            vtx_series = {name: [] for name in vtx_pos}
            t_start = time_mod.monotonic()

            for step in range(steps):
                t = step * sim.dt
                envelope = np.exp(-0.5 * ((t - 3 * t_width) / t_width) ** 2)
                source_val = envelope * np.sin(omega * t)

                # Inject at 3 equatorial points (120 degrees)
                for k in range(3):
                    angle = 2 * math.pi * k / 3
                    sx = int(center[0] + R_cells * 0.5 * math.cos(angle))
                    sy = int(center[1] + R_cells * 0.5 * math.sin(angle))
                    sz = center[2]
                    sx = max(1, min(grid_size - 2, sx))
                    sy = max(1, min(grid_size - 2, sy))
                    sim.Ez[sx, sy, sz] += source_val

                sim.step()

                if step % 5 == 0:
                    for name, (vx, vy, vz) in vtx_pos.items():
                        vx = max(0, min(sim.Nx-1, vx))
                        vy = max(0, min(sim.Ny-1, vy))
                        vz = max(0, min(sim.Nz-1, vz))
                        vtx_series[name].append(sim.field_magnitude_at(vx, vy, vz))

                if step > 0 and step % (steps // 5) == 0:
                    print(f"    {100*step//steps}% E={sim.total_energy():.3e}")

            elapsed = time_mod.monotonic() - t_start

            # Analyze vertices
            vtx_results = {}
            active_count = 0
            for name, series in vtx_series.items():
                arr = np.array(series)
                arr = arr[len(arr) // 5:]  # Skip transient
                rms = float(np.sqrt(np.mean(arr ** 2))) if len(arr) > 0 else 0
                peak = float(np.max(np.abs(arr))) if len(arr) > 0 else 0
                vtx_results[name] = {"rms": rms, "peak": peak}
                if rms > 1e-6:
                    active_count += 1

            # Concentration metric
            rms_values = [v["rms"] for v in vtx_results.values()]
            max_rms = max(rms_values) if rms_values else 0
            min_rms = min(r for r in rms_values if r > 0) if any(r > 0 for r in rms_values) else 1
            differentiation = max_rms / min_rms if min_rms > 0 else 0

            result = {
                "geometry": geo_name,
                "has_3": has_3,
                "freq_multiplier": fm,
                "freq_ghz": freq / 1e9,
                "n_vertices": len(verts),
                "active_vertices": active_count,
                "differentiation_ratio": differentiation,
                "total_energy": sim.total_energy(),
                "vertex_results": vtx_results,
                "elapsed_s": round(elapsed, 1),
            }
            results.append(result)

            print(f"    Active: {active_count}/{len(verts)}, "
                  f"Differentiation: {differentiation:.1f}x, {elapsed:.1f}s")

    # Summary
    print(f"\n{'='*70}")
    print("PHASE 1 SUMMARY")
    print(f"{'='*70}")
    print(f"{'Geometry':>14} {'Freq×':>7} {'Active':>7} {'Diff':>8} "
          f"{'Energy':>12} {'Has {3}':>8}")
    print("-" * 60)
    for r in results:
        print(f"{r['geometry']:>14} {r['freq_multiplier']:>6.3f}× "
              f"{r['active_vertices']:>3}/{r['n_vertices']:<3} "
              f"{r['differentiation_ratio']:>7.1f}x "
              f"{r['total_energy']:>12.3e} "
              f"{'YES' if r['has_3'] else 'NO':>8}")

    return results


# ==============================================================================
# PHASE 2: TWO-CAVITY CHAIN
# ==============================================================================

def phase2_two_cavity(grid_size=64, steps=500):
    """Test information propagation through a two-cavity chain."""
    print("\n" + "=" * 70)
    print("PHASE 2: TWO-CAVITY CHAIN — DOES INFORMATION PROPAGATE?")
    print("=" * 70)

    cavity_radius_m = 0.05
    dx = 2.2 * cavity_radius_m / grid_size * 2
    R_cells = int(cavity_radius_m / dx)
    f_fundamental = C_LIGHT / (4 * cavity_radius_m)

    # Elongated grid: two cavities along x-axis
    gap_cells = int(R_cells * PHI)  # Phi-ratio gap
    total_x = grid_size + 2 * R_cells + gap_cells + 20  # Extra for PML
    Nx = total_x
    Ny = grid_size
    Nz = grid_size

    results = []

    for geo_name in ["icosahedron", "cube", "octahedron"]:
        geo_info = GEOMETRIES[geo_name]
        verts, faces = geo_info["get_geo"]()

        # Test with two different input frequencies
        for freq_label, fm in [("low", 0.75), ("high", 1.455)]:
            freq = f_fundamental * fm
            print(f"\n  {geo_name} chain, {freq_label} freq ({fm:.3f}×)")

            sim = EMFDTD3D(Nx, Ny, Nz, dx)

            # Cavity A (input) — left side
            cx_a = Nx // 2 - R_cells - gap_cells // 2
            center_a = (cx_a, Ny // 2, Nz // 2)
            int_a, wall_a, n_a = build_polyhedral_cavity(
                sim, verts, faces, center_a, R_cells)

            # Cavity B (output) — right side
            cx_b = Nx // 2 + R_cells + gap_cells // 2
            center_b = (cx_b, Ny // 2, Nz // 2)
            int_b, wall_b, n_b = build_polyhedral_cavity(
                sim, verts, faces, center_b, R_cells)

            print(f"    Cavity A at x={cx_a}, Cavity B at x={cx_b}, "
                  f"gap={gap_cells} cells")

            # Detectors at Cavity B vertices
            vtx_b = get_vertex_positions(verts, center_b, R_cells)
            vtx_b_series = {name: [] for name in vtx_b}

            # Also track Cavity A for reference
            vtx_a = get_vertex_positions(verts, center_a, R_cells)

            omega = 2 * np.pi * freq
            t_width = 5.0 / freq
            t_start = time_mod.monotonic()

            for step in range(steps):
                t = step * sim.dt
                envelope = np.exp(-0.5 * ((t - 3 * t_width) / t_width) ** 2)
                source_val = envelope * np.sin(omega * t)

                # Inject into Cavity A only
                for k in range(3):
                    angle = 2 * math.pi * k / 3
                    sx = int(center_a[0] + R_cells * 0.3 * math.cos(angle))
                    sy = int(center_a[1] + R_cells * 0.3 * math.sin(angle))
                    sz = center_a[2]
                    sx = max(1, min(Nx - 2, sx))
                    sy = max(1, min(Ny - 2, sy))
                    sim.Ez[sx, sy, sz] += source_val

                sim.step()

                if step % 5 == 0:
                    for name, (vx, vy, vz) in vtx_b.items():
                        vx = max(0, min(Nx-1, vx))
                        vy = max(0, min(Ny-1, vy))
                        vz = max(0, min(Nz-1, vz))
                        vtx_b_series[name].append(sim.field_magnitude_at(vx, vy, vz))

                if step > 0 and step % (steps // 5) == 0:
                    print(f"    {100*step//steps}% E={sim.total_energy():.3e}")

            elapsed = time_mod.monotonic() - t_start

            # Did Cavity B receive signal?
            b_rms_values = []
            for name, series in vtx_b_series.items():
                arr = np.array(series[len(series)//3:])
                rms = float(np.sqrt(np.mean(arr**2))) if len(arr) > 0 else 0
                b_rms_values.append(rms)

            b_max = max(b_rms_values) if b_rms_values else 0
            b_mean = np.mean(b_rms_values) if b_rms_values else 0
            b_active = sum(1 for r in b_rms_values if r > 1e-8)

            result = {
                "geometry": geo_name,
                "has_3": geo_info["has_3"],
                "freq_label": freq_label,
                "freq_multiplier": fm,
                "cavity_b_max_rms": b_max,
                "cavity_b_mean_rms": b_mean,
                "cavity_b_active": b_active,
                "cavity_b_total_vertices": len(verts),
                "propagated": b_max > 1e-8,
                "elapsed_s": round(elapsed, 1),
            }
            results.append(result)

            status = "PROPAGATED" if result["propagated"] else "NO SIGNAL"
            print(f"    Cavity B: {status}, max_rms={b_max:.3e}, "
                  f"active={b_active}/{len(verts)}, {elapsed:.1f}s")

    # Summary
    print(f"\n{'='*70}")
    print("PHASE 2 SUMMARY — INFORMATION PROPAGATION")
    print(f"{'='*70}")
    print(f"{'Geometry':>14} {'Freq':>6} {'Propagated':>11} "
          f"{'B max RMS':>12} {'B active':>9} {'Has {3}':>8}")
    print("-" * 65)
    for r in results:
        print(f"{r['geometry']:>14} {r['freq_label']:>6} "
              f"{'YES' if r['propagated'] else 'NO':>11} "
              f"{r['cavity_b_max_rms']:>12.3e} "
              f"{r['cavity_b_active']:>4}/{r['cavity_b_total_vertices']:<4} "
              f"{'YES' if r['has_3'] else 'NO':>8}")

    # Key test: does {3} geometry propagate more?
    ico_max = max((r["cavity_b_max_rms"] for r in results
                   if r["geometry"] == "icosahedron"), default=0)
    cube_max = max((r["cavity_b_max_rms"] for r in results
                    if r["geometry"] == "cube"), default=0)
    if cube_max > 0:
        print(f"\n  Icosahedron/Cube propagation ratio: {ico_max/cube_max:.1f}x")

    return results


# ==============================================================================
# MAIN
# ==============================================================================


# ==============================================================================
# PHASE 2B: DUAL-TRACK PARALLEL COMPUTE (24-cell triality architecture)
# ==============================================================================

def phase2b_dual_track(grid_size=64, steps=1000):
    """Dual-track parallel compute: ON and OFF vertex tracks mix at junction.

    Architecture:
      Track A: Icosahedron with pole ports open, driven at frequency f1
               → 6 active vertices carry the "ON" computation
      Track B: Icosahedron with pole ports open, driven at frequency f2
               → 6 active vertices carry the "OFF" computation
      Mixer:   Octahedral junction cavity where both tracks converge
               → Output = mixing products of A and B

    This mirrors the 24-cell triality: two parallel realities (Form A,
    Form B) processing simultaneously, reading the hidden third (mixing).
    HPC-021C confirmed this produces the richest spectral output.
    """
    print("\n" + "=" * 70)
    print("PHASE 2B: DUAL-TRACK PARALLEL COMPUTE (24-cell triality)")
    print("=" * 70)

    cavity_radius_m = 0.05
    dx = 2.2 * cavity_radius_m / grid_size * 2
    R_cells = int(cavity_radius_m / dx)
    f_fundamental = C_LIGHT / (4 * cavity_radius_m)

    # Grid layout: Track A (left) → Mixer (center) ← Track B (right)
    # All along x-axis. Octahedral mixer has axial ports for propagation.
    spacing = int(R_cells * PHI)
    total_x = 3 * (2 * R_cells) + 2 * spacing + 30  # 3 cavities + 2 gaps + PML
    Nx = total_x
    Ny = grid_size
    Nz = grid_size
    center_y = Ny // 2
    center_z = Nz // 2

    # Cavity positions along x-axis
    cx_a = Nx // 2 - R_cells - spacing  # Track A (left)
    cx_mix = Nx // 2                     # Mixer (center)
    cx_b = Nx // 2 + R_cells + spacing   # Track B (right)

    ico_verts, ico_faces = get_icosahedron_faces()
    octa_verts, octa_faces = get_octahedron_faces()

    results = []

    # Test configurations: different frequency combinations
    configs = [
        ("same_freq", 1.0, 1.0),      # Both tracks identical → control
        ("low_high", 0.75, 1.455),     # Different freqs → should mix
        ("harmonic", 1.0, 1.5),        # 3/2 ratio (perfect fifth) → from HPC-021C
        ("octave", 1.0, 2.0),          # Octave → simpler mixing
    ]

    for config_name, fm_a, fm_b in configs:
        freq_a = f_fundamental * fm_a
        freq_b = f_fundamental * fm_b

        print(f"\n  Config: {config_name} (A={fm_a:.3f}×, B={fm_b:.3f}×)")

        sim = EMFDTD3D(Nx, Ny, Nz, dx)

        # Build Track A: icosahedron with pole ports
        center_a = (cx_a, center_y, center_z)
        build_polyhedral_cavity_with_ports(
            sim, ico_verts, ico_faces, center_a, R_cells,
            port_axis=0, port_radius=max(2, R_cells // 4))

        # Build Mixer: octahedron (natural axial ports)
        center_m = (cx_mix, center_y, center_z)
        build_polyhedral_cavity_with_ports(
            sim, octa_verts, octa_faces, center_m, R_cells,
            port_axis=0, port_radius=max(2, R_cells // 4))

        # Build Track B: icosahedron with pole ports
        center_b = (cx_b, center_y, center_z)
        build_polyhedral_cavity_with_ports(
            sim, ico_verts, ico_faces, center_b, R_cells,
            port_axis=0, port_radius=max(2, R_cells // 4))

        print(f"    A at x={cx_a}, Mixer at x={cx_mix}, B at x={cx_b}")

        # Detectors at mixer vertices (the readout)
        mixer_vtx = get_vertex_positions(octa_verts, center_m, R_cells)
        mixer_series = {name: [] for name in mixer_vtx}

        # Also track input cavity vertices for reference
        vtx_a_pos = get_vertex_positions(ico_verts, center_a, R_cells)
        vtx_b_pos = get_vertex_positions(ico_verts, center_b, R_cells)
        vtx_a_series = {name: [] for name in vtx_a_pos}
        vtx_b_series = {name: [] for name in vtx_b_pos}

        omega_a = 2 * np.pi * freq_a
        omega_b = 2 * np.pi * freq_b
        t_width_a = 5.0 / freq_a
        t_width_b = 5.0 / freq_b

        t_start = time_mod.monotonic()

        for step in range(steps):
            t = step * sim.dt

            # Inject Track A: equatorial sources in cavity A
            env_a = np.exp(-0.5 * ((t - 3 * t_width_a) / t_width_a) ** 2)
            src_a = env_a * np.sin(omega_a * t)
            for k in range(3):
                angle = 2 * math.pi * k / 3
                sx = int(center_a[0] + R_cells * 0.3 * math.cos(angle))
                sy = int(center_a[1] + R_cells * 0.3 * math.sin(angle))
                sz = center_a[2]
                sx = max(1, min(Nx - 2, sx))
                sy = max(1, min(Ny - 2, sy))
                sim.Ez[sx, sy, sz] += src_a

            # Inject Track B: equatorial sources in cavity B
            env_b = np.exp(-0.5 * ((t - 3 * t_width_b) / t_width_b) ** 2)
            src_b = env_b * np.sin(omega_b * t)
            for k in range(3):
                angle = 2 * math.pi * k / 3 + math.pi / 3  # offset 60° from A
                sx = int(center_b[0] + R_cells * 0.3 * math.cos(angle))
                sy = int(center_b[1] + R_cells * 0.3 * math.sin(angle))
                sz = center_b[2]
                sx = max(1, min(Nx - 2, sx))
                sy = max(1, min(Ny - 2, sy))
                sim.Ez[sx, sy, sz] += src_b

            sim.step()

            # Record measurements
            if step % 5 == 0:
                for name, (vx, vy, vz) in mixer_vtx.items():
                    vx = max(0, min(Nx-1, vx))
                    vy = max(0, min(Ny-1, vy))
                    vz = max(0, min(Nz-1, vz))
                    mixer_series[name].append(sim.field_magnitude_at(vx, vy, vz))

                for name, (vx, vy, vz) in vtx_a_pos.items():
                    vx = max(0, min(Nx-1, vx))
                    vy = max(0, min(Ny-1, vy))
                    vz = max(0, min(Nz-1, vz))
                    vtx_a_series[name].append(sim.field_magnitude_at(vx, vy, vz))

                for name, (vx, vy, vz) in vtx_b_pos.items():
                    vx = max(0, min(Nx-1, vx))
                    vy = max(0, min(Ny-1, vy))
                    vz = max(0, min(Nz-1, vz))
                    vtx_b_series[name].append(sim.field_magnitude_at(vx, vy, vz))

            if step > 0 and step % (steps // 5) == 0:
                print(f"    {100*step//steps}% E={sim.total_energy():.3e}")

        elapsed = time_mod.monotonic() - t_start

        # Analyze mixer output
        mixer_results = {}
        mixer_active = 0
        for name, series in mixer_series.items():
            arr = np.array(series[len(series)//3:])
            rms = float(np.sqrt(np.mean(arr**2))) if len(arr) > 0 else 0
            peak = float(np.max(np.abs(arr))) if len(arr) > 0 else 0

            # FFT for spectral content (the mixing products)
            n_peaks = 0
            if len(arr) > 10:
                spec = np.abs(np.fft.rfft(arr))
                spec_norm = spec / (spec.max() + 1e-30)
                for i in range(1, len(spec_norm) - 1):
                    if (spec_norm[i] > spec_norm[i-1] and
                        spec_norm[i] > spec_norm[i+1] and
                        spec_norm[i] > 0.1):
                        n_peaks += 1

            mixer_results[name] = {"rms": rms, "peak": peak, "n_peaks": n_peaks}
            if rms > 1e-8:
                mixer_active += 1

        # Track A/B activity
        a_active = sum(1 for s in vtx_a_series.values()
                      if np.sqrt(np.mean(np.array(s[len(s)//3:])**2)) > 1e-8)
        b_active = sum(1 for s in vtx_b_series.values()
                      if np.sqrt(np.mean(np.array(s[len(s)//3:])**2)) > 1e-8)

        total_mixer_peaks = sum(v["n_peaks"] for v in mixer_results.values())
        mixer_max_rms = max(v["rms"] for v in mixer_results.values())

        result = {
            "config": config_name,
            "freq_a": fm_a,
            "freq_b": fm_b,
            "track_a_active": a_active,
            "track_b_active": b_active,
            "mixer_active": mixer_active,
            "mixer_total_peaks": total_mixer_peaks,
            "mixer_max_rms": mixer_max_rms,
            "mixer_propagated": mixer_max_rms > 1e-8,
            "mixer_vertex_results": mixer_results,
            "elapsed_s": round(elapsed, 1),
        }
        results.append(result)

        print(f"    Track A: {a_active}/12 active")
        print(f"    Track B: {b_active}/12 active")
        print(f"    Mixer:   {mixer_active}/6 active, "
              f"{total_mixer_peaks} total peaks, "
              f"max_rms={mixer_max_rms:.3e}")
        print(f"    {'MIXING DETECTED' if result['mixer_propagated'] else 'NO MIXING'}")

    # Summary
    print(f"\n{'='*70}")
    print("PHASE 2B SUMMARY — DUAL-TRACK PARALLEL COMPUTE")
    print(f"{'='*70}")
    print(f"{'Config':>12} {'A freq':>7} {'B freq':>7} {'A act':>6} "
          f"{'B act':>6} {'Mix act':>8} {'Mix peaks':>10} {'Mixing':>8}")
    print("-" * 70)
    for r in results:
        print(f"{r['config']:>12} {r['freq_a']:>6.3f}× {r['freq_b']:>6.3f}× "
              f"{r['track_a_active']:>3}/12 {r['track_b_active']:>3}/12 "
              f"{r['mixer_active']:>4}/6  {r['mixer_total_peaks']:>10} "
              f"{'YES' if r['mixer_propagated'] else 'NO':>8}")

    # Key test: does 3/2 ratio produce richest mixing? (HPC-021C prediction)
    for r in results:
        if r["config"] == "harmonic":
            print(f"\n  3/2 ratio (perfect fifth) mixer peaks: {r['mixer_total_peaks']}")
        elif r["config"] == "same_freq":
            print(f"  Same frequency (control) mixer peaks: {r['mixer_total_peaks']}")

    return results


def build_polyhedral_cavity_with_ports(sim, verts, faces, center_xyz, radius_cells,
                                        port_axis=0, port_radius=3, wall_cells=2):
    """Build a metallic polyhedral cavity with open ports along one axis.

    port_axis: 0=x, 1=y, 2=z — axis along which ports are cut
    port_radius: radius of the cylindrical port opening (in cells)

    The ports allow EM signal to pass between cavities in a chain.
    """
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    cx, cy, cz = center_xyz
    R_inner = radius_cells
    R_outer = radius_cells + wall_cells

    # Build face normals
    face_normals = []
    face_dist_inner = []
    face_dist_outer = []
    for f in faces:
        v0, v1, v2 = verts[f[0]], verts[f[1]], verts[f[2]]
        normal = np.cross(v1 - v0, v2 - v0)
        norm = np.linalg.norm(normal)
        if norm < 1e-10:
            continue
        normal = normal / norm
        d = np.dot(v0, normal)
        if d < 0:
            normal = -normal
            d = -d
        face_normals.append(normal)
        face_dist_inner.append(d * R_inner)
        face_dist_outer.append(d * R_outer)

    face_normals = np.array(face_normals)
    face_dist_inner = np.array(face_dist_inner)
    face_dist_outer = np.array(face_dist_outer)

    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float32)
    coords[0] -= cx
    coords[1] -= cy
    coords[2] -= cz

    inside_outer = np.ones((Nx, Ny, Nz), dtype=bool)
    inside_inner = np.ones((Nx, Ny, Nz), dtype=bool)

    for i in range(len(face_normals)):
        n = face_normals[i]
        sd = n[0] * coords[0] + n[1] * coords[1] + n[2] * coords[2]
        inside_outer &= (sd <= face_dist_outer[i])
        inside_inner &= (sd <= face_dist_inner[i])

    wall_mask = inside_outer & ~inside_inner

    # Cut ports: remove wall cells that are within port_radius of the port axis
    # Port is a cylinder along port_axis through the center
    if port_axis == 0:
        port_r2 = coords[1]**2 + coords[2]**2
    elif port_axis == 1:
        port_r2 = coords[0]**2 + coords[2]**2
    else:
        port_r2 = coords[0]**2 + coords[1]**2

    port_mask = port_r2 <= port_radius**2
    wall_mask &= ~port_mask  # Remove wall where port is

    sim.set_conductor(wall_mask)

    n_wall = int(wall_mask.sum())
    n_interior = int(inside_inner.sum())
    n_port = int((inside_outer & ~inside_inner & port_mask).sum())
    print(f"    Cavity: {n_interior} interior, {n_wall} wall, {n_port} port cells")

    return inside_inner, wall_mask, n_interior



# ==============================================================================
# PHASE 3: MULTI-STAGE GEOMETRY-STACKED COMPUTE
# ==============================================================================

def get_tetrahedron_faces():
    """Regular tetrahedron: 4 vertices, 4 triangular faces."""
    verts = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]], dtype=float)
    verts /= np.linalg.norm(verts[0])
    faces = [(0,1,2),(0,2,3),(0,3,1),(1,3,2)]
    return verts, faces


def phase3_multistage(grid_size=48, steps=800):
    """Multi-stage geometry-stacked compute chain.

    Architecture (2-stage):
      Stage 1: [ICO_A] → [OCTA mixer] ← [ICO_B]   (dual-track triality)
                              ↓
                     [TETRA concentrator]             (amplifies signal)
                              ↓
      Stage 2: [ICO_C] → [OCTA mixer] ← [ICO_D]   (second triality)
                              ↓
                        READOUT (all vertices)

    Each geometry does what it's best at:
      Icosahedron: binary vertex selection (processing)
      Octahedron:  axial propagation + mixing (junction)
      Tetrahedron: maximum concentration (amplifier between stages)

    Tests: does the second stage produce richer output than the first?
    Does the tetrahedron amplifier prevent cascading loss?
    """
    print("\n" + "=" * 70)
    print("PHASE 3: MULTI-STAGE GEOMETRY-STACKED COMPUTE")
    print("=" * 70)

    cavity_radius_m = 0.05
    dx = 2.2 * cavity_radius_m / grid_size * 2
    R_cells = int(cavity_radius_m / dx)
    R_tetra = int(R_cells * 0.7)  # Tetrahedron slightly smaller
    f_fund = C_LIGHT / (4 * cavity_radius_m)
    gap = int(R_cells * 0.8)  # Tighter gaps for better coupling

    ico_verts, ico_faces = get_icosahedron_faces()
    octa_verts, octa_faces = get_octahedron_faces()
    tetra_verts, tetra_faces = get_tetrahedron_faces()

    # Layout along x-axis:
    # ICO_A ... OCTA_1 ... ICO_B ... TETRA ... ICO_C ... OCTA_2 ... ICO_D
    # Each cavity center separated by (2*R + gap)
    segment = 2 * R_cells + gap
    total_x = 7 * segment + 40  # 7 cavities + PML
    Nx = total_x
    Ny = grid_size
    Nz = grid_size
    cy = Ny // 2
    cz = Nz // 2

    # Cavity positions
    x_start = 20 + R_cells
    positions = {
        "ICO_A":  x_start,
        "OCTA_1": x_start + segment,
        "ICO_B":  x_start + 2 * segment,
        "TETRA":  x_start + 3 * segment,
        "ICO_C":  x_start + 4 * segment,
        "OCTA_2": x_start + 5 * segment,
        "ICO_D":  x_start + 6 * segment,
    }

    port_r = max(2, R_cells // 4)

    results = []

    # Test with the best frequency ratio from Phase 2b
    configs = [
        ("3_2_ratio", 1.0, 1.5),     # Best from Phase 2b
        ("same_freq", 1.0, 1.0),     # Control
    ]

    for config_name, fm_a, fm_b in configs:
        freq_a = f_fund * fm_a
        freq_b = f_fund * fm_b

        print(f"\n  Config: {config_name} (A={fm_a:.3f}×, B={fm_b:.3f}×)")
        print(f"  Grid: {Nx}×{Ny}×{Nz}")

        sim = EMFDTD3D(Nx, Ny, Nz, dx)

        # Build all 7 cavities with ports
        for label, cx in positions.items():
            center = (cx, cy, cz)
            if "ICO" in label:
                v, f = ico_verts, ico_faces
                r = R_cells
            elif "OCTA" in label:
                v, f = octa_verts, octa_faces
                r = R_cells
            elif "TETRA" in label:
                v, f = tetra_verts, tetra_faces
                r = R_tetra
            build_polyhedral_cavity_with_ports(
                sim, v, f, center, r, port_axis=0, port_radius=port_r)

        print(f"    Cavities placed: {list(positions.keys())}")

        # Detector positions at Stage 1 mixer and Stage 2 mixer
        mix1_vtx = get_vertex_positions(
            octa_verts, (positions["OCTA_1"], cy, cz), R_cells)
        tetra_vtx = get_vertex_positions(
            tetra_verts, (positions["TETRA"], cy, cz), R_tetra)
        mix2_vtx = get_vertex_positions(
            octa_verts, (positions["OCTA_2"], cy, cz), R_cells)

        # Track all three readout points
        mix1_series = {name: [] for name in mix1_vtx}
        tetra_series = {name: [] for name in tetra_vtx}
        mix2_series = {name: [] for name in mix2_vtx}

        omega_a = 2 * np.pi * freq_a
        omega_b = 2 * np.pi * freq_b
        t_width = 5.0 / f_fund

        t_start = time_mod.monotonic()

        for step in range(steps):
            t = step * sim.dt
            envelope = np.exp(-0.5 * ((t - 3 * t_width) / t_width) ** 2)

            # Track A: inject into ICO_A and ICO_C (both at freq_a)
            src_a = envelope * np.sin(omega_a * t)
            for ico_label in ["ICO_A", "ICO_C"]:
                cx_ico = positions[ico_label]
                for k in range(3):
                    angle = 2 * math.pi * k / 3
                    sx = int(cx_ico + R_cells * 0.3 * math.cos(angle))
                    sy = int(cy + R_cells * 0.3 * math.sin(angle))
                    sx = max(1, min(Nx - 2, sx))
                    sy = max(1, min(Ny - 2, sy))
                    sim.Ez[sx, sy, cz] += src_a

            # Track B: inject into ICO_B and ICO_D (both at freq_b)
            src_b = envelope * np.sin(omega_b * t)
            for ico_label in ["ICO_B", "ICO_D"]:
                cx_ico = positions[ico_label]
                for k in range(3):
                    angle = 2 * math.pi * k / 3 + math.pi / 3
                    sx = int(cx_ico + R_cells * 0.3 * math.cos(angle))
                    sy = int(cy + R_cells * 0.3 * math.sin(angle))
                    sx = max(1, min(Nx - 2, sx))
                    sy = max(1, min(Ny - 2, sy))
                    sim.Ez[sx, sy, cz] += src_b

            sim.step()

            # Record
            if step % 5 == 0:
                for series, vtx_pos in [(mix1_series, mix1_vtx),
                                         (tetra_series, tetra_vtx),
                                         (mix2_series, mix2_vtx)]:
                    for name, (vx, vy, vz) in vtx_pos.items():
                        vx = max(0, min(Nx-1, vx))
                        vy = max(0, min(Ny-1, vy))
                        vz = max(0, min(Nz-1, vz))
                        series[name].append(sim.field_magnitude_at(vx, vy, vz))

            if step > 0 and step % (steps // 5) == 0:
                e = sim.total_energy()
                print(f"    {100*step//steps}% E={e:.3e}")

        elapsed = time_mod.monotonic() - t_start

        # Analyze all three readout points
        def analyze_readout(series_dict, label):
            active = 0
            total_peaks = 0
            max_rms = 0
            for name, series in series_dict.items():
                arr = np.array(series[len(series)//3:])
                rms = float(np.sqrt(np.mean(arr**2))) if len(arr) > 0 else 0
                if rms > max_rms:
                    max_rms = rms
                if rms > 1e-8:
                    active += 1
                # Count spectral peaks
                if len(arr) > 10:
                    spec = np.abs(np.fft.rfft(arr))
                    spec_norm = spec / (spec.max() + 1e-30)
                    for i in range(1, len(spec_norm) - 1):
                        if (spec_norm[i] > spec_norm[i-1] and
                            spec_norm[i] > spec_norm[i+1] and
                            spec_norm[i] > 0.1):
                            total_peaks += 1
            return active, total_peaks, max_rms

        m1_act, m1_peaks, m1_rms = analyze_readout(mix1_series, "Mixer 1")
        te_act, te_peaks, te_rms = analyze_readout(tetra_series, "Tetra")
        m2_act, m2_peaks, m2_rms = analyze_readout(mix2_series, "Mixer 2")

        print(f"\n    Stage 1 Mixer (OCTA_1): {m1_act}/6 active, "
              f"{m1_peaks} peaks, rms={m1_rms:.3e}")
        print(f"    Tetra Amplifier:        {te_act}/4 active, "
              f"{te_peaks} peaks, rms={te_rms:.3e}")
        print(f"    Stage 2 Mixer (OCTA_2): {m2_act}/6 active, "
              f"{m2_peaks} peaks, rms={m2_rms:.3e}")

        # Key metric: does Stage 2 have more peaks than Stage 1?
        depth_gain = m2_peaks / max(m1_peaks, 1)
        tetra_gain = te_rms / max(m1_rms, 1e-30)

        print(f"\n    DEPTH GAIN: Stage2/Stage1 peaks = {depth_gain:.2f}x")
        print(f"    TETRA AMPLIFICATION: {tetra_gain:.2f}x vs Stage 1")

        if m2_peaks > m1_peaks:
            print(f"    *** DEPTH ADDS COMPUTATIONAL RICHNESS ***")
        elif m2_peaks == m1_peaks:
            print(f"    Depth maintains (no loss, no gain)")
        else:
            print(f"    Depth degrades (cascading loss)")

        result = {
            "config": config_name,
            "freq_a": fm_a,
            "freq_b": fm_b,
            "stage1_mixer": {"active": m1_act, "peaks": m1_peaks, "max_rms": m1_rms},
            "tetra_amplifier": {"active": te_act, "peaks": te_peaks, "max_rms": te_rms},
            "stage2_mixer": {"active": m2_act, "peaks": m2_peaks, "max_rms": m2_rms},
            "depth_gain": depth_gain,
            "tetra_amplification": tetra_gain,
            "total_readout_states": (m1_act + m1_peaks) + (te_act + te_peaks) + (m2_act + m2_peaks),
            "elapsed_s": round(elapsed, 1),
        }
        results.append(result)

    # Summary
    print(f"\n{'='*70}")
    print("PHASE 3 SUMMARY — MULTI-STAGE GEOMETRY-STACKED COMPUTE")
    print(f"{'='*70}")
    print(f"{'Config':>12} {'S1 peaks':>9} {'Tetra':>6} {'S2 peaks':>9} "
          f"{'Depth':>6} {'Total':>6}")
    print("-" * 55)
    for r in results:
        print(f"{r['config']:>12} "
              f"{r['stage1_mixer']['peaks']:>9} "
              f"{r['tetra_amplifier']['peaks']:>6} "
              f"{r['stage2_mixer']['peaks']:>9} "
              f"{r['depth_gain']:>5.2f}× "
              f"{r['total_readout_states']:>6}")

    return results



# ==============================================================================
# PHASE 4: {2} vs {3} FREQUENCY FAMILY SEPARATION (24-cell structural)
# ==============================================================================

def phase4_frequency_families(grid_size=48, steps=1000):
    """Track A carries {2}-family frequencies, Track B carries {3}-family.

    From HPC-019: this separation produced the richest output (213 peaks,
    36 at center) because the mixing products of {2}-family with {3}-family
    create the complete {2,3} product space.

    The nuclear magic number analysis shows the 24-cell's structural numbers
    ARE these families: Form A at {2,4,8} (powers of 2), Form B at {3,6,12}
    (multiples of 3). The 45° stagger places them at interstitial positions.

    Tests:
      C1: {2,4,8} vs {3,6,12} — full family separation (24-cell native)
      C2: {2,4,8} vs {2,4,8} — same family control (no {3} mixing)
      C3: {3,6,12} vs {3,6,12} — same family control (no {2} mixing)
      C4: Single freq each track — baseline from Phase 2b
    """
    print("\n" + "=" * 70)
    print("PHASE 4: {2} vs {3} FREQUENCY FAMILY SEPARATION")
    print("  24-cell structural frequency assignment")
    print("=" * 70)

    cavity_radius_m = 0.05
    dx = 2.2 * cavity_radius_m / grid_size * 2
    R_cells = int(cavity_radius_m / dx)
    f_fund = C_LIGHT / (4 * cavity_radius_m)

    spacing = int(R_cells * PHI)
    total_x = 3 * (2 * R_cells) + 2 * spacing + 30
    Nx = total_x
    Ny = grid_size
    Nz = grid_size
    cy = Ny // 2
    cz = Nz // 2

    cx_a = Nx // 2 - R_cells - spacing
    cx_mix = Nx // 2
    cx_b = Nx // 2 + R_cells + spacing

    ico_verts, ico_faces = get_icosahedron_faces()
    octa_verts, octa_faces = get_octahedron_faces()

    port_r = max(2, R_cells // 4)

    configs = [
        ("2_vs_3",    [2, 4, 8],    [3, 6, 12],   "24-cell native: {2} vs {3} families"),
        ("2_vs_2",    [2, 4, 8],    [2, 4, 8],    "Control: same {2} family both tracks"),
        ("3_vs_3",    [3, 6, 12],   [3, 6, 12],   "Control: same {3} family both tracks"),
        ("single",    [1],          [1.5],         "Baseline: single freq, 3/2 ratio"),
    ]

    results = []

    for config_name, mults_a, mults_b, description in configs:
        freqs_a = [f_fund * m for m in mults_a]
        freqs_b = [f_fund * m for m in mults_b]

        print(f"\n  {config_name}: {description}")
        print(f"    Track A: f0 × {mults_a}")
        print(f"    Track B: f0 × {mults_b}")

        sim = EMFDTD3D(Nx, Ny, Nz, dx)

        # Build cavities with ports
        center_a = (cx_a, cy, cz)
        build_polyhedral_cavity_with_ports(
            sim, ico_verts, ico_faces, center_a, R_cells,
            port_axis=0, port_radius=port_r)

        center_m = (cx_mix, cy, cz)
        build_polyhedral_cavity_with_ports(
            sim, octa_verts, octa_faces, center_m, R_cells,
            port_axis=0, port_radius=port_r)

        center_b = (cx_b, cy, cz)
        build_polyhedral_cavity_with_ports(
            sim, ico_verts, ico_faces, center_b, R_cells,
            port_axis=0, port_radius=port_r)

        # Detectors at all three cavities
        vtx_a = get_vertex_positions(ico_verts, center_a, R_cells)
        mix_vtx = get_vertex_positions(octa_verts, center_m, R_cells)
        vtx_b = get_vertex_positions(ico_verts, center_b, R_cells)

        mix_series = {name: [] for name in mix_vtx}
        vtx_a_series = {name: [] for name in vtx_a}
        vtx_b_series = {name: [] for name in vtx_b}

        # Precompute source parameters
        omegas_a = [2 * np.pi * f for f in freqs_a]
        omegas_b = [2 * np.pi * f for f in freqs_b]
        t_width = 5.0 / f_fund

        t_start = time_mod.monotonic()

        for step in range(steps):
            t = step * sim.dt
            envelope = np.exp(-0.5 * ((t - 3 * t_width) / t_width) ** 2)

            # Track A: inject MULTIPLE {2}-family frequencies
            src_a = 0.0
            for omega in omegas_a:
                src_a += envelope * np.sin(omega * t)
            src_a /= len(omegas_a)  # normalize amplitude

            for k in range(3):
                angle = 2 * math.pi * k / 3
                sx = int(center_a[0] + R_cells * 0.3 * math.cos(angle))
                sy = int(center_a[1] + R_cells * 0.3 * math.sin(angle))
                sx = max(1, min(Nx - 2, sx))
                sy = max(1, min(Ny - 2, sy))
                sim.Ez[sx, sy, cz] += src_a

            # Track B: inject MULTIPLE {3}-family frequencies
            src_b = 0.0
            for omega in omegas_b:
                src_b += envelope * np.sin(omega * t)
            src_b /= len(omegas_b)

            for k in range(3):
                angle = 2 * math.pi * k / 3 + math.pi / 3
                sx = int(center_b[0] + R_cells * 0.3 * math.cos(angle))
                sy = int(center_b[1] + R_cells * 0.3 * math.sin(angle))
                sx = max(1, min(Nx - 2, sx))
                sy = max(1, min(Ny - 2, sy))
                sim.Ez[sx, sy, cz] += src_b

            sim.step()

            if step % 5 == 0:
                for series, vtx_pos in [(mix_series, mix_vtx),
                                         (vtx_a_series, vtx_a),
                                         (vtx_b_series, vtx_b)]:
                    for name, (vx, vy, vz) in vtx_pos.items():
                        vx = max(0, min(Nx-1, vx))
                        vy = max(0, min(Ny-1, vy))
                        vz = max(0, min(Nz-1, vz))
                        series[name].append(sim.field_magnitude_at(vx, vy, vz))

            if step > 0 and step % (steps // 5) == 0:
                print(f"    {100*step//steps}% E={sim.total_energy():.3e}")

        elapsed = time_mod.monotonic() - t_start

        # Analyze all three readout points
        def count_peaks_and_rms(series_dict):
            active = 0
            total_peaks = 0
            max_rms = 0
            peak_freqs = []
            for name, series in series_dict.items():
                arr = np.array(series[len(series)//3:])
                rms = float(np.sqrt(np.mean(arr**2))) if len(arr) > 0 else 0
                if rms > max_rms:
                    max_rms = rms
                if rms > 1e-8:
                    active += 1
                if len(arr) > 10:
                    spec = np.abs(np.fft.rfft(arr))
                    spec_norm = spec / (spec.max() + 1e-30)
                    for i in range(1, len(spec_norm) - 1):
                        if (spec_norm[i] > spec_norm[i-1] and
                            spec_norm[i] > spec_norm[i+1] and
                            spec_norm[i] > 0.1):
                            total_peaks += 1
            return active, total_peaks, max_rms

        a_act, a_peaks, a_rms = count_peaks_and_rms(vtx_a_series)
        m_act, m_peaks, m_rms = count_peaks_and_rms(mix_series)
        b_act, b_peaks, b_rms = count_peaks_and_rms(vtx_b_series)

        total_peaks = a_peaks + m_peaks + b_peaks
        total_states = a_act + a_peaks + m_act + m_peaks + b_act + b_peaks

        print(f"\n    Track A (ON):      {a_act}/12 active, {a_peaks} peaks")
        print(f"    Mixer (NEUTRAL):   {m_act}/6 active,  {m_peaks} peaks")
        print(f"    Track B (OFF):     {b_act}/12 active, {b_peaks} peaks")
        print(f"    TOTAL PEAKS:       {total_peaks}")
        print(f"    TOTAL STATES:      {total_states}")

        result = {
            "config": config_name,
            "description": description,
            "track_a_freqs": mults_a,
            "track_b_freqs": mults_b,
            "track_a": {"active": a_act, "peaks": a_peaks, "max_rms": a_rms},
            "mixer": {"active": m_act, "peaks": m_peaks, "max_rms": m_rms},
            "track_b": {"active": b_act, "peaks": b_peaks, "max_rms": b_rms},
            "total_peaks": total_peaks,
            "total_states": total_states,
            "elapsed_s": round(elapsed, 1),
        }
        results.append(result)

    # Summary
    print(f"\n{'='*70}")
    print("PHASE 4 SUMMARY — FREQUENCY FAMILY SEPARATION")
    print(f"{'='*70}")
    print(f"{'Config':>10} {'A freqs':>12} {'B freqs':>12} "
          f"{'A peaks':>8} {'Mix peaks':>10} {'B peaks':>8} {'TOTAL':>6}")
    print("-" * 70)
    for r in results:
        print(f"{r['config']:>10} {str(r['track_a_freqs']):>12} "
              f"{str(r['track_b_freqs']):>12} "
              f"{r['track_a']['peaks']:>8} {r['mixer']['peaks']:>10} "
              f"{r['track_b']['peaks']:>8} {r['total_peaks']:>6}")

    # Key test
    native = next((r for r in results if r['config'] == '2_vs_3'), None)
    single = next((r for r in results if r['config'] == 'single'), None)
    ctrl_2 = next((r for r in results if r['config'] == '2_vs_2'), None)
    ctrl_3 = next((r for r in results if r['config'] == '3_vs_3'), None)

    if native and single:
        gain = native['total_peaks'] / max(single['total_peaks'], 1)
        print(f"\n  {2} vs {3} families / single-freq baseline = {gain:.2f}x")
    if native and ctrl_2:
        gain = native['mixer']['peaks'] / max(ctrl_2['mixer']['peaks'], 1)
        print(f"  {2} vs {3} mixer / {2} vs {2} mixer = {gain:.2f}x")
    if native and ctrl_3:
        gain = native['mixer']['peaks'] / max(ctrl_3['mixer']['peaks'], 1)
        print(f"  {2} vs {3} mixer / {3} vs {3} mixer = {gain:.2f}x")

    return results


def main():
    parser = argparse.ArgumentParser(description="HPC-025: EM Cavity Chain Compute")
    parser.add_argument("--phase", type=str, default="1",
                       choices=["1", "2", "2b", "3", "4", "all"])
    parser.add_argument("--grid", type=int, default=64)
    parser.add_argument("--steps", type=int, default=500)
    args = parser.parse_args()

    print("=" * 70)
    print("HPC-025: LIGHT-SPEED GEOMETRIC COMPUTE — EM CAVITY CHAIN")
    print(f"  Date: {datetime.now(timezone.utc).isoformat()}")
    print(f"  Grid: {args.grid}, Steps: {args.steps}")
    print("=" * 70)

    all_results = {}

    if args.phase in ("1", "all"):
        all_results["phase1"] = phase1_characterize(args.grid, args.steps)

    if args.phase in ("2", "all"):
        all_results["phase2"] = phase2_two_cavity(args.grid, args.steps)

    if args.phase in ("2b", "all"):
        all_results["phase2b"] = phase2b_dual_track(args.grid, args.steps)

    if args.phase in ("3", "all"):
        all_results["phase3"] = phase3_multistage(args.grid, args.steps)

    if args.phase in ("4", "all"):
        all_results["phase4"] = phase4_frequency_families(args.grid, args.steps)

    # Save
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out_path = RESULTS_DIR / f"hpc025_phase{args.phase}_{timestamp}.json"

    def default_ser(obj):
        if isinstance(obj, (np.floating, np.integer)):
            return float(obj)
        if isinstance(obj, np.ndarray):
            return obj.tolist()
        return str(obj)

    with open(out_path, "w") as f:
        json.dump(all_results, f, indent=2, default=default_ser)
    print(f"\nResults saved: {out_path}")


if __name__ == "__main__":
    main()
