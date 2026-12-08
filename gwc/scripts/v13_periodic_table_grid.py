"""
v13 periodic-table overview grid renderer.

Produces analyses/elements/_v13_overview/periodic_table_grid.png:
a single ~18x7 publication-quality figure with one cell per element.
Each cell shows the element's v13_01_bicone_descent thumbnail (compact
inset) plus Z + symbol + cipher class color.

Layout follows the standard periodic table (group 1..18 columns, period 1..7
rows; lanthanides/actinides on rows 8/9 below the main grid).

Organized to make K-nacci-ladder progression visible across the table
(deepest K_ladder rung climbing left-to-right within period), AND f-block
contraction visible (vertex_count growth Ce..Lu, Th..Lr).

Refs:
  cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md
  external_research/acoustic_levitation_lattice_survey_2026-05-19.md Section 1.3
    (mode_index -> trap_symmetry catalog -- the cipher-vocabulary analog at the
    periodic-table-grid scale).

Discipline: descriptive only.  Coverage view of cipher v13 representation
across 118 elements.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from matplotlib.patches import Rectangle

from _v13_common import (
    LIBRARY,
    SUBSHELL_COLORS,
    HARMONIC_COLORS,
    TYPO,
    NUCLEUS_COLOR,
    OVERVIEW_ROOT,
    ElementV13,
    all_elements_v13,
    apply_library_theme,
    stylize_axes_off,
)


# Standard IUPAC periodic-table positions (period, group).
# Lanthanides Z=57..71 placed below at (row=8, col=3..17).
# Actinides   Z=89..103 placed below at (row=9, col=3..17).
def _grid_position(Z: int, period: int, block: str) -> tuple[int, int]:
    if 57 <= Z <= 71:
        return 9, 3 + (Z - 57)  # row 9 lanthanide strip
    if 89 <= Z <= 103:
        return 10, 3 + (Z - 89)  # row 10 actinide strip
    # Main-block periodic-table positions:
    # period 1: H@1, He@18
    if Z == 1:
        return 1, 1
    if Z == 2:
        return 1, 18
    # period 2: Li@1, Be@2, B..Ne@13..18
    if 3 <= Z <= 4:
        return 2, Z - 2
    if 5 <= Z <= 10:
        return 2, Z + 8
    # period 3: Na@1, Mg@2, Al..Ar@13..18
    if 11 <= Z <= 12:
        return 3, Z - 10
    if 13 <= Z <= 18:
        return 3, Z
    # period 4: K@1, Ca@2, Sc..Zn@3..12, Ga..Kr@13..18
    if 19 <= Z <= 20:
        return 4, Z - 18
    if 21 <= Z <= 30:
        return 4, Z - 18
    if 31 <= Z <= 36:
        return 4, Z - 18
    # period 5: Rb@1, Sr@2, Y..Cd@3..12, In..Xe@13..18
    if 37 <= Z <= 54:
        return 5, Z - 36
    # period 6: Cs@1, Ba@2, La/Lu placeholder, Hf..Hg@4..12, Tl..Rn@13..18
    # We place La (57) in the lanthanide strip; the main-period row 6 col 3 is
    # left as the lanthanide "open slot" -- conventional rendering.
    if Z == 55:
        return 6, 1
    if Z == 56:
        return 6, 2
    if 72 <= Z <= 80:
        return 6, Z - 68  # Hf=72->4, ..., Hg=80->12
    if 81 <= Z <= 86:
        return 6, Z - 68  # Tl=81->13, ..., Rn=86->18
    # period 7: Fr@1, Ra@2, actinide strip, Rf..Cn@4..12, Nh..Og@13..18
    if Z == 87:
        return 7, 1
    if Z == 88:
        return 7, 2
    if 104 <= Z <= 112:
        return 7, Z - 100  # Rf=104->4, ..., Cn=112->12
    if 113 <= Z <= 118:
        return 7, Z - 100  # Nh=113->13, ..., Og=118->18
    # Fallback (shouldn't hit)
    return period + 1, 1


def render_grid(out_path: Path, embed_thumbnails: bool = True) -> None:
    elements = list(all_elements_v13())
    if not elements:
        return

    n_rows = 10  # 7 main periods + lanthanide + actinide strips + a buffer row
    n_cols = 18

    fig = plt.figure(figsize=(20, 11.5))
    fig.patch.set_facecolor(LIBRARY["bg"])

    # Master title
    fig.suptitle(
        "Cipher v13 -- periodic-table overview (118 elements)\n"
        "each cell: bicone descent thumbnail + cipher class color "
        "+ K_ladder reach + R_bicone block step",
        fontsize=15, color=TYPO["primary"], y=0.985, fontweight="bold")

    grid_ax = fig.add_axes([0.03, 0.06, 0.94, 0.86])
    grid_ax.set_facecolor(LIBRARY["bg"])
    stylize_axes_off(grid_ax)

    # Coordinate system: row 1..7 main rows, row 9..10 strips.
    # Convert (row, col) -> (cx, cy) in inches-equivalent.
    cell_w = 1.0
    cell_h = 1.0
    # Layout offsets so lanthanide/actinide rows sit slightly below main grid.
    row_offsets = {r: r for r in range(1, 8)}
    row_offsets[9] = 8.4   # lanthanide strip (1 row gap below period 7)
    row_offsets[10] = 9.4  # actinide strip
    max_row = 10.5

    grid_ax.set_xlim(0.4, n_cols + 1.0)
    grid_ax.set_ylim(max_row + 0.3, 0.3)  # invert Y so period 1 is at top
    grid_ax.set_aspect("equal", adjustable="box")

    # Period and group labels (margins)
    for p, ro in row_offsets.items():
        label = ("La" if p == 9 else "Ac" if p == 10 else f"P{p}")
        grid_ax.text(0.7, ro + 0.55, label, fontsize=8, color=TYPO["muted"],
                     ha="right", va="center")
    for g in range(1, 19):
        grid_ax.text(g + 0.5, 0.55, f"{g}", fontsize=8, color=TYPO["muted"],
                     ha="center", va="center")

    for el in elements:
        row, col = _grid_position(el.Z, el.period, el.block)
        ro = row_offsets.get(row, row)
        x0 = col + 0.05
        y0 = ro + 0.05

        block_c = SUBSHELL_COLORS[el.block]
        is_magic = (el.distance_to_magic == 0)
        border_c = NUCLEUS_COLOR if is_magic else block_c
        border_w = 1.5 if is_magic else 0.9

        # Cell background card
        grid_ax.add_patch(Rectangle(
            (x0, y0), cell_w - 0.1, cell_h - 0.1,
            facecolor=LIBRARY["bg_card"], edgecolor=border_c,
            linewidth=border_w, zorder=2))

        # Embed thumbnail of v13_01_bicone_descent if available.
        # We downsample aggressively (every 8th pixel) to keep memory
        # footprint tractable across 118 embedded images.
        thumb_path = (el.folder / "v13_01_bicone_descent"
                      / "v13_01_bicone_descent.png")
        if embed_thumbnails and thumb_path.exists():
            try:
                img = mpimg.imread(str(thumb_path))
                # Downsample to keep grid render memory-tractable.
                step = max(1, max(img.shape[:2]) // 80)  # ~80px thumbnails
                img_small = img[::step, ::step]
                grid_ax.imshow(
                    img_small,
                    extent=(x0 + 0.04, x0 + cell_w - 0.14,
                            y0 + cell_h - 0.14, y0 + 0.30),
                    aspect="auto",
                    zorder=3,
                    interpolation="bilinear",
                )
                del img, img_small
            except Exception:
                pass

        # Z label
        grid_ax.text(x0 + 0.05, y0 + 0.05, str(el.Z),
                     fontsize=6.5, color=TYPO["muted"],
                     ha="left", va="top", zorder=5)
        # Symbol
        grid_ax.text(x0 + (cell_w - 0.1) / 2, y0 + 0.20,
                     el.symbol, fontsize=11, color=block_c,
                     ha="center", va="top", fontweight="bold", zorder=5)
        # Block-step (R_bicone proxy) badge in bottom-right
        grid_ax.text(x0 + cell_w - 0.15, y0 + cell_h - 0.16,
                     f"{el.block_step_index}/{el.filling_shell.capacity}",
                     fontsize=5.8, color=TYPO["secondary"],
                     ha="right", va="bottom", zorder=5)

    # Legend strip at bottom of figure
    legend_ax = fig.add_axes([0.05, 0.01, 0.90, 0.045])
    legend_ax.set_facecolor(LIBRARY["bg"])
    legend_ax.set_xlim(0, 1)
    legend_ax.set_ylim(0, 1)
    stylize_axes_off(legend_ax)
    items = [
        ("s-block (cipher {2})",   SUBSHELL_COLORS["s"]),
        ("p-block (cipher {2,3})", SUBSHELL_COLORS["p"]),
        ("d-block (cipher {5})",   SUBSHELL_COLORS["d"]),
        ("f-block (cipher {7})",   SUBSHELL_COLORS["f"]),
        ("nuclear magic Z",        NUCLEUS_COLOR),
    ]
    for i, (label, c) in enumerate(items):
        x = 0.05 + i * 0.18
        legend_ax.add_patch(Rectangle((x, 0.30), 0.025, 0.45,
                                      facecolor=LIBRARY["bg_card"],
                                      edgecolor=c, linewidth=1.4))
        legend_ax.text(x + 0.032, 0.52, label, fontsize=9,
                       color=TYPO["primary"], ha="left", va="center")

    # Caption
    fig.text(0.5, 0.052,
             "K-nacci-ladder progression visible across rows (deeper rungs to the right); "
             "f-block contraction visible in lanthanide/actinide strips "
             "(vertex-count growth Ce->Lu, Th->Lr).",
             fontsize=9, color=TYPO["muted"], ha="center", style="italic")
    fig.text(0.5, 0.030,
             "Generated 2026-05-19 by v13_periodic_table_grid.py. "
             "Cipher v13 representation per MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md; "
             "R_bicone proxy = cipher_aufbau_step_in_block. Descriptive geometry; not predictive.",
             fontsize=7, color=TYPO["muted"], ha="center", style="italic")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=160)  # 20x11.5 at 160 DPI = 3200x1840 (publication-grade)
    plt.close(fig)


def main():
    apply_library_theme()
    OVERVIEW_ROOT.mkdir(parents=True, exist_ok=True)
    out = OVERVIEW_ROOT / "periodic_table_grid.png"
    render_grid(out)
    print(f"wrote {out}", flush=True)


if __name__ == "__main__":
    main()
