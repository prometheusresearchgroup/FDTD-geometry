"""F-COLOR-2 — cipher absorption-filter color predictor (user 2026-05-20 simplification).

Replaces the F-COLOR-1 structure-factor model with the cleaner Beer-Lambert
absorption-filter model:

  - Each pair of cipher vertices (i, j) defines a resonance wavelength
    λ_ij = 2·d_ij·k (where k is the scale anchor in nm)
  - At λ_ij, the photon's energy resonates with the cipher's standing wave
    between the two electron peaks; the photon is absorbed
  - The output spectrum I_out(λ) = I_in(λ) · exp(-A(λ))
    where A(λ) is the total absorption from all pairs
  - The color we see is the COMPLEMENT of cipher's absorption signature

This maps directly onto real atomic absorption spectroscopy (NIST atomic
line databases), making it falsifiable against measured spectra.

Output: analyses/cipher_color_absorption/
"""
from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import List, Tuple, Dict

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
OUTPUT_DIR = REPO_ROOT / "analyses" / "cipher_color_absorption"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# CIE 1931 color-matching functions (same fit as F-COLOR-1)
# ---------------------------------------------------------------------------

def gaussian(x, mu, sigma1, sigma2):
    s = sigma1 if x < mu else sigma2
    return math.exp(-0.5 * ((x - mu) / s) ** 2)


def cie_xyz(wavelength_nm: float) -> Tuple[float, float, float]:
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
    r = 3.2406 * X - 1.5372 * Y - 0.4986 * Z
    g = -0.9689 * X + 1.8758 * Y + 0.0415 * Z
    b = 0.0557 * X - 0.2040 * Y + 1.0570 * Z
    rgb = []
    for c in (r, g, b):
        c = max(0.0, min(1.0, c))
        c = (c * 1.055) ** (1 / 2.4) - 0.055 if c > 0.0031308 else 12.92 * c
        c = max(0.0, min(1.0, c))
        rgb.append(c)
    return tuple(rgb)


def spectrum_to_rgb(wavelengths_nm, intensities):
    X = Y = Z = 0.0
    for lam, I in zip(wavelengths_nm, intensities):
        x, y, z = cie_xyz(lam)
        X += x * I
        Y += y * I
        Z += z * I
    total = max(X + Y + Z, 1e-12)
    return xyz_to_rgb(X / total, Y / total, Z / total)


# ---------------------------------------------------------------------------
# Cipher absorption-filter model
# ---------------------------------------------------------------------------

def element_vertex_lattice(Z: int) -> np.ndarray:
    el = load_element_v13(Z)
    if el is None:
        return np.empty((0, 3))
    all_pts = []
    for sh in el.shells:
        pts = canonical_pts(sh.occupancy, r=1.0)
        all_pts.append(pts)
    return np.vstack(all_pts) if all_pts else np.empty((0, 3))


def pairwise_distances(pts: np.ndarray) -> np.ndarray:
    n = len(pts)
    if n < 2:
        return np.array([])
    dists = []
    for i in range(n):
        for j in range(i + 1, n):
            d = np.linalg.norm(pts[i] - pts[j])
            if d > 1e-9:
                dists.append(d)
    return np.array(dists)


def cipher_absorption_spectrum(distances: np.ndarray, scale_anchor_nm: float,
                                 line_width_nm: float = 6.0,
                                 absorption_strength: float = 0.04,
                                 wavelengths_nm: np.ndarray = None) -> np.ndarray:
    """Compute cipher's absorption A(λ) = Σ_ij Lorentzian(λ; 2·d_ij·k, σ)·α.

    Returns A(λ) over the wavelength grid; I_out = I_in · exp(-A).

    Parameters:
      scale_anchor_nm: physical wavelength corresponding to cipher unit distance 1.0
      line_width_nm: FWHM of each absorption line
      absorption_strength: per-pair absorption coefficient (α)
    """
    if wavelengths_nm is None:
        wavelengths_nm = np.linspace(380, 780, 401)
    A = np.zeros_like(wavelengths_nm)
    sigma = line_width_nm / 2.0
    for d in distances:
        line_center = 2.0 * d * scale_anchor_nm
        if line_center < 200 or line_center > 1000:
            continue
        # Lorentzian profile
        gamma = sigma
        contribution = absorption_strength * gamma ** 2 / (
            (wavelengths_nm - line_center) ** 2 + gamma ** 2
        )
        A += contribution
    return A


