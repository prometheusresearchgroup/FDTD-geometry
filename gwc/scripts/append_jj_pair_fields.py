#!/usr/bin/env python3
"""Append `heatmap_jj_pair` and `jj_pair_summary` fields to the 138 prism /
antiprism master.json entries for the geometric library.

The website proposal (08_prometheus_website_update_proposal_2026-05-14.md)
specifies the field shape. For entries whose `topology` matches a JJ-tested
shape, both fields are populated; otherwise both are set to ``null``.

Input
-----
- Master JSON (must already be backed up to
  ``master.json.bak_2026-05-14_jj_integration``).
- JJ pull DataFrame at
  ``data/2026_05_14_pull/jj_fingerprints.pkl``.
- Aggregated stats at ``data/2026_05_14_pull/analysis/{bwlock,utility}.json``.

Output
------
- Mutates master.json in-place. Adds two top-level keys per touched entry:
  ``heatmap_jj_pair`` (string path, relative to images/heatmaps/, or null)
  ``jj_pair_summary``   (object per the proposal, or null)

Idempotent: re-running with the same data overwrites the same fields.
"""
from __future__ import annotations

import json
import math
import pickle
import statistics
from collections import defaultdict
from pathlib import Path

PULL_ROOT = Path("/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/2026_05_14_pull")
PKL = PULL_ROOT / "jj_fingerprints.pkl"
BWLOCK = PULL_ROOT / "analysis" / "bwlock.json"
UTILITY = PULL_ROOT / "analysis" / "utility.json"

MASTER = Path("/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json")
BACKUP = MASTER.with_name("master.json.bak_2026-05-14_jj_integration")

# Per the website proposal — same as render script
BEST_TOPOLOGY = {
    "prism_7fold": "near_field",
    "prism_11fold": "near_field",
    "prism_13fold": "aperture",
}

CHEBYSHEV_TARGETS = {
    # 2*cos(2*pi/N) — the second-order Chebyshev attractor identified in the
    # 5-13 / 5-14 analysis. Same family used in analysis/ratios.json.
    7:  2.0 * math.cos(2.0 * math.pi / 7.0),   # 1.247
    11: 2.0 * math.cos(2.0 * math.pi / 11.0),  # 1.683
    13: 2.0 * math.cos(2.0 * math.pi / 13.0),  # 1.771
}
RATIO_TOL = 0.04   # ±4 % match band (matches analysis/ratios.json default)


def is_prism_or_antiprism(entry: dict) -> bool:
    fam = (entry.get("family") or "").lower()
    topo = (entry.get("topology") or "").lower()
    name = (entry.get("name") or "").lower()
    return ("prism" in fam) or ("prism" in topo) or ("prism" in name)


def chebyshev_attractor_fraction(records: list[dict], n_fold: int) -> float:
    """Fraction of joint top-peak pair-ratios within RATIO_TOL of 2 cos(2π/N)."""
    target = CHEBYSHEV_TARGETS.get(n_fold)
    if target is None:
        return 0.0
    hits = 0
    total = 0
    for r in records:
        peaks = sorted(r.get("joint_top_peaks") or [], key=lambda p: p["amp"], reverse=True)
        # Use top-8 peaks per config, all unordered pairs
        peaks = peaks[:8]
        freqs = [p["freq_hz"] for p in peaks if p["freq_hz"] > 0]
        for i in range(len(freqs)):
            for j in range(i + 1, len(freqs)):
                hi, lo = max(freqs[i], freqs[j]), min(freqs[i], freqs[j])
                if lo == 0:
                    continue
                ratio = hi / lo
                total += 1
                if abs(ratio - target) / target <= RATIO_TOL:
                    hits += 1
    return hits / total if total else 0.0


def modulator_q_max(records: list[dict], utility_records: dict[str, dict]) -> float | None:
    """Maximum (peak_count × entropy) across configs in this bucket.

    Uses the precomputed `modulator_q` from utility.json where available;
    falls back to recomputing from the pickle fields.
    """
    vals = []
    for r in records:
        cid = r["config_id"]
        u = utility_records.get(cid)
        if u and isinstance(u.get("modulator_q"), (int, float)):
            vals.append(u["modulator_q"])
        else:
            n = r.get("joint__peak_count_above_-30dB")
            e = r.get("joint__entropy_bits")
            if isinstance(n, (int, float)) and isinstance(e, (int, float)):
                vals.append(n * e)
    return max(vals) if vals else None


