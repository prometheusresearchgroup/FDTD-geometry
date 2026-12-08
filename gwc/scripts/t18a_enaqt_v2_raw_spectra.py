"""T-18A v2 — ENAQT on cavity-eigenpeak amplitude, using RAW per-vertex
complex spectra (vert_spec_E_complex.npy) with drive-harmonic-comb
subtraction.

Background. T-18A v1 (finding 58) FALSIFIED classical-ENAQT in T-13 pilot
at 8.3 % intermediate-decoh peak prevalence. v1 used
`global_field_E_ez.npy` integrated energy as donor and integrated
multi-component vertex field as acceptor. Both quantities are
dominated by drive harmonics (peaks at k·f_drive within FFT
resolution), per the same-session gotcha that `peaks_top5` in
derived fingerprints are drive-imprinted. The cavity's eigenmode
signal is the *off-comb* residual that this v2 isolates.

Method (committed up front).

  Drive-harmonic comb. Per config, build the comb at f_drive × n
  for n ∈ {1, 2, ..., floor(f_nyquist/f_drive)}. Mask all FFT bins
  within ± mask_radius bins of every comb peak; also mask DC bins
  (n=0,1). Default mask_radius = 2 bins.

  Cavity eigenpeak. From the per-vertex complex spectrum
  vert_spec_E_complex.npy with shape (n_probes, n_freq, 3),
  compute per-bin magnitude squared summed over the 3 components
  then square-rooted to get per-probe magnitude, then averaged
  over probes (probe-geometry robust). On the resulting (n_freq,)
  curve, set all masked bins to zero and take argmax — that's the
  candidate cavity eigenpeak. Record its frequency, amplitude,
  and a Q estimate (peak_bin / FWHM_bins within the masked
  spectrum).

  Efficiency η_v2. Acceptor amplitude = off-comb peak amplitude.
  Drive amplitude = on-comb max (typically at the fundamental
  drive bin). η_v2 = acceptor_off_comb_amp / drive_on_comb_amp.
  This replaces v1's integrated-energy ratio with a sharp-peak
  amplitude ratio — closer to the FMO idiom where the cavity-B
  eigenpeak excitation is the observable, not total energy.

  Honest-null guard. If off-comb max is within 2× the off-comb
  noise floor (median of all unmasked bins), record null
  (eigenpeak_present = False). Don't fabricate a peak.

  Peak detector (over decoh). Smoothed argmax of the η_v2 curve
  with 3-point box, identical to v1. Intermediate peak = argmax
  in [1, 19] of 21 decoh indices.

  Falsifier. < 30 % of (shape, drive_K) curves show intermediate
  peak ⇒ ENAQT-classical falsified, same threshold as v1.

Inputs.
  data/t13_pilot_results/
      fdtd_<id:04d>_<topology>_drive<D>_decoh<DC:02d>.json   (meta)
      derived_fingerprint_<id:04d>_d<D>_dc<DC:02d>.json      (f_drive)
      npy_<id:04d>_d<D>_dc<DC:02d>/
          freqs.npy                                          (751,)
          vert_spec_E_complex.npy                            (P, 751, 3)

Outputs.
  analyses/t18a_v2_raw_spectra/efficiency_long.json
  analyses/t18a_v2_raw_spectra/peaks_by_curve.json
  analyses/t18a_v2_raw_spectra/summary.json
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
    "analyses/t18a_v2_raw_spectra"
)

DRIVE_K = {0: 2, 1: 3, 2: 5, 3: 8}
N_DECOH = 21
MASK_RADIUS_BINS = 2
NULL_GUARD_FACTOR = 2.0   # off-comb peak must exceed factor * noise_floor


def list_fingerprints(data_root):
    """Return all derived_fingerprint records with (id, drive_idx, decoh_idx, f_drive)."""
    out = []
    for fname in sorted(os.listdir(data_root)):
        if not fname.startswith("derived_fingerprint_") or not fname.endswith(".json"):
            continue
        path = os.path.join(data_root, fname)
        try:
            with open(path) as f:
                d = json.load(f)
        except Exception:
            continue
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
            "fingerprint_path": fname,
        })
    return out


def build_drive_comb_mask(freqs, f_drive, mask_radius=MASK_RADIUS_BINS):
    """Boolean mask over freqs: True = off-comb bin, False = masked (drive harmonic or DC)."""
    n = len(freqs)
    bin_width = freqs[1] - freqs[0]
    mask = np.ones(n, dtype=bool)
    # mask DC + first non-DC bin (transient leakage)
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


def estimate_q(peak_bin, off_mag, mask):
    """Crude Q = peak_bin / FWHM_bins, within the off-comb spectrum.

    FWHM measured by walking outward from the peak until the spectrum
    falls to half the peak amplitude OR hits a masked bin. Returns 0 if
    FWHM is 0 (degenerate).
    """
    peak_amp = off_mag[peak_bin]
    half = peak_amp / 2.0
    n = len(off_mag)
    # left walk
    l = peak_bin
    while l > 0:
        if not mask[l - 1]:
            break
        if off_mag[l - 1] < half:
            break
        l -= 1
    # right walk
    r = peak_bin
    while r < n - 1:
        if not mask[r + 1]:
            break
        if off_mag[r + 1] < half:
            break
        r += 1
    fwhm_bins = max(1, r - l)
    return float(peak_bin) / float(fwhm_bins)


def analyze_config(data_root, rec):
    """Compute drive-comb-subtracted eigenpeak for one config."""
    cfg_dir = os.path.join(
        data_root,
        f"npy_{rec['id']:04d}_d{rec['drive_idx']}_dc{rec['decoh_idx']:02d}",
    )
    freqs_p = os.path.join(cfg_dir, "freqs.npy")
    vs_p = os.path.join(cfg_dir, "vert_spec_E_complex.npy")
    if not (os.path.isfile(freqs_p) and os.path.isfile(vs_p)):
        return None

    freqs = np.load(freqs_p)
    vs = np.load(vs_p)   # (n_probes, n_freq, 3) complex
    if vs.ndim != 3:
        return None
    # per-probe magnitude (sqrt sum |Ei|^2 over xyz)
    vmag = np.sqrt(np.sum(np.abs(vs.astype(np.complex128)) ** 2, axis=-1))
    mean_mag = vmag.mean(axis=0)   # (n_freq,)

    mask = build_drive_comb_mask(freqs, rec["f_drive_hz"])
    off = mean_mag.copy()
    off[~mask] = 0.0

    on_max = float(mean_mag[~mask].max()) if (~mask).any() else 0.0
    noise_floor = float(np.median(mean_mag[mask])) if mask.any() else 0.0

    pbin = int(off.argmax())
    pamp = float(off[pbin])
    eig_freq = float(freqs[pbin])

    if pamp <= NULL_GUARD_FACTOR * noise_floor or pamp <= 0:
        eigenpeak_present = False
    else:
        eigenpeak_present = True

    q_est = estimate_q(pbin, off, mask) if eigenpeak_present else 0.0
    eta_v2 = (pamp / on_max) if on_max > 0 else 0.0

    return {
        "eigenpeak_freq_hz": eig_freq,
        "eigenpeak_amp": pamp,
        "eigenpeak_bin": pbin,
        "eigenpeak_q": q_est,
        "eigenpeak_present": eigenpeak_present,
        "drive_on_comb_max_amp": on_max,
        "off_comb_noise_floor_median": noise_floor,
        "eta_v2": eta_v2,
        "n_probes": vs.shape[0],
        "n_freq": vs.shape[1],
        "bin_width_hz": float(freqs[1] - freqs[0]),
    }


def smooth_3pt(y):
    y = np.asarray(y, dtype=float)
    if len(y) < 3:
        return y.copy()
    inner = np.convolve(y, np.ones(3) / 3.0, mode="valid")
    out = np.empty_like(y)
    out[1:-1] = inner
    out[0] = (y[0] + y[1]) / 2.0
    out[-1] = (y[-1] + y[-2]) / 2.0
    return out


def detect_peak(curve):
    sm = smooth_3pt(curve)
    pidx = int(np.argmax(sm))
    pval = float(sm[pidx])
    is_inter = (pidx not in (0, len(sm) - 1))
    d = np.diff(sm)
    mono = None
    if np.all(d >= -1e-12):
        mono = "up"
    elif np.all(d <= 1e-12):
        mono = "down"
    return pidx, pval, is_inter, mono


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_root", default=DATA_ROOT_DEFAULT)
    ap.add_argument("--output_dir", default=OUTPUT_DIR_DEFAULT)
    ap.add_argument("--mask_radius", type=int, default=MASK_RADIUS_BINS)
    args = ap.parse_args()
    os.makedirs(args.output_dir, exist_ok=True)

    inv = list_fingerprints(args.data_root)
    print(f"[t18a_v2] loaded {len(inv)} fingerprints", file=sys.stderr)

    long_records = []
    n_null = 0
    n_done = 0
    for i, rec in enumerate(inv):
        a = analyze_config(args.data_root, rec)
        out = dict(rec)
        if a is None:
            out["error"] = "missing or unreadable npy"
            long_records.append(out)
            continue
        out.update(a)
        long_records.append(out)
        if not a["eigenpeak_present"]:
            n_null += 1
        n_done += 1
        if (i + 1) % 100 == 0:
            print(f"[t18a_v2] processed {i+1}/{len(inv)} (nulls so far: {n_null})",
                  file=sys.stderr)

    print(f"[t18a_v2] done: {n_done} ok, {n_null} eigenpeak_present=False",
          file=sys.stderr)

    with open(os.path.join(args.output_dir, "efficiency_long.json"), "w") as f:
        json.dump(long_records, f, indent=2)

    # Build curves (shape_id, drive_idx) -> [eta_v2 across 21 decoh]
    curves = defaultdict(lambda: [None] * N_DECOH)
    eigenpeak_freq_curves = defaultdict(lambda: [None] * N_DECOH)
    eigenpeak_amp_curves = defaultdict(lambda: [None] * N_DECOH)
    eigenpeak_present_curves = defaultdict(lambda: [None] * N_DECOH)
    meta_by_key = {}
    for r in long_records:
        if "error" in r:
            continue
        key = (r["id"], r["drive_idx"])
        di = r["decoh_idx"]
        curves[key][di] = r["eta_v2"]
        eigenpeak_freq_curves[key][di] = r["eigenpeak_freq_hz"]
        eigenpeak_amp_curves[key][di] = r["eigenpeak_amp"]
        eigenpeak_present_curves[key][di] = r["eigenpeak_present"]
        meta_by_key[key] = {
            "id": r["id"],
            "topology": r["topology"],
            "drive_idx": r["drive_idx"],
            "drive_K": r["drive_K"],
            "drive_label": r["drive_label"],
            "f_drive_hz": r["f_drive_hz"],
        }

    peak_records = []
    summary_by_K = defaultdict(lambda: {
        "n_total": 0, "n_intermediate": 0,
        "n_monotone_up": 0, "n_monotone_down": 0,
        "peak_indices": [], "n_all_null": 0,
    })
    summary_by_shape = defaultdict(lambda: {
        "n_total": 0, "n_intermediate": 0, "peak_indices": [],
        "n_all_null": 0,
    })

    for key, curve in sorted(curves.items()):
        m = meta_by_key[key]
        if any(v is None for v in curve):
            peak_records.append({**m, "complete": False,
                                 "n_valid": sum(1 for v in curve if v is not None)})
            continue
        arr = np.array(curve, dtype=float)
        present = eigenpeak_present_curves[key]
        all_null = (sum(1 for x in present if x) == 0)
        pidx, pval, is_inter, mono = detect_peak(arr)
        peak_decoh = 0.10 + 0.02 * pidx
        rec = {
            **m,
            "complete": True,
            "all_null_eigenpeak": bool(all_null),
            "n_decoh_eigenpeak_present": int(sum(1 for x in present if x)),
            "eta_v2_curve": curve,
            "eigenpeak_freq_curve": eigenpeak_freq_curves[key],
            "eigenpeak_amp_curve": eigenpeak_amp_curves[key],
            "smoothed_argmax_idx": pidx,
            "smoothed_argmax_decoh": peak_decoh,
            "smoothed_argmax_value": pval,
            "is_intermediate": bool(is_inter),
            "monotone_direction": mono,
            "eta_v2_min": float(arr.min()),
            "eta_v2_max": float(arr.max()),
            "eta_v2_range_frac": (float(arr.max() - arr.min()) /
                                  max(arr.max(), 1e-30)),
        }
        peak_records.append(rec)
        K = m["drive_K"]
        sK = summary_by_K[K]
        sK["n_total"] += 1
        sK["peak_indices"].append(pidx)
        if is_inter:
            sK["n_intermediate"] += 1
        if mono == "up":
            sK["n_monotone_up"] += 1
        elif mono == "down":
            sK["n_monotone_down"] += 1
        if all_null:
            sK["n_all_null"] += 1
        sS = summary_by_shape[m["topology"]]
        sS["n_total"] += 1
        sS["peak_indices"].append(pidx)
        if is_inter:
            sS["n_intermediate"] += 1
        if all_null:
            sS["n_all_null"] += 1

    with open(os.path.join(args.output_dir, "peaks_by_curve.json"), "w") as f:
        json.dump(peak_records, f, indent=2)

    total = sum(s["n_total"] for s in summary_by_K.values())
    inter = sum(s["n_intermediate"] for s in summary_by_K.values())
    n_all_null = sum(s["n_all_null"] for s in summary_by_K.values())
    overall = {
        "n_curves_total": total,
        "n_curves_intermediate_peak": inter,
        "n_curves_all_decoh_null": n_all_null,
        "fraction_intermediate": (inter / total) if total else 0.0,
        "falsifier_threshold_pct": 30.0,
        "hypothesis_supported": ((inter / total) if total else 0.0) >= 0.30,
        "v1_compare_fraction_intermediate": 0.0833,
        "v1_compare_n_intermediate": 3,
        "v1_compare_total": 36,
        "by_K": {},
        "by_shape": {},
        "method": {
            "mask_radius_bins": args.mask_radius,
            "null_guard_factor": NULL_GUARD_FACTOR,
            "comb_definition": "f_drive * n for n in 1..floor(f_nyq/f_drive)",
            "acceptor": "mean over vertex probes of sqrt(|Ex|^2+|Ey|^2+|Ez|^2) spectrum",
            "eta_v2": "off-comb peak amp / on-comb max amp",
        },
    }
    for K, s in sorted(summary_by_K.items()):
        if not s["peak_indices"]:
            continue
        overall["by_K"][str(K)] = {
            "n_curves": s["n_total"],
            "n_intermediate": s["n_intermediate"],
            "frac_intermediate": s["n_intermediate"] / s["n_total"],
            "n_monotone_up": s["n_monotone_up"],
            "n_monotone_down": s["n_monotone_down"],
            "n_all_null": s["n_all_null"],
            "peak_idx_median": float(np.median(s["peak_indices"])),
            "peak_idx_mean": float(np.mean(s["peak_indices"])),
            "peak_idx_std": float(np.std(s["peak_indices"])),
            "peak_decoh_median": 0.10 + 0.02 * float(np.median(s["peak_indices"])),
        }
    for shape, s in sorted(summary_by_shape.items()):
        if not s["peak_indices"]:
            continue
        overall["by_shape"][shape] = {
            "n_curves": s["n_total"],
            "n_intermediate": s["n_intermediate"],
            "frac_intermediate": s["n_intermediate"] / s["n_total"],
            "n_all_null": s["n_all_null"],
            "peak_idx_median": float(np.median(s["peak_indices"])),
            "peak_decoh_median": 0.10 + 0.02 * float(np.median(s["peak_indices"])),
        }

    with open(os.path.join(args.output_dir, "summary.json"), "w") as f:
        json.dump(overall, f, indent=2)
    print(json.dumps(overall, indent=2))


if __name__ == "__main__":
    main()
