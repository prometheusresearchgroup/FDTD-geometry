"""ANALYZE JJ Completion-Latch — destination-match scan on the existing 682-config pickle.

Pre-registration:
  /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/
    pending.md "completion-latch / delayed-choice analysis (CL-3)" — no new
    FDTD; reorganises the 2026-05-14 JJ pull to look for destination-matched
    amplification signatures.

Purpose
-------
Three reorganisations of the existing fingerprint pickle:
  (a) Destination-match signal — fraction of joint top-N peaks aligning with
      the INTERSECTION of singleA / singleB top-N peaks vs the UNION.
  (b) Mag_ratio residual structure — sign of (mag_ratio - 1) by topology /
      drive ratio / peak-overlap; correlation with destination-match score.
  (c) Asymmetric-readout signature — for f_A != f_B configs, regress
      (cellA, cellB) asymmetry on drive parameters and look for residual
      structure correlated with peak intersection.
  (d) Per-config verdict: ORTHODOX / DESTINATION-MATCHED / INCONCLUSIVE.

Cost
----
No FDTD. ~5 min compute, ~1 h with finding-doc writeup. Pure pandas / numpy /
scipy / matplotlib. Single process.

Outputs
-------
results_test_jj_completion_latch_analysis/
  summary.json                    aggregate stats by (shape, topology)
  verdict_per_config.csv          per-config verdict + match scores
  plots/
    a_destination_match_by_topology.png
    a_match_to_intersection_distribution.png
    b_mag_residual_vs_intersection.png
    b_mag_residual_by_topology.png
    c_asymmetry_residual_vs_intersection.png
    d_verdict_breakdown_by_shape_topology.png

Run
---
python3 analyze_jj_completion_latch_existing.py [--pickle PATH]
"""

import argparse
import json
import os
import sys
import time

import numpy as np
import pandas as pd
import pickle

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from scipy import stats


# ============================================================================
# THRESHOLDS — pre-registered, hard-coded BEFORE looking at the data, per
# [[feedback_intellectual_honesty_first]]. Do not tune to outcome.
# ============================================================================
THRESHOLDS = {
    # Peak matching
    "peak_match_rel_tol": 0.05,         # |df|/f tolerance for peak coincidence
    "joint_top_n": 10,                  # fraction-of-top-N from joint
    "single_top_n": 10,                 # vs first N peaks from each single

    # Drive-ratio binning (log2) — fixed bin edges
    "drive_ratio_bins": [-2.0, -1.0, -0.5, 0.0, 0.5, 1.0, 2.0],

    # Verdict gates
    "destination_match_pval": 0.05,     # vs expected-from-density null
    "destination_match_effect_min": 1.5, # observed/expected ratio threshold

    # Magnitude-ratio residual systematic test
    "mag_residual_min_n_per_group": 5,  # min configs/group for SE/test
}


# ============================================================================
# Pickle locations — try the user-spec path first, fall back to known location.
# ============================================================================
DEFAULT_PICKLE_CANDIDATES = [
    "/root/tpu_resim_2026_05_09/data/2026_05_14_pull/jj_fingerprints.pkl",
    ("/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
     "data/2026_05_14_pull/jj_fingerprints.pkl"),
]

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "results_test_jj_completion_latch_analysis")
PLOTS_DIR = os.path.join(OUT_DIR, "plots")
LOG_DIR = os.path.join(HERE, "logs")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(PLOTS_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)


# ----------------------------------------------------------------------------
# Pickle loading
# ----------------------------------------------------------------------------
def load_pickle(path=None):
    """Resolve and load the JJ fingerprints pickle (list of dicts)."""
    if path is None:
        for cand in DEFAULT_PICKLE_CANDIDATES:
            if os.path.exists(cand):
                path = cand
                break
    if path is None or not os.path.exists(path):
        raise FileNotFoundError(
            f"jj_fingerprints.pkl not found at any of: "
            f"{DEFAULT_PICKLE_CANDIDATES}. Pass --pickle PATH.")
    print(f"  loading: {path}")
    with open(path, "rb") as f:
        data = pickle.load(f)
    print(f"  loaded {len(data)} configs")
    return data, path


