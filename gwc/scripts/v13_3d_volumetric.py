"""
v13_06_3d_volumetric.png renderer (v13_3D extension, 2026-05-19).

Full 3D volumetric cipher rendering -- the geometric-dynamics view the user
described 2026-05-19:

    "Consider the nucleus at the apex (bottom) of the chart.  It is in 3d.
    You have the electron placement throughout the 3d cone (based on the
    placement of the element (3d or 4d). Then there are direct circle for
    n = 2, for all of them. Then there is another pass where three electrons
    create a sphere (easiest way to identify the three connections is each
    one is sitting on a z, y, x axis in the curve. Then another overlay of
    n = 5 and so on. But they make an actual sphere and or circle (if n = 2)."

v13.0 / v13.1 / v13.2 gave correct divisor-lattice data + density gradient
as 2D projections (top-down rings, side-view slabs, flat heat-maps).
v13_3D sits ALONGSIDE them as the 3D geometric-dynamics view; it does
NOT replace any of them.

Scene per element:

  1. Bicone C_potential 3D wireframe -- nucleus at apex (bottom), cone
     opening upward.  Translucent wireframe so electrons inside are visible.
  2. Electron placement in 3D:
       z  =  K_ladder_position scaled (K_NACCI_LADDER rung -> z-height)
       r  =  R_bicone (cipher_aufbau_step_in_block) scaled
       theta = vertex_index modulo the polyhedron-N for that block
       color = cipher-block (s-blue, p-green, d-gold, f-purple)
  3. Cipher-prime geometric structures:
       n=2 -> 3D CIRCLE through 2 antipodal electrons (count/2 such circles)
       n=3 -> TRIANGLE through 3 electrons on x/y/z cardinal axes
       n=5,7,11,13 -> SPHERE wireframe through n electrons (canonical_pts)
     Wireframe / translucent so multiple overlays remain legible.
  4. Frustration intruders -- residue electrons that don't tile under any
     cipher prime -> red asterisk markers (LIBRARY["accent"]).
  5. Output:
       * single oblique 3D headline PNG
       * 4-panel (front, side, top, oblique) for 5 worked elements

Build directly on:
  - _v13_common.py  (LIBRARY theme, K_NACCI_LADDER, SUBSHELL_COLORS,
                     HARMONIC_COLORS, canonical_pts, polyhedron_edges,
                     load_element_v13, all_elements_v13)
  - v13_divisor_lattice_superposition.divisor_lattice (cipher-prime
    factorization of count) -- imported here to keep the prime tiling
    logic single-sourced.
  - Salvage from cipher_3d_sphere_descent + cipher_3d_sphere_trails_per_n:
    cone_outline_3d, sphere_wireframe, ring renderers.

Discipline anchors:
  [[feedback_cipher_no_corrections]] -- descriptive rendering only
  [[feedback_cipher_native_vocabulary_no_pauli_imports]] --
      R_bicone proxy stays cipher_aufbau_step_in_block; no Pauli imports
  [[feedback_intellectual_honesty_first]] -- v13_3D is descriptive
      geometry, NOT predictive validation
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
from scipy.spatial import ConvexHull

from _v13_common import (
    LIBRARY,
    SUBSHELL_COLORS,
    HARMONIC_COLORS,
    TYPO,
    NUCLEUS_COLOR,
    CIPHER_VOCABULARY,
    K_NACCI_LADDER,
    OVERVIEW_ROOT,
    ELEMENTS_ROOT,
    ElementV13,
    all_elements_v13,
    apply_library_theme,
    canonical_pts,
    load_element_v13,
)

from v13_divisor_lattice_superposition import (
    divisor_lattice,
    format_factorization,
    outer_shell_count,
)


# ---------------------------------------------------------------------------
# Bicone geometry
# ---------------------------------------------------------------------------

# Scene constants -- nucleus at the BOTTOM of the chart (apex_z=0), cone
# widens going UP (toward positive z).  This matches the user's
# "nucleus at the apex (bottom) of the chart" framing.
SCENE_Z_APEX = 0.0           # nucleus position (z=0, BOTTOM of plot)
SCENE_Z_BASE = 7.0           # cone-open mouth (top of plot)
SCENE_R_BASE = 4.0           # cone radius at the open mouth


def cone_outline_3d(ax, color=None, alpha_edges=0.30, alpha_axis=0.55):
    """3D bicone (upper-cone for the volumetric scene) wireframe outline.

    Apex at z=SCENE_Z_APEX (bottom), base at z=SCENE_Z_BASE (top),
    base radius SCENE_R_BASE.  Drawn as 8 azimuthal sweep lines plus
    rim circle plus axial line.
    """
    if color is None:
        color = LIBRARY["blue_light"]

    # Base rim circle (open mouth at top)
    th = np.linspace(0.0, 2 * math.pi, 96)
    bx = SCENE_R_BASE * np.cos(th)
    by = SCENE_R_BASE * np.sin(th)
    bz = np.full_like(th, SCENE_Z_BASE)
    ax.plot(bx, by, bz, color=color, lw=0.9, alpha=0.45)

    # 8 cone-edge sweep lines apex -> rim
    for phi in np.linspace(0.0, 2 * math.pi, 8, endpoint=False):
        ax.plot(
            [0, SCENE_R_BASE * math.cos(phi)],
            [0, SCENE_R_BASE * math.sin(phi)],
            [SCENE_Z_APEX, SCENE_Z_BASE],
            color=color, lw=0.6, alpha=alpha_edges, linestyle="--",
        )

    # (intermediate depth-circles removed 2026-05-19: they had no electron
    # correspondence and read as visual filler. Cone widening is now conveyed
    # by sweep lines + the rim circle only.)

    # Axial line apex -> mouth
    ax.plot([0, 0], [0, 0], [SCENE_Z_APEX, SCENE_Z_BASE],
            color=LIBRARY["border_light"], lw=0.7, linestyle=":",
            alpha=alpha_axis)


def sphere_wireframe(ax, center, radius, color, alpha=0.07,
                     n_lat=8, n_lon=14, lw=0.35):
    """Translucent sphere wireframe shell."""
    u = np.linspace(0.0, 2 * math.pi, n_lon)
    v = np.linspace(0.0, math.pi, n_lat)
    x = radius * np.outer(np.cos(u), np.sin(v)) + center[0]
    y = radius * np.outer(np.sin(u), np.sin(v)) + center[1]
    z = radius * np.outer(np.ones_like(u), np.cos(v)) + center[2]
    ax.plot_wireframe(x, y, z, color=color, alpha=alpha, lw=lw)


def ring_3d(ax, center_z, radius, color, lw=1.4, alpha=0.85,
            tilt_axis=None, n_arc=72):
    """Render a 3D CIRCLE at given z and radius.

    If tilt_axis is None -> horizontal ring (in the xy-plane at z).
    If tilt_axis is a unit vector -> ring's plane is normal to that axis,
        passing through (0, 0, center_z).
    """
    th = np.linspace(0.0, 2 * math.pi, n_arc)
    if tilt_axis is None:
        x = radius * np.cos(th)
        y = radius * np.sin(th)
        z = np.full_like(th, center_z)
    else:
        # Build orthonormal frame (u, v, n) where n = tilt_axis (normalized)
        n_vec = np.asarray(tilt_axis, dtype=float)
        n_vec = n_vec / max(np.linalg.norm(n_vec), 1e-12)
        # Pick a helper not parallel to n
        helper = np.array([1.0, 0.0, 0.0]) if abs(n_vec[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
        u_vec = np.cross(n_vec, helper)
        u_vec /= max(np.linalg.norm(u_vec), 1e-12)
        v_vec = np.cross(n_vec, u_vec)
        # Ring = center + r*(cos*u + sin*v)
        pts = (np.outer(np.cos(th), u_vec) + np.outer(np.sin(th), v_vec)) * radius
        x = pts[:, 0]
        y = pts[:, 1]
        z = pts[:, 2] + center_z
    ax.plot(x, y, z, color=color, lw=lw, alpha=alpha)


def polyhedron_edges_3d(ax, points, color, alpha=0.55, lw=1.0):
    """Convex-hull or pairwise edges of point set."""
    if len(points) < 2:
        return
    if len(points) < 4:
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                ax.plot(*zip(points[i], points[j]),
                        color=color, alpha=alpha, lw=lw)
        return
    try:
        hull = ConvexHull(points)
        edges = set()
        for s in hull.simplices:
            for i in range(3):
                a, b = sorted([s[i], s[(i + 1) % 3]])
                edges.add((a, b))
        for a, b in edges:
            ax.plot(*zip(points[a], points[b]),
                    color=color, alpha=alpha, lw=lw)
    except Exception:
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                ax.plot(*zip(points[i], points[j]),
                        color=color, alpha=alpha * 0.4, lw=lw * 0.6)


# ---------------------------------------------------------------------------
# Electron placement in 3D
# ---------------------------------------------------------------------------

def _electron_positions_for_shell(sh, shell_idx, n_shells, is_filling=False):
    """Place electrons of one V13Shell in the 3D bicone.

    Returns array of shape (occupancy, 3) -- one (x, y, z) per electron.

    The FILLING shell is distributed as the canonical 3D polyhedron
    `canonical_pts(occupancy)` -- the n electrons are the actual vertices
    of an n-vertex polyhedron inscribed in a sphere of radius r_shell,
    centered at (0, 0, z_center). This makes the electrons literal points
    on the sphere/circle so that subsequent cipher-prime overlays can be
    constructed BY them rather than as decoupled decorative geometry.

    Closed inner shells stay on a flat ring at their z (less visual focus).

    Conventions:
      z_center -- shell_idx maps linearly from apex (innermost) toward
                  the mouth (outermost). Outermost = filling shell ~85%
                  depth.
      r_local  -- bicone-local radius at z_center (linear taper).
      r_shell  -- fraction of r_local determined by filling-fraction.
    """
    occupancy = sh.occupancy
    if occupancy <= 0:
        return np.empty((0, 3))

    z_frac = (shell_idx + 0.9) / max(n_shells + 0.6, 1.0)
    z_center = SCENE_Z_APEX + z_frac * (SCENE_Z_BASE - SCENE_Z_APEX)
    r_local = SCENE_R_BASE * z_frac
    fill_frac = sh.occupancy / sh.capacity if sh.capacity > 0 else 1.0
    r_shell = r_local * (0.45 + 0.42 * fill_frac)
    r_shell = min(r_shell, r_local * 0.92)
    r_shell = max(r_shell, 0.10)

    if is_filling:
        # Filling shell: distribute as polyhedron vertices on a SPHERE
        # of radius r_shell centered at (0, 0, z_center). The electrons
        # ARE the vertices; the sphere passes through them.
        pts = canonical_pts(occupancy, r=r_shell)
        # Offset to z_center
        pts = pts.copy()
        pts[:, 2] += z_center
        return pts

    # Inner closed shell: keep as flat ring (visual context, not focus)
    phase = (sh.aufbau_index * math.pi / 7.0) % (2 * math.pi)
    th = np.linspace(0.0, 2 * math.pi, occupancy, endpoint=False) + phase
    x = r_shell * np.cos(th)
    y = r_shell * np.sin(th)
    z = np.full_like(th, z_center)
    return np.column_stack([x, y, z])


def all_electron_positions(el):
    """Return list of (V13Shell, positions_array) for every shell of the element.

    The filling shell is flagged so its electrons are placed as polyhedron
    vertices on a 3D sphere (not a flat ring).
    """
    shells = el.shells
    n_shells = len(shells)
    fill = el.filling_shell
    out = []
    for i, sh in enumerate(shells):
        is_fill = (sh is fill)
        pos = _electron_positions_for_shell(sh, i, n_shells, is_filling=is_fill)
        out.append((sh, pos))
    return out


# ---------------------------------------------------------------------------
# Cipher-prime geometric overlays
# ---------------------------------------------------------------------------

def _shell_axial_anchor(sh, shell_idx, n_shells):
    """Where does this shell sit on the axial axis?  (z value used for n>=3 spheres)."""
    z_frac = (shell_idx + 0.9) / max(n_shells + 0.6, 1.0)
    return SCENE_Z_APEX + z_frac * (SCENE_Z_BASE - SCENE_Z_APEX)


def cipher_prime_overlays(ax, el, fill_positions, alpha_scale=1.0,
                          show_labels=True):
    """For each cipher prime n that the FILLING-shell occupancy is
    divisible by, draw the geometric structure(s) that pass THROUGH
    actual electron positions.

    The overlays are constructed FROM `fill_positions` (the array of
    occupancy electron positions on the filling-shell sphere) rather
    than from arbitrary radii or angles. Electrons are literal vertices.

    n=2 (count/2 pairs): for each pair of antipodal electrons, draw the
         great circle on the filling-shell sphere passing through both
         electrons. Each pair lies on its own great circle whose plane
         contains the pair-chord and the sphere's center.

    n=3 (count/3 triples): draw triangle edges through every-N-th
         electron (so triple members are evenly spaced around the
         sphere). The triangle's three vertices ARE three of the
         actual electrons.

    n>=5 (count/n groups): draw polygon edges through n actual electrons
         taken every-N-th, plus a faint great-circle / convex hull
         outline. If count == n_prime the single polyhedron passes
         through ALL electrons.

    n == count (the whole shell): also draw the full enclosing sphere
         wireframe so the user sees the shell-sphere the electrons live
         on.

    Returns list[dict] for the legend.
    """
    fill = el.filling_shell
    if fill.occupancy <= 0 or fill_positions is None or len(fill_positions) == 0:
        return []

    shells = el.shells
    fill_idx = shells.index(fill)
    n_shells = len(shells)
    z_fill = _shell_axial_anchor(fill, fill_idx, n_shells)
    z_frac = (fill_idx + 0.9) / max(n_shells + 0.6, 1.0)
    r_local = SCENE_R_BASE * z_frac

    # Center of the filling-shell sphere (canonical_pts is centered at z_fill)
    center = np.array([0.0, 0.0, z_fill])
    # Sphere radius = average distance from center to electrons
    radii = np.linalg.norm(fill_positions - center, axis=1)
    r_sphere = float(np.mean(radii)) if len(radii) > 0 else r_local * 0.6
    if r_sphere < 1e-6:
        r_sphere = r_local * 0.6

    overlays = []
    count = fill.occupancy
    entries = divisor_lattice(count)
    primes_clean = [e.n for e in entries if e.is_prime and e.is_clean and e.n <= count]
    primes_frust = [(e.n, e.residue) for e in entries
                    if e.is_prime and not e.is_clean and e.n < count]

    # Always draw the filling-shell sphere wireframe -- it's the surface
    # the electrons live on, and grounds every overlay.
    sphere_wireframe(ax, center, r_sphere,
                     LIBRARY.get("border_light", "#333"),
                     alpha=0.10 * alpha_scale, n_lat=9, n_lon=14, lw=0.32)

    def _great_circle_through(a, b, color, lw=1.0, alpha=0.6, n_arc=96):
        """Great circle on the filling-shell sphere passing through points
        a and b. Plane = span(a-center, b-center). Result is the circle
        on the sphere in that plane."""
        va = (a - center) / max(np.linalg.norm(a - center), 1e-9)
        vb_raw = b - center
        # Component of vb perpendicular to va, then normalize
        vb_perp = vb_raw - va * np.dot(vb_raw, va)
        norm_perp = np.linalg.norm(vb_perp)
        if norm_perp < 1e-9:
            # a, b anti-parallel through center -- pick any perpendicular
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

    # For each clean cipher prime, draw an overlay built from real
    # electron positions.
    for n_prime in primes_clean:
        if n_prime not in HARMONIC_COLORS:
            continue
        col = HARMONIC_COLORS[n_prime]
        n_groups = count // n_prime

        if n_prime == 2:
            # n=2 -> for each pair (i, i + count/2) draw the great circle
            # of the filling-shell sphere that passes through both
            # antipodal electrons. The electrons are the diameter.
            for pair_i in range(n_groups):
                j = pair_i + n_groups
                a = fill_positions[pair_i]
                b = fill_positions[j] if j < count else -fill_positions[pair_i] + 2 * center
                _great_circle_through(a, b, col,
                                      lw=1.05, alpha=0.55 * alpha_scale)
            overlays.append({"n": 2, "kind": "great-circle",
                             "count": n_groups, "color": col})

        elif n_prime == 3:
            # n=3 -> triangle through 3 actual electrons, picked
            # every-n_groups-th around the sphere (so triple members
            # are maximally separated).
            for grp_i in range(n_groups):
                idx = [grp_i + n_groups * k for k in range(3)]
                # Guard: skip out-of-range (shouldn't happen since count = 3*n_groups)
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
            # n>=5 -> polygon edges through n actual electrons (every-
            # n_groups-th around the sphere). If only one group, this is
            # the polyhedral hull of all `count` electrons.
            for grp_i in range(n_groups):
                idx = [grp_i + n_groups * k for k in range(n_prime)]
                if any(k >= count for k in idx):
                    continue
                pts = fill_positions[idx]
                # Convex hull of these n vertices (best edge structure
                # for the polyhedron they form).
                polyhedron_edges_3d(ax, pts, col,
                                    alpha=0.55 * alpha_scale, lw=0.95)
            overlays.append({"n": n_prime, "kind": "polyhedron",
                             "count": n_groups, "color": col})

    # Frustration intruders: highlight the `residue` electrons that
    # don't tile under the smallest frustrated prime.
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

    return overlays


# ---------------------------------------------------------------------------
# Scene composer
# ---------------------------------------------------------------------------

def _draw_scene(ax, el, label_overlays=True, marker_size=22):
    """Compose the full 3D volumetric scene on the given Axes3D."""
    cone_outline_3d(ax)

    # Nucleus at apex (bottom)
    ax.scatter([0], [0], [SCENE_Z_APEX], s=260, marker="*",
               color=NUCLEUS_COLOR, edgecolor="black", linewidth=0.8,
               zorder=30)

    # Electron placements: per-shell scatter, colored by block.
    pos_by_shell = all_electron_positions(el)
    fill = el.filling_shell
    fill_positions = None
    for sh, pos in pos_by_shell:
        if len(pos) == 0:
            continue
        c = SUBSHELL_COLORS[sh.block]
        # Filling-shell electrons get a slightly larger marker so they
        # stand out as the vertices of the overlay structures.
        s = marker_size * 1.35 if sh is fill else marker_size
        ax.scatter(pos[:, 0], pos[:, 1], pos[:, 2],
                   s=s, color=c, alpha=0.95,
                   edgecolor=LIBRARY["bg"], linewidth=0.4,
                   zorder=14)
        if sh is fill:
            fill_positions = pos

    # Cipher-prime geometric overlays built FROM filling-shell electrons.
    overlays = cipher_prime_overlays(ax, el, fill_positions,
                                     alpha_scale=1.0,
                                     show_labels=label_overlays)

    return overlays


def _decorate_axes(ax, el, view_label=""):
    """Tidy axes -- transparent background, neutral grid, no labels."""
    ax.set_xlim(-SCENE_R_BASE - 0.5, SCENE_R_BASE + 0.5)
    ax.set_ylim(-SCENE_R_BASE - 0.5, SCENE_R_BASE + 0.5)
    ax.set_zlim(SCENE_Z_APEX - 0.4, SCENE_Z_BASE + 0.4)
    # matplotlib 3D doesn't expose a clean "axis off"; just hide ticks
    # and panes.
    ax.set_xticks([]); ax.set_yticks([]); ax.set_zticks([])
    # Pane styling (dark)
    for pane in (ax.xaxis.pane, ax.yaxis.pane, ax.zaxis.pane):
        pane.set_facecolor(LIBRARY["bg"])
        pane.set_edgecolor(LIBRARY["border"])
        pane.set_alpha(0.85)
    ax.grid(False)
    if view_label:
        ax.set_title(view_label, fontsize=9, color=TYPO["secondary"], pad=4)


def render_3d_oblique(el, out_path, figsize=(10, 11), dpi=140,
                      include_legend=True):
    """Single oblique 3D headline rendering for an element."""
    fig = plt.figure(figsize=figsize)
    fig.patch.set_facecolor(LIBRARY["bg"])

    ax = fig.add_subplot(111, projection="3d")
    ax.set_facecolor(LIBRARY["bg"])

    overlays = _draw_scene(ax, el)

    # Standard oblique view: elev=18 azim=-58 -- shows apex+mouth+overlays.
    ax.view_init(elev=18, azim=-58)
    _decorate_axes(ax, el)

    # Title
    fill = el.filling_shell
    title = (f"{el.symbol} ({el.name}) -- v13_3D volumetric\n"
             f"filling shell: {fill.subshell}^{fill.occupancy}  "
             f"(factorization: {format_factorization(fill.occupancy)})")
    ax.set_title(title, fontsize=11, color=TYPO["primary"], pad=12)

    if include_legend:
        _add_legend(fig, overlays, el)

    fig.text(0.5, 0.02,
             "v13_3D volumetric rendering. Nucleus at apex (bottom); cone opens upward. "
             "Cipher-prime geometric structures overlaid at filling-shell z. "
             "Descriptive geometry; NOT predictive validation.",
             fontsize=6.8, color=TYPO["muted"], ha="center", style="italic")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=dpi, bbox_inches="tight",
                facecolor=LIBRARY["bg"])
    plt.close(fig)


def render_3d_4panel(el, out_path, figsize=(14, 13), dpi=140):
    """4-panel multi-view rendering: front, side, top, oblique."""
    fig = plt.figure(figsize=figsize)
    fig.patch.set_facecolor(LIBRARY["bg"])

    views = [
        ("oblique",  dict(elev=18,  azim=-58)),
        ("front",    dict(elev=2,   azim=-90)),
        ("side",     dict(elev=2,   azim=0)),
        ("top",      dict(elev=89,  azim=-90)),
    ]

    overlays = None
    for i, (vname, vargs) in enumerate(views):
        ax = fig.add_subplot(2, 2, i + 1, projection="3d")
        ax.set_facecolor(LIBRARY["bg"])
        o = _draw_scene(ax, el)
        if i == 0:
            overlays = o
        ax.view_init(**vargs)
        _decorate_axes(ax, el, view_label=vname)

    fill = el.filling_shell
    title = (f"{el.symbol} ({el.name}) -- v13_3D volumetric (4-view spot-check)\n"
             f"filling shell: {fill.subshell}^{fill.occupancy}  "
             f"(factorization: {format_factorization(fill.occupancy)})")
    fig.suptitle(title, fontsize=12.5, color=TYPO["primary"],
                 y=0.98, fontweight="bold")

    _add_legend(fig, overlays or [], el, y_top=0.07)

    fig.text(0.5, 0.012,
             "v13_3D volumetric rendering -- 4-view spot-check. Each panel is the "
             "same scene viewed from a different angle. Descriptive geometry; "
             "NOT predictive validation.",
             fontsize=6.5, color=TYPO["muted"], ha="center", style="italic")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=dpi, bbox_inches="tight",
                facecolor=LIBRARY["bg"])
    plt.close(fig)


def _add_legend(fig, overlays, el, y_top=0.10):
    """Compact bottom-strip legend for cipher-prime overlays + block."""
    ax = fig.add_axes([0.04, 0.01, 0.92, y_top - 0.005])
    ax.set_facecolor(LIBRARY["bg"])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)

    fill = el.filling_shell
    block_c = SUBSHELL_COLORS[fill.block]

    rows = [f"block: {fill.block}  ({fill.subshell})"]
    # Frustration line
    frust = [o for o in overlays if o["kind"] == "frust_intruder"]
    clean = [o for o in overlays if o["kind"] != "frust_intruder"]
    if clean:
        descr = " | ".join(
            f"n={o['n']}: {o['count']} {o['kind']}{'s' if o['count'] != 1 else ''}"
            for o in clean
        )
        rows.append(f"clean cipher-prime overlays at filling shell: {descr}")
    else:
        rows.append("clean cipher-prime overlays at filling shell: (none in vocabulary)")
    if frust:
        descr = " | ".join(
            f"n={o['n']}: residue {o['count']}" for o in frust
        )
        rows.append(f"frustration intruders (red asterisks): {descr}")

    for i, row in enumerate(rows):
        ax.text(0.005, 0.85 - i * 0.30, row,
                fontsize=7.6, color=block_c if i == 0 else TYPO["primary"],
                ha="left", va="center",
                fontweight="bold" if i == 0 else "normal")


# ---------------------------------------------------------------------------
# Worked examples (high-res)
# ---------------------------------------------------------------------------

WORKED_EXAMPLES = [
    (24, "cr", "user worked example: Z=24 Cr (d-block, 3d^5)"),
    (12, "mg", "simple s-block: Z=12 Mg (3s^2)"),
    (30, "zn", "filled d-block: Z=30 Zn (3d^10)"),
    (64, "gd", "half-filled 4f: Z=64 Gd (4f^7)"),
    (92, "u",  "actinide 5f: Z=92 U (5f^3)"),
]


def render_worked_examples(out_root):
    out_root.mkdir(parents=True, exist_ok=True)
    paths = []
    for Z, slug, _desc in WORKED_EXAMPLES:
        el = load_element_v13(Z)
        if el is None:
            print(f"  worked example Z={Z} {slug} -- element data missing",
                  flush=True)
            continue
        out_4p = out_root / f"{slug}_3d_volumetric_detail.png"
        render_3d_4panel(el, out_4p, figsize=(15, 14), dpi=170)
        paths.append(out_4p)
        print(f"  wrote {out_4p}", flush=True)
    return paths


# ---------------------------------------------------------------------------
# Overview grid (118 elements)
# ---------------------------------------------------------------------------

def _grid_position(Z):
    """Periodic-table (row, col) -- duplicated from v13_periodic_table_grid.py."""
    if 57 <= Z <= 71:
        return 9, 3 + (Z - 57)
    if 89 <= Z <= 103:
        return 10, 3 + (Z - 89)
    if Z == 1: return 1, 1
    if Z == 2: return 1, 18
    if 3 <= Z <= 4: return 2, Z - 2
    if 5 <= Z <= 10: return 2, Z + 8
    if 11 <= Z <= 12: return 3, Z - 10
    if 13 <= Z <= 18: return 3, Z
    if 19 <= Z <= 36: return 4, Z - 18
    if 37 <= Z <= 54: return 5, Z - 36
    if Z == 55: return 6, 1
    if Z == 56: return 6, 2
    if 72 <= Z <= 86: return 6, Z - 68
    if Z == 87: return 7, 1
    if Z == 88: return 7, 2
    if 104 <= Z <= 118: return 7, Z - 100
    return 11, 1


def render_overview_grid(out_path, embed_thumbnails=True):
    """118-element 3D-oblique thumbnail grid (similar shape to v13_periodic_table_grid).

    Each cell embeds the per-element oblique-view PNG as a thumbnail.
    """
    import matplotlib.image as mpimg
    from matplotlib.patches import Rectangle

    elements = list(all_elements_v13())
    if not elements:
        return

    n_cols = 18

    fig = plt.figure(figsize=(20, 11.5))
    fig.patch.set_facecolor(LIBRARY["bg"])

    fig.suptitle(
        "Cipher v13_3D -- volumetric thumbnail grid (118 elements)\n"
        "each cell: 3D oblique view of bicone + electrons + cipher-prime overlays",
        fontsize=15, color=TYPO["primary"], y=0.985, fontweight="bold")

    grid_ax = fig.add_axes([0.03, 0.06, 0.94, 0.86])
    grid_ax.set_facecolor(LIBRARY["bg"])
    grid_ax.set_xticks([]); grid_ax.set_yticks([])
    for s in grid_ax.spines.values():
        s.set_visible(False)

    cell_w = 1.0
    cell_h = 1.0
    row_offsets = {r: r for r in range(1, 8)}
    row_offsets[9] = 8.4
    row_offsets[10] = 9.4
    max_row = 10.5

    grid_ax.set_xlim(0.4, n_cols + 1.0)
    grid_ax.set_ylim(max_row + 0.3, 0.3)
    grid_ax.set_aspect("equal", adjustable="box")

    for p, ro in row_offsets.items():
        label = ("La" if p == 9 else "Ac" if p == 10 else f"P{p}")
        grid_ax.text(0.7, ro + 0.55, label, fontsize=8, color=TYPO["muted"],
                     ha="right", va="center")

    for el in elements:
        row, col = _grid_position(el.Z)
        ro = row_offsets.get(row, row)
        x0 = col + 0.05
        y0 = ro + 0.05

        block_c = SUBSHELL_COLORS[el.block]
        is_magic = (el.distance_to_magic == 0)
        border_c = NUCLEUS_COLOR if is_magic else block_c
        border_w = 1.5 if is_magic else 0.9

        grid_ax.add_patch(Rectangle(
            (x0, y0), cell_w - 0.1, cell_h - 0.1,
            facecolor=LIBRARY["bg_card"], edgecolor=border_c,
            linewidth=border_w, zorder=2))

        thumb_path = (el.folder / "v13_06_3d_volumetric.png")
        if embed_thumbnails and thumb_path.exists():
            try:
                img = mpimg.imread(str(thumb_path))
                h, w = img.shape[:2]
                y_top = int(h * 0.07)
                y_bot = int(h * 0.70)
                x_lf  = int(w * 0.10)
                x_rt  = int(w * 0.92)
                img_crop = img[y_top:y_bot, x_lf:x_rt].copy()
                # Contrast stretch: scene content sits at ~0.04-0.18
                # luminance over a 0.039 background -- imperceptible when
                # downsampled. Lift content above background.
                rgb = img_crop[..., :3]
                # Two-stage: floor the background, gamma-boost mid-tones
                rgb = np.clip((rgb - 0.038) * 18.0, 0.0, 1.0)
                rgb = np.power(rgb, 0.55)  # gamma < 1 brightens mid-tones
                img_crop[..., :3] = rgb
                step = max(1, max(img_crop.shape[:2]) // 110)
                img_small = img_crop[::step, ::step]
                grid_ax.imshow(
                    img_small,
                    extent=(x0 + 0.04, x0 + cell_w - 0.14,
                            y0 + cell_h - 0.10, y0 + 0.28),
                    aspect="auto", zorder=3, interpolation="bilinear",
                )
                del img, img_crop, img_small, rgb
            except Exception:
                pass

        grid_ax.text(x0 + 0.05, y0 + 0.05, str(el.Z),
                     fontsize=6.5, color=TYPO["muted"],
                     ha="left", va="top", zorder=5)
        grid_ax.text(x0 + (cell_w - 0.1) / 2, y0 + 0.20,
                     el.symbol, fontsize=11, color=block_c,
                     ha="center", va="top", fontweight="bold", zorder=5)

    fig.text(0.5, 0.030,
             "v13_3D volumetric thumbnail grid. Generated 2026-05-19 by v13_3d_volumetric.py. "
             "Descriptive geometry; not predictive.",
             fontsize=7.5, color=TYPO["muted"], ha="center", style="italic")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=160, facecolor=LIBRARY["bg"])
    plt.close(fig)


# ---------------------------------------------------------------------------
# Per-element renderers
# ---------------------------------------------------------------------------

def render_one(el, with_4panel=False):
    """Per-element: always the single oblique PNG; 4-panel only for
    explicitly requested elements (worked examples)."""
    out_oblique = el.folder / "v13_06_3d_volumetric.png"
    render_3d_oblique(el, out_oblique, figsize=(9, 10), dpi=130)
    if with_4panel:
        out_4p = el.folder / "v13_06_3d_volumetric_4panel.png"
        render_3d_4panel(el, out_4p, figsize=(14, 13), dpi=140)
    return out_oblique


WORKED_Z = {Z for (Z, _slug, _d) in WORKED_EXAMPLES}


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main(targets=None, skip_per_element=False, skip_overview=False,
         skip_examples=False):
    apply_library_theme()

    if not skip_per_element:
        elements = list(all_elements_v13()) if targets is None else targets
        total = len(elements)
        for i, el in enumerate(elements, 1):
            try:
                render_one(el, with_4panel=(el.Z in WORKED_Z))
                print(f"[{i:>3}/{total}] v13_3D Z={el.Z:>3} {el.symbol:>2} OK",
                      flush=True)
            except Exception as exc:  # noqa: BLE001
                print(f"[{i:>3}/{total}] v13_3D Z={el.Z:>3} {el.symbol:>2} FAIL: {exc}",
                      flush=True)

    if not skip_examples:
        examples_root = ELEMENTS_ROOT / "_v13_examples"
        render_worked_examples(examples_root)

    if not skip_overview:
        OVERVIEW_ROOT.mkdir(parents=True, exist_ok=True)
        out = OVERVIEW_ROOT / "3d_volumetric_grid.png"
        render_overview_grid(out)
        print(f"wrote overview {out}", flush=True)


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--pilot" in args:
        # Spot-check on the 5 worked elements first
        pilot = [load_element_v13(Z) for Z, _s, _d in WORKED_EXAMPLES]
        pilot = [el for el in pilot if el is not None]
        main(pilot, skip_overview=True, skip_examples=False)
    elif "--examples-only" in args:
        main(skip_per_element=True, skip_overview=True, skip_examples=False)
    elif "--overview-only" in args:
        main(skip_per_element=True, skip_overview=False, skip_examples=True)
    else:
        main()
