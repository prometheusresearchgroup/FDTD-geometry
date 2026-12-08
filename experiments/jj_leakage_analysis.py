"""JJ leakage analysis — first 100 configs.

Hypothesis: linear coupling between two driven cavities does not produce
modal emergence (no new joint mode); it produces SPECTRAL LEAKAGE — cell A's
drive frequency fA appears as a peak in cell B's vertex spectrum (and vice
versa). cos_joint_vs_r1 at machine epsilon misses this because top-peak
binning erases small leakage peaks.

Metrics computed per config:
1. leakage_A_at_fB: vert_spec_A amplitude at fB / baselineA_vert amplitude at fB
2. leakage_B_at_fA: vert_spec_B amplitude at fA / baselineB_vert amplitude at fA
3. raw leakage power at the other-cavity drive freq (linear, not ratio)
4. top-peak frequency drift: |peak_freq_pair - peak_freq_solo| in MHz for cell A and cell B
5. native-mode Q change: FWHM around top peak, pair vs solo

Output: jj_leakage_summary.csv plus a verdict print.
"""

import csv
import json
import os
import numpy as np

JJ_ROOT = "/root/tpu_resim_2026_05_09/results_test_jj"
SUMMARY = "/root/tpu_resim_2026_05_09/jj_leakage_summary.csv"


def load_arr(path):
    try:
        return np.load(path)
    except Exception as e:
        return None


def amplitude_at_freq(freqs, spec_per_vertex, f_target, half_window_hz=50e6):
    """Mean amplitude across vertices, summed over a small freq window around f_target.

    spec_per_vertex shape: (n_vertices, n_freq_bins) of magnitude or power.
    Returns scalar (mean over vertices of windowed power sum).
    """
    if spec_per_vertex is None or freqs is None:
        return np.nan
    mask = (freqs >= f_target - half_window_hz) & (freqs <= f_target + half_window_hz)
    if not mask.any():
        return np.nan
    # Per-vertex power inside window, summed
    band = spec_per_vertex[:, mask].sum(axis=1)
    return float(np.mean(band))


def top_peak_freq(freqs, spec_per_vertex):
    if spec_per_vertex is None or freqs is None:
        return np.nan
    # Sum across vertices to get aggregate spectrum
    agg = spec_per_vertex.sum(axis=0)
    return float(freqs[int(np.argmax(agg))])


