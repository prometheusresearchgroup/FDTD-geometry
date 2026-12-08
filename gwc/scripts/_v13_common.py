"""
Shared helpers for v13 cipher-native rendering refactor (2026-05-19).

Provides:
  * dark-library theme tokens (LIBRARY / TYPO / SUBSHELL_COLORS / HARMONIC_COLORS)
  * matplotlib rcParams init via apply_library_theme()
  * cipher v13 representation derivation from per-element summary.json:
      load_element_v13(Z) -> ElementV13 dataclass with
         K_ladder_position, R_bicone, n_fold_ring, vertex_indices,
         K_drive_set, Q_curvature_class
  * polyhedral catalog (canonical_pts, polyhedron_edges)
  * R_bicone proxy choice locked at top of this module per R2 lesson

R_bicone PROXY CHOICE (LOCKED 2026-05-19):
==========================================
We use `cipher_aufbau_step_in_block` -- the ordinal position of the element
within its currently-filling Aufbau block (lanthanides Ce..Lu = 1..14, etc.).
Rationale:
  - R2 (finding 98) demonstrated that `n_outer` is degenerate across the
    lanthanide series (Z=58..70 all have n_outer=6), so it cannot resolve
    the canonical lanthanide-contraction test case.
  - `cipher_aufbau_step_in_block` is cipher-derivable (Aufbau sequence is
    already in the cipher rendering surface) -- not a Pauli quantum number.
  - It gives 14 distinct rungs across Ce..Lu, capturing within-block radial
    progression.
Tagged v13-CANDIDATE-PROXY. Not validated; rendering use only, not for
falsifier scoring.

Discipline anchors:
  [[feedback_cipher_no_corrections]] -- rendering is descriptive, no overrides
  [[feedback_cipher_native_vocabulary_no_pauli_imports]] -- every field is
      cipher-derivable from the K-nacci ladder + n-fold rings + polyhedral
      catalog. Pauli-derived `n_outer` retained only as a calibration scale,
      never as a v13 representation field.
  [[feedback_intellectual_honesty_first]] -- descriptive geometry, not
      predictive validation.

Peer-reviewed visual styling references (R1b acoustic-levitation survey):
  - Saenz 2018/2021 hydrodynamic spin lattices (multi-droplet at one scale)
  - Cristea-Platon 2021 Bohr-Sommerfeld droplet quantization (discrete orbits)
  - Yang 2022 HANDS harmonic acoustics (Fourier-synthesized scale ladder)
  - Sun 2024 HOT-mode concentric cavities (n-fold azimuthal at radial shell)
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
from scipy.spatial import ConvexHull  # noqa: F401  used by polyhedron_edges


# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parents[1]
ELEMENTS_ROOT = REPO_ROOT / "analyses" / "elements"
OVERVIEW_ROOT = ELEMENTS_ROOT / "_v13_overview"


# ---------------------------------------------------------------------------
# Library theme tokens (match websites/prometheusresearch.tech/geometric-library)
# ---------------------------------------------------------------------------

LIBRARY = {
    "bg":            "#0a0a0a",
    "bg_card":       "#141414",
    "bg_surface":    "#111111",
    "border":        "#222222",
    "border_light":  "#333333",
    "text":          "#e8e8e8",
    "text_dim":      "#999999",
    "text_muted":    "#666666",
    "accent":        "#C41E3A",
    "accent_light":  "#E8384F",
    "blue":          "#2c5f7c",
    "blue_light":    "#3a7fa0",
    "gold":          "#c9a84c",
    "green":         "#3a8a5c",
    "purple":        "#7c5cbf",
}

SUBSHELL_COLORS = {
    "s": LIBRARY["blue"],
    "p": LIBRARY["green"],
    "d": LIBRARY["gold"],
    "f": LIBRARY["purple"],
}

HARMONIC_COLORS = {
    2:  LIBRARY["blue"],
    3:  LIBRARY["green"],
    5:  LIBRARY["gold"],
    7:  LIBRARY["purple"],
    11: LIBRARY["text_muted"],
    13: LIBRARY["accent"],
}

TYPO = {
    "primary":   LIBRARY["text"],
    "secondary": LIBRARY["text_dim"],
    "muted":     LIBRARY["text_muted"],
    "accent":    LIBRARY["accent"],
}

NUCLEUS_COLOR = LIBRARY["accent"]
MAGIC_COLOR = LIBRARY["accent"]


def apply_library_theme():
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica Neue", "Helvetica", "DejaVu Sans", "Arial"],
        "font.size": 9.5,
        "axes.labelsize": 10,
        "axes.titlesize": 11,
        "axes.titleweight": "normal",
        "axes.titlecolor": LIBRARY["text"],
        "axes.labelcolor": LIBRARY["text_dim"],
        "figure.titlesize": 13,
        "figure.titleweight": "bold",
        "figure.facecolor": LIBRARY["bg"],
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.facecolor": LIBRARY["bg"],
        "savefig.pad_inches": 0.15,
        "axes.facecolor": LIBRARY["bg"],
        "axes.edgecolor": LIBRARY["border_light"],
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": True,
        "axes.spines.bottom": True,
        "xtick.color": LIBRARY["text_dim"],
        "ytick.color": LIBRARY["text_dim"],
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "text.color": LIBRARY["text"],
        "grid.color": LIBRARY["border"],
    })


# ---------------------------------------------------------------------------
# Cipher vocabulary + K-nacci ladder
# ---------------------------------------------------------------------------

CIPHER_VOCABULARY = [2, 3, 5, 7, 11, 13]
NUCLEAR_MAGIC_NUMBERS = [2, 8, 20, 28, 50, 82, 126]

# K-nacci ladder for the radial-scale axis. K=2 Fibonacci-form.
# Used at categorical level to map to Pauli principal-quantum-number-like
# aggregates, but derived independently per [[project_chebyshev_knacci_recurrence_bridge]].
K_NACCI_LADDER = [2, 3, 5, 8, 13, 21, 34]

# Subshell -> cipher harmonic n-fold ring (cipher-native vocabulary)
# Empirical anchor: 71.9% exact match on full 118-element sweep
# (per project_cipher_v9_results).
SUBSHELL_HARMONIC = {
    "s": [2],
    "p": [2, 3],
    "d": [5],
    "f": [7],
}

# Subshell -> dominant ring symmetry for vertex_index assignment.
# Subshell capacity decomposition is the cipher-native polyhedral assignment:
#   s (2 e-) -> dipole/antipode pair  -> ring N=2
#   p (6 e-) -> octahedron            -> ring N=6 (= 2x3)
#   d (10 e-) -> pentagonal antiprism -> ring N=10 (= 2x5)
#   f (14 e-) -> tetradecahedron      -> ring N=14 (= 2x7)
SUBSHELL_POLYHEDRON_N = {"s": 2, "p": 6, "d": 10, "f": 14}


# ---------------------------------------------------------------------------
# Aufbau ordering for cipher_aufbau_step_in_block (R_bicone proxy)
# ---------------------------------------------------------------------------

# Madelung filling order (n+l, then n).  Independently derivable from cipher's
# Aufbau-rendering output; we treat this here as a cipher-native operational
# ordering, NOT as a Pauli-quantum-number import.
MADELUNG_ORDER = [
    "1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p", "5s", "4d", "5p",
    "6s", "4f", "5d", "6p", "7s", "5f", "6d", "7p", "8s",
]


# ---------------------------------------------------------------------------
# Geometry helpers
# ---------------------------------------------------------------------------

PHI = (1 + math.sqrt(5)) / 2


def fibonacci_sphere_pts(n: int, r: float = 1.0) -> np.ndarray:
    indices = np.arange(0, n, dtype=float) + 0.5
    phi_arr = np.arccos(1 - 2 * indices / n)
    theta = math.pi * (1 + math.sqrt(5)) * indices
    x = np.cos(theta) * np.sin(phi_arr)
    y = np.sin(theta) * np.sin(phi_arr)
    z = np.cos(phi_arr)
    return r * np.column_stack([x, y, z])


def _bicone_halved_bipyramid(half_count: int, r: float = 1.0,
                              h: float = 0.5) -> np.ndarray:
    """Bicone-halved placement: regular k-gon above + k-gon below (rotated by
    π/k for max separation) + 1 vertex on equator.  Total = 2k+1 vertices.

    For prime n = 2ℓ+1 cipher placements where standard catalog has no
    regular polyhedron.  Honors the bicone hemisphere split derived in
    [[cipher-vocabulary-from-spherical-harmonic-primes]] + user 2026-05-20
    "both readings interlock" insight.

    Args:
        half_count: k = number of vertices per hemisphere ring
        r: sphere radius
        h: hemisphere z-offset on unit sphere (rings at z = ±h)

    Returns:
        ndarray (2*k + 1, 3) of vertex positions.
    """
    z_upper = h
    z_lower = -h
    radius_xy = math.sqrt(max(0.0, 1.0 - h ** 2))
    pts = []
    # Upper k-gon
    for i in range(half_count):
        theta = 2 * math.pi * i / half_count
        pts.append([radius_xy * math.cos(theta),
                    radius_xy * math.sin(theta),
                    z_upper])
    # Lower k-gon, rotated by π/k for max angular separation
    rotation = math.pi / half_count
    for i in range(half_count):
        theta = 2 * math.pi * i / half_count + rotation
        pts.append([radius_xy * math.cos(theta),
                    radius_xy * math.sin(theta),
                    z_lower])
    # Equator electron at azimuth π/(2k) (between rings to maximize separation)
    eq_theta = math.pi / (2 * half_count) if half_count > 0 else 0.0
    pts.append([math.cos(eq_theta), math.sin(eq_theta), 0.0])
    return r * np.array(pts, dtype=float)


def _bicone_halved_antiprism(half_count: int, r: float = 1.0,
                              h: float = 0.5) -> np.ndarray:
    """Bicone-halved full-shell placement: regular k-gon above + k-gon below
    (rotated by π/k).  No equator vertex.  Total = 2k vertices.

    For full-shell capacity n = 2(2ℓ+1) where standard catalog uses Fibonacci.
    The hemisphere split is cleanly even (k above + k below).
    """
    z_upper = h
    z_lower = -h
    radius_xy = math.sqrt(max(0.0, 1.0 - h ** 2))
    pts = []
    for i in range(half_count):
        theta = 2 * math.pi * i / half_count
        pts.append([radius_xy * math.cos(theta),
                    radius_xy * math.sin(theta),
                    z_upper])
    rotation = math.pi / half_count
    for i in range(half_count):
        theta = 2 * math.pi * i / half_count + rotation
        pts.append([radius_xy * math.cos(theta),
                    radius_xy * math.sin(theta),
                    z_lower])
    return r * np.array(pts, dtype=float)


def canonical_pts(n: int, r: float = 1.0) -> np.ndarray:
    """Cipher polyhedral catalog with bicone-halved placements for prime
    2ℓ+1 cases (PATCHED 2026-05-20 per [[cipher-vocabulary-from-spherical-harmonic-primes]]
    + user "both readings interlock" insight).

    Cases:
      n=1: single point at origin
      n=2: antipodal pair (s shell, ℓ=0, doubled by spin)
      n=3: triangle on equator (p half-shell, 2ℓ+1=3 → 1+1+1 collapsed to ring)
      n=4: tetrahedron (regular Platonic; even count)
      n=5: bicone bipyramid 2+2+1 (d half-shell, 2ℓ+1=5 prime)
      n=6: octahedron — equivalent to trigonal antiprism 3+3 (full p shell)
      n=7: bicone bipyramid 3+3+1 (f half-shell, 2ℓ+1=7 prime)
      n=8: cube (regular; full s+p hybrid case)
      n=10: pentagonal antiprism 5+5 (full d shell, 2·5)
      n=11: bicone bipyramid 5+5+1 (h half-shell, 2ℓ+1=11 prime)
      n=12: icosahedron (regular Platonic; 6+6 with golden-ratio antiprism)
      n=13: bicone bipyramid 6+6+1 (i half-shell, 2ℓ+1=13 prime)
      n=14: heptagonal antiprism 7+7 (full f shell, 2·7)
      other: Fibonacci spiral fallback
    """
    if n <= 0:
        return np.empty((0, 3))
    if n == 1:
        return np.array([[0.0, 0.0, 0.0]])
    if n == 2:
        return np.array([[0, 0, r], [0, 0, -r]], dtype=float)
    if n == 3:
        th = np.linspace(0, 2 * math.pi, 3, endpoint=False) + math.pi / 2
        return np.column_stack([r * np.cos(th), r * np.sin(th), np.zeros(3)])
    if n == 4:  # tetrahedron
        a = 1.0 / math.sqrt(3)
        return r * np.array([[a, a, a], [a, -a, -a], [-a, a, -a], [-a, -a, a]])
    if n == 5:  # PATCH 2026-05-20: bicone-halved bipyramid 2+2+1
        return _bicone_halved_bipyramid(2, r=r, h=0.5)
    if n == 6:  # octahedron (= trigonal antiprism in bicone-halved view)
        return r * np.array([
            [1, 0, 0], [-1, 0, 0],
            [0, 1, 0], [0, -1, 0],
            [0, 0, 1], [0, 0, -1],
        ], dtype=float)
    if n == 7:  # PATCH 2026-05-20: bicone-halved bipyramid 3+3+1
        return _bicone_halved_bipyramid(3, r=r, h=0.5)
    if n == 8:  # cube
        a = 1.0 / math.sqrt(3)
        return r * np.array([
            [a, a, a], [a, a, -a], [a, -a, a], [a, -a, -a],
            [-a, a, a], [-a, a, -a], [-a, -a, a], [-a, -a, -a],
        ])
    if n == 10:  # PATCH 2026-05-20: pentagonal antiprism 5+5 (full d shell)
        return _bicone_halved_antiprism(5, r=r, h=0.5)
    if n == 11:  # PATCH 2026-05-20: bicone-halved bipyramid 5+5+1
        return _bicone_halved_bipyramid(5, r=r, h=0.5)
    if n == 12:  # icosahedron
        g = PHI
        raw = np.array([
            [0, 1, g], [0, -1, g], [0, 1, -g], [0, -1, -g],
            [1, g, 0], [-1, g, 0], [1, -g, 0], [-1, -g, 0],
            [g, 0, 1], [g, 0, -1], [-g, 0, 1], [-g, 0, -1],
        ], dtype=float)
        return r * raw / np.linalg.norm(raw[0])
    if n == 13:  # PATCH 2026-05-20: bicone-halved bipyramid 6+6+1
        return _bicone_halved_bipyramid(6, r=r, h=0.5)
    if n == 14:  # PATCH 2026-05-20: heptagonal antiprism 7+7 (full f shell)
        return _bicone_halved_antiprism(7, r=r, h=0.5)
    return fibonacci_sphere_pts(n, r)


def canonical_pts_regular(n: int, r: float = 1.0) -> np.ndarray:
    """Regular n-gon on equator placement -- companion to canonical_pts(n).

    For cipher vocabulary primes n in {5, 7, 11, 13} where canonical_pts(n)
    historically fell back to Fibonacci-spiral (no Platonic polyhedron with
    that vertex count), this companion returns n points equispaced on the
    unit-sphere equator.  Matches the real cymatic l-mode sectoral spherical
    harmonic Y_n^n nodal structure (regular n-gon on equator).

    Per the pre-simulator-build audit 2026-05-20: the Fibonacci-spiral fallback
    in canonical_pts(n) was a silent forcing error that contaminated findings
    76, 102, possibly 80.  canonical_pts has since been patched to use
    bicone-halved bipyramid for 2(l+1)=5,7,11,13; this regular-n-gon companion
    is the corrected default for cipher's vocabulary primes when tested against
    *cymatic* (planar surface-wave) substrates -- e.g. Chladni plates, Faraday
    quasipatterns, Lissajous figures -- where the experimental observable IS
    the equator-projected nodal polygon, not a polyhedral placement.

    Use this function when:
      - the substrate is a 2D vibrating plate or surface (Chladni, Faraday)
      - the cipher vocabulary integer n is being scored against an
        experimentally measured l-mode sectoral nodal polygon
      - the test is F-CYM-1 (Chladni n-gon falsifier) or its descendants

    Use canonical_pts(n) instead when:
      - the substrate is 3D (closed cavity, atomic d-orbital, polyhedral
        molecule)
      - the bicone-halved hemisphere placement is the load-bearing geometry

    Args:
        n: number of equator points
        r: equator radius (unit sphere by default)

    Returns:
        ndarray of shape (n, 3); each row is a point at (r*cos(theta),
        r*sin(theta), 0) for theta in [0, 2*pi) evenly sampled.

    Audit reference:
        external_research/complete_analysis_report_pre_simulator_build_2026-05-20.md (Section 2.2)
        external_research/test_reversals_master_catalog_2026-05-20.md (Section 4)
        external_research/rerun_A_master_provenance_canonical_pts_2026-05-20.md
    """
    if n <= 0:
        return np.empty((0, 3))
    angles = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.stack([r * np.cos(angles), r * np.sin(angles), np.zeros(n)], axis=1)


# ---------------------------------------------------------------------------
# Toroidal cipher placement (companion to canonical_pts)
# ---------------------------------------------------------------------------
# Origin: user 2026-05-20 — "the biconal perspective collapses inward".  The
# bicone has cross-section narrowing to a point at the nucleus, recapitulating
# the orbit-decay pathology.  Torus has constant cross-section and a central
# hole (absence, not pinch).  Nucleus sits in the hole.  Cipher's 2(2ℓ+1)
# decomposes naturally onto torus's two axes (poloidal × toroidal).
#
# See [[c-potential-bandwidth-vs-metric]] for the structural framing.

# Capacity → angular quantum number ℓ map used by the toroidal placement.
_FULL_SHELL_ELL = {2: 0, 6: 1, 10: 2, 14: 3, 18: 4, 22: 5}
_HALF_SHELL_ELL = {3: 1, 5: 2, 7: 3, 9: 4, 11: 5, 13: 6}  # 2ℓ+1


def _torus_point(u: float, v: float, R: float, r: float) -> list:
    """Point on torus surface at toroidal angle u, poloidal angle v.

    u: angle around the big circle (toroidal axis, "long way around").
    v: angle around the tube cross-section (poloidal axis, "short way").
    R: major radius (big-circle radius).
    r: minor radius (tube radius).
    """
    return [
        (R + r * math.cos(v)) * math.cos(u),
        (R + r * math.cos(v)) * math.sin(u),
        r * math.sin(v),
    ]


def canonical_pts_toroidal(n: int, R_major: float = 1.0,
                            r_minor: float = 0.35) -> np.ndarray:
    """Toroidal cipher placement — companion to canonical_pts().

    The torus has two natural angular axes:
      - **toroidal angle u** (around big circle): carries the 2ℓ+1 angular
        degeneracy of spherical-harmonic substrate.
      - **poloidal angle v** (around tube cross-section): carries the spin
        doubling (2 electrons per orbital site).

    Capacity 2(2ℓ+1) factors cleanly: (2ℓ+1) toroidal slices × 2 poloidal
    positions per slice.  Nucleus sits at origin (inside the central hole),
    surrounded by the electron-peak ring.  No coordinate singularity, no
    inward-collapse direction.

    Fill order: paired (cipher-native) — fill v=top, v=bottom at each
    toroidal slot before moving on.  This is opposite Hund's rule.  Per
    [[feedback_cipher_no_corrections]], honor cipher's native reading rather
    than imposing standard-model orbital-fill conventions.

    Cases:
      n=1: single peak at outer-top of torus (u=0, v=π/2)
      n=2: poloidal pair at one toroidal slice (s-shell)
      n=3,5,7,9,11,13: prime 2ℓ+1 → single toroidal ring at outer equator
      n=4: 2 toroidal × 2 poloidal (partial p-shell, paired)
      n=6,10,14,18: full shells 2(2ℓ+1) → toroidal-antiprism grid
      other: fill 2(2ℓ+1) capacity from smallest enclosing shell, in order
    """
    if n <= 0:
        return np.empty((0, 3))

    if n == 1:
        return np.array([_torus_point(0.0, math.pi / 2, R_major, r_minor)])

    # Half-shell primes: single toroidal ring at outer equator (v=0).
    if n in _HALF_SHELL_ELL:
        pts = []
        for k in range(n):
            u = 2 * math.pi * k / n
            pts.append(_torus_point(u, 0.0, R_major, r_minor))
        return np.array(pts)

    # Full shells: (2ℓ+1) toroidal × 2 poloidal, paired fill.
    if n in _FULL_SHELL_ELL:
        ell = _FULL_SHELL_ELL[n]
        n_toroidal = max(1, 2 * ell + 1)
        pts = []
        for k in range(n_toroidal):
            u = 2 * math.pi * k / n_toroidal
            for vk in range(2):
                v = math.pi / 2 + vk * math.pi  # top, bottom
                pts.append(_torus_point(u, v, R_major, r_minor))
        return np.array(pts)

    # In-between occupancy: pick the smallest shell capacity 2(2ℓ+1) >= n
    # and fill in paired order.
    for ell in range(20):
        cap = 2 * (2 * ell + 1)
        if cap >= n:
            n_toroidal = 2 * ell + 1
            pts = []
            count = 0
            for k in range(n_toroidal):
                u = 2 * math.pi * k / n_toroidal
                for vk in range(2):
                    v = math.pi / 2 + vk * math.pi
                    pts.append(_torus_point(u, v, R_major, r_minor))
                    count += 1
                    if count >= n:
                        return np.array(pts)
            return np.array(pts)

    return np.empty((0, 3))


# ---------------------------------------------------------------------------
# Spindle-of-revolution cipher placement (poloidal-banded companion)
# ---------------------------------------------------------------------------
# Origin: user 2026-05-20 — "move the apexes together creating a different
# spatial configuration without losing the C_potential structural arrangement"
# + clarifications: inward fold to a point (no hole, just a central point);
# inner cusp angle matches bicone's cone angle; top half mirrors bottom.
#
# Topology: SPINDLE (genus 0, closed surface), NOT a true torus.  Two cusps:
# inner at origin (single point on rotation axis), outer at the equator ring.
# Cross-section in any meridional plane is a rhombus with vertices at the
# two cusps and at top/bottom intermediate positions.
#
# Mapping: bicone electron at unit-sphere (theta, phi) →
#   u = phi (toroidal angle preserved)
#   v = sin(theta) ∈ [0, 1]: distance along meridional cross-section
#       from inner cusp (v=0, at poles) to outer cusp (v=1, at equator)
#   sign(z) preserved (top half ↔ +z, bottom half ↔ -z)
#
# Per [[c-potential-bandwidth-vs-metric]] dual-rendering discipline.


def _spindle_position(v: float, R_outer: float, alpha_rad: float):
    """Position on meridional cross-section at parameter v ∈ [0, 1].

    v=0 → inner cusp at origin
    v=0.5 → top intermediate (r=R_outer/2, z=H_max)
    v=1 → outer cusp at equator (r=R_outer, z=0)

    H_max = (R_outer/2) · tan(alpha) so inner cusp opening angle = 2·alpha.
    """
    H_max = (R_outer / 2.0) * math.tan(alpha_rad)
    if v <= 0.5:
        t = v / 0.5
        r = t * (R_outer / 2.0)
        z = t * H_max
    else:
        t = (v - 0.5) / 0.5
        r = (R_outer / 2.0) + t * (R_outer / 2.0)
        z = H_max - t * H_max
    return r, z


def canonical_pts_spindle(n: int, R_outer: float = 1.0,
                           alpha_deg: float = 60.0) -> np.ndarray:
    """Spindle-of-revolution cipher placement — poloidal-banded companion.

    Topology: closed genus-0 surface with two cusps.
      - Inner cusp: single point at origin (rotation axis intersection).
        Cusp opening angle = 2·alpha_deg (matches bicone cone apex angle).
      - Outer cusp: ring at z=0, radius R_outer (equator).

    Per user 2026-05-20: "move the apexes together creating a different
    spatial configuration without losing the C_potential structural
    arrangement."  Top half mirrors bottom; inner cusp encodes the conical
    geometric angle.

    Default alpha=60° matches bicone-halved bipyramid slant from z-axis
    on unit sphere with hemisphere offset h=0.5 (arctan(sqrt(3)/1) = 60°).
    """
    if n <= 0:
        return np.empty((0, 3))
    alpha_rad = math.radians(alpha_deg)

    bicone_pts = canonical_pts(n, r=1.0)
    if len(bicone_pts) == 0:
        return np.empty((0, 3))

    spindle_pts = []
    for pt in bicone_pts:
        x, y, z = float(pt[0]), float(pt[1]), float(pt[2])
        norm = math.sqrt(x * x + y * y + z * z)
        if norm < 1e-9:
            # Bicone n=1 pathology (returns origin) → inner cusp (also origin)
            spindle_pts.append([0.0, 0.0, 0.0])
            continue
        theta = math.acos(max(-1.0, min(1.0, z / norm)))
        phi = math.atan2(y, x)
        v = math.sin(theta)
        r, z_meridional = _spindle_position(v, R_outer, alpha_rad)
        z_sign = 1.0 if z >= 0 else -1.0
        spindle_pts.append([r * math.cos(phi),
                            r * math.sin(phi),
                            z_sign * z_meridional])
    return np.array(spindle_pts)


def spindle_surface_mesh(R_outer: float = 1.0, alpha_deg: float = 60.0,
                          n_u: int = 60, n_v: int = 30):
    """Return X, Y, Z meshgrids for rendering the spindle surface."""
    alpha_rad = math.radians(alpha_deg)
    u_vals = np.linspace(0, 2 * math.pi, n_u)
    v_vals = np.linspace(0, 1, n_v)
    full_v = np.concatenate([v_vals, v_vals[::-1]])
    full_z_sign = np.concatenate([np.ones(n_v), -np.ones(n_v)])
    n_full = len(full_v)
    U_grid = np.zeros((n_u, n_full), dtype=float)
    R_grid = np.zeros((n_u, n_full), dtype=float)
    Z_grid = np.zeros((n_u, n_full), dtype=float)
    for i, u in enumerate(u_vals):
        for j in range(n_full):
            r, z = _spindle_position(full_v[j], R_outer, alpha_rad)
            U_grid[i, j] = u
            R_grid[i, j] = r
            Z_grid[i, j] = z * full_z_sign[j]
    X = R_grid * np.cos(U_grid)
    Y = R_grid * np.sin(U_grid)
    return X, Y, Z_grid


def ring_pts_2d(n: int, r: float = 1.0, phase: float = 0.0) -> np.ndarray:
    """N points evenly distributed on a 2D ring radius r."""
    th = np.linspace(0, 2 * math.pi, n, endpoint=False) + phase
    return np.column_stack([r * np.cos(th), r * np.sin(th)])


def polyhedron_edges(points: np.ndarray):
    if len(points) < 2:
        return []
    if len(points) < 4:
        return [(i, j) for i in range(len(points)) for j in range(i + 1, len(points))]
    try:
        hull = ConvexHull(points)
        edges = set()
        for s in hull.simplices:
            for i in range(3):
                a, b = sorted((s[i], s[(i + 1) % 3]))
                edges.add((a, b))
        return list(edges)
    except Exception:
        return [(i, j) for i in range(len(points)) for j in range(i + 1, len(points))]


# ---------------------------------------------------------------------------
# v13 element representation
# ---------------------------------------------------------------------------

@dataclass
class V13Shell:
    """One filled subshell promoted into cipher v13 representation."""
    subshell: str              # "1s", "2p", "4f", ...
    n_pauli: int               # principal quantum number (Pauli; calibration only)
    block: str                 # "s" / "p" / "d" / "f"
    occupancy: int
    capacity: int
    aufbau_index: int          # 0-based position in Madelung order

    # cipher v13 representation fields:
    K_ladder_position: int     # rung index into K_NACCI_LADDER[K_ladder_position]
    R_bicone: float            # radial position in C_potential (proxy = cipher_aufbau_step_in_block)
    n_fold_ring: list[int]     # cipher harmonic n-fold ring(s) at this shell
    polyhedron_N: int          # vertex count for vertex_index assignment
    vertex_count: int          # = min(occupancy, polyhedron_N) -- electrons actually present
    K_drive_set: list[int]     # admissible drive harmonics (cipher's K-nacci ladder restriction)
    Q_curvature_class: str     # qualitative curvature class (low/mid/high)


@dataclass
class ElementV13:
    Z: int
    symbol: str
    name: str
    period: int
    block: str
    cipher_harmonics_union: list[int]
    nearest_magic: int
    distance_to_magic: int
    shells: list[V13Shell] = field(default_factory=list)
    folder: Path = field(default_factory=Path)

    @property
    def outermost(self) -> V13Shell:
        return self.shells[-1]

    @property
    def filling_shell(self) -> V13Shell:
        """The shell currently being filled, by IUPAC block of the element.

        For lanthanides (57-71), this is the 4f shell (even though 5d/6s also occupied).
        For actinides (89-103), this is the 5f shell.
        For other elements, this is the outermost-Aufbau shell whose block
        matches the element's block.  Falls back to outermost if no match.
        """
        # Lanthanide / actinide explicit: use 4f / 5f.
        if 57 <= self.Z <= 71:
            for sh in self.shells:
                if sh.subshell == "4f":
                    return sh
        if 89 <= self.Z <= 103:
            for sh in self.shells:
                if sh.subshell == "5f":
                    return sh
        # Otherwise: last shell whose block matches the element's block.
        for sh in reversed(self.shells):
            if sh.block == self.block:
                return sh
        return self.outermost

    @property
    def block_step_index(self) -> int:
        """cipher_aufbau_step_in_block for the currently-filling block.

        For Ce..Lu (4f filling), returns 1..14.
        For Ti..Zn (3d filling), returns 1..10.
        For Li..Ne (2p filling), returns 1..6, etc.

        This is the R_bicone proxy locked at top of module per R2 lesson.
        """
        sh = self.filling_shell
        return min(sh.occupancy, sh.capacity)

    @property
    def block_fill_fraction(self) -> float:
        """Filled-subshell-fraction for the currently-filling block (descriptive)."""
        sh = self.filling_shell
        if sh.capacity <= 0:
            return 0.0
        return sh.occupancy / sh.capacity


def _parse_subshell_label(label: str) -> tuple[int, str]:
    # e.g. "4f" -> (4, "f")
    return int(label[:-1]), label[-1]


def _aufbau_index_of(label: str) -> int:
    try:
        return MADELUNG_ORDER.index(label)
    except ValueError:
        # extrapolate: order by (n+l, n)
        n, l = _parse_subshell_label(label)
        l_idx = {"s": 0, "p": 1, "d": 2, "f": 3}[l]
        return 1000 * (n + l_idx) + n  # large fallback


def _curvature_class_for(block: str) -> str:
    """Cipher-native Q_curvature_class (descriptive: low/mid/high).

    Cipher framing: outer-shell radial-extent correlates with bicone
    curvature gradient.  s/p blocks = low curvature (compact bicone segment),
    d block = mid, f block = high (sharply contracted lanthanide cone).
    """
    return {"s": "low", "p": "low", "d": "mid", "f": "high"}[block]


def _build_shell_v13(subshell_dict: dict, ladder_idx: int) -> V13Shell:
    label = subshell_dict["subshell"]
    occupancy = int(subshell_dict["occupancy"])
    capacity = int(subshell_dict["capacity"])
    n_pauli, block = _parse_subshell_label(label)
    aufbau_idx = _aufbau_index_of(label)

    # K_ladder_position: rung within K_NACCI_LADDER, capped at last rung.
    K_pos = min(ladder_idx, len(K_NACCI_LADDER) - 1)

    # R_bicone proxy: cipher_aufbau_step_in_block.
    # For a singly-filling subshell, the "step" is just occupancy / capacity.
    # We use raw occupancy (1..capacity) so within-block discrimination is
    # finest possible; renderers scale to relative coordinates.
    R_bicone = float(occupancy)

    n_fold_ring = list(SUBSHELL_HARMONIC[block])
    polyhedron_N = SUBSHELL_POLYHEDRON_N[block]

    # K_drive_set: admissible K-nacci drive harmonics restricted to the
    # rungs at-or-below the shell's K_ladder_position. Addresses the
    # torus_13 structural-blindness gap from finding 97 by including K-rungs
    # at the natural scale of the shell.
    K_drive_set = list(K_NACCI_LADDER[: K_pos + 1])

    return V13Shell(
        subshell=label,
        n_pauli=n_pauli,
        block=block,
        occupancy=occupancy,
        capacity=capacity,
        aufbau_index=aufbau_idx,
        K_ladder_position=K_pos,
        R_bicone=R_bicone,
        n_fold_ring=n_fold_ring,
        polyhedron_N=polyhedron_N,
        vertex_count=min(occupancy, polyhedron_N),
        K_drive_set=K_drive_set,
        Q_curvature_class=_curvature_class_for(block),
    )


def load_element_v13(Z: int) -> ElementV13 | None:
    """Load the per-element cipher v13 representation from summary.json.

    summary.json field map -> v13 representation:
      cipher_harmonics_union -> ElementV13.cipher_harmonics_union (preserved as projection
        of the v13 tuple onto the n_fold_ring axis -- v12.5 read survives)
      filled_subshells[i] -> shells[i] with K_ladder_position from Aufbau order
      cipher_aufbau_step_in_block -> derived from outermost subshell occupancy
    """
    folder = _find_element_folder(Z)
    if folder is None:
        return None
    summary_path = folder / "summary.json"
    if not summary_path.exists():
        return None
    data = json.loads(summary_path.read_text())
    filled = [ss for ss in data.get("filled_subshells", []) if ss.get("occupancy", 0) > 0]
    # Sort by Aufbau order so K_ladder_position is monotonic.
    filled.sort(key=lambda d: _aufbau_index_of(d["subshell"]))
    shells = [_build_shell_v13(ss, idx) for idx, ss in enumerate(filled)]
    return ElementV13(
        Z=int(data["Z"]),
        symbol=data["symbol"],
        name=data["name"],
        period=int(data.get("period", 0)),
        block=data.get("block", "s"),
        cipher_harmonics_union=list(data.get("cipher_harmonics_union", [])),
        nearest_magic=int(data.get("nearest_magic", 0)),
        distance_to_magic=int(data.get("distance_to_magic", 0)),
        shells=shells,
        folder=folder,
    )


def _find_element_folder(Z: int) -> Path | None:
    pattern = f"{Z:03d}_"
    if not ELEMENTS_ROOT.exists():
        return None
    for child in ELEMENTS_ROOT.iterdir():
        if child.is_dir() and child.name.startswith(pattern):
            return child
    return None


def all_elements_v13():
    if not ELEMENTS_ROOT.exists():
        return
    for child in sorted(ELEMENTS_ROOT.iterdir()):
        if not child.is_dir():
            continue
        if child.name.startswith("_"):
            continue
        try:
            Z = int(child.name.split("_", 1)[0])
        except ValueError:
            continue
        el = load_element_v13(Z)
        if el is not None:
            yield el


# ---------------------------------------------------------------------------
# Drawing helpers
# ---------------------------------------------------------------------------

def cite_footer(ax, text: str, y: float = -0.04):
    ax.text(0.5, y, text, transform=ax.transAxes, ha="center", va="top",
            fontsize=7, color=TYPO["muted"], style="italic")


def stylize_axes_off(ax):
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