def median_n_peaks(records: list[dict]) -> int | None:
    vals = [r.get("joint__peak_count_above_-30dB") for r in records]
    vals = [v for v in vals if isinstance(v, (int, float))]
    if not vals:
        return None
    return int(round(statistics.median(vals)))


def build_summaries(data, bw_stats, utility_records):
    """One summary per (shape, topology) bucket."""
    by_bucket = defaultdict(list)
    for r in data:
        if r["shape_A"] == r["shape_B"]:
            by_bucket[(r["shape_A"], r["topology"])].append(r)

    summaries = {}
    for shape, topology in [(s, t) for s, t in BEST_TOPOLOGY.items() for _ in [None]]:
        # Re-derive the (shape, best_topo) mapping to keep this loop clean
        pass
    # Build summaries only for the (shape, best_topology) combinations we need
    for shape, topo in BEST_TOPOLOGY.items():
        recs = by_bucket.get((shape, topo), [])
        if not recs:
            continue
        bw = bw_stats.get((shape, topo))
        n_fold = int(shape.replace("prism_", "").replace("fold", ""))
        cheb = chebyshev_attractor_fraction(recs, n_fold)
        mod_q = modulator_q_max(recs, utility_records)
        summaries[(shape, topo)] = {
            "shape": shape,
            "best_coupling_topology": topo,
            "bw_lock_cv": round(bw["cv"], 4) if bw else None,
            "centroid_GHz": round(bw["mean_ghz"], 3) if bw else None,
            "n_peaks_median": median_n_peaks(recs),
            "chebyshev_attractor": round(cheb, 4),
            "modulator_q_max": round(mod_q, 2) if mod_q is not None else None,
            "source_doc": "test_jj_prism_extended_2026-05-14.md",
        }
    return summaries


def main():
    if not BACKUP.exists():
        raise SystemExit(f"Backup missing: {BACKUP}. Make it first.")

    data = pickle.load(open(PKL, "rb"))
    bw = json.load(open(BWLOCK))
    bw_stats = {(r["shape"], r["topology"]): r for r in bw if r["scope"] == "shape_topo"}
    utility_list = json.load(open(UTILITY))
    utility_records = {u["config_id"]: u for u in utility_list}

    summaries = build_summaries(data, bw_stats, utility_records)
    print("Bucket summaries:")
    for k, v in summaries.items():
        print(f"  {k}: cv={v['bw_lock_cv']} centroid={v['centroid_GHz']} "
              f"n_peaks={v['n_peaks_median']} cheb={v['chebyshev_attractor']} "
              f"mod_q={v['modulator_q_max']}")

    master = json.load(open(MASTER))

    touched = 0
    populated = 0
    null_entries = 0
    for entry in master:
        if not is_prism_or_antiprism(entry):
            continue
        topo = entry.get("topology") or ""
        if topo in BEST_TOPOLOGY:
            best_topo = BEST_TOPOLOGY[topo]
            summary = summaries.get((topo, best_topo))
            if summary is not None:
                eid = entry["id"]
                fname = f"jj_pair/jj_pair_{eid:04d}_{topo}_{best_topo}.webp"
                entry["heatmap_jj_pair"] = fname
                entry["jj_pair_summary"] = summary
                populated += 1
            else:
                entry["heatmap_jj_pair"] = None
                entry["jj_pair_summary"] = None
                null_entries += 1
        else:
            entry["heatmap_jj_pair"] = None
            entry["jj_pair_summary"] = None
            null_entries += 1
        touched += 1

    # Write back; use indent=2 to keep diff readable (existing file is also indented)
    MASTER.write_text(json.dumps(master, indent=2, ensure_ascii=False) + "\n")

    print(f"\nTouched {touched} prism/antiprism entries:")
    print(f"  populated (real PNG + summary): {populated}")
    print(f"  null:                           {null_entries}")


if __name__ == "__main__":
    main()
