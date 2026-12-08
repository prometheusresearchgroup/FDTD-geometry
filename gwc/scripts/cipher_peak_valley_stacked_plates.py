#!/usr/bin/env python3
"""Cipher peak+valley stacked 2D visualization — subdivision view.

User insight 2026-05-18: the 2D stacked representation gives a clean
combined view of BOTH the peak and the valley of each cipher harmonic
component. Each "layer" of the spiral has a fundamental n-fold geometry;
stacking k copies (alternating peak vs valley = rotated by π/n half-period)
makes the wave's full positive+negative cycle visible in 2D.

So for each cipher base n ∈ {2, 3, 5, 7, 8, 11, 13}:
  - k=1: bare n-gon (peak only)
  - k=2: n-gon + rotated-by-π/n n-gon (peak + valley)
       n=2 → 2+2 = 4 electrons, two diameters at 90°
       n=3 → 3+3 = 6 electrons, Star of David
       n=5 → 5+5 = 10 electrons, decagram pattern
       n=8 → 8+8 = 16 electrons, 16-pointed compound star
  - k=3: three layers at 0, π/n, 2π/n rotational offsets
  - k=4: four layers (peak, half-period, full-period repeat, ...)

This is the cipher's "peak+valley as one 2D shape" reading. Each electron
sits at one point on the C_potential; the stacked n-gon is the geometric
trace of the wave at that depth, showing all electrons together.

Companion: cipher_electron_layer_dimensional_plates.py (single-layer
n-gons per dimensional depth). This is the orthogonal axis: subdivision
WITHIN a single n, rather than progression through dimensional depths.

Memory cross-refs: [[project_meta_fibonacci_cycles]],
  [[project_bicone_self_derivation]] (peak+valley as f-down |t-up),
  [[project_ft_snap_tunneling]] (pre-snap vs post-snap as peak vs valley),
  [[project_spiral_topology_hypothesis]] (overtones = where layers split).
"""
from __future__ import annotations
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

OUT_DIR = Path('/root/rhetroiluso/prometheus_research_group/'
               'geometric_wave_compute/analyses/cipher_peak_valley_stacked_plates')

# Cipher harmonic base set + a few useful adjacent values
CIPHER_N_VALUES = [2, 3, 5, 7, 8, 11, 13]
# Stack counts to render per n (k=1 baseline, then peak+valley pairs)
STACK_COUNTS = [1, 2, 3, 4, 5, 6]

# Color per layer index (peak = blue family, valley = warm family)
LAYER_COLOR_PEAK = ['#1f4e79', '#2e75b6', '#5b9bd5', '#9dc3e6']
LAYER_COLOR_VALLEY = ['#a02b2b', '#c0504d', '#e26b4b', '#f4a582']


def gen_layer_points(n: int, layer_idx: int, k: int):
    """Generate n points on unit circle for the layer_idx-th of k stacked
    layers. Layer 0 starts at the top; subsequent layers are rotated by
    layer_idx * (π/n / k_pair_step) for a clean peak+valley alternation.

    The rule: total angular subdivision per layer = (2π/n) / k. So layer_idx
    is offset by layer_idx * (2π/n)/k from the base orientation."""
    base = math.pi / 2  # start at top
    offset_per_layer = (2 * math.pi / n) / k if k > 0 else 0
    angles = base + offset_per_layer * layer_idx + np.linspace(
        0, 2 * math.pi, n, endpoint=False)
    return np.cos(angles), np.sin(angles)


def is_peak_layer(layer_idx: int) -> bool:
    """Even layers = peak; odd layers = valley (rotated by half-period)."""
    return layer_idx % 2 == 0


