#!/usr/bin/env python3
"""Cipher angled-slice tomographic projection visualization.

User insight 2026-05-18 (final pass on the 2D-projection sequence):
  Instead of top-down 2D plates, project each electron-shell through an
  ANGLED slice plane and capture the 2D footprint. The tilt of the slice
  plane is cipher-derived:
    - 3D slices: tilt slope = φ = 1.618  (arctan(1.618) ≈ 58.28° from horizontal)
    - 4D slices: tilt slope = 1.707      (arctan(1.707) ≈ 59.65° from horizontal)

  By rotating the slice plane azimuthally around the vertical axis, each
  rotation captures a different subset of the electrons on the shell.
  E.g., 20 electrons total → one slice angle captures 5, another captures
  6, etc. The collection of slices forms a tomographic "map" of the full
  3D arrangement.

This is analogous to the F-DISP-1 photonic-dispersion test, but here we
simulate the geometric projection in software for any cipher shape.

Companions:
  - F-DISP-1 pre-registration at
    `prometheus_research_group/geometric_phononic_generation/tests/test_f_disp_1_photonic_dispersion_description.md`
  - cipher_3d_sphere_trails_per_n.py (the trails visualization)
  - cipher_cpotential_cone_side_view.py (2D side-view)

Cross-refs: [[project_meta_fibonacci_cycles]] (cycle ratios converge to 2;
  φ = 1.618 is 3D-domain), [[project_recursive_eigenvalue_dimensions]]
  (φ^(D-2) dimensional scaling), [[project_dimensional_fan_correction]]
  (fan/triangle-on-side flattening to next dim's floor),
  [[project_cpotential_internal_topology]].
"""
from __future__ import annotations
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
import numpy as np

OUT_DIR = Path('/root/rhetroiluso/prometheus_research_group/'
               'geometric_wave_compute/analyses/cipher_angled_slice_tomography')

PHI = (1 + math.sqrt(5)) / 2

# Per-dimension cipher tilt ratios (user-specified)
DIM_TILT = {
    '3D': 1.618,   # φ; arctan ≈ 58.28°
    '4D': 1.707,   # ≈ 1 + 1/√2; arctan ≈ 59.65°
}


def tilt_to_normal(tilt_slope, azimuth_rad):
    """Slice plane normal: tilted by arctan(slope) from horizontal at the
    given azimuth angle around the z-axis. Returns unit vector."""
    angle_from_horizontal = math.atan(tilt_slope)
    # Normal vector: tilted plane normal is perpendicular to the tilt axis
    # We want a plane whose normal has:
    #   - vertical component cos(angle_from_horiz)  (since the plane tilts
    #     UP from horizontal, the normal tilts AWAY from vertical by the
    #     SAME angle)
    # Actually: if plane makes angle θ with horizontal, its normal makes
    # angle (90° - θ) with horizontal = θ with vertical.
    # We want plane steep at θ=58° from horizontal, so normal at 58° from
    # vertical (i.e., near-horizontal).
    n_z = math.cos(angle_from_horizontal)
    n_horiz = math.sin(angle_from_horizontal)
    n_x = n_horiz * math.cos(azimuth_rad)
    n_y = n_horiz * math.sin(azimuth_rad)
    n = np.array([n_x, n_y, n_z])
    return n / np.linalg.norm(n)


# --- Cipher shape generators (vertex sets on unit sphere) ---

def pts_icosahedron(r=1.0):
    g = PHI
    raw = np.array([
        [0, 1, g], [0, -1, g], [0, 1, -g], [0, -1, -g],
        [1, g, 0], [-1, g, 0], [1, -g, 0], [-1, -g, 0],
        [g, 0, 1], [g, 0, -1], [-g, 0, 1], [-g, 0, -1],
    ])
    return r * raw / np.linalg.norm(raw[0])


