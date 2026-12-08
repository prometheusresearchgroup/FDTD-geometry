#!/usr/bin/env python3
"""cipher_v12_5_pilot_validation.py — Analysis 2 of the 2026-05-15 task.

Validate the cipher v12.5 CN+sphericity rule (finding doc 51) against fresh
T-13 pilot data.  Doc 51 reported 84.9% overall on training (619-shape catalog)
and 71.3% on the CN>=7 cohort (missed the 80% target).  Question: does the
rule generalize to the 10-shape pilot set, or was it overfit?

Method:
  1. For each pilot shape id (3,6,8,11,16,17,18,414,468,584) look up
     (N, sphericity, harmonics_catalog) in master.json.
  2. Apply cipher v12.5 with the optimal threshold tau* = 0.95 (per doc 51).
  3. Define EMPIRICAL dim-band from pilot fingerprints:
        - catalog_truth: master.json `harmonics` field (training-set truth)
        - pilot_drive_resonance: K-nacci drive context with highest mean S0
          (max-coupling drive), mapped to a harmonic-set guess
            K=2 -> {2,3}, K=3 -> {3}, K=5 -> {3,5}, K=8 -> {2}.
          This is a coarse derivation; documented as such.
        - pilot_mag_profile: ratio-aware: the harmonics whose normalized
          peak magnitude (mag_i / mag_1, averaged over decoh, K=2 drive)
          exceeds a threshold 0.05.  Peak i sits at integer-multiple of
          drive freq; we encode those multiples (2,3,4,5) and intersect
          with the {2,3,5,7,11,13} base set.
  4. Per shape, three confusion-matrix lines:
        predicted (v12.5) vs catalog-truth     (the doc 51 reproducibility check)
        predicted (v12.5) vs pilot drive-resonance
        predicted (v12.5) vs pilot mag-profile
  5. Verdict:
        validate if pilot match >= 80% (doc 51's training accuracy threshold)
        overfit  if pilot match  < 70%
        intermediate if 70% <= match < 80%

Outputs:
  - analyses/cipher_v12_5_pilot/summary.json
  - analyses/cipher_v12_5_pilot/per_shape.json
  - analyses/cipher_v12_5_pilot/confusion.json
  - analyses/cipher_v12_5_pilot/run.log
"""
from __future__ import annotations

import glob
import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path("/root/rhetroiluso")
PILOT_DIR = ROOT / "project_prometheus/research_data_raw/cipher_v12/fdtd_results_t13_pilot"
CATALOG_FILE = ROOT / "websites/prometheusresearch.tech/geometric-library/data/master.json"
DOC51_RESULTS = ROOT / "prometheus_research_group/geometric_wave_compute/analyses/cipher_v12_5_results.json"
OUT_DIR = ROOT / "prometheus_research_group/geometric_wave_compute/analyses/cipher_v12_5_pilot"

# v12.5 rule parameters (per doc 51 optimal)
SPHERICITY_THRESHOLD = 0.95
BASE_FACTORS = [13, 11, 7, 5, 3, 2]   # largest factor in {2,3,5,7,11,13}
KNACCI_HARMONIC_GUESS = {2: {2, 3}, 3: {3}, 5: {3, 5}, 8: {2}}
DRIVE_K = {0: 2, 1: 3, 2: 5, 3: 8}


def predict_v12_5(N: int, sphericity: float, thresh: float = SPHERICITY_THRESHOLD) -> set[int]:
    """Cipher v12.5 sphericity-split rule.  Returns predicted harmonic set."""
    if N <= 6:
        return {2, 3}
    if sphericity >= thresh:
        return {3, 5}
    for f in BASE_FACTORS:
        if N % f == 0:
            return {f}
    return set()


def match_le6(predicted: set[int], observed: set[int]) -> bool:
    return observed.issubset(predicted) and len(observed) >= 1


def match_ge7_hi_sph(observed: set[int]) -> bool:
    return {3, 5}.issubset(observed)


def match_base_n(predicted: set[int], observed: set[int]) -> bool:
    return bool(predicted) and predicted.issubset(observed)


