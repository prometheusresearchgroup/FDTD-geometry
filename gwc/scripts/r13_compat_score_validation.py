"""R-13 — K-nacci frequency compatibility metric validation against T-13 data.

R-13 (per `physics/frequency_compatibility_metric.md`) predicts that two
coupled cavity resonances "agree" when their dominant peak frequencies
F_A and F_B satisfy F_B / F_A ≈ τ_K^n for some integer n, where τ_K is
the K-nacci constant.

T-13 pilot has 4 drive contexts per shape:
    K=2 (baseline, ratio=1.000)
    K=3 (τ_3 = 1.839)
    K=5 (τ_5 = 1.966)
    K=8 (τ_8 = 1.996)

For each homo-pair = (same shape, K=2 baseline + same shape, K∈{3,5,8}),
we have:
    F_A := dominant peak of the cavity at drive_idx=0 (K=2, baseline)
    F_B := dominant peak of the cavity at drive_idx∈{1,2,3} (K-drive)

R-13 predicted compatibility score:

    compat_predicted(A, B; K) =
        exp( -min_n |log(F_B / F_A) - n * log(τ_K)|^2 / σ^2 )

with σ = 0.05 * log(τ_K) and n ∈ {-4, ..., +4}.

Observed compat score from spectrum (defined here):

    compat_observed(A, B; K) =
        |spec_B(F_drive_K)|  /  |spec_A(F_drive_K)|_at_baseline_drive

i.e. the cross-cavity response strength at the K-driven frequency,
normalized by the baseline cavity's response at the same frequency.
This captures "how much energy actually appeared at the K-resonance
position when we drove at the K ratio." Range > 0, no upper bound but
typically O(1) — larger means the K-driven case excited more at the
ratio target than the baseline did.

ALTERNATIVE companion (also reported, never used to redefine the
metric): peak_ratio_observed = F_B / F_A (raw observation), and the
peak_overlap_score = exp(-(F_B - F_A·τ_K^n*)^2 / σ²_freq) where n*
picks the closest integer power. This is the "natural" observed
analog to the predicted metric using the OBSERVED rather than driven
frequency as B.

Falsifier (committed). Spearman ρ < 0.3 between predicted and
spectrum-derived observed score across all (shape, K∈{3,5,8}, decoh)
configs → R-13 metric is not load-bearing. Honest negative reported.
"""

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
    "analyses"
)

# K-nacci constants from physics/frequency_compatibility_metric.md +
# T-13 producer DRIVE_CONTEXTS table
TAU_K = {
    2: 1.6180339887498948,   # phi (canonical K=2)
    3: 1.839286755214161,    # tau_3 tribonacci
    5: 1.965948236645485,    # tau_5 pentanacci
    8: 1.996031179735415,    # tau_8 octonacci
}
DRIVE_IDX_TO_K = {0: 2, 1: 3, 2: 5, 3: 8}


def load_meta_inventory(data_root):
    inv = []
    for fname in sorted(os.listdir(data_root)):
        if not fname.startswith("fdtd_") or not fname.endswith(".json"):
            continue
        try:
            with open(os.path.join(data_root, fname)) as f:
                d = json.load(f)
        except Exception:
            continue
        inv.append({
            "id": d.get("id"),
            "topology": d.get("topology"),
            "drive_idx": d.get("drive_idx"),
            "decoh_idx": d.get("decoh_idx"),
            "decoh": d.get("decoh"),
            "status": d.get("status"),
            "drive_freq_hz": d.get("drive_freq_hz"),
            "drive_K": DRIVE_IDX_TO_K.get(d.get("drive_idx")),
        })
    return inv


def load_derived(data_root, sid, didx, dcidx):
    fp = os.path.join(
        data_root,
        f"derived_fingerprint_{sid:04d}_d{didx}_dc{dcidx:02d}.json")
    if not os.path.isfile(fp):
        return None
    try:
        return json.load(open(fp))
    except Exception:
        return None


