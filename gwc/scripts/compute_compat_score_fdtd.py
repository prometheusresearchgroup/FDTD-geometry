#!/usr/bin/env python3
"""
compute_compat_score_fdtd.py  (R-10)

Build a FDTD-derived compatibility-for-bonding metric that bypasses the
``eigenvalue_ratios`` collapse on 343 of 600 catalog shapes (finding doc 48
section 4 / section 6.(b)).

The replacement metric uses FDTD-observed data only:

    compat_score(A, B) = c_A * c_B * peak_overlap(peaks_A, peaks_B)

with

    c_X = median FDTD stats.concentration across all sub-dataset runs for shape X
    peak_overlap = (# peak-pairs with |f_A - f_B| / f_A < TOL) / max(|peaks_A|, |peaks_B|)

Peaks are extracted from the broadband freq_sweep_full dataset
(/root/rhetroiluso/project_prometheus/research_data_raw/hpc_results/freq_sweep_full)
by treating per-shape concentration(injection_freq) as a 1-D spectrum and
taking the local maxima above a 25% relative-amplitude threshold (capped at 30).

stats.concentration is medianed across:
  - fdtd_results/                (211 files, 11 shapes)
  - fdtd_results_rotational/     (425 files, 64 shapes)
  - fdtd_results_phase2/         (167 files, 47 shapes)
  - fdtd_results_pulsed/         (425 files, subset)
  - fdtd_results_mismatch/       (531 files, 55 shapes)
  - fdtd_results_5d_box2/        (1309 files, 77 shapes)
  - fdtd_results_6d_box2/        (1308 files, 77 shapes)

This is strictly READ-ONLY on the FDTD raw data and on master.json.

Outputs:
  - analyses/compat_score_fdtd_matrix.json   600 x 600 sparse matrix
  - analyses/compat_score_fdtd_inventory.json  per-shape c & peaks summary

Compare against current eigenvalue-ratio-based compat metric on the subset of
shapes that DO have non-degenerate eigenvalue_ratios; report directional
correlation (Spearman) and new coverage gained (out of 343 silently-excluded
shapes).

Sources:
  - /root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json (600 entries)
  - /root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/ (FDTD subdirs)
  - /root/rhetroiluso/project_prometheus/research_data_raw/hpc_results/freq_sweep_full (broadband spectra)
  - finding doc 48 (compatibility-surface audit, eigenvalue degeneracy table)
  - physics/frequency_compatibility_metric.md (compat_peaks definition this implements)
"""
from __future__ import annotations

import json
import math
import os
import re
from collections import defaultdict
from statistics import median

# ---------- paths ----------
ROOT = "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute"
CATALOG = "/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json"
OUT_DIR = os.path.join(ROOT, "analyses")
OUT_MATRIX = os.path.join(OUT_DIR, "compat_score_fdtd_matrix.json")
OUT_INV = os.path.join(OUT_DIR, "compat_score_fdtd_inventory.json")

FDTD_ROOT = "/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12"
FDTD_SUBDIRS = [
    "fdtd_results",
    "fdtd_results_phase2",
    "fdtd_results_rotational",
    "fdtd_results_pulsed",
    "fdtd_results_mismatch",
    "fdtd_results_4d",
    "fdtd_results_5d_box2",
    "fdtd_results_6d_box2",
]
FREQ_SWEEP_DIR = "/root/rhetroiluso/project_prometheus/research_data_raw/hpc_results/freq_sweep_full"

# ---------- knobs (declared up front for reproducibility) ----------
PEAK_REL_THRESH = 0.25     # local max must be >= 25% of max(spectrum)
MAX_PEAKS = 30             # cap per shape to bound peak-overlap denominator
PEAK_OVERLAP_TOL = 0.05    # 5% fractional frequency tolerance per spec
DEGENERATE_EV = [
    [1.0, 1.0],
    [1.0, 0.0],
]

os.makedirs(OUT_DIR, exist_ok=True)


