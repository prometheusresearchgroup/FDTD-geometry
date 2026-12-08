"""
v13_03_polyhedral_vertex_tomography.png renderer.

Top-down view of cipher's polyhedral vertex assignment at the OUTERMOST
(filling-block) shell.  Each vertex labeled vertex_index; highlights which
polyhedral-catalog archetype the element occupies.

Cipher v13 vertex_index field assignment:
  s-block: 2-vertex (dipole/antipode pair) -> ring N=2
  p-block: 6-vertex (octahedron projection) -> ring N=6
  d-block: 10-vertex (pentagonal antiprism) -> ring N=10
  f-block: 14-vertex (tetradecagon) -> ring N=14

For the OUTERMOST filling shell, vertices 1..vertex_count are highlighted
(occupied), vertices vertex_count+1..polyhedron_N are shown faint (unfilled
positions on the cipher catalog).  This is the within-block discriminator:
Ce shows 1/14 filled at the 4f ring; Gd shows 7/14; Lu shows 14/14.

The contraction story IS visible here at single glance.

Refs:
  cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md Part 4 (vertex_index field);
  external_research/acoustic_levitation_lattice_survey_2026-05-19.md Sec 2.2
    (Sun 2024 HOT-mode azimuthal patterns at concentric-cavity radial shell --
    structurally the n-fold azimuthal x radial-fundamental of the cipher's
    polyhedral vertex assignment).
"""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

from _v13_common import (
    LIBRARY,
    SUBSHELL_COLORS,
    HARMONIC_COLORS,
    TYPO,
    NUCLEUS_COLOR,
    NUCLEAR_MAGIC_NUMBERS,
    SUBSHELL_POLYHEDRON_N,
    ElementV13,
    all_elements_v13,
    apply_library_theme,
    cite_footer,
    load_element_v13,
    ring_pts_2d,
    stylize_axes_off,
)


