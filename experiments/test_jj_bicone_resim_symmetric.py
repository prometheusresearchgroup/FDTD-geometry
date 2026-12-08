"""TEST JJ Bicone Re-Sim — symmetric injection + phase-preserving probes.

Pre-registration:
  /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/
    lookup_findings/18_test_bicone_antibonding_2026-05-14.md  (open follow-up #1, #2, #3)

Purpose
-------
The 2026-05-13 comprehensive JJ pull reported a "DC-locked / 27 MHz singlet"
for bicone x bicone near_field. Thread 18 (lookup_findings 18) showed this
was a measurement artifact: (a) the |E|-magnitude probe contaminates the DC
bin and skews `centroid_hz`, and (b) the F-2 injection geometry (3 source
vertices including v[2] equatorial vertex) is NOT mirror-symmetric across
the gap-midplane — cavity A's v[2] points +X (into the gap), cavity B's
v[2] also points +X (away from the gap), so the drive itself breaks the
A<->B symmetry independent of any mode physics.

This re-sim closes the artifact characterization with proper methodology:
  1) SYMMETRIC injection: only the two z-axis apex vertices (v[0], v[1])
     drive each cavity. v[2] is explicitly skipped — see DESIGN_CHOICE
     comment in run_pair_sim_symmetric().
  2) PHASE-PRESERVING probes: record signed Ez(t) at vertex centers and
     midpoint via sim.field_component_at(..., component='z'); also keep
     legacy |E(t)| via field_magnitude_at for direct back-comparison.
  3) DC DETREND before FFT: subtract time-mean of each Ez trace before the
     Hann-window FFT, separately from the raw FFT. Reports both centroids
     so the artifact suppression is explicit.

Cost
----
Single config, NX=128, steps=5000 — matches existing JJ comprehensive grid
for direct row-to-row comparison.  ~30 min on 8 workers (single sim here,
~30 min wall).

Outputs
-------
results_test_jj_bicone_resim_symmetric/<config_id>/
  vert_field_ez_A.npy        (n_vert_A, n_samples) signed Ez at A-vertex probes
  vert_field_ez_B.npy        (n_vert_B, n_samples) signed Ez at B-vertex probes
  vert_field_mag_A.npy       (n_vert_A, n_samples) |E| at A-vertex probes
  vert_field_mag_B.npy       (n_vert_B, n_samples) |E| at B-vertex probes
  joint_field_ez.npy         (n_samples,) signed Ez at midpoint
  joint_field_mag.npy        (n_samples,) |E| at midpoint
  meta.json                  config + grid + dt + injection geometry
  result.json                magnitude_ratio, centroid (Ez raw, Ez detrended,
                              |E|), peak counts (Ez vs |E|), peak lists per
                              probe at -30 dB

Run
---
python3 test_jj_bicone_resim_symmetric.py
"""

import json
import os
import sys
import time

import numpy as np

# Allow running from anywhere; resolve sibling modules from this file's dir.
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from tpu_resim_engine import C_LIGHT, injection_pulsed_ft  # noqa: F401
from tpu_resim_engine_v2 import EMFDTD3DMaterial

from test_jj_fibonacci_stack import (
    NX, DX, R_CELLS, SAMPLE_EVERY,
    get_shape, get_vertex_positions, build_near_field_pair,
)


# ============================================================================
# THRESHOLDS — set BEFORE looking at the data, per
# [[feedback_intellectual_honesty_first]]. Hard-coded; do not tune to outcome.
# ============================================================================
THRESHOLDS = {
    "peak_db_floor": -30.0,         # peak-list cutoff in dB below max
    "peak_skip_dc_bins": 3,         # ignore lowest 3 freq bins for peak finding
    "peak_top_n": 30,               # report top-N peaks per probe
    "centroid_band_min_hz": 0.0,    # full band reported
    "centroid_band_max_hz": None,   # None = up to Nyquist
}


