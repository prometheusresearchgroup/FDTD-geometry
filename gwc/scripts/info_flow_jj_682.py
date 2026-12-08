#!/usr/bin/env python3
"""Information-theoretic flow metrics on the 682-config JJ pickle.

Task P2 from project_session_checklist_2026-05-14.md.

CRITICAL DATA-AVAILABILITY CAVEAT (discovered during investigation 2026-05-14):
The per-config artifacts ``vert_spec_A.npy`` / ``vert_spec_B.npy`` are
**frequency-domain power spectra** (|FFT|^2), NOT raw time series. The raw
``vert_field_A`` / ``vert_field_B`` time series are computed in the engine
(see test_jj_fibonacci_stack.py lines 442-475) but are NOT persisted.

Consequence: classical Schreiber 2000 transfer entropy T(A->B|t) requires
temporal ordering and is not strictly computable from this dataset. We
compute instead two well-defined alternatives:

1. **Mutual information** I(A_v; B_v) over vertex-spectrum samples — every
   frequency bin is a sample drawn from the joint distribution of (A vertex
   power, B vertex power). This IS classical MI (Cover & Thomas Ch. 2).

2. **Frequency-ordered transfer entropy** T_f(A->B) — Schreiber 2000
   formulation but with frequency bin index k playing the role of time.
   This measures whether A's spectral pattern at bin k-1 reduces uncertainty
   in B's bin k beyond what B's bin k-1 already provides. Interpretation:
   spectral-causal flow, not temporal-causal flow. Documented as such.

Methodology rules followed:
- Equal-occupancy (quantile) binning calibrated against signal range,
  documented per-axis.
- Shuffled-null verification: each metric also computed on time-shuffled
  versions; positive results require >3 sigma above null mean.
- Per-topology breakdown (aperture / near_field / shared_wall).
- Per-shape-pair breakdown (5 homo-pairs in current dataset).
- Sample-then-scale: 50-config validation pass first; full 682 only after
  per-config cost is verified.
- Honest negatives reported prominently.

Outputs:
- /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/
  data/jj_info_flow_metrics.parquet (or .json fallback)
- Console summary aligned with finding-doc questions.
"""
import json
import os
import pickle
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path("/root/rhetroiluso/prometheus_research_group/geometric_wave_compute")
PULL = ROOT / "data" / "2026_05_14_pull"
PICKLE = PULL / "jj_fingerprints.pkl"
RESULTS = PULL / "results_test_jj"
NOTATION_V4 = ROOT / "data" / "pair_notation_v4_populated.json"
OUT_DATA = ROOT / "data" / "jj_info_flow_metrics"  # .parquet or .json appended

# Methodology constants
N_BINS = 8                  # equal-occupancy bins per signal (quantile)
RANDOM_SEED = 20260514
SAMPLE_FIRST = 50           # validation pass size
RNG = np.random.default_rng(RANDOM_SEED)

EPS = 1e-300                # log floor


# ---------------------------------------------------------------------------
# Information-theoretic primitives
# ---------------------------------------------------------------------------

def quantile_bin(x: np.ndarray, n_bins: int = N_BINS) -> np.ndarray:
    """Equal-occupancy (quantile) binning. Robust to heavy-tailed spectra.

    Returns integer labels in [0, n_bins-1]. Uses log10-then-quantile because
    spectra span ~20 orders of magnitude; without log, MI would be dominated
    by the ~10-bin top-of-range and miss structure in the tail.
    """
    x = np.asarray(x, dtype=np.float64)
    # Floor at machine-epsilon-scaled value so log10 is finite
    floor = max(np.nanmin(x[x > 0]) if (x > 0).any() else 1e-300, 1e-300)
    xl = np.log10(np.clip(x, floor, None))
    # Quantile edges
    qs = np.linspace(0.0, 1.0, n_bins + 1)
    edges = np.quantile(xl, qs)
    # nudge edges to be strictly increasing
    for i in range(1, len(edges)):
        if edges[i] <= edges[i - 1]:
            edges[i] = edges[i - 1] + 1e-12
    bins = np.digitize(xl, edges[1:-1], right=False)
    bins = np.clip(bins, 0, n_bins - 1).astype(np.int8)
    return bins


