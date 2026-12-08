"""TEST JJ-Cycle — prism_11 time-domain probe (cycle-vs-static).

Pre-registered in:
  /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/pending.md § 3a

Question:
  Does prism_11fold near_field's 25-peak structure visit modes in TIME-SEQUENCE
  (cycle attractor) or do they COEXIST STATICALLY (parallel modes)?

Approach:
  Mirror the most-locked prism_11fold near_field config from the JJ phase-1
  pickle (prism_11fold+prism_11fold__near_field_c2__dA30_dB30__fA750_fB0500
  — the highest-peak-count among the lowest bw/centroid configs), then re-run
  with FULL TIME-DOMAIN field recording at each readout vertex. Analyse the
  per-vertex traces with a STFT and look for amplitude permutation among
  the 25 strongest spectral peaks (cycle signature) versus stationary
  amplitude (parallel-mode signature).

Output:
  results_test_jj_cycle_prism11/<config_id>/
    vert_field_A.npy      (n_vert × n_samples) float32 time-domain trace, cell A
    vert_field_B.npy      (n_vert × n_samples) float32 time-domain trace, cell B
    joint_field.npy       (n_samples,) float32 trace at midpoint
    freqs.npy             frequency axis
    vert_spec_A.npy       per-vertex spectra (for sanity check vs JJ)
    vert_spec_B.npy
    joint_spec.npy
    meta.json             config, drive params, steps, dt, sample_every

NOT a baseline-comparison test — we only need the paired-cell trace.
"""

import argparse
import json
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tpu_resim_engine import EMFDTD3D, C_LIGHT, injection_pulsed_ft

# Reuse JJ test geometry helpers
from test_jj_fibonacci_stack import (
    get_shape,
    get_vertex_positions,
    build_near_field_pair,
    NX, DX, R_CELLS, SAMPLE_EVERY,
)


# ============================================================================
# Target config — mirrors the JJ pickle row we picked in the test pre-reg
#   shape_A/B    : prism_11fold / prism_11fold
#   topology     : near_field
#   coupling_val : 2  (gap_cells)
#   f_A_hz       : 1.125 GHz, decoh_A : 0.3
#   f_B_hz       : 0.750 GHz, decoh_B : 0.3
# Pre-reg P1 calls for ~5000 steps to catch cycles longer than the JJ spectral
# readout window. The matching JJ config used 5555 steps; we use 5000 to leave
# margin within the 60-min budget. Same NX=128, DX, sample_every=2 as JJ.
# ============================================================================
TARGET_CONFIG = {
    "shape_A": "prism_11fold",
    "shape_B": "prism_11fold",
    "topology": "near_field",
    "coupling_val": 2,
    "f_A_hz": 1.125e9,
    "decoh_A": 0.3,
    "f_B_hz": 0.750e9,
    "decoh_B": 0.3,
    "steps": 5000,
    "config_id": "jj_cycle__prism_11fold__near_field_c2__dA30_dB30__fA1125_fB0750",
}

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "results_test_jj_cycle_prism11")
os.makedirs(OUT_DIR, exist_ok=True)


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


