#!/usr/bin/env python3
"""Cipher 3D sphere trails per n — per-cipher-harmonic descent through C_potential.

User clarification 2026-05-18 (third pass):
  - Each cipher base n has its OWN trail through the C_potential cone.
  - n=2: a TRAIL of concentric circles (rings) at successive depths.
    Two electrons cannot form a sphere; the trail is the descent itself,
    each depth shown as a horizontal ring around the axis.
  - n=3: a TRAIL of CONNECTING spheres along the descent — 3-point spheres
    at each depth, vertically connected.
  - n=5, 8, 13, 21, 34: larger spheres along the descent, same pattern.
  - Sphere size grows with n (sqrt(n) baseline, with all spheres still
    fitting inside the cone's local width).
  - As we descend (apex at top → base at bottom), cone widens.

So the visualization shows seven trails:
  - One column per cipher n in {2, 3, 5, 8, 13, 21, 34}
  - Each column = its own C_potential cone with the n's trail through it
  - n=2 column: stack of concentric rings
  - n≥3 columns: stacks of spheres of size ∝ √n

Plus an integrated view: ALL trails in ONE cone, each n a different color,
so the user can see the simultaneous nested progression at each depth.

Companions:
  - cipher_3d_sphere_descent.py (one sphere per depth, varying k per depth)
  - cipher_cpotential_cone_side_view.py (2D side-view)
  - cipher_electron_layer_dimensional_plates.py (2D top-down per depth)

Cross-refs: [[project_bicone_self_derivation]],
  [[project_meta_fibonacci_cycles]], [[project_hpc039_heptagonal_resonance]],
  [[project_dimensional_counting_factors]] (shells = 2 n^2).
"""
from __future__ import annotations
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
import numpy as np
from scipy.spatial import ConvexHull

OUT_DIR = Path('/root/rhetroiluso/prometheus_research_group/'
               'geometric_wave_compute/analyses/cipher_3d_sphere_trails')

PHI = (1 + math.sqrt(5)) / 2

# The cipher's k vocabulary: Fibonacci then Tribonacci
N_VALUES = [2, 3, 5, 8, 13, 21, 34]
N_TRAIL_LAYERS = 6  # number of depths/rings/spheres per trail

# Per-n color
N_COLORS = {
    2:  '#910000',   # red — concentric rings
    3:  '#1f4e79',
    5:  '#2e75b6',
    8:  '#5b9bd5',
    13: '#5d6f7d',
    21: '#7f6000',
    34: '#403158',
}


def fibonacci_sphere_pts(r, n):
    """n points distributed via Fibonacci-spiral on a sphere of radius r."""
    indices = np.arange(0, n, dtype=float) + 0.5
    phi_a = np.arccos(1 - 2 * indices / n)
    theta = math.pi * (1 + math.sqrt(5)) * indices
    x = np.cos(theta) * np.sin(phi_a)
    y = np.sin(theta) * np.sin(phi_a)
    z = np.cos(phi_a)
    return r * np.column_stack([x, y, z])


def canonical_pts(r, n):
    """Use canonical polyhedron points where available; fall back to
    Fibonacci-sphere distribution otherwise."""
    if n == 2:
        return np.array([[0, 0, r], [0, 0, -r]])
    if n == 3:
        th = np.linspace(0, 2 * math.pi, 3, endpoint=False) + math.pi / 2
        return np.column_stack([r * np.cos(th), r * np.sin(th), np.zeros(3)])
    if n == 4:
        a = 1.0 / math.sqrt(3)
        return r * np.array([[a, a, a], [a, -a, -a], [-a, a, -a], [-a, -a, a]])
    if n == 5:
        eq_th = np.linspace(0, 2 * math.pi, 3, endpoint=False) + math.pi / 2
        eq = np.column_stack([r * np.cos(eq_th), r * np.sin(eq_th), np.zeros(3)])
        pol = np.array([[0, 0, r], [0, 0, -r]])
        return np.vstack([eq, pol])
    if n == 6:
        return r * np.array([[1, 0, 0], [-1, 0, 0],
                             [0, 1, 0], [0, -1, 0],
                             [0, 0, 1], [0, 0, -1]])
    if n == 8:
        a = 1.0 / math.sqrt(3)
        return r * np.array([
            [a, a, a], [a, a, -a], [a, -a, a], [a, -a, -a],
            [-a, a, a], [-a, a, -a], [-a, -a, a], [-a, -a, -a],
        ])
    if n == 12:
        g = PHI
        raw = np.array([
            [0, 1, g], [0, -1, g], [0, 1, -g], [0, -1, -g],
            [1, g, 0], [-1, g, 0], [1, -g, 0], [-1, -g, 0],
            [g, 0, 1], [g, 0, -1], [-g, 0, 1], [-g, 0, -1],
        ])
        return r * raw / np.linalg.norm(raw[0])
    if n == 13:
        ico = canonical_pts(r, 12)
        return np.vstack([ico, [[0, 0, 0]]])
    return fibonacci_sphere_pts(r, n)