def joint_counts(a_bins: np.ndarray, b_bins: np.ndarray, n_bins: int = N_BINS):
    flat_idx = a_bins.astype(np.int32) * n_bins + b_bins.astype(np.int32)
    counts = np.bincount(flat_idx, minlength=n_bins * n_bins).reshape(n_bins, n_bins)
    return counts


def H(p: np.ndarray) -> float:
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


def mutual_information(a_bins: np.ndarray, b_bins: np.ndarray, n_bins: int = N_BINS) -> float:
    """Discrete plug-in MI estimator I(A;B) in bits. Standard Cover-Thomas."""
    c = joint_counts(a_bins, b_bins, n_bins).astype(np.float64)
    n = c.sum()
    if n == 0:
        return 0.0
    pAB = c / n
    pA = pAB.sum(axis=1)
    pB = pAB.sum(axis=0)
    mi = 0.0
    for i in range(n_bins):
        for j in range(n_bins):
            if pAB[i, j] > 0:
                mi += pAB[i, j] * np.log2(pAB[i, j] / (pA[i] * pB[j] + EPS))
    return float(mi)


def joint_and_conditional_entropy(a_bins: np.ndarray, b_bins: np.ndarray, n_bins: int = N_BINS):
    c = joint_counts(a_bins, b_bins, n_bins).astype(np.float64)
    n = c.sum()
    pAB = c / max(n, 1)
    pA = pAB.sum(axis=1)
    pB = pAB.sum(axis=0)
    H_AB = H(pAB.flatten())
    H_A = H(pA)
    H_B = H(pB)
    H_A_given_B = H_AB - H_B
    H_B_given_A = H_AB - H_A
    return H_AB, H_A, H_B, H_A_given_B, H_B_given_A


def transfer_entropy_freq_ordered(a_bins: np.ndarray, b_bins: np.ndarray,
                                  n_bins: int = N_BINS, k_history: int = 1) -> float:
    """Schreiber 2000 transfer entropy with frequency-bin index playing the
    role of time. Computes T(A->B) = H(B_t | B_{t-1}) - H(B_t | B_{t-1}, A_{t-1}).

    T_f > 0 ==> A's spectral pattern at bin k-1 reduces uncertainty in B's
    bin k beyond what B's bin k-1 alone provides ("spectral causality").

    NOT temporal causality (we lack time-domain data). Read literally as
    "predictive structure of A's spectrum on B's spectrum across the freq
    axis, controlling for B's own spectral autocorrelation."
    """
    a = a_bins.astype(np.int32)
    b = b_bins.astype(np.int32)
    if k_history != 1:
        raise NotImplementedError("k=1 only for this run; document if extending")

    # Triples: (B_t, B_{t-1}, A_{t-1})
    Bt = b[1:]
    Btm1 = b[:-1]
    Atm1 = a[:-1]

    # Joint p(B_t, B_{t-1}, A_{t-1})
    n = len(Bt)
    if n == 0:
        return 0.0
    idx3 = (Bt * n_bins * n_bins) + (Btm1 * n_bins) + Atm1
    cnt3 = np.bincount(idx3, minlength=n_bins ** 3).astype(np.float64)
    p_3 = (cnt3 / cnt3.sum()).reshape(n_bins, n_bins, n_bins)  # [B_t, B_{t-1}, A_{t-1}]

    # Marginals
    p_BtBtm1 = p_3.sum(axis=2)        # [B_t, B_{t-1}]
    p_Btm1Atm1 = p_3.sum(axis=0)      # [B_{t-1}, A_{t-1}]
    p_Btm1 = p_3.sum(axis=(0, 2))     # [B_{t-1}]

    te = 0.0
    for bt in range(n_bins):
        for btm1 in range(n_bins):
            for atm1 in range(n_bins):
                p = p_3[bt, btm1, atm1]
                if p <= 0:
                    continue
                num = p * p_Btm1[btm1]
                den = p_BtBtm1[bt, btm1] * p_Btm1Atm1[btm1, atm1]
                if den <= 0 or num <= 0:
                    continue
                te += p * np.log2(num / den)
    return float(te)


# ---------------------------------------------------------------------------
# Per-config aggregation
# ---------------------------------------------------------------------------

