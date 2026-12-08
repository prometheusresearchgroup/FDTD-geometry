"""
v13_02_k_nacci_ladder_radiating.png renderer.

Top-down 2D cross-section of the cipher v13 representation.  The "radiating
pattern at distinct scales" view: each filled subshell is rendered as a
concentric K-nacci-ladder ring, with cipher n-fold symmetry at each rung.

Layout:
  * Nucleus at center (red star).
  * Innermost ring at K-nacci rung 0 (K=2), next at rung 1 (K=3), ...,
    rung 6 (K=34).  Heavier elements with more Aufbau filling reach deeper
    rungs.
  * Each ring rendered with cipher n_fold_ring symmetry (n vertex dots
    on the ring); cipher class color (s-blue, p-green, d-gold, f-purple).
  * Cipher_aufbau_step_in_block (R_bicone proxy) controls vertex DOT SIZE,
    giving within-block discrimination -- the lanthanide-contraction story
    is encoded in vertex-size growth across Ce->Lu (1..14).

This is the K-nacci-ladder-as-electron-grouping rendering Jonathan called for:
distinct scales radiating outward from the nucleus.

Refs:
  cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md Part 4 (v13 tuple);
  external_research/acoustic_levitation_lattice_survey_2026-05-19.md
    (Yang 2022 HANDS harmonic acoustics + Sun 2024 HOT-mode concentric cavities
     -- peer-reviewed multi-scale concentric-shell physics).

Discipline:
  Descriptive only.  Pauli capacities {2,6,10,14} stay as anchor evidence,
  not as representation field (rings are derived from cipher's K-nacci ladder
  + n-fold vocabulary, not from Pauli ell quantum numbers).
"""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

from _v13_common import (
    LIBRARY,
    SUBSHELL_COLORS,
    HARMONIC_COLORS,
    TYPO,
    NUCLEUS_COLOR,
    K_NACCI_LADDER,
    ElementV13,
    all_elements_v13,
    apply_library_theme,
    cite_footer,
    load_element_v13,
    ring_pts_2d,
    stylize_axes_off,
)


def _ring_radius_for(rung_idx: int, base: float = 0.55, growth: float = 0.55) -> float:
    """Radius of the K-nacci rung in plot units.

    Uses a compressed-log spacing so the K=2..K=34 ladder fits the canvas
    while preserving the multi-scale ordering.
    """
    K_val = K_NACCI_LADDER[rung_idx]
    return base + growth * math.log2(K_val)


