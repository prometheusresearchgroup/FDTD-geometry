#!/usr/bin/env python3
"""
cipher_v12_5_sphericity_split_extended.py

EXTENDED tau* sweep — Re-run B of 2026-05-20 audit pass.

The original `cipher_v12_5_sphericity_split.py` swept tau* in
{0.70, 0.75, 0.80, 0.85, 0.90, 0.95}. The optimum landed at 0.95 — the
upper edge of the grid. The code audit
(`external_research/audit_hidden_assumptions_code_2026-05-20.md`)
flagged this as fitted-not-bracketed. This script extends the sweep to
[0.70, 1.00] in 0.01 steps to bracket the optimum.

Per `[Let the Data Speak]`, the verdict criteria are LOCKED BEFORE this
runs (pre-registered in `external_research/test_reversals_master_catalog_2026-05-20.md`
§6.2 and in the Re-run B brief):

  - IF the new optimum tau* is in [0.70, 0.95]: existing 0.95 stands;
    no downstream impact (the [0.96, 1.00] arm is monotonically worse).
  - IF the new optimum is in [0.96, 0.99]: tau*=0.95 was at-the-edge
    but reasonable; minor downstream impact (re-validate finding 75
    at the new tau*).
  - IF the new optimum is at 1.00: tau*=0.95 was missing the true
    optimum entirely; major downstream impact (re-validate findings
    75, 76, 79, 91, 83 at tau*=1.00).
  - IF the sweep is non-monotonic (multiple local optima): document
    the structure; the cipher rule may need a multi-bucket refinement,
    not a single threshold.

The optimization objective, rule structure, match semantics, and scope
filter are IDENTICAL to the original script — only the threshold grid
is extended. No retuning of any other parameter.

Read-only analysis. No FDTD compute. No catalog mutation.

Outputs
-------
- per-bucket match-rate tables for every threshold in [0.70, 1.00]
- monotonicity check
- JSON dump to analyses/cipher_v12_5_results_extended_2026-05-20.json
"""
from __future__ import annotations

import json
import os
from collections import Counter, defaultdict
from typing import Iterable

# ---------- paths ----------
ROOT = "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute"
CATALOG = "/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json"
OUT_DIR = os.path.join(ROOT, "analyses")
OUT_JSON = os.path.join(OUT_DIR, "cipher_v12_5_results_extended_2026-05-20.json")

os.makedirs(OUT_DIR, exist_ok=True)

# ---------- scope (identical to original) ----------
IN_SCOPE_DIMS = {"1D", "2D", "3D", "2D-3D", "3D-4D", "fundamental"}

# EXTENDED threshold grid: [0.70, 1.00] in 0.01 steps  (31 values)
SPHERICITY_THRESHOLDS = [round(0.70 + 0.01 * i, 2) for i in range(31)]

# Allowed base-N harmonic factors (largest wins)  -- identical
BASE_FACTORS = [13, 11, 7, 5, 3, 2]


# ---------- prediction rules (identical to original) ----------
def predict_v12_5(N: int, sphericity: float, thresh: float) -> set[int] | None:
    if N <= 6:
        return {2, 3}
    if sphericity >= thresh:
        return {3, 5}
    for f in BASE_FACTORS:
        if N % f == 0:
            return {f}
    return None


# ---------- match criteria (identical to original) ----------
def is_match_le6(predicted: set[int], observed: set[int]) -> bool:
    return observed.issubset(predicted) and len(observed) >= 1


def is_match_ge7_pred35(observed: set[int]) -> bool:
    return {3, 5}.issubset(observed)


def is_match_base_n(predicted: set[int], observed: set[int]) -> bool:
    if predicted is None:
        return False
    return predicted.issubset(observed)