def render_ring(ax, center_z, radius, color, lw=1.6, alpha=0.9, n_arc=80):
    """Horizontal ring at z=center_z, radius r."""
    th = np.linspace(0, 2 * math.pi, n_arc)
    x = radius * np.cos(th)
    y = radius * np.sin(th)
    z = np.full_like(th, center_z)
    ax.plot(x, y, z, color=color, lw=lw, alpha=alpha)


def render_sphere_shell(ax, center_z, radius, color, alpha=0.07,
                        n_lat=10, n_lon=18):
    """Translucent wireframe sphere shell."""
    u = np.linspace(0, 2 * math.pi, n_lon)
    v = np.linspace(0, math.pi, n_lat)
    x = radius * np.outer(np.cos(u), np.sin(v))
    y = radius * np.outer(np.sin(u), np.sin(v))
    z = radius * np.outer(np.ones_like(u), np.cos(v)) + center_z
    ax.plot_wireframe(x, y, z, color=color, alpha=alpha, lw=0.3)


def render_polyhedron_edges(ax, points, color, alpha=0.7, lw=1.1):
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


def cone_outline(ax, apex_z, base_z, base_r, color='#999999'):
    """Apex at top, base at bottom (= depth)."""
    th = np.linspace(0, 2 * math.pi, 64)
    ax.plot(base_r * np.cos(th), base_r * np.sin(th),
            np.full_like(th, base_z),
            color=color, alpha=0.45, lw=0.9)
    for phi in np.linspace(0, 2 * math.pi, 8, endpoint=False):
        ax.plot([0, base_r * math.cos(phi)],
                [0, base_r * math.sin(phi)],
                [apex_z, base_z],
                color=color, alpha=0.30, lw=0.6, linestyle='--')
    ax.scatter([0], [0], [apex_z], color='#910000', s=80, marker='^',
               edgecolor='black', linewidth=0.8, zorder=20)