def match_v12_5(N: int, sph: float, observed: set[int]) -> tuple[bool, str]:
    """Single match check across all three buckets."""
    predicted = predict_v12_5(N, sph)
    if N <= 6:
        return match_le6(predicted, observed), "CN<=6"
    if sph >= SPHERICITY_THRESHOLD:
        return match_ge7_hi_sph(observed), "CN>=7_hi_sph"
    return match_base_n(predicted, observed), "CN>=7_lo_sph"


def empirical_drive_resonance(rows: list[dict]) -> tuple[int, dict]:
    """Find the K-nacci drive with highest mean S0_total (max coupling) for one shape.
    Returns (best_K, diagnostics)."""
    by_drive_S0 = defaultdict(list)
    by_drive_mag2 = defaultdict(list)
    for d in rows:
        K = DRIVE_K[d["drive_idx"]]
        s0 = float(d["stokes_summary"]["S0_total"])
        by_drive_S0[K].append(s0)
        p = d.get("peaks_top5", [])
        if len(p) >= 2:
            m1 = max(p[0]["magnitude"], 1e-12)
            by_drive_mag2[K].append(p[1]["magnitude"] / m1)
    if not by_drive_S0:
        return 2, {}
    mean_S0 = {K: float(np.mean(v)) for K, v in by_drive_S0.items()}
    mean_mag2 = {K: float(np.mean(v)) for K, v in by_drive_mag2.items()}
    best_K = max(mean_S0, key=mean_S0.get)
    return best_K, {"mean_S0_per_K": mean_S0, "mean_mag2over1_per_K": mean_mag2}