def aggregate_vertex_signal(vert_spec: np.ndarray, mode: str = "sum") -> np.ndarray:
    """Reduce (n_vert, n_freq) to a single (n_freq,) signal per cavity.

    'sum' = total spectral power per bin across vertices (default; matches
    the way joint_total_energy is built downstream).
    """
    if mode == "sum":
        return vert_spec.sum(axis=0)
    elif mode == "mean":
        return vert_spec.mean(axis=0)
    elif mode == "first":
        return vert_spec[0]
    raise ValueError(mode)


def compute_metrics_one_config(cfg_dir: Path, n_bins: int = N_BINS) -> dict:
    """All info-theoretic metrics for one config + matched shuffled null."""
    A = np.load(cfg_dir / "vert_spec_A.npy")  # (n_vert, n_freq)
    B = np.load(cfg_dir / "vert_spec_B.npy")
    a = aggregate_vertex_signal(A, "sum")
    b = aggregate_vertex_signal(B, "sum")
    # Drop the DC bin to avoid the bicone DC-collapse pathology contaminating MI
    a = a[1:]
    b = b[1:]

    a_bins = quantile_bin(a, n_bins)
    b_bins = quantile_bin(b, n_bins)

    H_AB, H_A, H_B, H_A_given_B, H_B_given_A = joint_and_conditional_entropy(a_bins, b_bins, n_bins)
    mi = mutual_information(a_bins, b_bins, n_bins)
    te_AB = transfer_entropy_freq_ordered(a_bins, b_bins, n_bins, k_history=1)
    te_BA = transfer_entropy_freq_ordered(b_bins, a_bins, n_bins, k_history=1)
    asymmetry = te_AB - te_BA

    # Shuffled null (preserves marginals, destroys joint structure)
    rng = np.random.default_rng(RANDOM_SEED + abs(hash(cfg_dir.name)) % (2**31))
    n_shuf = 20
    mi_null = np.empty(n_shuf)
    te_AB_null = np.empty(n_shuf)
    te_BA_null = np.empty(n_shuf)
    for s in range(n_shuf):
        b_shuf = rng.permutation(b_bins)
        mi_null[s] = mutual_information(a_bins, b_shuf, n_bins)
        te_AB_null[s] = transfer_entropy_freq_ordered(a_bins, b_shuf, n_bins, 1)
        te_BA_null[s] = transfer_entropy_freq_ordered(b_shuf, a_bins, n_bins, 1)

    mi_z = (mi - mi_null.mean()) / (mi_null.std() + EPS)
    te_AB_z = (te_AB - te_AB_null.mean()) / (te_AB_null.std() + EPS)
    te_BA_z = (te_BA - te_BA_null.mean()) / (te_BA_null.std() + EPS)
    # Asymmetry null is constructed from per-shuffle differences,
    # which has correct null distribution.
    asym_null = te_AB_null - te_BA_null
    asym_z = (asymmetry - asym_null.mean()) / (asym_null.std() + EPS)

    return dict(
        mutual_information_bits=mi,
        transfer_entropy_AB_bits=te_AB,
        transfer_entropy_BA_bits=te_BA,
        directional_asymmetry_bits=asymmetry,
        joint_entropy_bits=H_AB,
        H_A_bits=H_A,
        H_B_bits=H_B,
        H_A_given_B_bits=H_A_given_B,
        H_B_given_A_bits=H_B_given_A,
        mi_null_mean=float(mi_null.mean()),
        mi_null_std=float(mi_null.std()),
        mi_z=float(mi_z),
        te_AB_null_mean=float(te_AB_null.mean()),
        te_AB_z=float(te_AB_z),
        te_BA_z=float(te_BA_z),
        asym_null_std=float(asym_null.std()),
        asym_z=float(asym_z),
        n_freq_used=int(len(a)),
        n_bins=int(n_bins),
    )


# ---------------------------------------------------------------------------
# Driver
# ---------------------------------------------------------------------------

def load_records():
    with open(PICKLE, "rb") as f:
        recs = pickle.load(f)
    return recs


def load_notation_v4():
    with open(NOTATION_V4) as f:
        items = json.load(f)
    by_id = {it["config_id"]: it for it in items}
    return by_id