# ---------- helpers ----------
def is_degenerate(ev):
    if ev is None:
        return True
    if len(ev) != 2:
        # not the canonical 2-vec form -> treat as non-degenerate (custom)
        return False
    for d in DEGENERATE_EV:
        if abs(ev[0] - d[0]) < 1e-9 and abs(ev[1] - d[1]) < 1e-9:
            return True
    # additional collapse condition: both equal (within tol) regardless of value
    if abs(ev[0] - ev[1]) < 1e-9:
        return True
    return False


def ev_compat(ev_a, ev_b):
    """Reference eigenvalue-ratio compat metric.

    Defined as 1 - |ev0_A - ev0_B| (a simple agreement scalar in [0, 1]).
    This is the dominant first-eigenvalue agreement; the canonical R-13
    compat_freq metric is not computable without per-shape F_TRUE so we use
    this proxy for the eigenvalue-ratio-based baseline.

    Returns None if either side is degenerate.
    """
    if is_degenerate(ev_a) or is_degenerate(ev_b):
        return None
    return max(0.0, 1.0 - abs(ev_a[0] - ev_b[0]))


def collect_concentrations():
    """Median stats.concentration per topology across all FDTD subdirs."""
    by_shape = defaultdict(list)
    counts = {}
    for sub in FDTD_SUBDIRS:
        p = os.path.join(FDTD_ROOT, sub)
        if not os.path.isdir(p):
            counts[sub] = 0
            continue
        n_ok = 0
        for fn in os.listdir(p):
            if not fn.endswith(".json"):
                continue
            try:
                with open(os.path.join(p, fn)) as f:
                    d = json.load(f)
            except Exception:
                continue
            if d.get("status") != "ok":
                continue
            topo = d.get("topology")
            stats = d.get("stats") or {}
            c = stats.get("concentration")
            if topo and c is not None and math.isfinite(c):
                by_shape[topo].append(c)
                n_ok += 1
        counts[sub] = n_ok
    return {s: median(v) for s, v in by_shape.items()}, counts


def extract_peaks(freqs, concs):
    """Return list of (f, c) local maxima above PEAK_REL_THRESH, capped to MAX_PEAKS."""
    if len(freqs) < 3:
        return []
    cmax = max(concs)
    if cmax <= 0:
        return []
    thresh = PEAK_REL_THRESH * cmax
    peaks = []
    for i in range(1, len(freqs) - 1):
        if concs[i] >= thresh and concs[i] > concs[i - 1] and concs[i] > concs[i + 1]:
            peaks.append((freqs[i], concs[i]))
    # also accept boundary if it beats threshold and beats neighbor
    if len(freqs) >= 2:
        if concs[0] >= thresh and concs[0] > concs[1]:
            peaks.append((freqs[0], concs[0]))
        if concs[-1] >= thresh and concs[-1] > concs[-2]:
            peaks.append((freqs[-1], concs[-1]))
    peaks.sort(key=lambda p: -p[1])
    return peaks[:MAX_PEAKS]


def collect_peaks():
    """Per-shape peak list from freq_sweep_full (dim_ratio=1.618 baseline)."""
    if not os.path.isdir(FREQ_SWEEP_DIR):
        return {}, {}
    files = os.listdir(FREQ_SWEEP_DIR)
    by_shape_dim = defaultdict(lambda: defaultdict(list))
    n_ok = 0
    n_skip = 0
    for fn in files:
        if not fn.endswith(".json"):
            continue
        try:
            with open(os.path.join(FREQ_SWEEP_DIR, fn)) as f:
                d = json.load(f)
        except Exception:
            n_skip += 1
            continue
        if d.get("status") != "ok":
            n_skip += 1
            continue
        sh = d.get("shape")
        if not sh:
            n_skip += 1
            continue
        # baseline K=2 ratio per spec; freq_sweep includes dim_ratio=1.618 and 1.707
        dr = d.get("dim_ratio")
        key = (sh, round(dr, 4) if dr is not None else None, d.get("dim"))
        by_shape_dim[sh][(round(dr, 4) if dr is not None else None, d.get("dim"))].append(
            (d.get("injection_freq"), d.get("concentration"))
        )
        n_ok += 1
    peaks_by_shape = {}
    nfreq_by_shape = {}
    for sh, by_dr in by_shape_dim.items():
        # prefer dim_ratio=1.618 (K=2 baseline); fallback to whatever is present
        chosen = None
        for k in by_dr:
            if k[0] == 1.618:
                chosen = k
                break
        if chosen is None:
            chosen = sorted(by_dr.keys())[0]
        rows = by_dr[chosen]
        # collapse to median concentration per unique injection_freq
        per_f = defaultdict(list)
        for f, c in rows:
            if f is None or c is None or not math.isfinite(c):
                continue
            per_f[round(f, 6)].append(c)
        ordered = sorted(per_f.keys())
        if len(ordered) < 3:
            continue
        med_c = [median(per_f[f]) for f in ordered]
        peaks = extract_peaks(ordered, med_c)
        peaks_by_shape[sh] = [{"f": p[0], "amp": p[1]} for p in peaks]
        nfreq_by_shape[sh] = len(ordered)
    return peaks_by_shape, {"files_ok": n_ok, "files_skip": n_skip, "n_freqs_per_shape": nfreq_by_shape}