def pts_dodecahedron(r=1.0):
    # 20 vertices: 8 cube + 12 from golden-ratio rectangles
    g = PHI
    inv_g = 1.0 / g
    raw = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                raw.append([sx, sy, sz])
    for sa in (-1, 1):
        for sb in (-1, 1):
            raw.append([0, sa * inv_g, sb * g])
            raw.append([sa * inv_g, sb * g, 0])
            raw.append([sa * g, 0, sb * inv_g])
    raw = np.array(raw)
    return r * raw / np.linalg.norm(raw[0])


def pts_cube(r=1.0):
    a = 1.0 / math.sqrt(3)
    return r * np.array([
        [a, a, a], [a, a, -a], [a, -a, a], [a, -a, -a],
        [-a, a, a], [-a, a, -a], [-a, -a, a], [-a, -a, -a],
    ])


def pts_fibonacci_sphere(n, r=1.0):
    indices = np.arange(0, n, dtype=float) + 0.5
    phi_arr = np.arccos(1 - 2 * indices / n)
    theta = math.pi * (1 + math.sqrt(5)) * indices
    x = np.cos(theta) * np.sin(phi_arr)
    y = np.sin(theta) * np.sin(phi_arr)
    z = np.cos(phi_arr)
    return r * np.column_stack([x, y, z])


SHAPES = {
    'cube (n=8)':         (pts_cube, 8),
    'icosahedron (n=12)': (pts_icosahedron, 12),
    'dodecahedron (n=20)': (pts_dodecahedron, 20),
    'fib-34 (n=34)':      (lambda r=1.0: pts_fibonacci_sphere(34, r), 34),
}


# --- Slicing logic ---

def capture_slice(points, normal, slab_thickness):
    """Return (captured_mask, projected_2d) where captured_mask says which
    points are within slab_thickness of the plane through origin with given
    normal, and projected_2d gives 2D coordinates in the slice plane's
    local frame."""
    # Plane is through origin, normal n. Signed distance: d = n · p.
    d = points @ normal
    captured = np.abs(d) <= slab_thickness / 2
    # Build 2D basis on the slice plane
    # Choose u = cross(normal, world-z); if degenerate, pick another
    world_z = np.array([0, 0, 1.0])
    u = np.cross(normal, world_z)
    if np.linalg.norm(u) < 1e-9:
        u = np.cross(normal, np.array([1.0, 0, 0]))
    u = u / np.linalg.norm(u)
    v = np.cross(normal, u)
    v = v / np.linalg.norm(v)
    # Project all points; captured ones go in proj_2d
    pp = points - np.outer(d, normal)  # foot of perpendicular onto plane
    proj_u = pp @ u
    proj_v = pp @ v
    proj_2d = np.column_stack([proj_u, proj_v])
    return captured, proj_2d, (u, v)


# --- Rendering ---

def render_3d_with_slice(ax, points, normal, captured_mask,
                         slab_thickness, color_main='#1f4e79',
                         color_captured='#910000'):
    """Render the 3D shape with all points, highlighting captured ones,
    and draw the slice plane."""
    # All points (small)
    pts_full = points
    pts_cap = points[captured_mask]
    ax.scatter(pts_full[:, 0], pts_full[:, 1], pts_full[:, 2],
               s=22, color='white', edgecolor=color_main, linewidth=0.8,
               zorder=10)
    if len(pts_cap):
        ax.scatter(pts_cap[:, 0], pts_cap[:, 1], pts_cap[:, 2],
                   s=58, color=color_captured, edgecolor='black',
                   linewidth=0.9, zorder=15)
    # Slice plane visualization: a quad of size ~2 along the u,v basis
    world_z = np.array([0, 0, 1.0])
    u = np.cross(normal, world_z)
    if np.linalg.norm(u) < 1e-9:
        u = np.cross(normal, np.array([1.0, 0, 0]))
    u = u / np.linalg.norm(u)
    v = np.cross(normal, u)
    v = v / np.linalg.norm(v)
    side = 1.4
    corners = np.array([
        side * (u + v),
        side * (-u + v),
        side * (-u - v),
        side * (u - v),
    ])
    xs = [c[0] for c in corners] + [corners[0, 0]]
    ys = [c[1] for c in corners] + [corners[0, 1]]
    zs = [c[2] for c in corners] + [corners[0, 2]]
    ax.plot(xs, ys, zs, color='#2e75b6', alpha=0.4, lw=1.0)
    # Translucent fill
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fill = Poly3DCollection([corners], alpha=0.10, facecolor='#5b9bd5',
                            edgecolor='#2e75b6')
    ax.add_collection3d(fill)
    # Normal arrow
    ax.plot([0, normal[0]], [0, normal[1]], [0, normal[2]],
            color='#5b9bd5', lw=1.4, alpha=0.6)
    # Unit sphere wireframe (faint)
    u_arr = np.linspace(0, 2 * math.pi, 16)
    v_arr = np.linspace(0, math.pi, 9)
    sx = np.outer(np.cos(u_arr), np.sin(v_arr))
    sy = np.outer(np.sin(u_arr), np.sin(v_arr))
    sz = np.outer(np.ones_like(u_arr), np.cos(v_arr))
    ax.plot_wireframe(sx, sy, sz, color='#cccccc', alpha=0.15, lw=0.3)


