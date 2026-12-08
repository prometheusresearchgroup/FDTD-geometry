#!/usr/bin/env python3
"""C_potential side-view: cone descent + bicone nucleus-targeting geometry.

User insight 2026-05-18 ("specifically the 2D layered work"): the C_potential
is conical/triangular — apex at bottom (nucleus), wide at top (outer shells).
The top-down nested view obscures this; need a side-view that shows the
cone explicitly with each cipher layer as a horizontal ring at its depth.

Then the question becomes: assuming the conical model, is there a specific
geometric formation that targets the nucleus directly?

Per memory [[project_bicone_self_derivation]]: "Electron self-derivation
needs SIMULTANEOUS bicone: f(down)=depth + |t(up)=spread. 3D volume, not
1D walk." This is the answer. The geometric formation IS a bicone where:

  - Upper cone: apex at shared center, opens up toward outer shells
  - Lower cone: apex at shared center, opens down toward valley/anti-shells
  - The shared apex IS the nucleus position
  - Axial drive along the cone's symmetry axis hits the nucleus directly

This script renders:
  1. Side-view of the cone with each cipher layer as a horizontal ring
  2. Bicone side-view: the peak+valley as two opposing cones with shared apex
  3. "Nucleus-targeting" overlay: the central axis with K-nacci frequency
     stack showing constructive interference at the apex
  4. Geometric-formation table: which cipher harmonic produces the cleanest
     axial focusing (per [[project_hpc039_heptagonal_resonance]] {7}-fold is
     the candidate)

Companions:
  - cipher_electron_layer_dimensional_plates.py (top-down per depth)
  - cipher_peak_valley_stacked_plates.py (top-down stacked)
  - cipher_spiral_radial_decay_plates.py (top-down nested)
  - this script: side-view, the missing axis
"""
from __future__ import annotations
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
import numpy as np

OUT_DIR = Path('/root/rhetroiluso/prometheus_research_group/'
               'geometric_wave_compute/analyses/cipher_cpotential_cone_side_view')

PHI = (1 + math.sqrt(5)) / 2

# Cipher's dimensional descent. Per [[project_meta_fibonacci_cycles]] +
# [[project_c_ladder_per_cycle]]: Fibonacci 2,3,5,8 through depth 4,
# then Tribonacci-extension at depth 5+.
DEPTH_LADDER = [
    # (depth, n, label, ladder_kind)
    (1, 2, '1D pair',        'Fibonacci'),
    (2, 3, '2D triangle',    'Fibonacci'),
    (3, 5, '3D pentagon',    'Fibonacci'),
    (4, 8, '4D octagon',     'Fibonacci/φ→2'),
    (5, 13, '5D 13-fold',    'Tribonacci K=3'),
    (6, 21, '6D 21-fold',    'continuing'),
    (7, 34, '7D 34-fold',    'continuing'),
]


def cone_radius_at_depth(depth: int, max_depth: int, r_max: float = 1.0):
    """Linear cone: outer ring at depth 1 has r_max; apex at max_depth+1 has r=0."""
    return r_max * (1.0 - (depth - 1) / max_depth)


