"""T-10 v2 — NMF on RAW per-vertex amplitude spectra (drive-comb-masked),
re-running R-7's effective-rank-4 test on the proper feature space.

Background. T-10 v1 (finding 60) FALSIFIER POSITIVE: NMF on the 18-feature
summary matrix from derived_fingerprints showed no elbow and no K with
all components active. Finding 60 was explicit that this did NOT
contradict R-7 doc 52's effective-rank-4 result on the 200-bin ×
N-vertex raw spectra, and queued T-10 v2 on the per-vertex full spectra
as the proper test. The pilot npy files (`vert_spec_E_complex.npy`)
are now on local; this is that test.

Method (committed up front).

  Per-config feature row. Drive-comb-masked amplitude spectrum,
  concatenated across vertex probes. Build per-probe magnitude
  (sqrt sum |Ei|^2 over xyz components), mask drive harmonics
  (± mask_radius bins of f_drive·n), zero out masked bins to keep
  off-comb cavity-response signal only. Result per config:
  (n_probes × n_freq) feature vector — i.e. the raw cavity-response
  spectrum NMF was originally trained on in R-7 doc 52.

  Vertex count varies by shape (4 .. 12). To get a fixed-width
  feature matrix, pad with zeros to MAX_PROBES = 12. Padding does
  not introduce signal — NMF will learn that those columns are
  zero for the small-vertex shapes.

  NMF parameters. Identical to T-10 v1 (finding 60) for direct
  comparison:
    sklearn NMF(init='random', solver='cd',
                beta_loss='frobenius', tol=1e-5, max_iter=2000)
    seeds per K: 5
    K swept: {4, 5, 6, 7, 8}

  Metrics (identical to v1). Reconstruction error rel_err_fro,
  activation entropy H_act_norm, component-activity gate
  (≥ 0.5/K of total activation per component), basis stability
  (greedy-aligned mean |corr| across seed pairs).

  Elbow detector. First K where marginal drop < 0.5 × K=4→5 drop.

  Pre-registered hypothesis (per finding 60 follow-up):
    R-7 found effective rank ~ 4 on raw spectra. v2 should
    either CONFIRM rank-4 (elbow at K=4) or shift to a different
    rank. The summary-features falsifier (no elbow, no full-active
    K) is now expected to NOT fire because the feature space is
    richer.

  Falsifier (identical to v1): if all ranks give similar
  reconstruction (no elbow) AND no K passes the activity gate, NMF
  is not load-bearing on this feature space either.

  Reconciliation gate: if K=4 gives a clean elbow with all
  components active, R-7's rank-4 claim is reproduced on the
  pilot raw spectra.

Inputs.
  data/t13_pilot_results/derived_fingerprint_<id>_d<D>_dc<DC>.json
  data/t13_pilot_results/npy_<id>_d<D>_dc<DC>/freqs.npy
  data/t13_pilot_results/npy_<id>_d<D>_dc<DC>/vert_spec_E_complex.npy

Outputs.
  analyses/t10_v2_raw_spectra/summary.json
  analyses/t10_v2_raw_spectra/per_K.json
  analyses/t10_v2_raw_spectra/features.json     (matrix audit, partial)
  analyses/t10_v2_raw_spectra/run.log
"""

from __future__ import annotations

import json
import math
import os
import sys
from collections import defaultdict

import numpy as np
from sklearn.decomposition import NMF
from sklearn.exceptions import ConvergenceWarning
import warnings

warnings.simplefilter("ignore", ConvergenceWarning)

DATA_ROOT_DEFAULT = (
    "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
    "data/t13_pilot_results"
)
OUTPUT_DIR_DEFAULT = (
    "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
    "analyses/t10_v2_raw_spectra"
)