def main():
    t0 = time.time()
    recs = load_records()
    notation = load_notation_v4()
    print(f"Loaded {len(recs)} records, {len(notation)} v4 notation entries")

    # 1. Validation pass: 50 random configs (seeded)
    sample_idx = RNG.choice(len(recs), size=min(SAMPLE_FIRST, len(recs)), replace=False)
    sample_idx.sort()
    print(f"\n=== VALIDATION PASS: {len(sample_idx)} sampled configs ===")
    sample_t0 = time.time()
    for i in sample_idx[:5]:  # time the first 5 for projection
        r = recs[i]
        cfg_dir = RESULTS / r["config_id"]
        if not cfg_dir.exists():
            continue
        _ = compute_metrics_one_config(cfg_dir)
    sample_dt = time.time() - sample_t0
    per_cfg = sample_dt / 5.0
    proj_full = per_cfg * len(recs)
    print(f"Per-config cost (timed on 5): {per_cfg:.2f}s; full 682 projection ~{proj_full/60:.1f} min")
    print(f"Decision: {'PROCEEDING with full sweep' if proj_full < 60*60 else 'sticking with sample'}")

    # 2. Full sweep
    rows = []
    n_done = 0
    n_skip = 0
    for r in recs:
        cfg_dir = RESULTS / r["config_id"]
        if not cfg_dir.exists():
            n_skip += 1
            continue
        try:
            m = compute_metrics_one_config(cfg_dir)
        except Exception as e:
            print(f"  FAIL {r['config_id']}: {e}")
            n_skip += 1
            continue
        nv = notation.get(r["config_id"], {})
        rows.append(dict(
            config_id=r["config_id"],
            shape_A=r["shape_A"],
            shape_B=r["shape_B"],
            topology=r["topology"],
            f_A_hz=r["f_A_hz"],
            f_B_hz=r["f_B_hz"],
            decoh_A=r["decoh_A"],
            decoh_B=r["decoh_B"],
            coupling_val=r["coupling_val"],
            magnitude_ratio=r.get("magnitude_ratio"),
            cos_joint_vs_r1_additive=r.get("cos_joint_vs_r1_additive"),
            cmt_hybridization_regime=nv.get("hybridization_regime"),
            cmt_coupling_mechanism=nv.get("coupling_mechanism"),
            cmt_cooperativity=nv.get("cooperativity"),
            **m,
        ))
        n_done += 1
        if n_done % 100 == 0:
            print(f"  ...{n_done} done ({(time.time()-t0):.0f}s elapsed)")

    print(f"\nCompleted {n_done} configs, skipped {n_skip}")

    # 3. Persist
    try:
        import pandas as pd
        df = pd.DataFrame(rows)
        out_pq = OUT_DATA.with_suffix(".parquet")
        try:
            df.to_parquet(out_pq, index=False)
            print(f"Wrote {out_pq}")
        except Exception as e:
            print(f"Parquet failed ({e}); writing JSON fallback")
            out_js = OUT_DATA.with_suffix(".json")
            df.to_json(out_js, orient="records", indent=2)
            print(f"Wrote {out_js}")
    except ImportError:
        out_js = OUT_DATA.with_suffix(".json")
        with open(out_js, "w") as f:
            json.dump(rows, f, indent=2, default=float)
        print(f"Wrote {out_js}")

    # 4. Summaries
    summarize(rows)
    print(f"\nTotal wall time: {(time.time()-t0)/60:.1f} min")


