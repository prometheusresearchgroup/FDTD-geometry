#!/usr/bin/env python3
"""
HPC-033: FULL LATTICE RESONANCE — ALL 118 ELEMENTS AS RESONANCE CHAMBERS
=========================================================================
Date: 2026-04-04
Depends on: HPC-030 (WS cell resonance), Cipher v9, EMFDTD3D engine
Protocol: [Test Description First] — measure twice, cut once

What does each element's crystal lattice SOUND LIKE when frequency is
sent through it? Not the single cell's eigenvalues — the full lattice
resonance with cell-to-cell coupling and the complete harmonic content.

Engine: EMFDTD3D (Yee FDTD, Maxwell's curl equations)
Fields: Ex, Ey, Ez, Hx, Hy, Hz (6-component vector)

For each element:
  1. Look up archetype from cipher v9
  2. Build lattice patch (27 cells BCC/FCC, 18 cells HCP, etc.)
  3. Scale to atomic radius
  4. Inject Gaussian pulse at fundamental mode frequency
  5. Record FFT at cell centers + exit/entrance faces
  6. Compute fingerprint: peaks, Q-factors, mode count, phase coherence

Usage:
    python3 HPC-033_lattice_resonance.py
    python3 HPC-033_lattice_resonance.py --grid 64 --steps 3000
    python3 HPC-033_lattice_resonance.py --elements "26,29,79"
    python3 HPC-033_lattice_resonance.py --elements "1-36" --grid 48 --steps 1000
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
# PHYSICAL CONSTANTS
# ==============================================================================

C_LIGHT = 3.0e8       # speed of light (m/s)
MU_0 = 4 * np.pi * 1e-7  # vacuum permeability
EPS_0 = 8.854e-12     # vacuum permittivity
PHI = (1 + math.sqrt(5)) / 2

SCRIPT_DIR = Path(__file__).parent
RESULTS_DIR = SCRIPT_DIR / "results_hpc033"
RESULTS_DIR.mkdir(exist_ok=True)

# Path to cipher v9 predictions
CIPHER_V9_PATH = (
    SCRIPT_DIR.parent.parent
    / "time_ledger_theory" / "alchemical_geometry" / "results"
    / "unaudited" / "CIPHER_V9_SWEEP_2026-04-04.json"
)
# Fallback: check same directory as script, then /root/
if not CIPHER_V9_PATH.exists():
    CIPHER_V9_PATH = SCRIPT_DIR / "CIPHER_V9_SWEEP_2026-04-04.json"
if not CIPHER_V9_PATH.exists():
    CIPHER_V9_PATH = Path("/root/CIPHER_V9_SWEEP_2026-04-04.json")


# ==============================================================================
# EM FDTD ENGINE — Yee Algorithm (Maxwell's Equations)
# Copied exactly from HPC-030 (validated engine)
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
# ELEMENT DATA — All 118 symbols + atomic radius model
# ==============================================================================

ELEMENT_SYMBOLS = [
    "H",  "He", "Li", "Be", "B",  "C",  "N",  "O",  "F",  "Ne",
    "Na", "Mg", "Al", "Si", "P",  "S",  "Cl", "Ar", "K",  "Ca",
    "Sc", "Ti", "V",  "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn",
    "Ga", "Ge", "As", "Se", "Br", "Kr", "Rb", "Sr", "Y",  "Zr",
    "Nb", "Mo", "Tc", "Ru", "Rh", "Pd", "Ag", "Cd", "In", "Sn",
    "Sb", "Te", "I",  "Xe", "Cs", "Ba", "La", "Ce", "Pr", "Nd",
    "Pm", "Sm", "Eu", "Gd", "Tb", "Dy", "Ho", "Er", "Tm", "Yb",
    "Lu", "Hf", "Ta", "W",  "Re", "Os", "Ir", "Pt", "Au", "Hg",
    "Tl", "Pb", "Bi", "Po", "At", "Rn", "Fr", "Ra", "Ac", "Th",
    "Pa", "U",  "Np", "Pu", "Am", "Cm", "Bk", "Cf", "Es", "Fm",
    "Md", "No", "Lr", "Rf", "Db", "Sg", "Bh", "Hs", "Mt", "Ds",
    "Rg", "Cn", "Nh", "Fl", "Mc", "Lv", "Ts", "Og",
]


def atomic_radius_angstrom(Z):
    """Monotonically increasing atomic radius estimate.

    Model: r_atom(Z) = (0.25 + 1.2 * (Z/118)^(1/3)) Angstroms
    Gives ~0.37 A for H, ~1.45 A for Og.
    Exact values don't matter -- what matters is different elements get
    different lattice constants.
    """
    return 0.25 + 1.2 * (Z / 118.0) ** (1.0 / 3.0)


def lattice_constant_from_radius(r_atom, archetype):
    """Convert atomic radius to lattice constant via packing factor.

    BCC: a = 4r / sqrt(3)    (nearest-neighbor = sqrt(3)/2 * a)
    FCC: a = 2*sqrt(2) * r   (nearest-neighbor = a/sqrt(2))
    HCP: a = 2r, c = sqrt(8/3)*a
    Diamond: a = 8r / sqrt(3)
    A7: a ≈ 3r (layered, approximate)
    """
    packing = {
        "BCC":     4.0 / math.sqrt(3),
        "FCC":     2.0 * math.sqrt(2),
        "HCP":     2.0,
        "Diamond": 8.0 / math.sqrt(3),
        "A7":      3.0,
    }
    factor = packing.get(archetype, 2.5)
    return r_atom * factor * 1e-10  # convert Angstrom to meters


# ==============================================================================
# LATTICE MASK BUILDERS
# Each builds a 3D boolean mask on an N^3 grid.
# True = wall (PEC, atom positions). False = void (resonance space).
# Also returns a list of cell center coordinates (grid indices).
# ==============================================================================

def _sphere_mask(grid_shape, center, radius):
    """Create a boolean sphere mask on a grid."""
    N = grid_shape[0]
    z, y, x = np.ogrid[0:N, 0:N, 0:N]
    dist2 = (x - center[0])**2 + (y - center[1])**2 + (z - center[2])**2
    return dist2 <= radius**2


def build_bcc_lattice(N, sphere_radius_frac=0.30):
    """BCC lattice: 3x3x3 unit cells.

    BCC lattice points: corner (0,0,0) + body center (0.5,0.5,0.5)
    per unit cell. Total = 3^3 corners (shared) + 3^3 body centers = ~54 atoms.
    Sphere_radius_frac controls how much of the half-lattice-constant
    is filled by each atom sphere.

    Returns: (wall_mask, cell_centers) where cell_centers are the void
    centers between atoms (centers of each unit cell).
    """
    n_cells = 3  # 3x3x3
    # The lattice occupies the central portion of the grid
    margin = N // 8
    lattice_span = N - 2 * margin
    cell_size = lattice_span / n_cells  # grid cells per unit cell
    sphere_r = sphere_radius_frac * cell_size / 2.0

    wall_mask = np.zeros((N, N, N), dtype=bool)
    atom_positions = []

    # Place atoms at BCC positions
    for ix in range(n_cells + 1):
        for iy in range(n_cells + 1):
            for iz in range(n_cells + 1):
                # Corner atoms
                cx = margin + ix * cell_size
                cy = margin + iy * cell_size
                cz = margin + iz * cell_size
                atom_positions.append((cx, cy, cz))

                # Body center atoms (only if inside cell range)
                if ix < n_cells and iy < n_cells and iz < n_cells:
                    bx = margin + (ix + 0.5) * cell_size
                    by = margin + (iy + 0.5) * cell_size
                    bz = margin + (iz + 0.5) * cell_size
                    atom_positions.append((bx, by, bz))

    # Place spheres at each atom position
    for (ax, ay, az) in atom_positions:
        sm = _sphere_mask((N, N, N), (ax, ay, az), sphere_r)
        wall_mask |= sm

    # Cell centers = midpoints of each unit cell (the void centers)
    cell_centers = []
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                cx = margin + (ix + 0.5) * cell_size
                cy = margin + (iy + 0.5) * cell_size
                cz = margin + (iz + 0.5) * cell_size
                cell_centers.append((int(cx), int(cy), int(cz)))

    return wall_mask, cell_centers


def build_fcc_lattice(N, sphere_radius_frac=0.30):
    """FCC lattice: 3x3x3 unit cells.

    FCC lattice points: corner + 3 face centers per unit cell.
    """
    n_cells = 3
    margin = N // 8
    lattice_span = N - 2 * margin
    cell_size = lattice_span / n_cells
    sphere_r = sphere_radius_frac * cell_size / 2.0

    wall_mask = np.zeros((N, N, N), dtype=bool)
    atom_positions = []

    # Corner atoms
    for ix in range(n_cells + 1):
        for iy in range(n_cells + 1):
            for iz in range(n_cells + 1):
                cx = margin + ix * cell_size
                cy = margin + iy * cell_size
                cz = margin + iz * cell_size
                atom_positions.append((cx, cy, cz))

    # Face-center atoms
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                base_x = margin + ix * cell_size
                base_y = margin + iy * cell_size
                base_z = margin + iz * cell_size
                # XY face center
                atom_positions.append((base_x + cell_size/2, base_y + cell_size/2, base_z))
                # XZ face center
                atom_positions.append((base_x + cell_size/2, base_y, base_z + cell_size/2))
                # YZ face center
                atom_positions.append((base_x, base_y + cell_size/2, base_z + cell_size/2))

    for (ax, ay, az) in atom_positions:
        if 0 <= ax < N and 0 <= ay < N and 0 <= az < N:
            sm = _sphere_mask((N, N, N), (ax, ay, az), sphere_r)
            wall_mask |= sm

    # Cell centers = octahedral void positions (center of each unit cell)
    cell_centers = []
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                cx = margin + (ix + 0.5) * cell_size
                cy = margin + (iy + 0.5) * cell_size
                cz = margin + (iz + 0.5) * cell_size
                cell_centers.append((int(cx), int(cy), int(cz)))

    return wall_mask, cell_centers


def build_hcp_lattice(N, sphere_radius_frac=0.30):
    """HCP lattice: 3x3x2 unit cells.

    Hexagonal base (a1, a2) with ABAB stacking along c-axis.
    c/a = sqrt(8/3) ideal ratio.
    """
    nx, ny, nz = 3, 3, 2
    c_over_a = math.sqrt(8.0 / 3.0)

    margin = N // 8
    lattice_span = N - 2 * margin
    # a is the hexagonal lattice constant in grid units
    a = lattice_span / max(nx, ny * math.sqrt(3) / 2, nz * c_over_a)
    sphere_r = sphere_radius_frac * a / 2.0

    wall_mask = np.zeros((N, N, N), dtype=bool)
    atom_positions = []

    # Hexagonal lattice vectors:
    # a1 = (a, 0, 0)
    # a2 = (a/2, a*sqrt(3)/2, 0)
    # c  = (0, 0, c_over_a * a)
    origin_x = margin + lattice_span / 2
    origin_y = margin + lattice_span / 2
    origin_z = margin + lattice_span / 2

    # Center the lattice
    # Compute extent first
    all_positions = []
    for iz in range(nz + 1):
        for ix in range(-1, nx + 1):
            for iy in range(-1, ny + 1):
                # A layer
                px = ix * a + iy * a * 0.5
                py = iy * a * math.sqrt(3) / 2.0
                pz = iz * c_over_a * a
                all_positions.append((px, py, pz))
                # B layer (offset by (a/3, a*sqrt(3)/3, c/2))
                if iz < nz:
                    bx = px + a / 3.0
                    by = py + a * math.sqrt(3) / 6.0  # 1/3 of sqrt(3)/2
                    bz = pz + c_over_a * a / 2.0
                    all_positions.append((bx, by, bz))

    if not all_positions:
        return wall_mask, []

    all_pos = np.array(all_positions)
    center_offset = (all_pos.max(axis=0) + all_pos.min(axis=0)) / 2.0

    for (px, py, pz) in all_positions:
        ax = N / 2.0 + (px - center_offset[0])
        ay = N / 2.0 + (py - center_offset[1])
        az = N / 2.0 + (pz - center_offset[2])
        if 0 <= ax < N and 0 <= ay < N and 0 <= az < N:
            atom_positions.append((ax, ay, az))
            sm = _sphere_mask((N, N, N), (ax, ay, az), sphere_r)
            wall_mask |= sm

    # Cell centers: midpoints of each hexagonal prism
    cell_centers = []
    for iz in range(nz):
        for ix in range(nx):
            for iy in range(ny):
                px = ix * a + iy * a * 0.5 + a / 3.0
                py = iy * a * math.sqrt(3) / 2.0 + a * math.sqrt(3) / 6.0
                pz = iz * c_over_a * a + c_over_a * a / 4.0
                cx = int(N / 2.0 + (px - center_offset[0]))
                cy = int(N / 2.0 + (py - center_offset[1]))
                cz = int(N / 2.0 + (pz - center_offset[2]))
                cx = max(1, min(N - 2, cx))
                cy = max(1, min(N - 2, cy))
                cz = max(1, min(N - 2, cz))
                cell_centers.append((cx, cy, cz))

    return wall_mask, cell_centers


def build_diamond_lattice(N, sphere_radius_frac=0.30):
    """Diamond lattice: 2x2x2 unit cells.

    Diamond = FCC + FCC offset by (1/4, 1/4, 1/4)a.
    Each unit cell has 8 atoms. 2^3 cells = 16 tetrahedral voids.
    """
    n_cells = 2
    margin = N // 8
    lattice_span = N - 2 * margin
    cell_size = lattice_span / n_cells
    sphere_r = sphere_radius_frac * cell_size / 2.0

    wall_mask = np.zeros((N, N, N), dtype=bool)
    atom_positions = []

    # FCC sublattice 1 (standard FCC positions)
    for ix in range(n_cells + 1):
        for iy in range(n_cells + 1):
            for iz in range(n_cells + 1):
                atom_positions.append((
                    margin + ix * cell_size,
                    margin + iy * cell_size,
                    margin + iz * cell_size))

    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                base_x = margin + ix * cell_size
                base_y = margin + iy * cell_size
                base_z = margin + iz * cell_size
                atom_positions.append((base_x + cell_size/2, base_y + cell_size/2, base_z))
                atom_positions.append((base_x + cell_size/2, base_y, base_z + cell_size/2))
                atom_positions.append((base_x, base_y + cell_size/2, base_z + cell_size/2))

    # FCC sublattice 2 (offset by 1/4, 1/4, 1/4)
    offset = cell_size / 4.0
    for ix in range(n_cells + 1):
        for iy in range(n_cells + 1):
            for iz in range(n_cells + 1):
                atom_positions.append((
                    margin + ix * cell_size + offset,
                    margin + iy * cell_size + offset,
                    margin + iz * cell_size + offset))

    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                base_x = margin + ix * cell_size + offset
                base_y = margin + iy * cell_size + offset
                base_z = margin + iz * cell_size + offset
                atom_positions.append((base_x + cell_size/2, base_y + cell_size/2, base_z))
                atom_positions.append((base_x + cell_size/2, base_y, base_z + cell_size/2))
                atom_positions.append((base_x, base_y + cell_size/2, base_z + cell_size/2))

    for (ax, ay, az) in atom_positions:
        if 0 <= ax < N and 0 <= ay < N and 0 <= az < N:
            sm = _sphere_mask((N, N, N), (ax, ay, az), sphere_r)
            wall_mask |= sm

    # Cell centers: tetrahedral void centers
    cell_centers = []
    for ix in range(n_cells):
        for iy in range(n_cells):
            for iz in range(n_cells):
                # Two tetrahedral voids per unit cell
                cx1 = margin + (ix + 0.25) * cell_size
                cy1 = margin + (iy + 0.25) * cell_size
                cz1 = margin + (iz + 0.25) * cell_size
                cell_centers.append((int(cx1), int(cy1), int(cz1)))

                cx2 = margin + (ix + 0.75) * cell_size
                cy2 = margin + (iy + 0.75) * cell_size
                cz2 = margin + (iz + 0.75) * cell_size
                cell_centers.append((int(cx2), int(cy2), int(cz2)))

    return wall_mask, cell_centers


def build_a7_lattice(N, sphere_radius_frac=0.30):
    """A7 (rhombohedral) lattice: 3x3x2 layered arrangement.

    A7 structure: layered puckered sheets. Modeled as rhombohedral
    with alternating layer offsets. Think Bi, Sb, As.
    """
    nx, ny, nz = 3, 3, 2
    margin = N // 8
    lattice_span = N - 2 * margin
    # Layer spacing along z, hexagonal spacing in-plane
    a_hex = lattice_span / max(nx, ny)
    c_layer = lattice_span / (nz * 2)  # puckered layers
    sphere_r = sphere_radius_frac * a_hex / 2.0

    wall_mask = np.zeros((N, N, N), dtype=bool)
    atom_positions = []

    center_x = N / 2.0
    center_y = N / 2.0
    center_z = N / 2.0

    # Build puckered layers
    for layer in range(nz * 2 + 1):
        z_pos = margin + layer * c_layer
        # Alternate between A and B sublattice offset
        if layer % 2 == 0:
            x_off, y_off = 0.0, 0.0
        else:
            x_off = a_hex / 3.0
            y_off = a_hex * math.sqrt(3) / 6.0

        for ix in range(nx + 1):
            for iy in range(ny + 1):
                px = margin + ix * a_hex + iy * a_hex * 0.5 + x_off
                py = margin + iy * a_hex * math.sqrt(3) / 2.0 + y_off
                pz = z_pos
                if 0 <= px < N and 0 <= py < N and 0 <= pz < N:
                    atom_positions.append((px, py, pz))
                    sm = _sphere_mask((N, N, N), (px, py, pz), sphere_r)
                    wall_mask |= sm

    # Cell centers: between layers
    cell_centers = []
    for layer in range(nz * 2):
        z_mid = margin + (layer + 0.5) * c_layer
        for ix in range(nx):
            for iy in range(ny):
                px = margin + (ix + 0.5) * a_hex + iy * a_hex * 0.5
                py = margin + (iy + 0.5) * a_hex * math.sqrt(3) / 2.0
                cx = int(max(1, min(N - 2, px)))
                cy = int(max(1, min(N - 2, py)))
                cz = int(max(1, min(N - 2, z_mid)))
                cell_centers.append((cx, cy, cz))

    return wall_mask, cell_centers


# ==============================================================================
# LATTICE BUILDER DISPATCH
# ==============================================================================

LATTICE_BUILDERS = {
    "BCC":     build_bcc_lattice,
    "FCC":     build_fcc_lattice,
    "HCP":     build_hcp_lattice,
    "Diamond": build_diamond_lattice,
    "A7":      build_a7_lattice,
}


# ==============================================================================
# SPECTRAL ANALYSIS
# ==============================================================================

def compute_fft_spectrum(time_series, dt_sample):
    """Compute FFT of a time series. Returns (frequencies, amplitudes)."""
    n = len(time_series)
    if n < 4:
        return np.array([]), np.array([])
    arr = np.array(time_series, dtype=np.float64)
    # Apply Hanning window to reduce spectral leakage
    window = np.hanning(n)
    arr = arr * window
    spectrum = np.fft.rfft(arr)
    freqs = np.fft.rfftfreq(n, d=dt_sample)
    amps = np.abs(spectrum) * 2.0 / n
    return freqs, amps


def find_peaks(freqs, amps, threshold_frac=0.10):
    """Find spectral peaks above threshold_frac * max amplitude.

    Returns list of (frequency, amplitude) tuples.
    """
    if len(amps) < 3:
        return []
    max_amp = np.max(amps[1:]) if len(amps) > 1 else 0  # skip DC
    if max_amp <= 0:
        return []
    threshold = threshold_frac * max_amp

    peaks = []
    for i in range(1, len(amps) - 1):
        if amps[i] > amps[i-1] and amps[i] > amps[i+1] and amps[i] > threshold:
            peaks.append((float(freqs[i]), float(amps[i])))

    # Sort by amplitude descending
    peaks.sort(key=lambda x: -x[1])
    return peaks


def compute_q_factor(freqs, amps, peak_freq, peak_amp):
    """Estimate Q-factor of a spectral peak (Q = f0 / bandwidth at -3dB)."""
    if peak_amp <= 0 or len(freqs) < 3:
        return 0.0
    half_power = peak_amp / math.sqrt(2)

    # Find -3dB bandwidth
    peak_idx = int(np.argmin(np.abs(freqs - peak_freq)))
    # Search left
    left_idx = peak_idx
    for i in range(peak_idx, 0, -1):
        if amps[i] < half_power:
            left_idx = i
            break
    # Search right
    right_idx = peak_idx
    for i in range(peak_idx, len(amps)):
        if amps[i] < half_power:
            right_idx = i
            break

    if right_idx <= left_idx:
        return 0.0
    bandwidth = freqs[right_idx] - freqs[left_idx]
    if bandwidth <= 0:
        return 0.0
    return peak_freq / bandwidth


def compute_phase_coherence(series_list):
    """Compute average cross-correlation between cell center time series.

    Returns a value between -1 and 1 (1 = perfectly coherent).
    """
    n = len(series_list)
    if n < 2:
        return 1.0

    # Normalize each series
    normalized = []
    for s in series_list:
        arr = np.array(s, dtype=np.float64)
        std = np.std(arr)
        if std > 0:
            normalized.append((arr - np.mean(arr)) / std)
        else:
            normalized.append(np.zeros_like(arr))

    # Average pairwise correlation (sample up to 50 pairs for speed)
    pairs = []
    if n <= 10:
        for i in range(n):
            for j in range(i + 1, n):
                pairs.append((i, j))
    else:
        rng = np.random.RandomState(42)
        for _ in range(50):
            i, j = rng.choice(n, size=2, replace=False)
            pairs.append((int(i), int(j)))

    if not pairs:
        return 0.0

    corrs = []
    for i, j in pairs:
        c = np.corrcoef(normalized[i], normalized[j])[0, 1]
        if np.isfinite(c):
            corrs.append(c)

    return float(np.mean(corrs)) if corrs else 0.0


# ==============================================================================
# LOAD CIPHER V9 DATA
# ==============================================================================

def load_cipher_v9():
    """Load cipher v9 predictions. Returns dict keyed by Z."""
    if not CIPHER_V9_PATH.exists():
        print(f"WARNING: Cipher v9 not found at {CIPHER_V9_PATH}")
        print("  Falling back to default archetype assignments.")
        return None

    with open(CIPHER_V9_PATH) as f:
        data = json.load(f)

    return {entry["Z"]: entry for entry in data}


def get_archetype(Z, cipher_data):
    """Get archetype for element Z from cipher data or fallback."""
    if cipher_data and Z in cipher_data:
        return cipher_data[Z]["final_arch"]

    # Fallback: very crude assignment based on common knowledge
    # Only used if cipher v9 file is missing
    fallback = {
        1: "other", 2: "FCC", 3: "BCC", 4: "HCP", 5: "other",
        6: "Diamond", 7: "other", 8: "other", 9: "other", 10: "FCC",
        11: "BCC", 12: "HCP", 13: "FCC", 14: "Diamond", 15: "other",
        16: "other", 17: "other", 18: "FCC", 19: "BCC", 20: "FCC",
        26: "BCC", 27: "HCP", 28: "FCC", 29: "FCC", 30: "HCP",
        47: "FCC", 79: "FCC",
    }
    return fallback.get(Z, "BCC")


# ==============================================================================
# RUN ONE ELEMENT
# ==============================================================================

def run_element(Z, symbol, archetype, N, steps, cipher_entry):
    """Run full lattice resonance simulation for one element.

    Returns a result dict with the element's resonance fingerprint.
    """
    # Compute lattice constant
    r_atom = atomic_radius_angstrom(Z)
    a_lattice = lattice_constant_from_radius(r_atom, archetype)

    # Physical grid spacing: the lattice patch spans ~3 unit cells
    # Map grid to physical space
    n_cells_approx = 3
    patch_physical_size = n_cells_approx * a_lattice * 2  # extra factor for margins
    dx = patch_physical_size / N

    # Fundamental mode frequency: f = c / (2 * a_lattice)
    f_fundamental = C_LIGHT / (2.0 * a_lattice)

    # Build the FDTD simulation
    sim = EMFDTD3D(N, dx)

    # Build lattice mask
    builder = LATTICE_BUILDERS.get(archetype)
    if builder is None:
        return None  # skip "other" archetype

    wall_mask, cell_centers = builder(N)

    if not cell_centers:
        print(f"    WARNING: No cell centers for Z={Z} ({symbol})")
        return None

    # Apply the wall mask as conductors
    sim.set_conductor(wall_mask)

    n_void_cells = int(np.sum(~wall_mask))
    n_wall_cells = int(np.sum(wall_mask))

    # Injection parameters
    omega = 2 * np.pi * f_fundamental
    t_width = 5.0 / f_fundamental

    # Time series sampling interval
    sample_every = max(1, steps // 500)  # aim for ~500 samples
    dt_sample = sim.dt * sample_every

    # Probe at cell centers (clamp to valid range)
    probe_positions = []
    for (cx, cy, cz) in cell_centers:
        px = max(1, min(N - 2, int(cx)))
        py = max(1, min(N - 2, int(cy)))
        pz = max(1, min(N - 2, int(cz)))
        probe_positions.append((px, py, pz))

    # Probes at entrance face (x = margin) and exit face (x = N - margin)
    margin = N // 8
    face_probes_entrance = []
    face_probes_exit = []
    for fy in range(margin, N - margin, max(1, (N - 2 * margin) // 4)):
        for fz in range(margin, N - margin, max(1, (N - 2 * margin) // 4)):
            face_probes_entrance.append((margin + 2, int(fy), int(fz)))
            face_probes_exit.append((N - margin - 2, int(fy), int(fz)))

    # Time series storage
    cell_series = [[] for _ in probe_positions]
    entrance_series = [[] for _ in face_probes_entrance]
    exit_series = [[] for _ in face_probes_exit]
    source_series = []

    t_start = time_mod.monotonic()

    for step in range(steps):
        t = step * sim.dt

        # Gaussian-enveloped sinusoidal source at entrance face
        envelope = np.exp(-0.5 * ((t - 3 * t_width) / t_width) ** 2)
        source_val = envelope * np.sin(omega * t)
        source_series.append(source_val)

        # Inject across the entrance face (x = margin + 2)
        src_x = margin + 2
        src_y_start = margin + 3
        src_y_end = min(N - margin - 3, src_y_start + 1)
        src_z_start = margin + 3
        src_z_end = min(N - margin - 3, src_z_start + 1)
        for sy in range(src_y_start, max(src_y_end, src_y_start + 1)):
            for sz in range(src_z_start, max(src_z_end, src_z_start + 1)):
                if 0 < src_x < N - 1 and 0 < sy < N - 1 and 0 < sz < N - 1:
                    sim.Ez[src_x, sy, sz] += source_val

        sim.step()

        # Record time series at sample intervals
        if step % sample_every == 0:
            for i, (px, py, pz) in enumerate(probe_positions):
                cell_series[i].append(sim.field_at(px, py, pz))
            for i, (ex, ey, ez) in enumerate(face_probes_entrance):
                entrance_series[i].append(sim.field_at(ex, ey, ez))
            for i, (ex, ey, ez) in enumerate(face_probes_exit):
                exit_series[i].append(sim.field_at(ex, ey, ez))

    elapsed = time_mod.monotonic() - t_start

    # ---- SPECTRAL ANALYSIS ----

    # Aggregate cell center spectra
    all_peaks = []
    all_q_factors = []
    cell_spectra = []  # for phase coherence
    total_spectral_density = 0.0

    for i, series in enumerate(cell_series):
        if len(series) < 10:
            continue
        # Skip initial transient (first 20%)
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

    # Transmission coefficient: exit field energy / source energy
    source_energy = np.sum(np.array(source_series)**2) if source_series else 1.0
    exit_energy = 0.0
    for series in exit_series:
        if series:
            exit_energy += np.sum(np.array(series)**2)
    entrance_energy = 0.0
    for series in entrance_series:
        if series:
            entrance_energy += np.sum(np.array(series)**2)

    transmission = exit_energy / source_energy if source_energy > 0 else 0.0
    reflection = entrance_energy / source_energy if source_energy > 0 else 0.0

    # Phase coherence
    phase_coherence = compute_phase_coherence(cell_spectra)

    # Deduplicate peaks (merge peaks within 5% of each other)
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

    # Mode count (unique peaks above threshold)
    mode_count = len(unique_peaks)

    # Spectral width: frequency range containing 90% of spectral energy
    if unique_peaks:
        peak_freqs_arr = np.array([p[0] for p in unique_peaks])
        spectral_width = float(peak_freqs_arr.max() - peak_freqs_arr.min())
    else:
        spectral_width = 0.0

    # Q-factors for the top peaks
    peak_q_factors = []
    for i, q in enumerate(all_q_factors[:10]):  # top 10
        peak_q_factors.append(round(float(q), 2))

    # Build resonance spectrum (top 20 peaks)
    resonance_spectrum = [
        {"frequency": round(f, 4), "amplitude": round(a, 8)}
        for f, a in unique_peaks[:20]
    ]

    result = {
        "Z": Z,
        "symbol": symbol,
        "archetype": archetype,
        "corrected": cipher_entry.get("corrected", False) if cipher_entry else False,
        "cross_term": cipher_entry.get("cross_term", "N/A") if cipher_entry else "N/A",
        "melt_resist": cipher_entry.get("melt_resist", None) if cipher_entry else None,
        "r_atom_angstrom": round(r_atom, 4),
        "lattice_constant_m": float(f"{a_lattice:.6e}"),
        "f_fundamental_Hz": float(f"{f_fundamental:.6e}"),
        "grid_N": N,
        "steps": steps,
        "n_void_cells": n_void_cells,
        "n_wall_cells": n_wall_cells,
        "n_cell_centers": len(cell_centers),
        "resonance_spectrum": resonance_spectrum,
        "mode_count": mode_count,
        "spectral_width": round(spectral_width, 4),
        "peak_Q_factors": peak_q_factors,
        "transmission_coefficient": round(transmission, 6),
        "reflection_coefficient": round(reflection, 6),
        "phase_coherence": round(phase_coherence, 6),
        "total_spectral_density": round(total_spectral_density, 6),
        "total_energy_final": sim.total_energy(),
        "elapsed_s": round(elapsed, 1),
    }

    return result


# ==============================================================================
# PARSE ELEMENT RANGE
# ==============================================================================

def parse_elements(spec):
    """Parse element specification string.

    Examples:
        "1-118"     -> [1, 2, ..., 118]
        "26,29,79"  -> [26, 29, 79]
        "1-36"      -> [1, 2, ..., 36]
        "1-10,26,29,79" -> [1,2,...,10,26,29,79]
    """
    elements = set()
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-", 1)
            for z in range(int(start), int(end) + 1):
                if 1 <= z <= 118:
                    elements.add(z)
        else:
            z = int(part)
            if 1 <= z <= 118:
                elements.add(z)
    return sorted(elements)


# ==============================================================================
# SUMMARY TABLE
# ==============================================================================

def print_summary_table(results):
    """Print summary table grouped by archetype."""
    print(f"\n{'='*110}")
    print("HPC-033 LATTICE RESONANCE — SUMMARY BY ARCHETYPE")
    print(f"{'='*110}")

    # Group by archetype
    groups = {}
    skipped = []
    for r in results:
        if r is None:
            continue
        arch = r["archetype"]
        if arch not in groups:
            groups[arch] = []
        groups[arch].append(r)

    # Print each archetype group
    for arch in ["BCC", "FCC", "HCP", "Diamond", "A7", "other"]:
        if arch not in groups:
            continue
        elems = groups[arch]
        print(f"\n--- {arch} ({len(elems)} elements) ---")
        print(f"{'Z':>4} {'Sym':>4} {'Modes':>6} {'SpWidth':>12} "
              f"{'Qmax':>8} {'Trans':>8} {'Reflect':>8} "
              f"{'Coherence':>10} {'SpectDens':>12} {'Time':>6}")
        print("-" * 110)

        for r in sorted(elems, key=lambda x: x["Z"]):
            q_max = max(r["peak_Q_factors"]) if r["peak_Q_factors"] else 0
            print(f"{r['Z']:>4} {r['symbol']:>4} {r['mode_count']:>6} "
                  f"{r['spectral_width']:>12.4e} "
                  f"{q_max:>8.2f} "
                  f"{r['transmission_coefficient']:>8.4f} "
                  f"{r['reflection_coefficient']:>8.4f} "
                  f"{r['phase_coherence']:>10.4f} "
                  f"{r['total_spectral_density']:>12.4e} "
                  f"{r['elapsed_s']:>5.1f}s")

    # Cross-archetype comparison
    print(f"\n{'='*110}")
    print("CROSS-ARCHETYPE SUMMARY")
    print(f"{'='*110}")
    print(f"{'Archetype':>10} {'Count':>6} {'AvgModes':>9} {'AvgQmax':>9} "
          f"{'AvgTrans':>9} {'AvgCoher':>9} {'AvgSpDens':>12}")
    print("-" * 75)
    for arch in ["BCC", "FCC", "HCP", "Diamond", "A7"]:
        if arch not in groups:
            continue
        elems = groups[arch]
        avg_modes = np.mean([r["mode_count"] for r in elems])
        avg_q = np.mean([max(r["peak_Q_factors"]) if r["peak_Q_factors"] else 0
                         for r in elems])
        avg_trans = np.mean([r["transmission_coefficient"] for r in elems])
        avg_coher = np.mean([r["phase_coherence"] for r in elems])
        avg_spdens = np.mean([r["total_spectral_density"] for r in elems])
        print(f"{arch:>10} {len(elems):>6} {avg_modes:>9.1f} {avg_q:>9.2f} "
              f"{avg_trans:>9.4f} {avg_coher:>9.4f} {avg_spdens:>12.4e}")


# ==============================================================================
# MAIN
# ==============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="HPC-033: Full Lattice Resonance — All 118 Elements")
    parser.add_argument("--grid", type=int, default=64,
                        help="Grid size N for NxNxN FDTD (default: 64)")
    parser.add_argument("--steps", type=int, default=3000,
                        help="FDTD time steps per element (default: 3000)")
    parser.add_argument("--elements", type=str, default="1-118",
                        help="Element range: '1-118', '26,29,79', '1-36' (default: 1-118)")
    args = parser.parse_args()

    element_list = parse_elements(args.elements)

    print("=" * 80)
    print("HPC-033: FULL LATTICE RESONANCE — ALL ELEMENTS AS RESONANCE CHAMBERS")
    print(f"  Grid: {args.grid}^3 = {args.grid**3:,} cells")
    print(f"  Steps: {args.steps} per element")
    print(f"  Elements: {len(element_list)} ({element_list[0]}-{element_list[-1]})")
    print(f"  Date: {datetime.now(timezone.utc).isoformat()}")
    print(f"  Engine: EMFDTD3D (Yee algorithm, Maxwell's equations)")
    print(f"  Cipher: v9 (CIPHER_V9_SWEEP_2026-04-04.json)")
    print("=" * 80)

    # Load cipher v9 data
    cipher_data = load_cipher_v9()
    if cipher_data:
        print(f"  Loaded cipher v9: {len(cipher_data)} elements")
    else:
        print("  WARNING: Using fallback archetype assignments")

    # Pre-count by archetype
    arch_counts = {}
    for Z in element_list:
        arch = get_archetype(Z, cipher_data)
        arch_counts[arch] = arch_counts.get(arch, 0) + 1
    print(f"\n  Archetype distribution:")
    for arch, count in sorted(arch_counts.items()):
        print(f"    {arch}: {count} elements" +
              (" (SKIP)" if arch == "other" else ""))
    print()

    # Estimate runtime
    lattice_count = sum(v for k, v in arch_counts.items() if k != "other")
    skip_count = arch_counts.get("other", 0)
    est_per_elem = 30 * (args.grid / 64) ** 3 * (args.steps / 3000)
    est_total = lattice_count * est_per_elem
    print(f"  Estimated runtime: {lattice_count} lattice elements x "
          f"~{est_per_elem:.0f}s = ~{est_total/60:.0f} min")
    print(f"  Skipping {skip_count} molecular/other elements")
    print()

    # Run simulations
    results = []
    skipped_elements = []
    total_start = time_mod.monotonic()
    completed = 0

    for idx, Z in enumerate(element_list):
        symbol = ELEMENT_SYMBOLS[Z - 1] if Z <= len(ELEMENT_SYMBOLS) else f"E{Z}"
        archetype = get_archetype(Z, cipher_data)
        cipher_entry = cipher_data.get(Z) if cipher_data else None

        # Skip molecular / "other" elements
        if archetype == "other":
            skipped_result = {
                "Z": Z,
                "symbol": symbol,
                "archetype": "other",
                "status": "SKIPPED_molecular",
                "corrected": cipher_entry.get("corrected", False) if cipher_entry else False,
                "cross_term": cipher_entry.get("cross_term", "N/A") if cipher_entry else "N/A",
                "melt_resist": cipher_entry.get("melt_resist", None) if cipher_entry else None,
                "r_atom_angstrom": round(atomic_radius_angstrom(Z), 4),
                "resonance_spectrum": [],
                "mode_count": "N/A",
                "spectral_width": "N/A",
                "peak_Q_factors": [],
                "transmission_coefficient": "N/A",
                "reflection_coefficient": "N/A",
                "phase_coherence": "N/A",
                "total_spectral_density": "N/A",
            }
            skipped_elements.append(skipped_result)
            print(f"  [{idx+1:>3}/{len(element_list)}] Z={Z:>3} {symbol:>2} "
                  f"({archetype}) — SKIPPED (molecular/other)")
            continue

        print(f"  [{idx+1:>3}/{len(element_list)}] Z={Z:>3} {symbol:>2} "
              f"({archetype}) ...", end="", flush=True)

        try:
            result = run_element(Z, symbol, archetype, args.grid, args.steps,
                                 cipher_entry)
            if result is None:
                print(f" FAILED (no cell centers)")
                skipped_elements.append({
                    "Z": Z, "symbol": symbol, "archetype": archetype,
                    "status": "FAILED_no_cells"
                })
            else:
                results.append(result)
                completed += 1
                elapsed_total = time_mod.monotonic() - total_start
                remaining = (len(element_list) - idx - 1) * (elapsed_total / max(idx + 1, 1))
                print(f" {result['elapsed_s']:.1f}s | modes={result['mode_count']} "
                      f"Q={max(result['peak_Q_factors']) if result['peak_Q_factors'] else 0:.1f} "
                      f"T={result['transmission_coefficient']:.4f} "
                      f"coh={result['phase_coherence']:.3f} "
                      f"| ETA ~{remaining/60:.0f}min")
        except Exception as e:
            print(f" ERROR: {e}")
            traceback.print_exc()
            skipped_elements.append({
                "Z": Z, "symbol": symbol, "archetype": archetype,
                "status": f"ERROR_{type(e).__name__}",
                "error": str(e)
            })
            continue

    total_elapsed = time_mod.monotonic() - total_start

    # Print summary
    print(f"\n{'='*80}")
    print(f"COMPLETED: {completed}/{len(element_list)} elements in "
          f"{total_elapsed/60:.1f} min ({total_elapsed:.0f}s)")
    print(f"SKIPPED: {len(skipped_elements)} elements")
    print(f"{'='*80}")

    if results:
        print_summary_table(results)

    # Save results
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")

    # Main results file
    out_path = RESULTS_DIR / f"hpc033_lattice_resonance_{timestamp}.json"
    output = {
        "test": "HPC-033",
        "description": "Full Lattice Resonance — All Elements as Resonance Chambers",
        "date": datetime.now(timezone.utc).isoformat(),
        "parameters": {
            "grid": args.grid,
            "steps": args.steps,
            "elements_requested": args.elements,
            "elements_run": len(results),
            "elements_skipped": len(skipped_elements),
        },
        "total_elapsed_s": round(total_elapsed, 1),
        "results": results,
        "skipped": skipped_elements,
    }
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"\nResults saved: {out_path}")

    # Also save per-element files for easy lookup
    per_elem_dir = RESULTS_DIR / "per_element"
    per_elem_dir.mkdir(exist_ok=True)
    for r in results:
        elem_path = per_elem_dir / f"Z{r['Z']:03d}_{r['symbol']}.json"
        with open(elem_path, "w") as f:
            json.dump(r, f, indent=2, default=str)

    for r in skipped_elements:
        elem_path = per_elem_dir / f"Z{r['Z']:03d}_{r['symbol']}.json"
        with open(elem_path, "w") as f:
            json.dump(r, f, indent=2, default=str)

    print(f"Per-element files: {per_elem_dir}/")

    # Prediction checks (if enough data)
    if len(results) > 10:
        print(f"\n{'='*80}")
        print("PRE-REGISTERED PREDICTION CHECKS")
        print(f"{'='*80}")

        # P1: Same archetype, different fingerprints
        print("\nP1: WITHIN-ARCHETYPE DIFFERENTIATION")
        for arch in ["BCC", "FCC", "HCP"]:
            arch_results = [r for r in results if r["archetype"] == arch]
            if len(arch_results) >= 2:
                modes = [r["mode_count"] for r in arch_results]
                spdens = [r["total_spectral_density"] for r in arch_results]
                mode_cv = np.std(modes) / np.mean(modes) if np.mean(modes) > 0 else 0
                spdens_cv = np.std(spdens) / np.mean(spdens) if np.mean(spdens) > 0 else 0
                print(f"  {arch}: mode_count CV={mode_cv:.3f}, "
                      f"spectral_density CV={spdens_cv:.3f} "
                      f"({'DIFFERENTIATED' if mode_cv > 0.1 or spdens_cv > 0.1 else 'UNIFORM'})")

        # P4: Melting point correlation
        print("\nP4: SPECTRAL DENSITY vs MELT RESISTANCE")
        for arch in ["BCC", "FCC", "HCP"]:
            arch_results = [r for r in results
                           if r["archetype"] == arch and r.get("melt_resist") is not None]
            if len(arch_results) >= 3:
                melt = [r["melt_resist"] for r in arch_results]
                spdens = [r["total_spectral_density"] for r in arch_results]
                if np.std(melt) > 0 and np.std(spdens) > 0:
                    corr = np.corrcoef(melt, spdens)[0, 1]
                    print(f"  {arch}: r={corr:.3f} (n={len(arch_results)})")

        # P5: Corrected elements show transitional character
        corrected = [r for r in results if r.get("corrected")]
        if corrected:
            print("\nP5: CORRECTED ELEMENTS — TRANSITIONAL CHARACTER")
            for r in corrected:
                print(f"  Z={r['Z']} {r['symbol']} ({r['archetype']}): "
                      f"modes={r['mode_count']}, "
                      f"coherence={r['phase_coherence']:.3f}, "
                      f"Q_max={max(r['peak_Q_factors']) if r['peak_Q_factors'] else 0:.1f}")

    print(f"\nHPC-033 COMPLETE. Output-agnostic. Data shows what it shows.")


if __name__ == "__main__":
    main()
