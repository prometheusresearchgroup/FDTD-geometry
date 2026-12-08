"""V5 unified cipher application — 2D fluid + 3D sphere + 4D S³ per shell.

Merges:
  - Fluid cymatic v2 (Faraday subharmonic dynamics on 2D disk)
  - Spherical harmonic v3 (signed Re(Y_ℓᵐ) on sphere with nodal lines)
  - 4D 24-cell stereographic projection (S³ regime)

Per element: render a multi-row image where each row = one filled shell, and
each shell row has three panels:
  Panel A — 2D fluid Faraday frame at peak amplitude (looks like Chladni
            pattern; dynamic version captured at t=0; the same eigenmode
            pulses subharmonic at f_d/2)
  Panel B — 3D Re(Y_ℓᵐ) on sphere with cipher polyhedron overlay
  Panel C — 4D 24-cell Schlegel projection; cipher overlay if shell ℓ
            corresponds to 4D regime (lanthanide/actinide flag)

Plus per-shell Faraday animation GIFs for the dynamic view.

Foundation for the website application.  Math is self-contained for ease of
JavaScript port: math.js / numeric.js have Bessel + spherical harmonic
equivalents; rendering layer would port from matplotlib to Three.js / D3.

Anchor memory:
  [[electron-as-frequency-peak]], [[cipher-vocabulary-from-spherical-harmonic-primes]],
  [[cipher-4d-24cell-extension]], [[cipher-4d-s3-hopf-topology]],
  [[fluid-band-photon-interaction]]
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import animation
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
from scipy.special import jn, jn_zeros, sph_harm_y as _sph_harm_y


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
OUTPUT_DIR = REPO_ROOT / "analyses" / "cipher_application_v5"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

BLOCK_TO_ELL = {"s": 0, "p": 1, "d": 2, "f": 3}

# 4D regime: elements where the bicone reaches into S³ (per
# [[cipher-4d-24cell-extension]]).  Tentative: lanthanides + actinides.
# Light elements get the 24-cell wireframe shown for reference but no
# cipher highlighting.
LANTHANIDES = set(range(57, 72))   # La..Lu
ACTINIDES = set(range(89, 104))    # Ac..Lr
FOURD_REGIME = LANTHANIDES | ACTINIDES


# ---------------------------------------------------------------------------
# 2D fluid Faraday frame (linearized Faraday eigenmode on disk)
# ---------------------------------------------------------------------------

def faraday_2d_pattern(m: int, n: int, R: float = 1.0, grid_size: int = 200):
    """Linearized Faraday subharmonic eigenmode on circular disk.

    η(r, θ) = J_m(k_{m,n} · r) · cos(m·θ)
    where k_{m,n} is the n-th zero of J_m divided by R.

    Returns X, Y, pattern (real signed amplitude at peak phase).
    """
    zeros = jn_zeros(m, n)
    k = zeros[n - 1] / R
    x = np.linspace(-R, R, grid_size)
    y = np.linspace(-R, R, grid_size)
    X, Y = np.meshgrid(x, y)
    Rmat = np.sqrt(X ** 2 + Y ** 2)
    Theta = np.arctan2(Y, X)
    W = jn(m, k * Rmat) * np.cos(m * Theta)
    W = np.where(Rmat <= R, W, np.nan)
    return X, Y, W


def render_panel_2d_fluid(ax, m: int, n: int, R: float = 1.0):
    X, Y, W = faraday_2d_pattern(m, n, R)
    max_amp = np.nanmax(np.abs(W))
    if max_amp < 1e-12:
        max_amp = 1.0
    ax.imshow(W / max_amp, extent=(-R, R, -R, R), cmap="RdBu_r",
              origin="lower", aspect="equal", vmin=-1, vmax=1)
    ax.contour(X, Y, W, levels=[0], colors=[LIBRARY["text"]],
               linewidths=0.6, alpha=0.7)
    theta = np.linspace(0, 2 * np.pi, 100)
    ax.plot(R * np.cos(theta), R * np.sin(theta),
            color=LIBRARY["text"], linewidth=0.7, alpha=0.5)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlim(-1.15 * R, 1.15 * R)
    ax.set_ylim(-1.15 * R, 1.15 * R)
    ax.set_facecolor(LIBRARY["bg"])


# ---------------------------------------------------------------------------
# 3D spherical harmonic on sphere
# ---------------------------------------------------------------------------

def sample_sphere(n_theta: int = 80, n_phi: int = 160):
    theta = np.linspace(0, math.pi, n_theta)
    phi = np.linspace(0, 2 * math.pi, n_phi)
    THETA, PHI = np.meshgrid(theta, phi, indexing="ij")
    X = np.sin(THETA) * np.cos(PHI)
    Y = np.sin(THETA) * np.sin(PHI)
    Z = np.cos(THETA)
    return THETA, PHI, X, Y, Z


def real_sph_harm(ell, m, THETA, PHI):
    Y = sph_harm(abs(m), ell, PHI, THETA)
    if m > 0:
        return math.sqrt(2.0) * np.real(Y)
    elif m < 0:
        return math.sqrt(2.0) * np.imag(Y)
    else:
        return np.real(Y)


def render_panel_3d_sphere(ax, ell: int, m: int, cipher_pts: np.ndarray):
    THETA, PHI, X, Y, Z = sample_sphere()
    if ell == 0:
        # Y_0^0 is constant — render uniform sphere
        ax.plot_surface(X, Y, Z, rcount=40, ccount=80,
                        color=LIBRARY["blue"], alpha=0.3,
                        edgecolor="none", shade=False)
    else:
        real_Y = real_sph_harm(ell, m, THETA, PHI)
        max_amp = np.max(np.abs(real_Y))
        if max_amp < 1e-12:
            max_amp = 1.0
        normed = real_Y / max_amp
        facecolors = plt.cm.RdBu_r((normed + 1) / 2)
        ax.plot_surface(X, Y, Z, rcount=40, ccount=80,
                        facecolors=facecolors, alpha=0.88,
                        edgecolor="none", shade=False)
        # Nodal lines
        nodal_mask = np.abs(real_Y) < 0.04 * max_amp
        if nodal_mask.any():
            ax.scatter(X[nodal_mask], Y[nodal_mask], Z[nodal_mask],
                       c=LIBRARY["text"], s=0.6, alpha=0.7)
    # Cipher overlay
    if cipher_pts is not None and len(cipher_pts):
        cp = cipher_pts / np.maximum(np.linalg.norm(cipher_pts, axis=1,
                                                    keepdims=True), 1e-12)
        ax.scatter(cp[:, 0] * 1.13, cp[:, 1] * 1.13, cp[:, 2] * 1.13,
                   c=LIBRARY["gold"], s=70, marker="o",
                   edgecolors=LIBRARY["text"], linewidths=0.6, zorder=4)
    _setup_3d_axes(ax)


def _setup_3d_axes(ax, rng=1.3):
    ax.set_axis_off()
    ax.set_xlim(-rng, rng); ax.set_ylim(-rng, rng); ax.set_zlim(-rng, rng)
    try: ax.set_box_aspect((1, 1, 1))
    except Exception: pass


# ---------------------------------------------------------------------------
# 4D 24-cell with cipher overlay (if 4D regime)
# ---------------------------------------------------------------------------

def canonical_pts_4d_24cell() -> np.ndarray:
    coords = []
    positions = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    for (i, j) in positions:
        for s1 in [-1, +1]:
            for s2 in [-1, +1]:
                v = [0.0, 0.0, 0.0, 0.0]
                v[i] = float(s1)
                v[j] = float(s2)
                coords.append(v)
    return np.array(coords) / math.sqrt(2.0)


def canonical_pts_4d_edges():
    verts = canonical_pts_4d_24cell()
    edges = []
    for i in range(len(verts)):
        for j in range(i + 1, len(verts)):
            if abs(np.dot(verts[i], verts[j]) - 0.5) < 1e-9:
                edges.append((i, j))
    return edges


def stereographic_project(pts_4d, pole_axis=3, pole_sign=+1):
    indices = [i for i in range(4) if i != pole_axis] + [pole_axis]
    reordered = pts_4d[:, indices]
    denom = 1 - pole_sign * reordered[:, 3]
    denom = np.where(np.abs(denom) < 1e-9, np.sign(denom) * 1e-9, denom)
    return reordered[:, :3] / denom[:, None]


def render_panel_4d_s3(ax, in_4d_regime: bool, n_electrons_in_shell: int = 0):
    """Render 24-cell Schlegel projection.  If in 4D regime, highlight
    the cipher's predicted electron positions (subset of 24-cell vertices)."""
    verts_4d = canonical_pts_4d_24cell()
    edges = canonical_pts_4d_edges()
    verts_3d = stereographic_project(verts_4d)
    # Filter to bounded region
    norms = np.linalg.norm(verts_3d, axis=1)
    finite = norms < 5.0

    # Draw all edges as faint reference
    for (i, j) in edges:
        if not (finite[i] and finite[j]):
            continue
        ax.plot([verts_3d[i, 0], verts_3d[j, 0]],
                [verts_3d[i, 1], verts_3d[j, 1]],
                [verts_3d[i, 2], verts_3d[j, 2]],
                color=LIBRARY["border_light"], alpha=0.4, linewidth=0.5)

    # Vertices colored by w-coordinate
    w_vals = verts_4d[:, 3]
    norm_w = (w_vals - w_vals.min()) / (w_vals.max() - w_vals.min() + 1e-9)
    # If 4D regime: highlight first n_electrons_in_shell vertices (cipher
    # would assign them by some rule; here we just visualize the 24-cell
    # vertex set with the first n highlighted as a placeholder)
    if in_4d_regime and n_electrons_in_shell > 0:
        highlight_mask = np.zeros(len(verts_4d), dtype=bool)
        # Highlight n vertices by upper/equator/lower partition
        # Take vertices sorted by w descending, then by other coords
        sort_idx = np.argsort(-w_vals)
        for k in range(min(n_electrons_in_shell, 24)):
            highlight_mask[sort_idx[k]] = True
        # Draw non-highlighted vertices small
        for i in range(len(verts_4d)):
            if finite[i] and not highlight_mask[i]:
                ax.scatter([verts_3d[i, 0]], [verts_3d[i, 1]], [verts_3d[i, 2]],
                           c=plt.cm.RdBu_r(norm_w[i]), s=30, alpha=0.35,
                           edgecolors=LIBRARY["border"], linewidths=0.3)
        # Highlighted (cipher's electrons in 4D regime)
        for i in range(len(verts_4d)):
            if finite[i] and highlight_mask[i]:
                ax.scatter([verts_3d[i, 0]], [verts_3d[i, 1]], [verts_3d[i, 2]],
                           c=LIBRARY["gold"], s=110,
                           edgecolors=LIBRARY["text"], linewidths=0.8,
                           zorder=10)
    else:
        # Just show all vertices colored by w
        colors = plt.cm.RdBu_r(norm_w)
        ax.scatter(verts_3d[finite, 0], verts_3d[finite, 1], verts_3d[finite, 2],
                   c=colors[finite], s=60,
                   edgecolors=LIBRARY["text"], linewidths=0.5)
    _setup_3d_axes(ax, rng=2.5)


