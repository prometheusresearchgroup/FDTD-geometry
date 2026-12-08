"""R-13 v2 — K-nacci compat at cavity-eigenpeak frequencies, using RAW
per-vertex complex spectra with drive-harmonic-comb subtraction.

Background. R-13 v1 (finding 59) FALSIFIED at ρ = −0.760 across 567
configs. The structural cause was that F_B / F_A observed (from
`peaks_top5[0]`) locked onto FFT bins of the *drive* harmonics, not
cavity eigenmodes. All 9 shapes shared F_A = 1.527 GHz (bin 15 of the
c/(4R) heuristic drive); F_B/F_A locked to 1.800 for K=3, 1.933 for
K=5/8 — quantized by the FFT grid, not by τ_K.

This v2 replaces both F_A and F_B with the drive-harmonic-comb-
subtracted cavity eigenpeak from `vert_spec_E_complex.npy`. With the
drive comb masked, eigenpeak_freq can now vary freely by shape and by
K-drive (a different K-drive can resonantly excite a different cavity
mode), giving R-13 a genuine ratio to predict.

Method (committed up front).

  Drive-harmonic comb. Per config: build mask at f_drive × n for
  n ∈ {1, ..., floor(f_nyq/f_drive)} with ± mask_radius bins. Default
  mask_radius = 2.

  Cavity eigenpeak per config. From vert_spec_E_complex.npy, build
  per-probe magnitude (sqrt sum |Ei|^2 over xyz), average over probes,
  zero out masked bins, take argmax. Record eigenpeak_freq_hz.

  Null guard. Same as t18a v2 — if off-comb peak < 2× off-comb noise
  floor, mark eigenpeak_present = False and record null. Null configs
  are excluded from the ratio computation.

  F_A and F_B definition.
    F_A := eigenpeak_freq_hz at (shape, drive_idx=0, decoh_idx=0)
    F_B := eigenpeak_freq_hz at (shape, drive_idx ∈ {1,2,3}, decoh_idx)

  Predicted R-13 score.
    compat_pred(F_A, F_B; K) = exp(-min_n |log(F_B/F_A) - n·log(τ_K)|² / σ²)
    with σ = 0.05 · log(τ_K), n ∈ {-4, ..., +4}.

  Observed R-13 score (raw F_B/F_A ratio).
    compat_obs_ratio = F_B / F_A.
    compat_obs_match = exp(-min_n |log(F_B/F_A) - n·log(τ_K)|² / σ²)
    (i.e. score the observed ratio against the same K-nacci spiral)

  Primary correlation. Spearman ρ between compat_pred and a
  "response strength" metric — same primitive as v1:
    compat_obs_response = eigenpeak_amp(K) / eigenpeak_amp(baseline=K=2, dc=0)
  This is "how much extra eigenpeak strength shows up at the K-drive,
  relative to baseline." Strictly positive.

  Companion correlation. Spearman ρ between compat_pred and F_B/F_A
  raw ratio (the structural cousin of v1's companion test).

  Falsifier. |ρ| ≥ 0.3 in positive direction required for R-13
  supported. Below threshold ⇒ falsified.

Note. Like v1 this is still single-cavity multi-K, not cross-shape
broadband eigenfreq. The right R-13 cross-shape test still requires
F_TRUE per shape from `freq_sweep_full`. v2 only fixes the
drive-imprint contamination on F_A and F_B within this dataset.

Inputs.
  data/t13_pilot_results/derived_fingerprint_<id>_d<D>_dc<DC>.json
  data/t13_pilot_results/npy_<id>_d<D>_dc<DC>/freqs.npy
  data/t13_pilot_results/npy_<id>_d<D>_dc<DC>/vert_spec_E_complex.npy

Outputs.
  analyses/r13_v2_raw_spectra/long.json         per-config
  analyses/r13_v2_raw_spectra/summary.json      overall + per-K
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
from collections import defaultdict

import numpy as np

DATA_ROOT_DEFAULT = (
    "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
    "data/t13_pilot_results"
)
OUTPUT_DIR_DEFAULT = (
    "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
    "analyses/r13_v2_raw_spectra"
)

DRIVE_K = {0: 2, 1: 3, 2: 5, 3: 8}
TAU_K = {2: 1.6180339889, 3: 1.8392867552, 5: 1.9659482366, 8: 1.9960311797}
N_DECOH = 21
MASK_RADIUS_BINS = 2
NULL_GUARD_FACTOR = 2.0
INTEGER_POWER_RANGE = list(range(-4, 5))   # n ∈ {-4..+4}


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


def analyze_config(data_root, rec):
    cfg_dir = os.path.join(
        data_root,
        f"npy_{rec['id']:04d}_d{rec['drive_idx']}_dc{rec['decoh_idx']:02d}",
    )
    fp = os.path.join(cfg_dir, "freqs.npy")
    vp = os.path.join(cfg_dir, "vert_spec_E_complex.npy")
    if not (os.path.isfile(fp) and os.path.isfile(vp)):
        return None
    freqs = np.load(fp)
    vs = np.load(vp)
    vmag = np.sqrt(np.sum(np.abs(vs.astype(np.complex128)) ** 2, axis=-1))
    mean_mag = vmag.mean(axis=0)
    mask = build_drive_comb_mask(freqs, rec["f_drive_hz"])
    off = mean_mag.copy()
    off[~mask] = 0
    noise_floor = float(np.median(mean_mag[mask])) if mask.any() else 0
    pbin = int(off.argmax())
    pamp = float(off[pbin])
    eig_freq = float(freqs[pbin])
    present = (pamp > NULL_GUARD_FACTOR * noise_floor) and pamp > 0
    return {
        "eigenpeak_freq_hz": eig_freq,
        "eigenpeak_amp": pamp,
        "eigenpeak_bin": pbin,
        "eigenpeak_present": bool(present),
        "off_comb_noise_floor": noise_floor,
    }


def compat_score(F_A, F_B, K):
    """R-13 formula: exp(-min_n |log(F_B/F_A) - n*log(τ_K)|² / σ²) with σ = 0.05·log(τ_K)."""
    if F_A <= 0 or F_B <= 0:
        return float("nan")
    tau = TAU_K[K]
    log_tau = math.log(tau)
    sigma = 0.05 * log_tau
    r = math.log(F_B / F_A)
    best = min((r - n * log_tau) ** 2 for n in INTEGER_POWER_RANGE)
    return float(math.exp(-best / (sigma * sigma)))


def spearman_rho(x, y):
    """Return ρ over finite-pair entries."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    m = np.isfinite(x) & np.isfinite(y)
    if m.sum() < 3:
        return float("nan")
    xr = np.argsort(np.argsort(x[m]))
    yr = np.argsort(np.argsort(y[m]))
    xr = xr - xr.mean()
    yr = yr - yr.mean()
    denom = np.sqrt((xr * xr).sum() * (yr * yr).sum())
    if denom <= 0:
        return float("nan")
    return float((xr * yr).sum() / denom)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_root", default=DATA_ROOT_DEFAULT)
    ap.add_argument("--output_dir", default=OUTPUT_DIR_DEFAULT)
    args = ap.parse_args()
    os.makedirs(args.output_dir, exist_ok=True)

    inv = list_fingerprints(args.data_root)
    print(f"[r13_v2] {len(inv)} fingerprints", file=sys.stderr)

    # First pass: compute eigenpeak per config
    per_cfg = {}
    n_null = 0
    for i, rec in enumerate(inv):
        a = analyze_config(args.data_root, rec)
        if a is None:
            continue
        key = (rec["id"], rec["drive_idx"], rec["decoh_idx"])
        per_cfg[key] = {**rec, **a}
        if not a["eigenpeak_present"]:
            n_null += 1
        if (i + 1) % 100 == 0:
            print(f"[r13_v2] {i+1}/{len(inv)} ({n_null} nulls)", file=sys.stderr)
    print(f"[r13_v2] eigenpeak null count: {n_null} of {len(per_cfg)}",
          file=sys.stderr)

    # F_A per shape: drive_idx=0, decoh_idx=0
    F_A_by_shape = {}
    F_A_amp_by_shape = {}
    for sid in sorted(set(rec["id"] for rec in inv)):
        k = (sid, 0, 0)
        if k in per_cfg and per_cfg[k]["eigenpeak_present"]:
            F_A_by_shape[sid] = per_cfg[k]["eigenpeak_freq_hz"]
            F_A_amp_by_shape[sid] = per_cfg[k]["eigenpeak_amp"]
        else:
            F_A_by_shape[sid] = float("nan")
            F_A_amp_by_shape[sid] = float("nan")

    # Build per-config records for K ∈ {3,5,8}
    long = []
    for key, rec in sorted(per_cfg.items()):
        sid, di, dci = key
        K = rec["drive_K"]
        if K == 2:
            continue
        F_A = F_A_by_shape.get(sid, float("nan"))
        F_A_amp = F_A_amp_by_shape.get(sid, float("nan"))
        F_B = rec["eigenpeak_freq_hz"] if rec["eigenpeak_present"] else float("nan")
        F_B_amp = rec["eigenpeak_amp"] if rec["eigenpeak_present"] else float("nan")
        ratio = (F_B / F_A) if (F_A > 0 and math.isfinite(F_B) and F_B > 0) else float("nan")
        c_pred = compat_score(F_A, F_B, K) if (F_A > 0 and F_B > 0) else float("nan")
        c_pred_drive = compat_score(F_A, rec["f_drive_hz"], K) if F_A > 0 else float("nan")
        c_obs_match = c_pred  # by construction same formula on observed F_B/F_A
        c_obs_response = (F_B_amp / F_A_amp) if (F_A_amp > 0 and math.isfinite(F_B_amp)) else float("nan")
        long.append({
            "id": sid,
            "topology": rec["topology"],
            "drive_idx": di,
            "drive_K": K,
            "decoh_idx": dci,
            "F_A_hz": F_A,
            "F_B_hz": F_B,
            "F_B_over_F_A": ratio,
            "F_A_amp": F_A_amp,
            "F_B_amp": F_B_amp,
            "tau_K": TAU_K[K],
            "compat_pred_FAFB": c_pred,
            "compat_pred_FAdrive": c_pred_drive,
            "compat_obs_match": c_obs_match,
            "compat_obs_response_amp_ratio": c_obs_response,
            "eigenpeak_present_B": rec["eigenpeak_present"],
            "eigenpeak_present_A": math.isfinite(F_A) and F_A > 0,
        })

    with open(os.path.join(args.output_dir, "long.json"), "w") as f:
        json.dump(long, f, indent=2)

    # Compute correlations
    pred = np.array([r["compat_pred_FAFB"] for r in long], dtype=float)
    pred_drive = np.array([r["compat_pred_FAdrive"] for r in long], dtype=float)
    obs_ratio = np.array([r["F_B_over_F_A"] for r in long], dtype=float)
    obs_resp = np.array([r["compat_obs_response_amp_ratio"] for r in long], dtype=float)

    summary = {
        "n_configs": len(long),
        "n_configs_both_eigenpeaks_present": int(np.sum(np.isfinite(pred))),
        "n_configs_A_null": int(sum(1 for r in long if not r["eigenpeak_present_A"])),
        "n_configs_B_null": int(sum(1 for r in long if not r["eigenpeak_present_B"])),
        "rho_pred_vs_response": spearman_rho(pred, obs_resp),
        "rho_pred_vs_raw_ratio": spearman_rho(pred, obs_ratio),
        "rho_pred_drive_vs_response": spearman_rho(pred_drive, obs_resp),
        "v1_compare": {
            "rho_pred_vs_response": -0.7603,
            "rho_pred_vs_raw_ratio": -0.013,
            "verdict": "FALSIFIED (wrong direction)",
        },
        "by_K": {},
        "by_shape": {},
        "method": {
            "mask_radius_bins": MASK_RADIUS_BINS,
            "F_A_definition": "drive-comb-subtracted eigenpeak at drive_idx=0, decoh_idx=0 (per shape)",
            "F_B_definition": "drive-comb-subtracted eigenpeak at (shape, K∈{3,5,8} drive_idx, decoh_idx)",
            "sigma_in_compat": "0.05 * log(τ_K)",
            "integer_power_range": INTEGER_POWER_RANGE,
            "null_guard_factor": NULL_GUARD_FACTOR,
        },
    }
    summary["primary_threshold"] = 0.30
    summary["hypothesis_supported_primary"] = (
        np.isfinite(summary["rho_pred_vs_response"]) and
        summary["rho_pred_vs_response"] >= 0.30
    )

    # Per-K stats
    for K in [3, 5, 8]:
        idx = [i for i, r in enumerate(long) if r["drive_K"] == K]
        if not idx:
            continue
        p = pred[idx]
        r_ = obs_resp[idx]
        rr = obs_ratio[idx]
        bg = {
            "n": len(idx),
            "compat_pred_mean": float(np.nanmean(p)),
            "compat_pred_std": float(np.nanstd(p)),
            "compat_obs_response_mean": float(np.nanmean(r_)),
            "compat_obs_response_median": float(np.nanmedian(r_)),
            "F_B_over_F_A_mean": float(np.nanmean(rr)),
            "F_B_over_F_A_std": float(np.nanstd(rr)),
            "F_B_over_F_A_min": float(np.nanmin(rr)),
            "F_B_over_F_A_max": float(np.nanmax(rr)),
            "rho_within_K_pred_vs_response": spearman_rho(p, r_),
            "tau_K": TAU_K[K],
        }
        summary["by_K"][str(K)] = bg

    # Per-shape stats
    shape_idx = defaultdict(list)
    for i, r in enumerate(long):
        shape_idx[r["topology"]].append(i)
    for sh, idx in sorted(shape_idx.items()):
        p = pred[idx]
        r_ = obs_resp[idx]
        rr = obs_ratio[idx]
        summary["by_shape"][sh] = {
            "n": len(idx),
            "rho_pred_vs_response": spearman_rho(p, r_),
            "compat_pred_mean": float(np.nanmean(p)),
            "compat_obs_response_mean": float(np.nanmean(r_)),
            "F_B_over_F_A_mean": float(np.nanmean(rr)),
        }

    with open(os.path.join(args.output_dir, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
