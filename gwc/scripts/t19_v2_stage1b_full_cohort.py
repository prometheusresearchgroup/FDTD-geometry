"""T-19 v2 Stage 1b - Polarization-resolved mode-selection rerun on T-13 pilot.

Extends Stage 1 (`t19_v2_stage1_mode_selection.py` -> finding 63) by replacing
the unpolarized mean-magnitude spectrum with TE and TM linear-polarization
projections derived from the per-config Stokes parameters
(`stokes_S{0,1,2,3}.npy`). Reuses Stage 1's drive-harmonic-comb subtraction
primitive verbatim and Stage 1's mode-swap criterion verbatim (no threshold
retunes per honest-negative discipline).

Pre-registered task questions:

  A. Polarization-doubled mode capacity? If TE-mode-set differs from TM-mode-set
     across enough configs, the cavity carries 6 modes (3 TE + 3 TM) not 3.

  B. K=3/K=5 polarization-resolvable passthrough? Stage 1 found K=3/K=5 at 11%.
     Does either polarization expose hidden mode-selection there?

  C. Cross-polarization coupling structure (|S3|/S0 vs decoh)? Mode-hybridization
     under decoh control would manifest as decoh-correlated circular-pol fraction.

  D. Per-shape polarization preference? Does Cuboctahedron (Stage 1 best, 75%)
     retain its lead in one polarization? Do Octahedron / 16-cell (Stage 1 worst,
     0%) become mode-selective in one polarization?

Key methodological note (load-bearing):

  The task-literal formula is TE = (S0 + S1)/2 and TM = (S0 - S1)/2. Inspecting
  the producer outputs shows S1 == 0 (to 1e-3 of S0_max) for 5 of 9 pilot shapes
  (Tetrahedron, Octahedron, Cuboctahedron, 16-cell, tetra_sp3_distorted) -- the
  cavity's natural linear-polarization basis sits along S2's 45/135-axis, not
  along S1's x/y axis. For those shapes, the literal TE/TM formula degenerates
  to S0/2 and reproduces Stage 1 exactly (zero polarization-resolved structure
  available).

  We therefore compute BOTH:
    (1) "S1-axis": task-literal TE_S1 = (S0+S1)/2, TM_S1 = (S0-S1)/2.
    (2) "Dominant-axis": rotated linear basis where the axis is chosen per-config
        as argmax(max|S1|, max|S2|). For S2-aligned configs, TE = (S0+S2)/2,
        TM = (S0-S2)/2. This recovers polarization-resolved structure for the
        S1==0 shapes without changing the polarization-resolved comparison.

  Both readings are reported. The task-literal answer is reported front-and-center
  per honest-negative discipline; the dominant-axis answer is a robust-readout
  variant flagged as such.

  S3 circular component |S3|/S0 is reported per task spec (question C).

Outputs in `analyses/t19_v2_stage1b/`:
  - polarization_resolved_modes.json   per-config per-polarization peaks
  - by_K_band.json                     stratified by K
  - by_shape.json                      stratified by shape id
  - summary.json                       aggregate verdicts + Stage 1 comparison
  - circ_pol_per_pair.json             |S3|/S0 vs decoh structure
  - summary.md                         human verdict
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections import defaultdict

import numpy as np

DATA_ROOT_DEFAULT = (
    "/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/"
    "fdtd_results_t13_full"
)
OUTPUT_DIR_DEFAULT = (
    "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
    "analyses/t19_v2_stage1b_full_cohort"
)
CATALOG_PATH_DEFAULT = (
    "/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/"
    "data/master.json"
)
STAGE1_PAIR_JSON = (
    "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
    "analyses/t19_v2_stage1_full_cohort/mode_selection_by_pair.json"
)

# Locked from Stage 1 + pre-registration (no retunes per discipline section)
DRIVE_K = {0: 2, 1: 3, 2: 5, 3: 8}
N_DECOH = 21
DECOH_VALUES = [round(0.10 + 0.02 * i, 4) for i in range(N_DECOH)]
MASK_RADIUS_BINS = 2
NULL_GUARD_FACTOR = 2.0
TOP_N_PEAKS = 3
LOW_DECOH_IDX_MAX = 5
HIGH_DECOH_IDX_MIN = 10
CLUSTER_RADIUS_BINS = 5
PEAK_MIN_SEP_BINS = 3
P1_PREVALENCE_THRESHOLD = 0.30
P2_PREVALENCE_THRESHOLD = 0.10
# Mode-set similarity tolerance: two cluster centers from different polarizations
# count as the "same mode" if their bin centers are within +/- this many bins.
# Use Stage 1's CLUSTER_RADIUS_BINS verbatim (5 bins ~= +/-0.51 GHz).
MODE_SET_MATCH_BINS = CLUSTER_RADIUS_BINS

S1_ZERO_FRACTION_OF_S0 = 1e-3  # criterion for "S1 effectively zero"


def load_catalog_harmonics(path):
    with open(path) as f:
        cat = json.load(f)
    return {entry["id"]: entry.get("harmonics", []) or [] for entry in cat}


def list_fingerprints(data_root):
    out = []
    for fname in sorted(os.listdir(data_root)):
        if not (fname.startswith("derived_fingerprint_") and fname.endswith(".json")):
            continue
        with open(os.path.join(data_root, fname)) as f:
            d = json.load(f)
        out.append({
            "id": d["id"],
            "topology": d["topology"],
            "drive_idx": d["drive_idx"],
            "decoh_idx": d["decoh_idx"],
            "drive_label": d.get("drive_label"),
            "drive_K": DRIVE_K.get(d["drive_idx"]),
            "f_drive_hz": d["f_drive_hz"],
        })
    return out


def build_drive_comb_mask(freqs, f_drive, mask_radius=MASK_RADIUS_BINS):
    n = len(freqs)
    bin_width = freqs[1] - freqs[0]
    mask = np.ones(n, dtype=bool)
    mask[:2] = False
    f_nyq = freqs[-1]
    if f_drive <= 0:
        return mask
    N_harm = int(f_nyq / f_drive) + 1
    for k in range(1, N_harm + 1):
        b = int(round(k * f_drive / bin_width))
        if 0 <= b < n:
            lo = max(0, b - mask_radius)
            hi = min(n, b + mask_radius + 1)
            mask[lo:hi] = False
    return mask


def find_top_n_peaks(mag, mask, n_peaks=TOP_N_PEAKS,
                     null_guard_factor=NULL_GUARD_FACTOR):
    """Identical to Stage 1's find_top_n_peaks (verbatim methodology lock)."""
    n = len(mag)
    noise_floor = float(np.median(mag[mask])) if mask.any() else 0.0
    threshold = null_guard_factor * noise_floor
    off = mag.copy()
    off[~mask] = 0.0
    candidates = []
    for i in range(1, n - 1):
        if not mask[i]:
            continue
        amp = off[i]
        if amp <= threshold:
            continue
        if amp >= off[i - 1] and amp >= off[i + 1] and (
            amp > off[i - 1] or amp > off[i + 1]
        ):
            candidates.append((amp, i))
    candidates.sort(key=lambda t: -t[0])
    chosen = []
    for amp, b in candidates:
        if all(abs(b - cb) >= PEAK_MIN_SEP_BINS for _, cb in chosen):
            chosen.append((amp, b))
        if len(chosen) >= n_peaks:
            break
    return chosen, noise_floor, threshold