# ---------------------------------------------------------------------------
# Per-element multi-shell render
# ---------------------------------------------------------------------------

def render_element_app_view(Z: int, output_path: Path):
    """Render the unified application view for element Z.

    Grid: rows = filled shells, cols = (2D fluid, 3D sphere, 4D S³)
    """
    apply_library_theme()
    el = load_element_v13(Z)
    if el is None:
        return None
    in_4d = Z in FOURD_REGIME

    n_shells = len(el.shells)
    cols = 3
    rows = n_shells
    fig = plt.figure(figsize=(4.5 * cols, 4.0 * rows + 1.5),
                      facecolor=LIBRARY["bg"])

    for sh_idx, sh in enumerate(el.shells):
        ell = BLOCK_TO_ELL.get(sh.block, 0)
        m_sph = ell  # use Re(Y_ℓ^ℓ) for 3D rendering
        # 2D Chladni mode: m matches ℓ (angular order)
        m_2d = max(1, ell)  # m=0 gives radial J_0; use m=ℓ for non-s
        n_2d = 1
        cipher_pts = canonical_pts(sh.occupancy, r=1.0)

        # Column 1: 2D fluid Faraday frame at peak amplitude
        ax1 = fig.add_subplot(rows, cols, sh_idx * cols + 1)
        if ell == 0:
            render_panel_2d_fluid(ax1, 0, 1)
            ax1.set_title(f"{sh.subshell}  2D fluid: J_0 fundamental\n"
                          f"(ℓ=0; no angular structure)",
                          color=LIBRARY["text"], fontsize=10)
        else:
            render_panel_2d_fluid(ax1, ell, 1)
            ax1.set_title(f"{sh.subshell}  2D fluid: m={ell}, n=1\n"
                          f"Faraday subharmonic on water surface",
                          color=LIBRARY["text"], fontsize=10)

        # Column 2: 3D Re(Y_ℓᵐ) on sphere with cipher overlay
        ax2 = fig.add_subplot(rows, cols, sh_idx * cols + 2, projection="3d")
        ax2.set_facecolor(LIBRARY["bg"])
        render_panel_3d_sphere(ax2, ell, m_sph if ell > 0 else 0, cipher_pts)
        ax2.set_title(f"{sh.subshell}  3D Re(Y_{ell}^{m_sph if ell > 0 else 0})\n"
                      f"+ cipher polyhedron (n={sh.occupancy})",
                      color=LIBRARY["text"], fontsize=10)

        # Column 3: 4D S³ 24-cell projection
        ax3 = fig.add_subplot(rows, cols, sh_idx * cols + 3, projection="3d")
        ax3.set_facecolor(LIBRARY["bg"])
        render_panel_4d_s3(ax3, in_4d, sh.occupancy if in_4d else 0)
        if in_4d:
            ax3.set_title(f"{sh.subshell}  4D S³ 24-cell\n"
                          f"({sh.occupancy} cipher peaks highlighted)",
                          color=LIBRARY["text"], fontsize=10)
        else:
            ax3.set_title(f"{sh.subshell}  4D S³ 24-cell (reference)\n"
                          f"(element not in 4D regime; light reference)",
                          color=LIBRARY["text"], fontsize=10)

    in_4d_str = "  [4D REGIME]" if in_4d else ""
    fig.suptitle(f"{el.symbol} (Z={Z})  —  cipher application v5  ·  "
                 f"per-shell across 2D fluid / 3D sphere / 4D S³{in_4d_str}",
                 color=LIBRARY["text"], fontsize=13, y=0.998)
    fig.tight_layout()
    fig.savefig(output_path, dpi=140, facecolor=LIBRARY["bg"])
    plt.close(fig)
    return el


