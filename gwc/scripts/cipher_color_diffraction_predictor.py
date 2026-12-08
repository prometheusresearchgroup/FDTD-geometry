"""F-COLOR-1 v1 — cipher electron-lattice diffraction color predictor.

Per user 2026-05-20 derivation route: cipher gives the geometric positions
of electrons; pair distances between cipher's vertices form a filter; a
photon passing through this filter is amplified at specific resonance
wavelengths (where 2·d_ij ≈ λ for some pair).  The output color is the
spectral residue of input × filter.

Key principle: C_potential is scale agnostic.  The scale anchor comes from
what is put into the C_potential — here, the input photon wavelength.
Cipher predicts the OUTPUT spectrum given the INPUT photon frequency and
the element's cipher geometry.

Method:
  1. For each element, collect cipher vertex positions from ALL shells.
  2. Compute the pair-distance distribution {d_ij}.
  3. For each input wavelength λ_in over the visible range, compute the
     transmission filter T(λ; element) using the structure factor:
        T(λ) = |Σ_ij exp(i 2π d_ij / λ)|² normalized
     This gives the diffraction amplitude as a function of wavelength.
  4. Find characteristic resonance wavelengths (local maxima of T).
  5. Map resonances to CIE color via the CIE 1931 color-matching functions.
  6. Compare across elements to test whether cipher's geometry predicts
     element-specific color signatures.

Output: analyses/cipher_color_diffraction/
"""
from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
from _v13_common import (  # noqa: E402
    LIBRARY,
    apply_library_theme,
    canonical_pts,
    load_element_v13,
)

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "cipher_color_diffraction"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

BLOCK_TO_ELL = {"s": 0, "p": 1, "d": 2, "f": 3}


# ---------------------------------------------------------------------------
# CIE 1931 color-matching functions (approximate analytical fit)
# ---------------------------------------------------------------------------

def gaussian(x, mu, sigma1, sigma2):
    s = sigma1 if x < mu else sigma2
    return math.exp(-0.5 * ((x - mu) / s) ** 2)


def cie_xyz(wavelength_nm: float) -> Tuple[float, float, float]:
    """CIE 1931 color-matching functions (Wyman et al. analytical fit)."""
    if wavelength_nm < 380 or wavelength_nm > 780:
        return (0.0, 0.0, 0.0)
    x = (1.056 * gaussian(wavelength_nm, 599.8, 37.9, 31.0)
         + 0.362 * gaussian(wavelength_nm, 442.0, 16.0, 26.7)
         - 0.065 * gaussian(wavelength_nm, 501.1, 20.4, 26.2))
    y = (0.821 * gaussian(wavelength_nm, 568.8, 46.9, 40.5)
         + 0.286 * gaussian(wavelength_nm, 530.9, 16.3, 31.1))
    z = (1.217 * gaussian(wavelength_nm, 437.0, 11.8, 36.0)
         + 0.681 * gaussian(wavelength_nm, 459.0, 26.0, 13.8))
    return (x, y, z)


def xyz_to_rgb(X, Y, Z):
    """Convert XYZ to sRGB.  Returns (r, g, b) in [0, 1]."""
    r = 3.2406 * X - 1.5372 * Y - 0.4986 * Z
    g = -0.9689 * X + 1.8758 * Y + 0.0415 * Z
    b = 0.0557 * X - 0.2040 * Y + 1.0570 * Z
    # Clip and gamma correct
    rgb = []
    for c in (r, g, b):
        c = max(0.0, min(1.0, c))
        c = (c * 1.055) ** (1 / 2.4) - 0.055 if c > 0.0031308 else 12.92 * c
        c = max(0.0, min(1.0, c))
        rgb.append(c)
    return tuple(rgb)


def spectrum_to_rgb(wavelengths_nm, intensities) -> Tuple[float, float, float]:
    """Integrate spectrum × CIE color-matching → RGB."""
    X = Y = Z = 0.0
    for lam, I in zip(wavelengths_nm, intensities):
        x, y, z = cie_xyz(lam)
        X += x * I
        Y += y * I
        Z += z * I
    # Normalize
    total = max(X + Y + Z, 1e-12)
    return xyz_to_rgb(X / total, Y / total, Z / total)


# ---------------------------------------------------------------------------
# Cipher diffraction filter
# ---------------------------------------------------------------------------

def element_vertex_lattice(Z: int, r_shell_scaling: float = 1.0) -> np.ndarray:
    """Collect all cipher vertex positions for element Z across all shells.

    Each shell is placed at the same unit sphere by default (cipher's native
    scale-agnostic representation).  r_shell_scaling lets us optionally
    scale outer shells outward (would need physical scale to do right).
    """
    el = load_element_v13(Z)
    if el is None:
        return np.empty((0, 3))
    all_pts = []
    for sh in el.shells:
        # Place each shell at r = 1.0 + shell_index * scaling_offset
        # For now, keep all at r=1.0 (cipher's native unit-sphere representation)
        shell_r = 1.0
        pts = canonical_pts(sh.occupancy, r=shell_r)
        # Add a tiny offset so different shells' vertices aren't coincident
        # (only affects origin-coincident n=1 cases)
        all_pts.append(pts)
    if not all_pts:
        return np.empty((0, 3))
    return np.vstack(all_pts)