def stokes_to_pol_pair(s0, s1, s2, s3, mode):
    """Return (te_mag, tm_mag, axis_used).

    mode='S1':   TE = max(0, (S0+S1)/2), TM = max(0, (S0-S1)/2). Task-literal.
    mode='auto': pick S1 axis if max|S1| > max|S2|, else use S2 axis (same form
                  with S2 substituted). Per-config robust readout for shapes
                  where S1 == 0 by symmetry.
    """
    s0 = np.asarray(s0, dtype=np.float64)
    s1 = np.asarray(s1, dtype=np.float64)
    s2 = np.asarray(s2, dtype=np.float64)
    if mode == "S1":
        te = 0.5 * (s0 + s1)
        tm = 0.5 * (s0 - s1)
        axis = "S1"
    elif mode == "auto":
        if np.abs(s1).max() >= np.abs(s2).max():
            te = 0.5 * (s0 + s1)
            tm = 0.5 * (s0 - s1)
            axis = "S1"
        else:
            te = 0.5 * (s0 + s2)
            tm = 0.5 * (s0 - s2)
            axis = "S2"
    else:
        raise ValueError(f"unknown pol mode {mode}")
    # Stokes invariant guarantees S0 >= |S1| (and >= |S2|), so te, tm >= 0
    # numerically. Clip residual negatives from float32 round-trip to 0.
    te = np.clip(te, 0.0, None)
    tm = np.clip(tm, 0.0, None)
    return te, tm, axis


def analyze_config_polarization(data_root, rec, mode):
    cfg_dir = os.path.join(
        data_root,
        f"npy_{rec['id']:04d}_d{rec['drive_idx']}_dc{rec['decoh_idx']:02d}",
    )
    paths_needed = ["freqs.npy", "stokes_S0.npy", "stokes_S1.npy",
                    "stokes_S2.npy", "stokes_S3.npy"]
    if not all(os.path.isfile(os.path.join(cfg_dir, p)) for p in paths_needed):
        return None
    freqs = np.load(os.path.join(cfg_dir, "freqs.npy"))
    s0 = np.load(os.path.join(cfg_dir, "stokes_S0.npy"))
    s1 = np.load(os.path.join(cfg_dir, "stokes_S1.npy"))
    s2 = np.load(os.path.join(cfg_dir, "stokes_S2.npy"))
    s3 = np.load(os.path.join(cfg_dir, "stokes_S3.npy"))
    if not (len(freqs) == len(s0) == len(s1) == len(s2) == len(s3) == 751):
        return None
    s1_zero = float(np.abs(s1).max()) < S1_ZERO_FRACTION_OF_S0 * float(s0.max())
    s2_zero = float(np.abs(s2).max()) < S1_ZERO_FRACTION_OF_S0 * float(s0.max())
    te_mag, tm_mag, axis_used = stokes_to_pol_pair(s0, s1, s2, s3, mode)
    mask = build_drive_comb_mask(freqs, rec["f_drive_hz"])

    te_peaks, te_nf, te_thr = find_top_n_peaks(te_mag, mask)
    tm_peaks, tm_nf, tm_thr = find_top_n_peaks(tm_mag, mask)

    # Circular pol fraction: |S3|/S0 (Stokes). Report off-comb median + max.
    safe_s0 = np.where(s0 > 1e-30, s0, 1.0)
    circ = np.abs(s3) / safe_s0
    circ_offcomb = circ[mask]
    circ_med = float(np.median(circ_offcomb)) if circ_offcomb.size else 0.0
    circ_max = float(np.max(circ_offcomb)) if circ_offcomb.size else 0.0

    def peaks_payload(peaks, freqs):
        return [
            {"rank": i + 1, "freq_hz": float(freqs[b]), "bin": int(b),
             "amp": float(amp)}
            for i, (amp, b) in enumerate(peaks)
        ]

    return {
        "te_peaks": peaks_payload(te_peaks, freqs),
        "tm_peaks": peaks_payload(tm_peaks, freqs),
        "te_noise_floor": te_nf,
        "tm_noise_floor": tm_nf,
        "te_threshold": te_thr,
        "tm_threshold": tm_thr,
        "n_te_peaks": len(te_peaks),
        "n_tm_peaks": len(tm_peaks),
        "axis_used": axis_used,
        "s1_zero": bool(s1_zero),
        "s2_zero": bool(s2_zero),
        "circ_pol_offcomb_median": circ_med,
        "circ_pol_offcomb_max": circ_max,
    }


