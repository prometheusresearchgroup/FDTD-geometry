#!/usr/bin/env python3
"""T-13 full sweep dataset inventory + integrity check.

Scans fdtd_results_t13_full/ for a specified id range and reports:
- Status distribution (ok/skip/cached/error) + skip-reason breakdown
- Per-id (drive, decoh) coverage grid: which of the 4x21=84 slots present
- Triplet integrity: fdtd_*.json <-> derived_fingerprint_*.json <-> npy_*/ dir
- Per-id topology label
- Distribution of derived fingerprint scalars (top peak freq, n_probes, n_freq)
- Any anomalous statuses or missing artifacts

Output:
- JSON summary at <out>/t13_full_inventory_<range>.json
- Plain-text report to stdout
"""

import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

DEFAULT_RESULTS = "/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_t13_full"
DRIVE_LABELS = ["3D", "4D", "5D", "6D"]
N_DECOH = 21
N_SLOTS_PER_ID = len(DRIVE_LABELS) * N_DECOH  # 84

FDTD_RE = re.compile(r"^fdtd_(\d{4})_.*_drive(\d)_decoh(\d{2})\.json$")
FP_RE = re.compile(r"^derived_fingerprint_(\d{4})_d(\d)_dc(\d{2})\.json$")
NPY_RE = re.compile(r"^npy_(\d{4})_d(\d)_dc(\d{2})$")


