"""F-COLOR-7 — cipher UNFILTERED transition prediction vs all 118 elements.

PRE-REGISTERED at tests/test_f_color_7_unfiltered_full_periodic_table_description.md.
LOCKED 2026-05-20 BEFORE compute.

Differences from F-COLOR-6:
  1. NO Δℓ=±1 dipole filter — predict ALL shell-pair transitions
  2. All 118 elements processed (NIST scoring on ~39 with available data)
  3. Pattern analysis by period, block, group, magic numbers

Formula (locked from F-COLOR-6): λ = R_cipher / (1/n_a² - 1/n_b²), R_cipher = 91.15 nm
"""
from __future__ import annotations

import json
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
from f_color_6_transition_difference import (  # noqa: E402
    predict_transitions, R_CIPHER_NM,
)
from f_color_5_nist_comparison import NIST_LINES  # noqa: E402
from f_color_7_nist_extended_data import merge_nist_data  # noqa: E402

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "f_color_7_unfiltered_full_pt"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

NIST_FULL = merge_nist_data(NIST_LINES)

BLOCK_TO_ELL = {"s": 0, "p": 1, "d": 2, "f": 3}


def compare_element(Z: int, unfiltered: bool = True) -> Dict:
    """Compare cipher predictions to NIST lines for element Z.

    unfiltered=True: no Δℓ=±1 selection rule (cipher native).
    """
    cipher_transitions = predict_transitions(Z, dipole_only=not unfiltered)
    nist_lines = NIST_FULL.get(Z, [])

    if not nist_lines:
        return {
            "Z": Z,
            "n_cipher_transitions": len(cipher_transitions),
            "n_nist_lines": 0,
            "has_nist_data": False,
            "cipher_transitions": cipher_transitions,
        }

    cipher_lams = [t["wavelength_nm"] for t in cipher_transitions]

    # NIST → nearest cipher
    nist_results = []
    for (nist_lam, intensity, label) in nist_lines:
        if cipher_lams:
            dist = min(abs(nist_lam - c) for c in cipher_lams)
            rel = dist / nist_lam
        else:
            dist = float("inf"); rel = float("inf")
        nist_results.append({"nist_lam_nm": nist_lam, "distance_nm": dist,
                              "rel_error": rel, "intensity": intensity})

    rel_errors = [n["rel_error"] for n in nist_results if n["rel_error"] != float("inf")]
    frac_within_5pct = (sum(1 for r in rel_errors if r <= 0.05) / len(rel_errors)
                         if rel_errors else 0.0)
    frac_within_15pct = (sum(1 for r in rel_errors if r <= 0.15) / len(rel_errors)
                          if rel_errors else 0.0)
    frac_within_30pct = (sum(1 for r in rel_errors if r <= 0.30) / len(rel_errors)
                          if rel_errors else 0.0)
    median_dist = float(np.median([n["distance_nm"] for n in nist_results
                                     if n["distance_nm"] != float("inf")])) if rel_errors else float("nan")

    el = load_element_v13(Z)
    return {
        "Z": Z,
        "symbol": el.symbol if el else "?",
        "period": el.period if el else 0,
        "block": el.block if el else "?",
        "n_cipher_transitions": len(cipher_transitions),
        "n_nist_lines": len(nist_lines),
        "has_nist_data": True,
        "median_distance_nm": median_dist,
        "frac_within_5pct": frac_within_5pct,
        "frac_within_15pct": frac_within_15pct,
        "frac_within_30pct": frac_within_30pct,
        "cipher_transitions": cipher_transitions,
        "nist_results": nist_results,
    }