def evaluate(entries: list[dict], thresh: float) -> dict:
    bucket_counts = defaultdict(lambda: {"correct": 0, "total": 0, "fails": []})

    for d in entries:
        N = d.get("N", 0)
        sph = d.get("sphericity", 0.0) or 0.0
        observed = set(d.get("harmonics", []) or [])
        name = d.get("name", "?")
        eid = d.get("id", -1)

        if N <= 6:
            bucket = "CN<=6"
        else:
            bucket = "CN>=7_high_sph" if sph >= thresh else "CN>=7_low_sph"

        predicted = predict_v12_5(N, sph, thresh)

        if bucket == "CN<=6":
            ok = is_match_le6(predicted, observed)
        elif bucket == "CN>=7_high_sph":
            ok = is_match_ge7_pred35(observed)
        else:
            ok = is_match_base_n(predicted, observed)

        bucket_counts[bucket]["total"] += 1
        if ok:
            bucket_counts[bucket]["correct"] += 1
        else:
            bucket_counts[bucket]["fails"].append({
                "id": eid, "name": name, "N": N, "sphericity": sph,
                "observed": sorted(observed),
                "predicted": sorted(predicted) if predicted else None,
            })

    out = {
        "rule": f"v12.5(sph>={thresh})",
        "threshold": thresh,
        "buckets": {},
        "overall": {"correct": 0, "total": 0, "match_rate": 0.0},
    }
    for bucket, rec in bucket_counts.items():
        rate = rec["correct"] / rec["total"] if rec["total"] else 0.0
        out["buckets"][bucket] = {
            "correct": rec["correct"],
            "total": rec["total"],
            "match_rate": rate,
            "first_5_failures": rec["fails"][:5],
            "n_failures": len(rec["fails"]),
        }
        out["overall"]["correct"] += rec["correct"]
        out["overall"]["total"] += rec["total"]
    if out["overall"]["total"]:
        out["overall"]["match_rate"] = out["overall"]["correct"] / out["overall"]["total"]

    return out


def monotonicity_check(sweep: list[dict]) -> dict:
    """Detect local maxima/minima in the sweep curve."""
    rates = [s["overall"]["match_rate"] for s in sweep]
    thresholds = [s["threshold"] for s in sweep]
    n = len(rates)
    local_max = []  # indices of strict local maxima
    for i in range(1, n - 1):
        if rates[i] > rates[i - 1] and rates[i] > rates[i + 1]:
            local_max.append({"i": i, "threshold": thresholds[i], "rate": rates[i]})
    # Check global pattern
    diffs = [rates[i + 1] - rates[i] for i in range(n - 1)]
    monotone_inc = all(d >= 0 for d in diffs)
    monotone_dec = all(d <= 0 for d in diffs)
    # Plateau detection: regions where rate is identical to neighbors
    plateaus = []
    i = 0
    while i < n:
        j = i
        while j + 1 < n and rates[j + 1] == rates[i]:
            j += 1
        if j > i:
            plateaus.append({"start_threshold": thresholds[i],
                             "end_threshold": thresholds[j],
                             "rate": rates[i],
                             "n_steps": j - i + 1})
        i = j + 1
    return {
        "local_maxima_interior": local_max,
        "monotone_increasing_over_full_range": monotone_inc,
        "monotone_decreasing_over_full_range": monotone_dec,
        "plateaus": plateaus,
        "max_rate": max(rates),
        "argmax_threshold": thresholds[rates.index(max(rates))],
        "argmax_index": rates.index(max(rates)),
        "first_threshold_at_max": thresholds[rates.index(max(rates))],
        "last_threshold_at_max": thresholds[len(rates) - 1 - rates[::-1].index(max(rates))],
    }