# ----------------------------------------------------------------------------
# Peak-list normalisation. The pickle stores top_peaks as either:
#   - list of dict {'freq_hz': ..., 'amp': ...}     (most configs)
#   - list of (freq, amp) tuples                    (older configs, defensive)
# Always return list of (freq_hz, amp) tuples.
# ----------------------------------------------------------------------------
def _normalize_peaks(peaks):
    if peaks is None:
        return []
    out = []
    for p in peaks:
        if isinstance(p, dict):
            f = p.get("freq_hz") or p.get("freq") or p.get("f_hz")
            a = p.get("amp") or p.get("amplitude") or p.get("power")
            if f is not None:
                out.append((float(f), float(a) if a is not None else 0.0))
        elif isinstance(p, (list, tuple)) and len(p) >= 2:
            out.append((float(p[0]), float(p[1])))
    return out


# ----------------------------------------------------------------------------
# (a) Destination-match signal
# ----------------------------------------------------------------------------
def _peak_matches(joint_freqs, single_freqs, rel_tol):
    """For each joint freq, return True if some single freq is within rel_tol."""
    if len(single_freqs) == 0:
        return [False] * len(joint_freqs)
    sf = np.asarray(single_freqs)
    out = []
    for jf in joint_freqs:
        if jf <= 0:
            out.append(False); continue
        rel_err = np.min(np.abs(sf - jf)) / max(jf, 1e-9)
        out.append(bool(rel_err < rel_tol))
    return out


def compute_destination_match(record):
    """Returns (frac_A_only, frac_B_only, frac_intersection, frac_neither,
                obs_intersection, expected_intersection_density,
                obs_over_expected_ratio).

    Expected-from-density null: under the assumption that joint peaks are
    drawn independently from the (sampled) frequency distribution defined
    by the union of singleA/singleB peaks, the expected fraction matching
    BOTH would be (frac_match_A) * (frac_match_B) under independence.
    obs_over_expected_ratio > 1 means joint peaks preferentially align with
    the intersection more than chance.
    """
    j = _normalize_peaks(record.get("joint_top_peaks"))[:THRESHOLDS["joint_top_n"]]
    sA = _normalize_peaks(record.get("singleA_top_peaks"))[:THRESHOLDS["single_top_n"]]
    sB = _normalize_peaks(record.get("singleB_top_peaks"))[:THRESHOLDS["single_top_n"]]

    if len(j) == 0:
        return None  # cannot compute

    j_freqs = [f for f, _ in j]
    sA_freqs = [f for f, _ in sA]
    sB_freqs = [f for f, _ in sB]

    matchA = _peak_matches(j_freqs, sA_freqs, THRESHOLDS["peak_match_rel_tol"])
    matchB = _peak_matches(j_freqs, sB_freqs, THRESHOLDS["peak_match_rel_tol"])

    n = len(j_freqs)
    n_A_only = sum(1 for a, b in zip(matchA, matchB) if a and not b)
    n_B_only = sum(1 for a, b in zip(matchA, matchB) if b and not a)
    n_both   = sum(1 for a, b in zip(matchA, matchB) if a and b)
    n_neither = n - n_A_only - n_B_only - n_both

    frac_A = sum(matchA) / n
    frac_B = sum(matchB) / n
    expected_intersect = frac_A * frac_B  # independence null
    observed_intersect = n_both / n
    if expected_intersect > 0:
        obs_over_exp = observed_intersect / expected_intersect
    else:
        obs_over_exp = float("nan") if n_both == 0 else float("inf")

    return {
        "n_joint_peaks_evaluated": n,
        "frac_A_only": n_A_only / n,
        "frac_B_only": n_B_only / n,
        "frac_intersection": n_both / n,
        "frac_neither": n_neither / n,
        "frac_match_A": frac_A,
        "frac_match_B": frac_B,
        "expected_intersection_under_independence": expected_intersect,
        "obs_over_expected_ratio": obs_over_exp,
        "intersection_count": n_both,
    }