def render_stacked_plate(ax, n: int, k: int):
    """Render one cell of the grid: n cipher value, k stack count.

    Layer 0 is the base "peak" n-gon. Subsequent layers alternate peak / valley
    via the rotational offset rule above."""
    total_points = n * k
    all_xs = []
    all_ys = []

    for layer in range(k):
        xs, ys = gen_layer_points(n, layer, k)
        # Color per peak/valley
        if is_peak_layer(layer):
            color = LAYER_COLOR_PEAK[(layer // 2) % len(LAYER_COLOR_PEAK)]
        else:
            color = LAYER_COLOR_VALLEY[(layer // 2) % len(LAYER_COLOR_VALLEY)]

        # Connect edges of this layer's n-gon
        for i in range(n):
            j = (i + 1) % n
            ax.plot([xs[i], xs[j]], [ys[i], ys[j]],
                    color=color, lw=1.4, alpha=0.85)

        # Layer-internal diagonals at cipher skip-k for visibility
        # (only draw skip=2 for inner structure; keeps plot legible)
        if n >= 5:
            for i in range(n):
                j = (i + 2) % n
                ax.plot([xs[i], xs[j]], [ys[i], ys[j]],
                        color=color, lw=0.6, alpha=0.35, linestyle=':')

        # Points
        is_peak = is_peak_layer(layer)
        marker_color = 'white' if is_peak else '#fff5e6'
        edge_color = color
        ax.scatter(xs, ys, s=42, color=marker_color, edgecolor=edge_color,
                   linewidth=1.4, zorder=10)
        all_xs.extend(xs)
        all_ys.extend(ys)

    # Title and legend
    n_peak = sum(1 for L in range(k) if is_peak_layer(L))
    n_valley = k - n_peak
    label = (
        f'n={n}, k={k}\n'
        f'{total_points} electrons\n'
        f'{n_peak} peak + {n_valley} valley layer(s)'
    )
    ax.set_title(label, fontsize=9, pad=4)
    ax.set_aspect('equal')
    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.25, 1.25)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Grid: one row per cipher n value, k columns for stack counts
    n_rows = len(CIPHER_N_VALUES)
    n_cols = len(STACK_COUNTS)
    fig, axes = plt.subplots(n_rows, n_cols,
                             figsize=(2.4 * n_cols, 2.4 * n_rows))
    for i, n in enumerate(CIPHER_N_VALUES):
        for j, k in enumerate(STACK_COUNTS):
            ax = axes[i, j]
            render_stacked_plate(ax, n, k)

    # Annotate rows
    for i, n in enumerate(CIPHER_N_VALUES):
        axes[i, 0].set_ylabel(f'n = {n}', fontsize=12, fontweight='bold',
                              rotation=0, labelpad=20, va='center')

    fig.suptitle(
        'Cipher peak+valley subdivision: n-gon stacks across k layers\n'
        'Blue = peak layers, Red/Orange = valley layers (rotated by half-period).  '
        'Each electron = one point on the C_potential.',
        fontsize=12, y=0.995
    )
    fig.tight_layout(rect=(0, 0, 1, 0.98))
    comp = OUT_DIR / 'peak_valley_stacked_grid.png'
    fig.savefig(comp, dpi=110, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {comp}')

    # Per-cell high-res for closer inspection of the interesting cases
    interesting = [(2, 2), (3, 2), (3, 3), (5, 2), (5, 3), (7, 2),
                   (8, 2), (8, 4), (11, 2), (13, 2)]
    for n, k in interesting:
        fig, ax = plt.subplots(figsize=(5.5, 5.5))
        render_stacked_plate(ax, n, k)
        ax.set_title(
            f'n={n}, k={k} — {n*k} electrons '
            f'({sum(1 for L in range(k) if is_peak_layer(L))} peak + '
            f'{k - sum(1 for L in range(k) if is_peak_layer(L))} valley)\n'
            f'rotational offset per layer = (2π/{n}) / {k} = {360.0/n/k:.2f}°',
            fontsize=11
        )
        out = OUT_DIR / f'stacked_n{n:02d}_k{k:02d}.png'
        fig.savefig(out, dpi=130, bbox_inches='tight')
        plt.close(fig)
        print(f'wrote {out}')

    # Bonus: the classic peak+valley compositions (k=2 only, all n)
    fig, axes = plt.subplots(1, len(CIPHER_N_VALUES),
                             figsize=(3.0 * len(CIPHER_N_VALUES), 3.2))
    for ax, n in zip(axes, CIPHER_N_VALUES):
        render_stacked_plate(ax, n, 2)
    fig.suptitle('Cipher peak+valley pair (k=2): peak n-gon + valley n-gon rotated by π/n',
                 fontsize=12, y=1.02)
    fig.tight_layout()
    out = OUT_DIR / 'peak_valley_pair_k2_strip.png'
    fig.savefig(out, dpi=130, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    print(f'\nAll plots saved to: {OUT_DIR}/')


if __name__ == '__main__':
    main()
