"""T-18A — ENAQT sweet-spot detection in T-13 pilot data.

Hypothesis. Environment-assisted quantum transport (ENAQT) — best known
from the FMO photosynthetic complex — has a classical analog in a
Drude-loss FDTD substrate. Specifically, energy transfer efficiency from
the injection (donor) to the cavity boundary (acceptor) should peak at
*intermediate* decoherence, not at decoh=0. Too-low decoh → standing-wave
trap, too-high → dissipative leakage, just-right → directed transport.

Method (committed up front).

  Substrate. T-13 pilot drives at the cavity center with a Gaussian spread;
  vertex probes record E,H at fractional 0.85 of the cavity radius. There
  is no separate "cavity B" — the donor is the center, the acceptor is the
  ensemble of boundary probes. Drude loss is scanned via decoh_idx ∈ [0,20]
  with duty = 1 - decoh ∈ [0.50, 0.90].

  Efficiency metric (committed). For each config, define the boundary
  energy ratio over the steady-state window:

      eta = mean_p( sum_t |E_vert,p,xyz(t)|^2 ) / sum_t |E_center(t)|^2

  where t spans the back half of the time series (steady state), and the
  mean is over the vertex probes p. The vertex E magnitude squared is the
  3-component sum |Ex|^2 + |Ey|^2 + |Ez|^2. The center proxy is the
  scalar global_field_E_ez time series.

  Why this metric. (1) Probe-geometry-robust because averaged over all
  probes — no privileged "port". (2) Steady-state windowing removes
  startup transients that dominate the integrated total. (3) Strictly
  positive ratio comparable across configs and across drives. (4) Tracks
  the FMO idiom: integrated acceptor energy / integrated donor energy
  rather than peak instantaneous response.

  Peak detector. For each (shape, drive_K) pair the η(decoh_idx) curve
  is smoothed with a 3-point box filter (np.convolve, mode='valid' then
  re-padded by repetition), and the peak index is the argmax of the
  smoothed curve. An "intermediate peak" is recorded when the smoothed
  argmax is in [1, 19] (i.e. neither endpoint). Endpoint peaks at idx=0
  or idx=20 are recorded as "monotone" (no ENAQT).

  Stratification. Per drive K (K=2/3/5/8) and per shape, fraction of
  curves showing intermediate peak.

  Falsifier. < 30 % of curves show intermediate peak → ENAQT-classical
  unsupported; honest negative reported.

Inputs.
  /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/
      data/t13_pilot_results/
          derived_fingerprint_<id:04d>_d<D>_dc<DC:02d>.json
          npy_<id:04d>_d<D>_dc<DC:02d>/
              global_field_E_ez.npy   (N_samples,)  float32
              vert_field_E.npy        (N_probes, N_samples, 3)  float32

Outputs.
  analyses/t18a_enaqt_efficiency_long.json   per-config η + summary
  analyses/t18a_enaqt_peaks_by_curve.json    per (shape, K) peak idx + verdict
  analyses/t18a_enaqt_summary.json           overall + per-K prevalence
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

DRIVE_K = {0: 2, 1: 3, 2: 5, 3: 8}
N_DECOH = 21


def load_meta_inventory(data_root):
    """Walk the data root, return list of (id, drive_idx, decoh_idx, status, topology, drive_freq)."""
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
            "drive_K": DRIVE_K.get(d.get("drive_idx")),
            "duty": d.get("duty"),
        })
    return inv


def steady_state_window(n_samples):
    """Back half of the time series."""
    start = n_samples // 2
    return start, n_samples


def compute_efficiency(npy_dir):
    """Compute boundary-energy efficiency η for one config.

    Returns dict with eta, energy_acceptor, energy_donor, n_probes, n_samples.
    """
    global_path = os.path.join(npy_dir, "global_field_E_ez.npy")
    vert_path = os.path.join(npy_dir, "vert_field_E.npy")
    if not os.path.isfile(global_path) or not os.path.isfile(vert_path):
        return None
    g = np.load(global_path).astype(np.float64)  # (n_samples,)
    ve = np.load(vert_path).astype(np.float64)  # (n_probes, n_samples, 3)
    n_samples = g.shape[0]
    if ve.shape[1] != n_samples:
        return None
    s, e = steady_state_window(n_samples)
    e_donor = float(np.sum(g[s:e] ** 2))
    # per-probe energy (sum over 3 components and time)
    e_per_probe = np.sum(ve[:, s:e, :] ** 2, axis=(1, 2))  # (n_probes,)
    e_acc_mean = float(np.mean(e_per_probe))
    n_probes = ve.shape[0]
    if e_donor <= 0:
        return None
    eta = e_acc_mean / e_donor
    return {
        "eta": eta,
        "energy_donor": e_donor,
        "energy_acceptor_mean_per_probe": e_acc_mean,
        "energy_acceptor_per_probe": e_per_probe.tolist(),
        "n_probes": n_probes,
        "n_samples": n_samples,
        "steady_start": s,
    }


def smooth_3pt(y):
    """3-point box smooth, edges repeated."""
    y = np.asarray(y, dtype=float)
    if len(y) < 3:
        return y.copy()
    inner = np.convolve(y, np.ones(3) / 3.0, mode="valid")  # len = n-2
    out = np.empty_like(y)
    out[1:-1] = inner
    out[0] = (y[0] + y[1]) / 2.0
    out[-1] = (y[-1] + y[-2]) / 2.0
    return out


def detect_peak(curve):
    """Return (peak_idx, peak_value, is_intermediate, monotone_direction).

    Monotone direction: 'up' if smoothed curve is non-decreasing across
    the 21 points (peak at last), 'down' if non-increasing (peak at first),
    None otherwise.
    """
    sm = smooth_3pt(curve)
    pidx = int(np.argmax(sm))
    pval = float(sm[pidx])
    is_intermediate = (pidx not in (0, len(sm) - 1))
    # Monotonicity check on smoothed curve
    diffs = np.diff(sm)
    mono = None
    if np.all(diffs >= -1e-12):
        mono = "up"
    elif np.all(diffs <= 1e-12):
        mono = "down"
    return pidx, pval, is_intermediate, mono


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_root", default=DATA_ROOT_DEFAULT)
    ap.add_argument("--output_dir", default=OUTPUT_DIR_DEFAULT)
    args = ap.parse_args()

    os.makedirs(args.output_dir, exist_ok=True)

    inv = load_meta_inventory(args.data_root)
    print(f"[t18a] loaded {len(inv)} fdtd_*.json meta entries", file=sys.stderr)
    ok_inv = [e for e in inv if e["status"] == "ok"]
    print(f"[t18a] {len(ok_inv)} status=ok configs", file=sys.stderr)

    # Per-config efficiency
    long_records = []
    for e in ok_inv:
        npy_dir = os.path.join(
            args.data_root,
            f"npy_{e['id']:04d}_d{e['drive_idx']}_dc{e['decoh_idx']:02d}",
        )
        eff = compute_efficiency(npy_dir)
        rec = dict(e)
        if eff is None:
            rec["eta"] = None
            rec["error"] = "missing or unreadable npy"
        else:
            rec["eta"] = eff["eta"]
            rec["energy_donor"] = eff["energy_donor"]
            rec["energy_acceptor_mean_per_probe"] = (
                eff["energy_acceptor_mean_per_probe"])
            rec["n_probes"] = eff["n_probes"]
            rec["n_samples"] = eff["n_samples"]
            rec["steady_start"] = eff["steady_start"]
        long_records.append(rec)

    with open(os.path.join(args.output_dir, "t18a_enaqt_efficiency_long.json"), "w") as f:
        json.dump(long_records, f, indent=2)
    print(f"[t18a] wrote {len(long_records)} efficiency records", file=sys.stderr)

    # Group into curves: (shape_id, drive_idx) -> 21-vector of η
    curves = defaultdict(lambda: [None] * N_DECOH)
    meta_by_key = {}
    for r in long_records:
        key = (r["id"], r["drive_idx"])
        if r["eta"] is None:
            continue
        curves[key][r["decoh_idx"]] = r["eta"]
        meta_by_key[key] = {
            "id": r["id"],
            "topology": r["topology"],
            "drive_idx": r["drive_idx"],
            "drive_K": r["drive_K"],
        }

    peak_records = []
    summary_by_K = defaultdict(lambda: {"n_total": 0, "n_intermediate": 0,
                                        "n_monotone_up": 0, "n_monotone_down": 0,
                                        "peak_indices": []})
    summary_by_shape = defaultdict(lambda: {"n_total": 0, "n_intermediate": 0,
                                            "peak_indices": []})

    for key, curve in sorted(curves.items()):
        meta = meta_by_key[key]
        # Skip if curve incomplete
        if any(v is None for v in curve):
            peak_records.append({**meta, "complete": False,
                                 "n_valid": sum(1 for v in curve if v is not None)})
            continue
        arr = np.array(curve, dtype=float)
        pidx, pval, is_inter, mono = detect_peak(arr)
        # Decoh value at peak: 0.10 + 0.02 * idx
        peak_decoh = 0.10 + 0.02 * pidx
        rec = {
            **meta,
            "complete": True,
            "eta_curve": curve,
            "smoothed_argmax_idx": pidx,
            "smoothed_argmax_decoh": peak_decoh,
            "smoothed_argmax_value": pval,
            "is_intermediate": bool(is_inter),
            "monotone_direction": mono,
            "eta_min": float(arr.min()),
            "eta_max": float(arr.max()),
            "eta_range_frac": (float(arr.max() - arr.min()) /
                               max(arr.max(), 1e-30)),
        }
        peak_records.append(rec)
        K = meta["drive_K"]
        sK = summary_by_K[K]
        sK["n_total"] += 1
        sK["peak_indices"].append(pidx)
        if is_inter:
            sK["n_intermediate"] += 1
        if mono == "up":
            sK["n_monotone_up"] += 1
        elif mono == "down":
            sK["n_monotone_down"] += 1
        sShape = summary_by_shape[meta["topology"]]
        sShape["n_total"] += 1
        sShape["peak_indices"].append(pidx)
        if is_inter:
            sShape["n_intermediate"] += 1

    with open(os.path.join(args.output_dir, "t18a_enaqt_peaks_by_curve.json"), "w") as f:
        json.dump(peak_records, f, indent=2)
    print(f"[t18a] wrote {len(peak_records)} curve peak records", file=sys.stderr)

    # Overall summary
    total = sum(s["n_total"] for s in summary_by_K.values())
    intermediate = sum(s["n_intermediate"] for s in summary_by_K.values())
    overall = {
        "n_curves_total": total,
        "n_curves_intermediate_peak": intermediate,
        "fraction_intermediate": (intermediate / total if total else 0.0),
        "falsifier_threshold_pct": 30.0,
        "hypothesis_supported": (intermediate / total if total else 0.0) >= 0.30,
        "by_K": {},
        "by_shape": {},
    }
    for K, s in sorted(summary_by_K.items()):
        if not s["peak_indices"]:
            continue
        overall["by_K"][str(K)] = {
            "n_curves": s["n_total"],
            "n_intermediate": s["n_intermediate"],
            "frac_intermediate": s["n_intermediate"] / s["n_total"] if s["n_total"] else 0.0,
            "n_monotone_up": s["n_monotone_up"],
            "n_monotone_down": s["n_monotone_down"],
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
            "frac_intermediate": s["n_intermediate"] / s["n_total"] if s["n_total"] else 0.0,
            "peak_idx_median": float(np.median(s["peak_indices"])),
            "peak_decoh_median": 0.10 + 0.02 * float(np.median(s["peak_indices"])),
        }

    with open(os.path.join(args.output_dir, "t18a_enaqt_summary.json"), "w") as f:
        json.dump(overall, f, indent=2)
    print(json.dumps(overall, indent=2))


if __name__ == "__main__":
    main()