def render_n_trail(ax, n, n_layers=N_TRAIL_LAYERS, r_cone_max=2.5,
                   axial_extent=6.0, sphere_scale_by_n=True):
    """Render trail for one cipher base n through its own cone.

    Cone: apex at z=axial_extent (top), base at z=0 (bottom, = depth).
    Trail: n_layers rings/spheres at successive depths.
    Sphere radius scales with cone-local width AND with sqrt(n) when
    sphere_scale_by_n is True (so n=34 spheres are visibly larger than n=3)."""
    cone_outline(ax, apex_z=axial_extent, base_z=0.0, base_r=r_cone_max)
    color = N_COLORS[n]

    # Per-trail size scale factor relative to other n's
    if sphere_scale_by_n:
        # Normalize so n=8 has scale=1 (mid-range); n=2 small, n=34 large
        size_factor = math.sqrt(n / 8.0)
    else:
        size_factor = 1.0

    # Stack n_layers from just below apex down to near base.
    # Layer i is at depth fraction (i+0.5)/n_layers (so layers are evenly
    # spaced and centered in their slice).
    centers = []
    radii = []
    for i in range(n_layers):
        depth_frac = (i + 0.5) / n_layers
        z_center = axial_extent * (1 - depth_frac)
        # Cone radius at this depth (apex=0, base=r_cone_max)
        r_cone_local = r_cone_max * depth_frac
        # Sphere radius: fill_factor * r_cone_local * size_factor, capped
        r_sphere = min(r_cone_local * 0.78 * size_factor,
                       r_cone_local * 0.92)
        r_sphere = max(r_sphere, 0.04)
        centers.append(z_center)
        radii.append(r_sphere)

    # Vertical axis through trail
    ax.plot([0, 0], [0, 0], [0, axial_extent],
            color='#444444', lw=0.8, linestyle=':', alpha=0.6)

    # Connecting line between successive sphere centers (the "trail")
    # For n=2 this is the through-line connecting all rings.
    ax.plot([0, 0], [0, 0], [centers[-1], centers[0]],
            color=color, lw=1.3, alpha=0.55, linestyle='-')

    for z_c, r_s in zip(centers, radii):
        if n == 2:
            # Concentric rings only — no sphere
            render_ring(ax, z_c, r_s, color, lw=2.0, alpha=0.95)
            # Mark the 2 antipodal "electrons" along the axis: technically
            # they sit on the axis, not at the ring's edge — but the ring is
            # the cipher's 2D footprint at that depth.
            ax.scatter([0, 0], [0, 0], [z_c, z_c],
                       s=24, color=color, edgecolor='black', linewidth=0.4,
                       zorder=11)
        else:
            # 3D sphere with n points (canonical polyhedron when known)
            render_sphere_shell(ax, z_c, r_s, color, alpha=0.06)
            pts = canonical_pts(r_s, n)
            pts_shifted = pts + np.array([0, 0, z_c])
            render_polyhedron_edges(ax, pts_shifted, color, alpha=0.65, lw=1.0)
            ax.scatter(pts_shifted[:, 0], pts_shifted[:, 1], pts_shifted[:, 2],
                       s=24, color='white', edgecolor=color, linewidth=0.9,
                       zorder=11)
            if n == 13:
                ax.scatter([0], [0], [z_c], s=60, color='#910000',
                           marker='*', edgecolor='black', linewidth=0.5,
                           zorder=14)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # --- Plot A: per-n trail grid (7 cones side-by-side) ---
    fig = plt.figure(figsize=(22, 7))
    for idx, n in enumerate(N_VALUES):
        ax = fig.add_subplot(1, len(N_VALUES), idx + 1, projection='3d')
        render_n_trail(ax, n, n_layers=N_TRAIL_LAYERS,
                       r_cone_max=2.5, axial_extent=6.0)
        kind = 'rings' if n == 2 else 'spheres'
        ax.set_title(f'n={n}\ntrail of {N_TRAIL_LAYERS} {kind}\n(size ∝ √(n/8))',
                     fontsize=10, pad=6)
        ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.set_zlim(0, 6.5)
        ax.set_xticks([]); ax.set_yticks([])
        ax.set_zlabel('depth →', fontsize=8)
        ax.view_init(elev=12, azim=-40)
    fig.suptitle(
        'Cipher 3D trails per n: each cipher base n descends through its own C_potential cone\n'
        'Apex (▲) at top; base (= depth) at bottom.  n=2 = concentric rings.  n≥3 = 3D spheres.  '
        'Sphere size grows with n (sqrt(n/8) scaling).',
        fontsize=12, y=0.99
    )
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    out = OUT_DIR / 'per_n_trails_grid.png'
    fig.savefig(out, dpi=120, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    # --- Plot B: integrated view, all trails in one cone ---
    fig = plt.figure(figsize=(13, 14))
    ax = fig.add_subplot(111, projection='3d')
    # Single cone large enough to host the largest n's trail
    r_cone_max = 3.5
    axial_extent = 7.0
    cone_outline(ax, apex_z=axial_extent, base_z=0.0, base_r=r_cone_max)
    # Vertical axis
    ax.plot([0, 0], [0, 0], [0, axial_extent],
            color='#222222', lw=0.9, linestyle=':', alpha=0.7)
    # Stack all n trails concentric at each depth — each n contributes a
    # nested sphere at the same z-position
    n_layers = N_TRAIL_LAYERS
    for i in range(n_layers):
        depth_frac = (i + 0.5) / n_layers
        z_center = axial_extent * (1 - depth_frac)
        r_cone_local = r_cone_max * depth_frac
        for n in N_VALUES:
            color = N_COLORS[n]
            size_factor = math.sqrt(n / 8.0)
            r_sphere = min(r_cone_local * 0.78 * size_factor,
                           r_cone_local * 0.92)
            r_sphere = max(r_sphere, 0.03)
            if n == 2:
                render_ring(ax, z_center, r_sphere, color, lw=1.6, alpha=0.85)
            else:
                pts = canonical_pts(r_sphere, n)
                pts_shifted = pts + np.array([0, 0, z_center])
                render_polyhedron_edges(ax, pts_shifted, color,
                                         alpha=0.45, lw=0.9)
                ax.scatter(pts_shifted[:, 0], pts_shifted[:, 1],
                           pts_shifted[:, 2],
                           s=14, color=color, edgecolor='black',
                           linewidth=0.3, zorder=10)
    ax.set_xlim(-4, 4); ax.set_ylim(-4, 4); ax.set_zlim(0, 7.5)
    ax.set_xticks([]); ax.set_yticks([])
    ax.view_init(elev=12, azim=-35)
    # Legend
    from matplotlib.lines import Line2D
    legend_handles = [Line2D([0], [0], color=N_COLORS[n], lw=2,
                              label=f'n={n}' + (' (rings)' if n == 2 else ''))
                       for n in N_VALUES]
    ax.legend(handles=legend_handles, loc='upper right', fontsize=10,
              frameon=True)
    ax.set_title(
        'Integrated view: ALL cipher n trails nested in ONE C_potential cone\n'
        'At each depth, every n contributes a sphere (or ring for n=2),\n'
        'all centered on the axis. Sphere size scales with n.',
        fontsize=12, pad=10
    )
    out = OUT_DIR / 'integrated_all_trails.png'
    fig.savefig(out, dpi=130, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    # --- Plot C: side-view of integrated (clearer for the cluster pattern) ---
    fig = plt.figure(figsize=(11, 14))
    ax = fig.add_subplot(111, projection='3d')
    cone_outline(ax, apex_z=axial_extent, base_z=0.0, base_r=r_cone_max)
    ax.plot([0, 0], [0, 0], [0, axial_extent],
            color='#222222', lw=0.9, linestyle=':', alpha=0.7)
    for i in range(n_layers):
        depth_frac = (i + 0.5) / n_layers
        z_center = axial_extent * (1 - depth_frac)
        r_cone_local = r_cone_max * depth_frac
        for n in N_VALUES:
            color = N_COLORS[n]
            size_factor = math.sqrt(n / 8.0)
            r_sphere = min(r_cone_local * 0.78 * size_factor,
                           r_cone_local * 0.92)
            r_sphere = max(r_sphere, 0.03)
            if n == 2:
                render_ring(ax, z_center, r_sphere, color, lw=1.6, alpha=0.85)
            else:
                pts = canonical_pts(r_sphere, n)
                pts_shifted = pts + np.array([0, 0, z_center])
                render_polyhedron_edges(ax, pts_shifted, color,
                                         alpha=0.50, lw=0.9)
    ax.set_xlim(-4, 4); ax.set_ylim(-4, 4); ax.set_zlim(0, 7.5)
    ax.view_init(elev=0, azim=0)
    ax.set_title(
        'Integrated trails — pure side view\n'
        '(apex at top = ▲; widening cone = descending C_potential)',
        fontsize=12, pad=8
    )
    out = OUT_DIR / 'integrated_all_trails_sideview.png'
    fig.savefig(out, dpi=130, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    print(f'\nAll plots saved to: {OUT_DIR}/')


if __name__ == '__main__':
    main()
