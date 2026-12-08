#!/usr/bin/env python3
"""3D sphere descent through C_potential cone — volumetric layering.

User insight 2026-05-18: extending the 2D layering to 3D volumetric spheres.
The C_potential is a cone with apex at top, base at bottom (= depth). At
each depth a sphere is placed with k points distributed on its surface
(k = Fibonacci ladder 2, 3, 5, 8 then Tribonacci 13, 21, 34).

User constraint:
  - k=2: NOT a sphere. Two electrons cannot form a sphere; they form a
    concentric ring / axial pair connecting electrons through the descent.
  - k>=3: actual 3D spheres with k points on the surface.
  - Sphere SIZE varies by k (larger k => larger sphere).
  - Visual outcome: a CLUSTERING of spheres at progressive depths inside
    the cone, with sizes scaling per k.

Point placements:
  - k=3: equilateral triangle on a great circle (D_3h-like)
  - k=4: tetrahedron (T_d)
  - k=5: trigonal bipyramid (D_3h: 3 equatorial + 2 axial)
  - k=6: octahedron (O_h)
  - k=7: pentagonal bipyramid (D_5h: 5 equatorial + 2 axial) or 7-point sphere
  - k=8: cube vertices (O_h) — alternative to square antiprism
  - k=12: icosahedron (I_h)
  - k=13: icosahedron + center (12 + 1)
  - k=20: dodecahedron (I_h)
  - k=21, k=34: Fibonacci-spiral / Thomson-minimum-energy point distribution

Companions:
  - cipher_cpotential_cone_side_view.py (2D side-view cone)
  - cipher_electron_layer_dimensional_plates.py (2D top-down per depth)
  - cipher_peak_valley_stacked_plates.py (2D k-stacked at constant radius)
  - cipher_spiral_radial_decay_plates.py (2D top-down with 1/phi decay)

Cross-refs: [[project_bicone_self_derivation]],
  [[project_meta_fibonacci_cycles]], [[project_recursive_eigenvalue_dimensions]]
  (phi^(D-2) scaling), [[project_cpotential_internal_topology]],
  [[project_hpc039_heptagonal_resonance]] ({7}-fold uniquely self-resonant).
"""
from __future__ import annotations
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np
from scipy.spatial import ConvexHull

OUT_DIR = Path('/root/rhetroiluso/prometheus_research_group/'
               'geometric_wave_compute/analyses/cipher_3d_sphere_descent')

PHI = (1 + math.sqrt(5)) / 2

# Cipher Fibonacci-then-Tribonacci ladder (the user's descent sequence)
LADDER = [
    # (depth, k, label)
    (1, 2,  'depth 1: pair/dimer (k=2 — concentric ring, NOT sphere)'),
    (2, 3,  'depth 2: triangle (k=3)'),
    (3, 5,  'depth 3: trigonal bipyramid (k=5)'),
    (4, 8,  'depth 4: cube (k=8)'),
    (5, 13, 'depth 5: icosahedron+center (k=13, Tribonacci kick-in)'),
    (6, 21, 'depth 6: Fibonacci-sphere (k=21)'),
    (7, 34, 'depth 7: Fibonacci-sphere (k=34)'),
]


# --- Point-placement functions per k ---

def pts_dimer(r):
    """k=2 — two antipodal points (poles)."""
    return np.array([[0, 0, r], [0, 0, -r]])


def pts_triangle(r):
    """k=3 — equilateral triangle on equator."""
    th = np.linspace(0, 2*math.pi, 3, endpoint=False) + math.pi/2
    return np.column_stack([r*np.cos(th), r*np.sin(th), np.zeros(3)])


def pts_tetrahedron(r):
    """k=4 — tetrahedron."""
    a = 1.0/math.sqrt(3)
    pts = np.array([[a, a, a], [a, -a, -a], [-a, a, -a], [-a, -a, a]])
    return pts * r / np.linalg.norm(pts[0])


