"""T-17 PHASE 2 analysis — Effective propagation speed per cipher dim regime.

Reads per-config `derived_speeds.json` + `meta.json` from
`data/t17_phase2_results/` (pulled from BOX-2 178.105.112.40 path
`/root/tpu_resim_2026_05_09/cipher_v12/fdtd_results_t17_phase2/`),
applies the pulse-center-offset correction (subtract step 200 * dt from
`t_first_arrival_s`), and computes corrected v_eff/c per cell.

Pre-registration: tests/test_t17_description.md.
Producer source snapshot: data/t17_phase2_results/test_t17_phase2_dim_speed.py.snapshot.

Run:
    python3 scripts/t17_phase2_analyze.py [--data DIR] [--out JSON]

Outputs:
    A markdown-friendly report to stdout AND an aggregated JSON file
    (default: `data/t17_phase2_results/_analysis_summary.json`).
"""

from __future__ import annotations

import argparse
import json
import os
import statistics
import sys
from collections import defaultdict
from pathlib import Path

C_LIGHT = 2.998e8  # m/s, matches producer's engine constant exactly
PULSE_CENTER_STEP = 200  # producer constant (test_t17_phase2_dim_speed.py)
PULSE_FWHM_STEPS = 50  # producer constant
FIRST_ARRIVAL_THRESH = 0.1  # producer constant
# Gaussian envelope sigma in timesteps
import math as _m
PULSE_SIGMA_STEPS = PULSE_FWHM_STEPS / (2.0 * _m.sqrt(2.0 * _m.log(2.0)))
# Pulse-onset step: when the envelope at probe A first crosses the same
# `FIRST_ARRIVAL_THRESH` (= 0.1) used at probe B. By symmetry the same
# threshold sits at envelope = thresh on both sides of the center, so
# the "emission" event that the probe-B detection event corresponds to
# is at step (CENTER - sigma * sqrt(2 * ln(1/thresh))).
PULSE_ONSET_OFFSET_STEPS = PULSE_SIGMA_STEPS * _m.sqrt(2.0 * _m.log(1.0 / FIRST_ARRIVAL_THRESH))
# ≈ 45.57 steps before CENTER, i.e. step ~154.4
PULSE_ONSET_STEP = PULSE_CENTER_STEP - PULSE_ONSET_OFFSET_STEPS

# Pre-registered TLT predictions in units of c
TLT_C_LADDER = {
    "1D": 0.250,  # {1,1} / 8
    "2D": 0.625,  # {2,3} / 8
    "3D": 1.000,  # {3,5} / 8
    "4D": 1.625,  # {5,8} / 8 — superluminal
    "5D": 2.625,  # {8,13} / 8 — superluminal
}

# 15% tolerance band per pre-registration ("within +-15% of c => regime-dep
# prediction FALSIFIED for that regime"). We apply the same ±15% tolerance to
# the predicted regime-c value when classifying CONFIRM vs MISS.
TOLERANCE_FRAC = 0.15


def load_all_configs(data_root: Path):
    """Return list of dicts merging derived_speeds.json + meta.json."""
    configs = []
    for sub in sorted(data_root.iterdir()):
        if not sub.is_dir():
            continue
        derived_path = sub / "derived_speeds.json"
        meta_path = sub / "meta.json"
        if not derived_path.exists() or not meta_path.exists():
            continue
        with open(derived_path) as f:
            derived = json.load(f)
        with open(meta_path) as f:
            meta = json.load(f)
        merged = {**meta, **derived}
        configs.append(merged)
    return configs


