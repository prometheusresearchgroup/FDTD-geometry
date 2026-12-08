#!/usr/bin/env python3
"""Cipher spiral-radial-decay visualization — nested C_potential well view.

User insight 2026-05-18: peak+valley stacked layers can be rendered with
radial decay (each successive layer at a smaller radius) to visualize
the C_potential well-depth as literal nesting. Top-down view through the
well: outer rings = shallow depth, inner rings = deep depth.

The radial decay ratio follows the cipher's Fibonacci-native 1/phi
between successive layers. Combined with the peak/valley rotational
offset (pi/n half-period), this produces a tightly-wound polar spiral.

Two viewing modes:
  (a) Top-down: each layer is a smaller n-gon nested concentrically
  (b) Phi-spiral arms: connect successive layer points with spiral arcs
      showing the descent path explicitly

For each cipher n in {2, 3, 5, 7, 8, 11, 13}, render:
  - k layers (1..K_MAX) with radius_k = phi^(-(k-1)) * r_outer
  - peak/valley rotational offset pi/n per layer
  - color gradient: outermost (peak) -> bright; innermost (valley) -> muted
  - optional spiral-arm curve connecting successive layers

Companion to:
  - cipher_electron_layer_dimensional_plates.py (single layer per depth)
  - cipher_peak_valley_stacked_plates.py (stacked layers at same radius)

Memory cross-refs:
  [[project_meta_fibonacci_cycles]] (cycle orders ARE Fibonacci 2..13)
  [[project_dimensional_fan_correction]] (fan = triangle-on-side flattening)
  [[project_recursive_eigenvalue_dimensions]] (phi^(D-2) dimensional scaling)
  [[project_spiral_topology_hypothesis]] (overtones = where split begins)
  [[project_cpotential_internal_topology]] (C_potential as geometric object
    with internal spiral, NOT scalar)
"""
from __future__ import annotations
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

OUT_DIR = Path('/root/rhetroiluso/prometheus_research_group/'
               'geometric_wave_compute/analyses/cipher_spiral_radial_decay_plates')

PHI = (1 + math.sqrt(5)) / 2
CIPHER_N_VALUES = [2, 3, 5, 7, 8, 11, 13]
DECAY_FACTORS = {
    'phi': 1.0 / PHI,
    'half': 0.5,
}

# Colors: outermost layer brightest, innermost mutest
LAYER_GRADIENT = ['#0a3d62', '#1e5f8a', '#3c79a8', '#5d97c1',
                  '#84b4d5', '#a8cce5', '#c8dff0', '#e0eef8']
VALLEY_GRADIENT = ['#7d2424', '#a23939', '#c44d4d', '#e06262',
                   '#ec7c7c', '#f29797', '#f6b1b1', '#fbcdcd']


def is_peak_layer(layer_idx: int) -> bool:
    return layer_idx % 2 == 0


def gen_layer_points(n: int, layer_idx: int, k: int, r: float):
    """Generate n points at radius r for layer_idx-th of k nested layers."""
    base = math.pi / 2
    offset_per_layer = math.pi / n if k > 1 else 0  # half-period for peak/valley
    angles = base + offset_per_layer * layer_idx + np.linspace(
        0, 2 * math.pi, n, endpoint=False)
    return r * np.cos(angles), r * np.sin(angles)