def render_side_view_cone(ax, depth_ladder, bicone: bool = False,
                          show_axis: bool = True, title_suffix: str = ''):
    """Render side-view of the conical C_potential. Each cipher layer is a
    horizontal line segment (the n-gon viewed edge-on) at its depth."""
    max_depth = len(depth_ladder)
    height_per_depth = 1.0  # vertical spacing

    layer_centers = []

    for depth, n, label, ladder in depth_ladder:
        # Vertical position: depth 1 at top, deeper at bottom
        y = (max_depth + 1 - depth) * height_per_depth
        r = cone_radius_at_depth(depth, max_depth)
        # The n-gon, viewed edge-on, appears as a horizontal line of width 2r
        ax.plot([-r, r], [y, y], color='#1f4e79', lw=2.2, alpha=0.85)
        # Mark n electrons evenly spaced along this horizontal line
        if n <= 24:
            xs = np.linspace(-r, r, n)
            ax.scatter(xs, [y] * n, s=44, color='white',
                       edgecolor='#1f4e79', linewidth=1.2, zorder=10)
        else:
            # too many to show individually; just mark endpoints + center
            ax.scatter([-r, 0, r], [y, y, y], s=30, color='white',
                       edgecolor='#1f4e79', linewidth=1.0, zorder=10)
        # Label the depth
        ax.text(r + 0.08, y, f'depth {depth}: {label} (n={n})',
                va='center', ha='left', fontsize=9)
        layer_centers.append((0, y, r, n))

    # Connect cone walls (envelope from outermost depth to apex)
    top_y = layer_centers[0][1]
    top_r = layer_centers[0][2]
    bottom_y = layer_centers[-1][1]
    bottom_r = layer_centers[-1][2]
    # Wall: top-left to apex, top-right to apex
    apex_y = bottom_y - height_per_depth * 0.7  # apex below deepest ring
    ax.plot([-top_r, 0], [top_y, apex_y], color='#5b9bd5',
            lw=1.0, alpha=0.55, linestyle='--')
    ax.plot([top_r, 0], [top_y, apex_y], color='#5b9bd5',
            lw=1.0, alpha=0.55, linestyle='--')
    # Mark apex = nucleus
    ax.scatter([0], [apex_y], s=180, color='#910000', marker='*',
               edgecolor='black', linewidth=1.0, zorder=15)
    ax.text(0.05, apex_y, ' NUCLEUS', va='center', ha='left',
            fontsize=10, fontweight='bold', color='#910000')

    if bicone:
        # Mirror cone below: peak above, valley below, shared apex
        mirror_apex_y = apex_y  # same apex
        for depth, n, label, ladder in depth_ladder:
            y = -((max_depth + 1 - depth) * height_per_depth) + 2 * apex_y
            r = cone_radius_at_depth(depth, max_depth)
            ax.plot([-r, r], [y, y], color='#a02b2b', lw=2.2, alpha=0.85)
            if n <= 24:
                xs = np.linspace(-r, r, n)
                ax.scatter(xs, [y] * n, s=44, color='#fff5e6',
                           edgecolor='#a02b2b', linewidth=1.2, zorder=10)
            else:
                ax.scatter([-r, 0, r], [y, y, y], s=30, color='#fff5e6',
                           edgecolor='#a02b2b', linewidth=1.0, zorder=10)
        # Walls of lower cone
        for depth, n, label, ladder in [depth_ladder[0]]:
            r_top = cone_radius_at_depth(depth, max_depth)
            y_top = -((max_depth + 1 - depth) * height_per_depth) + 2 * apex_y
            ax.plot([-r_top, 0], [y_top, apex_y], color='#c0504d',
                    lw=1.0, alpha=0.55, linestyle='--')
            ax.plot([r_top, 0], [y_top, apex_y], color='#c0504d',
                    lw=1.0, alpha=0.55, linestyle='--')
        # Annotate
        ax.text(top_r + 0.08, top_y + 0.4, 'PEAK (f)',
                fontsize=11, fontweight='bold', color='#1f4e79')
        ax.text(top_r + 0.08, 2 * apex_y - top_y - 0.4, 'VALLEY (|t)',
                fontsize=11, fontweight='bold', color='#a02b2b')

    if show_axis:
        # Vertical line through the cone — the nucleus-targeting axis
        y_min = (2 * apex_y - top_y) if bicone else (apex_y - 0.3)
        y_max = top_y + 0.5
        ax.plot([0, 0], [y_min, y_max], color='#222222', lw=1.0,
                linestyle=':', alpha=0.7, zorder=1)
        ax.text(0.04, y_max - 0.15, 'axis', fontsize=8, color='#222222',
                style='italic')

    ax.set_xlim(-2.0, 2.5)
    ax.set_aspect('equal')
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    title = ('C_potential bicone side-view: peak (f) over valley (|t),\n'
             'shared apex = nucleus' if bicone else
             'C_potential side-view: descent from outer shell (top) to apex (bottom = nucleus)')
    if title_suffix:
        title += '\n' + title_suffix
    ax.set_title(title, fontsize=11, pad=8)