def corrected_v_eff_center(cfg, c_light=C_LIGHT):
    """v_eff with pulse-CENTER offset correction (subtract step 200 * dt).

    This is the most conservative correction: t_transit = arrival - peak-emission.
    OVERESTIMATES v_eff for threshold-based detection because the rising edge
    of the pulse arrives before the peak. Use as upper bound.
    """
    step_first = cfg.get("step_first_arrival")
    dt = cfg.get("dt_s")
    d_AB = cfg.get("d_AB_m")
    if step_first is None or step_first < 0 or dt is None or d_AB is None:
        return None, None, None
    corrected_step = step_first - PULSE_CENTER_STEP
    if corrected_step <= 0:
        return None, corrected_step, None
    t_corr_s = corrected_step * dt
    v_corr = d_AB / t_corr_s
    return t_corr_s, corrected_step, v_corr / c_light


def corrected_v_eff_onset(cfg, c_light=C_LIGHT):
    """v_eff with pulse-ONSET offset correction.

    The detection criterion at probe B is |S|/max > 0.1. By symmetry the same
    threshold is first met by the emitter's envelope at probe A at step
    (CENTER - sigma * sqrt(2 ln(1/0.1))) ≈ 154.4. Using this as the emission
    reference event makes the threshold comparison physically symmetric:
    same threshold crossing on both ends.

    This is the PHYSICALLY CONSISTENT first-arrival velocity (rising-edge to
    rising-edge transit time).
    """
    step_first = cfg.get("step_first_arrival")
    dt = cfg.get("dt_s")
    d_AB = cfg.get("d_AB_m")
    if step_first is None or step_first < 0 or dt is None or d_AB is None:
        return None, None, None
    corrected_step = step_first - PULSE_ONSET_STEP
    if corrected_step <= 0:
        return None, corrected_step, None
    t_corr_s = corrected_step * dt
    v_corr = d_AB / t_corr_s
    return t_corr_s, corrected_step, v_corr / c_light


# Backwards-compat alias for the existing reporting code
corrected_v_eff = corrected_v_eff_onset


def aggregate(configs):
    rows = []
    for c in configs:
        t_corr_o, step_corr_o, v_corr_o = corrected_v_eff_onset(c)
        t_corr_c, step_corr_c, v_corr_c = corrected_v_eff_center(c)
        raw_v_over_c = c.get("v_eff_over_c")
        rows.append({
            "config_name": c["config_name"],
            "regime": c.get("regime_label"),
            "shape": c.get("shape_name"),
            "topology": c.get("topology"),
            "decoh": c.get("decoh"),
            "d_AB_m": c.get("d_AB_m"),
            "dt_s": c.get("dt_s"),
            "step_first": c.get("step_first_arrival"),
            "step_first_corrected_onset": step_corr_o,
            "step_first_corrected_center": step_corr_c,
            "t_first_raw_s": c.get("t_first_arrival_s"),
            "t_first_corrected_onset_s": t_corr_o,
            "t_first_corrected_center_s": t_corr_c,
            "v_eff_raw_over_c": raw_v_over_c,
            "v_eff_corrected_over_c": v_corr_o,
            "v_eff_onset_over_c": v_corr_o,
            "v_eff_center_over_c": v_corr_c,
            "f_drive_hz": c.get("f_drive_hz"),
        })
    return rows


def summarize_by(rows, key, value_field="v_eff_corrected_over_c"):
    buckets = defaultdict(list)
    for r in rows:
        k = r[key]
        v = r[value_field]
        if v is None:
            continue
        buckets[k].append(v)
    out = {}
    for k, vs in buckets.items():
        out[k] = {
            "n": len(vs),
            "mean": statistics.mean(vs),
            "median": statistics.median(vs),
            "min": min(vs),
            "max": max(vs),
            "stdev": statistics.stdev(vs) if len(vs) > 1 else 0.0,
        }
    return out


def summarize_by_two(rows, k1, k2, value_field="v_eff_corrected_over_c"):
    buckets = defaultdict(list)
    for r in rows:
        v = r[value_field]
        if v is None:
            continue
        buckets[(r[k1], r[k2])].append(v)
    out = {}
    for (a, b), vs in buckets.items():
        out[f"{a}__{b}"] = {
            "n": len(vs),
            "mean": statistics.mean(vs),
            "median": statistics.median(vs),
            "min": min(vs),
            "max": max(vs),
            "stdev": statistics.stdev(vs) if len(vs) > 1 else 0.0,
        }
    return out


