"""F-COLOR-6 — cipher transition-difference Rydberg-like prediction vs NIST.

PRE-REGISTERED at tests/test_f_color_6_transition_difference_description.md.
LOCKED 2026-05-20 BEFORE compute.

Predecessor: finding 108 (F-COLOR-5 ANTI_DIRECTION).  Refinement: cipher reads
shell-positions; observed atomic lines are shell-difference transitions per
Rydberg-like 1/n² structure.

  λ_transition(n_a, n_b) = R_cipher / (1/n_a² - 1/n_b²)

R_cipher = 91.15 nm (calibrated at H Balmer-α 656.3 nm).  This is the Rydberg
wavelength constant.  Selection rule: Δℓ = ±1 (dipole-allowed only).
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
    load_element_v13,
)
from f_color_5_nist_comparison import NIST_LINES  # noqa: E402
from cipher_color_full_spectrum_predictor import (  # noqa: E402
    classify_wavelength,
    SPECTRUM_BANDS,
)

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "f_color_6_transition_difference"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# LOCKED parameters (per pre-reg)
# ---------------------------------------------------------------------------

R_CIPHER_NM = 91.15  # Rydberg wavelength constant, calibrated at H Balmer-α 656.3 nm
BLOCK_TO_ELL = {"s": 0, "p": 1, "d": 2, "f": 3}


# ---------------------------------------------------------------------------
# Transition prediction
# ---------------------------------------------------------------------------

def predict_transitions(Z: int, dipole_only: bool = True) -> List[Dict]:
    """For element Z, predict all shell-pair transitions.

    Returns list of dicts: {n_a, n_b, ell_a, ell_b, wavelength_nm, label, dipole_allowed}
    """
    el = load_element_v13(Z)
    if el is None:
        return []
    transitions = []
    for i, sh_a in enumerate(el.shells):
        for j, sh_b in enumerate(el.shells):
            if j <= i:
                continue
            n_a = sh_a.n_pauli
            n_b = sh_b.n_pauli
            if n_a >= n_b:
                continue
            ell_a = BLOCK_TO_ELL.get(sh_a.block, 0)
            ell_b = BLOCK_TO_ELL.get(sh_b.block, 0)
            dipole = abs(ell_a - ell_b) == 1
            if dipole_only and not dipole:
                continue
            denom = (1.0 / n_a ** 2) - (1.0 / n_b ** 2)
            if abs(denom) < 1e-9:
                continue
            wavelength = R_CIPHER_NM / denom
            transitions.append({
                "n_a": n_a,
                "n_b": n_b,
                "ell_a": ell_a,
                "ell_b": ell_b,
                "wavelength_nm": wavelength,
                "label": f"{sh_a.subshell} → {sh_b.subshell}",
                "dipole_allowed": dipole,
            })

    # Also generate transitions to "empty" higher shells (n_a's transitions to
    # n=n_a+1, n_a+2, ... up to a reasonable limit).  Real atoms emit/absorb
    # through transitions to states that aren't filled in the ground state.
    # We add hydrogen-like transitions from each filled shell to higher n.
    max_n_filled = max((sh.n_pauli for sh in el.shells), default=0)
    for sh_a in el.shells:
        n_a = sh_a.n_pauli
        ell_a = BLOCK_TO_ELL.get(sh_a.block, 0)
        # Allowed Δℓ = ±1 transitions to higher (unfilled) shells
        for n_b in range(n_a + 1, max_n_filled + 4):
            for ell_b in [ell_a - 1, ell_a + 1]:
                if ell_b < 0 or ell_b >= n_b:
                    continue
                denom = (1.0 / n_a ** 2) - (1.0 / n_b ** 2)
                if abs(denom) < 1e-9:
                    continue
                wavelength = R_CIPHER_NM / denom
                # Avoid duplicates
                if any(t["n_a"] == n_a and t["n_b"] == n_b
                       and t["ell_a"] == ell_a and t["ell_b"] == ell_b
                       for t in transitions):
                    continue
                transitions.append({
                    "n_a": n_a,
                    "n_b": n_b,
                    "ell_a": ell_a,
                    "ell_b": ell_b,
                    "wavelength_nm": wavelength,
                    "label": f"{n_a}{['s','p','d','f','g'][ell_a]} → {n_b}{['s','p','d','f','g'][ell_b]} (Rydberg-extrap)",
                    "dipole_allowed": True,
                })
    return transitions


# ---------------------------------------------------------------------------
# Comparison
# ---------------------------------------------------------------------------

def compare_element(Z: int) -> Dict:
    cipher_transitions = predict_transitions(Z, dipole_only=True)
    nist_lines = NIST_LINES.get(Z, [])

    # For each cipher transition: find nearest NIST line
    cipher_matches = []
    for trans in cipher_transitions:
        if not nist_lines:
            continue
        distances = [(abs(trans["wavelength_nm"] - n[0]), n[0], n[1], n[2])
                     for n in nist_lines]
        nearest = min(distances, key=lambda x: x[0])
        cipher_matches.append({
            "cipher_lam_nm": round(trans["wavelength_nm"], 1),
            "transition_label": trans["label"],
            "n_a": trans["n_a"], "n_b": trans["n_b"],
            "nearest_nist_lam_nm": round(nearest[1], 1),
            "distance_nm": round(nearest[0], 1),
            "rel_error": nearest[0] / max(trans["wavelength_nm"], 1.0),
            "nist_intensity": nearest[2],
            "nist_label": nearest[3],
        })

    # For each NIST line: find nearest cipher transition
    cipher_lams = [t["wavelength_nm"] for t in cipher_transitions]
    nist_matches = []
    for (nist_lam, intensity, label) in nist_lines:
        if cipher_lams:
            dist = min(abs(nist_lam - c) for c in cipher_lams)
            nearest = min(cipher_lams, key=lambda c: abs(nist_lam - c))
            rel = dist / nist_lam
        else:
            dist = float("inf"); nearest = None; rel = float("inf")
        nist_matches.append({
            "nist_lam_nm": nist_lam,
            "intensity": intensity,
            "label": label,
            "nearest_cipher_lam_nm": round(nearest, 1) if nearest else None,
            "distance_nm": round(dist, 1) if dist != float("inf") else None,
            "rel_error": rel,
        })

    # Metrics
    valid_cipher = [c for c in cipher_matches if c["distance_nm"] is not None]
    valid_nist = [n for n in nist_matches if n["distance_nm"] is not None]

    median_cipher_to_nist = (float(np.median([c["distance_nm"] for c in valid_cipher]))
                              if valid_cipher else float("nan"))
    median_nist_to_cipher = (float(np.median([n["distance_nm"] for n in valid_nist]))
                              if valid_nist else float("nan"))

    # Relative-error metrics
    cipher_rel_errors = [c["rel_error"] for c in valid_cipher]
    nist_rel_errors = [n["rel_error"] for n in valid_nist]
    frac_within_5pct_nist = (sum(1 for r in nist_rel_errors if r <= 0.05) / len(nist_rel_errors)
                              if nist_rel_errors else 0.0)
    frac_within_15pct_nist = (sum(1 for r in nist_rel_errors if r <= 0.15) / len(nist_rel_errors)
                               if nist_rel_errors else 0.0)
    frac_within_30pct_nist = (sum(1 for r in nist_rel_errors if r <= 0.30) / len(nist_rel_errors)
                               if nist_rel_errors else 0.0)

    return {
        "Z": Z,
        "n_cipher_transitions": len(cipher_transitions),
        "n_nist_lines": len(nist_lines),
        "cipher_matches": cipher_matches,
        "nist_matches": nist_matches,
        "median_cipher_to_nist_nm": median_cipher_to_nist,
        "median_nist_to_cipher_nm": median_nist_to_cipher,
        "frac_nist_within_5pct": frac_within_5pct_nist,
        "frac_nist_within_15pct": frac_within_15pct_nist,
        "frac_nist_within_30pct": frac_within_30pct_nist,
    }


def render_comparison(result: Dict, output_path: Path):
    apply_library_theme()
    Z = result["Z"]
    el = load_element_v13(Z)

    fig = plt.figure(figsize=(13, 6), facecolor=LIBRARY["bg"])

    ax1 = fig.add_subplot(2, 1, 1)
    ax1.set_facecolor(LIBRARY["bg"])
    # Cipher transitions (gold lines, top half)
    for c in result["cipher_matches"]:
        lam = c["cipher_lam_nm"]
        if 10 <= lam <= 10000:
            ax1.plot([lam, lam], [0.55, 1.0], color=LIBRARY["gold"],
                     linewidth=0.5, alpha=0.6)
    # NIST lines (red, bottom half)
    for n in result["nist_matches"]:
        lam = n["nist_lam_nm"]
        if 10 <= lam <= 10000:
            lw = {"VS": 2.0, "S": 1.2, "M": 0.6, "w": 0.3}.get(n["intensity"], 0.5)
            alpha = {"VS": 1.0, "S": 0.8, "M": 0.6, "w": 0.4}.get(n["intensity"], 0.5)
            ax1.plot([lam, lam], [0.0, 0.45],
                     color=LIBRARY["accent"], linewidth=lw, alpha=alpha)
    for label, lo, hi in SPECTRUM_BANDS:
        ax1.axvspan(lo, hi, alpha=0.03, color=LIBRARY["text"])
        ax1.text((lo * hi) ** 0.5, 1.05, label,
                 transform=ax1.get_xaxis_transform(),
                 color=LIBRARY["text_dim"], fontsize=8, ha="center")
    ax1.set_xscale("log")
    ax1.set_xlim(10, 10000)
    ax1.set_ylim(0, 1.15)
    ax1.set_yticks([0.22, 0.78])
    ax1.set_yticklabels(["NIST (red)", "cipher F-COLOR-6 (gold)"], color=LIBRARY["text"])
    ax1.set_xlabel("wavelength (nm, log scale)", color=LIBRARY["text"])
    ax1.tick_params(colors=LIBRARY["text"])
    for spine in ax1.spines.values():
        spine.set_color(LIBRARY["border"])

    # Visible-band zoom
    ax2 = fig.add_subplot(2, 1, 2)
    ax2.set_facecolor(LIBRARY["bg"])
    for c in result["cipher_matches"]:
        lam = c["cipher_lam_nm"]
        if 380 <= lam <= 780:
            ax2.axvline(lam, ymin=0.55, ymax=1.0, color=LIBRARY["gold"], linewidth=0.8, alpha=0.7)
    for n in result["nist_matches"]:
        lam = n["nist_lam_nm"]
        if 380 <= lam <= 780:
            lw = {"VS": 2.0, "S": 1.5, "M": 0.8, "w": 0.4}.get(n["intensity"], 0.5)
            ax2.axvline(lam, ymin=0.0, ymax=0.45, color=LIBRARY["accent"], linewidth=lw, alpha=0.8)
    ax2.set_xlim(380, 780); ax2.set_ylim(0, 1.0)
    ax2.set_yticks([0.22, 0.78])
    ax2.set_yticklabels(["NIST", "cipher"], color=LIBRARY["text"])
    ax2.set_xlabel("wavelength (nm), visible band", color=LIBRARY["text"])
    ax2.tick_params(colors=LIBRARY["text"])
    for spine in ax2.spines.values():
        spine.set_color(LIBRARY["border"])

    fig.suptitle(f"{el.symbol} (Z={Z}) — F-COLOR-6 Rydberg-like cipher vs NIST\n"
                 f"cipher transitions: {result['n_cipher_transitions']} | "
                 f"NIST lines: {result['n_nist_lines']} | "
                 f"NIST within 5%: {result['frac_nist_within_5pct']:.0%}, "
                 f"15%: {result['frac_nist_within_15pct']:.0%}, "
                 f"30%: {result['frac_nist_within_30pct']:.0%}",
                 color=LIBRARY["text"], fontsize=11)
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)


def main():
    print("F-COLOR-6: cipher transition-difference Rydberg-like vs NIST")
    print(f"Output: {OUTPUT_DIR}\n")
    print(f"LOCKED parameter: R_cipher = {R_CIPHER_NM} nm (Rydberg wavelength constant)")
    print(f"Selection rule: Δℓ = ±1 (dipole-allowed only)\n")

    # G2: H full-spectrum sanity check first
    print("=== G2: Hydrogen full-spectrum cipher vs NIST ===")
    H_predictions = [
        (1, 2, "Lyman α"),
        (1, 3, "Lyman β"),
        (1, 4, "Lyman γ"),
        (1, 5, "Lyman δ"),
        (2, 3, "Balmer α"),
        (2, 4, "Balmer β"),
        (2, 5, "Balmer γ"),
        (2, 6, "Balmer δ"),
        (3, 5, "Paschen β"),
        (4, 5, "Brackett α"),
    ]
    NIST_H = NIST_LINES[1]
    print(f"  {'transition':>12} {'cipher_nm':>12} {'nearest_NIST_nm':>16} {'Δ_nm':>8} {'rel%':>6}")
    print("-" * 60)
    h_max_rel = 0
    for n_a, n_b, label in H_predictions:
        denom = 1.0 / n_a ** 2 - 1.0 / n_b ** 2
        lam = R_CIPHER_NM / denom
        dist, nearest = min((abs(lam - n[0]), n[0]) for n in NIST_H)
        rel = dist / lam * 100
        h_max_rel = max(h_max_rel, rel)
        print(f"  {label:>12} {lam:>12.1f} {nearest:>16.1f} {dist:>8.1f} {rel:>5.2f}%")
    print(f"\n  G2 max rel error: {h_max_rel:.2f}%")
    if h_max_rel < 5:
        print("  G2 VERDICT: VALIDATED (all H lines within 5%)")
    elif h_max_rel < 15:
        print("  G2 VERDICT: INTERMEDIATE")
    else:
        print("  G2 VERDICT: ANTI_DIRECTION")
    print()

    # G3: heavy-element check
    test_elements = [1, 2, 6, 8, 11, 17, 26, 29, 47, 79, 82]
    print(f"=== G3: multi-element transition match ===\n")
    print(f"  {'Z':>3} {'sym':>4} {'cipher_n':>9} {'NIST_n':>7} "
          f"{'med_Δ':>7} {'<5%':>5} {'<15%':>5} {'<30%':>5}")
    print("-" * 60)

    results = []
    for Z in test_elements:
        result = compare_element(Z)
        results.append(result)
        path = OUTPUT_DIR / f"cipher_vs_nist_Z{Z:03d}.png"
        render_comparison(result, path)
        el = load_element_v13(Z)
        print(f"  {Z:>3} {el.symbol:>4} {result['n_cipher_transitions']:>9} "
              f"{result['n_nist_lines']:>7} "
              f"{result['median_nist_to_cipher_nm']:>6.1f}  "
              f"{result['frac_nist_within_5pct']:>4.0%} "
              f"{result['frac_nist_within_15pct']:>4.0%} "
              f"{result['frac_nist_within_30pct']:>4.0%}")

    # Aggregate G3
    print()
    multi_e = results[1:]  # non-H
    avg_within_30 = float(np.mean([r["frac_nist_within_30pct"] for r in multi_e]))
    print(f"G3 across {len(multi_e)} multi-electron elements:")
    print(f"  Mean fraction of NIST lines within 30%: {avg_within_30:.1%}")
    if avg_within_30 >= 0.5:
        g3_verdict = "VALIDATED"
    elif avg_within_30 >= 0.2:
        g3_verdict = "INTERMEDIATE"
    else:
        g3_verdict = "ANTI_DIRECTION"
    print(f"  G3 VERDICT: {g3_verdict}")

    # Write summary
    summary_lines = []
    summary_lines.append("F-COLOR-6 — cipher transition-difference (Rydberg-like) vs NIST")
    summary_lines.append("=" * 88)
    summary_lines.append("")
    summary_lines.append(f"LOCKED: R_cipher = {R_CIPHER_NM} nm, Δℓ = ±1 dipole filter")
    summary_lines.append(f"  λ_transition(a,b) = R_cipher / (1/n_a² - 1/n_b²)")
    summary_lines.append("")
    summary_lines.append(f"G2 Hydrogen full-spectrum max rel error: {h_max_rel:.2f}%")
    summary_lines.append(f"G3 multi-electron mean fraction NIST within 30%: {avg_within_30:.1%}")
    summary_lines.append("")
    summary_lines.append(f"{'Z':>3} {'sym':>4} {'cipher_n':>9} {'NIST_n':>7} "
                          f"{'med_Δ':>7} {'<5%':>5} {'<15%':>5} {'<30%':>5}")
    for r in results:
        el = load_element_v13(r["Z"])
        summary_lines.append(f"{r['Z']:>3} {el.symbol:>4} {r['n_cipher_transitions']:>9} "
                              f"{r['n_nist_lines']:>7} "
                              f"{r['median_nist_to_cipher_nm']:>6.1f}  "
                              f"{r['frac_nist_within_5pct']:>4.0%} "
                              f"{r['frac_nist_within_15pct']:>4.0%} "
                              f"{r['frac_nist_within_30pct']:>4.0%}")
    summary_lines.append("")
    summary_lines.append("Per-NIST-line nearest cipher match (selection):")
    for r in results:
        el = load_element_v13(r["Z"])
        summary_lines.append(f"\n  {el.symbol} (Z={r['Z']}):")
        for nm in r["nist_matches"][:8]:  # top 8 NIST lines
            summary_lines.append(f"    NIST {nm['nist_lam_nm']:>7.1f} nm [{nm['intensity']:>2}] → "
                                  f"cipher {nm['nearest_cipher_lam_nm']:>7.1f} nm "
                                  f"(rel error {nm['rel_error']*100:>5.1f}%)")

    out_path = OUTPUT_DIR / "verdict_summary.txt"
    out_path.write_text("\n".join(summary_lines))
    print(f"\nSummary: {out_path}")


if __name__ == "__main__":
    main()