def render_2d_projection(ax, proj_2d, captured_mask,
                         color_captured='#910000'):
    """2D projection plot: captured points highlighted, others faint."""
    pp = proj_2d
    not_cap = ~captured_mask
    ax.scatter(pp[not_cap, 0], pp[not_cap, 1],
               s=18, color='white', edgecolor='#888888', linewidth=0.5,
               alpha=0.45)
    ax.scatter(pp[captured_mask, 0], pp[captured_mask, 1],
               s=60, color=color_captured, edgecolor='black', linewidth=0.8,
               zorder=10)
    # Mark center
    ax.scatter([0], [0], marker='+', s=80, color='#2e75b6', linewidth=1.5)
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.4, 1.4)
    ax.set_aspect('equal')
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_edgecolor('#cccccc')


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    SLAB_THICKNESS = 0.35  # how thick the slab is along the normal direction
    AZIMUTHS_DEG = [0, 30, 60, 90, 120, 150]   # 6 azimuthal positions
    AZIMUTHS = [math.radians(a) for a in AZIMUTHS_DEG]

    for dim_label, tilt in DIM_TILT.items():
        for shape_label, (pts_fn, n) in SHAPES.items():
            pts = pts_fn(1.0)

            # Top row: 3D shape + slice plane at each azimuth
            # Bottom row: corresponding 2D projection of captured points
            n_az = len(AZIMUTHS)
            fig = plt.figure(figsize=(3.0 * n_az, 6.5))
            captured_counts = []
            for col, (az_deg, az) in enumerate(zip(AZIMUTHS_DEG, AZIMUTHS)):
                normal = tilt_to_normal(tilt, az)
                captured, proj_2d, _ = capture_slice(pts, normal,
                                                    SLAB_THICKNESS)
                n_cap = int(captured.sum())
                captured_counts.append(n_cap)

                ax3d = fig.add_subplot(2, n_az, col + 1, projection='3d')
                render_3d_with_slice(ax3d, pts, normal, captured,
                                     SLAB_THICKNESS)
                ax3d.set_xlim(-1.4, 1.4); ax3d.set_ylim(-1.4, 1.4)
                ax3d.set_zlim(-1.4, 1.4)
                ax3d.set_xticks([]); ax3d.set_yticks([]); ax3d.set_zticks([])
                ax3d.view_init(elev=15, azim=-50)
                ax3d.set_title(f'az={az_deg}°  →  {n_cap}/{n}', fontsize=9)

                ax2d = fig.add_subplot(2, n_az, n_az + col + 1)
                render_2d_projection(ax2d, proj_2d, captured)
                ax2d.set_title(f'2D capture (n={n_cap})', fontsize=9)

            angle_deg = math.degrees(math.atan(tilt))
            fig.suptitle(
                f'{dim_label} cipher angled-slice tomography on {shape_label}\n'
                f'tilt slope = {tilt} → slice plane at {angle_deg:.2f}° from horizontal; '
                f'slab thickness = {SLAB_THICKNESS}\n'
                f'Per-azimuth capture counts: {captured_counts} '
                f'(total electrons = {n})',
                fontsize=11, y=0.995
            )
            fig.tight_layout(rect=(0, 0, 1, 0.94))
            shape_slug = shape_label.split(' ')[0]
            out = OUT_DIR / f'tomography_{dim_label}_{shape_slug}.png'
            fig.savefig(out, dpi=110, bbox_inches='tight')
            plt.close(fig)
            print(f'wrote {out}')

    # Cross-dim comparison: 3D vs 4D tilt on dodecahedron (n=20)
    pts = pts_dodecahedron(1.0)
    fig = plt.figure(figsize=(14, 7))
    for row_idx, (dim_label, tilt) in enumerate(DIM_TILT.items()):
        for col, (az_deg, az) in enumerate(zip(AZIMUTHS_DEG[:4],
                                                AZIMUTHS[:4])):
            normal = tilt_to_normal(tilt, az)
            captured, proj_2d, _ = capture_slice(pts, normal, SLAB_THICKNESS)
            n_cap = int(captured.sum())
            ax = fig.add_subplot(2, 4, row_idx * 4 + col + 1)
            render_2d_projection(ax, proj_2d, captured)
            angle_deg = math.degrees(math.atan(tilt))
            ax.set_title(
                f'{dim_label} az={az_deg}° → {n_cap}/20\n'
                f'tilt={tilt} ({angle_deg:.1f}°)',
                fontsize=9
            )
    fig.suptitle(
        'Cross-dimension comparison on dodecahedron (n=20)\n'
        'Top row: 3D cipher tilt (slope 1.618).  Bottom row: 4D cipher tilt '
        '(slope 1.707).  Different angles capture different electron subsets.',
        fontsize=12, y=0.99
    )
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    out = OUT_DIR / 'crossdim_dodecahedron_n20.png'
    fig.savefig(out, dpi=120, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    # Aggregate map: sum of all-azimuth projections onto a single plate.
    # The "complete picture" the user wants.
    fig, axes = plt.subplots(1, len(SHAPES), figsize=(4 * len(SHAPES), 4.5))
    for ax, (shape_label, (pts_fn, n)) in zip(axes, SHAPES.items()):
        pts = pts_fn(1.0)
        any_captured = np.zeros(len(pts), dtype=bool)
        all_projections = []
        for az in np.linspace(0, 2 * math.pi, 36, endpoint=False):
            normal = tilt_to_normal(DIM_TILT['3D'], az)
            captured, proj_2d, _ = capture_slice(pts, normal, SLAB_THICKNESS)
            any_captured |= captured
            if captured.any():
                all_projections.append(proj_2d[captured])
        all_pts = (np.vstack(all_projections)
                   if all_projections else np.empty((0, 2)))
        ax.scatter(all_pts[:, 0], all_pts[:, 1], s=16,
                   color='#910000', alpha=0.45, edgecolor='black',
                   linewidth=0.2)
        ax.scatter([0], [0], marker='+', s=80, color='#2e75b6', linewidth=1.5)
        ax.set_xlim(-1.4, 1.4); ax.set_ylim(-1.4, 1.4)
        ax.set_aspect('equal')
        ax.set_xticks([]); ax.set_yticks([])
        ax.set_title(f'{shape_label}\n{any_captured.sum()}/{n} electrons hit '
                     f'in 36-azimuth sweep',
                     fontsize=10)
    fig.suptitle(
        '"Complete map" from 36-azimuth 3D-tilt sweep (tilt 1.618 ≈ 58.3°)\n'
        'Each red dot = an electron captured in some slice. The map shows the\n'
        'full 2D footprint of the 3D shape as projected through cipher-angled slices.',
        fontsize=12, y=1.0
    )
    fig.tight_layout()
    out = OUT_DIR / 'aggregate_map_3D_tilt.png'
    fig.savefig(out, dpi=120, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    print(f'\nAll plots saved to: {OUT_DIR}/')


if __name__ == '__main__':
    main()
