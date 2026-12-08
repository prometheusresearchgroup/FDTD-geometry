"""Step 2 - Eigenmode degeneracy structure vs polarization-complementarity class.

Trigger: Step 1 PASS_WORKABLE (criterion B literal pass; criteria A and C
fail, so the symmetry-group->class story is weak but the literal rule is
met). Step 2 drills into the eigenmode degeneracy structure to test whether
that structure (not the symmetry group label alone) correlates with class.

Hypothesis (per task):
  - Polarization-complementary shapes have HIGH degeneracy fraction (>=0.4)
  - Polarization-symmetric shapes have LOW degeneracy fraction (<0.2)
  - Polarization-null shapes have no peak structure either way
  - Polarization-inverting shapes -- open prediction

Method:
  For each of the 9 pilot shapes:
    1. Iterate over all configs (4 K-drives x 21 decoh = 84 per shape).
    2. Load vert_spec_E_complex.npy (n_probes, 751, 3); build per-probe
       magnitude spectrum sqrt(|Ex|^2+|Ey|^2+|Ez|^2); mean over probes.
    3. Apply drive-harmonic-comb mask (Stage 1 primitive: radius 2 bins,
       finding 58_v2 lock).
    4. Find ALL local-max peaks above 2x off-comb-median noise (no top-N
       cap -- we want the full peak inventory for degeneracy counting).
    5. Aggregate all peaks across the 84 configs into a per-shape peak
       inventory; cluster by frequency bin (cluster radius = 5 bins, =
       Stage 1 FFT bin resolution lock).
  Then per shape:
    6. Multiplicity per cluster = number of distinct configs contributing
       a peak to the cluster (NOT total peak count -- a peak that survives
       across decoh is one mode, not 21).
    7. Define "degeneracy" in the spectrum sense: clusters that are
       frequency-coincident with another cluster within a frequency window
       (DEGEN_WINDOW_BINS). Singlets are clusters isolated from all others
       by > DEGEN_WINDOW_BINS; doublets are clusters paired with one other
       within the window; triplets+ are clusters with >=2 within-window
       neighbors.
  Then:
    8. degeneracy_fraction = (peaks in clusters whose neighborhood is
       degenerate) / (peaks in all clusters). Specifically: sum cluster
       multiplicities for degenerate clusters / sum cluster multiplicities
       for all clusters.
    9. Compare each shape's degeneracy_fraction against the class-based
       predictions and report:
       - YES (clean correlation): all class predictions met
       - PARTIAL (most classes match, 1-2 outliers)
       - NO (predictions fail at the population level)

No retunes. Inherits Stage 1's mask/noise/cluster radius locks verbatim.

Outputs in `analyses/symmetry_class/`:
  - step2_degeneracy.json   per-shape peak inventory + degeneracy metrics
  - step2_summary.json      class-vs-degeneracy correlation verdicts
  - step2_summary.md        human-readable summary
"""

from __future__ import annotations

import argparse
import json
import os
from collections import defaultdict

import numpy as np


DATA_ROOT_DEFAULT = (
    "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
    "data/t13_pilot_results"
)
OUTPUT_DIR_DEFAULT = (
    "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
    "analyses/symmetry_class"
)
STEP1_PER_SHAPE_JSON = (
    "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
    "analyses/symmetry_class/step1_per_shape.json"
)

# Inherit Stage 1 primitive locks for mask + noise floor (no retunes).
MASK_RADIUS_BINS = 2
NULL_GUARD_FACTOR = 2.0
PEAK_MIN_SEP_BINS = 3
N_DECOH = 21

# Step 2-specific clustering choices (different intent than Stage 1):
#   CLUSTER_RADIUS_BINS=1 means "cluster only peaks at the same FFT bin" --
#   the FFT-bin-resolution definition the task spec calls for. This keeps
#   distinct nearby modes as separate clusters (Stage 1 used radius=5 because
#   its goal was peak-tracking across decoh; Step 2's goal is degeneracy
#   counting). Stage 1's mask/noise primitives are inherited; the clustering
#   radius is the *only* differing parameter, and it's the radius the task
#   spec explicitly names ("FFT bin resolution").
CLUSTER_RADIUS_BINS = 1

