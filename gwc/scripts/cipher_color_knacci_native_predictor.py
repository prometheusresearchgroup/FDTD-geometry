"""F-COLOR-3 — cipher-native color predictor with K-nacci frequency assignment.

Per user 2026-05-20 correction: stay in cipher's native space.  Each electron-peak
is an independent spike.  Its frequency is set by its position in the C_potential
mapping — which is the K-nacci ladder rung of the shell it belongs to.

No multi-shell physical scaling.  No pair-distance frequencies.  Each peak
contributes one unit of absorption (or emission) at its K-nacci-rung-derived
frequency.

The K-nacci ladder [2, 3, 5, 8, 13, 21, 34] is the C_potential's natural
frequency coordinate.  Each cipher shell sits at a specific rung; all electrons
in that shell share its rung-derived frequency.

Calibration: pick one known atomic transition and set the scale.  For F-COLOR-3,
calibrate against H 1s→2p Lyman-α at 121.6 nm — the cleanest known atomic line
(hydrogen with only 1 electron, no shielding, fundamental UV transition).

Output: analyses/cipher_color_knacci_native/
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
OUTPUT_DIR = REPO_ROOT / "analyses" / "cipher_color_knacci_native"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# K-nacci ladder: the C_potential's native frequency coordinate
# ---------------------------------------------------------------------------

KNACCI_LADDER = [2, 3, 5, 8, 13, 21, 34, 55, 89, 144]


def shell_to_knacci_rung(aufbau_index: int) -> int:
    """Map a shell's aufbau position to a K-nacci ladder value.

    Aufbau order (Madelung): 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p, 5s, 4d, 5p, 6s, 4f, ...
    Index 0=1s, 1=2s, 2=2p, 3=3s, 4=3p, 5=4s, 6=3d, ...
    K-nacci rung = aufbau index mod len(ladder), clamped to ladder length.
    """
    return KNACCI_LADDER[min(aufbau_index, len(KNACCI_LADDER) - 1)]


# ---------------------------------------------------------------------------
# CIE color matching (same as F-COLOR-1 and v2)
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
# Cipher-native shell-frequency model
# ---------------------------------------------------------------------------

def cipher_shell_lines(Z: int, base_wavelength_nm: float) -> List[Tuple[float, int, str]]:
    """For element Z, return list of (wavelength_nm, occupancy, subshell_label)
    for each filled shell.

    Each shell sits at K-nacci rung K[aufbau_index].  Its wavelength is
    λ = base_wavelength_nm / K[aufbau_index].  All electrons in that shell
    contribute occupancy units of absorption at that wavelength.

    Cipher's native space: no multi-shell physical scaling, no pair distances.
    Just K-nacci-rung → frequency per shell.
    """
    el = load_element_v13(Z)
    if el is None:
        return []
    lines = []
    for sh in el.shells:
        K = shell_to_knacci_rung(sh.aufbau_index)
        wavelength_nm = base_wavelength_nm / K * KNACCI_LADDER[0]
        lines.append((wavelength_nm, sh.occupancy, sh.subshell))
    return lines


def lorentzian_lineshape(wavelengths_nm: np.ndarray, center_nm: float,
                          fwhm_nm: float, strength: float) -> np.ndarray:
    gamma = fwhm_nm / 2.0
    return strength * gamma ** 2 / ((wavelengths_nm - center_nm) ** 2 + gamma ** 2)


def compute_spectra(lines: List[Tuple[float, int, str]],
                     wavelengths_nm: np.ndarray,
                     line_strength_per_electron: float = 0.5,
                     fwhm_nm: float = 6.0) -> Tuple[np.ndarray, np.ndarray]:
    """Compute emission and absorption spectra for an element's shell lines.

    Returns (emission, transmission_through_absorption).
    """
    emission = np.zeros_like(wavelengths_nm)
    absorption = np.zeros_like(wavelengths_nm)
    for (center_nm, occupancy, _label) in lines:
        line = lorentzian_lineshape(wavelengths_nm, center_nm, fwhm_nm,
                                     line_strength_per_electron * occupancy)
        emission += line
        absorption += line
    # Normalize emission so max = 1.0
    if emission.max() > 0:
        emission = emission / emission.max()
    # Transmission through absorption (Beer-Lambert applied to white light)
    transmission = np.exp(-absorption)
    return emission, transmission


# ---------------------------------------------------------------------------
# Reference real-world colors for context
# ---------------------------------------------------------------------------

REFERENCE_COLORS = {
    "H":  ("colorless gas / pink-red glow", "#ff8888"),  # Balmer Hα dominant in discharge
    "He": ("colorless gas / yellow-pink glow", "#fff09a"),
    "C":  ("graphite black", "#1a1a1a"),
    "N":  ("colorless / blue-purple discharge", "#9a8aff"),
    "O":  ("colorless / pale red discharge", "#ffaa88"),
    "Na": ("yellow flame (D-line 589 nm)", "#ffdd44"),
    "Cl": ("greenish-yellow gas", "#dfff00"),
    "Fe": ("dark grey metallic", "#5a5a5a"),
    "Cu": ("reddish copper / green flame", "#b87333"),
    "Br": ("red-brown liquid", "#7a3300"),
    "Ag": ("silver-grey", "#c0c0c0"),
    "I":  ("dark purple solid / violet vapor", "#4b0082"),
    "Au": ("metallic yellow gold", "#ffd700"),
    "Pb": ("blue-grey", "#7a8489"),
}


# ---------------------------------------------------------------------------
# Calibration
# ---------------------------------------------------------------------------

def calibrate_against_hydrogen_balmer_alpha() -> float:
    """Calibrate base_wavelength_nm so H's primary shell line lands at 656.3 nm.

    H has 1 electron in 1s (aufbau_index=0, K-nacci rung = ladder[0] = 2).
    So λ(H 1s) = base_wavelength / 2 * 2 = base_wavelength.
    Set base = 656.3 nm (Balmer Hα — the red line in H's emission spectrum).
    """
    return 656.3


# ---------------------------------------------------------------------------
# Analysis per element
# ---------------------------------------------------------------------------

def analyze_element(Z: int, base_wavelength_nm: float,
                     output_path: Path) -> Dict:
    apply_library_theme()
    el = load_element_v13(Z)
    if el is None:
        return None

    lines = cipher_shell_lines(Z, base_wavelength_nm)
    wavelengths_nm = np.linspace(380, 780, 401)
    emission, transmission = compute_spectra(lines, wavelengths_nm)

    # Lines in visible range
    visible_lines = [(round(c, 1), o, l) for (c, o, l) in lines if 380 <= c <= 780]

    emission_rgb = spectrum_to_rgb(wavelengths_nm, emission)
    transmission_rgb = spectrum_to_rgb(wavelengths_nm, transmission)

    emission_hex = "#{:02x}{:02x}{:02x}".format(
        int(emission_rgb[0] * 255), int(emission_rgb[1] * 255), int(emission_rgb[2] * 255))
    transmission_hex = "#{:02x}{:02x}{:02x}".format(
        int(transmission_rgb[0] * 255), int(transmission_rgb[1] * 255), int(transmission_rgb[2] * 255))

    # Render: shell lines (vertical bars), emission spectrum, transmission spectrum, both colors
    fig = plt.figure(figsize=(12, 8), facecolor=LIBRARY["bg"])

    # Subplot 1: shell-line spike diagram
    ax1 = fig.add_subplot(4, 1, 1)
    ax1.set_facecolor(LIBRARY["bg"])
    max_occ = max((o for (_, o, _) in lines), default=1)
    for (center_nm, occupancy, label) in lines:
        if 380 <= center_nm <= 780:
            color_rgb = xyz_to_rgb(*cie_xyz(center_nm))
            ax1.bar(center_nm, occupancy / max_occ, width=4.0,
                    color=color_rgb, edgecolor=LIBRARY["text"], linewidth=0.5)
            ax1.text(center_nm, occupancy / max_occ + 0.05, label,
                     color=LIBRARY["text"], fontsize=8, ha="center")
    ax1.set_xlim(380, 780); ax1.set_ylim(0, 1.4)
    ax1.set_ylabel("shell\nspikes\n(K-nacci)", color=LIBRARY["text"], fontsize=9)
    ax1.set_xticks([])
    ax1.tick_params(colors=LIBRARY["text"])
    for spine in ax1.spines.values():
        spine.set_color(LIBRARY["border"])

    # Subplot 2: emission spectrum (lines visible)
    ax2 = fig.add_subplot(4, 1, 2)
    ax2.set_facecolor(LIBRARY["bg"])
    for lam, I in zip(wavelengths_nm, emission):
        rgb_lam = xyz_to_rgb(*cie_xyz(lam))
        rgb_mod = tuple(min(1.0, max(0.0, c * I)) for c in rgb_lam)
        ax2.bar(lam, I, width=1.0, color=rgb_mod, edgecolor="none")
    ax2.set_xlim(380, 780); ax2.set_ylim(0, 1.1)
    ax2.set_ylabel("emission\nI(λ)", color=LIBRARY["text"], fontsize=9)
    ax2.set_xticks([])
    ax2.tick_params(colors=LIBRARY["text"])
    for spine in ax2.spines.values():
        spine.set_color(LIBRARY["border"])

    # Subplot 3: transmission spectrum (white minus absorption)
    ax3 = fig.add_subplot(4, 1, 3)
    ax3.set_facecolor(LIBRARY["bg"])
    for lam, I in zip(wavelengths_nm, transmission):
        rgb_lam = xyz_to_rgb(*cie_xyz(lam))
        rgb_mod = tuple(min(1.0, max(0.0, c * I)) for c in rgb_lam)
        ax3.bar(lam, I, width=1.0, color=rgb_mod, edgecolor="none")
    ax3.set_xlim(380, 780); ax3.set_ylim(0, 1.1)
    ax3.set_xlabel("wavelength (nm)", color=LIBRARY["text"])
    ax3.set_ylabel("transmission\nthrough\nabsorption", color=LIBRARY["text"], fontsize=9)
    ax3.tick_params(colors=LIBRARY["text"])
    for spine in ax3.spines.values():
        spine.set_color(LIBRARY["border"])

    # Subplot 4: color patches
    ax4 = fig.add_subplot(4, 1, 4)
    ax4.set_facecolor(LIBRARY["bg"])
    ref_desc, ref_hex = REFERENCE_COLORS.get(el.symbol, ("(no reference)", "#808080"))
    ax4.add_patch(plt.Rectangle((0.05, 0), 0.28, 1, facecolor=emission_rgb,
                                 edgecolor=LIBRARY["border"], linewidth=2))
    ax4.text(0.19, -0.15, f"emission\n{emission_hex}",
             color=LIBRARY["text"], fontsize=10, ha="center")
    ax4.add_patch(plt.Rectangle((0.36, 0), 0.28, 1, facecolor=transmission_rgb,
                                 edgecolor=LIBRARY["border"], linewidth=2))
    ax4.text(0.50, -0.15, f"absorption-trans\n{transmission_hex}",
             color=LIBRARY["text"], fontsize=10, ha="center")
    # Reference patch
    ref_rgb = tuple(int(ref_hex[i:i+2], 16) / 255.0 for i in (1, 3, 5))
    ax4.add_patch(plt.Rectangle((0.67, 0), 0.28, 1, facecolor=ref_rgb,
                                 edgecolor=LIBRARY["border"], linewidth=2))
    ax4.text(0.81, -0.15, f"reference\n{ref_hex}",
             color=LIBRARY["text"], fontsize=10, ha="center")
    ax4.set_xlim(0, 1); ax4.set_ylim(-0.4, 1.1)
    ax4.set_xticks([]); ax4.set_yticks([])
    ax4.text(0.5, -0.35, ref_desc, color=LIBRARY["text_dim"],
             fontsize=9, ha="center")

    fig.suptitle(f"{el.symbol} (Z={Z}) — F-COLOR-3 cipher-native K-nacci color\n"
                 f"shells {len(lines)}, visible lines {len(visible_lines)}, "
                 f"base_λ = {base_wavelength_nm:.1f} nm (H Balmer-α calibration)",
                 color=LIBRARY["text"], fontsize=11)
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)

    return {
        "Z": Z, "symbol": el.symbol,
        "n_shells": len(lines),
        "shell_lines_nm": [(round(c, 1), o, l) for (c, o, l) in lines],
        "visible_lines_nm": visible_lines,
        "emission_hex": emission_hex,
        "transmission_hex": transmission_hex,
        "reference_hex": ref_hex,
        "reference_desc": ref_desc,
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("F-COLOR-3: cipher-native K-nacci color predictor")
    print(f"Output: {OUTPUT_DIR}\n")

    base_wavelength_nm = calibrate_against_hydrogen_balmer_alpha()
    print(f"Calibration: base_λ = {base_wavelength_nm} nm (H Balmer-α 656.3 nm)")
    print(f"K-nacci ladder: {KNACCI_LADDER}\n")

    # Show the K-nacci → wavelength mapping
    print("K-nacci rung → wavelength (with base = 656.3 nm):")
    for i, K in enumerate(KNACCI_LADDER):
        lam = base_wavelength_nm / K * KNACCI_LADDER[0]
        print(f"  rung {i}: K={K}, λ = {lam:.1f} nm "
              f"({'visible' if 380 <= lam <= 780 else 'UV/IR'})")
    print()

    demo_elements = [(1, "H"), (2, "He"), (6, "C"), (7, "N"), (8, "O"),
                      (11, "Na"), (17, "Cl"), (26, "Fe"), (29, "Cu"),
                      (35, "Br"), (47, "Ag"), (53, "I"), (79, "Au"), (82, "Pb")]

    results = []
    print(f"  {'Z':>3} {'sym':>4} {'shells':>7} {'vis_lines':>9} "
          f"{'emission':>10} {'absorption':>11} {'reference':>10} {'desc':>30}")
    print("-" * 95)
    for Z, sym in demo_elements:
        path = OUTPUT_DIR / f"element_Z{Z:03d}_{sym}.png"
        r = analyze_element(Z, base_wavelength_nm, path)
        if r:
            results.append(r)
            print(f"  {r['Z']:>3} {r['symbol']:>4} {r['n_shells']:>7} "
                  f"{len(r['visible_lines_nm']):>9} "
                  f"{r['emission_hex']:>10} {r['transmission_hex']:>11} "
                  f"{r['reference_hex']:>10} {r['reference_desc'][:28]:>30}")

    # Write summary
    lines = []
    lines.append("F-COLOR-3 — cipher-native K-nacci color predictor")
    lines.append("=" * 88)
    lines.append("")
    lines.append("Per user 2026-05-20: stay in cipher's native space.  Each electron-peak")
    lines.append("is a spike at the frequency corresponding to its shell's K-nacci rung.")
    lines.append("No multi-shell physical scaling.  No pair-distance frequencies.")
    lines.append("")
    lines.append(f"Calibration: base_λ = {base_wavelength_nm} nm (anchored to H Balmer-α 656.3 nm)")
    lines.append(f"K-nacci ladder: {KNACCI_LADDER}")
    lines.append("")
    lines.append("K-nacci rung → wavelength:")
    for i, K in enumerate(KNACCI_LADDER):
        lam = base_wavelength_nm / K * KNACCI_LADDER[0]
        regime = "visible" if 380 <= lam <= 780 else ("UV" if lam < 380 else "IR")
        lines.append(f"  rung {i}: K={K:>3}, λ = {lam:>7.1f} nm ({regime})")
    lines.append("")
    lines.append(f"{'Z':>3} {'sym':>4} {'shells':>7} {'vis_lines':>9} "
                 f"{'emission':>10} {'absorption':>11} {'reference':>10} {'desc':>30}")
    for r in results:
        lines.append(f"{r['Z']:>3} {r['symbol']:>4} {r['n_shells']:>7} "
                     f"{len(r['visible_lines_nm']):>9} "
                     f"{r['emission_hex']:>10} {r['transmission_hex']:>11} "
                     f"{r['reference_hex']:>10} {r['reference_desc'][:28]:>30}")
    lines.append("")
    lines.append("Per element shell-line table:")
    for r in results:
        lines.append(f"\n  {r['symbol']} (Z={r['Z']}):")
        for (center_nm, occ, label) in r["shell_lines_nm"]:
            in_visible = "VIS" if 380 <= center_nm <= 780 else "out"
            lines.append(f"    {label:>5} occ={occ:>2}  λ={center_nm:>8.1f} nm  ({in_visible})")

    lines.append("")
    lines.append("Interpretation:")
    lines.append("  - Emission color: what the element looks like when emitting (vapor in flame, discharge tube)")
    lines.append("  - Absorption-transmission color: what the element looks like when backlit with white")
    lines.append("  - Both should be compared to reference: emission color for vapor/flame, absorption for bulk")
    lines.append("")
    lines.append("Per cipher's native discipline (feedback_cipher_no_corrections):")
    lines.append("  - Each shell has ONE K-nacci-derived frequency (line)")
    lines.append("  - All electrons in that shell contribute weight at that line")
    lines.append("  - No multi-shell physical scaling imposed")
    lines.append("  - One free parameter: base_λ, calibrated against H Balmer-α")

    out_path = OUTPUT_DIR / "summary.txt"
    out_path.write_text("\n".join(lines))
    print(f"\nSummary: {out_path}")


if __name__ == "__main__":
    main()