def cluster_candidate_modes(per_decoh_peaks, cluster_radius_bins=CLUSTER_RADIUS_BINS):
    """Verbatim from Stage 1's cluster_candidate_modes."""
    items = []
    for di, peaks in enumerate(per_decoh_peaks):
        if peaks is None:
            continue
        for p in peaks:
            items.append((p["bin"], p["amp"], di))
    if not items:
        return []
    items.sort(key=lambda t: t[0])
    clusters = []
    for b, a, di in items:
        if clusters and (b - clusters[-1]["bins"][-1] <= cluster_radius_bins):
            clusters[-1]["bins"].append(b)
            clusters[-1]["amps"].append(a)
            clusters[-1]["dec_idxs"].append(di)
        else:
            clusters.append({"bins": [b], "amps": [a], "dec_idxs": [di]})
    summary = []
    for c in clusters:
        summary.append({
            "center_bin": int(round(float(np.mean(c["bins"])))),
            "min_bin": int(min(c["bins"])),
            "max_bin": int(max(c["bins"])),
            "total_amp": float(sum(c["amps"])),
            "n_appearances": len(c["bins"]),
        })
    summary.sort(key=lambda d: -d["total_amp"])
    return summary


def dominant_cluster_per_decoh(per_decoh_peaks, clusters,
                               cluster_radius_bins=CLUSTER_RADIUS_BINS):
    """Verbatim from Stage 1."""
    out = [-1] * N_DECOH
    dom_amps = [0.0] * N_DECOH
    dom_bins = [-1] * N_DECOH
    for di, peaks in enumerate(per_decoh_peaks):
        if peaks is None or not peaks:
            continue
        top = peaks[0]
        b = top["bin"]
        best_idx = -1
        best_dist = 1e9
        for ci, c in enumerate(clusters):
            if c["min_bin"] - cluster_radius_bins <= b <= c["max_bin"] + cluster_radius_bins:
                d = abs(b - c["center_bin"])
                if d < best_dist:
                    best_dist = d
                    best_idx = ci
        out[di] = best_idx
        dom_amps[di] = float(top["amp"])
        dom_bins[di] = int(b)
    return out, dom_amps, dom_bins


def classify_pair(dominant_clusters,
                  low_idx_max=LOW_DECOH_IDX_MAX,
                  high_idx_min=HIGH_DECOH_IDX_MIN):
    """Stage 1's classify_pair, simplified (drops the noise-floor decay branch
    since we report per-polarization; decay still surfaces as -1 in arr).
    """
    arr = np.array(dominant_clusters)
    n_valid = int(np.sum(arr >= 0))
    if n_valid == 0:
        return {"classification": "all_null", "is_mode_swap": False,
                "n_valid_decoh": 0, "low_dominant_cluster": None,
                "high_dominant_cluster": None,
                "transition_idx": None, "transition_decoh": None,
                "swap_span_sweep_indices": None}

    low_set = [int(x) for x in arr[: low_idx_max + 1] if x >= 0]
    high_set = [int(x) for x in arr[high_idx_min:] if x >= 0]

    def majority(seq):
        if not seq:
            return None
        vals, cnts = np.unique(seq, return_counts=True)
        return int(vals[np.argmax(cnts)])

    low_dom = majority(low_set)
    high_dom = majority(high_set)
    is_swap = (low_dom is not None and high_dom is not None and low_dom != high_dom)

    transition_idx = None
    swap_span = None
    if is_swap:
        first_not_low = None
        for i in range(len(arr)):
            if arr[i] == high_dom:
                if first_not_low is None:
                    first_not_low = i
                transition_idx = i
                break
            if arr[i] >= 0 and arr[i] != low_dom:
                if first_not_low is None:
                    first_not_low = i
        if transition_idx is None:
            for i in range(high_idx_min, len(arr)):
                if arr[i] == high_dom:
                    transition_idx = i
                    break
        if first_not_low is not None and transition_idx is not None:
            swap_span = int(transition_idx - first_not_low + 1)

    transition_decoh = (
        DECOH_VALUES[transition_idx] if transition_idx is not None else None
    )

    return {
        "classification": "mode_swap" if is_swap else "monotone",
        "is_mode_swap": bool(is_swap),
        "low_dominant_cluster": low_dom,
        "high_dominant_cluster": high_dom,
        "transition_idx": transition_idx,
        "transition_decoh": transition_decoh,
        "swap_span_sweep_indices": swap_span,
        "n_valid_decoh": n_valid,
    }