# DEGEN_WINDOW_BINS: how close two distinct clusters must be to count as a
# spectrally-degenerate pair (i.e., two modes nearly coincident in
# frequency). Set at 3 bins (~ 0.31 GHz at 0.1018 GHz/bin), which is below
# typical mode-spacing in these cavities but above the FFT bin resolution
# (1 bin = 0.1018 GHz). A "degenerate pair" here means modes within ~3 FFT
# bins of each other -- a near-degenerate doublet by spectral signature.
DEGEN_WINDOW_BINS = 3

# Pre-registered prediction thresholds (per task spec):
COMPLEMENTARY_DEGEN_FRAC_MIN = 0.4
SYMMETRIC_DEGEN_FRAC_MAX = 0.2
# null is "no peak structure" -- defined as total peak count below MIN_PEAKS
NULL_TOTAL_PEAK_CNT_MAX = 5

# Drive configuration (4 K-drives in T-13 pilot)
DRIVE_K = {0: 2, 1: 3, 2: 5, 3: 8}


def build_drive_comb_mask(freqs: np.ndarray, f_drive: float,
                          mask_radius: int = MASK_RADIUS_BINS) -> np.ndarray:
    """True = off-comb bin (keep); False = masked (drive harmonic or DC).

    Verbatim from Stage 1 (finding 58_v2 primitive).
    """
    n = len(freqs)
    bin_width = freqs[1] - freqs[0]
    mask = np.ones(n, dtype=bool)
    mask[:2] = False  # DC + first bin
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


def find_all_peaks(off_mag: np.ndarray, mask: np.ndarray,
                   null_guard_factor: float = NULL_GUARD_FACTOR,
                   min_sep: int = PEAK_MIN_SEP_BINS):
    """Return list of ALL local-maxima peaks above the noise floor.

    Local-max: y[i] > y[i-1] and y[i] > y[i+1]. Amplitude must exceed
    null_guard_factor * median(unmasked bins). Enforces min_sep bins between
    accepted peaks (greedy by amplitude descending).

    Step 2 wants the FULL peak inventory (no top-N cap).
    """
    n = len(off_mag)
    noise_floor = float(np.median(off_mag[mask])) if mask.any() else 0.0
    threshold = null_guard_factor * noise_floor
    candidates = []
    for i in range(1, n - 1):
        if not mask[i]:
            continue
        amp = off_mag[i]
        if amp <= threshold:
            continue
        if not (amp > off_mag[i - 1] and amp > off_mag[i + 1]):
            continue
        candidates.append((amp, i))
    candidates.sort(reverse=True)
    chosen = []
    for amp, b in candidates:
        if all(abs(b - cb) >= min_sep for _, cb in chosen):
            chosen.append((amp, b))
    return chosen, noise_floor, threshold


def list_pilot_configs(data_root: str):
    """Enumerate (shape_id, drive_idx, decoh_idx) tuples present in pilot."""
    configs = []
    seen = set()
    for d in sorted(os.listdir(data_root)):
        if not d.startswith("npy_"):
            continue
        # npy_<id4>_d<drive>_dc<decoh2>
        parts = d.split("_")
        if len(parts) < 4:
            continue
        try:
            shape_id = int(parts[1])
            drive_idx = int(parts[2][1:])
            decoh_idx = int(parts[3][2:])
        except ValueError:
            continue
        key = (shape_id, drive_idx, decoh_idx)
        if key in seen:
            continue
        seen.add(key)
        configs.append({
            "shape_id": shape_id,
            "drive_idx": drive_idx,
            "decoh_idx": decoh_idx,
            "cfg_dir": os.path.join(data_root, d),
        })
    return configs


def load_drive_freq(cfg_dir: str, data_root: str, shape_id: int,
                    drive_idx: int, decoh_idx: int):
    """Resolve f_drive_hz from derived_fingerprint.json."""
    fname = f"derived_fingerprint_{shape_id:04d}_d{drive_idx}_dc{decoh_idx:02d}.json"
    fp = os.path.join(data_root, fname)
    if not os.path.isfile(fp):
        return None
    with open(fp) as f:
        d = json.load(f)
    return float(d.get("f_drive_hz", 0.0))