def empirical_mag_profile(rows: list[dict], mag_threshold: float = 0.01) -> set[int]:
    """For drive=K=2 (baseline; minimal drive contamination of magnitudes),
    return the set of harmonic peak-multiples (2..5) whose mean mag_i/mag_1
    >= threshold, then intersect with {2,3,5,7,11,13}.

    LIMITATION (documented in finding 61): pilot peaks are DRIVE harmonics
    (peak_i sits at f_drive * (i+1)), not cavity eigenmodes.  The geometric
    signal lives in the magnitude PROFILE rather than the peak positions
    themselves.  A peak at 3x f_drive does not mean the cavity has a 3-fold
    harmonic; it means the driven mode's 3rd harmonic was excited.  We
    encode the multiplier-set ANYWAY as a coarse proxy.  The decisive
    validation is `match_vs_catalog`, not this derived signal."""
    # peaks at freq multiples ~ {1, 2, 3, 4, 5} of f_drive.
    # Peak index 0 = "1x drive" (fundamental); peaks 1..4 = "2x..5x".
    base_factors = {2, 3, 5, 7, 11, 13}
    sums = [0.0] * 5
    counts = 0
    for d in rows:
        if d.get("drive_idx") != 0:  # K=2 drive only
            continue
        p = d.get("peaks_top5", [])
        if len(p) < 5:
            continue
        m1 = max(p[0]["magnitude"], 1e-12)
        for i in range(5):
            sums[i] += p[i]["magnitude"] / m1
        counts += 1
    if counts == 0:
        return set()
    means = [s / counts for s in sums]
    # interpret peak-index -> harmonic multiple: peak 0=1x, 1=2x, 2=3x, 3=4x, 4=5x.
    observed = set()
    for i in range(1, 5):
        if means[i] >= mag_threshold:
            mult = i + 1  # peak index -> harmonic-multiple
            if mult in base_factors:
                observed.add(mult)
            # 4x is not in {2,3,5,7,11,13}; 4=2*2 -> add 2 if present.
            elif mult == 4:
                observed.add(2)
    return observed


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    log_lines = []
    def L(msg: str) -> None:
        print(msg)
        log_lines.append(msg)

    L("cipher v12.5 sphericity-split — pilot validation (T-13)")
    L(f"  sphericity threshold tau* = {SPHERICITY_THRESHOLD} (per doc 51 optimal)")
    L(f"  PILOT_DIR = {PILOT_DIR}")
    L(f"  CATALOG   = {CATALOG_FILE}")

    # Catalog lookup
    catalog = {d["id"]: d for d in json.load(open(CATALOG_FILE))}
    L(f"  catalog loaded: {len(catalog)} entries")

    # Pilot IDs (per launch log)
    PILOT_IDS = [3, 6, 8, 11, 16, 17, 18, 414, 468, 584]
    L(f"  pilot ids (per t13_pilot.log): {PILOT_IDS}")

    # Load all pilot fingerprints, group by id
    files = sorted(glob.glob(str(PILOT_DIR / "derived_fingerprint_*.json")))
    by_id = defaultdict(list)
    for f in files:
        d = json.load(open(f))
        by_id[d["id"]].append(d)
    L(f"  pilot fingerprints loaded: {len(files)} files, "
      f"{len(by_id)} unique ids: {sorted(by_id.keys())}")
    # id 468 was skipped in the pilot run (per t13_pilot.log) — non-convex builder
    skipped_ids = [i for i in PILOT_IDS if i not in by_id]
    L(f"  skipped/missing ids: {skipped_ids}")

    per_shape = []
    for sid in PILOT_IDS:
        cat = catalog.get(sid)
        if cat is None:
            L(f"  id={sid}: NOT IN CATALOG, skipping")
            continue
        N = int(cat["N"])
        sph = float(cat["sphericity"])
        catalog_harmonics = set(cat.get("harmonics", []) or [])
        predicted = predict_v12_5(N, sph)
        # bucket
        if N <= 6:
            bucket = "CN<=6"
        elif sph >= SPHERICITY_THRESHOLD:
            bucket = "CN>=7_hi_sph"
        else:
            bucket = "CN>=7_lo_sph"
        # match vs catalog
        ok_catalog, _ = match_v12_5(N, sph, catalog_harmonics)
        # pilot-derived
        rows = by_id.get(sid, [])
        if rows:
            best_K, K_diag = empirical_drive_resonance(rows)
            pilot_resonance_observed = KNACCI_HARMONIC_GUESS.get(best_K, set())
            pilot_mag_observed = empirical_mag_profile(rows)
            ok_resonance, _ = match_v12_5(N, sph, pilot_resonance_observed)
            ok_magprof, _ = match_v12_5(N, sph, pilot_mag_observed)
        else:
            best_K = None
            K_diag = {}
            pilot_resonance_observed = set()
            pilot_mag_observed = set()
            ok_resonance = None
            ok_magprof = None

        entry = {
            "id": sid,
            "name": cat.get("name"),
            "N": N,
            "sphericity": sph,
            "dimension": cat.get("dimension"),
            "catalog_harmonics": sorted(catalog_harmonics),
            "v12_5_predicted": sorted(predicted),
            "v12_5_bucket": bucket,
            "match_vs_catalog": bool(ok_catalog),
            "pilot_present": bool(rows),
            "pilot_n_configs": len(rows),
            "empirical_drive_K_best": best_K,
            "empirical_drive_K_diag": K_diag,
            "pilot_resonance_observed": sorted(pilot_resonance_observed),
            "pilot_mag_observed": sorted(pilot_mag_observed),
            "match_vs_pilot_resonance": ok_resonance,
            "match_vs_pilot_magprofile": ok_magprof,
        }
        per_shape.append(entry)
        L(f"  id={sid} {cat.get('name'):<28} N={N:>2} sph={sph:.3f} "
          f"bucket={bucket:<14} pred={sorted(predicted)} "
          f"cat={sorted(catalog_harmonics)} "
          f"pilot_K={best_K} pilot_res={sorted(pilot_resonance_observed)} "
          f"pilot_mag={sorted(pilot_mag_observed)} "
          f"vs_cat={ok_catalog} vs_res={ok_resonance} vs_mag={ok_magprof}")

    # Aggregate
    def safe_rate(rs):
        rs = [r for r in rs if r is not None]
        return (sum(rs) / len(rs)) if rs else None
    rate_catalog = safe_rate([r["match_vs_catalog"] for r in per_shape])
    rate_res = safe_rate([r["match_vs_pilot_resonance"] for r in per_shape])
    rate_mag = safe_rate([r["match_vs_pilot_magprofile"] for r in per_shape])

    # confusion: predicted-bucket vs match outcome
    confusion = defaultdict(lambda: {"vs_catalog": [0, 0], "vs_resonance": [0, 0], "vs_mag": [0, 0]})
    for r in per_shape:
        b = r["v12_5_bucket"]
        if r["match_vs_catalog"] is not None:
            confusion[b]["vs_catalog"][int(r["match_vs_catalog"])] += 1
        if r["match_vs_pilot_resonance"] is not None:
            confusion[b]["vs_resonance"][int(r["match_vs_pilot_resonance"])] += 1
        if r["match_vs_pilot_magprofile"] is not None:
            confusion[b]["vs_mag"][int(r["match_vs_pilot_magprofile"])] += 1
    confusion = {k: dict(v) for k, v in confusion.items()}

    # Verdict (per pilot resonance, the freshest signal)
    def verdict(rate: float | None) -> str:
        if rate is None:
            return "INSUFFICIENT_DATA"
        if rate >= 0.80:
            return "VALIDATED (>=80% per doc 51's training bar)"
        if rate < 0.70:
            return "OVERFIT (<70% — cipher v12.5 does not generalize)"
        return "INTERMEDIATE (70<=match<80; weakly generalizes)"

    L(f"\n  ===== AGGREGATE =====")
    L(f"  match vs catalog harmonics    : {rate_catalog:.1%} ({sum(1 for r in per_shape if r['match_vs_catalog']):d}/{len(per_shape):d})")
    if rate_res is not None:
        n_with_pilot = sum(1 for r in per_shape if r['pilot_present'])
        n_match_res = sum(1 for r in per_shape if r['match_vs_pilot_resonance'])
        L(f"  match vs pilot drive-resonance: {rate_res:.1%} ({n_match_res}/{n_with_pilot})")
    if rate_mag is not None:
        n_match_mag = sum(1 for r in per_shape if r['match_vs_pilot_magprofile'])
        L(f"  match vs pilot mag-profile    : {rate_mag:.1%} ({n_match_mag}/{n_with_pilot})")
    L(f"\n  Verdict (vs pilot resonance) : {verdict(rate_res)}")
    L(f"  Verdict (vs pilot mag-prof)  : {verdict(rate_mag)}")
    L(f"  Verdict (vs catalog)         : {verdict(rate_catalog)}")
    L(f"  Doc 51 training accuracy     : 84.9% overall, 71.3% on CN>=7 cohort")

    summary = {
        "analysis_date": "2026-05-15",
        "task": "Cipher v12.5 pilot validation on T-13 fresh fingerprints",
        "sphericity_threshold": SPHERICITY_THRESHOLD,
        "n_pilot_ids_requested": len(PILOT_IDS),
        "n_pilot_ids_with_fingerprints": sum(1 for r in per_shape if r["pilot_present"]),
        "match_rate_vs_catalog_harmonics": rate_catalog,
        "match_rate_vs_pilot_drive_resonance": rate_res,
        "match_rate_vs_pilot_mag_profile": rate_mag,
        "verdict_vs_pilot_resonance": verdict(rate_res),
        "verdict_vs_pilot_mag_profile": verdict(rate_mag),
        "verdict_vs_catalog": verdict(rate_catalog),
        "doc_51_training_overall": 0.849,
        "doc_51_training_CN_ge_7": 0.713,
        "skipped_ids": skipped_ids,
        "per_shape": per_shape,
        "confusion_by_bucket": confusion,
    }
    (OUT_DIR / "summary.json").write_text(json.dumps(summary, indent=2, default=str))
    (OUT_DIR / "per_shape.json").write_text(json.dumps(per_shape, indent=2, default=str))
    (OUT_DIR / "confusion.json").write_text(json.dumps(confusion, indent=2))
    (OUT_DIR / "run.log").write_text("\n".join(log_lines))
    print(f"\nDONE. See {OUT_DIR}/summary.json")


if __name__ == "__main__":
    main()