def render_nested_plate(ax, n: int, k: int, decay: float,
                        decay_label: str, draw_spiral_arms: bool = False):
    """Render one cell: n cipher value, k nested layers, decay ratio."""
    total_pts = n * k
    layer_xs = []
    layer_ys = []

    for layer in range(k):
        r = decay ** layer  # outermost is r=1, each inner shrinks by `decay`
        xs, ys = gen_layer_points(n, layer, k, r)
        layer_xs.append(xs)
        layer_ys.append(ys)

        is_peak = is_peak_layer(layer)
        grad = LAYER_GRADIENT if is_peak else VALLEY_GRADIENT
        color = grad[min(layer // 2, len(grad) - 1)]

        # Edges of this layer's n-gon
        for i in range(n):
            j = (i + 1) % n
            ax.plot([xs[i], xs[j]], [ys[i], ys[j]],
                    color=color, lw=1.3, alpha=0.85)

        # Soft skip-2 diagonal (only when n>=5 for visibility)
        if n >= 5:
            for i in range(n):
                j = (i + 2) % n
                ax.plot([xs[i], xs[j]], [ys[i], ys[j]],
                        color=color, lw=0.4, alpha=0.30, linestyle=':')

        # Points
        marker_color = 'white' if is_peak else '#fff5e8'
        ax.scatter(xs, ys, s=32, color=marker_color, edgecolor=color,
                   linewidth=1.1, zorder=10)

    # Optional spiral arms: connect point i across all layers via a smooth curve
    if draw_spiral_arms and k >= 2:
        for i in range(n):
            arm_x = [layer_xs[L][i] for L in range(k)]
            arm_y = [layer_ys[L][i] for L in range(k)]
            ax.plot(arm_x, arm_y, color='#999999', lw=0.8, alpha=0.6,
                    linestyle='--', zorder=2)

    label = (
        f'n={n}, k={k}, decay=1/{decay_label}\n'
        f'{total_pts} electrons\n'
        f'inner r = {decay**(k-1):.3f} of outer'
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

    # --- Grid (a): top-down view, phi decay, k=1..5 per n ---
    stack_counts = [1, 2, 3, 4, 5]
    fig, axes = plt.subplots(len(CIPHER_N_VALUES), len(stack_counts),
                             figsize=(2.7 * len(stack_counts),
                                      2.7 * len(CIPHER_N_VALUES)))
    for i, n in enumerate(CIPHER_N_VALUES):
        for j, k in enumerate(stack_counts):
            ax = axes[i, j]
            render_nested_plate(ax, n, k, 1 / PHI, 'φ')
    for i, n in enumerate(CIPHER_N_VALUES):
        axes[i, 0].set_ylabel(f'n = {n}', fontsize=12, fontweight='bold',
                              rotation=0, labelpad=22, va='center')
    fig.suptitle(
        'Cipher spiral-radial-decay: nested n-gons descending into C_potential well\n'
        'Outer = shallow depth, inner = deep depth. Layer radius shrinks by 1/φ ≈ 0.618 each step.\n'
        'Blue = peak layers, Red/Orange = valley layers (rotated by π/n half-period).',
        fontsize=12, y=0.995
    )
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    out_grid = OUT_DIR / 'spiral_radial_decay_phi_grid.png'
    fig.savefig(out_grid, dpi=110, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out_grid}')

    # --- Grid (b): same but with explicit spiral arms drawn ---
    fig, axes = plt.subplots(len(CIPHER_N_VALUES), len(stack_counts),
                             figsize=(2.7 * len(stack_counts),
                                      2.7 * len(CIPHER_N_VALUES)))
    for i, n in enumerate(CIPHER_N_VALUES):
        for j, k in enumerate(stack_counts):
            ax = axes[i, j]
            render_nested_plate(ax, n, k, 1 / PHI, 'φ', draw_spiral_arms=True)
    for i, n in enumerate(CIPHER_N_VALUES):
        axes[i, 0].set_ylabel(f'n = {n}', fontsize=12, fontweight='bold',
                              rotation=0, labelpad=22, va='center')
    fig.suptitle(
        'Same grid, with spiral arms drawn (dashed gray): each electron traced\n'
        'from outer to inner layer. The descent path is a logarithmic spiral.',
        fontsize=12, y=0.995
    )
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    out_arms = OUT_DIR / 'spiral_radial_decay_with_arms_phi_grid.png'
    fig.savefig(out_arms, dpi=110, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out_arms}')

    # --- High-res highlights of the most visually striking cells ---
    highlights = [
        (3, 4, 'phi'),
        (3, 5, 'phi'),
        (5, 4, 'phi'),
        (5, 5, 'phi'),
        (7, 4, 'phi'),
        (8, 4, 'phi'),
        (11, 4, 'phi'),
        (13, 4, 'phi'),
        # extreme nesting case to show deep descent
        (3, 8, 'phi'),
        (5, 8, 'phi'),
    ]
    for n, k, decay_label in highlights:
        decay = DECAY_FACTORS[decay_label]
        fig, ax = plt.subplots(figsize=(6.5, 6.5))
        render_nested_plate(ax, n, k, decay, decay_label,
                            draw_spiral_arms=True)
        ax.set_title(
            f'n={n}, k={k} nested layers, decay 1/{decay_label} ≈ {decay:.3f}\n'
            f'{n*k} total electrons; inner r = {decay**(k-1):.3f} of outer\n'
            f'rotational offset per layer = π/{n} = {180.0/n:.2f}° (half-period)',
            fontsize=11, pad=8)
        out = OUT_DIR / f'nested_n{n:02d}_k{k:02d}_phi.png'
        fig.savefig(out, dpi=130, bbox_inches='tight')
        plt.close(fig)
        print(f'wrote {out}')

    # --- Dimensional descent: outer ring = depth-1, inner = depth-7 ---
    # Combines the Fibonacci → Tribonacci dimensional ladder with the
    # radial-decay nesting. Each depth has its own n.
    DEPTH_LADDER_N = [2, 3, 5, 8, 13, 21, 34]  # Fibonacci-then-continuing
    DEPTH_LABELS = ['1D pair', '2D triangle', '3D pentagon', '4D octagon (φ→2)',
                    '5D 13-fold (Tribonacci)', '6D 21-fold', '7D 34-fold']
    fig, ax = plt.subplots(figsize=(10, 10))
    for depth_idx, (n, label) in enumerate(zip(DEPTH_LADDER_N, DEPTH_LABELS)):
        r = (1 / PHI) ** depth_idx
        is_peak = (depth_idx % 2 == 0)
        # rotate each depth's n-gon by phi-derived offset for spiral character
        offset = depth_idx * math.pi / 7  # arbitrary spiral twist
        base = math.pi / 2 + offset
        angles = base + np.linspace(0, 2 * math.pi, n, endpoint=False)
        xs = r * np.cos(angles)
        ys = r * np.sin(angles)
        color = LAYER_GRADIENT[depth_idx] if is_peak else VALLEY_GRADIENT[depth_idx]
        # edges
        for i in range(n):
            j = (i + 1) % n
            ax.plot([xs[i], xs[j]], [ys[i], ys[j]], color=color,
                    lw=1.4, alpha=0.9)
        ax.scatter(xs, ys, s=40, color='white', edgecolor=color,
                   linewidth=1.4, zorder=10, label=f'depth {depth_idx+1}: {label}, n={n}')
    ax.set_aspect('equal')
    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.25, 1.25)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_title(
        'Cipher dimensional descent with radial decay: top-down through C_potential\n'
        'Each depth uses its own n; outer=2D, inner=7D. Radius shrinks by 1/φ per depth.\n'
        'Fibonacci ladder (depths 1-4) transitions to Tribonacci-extension at depth 5+.',
        fontsize=11, pad=10
    )
    ax.legend(loc='center left', bbox_to_anchor=(1.02, 0.5), fontsize=9,
              frameon=False)
    out = OUT_DIR / 'dimensional_descent_radial_decay.png'
    fig.savefig(out, dpi=130, bbox_inches='tight')
    plt.close(fig)
    print(f'wrote {out}')

    print(f'\nAll plots saved to: {OUT_DIR}/')


if __name__ == '__main__':
    main()
