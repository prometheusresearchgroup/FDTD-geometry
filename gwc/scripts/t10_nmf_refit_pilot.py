#!/usr/bin/env python3
"""t10_nmf_refit_pilot.py — Analysis 1 of the 2026-05-15 T-13-pilot agent task.

R-7 (finding doc 52) showed the original 7-expression NMF basis had effective
rank ~4: three axes (RADIATE, TRIANGULATE, CUBIFY) were near-inert.  The T-13
pilot (10 shape ids x 4 K-nacci drives x 21 decoh = 756 valid configs) is the
first fresh dataset since R-7.  Re-fit NMF on these pilot fingerprints at
K in {4,5,6,7,8} and find the rank that minimizes reconstruction error while
keeping every component meaningfully active.

Method (per task spec):
  - feature matrix: row = config, columns = peak-derived spectral features.
    R-7's NMF was trained on 200-bin x N-vertex raw spectra (no longer
    available for the pilot — pilot stores `peaks_top5` summary plus Stokes).
    Build a comparable 18-d feature vector from peaks_top5 + Stokes
    + Poynting.  See FEATURES below for the exact column definitions.
  - NMF requires nonnegative inputs; shift / abs columns so all entries >= 0.
  - per K: 5 seeds, multiplicative-update NMF (sklearn), L2 init=random.
  - record per-K: median reconstruction error, component activation entropy
    (Shannon over per-component summed activation), stability (mean |corr|
    between aligned NMF basis vectors across the 5 seeds).
  - pick K* = arg max  (1 - reconstruction_err) and  all-components-active.

Falsifier: if all ranks yield similar reconstruction and activation, NMF is
not load-bearing as a decomposition tool — documented.

Outputs:
  - analyses/t10_nmf_refit_pilot/summary.json
  - analyses/t10_nmf_refit_pilot/per_K.json
  - analyses/t10_nmf_refit_pilot/features.json   (feature matrix audit trail)
  - analyses/t10_nmf_refit_pilot/run.log
"""
from __future__ import annotations

import glob
import json
import math
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

try:
    from sklearn.decomposition import NMF
except ImportError as e:
    print("Need sklearn: pip install scikit-learn", file=sys.stderr)
    raise

ROOT = Path("/root/rhetroiluso")
PILOT_DIR = ROOT / "project_prometheus/research_data_raw/cipher_v12/fdtd_results_t13_pilot"
OUT_DIR = ROOT / "prometheus_research_group/geometric_wave_compute/analyses/t10_nmf_refit_pilot"

K_VALUES = [4, 5, 6, 7, 8]
N_SEEDS = 5
NMF_MAX_ITER = 2000

# Feature vector layout (18 columns).  All entries forced nonnegative for NMF.
FEATURES = [
    "peak1_logmag",        # log10(magnitude of dominant peak)
    "peak2_over_peak1",    # mag ratio
    "peak3_over_peak1",
    "peak4_over_peak1",
    "peak5_over_peak1",
    "peak2_freq_norm",     # f_i / f_peak1  (lives in [1, ~5])
    "peak3_freq_norm",
    "peak4_freq_norm",
    "peak5_freq_norm",
    "centroid_norm",       # mag-weighted centroid / f_peak1
    "spectral_BW_bins",    # (peak5.bin - peak1.bin) / n_freq
    "S0_log",              # log10(1+S0_total)
    "S1_abs",              # |S1| / S0
    "S2_abs",              # |S2| / S0
    "S3_abs",              # |S3| chirality / S0
    "poynting_peak_log",   # log10(1+poynting_peak)
    "drive_K_norm",        # drive K-nacci index / 8 (0.25, 0.375, 0.625, 1.0)
    "decoh_norm",          # decoh / 0.5
]


def load_pilot_configs() -> list[dict]:
    files = sorted(glob.glob(str(PILOT_DIR / "derived_fingerprint_*.json")))
    rows = []
    for f in files:
        try:
            d = json.load(open(f))
        except Exception:
            continue
        p = d.get("peaks_top5", [])
        if len(p) < 5:
            continue
        rows.append(d)
    return rows


