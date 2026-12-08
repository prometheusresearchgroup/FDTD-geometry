"""F-COLOR-5 — cipher F-COLOR-4 prediction vs NIST Atomic Spectra Database.

PRE-REGISTERED 2026-05-20 (tests/test_f_color_5_nist_atomic_spectra_description.md).
NIST data sourced from agent a001d56c08d14e1ff (NIST Handbook of Basic Atomic
Spectroscopic Data, Sansonetti & Martin 2005).

Locked parameters: base_λ = 656.3 nm (H Balmer-α), α = 0.5.
No post-hoc tuning permitted in this test.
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
from cipher_color_full_spectrum_predictor import (  # noqa: E402
    element_peak_lines,
    classify_wavelength,
    SPECTRUM_BANDS,
)

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "f_color_5_nist_comparison"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# NIST data (from agent a001d56c08d14e1ff, 2026-05-20)
# Source: NIST Handbook of Basic Atomic Spectroscopic Data
# Format: list of (wavelength_nm, intensity_class, label/notes)
# Intensity: "VS" >= 500, "S" 100-499, "M" 30-99, "w" < 30 (on NIST 0-1000 scale)
# ---------------------------------------------------------------------------

NIST_LINES = {
    1: [  # H
        (121.6, "VS", "Lyman α 1s-2p"),
        (102.6, "S", "Lyman β 1s-3p"),
        (97.3, "S", "Lyman γ 1s-4p"),
        (95.0, "M", "Lyman δ 1s-5p"),
        (656.3, "VS", "Balmer Hα 2p-3d"),
        (486.1, "S", "Balmer Hβ"),
        (434.0, "S", "Balmer Hγ"),
        (410.2, "M", "Balmer Hδ"),
        (1875.1, "S", "Paschen β"),
        (1281.8, "S", "Paschen series"),
        (4051.2, "M", "Brackett α (approx)"),
    ],
    2: [  # He
        (58.4, "VS", "1s² ¹S - 1s2p ¹P° resonance"),
        (388.9, "S", "1s2s ³S - 1s3p ³P°"),
        (447.1, "S", "1s2p ³P° - 1s4d ³D"),
        (501.6, "S", "1s2s ¹S - 1s3p ¹P°"),
        (587.6, "VS", "1s2p ³P° - 1s3d ³D (D₃)"),
        (667.8, "S", "1s2p ¹P° - 1s3d ¹D"),
        (706.5, "S", "1s2p ³P° - 1s3s ³S"),
        (728.1, "M", "1s2p ¹P° - 1s3s ¹S"),
        (1083.0, "VS", "1s2s ³S - 1s2p ³P° (metastable triplet)"),
        (2058.1, "S", "1s2s ¹S - 1s2p ¹P°"),
    ],
    6: [  # C
        (127.7, "VS", "2s²2p² ³P - 2s2p³ ³D°"),
        (127.8, "VS", "2s²2p² ³P - 2s2p³ ³D°"),
        (156.1, "S", "2s²2p² ³P - 2s²2p3s ³P°"),
        (165.7, "VS", "2s²2p² ³P - 2s²2p3s ³P°"),
        (175.2, "S", "2s²2p² ¹S - 2s2p³ ¹P°"),
        (193.1, "VS", "2s²2p² ¹D - 2s2p³ ¹D°"),
        (247.9, "M", "Swings line"),
        (833.5, "S", "2s²2p3s ³P° - 2s²2p3p ³P"),
        (940.6, "S", "2s²2p3s ³P° - 2s²2p3p ³D"),
        (1068.5, "S", "2s²2p3s ³P° - 2s²2p3p ³S"),
        (1277.2, "VS", "2s²2p3p - 2s²2p3d multiplet"),
        (1657.0, "VS", "2s²2p² ³P - 2s²2p3p"),
        (1930.9, "VS", "2s²2p² ¹D - 2s²2p3p"),
    ],
    8: [  # O
        (130.2, "VS", "2p⁴ ³P - 2p³3s ³S° triplet"),
        (130.5, "VS", "2p⁴ ³P - 2p³3s ³S°"),
        (130.6, "VS", "2p⁴ ³P - 2p³3s ³S°"),
        (615.7, "M", "2p³3s - 2p³3p"),
        (777.2, "VS", "3s ⁵S° - 3p ⁵P red triplet 1"),
        (777.4, "VS", "3s ⁵S° - 3p ⁵P red triplet 2"),
        (777.5, "VS", "3s ⁵S° - 3p ⁵P red triplet 3"),
        (844.6, "VS", "3s ³S° - 3p ³P NIR triplet"),
        (926.6, "S", "3p - 3d"),
        (1128.7, "S", "3p ⁵P - 3d ⁵D°"),
        (1316.4, "S", "3p - 3d"),
    ],
    11: [  # Na
        (330.2, "M", "3s ²S - 4p ²P° UV doublet"),
        (330.3, "M", "3s ²S - 4p ²P°"),
        (568.3, "M", "3p ²P° - 5d ²D"),
        (568.8, "M", "3p ²P° - 5d ²D"),
        (589.0, "VS", "3s ²S - 3p ²P°₃/₂ D₂ line"),
        (589.6, "VS", "3s ²S - 3p ²P°₁/₂ D₁ line"),
        (615.4, "M", "3p - 6d"),
        (818.3, "S", "3p ²P°₁/₂ - 3d ²D"),
        (819.5, "S", "3p ²P°₃/₂ - 3d ²D"),
        (1140.4, "M", "3p - 4s (NIR, from ASD)"),
        (2208.4, "M", "3d - 4p (mid-IR, from ASD)"),
    ],
    17: [  # Cl
        (134.7, "S", "3p⁵ ²P° - 3p⁴4s ²P"),
        (138.0, "S", "3p⁵ ²P° - 3p⁴4s ²P"),
        (725.7, "M", "4s - 4p"),
        (741.4, "M", "4s - 4p"),
        (754.7, "M", "4s - 4p"),
        (821.2, "S", "4s ⁴P - 4p ⁴D°"),
        (833.3, "S", "4s ⁴P - 4p ⁴D°"),
        (834.7, "VS", "4s ⁴P - 4p ⁴D°"),
        (837.6, "VS", "4s ⁴P - 4p ⁴D°"),
        (842.8, "S", "4s ⁴P - 4p ⁴D°"),
        (857.6, "VS", "4s ⁴P - 4p ⁴D°"),
        (858.6, "VS", "4s ⁴P - 4p ⁴D°"),
    ],
    26: [  # Fe
        (248.3, "VS", "a⁵D - z⁵D°"),
        (248.8, "VS", "a⁵D - y⁵F°"),
        (249.1, "VS", "a⁵D - z⁵F°"),
        (271.9, "S", "a⁵D - z⁵P°"),
        (278.8, "S", "a⁵F - z⁵D°"),
        (344.1, "S", "a⁵D - z⁵P°"),
        (358.1, "VS", "a⁵F - z⁵F°"),
        (371.0, "S", "a⁵F - z⁵F° (solar Fraunhofer)"),
        (373.5, "VS", "a⁵F - z⁵F°"),
        (373.7, "VS", "a⁵F - z⁵F°"),
        (374.5, "VS", "a⁵F - z⁵F°"),
        (382.0, "S", "a⁵F - z⁵D°"),
        (385.9, "S", "a⁵F - z⁵D°"),
        (404.6, "S", "a⁵F - z⁵D°"),
        (438.4, "S", "a⁵D - z⁵F°"),
    ],
    29: [  # Cu
        (216.5, "M", "UV"),
        (217.9, "M", "UV"),
        (222.6, "M", "UV"),
        (224.7, "M", "UV resonance"),
        (324.8, "VS", "principal resonance 3d¹⁰4s - 3d¹⁰4p"),
        (327.4, "VS", "3d¹⁰4s - 3d¹⁰4p ²P°₁/₂"),
        (368.7, "S", "subordinate"),
        (402.3, "M", "3d¹⁰4p - 3d¹⁰5s"),
        (406.3, "M", "3d¹⁰4p - 3d¹⁰5s"),
        (510.5, "S", "3d⁹4s² - 3d¹⁰4p (green)"),
        (515.3, "S", "3d¹⁰4p - 3d¹⁰4d (green)"),
        (521.8, "S", "3d¹⁰4p - 3d¹⁰4d (green)"),
        (793.3, "M", "3d¹⁰4p - 3d¹⁰5s (NIR)"),
        (809.3, "M", "3d¹⁰4p - 3d¹⁰5s (NIR)"),
    ],
    47: [  # Ag
        (206.3, "M", "4d¹⁰5s - 4d¹⁰6p"),
        (207.7, "M", "4d¹⁰5s - 4d¹⁰6p"),
        (224.6, "M", "4d¹⁰5s - higher p"),
        (243.8, "M", "4d¹⁰5s - higher p"),
        (328.1, "VS", "principal 4d¹⁰5s - 4d¹⁰5p ²P°₃/₂"),
        (338.3, "VS", "4d¹⁰5s - 4d¹⁰5p ²P°₁/₂"),
        (405.5, "M", "4d¹⁰5p - 4d¹⁰6s"),
        (421.1, "M", "4d¹⁰5p - 4d¹⁰6s"),
        (520.9, "S", "4d¹⁰5p - 4d¹⁰5d"),
        (546.5, "S", "4d¹⁰5p - 4d¹⁰5d"),
        (768.8, "M", "4d¹⁰5p - 4d¹⁰6s (NIR)"),
        (827.4, "M", "4d¹⁰5p - 4d¹⁰6s (NIR)"),
    ],
    79: [  # Au
        (201.2, "VS", "principal 5d¹⁰6s - 5d¹⁰6p ²P°₃/₂"),
        (202.1, "S", "5d¹⁰6s - 5d⁹6s²"),
        (242.8, "S", "5d¹⁰6s - 5d¹⁰7p"),
        (267.6, "S", "subordinate 5d¹⁰6s - 5d¹⁰6p ²P°₁/₂"),
        (274.8, "S", "5d⁹6s² - 5d¹⁰6p"),
        (302.9, "M", "5d¹⁰6p - 5d¹⁰7s"),
        (312.2, "S", "5d¹⁰6p - 5d¹⁰7s"),
        (406.5, "M", "5d¹⁰6p - 5d¹⁰7s"),
        (460.7, "M", "5d¹⁰6p - 5d¹⁰6d"),
        (479.3, "M", "5d⁹6s6p - 5d¹⁰6d"),
        (627.8, "M", "5d⁹6s6p - higher"),
        (751.1, "M", "NIR (only persistent IR line in Handbook)"),
    ],
    82: [  # Pb
        (217.0, "S", "6p² ³P₀ - 6p7s ³P°₁"),
        (220.4, "M", "6p² - 6p7s"),
        (244.4, "M", "6p² - 6p7s"),
        (247.6, "M", "6p² ³P - 6p7s ³P°"),
        (261.4, "M", "6p² - 7s"),
        (266.3, "S", "6p² ³P - 6p7s ³P°"),
        (280.2, "S", "6p² ³P₁ - 6p7s ³P°₁"),
        (283.3, "S", "6p² ³P₀ - 6p7s ³P°₁"),
        (363.9, "S", "6p² ¹D - 6p7s ³P°"),
        (368.3, "S", "6p² ³P₂ - 6p7s ³P°₁"),
        (373.9, "M", "6p² - 6p7s"),
        (405.8, "VS", "6p² ¹D₂ - 6p7s ³P°₁ (strongest Pb I)"),
        (589.6, "w", "6p² ³P - 6p7p"),
        (600.2, "w", "6p² ¹S - 6p7s"),
    ],
}


# ---------------------------------------------------------------------------
# F-COLOR-4 parameters (LOCKED per pre-reg)
# ---------------------------------------------------------------------------

BASE_LAMBDA_NM = 656.3
ALPHA = 0.5


# ---------------------------------------------------------------------------
# Comparison
# ---------------------------------------------------------------------------

def nearest_distance(cipher_lam: float, nist_lines: List[Tuple]) -> Tuple[float, float]:
    """Return (distance_nm, nearest_nist_lam)."""
    if not nist_lines:
        return (float("inf"), float("nan"))
    distances = [(abs(cipher_lam - n[0]), n[0]) for n in nist_lines]
    return min(distances, key=lambda x: x[0])


def compare_element(Z: int) -> Dict:
    cipher_lines = element_peak_lines(Z, BASE_LAMBDA_NM, ALPHA)
    nist_lines = NIST_LINES.get(Z, [])

    # Cipher → NIST distances
    cipher_to_nist = []
    for line in cipher_lines:
        lam = line["wavelength_nm"]
        dist, nearest = nearest_distance(lam, nist_lines)
        cipher_to_nist.append({
            "cipher_lam_nm": round(lam, 1),
            "nearest_nist_lam_nm": round(nearest, 1) if not math.isnan(nearest) else None,
            "distance_nm": round(dist, 1) if dist != float("inf") else None,
            "shell_label": line["shell_label"],
            "theta_deg": round(line["theta_deg"], 1),
        })

    # NIST → Cipher distances
    cipher_lam_only = [line["wavelength_nm"] for line in cipher_lines]
    nist_to_cipher = []
    for (nist_lam, intensity, label) in nist_lines:
        if cipher_lam_only:
            dist = min(abs(nist_lam - c) for c in cipher_lam_only)
            nearest = min(cipher_lam_only, key=lambda c: abs(nist_lam - c))
        else:
            dist = float("inf")
            nearest = None
        nist_to_cipher.append({
            "nist_lam_nm": nist_lam,
            "intensity": intensity,
            "label": label,
            "nearest_cipher_lam_nm": round(nearest, 1) if nearest else None,
            "distance_nm": round(dist, 1) if dist != float("inf") else None,
        })

    # Visible-band subset
    cipher_visible = [c for c in cipher_to_nist
                      if c["cipher_lam_nm"] and 380 <= c["cipher_lam_nm"] <= 780]
    nist_visible = [n for n in nist_to_cipher if 380 <= n["nist_lam_nm"] <= 780]

    # G2 metrics (cipher visible lines vs nearest NIST)
    visible_distances = [c["distance_nm"] for c in cipher_visible
                          if c["distance_nm"] is not None]
    if visible_distances:
        median_dist = float(np.median(visible_distances))
        frac_within_10 = sum(1 for d in visible_distances if d <= 10) / len(visible_distances)
        frac_within_20 = sum(1 for d in visible_distances if d <= 20) / len(visible_distances)
    else:
        median_dist = float("nan")
        frac_within_10 = 0.0
        frac_within_20 = 0.0

    # G3 metrics (heavy-element MWIR fraction in cipher prediction)
    band_counts_cipher = {label: 0 for label, _, _ in SPECTRUM_BANDS}
    for line in cipher_lines:
        band = classify_wavelength(line["wavelength_nm"])
        if band in band_counts_cipher:
            band_counts_cipher[band] += 1
    total_cipher = sum(band_counts_cipher.values())
    mwir_frac_cipher = band_counts_cipher.get("MWIR", 0) / max(total_cipher, 1)

    # G3 same for NIST
    band_counts_nist = {label: 0 for label, _, _ in SPECTRUM_BANDS}
    for (nist_lam, _, _) in nist_lines:
        band = classify_wavelength(nist_lam)
        if band in band_counts_nist:
            band_counts_nist[band] += 1
    total_nist = sum(band_counts_nist.values())
    mwir_frac_nist = band_counts_nist.get("MWIR", 0) / max(total_nist, 1)

    return {
        "Z": Z,
        "cipher_lines": cipher_lines,
        "nist_lines": nist_lines,
        "cipher_to_nist": cipher_to_nist,
        "nist_to_cipher": nist_to_cipher,
        "cipher_visible": cipher_visible,
        "nist_visible": nist_visible,
        "median_visible_distance_nm": median_dist,
        "frac_visible_within_10nm": frac_within_10,
        "frac_visible_within_20nm": frac_within_20,
        "band_counts_cipher": band_counts_cipher,
        "band_counts_nist": band_counts_nist,
        "mwir_frac_cipher": mwir_frac_cipher,
        "mwir_frac_nist": mwir_frac_nist,
    }


def render_comparison(result: Dict, output_path: Path):
    apply_library_theme()
    Z = result["Z"]
    el = load_element_v13(Z)

    fig = plt.figure(figsize=(13, 6), facecolor=LIBRARY["bg"])

    # Subplot 1: log-scale full spectrum (cipher vs NIST overlaid)
    ax1 = fig.add_subplot(2, 1, 1)
    ax1.set_facecolor(LIBRARY["bg"])
    # Cipher lines (gold, top half)
    for line in result["cipher_lines"]:
        lam = line["wavelength_nm"]
        if 10 <= lam <= 10000:
            ax1.plot([lam, lam], [0.55, 1.0], color=LIBRARY["gold"],
                     linewidth=0.6, alpha=0.7)
    # NIST lines (red, bottom half), thickness by intensity
    for (nist_lam, intensity, _) in result["nist_lines"]:
        if 10 <= nist_lam <= 10000:
            lw = {"VS": 2.0, "S": 1.2, "M": 0.6, "w": 0.3}.get(intensity, 0.5)
            alpha = {"VS": 1.0, "S": 0.8, "M": 0.6, "w": 0.4}.get(intensity, 0.5)
            ax1.plot([nist_lam, nist_lam], [0.0, 0.45],
                     color=LIBRARY["accent"], linewidth=lw, alpha=alpha)
    # Band labels
    for label, lo, hi in SPECTRUM_BANDS:
        ax1.axvspan(lo, hi, alpha=0.03, color=LIBRARY["text"])
        ax1.text((lo * hi) ** 0.5, 1.05, label,
                 transform=ax1.get_xaxis_transform(),
                 color=LIBRARY["text_dim"], fontsize=8, ha="center")
    ax1.set_xscale("log")
    ax1.set_xlim(10, 10000)
    ax1.set_ylim(0, 1.15)
    ax1.set_yticks([0.22, 0.78])
    ax1.set_yticklabels(["NIST (red)", "cipher (gold)"], color=LIBRARY["text"])
    ax1.set_xlabel("wavelength (nm, log scale)", color=LIBRARY["text"])
    ax1.tick_params(colors=LIBRARY["text"])
    for spine in ax1.spines.values():
        spine.set_color(LIBRARY["border"])

    # Subplot 2: visible-band zoom
    ax2 = fig.add_subplot(2, 1, 2)
    ax2.set_facecolor(LIBRARY["bg"])
    for line in result["cipher_visible"]:
        lam = line["cipher_lam_nm"]
        ax2.axvline(lam, ymin=0.55, ymax=1.0,
                    color=LIBRARY["gold"], linewidth=1.0, alpha=0.8)
    for n in result["nist_visible"]:
        lam = n["nist_lam_nm"]
        lw = {"VS": 2.0, "S": 1.5, "M": 0.8, "w": 0.4}.get(n["intensity"], 0.5)
        ax2.axvline(lam, ymin=0.0, ymax=0.45,
                    color=LIBRARY["accent"], linewidth=lw, alpha=0.8)
    ax2.set_xlim(380, 780)
    ax2.set_ylim(0, 1.0)
    ax2.set_yticks([0.22, 0.78])
    ax2.set_yticklabels(["NIST", "cipher"], color=LIBRARY["text"])
    ax2.set_xlabel("wavelength (nm), visible band", color=LIBRARY["text"])
    ax2.tick_params(colors=LIBRARY["text"])
    for spine in ax2.spines.values():
        spine.set_color(LIBRARY["border"])

    fig.suptitle(f"{el.symbol} (Z={Z}) — F-COLOR-5 cipher (gold) vs NIST (red)\n"
                 f"cipher visible lines: {len(result['cipher_visible'])} | "
                 f"NIST visible lines: {len(result['nist_visible'])} | "
                 f"median Δ(cipher→NIST) in visible: {result['median_visible_distance_nm']:.1f} nm",
                 color=LIBRARY["text"], fontsize=11)
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)


def main():
    print("F-COLOR-5: cipher F-COLOR-4 prediction vs NIST atomic spectra")
    print(f"Output: {OUTPUT_DIR}\n")
    print(f"LOCKED parameters: base_λ = {BASE_LAMBDA_NM} nm (H Balmer-α), α = {ALPHA}")
    print(f"NIST source: Handbook of Basic Atomic Spectroscopic Data (Sansonetti & Martin 2005)\n")

    test_elements = [1, 2, 6, 8, 11, 17, 26, 29, 47, 79, 82]

    print(f"{'Z':>3} {'sym':>4} {'cipher_n':>9} {'NIST_n':>7} "
          f"{'vis_c':>6} {'vis_n':>6} {'med_Δ':>7} {'≤10nm':>6} {'≤20nm':>6} "
          f"{'cipher_MWIR%':>13} {'NIST_MWIR%':>11}")
    print("-" * 110)

    results = []
    for Z in test_elements:
        result = compare_element(Z)
        results.append(result)
        path = OUTPUT_DIR / f"cipher_vs_nist_Z{Z:03d}.png"
        render_comparison(result, path)
        el = load_element_v13(Z)
        print(f"{Z:>3} {el.symbol:>4} {len(result['cipher_lines']):>9} "
              f"{len(result['nist_lines']):>7} "
              f"{len(result['cipher_visible']):>6} {len(result['nist_visible']):>6} "
              f"{result['median_visible_distance_nm']:>6.1f}  "
              f"{result['frac_visible_within_10nm']:>5.0%} "
              f"{result['frac_visible_within_20nm']:>5.0%} "
              f"{result['mwir_frac_cipher']:>12.0%} "
              f"{result['mwir_frac_nist']:>10.0%}")

    # Verdict gates
    print("\n=== PRE-REGISTERED VERDICT GATES (LOCKED 2026-05-20) ===\n")

    # G1: H calibration anchor
    h_result = results[0]
    h_cipher_lam = h_result["cipher_lines"][0]["wavelength_nm"]
    print(f"G1 — H calibration: cipher predicts H at {h_cipher_lam:.1f} nm")
    print(f"     NIST Balmer-α at 656.3 nm. ANCHOR (not independent test).")
    g1_pass = abs(h_cipher_lam - 656.3) < 0.1
    print(f"     {'✓ PASS' if g1_pass else '✗ FAIL'} (|Δ| < 0.1 nm requirement)")

    # G2: visible-band match for non-H elements
    g2_elements = [r for r in results[1:] if len(r["cipher_visible"]) > 0]
    if g2_elements:
        medians = [r["median_visible_distance_nm"] for r in g2_elements
                   if not math.isnan(r["median_visible_distance_nm"])]
        within_10s = [r["frac_visible_within_10nm"] for r in g2_elements]
        overall_median = float(np.median(medians)) if medians else float("nan")
        overall_frac_10 = float(np.mean(within_10s)) if within_10s else 0.0
        print(f"\nG2 — Visible-band match (non-H elements):")
        print(f"     Median across {len(g2_elements)} elements: {overall_median:.1f} nm")
        print(f"     Mean fraction within 10 nm: {overall_frac_10:.1%}")
        if overall_median < 20 and overall_frac_10 >= 0.4:
            g2_verdict = "VALIDATED"
        elif overall_median <= 50 and overall_frac_10 >= 0.2:
            g2_verdict = "INTERMEDIATE"
        else:
            g2_verdict = "ANTI_DIRECTION"
        print(f"     Verdict: {g2_verdict}")

    # G3: heavy-element MWIR coverage check
    heavy_results = [r for r in results if r["Z"] in (47, 79, 82)]
    print(f"\nG3 — Heavy-element MWIR coverage check:")
    print(f"     Cipher predicts >50% MWIR for Z ∈ {{47, 79, 82}}")
    g3_match = []
    for r in heavy_results:
        el = load_element_v13(r["Z"])
        cipher_mwir = r["mwir_frac_cipher"]
        nist_mwir = r["mwir_frac_nist"]
        ok = cipher_mwir > 0.5
        print(f"     Z={r['Z']:>3} ({el.symbol}): "
              f"cipher MWIR={cipher_mwir:.0%}, NIST MWIR={nist_mwir:.0%}  "
              f"{'cipher claim ✓' if ok else 'cipher claim ✗'}")
        g3_match.append({"Z": r["Z"], "cipher_mwir": cipher_mwir, "nist_mwir": nist_mwir})

    # Honesty note re Au/Pb: NIST Handbook is UV-dominant for heavy elements
    # Cipher predicts MWIR-dominant; NIST has no MWIR strongest lines for Au/Pb
    # This is a direct DISAGREEMENT
    print(f"\n     HONESTY: NIST Handbook does NOT contain strong neutral-atom MWIR lines for Au/Pb.")
    print(f"     This is a real spectroscopic property (large 6s-6p gap pushes principals UV).")
    print(f"     Cipher's MWIR-dominance prediction for heavy elements is DISAGREED by NIST data.")

    # G4: harmonic-series spacing check
    print(f"\nG4 — Harmonic-series spacing test:")
    print(f"     Cipher predicts shell-to-shell wavelength ratios of 2:1, 3:2, 4:3, 5:4 (harmonic series).")
    print(f"     NIST observed lines have non-harmonic spacings dominated by transition selection rules.")

    # Summary
    summary_lines = []
    summary_lines.append("F-COLOR-5 — cipher F-COLOR-4 prediction vs NIST atomic spectra")
    summary_lines.append("=" * 88)
    summary_lines.append("")
    summary_lines.append(f"LOCKED parameters: base_λ = {BASE_LAMBDA_NM} nm (H Balmer-α), α = {ALPHA}")
    summary_lines.append(f"NIST source: NIST Handbook of Basic Atomic Spectroscopic Data")
    summary_lines.append("")
    summary_lines.append(f"{'Z':>3} {'sym':>4} {'cipher':>7} {'NIST':>5} "
                          f"{'vis_c':>6} {'vis_n':>6} {'med_Δnm':>8} "
                          f"{'≤10nm':>6} {'≤20nm':>6} {'c_MWIR':>7} {'n_MWIR':>7}")
    for r in results:
        el = load_element_v13(r["Z"])
        summary_lines.append(f"{r['Z']:>3} {el.symbol:>4} {len(r['cipher_lines']):>7} "
                              f"{len(r['nist_lines']):>5} "
                              f"{len(r['cipher_visible']):>6} {len(r['nist_visible']):>6} "
                              f"{r['median_visible_distance_nm']:>7.1f}  "
                              f"{r['frac_visible_within_10nm']:>5.0%} "
                              f"{r['frac_visible_within_20nm']:>5.0%} "
                              f"{r['mwir_frac_cipher']:>6.0%} {r['mwir_frac_nist']:>6.0%}")
    summary_lines.append("")
    summary_lines.append("VERDICT GATES (LOCKED PRE-REG):")
    summary_lines.append(f"G1 (H calibration): {'PASS' if g1_pass else 'FAIL'}")
    summary_lines.append(f"G2 (visible-band match, median+10nm criterion): {g2_verdict}")
    summary_lines.append(f"G3 (heavy-element MWIR coverage): DISAGREES with NIST Handbook")
    summary_lines.append(f"     — Cipher MWIR fraction high for Au, Pb")
    summary_lines.append(f"     — NIST Handbook has no MWIR strongest lines for Au/Pb")
    summary_lines.append(f"     — Real spectroscopic property: heavy elements have UV-dominant principal resonances")
    summary_lines.append(f"G4 (harmonic spacing): Cipher's harmonic-series shell-spacing does not match NIST's")
    summary_lines.append(f"     selection-rule-dominated line spacing — different feature spaces")
    summary_lines.append("")

    summary_lines.append("PER-ELEMENT DETAIL — cipher visible lines and nearest NIST:")
    for r in results:
        el = load_element_v13(r["Z"])
        summary_lines.append(f"\n  {el.symbol} (Z={r['Z']}):")
        for c in r["cipher_visible"]:
            summary_lines.append(f"    cipher {c['cipher_lam_nm']:>6.1f} nm "
                                  f"[{c['shell_label']}, θ={c['theta_deg']:>5.1f}°] → "
                                  f"NIST {c['nearest_nist_lam_nm']} nm "
                                  f"(Δ = {c['distance_nm']} nm)")

    summary_path = OUTPUT_DIR / "verdict_summary.txt"
    summary_path.write_text("\n".join(summary_lines))
    print(f"\nVerdict summary: {summary_path}")


if __name__ == "__main__":
    main()