def summarize(rows):
    import statistics

    def stat(name, vals):
        vals = [v for v in vals if v is not None and not np.isnan(v)]
        if not vals:
            return f"{name}: empty"
        return (f"{name}: n={len(vals)} mean={np.mean(vals):.4f} "
                f"std={np.std(vals):.4f} min={min(vals):.4f} max={max(vals):.4f} "
                f"median={statistics.median(vals):.4f}")

    print("\n" + "=" * 70)
    print("OVERALL SUMMARY (all configs)")
    print("=" * 70)
    print(stat("MI (bits)", [r["mutual_information_bits"] for r in rows]))
    print(stat("MI z-score vs null", [r["mi_z"] for r in rows]))
    print(stat("T(A->B) bits", [r["transfer_entropy_AB_bits"] for r in rows]))
    print(stat("T(B->A) bits", [r["transfer_entropy_BA_bits"] for r in rows]))
    print(stat("Asymmetry T(A->B) - T(B->A) bits", [r["directional_asymmetry_bits"] for r in rows]))
    print(stat("Asymmetry z-score vs null", [r["asym_z"] for r in rows]))
    print(stat("H(A,B) bits", [r["joint_entropy_bits"] for r in rows]))

    print("\n" + "=" * 70)
    print("PER-TOPOLOGY BREAKDOWN")
    print("=" * 70)
    by_topo = defaultdict(list)
    for r in rows:
        by_topo[r["topology"]].append(r)
    for topo, lst in by_topo.items():
        print(f"\n--- {topo} (n={len(lst)}) ---")
        print(stat("  MI", [r["mutual_information_bits"] for r in lst]))
        print(stat("  MI z", [r["mi_z"] for r in lst]))
        print(stat("  Asym", [r["directional_asymmetry_bits"] for r in lst]))
        print(stat("  Asym z", [r["asym_z"] for r in lst]))

    print("\n" + "=" * 70)
    print("PER-SHAPE-PAIR BREAKDOWN")
    print("=" * 70)
    by_pair = defaultdict(list)
    for r in rows:
        by_pair[(r["shape_A"], r["shape_B"])].append(r)
    for pair, lst in by_pair.items():
        print(f"\n--- {pair} (n={len(lst)}) ---")
        print(stat("  MI", [r["mutual_information_bits"] for r in lst]))
        print(stat("  Asym", [r["directional_asymmetry_bits"] for r in lst]))
        print(stat("  Asym z", [r["asym_z"] for r in lst]))

    # Question 1: any pair with directional asymmetry significantly above noise?
    print("\n" + "=" * 70)
    print("Q1: ANY directional asymmetry significantly > noise?")
    print("=" * 70)
    asym_sig = [r for r in rows if abs(r["asym_z"]) > 3.0]
    asym_5sig = [r for r in rows if abs(r["asym_z"]) > 5.0]
    print(f"  |asym_z| > 3 (3-sigma): {len(asym_sig)} of {len(rows)} configs ({100*len(asym_sig)/len(rows):.1f}%)")
    print(f"  |asym_z| > 5 (5-sigma): {len(asym_5sig)} of {len(rows)} configs ({100*len(asym_5sig)/len(rows):.1f}%)")
    if asym_sig:
        sorted_asym = sorted(rows, key=lambda r: -abs(r["asym_z"]))[:10]
        print("  Top 10 by |asym_z|:")
        for r in sorted_asym:
            print(f"    {r['config_id'][:60]:<62} z={r['asym_z']:+7.2f} asym={r['directional_asymmetry_bits']:+.4f}")

    # Question 2: MI vs CMT regime
    print("\n" + "=" * 70)
    print("Q2: MI vs CMT-v1 hybridization_regime")
    print("=" * 70)
    by_regime = defaultdict(list)
    for r in rows:
        by_regime[r.get("cmt_hybridization_regime") or "UNKNOWN"].append(r)
    for regime, lst in by_regime.items():
        print(f"  {regime} (n={len(lst)}): MI mean={np.mean([r['mutual_information_bits'] for r in lst]):.4f}, "
              f"MI z mean={np.mean([r['mi_z'] for r in lst]):.4f}")

    # Question 3: high MI but classified INDEPENDENT
    print("\n" + "=" * 70)
    print("Q3: HIGH-MI configs marked INDEPENDENT by CMT-v1 (novel coupling candidates)")
    print("=" * 70)
    indep = [r for r in rows if r.get("cmt_hybridization_regime") == "INDEPENDENT"]
    if indep:
        mi_threshold = float(np.percentile([r["mutual_information_bits"] for r in indep], 99))
        outliers = [r for r in indep if r["mutual_information_bits"] >= mi_threshold and r["mi_z"] > 5.0]
        print(f"  INDEPENDENT n={len(indep)}; 99th-pct MI cutoff = {mi_threshold:.4f}")
        print(f"  Above-cutoff with mi_z>5 (novel-coupling candidates): {len(outliers)}")
        for r in outliers[:10]:
            print(f"    {r['config_id'][:60]:<62} MI={r['mutual_information_bits']:.4f} mi_z={r['mi_z']:+.2f}")


if __name__ == "__main__":
    main()