# ----------------------------------------------------------------------------
# (b) Mag-ratio residual structure
# ----------------------------------------------------------------------------
def _drive_ratio_bin(f_A_hz, f_B_hz):
    if f_A_hz is None or f_B_hz is None or f_B_hz <= 0:
        return "unknown"
    r = float(f_A_hz) / float(f_B_hz)
    if r <= 0:
        return "unknown"
    log2_r = np.log2(r)
    edges = THRESHOLDS["drive_ratio_bins"]
    for i in range(len(edges) - 1):
        if edges[i] <= log2_r < edges[i + 1]:
            return f"[{edges[i]:.2f},{edges[i+1]:.2f})"
    if log2_r < edges[0]:
        return f"<{edges[0]:.2f}"
    return f">={edges[-1]:.2f}"


# ----------------------------------------------------------------------------
# (c) Asymmetric-readout signature
# ----------------------------------------------------------------------------
def _asym(a, b):
    """Symmetric percent difference: 2*(a-b)/(|a|+|b|), 0 if both zero."""
    if a is None or b is None:
        return float("nan")
    s = abs(a) + abs(b)
    if s <= 0:
        return 0.0
    return 2.0 * (a - b) / s


# ----------------------------------------------------------------------------
# Main analysis
# ----------------------------------------------------------------------------
def build_dataframe(records):
    """Walk all records, compute (a) destination-match, drive bins, asyms,
    return a pandas DataFrame indexed by config_id."""
    rows = []
    for r in records:
        cid = r.get("config_id")
        topology = r.get("topology")
        shape_A = r.get("shape_A")
        shape_B = r.get("shape_B")
        f_A = r.get("f_A_hz")
        f_B = r.get("f_B_hz")
        decoh_A = r.get("decoh_A")
        decoh_B = r.get("decoh_B")
        mag_ratio = r.get("magnitude_ratio")
        coupling = r.get("coupling_val")

        dm = compute_destination_match(r) or {}

        cellA_centroid = r.get("cell_A__centroid_hz")
        cellB_centroid = r.get("cell_B__centroid_hz")
        cellA_bw = r.get("cell_A__bandwidth_hz")
        cellB_bw = r.get("cell_B__bandwidth_hz")
        cellA_ent = r.get("cell_A__entropy_bits")
        cellB_ent = r.get("cell_B__entropy_bits")

        rows.append({
            "config_id": cid,
            "shape_A": shape_A,
            "shape_B": shape_B,
            "shape_pair": f"{shape_A}+{shape_B}",
            "topology": topology,
            "coupling_val": coupling,
            "f_A_hz": f_A,
            "f_B_hz": f_B,
            "decoh_A": decoh_A,
            "decoh_B": decoh_B,
            "drive_ratio_bin": _drive_ratio_bin(f_A, f_B),
            "drive_ratio_log2": (np.log2(float(f_A)/float(f_B))
                                  if f_A and f_B and f_B > 0 else np.nan),
            "decoh_ratio_log2": (np.log2(float(decoh_A)/float(decoh_B))
                                  if decoh_A and decoh_B and decoh_B > 0 else np.nan),
            "magnitude_ratio": mag_ratio,
            "mag_residual": (mag_ratio - 1.0) if mag_ratio is not None else np.nan,
            "n_joint_peaks_evaluated": dm.get("n_joint_peaks_evaluated", 0),
            "frac_A_only": dm.get("frac_A_only", np.nan),
            "frac_B_only": dm.get("frac_B_only", np.nan),
            "frac_intersection": dm.get("frac_intersection", np.nan),
            "frac_neither": dm.get("frac_neither", np.nan),
            "frac_match_A": dm.get("frac_match_A", np.nan),
            "frac_match_B": dm.get("frac_match_B", np.nan),
            "expected_intersection": dm.get("expected_intersection_under_independence",
                                             np.nan),
            "obs_over_expected_ratio": dm.get("obs_over_expected_ratio", np.nan),
            "intersection_count": dm.get("intersection_count", 0),
            "cellA_centroid_hz": cellA_centroid,
            "cellB_centroid_hz": cellB_centroid,
            "asym_centroid": _asym(cellA_centroid, cellB_centroid),
            "asym_bw": _asym(cellA_bw, cellB_bw),
            "asym_entropy": _asym(cellA_ent, cellB_ent),
        })
    df = pd.DataFrame(rows)
    return df