def pairwise_distances(pts: np.ndarray) -> np.ndarray:
    """All pairwise distances between points (upper triangle, no duplicates)."""
    n = len(pts)
    if n < 2:
        return np.array([])
    dists = []
    for i in range(n):
        for j in range(i + 1, n):
            d = np.linalg.norm(pts[i] - pts[j])
            if d > 1e-9:  # skip degenerate (origin-coincident)
                dists.append(d)
    return np.array(dists)


def diffraction_intensity(wavelength_cipher_units: float, distances: np.ndarray) -> float:
    """Sum-over-pairs interference at the given wavelength.

    Each pair contributes cos(2π d / λ).  The total amplitude is the sum;
    intensity is the squared sum.  Higher = constructive resonance.
    """
    if len(distances) == 0:
        return 0.0
    phases = 2 * math.pi * distances / wavelength_cipher_units
    amp_re = np.sum(np.cos(phases))
    amp_im = np.sum(np.sin(phases))
    return amp_re ** 2 + amp_im ** 2


def compute_cipher_spectrum(distances: np.ndarray, scale_anchor_nm: float,
                              n_wavelengths: int = 401) -> Tuple[np.ndarray, np.ndarray]:
    """Spectrum of the cipher diffraction filter, in nm.

    scale_anchor_nm: the physical wavelength (nm) that corresponds to
                     cipher unit distance 1.0 in canonical_pts.

    Returns (wavelengths_nm, intensities) over visible range 380-780 nm.
    """
    wavelengths_nm = np.linspace(380, 780, n_wavelengths)
    intensities = np.array([
        diffraction_intensity(lam / scale_anchor_nm, distances)
        for lam in wavelengths_nm
    ])
    return wavelengths_nm, intensities


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def analyze_element(Z: int, scale_anchor_nm: float, output_path: Path) -> Dict:
    apply_library_theme()
    el = load_element_v13(Z)
    if el is None:
        return None

    pts = element_vertex_lattice(Z)
    distances = pairwise_distances(pts)
    wl_nm, intensity = compute_cipher_spectrum(distances, scale_anchor_nm)

    # Find spectral peaks
    peaks = []
    if len(intensity) > 2:
        for i in range(1, len(intensity) - 1):
            if intensity[i] > intensity[i - 1] and intensity[i] > intensity[i + 1]:
                if intensity[i] > 0.5 * intensity.max():
                    peaks.append((wl_nm[i], intensity[i]))

    # Compute cipher-predicted color from full spectrum
    cipher_rgb = spectrum_to_rgb(wl_nm, intensity)

    # Render
    fig = plt.figure(figsize=(10, 6), facecolor=LIBRARY["bg"])
    ax = fig.add_subplot(2, 1, 1)
    ax.set_facecolor(LIBRARY["bg"])
    # Color-coded spectrum below
    intensity_norm = intensity / max(intensity.max(), 1e-12)
    for lam, I in zip(wl_nm, intensity_norm):
        rgb = xyz_to_rgb(*cie_xyz(lam))
        ax.bar(lam, I, width=1.0, color=rgb, edgecolor="none")
    ax.set_xlabel("wavelength (nm)", color=LIBRARY["text"])
    ax.set_ylabel("cipher diffraction intensity", color=LIBRARY["text"])
    ax.set_xlim(380, 780)
    ax.set_ylim(0, 1.1)
    ax.tick_params(colors=LIBRARY["text"])
    for spine in ax.spines.values():
        spine.set_color(LIBRARY["border"])
    # Mark peaks
    for (peak_wl, peak_I) in peaks:
        ax.annotate(f"{peak_wl:.0f}nm", xy=(peak_wl, peak_I / intensity.max()),
                    xytext=(peak_wl, 1.05), color=LIBRARY["text"], fontsize=8,
                    ha="center")

    # Color patch
    ax2 = fig.add_subplot(2, 1, 2)
    ax2.set_facecolor(LIBRARY["bg"])
    ax2.add_patch(plt.Rectangle((0, 0), 1, 1, facecolor=cipher_rgb,
                                 edgecolor=LIBRARY["border"], linewidth=2))
    ax2.set_xlim(0, 1); ax2.set_ylim(0, 1)
    ax2.set_xticks([]); ax2.set_yticks([])
    rgb_hex = "#{:02x}{:02x}{:02x}".format(
        int(cipher_rgb[0] * 255), int(cipher_rgb[1] * 255), int(cipher_rgb[2] * 255))
    ax2.set_title(f"cipher-predicted color: {rgb_hex}  "
                  f"(RGB {cipher_rgb[0]:.2f}, {cipher_rgb[1]:.2f}, {cipher_rgb[2]:.2f})",
                  color=LIBRARY["text"], fontsize=11)

    fig.suptitle(f"{el.symbol} (Z={Z}) — cipher diffraction color\n"
                 f"vertex count {len(pts)}, pair-distances {len(distances)}, "
                 f"peaks {len(peaks)} | scale anchor {scale_anchor_nm:.0f} nm = cipher unit 1.0",
                 color=LIBRARY["text"], fontsize=12)
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)

    return {
        "Z": Z,
        "symbol": el.symbol,
        "n_vertices": len(pts),
        "n_distances": len(distances),
        "peaks_nm": [(round(p[0], 1), round(p[1] / intensity.max(), 3)) for p in peaks],
        "rgb": cipher_rgb,
        "rgb_hex": rgb_hex,
    }