def render_match_rate_vs_Z(results: List[Dict], output_path: Path):
    apply_library_theme()
    Zs_with_data = [r["Z"] for r in results if r["has_nist_data"]]
    fracs_30 = [r["frac_within_30pct"] for r in results if r["has_nist_data"]]
    fracs_15 = [r["frac_within_15pct"] for r in results if r["has_nist_data"]]
    fracs_5 = [r["frac_within_5pct"] for r in results if r["has_nist_data"]]

    fig, ax = plt.subplots(figsize=(14, 7), facecolor=LIBRARY["bg"])
    ax.set_facecolor(LIBRARY["bg"])
    ax.scatter(Zs_with_data, fracs_30, c=LIBRARY["gold"], s=60,
                label="within 30%", alpha=0.8)
    ax.scatter(Zs_with_data, fracs_15, c=LIBRARY["green"], s=40,
                label="within 15%", alpha=0.8)
    ax.scatter(Zs_with_data, fracs_5, c=LIBRARY["accent"], s=25,
                label="within 5%", alpha=0.8)

    # Magic numbers (noble gas closures)
    magic_Z = [2, 10, 18, 36, 54, 86]
    for mz in magic_Z:
        ax.axvline(mz, color=LIBRARY["text_dim"], linestyle="--",
                    alpha=0.3, linewidth=0.5)
        ax.text(mz, 1.05, f"Z={mz}", color=LIBRARY["text_dim"],
                 fontsize=8, ha="center")

    ax.set_xlim(0, 100)
    ax.set_ylim(0, 1.1)
    ax.set_xlabel("Atomic number Z", color=LIBRARY["text"])
    ax.set_ylabel("Fraction of NIST lines within tolerance", color=LIBRARY["text"])
    ax.set_title(f"F-COLOR-7 cipher UNFILTERED vs NIST (n={len(Zs_with_data)} elements)\n"
                 f"R_cipher = {R_CIPHER_NM} nm (locked); dashed lines = noble-gas closures",
                 color=LIBRARY["text"], fontsize=11)
    ax.legend(facecolor=LIBRARY["bg"], edgecolor=LIBRARY["border"],
              labelcolor=LIBRARY["text"])
    ax.tick_params(colors=LIBRARY["text"])
    for spine in ax.spines.values():
        spine.set_color(LIBRARY["border"])
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)


def render_period_block_heatmap(results: List[Dict], output_path: Path):
    apply_library_theme()
    blocks = ["s", "p", "d", "f"]
    periods = list(range(1, 8))
    grid_frac30 = np.full((len(periods), len(blocks)), np.nan)
    counts = np.zeros((len(periods), len(blocks)))

    for r in results:
        if not r["has_nist_data"]:
            continue
        p = r["period"] - 1
        b = r["block"]
        if b not in blocks or p < 0 or p >= len(periods):
            continue
        col = blocks.index(b)
        if np.isnan(grid_frac30[p, col]):
            grid_frac30[p, col] = 0
        grid_frac30[p, col] += r["frac_within_30pct"]
        counts[p, col] += 1

    # Average
    mean_grid = np.divide(grid_frac30, counts, where=counts > 0)
    mean_grid = np.where(counts > 0, mean_grid, np.nan)

    fig, ax = plt.subplots(figsize=(8, 7), facecolor=LIBRARY["bg"])
    ax.set_facecolor(LIBRARY["bg"])
    im = ax.imshow(mean_grid, cmap="viridis", aspect="auto", origin="upper",
                    vmin=0, vmax=1)
    ax.set_xticks(range(len(blocks)))
    ax.set_xticklabels(blocks, color=LIBRARY["text"])
    ax.set_yticks(range(len(periods)))
    ax.set_yticklabels([f"Period {p}" for p in periods], color=LIBRARY["text"])
    ax.set_xlabel("Block", color=LIBRARY["text"])
    ax.set_ylabel("Period", color=LIBRARY["text"])
    ax.set_title("F-COLOR-7 cipher UNFILTERED: NIST match rate (within 30%)\n"
                 "by period and block (NaN = no element with NIST data)",
                 color=LIBRARY["text"], fontsize=11)
    for i in range(len(periods)):
        for j in range(len(blocks)):
            v = mean_grid[i, j]
            n = int(counts[i, j])
            if not np.isnan(v):
                ax.text(j, i, f"{v:.0%}\nn={n}", ha="center", va="center",
                        color="white" if v < 0.5 else "black", fontsize=9)
    cbar = fig.colorbar(im, ax=ax)
    cbar.ax.tick_params(colors=LIBRARY["text"])
    for spine in ax.spines.values():
        spine.set_color(LIBRARY["border"])
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)