# ============================================================================
# Target config — bicone x bicone, near_field, c=2, mid-coupling, SYMMETRIC.
# Per spec: drop the asymmetric f_A=1.125 GHz used in original JJ pull and
# use f_A = f_B = 750 MHz to remove drive-frequency asymmetry too.
# ============================================================================
TARGET_CONFIG = {
    "shape_A": "bicone",
    "shape_B": "bicone",
    "topology": "near_field",
    "coupling_val": 2,
    "f_A_hz": 750e6,
    "f_B_hz": 750e6,
    "decoh_A": 0.3,
    "decoh_B": 0.3,
    "steps": 5000,
    "config_id": (
        "jj_bicone_resim_symmetric__bicone+bicone__near_field_c2"
        "__dA30_dB30__fA750_fB0750__zApexOnly"
    ),
}

OUT_DIR = os.path.join(HERE, "results_test_jj_bicone_resim_symmetric")
os.makedirs(OUT_DIR, exist_ok=True)
LOG_DIR = os.path.join(HERE, "logs")
os.makedirs(LOG_DIR, exist_ok=True)


# ----------------------------------------------------------------------------
# Atomic save helpers (mirror test_jj_cycle_prism11.py)
# ----------------------------------------------------------------------------
def _atomic_save_npy(path, arr):
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        np.save(f, arr)
    os.rename(tmp, path)


def _atomic_save_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=2, default=float)
    os.rename(tmp, path)


# ----------------------------------------------------------------------------
# Z-axis apex source selection
# ----------------------------------------------------------------------------
def select_z_apex_injectors(verts, vert_pos, atol=1e-3):
    """Return the subset of vert_pos that correspond to vertices on the z-axis.

    DESIGN_CHOICE (re. Thread 18):
      The original F-2 injection ([v[0], v[1], v[2]]) is mirror-asymmetric
      across the gap-midplane for the bicone:
        bicone v[0] = (0, 0, +1)  -- z-apex (symmetric pair member)
        bicone v[1] = (0, 0, -1)  -- z-apex (symmetric pair member)
        bicone v[2] = (1, 0, 0)   -- equatorial vertex pointing +X
      Cavity A is at smaller x and cavity B at larger x; both their v[2]
      vectors point +X. So cavity A's v[2] points INTO the gap and cavity
      B's v[2] points AWAY from the gap. Same physical (f, decoh) but
      geometrically asymmetric drive => spurious antisymmetry in the joint
      field.

      Restricting injectors to z-axis apexes (v[0], v[1] for the bicone)
      preserves the A<->B mirror symmetry across x=Nx/2 because both
      cavities now drive purely along z, identical at A and B under the
      mirror. This is the correct test for whether the bicone-bicone
      near_field genuinely supports a bonding/antibonding doublet.
    """
    z_indices = []
    for i, v in enumerate(verts):
        if abs(v[0]) < atol and abs(v[1]) < atol and abs(v[2]) > atol:
            z_indices.append(i)
    if len(z_indices) == 0:
        # Defensive fallback: should never trigger for bicone, but if a future
        # caller passes a shape with no z-apex vertex, fall back to v[0] only
        # (still preserves cavity-internal driving but loses the symmetry argument).
        z_indices = [0]
    return [vert_pos[i] for i in z_indices], z_indices