def transmitted_spectrum(input_spectrum: np.ndarray, absorption: np.ndarray) -> np.ndarray:
    return input_spectrum * np.exp(-absorption)


# ---------------------------------------------------------------------------
# Analysis per element
# ---------------------------------------------------------------------------

def analyze_element(Z: int, scale_anchor_nm: float,
                     line_width_nm: float, absorption_strength: float,
                     output_path: Path) -> Dict:
    apply_library_theme()
    el = load_element_v13(Z)
    if el is None:
        return None

    pts = element_vertex_lattice(Z)
    distances = pairwise_distances(pts)

    wavelengths_nm = np.linspace(380, 780, 401)
    input_spectrum = np.ones_like(wavelengths_nm)  # flat white light
    absorption = cipher_absorption_spectrum(distances, scale_anchor_nm,
                                             line_width_nm, absorption_strength,
                                             wavelengths_nm)
    output_spectrum = transmitted_spectrum(input_spectrum, absorption)

    # Find absorption lines in visible range
    abs_lines = []
    for d in distances:
        line_nm = 2.0 * d * scale_anchor_nm
        if 380 <= line_nm <= 780:
            abs_lines.append(round(line_nm, 1))
    abs_lines = sorted(set(abs_lines))

    cipher_rgb = spectrum_to_rgb(wavelengths_nm, output_spectrum)
    rgb_hex = "#{:02x}{:02x}{:02x}".format(
        int(cipher_rgb[0] * 255), int(cipher_rgb[1] * 255), int(cipher_rgb[2] * 255))

    # Render
    fig = plt.figure(figsize=(11, 7), facecolor=LIBRARY["bg"])
    # Input spectrum (white)
    ax0 = fig.add_subplot(4, 1, 1)
    ax0.set_facecolor(LIBRARY["bg"])
    for lam in wavelengths_nm:
        rgb = xyz_to_rgb(*cie_xyz(lam))
        ax0.bar(lam, 1.0, width=1.0, color=rgb, edgecolor="none")
    ax0.set_xlim(380, 780); ax0.set_ylim(0, 1.1)
    ax0.set_ylabel("input\n(white)", color=LIBRARY["text"], fontsize=9)
    ax0.set_xticks([])
    ax0.tick_params(colors=LIBRARY["text"])
    for spine in ax0.spines.values():
        spine.set_color(LIBRARY["border"])

    # Cipher absorption A(λ)
    ax1 = fig.add_subplot(4, 1, 2)
    ax1.set_facecolor(LIBRARY["bg"])
    ax1.fill_between(wavelengths_nm, 0, absorption, color=LIBRARY["accent"], alpha=0.6)
    ax1.plot(wavelengths_nm, absorption, color=LIBRARY["accent"], linewidth=1.0)
    ax1.set_xlim(380, 780); ax1.set_ylim(0, max(absorption.max() * 1.1, 0.1))
    ax1.set_ylabel("absorption\nA(λ)", color=LIBRARY["text"], fontsize=9)
    ax1.set_xticks([])
    ax1.tick_params(colors=LIBRARY["text"])
    for spine in ax1.spines.values():
        spine.set_color(LIBRARY["border"])

    # Transmitted spectrum
    ax2 = fig.add_subplot(4, 1, 3)
    ax2.set_facecolor(LIBRARY["bg"])
    for lam, I in zip(wavelengths_nm, output_spectrum):
        rgb_lam = xyz_to_rgb(*cie_xyz(lam))
        # Modulate brightness by transmitted intensity
        rgb_mod = tuple(min(1.0, max(0.0, c * I)) for c in rgb_lam)
        ax2.bar(lam, I, width=1.0, color=rgb_mod, edgecolor="none")
    ax2.set_xlim(380, 780); ax2.set_ylim(0, 1.1)
    ax2.set_xlabel("wavelength (nm)", color=LIBRARY["text"])
    ax2.set_ylabel("transmitted\nspectrum", color=LIBRARY["text"], fontsize=9)
    ax2.tick_params(colors=LIBRARY["text"])
    for spine in ax2.spines.values():
        spine.set_color(LIBRARY["border"])

    # Color patch
    ax3 = fig.add_subplot(4, 1, 4)
    ax3.set_facecolor(LIBRARY["bg"])
    ax3.add_patch(plt.Rectangle((0, 0), 1, 1, facecolor=cipher_rgb,
                                 edgecolor=LIBRARY["border"], linewidth=2))
    ax3.set_xlim(0, 1); ax3.set_ylim(0, 1)
    ax3.set_xticks([]); ax3.set_yticks([])
    ax3.set_title(f"cipher-predicted color: {rgb_hex}",
                  color=LIBRARY["text"], fontsize=11)

    fig.suptitle(f"{el.symbol} (Z={Z}) — cipher absorption-filter color\n"
                 f"vertices {len(pts)}, pairs {len(distances)}, "
                 f"abs lines in visible: {len(abs_lines)}\n"
                 f"scale {scale_anchor_nm:.0f} nm/unit, σ={line_width_nm} nm, α={absorption_strength}",
                 color=LIBRARY["text"], fontsize=11)
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)

    return {
        "Z": Z, "symbol": el.symbol,
        "n_vertices": len(pts), "n_pairs": len(distances),
        "absorption_lines_nm": abs_lines,
        "rgb": cipher_rgb,
        "rgb_hex": rgb_hex,
    }