def analyze_config(cfg_dir):
    meta_path = os.path.join(cfg_dir, "meta.json")
    if not os.path.exists(meta_path):
        return None
    with open(meta_path) as f:
        meta = json.load(f)

    freqs = load_arr(os.path.join(cfg_dir, "freqs.npy"))
    vert_A = load_arr(os.path.join(cfg_dir, "vert_spec_A.npy"))
    vert_B = load_arr(os.path.join(cfg_dir, "vert_spec_B.npy"))
    base_A = load_arr(os.path.join(cfg_dir, "baselineA_vert.npy"))
    base_B = load_arr(os.path.join(cfg_dir, "baselineB_vert.npy"))

    if any(x is None for x in (freqs, vert_A, vert_B, base_A, base_B)):
        return {"config_id": meta["config_id"], "error": "missing_arrays"}

    f_A = meta["f_A_hz"]
    f_B = meta["f_B_hz"]

    # 1+2. Spectral leakage at the OTHER cavity's drive frequency
    A_at_fB_pair = amplitude_at_freq(freqs, vert_A, f_B)
    A_at_fB_solo = amplitude_at_freq(freqs, base_A, f_B)
    B_at_fA_pair = amplitude_at_freq(freqs, vert_B, f_A)
    B_at_fA_solo = amplitude_at_freq(freqs, base_B, f_A)

    # Leakage ratio: how much extra energy at the other cavity's drive freq
    # vs. solo (which is the natural off-resonance response)
    def safe_ratio(num, den):
        if den == 0 or np.isnan(den) or np.isnan(num):
            return np.nan
        return float(num / den)

    leakage_A = safe_ratio(A_at_fB_pair, A_at_fB_solo)
    leakage_B = safe_ratio(B_at_fA_pair, B_at_fA_solo)

    # Also raw delta in absolute power
    delta_A = A_at_fB_pair - A_at_fB_solo if not np.isnan(A_at_fB_pair) else np.nan
    delta_B = B_at_fA_pair - B_at_fA_solo if not np.isnan(B_at_fA_pair) else np.nan

    # 4. Top-peak frequency drift (pair vs solo) for each cell
    peak_A_pair = top_peak_freq(freqs, vert_A)
    peak_A_solo = top_peak_freq(freqs, base_A)
    peak_B_pair = top_peak_freq(freqs, vert_B)
    peak_B_solo = top_peak_freq(freqs, base_B)
    drift_A_mhz = (peak_A_pair - peak_A_solo) / 1e6
    drift_B_mhz = (peak_B_pair - peak_B_solo) / 1e6

    # 5. Overall cosine of the AGGREGATE spectrum (sum across vertices),
    # which is robust to per-vertex normalization weirdness.
    def agg_cos(a, b):
        sa = a.sum(axis=0)
        sb = b.sum(axis=0)
        na = np.linalg.norm(sa)
        nb = np.linalg.norm(sb)
        if na == 0 or nb == 0:
            return np.nan
        return float(np.dot(sa, sb) / (na * nb))

    cos_agg_A = agg_cos(vert_A, base_A)
    cos_agg_B = agg_cos(vert_B, base_B)

    # 6. NOVEL-TONE EMERGENCE. Build the aggregate joint spectrum and the
    # aggregate solo-sum spectrum (cell A solo + cell B solo). Find peaks
    # in (joint - solo_sum) — these are tones that exist in the coupled
    # system but in neither solo cavity. Categorize by frequency to see
    # if they match fA, fB, sum, diff, 2fA-fB intermod, harmonics, or unknown.
    agg_joint = vert_A.sum(axis=0) + vert_B.sum(axis=0)
    agg_solo = base_A.sum(axis=0) + base_B.sum(axis=0)
    novel = agg_joint - agg_solo
    # Find top peaks in |novel|
    novel_abs = np.abs(novel)
    # Simple peak-pick: top 10 bins where novel_abs is above 3-sigma of the
    # local background (median+3*MAD).
    bg_med = np.median(novel_abs)
    bg_mad = np.median(np.abs(novel_abs - bg_med)) + 1e-30
    threshold = bg_med + 5.0 * bg_mad
    above = novel_abs > threshold
    if above.any():
        top_idx = np.argsort(novel_abs[above])[-10:][::-1]
        global_idx = np.where(above)[0][top_idx]
        novel_top_freqs = freqs[global_idx]
        novel_top_powers = novel_abs[global_idx]
    else:
        novel_top_freqs = np.array([])
        novel_top_powers = np.array([])

    def classify(f, tol_mhz=75):
        """Return a label for which intermod term this frequency matches."""
        tol = tol_mhz * 1e6
        candidates = {
            "fA": f_A,
            "fB": f_B,
            "fA+fB": f_A + f_B,
            "|fA-fB|": abs(f_A - f_B),
            "2fA": 2 * f_A,
            "2fB": 2 * f_B,
            "2fA-fB": 2 * f_A - f_B,
            "2fB-fA": 2 * f_B - f_A,
            "fA+2fB": f_A + 2 * f_B,
            "2fA+fB": 2 * f_A + f_B,
            "3fA-2fB": 3 * f_A - 2 * f_B,
            "3fB-2fA": 3 * f_B - 2 * f_A,
        }
        for label, target in candidates.items():
            if target > 0 and abs(f - target) < tol:
                return label
        return "unknown"

    novel_labels = [classify(f) for f in novel_top_freqs]
    novel_top_str = ";".join(
        f"{f/1e9:.3f}GHz({lbl},p={p:.2g})"
        for f, lbl, p in zip(novel_top_freqs, novel_labels, novel_top_powers)
    )

    # Count by category
    cat_counts = {}
    for lbl, p in zip(novel_labels, novel_top_powers):
        cat_counts[lbl] = cat_counts.get(lbl, 0) + 1
    novel_total_power = float(novel_top_powers.sum()) if len(novel_top_powers) else 0.0
    novel_unknown_count = cat_counts.get("unknown", 0)
    novel_n_peaks = len(novel_top_freqs)

    # 7. PER-VERTEX LEAKAGE LOCALIZATION (border-hotspot test).
    # For each vertex of cell A, compute amplitude at fB in the pair vs solo.
    # Find which vertex shows the largest leakage. If leakage concentrates
    # on one or two vertices (high std / range), that's localization. If
    # uniform across vertices, it's bulk.
    def per_vertex_leakage(vert_pair, vert_solo, f_target):
        if vert_pair is None or vert_solo is None:
            return None, None
        mask = (freqs >= f_target - 50e6) & (freqs <= f_target + 50e6)
        if not mask.any():
            return None, None
        # Per-vertex windowed power
        p_pair = vert_pair[:, mask].sum(axis=1)
        p_solo = vert_solo[:, mask].sum(axis=1)
        delta = p_pair - p_solo
        return delta, p_pair

    delta_A_per_vert, _ = per_vertex_leakage(vert_A, base_A, f_B)
    delta_B_per_vert, _ = per_vertex_leakage(vert_B, base_B, f_A)

    if delta_A_per_vert is not None and len(delta_A_per_vert):
        max_vtx_A = int(np.argmax(delta_A_per_vert))
        delta_A_max = float(delta_A_per_vert.max())
        delta_A_mean = float(delta_A_per_vert.mean())
        # Localization index: max / mean — 1.0 = uniform, large = localized.
        localization_A = float(delta_A_max / (abs(delta_A_mean) + 1e-30)) if delta_A_mean > 0 else np.nan
    else:
        max_vtx_A = -1
        delta_A_max = np.nan
        delta_A_mean = np.nan
        localization_A = np.nan

    if delta_B_per_vert is not None and len(delta_B_per_vert):
        max_vtx_B = int(np.argmax(delta_B_per_vert))
        delta_B_max = float(delta_B_per_vert.max())
        delta_B_mean = float(delta_B_per_vert.mean())
        localization_B = float(delta_B_max / (abs(delta_B_mean) + 1e-30)) if delta_B_mean > 0 else np.nan
    else:
        max_vtx_B = -1
        delta_B_max = np.nan
        delta_B_mean = np.nan
        localization_B = np.nan

    return {
        "config_id": meta["config_id"],
        "topology": meta["topology"],
        "coupling_val": meta["coupling_val"],
        "f_A_ghz": f_A / 1e9,
        "f_B_ghz": f_B / 1e9,
        "decoh_A": meta["decoh_A"],
        "decoh_B": meta["decoh_B"],
        "A_at_fB_pair": A_at_fB_pair,
        "A_at_fB_solo": A_at_fB_solo,
        "leakage_A_ratio": leakage_A,
        "delta_A_at_fB": delta_A,
        "B_at_fA_pair": B_at_fA_pair,
        "B_at_fA_solo": B_at_fA_solo,
        "leakage_B_ratio": leakage_B,
        "delta_B_at_fA": delta_B,
        "drift_A_top_mhz": drift_A_mhz,
        "drift_B_top_mhz": drift_B_mhz,
        "cos_agg_cellA_vs_solo": cos_agg_A,
        "cos_agg_cellB_vs_solo": cos_agg_B,
        "novel_n_peaks": novel_n_peaks,
        "novel_total_power": novel_total_power,
        "novel_unknown_count": novel_unknown_count,
        "novel_top_str": novel_top_str,
        "novel_cat_fA": cat_counts.get("fA", 0),
        "novel_cat_fB": cat_counts.get("fB", 0),
        "novel_cat_sum": cat_counts.get("fA+fB", 0),
        "novel_cat_diff": cat_counts.get("|fA-fB|", 0),
        "novel_cat_2fA": cat_counts.get("2fA", 0),
        "novel_cat_2fB": cat_counts.get("2fB", 0),
        "novel_cat_2fA_minus_fB": cat_counts.get("2fA-fB", 0),
        "novel_cat_2fB_minus_fA": cat_counts.get("2fB-fA", 0),
        "max_vertex_A": max_vtx_A,
        "delta_A_max_vertex": delta_A_max,
        "delta_A_mean_vertex": delta_A_mean,
        "localization_A": localization_A,
        "max_vertex_B": max_vtx_B,
        "delta_B_max_vertex": delta_B_max,
        "delta_B_mean_vertex": delta_B_mean,
        "localization_B": localization_B,
    }