def main():
    print("F-COLOR-7: cipher UNFILTERED transitions vs NIST across periodic table")
    print(f"Output: {OUTPUT_DIR}\n")
    print(f"LOCKED: R_cipher = {R_CIPHER_NM} nm, NO Δℓ filter")
    print(f"NIST coverage: {len(NIST_FULL)} of 118 elements\n")

    all_results = []
    for Z in range(1, 119):
        result_unfiltered = compare_element(Z, unfiltered=True)
        all_results.append(result_unfiltered)

    # G2: compare unfiltered vs dipole-filtered
    print("G2 — Unfiltered vs dipole-filtered match rates (NIST-available elements):\n")
    print(f"  {'Z':>3} {'sym':>4} {'period':>6} {'block':>5} "
          f"{'unfiltered':>10} {'dipole_only':>12} {'gain':>6}")
    print("-" * 65)
    g2_gains = []
    for r in all_results:
        if not r["has_nist_data"]:
            continue
        r_dipole = compare_element(r["Z"], unfiltered=False)
        unf = r["frac_within_30pct"]
        dip = r_dipole["frac_within_30pct"]
        gain = unf - dip
        g2_gains.append(gain)
        print(f"  {r['Z']:>3} {r['symbol']:>4} {r['period']:>6} {r['block']:>5} "
              f"{unf:>9.0%} {dip:>11.0%} {gain:>5.0%}")
    if g2_gains:
        print(f"\n  Mean unfiltered gain over dipole-filtered: {float(np.mean(g2_gains)):.1%}")
        if float(np.mean(g2_gains)) > 0:
            print("  G2 verdict: UNFILTERED EXTENDS COVERAGE (per pre-reg expectation)")
        else:
            print("  G2 verdict: UNFILTERED SAME OR WORSE (unexpected — dipole-only better)")

    # G1: per-element distribution
    fracs = [r["frac_within_30pct"] for r in all_results if r["has_nist_data"]]
    print(f"\nG1 — Per-element NIST match rate distribution (n={len(fracs)} elements):")
    print(f"  Median: {float(np.median(fracs)):.0%}")
    print(f"  Mean: {float(np.mean(fracs)):.0%}")
    print(f"  IQR: [{float(np.percentile(fracs, 25)):.0%}, {float(np.percentile(fracs, 75)):.0%}]")
    print(f"  Min: {float(np.min(fracs)):.0%}, Max: {float(np.max(fracs)):.0%}")

    # G3: by period and block
    print("\nG3 — Pattern by period and block (median frac within 30%):")
    from collections import defaultdict
    by_block = defaultdict(list)
    by_period = defaultdict(list)
    by_group_class = defaultdict(list)
    for r in all_results:
        if not r["has_nist_data"]:
            continue
        by_block[r["block"]].append(r["frac_within_30pct"])
        by_period[r["period"]].append(r["frac_within_30pct"])
    print(f"  {'block':>6}: {'median':>8} {'n':>4}")
    for b in ["s", "p", "d", "f"]:
        if by_block[b]:
            print(f"  {b:>6}: {float(np.median(by_block[b])):>7.0%} {len(by_block[b]):>4}")
    print(f"  {'period':>6}: {'median':>8} {'n':>4}")
    for p in sorted(by_period):
        print(f"  {p:>6}: {float(np.median(by_period[p])):>7.0%} {len(by_period[p]):>4}")

    # Noble gases vs partial-shell
    NOBLE_Z = {2, 10, 18, 36, 54, 86}
    noble_fracs = [r["frac_within_30pct"] for r in all_results
                    if r["has_nist_data"] and r["Z"] in NOBLE_Z]
    other_fracs = [r["frac_within_30pct"] for r in all_results
                    if r["has_nist_data"] and r["Z"] not in NOBLE_Z]
    if noble_fracs and other_fracs:
        print(f"\n  Noble gases (Z={NOBLE_Z}): median {float(np.median(noble_fracs)):.0%} "
              f"(n={len(noble_fracs)})")
        print(f"  Other elements: median {float(np.median(other_fracs)):.0%} "
              f"(n={len(other_fracs)})")

    # G4: lanthanide/actinide check
    LANTHANIDE = set(range(57, 72))
    ACTINIDE = set(range(89, 104))
    lanth_fracs = [r["frac_within_30pct"] for r in all_results
                    if r["has_nist_data"] and r["Z"] in LANTHANIDE]
    act_fracs = [r["frac_within_30pct"] for r in all_results
                  if r["has_nist_data"] and r["Z"] in ACTINIDE]
    print(f"\nG4 — Lanthanide/actinide (4D-regime per cipher-4d-24cell-extension):")
    print(f"  Lanthanides Z=57-71: n={len(lanth_fracs)} with NIST data")
    if lanth_fracs:
        print(f"    median frac within 30%: {float(np.median(lanth_fracs)):.0%}")
    print(f"  Actinides Z=89-103: n={len(act_fracs)} with NIST data")
    if act_fracs:
        print(f"    median frac within 30%: {float(np.median(act_fracs)):.0%}")
    if not lanth_fracs and not act_fracs:
        print(f"  NEITHER lanthanides nor actinides in NIST coverage — G4 inconclusive")

    # CSV output
    csv_path = OUTPUT_DIR / "per_element_match_table.csv"
    with open(csv_path, "w") as f:
        f.write("Z,symbol,period,block,n_cipher_unfiltered,n_NIST_lines,"
                "median_dist_nm,frac_within_5pct,frac_within_15pct,frac_within_30pct\n")
        for r in all_results:
            if not r["has_nist_data"]:
                continue
            f.write(f"{r['Z']},{r['symbol']},{r['period']},{r['block']},"
                    f"{r['n_cipher_transitions']},{r['n_nist_lines']},"
                    f"{r['median_distance_nm']:.1f},"
                    f"{r['frac_within_5pct']:.3f},"
                    f"{r['frac_within_15pct']:.3f},"
                    f"{r['frac_within_30pct']:.3f}\n")
    print(f"\nCSV: {csv_path}")

    # Visualizations
    render_match_rate_vs_Z(all_results, OUTPUT_DIR / "match_rate_vs_Z.png")
    render_period_block_heatmap(all_results, OUTPUT_DIR / "period_block_match_heatmap.png")
    print(f"Plots: match_rate_vs_Z.png, period_block_match_heatmap.png")

    # Final summary
    summary_lines = []
    summary_lines.append("F-COLOR-7 — cipher UNFILTERED transitions vs NIST")
    summary_lines.append("=" * 80)
    summary_lines.append("")
    summary_lines.append(f"LOCKED: R_cipher = {R_CIPHER_NM} nm, NO Δℓ filter, all 118 elements")
    summary_lines.append(f"NIST coverage: {len(NIST_FULL)} of 118 elements")
    summary_lines.append("")
    summary_lines.append(f"G1 — Median match rate: {float(np.median(fracs)):.0%}")
    summary_lines.append(f"G1 — IQR: [{float(np.percentile(fracs, 25)):.0%}, "
                          f"{float(np.percentile(fracs, 75)):.0%}]")
    if g2_gains:
        mean_gain = float(np.mean(g2_gains))
        summary_lines.append(f"G2 — Mean unfiltered gain over dipole: {mean_gain:.1%}")
    summary_lines.append("")
    summary_lines.append("G3 — by block (median frac within 30%):")
    for b in ["s", "p", "d", "f"]:
        if by_block[b]:
            summary_lines.append(f"  {b}: {float(np.median(by_block[b])):.0%} (n={len(by_block[b])})")
    summary_lines.append("")
    summary_lines.append("G3 — by period (median frac within 30%):")
    for p in sorted(by_period):
        summary_lines.append(f"  P{p}: {float(np.median(by_period[p])):.0%} (n={len(by_period[p])})")
    summary_lines.append("")
    if noble_fracs and other_fracs:
        summary_lines.append(f"Noble gases median: {float(np.median(noble_fracs)):.0%}")
        summary_lines.append(f"Other elements median: {float(np.median(other_fracs)):.0%}")
    summary_lines.append("")
    summary_lines.append("Per-element details:")
    for r in all_results:
        if r["has_nist_data"]:
            summary_lines.append(f"  Z={r['Z']:>3} {r['symbol']:>4} ({r['period']}{r['block']}): "
                                  f"{r['frac_within_30pct']:.0%} within 30%, "
                                  f"median Δ {r['median_distance_nm']:.1f} nm, "
                                  f"cipher_n={r['n_cipher_transitions']}, "
                                  f"NIST_n={r['n_nist_lines']}")

    (OUTPUT_DIR / "verdict_summary.txt").write_text("\n".join(summary_lines))
    print(f"\nVerdict summary: {OUTPUT_DIR / 'verdict_summary.txt'}")


if __name__ == "__main__":
    main()