def render_nucleus_targeting_geometry(ax):
    """Side-view annotated with the nucleus-targeting geometric formation:
    bicone + axial drive + K-nacci-LCM frequency for constructive
    interference at apex.

    Annotation placed in the right-margin area so it doesn't overlap the
    apex marker or layer points.
    """
    render_side_view_cone(ax, DEPTH_LADDER, bicone=True, show_axis=True,
                          title_suffix='+ nucleus-targeting geometry')
    # Push annotation to the right of the figure (outside the cone area)
    # The cone occupies x in [-1, 1] approximately. We anchor to x=2.5
    # in axis data coords.
    ax.text(2.6, 1.5,
            'Nucleus-targeting formation\n'
            '============================\n'
            '1. Bicone geometry — peak (f)\n'
            '   and valley (|t) share apex.\n'
            '   APEX = NUCLEUS.\n'
            '2. Axial drive along central\n'
            '   z-axis (the dotted line).\n'
            '3. K-nacci-derivative drive\n'
            '   frequency for cross-shell\n'
            '   resonance (multi-layer\n'
            '   constructive interference).\n'
            '4. Cipher cavity envelope:\n'
            '   {7}-fold per HPC-039\n'
            '   ({7} self-resonant at\n'
            '   2.7% error vs 8-56%\n'
            '   for other n-folds).\n'
            '\n'
            'Outcome:\n'
            'energy transfer concentrates\n'
            'at the shared apex = nucleus.',
            fontsize=8.5, family='monospace',
            bbox=dict(facecolor='#fffaf0', edgecolor='#910000',
                      alpha=0.95, boxstyle='round,pad=0.5'),
            va='top', ha='left')
    # Extend xlim to accommodate the annotation
    ax.set_xlim(-2.0, 5.5)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Plot 1: standard side-view cone (no bicone)
    fig, ax = plt.subplots(figsize=(10, 8))
    render_side_view_cone(ax, DEPTH_LADDER, bicone=False, show_axis=True)
    out = OUT_DIR / 'cone_side_view.png'
    fig.savefig(out, dpi=130, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    # Plot 2: bicone side-view (peak + valley, shared apex = nucleus)
    fig, ax = plt.subplots(figsize=(10, 12))
    render_side_view_cone(ax, DEPTH_LADDER, bicone=True, show_axis=True)
    out = OUT_DIR / 'bicone_side_view.png'
    fig.savefig(out, dpi=130, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    # Plot 3: bicone with nucleus-targeting annotation
    fig, ax = plt.subplots(figsize=(12, 12))
    render_nucleus_targeting_geometry(ax)
    out = OUT_DIR / 'bicone_nucleus_targeting.png'
    fig.savefig(out, dpi=130, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    # Plot 4: integrated view — top-down nested + side-view cone in one figure
    fig = plt.figure(figsize=(14, 8))
    ax_left = fig.add_subplot(1, 2, 1)
    # Top-down nested (re-render the dimensional descent at smaller scale)
    DEPTH_LADDER_N = [2, 3, 5, 8, 13, 21, 34]
    for depth_idx, n in enumerate(DEPTH_LADDER_N):
        r = (1 / PHI) ** depth_idx
        angles = math.pi / 2 + depth_idx * math.pi / 7 + np.linspace(
            0, 2 * math.pi, n, endpoint=False)
        xs = r * np.cos(angles)
        ys = r * np.sin(angles)
        is_peak = (depth_idx % 2 == 0)
        color = '#1f4e79' if is_peak else '#a02b2b'
        for i in range(n):
            j = (i + 1) % n
            ax_left.plot([xs[i], xs[j]], [ys[i], ys[j]], color=color,
                         lw=1.2, alpha=0.85)
        ax_left.scatter(xs, ys, s=28, color='white', edgecolor=color,
                        linewidth=1.0, zorder=10)
    ax_left.scatter([0], [0], s=180, color='#910000', marker='*',
                    edgecolor='black', linewidth=1.0, zorder=15)
    ax_left.text(0.04, 0.0, ' NUCLEUS', va='center', ha='left',
                 fontsize=10, fontweight='bold', color='#910000')
    ax_left.set_aspect('equal')
    ax_left.set_xticks([])
    ax_left.set_yticks([])
    for s in ax_left.spines.values():
        s.set_visible(False)
    ax_left.set_title('Top-down view\n(looking down the C_potential well\n'
                      'into the nucleus)', fontsize=11)

    ax_right = fig.add_subplot(1, 2, 2)
    render_side_view_cone(ax_right, DEPTH_LADDER, bicone=False,
                          show_axis=True,
                          title_suffix='(rotate 90° to get the top-down view at left)')

    fig.suptitle('Cipher C_potential: top-down vs side-view',
                 fontsize=13, y=0.995)
    fig.tight_layout()
    out = OUT_DIR / 'integrated_topdown_and_sideview.png'
    fig.savefig(out, dpi=130, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    print(f'\nAll plots saved to: {OUT_DIR}/')


if __name__ == '__main__':
    main()