def analyse_a_destination_match(df):
    """Aggregate destination-match by (topology, shape_pair).

    Computes mean obs_over_expected_ratio (independence null) and a
    one-sample t-test of (obs_over_expected - 1) vs 0 per group.
    """
    out = []
    for topo in sorted(df["topology"].dropna().unique()):
        sub = df[df["topology"] == topo]
        ratios = sub["obs_over_expected_ratio"].replace([np.inf, -np.inf], np.nan).dropna()
        if len(ratios) >= 3:
            t_stat, p_val = stats.ttest_1samp(ratios - 1.0, 0.0)
        else:
            t_stat, p_val = float("nan"), float("nan")
        out.append({
            "group": "topology=" + topo,
            "n": int(len(sub)),
            "n_with_finite_ratio": int(len(ratios)),
            "mean_frac_intersection": float(sub["frac_intersection"].mean()),
            "mean_frac_A_only": float(sub["frac_A_only"].mean()),
            "mean_frac_B_only": float(sub["frac_B_only"].mean()),
            "mean_frac_neither": float(sub["frac_neither"].mean()),
            "mean_obs_over_expected_ratio": float(ratios.mean()) if len(ratios) else float("nan"),
            "median_obs_over_expected_ratio": float(ratios.median()) if len(ratios) else float("nan"),
            "t_stat_vs_1": float(t_stat),
            "p_val_vs_1": float(p_val),
        })

    for shape_pair in sorted(df["shape_pair"].dropna().unique()):
        for topo in sorted(df["topology"].dropna().unique()):
            sub = df[(df["topology"] == topo) & (df["shape_pair"] == shape_pair)]
            if len(sub) < 3:
                continue
            ratios = sub["obs_over_expected_ratio"].replace([np.inf, -np.inf], np.nan).dropna()
            if len(ratios) >= 3:
                t_stat, p_val = stats.ttest_1samp(ratios - 1.0, 0.0)
            else:
                t_stat, p_val = float("nan"), float("nan")
            out.append({
                "group": f"shape={shape_pair}|topology={topo}",
                "n": int(len(sub)),
                "n_with_finite_ratio": int(len(ratios)),
                "mean_frac_intersection": float(sub["frac_intersection"].mean()),
                "mean_frac_A_only": float(sub["frac_A_only"].mean()),
                "mean_frac_B_only": float(sub["frac_B_only"].mean()),
                "mean_frac_neither": float(sub["frac_neither"].mean()),
                "mean_obs_over_expected_ratio":
                    float(ratios.mean()) if len(ratios) else float("nan"),
                "median_obs_over_expected_ratio":
                    float(ratios.median()) if len(ratios) else float("nan"),
                "t_stat_vs_1": float(t_stat),
                "p_val_vs_1": float(p_val),
            })

    # Plot: distribution of obs/expected ratio by topology
    fig, ax = plt.subplots(figsize=(9, 5))
    by_topo = []
    labels = []
    for topo in sorted(df["topology"].dropna().unique()):
        v = (df.loc[df["topology"] == topo, "obs_over_expected_ratio"]
               .replace([np.inf, -np.inf], np.nan).dropna().values)
        if len(v):
            by_topo.append(v); labels.append(f"{topo}\n(n={len(v)})")
    if by_topo:
        ax.boxplot(by_topo, labels=labels, showmeans=True)
        ax.axhline(1.0, color="red", linestyle="--", label="independence null = 1.0")
        ax.set_ylabel("observed / expected intersection ratio")
        ax.set_title("(a) Destination-match: joint top-10 vs intersection of A,B singles")
        ax.legend()
        plt.tight_layout()
        plt.savefig(os.path.join(PLOTS_DIR, "a_destination_match_by_topology.png"),
                    dpi=110)
    plt.close()

    fig, ax = plt.subplots(figsize=(9, 5))
    fracs = ["frac_intersection", "frac_A_only", "frac_B_only", "frac_neither"]
    means_by_topo = (df.groupby("topology")[fracs].mean()
                       if len(df["topology"].dropna().unique()) else None)
    if means_by_topo is not None and len(means_by_topo):
        means_by_topo.plot(kind="bar", stacked=True, ax=ax,
                            color=["#5dade2", "#f5b041", "#7dcea0", "#cccccc"])
        ax.set_ylabel("mean fraction of top-10 joint peaks")
        ax.set_title("(a) Joint-peak provenance by topology (intersection / A-only / B-only / neither)")
        ax.legend(loc="upper right", fontsize=8)
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.savefig(os.path.join(PLOTS_DIR, "a_match_to_intersection_distribution.png"),
                    dpi=110)
    plt.close()

    return out