DRIVE_K = {0: 2, 1: 3, 2: 5, 3: 8}
MASK_RADIUS_BINS = 2
MAX_PROBES = 14  # pilot shapes have 4..14 verts (Heptagonal Prism = 14)
K_VALUES = [4, 5, 6, 7, 8]
N_SEEDS = 5
NMF_TOL = 1e-5
NMF_MAX_ITER = 2000


def list_fingerprints(data_root):
    out = []
    for fname in sorted(os.listdir(data_root)):
        if not fname.startswith("derived_fingerprint_"):
            continue
        try:
            with open(os.path.join(data_root, fname)) as f:
                d = json.load(f)
        except Exception:
            continue
        out.append({
            "id": d["id"],
            "topology": d["topology"],
            "drive_idx": d["drive_idx"],
            "decoh_idx": d["decoh_idx"],
            "drive_K": DRIVE_K.get(d["drive_idx"]),
            "f_drive_hz": d["f_drive_hz"],
            "n_probes": d.get("n_probes"),
            "n_freq": d.get("n_freq"),
        })
    return out


def build_drive_comb_mask(freqs, f_drive, mask_radius=MASK_RADIUS_BINS):
    n = len(freqs)
    bin_width = freqs[1] - freqs[0]
    mask = np.ones(n, dtype=bool)
    mask[:2] = False
    if f_drive <= 0:
        return mask
    f_nyq = freqs[-1]
    N_harm = int(f_nyq / f_drive) + 1
    for k in range(1, N_harm + 1):
        b = int(round(k * f_drive / bin_width))
        if 0 <= b < n:
            lo = max(0, b - mask_radius)
            hi = min(n, b + mask_radius + 1)
            mask[lo:hi] = False
    return mask


def build_feature_row(data_root, rec, max_probes=MAX_PROBES):
    cfg_dir = os.path.join(
        data_root,
        f"npy_{rec['id']:04d}_d{rec['drive_idx']}_dc{rec['decoh_idx']:02d}",
    )
    fp = os.path.join(cfg_dir, "freqs.npy")
    vp = os.path.join(cfg_dir, "vert_spec_E_complex.npy")
    if not (os.path.isfile(fp) and os.path.isfile(vp)):
        return None, None
    freqs = np.load(fp)
    vs = np.load(vp)
    if vs.ndim != 3:
        return None, None
    n_probes, n_freq, _ = vs.shape
    # per-probe magnitude
    vmag = np.sqrt(np.sum(np.abs(vs.astype(np.complex128)) ** 2, axis=-1))
    # mask drive comb
    mask = build_drive_comb_mask(freqs, rec["f_drive_hz"])
    vmag_off = vmag * mask[None, :]
    # pad to MAX_PROBES
    out = np.zeros((max_probes, n_freq), dtype=np.float32)
    out[:n_probes] = vmag_off
    # ensure non-negative (already is, sqrt of mag-squared)
    return out.reshape(-1), n_freq


