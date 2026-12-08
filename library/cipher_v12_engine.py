#!/usr/bin/env python3
"""
CIPHER v12 ENGINE — TRIANGLE REGRESSION MODEL
==============================================
Date: 2026-04-09
Author: Jonathan Shelton (theory), Claude (implementation)

v12 changes ONE thing from v11: per-shell ratio application.

v11: d_eff → r(d_eff) → apply to ALL electrons/atoms uniformly
v12: d_eff → d_shell(n) per shell → r(d_shell(n)) per shell

The nucleus sits at the deepest point (d_eff). Outer shells sit
shallower. The interpolation follows the C_potential curve.

All other equations are IDENTICAL to v11.
"""

import math
import numpy as np
from itertools import combinations

# === CONSTANTS (identical to v11) ===
u_mass = 1.661e-27
c_light = 3.0e8
eV_J = 1.602e-19
D_REF = 3.32
BETA_SPREAD = 15.58
D_MIN = 3.25
PERC_BETA = 0.41
SNAP_TOPO = 1.29
PERCOLATION = 0.29

# === DIMENSIONAL BOUNDARY RATIOS ===
# These are properties of the dimensions themselves
RATIO_3D = (1 + math.sqrt(5)) / 2  # phi = 1.618...
RATIO_4D = 1.707                     # sqrt(2 + phi) ≈ 1.902^0.5... measured

# === SHARED EQUATIONS (identical to v11) ===

def compton_d(m):
    """Compute effective dimensional depth from mass."""
    E = m * u_mass * c_light**2 / eV_J
    a, b, cc = 0.1964, 8.0932, -(20.0373 + math.log10(E))
    return (-b + math.sqrt(b**2 - 4*a*cc)) / (2*a)

def ratio_at(d):
    """v11 ratio function: smooth power-law average."""
    return 1.3179 * (d ** 0.1868)

def angle_rad(r):
    """Angular spacing from ratio."""
    return 2 * math.pi * (1 - 1/r)

def spread_R(d):
    """Exponential |t spread."""
    return math.exp(BETA_SPREAD * (d - D_REF))

def topo_factor(d):
    """Topology factor: dimensional depth classification."""
    if d < 3.35: return 1.0
    elif d < 3.50: return 1.0 + 0.5*(d - 3.35)/0.15
    elif d < 3.56: return 1.5 + 0.5*(d - 3.50)/0.06
    else: return 2.0 + 0.5*(d - 3.56)/0.02

def snap_fraction(topo):
    """Percolation snap: phase transition at threshold."""
    if topo < SNAP_TOPO: return 0.0
    p = min((topo - SNAP_TOPO) / (2.0 - SNAP_TOPO), 1.0)
    return p ** PERC_BETA

def bulge_ramp(frac, fr, cr):
    """Sigmoid ramp through the percolation bulge."""
    s = 8.0
    x = s * (frac - PERCOLATION)
    sig = 1 / (1 + math.exp(-x))
    s0 = 1 / (1 + math.exp(s * PERCOLATION))
    s1 = 1 / (1 + math.exp(-s * (1 - PERCOLATION)))
    return fr + (sig - s0) / (s1 - s0) * (cr - fr)


# =========================================================================
# v12 ADDITION: PER-SHELL RATIO VIA TRIANGLE REGRESSION
# =========================================================================

def shell_depth(d_eff, shell_index, n_shells):
    """
    Compute the local dimensional depth for a specific shell.

    The nucleus sits at d_eff (deepest point of the C_potential well).
    The outermost shell sits shallower, closer to the 3D floor.
    Intermediate shells interpolate along the C_potential curve.

    The interpolation follows the C_potential's shape (quadratic),
    not a linear ramp — this IS the triangle regression curvature.

    shell_index: 0 = outermost, n_shells-1 = innermost (near nucleus)
    """
    if n_shells <= 1:
        return d_eff

    # The depth range: from 3D floor to nucleus depth
    d_floor = D_MIN  # 3.25 — the 3D floor
    d_range = d_eff - d_floor

    if d_range <= 0:
        return d_eff

    # Fractional depth: 0 = outermost (shallowest), 1 = innermost (deepest)
    frac = shell_index / (n_shells - 1) if n_shells > 1 else 1.0

    # The C_potential quadratic: log10(E) = 0.1964*d^2 + 8.0932*d - 20.0373
    # The second derivative (0.3928) gives the curvature.
    # The interpolation follows the quadratic shape, not linear.
    # This means inner shells (higher frac) are pulled MORE toward d_eff
    # than a linear interpolation would give — the triangle regression
    # curvature.

    # Quadratic interpolation: frac^alpha where alpha comes from
    # the C_potential's curvature at this depth
    # For the quadratic 0.1964*d^2, the curvature is constant (0.3928),
    # but the RATIO of curvature to range matters.
    # At the scale of d_range (0 to 0.33), the quadratic acceleration
    # is gentle. We use the natural quadratic shape: frac^2 pulls
    # inner shells deeper faster than linear.

    # Quadratic regression profile (from the C_potential shape)
    d_shell = d_floor + d_range * (frac ** 2)

    return d_shell