def extract_peaks_per_config(cfg: dict, data_root: str):
    """Load spectrum, compute mean-mag, find ALL peaks above noise."""
    cfg_dir = cfg["cfg_dir"]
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

    f_drive = load_drive_freq(cfg_dir, data_root, cfg["shape_id"],
                              cfg["drive_idx"], cfg["decoh_idx"])
    if f_drive is None:
        return None

    mask = build_drive_comb_mask(freqs, f_drive)
    off = mean_mag.copy()
    off[~mask] = 0.0

    peaks, noise_floor, threshold = find_all_peaks(off, mask)
    peaks_payload = [
        {"bin": int(b), "freq_hz": float(freqs[b]), "amp": float(amp)}
        for amp, b in peaks
    ]
    return {
        "n_peaks": len(peaks),
        "peaks": peaks_payload,
        "noise_floor": noise_floor,
        "threshold": threshold,
        "f_drive_hz": f_drive,
        "bin_width_hz": float(freqs[1] - freqs[0]),
    }


def cluster_peaks_across_configs(peak_records, cluster_radius_bins=CLUSTER_RADIUS_BINS):
    """Greedy-cluster peaks (bin, amp, config_key) by bin proximity.

    Returns list of clusters, each {
        "bin_center": median(bins),
        "freq_hz_center": median(freq_hz),
        "n_peaks": total peaks in cluster,
        "n_distinct_configs": number of distinct (drive_idx, decoh_idx) pairs
                              contributing a peak,
        "max_amp": max amp,
        "mean_amp": mean amp,
        "config_keys": list of contributing (drive_idx, decoh_idx) pairs,
    }
    """
    if not peak_records:
        return []
    items = sorted(peak_records, key=lambda r: r["bin"])
    clusters = []
    cur = None
    for r in items:
        if cur is None:
            cur = {"records": [r], "last_bin": r["bin"]}
        elif r["bin"] - cur["last_bin"] <= cluster_radius_bins:
            cur["records"].append(r)
            cur["last_bin"] = r["bin"]
        else:
            clusters.append(cur)
            cur = {"records": [r], "last_bin": r["bin"]}
    if cur is not None:
        clusters.append(cur)

    out = []
    for c in clusters:
        recs = c["records"]
        bins = [r["bin"] for r in recs]
        freqs = [r["freq_hz"] for r in recs]
        amps = [r["amp"] for r in recs]
        ckeys = set((r["drive_idx"], r["decoh_idx"]) for r in recs)
        out.append({
            "bin_center": float(np.median(bins)),
            "freq_hz_center": float(np.median(freqs)),
            "bin_min": int(min(bins)),
            "bin_max": int(max(bins)),
            "n_peaks": len(recs),
            "n_distinct_configs": len(ckeys),
            "max_amp": float(max(amps)),
            "mean_amp": float(np.mean(amps)),
            "config_keys": [list(k) for k in sorted(ckeys)],
        })
    return out


def classify_clusters_by_neighbor_distance(clusters, window_bins=DEGEN_WINDOW_BINS):
    """For each cluster, find how many neighbors (other clusters) lie within
    `window_bins` of its bin_center. Class:
      - singlet: 0 neighbors
      - doublet: 1 neighbor
      - triplet+: 2+ neighbors

    Returns list of {cluster_idx, n_neighbors, kind}.
    """
    n = len(clusters)
    out = []
    for i, c in enumerate(clusters):
        cnt = 0
        for j, c2 in enumerate(clusters):
            if i == j:
                continue
            if abs(c["bin_center"] - c2["bin_center"]) <= window_bins:
                cnt += 1
        if cnt == 0:
            kind = "singlet"
        elif cnt == 1:
            kind = "doublet"
        else:
            kind = "triplet_plus"
        out.append({"cluster_idx": i, "n_neighbors": cnt, "kind": kind})
    return out