def main():
    os.makedirs(OUTPUT_DIR_DEFAULT, exist_ok=True)
    log_lines = []

    def log(msg):
        line = f"[t10_v2] {msg}"
        log_lines.append(line)
        print(line, file=sys.stderr)

    inv = list_fingerprints(DATA_ROOT_DEFAULT)
    log(f"loaded {len(inv)} fingerprints")

    rows = []
    meta_keep = []
    n_freq_seen = None
    for i, rec in enumerate(inv):
        r, nf = build_feature_row(DATA_ROOT_DEFAULT, rec)
        if r is None:
            continue
        if n_freq_seen is None:
            n_freq_seen = nf
        rows.append(r)
        meta_keep.append({
            "id": rec["id"],
            "topology": rec["topology"],
            "drive_idx": rec["drive_idx"],
            "decoh_idx": rec["decoh_idx"],
            "drive_K": rec["drive_K"],
        })
        if (i + 1) % 100 == 0:
            log(f"loaded {i+1}/{len(inv)} rows")

    X = np.stack(rows, axis=0).astype(np.float32)
    log(f"feature matrix shape: {X.shape}  (MAX_PROBES={MAX_PROBES} × n_freq={n_freq_seen} = {MAX_PROBES*n_freq_seen})")
    log(f"X stats: min={X.min():.3e} max={X.max():.3e} mean={X.mean():.3e} nnz_frac={(X>0).mean():.4f}")

    # Normalize per-row to unit max to give NMF a stable scale.
    row_max = X.max(axis=1, keepdims=True)
    row_max = np.where(row_max <= 0, 1.0, row_max)
    Xn = X / row_max

    # NMF sweep
    per_K = []
    rng = np.random.RandomState(0)

    def rel_err(X, W, H):
        return float(np.linalg.norm(X - W @ H, "fro") / np.linalg.norm(X, "fro"))

    def greedy_align_corr(H_list):
        """Mean |corr| between greedily-aligned H matrices across seed pairs."""
        if len(H_list) < 2:
            return 1.0
        # normalize each row to unit L2
        rows_per = [hi / (np.linalg.norm(hi, axis=1, keepdims=True) + 1e-30) for hi in H_list]
        K = rows_per[0].shape[0]
        total = []
        for i in range(len(H_list)):
            for j in range(i + 1, len(H_list)):
                C = np.abs(rows_per[i] @ rows_per[j].T)
                # greedy alignment
                used_j = set()
                corrs = []
                for k in range(K):
                    # pick best unmatched
                    best_v = -1
                    best_idx = -1
                    for jj in range(K):
                        if jj in used_j:
                            continue
                        if C[k, jj] > best_v:
                            best_v = C[k, jj]
                            best_idx = jj
                    if best_idx >= 0:
                        used_j.add(best_idx)
                        corrs.append(best_v)
                if corrs:
                    total.append(float(np.mean(corrs)))
        return float(np.mean(total)) if total else 1.0

    for K in K_VALUES:
        log(f"--- NMF K={K} ---")
        seed_results = []
        H_list = []
        for s in range(N_SEEDS):
            seed = int(rng.randint(0, 1_000_000))
            model = NMF(
                n_components=K,
                init="random",
                solver="cd",
                beta_loss="frobenius",
                tol=NMF_TOL,
                max_iter=NMF_MAX_ITER,
                random_state=seed,
            )
            W = model.fit_transform(Xn)
            H = model.components_
            err = rel_err(Xn, W, H)
            # activation
            act = W.sum(axis=0)
            p = act / (act.sum() + 1e-30)
            H_act = -float(np.sum(p * np.log2(p + 1e-30)))
            H_act_norm = H_act / math.log2(K)
            n_active = int(np.sum(p >= 0.5 / K))
            seed_results.append({
                "seed": seed,
                "rel_err_fro": err,
                "H_act": H_act,
                "H_act_norm": H_act_norm,
                "n_active": n_active,
                "p_k": p.tolist(),
            })
            H_list.append(H)
            log(f"  K={K} seed={seed} rel_err={err:.4f} H_norm={H_act_norm:.4f} n_active={n_active}/{K}")
        stab = greedy_align_corr(H_list)
        med_err = float(np.median([r["rel_err_fro"] for r in seed_results]))
        med_Hnorm = float(np.median([r["H_act_norm"] for r in seed_results]))
        med_active = float(np.median([r["n_active"] for r in seed_results]))
        per_K.append({
            "K": K,
            "median_rel_err_fro": med_err,
            "median_H_act_norm": med_Hnorm,
            "median_n_active": med_active,
            "stability_meancorr": stab,
            "seeds": seed_results,
        })
        log(f"  K={K} MEDIAN rel_err={med_err:.4f} H_norm={med_Hnorm:.4f} n_active={med_active}/{K} stability={stab:.3f}")

    # Elbow detector: first K where marginal drop < 0.5 × K=4→5 drop
    errs = [p["median_rel_err_fro"] for p in per_K]
    drops = [errs[i] - errs[i + 1] for i in range(len(errs) - 1)]
    elbow_K = None
    if drops:
        first_drop = drops[0]
        threshold = 0.5 * first_drop
        for i, d in enumerate(drops):
            if d < threshold and i > 0:
                elbow_K = K_VALUES[i + 1]
                break
    # Activity gate: any K with n_active >= K - 0.5? (relaxed: all active)
    activity_pass = []
    for p in per_K:
        if p["median_n_active"] >= p["K"] - 0.5:
            activity_pass.append(p["K"])

    # K* by combined rule
    K_star = None
    if elbow_K is not None and elbow_K in activity_pass:
        K_star = elbow_K
    elif elbow_K is not None:
        K_star = elbow_K
    elif activity_pass:
        K_star = activity_pass[0]
    else:
        # fallback: highest K with stability >= 0.9
        for p in reversed(per_K):
            if p["stability_meancorr"] >= 0.9:
                K_star = p["K"]
                break

    falsifier_positive = (elbow_K is None) and (not activity_pass)
    rank4_reconciled = (elbow_K == 4 and 4 in activity_pass)

    summary = {
        "n_configs": int(X.shape[0]),
        "n_features": int(X.shape[1]),
        "MAX_PROBES": MAX_PROBES,
        "n_freq": int(n_freq_seen),
        "mask_radius_bins": MASK_RADIUS_BINS,
        "K_values": K_VALUES,
        "n_seeds": N_SEEDS,
        "median_rel_err_by_K": dict(zip(K_VALUES, errs)),
        "marginal_drops_K4toK8": drops,
        "elbow_K": elbow_K,
        "activity_pass_K": activity_pass,
        "K_star": K_star,
        "falsifier_positive": bool(falsifier_positive),
        "r7_rank4_reconciled": bool(rank4_reconciled),
        "v1_compare": {
            "elbow_K_v1": None,
            "median_rel_err_v1_by_K": {4: 0.2175, 5: 0.1848, 6: 0.1498, 7: 0.1202, 8: 0.0927},
            "marginal_drops_v1": [-0.0327, -0.0350, -0.0295, -0.0275],
            "K_star_v1": 7,
            "verdict_v1": "FALSIFIER POSITIVE (no elbow, no full-active K)",
        },
        "stability_by_K": {p["K"]: p["stability_meancorr"] for p in per_K},
        "n_active_by_K": {p["K"]: p["median_n_active"] for p in per_K},
    }

    with open(os.path.join(OUTPUT_DIR_DEFAULT, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    with open(os.path.join(OUTPUT_DIR_DEFAULT, "per_K.json"), "w") as f:
        json.dump(per_K, f, indent=2)
    with open(os.path.join(OUTPUT_DIR_DEFAULT, "features.json"), "w") as f:
        # audit info only; the full matrix is too large for json
        json.dump({
            "n_configs": int(X.shape[0]),
            "n_features": int(X.shape[1]),
            "MAX_PROBES": MAX_PROBES,
            "n_freq": int(n_freq_seen),
            "first_config_meta": meta_keep[0] if meta_keep else None,
            "first_config_feature_stats": {
                "min": float(X[0].min()),
                "max": float(X[0].max()),
                "mean": float(X[0].mean()),
                "n_nonzero": int((X[0] > 0).sum()),
                "n_total": int(X[0].size),
            },
            "matrix_global_stats": {
                "min": float(X.min()),
                "max": float(X.max()),
                "mean": float(X.mean()),
                "nnz_fraction": float((X > 0).mean()),
            },
            "feature_layout": "concatenation of MAX_PROBES rows, each row is the off-comb magnitude spectrum of one vertex probe (zero-padded for shapes with fewer probes than MAX_PROBES)",
        }, f, indent=2)
    with open(os.path.join(OUTPUT_DIR_DEFAULT, "run.log"), "w") as f:
        f.write("\n".join(log_lines))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