def parse_range(spec):
    if ".." in spec:
        a, b = spec.split("..", 1)
        return int(a), int(b)
    raise ValueError(f"expected lo..hi range, got {spec!r}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", default=DEFAULT_RESULTS, help="results directory")
    ap.add_argument("--ids", default="300..599",
                    help="id range lo..hi (inclusive). Default: 300..599")
    ap.add_argument("--out", default=None,
                    help="output JSON path (default: alongside dir)")
    args = ap.parse_args()

    lo, hi = parse_range(args.ids)
    id_set = set(range(lo, hi + 1))
    results_dir = Path(args.dir)
    if not results_dir.is_dir():
        sys.exit(f"results dir not found: {results_dir}")

    # Index every artifact in one walk.
    fdtd_files = defaultdict(dict)            # id -> (drive_idx, dc_idx) -> path
    fp_files = defaultdict(dict)              # id -> (drive_idx, dc_idx) -> path
    npy_dirs = defaultdict(dict)              # id -> (drive_idx, dc_idx) -> path
    other_files = []

    print(f"[scan] walking {results_dir} ...", file=sys.stderr)
    with os.scandir(results_dir) as it:
        for entry in it:
            name = entry.name
            m = FDTD_RE.match(name)
            if m and entry.is_file():
                sid = int(m.group(1))
                if sid in id_set:
                    fdtd_files[sid][(int(m.group(2)), int(m.group(3)))] = entry.path
                continue
            m = FP_RE.match(name)
            if m and entry.is_file():
                sid = int(m.group(1))
                if sid in id_set:
                    fp_files[sid][(int(m.group(2)), int(m.group(3)))] = entry.path
                continue
            m = NPY_RE.match(name)
            if m and entry.is_dir():
                sid = int(m.group(1))
                if sid in id_set:
                    npy_dirs[sid][(int(m.group(2)), int(m.group(3)))] = entry.path
                continue
            other_files.append(name)

    print(f"[scan] fdtd_json={sum(len(v) for v in fdtd_files.values())} "
          f"fp_json={sum(len(v) for v in fp_files.values())} "
          f"npy_dirs={sum(len(v) for v in npy_dirs.values())} "
          f"other={len(other_files)}", file=sys.stderr)

    # Walk fdtd files for status + skip-reason aggregation.
    status_counts = Counter()
    skip_reasons = Counter()
    id_topology = {}
    id_status_grid = {}                       # id -> {(d,dc): status}
    per_id_ok = Counter()
    per_id_skip = Counter()
    per_id_other = Counter()

    for sid, slot_map in fdtd_files.items():
        grid = {}
        for slot, path in slot_map.items():
            try:
                with open(path) as fh:
                    meta = json.load(fh)
            except Exception as exc:
                status_counts[f"unreadable:{type(exc).__name__}"] += 1
                grid[slot] = "unreadable"
                continue
            status = meta.get("status", "missing_status")
            status_counts[status] += 1
            grid[slot] = status
            if status == "skip":
                skip_reasons[meta.get("reason", "<no reason>")] += 1
                per_id_skip[sid] += 1
            elif status == "ok":
                per_id_ok[sid] += 1
            else:
                per_id_other[sid] += 1
            if sid not in id_topology:
                t = meta.get("topology") or meta.get("name")
                if t:
                    id_topology[sid] = t
        id_status_grid[sid] = grid

    # Coverage: per-id which slots are present vs missing.
    ids_present = set(fdtd_files.keys())
    ids_missing_entirely = sorted(id_set - ids_present)
    incomplete_ids = []
    for sid in sorted(ids_present):
        present = len(fdtd_files[sid])
        if present < N_SLOTS_PER_ID:
            incomplete_ids.append({
                "id": sid,
                "topology": id_topology.get(sid),
                "present_slots": present,
                "missing": N_SLOTS_PER_ID - present,
            })

    # Triplet integrity: only enforce when status==ok (skip statuses correctly
    # have no fingerprint or npy artifacts).
    triplet_problems = []
    for sid, grid in id_status_grid.items():
        for slot, status in grid.items():
            if status != "ok":
                continue
            has_fp = slot in fp_files.get(sid, {})
            has_npy = slot in npy_dirs.get(sid, {})
            if not has_fp or not has_npy:
                triplet_problems.append({
                    "id": sid,
                    "drive_idx": slot[0],
                    "decoh_idx": slot[1],
                    "missing_fp": not has_fp,
                    "missing_npy": not has_npy,
                })

    # Orphan fingerprint/npy: artifacts without matching ok fdtd json.
    orphan_fp = []
    orphan_npy = []
    for sid, slot_map in fp_files.items():
        for slot in slot_map:
            if id_status_grid.get(sid, {}).get(slot) != "ok":
                orphan_fp.append({"id": sid, "drive_idx": slot[0], "decoh_idx": slot[1]})
    for sid, slot_map in npy_dirs.items():
        for slot in slot_map:
            if id_status_grid.get(sid, {}).get(slot) != "ok":
                orphan_npy.append({"id": sid, "drive_idx": slot[0], "decoh_idx": slot[1]})

    # Fingerprint scalar distributions (sample size limited for speed).
    fp_scan = {"top_peak_hz": [], "n_probes": Counter(), "n_freq": Counter(),
               "engines": Counter(), "f_drive_hz": Counter()}
    fp_files_flat = [p for m in fp_files.values() for p in m.values()]
    print(f"[scan] reading {len(fp_files_flat)} fingerprint jsons ...", file=sys.stderr)
    for path in fp_files_flat:
        try:
            with open(path) as fh:
                fp = json.load(fh)
        except Exception:
            continue
        peaks = fp.get("peaks_top5") or []
        if peaks:
            top = peaks[0]
            if isinstance(top, dict) and "freq_hz" in top:
                fp_scan["top_peak_hz"].append(float(top["freq_hz"]))
        if "n_probes" in fp:
            fp_scan["n_probes"][int(fp["n_probes"])] += 1
        if "n_freq" in fp:
            fp_scan["n_freq"][int(fp["n_freq"])] += 1
        if "engine" in fp:
            fp_scan["engines"][str(fp["engine"])] += 1
        if "f_drive_hz" in fp:
            fp_scan["f_drive_hz"][float(fp["f_drive_hz"])] += 1

    def quantiles(xs):
        if not xs:
            return None
        xs = sorted(xs)
        n = len(xs)
        def at(p):
            i = max(0, min(n - 1, int(round(p * (n - 1)))))
            return xs[i]
        return {"n": n, "min": xs[0], "p25": at(0.25), "median": at(0.5),
                "p75": at(0.75), "max": xs[-1]}

    # Per-id-ok shape ladder.
    ok_ladder = Counter(per_id_ok.values())
    full_ok_ids = sorted(k for k, v in per_id_ok.items() if v == N_SLOTS_PER_ID)
    partial_ok_ids = sorted(k for k, v in per_id_ok.items() if 0 < v < N_SLOTS_PER_ID)
    zero_ok_ids = sorted(set(ids_present) - set(per_id_ok))

    # Cross-check against fp/npy total counts.
    total_ok = status_counts.get("ok", 0)
    total_fp = sum(len(v) for v in fp_files.values())
    total_npy = sum(len(v) for v in npy_dirs.values())

    summary = {
        "scan": {
            "results_dir": str(results_dir),
            "id_range": [lo, hi],
            "id_count_requested": len(id_set),
            "ids_with_any_artifact": len(ids_present),
            "ids_missing_entirely": ids_missing_entirely,
        },
        "status_counts": dict(status_counts),
        "skip_reasons": dict(skip_reasons),
        "totals": {
            "fdtd_json": sum(len(v) for v in fdtd_files.values()),
            "derived_fingerprint_json": total_fp,
            "npy_dirs": total_npy,
            "other_files_seen": len(other_files),
        },
        "ok_ladder": {str(k): v for k, v in sorted(ok_ladder.items())},
        "ids_full_ok_count": len(full_ok_ids),
        "ids_partial_ok_count": len(partial_ok_ids),
        "ids_zero_ok_count": len(zero_ok_ids),
        "incomplete_ids_sample": incomplete_ids[:20],
        "incomplete_id_total": len(incomplete_ids),
        "triplet_problems_count": len(triplet_problems),
        "triplet_problems_sample": triplet_problems[:10],
        "orphan_fp_count": len(orphan_fp),
        "orphan_npy_count": len(orphan_npy),
        "topology_distribution": dict(Counter(id_topology.values()).most_common(20)),
        "fp_scan": {
            "top_peak_hz_quantiles": quantiles(fp_scan["top_peak_hz"]),
            "n_probes": dict(fp_scan["n_probes"]),
            "n_freq": dict(fp_scan["n_freq"]),
            "engines": dict(fp_scan["engines"]),
            "f_drive_hz": dict(fp_scan["f_drive_hz"]),
        },
    }

    out_path = args.out or str(results_dir.parent / f"t13_full_inventory_{lo}_{hi}.json")
    with open(out_path, "w") as fh:
        json.dump(summary, fh, indent=2, default=str)
    print(f"[done] wrote {out_path}", file=sys.stderr)

    # Plain text report.
    print()
    print(f"=== T-13 inventory: ids {lo}..{hi} ({results_dir.name}) ===")
    print(f"ids present:           {len(ids_present):>5} / {len(id_set)} requested")
    print(f"ids missing entirely:  {len(ids_missing_entirely):>5}")
    if ids_missing_entirely:
        print(f"  -> first 20: {ids_missing_entirely[:20]}")
    print()
    print(f"status counts:")
    for k, v in sorted(status_counts.items(), key=lambda x: -x[1]):
        print(f"  {k:<14} {v}")
    print()
    print(f"skip reasons:")
    for k, v in skip_reasons.most_common():
        print(f"  {k:<40} {v}")
    print()
    print(f"artifact totals: fdtd={summary['totals']['fdtd_json']}  "
          f"fp={summary['totals']['derived_fingerprint_json']}  "
          f"npy={summary['totals']['npy_dirs']}")
    print(f"triplet problems (ok fdtd missing fp or npy): {len(triplet_problems)}")
    print(f"orphans: fp={len(orphan_fp)}  npy={len(orphan_npy)}")
    print()
    print(f"per-id OK slot ladder (of {N_SLOTS_PER_ID} max):")
    for n_slots, n_ids in sorted(ok_ladder.items()):
        print(f"  {n_slots:>3} ok slots: {n_ids} ids")
    print(f"  full-OK ids:    {len(full_ok_ids)}")
    print(f"  partial-OK ids: {len(partial_ok_ids)}")
    print(f"  zero-OK ids:    {len(zero_ok_ids)}")
    print()
    print(f"top 10 topologies:")
    for k, v in Counter(id_topology.values()).most_common(10):
        print(f"  {k:<35} {v}")
    print()
    q = summary["fp_scan"]["top_peak_hz_quantiles"]
    if q:
        print(f"top-peak frequency (Hz): n={q['n']} "
              f"min={q['min']:.3e} p25={q['p25']:.3e} median={q['median']:.3e} "
              f"p75={q['p75']:.3e} max={q['max']:.3e}")
    print(f"engines seen:")
    for k, v in fp_scan["engines"].most_common():
        print(f"  {k:<50} {v}")
    print(f"f_drive_hz seen:")
    for k, v in fp_scan["f_drive_hz"].most_common():
        print(f"  {k:.3e} -> {v}")
    print()
    print(f"summary JSON: {out_path}")


if __name__ == "__main__":
    main()