def analyse_b_mag_residual(df):
    """(b) Group by (topology, shape_pair, drive_ratio_bin); report
    mean +- SE of mag_residual. Then test correlation of mag_residual
    with frac_intersection AND with intersection_count."""
    rows = []
    grouped = df.groupby(["topology", "shape_pair", "drive_ratio_bin"])
    for (topo, sp, drb), sub in grouped:
        n = len(sub)
        if n < THRESHOLDS["mag_residual_min_n_per_group"]:
            continue
        mr = sub["mag_residual"].dropna()
        if len(mr) == 0:
            continue
        mean_mr = float(mr.mean())
        se_mr = float(mr.std(ddof=1) / np.sqrt(len(mr))) if len(mr) > 1 else float("nan")
        # one-sample test of mr vs 0
        if len(mr) >= 3:
            t_stat, p_val = stats.ttest_1samp(mr, 0.0)
        else:
            t_stat, p_val = float("nan"), float("nan")
        rows.append({
            "topology": topo,
            "shape_pair": sp,
            "drive_ratio_bin": drb,
            "n": int(n),
            "mean_mag_residual": mean_mr,
            "se_mag_residual": se_mr,
            "t_stat_vs_0": float(t_stat),
            "p_val_vs_0": float(p_val),
            "frac_pos_residual": float((mr > 0).sum() / len(mr)),
        })

    # Correlation: mag_residual vs frac_intersection
    sub = df.dropna(subset=["mag_residual", "frac_intersection"])
    if len(sub) >= 3:
        r_pearson, p_pearson = stats.pearsonr(sub["mag_residual"], sub["frac_intersection"])
        r_spearman, p_spearman = stats.spearmanr(sub["mag_residual"], sub["frac_intersection"])
    else:
        r_pearson = p_pearson = r_spearman = p_spearman = float("nan")

    sub2 = df.dropna(subset=["mag_residual", "intersection_count"])
    if len(sub2) >= 3:
        r_p2, p_p2 = stats.pearsonr(sub2["mag_residual"], sub2["intersection_count"])
        r_s2, p_s2 = stats.spearmanr(sub2["mag_residual"], sub2["intersection_count"])
    else:
        r_p2 = p_p2 = r_s2 = p_s2 = float("nan")

    # Plot: mag_residual vs intersection_count, coloured by topology
    fig, ax = plt.subplots(figsize=(9, 5))
    for topo in sorted(df["topology"].dropna().unique()):
        s = df[df["topology"] == topo].dropna(subset=["mag_residual", "intersection_count"])
        if len(s):
            ax.scatter(s["intersection_count"], s["mag_residual"],
                       label=f"{topo} (n={len(s)})", alpha=0.55, s=18)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_xlabel("intersection peak count (# joint top-10 matched to BOTH single A and single B)")
    ax.set_ylabel("magnitude_ratio - 1")
    ax.set_title(f"(b) Mag-ratio residual vs peak-intersection count\n"
                  f"Pearson r = {r_p2:+.3f} (p = {p_p2:.3g})  |  "
                  f"Spearman rho = {r_s2:+.3f} (p = {p_s2:.3g})")
    ax.legend(fontsize=8)
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "b_mag_residual_vs_intersection.png"), dpi=110)
    plt.close()

    fig, ax = plt.subplots(figsize=(9, 5))
    by_topo = []
    labels = []
    for topo in sorted(df["topology"].dropna().unique()):
        v = df.loc[df["topology"] == topo, "mag_residual"].dropna().values
        if len(v):
            by_topo.append(v); labels.append(f"{topo}\n(n={len(v)})")
    if by_topo:
        ax.boxplot(by_topo, labels=labels, showmeans=True)
        ax.axhline(0, color="red", linestyle="--", label="orthodox = 0")
        ax.set_ylabel("magnitude_ratio - 1")
        ax.set_title("(b) Mag-ratio residual by topology")
        ax.legend()
        plt.tight_layout()
        plt.savefig(os.path.join(PLOTS_DIR, "b_mag_residual_by_topology.png"), dpi=110)
    plt.close()

    return {
        "groupwise": rows,
        "corr_mag_residual_vs_frac_intersection": {
            "n": int(len(sub)),
            "pearson_r": float(r_pearson), "pearson_p": float(p_pearson),
            "spearman_r": float(r_spearman), "spearman_p": float(p_spearman),
        },
        "corr_mag_residual_vs_intersection_count": {
            "n": int(len(sub2)),
            "pearson_r": float(r_p2), "pearson_p": float(p_p2),
            "spearman_r": float(r_s2), "spearman_p": float(p_s2),
        },
    }


