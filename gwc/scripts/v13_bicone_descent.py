"""
v13_01_bicone_descent.png renderer.

Cipher-native bicone C_potential side view of the element's electron-position
geometry.  Nucleus at apex, K-nacci ladder rungs radiating outward, each
shell rendered as:
  * a sphere sized by R_bicone proxy (cipher_aufbau_step_in_block) and
    K_ladder_position (K-nacci recurrence: 2, 3, 5, 8, 13, 21, 34)
  * an n_fold ring overlay (cipher harmonic n in {2,3,5,7,11,13})
  * cipher class color (s-blue, p-green, d-gold, f-purple)

The "natural electron positions" rendering -- discrete cipher positions
within the bicone, not Pauli probability clouds.

This refactors cipher_3d_sphere_descent.py + cipher_cpotential_cone_side_view.py
into a single cipher-v13-tuple-aware renderer.  Legacy 04_bicone_descent.png is
preserved alongside this output for reference.

Refs:
  cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md Part 4
    (v13 representation: K_ladder_position, R_bicone, n_fold_ring, ...)
  findings/98_f_madelung_1_stage_b7_polarizability_correction.md
    (R2 lesson: n_outer degenerate within lanthanides;
     proxy chosen here = cipher_aufbau_step_in_block)
  external_research/acoustic_levitation_lattice_survey_2026-05-19.md
    (peer-reviewed visual styling: Saenz spin lattices,
     Cristea-Platon Bohr-Sommerfeld droplet quantization, HOT-mode cavities)

Discipline:
  [[feedback_cipher_no_corrections]] -- descriptive rendering, no override
  [[feedback_cipher_native_vocabulary_no_pauli_imports]] -- all visual fields
    derived from K-nacci + n-fold ring + polyhedral catalog
  [[feedback_intellectual_honesty_first]] -- visualizes cipher v13 representation,
    NOT a validation claim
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
    stylize_axes_off,
)


def render_bicone_descent(el: ElementV13, out_path: Path) -> None:
    n_shells = len(el.shells)
    if n_shells == 0:
        return

    fig, ax = plt.subplots(figsize=(9, 11))
    fig.patch.set_facecolor(LIBRARY["bg"])

    # Bicone envelope geometry.
    z_apex = n_shells + 0.6
    z_base = 0.0
    r_base = 3.4

    # --- Cone envelope (descriptive bicone walls) ---
    for sgn in (-1, 1):
        ax.plot([0, sgn * r_base], [z_apex, z_base],
                color=LIBRARY["blue_light"], lw=1.0, alpha=0.45, linestyle="--")
    ax.plot([-r_base, r_base], [z_base, z_base],
            color=LIBRARY["blue_light"], lw=0.9, alpha=0.35, linestyle="--")

    # --- Axial line ---
    ax.plot([0, 0], [z_base, z_apex], color=LIBRARY["border_light"],
            lw=0.7, linestyle=":", alpha=0.55, zorder=1)

    # --- Nucleus (apex) ---
    ax.scatter([0], [z_apex], s=240, color=NUCLEUS_COLOR, marker="*",
               edgecolor="black", linewidth=0.8, zorder=20)
    ax.text(0.18, z_apex + 0.08, f"nucleus (Z={el.Z})",
            fontsize=9.5, color=NUCLEUS_COLOR, fontweight="bold", va="bottom")

    # --- Each shell as a sphere + n_fold ring at its R_bicone depth ---
    for i, sh in enumerate(el.shells):
        depth_frac = (i + 1) / (n_shells + 0.6)
        z_center = z_apex - depth_frac * (z_apex - z_base)
        r_envelope = r_base * depth_frac
        c = SUBSHELL_COLORS[sh.block]

        # R_bicone proxy scales sphere size: occupancy / capacity gives the
        # within-block fill fraction; K-nacci rung gives the multi-scale base
        # (rung_idx -> K_NACCI_LADDER value as a relative scaling factor).
        K_val = K_NACCI_LADDER[sh.K_ladder_position]
        K_max = K_NACCI_LADDER[-1]
        ladder_norm = (K_val / K_max) ** 0.35  # compressed for visual range
        fill_frac = sh.occupancy / sh.capacity
        # combined R_bicone-proxy radius (clamped to within-cone envelope)
        sphere_r = r_envelope * (0.18 + 0.55 * ladder_norm) * (0.6 + 0.4 * fill_frac)
        sphere_r = max(sphere_r, 0.08)
        sphere_r = min(sphere_r, r_envelope * 0.92)

        # --- Translucent sphere disc (side projection: filled circle) ---
        sphere_face = plt.matplotlib.colors.to_rgba(c, alpha=0.10)
        sphere_edge = plt.matplotlib.colors.to_rgba(c, alpha=0.55)
        ax.add_patch(Circle((0, z_center), sphere_r, facecolor=sphere_face,
                            edgecolor=sphere_edge, lw=1.0, zorder=5))

        # --- n_fold_ring overlay: short ticks at the equator of the sphere ---
        n_ring = sh.n_fold_ring[-1]  # use the LARGEST cipher harmonic for this shell
        ring_color = HARMONIC_COLORS[n_ring]
        tick_r_in = sphere_r * 0.78
        tick_r_out = sphere_r * 1.06
        for k in range(n_ring):
            phi = 2 * math.pi * k / n_ring + math.pi / 2  # top-anchored
            # We see the equator edge-on; show ticks along the horizontal diameter
            # by projecting onto the side view (cos(phi) component).
            x_in = tick_r_in * math.cos(phi)
            x_out = tick_r_out * math.cos(phi)
            # vertical offset based on sin(phi) so ticks fan slightly
            y_off = sphere_r * 0.18 * math.sin(phi)
            ax.plot([x_in, x_out], [z_center + y_off, z_center + y_off],
                    color=ring_color, lw=1.2, alpha=0.85, zorder=8)

        # --- vertex_index dots: electrons present at the cipher polyhedron ---
        # Side-projection: place vertex dots along the equator chord
        v_count = sh.vertex_count
        if v_count <= 24:
            xs = np.linspace(-sphere_r * 0.86, sphere_r * 0.86, max(v_count, 1))
            ax.scatter(xs, [z_center] * len(xs), s=46, color=LIBRARY["bg"],
                       edgecolor=c, linewidth=1.2, zorder=12)
        else:
            xs = np.linspace(-sphere_r * 0.86, sphere_r * 0.86, 5)
            ax.scatter(xs, [z_center] * 5, s=34, color=LIBRARY["bg"],
                       edgecolor=c, linewidth=1.0, zorder=12)
            ax.text(0, z_center - sphere_r - 0.12, f"... ({v_count} e-)",
                    fontsize=7.0, color=c, ha="center", alpha=0.8)

        # --- Right-margin annotation ---
        label = (f"{sh.subshell}^{sh.occupancy}  "
                 f"K_ladder={sh.K_ladder_position} ({K_val})  "
                 f"n_ring={{{','.join(str(n) for n in sh.n_fold_ring)}}}  "
                 f"R_bicone={int(sh.R_bicone)}  Q={sh.Q_curvature_class}")
        ax.text(r_base + 0.25, z_center, label,
                fontsize=8.5, color=c, va="center", family="sans-serif")

    # --- Title block ---
    ax.set_title(
        f"{el.symbol} ({el.name}) -- v13 bicone descent (side view)\n"
        "cipher-native: K_ladder * R_bicone * n_fold_ring at each natural electron position",
        fontsize=11, pad=12, color=TYPO["primary"])

    cite_footer(
        ax,
        "Cipher v13 representation per MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md Part 4. "
        "R_bicone proxy = cipher_aufbau_step_in_block (R2 INTERMEDIATE -> n_outer degenerate "
        "on lanthanides; this proxy gives 1..14 within Ce..Lu). Visual styling references "
        "Saenz 2018/2021 spin lattices + Cristea-Platon 2021 Bohr-Sommerfeld droplet quantization "
        "+ Sun 2024 HOT-mode concentric cavities (per R1b survey, descriptive only).",
        y=-0.07,
    )

    ax.set_xlim(-r_base - 0.8, r_base + 5.5)
    ax.set_ylim(z_base - 0.6, z_apex + 0.7)
    stylize_axes_off(ax)
    ax.set_aspect("equal", adjustable="box")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path)
    plt.close(fig)


def render_one(el: ElementV13) -> Path:
    sub = el.folder / "v13_01_bicone_descent"
    sub.mkdir(parents=True, exist_ok=True)
    out = sub / "v13_01_bicone_descent.png"
    render_bicone_descent(el, out)
    return out


def main(targets=None):
    apply_library_theme()
    elements = list(all_elements_v13()) if targets is None else targets
    total = len(elements)
    for i, el in enumerate(elements, 1):
        try:
            render_one(el)
            print(f"[{i:>3}/{total}] v13_01 Z={el.Z:>3} {el.symbol:>2} OK", flush=True)
        except Exception as exc:  # noqa: BLE001
            print(f"[{i:>3}/{total}] v13_01 Z={el.Z:>3} {el.symbol:>2} FAIL: {exc}", flush=True)


if __name__ == "__main__":
    import sys
    if "--pilot" in sys.argv:
        pilot = [load_element_v13(Z) for Z in (1, 6, 26, 64, 92)]
        main([el for el in pilot if el is not None])
    else:
        main()