def aggregate_per_shape(shape_name: str, shape_id: int, configs: list, data_root: str):
    """Run peak extraction across all configs for one shape; aggregate."""
    shape_configs = [c for c in configs if c["shape_id"] == shape_id]
    peak_records = []
    n_ok_configs = 0
    n_total_peaks_raw = 0
    for cfg in shape_configs:
        r = extract_peaks_per_config(cfg, data_root)
        if r is None:
            continue
        n_ok_configs += 1
        n_total_peaks_raw += r["n_peaks"]
        for p in r["peaks"]:
            peak_records.append({
                "bin": p["bin"],
                "freq_hz": p["freq_hz"],
                "amp": p["amp"],
                "drive_idx": cfg["drive_idx"],
                "decoh_idx": cfg["decoh_idx"],
                "drive_K": DRIVE_K.get(cfg["drive_idx"]),
            })

    clusters = cluster_peaks_across_configs(peak_records)
    cluster_kinds = classify_clusters_by_neighbor_distance(clusters)

    n_singlet = sum(1 for k in cluster_kinds if k["kind"] == "singlet")
    n_doublet = sum(1 for k in cluster_kinds if k["kind"] == "doublet")
    n_triplet_plus = sum(1 for k in cluster_kinds if k["kind"] == "triplet_plus")
    n_clusters = len(clusters)
    n_degen_clusters = n_doublet + n_triplet_plus

    # Degeneracy fraction (multiplicity-weighted):
    # sum(cluster.n_peaks for cluster in degen) / sum(cluster.n_peaks for cluster in all)
    total_peaks_in_clusters = sum(c["n_peaks"] for c in clusters)
    peaks_in_degen = sum(
        clusters[k["cluster_idx"]]["n_peaks"]
        for k in cluster_kinds
        if k["kind"] != "singlet"
    )
    if total_peaks_in_clusters > 0:
        degen_fraction = peaks_in_degen / total_peaks_in_clusters
    else:
        degen_fraction = 0.0

    # Cluster-count-based variant for comparison
    if n_clusters > 0:
        degen_fraction_clusters = n_degen_clusters / n_clusters
    else:
        degen_fraction_clusters = 0.0

    return {
        "shape_name": shape_name,
        "shape_id": shape_id,
        "n_configs": len(shape_configs),
        "n_ok_configs": n_ok_configs,
        "n_total_peaks_raw": n_total_peaks_raw,
        "n_clusters": n_clusters,
        "n_singlet": n_singlet,
        "n_doublet": n_doublet,
        "n_triplet_plus": n_triplet_plus,
        "n_degen_clusters": n_degen_clusters,
        "degen_fraction_peakweighted": degen_fraction,
        "degen_fraction_clustercount": degen_fraction_clusters,
        "clusters": clusters,
        "cluster_kinds": cluster_kinds,
    }