def ratio_at_shell(d_eff, shell_index, n_shells):
    """
    v12 per-shell ratio: read the ratio at this shell's local depth.

    This replaces v11's uniform ratio_at(d_eff) for all shells.
    """
    d_local = shell_depth(d_eff, shell_index, n_shells)
    return ratio_at(d_local)


# =========================================================================
# SCALE 2 CLUSTER FILLING — v12 (per-shell ratio)
# =========================================================================

def fill_cluster_v12(atom_mass, n_atoms):
    """
    Fill cluster well using v12 cipher chain.

    IDENTICAL to v11 EXCEPT: the ratio used for each atom's placement
    comes from its local depth on the triangle regression, not the
    global cluster depth.

    In the cluster context, the "shells" are the progressive additions:
    atom 1 = outermost (first placed, shallowest), atom N = innermost
    (last placed, deepest, near the cluster center = "nucleus").
    """
    # f-state: terrain placement with per-atom ratio
    f_positions = []
    depths = []

    for k in range(1, n_atoms + 1):
        d = compton_d(k * atom_mass)
        depths.append(d)

        # v12: per-atom ratio based on position in the cluster
        # Atom k sits at shell position (k-1) out of n_atoms
        # Last atom (k=n_atoms) is deepest; first atom is shallowest
        r = ratio_at_shell(d, k - 1, n_atoms)
        angle = angle_rad(r)

        theta = angle * (k - 1)

        if n_atoms == 1: z_frac = 0.0
        elif n_atoms == 2: z_frac = 1.0 - 2.0*(k-1)
        else: z_frac = 1.0 - 2.0*(k-1)/(n_atoms-1)

        frac = (k-1) / max(n_atoms-1, 1)
        r_scale = 1.0 - 0.5 * frac
        R = 10.0 * r_scale
        pitch = 0.3 * topo_factor(d)

        z = z_frac * R * pitch
        r_xy = R * math.sqrt(max(0, 1 - z_frac**2))
        f_positions.append(np.array([r_xy*math.cos(theta),
                                      r_xy*math.sin(theta), z]))

    # |t-state: uniform placement (golden angle Fibonacci sphere)
    # This is the SPATIAL equilibrium — same as v11
    golden = math.pi * (3.0 - math.sqrt(5.0))
    R_uniform = 10.0
    t_positions = []
    for k in range(n_atoms):
        if n_atoms == 1: z_frac = 0.0
        elif n_atoms == 2: z_frac = 1.0 - 2.0*k
        else: z_frac = 1.0 - 2.0*k/(n_atoms-1)
        phi = golden * k
        r_xy = R_uniform * math.sqrt(max(0, 1 - z_frac**2))
        z = z_frac * R_uniform
        t_positions.append(np.array([r_xy*math.cos(phi), r_xy*math.sin(phi), z]))

    # v12: NO SNAP BLEND.
    # The triangle regression (per-shell ratio) IS the snap mechanism.
    # The geometric pull from the per-shell ratio change creates the
    # dimensional transition naturally. Adding snap on top double-counts.
    #
    # The snap function was a proxy for the geometric mechanism that
    # the triangle regression now provides directly.

    d_atom = compton_d(atom_mass)
    topo = topo_factor(d_atom)
    snap = 0.0  # Recorded for comparison, but NOT applied

    return f_positions, depths, topo, snap


# =========================================================================
# GLOBAL EIGENVALUE RESONANCE (identical to v11)
# =========================================================================

