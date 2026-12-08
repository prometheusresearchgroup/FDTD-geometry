#!/usr/bin/env python3
"""Cipher electron-layer 2D projection visualization across dimensional depths.

User request 2026-05-18: as the cipher's electron layer descends in the
C_potential well, the effective n increases. The K-nacci ladder for cycle
recurrence orders is Fibonacci-derivative (2, 3, 5, 8, 13) up through 3D
depth, then Tribonacci-derivative (2, 4, 7, 13, 24) from 4D onward (per
[[project_meta_fibonacci_cycles]] + [[project_c_ladder_per_cycle]]).

This script plots each depth's electron-layer arrangement as a 2D plate
with the n points placed on a unit circle and edges drawn for each cipher
harmonic-skip k in {1, 2, 3, 5, 7, 11, 13} where applicable. The result
shows the geometric pattern that emerges when n electrons are projected to
2D under the cipher's harmonic vocabulary.

Companions:
- [[project_meta_fibonacci_cycles]]: cycle recurrence orders ARE Fibonacci
  (2,3,5,8,13). Peaks converge from phi to 2; frustration {5,7,9,11}.
- [[project_c_ladder_per_cycle]]: c-per-dim Fibonacci/8 for d<=3, Tribonacci
  for d>=4.
- [[project_meta_fibonacci_cycles]] + [[project_dimensional_counting_factors]]:
  shells = 2*n^2.
- [[project_spiral_topology_hypothesis]] + [[project_4d_triality_framerate_dynamics]]:
  4D = matter/antimatter triality; {7} = combination tone.
"""
from __future__ import annotations
import math
import os
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

OUT_DIR = Path('/root/rhetroiluso/prometheus_research_group/'
               'geometric_wave_compute/analyses/cipher_electron_layer_plates')

# Depth -> (n_electrons, ladder_kind, label)
# Per user: Fibonacci to 3D, Tribonacci from 4D onward.
DEPTH_LADDER = [
    (1, 'depth-0 (1D linear)',  2, 'Fibonacci', 'pair / dimer'),
    (2, 'depth-1 (2D plane)',   3, 'Fibonacci', 'first triangle'),
    (3, 'depth-2 (3D space)',   5, 'Fibonacci', 'pentagonal pi-fold; first {5}'),
    (4, 'depth-3 (3D->4D)',     8, 'Fibonacci', 'octagonal; tau_8 -> 2 limit'),
    (5, 'depth-4 (4D)',        13, 'Tribonacci/K=3', 'thirteen-fold; cipher frustration'),
    (6, 'depth-5 (5D)',        21, 'Fibonacci-cont.', 'extension; transitional'),
    (7, 'depth-6 (6D)',        34, 'continuing',     '34-fold; biology flagellar C-ring'),
]

# Cipher harmonic-skip set: which "skips" between vertices to connect.
# k=1: edges of n-gon. k=2: first diagonal. k=3,5,7,11,13: cipher prime skips.
SKIP_SET = [1, 2, 3, 5, 7, 11, 13]
# Color per skip (light → dark for visibility)
SKIP_COLOR = {
    1:  '#2f7ed8',   # blue (n-gon edges)
    2:  '#910000',   # dark red
    3:  '#0d233a',   # nearly black
    5:  '#1aadce',   # cyan
    7:  '#492970',   # purple ({7} is special)
    11: '#f28f43',   # orange
    13: '#77a1e5',   # light blue
}


