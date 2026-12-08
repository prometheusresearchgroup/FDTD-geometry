"""V3 — Per-shell cipher vs. spherical harmonic Chladni-like comparison.

Fixes two issues with v2:
  1. v2 rendered |Y_ℓᵐ|² (always-positive magnitude) which produces flat
     heatmap-style coloration.  V3 renders the SIGNED real spherical
     harmonic Re(Y_ℓᵐ) with a diverging red/blue colormap and explicit
     zero-contour nodal lines — the spherical analog of Chladni patterns.
  2. v2 stacked all of an element's electrons onto one normalized unit
     sphere, collapsing multiple antipodal pairs to (0, 0, ±1).  V3 renders
     ONE sphere per occupied shell, with cipher's canonical_pts(occupancy)
     positions for that shell overlaid on the spherical harmonic for that
     shell's ℓ.

Comparison logic:
  - Full shell (occupancy = 2(2ℓ+1)): cipher's polyhedral vertices should
    match the union of Y_ℓᵐ antinodes across all m for that ℓ.
  - Partial shell (occupancy < full): cipher's canonical_pts(n) gives the
    n-vertex maximally-symmetric polyhedron on a sphere (antipodal for n=2,
    tetrahedron for n=4, octahedron for n=6, cube for n=8, icosahedron for
    n=12).  In QM this corresponds to Hund's-rule occupation of specific
    m's; cipher's geometric choice is the polyhedral covering.

Anchor memory: [[cipher-vocabulary-from-spherical-harmonic-primes]],
[[electron-as-frequency-peak]].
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
from scipy.special import sph_harm_y as _sph_harm_y


def sph_harm(m, ell, phi, theta):
    return _sph_harm_y(ell, m, theta, phi)


SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
from _v13_common import (  # noqa: E402
    LIBRARY,
    apply_library_theme,
    canonical_pts,
    load_element_v13,
)

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "spherical_harmonic_cipher_prototype_v3"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def sample_sphere(n_theta: int = 90, n_phi: int = 180):
    theta = np.linspace(0, math.pi, n_theta)
    phi = np.linspace(0, 2 * math.pi, n_phi)
    THETA, PHI = np.meshgrid(theta, phi, indexing="ij")
    X = np.sin(THETA) * np.cos(PHI)
    Y = np.sin(THETA) * np.sin(PHI)
    Z = np.cos(THETA)
    return THETA, PHI, X, Y, Z


def real_sph_harm(ell, m, THETA, PHI):
    """Real-valued spherical harmonic basis (signed; nodal lines = zeros)."""
    Y = sph_harm(abs(m), ell, PHI, THETA)
    if m > 0:
        return math.sqrt(2.0) * np.real(Y)
    elif m < 0:
        return math.sqrt(2.0) * np.imag(Y)
    else:
        return np.real(Y)


def full_shell_density(ell, THETA, PHI):
    """Sum |Y_ℓᵐ|² over m from -ℓ to +ℓ.

    Identically equal to (2ℓ+1)/(4π) by the addition theorem — spherically
    symmetric.  Used to confirm full-shell density is uniform.
    """
    total = np.zeros_like(THETA)
    for m in range(-ell, ell + 1):
        Y = sph_harm(m, ell, PHI, THETA)
        total += np.abs(Y) ** 2
    return total


def cipher_shell_positions(el, shell_idx: int):
    """Cipher's per-electron positions for the shell at shell_idx.

    Returns (positions_unit_sphere, occupancy, label, ell, rung).
    Positions are on the unit sphere (one shell at a time, no collapse).
    """
    sh = el.shells[shell_idx]
    pts = canonical_pts(sh.occupancy, r=1.0)
    block_to_ell = {"s": 0, "p": 1, "d": 2, "f": 3}
    ell = block_to_ell.get(sh.block, 0)
    return pts, sh.occupancy, sh.subshell, ell


def render_one_shell_panel(ax, ell, m_choice, THETA, PHI, X, Y, Z, cipher_pts,
                            occupancy, shell_label, full_shell=False):
    """Render one shell's comparison: signed Y_ℓᵐ + cipher positions.

    m_choice = None for full-shell density (sum over m).
    Otherwise m_choice is the m to display Re(Y_ℓᵐ).
    """
    if full_shell:
        # Full shell: spherically symmetric density, draw a faint uniform sphere
        ax.plot_surface(X, Y, Z, rcount=40, ccount=80,
                        color=LIBRARY["blue"], alpha=0.18,
                        edgecolor="none", shade=False)
        title_extra = f"  FULL SHELL  Σ|Y_ℓᵐ|² (uniform)"
    else:
        real_Y = real_sph_harm(ell, m_choice, THETA, PHI)
        max_amp = np.max(np.abs(real_Y))
        if max_amp < 1e-12:
            max_amp = 1.0
        normed = real_Y / max_amp
        # Diverging colormap: blue negative, red positive, white at zero
        facecolors = plt.cm.RdBu_r((normed + 1) / 2)
        ax.plot_surface(X, Y, Z, rcount=45, ccount=90,
                        facecolors=facecolors, alpha=0.85,
                        edgecolor="none", shade=False)
        # Nodal line: draw zero contour as ridge of darker color points
        nodal_mask = np.abs(real_Y) < 0.03 * max_amp
        if nodal_mask.any():
            nx = X[nodal_mask]
            ny = Y[nodal_mask]
            nz = Z[nodal_mask]
            ax.scatter(nx, ny, nz, c=LIBRARY["text"], s=0.6, alpha=0.7)
        title_extra = f"  Re(Y_{ell}^{m_choice})"

    # Cipher positions
    if cipher_pts is not None and len(cipher_pts):
        cp = cipher_pts.copy()
        cp = cp / np.maximum(np.linalg.norm(cp, axis=1, keepdims=True), 1e-12)
        ax.scatter(cp[:, 0] * 1.13, cp[:, 1] * 1.13, cp[:, 2] * 1.13,
                   c=LIBRARY["gold"], s=70, marker="o",
                   edgecolors=LIBRARY["text"], linewidths=0.7, zorder=4)

    ax.set_axis_off()
    ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.3, 1.3); ax.set_zlim(-1.3, 1.3)
    try: ax.set_box_aspect((1, 1, 1))
    except Exception: pass
    ax.set_title(f"{shell_label}  (occ={occupancy}){title_extra}",
                 color=LIBRARY["text"], fontsize=10)


def render_element_per_shell(Z: int, output_path):
    apply_library_theme()
    el = load_element_v13(Z)
    if el is None:
        return None

    THETA, PHI, X, Y, Z_grid = sample_sphere()
    n_shells = len(el.shells)

    # For each shell, render (a) Re(Y_ℓ⁰) (axisymmetric mode) and
    # (b) Re(Y_ℓ^ℓ) (highest-m equatorial mode), each with cipher overlay.
    # Plus the cipher's standalone polyhedral arrangement.
    # 3 panels per shell.
    cols = 3
    rows = n_shells
    fig = plt.figure(figsize=(4.5 * cols, 4.5 * rows), facecolor=LIBRARY["bg"])

    block_to_ell = {"s": 0, "p": 1, "d": 2, "f": 3}

    for sh_idx, sh in enumerate(el.shells):
        ell = block_to_ell.get(sh.block, 0)
        cipher_pts = canonical_pts(sh.occupancy, r=1.0)
        full = (sh.occupancy >= sh.capacity)

        # Panel 1: Re(Y_ℓ⁰)
        ax1 = fig.add_subplot(rows, cols, sh_idx * cols + 1, projection="3d")
        ax1.set_facecolor(LIBRARY["bg"])
        if ell == 0:
            render_one_shell_panel(ax1, ell, 0, THETA, PHI, X, Y, Z_grid,
                                    cipher_pts, sh.occupancy, sh.subshell,
                                    full_shell=True)
        else:
            render_one_shell_panel(ax1, ell, 0, THETA, PHI, X, Y, Z_grid,
                                    cipher_pts, sh.occupancy, sh.subshell)

        # Panel 2: Re(Y_ℓ^ℓ)
        ax2 = fig.add_subplot(rows, cols, sh_idx * cols + 2, projection="3d")
        ax2.set_facecolor(LIBRARY["bg"])
        if ell == 0:
            # No higher m; show the same uniform
            render_one_shell_panel(ax2, ell, 0, THETA, PHI, X, Y, Z_grid,
                                    cipher_pts, sh.occupancy, sh.subshell,
                                    full_shell=True)
        else:
            render_one_shell_panel(ax2, ell, ell, THETA, PHI, X, Y, Z_grid,
                                    cipher_pts, sh.occupancy, sh.subshell)

        # Panel 3: cipher polyhedron alone (no Y_ℓᵐ background)
        ax3 = fig.add_subplot(rows, cols, sh_idx * cols + 3, projection="3d")
        ax3.set_facecolor(LIBRARY["bg"])
        # Plain unit-sphere wireframe
        ax3.plot_wireframe(X, Y, Z_grid, color=LIBRARY["border_light"],
                           rcount=12, ccount=24, alpha=0.25, linewidth=0.3)
        if cipher_pts is not None and len(cipher_pts):
            cp = cipher_pts.copy()
            cp = cp / np.maximum(np.linalg.norm(cp, axis=1, keepdims=True), 1e-12)
            ax3.scatter(cp[:, 0], cp[:, 1], cp[:, 2],
                        c=LIBRARY["gold"], s=80, edgecolors=LIBRARY["text"],
                        linewidths=0.7, zorder=3)
            # Connecting edges (polyhedral hull, optional)
            if len(cp) >= 4:
                from scipy.spatial import ConvexHull
                try:
                    hull = ConvexHull(cp)
                    for simplex in hull.simplices:
                        tri_x = cp[simplex, 0]
                        tri_y = cp[simplex, 1]
                        tri_z = cp[simplex, 2]
                        tri_x = np.append(tri_x, tri_x[0])
                        tri_y = np.append(tri_y, tri_y[0])
                        tri_z = np.append(tri_z, tri_z[0])
                        ax3.plot(tri_x, tri_y, tri_z, color=LIBRARY["gold"],
                                 alpha=0.45, linewidth=0.6)
                except Exception:
                    pass
            elif len(cp) == 2:
                ax3.plot(cp[:, 0], cp[:, 1], cp[:, 2], color=LIBRARY["gold"],
                         alpha=0.6, linewidth=0.8)
        ax3.set_axis_off()
        ax3.set_xlim(-1.3, 1.3); ax3.set_ylim(-1.3, 1.3); ax3.set_zlim(-1.3, 1.3)
        try: ax3.set_box_aspect((1, 1, 1))
        except Exception: pass
        poly = polyhedron_name(sh.occupancy)
        ax3.set_title(f"{sh.subshell}  cipher polyhedron: {poly}",
                      color=LIBRARY["text"], fontsize=10)

    fig.suptitle(f"{el.symbol} (Z={Z})  —  per-shell cipher vs spherical harmonic\n"
                 f"col 1: Re(Y_ℓ⁰)  ·  col 2: Re(Y_ℓ^ℓ)  ·  col 3: cipher polyhedron alone\n"
                 f"(gold = cipher electron positions  /  red+blue = signed Y, white line = nodal)",
                 color=LIBRARY["text"], fontsize=12, y=0.998)
    fig.tight_layout()
    fig.savefig(output_path, dpi=160, facecolor=LIBRARY["bg"])
    plt.close(fig)
    return el


def polyhedron_name(n: int) -> str:
    return {
        1: "single point", 2: "antipodal pair", 3: "triangle",
        4: "tetrahedron", 5: "trigonal bipyramid (fib)",
        6: "octahedron", 7: "fib sphere", 8: "cube",
        9: "fib sphere", 10: "fib sphere", 11: "fib sphere",
        12: "icosahedron", 13: "fib sphere", 14: "fib sphere",
    }.get(n, "fib sphere")


def render_full_shell_match_summary(output_path):
    """Headline panel: for each ℓ with prime 2ℓ+1, show the cipher polyhedron
    that matches the FULL shell capacity 2(2ℓ+1), with the union of |Y_ℓᵐ|²
    antinodes (which is uniform — so we just show the polyhedron with the
    cipher's count).
    """
    apply_library_theme()
    cases = [
        (0, 2, "s shell  (full, capacity 2)"),
        (1, 6, "p shell  (full, capacity 6)"),
        (2, 10, "d shell  (full, capacity 10)"),
        (3, 14, "f shell  (full, capacity 14)"),
    ]
    THETA, PHI, X, Y, Z = sample_sphere(60, 120)
    fig = plt.figure(figsize=(16, 4.5), facecolor=LIBRARY["bg"])
    for i, (ell, cap, label) in enumerate(cases):
        ax = fig.add_subplot(1, 4, i + 1, projection="3d")
        ax.set_facecolor(LIBRARY["bg"])
        # Faint sphere
        ax.plot_wireframe(X, Y, Z, color=LIBRARY["border_light"],
                          rcount=10, ccount=20, alpha=0.2, linewidth=0.3)
        # Cipher polyhedron for full shell
        pts = canonical_pts(cap, r=1.0)
        if pts.size:
            cp = pts / np.maximum(np.linalg.norm(pts, axis=1, keepdims=True), 1e-12)
            ax.scatter(cp[:, 0], cp[:, 1], cp[:, 2],
                       c=LIBRARY["gold"], s=80, edgecolors=LIBRARY["text"],
                       linewidths=0.7, zorder=3)
            # Hull edges
            if len(cp) >= 4:
                from scipy.spatial import ConvexHull
                try:
                    hull = ConvexHull(cp)
                    for simplex in hull.simplices:
                        tri = np.append(simplex, simplex[0])
                        ax.plot(cp[tri, 0], cp[tri, 1], cp[tri, 2],
                                color=LIBRARY["gold"], alpha=0.4, linewidth=0.5)
                except Exception:
                    pass
            elif len(cp) == 2:
                ax.plot(cp[:, 0], cp[:, 1], cp[:, 2], color=LIBRARY["gold"],
                        alpha=0.6, linewidth=0.8)
        ax.set_axis_off()
        ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.3, 1.3); ax.set_zlim(-1.3, 1.3)
        try: ax.set_box_aspect((1, 1, 1))
        except Exception: pass
        ax.set_title(f"{label}\nℓ={ell}, 2ℓ+1={2*ell+1}, polyhedron: {polyhedron_name(cap)}",
                     color=LIBRARY["text"], fontsize=10)
    fig.suptitle("Cipher polyhedral arrangements for FULL shells\n"
                 "(full-shell |Y_ℓᵐ|² density summed over m is spherically uniform; "
                 "cipher gives the discrete vertex positions)",
                 color=LIBRARY["text"], fontsize=12, y=0.99)
    fig.tight_layout()
    fig.savefig(output_path, dpi=170, facecolor=LIBRARY["bg"])
    plt.close(fig)


def render_partial_shell_match_examples(output_path):
    """For partial shells, show cipher's polyhedron alongside the Y_ℓᵐ patterns
    that QM Hund's-rule occupation would correspond to.
    """
    apply_library_theme()
    THETA, PHI, X, Y, Z = sample_sphere(80, 160)
    # 2p occupancy 2 (C-like), 4 (O-like), 6 (Ne-like)
    cases = [
        (1, 2, "C-like 2p²", 0),     # antipodal on z; cipher canonical_pts(2)
        (1, 4, "O-like 2p⁴", 0),     # tetrahedron
        (1, 6, "Ne-like 2p⁶", 0),    # octahedron — full shell
    ]
    fig = plt.figure(figsize=(15, 5), facecolor=LIBRARY["bg"])
    for i, (ell, n, label, m_choice) in enumerate(cases):
        ax = fig.add_subplot(1, 3, i + 1, projection="3d")
        ax.set_facecolor(LIBRARY["bg"])
        cipher_pts = canonical_pts(n, r=1.0)
        full = (n >= 2 * (2 * ell + 1))
        render_one_shell_panel(ax, ell, m_choice, THETA, PHI, X, Y, Z,
                                cipher_pts, n, label, full_shell=full)
    fig.suptitle("Partial-shell cipher vs Re(Y_1⁰): when does cipher's "
                 "polyhedron match the spherical harmonic structure?\n"
                 "2p²: antipodal — matches Y_1⁰ axial antinodes.  "
                 "2p⁴: tetrahedron — does NOT match Y_1 antinode set.  "
                 "2p⁶ FULL: octahedron — matches union of Y_1ᵐ antinodes.",
                 color=LIBRARY["text"], fontsize=11, y=0.98)
    fig.tight_layout()
    fig.savefig(output_path, dpi=170, facecolor=LIBRARY["bg"])
    plt.close(fig)


def main():
    print("V3 spherical harmonic per-shell prototype")
    print(f"  Output dir: {OUTPUT_DIR}")

    print("\n[1] Full-shell match summary...")
    render_full_shell_match_summary(OUTPUT_DIR / "full_shell_polyhedron_summary.png")
    print(f"  Wrote: full_shell_polyhedron_summary.png")

    print("\n[2] Partial-shell match examples (Y_1⁰ vs C/O/Ne cipher)...")
    render_partial_shell_match_examples(OUTPUT_DIR / "partial_shell_examples.png")
    print(f"  Wrote: partial_shell_examples.png")

    print("\n[3] Per-element per-shell renders...")
    demo_elements = [1, 2, 6, 8, 10, 18, 29, 36, 47]
    for Z in demo_elements:
        el = render_element_per_shell(Z, OUTPUT_DIR / f"per_shell_Z{Z:03d}.png")
        if el is not None:
            shells = ", ".join(sh.subshell for sh in el.shells)
            print(f"  Z={Z} {el.symbol}: shells = {shells}")

    print(f"\nAll outputs in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
