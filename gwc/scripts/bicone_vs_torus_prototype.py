"""Bicone vs Toroidal cipher placement comparison prototype (2026-05-20).

Side-by-side renders of canonical_pts(n) vs canonical_pts_toroidal(n) for each
shell capacity n in cipher's vocabulary.  Nucleus marked at origin in both;
substrate manifold shown for orientation (sphere for bicone, torus for torus).

Origin: user 2026-05-20 noting the bicone "collapses inward" toward the
nucleus, recapitulating orbit-decay pathology.  Toroidal rendering places
nucleus in the central hole; cloud is a ring around it; no collapse direction.

Output: analyses/bicone_vs_torus_comparison/
  - shell_capacity_comparison.png  — n=1..14 grid
  - element_comparison_<sym>.png   — per-element multi-shell side-by-side
  - geometric_metrics.txt          — pair-distance + radius-to-nucleus tables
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
    canonical_pts_toroidal,
    load_element_v13,
)

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "bicone_vs_torus_comparison"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

R_MAJOR = 1.0
R_MINOR = 0.35


# ---------------------------------------------------------------------------
# Surface helpers
# ---------------------------------------------------------------------------

def render_sphere_surface(ax, r: float = 1.0, alpha: float = 0.10):
    u = np.linspace(0, 2 * np.pi, 60)
    v = np.linspace(0, np.pi, 30)
    X = r * np.outer(np.cos(u), np.sin(v))
    Y = r * np.outer(np.sin(u), np.sin(v))
    Z = r * np.outer(np.ones_like(u), np.cos(v))
    ax.plot_surface(X, Y, Z, color=LIBRARY["blue"], alpha=alpha,
                    edgecolor="none", shade=False)


def render_bicone_surface(ax, r: float = 1.0, h: float = 1.0, alpha: float = 0.10):
    """Two cones tip-to-tip, apex at origin, opening to ±z."""
    u = np.linspace(0, 2 * np.pi, 60)
    z_up = np.linspace(0, h, 20)
    Z_up, U_up = np.meshgrid(z_up, u)
    R_up = r * (Z_up / h)
    X_up = R_up * np.cos(U_up)
    Y_up = R_up * np.sin(U_up)
    ax.plot_surface(X_up, Y_up, Z_up, color=LIBRARY["accent"], alpha=alpha,
                    edgecolor="none", shade=False)
    Z_dn = -Z_up
    ax.plot_surface(X_up, Y_up, Z_dn, color=LIBRARY["accent"], alpha=alpha,
                    edgecolor="none", shade=False)


def render_torus_surface(ax, R: float = R_MAJOR, r: float = R_MINOR,
                          alpha: float = 0.15):
    u = np.linspace(0, 2 * np.pi, 60)
    v = np.linspace(0, 2 * np.pi, 30)
    U, V = np.meshgrid(u, v)
    X = (R + r * np.cos(V)) * np.cos(U)
    Y = (R + r * np.cos(V)) * np.sin(U)
    Z = r * np.sin(V)
    ax.plot_surface(X, Y, Z, color=LIBRARY["blue"], alpha=alpha,
                    edgecolor="none", shade=False)


def setup_axes(ax, rng: float = 1.6):
    ax.set_axis_off()
    ax.set_xlim(-rng, rng); ax.set_ylim(-rng, rng); ax.set_zlim(-rng, rng)
    try:
        ax.set_box_aspect((1, 1, 1))
    except Exception:
        pass


# ---------------------------------------------------------------------------
# Panel renderers
# ---------------------------------------------------------------------------

def render_bicone_panel(ax, n: int):
    pts = canonical_pts(n, r=1.0)
    render_sphere_surface(ax)
    render_bicone_surface(ax)
    if len(pts) > 0:
        # Draw electron peaks
        ax.scatter(pts[:, 0], pts[:, 1], pts[:, 2],
                   c=LIBRARY["gold"], s=120,
                   edgecolors=LIBRARY["text"], linewidths=0.7, zorder=10)
        # Lines from origin to each peak (so collapse-direction is visible)
        for p in pts:
            if np.linalg.norm(p) > 1e-9:
                ax.plot([0, p[0]], [0, p[1]], [0, p[2]],
                        color=LIBRARY["border_light"], linewidth=0.6, alpha=0.5)
    # Nucleus at origin
    ax.scatter([0], [0], [0], c=LIBRARY["accent"], s=180, marker="x", linewidths=2.5,
               zorder=11)
    setup_axes(ax, rng=1.45)
    ax.set_title(f"bicone n={n}: nucleus at apex pinch",
                 color=LIBRARY["text"], fontsize=10)


def render_torus_panel(ax, n: int):
    pts = canonical_pts_toroidal(n, R_major=R_MAJOR, r_minor=R_MINOR)
    render_torus_surface(ax)
    if len(pts) > 0:
        ax.scatter(pts[:, 0], pts[:, 1], pts[:, 2],
                   c=LIBRARY["gold"], s=120,
                   edgecolors=LIBRARY["text"], linewidths=0.7, zorder=10)
        # Lines from nucleus (origin) to each peak — note these now go through
        # the central hole, not collapse to a point on the manifold
        for p in pts:
            ax.plot([0, p[0]], [0, p[1]], [0, p[2]],
                    color=LIBRARY["border_light"], linewidth=0.6, alpha=0.4)
    # Nucleus in central hole
    ax.scatter([0], [0], [0], c=LIBRARY["accent"], s=180, marker="x", linewidths=2.5,
               zorder=11)
    setup_axes(ax, rng=1.5)
    ax.set_title(f"torus n={n}: nucleus in central hole",
                 color=LIBRARY["text"], fontsize=10)


# ---------------------------------------------------------------------------
# Geometric metrics
# ---------------------------------------------------------------------------

def geometry_metrics(pts: np.ndarray) -> dict:
    if len(pts) == 0:
        return {"n": 0}
    radii = np.linalg.norm(pts, axis=1)
    if len(pts) >= 2:
        diffs = pts[:, None, :] - pts[None, :, :]
        dists = np.linalg.norm(diffs, axis=-1)
        # take only upper triangle, excluding zeros
        iu = np.triu_indices(len(pts), k=1)
        pair_distances = dists[iu]
        min_pair = float(np.min(pair_distances))
        mean_pair = float(np.mean(pair_distances))
    else:
        min_pair = float("nan")
        mean_pair = float("nan")
    return {
        "n": len(pts),
        "min_radius": float(np.min(radii)),
        "max_radius": float(np.max(radii)),
        "mean_radius": float(np.mean(radii)),
        "radius_spread": float(np.max(radii) - np.min(radii)),
        "min_pair_dist": min_pair,
        "mean_pair_dist": mean_pair,
    }


def write_metrics_table(output_path: Path):
    ns = [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14]
    lines = []
    lines.append("BICONE vs TOROIDAL — geometric metrics comparison")
    lines.append("=" * 72)
    lines.append("")
    lines.append(f"{'n':>3} {'shape':>7} {'min_r':>8} {'max_r':>8} "
                 f"{'mean_r':>8} {'r_spread':>9} {'min_pd':>8} {'mean_pd':>8}")
    lines.append("-" * 72)
    for n in ns:
        b = geometry_metrics(canonical_pts(n))
        t = geometry_metrics(canonical_pts_toroidal(n))
        lines.append(f"{n:>3} {'bicone':>7} "
                     f"{b['min_radius']:>8.4f} {b['max_radius']:>8.4f} "
                     f"{b['mean_radius']:>8.4f} {b['radius_spread']:>9.4f} "
                     f"{b['min_pair_dist']:>8.4f} {b['mean_pair_dist']:>8.4f}")
        lines.append(f"{'':>3} {'torus':>7} "
                     f"{t['min_radius']:>8.4f} {t['max_radius']:>8.4f} "
                     f"{t['mean_radius']:>8.4f} {t['radius_spread']:>9.4f} "
                     f"{t['min_pair_dist']:>8.4f} {t['mean_pair_dist']:>8.4f}")
        lines.append("")
    lines.append("Key observations to scan for:")
    lines.append("  * min_radius for bicone: where 0 appears, electron sits AT nucleus")
    lines.append("    (bicone n=1 returns origin — geometric pathology).")
    lines.append("  * radius_spread should be ~0 for torus (uniform-radius ring)")
    lines.append("    but >0 for bicone-halved cases (hemisphere rings at z=±h vs")
    lines.append("    equator vertex at z=0).")
    lines.append("  * min_pair_dist: lower bound on electron-electron separation.")
    lines.append("    Higher = better-spaced cloud.")
    output_path.write_text("\n".join(lines))
    return lines


# ---------------------------------------------------------------------------
# Main composite renders
# ---------------------------------------------------------------------------

def render_capacity_grid(output_path: Path):
    apply_library_theme()
    ns = [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14]
    rows = len(ns)
    fig = plt.figure(figsize=(10, 4.0 * rows), facecolor=LIBRARY["bg"])
    for idx, n in enumerate(ns):
        ax1 = fig.add_subplot(rows, 2, 2 * idx + 1, projection="3d")
        ax1.set_facecolor(LIBRARY["bg"])
        render_bicone_panel(ax1, n)
        ax2 = fig.add_subplot(rows, 2, 2 * idx + 2, projection="3d")
        ax2.set_facecolor(LIBRARY["bg"])
        render_torus_panel(ax2, n)
    fig.suptitle("Cipher placement: bicone (sphere + apex pinch) vs torus "
                 "(nucleus in central hole)",
                 color=LIBRARY["text"], fontsize=13, y=0.999)
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)


def render_element_comparison(Z: int, output_path: Path):
    apply_library_theme()
    el = load_element_v13(Z)
    if el is None:
        return None
    rows = len(el.shells)
    fig = plt.figure(figsize=(10, 4.0 * rows + 1.2), facecolor=LIBRARY["bg"])
    for sh_idx, sh in enumerate(el.shells):
        ax1 = fig.add_subplot(rows, 2, 2 * sh_idx + 1, projection="3d")
        ax1.set_facecolor(LIBRARY["bg"])
        render_bicone_panel(ax1, sh.occupancy)
        ax1.set_title(f"{sh.subshell} (n={sh.occupancy}) — bicone",
                      color=LIBRARY["text"], fontsize=10)
        ax2 = fig.add_subplot(rows, 2, 2 * sh_idx + 2, projection="3d")
        ax2.set_facecolor(LIBRARY["bg"])
        render_torus_panel(ax2, sh.occupancy)
        ax2.set_title(f"{sh.subshell} (n={sh.occupancy}) — torus",
                      color=LIBRARY["text"], fontsize=10)
    fig.suptitle(f"{el.symbol} (Z={Z}): bicone vs toroidal per-shell",
                 color=LIBRARY["text"], fontsize=13, y=0.998)
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)
    return el


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("Bicone vs Toroidal cipher placement prototype")
    print(f"Output: {OUTPUT_DIR}\n")

    # Per-capacity grid
    cap_path = OUTPUT_DIR / "shell_capacity_comparison.png"
    print("Rendering shell-capacity grid (n=1..14)...")
    render_capacity_grid(cap_path)
    print(f"  Wrote: {cap_path.name}")

    # Geometric metrics table
    metrics_path = OUTPUT_DIR / "geometric_metrics.txt"
    print("Computing geometric metrics...")
    write_metrics_table(metrics_path)
    print(f"  Wrote: {metrics_path.name}")

    # Per-element comparisons
    demo_elements = [
        (1, "H"),
        (2, "He"),
        (6, "C"),
        (7, "N"),
        (8, "O"),
        (10, "Ne"),
        (26, "Fe"),
        (29, "Cu"),
    ]
    for Z, sym in demo_elements:
        out_path = OUTPUT_DIR / f"element_comparison_Z{Z:03d}_{sym}.png"
        print(f"Rendering element Z={Z} ({sym})...")
        render_element_comparison(Z, out_path)
        print(f"  Wrote: {out_path.name}")

    print(f"\nDone.  Inspect: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