def plate_2d(ax, n, label):
    """Render one 2D plate showing n points + cipher-harmonic-skip lines."""
    # Points evenly distributed on unit circle, starting at top
    theta = np.linspace(0, 2 * math.pi, n, endpoint=False) + math.pi / 2
    xs = np.cos(theta)
    ys = np.sin(theta)

    # Draw cipher-harmonic-skip lines
    drawn_skips = []
    for k in SKIP_SET:
        if k >= n or k > n // 2:
            continue
        # For each starting vertex i, draw a line from i to (i+k) mod n
        # Skip k=n/2 if n is even (we'd draw each diameter twice)
        for i in range(n):
            j = (i + k) % n
            # Avoid duplicate lines (for diameter cases)
            pair = tuple(sorted((i, j)))
            if pair in [(0, 0)]:  # degenerate
                continue
            ax.plot([xs[i], xs[j]], [ys[i], ys[j]],
                    color=SKIP_COLOR[k], lw=0.9, alpha=0.7)
        drawn_skips.append(k)

    # Draw the points
    ax.scatter(xs, ys, s=60, color='white', edgecolor='black',
               linewidth=1.2, zorder=10)

    # Annotate harmonic-skip legend in upper-right
    legend_x = 1.05
    legend_y = 1.0
    ax.text(legend_x, legend_y, f'n={n}\nskips: {drawn_skips}',
            transform=ax.transAxes, va='top', ha='left',
            fontsize=8, family='monospace',
            bbox=dict(facecolor='white', edgecolor='gray', alpha=0.85))

    # Style
    ax.set_aspect('equal')
    ax.set_xlim(-1.3, 1.45)
    ax.set_ylim(-1.3, 1.3)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_title(label, fontsize=10, pad=4)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Composite: 7 plates in a 2x4 grid (last cell empty / annotated)
    fig, axes = plt.subplots(2, 4, figsize=(14, 8))
    axes_flat = axes.flatten()

    for ax, (depth_id, label, n, ladder, note) in zip(axes_flat, DEPTH_LADDER):
        plate_2d(ax, n, f'{label}  n={n} ({ladder})\n{note}')

    # Last (8th) cell: legend + framework annotation
    ax_last = axes_flat[-1]
    ax_last.axis('off')
    text = (
        "Cipher electron-layer descent\n"
        "================================\n"
        "  depths 1-3 : Fibonacci ladder\n"
        "             (2, 3, 5, 8)\n"
        "  depth 4    : Tribonacci kick-in\n"
        "             (13 = K=3 limit)\n"
        "  depths 5+  : continuing ladder\n"
        "\n"
        "Skip-k lines (cipher harmonic vocabulary):\n"
    )
    ax_last.text(0.02, 0.95, text, transform=ax_last.transAxes,
                 va='top', ha='left', fontsize=10, family='monospace')
    legend_y = 0.40
    for k in SKIP_SET:
        ax_last.plot([0.05, 0.18], [legend_y, legend_y],
                     color=SKIP_COLOR[k], lw=2.2, transform=ax_last.transAxes,
                     clip_on=False)
        ax_last.text(0.21, legend_y, f'skip-{k} (cipher prime)' if k in (2, 3, 5, 7, 11, 13) else f'skip-{k} (n-gon edge)',
                     transform=ax_last.transAxes, va='center', fontsize=9,
                     family='monospace')
        legend_y -= 0.06

    fig.suptitle('Cipher electron-layer 2D projection across dimensional depths',
                 fontsize=14, y=0.99)
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    composite_path = OUT_DIR / 'cipher_electron_layer_plates_composite.png'
    fig.savefig(composite_path, dpi=120, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {composite_path}')

    # Per-depth high-res plates for closer inspection
    for depth_id, label, n, ladder, note in DEPTH_LADDER:
        fig, ax = plt.subplots(figsize=(6, 6))
        plate_2d(ax, n, f'{label}\nn={n} ({ladder}) — {note}')
        out = OUT_DIR / f'plate_depth_{depth_id:02d}_n{n:02d}.png'
        fig.tight_layout()
        fig.savefig(out, dpi=130, bbox_inches='tight')
        plt.close(fig)
        print(f'wrote {out}')

    # Extra: phi-spiral overlay for depths 1-4 (Fibonacci ladder), showing
    # the cipher's prediction that points converge from phi to 2.
    fig, ax = plt.subplots(figsize=(8, 8))
    PHI = (1 + math.sqrt(5)) / 2
    # phi-spiral arms parametrized by k=0..6
    for depth_id, label, n, ladder, note in DEPTH_LADDER[:4]:
        theta = np.linspace(0, 2 * math.pi, n, endpoint=False) + math.pi / 2
        r = 1.0 + (depth_id - 1) * 0.35  # radial offset per depth
        xs = r * np.cos(theta)
        ys = r * np.sin(theta)
        ax.scatter(xs, ys, s=80 - depth_id * 8, label=f'n={n} ({label})')
        for i in range(n):
            j = (i + 1) % n
            ax.plot([xs[i], xs[j]], [ys[i], ys[j]],
                    color='gray', lw=0.6, alpha=0.5)
    ax.set_aspect('equal')
    ax.set_title('Cipher electron-layer descent (Fibonacci depths 1-4)\n'
                 'concentric n-gons; outer = depth-3 (n=8), inner = depth-0 (n=2)')
    ax.legend(loc='upper right', fontsize=9)
    ax.set_xlim(-2.3, 2.3)
    ax.set_ylim(-2.3, 2.3)
    ax.set_xticks([])
    ax.set_yticks([])
    out = OUT_DIR / 'concentric_fibonacci_descent.png'
    fig.savefig(out, dpi=130, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    print(f'\nAll plots saved to: {OUT_DIR}/')


if __name__ == '__main__':
    main()