def load_spectrum(data_root, sid, didx, dcidx):
    """Return (freqs, |global_spec_Ez|) for a single config."""
    npy_dir = os.path.join(
        data_root, f"npy_{sid:04d}_d{didx}_dc{dcidx:02d}")
    f_path = os.path.join(npy_dir, "freqs.npy")
    s_path = os.path.join(npy_dir, "global_spec_E_ez_complex.npy")
    if not os.path.isfile(f_path) or not os.path.isfile(s_path):
        return None, None
    freqs = np.load(f_path)
    spec = np.load(s_path)
    return freqs, np.abs(spec)


def compat_predicted(F_A, F_B, K, sigma_frac=0.05):
    """R-13 K-nacci ratio match score."""
    if F_A is None or F_B is None or F_A <= 0 or F_B <= 0:
        return None
    tau = TAU_K[K]
    log_ratio = math.log(F_B / F_A)
    log_tau = math.log(tau)
    sigma = sigma_frac * log_tau
    best = None
    best_n = None
    for n in range(-4, 5):
        d = log_ratio - n * log_tau
        if best is None or d * d < best:
            best = d * d
            best_n = n
    score = math.exp(-best / (sigma * sigma))
    return {"compat_freq": score, "best_n": best_n, "log_ratio": log_ratio,
            "log_tau": log_tau, "sigma": sigma}


def spectrum_amp_at(freqs, mag_spec, f_target):
    """Return magnitude of spec at closest bin to f_target."""
    if freqs is None or mag_spec is None or len(freqs) == 0:
        return None
    idx = int(np.argmin(np.abs(freqs - f_target)))
    return float(mag_spec[idx])


def compat_observed_response(data_root, sid, didx, dcidx, f_drive_K):
    """Ratio: |spec_B(f_drive_K)| / |spec_A_at_K2_drive_dc0(f_drive_K)|.

    Numerator = K-driven cavity response at K-drive freq, same decoh.
    Denominator = K=2 baseline response at same f_drive_K, decoh_idx=0
    (baseline reference).
    """
    freqs_B, mag_B = load_spectrum(data_root, sid, didx, dcidx)
    freqs_A, mag_A = load_spectrum(data_root, sid, 0, 0)
    if mag_B is None or mag_A is None:
        return None
    amp_B = spectrum_amp_at(freqs_B, mag_B, f_drive_K)
    amp_A = spectrum_amp_at(freqs_A, mag_A, f_drive_K)
    if amp_A is None or amp_A == 0:
        return None
    return amp_B / amp_A


def peak_overlap_observed(F_A, F_B, K, sigma_frac=0.05):
    """Same form as predicted but using *observed* F_A, F_B (not driven)."""
    return compat_predicted(F_A, F_B, K, sigma_frac)