def pts_trig_bipyramid(r):
    """k=5 — 3 equatorial + 2 axial (D_3h)."""
    eq = np.column_stack([
        r*np.cos(np.linspace(0, 2*math.pi, 3, endpoint=False)+math.pi/2),
        r*np.sin(np.linspace(0, 2*math.pi, 3, endpoint=False)+math.pi/2),
        np.zeros(3),
    ])
    pol = np.array([[0, 0, r], [0, 0, -r]])
    return np.vstack([eq, pol])


def pts_octahedron(r):
    """k=6 — octahedron."""
    return np.array([
        [r, 0, 0], [-r, 0, 0],
        [0, r, 0], [0, -r, 0],
        [0, 0, r], [0, 0, -r],
    ])


def pts_pent_bipyramid(r):
    """k=7 — pentagonal bipyramid (D_5h)."""
    eq = np.column_stack([
        r*np.cos(np.linspace(0, 2*math.pi, 5, endpoint=False)+math.pi/2),
        r*np.sin(np.linspace(0, 2*math.pi, 5, endpoint=False)+math.pi/2),
        np.zeros(5),
    ])
    pol = np.array([[0, 0, r], [0, 0, -r]])
    return np.vstack([eq, pol])


def pts_cube(r):
    """k=8 — cube vertices."""
    a = 1.0/math.sqrt(3)
    return r * np.array([
        [a, a, a], [a, a, -a], [a, -a, a], [a, -a, -a],
        [-a, a, a], [-a, a, -a], [-a, -a, a], [-a, -a, -a],
    ])


def pts_icosahedron(r):
    """k=12 — icosahedron."""
    g = PHI
    raw = np.array([
        [0, 1, g], [0, -1, g], [0, 1, -g], [0, -1, -g],
        [1, g, 0], [-1, g, 0], [1, -g, 0], [-1, -g, 0],
        [g, 0, 1], [g, 0, -1], [-g, 0, 1], [-g, 0, -1],
    ])
    return r * raw / np.linalg.norm(raw[0])


def pts_ico_plus_center(r):
    """k=13 — icosahedron + 1 center atom (per cipher 13-ladder)."""
    ico = pts_icosahedron(r)
    return np.vstack([ico, [[0, 0, 0]]])


def pts_fibonacci_sphere(r, k):
    """k points distributed via Fibonacci-spiral / golden-angle method.
    Used for k that don't have a canonical regular polyhedron (e.g., 21, 34)."""
    indices = np.arange(0, k, dtype=float) + 0.5
    phi_arr = np.arccos(1 - 2*indices/k)
    theta = math.pi * (1 + math.sqrt(5)) * indices
    x = np.cos(theta) * np.sin(phi_arr)
    y = np.sin(theta) * np.sin(phi_arr)
    z = np.cos(phi_arr)
    return r * np.column_stack([x, y, z])


POINT_FUNCS = {
    2: pts_dimer,
    3: pts_triangle,
    4: pts_tetrahedron,
    5: pts_trig_bipyramid,
    6: pts_octahedron,
    7: pts_pent_bipyramid,
    8: pts_cube,
    12: pts_icosahedron,
    13: pts_ico_plus_center,
}


def points_for_k(r, k):
    fn = POINT_FUNCS.get(k)
    if fn is not None:
        return fn(r)
    return pts_fibonacci_sphere(r, k)


# --- Helper rendering ---

def render_sphere_surface(ax, center, radius, alpha=0.10, color='#5b9bd5',
                          n_lat=10, n_lon=18):
    """Translucent wireframe sphere shell at center with given radius."""
    u = np.linspace(0, 2*math.pi, n_lon)
    v = np.linspace(0, math.pi, n_lat)
    x = radius * np.outer(np.cos(u), np.sin(v)) + center[0]
    y = radius * np.outer(np.sin(u), np.sin(v)) + center[1]
    z = radius * np.outer(np.ones_like(u), np.cos(v)) + center[2]
    ax.plot_wireframe(x, y, z, color=color, alpha=alpha, lw=0.4)