def analyse_c_asymmetry(df):
    """For configs with asymmetric drives (f_A != f_B OR decoh_A != decoh_B),
    regress asymmetry features on drive parameters and look for residual
    structure correlated with intersection_count.

    Linear model: asym_centroid ~ drive_ratio_log2 + decoh_ratio_log2.
    Residual = observed - predicted. Then correlate residual with
    intersection_count.
    """
    asym = df[(df["drive_ratio_log2"].abs() > 1e-6) | (df["decoh_ratio_log2"].abs() > 1e-6)]
    asym = asym.dropna(subset=["asym_centroid", "drive_ratio_log2", "decoh_ratio_log2"])

    out = {}
    if len(asym) < 5:
        out["status"] = "INSUFFICIENT_ASYMMETRIC_CONFIGS"
        out["n"] = int(len(asym))
        return out

    X = np.column_stack([
        np.ones(len(asym)),
        asym["drive_ratio_log2"].values,
        asym["decoh_ratio_log2"].values,
    ])
    out["status"] = "OK"
    out["n"] = int(len(asym))

    # Fit all three asym features and residualise
    res_corrs = {}
    for feat in ("asym_centroid", "asym_bw", "asym_entropy"):
        y = asym[feat].values.astype(float)
        good = np.isfinite(y)
        if good.sum() < 5:
            continue
        Xg = X[good]; yg = y[good]
        try:
            beta, *_ = np.linalg.lstsq(Xg, yg, rcond=None)
            yhat = Xg @ beta
            resid = yg - yhat
            ss_resid = float((resid ** 2).sum())
            ss_tot = float(((yg - yg.mean()) ** 2).sum())
            r2 = 1.0 - ss_resid / ss_tot if ss_tot > 0 else float("nan")
        except Exception as e:
            beta = [float("nan")] * 3
            resid = np.full_like(yg, np.nan)
            r2 = float("nan")

        # Correlate residual with intersection_count
        ic = asym.loc[asym.index[good], "intersection_count"].values
        ic_good = np.isfinite(ic) & np.isfinite(resid)
        if ic_good.sum() >= 5:
            r_p, p_p = stats.pearsonr(resid[ic_good], ic[ic_good])
            r_s, p_s = stats.spearmanr(resid[ic_good], ic[ic_good])
        else:
            r_p = p_p = r_s = p_s = float("nan")

        res_corrs[feat] = {
            "n_used": int(good.sum()),
            "beta_intercept": float(beta[0]),
            "beta_drive_ratio_log2": float(beta[1]),
            "beta_decoh_ratio_log2": float(beta[2]),
            "r2": float(r2),
            "residual_vs_intersection_count": {
                "n": int(ic_good.sum()),
                "pearson_r": float(r_p), "pearson_p": float(p_p),
                "spearman_r": float(r_s), "spearman_p": float(p_s),
            },
        }

    out["per_feature"] = res_corrs

    # Plot one combined scatter for the strongest feature: asym_centroid.
    fc = res_corrs.get("asym_centroid")
    if fc is not None:
        y = asym["asym_centroid"].values.astype(float)
        good = np.isfinite(y)
        Xg = X[good]; yg = y[good]
        beta = np.array([fc["beta_intercept"], fc["beta_drive_ratio_log2"],
                         fc["beta_decoh_ratio_log2"]])
        resid = yg - Xg @ beta
        ic = asym.loc[asym.index[good], "intersection_count"].values
        topo = asym.loc[asym.index[good], "topology"].values
        fig, ax = plt.subplots(figsize=(9, 5))
        for t in sorted(set(topo)):
            mask = (topo == t)
            ax.scatter(ic[mask], resid[mask], label=f"{t} (n={int(mask.sum())})",
                        alpha=0.55, s=18)
        ax.axhline(0, color="black", linewidth=0.8)
        ax.set_xlabel("intersection_count (joint top-10 ∩ singleA, singleB)")
        ax.set_ylabel("asym_centroid residual after drive/decoh regression")
        rvc = fc["residual_vs_intersection_count"]
        ax.set_title(f"(c) Asym_centroid residual vs intersection_count\n"
                      f"Pearson r = {rvc['pearson_r']:+.3f} (p = {rvc['pearson_p']:.3g})")
        ax.legend(fontsize=8)
        plt.tight_layout()
        plt.savefig(os.path.join(PLOTS_DIR, "c_asymmetry_residual_vs_intersection.png"),
                     dpi=110)
        plt.close()

    return out


