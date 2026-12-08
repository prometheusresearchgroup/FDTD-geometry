#!/usr/bin/env python3
"""cipher_v12_5_full_cohort_validation.py — extend pilot validation to a full cohort.

The pilot script (cipher_v12_5_pilot_validation.py) validated v12.5 against
10 hand-picked shape ids from fdtd_results_t13_pilot/.  Pilot result was 80%
(8/10) on the catalog axis, confirming doc 51's 84.9% training accuracy was
not overfit at small N.

This script extends the same rule to the FULL set of ids present in a results
directory (default: fdtd_results_t13_full / ids 300..599 = the BOX-2 second-half
sweep).  Output is comparable to the pilot summary plus:
  - per-bucket (CN<=6 / CN>=7_hi_sph / CN>=7_lo_sph) match rates
  - new-miss list (predicted vs catalog mismatches) for v13 gap inventory
  - per-topology match rates (does cipher fail on specific shape families?)

Cipher v12.5 rule (predict_v12_5, unchanged from pilot):
    N <= 6                     -> predict {2, 3}
    N >= 7 and sph >= tau*=0.95 -> predict {3, 5}
    N >= 7 and sph <  tau*      -> predict {largest factor in {2,3,5,7,11,13} dividing N}

Match criteria (also unchanged):
    CN<=6        : observed.issubset(predicted) and observed nonempty
    CN>=7_hi_sph : {3,5}.issubset(observed)
    CN>=7_lo_sph : predicted nonempty and predicted.issubset(observed)
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("/root/rhetroiluso")
DEFAULT_DIR = ROOT / "project_prometheus/research_data_raw/cipher_v12/fdtd_results_t13_full"
DEFAULT_CATALOG = ROOT / "websites/prometheusresearch.tech/geometric-library/data/master.json"
DEFAULT_OUT = ROOT / "prometheus_research_group/geometric_wave_compute/analyses/cipher_v12_5_full_cohort"

SPHERICITY_THRESHOLD = 0.95
BASE_FACTORS = [13, 11, 7, 5, 3, 2]
KNACCI_HARMONIC_GUESS = {2: {2, 3}, 3: {3}, 5: {3, 5}, 8: {2}}
DRIVE_K = {0: 2, 1: 3, 2: 5, 3: 8}

FP_RE = re.compile(r"^derived_fingerprint_(\d{4})_d(\d)_dc(\d{2})\.json$")


def predict_v12_5(N: int, sphericity: float, thresh: float = SPHERICITY_THRESHOLD) -> set[int]:
    if N <= 6:
        return {2, 3}
    if sphericity >= thresh:
        return {3, 5}
    for f in BASE_FACTORS:
        if N % f == 0:
            return {f}
    return set()


def bucket_of(N: int, sphericity: float, thresh: float = SPHERICITY_THRESHOLD) -> str:
    if N <= 6:
        return "CN<=6"
    if sphericity >= thresh:
        return "CN>=7_hi_sph"
    return "CN>=7_lo_sph"


def match_for_bucket(bucket: str, predicted: set[int], observed: set[int]) -> bool:
    if bucket == "CN<=6":
        return bool(observed) and observed.issubset(predicted)
    if bucket == "CN>=7_hi_sph":
        return {3, 5}.issubset(observed)
    return bool(predicted) and predicted.issubset(observed)


def empirical_drive_resonance(rows: list[dict]) -> tuple[int | None, dict]:
    by_drive_S0 = defaultdict(list)
    by_drive_mag2 = defaultdict(list)
    for d in rows:
        di = d.get("drive_idx")
        if di not in DRIVE_K:
            continue
        K = DRIVE_K[di]
        s0 = float(d.get("stokes_summary", {}).get("S0_total", 0.0) or 0.0)
        by_drive_S0[K].append(s0)
        p = d.get("peaks_top5", [])
        if len(p) >= 2:
            m1 = max(float(p[0].get("magnitude", 0.0)), 1e-12)
            by_drive_mag2[K].append(float(p[1].get("magnitude", 0.0)) / m1)
    if not by_drive_S0:
        return None, {}
    mean_S0 = {K: float(sum(v) / len(v)) for K, v in by_drive_S0.items()}
    mean_mag2 = {K: float(sum(v) / len(v)) for K, v in by_drive_mag2.items() if v}
    best_K = max(mean_S0, key=mean_S0.get)
    return best_K, {"mean_S0_per_K": mean_S0, "mean_mag2over1_per_K": mean_mag2}


def empirical_mag_profile(rows: list[dict], mag_threshold: float = 0.01) -> set[int]:
    base_factors = {2, 3, 5, 7, 11, 13}
    sums = [0.0] * 5
    counts = 0
    for d in rows:
        if d.get("drive_idx") != 0:
            continue
        p = d.get("peaks_top5", [])
        if len(p) < 5:
            continue
        m1 = max(float(p[0].get("magnitude", 0.0)), 1e-12)
        for i in range(5):
            sums[i] += float(p[i].get("magnitude", 0.0)) / m1
        counts += 1
    if counts == 0:
        return set()
    means = [s / counts for s in sums]
    observed = set()
    for i in range(1, 5):
        if means[i] >= mag_threshold:
            mult = i + 1
            if mult in base_factors:
                observed.add(mult)
            elif mult == 4:
                observed.add(2)
    return observed


def parse_range(spec: str) -> set[int]:
    if ".." in spec:
        a, b = spec.split("..", 1)
        return set(range(int(a), int(b) + 1))
    return {int(x) for x in spec.split(",")}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", default=str(DEFAULT_DIR), help="results directory")
    ap.add_argument("--ids", default="300..599", help="id range lo..hi or csv list")
    ap.add_argument("--catalog", default=str(DEFAULT_CATALOG), help="master.json path")
    ap.add_argument("--out", default=str(DEFAULT_OUT), help="output directory")
    ap.add_argument("--threshold", type=float, default=SPHERICITY_THRESHOLD,
                    help="sphericity threshold (default 0.95)")
    args = ap.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    log = []
    def L(msg: str) -> None:
        print(msg)
        log.append(msg)

    id_set = parse_range(args.ids)
    L(f"cipher v12.5 sphericity-split — full cohort validation")
    L(f"  results dir: {args.dir}")
    L(f"  ids       : {min(id_set)}..{max(id_set)} (n={len(id_set)})")
    L(f"  catalog   : {args.catalog}")
    L(f"  threshold : {args.threshold}")
    L(f"  out       : {out_dir}")

    # Load catalog
    catalog_data = json.load(open(args.catalog))
    catalog = {d["id"]: d for d in catalog_data if isinstance(d, dict) and "id" in d}
    L(f"  catalog loaded: {len(catalog)} entries")

    # Load fingerprints from dir, filter to id_set
    fp_files_by_id = defaultdict(list)
    fp_dir = Path(args.dir)
    with os.scandir(fp_dir) as it:
        for entry in it:
            m = FP_RE.match(entry.name)
            if not m:
                continue
            sid = int(m.group(1))
            if sid in id_set:
                fp_files_by_id[sid].append(entry.path)
    L(f"  fingerprint ids with files: {len(fp_files_by_id)}")

    # Build per-shape rows
    by_id = defaultdict(list)
    n_loaded = 0
    for sid, paths in fp_files_by_id.items():
        for p in paths:
            try:
                by_id[sid].append(json.load(open(p)))
                n_loaded += 1
            except Exception:
                pass
    L(f"  fingerprint files loaded: {n_loaded} (skipped {sum(len(v) for v in fp_files_by_id.values()) - n_loaded})")

    per_shape = []
    catalog_missing = []
    for sid in sorted(id_set):
        cat = catalog.get(sid)
        if cat is None:
            catalog_missing.append(sid)
            continue
        try:
            N = int(cat.get("N", 0))
            sph = float(cat.get("sphericity", 0.0))
        except (TypeError, ValueError):
            catalog_missing.append(sid)
            continue
        cat_harm = set(cat.get("harmonics") or [])
        bucket = bucket_of(N, sph, args.threshold)
        predicted = predict_v12_5(N, sph, args.threshold)
        ok_catalog = match_for_bucket(bucket, predicted, cat_harm)

        rows = by_id.get(sid, [])
        if rows:
            best_K, K_diag = empirical_drive_resonance(rows)
            pilot_res_obs = KNACCI_HARMONIC_GUESS.get(best_K, set()) if best_K is not None else set()
            pilot_mag_obs = empirical_mag_profile(rows)
            ok_res = match_for_bucket(bucket, predicted, pilot_res_obs) if pilot_res_obs else None
            ok_mag = match_for_bucket(bucket, predicted, pilot_mag_obs) if pilot_mag_obs else None
        else:
            best_K = None
            K_diag = {}
            pilot_res_obs = set()
            pilot_mag_obs = set()
            ok_res = None
            ok_mag = None

        per_shape.append({
            "id": sid,
            "name": cat.get("name"),
            "topology": cat.get("topology"),
            "family": cat.get("family"),
            "N": N,
            "sphericity": sph,
            "dimension": cat.get("dimension"),
            "catalog_harmonics": sorted(cat_harm),
            "v12_5_predicted": sorted(predicted),
            "v12_5_bucket": bucket,
            "match_vs_catalog": bool(ok_catalog),
            "pilot_present": bool(rows),
            "pilot_n_configs": len(rows),
            "empirical_drive_K_best": best_K,
            "empirical_drive_K_diag": K_diag,
            "pilot_resonance_observed": sorted(pilot_res_obs),
            "pilot_mag_observed": sorted(pilot_mag_obs),
            "match_vs_pilot_resonance": ok_res,
            "match_vs_pilot_magprofile": ok_mag,
        })

    # Aggregate
    n_total = len(per_shape)
    n_with_pilot = sum(1 for r in per_shape if r["pilot_present"])

    def rate(rs):
        rs = [r for r in rs if r is not None]
        return (sum(rs) / len(rs)) if rs else None

    rate_cat = rate([r["match_vs_catalog"] for r in per_shape])
    rate_res = rate([r["match_vs_pilot_resonance"] for r in per_shape if r["pilot_present"]])
    rate_mag = rate([r["match_vs_pilot_magprofile"] for r in per_shape if r["pilot_present"]])

    # Per-bucket
    by_bucket = defaultdict(list)
    for r in per_shape:
        by_bucket[r["v12_5_bucket"]].append(r)

    bucket_summary = {}
    for b, rs in by_bucket.items():
        bucket_summary[b] = {
            "n": len(rs),
            "match_vs_catalog": rate([r["match_vs_catalog"] for r in rs]),
            "match_vs_pilot_resonance": rate(
                [r["match_vs_pilot_resonance"] for r in rs if r["pilot_present"]]),
            "match_vs_pilot_magprofile": rate(
                [r["match_vs_pilot_magprofile"] for r in rs if r["pilot_present"]]),
            "n_with_pilot": sum(1 for r in rs if r["pilot_present"]),
        }

    # Per-topology
    by_top = defaultdict(list)
    for r in per_shape:
        by_top[r["topology"] or "?"].append(r)
    topology_summary = []
    for top, rs in by_top.items():
        topology_summary.append({
            "topology": top,
            "n": len(rs),
            "match_vs_catalog": rate([r["match_vs_catalog"] for r in rs]),
            "n_with_pilot": sum(1 for r in rs if r["pilot_present"]),
            "match_vs_pilot_resonance": rate(
                [r["match_vs_pilot_resonance"] for r in rs if r["pilot_present"]]),
        })
    topology_summary.sort(key=lambda x: -x["n"])

    # New misses (catalog-axis): id, name, predicted, catalog_harmonics, bucket
    catalog_misses = [{
        "id": r["id"], "name": r["name"], "topology": r["topology"],
        "N": r["N"], "sphericity": r["sphericity"], "bucket": r["v12_5_bucket"],
        "predicted": r["v12_5_predicted"],
        "catalog_harmonics": r["catalog_harmonics"],
    } for r in per_shape if not r["match_vs_catalog"]]

    def verdict(r):
        if r is None: return "INSUFFICIENT_DATA"
        if r >= 0.80: return "VALIDATED"
        if r < 0.70: return "OVERFIT"
        return "INTERMEDIATE"

    L("")
    L(f"  ===== AGGREGATE (n_total={n_total}, n_with_pilot={n_with_pilot}, "
      f"catalog_missing={len(catalog_missing)}) =====")
    L(f"  match vs catalog harmonics    : "
      f"{rate_cat:.1%} ({sum(1 for r in per_shape if r['match_vs_catalog'])}/{n_total}) -> {verdict(rate_cat)}")
    if rate_res is not None:
        n_hit = sum(1 for r in per_shape if r["match_vs_pilot_resonance"])
        L(f"  match vs pilot drive-resonance: "
          f"{rate_res:.1%} ({n_hit}/{n_with_pilot}) -> {verdict(rate_res)}")
    if rate_mag is not None:
        n_hit = sum(1 for r in per_shape if r["match_vs_pilot_magprofile"])
        L(f"  match vs pilot mag-profile    : "
          f"{rate_mag:.1%} ({n_hit}/{n_with_pilot}) -> {verdict(rate_mag)}")
    L("")
    L(f"  per-bucket catalog match:")
    for b, s in bucket_summary.items():
        cr = s["match_vs_catalog"]
        L(f"    {b:<14} n={s['n']:>3}  catalog={('%.1f%%' % (cr*100)) if cr is not None else 'n/a':<7}  "
          f"pilot_res(n={s['n_with_pilot']})="
          f"{('%.1f%%' % (s['match_vs_pilot_resonance']*100)) if s['match_vs_pilot_resonance'] is not None else 'n/a'}")
    L("")
    L(f"  per-topology catalog match (top 12 by n):")
    for t in topology_summary[:12]:
        cr = t["match_vs_catalog"]
        L(f"    {str(t['topology'])[:32]:<32} n={t['n']:>3}  "
          f"catalog={('%.1f%%' % (cr*100)) if cr is not None else 'n/a':<7}  "
          f"with_pilot={t['n_with_pilot']:>3}")
    L("")
    L(f"  catalog-axis misses: {len(catalog_misses)} of {n_total}")
    L(f"  (first 20:)")
    for m in catalog_misses[:20]:
        L(f"    id={m['id']:>3} {str(m['name'])[:30]:<30} N={m['N']:>2} sph={m['sphericity']:.2f} "
          f"bucket={m['bucket']:<14} pred={m['predicted']} cat={m['catalog_harmonics']}")
    if catalog_missing:
        L("")
        L(f"  ids requested but not in catalog: {len(catalog_missing)} -> {catalog_missing[:20]}")

    summary = {
        "analysis_date": "2026-05-18",
        "task": "Cipher v12.5 full cohort validation",
        "results_dir": str(fp_dir),
        "id_range_requested": f"{min(id_set)}..{max(id_set)} (n={len(id_set)})",
        "catalog": str(args.catalog),
        "sphericity_threshold": args.threshold,
        "n_total_in_range": n_total,
        "n_with_fdtd_pilot_data": n_with_pilot,
        "n_catalog_missing": len(catalog_missing),
        "catalog_missing_ids": catalog_missing,
        "match_rate_vs_catalog_harmonics": rate_cat,
        "match_rate_vs_pilot_drive_resonance": rate_res,
        "match_rate_vs_pilot_mag_profile": rate_mag,
        "verdict_vs_catalog": verdict(rate_cat),
        "verdict_vs_pilot_resonance": verdict(rate_res),
        "verdict_vs_pilot_mag_profile": verdict(rate_mag),
        "doc_51_training_overall": 0.849,
        "doc_51_training_CN_ge_7": 0.713,
        "pilot_10shape_validation_vs_catalog": 0.80,
        "per_bucket": bucket_summary,
        "per_topology_top12": topology_summary[:12],
        "catalog_misses": catalog_misses,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2, default=str))
    (out_dir / "per_shape.json").write_text(json.dumps(per_shape, indent=2, default=str))
    (out_dir / "catalog_misses.json").write_text(json.dumps(catalog_misses, indent=2, default=str))
    (out_dir / "run.log").write_text("\n".join(log))
    print(f"\nDONE -> {out_dir}/summary.json")


if __name__ == "__main__":
    main()