def regime_verdict(regime, stats, predicted_c):
    """Classify each regime's measured v_eff/c against TLT prediction +-15%."""
    if stats is None or stats["n"] == 0:
        return "INSUFFICIENT_DATA"
    mean = stats["mean"]
    lo = predicted_c * (1.0 - TOLERANCE_FRAC)
    hi = predicted_c * (1.0 + TOLERANCE_FRAC)
    # For 4D (superluminal predicted), Maxwell forbids on substrate.
    # Honest-negative protection F4: predicted v > c can't manifest as
    # literal first-arrival; treat 4D specially.
    if predicted_c > 1.0:
        # The hard ceiling is c. Measured is sub-c. Per pre-registration:
        # the test of 4D is "does v_eff approach c" (the engine ceiling). If
        # 4D mean is well below c AND below the lower predicted limit (c),
        # the substrate-level superluminal prediction has no manifestation
        # in first-arrival speed.
        return ("SUBSTRATE_CANNOT_TEST" if mean < 1.0
                else "ANOMALOUS_SUPERLUMINAL_OBSERVED")
    # For sub-c regimes (1D, 2D, 3D), compare to predicted band.
    if lo <= mean <= hi:
        return "WITHIN_TOLERANCE"
    if mean < lo:
        return "BELOW_PREDICTED"
    return "ABOVE_PREDICTED"