def compare_mode_sets(te_clusters, tm_clusters, match_radius=MODE_SET_MATCH_BINS):
    """Question A: do TE-modes and TM-modes overlap?

    Returns:
      n_te, n_tm, n_shared, n_te_only, n_tm_only, list of shared/te-only/tm-only bins.
    """
    te_bins = [c["center_bin"] for c in te_clusters[:TOP_N_PEAKS]]
    tm_bins = [c["center_bin"] for c in tm_clusters[:TOP_N_PEAKS]]
    shared = []
    te_only = []
    tm_only_used = set()
    for tb in te_bins:
        matched = False
        for ti, mb in enumerate(tm_bins):
            if ti in tm_only_used:
                continue
            if abs(tb - mb) <= match_radius:
                shared.append({"te_bin": tb, "tm_bin": mb})
                tm_only_used.add(ti)
                matched = True
                break
        if not matched:
            te_only.append(tb)
    tm_only = [mb for ti, mb in enumerate(tm_bins) if ti not in tm_only_used]
    return {
        "n_te_modes": len(te_bins),
        "n_tm_modes": len(tm_bins),
        "n_shared": len(shared),
        "n_te_only": len(te_only),
        "n_tm_only": len(tm_only),
        "shared": shared,
        "te_only_bins": te_only,
        "tm_only_bins": tm_only,
        "effective_mode_count": len(set(te_bins + tm_bins))  # unique bins union
    }


def circ_pol_structure(circ_med_per_decoh):
    """Question C: structure in circular-pol fraction vs decoh.

    Returns dict with:
      pearson_corr_with_decoh: linear correlation (decoh idx vs circ_med)
      monotonic_direction: 'up' / 'down' / 'flat' / 'nonmonotonic'
      max_circ, min_circ, range_circ
    """
    arr = np.array([x if x is not None else np.nan for x in circ_med_per_decoh])
    valid_idx = np.where(~np.isnan(arr))[0]
    if len(valid_idx) < 3:
        return {"pearson_corr_with_decoh": None, "monotonic_direction": None,
                "max_circ": None, "min_circ": None, "range_circ": None,
                "n_valid": int(len(valid_idx))}
    x = valid_idx.astype(float)
    y = arr[valid_idx]
    # Pearson r
    if y.std() < 1e-30 or x.std() < 1e-30:
        r = 0.0
    else:
        r = float(np.corrcoef(x, y)[0, 1])
    diffs = np.diff(y)
    if np.all(diffs >= 0):
        mono = "up"
    elif np.all(diffs <= 0):
        mono = "down"
    elif np.abs(diffs).max() < 1e-12:
        mono = "flat"
    else:
        mono = "nonmonotonic"
    return {
        "pearson_corr_with_decoh": r,
        "monotonic_direction": mono,
        "max_circ": float(y.max()),
        "min_circ": float(y.min()),
        "range_circ": float(y.max() - y.min()),
        "n_valid": int(len(valid_idx)),
    }


