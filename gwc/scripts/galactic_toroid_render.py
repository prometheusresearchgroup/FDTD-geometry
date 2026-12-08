"""Galactic-toroid visualization of existing cipher predictions.

Per user 2026-05-20: the cipher's existing canonical_pts already encodes the
galactic-toroid structure.  No predictions change; only the visualization.
Each shell rendered as:
  - Nucleus dot at origin (the "black hole" of the atomic-galactic analog)
  - Shaded central absence (the centrifugal-barrier region; the toroidal hole)
  - Event horizon ring at r=1 (where cipher vertices concentrate)
  - Cipher vertices on the event horizon (the discrete density peaks)
  - Implied density falloff outward (rendered as soft glow)

For ℓ=0 single electron (n=1): cipher places at origin = at the nucleus =
the s-shell radial peak at r=0.  No event horizon needed; the bipolar pair
(n=2) sits at antipodal positions on the event horizon per
[[bipolar-spin-as-spatial-separation]].
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
from _v13_common import (  # noqa: E402
    LIBRARY,
    apply_library_theme,
    canonical_pts,
    load_element_v13,
)

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "galactic_toroid_render"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

BLOCK_TO_ELL = {"s": 0, "p": 1, "d": 2, "f": 3}


def render_galactic_toroid_panel(ax, ell: int, occupancy: int, subshell: str):
    """Render one shell as galactic-toroid view.

    Layers (innermost to outermost):
      0. Nucleus dot at origin
      1. Central absence (shaded sphere at r < r_inner)
      2. Event horizon ring at r = 1
      3. Cipher vertices on event horizon
      4. Density falloff glow (light shading at r > 1)
    """
    ax.set_facecolor(LIBRARY["bg"])

    cipher_pts = canonical_pts(occupancy, r=1.0)
    if len(cipher_pts) == 0:
        ax.text(0, 0, 0, "(empty)", color=LIBRARY["text_dim"])
        return

    radii = np.linalg.norm(cipher_pts, axis=1)
    has_origin = (radii < 1e-9).any()
    nonzero_mask = radii > 1e-9

    # Determine geometry mode by ℓ
    if ell == 0 and not nonzero_mask.any():
        # Single s-electron at nucleus (n=1 case): no event horizon
        mode = "s_single_at_nucleus"
        r_inner = 0.0
        r_event = 0.3  # small marker
    elif ell == 0 and nonzero_mask.any():
        # Paired s-electrons (n=2): antipodal pair = bipolar event horizon
        mode = "s_paired_bipolar"
        r_inner = 0.4
        r_event = 1.0
    else:
        # ℓ ≥ 1: standard galactic-toroid with centrifugal-barrier hole
        mode = "galactic_toroid"
        # Bigger central absence for higher ℓ (deeper centrifugal barrier)
        r_inner = 0.25 + 0.10 * ell
        r_event = 1.0

    # Layer 4: outer density falloff glow (rendered first, behind)
    if mode == "galactic_toroid":
        u = np.linspace(0, 2 * np.pi, 40)
        v = np.linspace(0, np.pi, 25)
        r_glow = 1.35
        X = r_glow * np.outer(np.cos(u), np.sin(v))
        Y = r_glow * np.outer(np.sin(u), np.sin(v))
        Z = r_glow * np.outer(np.ones_like(u), np.cos(v))
        ax.plot_surface(X, Y, Z, color=LIBRARY["gold"], alpha=0.04,
                        edgecolor="none", shade=False)

    # Layer 2: event horizon (sphere at r=r_event, very faint)
    u = np.linspace(0, 2 * np.pi, 50)
    v = np.linspace(0, np.pi, 30)
    X = r_event * np.outer(np.cos(u), np.sin(v))
    Y = r_event * np.outer(np.sin(u), np.sin(v))
    Z = r_event * np.outer(np.ones_like(u), np.cos(v))
    ax.plot_surface(X, Y, Z, color=LIBRARY["blue_light"], alpha=0.08,
                    edgecolor="none", shade=False)

    # Layer 1: central absence (shaded inner region for ℓ ≥ 1)
    if r_inner > 0:
        X = r_inner * np.outer(np.cos(u), np.sin(v))
        Y = r_inner * np.outer(np.sin(u), np.sin(v))
        Z = r_inner * np.outer(np.ones_like(u), np.cos(v))
        ax.plot_surface(X, Y, Z, color=LIBRARY["accent"], alpha=0.10,
                        edgecolor="none", shade=False)

    # Layer 3: cipher vertices on event horizon
    if nonzero_mask.any():
        ax.scatter(cipher_pts[nonzero_mask, 0],
                   cipher_pts[nonzero_mask, 1],
                   cipher_pts[nonzero_mask, 2],
                   c=LIBRARY["gold"], s=110,
                   edgecolors=LIBRARY["text"], linewidths=0.6, zorder=10)
    if has_origin:
        # Single-electron case: electron AT origin = at nucleus
        ax.scatter([0], [0], [0], c=LIBRARY["gold"], s=150, marker="o",
                   edgecolors=LIBRARY["text"], linewidths=0.8, zorder=10)

    # Layer 0: nucleus marker (red +)
    ax.scatter([0], [0], [0], c=LIBRARY["accent"], s=200, marker="+",
               linewidths=2.5, zorder=11)

    ax.set_axis_off()
    rng = 1.5
    ax.set_xlim(-rng, rng); ax.set_ylim(-rng, rng); ax.set_zlim(-rng, rng)
    try: ax.set_box_aspect((1, 1, 1))
    except Exception: pass

    if mode == "s_single_at_nucleus":
        subtitle = "single s-electron at nucleus"
    elif mode == "s_paired_bipolar":
        subtitle = "paired s-electrons: bipolar antipodes"
    else:
        subtitle = f"ℓ={ell} galactic-toroid: nucleus + central absence + event horizon"

    ax.set_title(f"{subshell} (n={occupancy})\n{subtitle}",
                 color=LIBRARY["text"], fontsize=10)


def render_element_galactic(Z: int, output_path: Path):
    apply_library_theme()
    el = load_element_v13(Z)
    if el is None:
        return None
    n_shells = len(el.shells)
    cols = min(n_shells, 4)
    rows = math.ceil(n_shells / cols)
    fig = plt.figure(figsize=(4.0 * cols, 4.0 * rows + 1.2),
                      facecolor=LIBRARY["bg"])
    for idx, sh in enumerate(el.shells):
        ell = BLOCK_TO_ELL.get(sh.block, 0)
        ax = fig.add_subplot(rows, cols, idx + 1, projection="3d")
        render_galactic_toroid_panel(ax, ell, sh.occupancy, sh.subshell)

    fig.suptitle(f"{el.symbol} (Z={Z})  —  galactic-toroid view of cipher\n"
                 f"nucleus (red +) · central absence (red) · event horizon (blue) · "
                 f"cipher peaks (gold)",
                 color=LIBRARY["text"], fontsize=12, y=0.995)
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)
    return el


def main():
    print("Galactic-toroid rendering of existing cipher predictions")
    print(f"Output: {OUTPUT_DIR}\n")

    demo_elements = [
        (1, "H"), (2, "He"), (6, "C"), (8, "O"),
        (10, "Ne"), (26, "Fe"), (29, "Cu"), (63, "Eu"),
    ]
    for Z, sym in demo_elements:
        path = OUTPUT_DIR / f"galactic_v1_Z{Z:03d}_{sym}.png"
        print(f"Rendering Z={Z} ({sym})...")
        el = render_element_galactic(Z, path)
        if el is not None:
            print(f"  Wrote: {path.name}  ({len(el.shells)} shells)")


if __name__ == "__main__":
    main()