# ----------------------------------------------------------------------------
# Symmetric pair simulation
# ----------------------------------------------------------------------------
def run_pair_sim_symmetric(config, verbose=True):
    """Build & run the symmetric-injection bicone-bicone near_field config.

    Returns a dict of arrays + metadata (no FFTs done here — caller analyses).
    """
    shape_A = config["shape_A"]
    shape_B = config["shape_B"]
    topology = config["topology"]
    coupling_val = int(config["coupling_val"])
    f_A_hz = float(config["f_A_hz"])
    f_B_hz = float(config["f_B_hz"])
    decoh_A = float(config["decoh_A"])
    decoh_B = float(config["decoh_B"])
    steps = int(config["steps"])
    nx = NX

    if topology != "near_field":
        raise ValueError(f"This test is near_field-only, got {topology}")

    verts_A, faces_A = get_shape(shape_A)
    verts_B, faces_B = get_shape(shape_B)

    # v2 engine, no material extension (PEC walls only via set_conductor below).
    sim = EMFDTD3DMaterial(Nx=nx, Ny=nx, Nz=nx, dx=DX)

    R = R_CELLS
    gap = coupling_val
    sep_modified = (2 * R + gap) / R
    sep_m = sep_modified * R
    c_A = (nx // 2 - int(sep_m / 2), nx // 2, nx // 2)
    c_B = (nx // 2 + int(sep_m / 2), nx // 2, nx // 2)

    inner_A, inner_B, walls = build_near_field_pair(
        sim, verts_A, faces_A, c_A, R, verts_B, faces_B, c_B, R,
        gap_cells=gap)

    vert_pos_A = get_vertex_positions(verts_A, c_A, R)
    vert_pos_B = get_vertex_positions(verts_B, c_B, R)
    mid = ((c_A[0] + c_B[0]) // 2, c_A[1], c_A[2])

    # SYMMETRIC injection: z-axis apex vertices ONLY.
    inj_A, inj_A_idx = select_z_apex_injectors(verts_A, vert_pos_A)
    inj_B, inj_B_idx = select_z_apex_injectors(verts_B, vert_pos_B)
    if verbose:
        print(f"  injection (cavity A): vert idx {inj_A_idx} -> {inj_A}")
        print(f"  injection (cavity B): vert idx {inj_B_idx} -> {inj_B}")
        print(f"  excluded equatorial v[2] (Thread 18 asymmetry source)")

    n_samples = steps // SAMPLE_EVERY
    n_vert_A = len(vert_pos_A)
    n_vert_B = len(vert_pos_B)

    # Two probe modalities at each location:
    #   (Ez)  signed Ez(t) via sim.field_component_at(..., 'z')   -- phase-preserving
    #   (mag) |E(t)|        via sim.field_magnitude_at            -- legacy back-compare
    vert_field_ez_A  = np.zeros((n_vert_A, n_samples), dtype=np.float32)
    vert_field_ez_B  = np.zeros((n_vert_B, n_samples), dtype=np.float32)
    vert_field_mag_A = np.zeros((n_vert_A, n_samples), dtype=np.float32)
    vert_field_mag_B = np.zeros((n_vert_B, n_samples), dtype=np.float32)
    joint_field_ez   = np.zeros(n_samples, dtype=np.float32)
    joint_field_mag  = np.zeros(n_samples, dtype=np.float32)

    dt = sim.dt
    duty_A = 1.0 - decoh_A
    duty_B = 1.0 - decoh_B
    sample_idx = 0
    t_start = time.time()

    for step in range(steps):
        t = step * dt
        sig_A = injection_pulsed_ft(t, f_A_hz, duty=duty_A)
        sig_B = injection_pulsed_ft(t, f_B_hz, duty=duty_B)
        for (ix, iy, iz) in inj_A:
            if 0 <= ix < nx and 0 <= iy < nx and 0 <= iz < nx:
                sim.Ez[ix, iy, iz] += sig_A
        for (ix, iy, iz) in inj_B:
            if 0 <= ix < nx and 0 <= iy < nx and 0 <= iz < nx:
                sim.Ez[ix, iy, iz] += sig_B
        sim.step()

        if step % SAMPLE_EVERY == 0 and sample_idx < n_samples:
            for i, (ix, iy, iz) in enumerate(vert_pos_A):
                vert_field_ez_A[i, sample_idx]  = sim.field_component_at(ix, iy, iz, component='z')
                vert_field_mag_A[i, sample_idx] = sim.field_magnitude_at(ix, iy, iz)
            for i, (ix, iy, iz) in enumerate(vert_pos_B):
                vert_field_ez_B[i, sample_idx]  = sim.field_component_at(ix, iy, iz, component='z')
                vert_field_mag_B[i, sample_idx] = sim.field_magnitude_at(ix, iy, iz)
            joint_field_ez[sample_idx]  = sim.field_component_at(*mid, component='z')
            joint_field_mag[sample_idx] = sim.field_magnitude_at(*mid)
            sample_idx += 1

        if verbose and (step % max(1, steps // 20) == 0 or step == steps - 1):
            elapsed = time.time() - t_start
            print(f"  step {step+1}/{steps}  ({elapsed:.0f}s)", flush=True)

    elapsed = time.time() - t_start

    return {
        "vert_field_ez_A": vert_field_ez_A,
        "vert_field_ez_B": vert_field_ez_B,
        "vert_field_mag_A": vert_field_mag_A,
        "vert_field_mag_B": vert_field_mag_B,
        "joint_field_ez": joint_field_ez,
        "joint_field_mag": joint_field_mag,
        "vert_pos_A": [list(p) for p in vert_pos_A],
        "vert_pos_B": [list(p) for p in vert_pos_B],
        "mid_probe": list(mid),
        "inj_A": [list(p) for p in inj_A],
        "inj_B": [list(p) for p in inj_B],
        "inj_A_vert_indices": inj_A_idx,
        "inj_B_vert_indices": inj_B_idx,
        "dt": float(dt),
        "fs": float(1.0 / (SAMPLE_EVERY * dt)),
        "n_samples": int(n_samples),
        "elapsed_s": float(elapsed),
    }


# ----------------------------------------------------------------------------
# Spectrum helpers (raw vs DC-detrended)
# ----------------------------------------------------------------------------
def _hann_spec(x):
    w = np.hanning(len(x))
    return np.abs(np.fft.rfft(x * w)) ** 2


def _detrend_dc(x):
    """Subtract time-mean (DC component) before windowed FFT."""
    return x - float(np.mean(x))


def _centroid_hz(spec, freqs, fmin=0.0, fmax=None):
    if fmax is None:
        fmax = float(freqs[-1])
    mask = (freqs >= fmin) & (freqs <= fmax)
    s = spec[mask]
    f = freqs[mask]
    tot = float(s.sum())
    if tot <= 0:
        return 0.0
    return float((s * f).sum() / tot)


def _peak_count(spec, db_floor):
    spec = np.asarray(spec)
    if not np.isfinite(spec).all() or spec.max() <= 0:
        return 0
    db = 10.0 * np.log10(spec / spec.max() + 1e-30)
    is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > db_floor)
    return int(is_peak.sum())


def _top_peaks(spec, freqs, top_n, db_floor, skip_dc_bins):
    """Return list of {freq_hz, amp_sq, db_below_max} sorted by descending power."""
    spec = np.asarray(spec)
    if not np.isfinite(spec).all() or spec.max() <= 0:
        return []
    db = 10.0 * np.log10(spec / spec.max() + 1e-30)
    is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > db_floor)
    cand = np.where(is_peak)[0] + 1
    cand = [int(c) for c in cand if c >= skip_dc_bins]
    cand.sort(key=lambda i: -spec[i])
    cand = cand[:top_n]
    return [
        {"freq_hz": float(freqs[i]),
         "amp_sq": float(spec[i]),
         "db_below_max": float(db[i])}
        for i in cand
    ]


# ----------------------------------------------------------------------------
# Analysis & save
# ----------------------------------------------------------------------------
def analyse_and_save(config, sim_result):
    """Compute summary fingerprints (Ez raw, Ez detrended, |E|) and persist."""
    cid = config["config_id"]
    out_dir = os.path.join(OUT_DIR, cid)
    os.makedirs(out_dir, exist_ok=True)

    fs = sim_result["fs"]
    n = sim_result["n_samples"]
    freqs = np.fft.rfftfreq(n, d=1.0 / fs)

    # Save raw traces.
    _atomic_save_npy(os.path.join(out_dir, "vert_field_ez_A.npy"),  sim_result["vert_field_ez_A"])
    _atomic_save_npy(os.path.join(out_dir, "vert_field_ez_B.npy"),  sim_result["vert_field_ez_B"])
    _atomic_save_npy(os.path.join(out_dir, "vert_field_mag_A.npy"), sim_result["vert_field_mag_A"])
    _atomic_save_npy(os.path.join(out_dir, "vert_field_mag_B.npy"), sim_result["vert_field_mag_B"])
    _atomic_save_npy(os.path.join(out_dir, "joint_field_ez.npy"),   sim_result["joint_field_ez"])
    _atomic_save_npy(os.path.join(out_dir, "joint_field_mag.npy"),  sim_result["joint_field_mag"])
    _atomic_save_npy(os.path.join(out_dir, "freqs.npy"),            freqs.astype(np.float32))

    # --- Spectra: joint mid probe ---
    j_ez = sim_result["joint_field_ez"]
    j_mag = sim_result["joint_field_mag"]
    spec_j_ez_raw = _hann_spec(j_ez)
    spec_j_ez_det = _hann_spec(_detrend_dc(j_ez))
    spec_j_mag    = _hann_spec(j_mag)

    # Total energy under |E|^2 spectrum (legacy magnitude_ratio reads |E|).
    e_joint_mag = float((j_mag.astype(np.float64) ** 2).sum())
    # Pseudo single-cavity baselines: energy at vertex probes summed within each cavity.
    e_A_mag = float((sim_result["vert_field_mag_A"].astype(np.float64) ** 2).sum())
    e_B_mag = float((sim_result["vert_field_mag_B"].astype(np.float64) ** 2).sum())
    # NOTE: this is the joint-only re-sim; magnitude_ratio against true single-cavity
    # baselines requires running run_single_baseline separately. We report the raw
    # joint energy here so future analysis can normalise.

    fmin = THRESHOLDS["centroid_band_min_hz"]
    fmax = THRESHOLDS["centroid_band_max_hz"]

    result = {
        "config_id": cid,
        "config": {k: v for k, v in config.items() if k != "config_id"},
        "thresholds_used": THRESHOLDS,
        "fs": fs,
        "n_samples": n,
        "joint": {
            "ez_raw": {
                "centroid_hz": _centroid_hz(spec_j_ez_raw, freqs, fmin, fmax),
                "total_energy_spec": float(spec_j_ez_raw.sum()),
                "peak_count_above_db_floor":
                    _peak_count(spec_j_ez_raw, THRESHOLDS["peak_db_floor"]),
                "top_peaks": _top_peaks(
                    spec_j_ez_raw, freqs,
                    THRESHOLDS["peak_top_n"],
                    THRESHOLDS["peak_db_floor"],
                    THRESHOLDS["peak_skip_dc_bins"]),
            },
            "ez_detrended": {
                "centroid_hz": _centroid_hz(spec_j_ez_det, freqs, fmin, fmax),
                "total_energy_spec": float(spec_j_ez_det.sum()),
                "peak_count_above_db_floor":
                    _peak_count(spec_j_ez_det, THRESHOLDS["peak_db_floor"]),
                "top_peaks": _top_peaks(
                    spec_j_ez_det, freqs,
                    THRESHOLDS["peak_top_n"],
                    THRESHOLDS["peak_db_floor"],
                    THRESHOLDS["peak_skip_dc_bins"]),
            },
            "mag": {
                "centroid_hz": _centroid_hz(spec_j_mag, freqs, fmin, fmax),
                "total_energy_spec": float(spec_j_mag.sum()),
                "peak_count_above_db_floor":
                    _peak_count(spec_j_mag, THRESHOLDS["peak_db_floor"]),
                "top_peaks": _top_peaks(
                    spec_j_mag, freqs,
                    THRESHOLDS["peak_top_n"],
                    THRESHOLDS["peak_db_floor"],
                    THRESHOLDS["peak_skip_dc_bins"]),
                "joint_mag_total_energy_time": e_joint_mag,
                "vert_A_mag_total_energy_time": e_A_mag,
                "vert_B_mag_total_energy_time": e_B_mag,
            },
        },
        # Per-vertex centroid + peak count for both probes (Ez detrended vs |E|).
        "per_vertex_A": [
            {
                "vert_idx": i,
                "ez_detrended_centroid_hz": _centroid_hz(
                    _hann_spec(_detrend_dc(sim_result["vert_field_ez_A"][i])),
                    freqs, fmin, fmax),
                "ez_detrended_peak_count": _peak_count(
                    _hann_spec(_detrend_dc(sim_result["vert_field_ez_A"][i])),
                    THRESHOLDS["peak_db_floor"]),
                "mag_centroid_hz": _centroid_hz(
                    _hann_spec(sim_result["vert_field_mag_A"][i]),
                    freqs, fmin, fmax),
                "mag_peak_count": _peak_count(
                    _hann_spec(sim_result["vert_field_mag_A"][i]),
                    THRESHOLDS["peak_db_floor"]),
            }
            for i in range(sim_result["vert_field_ez_A"].shape[0])
        ],
        "per_vertex_B": [
            {
                "vert_idx": i,
                "ez_detrended_centroid_hz": _centroid_hz(
                    _hann_spec(_detrend_dc(sim_result["vert_field_ez_B"][i])),
                    freqs, fmin, fmax),
                "ez_detrended_peak_count": _peak_count(
                    _hann_spec(_detrend_dc(sim_result["vert_field_ez_B"][i])),
                    THRESHOLDS["peak_db_floor"]),
                "mag_centroid_hz": _centroid_hz(
                    _hann_spec(sim_result["vert_field_mag_B"][i]),
                    freqs, fmin, fmax),
                "mag_peak_count": _peak_count(
                    _hann_spec(sim_result["vert_field_mag_B"][i]),
                    THRESHOLDS["peak_db_floor"]),
            }
            for i in range(sim_result["vert_field_ez_B"].shape[0])
        ],
        "magnitude_ratio_NOTE": (
            "magnitude_ratio against true single-cavity baselines requires a "
            "separate single-cavity sim (see test_jj_fibonacci_stack."
            "run_single_baseline). Not computed here — this is a joint-only "
            "re-sim. Reported instead: spec total energy on Ez raw / Ez detrended / |E|."
        ),
    }

    meta = {
        "config_id": cid,
        "config": {k: v for k, v in config.items() if k != "config_id"},
        "engine": "tpu_resim_engine_v2.EMFDTD3DMaterial",
        "engine_probes_used": [
            "field_component_at(component='z')",
            "field_magnitude_at",
        ],
        "design_choices": [
            ("INJECTION_SYMMETRIC: z-axis apex vertices ONLY (v[0], v[1] for "
             "bicone). v[2] equatorial vertex DROPPED to remove the Thread 18 "
             "A<->B asymmetry across the gap-midplane."),
            ("DRIVE_SYMMETRIC: f_A == f_B == 750 MHz, decoh_A == decoh_B = 0.3."),
            ("PHASE_PRESERVING: Ez(t) signed traces used for primary spectrum; "
             "|E(t)| kept for back-comparison only."),
            ("DC_DETREND: spectrum reported both raw and after subtracting the "
             "Ez time-mean before the Hann FFT."),
        ],
        "nx": NX, "dx": DX, "r_cells": R_CELLS, "sample_every": SAMPLE_EVERY,
        "dt": sim_result["dt"], "fs": sim_result["fs"],
        "n_samples": sim_result["n_samples"],
        "vert_pos_A": sim_result["vert_pos_A"],
        "vert_pos_B": sim_result["vert_pos_B"],
        "mid_probe": sim_result["mid_probe"],
        "inj_A": sim_result["inj_A"],
        "inj_B": sim_result["inj_B"],
        "inj_A_vert_indices": sim_result["inj_A_vert_indices"],
        "inj_B_vert_indices": sim_result["inj_B_vert_indices"],
        "elapsed_s": sim_result["elapsed_s"],
        "run_timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "thresholds": THRESHOLDS,
    }
    _atomic_save_json(os.path.join(out_dir, "meta.json"), meta)
    _atomic_save_json(os.path.join(out_dir, "result.json"), result)
    print(f"[saved] {out_dir}")
    return result


# ----------------------------------------------------------------------------
# Entry point
# ----------------------------------------------------------------------------
def main():
    config = dict(TARGET_CONFIG)
    cid = config["config_id"]
    out_dir = os.path.join(OUT_DIR, cid)

    # Resume support: if both result.json and ez traces exist, skip.
    if (os.path.exists(os.path.join(out_dir, "result.json")) and
            os.path.exists(os.path.join(out_dir, "vert_field_ez_A.npy"))):
        print(f"[skip] {cid} already complete")
        return

    print("=" * 70)
    print("Bicone re-sim (Thread 18 follow-up): symmetric z-apex injection")
    print("=" * 70)
    print(f"  config_id : {cid}")
    print(f"  shape     : {config['shape_A']} x {config['shape_B']}")
    print(f"  topology  : {config['topology']}, c={config['coupling_val']}")
    print(f"  drive     : f={config['f_A_hz']/1e6:.1f} MHz, decoh=0.3 (symmetric)")
    print(f"  steps     : {config['steps']} (NX={NX})")
    print("=" * 70)

    t0 = time.time()
    sim_result = run_pair_sim_symmetric(config, verbose=True)
    print(f"[done] sim in {time.time()-t0:.0f}s")
    analyse_and_save(config, sim_result)


if __name__ == "__main__":
    main()