def stratify(pair_records, by_field):
    """K-band / shape stratification of swap-prevalence for both polarizations."""
    s = defaultdict(lambda: {"n": 0, "n_swap_te": 0, "n_swap_tm": 0,
                             "n_either_swap": 0, "n_both_swap": 0,
                             "n_te_only_swap": 0, "n_tm_only_swap": 0})
    for r in pair_records:
        key = r[by_field]
        b = s[key]
        b["n"] += 1
        te_sw = r["te_pair"]["is_mode_swap"]
        tm_sw = r["tm_pair"]["is_mode_swap"]
        if te_sw:
            b["n_swap_te"] += 1
        if tm_sw:
            b["n_swap_tm"] += 1
        if te_sw or tm_sw:
            b["n_either_swap"] += 1
        if te_sw and tm_sw:
            b["n_both_swap"] += 1
        if te_sw and not tm_sw:
            b["n_te_only_swap"] += 1
        if tm_sw and not te_sw:
            b["n_tm_only_swap"] += 1
    out = {}
    for k, v in s.items():
        n = v["n"] or 1
        out[str(k)] = {
            "n_pairs": v["n"],
            "swap_prevalence_te": v["n_swap_te"] / n,
            "swap_prevalence_tm": v["n_swap_tm"] / n,
            "swap_prevalence_either": v["n_either_swap"] / n,
            "swap_prevalence_both": v["n_both_swap"] / n,
            "swap_prevalence_te_only": v["n_te_only_swap"] / n,
            "swap_prevalence_tm_only": v["n_tm_only_swap"] / n,
            "n_swap_te": v["n_swap_te"],
            "n_swap_tm": v["n_swap_tm"],
            "n_either_swap": v["n_either_swap"],
            "n_both_swap": v["n_both_swap"],
        }
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_root", default=DATA_ROOT_DEFAULT)
    ap.add_argument("--output_dir", default=OUTPUT_DIR_DEFAULT)
    ap.add_argument("--catalog", default=CATALOG_PATH_DEFAULT)
    ap.add_argument("--stage1_pair_json", default=STAGE1_PAIR_JSON)
    ap.add_argument("--ids", default=None,
                    help="optional id filter, lo..hi range (default: all in data_root)")
    args = ap.parse_args()
    os.makedirs(args.output_dir, exist_ok=True)

    cat_h = load_catalog_harmonics(args.catalog)
    # Load Stage 1 pair table for per-pair Stage 1 swap comparison
    try:
        with open(args.stage1_pair_json) as f:
            stage1_pairs = json.load(f)
        stage1_by_key = {(r["id"], r["drive_idx"]):
                         {"stage1_is_mode_swap": r["is_mode_swap"],
                          "stage1_top_cluster_bins": [c["center_bin"]
                                                      for c in r["top_clusters"][:TOP_N_PEAKS]],
                          "stage1_classification": r["classification"],
                          "stage1_swap_span": r.get("swap_span_sweep_indices"),
                          "stage1_transition_decoh": r.get("transition_decoh")}
                         for r in stage1_pairs}
    except (FileNotFoundError, KeyError) as e:
        print(f"[stage1b] WARNING: Stage 1 pair JSON not loadable ({e}); "
              "stage1 comparison will be empty", file=sys.stderr)
        stage1_by_key = {}

    id_filter = None
    if args.ids:
        a, b = args.ids.split("..", 1)
        id_filter = set(range(int(a), int(b) + 1))

    inv_all = list_fingerprints(args.data_root)
    inv = [r for r in inv_all if (id_filter is None or r["id"] in id_filter)]
    print(f"[stage1b] loaded {len(inv_all)} fingerprints, "
          f"{len(inv)} after id filter ({args.ids or 'no filter'})", file=sys.stderr)

    per_cfg = []
    # Run BOTH literal (S1-axis) and dominant-axis (auto) modes in one pass
    # via two storage buckets per pair, since the only branch is the te/tm
    # construction at the start.
    by_pair_te_S1 = defaultdict(lambda: [None] * N_DECOH)
    by_pair_tm_S1 = defaultdict(lambda: [None] * N_DECOH)
    by_pair_te_AUTO = defaultdict(lambda: [None] * N_DECOH)
    by_pair_tm_AUTO = defaultdict(lambda: [None] * N_DECOH)
    by_pair_circ = defaultdict(lambda: [None] * N_DECOH)
    by_pair_meta = {}

    for i, rec in enumerate(inv):
        key = (rec["id"], rec["drive_idx"])
        di = rec["decoh_idx"]
        rec_out = dict(rec)
        a_s1 = analyze_config_polarization(args.data_root, rec, mode="S1")
        a_auto = analyze_config_polarization(args.data_root, rec, mode="auto")
        if a_s1 is None or a_auto is None:
            rec_out["error"] = "missing or unreadable npy/Stokes"
            per_cfg.append(rec_out)
            continue
        rec_out["s1_axis"] = a_s1
        rec_out["auto_axis"] = a_auto
        per_cfg.append(rec_out)
        by_pair_te_S1[key][di] = a_s1["te_peaks"]
        by_pair_tm_S1[key][di] = a_s1["tm_peaks"]
        by_pair_te_AUTO[key][di] = a_auto["te_peaks"]
        by_pair_tm_AUTO[key][di] = a_auto["tm_peaks"]
        by_pair_circ[key][di] = a_auto["circ_pol_offcomb_median"]
        by_pair_meta[key] = {
            "id": rec["id"], "topology": rec["topology"],
            "drive_idx": rec["drive_idx"], "drive_K": rec["drive_K"],
            "drive_label": rec["drive_label"], "f_drive_hz": rec["f_drive_hz"],
            "axis_used_auto": a_auto["axis_used"],
            "s1_zero_first_decoh": a_s1["s1_zero"],
            "s2_zero_first_decoh": a_s1["s2_zero"],
        }
        if (i + 1) % 100 == 0:
            print(f"[stage1b] processed {i + 1}/{len(inv)}", file=sys.stderr)

    # Per-pair analysis for both modes
    def per_pair_pol(by_pair_te, by_pair_tm, label):
        out = []
        for key in sorted(by_pair_te.keys()):
            meta = by_pair_meta[key]
            te_peaks = by_pair_te[key]
            tm_peaks = by_pair_tm[key]
            te_clusters = cluster_candidate_modes(te_peaks)
            tm_clusters = cluster_candidate_modes(tm_peaks)
            te_dom, te_dom_amps, te_dom_bins = dominant_cluster_per_decoh(
                te_peaks, te_clusters
            )
            tm_dom, tm_dom_amps, tm_dom_bins = dominant_cluster_per_decoh(
                tm_peaks, tm_clusters
            )
            te_cls = classify_pair(te_dom)
            tm_cls = classify_pair(tm_dom)
            modes_cmp = compare_mode_sets(te_clusters, tm_clusters)
            s1_compare = stage1_by_key.get(key, {})
            rec = {
                **meta,
                "pol_mode": label,
                "te_top_clusters": te_clusters[:TOP_N_PEAKS],
                "tm_top_clusters": tm_clusters[:TOP_N_PEAKS],
                "te_pair": te_cls,
                "tm_pair": tm_cls,
                "te_dominant_per_decoh": te_dom,
                "tm_dominant_per_decoh": tm_dom,
                "mode_set_comparison": modes_cmp,
                **s1_compare,
            }
            out.append(rec)
        return out

    s1_pair_records = per_pair_pol(by_pair_te_S1, by_pair_tm_S1, "S1")
    auto_pair_records = per_pair_pol(by_pair_te_AUTO, by_pair_tm_AUTO, "auto")

    # Per-pair circ-pol structure (Question C). |S3|/S0 is the same regardless
    # of mode so compute from by_pair_circ once.
    circ_per_pair = []
    for key in sorted(by_pair_circ.keys()):
        meta = by_pair_meta[key]
        circ_vec = by_pair_circ[key]
        struct = circ_pol_structure(circ_vec)
        circ_per_pair.append({**meta, "circ_pol_per_decoh": circ_vec, **struct})

    # Aggregate verdicts per pol-mode
    def aggregate(pair_records):
        n_total = len(pair_records)
        if not n_total:
            return {}
        n_te_swap = sum(1 for r in pair_records if r["te_pair"]["is_mode_swap"])
        n_tm_swap = sum(1 for r in pair_records if r["tm_pair"]["is_mode_swap"])
        n_either = sum(1 for r in pair_records
                       if r["te_pair"]["is_mode_swap"] or r["tm_pair"]["is_mode_swap"])
        n_both = sum(1 for r in pair_records
                     if r["te_pair"]["is_mode_swap"] and r["tm_pair"]["is_mode_swap"])
        n_te_only = sum(1 for r in pair_records
                        if r["te_pair"]["is_mode_swap"] and not r["tm_pair"]["is_mode_swap"])
        n_tm_only = sum(1 for r in pair_records
                        if r["tm_pair"]["is_mode_swap"] and not r["te_pair"]["is_mode_swap"])
        # Question A: effective mode count distribution
        eff_counts = [r["mode_set_comparison"]["effective_mode_count"]
                      for r in pair_records]
        n_shared_dist = [r["mode_set_comparison"]["n_shared"]
                         for r in pair_records]
        n_te_only_modes = [r["mode_set_comparison"]["n_te_only"]
                           for r in pair_records]
        n_tm_only_modes = [r["mode_set_comparison"]["n_tm_only"]
                           for r in pair_records]
        # Question D: per-shape & per-K stratification
        by_K = stratify(pair_records, "drive_K")
        by_shape = stratify(pair_records, "topology")

        # Question A verdict logic (no retuning, just describe):
        # If median(effective_mode_count) > 3 OR mean(n_te_only + n_tm_only) > 0.5,
        # there is meaningful pol-resolved structure.
        median_eff = float(np.median(eff_counts))
        mean_eff = float(np.mean(eff_counts))
        # Stage 1 mode capacity = 3 (top-N=3 lock). Polarization doubling
        # would mean median_eff = 6 in the strict reading.
        median_te_only_modes = float(np.median(n_te_only_modes))
        median_tm_only_modes = float(np.median(n_tm_only_modes))

        # Stage 1 unpolarized prevalence per Stage 1: 33.33% (12/36).
        STAGE1_PREVALENCE = 12 / 36
        # Question B: did K=3/K=5 unlock under polarization-resolved view?
        K35 = {"3", "5"}
        n_K35 = sum(by_K[k]["n_pairs"] for k in K35 if k in by_K)
        n_K35_te_swap = sum(by_K[k]["n_swap_te"] for k in K35 if k in by_K)
        n_K35_tm_swap = sum(by_K[k]["n_swap_tm"] for k in K35 if k in by_K)
        n_K35_either_swap = sum(by_K[k]["n_either_swap"] for k in K35 if k in by_K)
        K35_te_prev = n_K35_te_swap / n_K35 if n_K35 else 0.0
        K35_tm_prev = n_K35_tm_swap / n_K35 if n_K35 else 0.0
        K35_either_prev = n_K35_either_swap / n_K35 if n_K35 else 0.0

        return {
            "n_total_pairs": n_total,
            "te_swap_prevalence": n_te_swap / n_total,
            "tm_swap_prevalence": n_tm_swap / n_total,
            "either_swap_prevalence": n_either / n_total,
            "both_swap_prevalence": n_both / n_total,
            "te_only_swap_prevalence": n_te_only / n_total,
            "tm_only_swap_prevalence": n_tm_only / n_total,
            "stage1_unpolarized_prevalence": STAGE1_PREVALENCE,
            "n_te_swap": n_te_swap,
            "n_tm_swap": n_tm_swap,
            "n_either_swap": n_either,
            "n_both_swap": n_both,
            "n_te_only_swap": n_te_only,
            "n_tm_only_swap": n_tm_only,
            "effective_mode_count_median": median_eff,
            "effective_mode_count_mean": mean_eff,
            "n_te_only_modes_median": median_te_only_modes,
            "n_tm_only_modes_median": median_tm_only_modes,
            "effective_mode_count_distribution": [int(x) for x in eff_counts],
            "n_shared_distribution": [int(x) for x in n_shared_dist],
            "n_te_only_modes_distribution": [int(x) for x in n_te_only_modes],
            "n_tm_only_modes_distribution": [int(x) for x in n_tm_only_modes],
            "K35_te_swap_prevalence": K35_te_prev,
            "K35_tm_swap_prevalence": K35_tm_prev,
            "K35_either_swap_prevalence": K35_either_prev,
            "K35_n_pairs": n_K35,
            "by_K": by_K,
            "by_shape": by_shape,
        }

    s1_agg = aggregate(s1_pair_records)
    auto_agg = aggregate(auto_pair_records)

    # Question A/B/C/D verdict text (descriptive, no thresholds re-introduced)
    def question_verdicts(agg):
        # A: doubled mode capacity?
        median_eff = agg["effective_mode_count_median"]
        if median_eff >= 5:
            verdict_A = "DOUBLED_CAPACITY (median effective modes >= 5)"
        elif median_eff >= 4:
            verdict_A = "PARTIAL_CAPACITY_EXPANSION (median effective modes 4-4.99)"
        else:
            verdict_A = "NO_CAPACITY_DOUBLING (median effective modes <= 3.99 -- TE and TM mostly share modes)"
        # B: K=3/K=5 unlock?
        stage1_K35 = 0.111  # from Stage 1 verdict text (11.1% K=3 and 11.1% K=5)
        either = agg["K35_either_swap_prevalence"]
        if either >= 0.30:
            verdict_B = (f"K=3/K=5_PASSTHROUGH_UNLOCKS_under_polarization "
                         f"({either*100:.1f}% either-pol vs Stage 1 11.1%)")
        elif either >= stage1_K35 + 0.05:
            verdict_B = (f"K=3/K=5_PARTIAL_UNLOCK "
                         f"({either*100:.1f}% either-pol vs Stage 1 11.1%)")
        else:
            verdict_B = (f"K=3/K=5_PASSTHROUGH_REAL_not_polarization_artifact "
                         f"({either*100:.1f}% either-pol vs Stage 1 11.1%)")
        return {"A": verdict_A, "B": verdict_B}

    s1_verdicts = question_verdicts(s1_agg)
    auto_verdicts = question_verdicts(auto_agg)

    # Question C: aggregate circular-pol structure across pairs
    valid_circ = [r for r in circ_per_pair
                  if r["pearson_corr_with_decoh"] is not None]
    if valid_circ:
        c_corrs = [r["pearson_corr_with_decoh"] for r in valid_circ]
        c_ranges = [r["range_circ"] for r in valid_circ]
        c_max = [r["max_circ"] for r in valid_circ]
        circ_aggregate = {
            "n_pairs_with_valid_circ_curve": len(valid_circ),
            "median_pearson_corr_decoh": float(np.median(c_corrs)),
            "mean_pearson_corr_decoh": float(np.mean(c_corrs)),
            "abs_corr_gt_0p5_count": int(sum(1 for r in c_corrs if abs(r) >= 0.5)),
            "abs_corr_gt_0p3_count": int(sum(1 for r in c_corrs if abs(r) >= 0.3)),
            "median_range_circ": float(np.median(c_ranges)),
            "max_max_circ_across_pairs": float(np.max(c_max)),
            "monotonic_direction_counts": {
                "up": int(sum(1 for r in valid_circ if r["monotonic_direction"] == "up")),
                "down": int(sum(1 for r in valid_circ if r["monotonic_direction"] == "down")),
                "flat": int(sum(1 for r in valid_circ if r["monotonic_direction"] == "flat")),
                "nonmonotonic": int(sum(1 for r in valid_circ if r["monotonic_direction"] == "nonmonotonic")),
            },
        }
        med_abs = float(np.median(np.abs(c_corrs)))
        if med_abs >= 0.5:
            verdict_C = (f"CIRC_POL_STRUCTURED_with_decoh "
                         f"(median |r|={med_abs:.3f}; >= 0.5 threshold)")
        elif med_abs >= 0.3:
            verdict_C = (f"CIRC_POL_WEAK_STRUCTURE_with_decoh "
                         f"(median |r|={med_abs:.3f}; 0.3-0.5 band)")
        else:
            verdict_C = (f"CIRC_POL_NO_STRUCTURE_with_decoh "
                         f"(median |r|={med_abs:.3f}; < 0.3)")
    else:
        circ_aggregate = {"n_pairs_with_valid_circ_curve": 0}
        verdict_C = "INSUFFICIENT_CIRC_POL_DATA"

    # Question D verdict text - per-shape highlights
    def shape_highlight(agg):
        bs = agg["by_shape"]
        # Cuboctahedron and Octahedron / 16-cell are the anchors per task
        target_names = ["Cuboctahedron", "Octahedron", "16-cell"]
        out = {}
        for n in target_names:
            for k in bs:
                if n.lower() in k.lower() and (n != "Octahedron" or "Cubocta" not in k):
                    out[k] = {
                        "swap_prevalence_te": bs[k]["swap_prevalence_te"],
                        "swap_prevalence_tm": bs[k]["swap_prevalence_tm"],
                        "swap_prevalence_either": bs[k]["swap_prevalence_either"],
                        "swap_prevalence_both": bs[k]["swap_prevalence_both"],
                    }
                    break
        return out

    s1_shape_hi = shape_highlight(s1_agg)
    auto_shape_hi = shape_highlight(auto_agg)

    # Verdict D summary
    def verdict_D(shape_hi, stage1_shape_table):
        # stage1_shape_table = {"Cuboctahedron": 0.75, "Octahedron": 0.0, "16-cell": 0.0}
        for k, v in shape_hi.items():
            stage1_val = None
            for sn, sv in stage1_shape_table.items():
                if sn.lower() in k.lower() and (sn != "Octahedron" or "Cubocta" not in k):
                    stage1_val = sv
                    break
            v["stage1_swap_prevalence"] = stage1_val
        # Two-context check:
        cubo_either = next((v["swap_prevalence_either"] for k, v in shape_hi.items()
                            if "cubocta" in k.lower()), None)
        octa_either = next((v["swap_prevalence_either"] for k, v in shape_hi.items()
                            if "octahedron" in k.lower() and "cubocta" not in k.lower()), None)
        c16_either = next((v["swap_prevalence_either"] for k, v in shape_hi.items()
                           if "16-cell" in k.lower()), None)
        msgs = []
        if cubo_either is not None:
            if cubo_either >= 0.75:
                msgs.append(f"Cuboctahedron retains lead under pol ({cubo_either*100:.1f}%)")
            else:
                msgs.append(f"Cuboctahedron weakens under pol ({cubo_either*100:.1f}% vs Stage1 75%)")
        if octa_either is not None:
            if octa_either >= 0.25:
                msgs.append(f"Octahedron UNLOCKS under pol ({octa_either*100:.1f}% vs Stage1 0%)")
            else:
                msgs.append(f"Octahedron stays at 0% under pol ({octa_either*100:.1f}%)")
        if c16_either is not None:
            if c16_either >= 0.25:
                msgs.append(f"16-cell UNLOCKS under pol ({c16_either*100:.1f}% vs Stage1 0%)")
            else:
                msgs.append(f"16-cell stays at 0% under pol ({c16_either*100:.1f}%)")
        return "; ".join(msgs) if msgs else "no data"

    STAGE1_SHAPE = {"Cuboctahedron": 0.75, "Octahedron": 0.0, "16-cell": 0.0}
    s1_verdict_D = verdict_D(s1_shape_hi, STAGE1_SHAPE)
    auto_verdict_D = verdict_D(auto_shape_hi, STAGE1_SHAPE)

    summary = {
        "n_configs_processed": len(per_cfg),
        "n_pairs": len(s1_pair_records),
        "stage1_unpolarized_prevalence": 12 / 36,
        "stage1_K35_prevalence_either": 0.111,
        "stage1_shape_anchors": STAGE1_SHAPE,
        "method_note": (
            "Two polarization-resolved readouts computed: "
            "(1) S1-axis literal task formula TE=(S0+S1)/2, TM=(S0-S1)/2; "
            "(2) auto-axis per-config dominant linear basis (S1 if max|S1| > max|S2| "
            "else S2). 5 of 9 pilot shapes (Tetrahedron, Octahedron, Cuboctahedron, "
            "16-cell, tetra_sp3_distorted) have S1 == 0 by symmetry; for those, "
            "literal S1-axis TE/TM degenerate to S0/2 and reproduce Stage 1 exactly. "
            "auto-axis recovers their pol-resolved structure via S2 (45/135-deg axis). "
            "Both reported for honest-negative comparison."
        ),
        "s1_axis": {
            "aggregate": s1_agg,
            "verdicts": s1_verdicts,
            "verdict_D": s1_verdict_D,
            "shape_highlights": s1_shape_hi,
        },
        "auto_axis": {
            "aggregate": auto_agg,
            "verdicts": auto_verdicts,
            "verdict_D": auto_verdict_D,
            "shape_highlights": auto_shape_hi,
        },
        "circ_pol": {
            "aggregate": circ_aggregate,
            "verdict_C": verdict_C,
        },
    }

    # Write outputs
    with open(os.path.join(args.output_dir, "polarization_resolved_modes.json"), "w") as f:
        json.dump({
            "S1_axis": s1_pair_records,
            "auto_axis": auto_pair_records,
        }, f, indent=2)
    with open(os.path.join(args.output_dir, "by_K_band.json"), "w") as f:
        json.dump({
            "S1_axis": s1_agg["by_K"],
            "auto_axis": auto_agg["by_K"],
        }, f, indent=2)
    with open(os.path.join(args.output_dir, "by_shape.json"), "w") as f:
        json.dump({
            "S1_axis": s1_agg["by_shape"],
            "auto_axis": auto_agg["by_shape"],
        }, f, indent=2)
    with open(os.path.join(args.output_dir, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    with open(os.path.join(args.output_dir, "circ_pol_per_pair.json"), "w") as f:
        json.dump(circ_per_pair, f, indent=2)

    # Human readable summary
    md = []
    md.append("# T-19 v2 Stage 1b - polarization-resolved verdict\n")
    md.append(f"Configs processed: {len(per_cfg)}; pairs: {len(s1_pair_records)}\n")
    md.append("## Question A (doubled mode capacity)\n")
    md.append(f"- S1-axis: {s1_verdicts['A']}")
    md.append(f"- Auto-axis: {auto_verdicts['A']}")
    md.append("")
    md.append("## Question B (K=3/K=5 unlocks?)\n")
    md.append(f"- Stage 1 K=3/K=5 either-pol: 11.1%")
    md.append(f"- S1-axis: {s1_verdicts['B']}")
    md.append(f"- Auto-axis: {auto_verdicts['B']}")
    md.append("")
    md.append("## Question C (circular-pol structure)\n")
    md.append(f"- {verdict_C}")
    md.append("")
    md.append("## Question D (per-shape polarization preference)\n")
    md.append(f"- S1-axis: {s1_verdict_D}")
    md.append(f"- Auto-axis: {auto_verdict_D}")
    md.append("")
    md.append("## Prevalence numbers (auto-axis preferred for honest read)\n")
    md.append("| Pol mode | TE prev | TM prev | Either prev | Both prev | Stage 1 unpol |")
    md.append("|---|---|---|---|---|---|")
    md.append(f"| S1-axis | {s1_agg['te_swap_prevalence']*100:.1f}% | "
              f"{s1_agg['tm_swap_prevalence']*100:.1f}% | "
              f"{s1_agg['either_swap_prevalence']*100:.1f}% | "
              f"{s1_agg['both_swap_prevalence']*100:.1f}% | 33.3% |")
    md.append(f"| Auto-axis | {auto_agg['te_swap_prevalence']*100:.1f}% | "
              f"{auto_agg['tm_swap_prevalence']*100:.1f}% | "
              f"{auto_agg['either_swap_prevalence']*100:.1f}% | "
              f"{auto_agg['both_swap_prevalence']*100:.1f}% | 33.3% |")

    with open(os.path.join(args.output_dir, "summary.md"), "w") as f:
        f.write("\n".join(md) + "\n")

    print(json.dumps({
        "n_pairs": len(s1_pair_records),
        "S1_axis": {
            "te_prev": s1_agg["te_swap_prevalence"],
            "tm_prev": s1_agg["tm_swap_prevalence"],
            "either_prev": s1_agg["either_swap_prevalence"],
            "both_prev": s1_agg["both_swap_prevalence"],
            "K35_either_prev": s1_agg["K35_either_swap_prevalence"],
            "median_eff_mode_count": s1_agg["effective_mode_count_median"],
            "verdict_A": s1_verdicts["A"],
            "verdict_B": s1_verdicts["B"],
            "verdict_D": s1_verdict_D,
        },
        "auto_axis": {
            "te_prev": auto_agg["te_swap_prevalence"],
            "tm_prev": auto_agg["tm_swap_prevalence"],
            "either_prev": auto_agg["either_swap_prevalence"],
            "both_prev": auto_agg["both_swap_prevalence"],
            "K35_either_prev": auto_agg["K35_either_swap_prevalence"],
            "median_eff_mode_count": auto_agg["effective_mode_count_median"],
            "verdict_A": auto_verdicts["A"],
            "verdict_B": auto_verdicts["B"],
            "verdict_D": auto_verdict_D,
        },
        "circ_pol_verdict_C": verdict_C,
    }, indent=2))


if __name__ == "__main__":
    main()