def global_resonance(positions, max_iter=12, base_strength=0.08):
    n = len(positions)
    if n < 3: return positions, 0
    pos = [p.copy() for p in positions]
    for k in range(max_iter):
        sk = base_strength / (1.0 + k/3.0)
        pts = np.array(pos)
        c = np.mean(pts, axis=0)
        I = np.zeros((3, 3))
        for p in (pts - c):
            r2 = np.dot(p, p)
            for a in range(3):
                for b in range(3):
                    I[a,b] += r2*(1 if a == b else 0) - p[a]*p[b]
        ev, ec = np.linalg.eigh(I)
        idx = np.argsort(ev)[::-1]
        ev = ev[idx]; ec = ec[:, idx]
        if ev[0] <= 0: return pos, k+1
        new_pos = []
        for i, p in enumerate(pos):
            v = p - c; tc = np.zeros(3)
            for ax in range(3):
                w = ev[ax] / ev[0]; a_ = ec[:, ax]
                pa = np.dot(v, a_) * a_; pp = v - pa; rp = np.linalg.norm(pp)
                if rp < 1e-10: continue
                if ax == 0: b1, b2 = ec[:,1], ec[:,2]
                elif ax == 1: b1, b2 = ec[:,0], ec[:,2]
                else: b1, b2 = ec[:,0], ec[:,1]
                xl, yl = np.dot(pp, b1), np.dot(pp, b2)
                phi = math.atan2(yl, xl)
                isp = 2*math.pi / n; ip = round(phi/isp) * isp
                dp = ip - phi
                while dp > math.pi: dp -= 2*math.pi
                while dp < -math.pi: dp += 2*math.pi
                npp = rp * (math.cos(phi + sk*w*dp)*b1 + math.sin(phi + sk*w*dp)*b2)
                tc += (npp - pp) / 3.0
            nv = v + tc; rn = np.linalg.norm(nv); ro = np.linalg.norm(v)
            if rn > 1e-10 and ro > 1e-10: nv = nv * (ro/rn)
            new_pos.append(c + nv)
        ms = 0; c2 = np.mean(np.array(new_pos), axis=0)
        for i in range(n):
            vo, vn = pos[i] - c2, new_pos[i] - c2
            n1, n2 = np.linalg.norm(vo), np.linalg.norm(vn)
            if n1 > 1e-6 and n2 > 1e-6:
                ms = max(ms, abs(math.acos(np.clip(np.dot(vo, vn)/(n1*n2), -1, 1))))
        if ms < 1e-4: return new_pos, k+1
        pos = new_pos; positions = [p.copy() for p in pos]
    return pos, max_iter


# =========================================================================
# MEASUREMENT (identical to v11)
# =========================================================================

def measure_bond_angles(positions):
    n = len(positions)
    if n < 2: return [], 0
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


# =========================================================================
# SCALE 1 — ELECTRON STAR MAP (v12)
# =========================================================================

def outer_shell(Z):
    rem = Z
    for i, cap in enumerate([2, 8, 18, 32, 50, 72, 98]):
        if rem <= cap: return i+1, rem
        rem -= cap
    return 7, rem

def place_f_state_v12(Z, mass):
    """Place electrons in f-state with per-shell ratio (v12)."""
    shell_n, ne = outer_shell(Z)
    d = compton_d(mass)
    R = spread_R(d)

    # v12: use per-shell ratio for the outermost shell electrons
    # The shell_n tells us which shell these electrons are in
    # Total shells up to this point
    n_total_shells = shell_n
    # These are outermost shell electrons, so shell_index = n_total_shells - 1
    r = ratio_at_shell(d, n_total_shells - 1, n_total_shells)
    theta_t = angle_rad(r)

    pitch = 0.3 * topo_factor(d)
    positions = []
    for i in range(ne):
        ang = theta_t * i
        if ne == 1: zf = 0.0
        elif ne == 2: zf = 1.0 - 2.0*i
        else: zf = 1.0 - 2.0*i/(ne-1)
        z = zf * R * pitch
        r_xy = R * math.sqrt(max(0, 1 - zf**2))
        positions.append(np.array([r_xy*math.cos(ang), r_xy*math.sin(ang), z]))

    centroid = np.mean(np.array(positions), axis=0) if positions else np.zeros(3)
    nucleus = centroid - np.array([0, 0, (d - D_MIN) * R * 0.5])
    return positions + [nucleus], ne, d, R

def place_t_state(ne, R, d):
    """Place electrons in |t-state (spatial equilibrium). Identical to v11."""
    n_total = ne + 1
    golden = math.pi * (3.0 - math.sqrt(5.0))
    positions = []
    for i in range(n_total):
        if n_total == 1: zf = 0.0
        elif n_total == 2: zf = 1.0 - 2.0*i
        else: zf = 1.0 - 2.0*i/(n_total-1)
        phi = golden * i
        r_xy = R * math.sqrt(max(0, 1 - zf**2))
        z = zf * R
        positions.append(np.array([r_xy*math.cos(phi), r_xy*math.sin(phi), z]))
    return positions

def v12_full_chain(Z, mass):
    """Full v12 chain: f-state + |t-state + snap + resonance."""
    f_pos, ne, d, R = place_f_state_v12(Z, mass)
    t_pos = place_t_state(ne, R, d)
    topo = topo_factor(d)
    snap = snap_fraction(topo)
    n = min(len(f_pos), len(t_pos))
    blended = [f_pos[i] + snap*(t_pos[i] - f_pos[i]) for i in range(n)]
    final, niter = global_resonance(blended)
    return final, ne, d, R, topo, snap, niter