def main():
    all_configs = sorted(
        d for d in os.listdir(JJ_ROOT)
        if d.startswith("octahedron+octahedron__") and os.path.isdir(os.path.join(JJ_ROOT, d))
    )
    print(f"Found {len(all_configs)} config dirs.")

    rows = []
    for cfg_id in all_configs:
        cfg_dir = os.path.join(JJ_ROOT, cfg_id)
        r = analyze_config(cfg_dir)
        if r is not None:
            rows.append(r)

    if not rows:
        print("No usable configs.")
        return

    # Write CSV
    fieldnames = list(rows[0].keys())
    with open(SUMMARY, "w") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print(f"Wrote {SUMMARY}  ({len(rows)} rows)")

    # Print headline stats
    def col(name):
        return np.array([r.get(name) for r in rows if isinstance(r.get(name), (int, float)) and not np.isnan(r[name])], dtype=float)

    print("\n=== HEADLINE LEAKAGE STATS (N={}) ===".format(len(rows)))
    for name in [
        "leakage_A_ratio", "leakage_B_ratio",
        "delta_A_at_fB", "delta_B_at_fA",
        "drift_A_top_mhz", "drift_B_top_mhz",
        "cos_agg_cellA_vs_solo", "cos_agg_cellB_vs_solo",
    ]:
        c = col(name)
        if len(c) == 0:
            print(f"  {name}: ALL NaN")
            continue
        print(f"  {name:30s}  median={np.median(c):.5g}  mean={np.mean(c):.5g}  std={np.std(c):.5g}  min={c.min():.5g}  max={c.max():.5g}")

    # Break out by topology
    by_topo = {}
    for r in rows:
        by_topo.setdefault(r["topology"], []).append(r)
    print("\n=== BY TOPOLOGY ===")
    for topo, group in by_topo.items():
        ratios = np.array([g["leakage_A_ratio"] for g in group if not np.isnan(g.get("leakage_A_ratio", np.nan))])
        deltas_A = np.array([g["delta_A_at_fB"] for g in group if not np.isnan(g.get("delta_A_at_fB", np.nan))])
        deltas_B = np.array([g["delta_B_at_fA"] for g in group if not np.isnan(g.get("delta_B_at_fA", np.nan))])
        drift_A = np.array([abs(g["drift_A_top_mhz"]) for g in group if not np.isnan(g.get("drift_A_top_mhz", np.nan))])
        drift_B = np.array([abs(g["drift_B_top_mhz"]) for g in group if not np.isnan(g.get("drift_B_top_mhz", np.nan))])
        loc_A = np.array([g["localization_A"] for g in group if not np.isnan(g.get("localization_A", np.nan))])
        nov_n = np.array([g["novel_n_peaks"] for g in group])
        nov_p = np.array([g["novel_total_power"] for g in group])
        print(f"  topology={topo}  n={len(group)}")
        print(f"    leakage_A_ratio median = {np.median(ratios):.4f}" if len(ratios) else "    leakage_A_ratio: N/A")
        print(f"    delta_A_at_fB median   = {np.median(deltas_A):.4g}")
        print(f"    delta_B_at_fA median   = {np.median(deltas_B):.4g}")
        print(f"    |drift_A_top_mhz| median = {np.median(drift_A):.2f}")
        print(f"    |drift_B_top_mhz| median = {np.median(drift_B):.2f}")
        print(f"    localization_A median = {np.median(loc_A):.2f}" if len(loc_A) else "    localization_A: N/A")
        print(f"    novel_n_peaks median = {np.median(nov_n):.1f}, max = {nov_n.max() if len(nov_n) else 0}")
        print(f"    novel_total_power median = {np.median(nov_p):.3g}")

    # Aggregate novel-tone category counts across all configs
    print("\n=== NOVEL-TONE CATEGORY COUNTS (across all configs, top-10 peaks per config) ===")
    cat_keys = ["novel_cat_fA", "novel_cat_fB", "novel_cat_sum", "novel_cat_diff",
                "novel_cat_2fA", "novel_cat_2fB", "novel_cat_2fA_minus_fB", "novel_cat_2fB_minus_fA"]
    totals = {k: sum(r.get(k, 0) for r in rows) for k in cat_keys}
    unknown_total = sum(r.get("novel_unknown_count", 0) for r in rows)
    total_peaks = sum(r.get("novel_n_peaks", 0) for r in rows)
    for k, v in totals.items():
        label = k.replace("novel_cat_", "")
        pct = (100.0 * v / total_peaks) if total_peaks else 0
        print(f"  {label:18s}  count={v:5d}  ({pct:.1f}% of {total_peaks} novel peaks)")
    pct_unk = (100.0 * unknown_total / total_peaks) if total_peaks else 0
    print(f"  {'unknown':18s}  count={unknown_total:5d}  ({pct_unk:.1f}%)")

    # Vertex-localization summary: which vertex of octahedron is the "leakiest" most often?
    print("\n=== VERTEX LOCALIZATION (which octa vertex catches the most leakage?) ===")
    from collections import Counter
    vc_A = Counter([r["max_vertex_A"] for r in rows if r["max_vertex_A"] >= 0])
    vc_B = Counter([r["max_vertex_B"] for r in rows if r["max_vertex_B"] >= 0])
    print(f"  Cell A — max-leakage vertex distribution: {dict(vc_A)}")
    print(f"  Cell B — max-leakage vertex distribution: {dict(vc_B)}")
    # If one vertex dominates across configs, that's the geometry-facing one (border hotspot).
    if vc_A:
        top_A, top_A_n = vc_A.most_common(1)[0]
        print(f"  Cell A — vertex {top_A} catches max leakage in {top_A_n}/{sum(vc_A.values())} configs ({100*top_A_n/sum(vc_A.values()):.1f}%)")
    if vc_B:
        top_B, top_B_n = vc_B.most_common(1)[0]
        print(f"  Cell B — vertex {top_B} catches max leakage in {top_B_n}/{sum(vc_B.values())} configs ({100*top_B_n/sum(vc_B.values()):.1f}%)")


if __name__ == "__main__":
    main()