def render_polyhedral_vertex_tomography(el: ElementV13, out_path: Path) -> None:
    if not el.shells:
        return
    fill = el.filling_shell
    polyhedron_N = fill.polyhedron_N  # cipher catalog: s=2, p=6, d=10, f=14
    n_filled = min(fill.vertex_count, polyhedron_N)
    block = fill.block
    c = SUBSHELL_COLORS[block]
    cipher_n = fill.n_fold_ring[-1]
    hc = HARMONIC_COLORS[cipher_n]

    fig, ax = plt.subplots(figsize=(10, 10))
    fig.patch.set_facecolor(LIBRARY["bg"])
    ax.set_facecolor(LIBRARY["bg"])

    R = 3.0  # ring radius

    # --- Outer cipher polyhedral ring (top-down projection) ---
    verts = ring_pts_2d(polyhedron_N, r=R, phase=math.pi / 2)
    # ring scaffold circle (faint)
    ax.add_patch(Circle((0, 0), R, fill=False,
                        edgecolor=c, lw=1.0, alpha=0.50, zorder=2))
    # cipher harmonic ring (the n_fold_ring symmetry overlay)
    inner_R = R * 0.74
    cipher_verts = ring_pts_2d(cipher_n, r=inner_R, phase=math.pi / 2)
    ax.add_patch(Circle((0, 0), inner_R, fill=False,
                        edgecolor=hc, lw=0.8, alpha=0.55,
                        linestyle="--", zorder=2))
    for v in cipher_verts:
        ax.scatter(v[0], v[1], s=42, marker="^",
                   color=LIBRARY["bg"], edgecolor=hc,
                   linewidth=1.2, zorder=10)

    # --- Vertex dots: occupied vs unoccupied positions ---
    for idx, v in enumerate(verts):
        is_filled = idx < n_filled
        if is_filled:
            ax.scatter(v[0], v[1], s=320, color=c,
                       edgecolor=LIBRARY["text"], linewidth=1.4, zorder=15)
            ax.text(v[0], v[1], str(idx + 1),
                    fontsize=10, color=LIBRARY["bg"],
                    ha="center", va="center", fontweight="bold", zorder=16)
        else:
            ax.scatter(v[0], v[1], s=260, color=LIBRARY["bg"],
                       edgecolor=c, linewidth=1.2, alpha=0.55, zorder=14)
            ax.text(v[0], v[1], str(idx + 1),
                    fontsize=9, color=c, alpha=0.55,
                    ha="center", va="center", zorder=15)

    # --- Nucleus at center ---
    ax.scatter([0], [0], s=320, color=NUCLEUS_COLOR, marker="*",
               edgecolor="black", linewidth=0.9, zorder=30)
    ax.text(0, -0.18, f"Z={el.Z}", fontsize=9, color=NUCLEUS_COLOR,
            ha="center", va="top", fontweight="bold", zorder=31)

    # --- Catalog archetype callout (top-left text panel) ---
    catalog_text = {
        "s": "dipole / antipode pair (N=2)",
        "p": "octahedral projection (N=6)",
        "d": "pentagonal antiprism (N=10)",
        "f": "tetradecagon (N=14)",
    }[block]
    panel_x = -R - 1.2
    panel_y = R + 0.55
    ax.text(panel_x, panel_y,
            f"cipher polyhedral archetype:",
            fontsize=9.5, color=TYPO["secondary"], ha="left", va="top")
    ax.text(panel_x, panel_y - 0.22, catalog_text,
            fontsize=11, color=c, ha="left", va="top", fontweight="bold")
    ax.text(panel_x, panel_y - 0.55,
            f"filling shell: {fill.subshell}  ({fill.occupancy}/{fill.capacity} e-)",
            fontsize=9, color=TYPO["primary"], ha="left", va="top")
    ax.text(panel_x, panel_y - 0.77,
            f"R_bicone (cipher_aufbau_step_in_block) = {el.block_step_index}",
            fontsize=8.5, color=TYPO["secondary"], ha="left", va="top")
    ax.text(panel_x, panel_y - 0.97,
            f"n_fold_ring = {{{','.join(str(n) for n in fill.n_fold_ring)}}}  "
            f"Q_curvature = {fill.Q_curvature_class}",
            fontsize=8.5, color=TYPO["secondary"], ha="left", va="top")
    ax.text(panel_x, panel_y - 1.17,
            f"K_drive_set = {{{','.join(str(k) for k in fill.K_drive_set)}}}",
            fontsize=8.5, color=TYPO["secondary"], ha="left", va="top")

    # --- Magic-number callout (top-right) ---
    is_magic = (el.distance_to_magic == 0)
    magic_text = (
        f"on magic Z={el.nearest_magic}" if is_magic
        else f"nearest magic Z={el.nearest_magic} (|dZ|={el.distance_to_magic})"
    )
    magic_color = NUCLEUS_COLOR if is_magic else TYPO["secondary"]
    ax.text(R + 0.4, R + 0.4, magic_text,
            fontsize=8.5, color=magic_color, ha="right", va="top",
            fontweight=("bold" if is_magic else "normal"))

    # --- Title ---
    ax.set_title(
        f"{el.symbol} ({el.name}) -- v13 polyhedral vertex tomography (top-down)\n"
        f"cipher catalog: {polyhedron_N}-vertex outer ring; "
        f"filled {n_filled}/{polyhedron_N} (within-block R_bicone step)",
        fontsize=11.5, pad=12, color=TYPO["primary"])

    cite_footer(
        ax,
        "Vertex_index assignment from cipher's polyhedral catalog "
        "(SUBSHELL_POLYHEDRON_N: s=2, p=6, d=10, f=14). Within-block fill step = R_bicone proxy "
        "(cipher_aufbau_step_in_block); the lanthanide contraction story is encoded here as "
        "Ce->Lu progressing 1/14 -> 14/14 vertex occupancy on the f-block tetradecagon. Visual "
        "styling: Sun 2024 HOT-mode azimuthal pattern at concentric-cavity radial shell "
        "(R1b survey, descriptive).",
        y=-0.04,
    )

    canvas = R + 1.6
    ax.set_xlim(-canvas - 0.6, canvas + 0.4)
    ax.set_ylim(-canvas - 0.4, canvas + 0.4)
    ax.set_aspect("equal", adjustable="box")
    stylize_axes_off(ax)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path)
    plt.close(fig)


def render_one(el: ElementV13) -> Path:
    sub = el.folder / "v13_03_polyhedral_vertex_tomography"
    sub.mkdir(parents=True, exist_ok=True)
    out = sub / "v13_03_polyhedral_vertex_tomography.png"
    render_polyhedral_vertex_tomography(el, out)
    return out


def main(targets=None):
    apply_library_theme()
    elements = list(all_elements_v13()) if targets is None else targets
    total = len(elements)
    for i, el in enumerate(elements, 1):
        try:
            render_one(el)
            print(f"[{i:>3}/{total}] v13_03 Z={el.Z:>3} {el.symbol:>2} OK", flush=True)
        except Exception as exc:  # noqa: BLE001
            print(f"[{i:>3}/{total}] v13_03 Z={el.Z:>3} {el.symbol:>2} FAIL: {exc}", flush=True)


if __name__ == "__main__":
    import sys
    if "--pilot" in sys.argv:
        pilot = [load_element_v13(Z) for Z in (1, 6, 26, 64, 92)]
        main([el for el in pilot if el is not None])
    else:
        main()