def render_polyhedron_edges(ax, points, color='#1f4e79', alpha=0.7, lw=1.4):
    """Convex-hull edges of point set."""
    if len(points) < 4:
        # ConvexHull needs >=4 points in 3D; for fewer, just connect pairwise
        for i in range(len(points)):
            for j in range(i+1, len(points)):
                ax.plot(*zip(points[i], points[j]),
                        color=color, alpha=alpha, lw=lw)
        return
    try:
        hull = ConvexHull(points)
        edges = set()
        for simplex in hull.simplices:
            for i in range(3):
                a, b = sorted([simplex[i], simplex[(i+1) % 3]])
                edges.add((a, b))
        for a, b in edges:
            ax.plot(*zip(points[a], points[b]),
                    color=color, alpha=alpha, lw=lw)
    except Exception:
        # Degenerate (coplanar etc.) — fall back to pairwise
        for i in range(len(points)):
            for j in range(i+1, len(points)):
                ax.plot(*zip(points[i], points[j]),
                        color=color, alpha=alpha*0.5, lw=lw*0.6)


def cone_outline(ax, apex, base_z, base_r, n_arc=64, color='#999999'):
    """Draw cone outline: vertical edges + apex point + base circle."""
    # Base circle
    th = np.linspace(0, 2*math.pi, n_arc)
    bx = base_r * np.cos(th)
    by = base_r * np.sin(th)
    bz = np.full_like(th, base_z)
    ax.plot(bx, by, bz, color=color, alpha=0.45, lw=0.9)
    # Sample cone-edge lines from apex to base at 8 azimuthal angles
    for phi in np.linspace(0, 2*math.pi, 8, endpoint=False):
        ax.plot([apex[0], base_r*math.cos(phi)],
                [apex[1], base_r*math.sin(phi)],
                [apex[2], base_z],
                color=color, alpha=0.30, lw=0.6, linestyle='--')
    # Apex marker
    ax.scatter([apex[0]], [apex[1]], [apex[2]],
               color='#910000', s=80, marker='^', edgecolor='black',
               linewidth=0.8, zorder=20)


# --- Main 3D descent view ---