def assign_verdicts(df, b_corr):
    """For each config, classify as ORTHODOX / DESTINATION-MATCHED / INCONCLUSIVE.

    DESTINATION-MATCHED requires:
      - obs_over_expected_ratio >= effect_min (>1.5x)
      - finite, non-trivial expected_intersection (so obs/exp is well-defined)
      - n_joint_peaks_evaluated >= joint_top_n (full peak window evaluated)

    INCONCLUSIVE if any input is missing or n is too small.
    Else ORTHODOX (joint peaks consistent with independent draw from union).
    """
    effect_min = THRESHOLDS["destination_match_effect_min"]
    n_required = THRESHOLDS["joint_top_n"]
    verdicts = []
    reasons = []
    for _, r in df.iterrows():
        n = int(r["n_joint_peaks_evaluated"])
        ratio = r["obs_over_expected_ratio"]
        exp_int = r["expected_intersection"]
        if n < n_required:
            verdicts.append("INCONCLUSIVE")
            reasons.append(f"only {n} joint peaks (< {n_required})"); continue
        if not np.isfinite(ratio):
            if r["intersection_count"] > 0:
                # observed > 0 but expected = 0 (one of the singles had no
                # peaks in window) — flag as inconclusive rather than infinity
                verdicts.append("INCONCLUSIVE")
                reasons.append("expected intersection = 0 (degenerate single peak list)")
            else:
                verdicts.append("ORTHODOX")
                reasons.append("intersection = 0, expected = 0 (no overlap, no claim)")
            continue
        if ratio >= effect_min:
            verdicts.append("DESTINATION-MATCHED")
            reasons.append(f"obs/expected = {ratio:.2f}x (>= {effect_min}x)")
        else:
            verdicts.append("ORTHODOX")
            reasons.append(f"obs/expected = {ratio:.2f}x (< {effect_min}x)")
    df = df.copy()
    df["verdict"] = verdicts
    df["verdict_reason"] = reasons
    return df


