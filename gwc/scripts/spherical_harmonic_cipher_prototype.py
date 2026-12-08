"""Spherical harmonic peak patterns vs cipher's per-electron positions.

Proper 2D-to-3D extrapolation per user 2026-05-20: solve the wave equation
natively on a sphere (spherical harmonics Y_ℓᵐ) rather than deforming a
flat-plate pattern. Peaks of |Y_ℓᵐ|² are the standing-wave peak locations
on the sphere surface.

Documented insight (companion [[cipher-vocabulary-from-spherical-harmonic-primes]]):
  Cipher vocabulary primes {2, 3, 5, 7, 11, 13} match the prime values of
  the 2ℓ+1 spherical harmonic degeneracy sequence (ℓ=1,2,3,5,6).  The 2(2ℓ+1)
  = {2, 6, 10, 14} subshell capacity is the doubled-sphere (bicone) shell
  capacity.  Composite values of 2ℓ+1 (9 at ℓ=4, 15 at ℓ=7) are structural
  gaps that correspond to the absent g-shell in observed chemistry.

What this script does:
  1. Renders |Y_ℓᵐ|² peak patterns for ℓ = 0..6, m = 0..ℓ.
  2. Counts peaks per (ℓ, m), summarizes per-ℓ peak structure.
  3. For each element Z in a survey set, projects cipher's per-electron
     positions onto the unit sphere and overlays them on the matching ℓ-level
     spherical harmonic peak pattern.
  4. Tables how well cipher positions correspond to spherical harmonic peaks.

Modular for future port to interactive web tool (sliders for ℓ, m, Z).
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
    """Compat wrapper: scipy renamed sph_harm to sph_harm_y with new signature."""
    return _sph_harm_y(ell, m, theta, phi)

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
from _v13_common import (  # noqa: E402
    K_NACCI_LADDER,
    LIBRARY,
    apply_library_theme,
    canonical_pts,
    load_element_v13,
)

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "spherical_harmonic_cipher_prototype"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Spherical harmonic on unit sphere
# ---------------------------------------------------------------------------

def sample_sphere_grid(n_theta: int = 120, n_phi: int = 240):
    """Return (THETA, PHI, X, Y, Z) grids on unit sphere.

    theta in [0, pi] (polar / colatitude)
    phi   in [0, 2*pi] (azimuth)
    """
    theta = np.linspace(0, math.pi, n_theta)
    phi = np.linspace(0, 2 * math.pi, n_phi)
    THETA, PHI = np.meshgrid(theta, phi, indexing="ij")
    X = np.sin(THETA) * np.cos(PHI)
    Y = np.sin(THETA) * np.sin(PHI)
    Z = np.cos(THETA)
    return THETA, PHI, X, Y, Z


def sph_harm_magnitude(ell: int, m: int, THETA, PHI):
    """|Y_ℓᵐ(θ, φ)|² on the sphere grid.

    Uses scipy convention: sph_harm(m, n, azimuthal, polar).
    """
    Y = sph_harm(m, ell, PHI, THETA)
    return np.abs(Y) ** 2


def find_local_maxima_sphere(magnitude, X, Y, Z, threshold_frac: float = 0.3):
    """Local maxima of |Y|² on the sphere grid.

    Returns list of (x, y, z, magnitude) for each peak.
    Uses 4-neighborhood comparison in (theta, phi).
    """
    n_theta, n_phi = magnitude.shape
    peaks = []
    max_mag = magnitude.max()
    threshold = threshold_frac * max_mag
    for i in range(1, n_theta - 1):
        for j in range(n_phi):
            v = magnitude[i, j]
            if v < threshold:
                continue
            # 4 neighbors (i±1, j) and (i, j±1) — with phi wrap-around
            jp = (j + 1) % n_phi
            jm = (j - 1) % n_phi
            neighbors = [magnitude[i-1, j], magnitude[i+1, j],
                         magnitude[i, jp], magnitude[i, jm]]
            if v > max(neighbors) - 1e-12:
                peaks.append((float(X[i, j]), float(Y[i, j]),
                              float(Z[i, j]), float(v)))
    # Deduplicate peaks too close to each other (within ~5° on sphere)
    deduped = []
    min_sep = 2 * math.sin(math.radians(5) / 2)  # chord length for 5° separation
    for p in peaks:
        keep = True
        for q in deduped:
            d = math.sqrt((p[0]-q[0])**2 + (p[1]-q[1])**2 + (p[2]-q[2])**2)
            if d < min_sep:
                keep = False
                break
        if keep:
            deduped.append(p)
    return deduped


# ---------------------------------------------------------------------------
# Cipher reference positions, projected to unit sphere
# ---------------------------------------------------------------------------

def cipher_unit_sphere_positions(Z: int):
    """Cipher per-electron 3D positions, normalized to unit sphere.

    Returns (unit_positions, raw_positions, element).  Each raw position is
    projected to the unit sphere by dividing by its distance from origin.
    """
    el = load_element_v13(Z)
    if el is None:
        return None, None, None
    raw_positions = []
    for sh in el.shells:
        rung_idx = min(sh.K_ladder_position, len(K_NACCI_LADDER) - 1)
        r_rung = float(K_NACCI_LADDER[rung_idx])
        pts = canonical_pts(sh.occupancy, r=r_rung)
        if pts.size:
            raw_positions.append(pts)
    if not raw_positions:
        return np.empty((0, 3)), np.empty((0, 3)), el
    raw = np.vstack(raw_positions)
    norms = np.linalg.norm(raw, axis=1, keepdims=True)
    norms[norms < 1e-12] = 1.0
    unit = raw / norms
    return unit, raw, el


# ---------------------------------------------------------------------------
# Render: single Y_ℓᵐ pattern with peaks
# ---------------------------------------------------------------------------

def render_spherical_harmonic_panel(ax, ell, m, THETA, PHI, X, Y, Z,
                                     show_peaks=True, cipher_unit=None,
                                     title_prefix=""):
    mag = sph_harm_magnitude(ell, m, THETA, PHI)
    # Color map of magnitude on sphere
    facecolors = plt.cm.viridis(mag / max(mag.max(), 1e-12))
    ax.plot_surface(X, Y, Z, rcount=60, ccount=120,
                    facecolors=facecolors, alpha=0.85,
                    edgecolor="none", shade=False)
    # Peaks
    if show_peaks:
        peaks = find_local_maxima_sphere(mag, X, Y, Z)
        if peaks:
            px = [p[0] * 1.06 for p in peaks]
            py = [p[1] * 1.06 for p in peaks]
            pz = [p[2] * 1.06 for p in peaks]
            ax.scatter(px, py, pz, c=LIBRARY["accent"], s=45,
                       edgecolors=LIBRARY["text"], linewidths=0.5, zorder=3)
        peak_count = len(peaks)
    else:
        peak_count = 0
    # Cipher overlay
    if cipher_unit is not None and len(cipher_unit):
        cx = cipher_unit[:, 0] * 1.12
        cy = cipher_unit[:, 1] * 1.12
        cz = cipher_unit[:, 2] * 1.12
        ax.scatter(cx, cy, cz, c=LIBRARY["gold"], s=40, marker="^",
                   edgecolors=LIBRARY["text"], linewidths=0.5, zorder=4)
    ax.set_axis_off()
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)
    ax.set_zlim(-1.2, 1.2)
    try:
        ax.set_box_aspect((1, 1, 1))
    except Exception:
        pass
    title = f"{title_prefix}ℓ={ell}, m={m}  |  2ℓ+1={2*ell+1}  |  peaks={peak_count}"
    ax.set_title(title, color=LIBRARY["text"], fontsize=9)
    return peak_count


# ---------------------------------------------------------------------------
# Survey: all (ell, m) for ell in 0..L_MAX
# ---------------------------------------------------------------------------

def render_ell_survey(L_max: int = 4, output_path=None):
    """Grid of Y_ℓᵐ panels for ℓ = 0..L_max, m = 0..ℓ.

    Renders only m >= 0 (m < 0 are mirror images for |Y|²).
    """
    apply_library_theme()
    THETA, PHI, X, Y, Z = sample_sphere_grid()
    rows = L_max + 1
    cols = L_max + 1  # m = 0..L_max
    fig = plt.figure(figsize=(3.5 * cols, 3.5 * rows), facecolor=LIBRARY["bg"])
    summary = []
    for ell in range(L_max + 1):
        for m in range(L_max + 1):
            if m > ell:
                continue
            idx = ell * cols + m + 1
            ax = fig.add_subplot(rows, cols, idx, projection="3d")
            ax.set_facecolor(LIBRARY["bg"])
            mag = sph_harm_magnitude(ell, m, THETA, PHI)
            peaks = find_local_maxima_sphere(mag, X, Y, Z)
            facecolors = plt.cm.viridis(mag / max(mag.max(), 1e-12))
            ax.plot_surface(X, Y, Z, rcount=50, ccount=100,
                            facecolors=facecolors, alpha=0.85,
                            edgecolor="none", shade=False)
            if peaks:
                px = [p[0] * 1.06 for p in peaks]
                py = [p[1] * 1.06 for p in peaks]
                pz = [p[2] * 1.06 for p in peaks]
                ax.scatter(px, py, pz, c=LIBRARY["accent"], s=20,
                           edgecolors=LIBRARY["text"], linewidths=0.3, zorder=3)
            ax.set_axis_off()
            ax.set_xlim(-1.2, 1.2); ax.set_ylim(-1.2, 1.2); ax.set_zlim(-1.2, 1.2)
            try: ax.set_box_aspect((1, 1, 1))
            except Exception: pass
            ax.set_title(f"ℓ={ell}, m={m}  peaks={len(peaks)}",
                         color=LIBRARY["text"], fontsize=9)
            summary.append({"ell": ell, "m": m, "peak_count": len(peaks),
                            "two_ell_plus_one": 2 * ell + 1,
                            "is_prime": _is_prime(2 * ell + 1)})
    fig.suptitle(f"Spherical harmonic peaks |Y_ℓᵐ|²  —  ℓ ∈ [0, {L_max}], m ∈ [0, ℓ]\n"
                 f"(m < 0 are mirror images; not shown)",
                 color=LIBRARY["text"], fontsize=12, y=0.995)
    fig.tight_layout()
    fig.savefig(output_path, dpi=170, facecolor=LIBRARY["bg"])
    plt.close(fig)
    return summary


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False
    for k in range(3, int(math.isqrt(n)) + 1, 2):
        if n % k == 0:
            return False
    return True


# ---------------------------------------------------------------------------
# Cipher vs spherical harmonic overlay for chosen Z
# ---------------------------------------------------------------------------

def render_cipher_overlay(Z: int, L_max: int = 3, output_path=None):
    """For element Z: overlay cipher's per-electron positions on a 4x4 grid
    of Y_ℓᵐ patterns for ℓ=0..L_max.
    """
    apply_library_theme()
    THETA, PHI, X, Y, Z_grid = sample_sphere_grid()
    cipher_unit, cipher_raw, el = cipher_unit_sphere_positions(Z)
    if el is None:
        print(f"  Element Z={Z} not available; skipping")
        return None

    rows = L_max + 1
    cols = L_max + 1
    fig = plt.figure(figsize=(3.5 * cols, 3.5 * rows), facecolor=LIBRARY["bg"])
    for ell in range(L_max + 1):
        for m in range(L_max + 1):
            if m > ell:
                continue
            idx = ell * cols + m + 1
            ax = fig.add_subplot(rows, cols, idx, projection="3d")
            ax.set_facecolor(LIBRARY["bg"])
            render_spherical_harmonic_panel(
                ax, ell, m, THETA, PHI, X, Y, Z_grid,
                show_peaks=True, cipher_unit=cipher_unit,
                title_prefix="",
            )
    fig.suptitle(f"{el.symbol} (Z={Z})  —  cipher electron positions (gold ▲) "
                 f"vs. spherical harmonic peaks (red ●)\n"
                 f"{len(cipher_unit)} electron-peaks  |  shells: "
                 f"{', '.join(sh.subshell for sh in el.shells)}",
                 color=LIBRARY["text"], fontsize=12, y=0.995)
    fig.tight_layout()
    fig.savefig(output_path, dpi=170, facecolor=LIBRARY["bg"])
    plt.close(fig)
    return cipher_unit


# ---------------------------------------------------------------------------
# Vocabulary-prime table
# ---------------------------------------------------------------------------

def render_vocabulary_prime_table(output_path):
    apply_library_theme()
    CIPHER_VOCAB = [2, 3, 5, 7, 11, 13]
    rows = []
    for ell in range(0, 9):
        n = 2 * ell + 1
        rows.append({
            "ell": ell,
            "2_ell_plus_1": n,
            "is_prime": _is_prime(n),
            "in_cipher": n in CIPHER_VOCAB,
            "capacity_2x": 2 * n,
            "shell": ["s", "p", "d", "f", "g", "h", "i", "j", "k"][ell] if ell < 9 else "?",
        })

    fig, ax = plt.subplots(figsize=(11, 5.5), facecolor=LIBRARY["bg"])
    ax.axis("off")
    col_labels = ["ℓ", "2ℓ+1", "prime?", "in cipher?", "capacity 2(2ℓ+1)", "shell"]
    cell_text = []
    for r in rows:
        cell_text.append([
            str(r["ell"]),
            str(r["2_ell_plus_1"]),
            "✓ prime" if r["is_prime"] else "× composite",
            "✓" if r["in_cipher"] else "—",
            str(r["capacity_2x"]),
            r["shell"],
        ])
    tbl = ax.table(cellText=cell_text, colLabels=col_labels, loc="center",
                   cellLoc="center")
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(11)
    tbl.scale(1.0, 1.8)
    # Color rows
    for k, cell in tbl.get_celld().items():
        cell.set_edgecolor(LIBRARY["border_light"])
        if k[0] == 0:
            cell.set_facecolor(LIBRARY["bg_card"])
            cell.get_text().set_color(LIBRARY["text"])
            cell.get_text().set_weight("bold")
        else:
            r = rows[k[0] - 1]
            if r["in_cipher"]:
                cell.set_facecolor("#1a3530")  # subtle green tint
            elif not r["is_prime"]:
                cell.set_facecolor("#3a1818")  # subtle red tint (composites)
            else:
                cell.set_facecolor(LIBRARY["bg_card"])
            cell.get_text().set_color(LIBRARY["text"])

    ax.set_title("Cipher vocabulary primes vs. spherical harmonic 2ℓ+1 sequence\n"
                 "Cipher primes {2, 3, 5, 7, 11, 13} = primes of 2ℓ+1 for ℓ∈{1,2,3,5,6}\n"
                 "(2 = spin doubling / bicone hemisphere; composites at ℓ=4, 7 are structural gaps)",
                 color=LIBRARY["text"], fontsize=11)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=LIBRARY["bg"])
    plt.close(fig)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("Spherical harmonic ↔ cipher prototype starting")
    print(f"  Output dir: {OUTPUT_DIR}")

    # 1. Vocabulary-prime table (the documented insight)
    print("\n[1/3] Rendering vocabulary-prime table...")
    render_vocabulary_prime_table(OUTPUT_DIR / "vocabulary_prime_table.png")
    print(f"  Wrote: vocabulary_prime_table.png")

    # 2. Spherical harmonic survey ell=0..4
    print("\n[2/3] Rendering Y_ℓᵐ survey for ℓ=0..4...")
    summary = render_ell_survey(L_max=4,
                                output_path=OUTPUT_DIR / "ell_survey_0_to_4.png")
    print(f"  Wrote: ell_survey_0_to_4.png")
    print(f"  Peak count summary:")
    for s in summary:
        prime_marker = "★" if s["is_prime"] else " "
        print(f"    ℓ={s['ell']} m={s['m']}: peaks={s['peak_count']:3d}  "
              f"(2ℓ+1={s['two_ell_plus_one']} {prime_marker})")

    # 3. Cipher overlay for each demo element
    print("\n[3/3] Rendering cipher overlay for demo elements...")
    demo_elements = [1, 2, 6, 8, 10, 18, 29, 47]
    for Z in demo_elements:
        cipher_unit = render_cipher_overlay(
            Z, L_max=3,
            output_path=OUTPUT_DIR / f"cipher_overlay_Z{Z:03d}.png"
        )
        if cipher_unit is not None:
            print(f"  Z={Z}: rendered overlay ({len(cipher_unit)} electron-peaks)")

    print(f"\nAll outputs in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