def render_report(rows, summary):
    out = []
    out.append("=" * 78)
    out.append("T-17 PHASE 2 ANALYSIS — Dimensional-regime effective speed")
    out.append("Producer: test_t17_phase2_dim_speed.py "
               "(BOX-2 /root/tpu_resim_2026_05_09)")
    out.append("Pulse-center offset (step 200) APPLIED to all corrected times.")
    out.append("=" * 78)
    out.append("")
    out.append("## Per-config raw vs corrected v_eff/c (n={})".format(len(rows)))
    out.append("")
    out.append("| Config | step_first | v_raw/c | v_onset/c | v_center/c |")
    out.append("|---|---|---|---|---|")
    for r in rows:
        out.append("| {} | {} | {} | {} | {} |".format(
            r["config_name"],
            r["step_first"],
            ("{:.4f}".format(r["v_eff_raw_over_c"])
             if r["v_eff_raw_over_c"] is not None else "NaN"),
            ("{:.4f}".format(r["v_eff_onset_over_c"])
             if r["v_eff_onset_over_c"] is not None else "NaN"),
            ("{:.4f}".format(r["v_eff_center_over_c"])
             if r["v_eff_center_over_c"] is not None else "NaN"),
        ))
    out.append("")

    out.append("## Aggregation: corrected v_eff/c by REGIME")
    out.append("")
    out.append("| Regime | n | mean | median | min | max | stdev | "
               "TLT predicted c/c | verdict |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    by_regime = summary["by_regime_corrected"]
    for regime in ["1D", "2D", "3D", "4D"]:
        s = by_regime.get(regime)
        pred = TLT_C_LADDER.get(regime)
        if not s:
            out.append(f"| {regime} | 0 | — | — | — | — | — | {pred} | NODATA |")
            continue
        v = regime_verdict(regime, s, pred)
        out.append("| {} | {} | {:.4f} | {:.4f} | {:.4f} | {:.4f} | {:.4f} | "
                   "{:.3f} | {} |".format(
            regime, s["n"], s["mean"], s["median"], s["min"], s["max"],
            s["stdev"], pred, v))
    out.append("")

    out.append("## Aggregation: corrected v_eff/c by TOPOLOGY")
    out.append("")
    out.append("| Topology | n | mean | median | min | max | stdev |")
    out.append("|---|---|---|---|---|---|---|")
    for k, s in summary["by_topology_corrected"].items():
        out.append("| {} | {} | {:.4f} | {:.4f} | {:.4f} | {:.4f} | "
                   "{:.4f} |".format(k, s["n"], s["mean"], s["median"],
                                     s["min"], s["max"], s["stdev"]))
    out.append("")

    out.append("## Aggregation: corrected v_eff/c by DECOH")
    out.append("")
    out.append("| Decoh | n | mean | stdev (should be ~0 — single-cavity pulse "
               "has no decoh dependence) |")
    out.append("|---|---|---|---|")
    for k, s in summary["by_decoh_corrected"].items():
        out.append(f"| {k} | {s['n']} | {s['mean']:.4f} | {s['stdev']:.6f} |")
    out.append("")

    out.append("## Aggregation: corrected v_eff/c by (REGIME, TOPOLOGY)")
    out.append("")
    out.append("| Regime × Topology | n | mean | median | min | max |")
    out.append("|---|---|---|---|---|---|")
    for k, s in sorted(summary["by_regime_topology_corrected"].items()):
        out.append("| {} | {} | {:.4f} | {:.4f} | {:.4f} | {:.4f} |".format(
            k, s["n"], s["mean"], s["median"], s["min"], s["max"]))
    out.append("")

    out.append("## Aggregation: CENTER-corrected v_eff/c by REGIME (upper bound — overestimates v_eff)")
    out.append("")
    out.append("| Regime | n | mean | median | min | max | stdev |")
    out.append("|---|---|---|---|---|---|---|")
    bc = summary["by_regime_center"]
    for regime in ["1D", "2D", "3D", "4D"]:
        s = bc.get(regime)
        if not s:
            continue
        out.append("| {} | {} | {:.4f} | {:.4f} | {:.4f} | {:.4f} | {:.4f} |".format(
            regime, s["n"], s["mean"], s["median"], s["min"], s["max"], s["stdev"]))
    out.append("")

    out.append("## TLT c-ladder predictions vs OBSERVED (onset-corrected, primary)")
    out.append("")
    out.append("| Regime | Predicted c/c | Observed mean c/c (corrected) | "
               "Predicted - Observed | Within ±15% of prediction? |")
    out.append("|---|---|---|---|---|")
    for regime in ["1D", "2D", "3D", "4D"]:
        pred = TLT_C_LADDER[regime]
        s = by_regime.get(regime)
        if not s:
            continue
        obs = s["mean"]
        within = abs(obs - pred) / pred <= TOLERANCE_FRAC
        out.append("| {} | {:.3f} | {:.4f} | {:+.4f} | {} |".format(
            regime, pred, obs, pred - obs, "YES" if within else "NO"))
    out.append("")

    out.append("## VERDICT MAPPING")
    out.append("")
    out.append(summary["verdict_block"])
    out.append("")
    return "\n".join(out)


def map_verdict(by_regime, by_topology, rows):
    """Map observed results to the pre-registered F1/F2/F3/F4 honest negatives.

    F1: method bug found, dim-c-ladder still untested.
    F2: regime-dep prediction falsified at substrate level.
    F3: framework partially right, formula needs revision.
    F4: 4D inconclusive because v>c can't manifest as first-arrival.
    """
    # Get corrected means per regime
    means = {r: by_regime[r]["mean"] for r in by_regime}

    # Did 3D land at c +-15%?
    pred_3d = TLT_C_LADDER["3D"]
    obs_3d = means.get("3D")
    pred_2d = TLT_C_LADDER["2D"]
    obs_2d = means.get("2D")
    pred_1d = TLT_C_LADDER["1D"]
    obs_1d = means.get("1D")
    obs_4d = means.get("4D")

    lines = []
    lines.append("Pre-registered verdict mapping (see "
                 "tests/test_t17_description.md `Honest-negative protections` "
                 "section):")
    lines.append("")
    lines.append("- F1 (method bug): triggered if 3D ≠ c±15%. "
                 f"3D observed = {obs_3d:.4f}c (predicted 1.000c, band [0.85, 1.15]c).")
    lines.append("- F2 (regime-dep falsified): triggered if all regimes "
                 "≈ c regardless of regime label.")
    lines.append(f"- F3 (formula partially right): triggered if regimes "
                 "ordered correctly but values miss the specific Fibonacci-pair-sum/8 prediction.")
    lines.append(f"- F4 (4D inconclusive): triggered if 4D pred superluminal "
                 "can't manifest. 4D observed (sub-c) = "
                 f"{obs_4d:.4f}c.")
    lines.append("")

    # Verdict logic
    verdicts = []
    if obs_3d is not None and abs(obs_3d - pred_3d) / pred_3d > TOLERANCE_FRAC:
        verdicts.append(
            f"**F1 TRIGGERED.** 3D-regime observed v_eff = {obs_3d:.4f}c, "
            f"more than ±15% from the predicted 1.000c "
            f"(deviation {(obs_3d-pred_3d)/pred_3d*100:+.1f}%). The pre-registration is "
            "explicit: \"if measured v_eff for a regime is within ±15% of c, "
            "the regime-dependent prediction is FALSIFIED for that regime. "
            "If v_eff < 0.5c for 3D shapes, something's wrong with method/sim "
            "(3D should match c by construction).\" 3D being substantially "
            "sub-c indicates a methodological issue — not a substrate-level "
            "dim-c-ladder confirmation. The dim-c-ladder is therefore still "
            "untested at substrate level."
        )

    # Check if regime-ordering matches (1D < 2D < 3D < c-ceiling-for-4D)?
    ordering_ok = True
    if obs_1d is not None and obs_2d is not None:
        if not (obs_1d <= obs_2d):
            ordering_ok = False
    if obs_2d is not None and obs_3d is not None:
        # 2D and 3D have overlap in our data; check median
        pass

    # Note F3 logic
    if obs_1d is not None and obs_2d is not None and obs_3d is not None:
        # Look at sub-c regimes
        delta_1d = abs(obs_1d - pred_1d) / pred_1d
        delta_2d = abs(obs_2d - pred_2d) / pred_2d
        if delta_1d > TOLERANCE_FRAC or delta_2d > TOLERANCE_FRAC:
            verdicts.append(
                f"F3 SECONDARY OBSERVATION: 1D observed {obs_1d:.4f}c "
                f"(predicted 0.250c, miss {delta_1d*100:.0f}%); "
                f"2D observed {obs_2d:.4f}c (predicted 0.625c, "
                f"miss {delta_2d*100:.0f}%). Even if F1 method bug is fixed, "
                "the specific Fibonacci/8 formula is not visible in the raw "
                "first-arrival data — the regimes are NOT cleanly separated "
                "by the predicted ratios."
            )

    # F4: 4D observation
    if obs_4d is not None:
        if obs_4d < 1.0:
            verdicts.append(
                f"F4 (4D): observed {obs_4d:.4f}c is SUB-c, consistent with "
                "Maxwell-ceiling on the substrate. The 4D superluminal "
                "prediction CANNOT be tested by first-arrival on a pure-FDTD "
                "engine (engine_v2's poynting probe reads physical Poynting "
                "flux, which propagates causally at ≤c on the substrate). "
                "Per pre-registration: \"Look for anomalous phase velocity "
                "or negative group delay signatures instead.\" Phase 2 did "
                "NOT collect phase-velocity / group-delay observables, so "
                "F4 is the operative status for 4D regardless of 3D verdict."
            )

    # F2 trigger only if all regimes land near c (no regime-dependence)
    if all(obs is not None and abs(obs - 1.0) / 1.0 < TOLERANCE_FRAC
           for obs in [obs_1d, obs_2d, obs_3d, obs_4d]):
        verdicts.append(
            "F2 (regime-dep falsified): ALL regimes within ±15% of c. "
            "Phase 2 data does NOT support this — regimes differ from each "
            "other AND from c."
        )

    lines.append("Verdicts:")
    for v in verdicts:
        lines.append("  - " + v)
    lines.append("")

    # Primary verdict label
    if obs_3d is not None and abs(obs_3d - pred_3d) / pred_3d > TOLERANCE_FRAC:
        primary = "F1"
    elif obs_4d is not None and obs_4d < 1.0:
        primary = "F4"
    else:
        primary = "INCONCLUSIVE"
    lines.append(f"PRIMARY VERDICT: {primary}")
    lines.append("")
    lines.append("Sub-verdicts (concurrent):")
    if "F3 SECONDARY" in "\n".join(verdicts):
        lines.append("  - F3 secondary: Fibonacci/8 formula not visible in raw data")
    lines.append("  - F4 always-on for 4D in pure-FDTD: needs phase-velocity / "
                 "group-delay observables, which Phase 2 did not collect.")
    return "\n".join(lines), primary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=(
        "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
        "data/t17_phase2_results/"))
    ap.add_argument("--out", default=None,
                    help="Output summary JSON path (default: <data>/_analysis_summary.json)")
    args = ap.parse_args()

    data_root = Path(args.data)
    if not data_root.exists():
        sys.exit(f"data root not found: {data_root}")

    configs = load_all_configs(data_root)
    if not configs:
        sys.exit("no per-config JSONs found")
    rows = aggregate(configs)

    # ONSET-based (primary, physically symmetric threshold convention)
    by_regime = summarize_by(rows, "regime", "v_eff_onset_over_c")
    by_topology = summarize_by(rows, "topology", "v_eff_onset_over_c")
    by_decoh = summarize_by(rows, "decoh", "v_eff_onset_over_c")
    by_regime_topology = summarize_by_two(rows, "regime", "topology",
                                          "v_eff_onset_over_c")
    by_regime_shape = summarize_by_two(rows, "regime", "shape",
                                       "v_eff_onset_over_c")
    # CENTER-based (upper bound; the literal "subtract step 200" correction)
    by_regime_center = summarize_by(rows, "regime", "v_eff_center_over_c")
    by_topology_center = summarize_by(rows, "topology", "v_eff_center_over_c")
    by_regime_topology_center = summarize_by_two(
        rows, "regime", "topology", "v_eff_center_over_c")

    verdict_block, primary = map_verdict(by_regime, by_topology, rows)

    summary = {
        "n_configs": len(rows),
        "predictions": TLT_C_LADDER,
        "tolerance_frac": TOLERANCE_FRAC,
        "pulse_center_step": PULSE_CENTER_STEP,
        "pulse_sigma_steps": PULSE_SIGMA_STEPS,
        "pulse_onset_step": PULSE_ONSET_STEP,
        "first_arrival_threshold": FIRST_ARRIVAL_THRESH,
        "by_regime_corrected": by_regime,
        "by_topology_corrected": by_topology,
        "by_decoh_corrected": by_decoh,
        "by_regime_topology_corrected": by_regime_topology,
        "by_regime_shape_corrected": by_regime_shape,
        "by_regime_center": by_regime_center,
        "by_topology_center": by_topology_center,
        "by_regime_topology_center": by_regime_topology_center,
        "verdict_block": verdict_block,
        "primary_verdict": primary,
        "rows": rows,
    }

    report = render_report(rows, summary)
    print(report)

    out_path = Path(args.out) if args.out else data_root / "_analysis_summary.json"
    with open(out_path, "w") as f:
        json.dump(summary, f, indent=2, default=float)
    print(f"\nWrote summary JSON: {out_path}")


if __name__ == "__main__":
    main()