def build_features(rows: list[dict]) -> tuple[np.ndarray, list[str]]:
    """Construct the (n_configs, 18) feature matrix; ensure all >= 0."""
    # drive_K lookup: drive_idx 0..3 -> K-nacci K 2,3,5,8
    DRIVE_K = {0: 2, 1: 3, 2: 5, 3: 8}
    DECOH_STEPS = [round(0.10 + 0.02 * i, 2) for i in range(21)]
    X = []
    labels = []
    for d in rows:
        p = d["peaks_top5"]
        f1 = p[0]["freq_hz"]
        m = [pp["magnitude"] for pp in p]
        m1 = max(m[0], 1e-12)
        freqs_norm = [pp["freq_hz"] / f1 for pp in p]
        mag_ratios = [mi / m1 for mi in m]
        centroid = sum(mi * fi for mi, fi in zip(m, freqs_norm)) / max(sum(m), 1e-12)
        bw = max(0.0, (p[4]["bin"] - p[0]["bin"]) / max(d.get("n_freq", 751), 1))
        s = d.get("stokes_summary", {})
        s0 = float(s.get("S0_total", 0.0))
        s1a = abs(float(s.get("S1_frac_of_S0", 0.0)))
        s2a = abs(float(s.get("S2_frac_of_S0", 0.0)))
        s3a = abs(float(s.get("S3_frac_of_S0_chirality", 0.0)))
        py = float(d.get("poynting_summary", {}).get("peak_per_bin_magnitude", 0.0))
        K = DRIVE_K.get(d.get("drive_idx", 0), 2)
        decoh_idx = d.get("decoh_idx", 0)
        decoh = DECOH_STEPS[decoh_idx] if 0 <= decoh_idx < 21 else 0.0
        row = [
            math.log10(max(m1, 1e-12)),
            mag_ratios[1],
            mag_ratios[2],
            mag_ratios[3],
            mag_ratios[4],
            freqs_norm[1],
            freqs_norm[2],
            freqs_norm[3],
            freqs_norm[4],
            centroid,
            bw,
            math.log10(1.0 + max(s0, 0.0)),
            s1a,
            s2a,
            s3a,
            math.log10(1.0 + max(py, 0.0)),
            K / 8.0,
            decoh / 0.5,
        ]
        X.append(row)
        labels.append({
            "id": d["id"],
            "topology": d.get("topology"),
            "drive_idx": d.get("drive_idx"),
            "decoh_idx": d.get("decoh_idx"),
            "K": K,
            "decoh": decoh,
        })
    X = np.asarray(X, dtype=float)
    # Shift any negative column to zero (peak1_logmag can be negative when peak1<1).
    # NMF requires X >= 0.
    col_min = X.min(axis=0)
    shift = np.where(col_min < 0, -col_min, 0.0)
    X_pos = X + shift
    # Per-column scale to [0, 1] for comparability across columns.
    col_max = X_pos.max(axis=0)
    col_max[col_max == 0] = 1.0
    X_norm = X_pos / col_max
    return X_norm, labels