def run_pair_sim_with_fulltrace(shape_A, shape_B, topology, coupling_val,
                                f_A_hz, decoh_A, f_B_hz, decoh_B,
                                nx=NX, steps=5000, sample_every=SAMPLE_EVERY,
                                dx=DX, sep_R=2.3, drive_amp_scale=1.0,
                                verbose=True):
    """Single pair simulation with full time-domain recording.

    Same construction as test_jj_fibonacci_stack.run_pair_sim — just returns
    the raw vert_field_A/B and joint_field arrays alongside the spectra.

    drive_amp_scale: optional multiplier on injected source amplitude. Used by
    the basin-stability re-runs (P3) at ±10%.
    """
    verts_A, faces_A = get_shape(shape_A)
    verts_B, faces_B = get_shape(shape_B)

    sim = EMFDTD3D(nx, nx, nx, dx)
    R = R_CELLS
    sep = sep_R * R

    if topology == "near_field":
        gap = int(coupling_val)
        sep_modified = (2 * R + gap) / R
        sep_m = sep_modified * R
        c_A = (nx // 2 - int(sep_m / 2), nx // 2, nx // 2)
        c_B = (nx // 2 + int(sep_m / 2), nx // 2, nx // 2)
        inner_A, inner_B, walls = build_near_field_pair(
            sim, verts_A, faces_A, c_A, R, verts_B, faces_B, c_B, R,
            gap_cells=gap)
    else:
        raise ValueError(f"Cycle test only supports near_field; got {topology}")

    vert_pos_A = get_vertex_positions(verts_A, c_A, R)
    vert_pos_B = get_vertex_positions(verts_B, c_B, R)
    mid = ((c_A[0] + c_B[0]) // 2, c_A[1], c_A[2])

    # F-2 injection: 3-source coherent in each cavity (matches JJ baseline)
    inj_A = [vert_pos_A[0]] + (
        [vert_pos_A[1], vert_pos_A[2]] if len(vert_pos_A) >= 3 else [])
    inj_B = [vert_pos_B[0]] + (
        [vert_pos_B[1], vert_pos_B[2]] if len(vert_pos_B) >= 3 else [])

    n_samples = steps // sample_every
    n_vert_A = len(vert_pos_A)
    n_vert_B = len(vert_pos_B)
    vert_field_A = np.zeros((n_vert_A, n_samples), dtype=np.float32)
    vert_field_B = np.zeros((n_vert_B, n_samples), dtype=np.float32)
    joint_field = np.zeros(n_samples, dtype=np.float32)

    dt = sim.dt
    duty_A = 1.0 - decoh_A
    duty_B = 1.0 - decoh_B
    sample_idx = 0
    t_start = time.time()

    for step in range(steps):
        t = step * dt
        sig_A = drive_amp_scale * injection_pulsed_ft(t, f_A_hz, duty=duty_A)
        sig_B = drive_amp_scale * injection_pulsed_ft(t, f_B_hz, duty=duty_B)
        for (ix, iy, iz) in inj_A:
            if 0 <= ix < nx and 0 <= iy < nx and 0 <= iz < nx:
                sim.Ez[ix, iy, iz] += sig_A
        for (ix, iy, iz) in inj_B:
            if 0 <= ix < nx and 0 <= iy < nx and 0 <= iz < nx:
                sim.Ez[ix, iy, iz] += sig_B
        sim.step()
        if step % sample_every == 0 and sample_idx < n_samples:
            for i, (ix, iy, iz) in enumerate(vert_pos_A):
                vert_field_A[i, sample_idx] = sim.field_magnitude_at(ix, iy, iz)
            for i, (ix, iy, iz) in enumerate(vert_pos_B):
                vert_field_B[i, sample_idx] = sim.field_magnitude_at(ix, iy, iz)
            joint_field[sample_idx] = sim.field_magnitude_at(*mid)
            sample_idx += 1
        if verbose and (step % max(1, steps // 20) == 0 or step == steps - 1):
            elapsed = time.time() - t_start
            print(f"  step {step+1}/{steps}  ({elapsed:.0f}s)", flush=True)

    elapsed = time.time() - t_start

    # Spectra (Hanning) for sanity-check parity with JJ analysis
    fs = 1.0 / (sample_every * dt)
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)
    def spec(x):
        w = np.hanning(len(x))
        return np.abs(np.fft.rfft(x * w)) ** 2
    vert_spec_A = np.array([spec(vert_field_A[i]) for i in range(n_vert_A)])
    vert_spec_B = np.array([spec(vert_field_B[i]) for i in range(n_vert_B)])
    joint_spec = spec(joint_field)

    return {
        "vert_field_A": vert_field_A,
        "vert_field_B": vert_field_B,
        "joint_field": joint_field,
        "vert_spec_A": vert_spec_A,
        "vert_spec_B": vert_spec_B,
        "joint_spec": joint_spec,
        "freqs": freqs,
        "dt": dt,
        "fs": fs,
        "n_samples": n_samples,
        "vert_pos_A": [list(p) for p in vert_pos_A],
        "vert_pos_B": [list(p) for p in vert_pos_B],
        "elapsed_s": elapsed,
    }


def run_one(config, drive_amp_scale=1.0, suffix=""):
    """Run a single config end-to-end and persist outputs.

    suffix: appended to config_id to differentiate basin-stability re-runs
    (e.g., '__amp_0p9', '__amp_1p1') from the primary trace.
    """
    cid = config["config_id"] + suffix
    out_dir = os.path.join(OUT_DIR, cid)
    os.makedirs(out_dir, exist_ok=True)

    # Resume support
    if os.path.exists(os.path.join(out_dir, "meta.json")) and \
       os.path.exists(os.path.join(out_dir, "vert_field_A.npy")):
        print(f"[skip] {cid} already complete")
        return

    print(f"=" * 60)
    print(f"Cycle-test pair sim: {cid}")
    print(f"  drive_amp_scale = {drive_amp_scale}")
    print(f"  steps           = {config['steps']}")
    print(f"=" * 60)

    t0 = time.time()
    result = run_pair_sim_with_fulltrace(
        shape_A=config["shape_A"],
        shape_B=config["shape_B"],
        topology=config["topology"],
        coupling_val=config["coupling_val"],
        f_A_hz=config["f_A_hz"],
        decoh_A=config["decoh_A"],
        f_B_hz=config["f_B_hz"],
        decoh_B=config["decoh_B"],
        steps=config["steps"],
        drive_amp_scale=drive_amp_scale,
    )
    elapsed = time.time() - t0
    print(f"[done] {cid} in {elapsed:.0f}s")

    _atomic_save_npy(os.path.join(out_dir, "vert_field_A.npy"), result["vert_field_A"])
    _atomic_save_npy(os.path.join(out_dir, "vert_field_B.npy"), result["vert_field_B"])
    _atomic_save_npy(os.path.join(out_dir, "joint_field.npy"),  result["joint_field"])
    _atomic_save_npy(os.path.join(out_dir, "vert_spec_A.npy"),  result["vert_spec_A"])
    _atomic_save_npy(os.path.join(out_dir, "vert_spec_B.npy"),  result["vert_spec_B"])
    _atomic_save_npy(os.path.join(out_dir, "joint_spec.npy"),   result["joint_spec"])
    _atomic_save_npy(os.path.join(out_dir, "freqs.npy"),        result["freqs"])
    meta = {
        **{k: v for k, v in config.items() if k != "config_id"},
        "config_id": cid,
        "drive_amp_scale": drive_amp_scale,
        "nx": NX, "dx": DX, "r_cells": R_CELLS,
        "sample_every": SAMPLE_EVERY,
        "dt": float(result["dt"]),
        "fs": float(result["fs"]),
        "n_samples": int(result["n_samples"]),
        "vert_pos_A": result["vert_pos_A"],
        "vert_pos_B": result["vert_pos_B"],
        "elapsed_s": elapsed,
        "run_timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "engine": "tpu_resim_engine (v1)",
        "test": "JJ-Cycle prism_11 (P1 cycle-vs-static)",
    }
    _atomic_save_json(os.path.join(out_dir, "meta.json"), meta)
    print(f"[saved] {out_dir}")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--p1", action="store_true",
                    help="run primary trace (drive_amp_scale=1.0)")
    ap.add_argument("--p3", action="store_true",
                    help="run basin-stability sub-runs (drive_amp_scale ∈ {0.9, 1.1}); "
                         "requires --p1 trace already present (or run after)")
    ap.add_argument("--steps", type=int, default=None,
                    help="override step count (default 5000 per pre-reg)")
    args = ap.parse_args()

    config = dict(TARGET_CONFIG)
    if args.steps is not None:
        config["steps"] = args.steps

    if not (args.p1 or args.p3):
        print("Pass --p1 (primary), --p3 (basin), or both.")
        ap.print_help()
        sys.exit(1)

    if args.p1:
        run_one(config, drive_amp_scale=1.0, suffix="")

    if args.p3:
        for amp, tag in ((0.9, "__amp_0p9"), (1.1, "__amp_1p1")):
            run_one(config, drive_amp_scale=amp, suffix=tag)


if __name__ == "__main__":
    main()