# ---------------------------------------------------------------------------
# Reference real-world colors for comparison
# ---------------------------------------------------------------------------

REFERENCE_COLORS = {
    # Element symbol → (description, approximate sRGB hex)
    "H":  ("colorless gas", "#ffffff"),
    "He": ("colorless gas", "#ffffff"),
    "C":  ("graphite black", "#1a1a1a"),
    "N":  ("colorless gas", "#ffffff"),
    "O":  ("colorless gas (pale blue liquid)", "#e0f0ff"),
    "Na": ("silvery (vapor: yellow)", "#cccccc"),
    "Cu": ("reddish copper", "#b87333"),
    "Ag": ("silver-grey", "#c0c0c0"),
    "Au": ("metallic yellow gold", "#ffd700"),
    "Pb": ("blue-grey", "#7a8489"),
    "Fe": ("dark grey metallic", "#5a5a5a"),
    "Hg": ("silver liquid", "#bfbfbf"),
    "Br": ("red-brown liquid", "#7a3300"),
    "I":  ("dark purple solid (violet vapor)", "#4b0082"),
    "S":  ("yellow solid", "#ffff00"),
    "Cl": ("greenish-yellow gas", "#dfff00"),
}


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("F-COLOR-2: cipher absorption-filter color predictor")
    print(f"Output: {OUTPUT_DIR}\n")

    # The cleaner model needs three parameters:
    #   - scale_anchor: nm per cipher unit distance
    #   - line_width: absorption FWHM in nm
    #   - absorption_strength: per-pair α coefficient
    # We sweep a few combinations to find what produces meaningful colors.

    configs = [
        # (scale_anchor_nm, line_width_nm, absorption_strength, label)
        (200, 8, 0.04, "scale200_w8_a004"),
        (250, 8, 0.04, "scale250_w8_a004"),
        (300, 8, 0.04, "scale300_w8_a004"),
        (300, 4, 0.10, "scale300_w4_a010"),
        (350, 8, 0.04, "scale350_w8_a004"),
    ]

    demo_elements = [(1, "H"), (6, "C"), (8, "O"), (11, "Na"),
                      (17, "Cl"), (26, "Fe"), (29, "Cu"), (35, "Br"),
                      (47, "Ag"), (53, "I"), (79, "Au"), (82, "Pb")]

    all_results = {}
    for scale_anchor, line_width, abs_strength, label in configs:
        cfg_dir = OUTPUT_DIR / label
        cfg_dir.mkdir(exist_ok=True)
        print(f"\n=== Config: {label} ===")
        print(f"  {'Z':>3} {'sym':>4} {'verts':>6} {'pairs':>6} {'lines':>6} "
              f"{'cipher':>10} {'real':>10} {'real_desc':>30}")
        results = []
        for Z, sym in demo_elements:
            path = cfg_dir / f"element_Z{Z:03d}_{sym}.png"
            r = analyze_element(Z, scale_anchor, line_width, abs_strength, path)
            if r:
                ref_desc, ref_hex = REFERENCE_COLORS.get(sym, ("unknown", "#808080"))
                results.append({**r, "ref_hex": ref_hex, "ref_desc": ref_desc})
                print(f"  {Z:>3} {sym:>4} {r['n_vertices']:>6} "
                      f"{r['n_pairs']:>6} {len(r['absorption_lines_nm']):>6} "
                      f"{r['rgb_hex']:>10} {ref_hex:>10} {ref_desc[:28]:>30}")
        all_results[label] = results

    # Summary
    lines = []
    lines.append("F-COLOR-2 — cipher absorption-filter color predictor")
    lines.append("=" * 88)
    lines.append("")
    lines.append("Per user 2026-05-20 simplification: photon enters, cipher's peaks ABSORB")
    lines.append("specific wavelengths, output = input × exp(-A(λ)).  Element-specific color")
    lines.append("is the residue after cipher's absorption signature is subtracted.")
    lines.append("")
    lines.append("Parameters:")
    lines.append("  scale_anchor_nm:        nm per cipher unit distance (1.0)")
    lines.append("  line_width_nm:           Lorentzian FWHM of each absorption line")
    lines.append("  absorption_strength:    per-pair coefficient α")
    lines.append("")

    for label, results in all_results.items():
        lines.append(f"=== Config: {label} ===")
        lines.append(f"  {'Z':>3} {'sym':>4} {'verts':>6} {'pairs':>6} {'lines':>6} "
                     f"{'cipher':>10} {'real':>10} {'real_desc':>30}")
        for r in results:
            lines.append(f"  {r['Z']:>3} {r['symbol']:>4} "
                         f"{r['n_vertices']:>6} {r['n_pairs']:>6} "
                         f"{len(r['absorption_lines_nm']):>6} "
                         f"{r['rgb_hex']:>10} {r['ref_hex']:>10} "
                         f"{r['ref_desc'][:28]:>30}")
        lines.append("")

    lines.append("Calibration notes:")
    lines.append("  - For accurate quantitative color, scale_anchor would be calibrated")
    lines.append("    against a single known transition (e.g., Na D-line 589 nm, ")
    lines.append("    H Balmer-α 656 nm) and held fixed; then predict OTHER elements.")
    lines.append("  - line_width is an instrumental parameter (Doppler + collision broadening).")
    lines.append("  - absorption_strength scales with electron density × oscillator strength.")
    lines.append("")
    lines.append("Honest caveats:")
    lines.append("  - All cipher shells currently placed at r=1.0 (unit sphere).")
    lines.append("  - Real atoms have shell radii scaling with n²/Z_eff.  Multi-shell scaling")
    lines.append("    is the next obvious refinement.")
    lines.append("  - Bulk metallic colors (Cu, Au, Ag) involve free-electron plasmon physics")
    lines.append("    not captured by this atomic absorption model.  Gas-phase atomic spectra")
    lines.append("    are the right target for comparison.")
    lines.append("  - This is F-COLOR-2 v1; absorption framework in place but NOT yet")
    lines.append("    calibrated against NIST atomic emission/absorption line database.")

    out_path = OUTPUT_DIR / "summary.txt"
    out_path.write_text("\n".join(lines))
    print(f"\nSummary: {out_path}")


if __name__ == "__main__":
    main()