def render_cone_descent(ax, ladder, max_depth, r_cone_max=4.0,
                        depth_spacing=1.3, fill_factor=0.85):
    """Render the C_potential cone with one sphere per depth.

    Apex at top (z = top), base at bottom (z = bottom = depth).
    Each sphere's radius scales with the cone's local width at that depth,
    times fill_factor. k=2 is rendered as a vertical pair (concentric ring
    at that height) instead of a sphere."""
    max_d = max_depth
    z_apex = (max_d) * depth_spacing
    z_base = 0.0

    cone_outline(ax, apex=(0, 0, z_apex), base_z=z_base,
                 base_r=r_cone_max)

    # Sphere centers + radii per depth
    for depth, k, label in ladder:
        # z position: depth 1 just below apex, depth max_d at base
        depth_frac = depth / max_d  # 0..1
        z_center = z_apex - depth_frac * (z_apex - z_base)
        # Local cone width at this z
        r_cone_local = r_cone_max * depth_frac
        # Sphere radius: fill_factor of local cone width, scaled by sqrt(k)
        # (more electrons -> larger surface => slightly bigger sphere, capped
        # at the cone wall)
        sqrt_k_scale = math.sqrt(k / 8.0)  # normalize so k=8 -> 1
        r_sphere = min(r_cone_local * fill_factor,
                       r_cone_local * fill_factor * sqrt_k_scale * 1.2)
        # Avoid pinch at top (apex)
        r_sphere = max(r_sphere, 0.06)

        # Get points
        pts = points_for_k(r_sphere, k)
        pts_shifted = pts + np.array([0, 0, z_center])

        # Special k=2 rendering: just two points + axial line (concentric ring,
        # not a sphere)
        if k == 2:
            ax.plot(pts_shifted[:, 0], pts_shifted[:, 1], pts_shifted[:, 2],
                    color='#910000', lw=2.5, alpha=0.9)
            ax.scatter(pts_shifted[:, 0], pts_shifted[:, 1], pts_shifted[:, 2],
                       s=70, color='white', edgecolor='#910000', linewidth=1.4,
                       zorder=12)
            ax.text(r_sphere + 0.2, 0, z_center, f'k=2 pair',
                    fontsize=8.5, color='#910000', va='center')
        else:
            # Translucent sphere shell
            render_sphere_surface(ax, (0, 0, z_center), r_sphere,
                                   alpha=0.07, color='#2e75b6')
            # Polyhedron edges from convex hull
            render_polyhedron_edges(ax, pts_shifted, color='#1f4e79',
                                     alpha=0.75, lw=1.3)
            # Point markers
            ax.scatter(pts_shifted[:, 0], pts_shifted[:, 1], pts_shifted[:, 2],
                       s=42, color='white', edgecolor='#1f4e79', linewidth=1.0,
                       zorder=12)
            # Highlight the center point if k=13 (ico+center)
            if k == 13:
                # The last point in pts_ico_plus_center is the center atom
                ax.scatter([0], [0], [z_center],
                           s=110, color='#910000', marker='*',
                           edgecolor='black', linewidth=0.8, zorder=15)
            ax.text(r_sphere + 0.2, 0, z_center,
                    f'k={k}, r={r_sphere:.2f}',
                    fontsize=8.5, color='#1f4e79', va='center')

    # Vertical axis through everything
    ax.plot([0, 0], [0, 0], [z_base, z_apex],
            color='#444444', lw=1.0, linestyle=':', alpha=0.7)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    max_depth = max(d for d, _, _ in LADDER)

    # --- Plot A: 3D cone descent with all spheres ---
    fig = plt.figure(figsize=(12, 14))
    ax = fig.add_subplot(111, projection='3d')
    render_cone_descent(ax, LADDER, max_depth=max_depth,
                        r_cone_max=4.0, depth_spacing=1.4)
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.set_zlim(0, (max_depth + 0.7) * 1.4)
    ax.view_init(elev=10, azim=-40)
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z (apex at top)')
    ax.set_title(
        'Cipher 3D sphere descent through C_potential\n'
        'Apex (red ▲) at top; base at bottom = depth.  '
        'k=2 = concentric pair (red line, axial); k≥3 = sphere with k vertices.\n'
        'Sphere radius scales with depth (cone-widening) and √k (electron count).',
        fontsize=11, pad=8)
    out = OUT_DIR / 'cone_descent_3d.png'
    fig.savefig(out, dpi=130, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    # --- Plot B: side-on perspective (more like the 2D side-view) ---
    fig = plt.figure(figsize=(11, 14))
    ax = fig.add_subplot(111, projection='3d')
    render_cone_descent(ax, LADDER, max_depth=max_depth,
                        r_cone_max=4.0, depth_spacing=1.4)
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.set_zlim(0, (max_depth + 0.7) * 1.4)
    ax.view_init(elev=0, azim=0)  # near-pure side view
    ax.set_title(
        'Same descent, near-pure side view (rotate to confirm apex at top, base wider)',
        fontsize=11, pad=8)
    out = OUT_DIR / 'cone_descent_3d_sideview.png'
    fig.savefig(out, dpi=130, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    # --- Plot C: top-down (looking down the cone axis from apex through base) ---
    fig = plt.figure(figsize=(11, 11))
    ax = fig.add_subplot(111, projection='3d')
    render_cone_descent(ax, LADDER, max_depth=max_depth,
                        r_cone_max=4.0, depth_spacing=1.4)
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.set_zlim(0, (max_depth + 0.7) * 1.4)
    ax.view_init(elev=88, azim=-90)  # near-pure top-down
    ax.set_title(
        'Top-down view (looking down the C_potential axis from above the apex)\n'
        'Concentric spheres of varying k visible as nested rings.',
        fontsize=11, pad=8)
    out = OUT_DIR / 'cone_descent_3d_topdown.png'
    fig.savefig(out, dpi=130, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    # --- Plot D: per-sphere comparison grid (one cell per k, no cone) ---
    n_spheres = sum(1 for d, k, _ in LADDER if k >= 3)
    # Layout: 2x4 grid covering k=3,5,8,13,21,34 plus the k=2 pair
    fig = plt.figure(figsize=(14, 8))
    cols = 4
    rows = 2
    for idx, (depth, k, label) in enumerate(LADDER):
        ax = fig.add_subplot(rows, cols, idx + 1, projection='3d')
        r = 1.0
        pts = points_for_k(r, k)
        if k == 2:
            ax.plot(pts[:, 0], pts[:, 1], pts[:, 2],
                    color='#910000', lw=2.5)
            ax.scatter(pts[:, 0], pts[:, 1], pts[:, 2],
                       s=80, color='white', edgecolor='#910000', linewidth=1.5)
        else:
            render_sphere_surface(ax, (0, 0, 0), r, alpha=0.08,
                                  color='#2e75b6')
            render_polyhedron_edges(ax, pts, color='#1f4e79', alpha=0.8)
            ax.scatter(pts[:, 0], pts[:, 1], pts[:, 2],
                       s=44, color='white', edgecolor='#1f4e79', linewidth=1.1)
            if k == 13:
                ax.scatter([0], [0], [0], s=110, color='#910000',
                           marker='*', edgecolor='black', linewidth=0.8)
        ax.set_xlim(-1.2, 1.2)
        ax.set_ylim(-1.2, 1.2)
        ax.set_zlim(-1.2, 1.2)
        ax.set_box_aspect((1, 1, 1))
        ax.view_init(elev=20, azim=-50)
        ax.set_title(f'depth {depth}: k={k}', fontsize=10)
        ax.set_xticks([]); ax.set_yticks([]); ax.set_zticks([])
    # Hide unused subplots
    for idx in range(len(LADDER), rows * cols):
        ax = fig.add_subplot(rows, cols, idx + 1)
        ax.axis('off')
    fig.suptitle('Cipher sphere-per-depth comparison grid (canonical polyhedron at each k)',
                 fontsize=13, y=0.99)
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    out = OUT_DIR / 'sphere_per_depth_grid.png'
    fig.savefig(out, dpi=130, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    # --- Plot E: zoomed-in 3D cluster showing the natural sphere overlap ---
    # When sphere radii are proportional to sqrt(k) and depths are stacked
    # close together, the spheres overlap visibly — the "clustering" the user
    # described.
    fig = plt.figure(figsize=(12, 14))
    ax = fig.add_subplot(111, projection='3d')
    render_cone_descent(ax, LADDER, max_depth=max_depth,
                        r_cone_max=4.5, depth_spacing=1.0,  # tighter
                        fill_factor=1.0)  # spheres fill local cone width
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.set_zlim(0, max_depth + 1)
    ax.view_init(elev=12, azim=-35)
    ax.set_title(
        'Cipher 3D cluster descent: spheres tightly packed, overlapping at\n'
        'depth boundaries.  This is the "clustering of spheres of varying\n'
        'sizes" view — each k-sphere occupies its cone-slice volume.',
        fontsize=11, pad=8)
    out = OUT_DIR / 'cone_descent_cluster.png'
    fig.savefig(out, dpi=130, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    print(f'\nAll plots saved to: {OUT_DIR}/')


if __name__ == '__main__':
    main()