def spearman_rho(x, y):
    """Spearman rank correlation. Returns rho, n."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if len(x) != len(y) or len(x) < 3:
        return None, len(x)
    # Drop NaN
    m = ~(np.isnan(x) | np.isnan(y))
    x = x[m]
    y = y[m]
    if len(x) < 3:
        return None, len(x)
    rx = np.argsort(np.argsort(x))
    ry = np.argsort(np.argsort(y))
    rx = rx - rx.mean()
    ry = ry - ry.mean()
    denom = math.sqrt((rx ** 2).sum() * (ry ** 2).sum())
    if denom == 0:
        return None, len(x)
    rho = float((rx * ry).sum() / denom)
    return rho, len(x)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_root", default=DATA_ROOT_DEFAULT)
    ap.add_argument("--output_dir", default=OUTPUT_DIR_DEFAULT)
    args = ap.parse_args()
    os.makedirs(args.output_dir, exist_ok=True)

    inv = load_meta_inventory(args.data_root)
    ok = [e for e in inv if e["status"] == "ok"]
    print(f"[r13] {len(ok)} status=ok configs", file=sys.stderr)

    # Build per-shape baseline F_A (K=2, dc00 dominant peak)
    baseline_FA = {}
    baseline_drive_K = {}
    for e in ok:
        if e["drive_idx"] == 0 and e["decoh_idx"] == 0:
            df = load_derived(args.data_root, e["id"], 0, 0)
            if df and df.get("peaks_top5"):
                baseline_FA[e["id"]] = df["peaks_top5"][0]["freq_hz"]
                baseline_drive_K[e["id"]] = e.get("drive_freq_hz")
    print(f"[r13] baselines collected for {len(baseline_FA)} shapes",
          file=sys.stderr)

    # Build per-shape K-drive frequency lookup (drive_idx -> f_drive_hz)
    drive_freq_by_shape = defaultdict(dict)
    for e in ok:
        if e["decoh_idx"] == 0:  # any dc=0 gives the drive freq
            drive_freq_by_shape[e["id"]][e["drive_idx"]] = e["drive_freq_hz"]

    # Per-config records
    records = []
    for e in ok:
        sid = e["id"]
        didx = e["drive_idx"]
        dcidx = e["decoh_idx"]
        K = DRIVE_IDX_TO_K[didx]
        if didx == 0:
            # K=2 is the baseline. No homo-pair coupling to evaluate.
            continue
        F_A = baseline_FA.get(sid)
        f_drive_K = drive_freq_by_shape[sid].get(didx)
        if F_A is None or f_drive_K is None:
            continue
        df = load_derived(args.data_root, sid, didx, dcidx)
        if df is None or not df.get("peaks_top5"):
            continue
        F_B = df["peaks_top5"][0]["freq_hz"]

        pred = compat_predicted(F_A, F_B, K)
        pred_drive = compat_predicted(F_A, f_drive_K, K)  # uses drive freq as B
        obs_resp = compat_observed_response(
            args.data_root, sid, didx, dcidx, f_drive_K)
        # Companion: observed-frequency-match using observed F_B
        obs_match = peak_overlap_observed(F_A, F_B, K)

        rec = {
            "id": sid,
            "topology": e["topology"],
            "drive_idx": didx,
            "drive_K": K,
            "decoh_idx": dcidx,
            "decoh": e["decoh"],
            "F_A_hz": F_A,
            "F_B_hz": F_B,
            "f_drive_K_hz": f_drive_K,
            "compat_predicted_FAFB": pred["compat_freq"] if pred else None,
            "compat_predicted_best_n_FAFB": pred["best_n"] if pred else None,
            "compat_predicted_FAdrive": (
                pred_drive["compat_freq"] if pred_drive else None),
            "compat_predicted_best_n_FAdrive": (
                pred_drive["best_n"] if pred_drive else None),
            "compat_observed_response": obs_resp,
            "compat_observed_match_FAFB": (
                obs_match["compat_freq"] if obs_match else None),
            "F_B_over_F_A": (F_B / F_A if F_A else None),
            "f_drive_K_over_F_A": (f_drive_K / F_A if F_A else None),
            "tau_K": TAU_K[K],
        }
        records.append(rec)

    with open(os.path.join(args.output_dir,
                           "r13_compat_validation_long.json"), "w") as f:
        json.dump(records, f, indent=2)
    print(f"[r13] wrote {len(records)} records", file=sys.stderr)

    # Correlations
    def get_arr(rs, key):
        return [r[key] for r in rs if r.get(key) is not None]

    summary = {
        "n_configs": len(records),
        "falsifier_threshold_rho": 0.3,
        "correlations": {},
        "by_K": {},
        "by_shape": {},
    }

    # Primary correlation
    # Predicted = compat_predicted_FAdrive (R-13 score: drive freq is the "B"
    # we asked the cavity to ring at; the spectrum is what came out).
    # Observed = compat_observed_response (was the K-drive freq actually
    # excited above the K=2 baseline?).
    pairs = [(r["compat_predicted_FAdrive"], r["compat_observed_response"])
             for r in records
             if r.get("compat_predicted_FAdrive") is not None
             and r.get("compat_observed_response") is not None]
    if pairs:
        x, y = zip(*pairs)
        rho, n = spearman_rho(x, y)
        summary["correlations"]["primary_FAdrive_vs_response"] = {
            "rho": rho, "n": n,
            "predicted_key": "compat_predicted_FAdrive",
            "observed_key": "compat_observed_response",
            "verdict": ("supported" if rho is not None and rho >= 0.3
                        else "falsified"),
        }
    # Companion: predicted vs observed-match using F_B
    pairs2 = [(r["compat_predicted_FAFB"], r["compat_observed_match_FAFB"])
              for r in records
              if r.get("compat_predicted_FAFB") is not None
              and r.get("compat_observed_match_FAFB") is not None]
    if pairs2:
        x, y = zip(*pairs2)
        rho2, n2 = spearman_rho(x, y)
        summary["correlations"]["companion_FAFB_pred_vs_match"] = {
            "rho": rho2, "n": n2,
            "predicted_key": "compat_predicted_FAFB",
            "observed_key": "compat_observed_match_FAFB",
            "note": ("both metrics use F_B observed; this is identity-like "
                     "and should be ~1.0 if R-13 formula is implemented "
                     "consistently."),
        }
    # Companion: predicted vs raw F_B/F_A ratio
    pairs3 = [(r["compat_predicted_FAFB"], r["F_B_over_F_A"])
              for r in records
              if r.get("compat_predicted_FAFB") is not None
              and r.get("F_B_over_F_A") is not None]
    if pairs3:
        x, y = zip(*pairs3)
        rho3, n3 = spearman_rho(x, y)
        summary["correlations"]["companion_pred_vs_FBratio"] = {
            "rho": rho3, "n": n3,
            "note": ("rank correlation of predicted compat with raw F_B/F_A "
                     "ratio — informative re whether observed dominant peak "
                     "tracks K-nacci position.")}

    # Per-K
    for K in (3, 5, 8):
        rs = [r for r in records if r["drive_K"] == K]
        if len(rs) < 3:
            continue
        pairs = [(r["compat_predicted_FAdrive"], r["compat_observed_response"])
                 for r in rs
                 if r.get("compat_predicted_FAdrive") is not None
                 and r.get("compat_observed_response") is not None]
        if pairs:
            x, y = zip(*pairs)
            rho, n = spearman_rho(x, y)
            summary["by_K"][str(K)] = {
                "n_configs": len(rs),
                "n_paired": n,
                "rho": rho,
                "predicted_mean": float(np.mean(
                    [r["compat_predicted_FAdrive"] for r in rs
                     if r.get("compat_predicted_FAdrive") is not None])),
                "observed_mean": float(np.mean(
                    [r["compat_observed_response"] for r in rs
                     if r.get("compat_observed_response") is not None])),
                "FB_over_FA_mean": float(np.mean(
                    [r["F_B_over_F_A"] for r in rs
                     if r.get("F_B_over_F_A") is not None])),
                "tau_K": TAU_K[K],
            }

    # Per-shape
    by_top = defaultdict(list)
    for r in records:
        by_top[r["topology"]].append(r)
    for top, rs in by_top.items():
        pairs = [(r["compat_predicted_FAdrive"], r["compat_observed_response"])
                 for r in rs
                 if r.get("compat_predicted_FAdrive") is not None
                 and r.get("compat_observed_response") is not None]
        if len(pairs) < 3:
            continue
        x, y = zip(*pairs)
        rho, n = spearman_rho(x, y)
        summary["by_shape"][top] = {
            "n_configs": len(rs),
            "n_paired": n,
            "rho": rho,
            "predicted_mean": float(np.mean(
                [r["compat_predicted_FAdrive"] for r in rs
                 if r.get("compat_predicted_FAdrive") is not None])),
            "observed_mean": float(np.mean(
                [r["compat_observed_response"] for r in rs
                 if r.get("compat_observed_response") is not None])),
        }

    with open(os.path.join(args.output_dir,
                           "r13_compat_validation_summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