def main() -> None:
    with open(CATALOG) as f:
        catalog = json.load(f)

    in_scope = [d for d in catalog if d.get("dimension") in IN_SCOPE_DIMS]

    diag = {
        "catalog_total": len(catalog),
        "in_scope_total": len(in_scope),
        "dim_breakdown": dict(Counter(d.get("dimension", "?") for d in in_scope)),
        "thresholds_swept": SPHERICITY_THRESHOLDS,
        "n_thresholds": len(SPHERICITY_THRESHOLDS),
    }

    sweep = [evaluate(in_scope, t) for t in SPHERICITY_THRESHOLDS]
    mono = monotonicity_check(sweep)
    best = max(sweep, key=lambda r: r["overall"]["match_rate"])

    payload = {
        "diagnostics": diag,
        "v12_5_sweep_extended": sweep,
        "monotonicity_analysis": mono,
        "optimal_threshold": {
            "threshold": best["threshold"],
            "overall_match_rate": best["overall"]["match_rate"],
            "buckets": {k: {kk: vv for kk, vv in v.items() if kk != "first_5_failures"}
                         for k, v in best["buckets"].items()},
        },
        "comparison_with_original_at_0_95": {
            "original_optimum": 0.95,
            "original_rate": 0.8490230905861457,
            "extended_optimum": best["threshold"],
            "extended_rate": best["overall"]["match_rate"],
            "shift_in_threshold": round(best["threshold"] - 0.95, 4),
            "shift_in_rate": best["overall"]["match_rate"] - 0.8490230905861457,
        },
    }

    with open(OUT_JSON, "w") as f:
        json.dump(payload, f, indent=2, default=str)

    print("=" * 78)
    print("cipher v12.5 sphericity-split — EXTENDED tau* sweep (Re-run B 2026-05-20)")
    print("=" * 78)
    print(f"Catalog: {diag['catalog_total']} entries")
    print(f"In-scope: {diag['in_scope_total']}")
    print(f"Sweeping tau* over: [{SPHERICITY_THRESHOLDS[0]}, {SPHERICITY_THRESHOLDS[-1]}] "
          f"in 0.01 steps ({len(SPHERICITY_THRESHOLDS)} values)")
    print()
    print(f"{'tau*':>6} | {'CN<=6':>15} | {'CN>=7 hi-sph':>16} | {'CN>=7 lo-sph':>16} | {'OVERALL':>15}")
    print('-' * 78)
    for s in sweep:
        le6 = s["buckets"].get("CN<=6", {})
        hi = s["buckets"].get("CN>=7_high_sph", {})
        lo = s["buckets"].get("CN>=7_low_sph", {})
        ov = s["overall"]
        def fmt(b):
            if not b or not b.get("total"):
                return "        -"
            return f"{b['correct']:3d}/{b['total']:3d}={b['match_rate']*100:4.1f}%"
        print(f"{s['threshold']:>6.2f} | {fmt(le6):>15} | {fmt(hi):>16} | "
              f"{fmt(lo):>16} | {ov['correct']:3d}/{ov['total']:3d}={ov['match_rate']*100:4.1f}%")
    print()
    print("--- Monotonicity analysis ---")
    print(f"  monotone increasing across full grid? {mono['monotone_increasing_over_full_range']}")
    print(f"  monotone decreasing across full grid? {mono['monotone_decreasing_over_full_range']}")
    print(f"  interior local maxima: {len(mono['local_maxima_interior'])}")
    for lm in mono['local_maxima_interior']:
        print(f"    tau*={lm['threshold']:.2f}  rate={lm['rate']:.4f}")
    print(f"  plateaus: {len(mono['plateaus'])}")
    for p in mono['plateaus']:
        print(f"    tau* in [{p['start_threshold']:.2f}, {p['end_threshold']:.2f}]  "
              f"rate={p['rate']:.4f}  ({p['n_steps']} consecutive thresholds)")
    print(f"  argmax tau*: {mono['argmax_threshold']:.2f}  rate={mono['max_rate']:.4f}")
    print(f"  first tau* at max: {mono['first_threshold_at_max']:.2f}")
    print(f"  last tau*  at max: {mono['last_threshold_at_max']:.2f}")
    print()
    print(f"--- Comparison with original 0.95 ---")
    print(f"  shift_in_threshold: {payload['comparison_with_original_at_0_95']['shift_in_threshold']:+.4f}")
    print(f"  shift_in_rate:      {payload['comparison_with_original_at_0_95']['shift_in_rate']:+.4f}")
    print()
    print(f"Wrote: {OUT_JSON}")


if __name__ == "__main__":
    main()
