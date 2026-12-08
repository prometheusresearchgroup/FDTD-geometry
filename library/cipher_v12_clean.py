#!/usr/bin/env python3
"""
CIPHER v12 — CLEAN ENGINE
==========================
Date: 2026-04-09

Pure geometry. No shells. No snap. No eigenvalue correction.
No per-shell modifications. No imposed rules.

The C_potential terrain places atoms. That's it.
The geometry speaks its own language.

Input: atomic mass, number of atoms in cluster
Output: atom positions from the terrain alone

Equations used (and ONLY these):
  1. compton_d(mass) — dimensional depth from mass
  2. ratio_at(d) — spiral ratio from depth
  3. angle_rad(r) — angular spacing from ratio
  4. Progressive filling — each atom deepens the well
  5. topo_factor(d) — pitch scaling (terrain shape, not correction)
"""

import math
import numpy as np
from itertools import combinations


# === CONSTANTS ===
u_mass = 1.661e-27
c_light = 3.0e8
eV_J = 1.602e-19
D_REF = 3.32
BETA_SPREAD = 15.58
D_MIN = 3.25


# === TERRAIN EQUATIONS (the cipher's own language) ===

def compton_d(m):
    """Dimensional depth from mass. The C_potential quadratic."""
    E = m * u_mass * c_light**2 / eV_J
    a, b, cc = 0.1964, 8.0932, -(20.0373 + math.log10(E))
    return (-b + math.sqrt(b**2 - 4*a*cc)) / (2*a)

def ratio_at(d):
    """Spiral ratio from depth. The terrain's internal topology."""
    return 1.3179 * (d ** 0.1868)

def angle_rad(r):
    """Angular spacing from ratio. How the spiral turns."""
    return 2 * math.pi * (1 - 1/r)

def topo_factor(d):
    """Topology factor. The terrain's pitch — NOT a correction,
    just the shape of the landscape at this depth."""
    if d < 3.35: return 1.0
    elif d < 3.50: return 1.0 + 0.5*(d - 3.35)/0.15
    elif d < 3.56: return 1.5 + 0.5*(d - 3.50)/0.06
    else: return 2.0 + 0.5*(d - 3.56)/0.02


# === CLUSTER FILLING — pure terrain ===

def fill_cluster_clean(atom_mass, n_atoms):
    """
    Place atoms on the C_potential terrain. Nothing else.

    Each atom added deepens the cluster well (k * atom_mass).
    The terrain equations determine where it sits.
    No snap. No blend. No correction. Just geometry.
    """
    positions = []
    depths = []

    for k in range(1, n_atoms + 1):
        d = compton_d(k * atom_mass)
        r = ratio_at(d)
        angle = angle_rad(r)
        depths.append(d)

        theta = angle * (k - 1)

        if n_atoms == 1:
            z_frac = 0.0
        elif n_atoms == 2:
            z_frac = 1.0 - 2.0 * (k - 1)
        else:
            z_frac = 1.0 - 2.0 * (k - 1) / (n_atoms - 1)

        frac = (k - 1) / max(n_atoms - 1, 1)
        r_scale = 1.0 - 0.5 * frac
        R = 10.0 * r_scale
        pitch = 0.3 * topo_factor(d)

        z = z_frac * R * pitch
        r_xy = R * math.sqrt(max(0, 1 - z_frac**2))
        positions.append(np.array([r_xy * math.cos(theta),
                                    r_xy * math.sin(theta), z]))

    topo = topo_factor(compton_d(atom_mass))
    return positions, depths, topo


# === MEASUREMENT ===

def measure_bond_angles(positions):
    """Measure all pairwise angles from centroid. Pure geometry."""
    n = len(positions)
    if n < 2:
        return [], 0
    center = np.mean(positions, axis=0)
    angles = []
    for i, j in combinations(range(n), 2):
        v1, v2 = positions[i] - center, positions[j] - center
        n1, n2 = np.linalg.norm(v1), np.linalg.norm(v2)
        if n1 > 0.001 and n2 > 0.001:
            ca = np.dot(v1, v2) / (n1 * n2)
            angles.append(round(math.degrees(math.acos(np.clip(ca, -1, 1))), 1))
    angles.sort()
    return angles, round(np.mean(angles), 1) if angles else 0


# === PITCH ANGLE (reading, not correction) ===

def pitch_angle(d_eff):
    """The element's pitch angle above the 3D floor.
    This is a READING of where it sits in the fan, not a correction."""
    r = ratio_at(d_eff)
    divergence = 360.0 * (1.0 - 1.0 / r)
    A_3D = 360.0 * (1.0 - 1.0 / 1.618034)  # 137.508
    return divergence - A_3D