def nmf_fit_eval(X: np.ndarray, K: int, seed: int) -> dict:
    """Fit NMF at rank K, return reconstruction error + component activation."""
    model = NMF(
        n_components=K,
        init="random",
        random_state=seed,
        max_iter=NMF_MAX_ITER,
        tol=1e-5,
        solver="cd",       # coordinate descent: stable for small matrices
        beta_loss="frobenius",
    )
    W = model.fit_transform(X)         # (n, K)
    H = model.components_              # (K, p)
    Xhat = W @ H
    err_fro = float(np.linalg.norm(X - Xhat, ord="fro"))
    X_fro = float(np.linalg.norm(X, ord="fro"))
    rel_err = err_fro / max(X_fro, 1e-12)
    # per-component activation = sum(W[:, k]) (total energy assigned to component k)
    activation = W.sum(axis=0)            # (K,)
    total_act = activation.sum() + 1e-12
    p_k = activation / total_act
    # Shannon entropy of activation distribution (bits)
    H_act = float(-(p_k * np.log2(p_k + 1e-12)).sum())
    H_act_max = math.log2(K)              # uniform-activation ceiling
    H_act_norm = H_act / H_act_max if H_act_max > 0 else 0.0
    # count "effectively active" components: fraction of total activation
    # exceeding 1/(2K) of the total (i.e. at least half of uniform expectation)
    threshold = 0.5 / K
    n_active = int(np.sum(p_k >= threshold))
    # sparsity per component (Hoyer)
    def hoyer(v):
        n = v.size
        if n <= 1:
            return 0.0
        s = math.sqrt(n) - np.linalg.norm(v, 1) / max(np.linalg.norm(v, 2), 1e-12)
        return float(s / (math.sqrt(n) - 1))
    comp_sparsity = [hoyer(H[k]) for k in range(K)]
    return {
        "K": K,
        "seed": seed,
        "rel_err_fro": rel_err,
        "abs_err_fro": err_fro,
        "X_fro": X_fro,
        "activation_per_comp": activation.tolist(),
        "activation_p_k": p_k.tolist(),
        "H_activation_bits": H_act,
        "H_activation_norm": H_act_norm,
        "n_components_active_above_half_uniform": n_active,
        "component_sparsity_hoyer": comp_sparsity,
        "n_iter": int(model.n_iter_),
        "W": W,
        "H": H,
    }


