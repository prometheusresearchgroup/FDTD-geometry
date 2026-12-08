#!/usr/bin/env python3
"""
cipher_v12_5_sphericity_split.py

Re-fits the cipher v12 CN->band rule with a sphericity axis added, on the full
619-shape master.json catalog. Compares match-rate per bucket against the
single-axis v12 rule.

Read-only analysis. No FDTD compute. No catalog mutation.

Rules under test
----------------
v12 (single-axis, baseline):
    CN <= 6 -> harmonics in {{2}, {3}, {2,3}}
    CN >= 7 -> harmonics superset of {3, 5}

v12.5 (sphericity-split, proposed):
    CN <= 6 -> unchanged
    CN >= 7 AND sphericity >= THRESH -> {3, 5}
    CN >= 7 AND sphericity <  THRESH -> base-N rule:
        largest factor of N in {2,3,5,7,11,13}, expressed as a singleton harmonic set.

Match criterion (per spec): predicted == observed  OR  predicted ⊆ observed.
Both treated as sets.

CN proxied by `N` (vertex count) restricted to 1D / 2D / 3D / 2D-3D / fundamental
entries (to align with the audit doc 48 scope of 537 = 277+260 total in-rule shapes).

Sphericity threshold sweep: {0.70, 0.75, 0.80, 0.85, 0.90, 0.95}.

Outputs
-------
- per-bucket match-rate tables for v12 and v12.5
- threshold sweep table
- JSON dump to analyses/cipher_v12_5_results.json

Sources:
  - /root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json
  - finding doc 48 (compatibility surface audit)
  - cross_project_analyses/619_shape_data_questions_2026-05-11.md (Q6)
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
OUT_JSON = os.path.join(OUT_DIR, "cipher_v12_5_results.json")

os.makedirs(OUT_DIR, exist_ok=True)

# ---------- scope ----------
# Audit doc 48 / Q6 used "1D/2D/3D restricted" but reports 537 entries.
# Empirical scope reproduction: include 1D, 2D, 3D, 2D-3D, 3D-4D, fundamental
# and exclude pure 4D — covers 537 of 619 (matches Q6's 277 + 260 = 537).
IN_SCOPE_DIMS = {"1D", "2D", "3D", "2D-3D", "3D-4D", "fundamental"}

# Sphericity thresholds to sweep
SPHERICITY_THRESHOLDS = [0.70, 0.75, 0.80, 0.85, 0.90, 0.95]

# Allowed base-N harmonic factors (largest wins)
BASE_FACTORS = [13, 11, 7, 5, 3, 2]  # descending; first hit = "largest in set"


# ---------- prediction rules ----------
def predict_v12(N: int, sphericity: float) -> set[int] | None:
    """Cipher v12 single-axis rule. Returns predicted harmonic set, or None."""
    if N <= 6:
        # rule predicts membership in {{2}, {3}, {2,3}} — under the
        # "predicted ⊆ observed OR predicted == observed" match criterion the
        # safest single-set prediction is {2,3}: any observed set in {{2},{3},{2,3}}
        # would satisfy equality-or-subset only when predicted = observed.
        # Per Q6 method, treat the rule as: "observed harmonics is a subset of {2,3}".
        # We therefore return {2,3} and use a relaxed match: predicted is the
        # *allowed superset*, and we check observed ⊆ predicted (membership rule).
        return {2, 3}
    # CN >= 7 -> superset of {3,5}
    return {3, 5}


def predict_v12_5(N: int, sphericity: float, thresh: float) -> set[int] | None:
    """v12.5 sphericity-split rule."""
    if N <= 6:
        return {2, 3}  # same allowed-superset semantics as v12
    if sphericity >= thresh:
        return {3, 5}
    # low sphericity, high CN -> base-N largest-factor rule
    for f in BASE_FACTORS:
        if N % f == 0:
            return {f}
    return None  # no factor in {2,3,5,7,11,13} divides N -> unmatchable


# ---------- match criterion ----------
def is_match_le6(predicted: set[int], observed: set[int]) -> bool:
    """For CN<=6 bucket: observed must be a subset of the allowed set."""
    # rule says harmonics ∈ {{2}, {3}, {2,3}}, so observed ⊆ {2,3}
    return observed.issubset(predicted) and len(observed) >= 1


def is_match_ge7_pred35(observed: set[int]) -> bool:
    """For CN>=7 high-sphericity bucket: observed must be superset of {3,5}."""
    return {3, 5}.issubset(observed)


def is_match_base_n(predicted: set[int], observed: set[int]) -> bool:
    """For CN>=7 low-sphericity bucket: predicted (singleton) must equal or
    be subset of observed."""
    if predicted is None:
        return False
    return predicted.issubset(observed)


# ---------- evaluate one rule on the catalog ----------
def evaluate(entries: list[dict], thresh_for_v125: float | None) -> dict:
    """Evaluate either v12 (thresh=None) or v12.5 (thresh given) on entries."""
    rule_label = "v12" if thresh_for_v125 is None else f"v12.5(sph>={thresh_for_v125})"

    bucket_counts = defaultdict(lambda: {"correct": 0, "total": 0, "fails": []})

    for d in entries:
        N = d.get("N", 0)
        sph = d.get("sphericity", 0.0) or 0.0
        observed = set(d.get("harmonics", []) or [])
        name = d.get("name", "?")
        eid = d.get("id", -1)

        # bucket assignment
        if N <= 6:
            bucket = "CN<=6"
        else:
            if thresh_for_v125 is None:
                bucket = "CN>=7"  # v12 single bucket
            else:
                bucket = "CN>=7_high_sph" if sph >= thresh_for_v125 else "CN>=7_low_sph"

        # predict and match
        if thresh_for_v125 is None:
            predicted = predict_v12(N, sph)
        else:
            predicted = predict_v12_5(N, sph, thresh_for_v125)

        if bucket == "CN<=6":
            ok = is_match_le6(predicted, observed)
        elif bucket == "CN>=7":
            # v12 single-axis
            ok = is_match_ge7_pred35(observed)
        elif bucket == "CN>=7_high_sph":
            ok = is_match_ge7_pred35(observed)
        else:  # CN>=7_low_sph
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

    # tally
    out = {
        "rule": rule_label,
        "threshold": thresh_for_v125,
        "buckets": {},
        "overall": {"correct": 0, "total": 0, "match_rate": 0.0},
    }
    for bucket, rec in bucket_counts.items():
        rate = rec["correct"] / rec["total"] if rec["total"] else 0.0
        out["buckets"][bucket] = {
            "correct": rec["correct"],
            "total": rec["total"],
            "match_rate": rate,
            "first_10_failures": rec["fails"][:10],
            "n_failures": len(rec["fails"]),
        }
        out["overall"]["correct"] += rec["correct"]
        out["overall"]["total"] += rec["total"]
    if out["overall"]["total"]:
        out["overall"]["match_rate"] = out["overall"]["correct"] / out["overall"]["total"]

    return out


# ---------- main ----------
def main() -> None:
    with open(CATALOG) as f:
        catalog = json.load(f)

    in_scope = [d for d in catalog if d.get("dimension") in IN_SCOPE_DIMS]

    # Catalog-level diagnostics
    diag = {
        "catalog_total": len(catalog),
        "in_scope_total": len(in_scope),
        "dim_breakdown": dict(Counter(d.get("dimension", "?") for d in in_scope)),
        "unique_N": sorted(set(d.get("N", 0) for d in in_scope)),
        "unique_harmonic_sets": sorted(
            {tuple(sorted(d.get("harmonics", []) or [])) for d in in_scope}
        ),
    }

    # v12 baseline
    v12_result = evaluate(in_scope, thresh_for_v125=None)

    # v12.5 sweep
    sweep = []
    for t in SPHERICITY_THRESHOLDS:
        sweep.append(evaluate(in_scope, thresh_for_v125=t))

    # find optimal threshold (max overall match rate)
    best = max(sweep, key=lambda r: r["overall"]["match_rate"])

    # write
    payload = {
        "diagnostics": diag,
        "v12_baseline": v12_result,
        "v12_5_sweep": sweep,
        "optimal_threshold": {
            "threshold": best["threshold"],
            "overall_match_rate": best["overall"]["match_rate"],
            "buckets": {k: {kk: vv for kk, vv in v.items() if kk != "first_10_failures"}
                         for k, v in best["buckets"].items()},
        },
        "lift_summary": {
            "v12_overall": v12_result["overall"],
            "v12.5_best_overall": best["overall"],
            "absolute_lift": best["overall"]["match_rate"] - v12_result["overall"]["match_rate"],
            "v12_ge7_match_rate": v12_result["buckets"].get("CN>=7", {}).get("match_rate"),
            "v12.5_best_ge7_combined_match_rate": (
                (best["buckets"].get("CN>=7_high_sph", {}).get("correct", 0)
                 + best["buckets"].get("CN>=7_low_sph", {}).get("correct", 0))
                / max(1, best["buckets"].get("CN>=7_high_sph", {}).get("total", 0)
                         + best["buckets"].get("CN>=7_low_sph", {}).get("total", 0))
            ),
        },
    }

    with open(OUT_JSON, "w") as f:
        json.dump(payload, f, indent=2, default=str)

    # console report
    print("=" * 70)
    print("cipher v12.5 sphericity-split — match-rate analysis")
    print("=" * 70)
    print(f"Catalog: {diag['catalog_total']} entries")
    print(f"In-scope (dims {sorted(IN_SCOPE_DIMS)}): {diag['in_scope_total']}")
    print(f"Dim breakdown: {diag['dim_breakdown']}")
    print()
    print("--- v12 baseline (single-axis) ---")
    for b, r in v12_result["buckets"].items():
        print(f"  {b:20s}: {r['correct']:4d} / {r['total']:4d} = {r['match_rate']*100:5.1f}%")
    print(f"  {'OVERALL':20s}: {v12_result['overall']['correct']:4d} / "
          f"{v12_result['overall']['total']:4d} = "
          f"{v12_result['overall']['match_rate']*100:5.1f}%")
    print()
    print("--- v12.5 sphericity-split sweep ---")
    print(f"{'threshold':>10s} | {'CN<=6':>11s} | {'CN>=7 hi-sph':>14s} | "
          f"{'CN>=7 lo-sph':>14s} | {'OVERALL':>11s}")
    for r in sweep:
        t = r["threshold"]
        le6 = r["buckets"].get("CN<=6", {})
        hi = r["buckets"].get("CN>=7_high_sph", {})
        lo = r["buckets"].get("CN>=7_low_sph", {})
        ov = r["overall"]
        def fmt(b):
            if not b or not b.get("total"):
                return "        -"
            return f"{b['correct']:3d}/{b['total']:3d}={b['match_rate']*100:4.1f}%"
        print(f"{t:>10.2f} | {fmt(le6):>11s} | {fmt(hi):>14s} | "
              f"{fmt(lo):>14s} | {ov['correct']:3d}/{ov['total']:3d}={ov['match_rate']*100:4.1f}%")
    print()
    print(f"Optimal threshold: {best['threshold']}  "
          f"overall {best['overall']['match_rate']*100:.1f}%")
    print()
    print(f"Wrote: {OUT_JSON}")


if __name__ == "__main__":
    main()