def plot_verdict_breakdown(df):
    """Stacked bar of verdict counts by (shape_pair, topology)."""
    if df.empty:
        return
    pivot = (df.groupby(["shape_pair", "topology", "verdict"])
                 .size().unstack(fill_value=0))
    if pivot.empty:
        return
    fig, ax = plt.subplots(figsize=(13, 6))
    pivot.plot(kind="bar", stacked=True, ax=ax, colormap="tab10")
    ax.set_ylabel("# configs")
    ax.set_title("(d) Verdict breakdown by shape_pair x topology")
    ax.legend(loc="upper right", fontsize=8)
    plt.xticks(rotation=80, fontsize=7)
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "d_verdict_breakdown_by_shape_topology.png"),
                 dpi=110)
    plt.close()


# ----------------------------------------------------------------------------
# Entry point
# ----------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                  formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pickle", help="path to jj_fingerprints.pkl (auto-detected if omitted)")
    args = ap.parse_args()

    print("=" * 70)
    print("JJ Completion-Latch Analysis — destination-match scan on existing pull")
    print("=" * 70)

    t0 = time.time()
    records, pickle_path = load_pickle(args.pickle)
    df = build_dataframe(records)
    print(f"  built dataframe: {len(df)} rows, {len(df.columns)} columns")

    print("\n--- (a) destination-match ---")
    a_summary = analyse_a_destination_match(df)
    print(f"  computed {len(a_summary)} group rows")

    print("\n--- (b) mag_ratio residual ---")
    b_result = analyse_b_mag_residual(df)
    print(f"  groupwise rows: {len(b_result['groupwise'])}")
    print(f"  corr(mag_residual, intersection_count): "
          f"r={b_result['corr_mag_residual_vs_intersection_count']['pearson_r']:+.3f}  "
          f"p={b_result['corr_mag_residual_vs_intersection_count']['pearson_p']:.3g}")

    print("\n--- (c) asymmetry residual ---")
    c_result = analyse_c_asymmetry(df)
    print(f"  status: {c_result.get('status')}, n_asym: {c_result.get('n')}")

    print("\n--- (d) per-config verdicts ---")
    df_v = assign_verdicts(df, b_result)
    verdict_counts = df_v["verdict"].value_counts().to_dict()
    print(f"  verdict counts: {verdict_counts}")
    plot_verdict_breakdown(df_v)

    csv_path = os.path.join(OUT_DIR, "verdict_per_config.csv")
    df_v.to_csv(csv_path, index=False)
    print(f"  wrote: {csv_path}")

    summary = {
        "thresholds_used": THRESHOLDS,
        "pickle_path": pickle_path,
        "n_configs": int(len(df_v)),
        "verdict_counts": verdict_counts,
        "verdict_breakdown_by_shape_topology": (
            df_v.groupby(["shape_pair", "topology", "verdict"]).size()
                 .reset_index(name="n").to_dict(orient="records")
        ),
        "a_destination_match_groupwise": a_summary,
        "b_mag_residual": b_result,
        "c_asymmetry_residual": c_result,
        "elapsed_s": float(time.time() - t0),
        "run_timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
    }
    summary_path = os.path.join(OUT_DIR, "summary.json")
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2, default=float)
    print(f"  wrote: {summary_path}")
    print(f"  plots: {PLOTS_DIR}")
    print(f"\nDONE in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
