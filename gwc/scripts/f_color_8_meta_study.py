"""F-COLOR-8 — meta-study cross-feature-space: cipher × toroidal × NIST × regime.

PRE-REGISTERED at tests/test_f_color_8_meta_study_description.md.  LOCKED 2026-05-20.

Cross-axis analysis:
  - Cipher F-COLOR-7 unfiltered transition predictions
  - Toroidal Faraday signature catalog (per_element_signatures.json)
  - NIST data (F-COLOR-5 + F-COLOR-7 extended + lanthanide pull from agent a4ac3e33ef905f484)
  - Dimensional regime classification (3D / 3D-4D edge / mixed / 4D)

Tests G1-G4 + S1-S4 per pre-reg.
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
from f_color_6_transition_difference import predict_transitions, R_CIPHER_NM  # noqa: E402
from dimensional_regime import element_dimensional_regime, regime_color  # noqa: E402

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "f_color_8_meta_study"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
TOROIDAL_JSON = (REPO_ROOT / "analyses" / "cipher_element_toroidal_signature" /
                  "per_element_signatures.json")

NIST_FULL = merge_nist_data(NIST_LINES)


def try_load_extra_nist():
    """Hook for the v2 NIST extension if/when agent a4ac3e33ef905f484 returns."""
    extra_path = SCRIPTS_DIR / "f_color_8_nist_lanthanide_data.py"
    if extra_path.exists():
        try:
            from f_color_8_nist_lanthanide_data import NIST_LINES_LANTHANIDE  # type: ignore
            print(f"  Loaded extra NIST data for {len(NIST_LINES_LANTHANIDE)} more elements")
            return NIST_LINES_LANTHANIDE
        except Exception as e:
            print(f"  Could not load extra NIST file: {e}")
    return {}


def compute_element_features(Z: int) -> Dict:
    """Build the cross-axis feature vector for element Z."""
    el = load_element_v13(Z)
    regime = element_dimensional_regime(Z)

    # Cipher predictions
    cipher_transitions = predict_transitions(Z, dipole_only=False)
    cipher_lams = [t["wavelength_nm"] for t in cipher_transitions]
    cipher_lams_visible = [c for c in cipher_lams if 380 <= c <= 780]

    # NIST data
    nist_lines = NIST_FULL.get(Z, [])
    has_nist = len(nist_lines) > 0

    if has_nist and cipher_lams:
        rel_errors = []
        for (nist_lam, _, _) in nist_lines:
            dist = min(abs(nist_lam - c) for c in cipher_lams)
            rel_errors.append(dist / nist_lam)
        median_rel = float(np.median(rel_errors))
        frac_within_5pct = sum(1 for r in rel_errors if r <= 0.05) / len(rel_errors)
        frac_within_15pct = sum(1 for r in rel_errors if r <= 0.15) / len(rel_errors)
        frac_within_30pct = sum(1 for r in rel_errors if r <= 0.30) / len(rel_errors)
    else:
        median_rel = float("nan")
        frac_within_5pct = float("nan")
        frac_within_15pct = float("nan")
        frac_within_30pct = float("nan")

    return {
        "Z": Z,
        "symbol": el.symbol if el else "?",
        "period": el.period if el else 0,
        "block": el.block if el else "?",
        "regime": regime,
        "has_nist": has_nist,
        "n_cipher_transitions": len(cipher_transitions),
        "n_cipher_visible": len(cipher_lams_visible),
        "n_nist_lines": len(nist_lines),
        "median_rel_error": median_rel,
        "frac_within_5pct": frac_within_5pct,
        "frac_within_15pct": frac_within_15pct,
        "frac_within_30pct": frac_within_30pct,
    }


def load_toroidal_features(toroidal_json: Path) -> Dict[int, Dict]:
    """Load toroidal Faraday signatures and compute per-element summary features."""
    if not toroidal_json.exists():
        return {}
    with open(toroidal_json) as f:
        data = json.load(f)
    out = {}
    for sig in data.get("elements", []):
        Z = sig["Z"]
        modes = sig.get("modes", [])
        if not modes:
            continue
        freqs = [m["f_drive_Hz"] for m in modes]
        out[Z] = {
            "n_modes": len(modes),
            "f_drive_min": min(freqs),
            "f_drive_max": max(freqs),
            "f_drive_median": float(np.median(freqs)),
            "f_drive_std": float(np.std(freqs)),
            "unique_f_drive": len(set(freqs)),
        }
    return out


def render_regime_violin(all_features: List[Dict], output_path: Path):
    """Violin plot of cipher-NIST match rate by regime."""
    apply_library_theme()
    fig, ax = plt.subplots(figsize=(10, 6), facecolor=LIBRARY["bg"])
    ax.set_facecolor(LIBRARY["bg"])

    by_regime = defaultdict(list)
    for f in all_features:
        if f["has_nist"]:
            by_regime[f["regime"]].append(f["frac_within_30pct"])

    regimes = ["3D", "3D-4D-edge", "mixed", "4D"]
    data = []
    labels = []
    for r in regimes:
        if by_regime[r]:
            data.append(by_regime[r])
            labels.append(f"{r}\n(n={len(by_regime[r])})")

    if data:
        parts = ax.violinplot(data, showmedians=True, widths=0.7)
        # Color violins by regime
        regime_colors = ["#3a8a5c", "#c9a84c", "#7c5cbf", "#C41E3A"]
        active_regimes = [r for r in regimes if by_regime[r]]
        for pc, regime in zip(parts['bodies'], active_regimes):
            pc.set_facecolor(regime_color(regime))
            pc.set_alpha(0.6)
        ax.set_xticks(range(1, len(labels) + 1))
        ax.set_xticklabels(labels, color=LIBRARY["text"])
        ax.set_ylim(0, 1.05)
        ax.set_ylabel("Fraction NIST lines within 30% of cipher", color=LIBRARY["text"])
        ax.set_title("F-COLOR-8 cipher-NIST match by dimensional regime\n"
                     f"R_cipher = {R_CIPHER_NM} nm (locked)",
                     color=LIBRARY["text"], fontsize=11)
        ax.tick_params(colors=LIBRARY["text"])
        for spine in ax.spines.values():
            spine.set_color(LIBRARY["border"])

    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)


def render_match_vs_toroidal_scatter(all_features: List[Dict],
                                       toroidal: Dict[int, Dict],
                                       output_path: Path):
    """Scatter: cipher-NIST match rate vs toroidal mode count."""
    apply_library_theme()
    fig, axes = plt.subplots(1, 2, figsize=(14, 6), facecolor=LIBRARY["bg"])

    for ax_i, ax in enumerate(axes):
        ax.set_facecolor(LIBRARY["bg"])
        xs = []
        ys = []
        colors = []
        for f in all_features:
            if not f["has_nist"]:
                continue
            tor = toroidal.get(f["Z"])
            if not tor:
                continue
            if ax_i == 0:
                xs.append(tor["n_modes"])
                xlabel = "# toroidal Faraday modes (cipher)"
            else:
                xs.append(tor["f_drive_std"])
                xlabel = "Toroidal drive frequency std (Hz)"
            ys.append(f["frac_within_30pct"])
            colors.append(regime_color(f["regime"]))

        if xs:
            ax.scatter(xs, ys, c=colors, s=60, alpha=0.7, edgecolors=LIBRARY["text"], linewidths=0.5)
            ax.set_xlabel(xlabel, color=LIBRARY["text"])
            ax.set_ylabel("Fraction NIST within 30%", color=LIBRARY["text"])
            ax.set_ylim(-0.05, 1.05)
            # Pearson correlation
            if len(xs) >= 3:
                rho = np.corrcoef(xs, ys)[0, 1]
                ax.set_title(f"Pearson ρ = {rho:.3f} (n={len(xs)})",
                             color=LIBRARY["text"], fontsize=11)
            ax.tick_params(colors=LIBRARY["text"])
            for spine in ax.spines.values():
                spine.set_color(LIBRARY["border"])

    fig.suptitle("F-COLOR-8 G2: cipher-NIST match vs toroidal features\n"
                 "Color = regime (green=3D, gold=edge, purple=mixed, red=4D)",
                 color=LIBRARY["text"], fontsize=12)
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)


def render_period_block_regime_heatmap(all_features: List[Dict], output_path: Path):
    """Period × block heatmap, with regime annotated by cell color."""
    apply_library_theme()
    blocks = ["s", "p", "d", "f"]
    periods = list(range(1, 8))
    grid_match = np.full((len(periods), len(blocks)), np.nan)
    counts = np.zeros((len(periods), len(blocks)))
    regime_grid = np.empty((len(periods), len(blocks)), dtype=object)

    for f in all_features:
        if not f["has_nist"]:
            continue
        p = f["period"] - 1
        b = f["block"]
        if b not in blocks or p < 0 or p >= len(periods):
            continue
        col = blocks.index(b)
        if np.isnan(grid_match[p, col]):
            grid_match[p, col] = 0
        grid_match[p, col] += f["frac_within_30pct"]
        counts[p, col] += 1
        regime_grid[p, col] = f["regime"]

    mean_grid = np.divide(grid_match, counts, where=counts > 0)
    mean_grid = np.where(counts > 0, mean_grid, np.nan)

    fig, ax = plt.subplots(figsize=(9, 8), facecolor=LIBRARY["bg"])
    ax.set_facecolor(LIBRARY["bg"])
    im = ax.imshow(mean_grid, cmap="viridis", aspect="auto", origin="upper",
                    vmin=0, vmax=1)
    ax.set_xticks(range(len(blocks)))
    ax.set_xticklabels(blocks, color=LIBRARY["text"])
    ax.set_yticks(range(len(periods)))
    ax.set_yticklabels([f"Period {p}" for p in periods], color=LIBRARY["text"])
    ax.set_xlabel("Block", color=LIBRARY["text"])
    ax.set_ylabel("Period", color=LIBRARY["text"])
    ax.set_title("F-COLOR-8 G3: cipher-NIST match by (period, block)\n"
                 "with dimensional regime annotation",
                 color=LIBRARY["text"], fontsize=11)
    for i in range(len(periods)):
        for j in range(len(blocks)):
            v = mean_grid[i, j]
            n = int(counts[i, j])
            regime = regime_grid[i, j] if regime_grid[i, j] else ""
            if not np.isnan(v):
                ax.text(j, i, f"{v:.0%}\nn={n}\n{regime}", ha="center", va="center",
                        color="white" if v < 0.5 else "black", fontsize=8)
    cbar = fig.colorbar(im, ax=ax)
    cbar.ax.tick_params(colors=LIBRARY["text"])
    for spine in ax.spines.values():
        spine.set_color(LIBRARY["border"])
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)


def main():
    print("F-COLOR-8: meta-study cipher × toroidal × NIST × regime")
    print(f"Output: {OUTPUT_DIR}\n")
    print(f"LOCKED: R_cipher = {R_CIPHER_NM} nm")

    # Try to load extra lanthanide NIST data
    extra_nist = try_load_extra_nist()
    if extra_nist:
        NIST_FULL.update(extra_nist)
    print(f"NIST coverage: {len(NIST_FULL)} of 118 elements\n")

    # Build feature vectors
    all_features = []
    for Z in range(1, 119):
        all_features.append(compute_element_features(Z))

    # Load toroidal features
    toroidal_features = load_toroidal_features(TOROIDAL_JSON)
    print(f"Toroidal Faraday catalog loaded: {len(toroidal_features)} elements\n")

    # === G1: regime split ===
    print("=" * 70)
    print("G1 — Cipher-NIST match by dimensional regime")
    print("=" * 70)
    by_regime = defaultdict(list)
    for f in all_features:
        if f["has_nist"]:
            by_regime[f["regime"]].append(f["frac_within_30pct"])
    for regime in ["3D", "3D-4D-edge", "mixed", "4D"]:
        if by_regime[regime]:
            arr = by_regime[regime]
            print(f"  {regime:>12}: median={float(np.median(arr)):.0%}, "
                  f"mean={float(np.mean(arr)):.0%}, n={len(arr)}")
    if by_regime["3D"] and by_regime["4D"]:
        d3 = float(np.median(by_regime["3D"]))
        d4 = float(np.median(by_regime["4D"]))
        diff_pp = (d3 - d4) * 100
        print(f"\n  G1 verdict input: 3D median - 4D median = {diff_pp:.1f} pp")
        if abs(diff_pp) > 15 and diff_pp > 0:
            g1 = "VALIDATED (3D > 4D as predicted)"
        elif abs(diff_pp) > 15 and diff_pp < 0:
            g1 = "ANTI_DIRECTION (4D > 3D, unexpected)"
        else:
            g1 = "INTERMEDIATE"
        print(f"  G1: {g1}")
    else:
        print(f"  G1: insufficient 4D data (n={len(by_regime.get('4D', []))})")

    # === G2: cross-axis correlation ===
    print("\n" + "=" * 70)
    print("G2 — Match rate vs toroidal features (Pearson correlation)")
    print("=" * 70)
    xs_modes = []
    xs_std = []
    ys_match = []
    for f in all_features:
        if not f["has_nist"]:
            continue
        tor = toroidal_features.get(f["Z"])
        if not tor:
            continue
        xs_modes.append(tor["n_modes"])
        xs_std.append(tor["f_drive_std"])
        ys_match.append(f["frac_within_30pct"])
    if len(xs_modes) >= 3:
        rho_modes = float(np.corrcoef(xs_modes, ys_match)[0, 1])
        rho_std = float(np.corrcoef(xs_std, ys_match)[0, 1])
        print(f"  ρ(match vs n_modes) = {rho_modes:.3f}")
        print(f"  ρ(match vs f_drive_std) = {rho_std:.3f}")
        max_abs = max(abs(rho_modes), abs(rho_std))
        if max_abs > 0.4:
            g2 = "VALIDATED"
        elif max_abs > 0.2:
            g2 = "INTERMEDIATE"
        else:
            g2 = "ANTI_DIRECTION (no meaningful correlation)"
        print(f"  G2: {g2}")
    else:
        print(f"  G2: insufficient data")

    # === G3: period × block × regime pattern ===
    print("\n" + "=" * 70)
    print("G3 — Period × block × regime pattern")
    print("=" * 70)
    by_period = defaultdict(list)
    for f in all_features:
        if f["has_nist"]:
            by_period[f["period"]].append(f["frac_within_30pct"])
    p4_data = by_period[4]
    all_match = [f["frac_within_30pct"] for f in all_features if f["has_nist"]]
    if p4_data and all_match:
        p4_med = float(np.median(p4_data))
        all_med = float(np.median(all_match))
        all_std = float(np.std(all_match))
        diff = p4_med - all_med
        print(f"  Period 4 median: {p4_med:.0%}")
        print(f"  Overall median: {all_med:.0%}")
        print(f"  Overall std: {all_std:.0%}")
        print(f"  Period 4 - overall = {diff*100:.1f} pp; threshold = 1 std = {all_std*100:.1f} pp")
        if abs(diff) > all_std:
            g3 = "VALIDATED (Period 4 distinct)"
        else:
            g3 = "INTERMEDIATE"
        print(f"  G3: {g3}")

    # === G4: lanthanide/actinide test ===
    print("\n" + "=" * 70)
    print("G4 — Lanthanide/actinide (4D regime)")
    print("=" * 70)
    lanthanide_data = [f["frac_within_30pct"] for f in all_features
                        if f["has_nist"] and 57 <= f["Z"] <= 71]
    actinide_data = [f["frac_within_30pct"] for f in all_features
                      if f["has_nist"] and 89 <= f["Z"] <= 103]
    fourd_data = lanthanide_data + actinide_data
    threed_data = [f["frac_within_30pct"] for f in all_features
                    if f["has_nist"] and f["regime"] == "3D"]
    print(f"  Lanthanides (Z=57-71): n={len(lanthanide_data)}, "
          f"median = {(float(np.median(lanthanide_data)) if lanthanide_data else float('nan')):.0%}")
    print(f"  Actinides (Z=89-103): n={len(actinide_data)}, "
          f"median = {(float(np.median(actinide_data)) if actinide_data else float('nan')):.0%}")
    print(f"  Combined 4D regime: n={len(fourd_data)}, "
          f"median = {(float(np.median(fourd_data)) if fourd_data else float('nan')):.0%}")
    print(f"  3D regime: n={len(threed_data)}, "
          f"median = {(float(np.median(threed_data)) if threed_data else float('nan')):.0%}")
    if fourd_data and threed_data:
        f4_med = float(np.median(fourd_data))
        t3_med = float(np.median(threed_data))
        if f4_med < 0.6 and (t3_med - f4_med) > 0.1:
            g4 = "VALIDATED (4D distinctly lower)"
        elif f4_med < 0.7:
            g4 = "INTERMEDIATE"
        elif f4_med > 0.75:
            g4 = "ANTI_DIRECTION (4D matches or exceeds 3D)"
        else:
            g4 = "INTERMEDIATE"
        print(f"  G4: {g4}")
    else:
        print(f"  G4: insufficient 4D data for verdict")

    # === Outputs ===
    csv_path = OUTPUT_DIR / "meta_study_table.csv"
    with open(csv_path, "w") as f:
        f.write("Z,symbol,period,block,regime,has_nist,n_cipher,n_cipher_visible,"
                "n_nist,median_rel_err,frac_5pct,frac_15pct,frac_30pct,"
                "n_toroidal_modes,f_drive_min,f_drive_max,f_drive_median,f_drive_std\n")
        for feat in all_features:
            tor = toroidal_features.get(feat["Z"], {})
            f.write(f"{feat['Z']},{feat['symbol']},{feat['period']},{feat['block']},"
                    f"{feat['regime']},{feat['has_nist']},"
                    f"{feat['n_cipher_transitions']},{feat['n_cipher_visible']},"
                    f"{feat['n_nist_lines']},"
                    f"{feat.get('median_rel_error', 'nan')},"
                    f"{feat.get('frac_within_5pct', 'nan')},"
                    f"{feat.get('frac_within_15pct', 'nan')},"
                    f"{feat.get('frac_within_30pct', 'nan')},"
                    f"{tor.get('n_modes', '')},{tor.get('f_drive_min', '')},"
                    f"{tor.get('f_drive_max', '')},{tor.get('f_drive_median', '')},"
                    f"{tor.get('f_drive_std', '')}\n")
    print(f"\nMeta-study CSV: {csv_path}")

    # Visualizations
    render_regime_violin(all_features, OUTPUT_DIR / "regime_match_distribution.png")
    render_match_vs_toroidal_scatter(all_features, toroidal_features,
                                      OUTPUT_DIR / "match_vs_toroidal_features.png")
    render_period_block_regime_heatmap(all_features,
                                         OUTPUT_DIR / "period_block_regime_heatmap.png")
    print(f"Visualizations: regime_match_distribution.png, "
          f"match_vs_toroidal_features.png, period_block_regime_heatmap.png")


if __name__ == "__main__":
    main()