def peak_overlap(peaks_a, peaks_b, tol=PEAK_OVERLAP_TOL):
    if not peaks_a or not peaks_b:
        return 0.0
    fa = [p["f"] for p in peaks_a]
    fb = [p["f"] for p in peaks_b]
    matches = 0
    used_b = set()
    for f in fa:
        if f <= 0:
            continue
        best = None
        for j, g in enumerate(fb):
            if j in used_b or g <= 0:
                continue
            if abs(f - g) / f < tol:
                if best is None or abs(f - g) < abs(f - fb[best]):
                    best = j
        if best is not None:
            used_b.add(best)
            matches += 1
    denom = max(len(fa), len(fb))
    return matches / denom if denom > 0 else 0.0


def spearman(xs, ys):
    """Spearman rank correlation, ignoring any non-finite pairs."""
    pairs = [(x, y) for x, y in zip(xs, ys) if x is not None and y is not None]
    n = len(pairs)
    if n < 3:
        return None, n
    xs2 = [p[0] for p in pairs]
    ys2 = [p[1] for p in pairs]

    def ranks(arr):
        order = sorted(range(len(arr)), key=lambda i: arr[i])
        rk = [0.0] * len(arr)
        i = 0
        while i < len(arr):
            j = i
            while j + 1 < len(arr) and arr[order[j + 1]] == arr[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1.0
            for k in range(i, j + 1):
                rk[order[k]] = avg
            i = j + 1
        return rk

    rx = ranks(xs2)
    ry = ranks(ys2)
    mx = sum(rx) / n
    my = sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = math.sqrt(sum((a - mx) ** 2 for a in rx))
    dy = math.sqrt(sum((b - my) ** 2 for b in ry))
    if dx == 0 or dy == 0:
        return None, n
    return num / (dx * dy), n


# ---------- main ----------
def main():
    with open(CATALOG) as f:
        cat = json.load(f)
    print(f"[load] master.json: {len(cat)} entries")

    print("[scan] FDTD subdirs for stats.concentration ...")
    conc_by_shape, subdir_counts = collect_concentrations()
    for sub, n in subdir_counts.items():
        print(f"   {sub:36s} ok files: {n}")
    print(f"[scan] unique shapes with concentration data: {len(conc_by_shape)}")

    print("[scan] freq_sweep_full for peaks ...")
    peaks_by_shape, peak_meta = collect_peaks()
    print(f"   files ok: {peak_meta.get('files_ok')}, skipped: {peak_meta.get('files_skip')}")
    print(f"[scan] unique shapes with peak data: {len(peaks_by_shape)}")

    # Build per-catalog-entry inventory keyed by id
    inv = []
    for entry in cat:
        topo = entry.get("topology")
        # topology in master.json e.g. "Triangle", "Tetrahedron", "Trigonal Bipyramid", ...
        # FDTD topology field uses lower_snake_case "triangle", "tetrahedron", "trigonal_bipyramid"
        topo_key = (topo or "").strip().lower().replace(" ", "_").replace("(", "").replace(")", "").replace("-", "_")
        # also try the family field
        fam = (entry.get("family") or "").strip().lower().replace(" ", "_")
        name = (entry.get("name") or "").strip().lower().replace(" ", "_").replace("(", "").replace(")", "").replace("-", "_")

        c = None
        match_key = None
        for k in (topo_key, fam, name):
            if k and k in conc_by_shape:
                c = conc_by_shape[k]
                match_key = k
                break
            # try simple substring match for compound shape names
        if c is None:
            for k in (topo_key, fam, name):
                if not k:
                    continue
                for cand in conc_by_shape.keys():
                    if cand and (cand in k or k in cand):
                        c = conc_by_shape[cand]
                        match_key = cand
                        break
                if c is not None:
                    break

        peaks = None
        if match_key and match_key in peaks_by_shape:
            peaks = peaks_by_shape[match_key]
        else:
            # second-chance match on peaks dict
            for k in (topo_key, fam, name):
                if k and k in peaks_by_shape:
                    peaks = peaks_by_shape[k]
                    break
            if peaks is None:
                for k in (topo_key, fam, name):
                    if not k:
                        continue
                    for cand in peaks_by_shape.keys():
                        if cand and (cand in k or k in cand):
                            peaks = peaks_by_shape[cand]
                            break
                    if peaks is not None:
                        break

        ev = entry.get("eigenvalue_ratios")
        inv.append({
            "id": entry.get("id"),
            "topology": topo,
            "topo_key": topo_key,
            "name": entry.get("name"),
            "match_key": match_key,
            "concentration": c,
            "n_peaks": len(peaks) if peaks else 0,
            "peaks": peaks or [],
            "eigenvalue_ratios": ev,
            "ev_degenerate": is_degenerate(ev),
        })

    n_with_c = sum(1 for r in inv if r["concentration"] is not None)
    n_with_p = sum(1 for r in inv if r["n_peaks"] > 0)
    n_with_both = sum(1 for r in inv if r["concentration"] is not None and r["n_peaks"] > 0)
    n_ev_deg = sum(1 for r in inv if r["ev_degenerate"])
    n_recovered = sum(1 for r in inv if r["ev_degenerate"] and r["concentration"] is not None and r["n_peaks"] > 0)
    print()
    print(f"[inv] catalog entries with c (FDTD concentration):     {n_with_c}/{len(inv)}")
    print(f"[inv] catalog entries with peaks (freq_sweep):         {n_with_p}/{len(inv)}")
    print(f"[inv] catalog entries with BOTH c and peaks:           {n_with_both}/{len(inv)}")
    print(f"[inv] catalog entries with degenerate eigenvalue_ratios:{n_ev_deg}/{len(inv)}")
    print(f"[inv] *** recovered shapes (ev-degenerate but FDTD-OK): {n_recovered}/{n_ev_deg}")

    # Save inventory
    with open(OUT_INV, "w") as f:
        json.dump({
            "n_entries": len(inv),
            "n_with_concentration": n_with_c,
            "n_with_peaks": n_with_p,
            "n_with_both": n_with_both,
            "n_ev_degenerate": n_ev_deg,
            "n_recovered_from_ev_collapse": n_recovered,
            "subdir_counts": subdir_counts,
            "peak_meta": {k: v for k, v in peak_meta.items() if k != "n_freqs_per_shape"},
            "inventory": [
                {k: v for k, v in r.items() if k != "peaks"} | {"top_peaks": r["peaks"][:5]}
                for r in inv
            ],
        }, f, indent=2)
    print(f"[save] {OUT_INV}")

    # Build 600x600 sparse compat matrix
    n = len(inv)
    print(f"[compute] {n} x {n} compat matrix ...")
    sparse = {}  # "i,j" -> value (i<j)
    ev_pairs = []  # (compat_fdtd, compat_ev) for both-non-degenerate pairs
    for i in range(n):
        ri = inv[i]
        ci = ri["concentration"]
        pi = ri["peaks"]
        evi = ri["eigenvalue_ratios"]
        if ci is None or not pi:
            continue
        for j in range(i + 1, n):
            rj = inv[j]
            cj = rj["concentration"]
            pj = rj["peaks"]
            if cj is None or not pj:
                continue
            ov = peak_overlap(pi, pj)
            # normalize concentrations to log-scale and bound to keep score numerically usable
            # raw score = c_i * c_j * overlap; log-mean prevents one big shape dominating
            score = math.sqrt(ci * cj) * ov
            if score > 0:
                sparse[f"{i},{j}"] = score
            # ev comparison
            ev_ref = ev_compat(evi, rj["eigenvalue_ratios"])
            if ev_ref is not None and ov > 0:
                ev_pairs.append((score, ev_ref))
    print(f"[compute] nonzero compat pairs: {len(sparse)}")
    print(f"[compute] ev-ref overlap (both non-degenerate): {len(ev_pairs)}")

    rho, n_corr = spearman([p[0] for p in ev_pairs], [p[1] for p in ev_pairs])
    print(f"[corr] Spearman rho (fdtd-compat vs ev-ref-compat): {rho}  (n={n_corr})")

    # ---- secondary: correlation on peak_overlap only (no c) vs ev_compat
    # Each catalog shape can repeat many catalog entries; collapse to per-topology
    # representative inventory to avoid pair-multiplication bias.
    rep_by_topo = {}
    for r in inv:
        t = (r.get("topology") or "").strip()
        if not t:
            continue
        if r["concentration"] is None or not r["peaks"]:
            continue
        if t not in rep_by_topo:
            rep_by_topo[t] = r
    rep_list = list(rep_by_topo.values())
    rep_xs = []  # peak_overlap
    rep_ys = []  # ev_compat
    for ii in range(len(rep_list)):
        for jj in range(ii + 1, len(rep_list)):
            ra, rb = rep_list[ii], rep_list[jj]
            ev_ref = ev_compat(ra["eigenvalue_ratios"], rb["eigenvalue_ratios"])
            if ev_ref is None:
                continue
            ov = peak_overlap(ra["peaks"], rb["peaks"])
            rep_xs.append(ov)
            rep_ys.append(ev_ref)
    rho_topo, n_topo = spearman(rep_xs, rep_ys)
    print(f"[corr-topo] Spearman rho (peak_overlap vs ev_compat, per-topology): {rho_topo}  (n={n_topo})")

    # Top pairs (highest compat_score) -- de-duplicated to one entry per topology pair
    top_labeled = []
    seen_topo_pairs = set()
    for k, v in sorted(sparse.items(), key=lambda kv: -kv[1]):
        i, j = map(int, k.split(","))
        ta = (inv[i]["topology"] or "").lower()
        tb = (inv[j]["topology"] or "").lower()
        if not ta or not tb:
            continue
        key = tuple(sorted((ta, tb)))
        if key in seen_topo_pairs:
            continue
        seen_topo_pairs.add(key)
        top_labeled.append({
            "i": i, "j": j,
            "A": f"{inv[i]['topology']}#{inv[i]['id']}",
            "B": f"{inv[j]['topology']}#{inv[j]['id']}",
            "score": v,
            "same_topology": ta == tb,
        })
        if len(top_labeled) >= 50:
            break

    # Pre-registered high-leverage pairs for T-14, using actual catalog topology strings
    prereg = [
        ("tetrahedron", "octahedron"),
        ("prism_7fold", "prism_11fold"),
        ("prism_7fold", "prism_13fold"),
        ("prism_11fold", "prism_13fold"),
        ("octahedron", "octahedron"),
        ("bicone", "bicone"),
        ("prism_7fold", "prism_7fold"),
        ("prism_11fold", "prism_11fold"),
        ("cuboctahedron_ico", "octahedron"),
        ("tetrahedron", "triangle"),
        ("antiprism_7fold", "antiprism_11fold"),
        ("bicone", "octahedron"),
        ("fullerene_c60", "dodecahedron"),
    ]

    def find_idx(target_topo):
        target_l = target_topo.strip().lower()
        # prefer exact topology match
        candidates = []
        for r in inv:
            t = (r["topology"] or "").strip().lower()
            if t == target_l:
                candidates.append(r)
        if not candidates:
            for r in inv:
                t = (r["topology"] or "").strip().lower()
                if target_l in t or t in target_l:
                    candidates.append(r)
        # also match via match_key (FDTD topology key) if any catalog entry was matched that way
        if not candidates:
            for r in inv:
                if (r.get("match_key") or "").lower() == target_l:
                    candidates.append(r)
        if not candidates:
            return None
        # prefer one with both c and peaks
        good = [r for r in candidates if r["concentration"] is not None and r["n_peaks"] > 0]
        if good:
            return good[0]
        return candidates[0]

    prereg_table = []
    for a, b in prereg:
        ra = find_idx(a)
        rb = find_idx(b)
        if ra is None or rb is None:
            prereg_table.append({"A": a, "B": b, "score": None, "note": "topology not found in catalog"})
            continue
        if ra["concentration"] is None or rb["concentration"] is None or not ra["peaks"] or not rb["peaks"]:
            prereg_table.append({
                "A": a, "B": b,
                "A_id": ra["id"], "B_id": rb["id"],
                "score": None, "note": "missing FDTD inventory (c or peaks)",
                "A_c": ra["concentration"], "B_c": rb["concentration"],
                "A_np": ra["n_peaks"], "B_np": rb["n_peaks"],
            })
            continue
        ov = peak_overlap(ra["peaks"], rb["peaks"])
        score = math.sqrt(ra["concentration"] * rb["concentration"]) * ov
        prereg_table.append({
            "A": a, "B": b, "A_id": ra["id"], "B_id": rb["id"],
            "A_c": ra["concentration"], "B_c": rb["concentration"],
            "A_np": ra["n_peaks"], "B_np": rb["n_peaks"],
            "peak_overlap": ov, "score": score,
        })

    # Save full matrix output
    payload = {
        "metric": "compat_score(A,B) = sqrt(c_A*c_B) * peak_overlap_score(peaks_A,peaks_B)",
        "params": {
            "PEAK_REL_THRESH": PEAK_REL_THRESH,
            "MAX_PEAKS": MAX_PEAKS,
            "PEAK_OVERLAP_TOL": PEAK_OVERLAP_TOL,
            "concentration_source": "median over FDTD subdirs status=ok",
            "peaks_source": "freq_sweep_full @ dim_ratio=1.618 (K=2 baseline); local maxima",
        },
        "n_catalog": n,
        "coverage": {
            "n_with_concentration": n_with_c,
            "n_with_peaks": n_with_p,
            "n_with_both": n_with_both,
            "n_ev_degenerate": n_ev_deg,
            "n_recovered_from_ev_collapse": n_recovered,
            "frac_recovered": (n_recovered / n_ev_deg) if n_ev_deg else None,
        },
        "ev_correlation": {
            "spearman_rho_full": rho,
            "n_pairs_full": n_corr,
            "spearman_rho_per_topology": rho_topo,
            "n_pairs_per_topology": n_topo,
            "interpretation": "rho_full uses all catalog-entry pairs (rotation/distortion variants share c & peaks, inflating ties); rho_per_topology de-duplicates to one representative per topology and is the cleaner comparison. ev_ref_compat = 1 - |ev0_A - ev0_B| is a static eigenvalue-agreement proxy.",
        },
        "top_50_pairs": top_labeled,
        "prereg_pairs": prereg_table,
        "sparse_matrix": sparse,
    }
    with open(OUT_MATRIX, "w") as f:
        json.dump(payload, f, indent=2)
    print(f"[save] {OUT_MATRIX}")
    print()
    print("=== TOP 5 COMPAT PAIRS (FDTD-DERIVED) ===")
    for tp in top_labeled[:5]:
        print(f"  {tp['A']:40s} <-> {tp['B']:40s} score={tp['score']:.2f}")
    print()
    print("=== PRE-REGISTERED PAIRS ===")
    for r in prereg_table:
        if r.get("score") is not None:
            print(f"  {r['A']:20s} x {r['B']:20s} c_A={r['A_c']:.2f} c_B={r['B_c']:.2f} overlap={r['peak_overlap']:.3f} score={r['score']:.2f}")
        else:
            print(f"  {r['A']:20s} x {r['B']:20s} -- {r.get('note')}")


if __name__ == "__main__":
    main()
