"""F-COLOR-4 — cipher full-spectrum predictor with per-peak native coordinates.

Per user 2026-05-20 corrections to F-COLOR-3:
  - Don't impose K-nacci as frequency multiplier (that's post-hoc fitting)
  - Predict across the FULL spectrum (UV + visible + IR), not just visible
  - Each peak has its own frequency from (angular location, depth in C_potential)
  - K-nacci/Fibonacci should fall OUT of the substrate, not be imposed onto it
  - Visible RGB is only a SLICE of what's being expressed; OAM needs the full thing

Native cipher coordinates per peak:
  - Angular location (θ, φ) on the unit sphere
  - Depth: shell_index (linear aufbau position, NOT K-nacci value)

Per-peak frequency:
  λ_peak = base_λ × depth_factor(shell_index) × angular_factor(θ, φ)

Simplest physically-motivated form:
  depth_factor = shell_index (linear in aufbau position)
  angular_factor = (1 + α·cos(θ)) / (1 + α)   normalizing to [0, 1] at extremes

Each peak contributes one line at λ_peak.  Output spectrum spans 50 nm (deep UV)
to 5000 nm (mid-IR), with the visible band 380-780 nm highlighted but NOT
exclusively rendered.

Output: analyses/cipher_color_full_spectrum/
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
OUTPUT_DIR = REPO_ROOT / "analyses" / "cipher_color_full_spectrum"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Native cipher coordinate → wavelength mapping
# ---------------------------------------------------------------------------

def angular_factor(theta: float, alpha: float = 0.5) -> float:
    """Per-peak angular modulation based on latitude θ.

    α controls modulation depth:
      α=0: no angular modulation, all peaks in shell same wavelength
      α=0.5: moderate (peaks at poles 1.5× equator; normalized to [1/3, 1])
      α=1: maximum (peaks at south pole 0, north pole 2× equator)

    Returns value in (0, 2/(1+α)).
    """
    return (1.0 + alpha * math.cos(theta)) / (1.0 + alpha)


def peak_wavelength(theta: float, phi: float, shell_index: int,
                     base_lambda_nm: float, alpha: float) -> float:
    """Compute wavelength of a single cipher peak at (θ, φ) in shell_index.

    Native cipher coordinates only:
      - shell_index: linear aufbau position (1, 2, 3, ...) — NOT K-nacci
      - (θ, φ): peak's angular position on the unit sphere

    No Fibonacci/K-nacci imposition.  If patterns emerge, they emerge.
    """
    return base_lambda_nm * shell_index * angular_factor(theta, alpha)


def cartesian_to_spherical(x: float, y: float, z: float) -> Tuple[float, float]:
    """(x, y, z) on unit sphere → (θ, φ)."""
    r = math.sqrt(x * x + y * y + z * z)
    if r < 1e-9:
        return (0.0, 0.0)
    theta = math.acos(max(-1.0, min(1.0, z / r)))
    phi = math.atan2(y, x) % (2 * math.pi)
    return (theta, phi)


def element_peak_lines(Z: int, base_lambda_nm: float, alpha: float) -> List[Dict]:
    """For element Z, return per-peak lines:
      {wavelength_nm, shell_index, shell_label, theta_deg, phi_deg}
    """
    el = load_element_v13(Z)
    if el is None:
        return []
    lines = []
    for sh in el.shells:
        pts = canonical_pts(sh.occupancy, r=1.0)
        # shell_index: linear aufbau (1-based for non-trivial physical scaling)
        shell_idx = sh.aufbau_index + 1
        for pt in pts:
            theta, phi = cartesian_to_spherical(pt[0], pt[1], pt[2])
            lam = peak_wavelength(theta, phi, shell_idx, base_lambda_nm, alpha)
            lines.append({
                "wavelength_nm": lam,
                "shell_index": shell_idx,
                "shell_label": sh.subshell,
                "theta_deg": math.degrees(theta),
                "phi_deg": math.degrees(phi),
            })
    return lines


# ---------------------------------------------------------------------------
# Spectrum bands
# ---------------------------------------------------------------------------

SPECTRUM_BANDS = [
    ("XUV", 10, 100),
    ("UV-C", 100, 280),
    ("UV-B", 280, 315),
    ("UV-A", 315, 380),
    ("visible", 380, 780),
    ("NIR", 780, 1400),
    ("SWIR", 1400, 3000),
    ("MWIR", 3000, 8000),
]


def classify_wavelength(lam_nm: float) -> str:
    for label, lo, hi in SPECTRUM_BANDS:
        if lo <= lam_nm < hi:
            return label
    return "out-of-range"


# ---------------------------------------------------------------------------
# Rendering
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


def render_element_full_spectrum(Z: int, lines: List[Dict], output_path: Path):
    apply_library_theme()
    el = load_element_v13(Z)

    # Group lines by spectrum band
    band_counts = {label: 0 for label, _, _ in SPECTRUM_BANDS}
    visible_lines = []
    for line in lines:
        band = classify_wavelength(line["wavelength_nm"])
        if band in band_counts:
            band_counts[band] += 1
        if 380 <= line["wavelength_nm"] <= 780:
            visible_lines.append(line)

    fig = plt.figure(figsize=(13, 8), facecolor=LIBRARY["bg"])

    # Subplot 1: log-scale full-spectrum line chart
    ax1 = fig.add_subplot(3, 1, 1)
    ax1.set_facecolor(LIBRARY["bg"])
    # Plot vertical bars for each peak, position on log-x axis
    for line in lines:
        lam = line["wavelength_nm"]
        if lam < 10 or lam > 10000:
            continue
        # Color by band
        band = classify_wavelength(lam)
        if band == "visible":
            color = xyz_to_rgb(*cie_xyz(lam))
        elif band in ("UV-C", "UV-B", "UV-A", "XUV"):
            color = (0.6, 0.3, 1.0)  # violet for UV
        else:
            color = (0.8, 0.4, 0.1)  # orange-red for IR
        ax1.axvline(lam, color=color, alpha=0.4, linewidth=0.6)
    # Mark band boundaries
    for label, lo, hi in SPECTRUM_BANDS:
        ax1.axvspan(lo, hi, alpha=0.05, color=LIBRARY["text"])
        ax1.text((lo * hi) ** 0.5, 0.93, label,
                 transform=ax1.get_xaxis_transform(),
                 color=LIBRARY["text_dim"], fontsize=8, ha="center")
    ax1.set_xscale("log")
    ax1.set_xlim(10, 10000)
    ax1.set_yticks([])
    ax1.set_xlabel("wavelength (nm, log scale)", color=LIBRARY["text"])
    ax1.set_title(f"{el.symbol} (Z={Z}) — full spectrum cipher prediction",
                  color=LIBRARY["text"], fontsize=11)
    ax1.tick_params(colors=LIBRARY["text"])
    for spine in ax1.spines.values():
        spine.set_color(LIBRARY["border"])

    # Subplot 2: visible-band zoom
    ax2 = fig.add_subplot(3, 1, 2)
    ax2.set_facecolor(LIBRARY["bg"])
    if visible_lines:
        for line in visible_lines:
            lam = line["wavelength_nm"]
            color = xyz_to_rgb(*cie_xyz(lam))
            ax2.axvline(lam, color=color, alpha=0.8, linewidth=1.0)
        ax2.text(0.5, 0.5, f"{len(visible_lines)} cipher lines in visible band",
                 transform=ax2.transAxes, color=LIBRARY["text"],
                 fontsize=10, ha="center", va="center")
    else:
        ax2.text(0.5, 0.5, "no cipher lines in visible band — element's cipher output is non-visible",
                 transform=ax2.transAxes, color=LIBRARY["text_dim"],
                 fontsize=10, ha="center", va="center")
    ax2.set_xlim(380, 780)
    ax2.set_yticks([])
    ax2.set_xlabel("wavelength (nm), visible band", color=LIBRARY["text"])
    ax2.tick_params(colors=LIBRARY["text"])
    for spine in ax2.spines.values():
        spine.set_color(LIBRARY["border"])

    # Subplot 3: band distribution histogram
    ax3 = fig.add_subplot(3, 1, 3)
    ax3.set_facecolor(LIBRARY["bg"])
    bands_with_counts = [(label, count) for label, count in band_counts.items() if count > 0]
    if bands_with_counts:
        labels, counts = zip(*bands_with_counts)
        x_pos = range(len(labels))
        colors_bars = []
        for label in labels:
            if label == "visible": colors_bars.append((0.5, 0.9, 0.5))
            elif label.startswith("UV") or label == "XUV": colors_bars.append((0.6, 0.3, 1.0))
            else: colors_bars.append((0.8, 0.4, 0.1))
        ax3.bar(x_pos, counts, color=colors_bars,
                edgecolor=LIBRARY["text"], linewidth=0.5)
        ax3.set_xticks(x_pos)
        ax3.set_xticklabels(labels, rotation=30, ha="right", color=LIBRARY["text"])
        ax3.set_ylabel("# cipher peaks", color=LIBRARY["text"])
        for i, c in enumerate(counts):
            ax3.text(i, c + 0.2, str(c), color=LIBRARY["text"],
                     fontsize=8, ha="center")
    ax3.tick_params(colors=LIBRARY["text"])
    for spine in ax3.spines.values():
        spine.set_color(LIBRARY["border"])

    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)

    return band_counts


# ---------------------------------------------------------------------------
# Look for emergent patterns (Fibonacci, K-nacci, polytope counts falling out)
# ---------------------------------------------------------------------------

def detect_emergent_patterns(all_results: Dict[int, Dict]) -> List[str]:
    """Scan element-by-element and across elements for emergent integer patterns.

    Per user 2026-05-20: Fibonacci/K-nacci should fall OUT, not be imposed.
    Look for whether such patterns emerge in cipher's prediction.
    """
    notes = []

    # Pattern 1: do the wavelengths of consecutive shells form a ratio sequence?
    notes.append("Pattern check: shell-to-shell wavelength ratios per element")
    notes.append("  (looking for whether Fibonacci-like ratios emerge spontaneously)")
    for Z, r in sorted(all_results.items()):
        # Get unique shell wavelengths (one per shell, at equator angular_factor)
        shell_wavelengths = sorted(set(round(line["wavelength_nm"], 1)
                                        for line in r["lines"]))
        if len(shell_wavelengths) > 1:
            ratios = [shell_wavelengths[i + 1] / shell_wavelengths[i]
                      for i in range(len(shell_wavelengths) - 1)]
            notes.append(f"  Z={Z} ({r['symbol']}): "
                         f"shell_λ={shell_wavelengths[:5]}...  "
                         f"ratios={[round(r, 3) for r in ratios[:4]]}")

    # Pattern 2: total peak count by element vs cipher integer
    notes.append("")
    notes.append("Pattern check: total peak count vs element Z")
    for Z, r in sorted(all_results.items()):
        n_peaks = len(r["lines"])
        # See if this matches K-nacci or polytope integers
        polytope_match = ""
        if n_peaks in {6, 8, 12, 20, 24, 30, 60, 120, 240}:
            polytope_match = " ← polytope vertex count"
        knacci_match = ""
        if n_peaks in {2, 3, 5, 8, 13, 21, 34, 55, 89, 144}:
            knacci_match = " ← K-nacci value"
        notes.append(f"  Z={Z:>3} ({r['symbol']}): {n_peaks} peaks"
                     f"{polytope_match}{knacci_match}")

    return notes


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("F-COLOR-4: cipher full-spectrum predictor (cipher-native, no K-nacci)")
    print(f"Output: {OUTPUT_DIR}\n")

    # Calibration: pick base_λ so a known peak lands at H Balmer-α 656.3 nm
    # H has 1 electron in 1s (shell_index=1).  At angular_factor=1 (north pole)
    # with α=0.5, angular_factor=(1+0.5×1)/(1+0.5) = 1.0.  So λ = base × 1 × 1.0 = base.
    # Set base = 656.3 nm.
    base_lambda_nm = 656.3
    alpha = 0.5
    print(f"Calibration: base_λ = {base_lambda_nm} nm (anchored to H peak), α = {alpha}")
    print(f"  λ_peak = base × shell_index × (1 + α·cos(θ)) / (1 + α)")
    print(f"  shell_index is LINEAR aufbau position (NOT K-nacci)")
    print(f"  angular factor in [{1/(1+alpha):.3f}, 1.0] for θ ∈ [π, 0]")
    print()

    demo_elements = [(1, "H"), (2, "He"), (6, "C"), (7, "N"), (8, "O"),
                      (11, "Na"), (17, "Cl"), (26, "Fe"), (29, "Cu"),
                      (35, "Br"), (47, "Ag"), (53, "I"), (79, "Au"), (82, "Pb")]

    all_results = {}
    print(f"  {'Z':>3} {'sym':>4} {'peaks':>6} {'shells':>7} "
          f"{'UV':>4} {'vis':>4} {'NIR':>4} {'SWIR':>5} {'MWIR':>5}")
    print("-" * 60)
    for Z, sym in demo_elements:
        lines = element_peak_lines(Z, base_lambda_nm, alpha)
        path = OUTPUT_DIR / f"element_Z{Z:03d}_{sym}.png"
        band_counts = render_element_full_spectrum(Z, lines, path)
        all_results[Z] = {
            "symbol": sym,
            "lines": lines,
            "band_counts": band_counts,
        }
        el = load_element_v13(Z)
        n_shells = len(el.shells) if el else 0
        uv_total = sum(band_counts.get(b, 0) for b in ("XUV", "UV-C", "UV-B", "UV-A"))
        print(f"  {Z:>3} {sym:>4} {len(lines):>6} {n_shells:>7} "
              f"{uv_total:>4} {band_counts.get('visible', 0):>4} "
              f"{band_counts.get('NIR', 0):>4} "
              f"{band_counts.get('SWIR', 0):>5} "
              f"{band_counts.get('MWIR', 0):>5}")

    # Pattern detection
    print("\n\nLooking for emergent integer/Fibonacci patterns:")
    notes = detect_emergent_patterns(all_results)
    for note in notes:
        print(note)

    # Summary
    summary_lines = []
    summary_lines.append("F-COLOR-4 — cipher full-spectrum predictor (cipher-native)")
    summary_lines.append("=" * 88)
    summary_lines.append("")
    summary_lines.append("Per user 2026-05-20 corrections:")
    summary_lines.append("  - No K-nacci imposition as frequency multiplier")
    summary_lines.append("  - Predict full spectrum (UV + visible + IR), not just visible")
    summary_lines.append("  - Each peak independently tracked with native cipher coordinates")
    summary_lines.append("  - Visible color is only a SLICE of cipher's output")
    summary_lines.append("")
    summary_lines.append("Native per-peak frequency:")
    summary_lines.append(f"  λ_peak = base_λ × shell_index × (1 + α·cos(θ)) / (1 + α)")
    summary_lines.append(f"  base_λ = {base_lambda_nm} nm (H anchor), α = {alpha}")
    summary_lines.append(f"  shell_index = LINEAR aufbau position (NOT K-nacci)")
    summary_lines.append("")
    summary_lines.append(f"  {'Z':>3} {'sym':>4} {'peaks':>6} {'shells':>7} "
                          f"{'UV':>4} {'vis':>4} {'NIR':>4} {'SWIR':>5} {'MWIR':>5}")
    for Z, r in sorted(all_results.items()):
        el = load_element_v13(Z)
        n_shells = len(el.shells) if el else 0
        bc = r["band_counts"]
        uv_total = sum(bc.get(b, 0) for b in ("XUV", "UV-C", "UV-B", "UV-A"))
        summary_lines.append(f"  {Z:>3} {r['symbol']:>4} {len(r['lines']):>6} "
                              f"{n_shells:>7} {uv_total:>4} {bc.get('visible', 0):>4} "
                              f"{bc.get('NIR', 0):>4} {bc.get('SWIR', 0):>5} "
                              f"{bc.get('MWIR', 0):>5}")
    summary_lines.append("")
    summary_lines.append("Emergent pattern analysis:")
    summary_lines.extend(notes)

    out_path = OUTPUT_DIR / "summary.txt"
    out_path.write_text("\n".join(summary_lines))
    print(f"\nSummary written: {out_path}")


if __name__ == "__main__":
    main()
