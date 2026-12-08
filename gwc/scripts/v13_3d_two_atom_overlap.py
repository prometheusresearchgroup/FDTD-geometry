"""
v13.3 two-atom overlap rendering (2026-05-19).

Sidecar to v13_3d_volumetric.py: builds TWO single-atom v13_3D scenes in
the same 3D space, separated along the x-axis, and renders the overlap
region between them with cipher-native bonding / anti-bonding structure.

Cipher framing (per [[project_cipher_molecular_hierarchical_framework]]):
  When two atoms with different C_potentials meet, their superposition
  gradients add at each spatial point in the overlap region.  Combined
  density follows Madelung algebra:

      density_AB = density_A + density_B + 2 * cross_term

  Cross-term is positive (constructive) where cipher-prime tilings share
  divisors, negative (destructive) where primes conflict.  This is the
  cipher-native version of orbital overlap.

      shared_primes    -> BONDING ring/bridge in shared color
      conflict_primes  -> ANTI-BONDING short dashed mark in accent (red)

Five worked diatomics are rendered as 4-panel detail PNGs:
  H2, N2, O2, NaCl, Au-Au.

Honest caveats (rendered into legend / footer):
  - Cipher v12.5 lacks phase information; bonding-vs-antibonding splits
    cannot be predicted from divisor lattices alone.
  - O2 paramagnetism is the cleanest single falsifier of the missing-
    phase-field gap (v13 / v14 candidate addition).
  - Au-Au reads structurally identical to its v12.5 cipher vocabulary
    twin in this representation -- also gap-flagging vs the obviously
    different physical (metallic plasmonic vs covalent gas) regime.
  - Descriptive geometry.  NOT predictive validation.  Quantitative
    bond-strength testing is F-MADELUNG-1 Stage E (queued, separate
    from this rendering).

Discipline anchors:
  [[feedback_cipher_no_corrections]]
  [[feedback_cipher_native_vocabulary_no_pauli_imports]]
  [[feedback_intellectual_honesty_first]]
  [[project_cipher_molecular_hierarchical_framework]]
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

from _v13_common import (
    LIBRARY,
    SUBSHELL_COLORS,
    HARMONIC_COLORS,
    TYPO,
    NUCLEUS_COLOR,
    ELEMENTS_ROOT,
    apply_library_theme,
    canonical_pts,
    load_element_v13,
    polyhedron_edges,
)

from v13_divisor_lattice_superposition import (
    divisor_lattice,
    format_factorization,
)

# Reuse the v13_3D primitives so the per-atom scenes look identical to
# the single-atom landed view.
from v13_3d_volumetric import (
    SCENE_R_BASE,
    SCENE_Z_APEX,
    SCENE_Z_BASE,
    sphere_wireframe,
    polyhedron_edges_3d,
    _shell_axial_anchor,
)


# ---------------------------------------------------------------------------
# Output paths
# ---------------------------------------------------------------------------

TWO_ATOM_ROOT = ELEMENTS_ROOT / "_v13_two_atom"


# ---------------------------------------------------------------------------
# Pair separation
# ---------------------------------------------------------------------------

# Internuclear separation along x.  Chosen so the two bicones lap at
# ~20% of mouth radius (cones touch at the mouth and overlap inward).
PAIR_SEPARATION = 1.6 * SCENE_R_BASE


# ---------------------------------------------------------------------------
# Translated primitive renderers (origin shift along x)
# ---------------------------------------------------------------------------

def cone_outline_3d_at(ax, x_origin, color=None,
                       alpha_edges=0.30, alpha_axis=0.55):
    """Single-atom bicone wireframe with apex shifted to (x_origin, 0, 0)."""
    if color is None:
        color = LIBRARY["blue_light"]

    # Base rim circle (open mouth at top), centered on x_origin
    th = np.linspace(0.0, 2 * math.pi, 96)
    bx = SCENE_R_BASE * np.cos(th) + x_origin
    by = SCENE_R_BASE * np.sin(th)
    bz = np.full_like(th, SCENE_Z_BASE)
    ax.plot(bx, by, bz, color=color, lw=0.9, alpha=0.45)

    # 8 cone-edge sweep lines apex -> rim
    for phi in np.linspace(0.0, 2 * math.pi, 8, endpoint=False):
        ax.plot(
            [x_origin, x_origin + SCENE_R_BASE * math.cos(phi)],
            [0, SCENE_R_BASE * math.sin(phi)],
            [SCENE_Z_APEX, SCENE_Z_BASE],
            color=color, lw=0.6, alpha=alpha_edges, linestyle="--",
        )

    # Axial line apex -> mouth
    ax.plot([x_origin, x_origin], [0, 0], [SCENE_Z_APEX, SCENE_Z_BASE],
            color=LIBRARY["border_light"], lw=0.7, linestyle=":",
            alpha=alpha_axis)


def electron_positions_at(el, x_origin):
    """All electron positions for `el`, with x shifted by `x_origin`.

    Returns list of (V13Shell, ndarray(N,3)) -- identical layout to
    `v13_3d_volumetric.all_electron_positions(el)` but translated.
    """
    from v13_3d_volumetric import all_electron_positions
    out = []
    for sh, pos in all_electron_positions(el):
        if len(pos) == 0:
            out.append((sh, pos))
            continue
        shifted = pos.copy()
        shifted[:, 0] += x_origin
        out.append((sh, shifted))
    return out


def cipher_prime_overlays_at(ax, el, fill_positions, x_origin,
                             alpha_scale=1.0):
    """Cipher-prime geometric overlays for a single atom at x_origin.

    Mirrors the logic in v13_3d_volumetric.cipher_prime_overlays but with
    the atom's filling-shell center shifted to x_origin (not (0,0,...)).
    """
    fill = el.filling_shell
    if fill.occupancy <= 0 or fill_positions is None or len(fill_positions) == 0:
        return [], None, None

    shells = el.shells
    fill_idx = shells.index(fill)
    n_shells = len(shells)
    z_fill = _shell_axial_anchor(fill, fill_idx, n_shells)
    z_frac = (fill_idx + 0.9) / max(n_shells + 0.6, 1.0)
    r_local = SCENE_R_BASE * z_frac

    center = np.array([x_origin, 0.0, z_fill])
    radii = np.linalg.norm(fill_positions - center, axis=1)
    r_sphere = float(np.mean(radii)) if len(radii) > 0 else r_local * 0.6
    if r_sphere < 1e-6:
        r_sphere = r_local * 0.6

    overlays = []
    count = fill.occupancy
    entries = divisor_lattice(count)
    primes_clean = [e.n for e in entries
                    if e.is_prime and e.is_clean and e.n <= count]
    primes_frust = [(e.n, e.residue) for e in entries
                    if e.is_prime and not e.is_clean and e.n < count]

    # Filling-shell sphere wireframe
    sphere_wireframe(ax, center, r_sphere,
                     LIBRARY.get("border_light", "#333"),
                     alpha=0.10 * alpha_scale, n_lat=9, n_lon=14, lw=0.32)

    def _great_circle_through(a, b, color, lw=1.0, alpha=0.6, n_arc=96):
        va = (a - center) / max(np.linalg.norm(a - center), 1e-9)
        vb_raw = b - center
        vb_perp = vb_raw - va * np.dot(vb_raw, va)
        norm_perp = np.linalg.norm(vb_perp)
        if norm_perp < 1e-9:
            helper = np.array([1.0, 0.0, 0.0])
            if abs(va[0]) > 0.9:
                helper = np.array([0.0, 1.0, 0.0])
            vb_perp = helper - va * np.dot(helper, va)
            vb_perp /= np.linalg.norm(vb_perp)
        else:
            vb_perp /= norm_perp
        th = np.linspace(0.0, 2 * math.pi, n_arc)
        circle = (np.outer(np.cos(th), va) + np.outer(np.sin(th), vb_perp)) * r_sphere
        circle = circle + center
        ax.plot(circle[:, 0], circle[:, 1], circle[:, 2],
                color=color, lw=lw, alpha=alpha)

    for n_prime in primes_clean:
        if n_prime not in HARMONIC_COLORS:
            continue
        col = HARMONIC_COLORS[n_prime]
        n_groups = count // n_prime
        if n_prime == 2:
            for pair_i in range(n_groups):
                j = pair_i + n_groups
                a = fill_positions[pair_i]
                b = (fill_positions[j] if j < count
                     else -fill_positions[pair_i] + 2 * center)
                _great_circle_through(a, b, col,
                                      lw=1.05, alpha=0.55 * alpha_scale)
            overlays.append({"n": 2, "kind": "great-circle",
                             "count": n_groups, "color": col})
        elif n_prime == 3:
            for grp_i in range(n_groups):
                idx = [grp_i + n_groups * k for k in range(3)]
                if any(k >= count for k in idx):
                    continue
                pts = fill_positions[idx]
                for a, b in ((0, 1), (1, 2), (2, 0)):
                    ax.plot([pts[a, 0], pts[b, 0]],
                            [pts[a, 1], pts[b, 1]],
                            [pts[a, 2], pts[b, 2]],
                            color=col, lw=1.10,
                            alpha=0.68 * alpha_scale)
            overlays.append({"n": 3, "kind": "triangle",
                             "count": n_groups, "color": col})
        else:
            for grp_i in range(n_groups):
                idx = [grp_i + n_groups * k for k in range(n_prime)]
                if any(k >= count for k in idx):
                    continue
                pts = fill_positions[idx]
                polyhedron_edges_3d(ax, pts, col,
                                    alpha=0.55 * alpha_scale, lw=0.95)
            overlays.append({"n": n_prime, "kind": "polyhedron",
                             "count": n_groups, "color": col})

    # Frustration intruders
    if primes_frust and count >= 2:
        n_frust, residue = min(primes_frust, key=lambda x: x[0])
        if residue > 0 and residue <= count:
            n_actual = (count // n_frust) * n_frust
            intruder_idx = list(range(n_actual, count))
            for ii in intruder_idx:
                if ii >= count:
                    continue
                p = fill_positions[ii]
                ax.scatter([p[0]], [p[1]], [p[2]],
                           s=72, marker="*",
                           color=LIBRARY["accent"],
                           edgecolor=LIBRARY["accent_light"],
                           linewidth=0.6,
                           alpha=0.92 * alpha_scale, zorder=20)
            overlays.append({"n": n_frust, "kind": "frust_intruder",
                             "count": residue,
                             "color": LIBRARY["accent"]})

    return overlays, center, r_sphere


def _draw_single_atom(ax, el, x_origin, marker_size=22):
    """Draw a single v13_3D atom scene shifted along x to x_origin.

    Returns (overlays, fill_center, r_sphere, fill_positions).
    """
    cone_outline_3d_at(ax, x_origin)

    # Nucleus marker
    ax.scatter([x_origin], [0], [SCENE_Z_APEX],
               s=260, marker="*", color=NUCLEUS_COLOR,
               edgecolor="black", linewidth=0.8, zorder=30)

    pos_by_shell = electron_positions_at(el, x_origin)
    fill = el.filling_shell
    fill_positions = None
    for sh, pos in pos_by_shell:
        if len(pos) == 0:
            continue
        c = SUBSHELL_COLORS[sh.block]
        s = marker_size * 1.35 if sh is fill else marker_size
        ax.scatter(pos[:, 0], pos[:, 1], pos[:, 2],
                   s=s, color=c, alpha=0.95,
                   edgecolor=LIBRARY["bg"], linewidth=0.4,
                   zorder=14)
        if sh is fill:
            fill_positions = pos

    overlays, fill_center, r_sphere = cipher_prime_overlays_at(
        ax, el, fill_positions, x_origin, alpha_scale=1.0
    )
    return overlays, fill_center, r_sphere, fill_positions


# ---------------------------------------------------------------------------
# Cross-term overlay: cipher-native bonding zone
# ---------------------------------------------------------------------------

def _clean_primes(occupancy):
    """Return the set of cipher-clean primes for an occupancy count."""
    if occupancy <= 0:
        return set()
    entries = divisor_lattice(occupancy)
    return {e.n for e in entries
            if e.is_prime and e.is_clean and e.n <= occupancy
            and e.n in HARMONIC_COLORS}


def _closest_pairs(pts_a, pts_b, k):
    """Indices of the k closest (pa_i, pb_j) pairs by Euclidean distance.

    Returns list of (i, j, dist) sorted by dist.  Each i and j is used
    at most once.
    """
    if len(pts_a) == 0 or len(pts_b) == 0 or k <= 0:
        return []
    dist_matrix = np.linalg.norm(pts_a[:, None, :] - pts_b[None, :, :], axis=-1)
    pairs = []
    used_i, used_j = set(), set()
    # Flatten + sort
    flat = []
    for i in range(dist_matrix.shape[0]):
        for j in range(dist_matrix.shape[1]):
            flat.append((float(dist_matrix[i, j]), i, j))
    flat.sort()
    for d, i, j in flat:
        if i in used_i or j in used_j:
            continue
        pairs.append((i, j, d))
        used_i.add(i)
        used_j.add(j)
        if len(pairs) >= k:
            break
    return pairs


def cross_term_overlay(ax, el_a, el_b,
                       fill_pos_a, fill_pos_b,
                       fill_center_a, fill_center_b,
                       r_sphere_a, r_sphere_b):
    """Render shared-prime BONDING bridges and conflict-prime ANTI-BONDING
    markers between the two atoms.

    Returns dict {shared_primes, conflict_primes, n_bridges, n_antibonds}.
    """
    if fill_pos_a is None or fill_pos_b is None:
        return {"shared_primes": [], "conflict_primes": [],
                "n_bridges": 0, "n_antibonds": 0}

    primes_a = _clean_primes(el_a.filling_shell.occupancy)
    primes_b = _clean_primes(el_b.filling_shell.occupancy)
    shared = sorted(primes_a & primes_b)
    conflict_one_sided = sorted(primes_a ^ primes_b)

    n_bridges = 0
    n_antibonds = 0

    # Midpoint of the two filling-shell centers (constructive overlap zone)
    midpoint = 0.5 * (fill_center_a + fill_center_b)
    bridge_radius = 0.55 * min(r_sphere_a, r_sphere_b)

    # BONDING: shared primes -> bridging structure between the two atoms.
    for n in shared:
        col = HARMONIC_COLORS[n]
        # Pick the n electrons from each atom closest to the other atom
        # (these are the geometrically-natural overlap participants).
        dists_a_to_b = np.linalg.norm(fill_pos_a - fill_center_b, axis=1)
        dists_b_to_a = np.linalg.norm(fill_pos_b - fill_center_a, axis=1)
        idx_a = np.argsort(dists_a_to_b)[:n]
        idx_b = np.argsort(dists_b_to_a)[:n]
        close_a = fill_pos_a[idx_a]
        close_b = fill_pos_b[idx_b]

        # Bridge sphere wireframe at midpoint (in the shared color)
        sphere_wireframe(ax, midpoint, bridge_radius,
                         col, alpha=0.18, n_lat=8, n_lon=14, lw=0.45)

        # Bridge bonds: connect each close_a electron to its nearest
        # close_b counterpart with a solid line in the shared color
        # (constructive overlap channels).
        pair_assignments = _closest_pairs(close_a, close_b, n)
        for i, j, _d in pair_assignments:
            a = close_a[i]
            b = close_b[j]
            ax.plot([a[0], b[0]], [a[1], b[1]], [a[2], b[2]],
                    color=col, lw=1.4, alpha=0.85, zorder=18)
            n_bridges += 1

        # Optional: convex hull edges of the combined 2n vertices on the
        # bridge sphere (these mark the "shared cipher polyhedron").
        combined = np.vstack([close_a, close_b])
        if len(combined) >= 4:
            polyhedron_edges_3d(ax, combined, col,
                                alpha=0.30, lw=0.55)

    # ANTI-BONDING: one-sided (conflict) primes -> short dashed segments
    # between closest electron pairs across the two atoms.
    for n in conflict_one_sided:
        # Only mark conflicts for primes in the harmonic palette so the
        # mark is legibly tied to the cipher vocabulary.
        if n not in HARMONIC_COLORS:
            continue
        # Pick min(n, available) closest cross-pairs
        k = min(n, min(len(fill_pos_a), len(fill_pos_b)))
        for i, j, _d in _closest_pairs(fill_pos_a, fill_pos_b, k):
            a = fill_pos_a[i]
            b = fill_pos_b[j]
            # Short dashed segment near midpoint -- shrink endpoints inward
            # so the conflict is visually distinct from a bond.
            t0, t1 = 0.40, 0.60
            p0 = a + (b - a) * t0
            p1 = a + (b - a) * t1
            ax.plot([p0[0], p1[0]], [p0[1], p1[1]], [p0[2], p1[2]],
                    color=LIBRARY["accent"], lw=1.6, alpha=0.85,
                    linestyle=(0, (3, 2)), zorder=19)
            n_antibonds += 1

    return {
        "shared_primes": shared,
        "conflict_primes": conflict_one_sided,
        "n_bridges": n_bridges,
        "n_antibonds": n_antibonds,
    }


# ---------------------------------------------------------------------------
# Scene composer
# ---------------------------------------------------------------------------

def _decorate_axes(ax, view_label=""):
    """Tidy axes -- transparent background, neutral grid, no ticks."""
    pad = 0.5
    ax.set_xlim(-PAIR_SEPARATION / 2 - SCENE_R_BASE - pad,
                +PAIR_SEPARATION / 2 + SCENE_R_BASE + pad)
    ax.set_ylim(-SCENE_R_BASE - pad, SCENE_R_BASE + pad)
    ax.set_zlim(SCENE_Z_APEX - 0.4, SCENE_Z_BASE + 0.4)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_zticks([])
    for pane in (ax.xaxis.pane, ax.yaxis.pane, ax.zaxis.pane):
        pane.set_facecolor(LIBRARY["bg"])
        pane.set_edgecolor(LIBRARY["border"])
        pane.set_alpha(0.85)
    ax.grid(False)
    if view_label:
        ax.set_title(view_label, fontsize=9, color=TYPO["secondary"], pad=4)


def _draw_pair_scene(ax, el_a, el_b):
    """Compose the two-atom v13.3 scene on the given Axes3D.

    Returns dict with diagnostic info for legend rendering.
    """
    x_a = -PAIR_SEPARATION / 2
    x_b = +PAIR_SEPARATION / 2

    o_a, fc_a, rs_a, fp_a = _draw_single_atom(ax, el_a, x_a)
    o_b, fc_b, rs_b, fp_b = _draw_single_atom(ax, el_b, x_b)

    cross = cross_term_overlay(
        ax, el_a, el_b, fp_a, fp_b, fc_a, fc_b, rs_a, rs_b,
    )

    return {
        "overlays_a": o_a,
        "overlays_b": o_b,
        "cross": cross,
        "occ_a": el_a.filling_shell.occupancy,
        "occ_b": el_b.filling_shell.occupancy,
        "subshell_a": el_a.filling_shell.subshell,
        "subshell_b": el_b.filling_shell.subshell,
    }


# ---------------------------------------------------------------------------
# Legend / annotation
# ---------------------------------------------------------------------------

def _gap_flags_for_pair(el_a, el_b, cross):
    """Return list of honest-caveat strings to render for this pair."""
    flags = []
    # O2 case: filling shell occ=4 on both, prime 2 only -> cipher predicts
    # pure constructive bonding; misses paramagnetism.
    if el_a.Z == 8 and el_b.Z == 8:
        flags.append(
            "GAP-FLAG (O2): cipher v12.5 predicts pure constructive bonding "
            "via shared prime n=2; misses paramagnetism (triplet ground state). "
            "Single cleanest falsifier of the missing-phase-field gap."
        )
    # Au-Au case: structurally identical reading to any same-Z partner
    # with the same vocabulary; physically very different from H2 (metallic
    # plasmonic vs covalent gas) but v12.5 vocabulary cannot distinguish.
    if el_a.Z == 79 and el_b.Z == 79:
        flags.append(
            "GAP-FLAG (Au-Au): cipher v12.5 reads Au-Au through the same "
            "vocabulary as any same-Z partner with shared primes; the "
            "metallic-plasmonic vs covalent-gas regime split is not "
            "resolvable from divisor lattices alone."
        )
    # H2 trivial: occupancy=1, no cipher prime divisors -- pure frustration.
    if el_a.Z == 1 and el_b.Z == 1:
        flags.append(
            "GAP-FLAG (H2): occupancy=1 has no prime divisors in the cipher "
            "vocabulary; bonding signal here is frustration-only (no clean "
            "constructive ring). Sigma-bond strength cannot be predicted "
            "from this reading."
        )
    # NaCl: no shared primes; one-sided primes only.
    if {el_a.Z, el_b.Z} == {11, 17}:
        flags.append(
            "GAP-FLAG (NaCl): no shared cipher primes between Na (3s^1, no "
            "divisors) and Cl (3p^5, prime n=5). Cipher reads this as ionic-"
            "via-scale-gap, not covalent. No constructive overlap predicted."
        )
    return flags


def _add_pair_legend(fig, pair_diag, el_a, el_b, y_top=0.10):
    """Bottom legend strip for two-atom overlay."""
    ax = fig.add_axes([0.03, 0.005, 0.94, y_top])
    ax.set_facecolor(LIBRARY["bg"])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)

    cross = pair_diag["cross"]
    shared = cross["shared_primes"]
    conflict = cross["conflict_primes"]

    block_a_c = SUBSHELL_COLORS[el_a.filling_shell.block]
    block_b_c = SUBSHELL_COLORS[el_b.filling_shell.block]

    row1 = (f"A: {el_a.symbol} (Z={el_a.Z})  "
            f"filling {el_a.filling_shell.subshell}^{el_a.filling_shell.occupancy}  "
            f"({format_factorization(el_a.filling_shell.occupancy)})    |    "
            f"B: {el_b.symbol} (Z={el_b.Z})  "
            f"filling {el_b.filling_shell.subshell}^{el_b.filling_shell.occupancy}  "
            f"({format_factorization(el_b.filling_shell.occupancy)})")
    shared_txt = (", ".join(str(n) for n in shared) if shared else "none")
    conflict_txt = (", ".join(str(n) for n in conflict) if conflict else "none")
    row2 = (f"shared cipher primes (BONDING bridge): {{{shared_txt}}}  "
            f"|  one-sided primes (ANTIBONDING dashed): {{{conflict_txt}}}  "
            f"|  bridges drawn: {cross['n_bridges']}  "
            f"|  antibond marks: {cross['n_antibonds']}")
    row3 = ("Cipher v12.5 lacks phase information; bonding-vs-antibonding "
            "splits are not predicted from divisor lattices alone. "
            "Descriptive geometry; NOT predictive validation. "
            "(Quantitative test = F-MADELUNG-1 Stage E, queued.)")

    ax.text(0.005, 0.85, row1, fontsize=8.0,
            color=TYPO["primary"], ha="left", va="center", fontweight="bold")
    ax.text(0.005, 0.55, row2, fontsize=7.6,
            color=TYPO["primary"], ha="left", va="center")
    ax.text(0.005, 0.22, row3, fontsize=6.6,
            color=TYPO["muted"], ha="left", va="center", style="italic")


# ---------------------------------------------------------------------------
# Worked examples
# ---------------------------------------------------------------------------

WORKED_PAIRS = [
    # (slug, Z_a, Z_b, display_label)
    ("h2",    1,  1,  "H2 (1s^1 + 1s^1) -- trivial weak sigma-bond"),
    ("n2",    7,  7,  "N2 (2p^3 + 2p^3) -- strong shared 3-fold (triple bond)"),
    ("o2",    8,  8,  "O2 (2p^4 + 2p^4) -- shared 2-fold; MISSES paramagnetism"),
    ("nacl", 11, 17,  "NaCl (3s^1 + 3p^5) -- no shared cipher primes; ionic"),
    ("auau", 79, 79,  "Au-Au (5d^10 + 5d^10) -- gap-flag vs H2 in v12.5"),
]


def render_pair(slug, Z_a, Z_b, label, out_dir,
                figsize=(15, 14), dpi=160):
    """4-panel two-atom overlap PNG for one pair."""
    el_a = load_element_v13(Z_a)
    el_b = load_element_v13(Z_b)
    if el_a is None or el_b is None:
        print(f"  pair {slug} -- element data missing (Z_a={Z_a}, Z_b={Z_b})",
              flush=True)
        return None

    fig = plt.figure(figsize=figsize)
    fig.patch.set_facecolor(LIBRARY["bg"])

    views = [
        ("oblique", dict(elev=18, azim=-58)),
        ("front",   dict(elev=2,  azim=-90)),
        ("side",    dict(elev=2,  azim=0)),
        ("top",     dict(elev=89, azim=-90)),
    ]

    pair_diag = None
    for i, (vname, vargs) in enumerate(views):
        ax = fig.add_subplot(2, 2, i + 1, projection="3d")
        ax.set_facecolor(LIBRARY["bg"])
        diag = _draw_pair_scene(ax, el_a, el_b)
        if i == 0:
            pair_diag = diag
        ax.view_init(**vargs)
        _decorate_axes(ax, view_label=vname)

    title = (f"v13.3 two-atom overlap -- {label}\n"
             f"A: {el_a.symbol} Z={el_a.Z}  |  B: {el_b.symbol} Z={el_b.Z}  |  "
             f"shared primes: "
             f"{{{', '.join(str(n) for n in pair_diag['cross']['shared_primes']) or 'none'}}}  "
             f"|  conflict primes: "
             f"{{{', '.join(str(n) for n in pair_diag['cross']['conflict_primes']) or 'none'}}}")
    fig.suptitle(title, fontsize=12, color=TYPO["primary"],
                 y=0.985, fontweight="bold")

    _add_pair_legend(fig, pair_diag, el_a, el_b, y_top=0.085)

    # Gap-flag callouts in the footer
    gap_flags = _gap_flags_for_pair(el_a, el_b, pair_diag["cross"])
    if gap_flags:
        fig.text(0.5, 0.04,
                 "  ".join(gap_flags),
                 fontsize=6.5, color=LIBRARY["accent_light"],
                 ha="center", style="italic", wrap=True)

    fig.text(0.5, 0.012,
             "v13.3 two-atom overlap rendering. Per [[project_cipher_molecular_"
             "hierarchical_framework]]: density_AB = density_A + density_B + 2 * cross_term. "
             "Bonding = constructive cipher overlap; antibonding = destructive.",
             fontsize=6.2, color=TYPO["muted"], ha="center", style="italic")

    out_path = out_dir / slug / "two_atom_3d.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=dpi, bbox_inches="tight",
                facecolor=LIBRARY["bg"])
    plt.close(fig)
    return (out_path, pair_diag)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    apply_library_theme()
    TWO_ATOM_ROOT.mkdir(parents=True, exist_ok=True)

    results = []
    for slug, Z_a, Z_b, label in WORKED_PAIRS:
        out = render_pair(slug, Z_a, Z_b, label, TWO_ATOM_ROOT)
        if out is None:
            continue
        path, diag = out
        cross = diag["cross"]
        print(
            f"  wrote {path}  |  shared={cross['shared_primes']}  "
            f"conflict={cross['conflict_primes']}  "
            f"bridges={cross['n_bridges']}  antibond={cross['n_antibonds']}",
            flush=True,
        )
        results.append((slug, path, diag))

    # Print compact summary table
    print("\nv13.3 two-atom overlap -- summary")
    print("=" * 78)
    print(f"{'pair':<8} {'A (Z, fill)':<18} {'B (Z, fill)':<18} "
          f"{'shared':<14} {'conflict':<14}")
    print("-" * 78)
    for slug, _path, diag in results:
        # Re-load to print original element labels neatly
        a_label = f"{diag['subshell_a']}^{diag['occ_a']}"
        b_label = f"{diag['subshell_b']}^{diag['occ_b']}"
        cross = diag["cross"]
        shared = ",".join(str(n) for n in cross["shared_primes"]) or "-"
        conflict = ",".join(str(n) for n in cross["conflict_primes"]) or "-"
        print(f"{slug:<8} {a_label:<18} {b_label:<18} "
              f"{shared:<14} {conflict:<14}")


if __name__ == "__main__":
    main()
