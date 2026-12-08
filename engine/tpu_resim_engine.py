"""TPU re-sim engine — pinned copy of HPC-025 EMFDTD3D + geometry builders.

Pinned 2026-05-09. Source: /root/hpc024/HPC-025_em_cavity_chain.py
Do not modify after sim runs — reproducibility lock.
"""

import math
import numpy as np

C_LIGHT = 3.0e8
MU_0 = 4 * np.pi * 1e-7
EPS_0 = 8.854e-12
PHI = (1 + math.sqrt(5)) / 2


class EMFDTD3D:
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


def get_icosahedron_faces():
    verts = np.array([
        [0, 1, PHI], [0, -1, PHI], [0, 1, -PHI], [0, -1, -PHI],
        [1, PHI, 0], [-1, PHI, 0], [1, -PHI, 0], [-1, -PHI, 0],
        [PHI, 0, 1], [-PHI, 0, 1], [PHI, 0, -1], [-PHI, 0, -1],
    ])
    verts /= np.linalg.norm(verts[0])
    faces = [
        (0,1,8),(0,8,4),(0,4,5),(0,5,9),(0,9,1),
        (1,6,8),(8,6,10),(8,10,4),(4,10,2),(4,2,5),
        (5,2,11),(5,11,9),(9,11,7),(9,7,1),(1,7,6),
        (3,6,7),(3,7,11),(3,11,2),(3,2,10),(3,10,6),
    ]
    return verts, faces


def get_octahedron_faces():
    verts = np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]], dtype=float)
    faces = [(4,0,2),(4,2,1),(4,1,3),(4,3,0),(5,2,0),(5,1,2),(5,3,1),(5,0,3)]
    return verts, faces


def get_tetrahedron_faces():
    verts = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]], dtype=float)
    verts /= np.linalg.norm(verts[0])
    faces = [(0,1,2),(0,2,3),(0,3,1),(1,3,2)]
    return verts, faces


def build_polyhedral_cavity(sim, verts, faces, center_xyz, radius_cells, wall_cells=2):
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
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float32)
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


def get_vertex_positions(verts, center_xyz, radius_cells, frac=0.85):
    cx, cy, cz = center_xyz
    positions = {}
    for i, v in enumerate(verts):
        n = np.linalg.norm(v)
        if n < 1e-10:
            # central vertex — sample at cavity center
            positions[f"vtx_{i:02d}"] = (int(cx), int(cy), int(cz))
            continue
        pos = v / n * radius_cells * frac
        positions[f"vtx_{i:02d}"] = (int(cx + pos[0]), int(cy + pos[1]), int(cz + pos[2]))
    return positions


def injection_continuous(t, freq):
    """CW sine — what the gotcha warns against."""
    return math.sin(2 * math.pi * freq * t)


def injection_gaussian(t, freq, t_width=None):
    """Gaussian-windowed sine — what HPC-025 (paper) actually used."""
    if t_width is None:
        t_width = 5.0 / freq
    envelope = math.exp(-0.5 * ((t - 3 * t_width) / t_width) ** 2)
    return envelope * math.sin(2 * math.pi * freq * t)


def injection_pulsed_ft(t, freq, duty=0.29):
    """f|t pulsed sine — gotcha-compliant injection.

    cycle_phase = (t * freq) mod 1.0
    pulse_on if cycle_phase < duty
    Matches /root/geometric_fdtd/fdtd_pulsed.py:run_pulsed
    """
    cycle_phase = (t * freq) % 1.0
    pulse_on = 1.0 if cycle_phase < duty else 0.0
    return pulse_on * math.sin(2 * math.pi * freq * t)