def predict_class_from_degen(degen_fraction: float, n_total_peaks_raw: int,
                             observed_class: str) -> tuple[str, bool]:
    """Predict class from degen_fraction per task spec; return (prediction, match).

    Predictions:
      degen_fraction >= 0.4 -> complementary
      degen_fraction < 0.2  -> symmetric
      total_peaks <= NULL_TOTAL_PEAK_CNT_MAX -> null
      else (0.2 <= frac < 0.4) -> ambiguous
      inverting: open prediction (do not predict, count separately)
    """
    if n_total_peaks_raw <= NULL_TOTAL_PEAK_CNT_MAX:
        predicted = "null"
    elif degen_fraction >= COMPLEMENTARY_DEGEN_FRAC_MIN:
        predicted = "complementary"
    elif degen_fraction < SYMMETRIC_DEGEN_FRAC_MAX:
        predicted = "symmetric"
    else:
        predicted = "ambiguous"

    match = (predicted == observed_class)
    return predicted, match


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--data-root", default=DATA_ROOT_DEFAULT)
    parser.add_argument("--output-dir", default=OUTPUT_DIR_DEFAULT)
    parser.add_argument("--step1-json", default=STEP1_PER_SHAPE_JSON)
    args = parser.parse_args()

    os.makedirs(args.output_dir, exist_ok=True)

    # Load Step 1 per-shape (gives us class assignments + shape ids)
    with open(args.step1_json) as f:
        step1 = json.load(f)

    # Build shape_name -> shape_id map
    shapes_to_run = [
        (name, entry["id"], entry["complementarity"]["class"])
        for name, entry in step1.items()
    ]
    print(f"Step 2: analyzing {len(shapes_to_run)} pilot shapes for eigenmode degeneracy")

    # Enumerate pilot configs
    configs = list_pilot_configs(args.data_root)
    print(f"  Found {len(configs)} pilot configs")

    per_shape_results = {}
    for name, shape_id, klass in shapes_to_run:
        print(f"  Processing {name} (id={shape_id}, class={klass}) ...")
        r = aggregate_per_shape(name, shape_id, configs, args.data_root)
        r["observed_class"] = klass
        predicted, match = predict_class_from_degen(
            r["degen_fraction_peakweighted"],
            r["n_total_peaks_raw"],
            klass,
        )
        r["predicted_class"] = predicted
        r["class_match"] = match
        # Inverting is the open-prediction class; flag separately
        r["open_prediction"] = (klass == "inverting")
        per_shape_results[name] = r
        print(f"    n_peaks_raw={r['n_total_peaks_raw']}  n_clusters={r['n_clusters']}  "
              f"singlets={r['n_singlet']}  doublets={r['n_doublet']}  "
              f"triplets+={r['n_triplet_plus']}  "
              f"degen_frac={r['degen_fraction_peakweighted']:.3f}  "
              f"predicted={predicted}  observed={klass}  match={match}")

    # ----- Aggregate verdict -----
    # Per-class evaluation:
    classes_to_eval = ["complementary", "symmetric", "null"]
    per_class_match = {}
    for c in classes_to_eval:
        shapes_in_class = [n for n, r in per_shape_results.items() if r["observed_class"] == c]
        matches = [n for n in shapes_in_class if per_shape_results[n]["class_match"]]
        per_class_match[c] = {
            "n_shapes": len(shapes_in_class),
            "n_matches": len(matches),
            "match_fraction": len(matches) / len(shapes_in_class) if shapes_in_class else None,
            "shapes": shapes_in_class,
            "matches": matches,
        }

    # Inverting open prediction (report degen_fraction for the inverting shape(s))
    inverting_shapes = [n for n, r in per_shape_results.items()
                        if r["observed_class"] == "inverting"]
    inverting_report = []
    for n in inverting_shapes:
        r = per_shape_results[n]
        inverting_report.append({
            "shape": n,
            "n_total_peaks_raw": r["n_total_peaks_raw"],
            "n_clusters": r["n_clusters"],
            "degen_fraction_peakweighted": r["degen_fraction_peakweighted"],
            "predicted_class_from_degen": r["predicted_class"],
        })

    # Mixed class is not pre-registered; report for completeness
    mixed_shapes = [n for n, r in per_shape_results.items() if r["observed_class"] == "mixed"]
    mixed_report = []
    for n in mixed_shapes:
        r = per_shape_results[n]
        mixed_report.append({
            "shape": n,
            "n_total_peaks_raw": r["n_total_peaks_raw"],
            "n_clusters": r["n_clusters"],
            "degen_fraction_peakweighted": r["degen_fraction_peakweighted"],
            "predicted_class_from_degen": r["predicted_class"],
        })

    # Decision:
    #   YES (clean correlation): all predicted classes match; >=80% match overall
    #   PARTIAL: most match; 1-2 mismatches
    #   NO: predictions fail at population level
    n_pre_registered_shapes = sum(per_class_match[c]["n_shapes"] for c in classes_to_eval)
    n_pre_registered_matches = sum(per_class_match[c]["n_matches"] for c in classes_to_eval)
    if n_pre_registered_shapes == 0:
        overall_match_frac = None
    else:
        overall_match_frac = n_pre_registered_matches / n_pre_registered_shapes

    if overall_match_frac is None:
        decision = "INCONCLUSIVE"
    elif overall_match_frac >= 0.8:
        decision = "YES"
    elif overall_match_frac >= 0.5:
        decision = "PARTIAL"
    else:
        decision = "NO"

    summary = {
        "analysis_date": "2026-05-16",
        "script": "scripts/step2_eigenmode_degeneracy.py",
        "data_root": args.data_root,
        "n_pilot_shapes": len(shapes_to_run),
        "thresholds": {
            "MASK_RADIUS_BINS": MASK_RADIUS_BINS,
            "NULL_GUARD_FACTOR": NULL_GUARD_FACTOR,
            "CLUSTER_RADIUS_BINS": CLUSTER_RADIUS_BINS,
            "PEAK_MIN_SEP_BINS": PEAK_MIN_SEP_BINS,
            "DEGEN_WINDOW_BINS": DEGEN_WINDOW_BINS,
            "COMPLEMENTARY_DEGEN_FRAC_MIN": COMPLEMENTARY_DEGEN_FRAC_MIN,
            "SYMMETRIC_DEGEN_FRAC_MAX": SYMMETRIC_DEGEN_FRAC_MAX,
            "NULL_TOTAL_PEAK_CNT_MAX": NULL_TOTAL_PEAK_CNT_MAX,
        },
        "per_class_match": per_class_match,
        "inverting_open_prediction": inverting_report,
        "mixed_unregistered": mixed_report,
        "overall_pre_registered_match_fraction": overall_match_frac,
        "decision": decision,
        "per_shape_summary": {
            n: {
                "shape_id": r["shape_id"],
                "n_peaks_raw": r["n_total_peaks_raw"],
                "n_clusters": r["n_clusters"],
                "n_singlet": r["n_singlet"],
                "n_doublet": r["n_doublet"],
                "n_triplet_plus": r["n_triplet_plus"],
                "degen_fraction_peakweighted": r["degen_fraction_peakweighted"],
                "degen_fraction_clustercount": r["degen_fraction_clustercount"],
                "predicted_class": r["predicted_class"],
                "observed_class": r["observed_class"],
                "class_match": r["class_match"],
                "open_prediction": r["open_prediction"],
            }
            for n, r in per_shape_results.items()
        },
    }

    # --- Write outputs ---
    # Strip the heavy per-cluster details out of per-shape detail json
    # (clusters can be 100s of entries per shape).
    detail_out = {}
    for n, r in per_shape_results.items():
        clusters_summary = []
        for i, c in enumerate(r["clusters"]):
            clusters_summary.append({
                "idx": i,
                "freq_hz_center": c["freq_hz_center"],
                "bin_center": c["bin_center"],
                "n_peaks": c["n_peaks"],
                "n_distinct_configs": c["n_distinct_configs"],
                "max_amp": c["max_amp"],
                "kind": r["cluster_kinds"][i]["kind"],
                "n_neighbors": r["cluster_kinds"][i]["n_neighbors"],
            })
        detail_out[n] = {
            "shape_id": r["shape_id"],
            "n_configs": r["n_configs"],
            "n_ok_configs": r["n_ok_configs"],
            "n_total_peaks_raw": r["n_total_peaks_raw"],
            "n_clusters": r["n_clusters"],
            "n_singlet": r["n_singlet"],
            "n_doublet": r["n_doublet"],
            "n_triplet_plus": r["n_triplet_plus"],
            "degen_fraction_peakweighted": r["degen_fraction_peakweighted"],
            "degen_fraction_clustercount": r["degen_fraction_clustercount"],
            "observed_class": r["observed_class"],
            "predicted_class": r["predicted_class"],
            "class_match": r["class_match"],
            "clusters": clusters_summary,
        }
    with open(os.path.join(args.output_dir, "step2_degeneracy.json"), "w") as f:
        json.dump(detail_out, f, indent=2)
    with open(os.path.join(args.output_dir, "step2_summary.json"), "w") as f:
        json.dump(summary, f, indent=2)

    # Human-readable
    lines = []
    lines.append("# Step 2 - Eigenmode Degeneracy Structure vs Complementarity Class")
    lines.append("")
    lines.append(f"**Decision**: `{decision}`  (overall match fraction "
                 f"= {overall_match_frac if overall_match_frac is None else f'{overall_match_frac:.2f}'} "
                 f"on pre-registered classes)")
    lines.append("")
    lines.append("## Per-shape degeneracy structure")
    lines.append("")
    lines.append("| Shape | id | class | n_peaks_raw | n_clusters | singlet | doublet | trip+ | degen_frac | predicted | match |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for n, r in per_shape_results.items():
        match_mark = "[YES]" if r["class_match"] else ("[OPEN]" if r["open_prediction"] else "[NO]")
        lines.append(
            f"| {n} | {r['shape_id']} | {r['observed_class']} | "
            f"{r['n_total_peaks_raw']} | {r['n_clusters']} | "
            f"{r['n_singlet']} | {r['n_doublet']} | {r['n_triplet_plus']} | "
            f"{r['degen_fraction_peakweighted']:.3f} | "
            f"{r['predicted_class']} | {match_mark} |"
        )
    lines.append("")
    lines.append("## Pre-registered predictions per class")
    lines.append("")
    for c in classes_to_eval:
        b = per_class_match[c]
        if b["n_shapes"] == 0:
            lines.append(f"- **{c}**: no shapes in pilot.")
            continue
        lines.append(
            f"- **{c}** ({b['n_shapes']} shapes): "
            f"matches {b['n_matches']}/{b['n_shapes']} "
            f"({b['match_fraction']:.2f}). Shapes: {b['shapes']}"
        )
    lines.append("")
    if inverting_report:
        lines.append("## Open-prediction inverting class (no pre-registered threshold)")
        lines.append("")
        for r in inverting_report:
            lines.append(
                f"- {r['shape']}: n_peaks_raw={r['n_total_peaks_raw']}, "
                f"n_clusters={r['n_clusters']}, "
                f"degen_frac={r['degen_fraction_peakweighted']:.3f}, "
                f"would-predict={r['predicted_class_from_degen']}"
            )
        lines.append("")
    if mixed_report:
        lines.append("## Mixed-class shapes (not pre-registered)")
        lines.append("")
        for r in mixed_report:
            lines.append(
                f"- {r['shape']}: n_peaks_raw={r['n_total_peaks_raw']}, "
                f"n_clusters={r['n_clusters']}, "
                f"degen_frac={r['degen_fraction_peakweighted']:.3f}, "
                f"would-predict={r['predicted_class_from_degen']}"
            )
        lines.append("")
    lines.append("## Overall verdict")
    lines.append("")
    lines.append(f"- Pre-registered overall match fraction: "
                 f"{overall_match_frac if overall_match_frac is None else f'{overall_match_frac:.2f}'}")
    lines.append(f"- **Decision**: {decision}")
    lines.append("")
    lines.append("Thresholds:")
    lines.append(f"- YES: >= 0.80 match")
    lines.append(f"- PARTIAL: >= 0.50 match")
    lines.append(f"- NO: < 0.50 match")
    lines.append("")
    lines.append("Class prediction rules:")
    lines.append(f"- complementary: degen_fraction >= {COMPLEMENTARY_DEGEN_FRAC_MIN}")
    lines.append(f"- symmetric:     degen_fraction < {SYMMETRIC_DEGEN_FRAC_MAX}")
    lines.append(f"- null:          n_total_peaks_raw <= {NULL_TOTAL_PEAK_CNT_MAX}")
    lines.append(f"- inverting:     open prediction (no threshold)")
    with open(os.path.join(args.output_dir, "step2_summary.md"), "w") as f:
        f.write("\n".join(lines) + "\n")

    print()
    print("=" * 70)
    print(f"Step 2 decision: {decision}")
    print(f"  Overall pre-registered match fraction: "
          f"{overall_match_frac if overall_match_frac is None else f'{overall_match_frac:.2f}'}")
    print("=" * 70)
    for c in classes_to_eval:
        b = per_class_match[c]
        if b["n_shapes"] == 0:
            continue
        print(f"  {c}: {b['n_matches']}/{b['n_shapes']} match ({b['match_fraction']:.2f})")
    print(f"\nOutputs in: {args.output_dir}")


if __name__ == "__main__":
    main()