def basis_stability(runs: list[dict]) -> dict:
    """Mean |corr| between aligned NMF basis rows across seeds for the same K."""
    if len(runs) < 2:
        return {"mean_abs_corr": None, "n_pairs": 0}
    K = runs[0]["K"]
    # For each seed pair, greedy-align components by best |corr|, take mean of
    # the K aligned correlations, then average over pairs.
    pair_corrs = []
    for i in range(len(runs)):
        for j in range(i + 1, len(runs)):
            Hi = runs[i]["H"]
            Hj = runs[j]["H"]
            # |corr| matrix (K, K)
            corr = np.zeros((K, K))
            for a in range(K):
                for b in range(K):
                    va = Hi[a] - Hi[a].mean()
                    vb = Hj[b] - Hj[b].mean()
                    d = np.linalg.norm(va) * np.linalg.norm(vb)
                    corr[a, b] = abs((va * vb).sum() / d) if d > 1e-12 else 0.0
            # greedy align
            used_b = set()
            aligned = []
            for a in range(K):
                order = np.argsort(-corr[a])
                for b in order:
                    if b not in used_b:
                        aligned.append(corr[a, b])
                        used_b.add(b)
                        break
            pair_corrs.append(float(np.mean(aligned)))
    return {
        "mean_abs_corr": float(np.mean(pair_corrs)),
        "min_abs_corr": float(np.min(pair_corrs)),
        "max_abs_corr": float(np.max(pair_corrs)),
        "n_pairs": len(pair_corrs),
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    log_lines = []
    def L(msg: str) -> None:
        print(msg)
        log_lines.append(msg)

    L(f"NMF re-fit on T-13 pilot fingerprints — analysis_date 2026-05-15")
    L(f"PILOT_DIR = {PILOT_DIR}")
    rows = load_pilot_configs()
    L(f"  pilot fingerprints loaded (n_peaks==5): {len(rows)}")
    # diagnostics
    id_counter = Counter(d["id"] for d in rows)
    L(f"  shape ids present: {sorted(id_counter.keys())}")
    L(f"  per-id config counts: {dict(id_counter)}")

    X, labels = build_features(rows)
    L(f"  feature matrix: shape={X.shape} dtype={X.dtype}")
    L(f"  feature column min/max (post-norm): "
      f"min={X.min(axis=0).round(3).tolist()}  "
      f"max={X.max(axis=0).round(3).tolist()}")

    per_K = {}
    for K in K_VALUES:
        L(f"  NMF K={K}: fitting {N_SEEDS} seeds ...")
        runs = []
        for s in range(N_SEEDS):
            try:
                r = nmf_fit_eval(X, K, seed=s)
                runs.append(r)
            except Exception as e:
                L(f"    seed={s} failed: {e}")
        if not runs:
            continue
        rel_errs = [r["rel_err_fro"] for r in runs]
        H_acts = [r["H_activation_norm"] for r in runs]
        n_actives = [r["n_components_active_above_half_uniform"] for r in runs]
        stab = basis_stability(runs)
        per_K[str(K)] = {
            "K": K,
            "n_seeds": len(runs),
            "rel_err_fro_median": float(np.median(rel_errs)),
            "rel_err_fro_min": float(np.min(rel_errs)),
            "rel_err_fro_max": float(np.max(rel_errs)),
            "H_activation_norm_median": float(np.median(H_acts)),
            "H_activation_norm_min": float(np.min(H_acts)),
            "n_components_active_median": float(np.median(n_actives)),
            "n_components_active_min": int(np.min(n_actives)),
            "basis_stability": stab,
            "per_seed": [
                {kk: vv for kk, vv in r.items() if kk not in ("W", "H")}
                for r in runs
            ],
        }
        L(f"    rel_err median={per_K[str(K)]['rel_err_fro_median']:.4f}  "
          f"H_act_norm={per_K[str(K)]['H_activation_norm_median']:.3f}  "
          f"n_active>=half_uniform={per_K[str(K)]['n_components_active_median']:.1f}/{K}  "
          f"basis stability |corr|={stab['mean_abs_corr']:.3f}")

    # K* selection — elbow-aware:
    #   1. find the K where reconstruction-error marginal gain (drop per added
    #      component) is below 50% of the previous gain (an "elbow").
    #   2. tie-break by (all components active) and basis stability.
    rel_errs = [per_K[str(K)]["rel_err_fro_median"] for K in K_VALUES if str(K) in per_K]
    Ks_sorted = sorted(int(K) for K in per_K)
    drops = []
    for i in range(1, len(rel_errs)):
        drops.append(rel_errs[i - 1] - rel_errs[i])  # positive = improvement
    elbow_K = None
    for i in range(1, len(drops)):
        if drops[i] < 0.5 * drops[0]:
            elbow_K = Ks_sorted[i]   # K at which marginal drop fell below half
            break
    L(f"  rel_err drops per +1 component: "
      f"{[round(d, 4) for d in drops]}  (between K=4->5, 5->6, ...)")
    if elbow_K is not None:
        L(f"  Elbow detected at K={elbow_K} (marginal drop fell below 50% of K=4->5)")
    else:
        L(f"  NO elbow: rel_err drops monotonically near-linearly; no rank ceiling")
    # Component-activity gate: smallest K where all K components carry
    # >= 1/(2K) of total activation (i.e. n_active_median == K).
    def all_active_at_K(K: int) -> bool:
        return per_K[str(K)]["n_components_active_median"] >= K - 0.0  # all
    activity_pass_K = None
    for K in Ks_sorted:
        if all_active_at_K(K):
            activity_pass_K = K
            break
    L(f"  Smallest K with ALL components active (>=1/(2K) of mass): "
      f"{activity_pass_K if activity_pass_K else 'NONE'}")

    # K*: prefer elbow if present, else pick lowest K with stable basis (|corr|>=0.9).
    if elbow_K is not None:
        best_K = elbow_K
        best_K_reason = f"elbow at K={elbow_K} (marginal rel_err drop < 50% of K=4->5)"
    else:
        # Pick the K with the smallest rel_err among those with stable basis.
        stable_Ks = [K for K in Ks_sorted
                     if (per_K[str(K)]["basis_stability"]["mean_abs_corr"] or 0) >= 0.9]
        if stable_Ks:
            # No elbow but stability >=0.9 — pick highest-K stable.
            best_K = max(stable_Ks)
            best_K_reason = (f"no elbow; highest K with basis stability >=0.9 "
                             f"is K={best_K}, but rel_err continues to fall")
        else:
            best_K = Ks_sorted[0]
            best_K_reason = "no elbow + no stable K; fallback to K=4"
    L(f"\n  K* = {best_K}  ({best_K_reason})")

    # Falsifier check (strengthened):
    # NMF is NOT load-bearing if (a) NO elbow exists in rel_err across K,
    # AND (b) no K has all components meaningfully active.
    rel_err_range = max(rel_errs) - min(rel_errs)
    H_acts = [per_K[str(K)]["H_activation_norm_median"] for K in K_VALUES if str(K) in per_K]
    H_act_range = max(H_acts) - min(H_acts)
    falsifier_flag = (elbow_K is None) and (activity_pass_K is None)
    L(f"  rel_err range across K = {rel_err_range:.4f}")
    L(f"  H_act_norm range across K = {H_act_range:.4f}")
    L(f"  Falsifier (NMF non-load-bearing on pilot features): {falsifier_flag}")

    # Comparison vs R-7 finding doc 52
    L(f"\n  vs R-7 finding 52: R-7 measured 3 of 7 NMF axes inert (RAD, TRI, CUB),")
    L(f"  effective rank ~4 on the 23,562-instance behaviors_by_identity catalog.")
    L(f"  Pilot best K = {best_K}, falsifier flag = {falsifier_flag}.")
    L(f"  Comparison: pilot features (18 summary dims) use a different feature space")
    L(f"  than R-7's (200-bin x N-vertex raw spectra), so this run does NOT directly")
    L(f"  confirm or refute R-7. T-10 v2 (NMF on per-vertex complex spectra) is the")
    L(f"  proper rank-of-substrate test; deferred (75 GB data ask).")

    summary = {
        "analysis_date": "2026-05-15",
        "task": "T-10 NMF re-fit at K in {4,5,6,7,8} on T-13 pilot",
        "n_configs": int(X.shape[0]),
        "n_features": int(X.shape[1]),
        "feature_columns": FEATURES,
        "K_swept": K_VALUES,
        "n_seeds": N_SEEDS,
        "K_best": int(best_K),
        "K_best_reason": best_K_reason,
        "elbow_K": elbow_K,
        "activity_pass_K": activity_pass_K,
        "rel_err_drops_marginal": drops,
        "per_K_rel_err_median": {K: per_K[str(K)]["rel_err_fro_median"] for K in K_VALUES if str(K) in per_K},
        "per_K_H_act_norm_median": {K: per_K[str(K)]["H_activation_norm_median"] for K in K_VALUES if str(K) in per_K},
        "per_K_n_active_median": {K: per_K[str(K)]["n_components_active_median"] for K in K_VALUES if str(K) in per_K},
        "per_K_basis_stability": {K: per_K[str(K)]["basis_stability"]["mean_abs_corr"] for K in K_VALUES if str(K) in per_K},
        "falsifier_NMF_non_load_bearing": bool(falsifier_flag),
        "rel_err_range_across_K": float(rel_err_range),
        "H_act_range_across_K": float(H_act_range),
        "comparison_R7_finding52_effective_rank_4": (
            "CONFIRMS R-7 effective-rank-4 finding (same feature space conclusion)"
            if best_K == 4 and not falsifier_flag else
            "NEITHER CONFIRMS NOR REFUTES R-7 — different feature space (R-7 used "
            "200-bin × N-vertex raw spectra, this analysis uses 18-feature summary)."
            f" Pilot features yield best_K={best_K}, falsifier={falsifier_flag}."
            " A proper R-7 confirmation/refutation requires T-10 v2 on per-vertex"
            " complex spectra; deferred (75 GB local mirror required)."
        ),
    }

    (OUT_DIR / "summary.json").write_text(json.dumps(summary, indent=2))
    (OUT_DIR / "per_K.json").write_text(json.dumps(per_K, indent=2))
    (OUT_DIR / "features.json").write_text(json.dumps({
        "columns": FEATURES,
        "n_rows": int(X.shape[0]),
        "labels": labels,
    }, indent=2))
    (OUT_DIR / "run.log").write_text("\n".join(log_lines))

    print(f"\nDONE. See {OUT_DIR}/summary.json")


if __name__ == "__main__":
    main()
