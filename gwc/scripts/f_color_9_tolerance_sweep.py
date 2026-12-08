"""F-COLOR-9 — tolerance sweep to disambiguate density artifact vs structural agreement.

PRE-REGISTERED at tests/test_f_color_9_tolerance_sweep_description.md.  LOCKED 2026-05-20.

Sweeps tolerance from 30% → 1% relative error.  Tests:
  G1: 4D regime median drops ≥40 pp from 30% → 5% if density artifact
  G2: 3D regime drops less than 4D regime (4D_drop − 3D_drop > 15 pp)
  G3: more cipher predictions → higher match (Pearson ρ > 0.3 supports density hypothesis)
  G4: mixed regime gap persists at tight tolerance (relativistic, not tolerance-driven)
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Dict, List
from collections import defaultdict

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
from f_color_7_nist_extended_data import merge_nist_data  # noqa: E402
from f_color_8_nist_lanthanide_data import NIST_LINES_LANTHANIDE  # noqa: E402
from f_color_6_transition_difference import predict_transitions, R_CIPHER_NM  # noqa: E402
from dimensional_regime import element_dimensional_regime, regime_color  # noqa: E402

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "f_color_9_tolerance_sweep"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

NIST_FULL = merge_nist_data(NIST_LINES)
NIST_FULL.update(NIST_LINES_LANTHANIDE)

TOLERANCES = [0.30, 0.15, 0.10, 0.05, 0.02, 0.01]


def compute_per_element_tolerance(Z: int) -> Dict:
    """For each tolerance, compute fraction of NIST lines within tolerance."""
    cipher_transitions = predict_transitions(Z, dipole_only=False)
    nist_lines = NIST_FULL.get(Z, [])
    if not nist_lines or not cipher_transitions:
        return None

    cipher_lams = [t["wavelength_nm"] for t in cipher_transitions]
    rel_errors = []
    for (nist_lam, _, _) in nist_lines:
        dist = min(abs(nist_lam - c) for c in cipher_lams)
        rel_errors.append(dist / nist_lam)

    frac_by_tol = {}
    for tol in TOLERANCES:
        frac_by_tol[tol] = sum(1 for r in rel_errors if r <= tol) / len(rel_errors)

    el = load_element_v13(Z)
    return {
        "Z": Z,
        "symbol": el.symbol if el else "?",
        "period": el.period if el else 0,
        "block": el.block if el else "?",
        "regime": element_dimensional_regime(Z),
        "n_cipher": len(cipher_transitions),
        "n_nist": len(nist_lines),
        "frac_by_tol": frac_by_tol,
        "rel_errors": rel_errors,
    }


def render_tolerance_curves(all_results: List[Dict], output_path: Path):
    """Per-regime match-rate curves vs tolerance."""
    apply_library_theme()
    fig, ax = plt.subplots(figsize=(10, 6), facecolor=LIBRARY["bg"])
    ax.set_facecolor(LIBRARY["bg"])

    by_regime = defaultdict(lambda: defaultdict(list))
    for r in all_results:
        for tol, frac in r["frac_by_tol"].items():
            by_regime[r["regime"]][tol].append(frac)

    regime_order = ["3D", "mixed", "4D"]
    tolerances_pct = [t * 100 for t in TOLERANCES]
    for regime in regime_order:
        medians = [float(np.median(by_regime[regime][t])) for t in TOLERANCES
                   if by_regime[regime][t]]
        if medians:
            ax.plot(tolerances_pct, medians, marker="o", linewidth=2.5,
                    color=regime_color(regime),
                    label=f"{regime} (n={len(by_regime[regime][0.30])})")

    ax.set_xscale("log")
    ax.set_xlabel("Tolerance threshold (% relative error)", color=LIBRARY["text"])
    ax.set_ylabel("Median fraction NIST within tolerance", color=LIBRARY["text"])
    ax.set_title("F-COLOR-9 tolerance sweep: regime median match rate\n"
                 "Density hypothesis: 4D regime drops fastest with tighter tolerance",
                 color=LIBRARY["text"], fontsize=11)
    ax.invert_xaxis()  # tight tolerance on right
    ax.set_ylim(-0.05, 1.05)
    ax.legend(facecolor=LIBRARY["bg"], edgecolor=LIBRARY["border"],
              labelcolor=LIBRARY["text"])
    ax.tick_params(colors=LIBRARY["text"])
    for spine in ax.spines.values():
        spine.set_color(LIBRARY["border"])
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)


def render_n_cipher_vs_match(all_results: List[Dict], output_path: Path):
    """Scatter of frac_within_5pct vs n_cipher (density hypothesis test G3)."""
    apply_library_theme()
    fig, ax = plt.subplots(figsize=(10, 6), facecolor=LIBRARY["bg"])
    ax.set_facecolor(LIBRARY["bg"])

    xs = [r["n_cipher"] for r in all_results]
    ys = [r["frac_by_tol"][0.05] for r in all_results]
    colors = [regime_color(r["regime"]) for r in all_results]
    ax.scatter(xs, ys, c=colors, s=60, alpha=0.7,
                edgecolors=LIBRARY["text"], linewidths=0.5)

    rho = float(np.corrcoef(xs, ys)[0, 1]) if len(xs) >= 3 else float("nan")
    ax.set_xlabel("# cipher transitions predicted", color=LIBRARY["text"])
    ax.set_ylabel("frac NIST within 5% tolerance", color=LIBRARY["text"])
    ax.set_title(f"G3: density hypothesis — Pearson ρ = {rho:.3f}\n"
                 "Density hypothesis VALIDATED if ρ > 0.3",
                 color=LIBRARY["text"], fontsize=11)
    ax.set_ylim(-0.05, 1.05)
    ax.tick_params(colors=LIBRARY["text"])
    for spine in ax.spines.values():
        spine.set_color(LIBRARY["border"])
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)
    return rho


def main():
    print("F-COLOR-9: tolerance sweep — density artifact vs structural")
    print(f"Output: {OUTPUT_DIR}\n")
    print(f"LOCKED: tolerance sweep {[f'{t*100:.0f}%' for t in TOLERANCES]}")
    print(f"NIST coverage: {len(NIST_FULL)} of 118 elements\n")

    all_results = []
    for Z in range(1, 119):
        r = compute_per_element_tolerance(Z)
        if r:
            all_results.append(r)
    print(f"Processed {len(all_results)} elements with NIST data\n")

    # Aggregate by regime per tolerance
    by_regime_tol = defaultdict(lambda: defaultdict(list))
    for r in all_results:
        for tol, frac in r["frac_by_tol"].items():
            by_regime_tol[r["regime"]][tol].append(frac)

    # Print table: regime × tolerance medians
    print(f"  {'regime':>10}  " + "  ".join(f"{t*100:>5.0f}%" for t in TOLERANCES) + "    n")
    print("-" * 80)
    regime_medians = {}
    for regime in ["3D", "mixed", "4D"]:
        meds = []
        for t in TOLERANCES:
            arr = by_regime_tol[regime][t]
            meds.append(float(np.median(arr)) if arr else float("nan"))
        regime_medians[regime] = meds
        n = len(by_regime_tol[regime][0.30])
        print(f"  {regime:>10}  " + "  ".join(f"{m*100:>5.1f}%" for m in meds) + f"  {n:>4}")

    # G1: 4D regime drop from 30% to 5%
    print("\n" + "=" * 70)
    print("G1 — 4D regime drop from 30% → 5% tolerance")
    print("=" * 70)
    d4_30 = regime_medians["4D"][0]  # 30% tolerance
    d4_5 = regime_medians["4D"][3]   # 5% tolerance
    drop_4d = (d4_30 - d4_5) * 100
    print(f"  4D median at 30%: {d4_30*100:.1f}%")
    print(f"  4D median at 5%:  {d4_5*100:.1f}%")
    print(f"  4D drop: {drop_4d:.1f} pp")
    if drop_4d >= 40:
        g1 = "VALIDATED (density artifact confirmed)"
    elif drop_4d >= 20:
        g1 = "INTERMEDIATE"
    else:
        g1 = "ANTI_DIRECTION (4D match is structural, not density)"
    print(f"  G1: {g1}")

    # G2: 4D drop - 3D drop
    print("\n" + "=" * 70)
    print("G2 — Differential drop: 4D drop − 3D drop")
    print("=" * 70)
    d3_30 = regime_medians["3D"][0]
    d3_5 = regime_medians["3D"][3]
    drop_3d = (d3_30 - d3_5) * 100
    diff = drop_4d - drop_3d
    print(f"  3D drop: {drop_3d:.1f} pp")
    print(f"  4D drop: {drop_4d:.1f} pp")
    print(f"  4D − 3D differential: {diff:.1f} pp")
    if diff > 15:
        g2 = "VALIDATED (4D drops faster, density hypothesis confirmed)"
    elif diff > 0:
        g2 = "INTERMEDIATE"
    else:
        g2 = "ANTI_DIRECTION (3D drops as fast or faster — falsifies density hypothesis)"
    print(f"  G2: {g2}")

    # G3: n_cipher vs frac_5pct correlation
    print("\n" + "=" * 70)
    print("G3 — Density hypothesis: n_cipher_transitions vs match rate at 5%")
    print("=" * 70)
    rho = render_n_cipher_vs_match(all_results, OUTPUT_DIR / "g3_density_scatter.png")
    print(f"  Pearson ρ(n_cipher, frac_5pct) = {rho:.3f}")
    if rho > 0.3:
        g3 = "VALIDATED (more predictions → more matches; density hypothesis supported)"
    elif rho > 0:
        g3 = "INTERMEDIATE"
    else:
        g3 = "ANTI_DIRECTION (more predictions doesn't help — density hypothesis falsified)"
    print(f"  G3: {g3}")

    # G4: mixed regime gap at tight tolerance
    print("\n" + "=" * 70)
    print("G4 — Mixed regime gap persistence at 5% tolerance")
    print("=" * 70)
    dm_5 = regime_medians["mixed"][3]
    gap = (d3_5 - dm_5) * 100
    print(f"  3D median at 5%:    {d3_5*100:.1f}%")
    print(f"  Mixed median at 5%: {dm_5*100:.1f}%")
    print(f"  3D − Mixed gap: {gap:.1f} pp")
    if gap >= 10:
        g4 = "VALIDATED (mixed regime gap persists — relativistic, not tolerance-driven)"
    elif gap >= 0:
        g4 = "INTERMEDIATE"
    else:
        g4 = "ANTI_DIRECTION (mixed regime matches or exceeds 3D at tight tolerance)"
    print(f"  G4: {g4}")

    # Curves visualization
    render_tolerance_curves(all_results, OUTPUT_DIR / "tolerance_curves_by_regime.png")
    print(f"\nVisualizations: tolerance_curves_by_regime.png, g3_density_scatter.png")

    # Write summary
    lines = []
    lines.append("F-COLOR-9 — tolerance sweep verdict summary")
    lines.append("=" * 80)
    lines.append("")
    lines.append(f"Pre-reg gates (LOCKED 2026-05-20):")
    lines.append(f"  G1: {g1}")
    lines.append(f"  G2: {g2}")
    lines.append(f"  G3: {g3}")
    lines.append(f"  G4: {g4}")
    lines.append("")
    lines.append(f"Regime × tolerance median match table:")
    lines.append(f"  {'regime':>10}  " + "  ".join(f"{t*100:>5.0f}%" for t in TOLERANCES))
    for regime in ["3D", "mixed", "4D"]:
        meds = regime_medians[regime]
        lines.append(f"  {regime:>10}  " + "  ".join(f"{m*100:>5.1f}%" for m in meds))
    lines.append("")
    lines.append(f"G3 density hypothesis ρ = {rho:.3f}")
    lines.append("")
    lines.append("S4 — Elements at strict (≤1%) tolerance with ANY NIST match:")
    for r in all_results:
        if r["frac_by_tol"][0.01] > 0:
            lines.append(f"  Z={r['Z']:>3} {r['symbol']:>4}: frac at 1% = "
                          f"{r['frac_by_tol'][0.01]*100:.0f}%")

    (OUTPUT_DIR / "verdict_summary.txt").write_text("\n".join(lines))
    print(f"\nSummary: {OUTPUT_DIR / 'verdict_summary.txt'}")


if __name__ == "__main__":
    main()
