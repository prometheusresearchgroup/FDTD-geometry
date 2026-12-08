"""TPU re-sim engine — float64 variant for noise-floor investigations.

Identical to tpu_resim_engine.py except all field arrays are float64.
Used by test_p to investigate whether trigonal_pyramidal's "dead" vertices
(at ~1e-9 noise floor in float32) actually carry signal that float32 was
truncating away.

NOT pinned for reproducibility — built 2026-05-10 for Test P.
"""

import math
import numpy as np

# Re-export shape helpers from the pinned engine so tests don't have two paths
from tpu_resim_engine import (
    C_LIGHT, MU_0, EPS_0, PHI,
    get_icosahedron_faces, get_octahedron_faces, get_tetrahedron_faces,
    build_polyhedral_cavity as _build_polyhedral_cavity_f32,
    get_vertex_positions,
    injection_continuous, injection_gaussian, injection_pulsed_ft,
)


class EMFDTD3D_F64:
    """float64 version of EMFDTD3D. Identical algorithm, different precision."""

    def __init__(self, Nx, Ny, Nz, dx, dt=None):
        self.Nx, self.Ny, self.Nz = Nx, Ny, Nz
        self.dx = dx
        self.dt = dt or (0.99 * dx / (C_LIGHT * np.sqrt(3)))
        self.eps_r = np.ones((Nx, Ny, Nz), dtype=np.float64)
        self.sigma = np.zeros((Nx, Ny, Nz), dtype=np.float64)
        self.Ex = np.zeros((Nx, Ny, Nz), dtype=np.float64)
        self.Ey = np.zeros((Nx, Ny, Nz), dtype=np.float64)
        self.Ez = np.zeros((Nx, Ny, Nz), dtype=np.float64)
        self.Hx = np.zeros((Nx, Ny, Nz), dtype=np.float64)
        self.Hy = np.zeros((Nx, Ny, Nz), dtype=np.float64)
        self.Hz = np.zeros((Nx, Ny, Nz), dtype=np.float64)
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

    def field_magnitude_at(self, ix, iy, iz):
        return float(np.sqrt(
            self.Ex[ix, iy, iz] ** 2 + self.Ey[ix, iy, iz] ** 2 + self.Ez[ix, iy, iz] ** 2))


def build_polyhedral_cavity_f64(sim, verts, faces, center_xyz, radius_cells, wall_cells=2):
    """Same logic as the pinned builder but operates on float64 sim.

    The original builder calls sim.set_conductor(mask) which works regardless
    of dtype, so we can just delegate. But it does internal bool computations
    so we redo it inline here for clarity and to keep the engine modules
    fully self-contained when needed."""
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    cx, cy, cz = center_xyz
    R_inner = radius_cells
    R_outer = radius_cells + wall_cells
    face_normals, face_dist_inner, face_dist_outer = [], [], []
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
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float64)
    coords[0] -= cx; coords[1] -= cy; coords[2] -= cz
    inside_outer = np.ones((Nx, Ny, Nz), dtype=bool)
    inside_inner = np.ones((Nx, Ny, Nz), dtype=bool)
    for i in range(len(face_normals)):
        n = face_normals[i]
        sd = n[0] * coords[0] + n[1] * coords[1] + n[2] * coords[2]
        inside_outer &= (sd <= face_dist_outer[i])
        inside_inner &= (sd <= face_dist_inner[i])
    wall_mask = inside_outer & ~inside_inner
    sim.set_conductor(wall_mask)
    return inside_inner, wall_mask, int(inside_inner.sum())