def render_k_nacci_ladder_radiating(el: ElementV13, out_path: Path) -> None:
    n_shells = len(el.shells)
    if n_shells == 0:
        return

    fig, ax = plt.subplots(figsize=(11, 11))
    fig.patch.set_facecolor(LIBRARY["bg"])
    ax.set_facecolor(LIBRARY["bg"])

    # Compute outer canvas extent based on the deepest rung the element reaches.
    deepest_rung = max(sh.K_ladder_position for sh in el.shells)
    canvas_r = _ring_radius_for(deepest_rung) + 1.0

    # --- Ghost background K-nacci ladder rings (faint, all 7 rungs) ---
    for k_idx in range(len(K_NACCI_LADDER)):
        r = _ring_radius_for(k_idx)
        if r > canvas_r:
            continue
        ax.add_patch(Circle((0, 0), r, fill=False,
                            edgecolor=LIBRARY["border"], lw=0.5,
                            linestyle=":", alpha=0.6, zorder=1))
        # rung label (top of circle)
        ax.text(0, r + 0.05, f"K={K_NACCI_LADDER[k_idx]}",
                fontsize=7.5, color=TYPO["muted"], ha="center", va="bottom")

    # --- Nucleus at center ---
    ax.scatter([0], [0], s=320, color=NUCLEUS_COLOR, marker="*",
               edgecolor="black", linewidth=0.9, zorder=30)
    ax.text(0, -0.10, f"Z={el.Z}", fontsize=8.5, color=NUCLEUS_COLOR,
            ha="center", va="top", fontweight="bold", zorder=31)

    # --- Group shells by K_ladder_position so multiple shells at the same
    # K rung get phase-offset for visual separation ---
    from collections import defaultdict
    rung_groups = defaultdict(list)
    for sh in el.shells:
        rung_groups[sh.K_ladder_position].append(sh)

    # --- Render each shell as a cipher n-fold ring at its K_ladder rung ---
    # Sort shells globally so highlight ordering is consistent.
    for k_idx, shells_here in sorted(rung_groups.items()):
        r = _ring_radius_for(k_idx)
        for s_offset, sh in enumerate(shells_here):
            # Phase offset multi-shells at the same rung for visibility
            phase_offset = (math.pi / 16) * s_offset
            n_ring = sh.n_fold_ring[-1]  # largest cipher harmonic for this shell
            c = SUBSHELL_COLORS[sh.block]
            ring_color = HARMONIC_COLORS[n_ring]

            # The CIPHER ring symmetry (n vertex points around the circle)
            verts = ring_pts_2d(n_ring, r=r, phase=phase_offset)

            # Draw the ring scaffold (faint solid)
            ax.add_patch(Circle((0, 0), r, fill=False,
                                edgecolor=c, lw=1.0, alpha=0.45,
                                zorder=3))

            # cipher-vertex markers (the n-fold ring symmetry).
            # Dot size scales with R_bicone proxy (occupancy within block):
            # this is where Ce..Lu lanthanide contraction becomes visible --
            # vertex dot size grows 1..14 within the 4f-filling sequence.
            block_step = sh.occupancy
            block_cap = sh.capacity
            fill_frac = block_step / block_cap
            dot_size = 30 + 110 * fill_frac
            ax.scatter(verts[:, 0], verts[:, 1], s=dot_size,
                       color=LIBRARY["bg"], edgecolor=ring_color,
                       linewidth=1.6, zorder=12)

            # Solid vertex-count marker: which vertices are actually occupied
            # (vertex_count = min(occupancy, polyhedron_N)).  For high-fill,
            # all ring vertices are 'occupied' visually; for low-fill, only
            # the first few in the ring.  Draw a smaller inner dot to encode
            # the within-block step.
            n_filled_vertices = min(sh.vertex_count, n_ring)
            ax.scatter(verts[:n_filled_vertices, 0],
                       verts[:n_filled_vertices, 1],
                       s=max(dot_size * 0.45, 12),
                       color=c, edgecolor=c, linewidth=0.0, zorder=13)

            # Inner annotation arc-label
            label_phi = (math.pi / 2) + phase_offset - math.pi / 16
            lx = r * math.cos(label_phi)
            ly = r * math.sin(label_phi)
            ax.text(lx, ly, f" {sh.subshell}^{sh.occupancy}",
                    fontsize=7.5, color=c, ha="left", va="bottom", zorder=14,
                    alpha=0.9)

    # --- Legend strip (bottom): cipher harmonics + block colors ---
    legend_y = -canvas_r - 0.85
    legend_x_start = -canvas_r + 0.2
    legend_dx = (2 * canvas_r - 0.4) / 4
    blocks_legend = [
        ("s-block (cipher {2})",      SUBSHELL_COLORS["s"], HARMONIC_COLORS[2]),
        ("p-block (cipher {2,3})",    SUBSHELL_COLORS["p"], HARMONIC_COLORS[3]),
        ("d-block (cipher {5})",      SUBSHELL_COLORS["d"], HARMONIC_COLORS[5]),
        ("f-block (cipher {7})",      SUBSHELL_COLORS["f"], HARMONIC_COLORS[7]),
    ]
    for i, (label, ring_c, hc) in enumerate(blocks_legend):
        x = legend_x_start + i * legend_dx
        ax.scatter([x], [legend_y], s=80, color=LIBRARY["bg"],
                   edgecolor=hc, linewidth=1.8, zorder=20)
        ax.text(x + 0.18, legend_y, label, fontsize=8.0, color=ring_c,
                va="center", ha="left")

    # --- Title ---
    ax.set_title(
        f"{el.symbol} ({el.name}) -- v13 K-nacci ladder, top-down (radiating cross-section)\n"
        "concentric cipher rings at K=2,3,5,8,13,21,34; vertex size = R_bicone (block step)",
        fontsize=11.5, pad=14, color=TYPO["primary"])

    cite_footer(
        ax,
        f"K-nacci ladder = cipher's K=2 Fibonacci-form recurrence "
        f"(2,3,5,8,13,21,34). Block step (cipher_aufbau_step_in_block) "
        f"= {el.block_step_index}/{el.filling_shell.capacity} "
        f"in {el.filling_shell.subshell}. Multi-scale concentric-shell "
        f"styling references Yang 2022 HANDS + Sun 2024 HOT-mode cavities "
        f"(per R1b survey, descriptive).",
        y=-0.05,
    )

    ax.set_xlim(-canvas_r - 0.3, canvas_r + 0.3)
    ax.set_ylim(-canvas_r - 1.2, canvas_r + 0.5)
    ax.set_aspect("equal", adjustable="box")
    stylize_axes_off(ax)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path)
    plt.close(fig)


def render_one(el: ElementV13) -> Path:
    sub = el.folder / "v13_02_k_nacci_ladder_radiating"
    sub.mkdir(parents=True, exist_ok=True)
    out = sub / "v13_02_k_nacci_ladder_radiating.png"
    render_k_nacci_ladder_radiating(el, out)
    return out


def main(targets=None):
    apply_library_theme()
    elements = list(all_elements_v13()) if targets is None else targets
    total = len(elements)
    for i, el in enumerate(elements, 1):
        try:
            render_one(el)
            print(f"[{i:>3}/{total}] v13_02 Z={el.Z:>3} {el.symbol:>2} OK", flush=True)
        except Exception as exc:  # noqa: BLE001
            print(f"[{i:>3}/{total}] v13_02 Z={el.Z:>3} {el.symbol:>2} FAIL: {exc}", flush=True)


if __name__ == "__main__":
    import sys
    if "--pilot" in sys.argv:
        pilot = [load_element_v13(Z) for Z in (1, 6, 26, 64, 92)]
        main([el for el in pilot if el is not None])
    else:
        main()