# ---------------------------------------------------------------------------
# Per-shell Faraday animation GIF (for dynamic 2D fluid view)
# ---------------------------------------------------------------------------

def render_shell_fluid_animation(m: int, n: int, drive_freq_hz: float,
                                  output_path: Path,
                                  n_frames: int = 24, total_periods: float = 2.0):
    """Animate the Faraday subharmonic for a (m, n) mode over a few periods.

    η(x, y, t) = mode_spatial · cos(π f_d t)
    Surface pulses at f_d/2 (subharmonic).
    """
    apply_library_theme()
    R = 1.0
    X, Y, mode = faraday_2d_pattern(m, n, R)
    max_amp = np.nanmax(np.abs(mode))
    if max_amp < 1e-12:
        max_amp = 1.0
    T_resp = 2.0 / drive_freq_hz
    times = np.linspace(0, total_periods * T_resp, n_frames)

    fig, ax = plt.subplots(figsize=(5, 5), facecolor=LIBRARY["bg"])

    def animate(idx):
        ax.clear()
        t = times[idx % n_frames]
        eta = mode * math.cos(math.pi * drive_freq_hz * t)
        ax.imshow(eta / max_amp, extent=(-R, R, -R, R), cmap="RdBu_r",
                  origin="lower", aspect="equal", vmin=-1, vmax=1)
        ax.contour(X, Y, eta, levels=[0], colors=[LIBRARY["text"]],
                   linewidths=0.5, alpha=0.6)
        theta = np.linspace(0, 2 * np.pi, 100)
        ax.plot(R * np.cos(theta), R * np.sin(theta),
                color=LIBRARY["text"], linewidth=0.6, alpha=0.5)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_facecolor(LIBRARY["bg"])
        ax.set_title(f"m={m}, n={n}  f_d={drive_freq_hz}Hz  t={t*1000:.1f}ms",
                     color=LIBRARY["text"], fontsize=9)

    try:
        anim = animation.FuncAnimation(fig, animate, frames=n_frames,
                                        interval=120, blit=False)
        anim.save(output_path, writer="pillow", dpi=80)
    except Exception as e:
        print(f"  GIF write failed (not blocking): {e}")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("Cipher application v5 — 2D fluid + 3D sphere + 4D S³ unified app")
    print(f"Output dir: {OUTPUT_DIR}\n")

    # Demo elements: spanning periodic table
    demo_elements = [
        (1, "H"),    # 1s¹
        (2, "He"),   # 1s²
        (6, "C"),    # 1s² 2s² 2p²
        (8, "O"),    # 1s² 2s² 2p⁴
        (10, "Ne"),  # 1s² 2s² 2p⁶
        (26, "Fe"),  # 3d⁶ — d-block
        (29, "Cu"),  # 3d¹⁰ 4s¹
        (63, "Eu"),  # 4f⁷ — lanthanide (4D regime)
        (92, "U"),   # 5f³ 6d¹ 7s² — actinide (4D regime)
    ]

    for Z, sym in demo_elements:
        out_path = OUTPUT_DIR / f"element_v5_Z{Z:03d}_{sym}.png"
        print(f"Rendering Z={Z} ({sym})...")
        el = render_element_app_view(Z, out_path)
        if el is not None:
            in_4d = Z in FOURD_REGIME
            n_sh = len(el.shells)
            print(f"  Wrote: element_v5_Z{Z:03d}_{sym}.png  "
                  f"({n_sh} shells{', 4D REGIME' if in_4d else ''})")

    # Per-shell Faraday animation GIFs for a few representative modes
    print("\nRendering Faraday animations for representative modes...")
    animation_dir = OUTPUT_DIR / "shell_animations"
    animation_dir.mkdir(exist_ok=True)
    representative_modes = [
        (1, 1, 30, "p_shell_dipolar_30Hz"),
        (2, 1, 60, "d_shell_quadrupolar_60Hz"),
        (3, 1, 90, "f_shell_hexapolar_90Hz"),
        (4, 1, 120, "g_shell_octupolar_120Hz"),
    ]
    for m, n, freq, label in representative_modes:
        out_gif = animation_dir / f"faraday_{label}.gif"
        print(f"  Animation: {label}")
        render_shell_fluid_animation(m, n, freq, out_gif)

    print(f"\nAll outputs in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