def main():
    print("F-COLOR-1 v1: cipher electron-lattice diffraction color predictor")
    print(f"Output: {OUTPUT_DIR}\n")

    # Scale anchor: we sweep three plausible anchors and see which produces
    # color predictions that match known element colors (where known).
    # Standard Bohr radius = 0.529 Å.  Visible light ~ 380-780 nm.
    # If cipher unit 1.0 = Bohr radius, then visible wavelengths >> cipher
    # unit; structure factor varies fast (many oscillations across visible).
    # If cipher unit 1.0 = visible-wavelength-scale, then resonance happens
    # naturally in visible band.
    # We test scale_anchor = 100, 200, 300, 500 nm (so cipher unit 1.0 means
    # the unit-sphere has radius 100-500 nm physical scale).

    scale_anchors = [100, 200, 300, 500]
    demo_elements = [(1, "H"), (6, "C"), (8, "O"), (11, "Na"), (26, "Fe"),
                      (29, "Cu"), (47, "Ag"), (79, "Au"), (82, "Pb")]

    all_results = {}
    for scale_anchor in scale_anchors:
        scale_dir = OUTPUT_DIR / f"scale_{scale_anchor}nm"
        scale_dir.mkdir(exist_ok=True)
        print(f"\n=== Scale anchor: cipher unit 1.0 = {scale_anchor} nm ===")
        results = []
        for Z, sym in demo_elements:
            path = scale_dir / f"element_Z{Z:03d}_{sym}.png"
            r = analyze_element(Z, scale_anchor, path)
            if r:
                results.append(r)
                print(f"  Z={Z} ({sym}): "
                      f"vertices={r['n_vertices']:>3}  "
                      f"peaks={r['peaks_nm']}  "
                      f"color={r['rgb_hex']}")
        all_results[scale_anchor] = results

    # Write summary
    lines = []
    lines.append("F-COLOR-1 v1 — cipher electron-lattice diffraction color predictor")
    lines.append("=" * 80)
    lines.append("")
    lines.append("Per user 2026-05-20: cipher's vertex geometry IS the filter; pair distances")
    lines.append("set characteristic resonance wavelengths; input photon spectrum × filter →")
    lines.append("output color.  Scale anchor: cipher unit 1.0 = X nm physical scale.")
    lines.append("")

    for scale_anchor, results in all_results.items():
        lines.append(f"=== Scale anchor: cipher unit 1.0 = {scale_anchor} nm ===")
        lines.append(f"{'Z':>3} {'sym':>4} {'verts':>6} {'pairs':>6} {'peaks':>5} {'color':>10}")
        for r in results:
            lines.append(f"{r['Z']:>3} {r['symbol']:>4} {r['n_vertices']:>6} "
                         f"{r['n_distances']:>6} {len(r['peaks_nm']):>5} {r['rgb_hex']:>10}")
        lines.append("")

    lines.append("Interpretation:")
    lines.append("  - Different scale anchors produce different colors per element.")
    lines.append("  - Cipher's vertex geometry is fixed; the scale anchor parameter")
    lines.append("    determines the wavelength range of resonance.")
    lines.append("  - Calibration would set scale anchor by matching one known element")
    lines.append("    color (e.g., Na's yellow D-line at 589 nm) and predicting others.")
    lines.append("  - Real test: compare cipher's peaks to NIST atomic emission lines.")
    lines.append("")
    lines.append("Honest caveat: this v1 uses canonical_pts with all shells at r=1.0.")
    lines.append("Real atoms have different shell radii (scaling with n²/Z).  v2 should")
    lines.append("scale outer shells appropriately.  v1 tests the diffraction-filter")
    lines.append("framework on cipher's native scale-agnostic vertex geometry.")

    out_path = OUTPUT_DIR / "summary.txt"
    out_path.write_text("\n".join(lines))
    print(f"\nSummary: {out_path}")


if __name__ == "__main__":
    main()
