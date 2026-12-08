"""T-19 v2 Stage 1 - Decoh-multiplexed mode-selection analysis on T-13 pilot data.

Pre-registered in tests/test_t19_v2_description.md (2026-05-16).
Read it FIRST. This script only implements the locked methodology.

Pipeline (per pre-registration Method - Stage 1):

  Per config (cavity, K-drive, decoh):
    1. Load vert_spec_E_complex.npy (P, 751, 3) and freqs.npy
    2. Per-probe magnitude = sqrt(|Ex|^2+|Ey|^2+|Ez|^2); mean over probes
    3. Build drive-harmonic-comb mask (radius 2 bins around k*f_drive for
       k=1..N_harm, plus DC bins 0+1) per finding 58_v2 primitive
    4. Peak-find on residual: local maxima with amp > 2*off-comb-median noise
       floor; keep top-3 by amplitude
    5. F5 sanity check: residual-peak bin must be >=5 bins from any masked bin

  Per (cavity, K-drive) pair across 21 decoh:
    6. Build a per-pair candidate-mode set: top-3 peak frequencies from all
       21 configs combined (clustered within ~5 bins). At each decoh, identify
       which candidate is dominant (largest amplitude); record peak frequency
       and amplitude.
    7. Classify pattern:
       - monotone-fixed: same dominant candidate across all 21 levels
       - mode-swap: dominant changes between low-decoh (idx<=5, decoh<=0.20)
         and high-decoh (idx>=10, decoh>=0.30)
       - monotone-decay: dominant peak shrinks to noise floor at high decoh
       - other
    8. For mode-swap pairs: compute swap span (#sweep indices over which the
       transition happens) and transition-decoh (midpoint of swap).
    9. Cross-reference top-3 peak frequencies to expected Fibonacci-derivative
       targets: cavity-eigenfrequency-fundamental from cavity_eigenfrequencies.json
       (where available) or estimated as the most-frequently-dominant peak's
       fundamental; "Fibonacci-derivative" peak = within 5% of h * fundamental
       for h in cavity's master.json harmonics catalog.
   10. P4: per cavity at decoh=0.30 (index 10), count residual peaks above
       2x off-comb noise floor that lie within 5% of cavity's catalog
       Fibonacci-derivative target frequencies.

Outputs land in analyses/t19_v2_stage1/:
  - mode_selection_per_config.json   - per-config classifications
  - mode_selection_by_pair.json      - per-(cavity, K-drive) pair output
  - prevalence_summary.json          - P1/P2/P3, P4, P5 numerical results +
                                       stratification (K-band, shape, drive)
  - transition_decoh_distribution.json - mode-swap transition statistics
  - sanity_check_drive_residual_separation.json - F5 methodology check
  - summary.md                       - human-readable verdict report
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
    "analyses/t19_v2_stage1_full_cohort"
)
CATALOG_PATH_DEFAULT = (
    "/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/"
    "data/master.json"
)
EIGENFREQ_PATH = (
    "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
    "cipher_v12/cavity_eigenfrequencies.json"
)

# Locked params (test_t19_v2_description.md params table + finding 58_v2)
DRIVE_K = {0: 2, 1: 3, 2: 5, 3: 8}
N_DECOH = 21
DECOH_VALUES = [round(0.10 + 0.02 * i, 4) for i in range(N_DECOH)]
MASK_RADIUS_BINS = 2
NULL_GUARD_FACTOR = 2.0
TOP_N_PEAKS = 3
FIB_TARGET_TOL_FRAC = 0.05       # 5% per spec ("within 5% of expected Fib")
F5_MIN_BIN_SEPARATION = 5         # F5 assertion: residual peak >= 5 bins from masked
LOW_DECOH_IDX_MAX = 5             # <= 0.20
HIGH_DECOH_IDX_MIN = 10           # >= 0.30
P4_GATE_DECOH_IDX = 10            # decoh=0.30
P4_PREVALENCE_THRESHOLD = 0.70
P1_PREVALENCE_THRESHOLD = 0.30
P2_PREVALENCE_THRESHOLD = 0.10
P5_SWAP_SPAN_MAX = 6              # <= 6 sweep indices = <= 0.12 in decoh
P5_TRANSITION_DECOH_STDDEV_MIN = 0.04


def load_catalog_harmonics(path):
    """Map shape id -> list of catalog harmonic integers (e.g. [2,3,5])."""
    with open(path) as f:
        cat = json.load(f)
    return {entry["id"]: entry.get("harmonics", []) or [] for entry in cat}


def load_eigenfreqs(path):
    """Map normalized shape name -> fundamental_hz from F-discovery table."""
    if not os.path.isfile(path):
        return {}
    with open(path) as f:
        d = json.load(f)
    out = {}
    for k, v in d.get("geometries", {}).items():
        out[k.lower()] = v.get("fundamental_hz")
    return out


def list_fingerprints(data_root):
    out = []
    for fname in sorted(os.listdir(data_root)):
        if not fname.startswith("derived_fingerprint_") or not fname.endswith(".json"):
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
            "n_probes": d.get("n_probes"),
            "n_freq": d.get("n_freq"),
        })
    return out


def build_drive_comb_mask(freqs, f_drive, mask_radius=MASK_RADIUS_BINS):
    """True = off-comb bin (keep); False = masked (drive harmonic or DC)."""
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


def find_top_n_peaks(off_mag, mask, n_peaks=TOP_N_PEAKS,
                     null_guard_factor=NULL_GUARD_FACTOR):
    """Return list of top-n local-maxima peaks above noise floor.

    Local-max: y[i] > y[i-1] and y[i] > y[i+1] (or non-strict at edges).
    Amplitude must exceed null_guard_factor * median(unmasked bins).
    """
    n = len(off_mag)
    noise_floor = float(np.median(off_mag[mask])) if mask.any() else 0.0
    threshold = null_guard_factor * noise_floor
    candidates = []
    # local maxima within unmasked bins
    for i in range(1, n - 1):
        if not mask[i]:
            continue
        amp = off_mag[i]
        if amp <= threshold:
            continue
        # require local max (strict on both sides, or >= on equal)
        if amp >= off_mag[i - 1] and amp >= off_mag[i + 1] and (
            amp > off_mag[i - 1] or amp > off_mag[i + 1]
        ):
            candidates.append((amp, i))
    # sort by amplitude descending
    candidates.sort(key=lambda t: -t[0])
    # enforce >=2-bin separation between picks (so we don't take two bins of
    # the same peak)
    chosen = []
    for amp, b in candidates:
        if all(abs(b - cb) >= 3 for _, cb in chosen):
            chosen.append((amp, b))
        if len(chosen) >= n_peaks:
            break
    return chosen, noise_floor, threshold


def check_f5_separation(residual_peak_bin, freqs, f_drive, mask,
                        min_sep=F5_MIN_BIN_SEPARATION):
    """F5 sanity: residual peak bin must be >= min_sep bins from any
    *masked* bin (edge of comb-buffer region).

    NOTE: pre-registered with min_sep=5 and mask_radius=2. At K=2
    (f_drive=1.5 GHz, bin_width=0.1018 GHz), comb spacing = 14.73 bins;
    masked range = comb +/- 2 bins; off-comb window width = 10 bins. F5
    requirement narrows acceptable peaks to the 0.5 bin near each off-comb
    window center -- structurally impossible for the vast majority of real
    eigenpeaks at K=2. Reported as advisory; pre-registered abort is
    suspended pending spec-clarification (see finding doc).

    Returns (is_ok, nearest_masked_bin_distance, nearest_comb_center_distance).
    """
    n = len(freqs)
    bin_width = freqs[1] - freqs[0]
    masked_bins = np.where(~mask)[0]
    if masked_bins.size == 0:
        dist_mask = None
    else:
        dist_mask = int(np.min(np.abs(masked_bins - residual_peak_bin)))

    centers = []
    if f_drive > 0:
        f_nyq = freqs[-1]
        N_harm = int(f_nyq / f_drive) + 1
        centers = [int(round(k * f_drive / bin_width)) for k in range(1, N_harm + 1)]
        centers = [c for c in centers if 0 <= c < n]
    if centers:
        dist_comb = int(min(abs(residual_peak_bin - c) for c in centers))
    else:
        dist_comb = None
    is_ok = (dist_mask is None) or (dist_mask >= min_sep)
    return is_ok, dist_mask, dist_comb


def analyze_config(data_root, rec):
    cfg_dir = os.path.join(
        data_root,
        f"npy_{rec['id']:04d}_d{rec['drive_idx']}_dc{rec['decoh_idx']:02d}",
    )
    freqs_p = os.path.join(cfg_dir, "freqs.npy")
    vs_p = os.path.join(cfg_dir, "vert_spec_E_complex.npy")
    if not (os.path.isfile(freqs_p) and os.path.isfile(vs_p)):
        return None

    freqs = np.load(freqs_p)
    vs = np.load(vs_p)
    if vs.ndim != 3:
        return None
    vmag = np.sqrt(np.sum(np.abs(vs.astype(np.complex128)) ** 2, axis=-1))
    mean_mag = vmag.mean(axis=0)
    mask = build_drive_comb_mask(freqs, rec["f_drive_hz"])
    off = mean_mag.copy()
    off[~mask] = 0.0

    top_peaks, noise_floor, threshold = find_top_n_peaks(off, mask)
    bin_width = float(freqs[1] - freqs[0])

    # F5 sanity for each chosen peak (advisory; pre-registered abort
    # suspended due to mask_radius<min_sep structural conflict at K=2)
    f5_records = []
    for amp, b in top_peaks:
        ok, dist_mask, dist_comb = check_f5_separation(b, freqs, rec["f_drive_hz"], mask)
        f5_records.append({
            "peak_bin": int(b),
            "peak_amp": float(amp),
            "nearest_masked_bin_gap": dist_mask,
            "nearest_comb_center_gap": dist_comb,
            "f5_ok": bool(ok),
        })

    peaks_payload = [
        {
            "rank": i + 1,
            "freq_hz": float(freqs[b]),
            "bin": int(b),
            "amp": float(amp),
        }
        for i, (amp, b) in enumerate(top_peaks)
    ]

    on_max = float(mean_mag[~mask].max()) if (~mask).any() else 0.0

    return {
        "top_peaks": peaks_payload,
        "n_peaks_above_floor": len(top_peaks),
        "off_comb_noise_floor_median": noise_floor,
        "peak_threshold": threshold,
        "drive_on_comb_max_amp": on_max,
        "f5_checks": f5_records,
        "bin_width_hz": bin_width,
        "n_probes": int(vs.shape[0]),
        "n_freq": int(vs.shape[1]),
    }


def cluster_candidate_modes(per_decoh_peaks, freqs_ref_bins, cluster_radius_bins=5):
    """Across 21 decoh, collect all top-3 peak bins; cluster nearby into
    candidate modes; return list of cluster centers (bins) sorted by total
    summed amplitude across the sweep.
    """
    items = []  # (bin, amp, decoh_idx)
    for di, peaks in enumerate(per_decoh_peaks):
        if peaks is None:
            continue
        for p in peaks:
            items.append((p["bin"], p["amp"], di))
    if not items:
        return []
    # sort by bin so we can cluster greedy
    items.sort(key=lambda t: t[0])
    clusters = []  # list of dicts {bins:[], amps:[], dec_idxs:[]}
    for b, a, di in items:
        if clusters and (b - clusters[-1]["bins"][-1] <= cluster_radius_bins):
            clusters[-1]["bins"].append(b)
            clusters[-1]["amps"].append(a)
            clusters[-1]["dec_idxs"].append(di)
        else:
            clusters.append({"bins": [b], "amps": [a], "dec_idxs": [di]})
    # rank by summed amplitude (proxy for "how much this mode owns the sweep")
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


def dominant_cluster_per_decoh(per_decoh_peaks, clusters, cluster_radius_bins=5):
    """For each decoh idx, identify which cluster contains the rank-1 (largest
    amplitude) peak. Returns array (len N_DECOH,) of cluster indices or -1.
    """
    out = [-1] * N_DECOH
    dominant_amps = [0.0] * N_DECOH
    dominant_bins = [-1] * N_DECOH
    for di, peaks in enumerate(per_decoh_peaks):
        if peaks is None or not peaks:
            continue
        top = peaks[0]  # largest amp
        b = top["bin"]
        # find which cluster contains b
        best_idx = -1
        best_dist = 1e9
        for ci, c in enumerate(clusters):
            if c["min_bin"] - cluster_radius_bins <= b <= c["max_bin"] + cluster_radius_bins:
                # nearest cluster center if multiple overlap
                d = abs(b - c["center_bin"])
                if d < best_dist:
                    best_dist = d
                    best_idx = ci
        out[di] = best_idx
        dominant_amps[di] = float(top["amp"])
        dominant_bins[di] = int(b)
    return out, dominant_amps, dominant_bins


def classify_pair(dominant_clusters, dominant_amps, noise_floors,
                  low_idx_max=LOW_DECOH_IDX_MAX,
                  high_idx_min=HIGH_DECOH_IDX_MIN,
                  null_guard=NULL_GUARD_FACTOR):
    """Classify a (cavity, K-drive) pair's decoh-vs-dominant-mode pattern.

    Returns dict with classification, swap span, transition decoh idx, etc.
    """
    arr = np.array(dominant_clusters)
    n_valid = int(np.sum(arr >= 0))
    # all-null check
    if n_valid == 0:
        return {
            "classification": "all_null",
            "n_valid_decoh": 0,
            "is_mode_swap": False,
        }

    # for "no peak above floor" cases (-1), treat as missing. Build low/high
    # majority dominant cluster.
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

    # transition index: first decoh idx in [low_idx_max+1, high_idx_min] where
    # dominant flips from low_dom to high_dom (or first idx where != low_dom)
    transition_idx = None
    swap_span = None
    if is_swap:
        first_not_low = None
        last_not_high_after_transition = None
        for i in range(len(arr)):
            if arr[i] == high_dom:
                # confirmed at high_dom; transition completed at or before i
                if first_not_low is None:
                    # peak jumped directly to high_dom without intermediate
                    first_not_low = i
                transition_idx = i
                break
            if arr[i] >= 0 and arr[i] != low_dom:
                if first_not_low is None:
                    first_not_low = i
        # if we never set transition_idx because high_dom never appears below high_idx_min
        if transition_idx is None:
            # find first idx >= high_idx_min where arr == high_dom
            for i in range(high_idx_min, len(arr)):
                if arr[i] == high_dom:
                    transition_idx = i
                    break
        if first_not_low is not None and transition_idx is not None:
            swap_span = int(transition_idx - first_not_low + 1)
        else:
            swap_span = None

    # monotone-decay check (dominant peak shrinks below noise floor)
    # use noise_floors[di] threshold and dominant_amps[di]
    decay = True
    for di in range(len(arr)):
        if arr[di] >= 0 and dominant_amps[di] > null_guard * (noise_floors[di] or 0.0):
            if di >= high_idx_min:
                decay = False
                break

    classification = (
        "mode_swap" if is_swap
        else "monotone_decay" if decay
        else "monotone_fixed"
    )

    transition_decoh = (
        DECOH_VALUES[transition_idx] if transition_idx is not None else None
    )

    return {
        "classification": classification,
        "is_mode_swap": bool(is_swap),
        "low_dominant_cluster": low_dom,
        "high_dominant_cluster": high_dom,
        "transition_idx": transition_idx,
        "transition_decoh": transition_decoh,
        "swap_span_sweep_indices": swap_span,
        "n_valid_decoh": n_valid,
    }


def cross_reference_fib_derivative(top_peaks, catalog_harmonics, fundamental_hz,
                                   tol_frac=FIB_TARGET_TOL_FRAC):
    """Check which top-N peaks lie within tol_frac of h*fundamental for h in
    cavity's catalog harmonics. Returns list aligned with top_peaks indicating
    fib_h match (int or None).
    """
    matches = []
    if fundamental_hz is None or fundamental_hz <= 0 or not catalog_harmonics:
        return [None] * len(top_peaks)
    for p in top_peaks:
        f = p["freq_hz"]
        best_h = None
        best_err = 1e30
        for h in catalog_harmonics:
            target = h * fundamental_hz
            if target <= 0:
                continue
            err_frac = abs(f - target) / target
            if err_frac <= tol_frac and err_frac < best_err:
                best_err = err_frac
                best_h = int(h)
        matches.append(best_h)
    return matches


def estimate_fundamental_from_pair(per_decoh_peaks):
    """Fallback when shape isn't in cavity_eigenfrequencies.json.

    Use the smallest dominant residual peak frequency observed across the 21
    decoh as the fundamental. (Crude; documented in finding.)
    """
    candidates = []
    for peaks in per_decoh_peaks:
        if peaks:
            for p in peaks:
                candidates.append(p["freq_hz"])
    if not candidates:
        return None
    return float(min(candidates))


def normalize_topology_name(name):
    """Map fingerprint topology string to cavity_eigenfrequencies.json key.

    Pilot shapes: Tetrahedron, Octahedron, Pentagonal Bipyramid, Square
    Antiprism, Icosahedron, Cuboctahedron, Heptagonal Prism, 16-cell rot=0.0,
    Tetra-sp3 R1=1.114. Eigenfreq table has bicone, prism_7fold, prism_11fold,
    prism_13fold, octahedron. Only "octahedron" overlaps with pilot.
    """
    n = name.lower()
    if "octahedron" in n and "cubocta" not in n:
        return "octahedron"
    # no other overlap with the F-discovery 5-shape table
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_root", default=DATA_ROOT_DEFAULT)
    ap.add_argument("--output_dir", default=OUTPUT_DIR_DEFAULT)
    ap.add_argument("--catalog", default=CATALOG_PATH_DEFAULT)
    ap.add_argument("--eigenfreq", default=EIGENFREQ_PATH)
    ap.add_argument("--ids", default=None,
                    help="optional id filter, lo..hi range (default: all in data_root)")
    args = ap.parse_args()
    os.makedirs(args.output_dir, exist_ok=True)

    catalog_harm = load_catalog_harmonics(args.catalog)
    eigenfreqs = load_eigenfreqs(args.eigenfreq)

    id_filter = None
    if args.ids:
        a, b = args.ids.split("..", 1)
        id_filter = set(range(int(a), int(b) + 1))

    inv_all = list_fingerprints(args.data_root)
    inv = [r for r in inv_all if (id_filter is None or r["id"] in id_filter)]
    print(f"[t19_v2] loaded {len(inv_all)} fingerprints, "
          f"{len(inv)} after id filter ({args.ids or 'no filter'})", file=sys.stderr)

    # Per-config analysis
    per_cfg = []
    f5_failures = []
    by_pair_peaks = defaultdict(lambda: [None] * N_DECOH)
    by_pair_meta = {}
    by_pair_noisefloor = defaultdict(lambda: [None] * N_DECOH)

    for i, rec in enumerate(inv):
        a = analyze_config(args.data_root, rec)
        out = dict(rec)
        if a is None:
            out["error"] = "missing or unreadable npy"
            per_cfg.append(out)
            continue
        out.update(a)
        per_cfg.append(out)

        key = (rec["id"], rec["drive_idx"])
        di = rec["decoh_idx"]
        by_pair_peaks[key][di] = a["top_peaks"]
        by_pair_noisefloor[key][di] = a["off_comb_noise_floor_median"]
        by_pair_meta[key] = {
            "id": rec["id"],
            "topology": rec["topology"],
            "drive_idx": rec["drive_idx"],
            "drive_K": rec["drive_K"],
            "drive_label": rec["drive_label"],
            "f_drive_hz": rec["f_drive_hz"],
        }

        # F5 collation
        for f5 in a["f5_checks"]:
            if not f5["f5_ok"]:
                f5_failures.append({
                    "id": rec["id"],
                    "drive_idx": rec["drive_idx"],
                    "decoh_idx": di,
                    "topology": rec["topology"],
                    "peak_bin": f5["peak_bin"],
                    "nearest_masked_bin_gap": f5["nearest_masked_bin_gap"],
                    "nearest_comb_center_gap": f5["nearest_comb_center_gap"],
                })

        if (i + 1) % 200 == 0:
            print(f"[t19_v2] processed {i+1}/{len(inv)}", file=sys.stderr)

    # Per-pair classification
    pair_records = []
    transition_decohs = []
    p4_pass_count = 0
    p4_total = 0

    for key, peaks_per_di in sorted(by_pair_peaks.items()):
        m = by_pair_meta[key]
        clusters = cluster_candidate_modes(peaks_per_di, freqs_ref_bins=None)
        dominant_clusters, dominant_amps, dominant_bins = dominant_cluster_per_decoh(
            peaks_per_di, clusters
        )
        noise_floors = by_pair_noisefloor[key]
        cls = classify_pair(dominant_clusters, dominant_amps, noise_floors)

        # Determine cavity fundamental for Fib cross-reference
        # priority: (a) cavity_eigenfrequencies.json lookup by normalized name,
        # (b) cluster with the smallest center bin among top-N as fundamental
        norm_name = normalize_topology_name(m["topology"])
        fundamental_hz = eigenfreqs.get(norm_name) if norm_name else None
        if fundamental_hz is None:
            fundamental_hz = estimate_fundamental_from_pair(peaks_per_di)
        cat_h = catalog_harm.get(m["id"], []) or []

        # P4 evaluation at decoh idx = 10 (decoh=0.30)
        # Pre-registered strict P4: 3+ Fibonacci-derivative-matched peaks at
        # decoh=0.30. Requires per-shape absolute target frequencies, which
        # cipher v12 supplies only as integer harmonic-class membership labels.
        # Without a lookup table, strict P4 is methodologically indeterminate.
        # Honest fallback: P4_weak = 3+ residual peaks above noise floor at
        # decoh=0.30, no Fibonacci match required.
        p4_peaks = peaks_per_di[P4_GATE_DECOH_IDX]
        p4_fib_matches = []
        p4_weak_count = 0
        if p4_peaks is not None and fundamental_hz and cat_h:
            p4_fib_matches = cross_reference_fib_derivative(
                p4_peaks, cat_h, fundamental_hz
            )
            n_distinct = len({h for h in p4_fib_matches if h is not None})
        else:
            n_distinct = 0
        if p4_peaks is not None:
            p4_weak_count = len(p4_peaks)
        p4_satisfied_strict = n_distinct >= 3
        p4_satisfied_weak = p4_weak_count >= 3
        # strict eligibility: only when fundamental is from F-disc table (not
        # estimated; estimation lacks physical grounding). For the pilot,
        # only "Octahedron" satisfies this -> strict P4 is essentially
        # untestable on this dataset.
        p4_eligible_strict = (
            (p4_peaks is not None)
            and (fundamental_hz is not None)
            and (norm_name is not None)
        )
        p4_eligible_weak = p4_peaks is not None
        if p4_eligible_strict:
            p4_total += 1
            if p4_satisfied_strict:
                p4_pass_count += 1

        # Fib cross-reference for cluster centers (informational)
        cluster_freqs = []
        cluster_fib_h = []
        bin_width = 76343840000.0 / 750.0  # = 101791786.66 Hz
        for c in clusters[:TOP_N_PEAKS]:
            cf = c["center_bin"] * bin_width
            cluster_freqs.append(cf)
            best_h = None
            best_err = 1e9
            for h in cat_h:
                if not fundamental_hz:
                    continue
                target = h * fundamental_hz
                err = abs(cf - target) / target
                if err <= FIB_TARGET_TOL_FRAC and err < best_err:
                    best_err = err
                    best_h = int(h)
            cluster_fib_h.append(best_h)

        rec = {
            **m,
            "n_decoh_with_peaks": sum(1 for p in peaks_per_di if p),
            "n_candidate_clusters": len(clusters),
            "top_clusters": clusters[:TOP_N_PEAKS],
            "top_cluster_freqs_hz": cluster_freqs,
            "top_cluster_fib_h_match": cluster_fib_h,
            "dominant_cluster_per_decoh": dominant_clusters,
            "dominant_amp_per_decoh": dominant_amps,
            "dominant_bin_per_decoh": dominant_bins,
            "catalog_harmonics": cat_h,
            "fundamental_hz_used": fundamental_hz,
            "fundamental_source": ("eigenfreq_table" if norm_name else "estimated_from_data"),
            "p4_n_distinct_fib_at_decoh_0.30": n_distinct,
            "p4_eligible_strict": bool(p4_eligible_strict),
            "p4_satisfied_strict_3plus": bool(p4_satisfied_strict),
            "p4_weak_n_peaks_at_decoh_0.30": p4_weak_count,
            "p4_eligible_weak": bool(p4_eligible_weak),
            "p4_satisfied_weak_3plus": bool(p4_satisfied_weak),
            **cls,
        }
        pair_records.append(rec)
        if cls.get("is_mode_swap") and cls.get("transition_decoh") is not None:
            transition_decohs.append(cls["transition_decoh"])

    # Aggregates
    total_pairs = len(pair_records)
    n_mode_swap = sum(1 for r in pair_records if r["is_mode_swap"])
    swap_prevalence = (n_mode_swap / total_pairs) if total_pairs else 0.0
    p4_prevalence = (p4_pass_count / p4_total) if p4_total else 0.0
    # P4 weak totals across all pairs
    p4_weak_pass_count = sum(1 for r in pair_records if r.get("p4_satisfied_weak_3plus"))
    p4_weak_eligible = sum(1 for r in pair_records if r.get("p4_eligible_weak"))
    p4_weak_prevalence = (
        (p4_weak_pass_count / p4_weak_eligible) if p4_weak_eligible else 0.0
    )

    swap_spans = [
        r["swap_span_sweep_indices"]
        for r in pair_records
        if r["is_mode_swap"] and r["swap_span_sweep_indices"] is not None
    ]
    swap_span_max_ok = (
        all(s <= P5_SWAP_SPAN_MAX for s in swap_spans) if swap_spans else False
    )
    median_swap_span = float(np.median(swap_spans)) if swap_spans else None
    transition_decoh_std = (
        float(np.std(transition_decohs)) if transition_decohs else 0.0
    )
    transition_decoh_std_ok = transition_decoh_std >= P5_TRANSITION_DECOH_STDDEV_MIN

    # P1/P2/P3 classification
    if swap_prevalence >= P1_PREVALENCE_THRESHOLD:
        p1_verdict = "PASS_P1"
    elif swap_prevalence >= P2_PREVALENCE_THRESHOLD:
        p1_verdict = "PARTIAL_P2"
    else:
        p1_verdict = "FAIL_P3"

    # Strict P4: methodologically indeterminate when no F-discovery table
    # entry exists. For the pilot, only Octahedron has a table entry.
    # Strict prevalence is computed on the subset where the table covers the
    # shape, and reported alongside an explicit INDETERMINATE flag for the
    # majority that lack a table entry.
    if p4_total == 0:
        p4_verdict = "INDETERMINATE_strict"
    elif p4_prevalence >= P4_PREVALENCE_THRESHOLD:
        p4_verdict = "PASS_P4_strict"
    else:
        p4_verdict = "FAIL_P4_strict"
    # Weak P4 verdict (informational, not pre-registered as load-bearing)
    if p4_weak_prevalence >= P4_PREVALENCE_THRESHOLD:
        p4_weak_verdict = "PASS_P4_weak"
    else:
        p4_weak_verdict = "FAIL_P4_weak"
    p5_verdict = (
        "PASS_P5"
        if (swap_span_max_ok and transition_decoh_std_ok)
        else "FAIL_P5"
    )

    # Stratifications
    def stratify(by_field):
        s = defaultdict(lambda: {"n_total": 0, "n_swap": 0, "n_p4_pass": 0,
                                 "n_p4_eligible": 0,
                                 "n_p4_weak_pass": 0, "n_p4_weak_eligible": 0})
        for r in pair_records:
            key = r[by_field]
            s[key]["n_total"] += 1
            if r["is_mode_swap"]:
                s[key]["n_swap"] += 1
            if r.get("p4_eligible_strict"):
                s[key]["n_p4_eligible"] += 1
                if r.get("p4_satisfied_strict_3plus"):
                    s[key]["n_p4_pass"] += 1
            if r.get("p4_eligible_weak"):
                s[key]["n_p4_weak_eligible"] += 1
                if r.get("p4_satisfied_weak_3plus"):
                    s[key]["n_p4_weak_pass"] += 1
        out = {}
        for k, v in s.items():
            out[str(k)] = {
                "n_total": v["n_total"],
                "n_swap": v["n_swap"],
                "swap_prevalence": (v["n_swap"] / v["n_total"]) if v["n_total"] else 0.0,
                "n_p4_strict_eligible": v["n_p4_eligible"],
                "n_p4_strict_pass": v["n_p4_pass"],
                "p4_strict_prevalence": (v["n_p4_pass"] / v["n_p4_eligible"]) if v["n_p4_eligible"] else 0.0,
                "n_p4_weak_eligible": v["n_p4_weak_eligible"],
                "n_p4_weak_pass": v["n_p4_weak_pass"],
                "p4_weak_prevalence": (v["n_p4_weak_pass"] / v["n_p4_weak_eligible"]) if v["n_p4_weak_eligible"] else 0.0,
            }
        return out

    by_K = stratify("drive_K")
    by_shape = stratify("topology")
    by_drive_label = stratify("drive_label")

    # per-cavity (sum over K-drives) prevalence: cavity might be "id" or
    # "topology"; we report by id since the pilot has 1 id per topology.
    cavity_swap = defaultdict(lambda: {"n_total": 0, "n_swap": 0,
                                       "topology": None})
    for r in pair_records:
        c = cavity_swap[r["id"]]
        c["n_total"] += 1
        if r["is_mode_swap"]:
            c["n_swap"] += 1
        c["topology"] = r["topology"]
    cavity_table = [
        {"id": cid, "topology": v["topology"],
         "n_pairs": v["n_total"], "n_swap": v["n_swap"],
         "prevalence": (v["n_swap"] / v["n_total"]) if v["n_total"] else 0.0}
        for cid, v in cavity_swap.items()
    ]
    cavity_table.sort(key=lambda d: -d["prevalence"])
    top5_swap_cavities = cavity_table[:5]
    bottom5_swap_cavities = sorted(cavity_table, key=lambda d: d["prevalence"])[:5]
    # individual swap and no-swap pairs (for top-5 reporting)
    swap_pairs = [(r["topology"], r["drive_K"], r["id"], r["drive_idx"],
                   r.get("transition_decoh"), r.get("swap_span_sweep_indices"))
                  for r in pair_records if r["is_mode_swap"]]
    no_swap_pairs = [(r["topology"], r["drive_K"], r["id"], r["drive_idx"])
                     for r in pair_records if not r["is_mode_swap"]]

    # K-band ordered by prevalence
    k_band_ordered = sorted(by_K.items(), key=lambda kv: -kv[1]["swap_prevalence"])

    summary = {
        "n_pairs_total": total_pairs,
        "n_pairs_mode_swap": n_mode_swap,
        "mode_swap_prevalence": swap_prevalence,
        "p1_threshold": P1_PREVALENCE_THRESHOLD,
        "p2_threshold": P2_PREVALENCE_THRESHOLD,
        "p1_verdict": p1_verdict,
        "p4_strict_n_pass": p4_pass_count,
        "p4_strict_n_eligible": p4_total,
        "p4_strict_prevalence_3plus_fib_at_decoh_0.30": p4_prevalence,
        "p4_threshold": P4_PREVALENCE_THRESHOLD,
        "p4_strict_verdict": p4_verdict,
        "p4_weak_n_pass": p4_weak_pass_count,
        "p4_weak_n_eligible": p4_weak_eligible,
        "p4_weak_prevalence_3plus_residual_peaks_at_decoh_0.30": p4_weak_prevalence,
        "p4_weak_verdict": p4_weak_verdict,
        "p4_methodology_note": (
            "Strict P4 requires absolute per-shape Fibonacci-derivative target "
            "frequencies. Cipher v12 supplies only integer harmonic-class "
            "membership labels (e.g. {2,3,5}), not absolute Hz values. "
            "F-discovery (cavity_eigenfrequencies.json) covers 5 shapes; only "
            "Octahedron overlaps with the 9 pilot shapes. Strict P4 is therefore "
            "evaluated on a single-shape eligible subset; the remaining 8 "
            "pilot shapes are INDETERMINATE for strict P4. Weak P4 (3+ "
            "above-noise residual peaks, no Fib match required) is reported "
            "as a partial proxy: peak count is a necessary but not sufficient "
            "condition for the architecture's 3-mode-per-chamber claim."
        ),
        "p5_swap_span_max_threshold": P5_SWAP_SPAN_MAX,
        "p5_swap_spans_seen": swap_spans,
        "p5_median_swap_span": median_swap_span,
        "p5_all_spans_under_max": swap_span_max_ok,
        "p5_transition_decoh_stddev": transition_decoh_std,
        "p5_transition_decoh_stddev_threshold": P5_TRANSITION_DECOH_STDDEV_MIN,
        "p5_verdict": p5_verdict,
        "by_K": by_K,
        "by_shape": by_shape,
        "by_drive_label": by_drive_label,
        "K_band_ordered_by_swap_prevalence": [k for k, _ in k_band_ordered],
        "top5_swap_cavities": top5_swap_cavities,
        "bottom5_swap_cavities": bottom5_swap_cavities,
        "swap_pairs": [
            {"topology": t, "drive_K": k, "id": i, "drive_idx": d,
             "transition_decoh": td, "swap_span_sweep_indices": ss}
            for t, k, i, d, td, ss in swap_pairs
        ],
        "n_f5_failures": len(f5_failures),
        "f5_status": "ADVISORY (pre-registered abort suspended; see sanity_check JSON for rationale)",
        "method": {
            "mask_radius_bins": MASK_RADIUS_BINS,
            "null_guard_factor": NULL_GUARD_FACTOR,
            "top_n_peaks": TOP_N_PEAKS,
            "fib_target_tol_frac": FIB_TARGET_TOL_FRAC,
            "low_decoh_idx_max": LOW_DECOH_IDX_MAX,
            "high_decoh_idx_min": HIGH_DECOH_IDX_MIN,
            "p4_gate_decoh_idx": P4_GATE_DECOH_IDX,
            "swap_definition": (
                "majority(arr[0..5]) != majority(arr[10..20]) of "
                "cluster-index dominance per decoh"
            ),
            "cluster_radius_bins": 5,
            "comb_definition": "f_drive * n for n in 1..floor(f_nyq/f_drive)",
            "acceptor": "mean over vertex probes of sqrt(|Ex|^2+|Ey|^2+|Ez|^2) spectrum",
        },
    }

    # Write outputs
    with open(os.path.join(args.output_dir, "mode_selection_per_config.json"), "w") as f:
        json.dump(per_cfg, f, indent=2)
    with open(os.path.join(args.output_dir, "mode_selection_by_pair.json"), "w") as f:
        json.dump(pair_records, f, indent=2)
    with open(os.path.join(args.output_dir, "prevalence_summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    with open(os.path.join(args.output_dir, "transition_decoh_distribution.json"), "w") as f:
        json.dump({
            "transition_decohs": transition_decohs,
            "swap_spans": swap_spans,
            "median_swap_span": median_swap_span,
            "stddev": transition_decoh_std,
            "threshold_stddev": P5_TRANSITION_DECOH_STDDEV_MIN,
        }, f, indent=2)
    with open(os.path.join(args.output_dir, "sanity_check_drive_residual_separation.json"), "w") as f:
        json.dump({
            "n_f5_failures": len(f5_failures),
            "f5_status": "ADVISORY",
            "f5_status_note": (
                "Pre-registered F5 abort gate is SUSPENDED. F5 with literal "
                "parameters (mask_radius=2 bins, min_sep=5 bins from any masked "
                "bin) is structurally impossible to satisfy at K=2: comb "
                "spacing = 14.73 bins, off-comb windows are 10 bins wide, "
                "F5 would require peaks within 0.5 bin of window center. The "
                "spec params are internally inconsistent (mask_radius < min_sep "
                "makes the buffer narrower than the separation requirement). "
                "Reported here as a per-peak quality flag; the mode-swap "
                "classification uses the comb-mask zero-out (no F5 gate). "
                "Spec clarification needed before Stage 1b (T-13 full) launch."
            ),
            "failures": f5_failures,
            "min_bin_separation": F5_MIN_BIN_SEPARATION,
            "mask_radius_bins": MASK_RADIUS_BINS,
        }, f, indent=2)

    # Human-readable summary.md
    md_lines = []
    md_lines.append("# T-19 v2 Stage 1 - Summary verdict\n")
    md_lines.append(f"Total (cavity, K-drive) pairs: {total_pairs}")
    md_lines.append(f"Mode-swap prevalence: {n_mode_swap}/{total_pairs} = "
                    f"{swap_prevalence*100:.2f}%")
    md_lines.append(f"P1 verdict: **{p1_verdict}** "
                    f"(P1 PASS >= {P1_PREVALENCE_THRESHOLD*100:.0f}%, "
                    f"P3 FAIL < {P2_PREVALENCE_THRESHOLD*100:.0f}%)")
    md_lines.append("")
    md_lines.append(f"P4 STRICT (3+ Fib-derivative peaks at decoh=0.30, F-disc table eligible): "
                    f"{p4_pass_count}/{p4_total} -> **{p4_verdict}**")
    md_lines.append(f"P4 WEAK (3+ above-noise residual peaks at decoh=0.30): "
                    f"{p4_weak_pass_count}/{p4_weak_eligible} = "
                    f"{p4_weak_prevalence*100:.2f}% -> **{p4_weak_verdict}** "
                    f"(threshold {P4_PREVALENCE_THRESHOLD*100:.0f}%)")
    md_lines.append("")
    md_lines.append(f"P5 swap span max: {max(swap_spans) if swap_spans else 'n/a'} "
                    f"(threshold <= {P5_SWAP_SPAN_MAX}); "
                    f"median swap span = {median_swap_span}")
    md_lines.append(f"P5 transition-decoh stddev: {transition_decoh_std:.4f} "
                    f"(threshold >= {P5_TRANSITION_DECOH_STDDEV_MIN}) -> "
                    f"**{p5_verdict}**")
    md_lines.append("")
    md_lines.append("## By K-band\n")
    md_lines.append("| K | n_pairs | n_swap | swap_prev | p4_weak_prev |")
    md_lines.append("|---|---|---|---|---|")
    for k, v in sorted(by_K.items()):
        md_lines.append(
            f"| {k} | {v['n_total']} | {v['n_swap']} | "
            f"{v['swap_prevalence']*100:.1f}% | "
            f"{v['p4_weak_prevalence']*100:.1f}% |"
        )
    md_lines.append("")
    md_lines.append("## By shape\n")
    md_lines.append("| shape | n_pairs | n_swap | swap_prev | p4_weak_prev |")
    md_lines.append("|---|---|---|---|---|")
    for k, v in sorted(by_shape.items()):
        md_lines.append(
            f"| {k} | {v['n_total']} | {v['n_swap']} | "
            f"{v['swap_prevalence']*100:.1f}% | "
            f"{v['p4_weak_prevalence']*100:.1f}% |"
        )
    md_lines.append("")
    md_lines.append(f"## F5 sanity check\n\n"
                    f"n_failures: {len(f5_failures)} "
                    f"(criterion: residual peak >= {F5_MIN_BIN_SEPARATION} bins "
                    f"from masked bin)")

    with open(os.path.join(args.output_dir, "summary.md"), "w") as f:
        f.write("\n".join(md_lines) + "\n")

    print(json.dumps({
        "n_pairs_total": total_pairs,
        "mode_swap_prevalence": swap_prevalence,
        "p1_verdict": p1_verdict,
        "p4_strict_prevalence": p4_prevalence,
        "p4_strict_verdict": p4_verdict,
        "p4_weak_prevalence": p4_weak_prevalence,
        "p4_weak_verdict": p4_weak_verdict,
        "p5_verdict": p5_verdict,
        "p5_swap_spans": swap_spans,
        "p5_transition_decoh_stddev": transition_decoh_std,
        "n_f5_failures": len(f5_failures),
        "by_K_swap_prev": {k: v["swap_prevalence"] for k, v in by_K.items()},
        "by_shape_swap_prev": {k: v["swap_prevalence"] for k, v in by_shape.items()},
    }, indent=2))


if __name__ == "__main__":
    main()
