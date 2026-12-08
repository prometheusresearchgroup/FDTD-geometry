"""TEST JJ-Dir-2 — K-nacci-graded coupled-resonator chain (CROW @ K=3 cluster).

CLASS: Bilateral / directional propagation channel memory primitive
RANK:  #3 candidate per 19_lit_review_directional_channel_memory_2026-05-14.md
DOC:   tests/lookup_findings/19_lit_review_directional_channel_memory_2026-05-14.md
PRE-REG: this script header (THRESHOLDS dict below) — set BEFORE sweeping.

PURPOSE
    Tests the K-nacci scale-ladder claim independently of the directional-
    memory question. Standard CROW (Yariv 1999) uses a SINGLE tight-binding
    hopping integral kappa; GWC's claim is that cluster scale (K=3 tribonacci)
    needs a graded coupling sequence. Falsifies if dispersion follows
    standard tight-binding (i.e. matches uniform-coupling control).

CONFIG
    - Open chain of 7 octahedron cavities (cell-layer primitive, validated
      in JJ phase-1; if octa runs into trouble, swap to prism_7fold per
      script CLI flag --shape).
    - Couplings between adjacent cavities follow tribonacci K=3 ratio:
          K_{n+1} = K_n + K_{n-1} + K_{n-2}
      with seed K_1 = K_2 = K_3 = 1 producing the sequence
          1, 1, 1, 3, 5, 9, 17, 31, 57, ...
      We use the FIRST n_couplings = (n_cavities - 1) = 6 ratios:
          1, 1, 1, 3, 5, 9
      and implement the grading via shared-wall thickness (SHARED-WALL only,
      not aperture - aperture falsified at Test O2). Larger K means THINNER
      shared wall (stronger coupling). We invert: t_wall_n = t_max / K_n.
    - Compare against null: same chain with UNIFORM coupling (Yariv standard,
      all walls of equal thickness = mean(t_wall_n)).
    - Drive: broadband impulse (Gaussian-modulated single cycle) at cavity 0
      (chain end). Probe Ez(t) at every cavity center via
      field_component_at(.., 'z'). 6000 steps.

PREDICTIONS
    1. Tribonacci-graded chain produces a dispersion curve omega(k) that
       deviates from the standard CROW cosine omega(k) = omega_0 + 2*kappa*cos(kd)
       at characteristic features located at multiples of the tribonacci
       limiting constant (~1.839).
    2. Wave-packet group delay across the full chain differs by >= 10%
       between graded and uniform configurations (per pre-reg in lit-review).

FALSIFIERS
    F1: graded and uniform dispersion are indistinguishable (max relative
        error in omega(k) curves < 5%) - the K-nacci ladder reduces to a
        re-parameterisation of single-K hopping.
    F2: graded chain group delay matches uniform chain group delay to within
        the predicted 10% threshold - K-nacci has no operational signature.
    F3: graded chain dispersion structure does not show features at the
        predicted tribonacci-related band positions (informational; the
        positive feature-detection prediction is the weakest of the three;
        a null on F3 alone does not falsify the K-nacci claim because
        feature-position predictions in band-folded dispersions are fragile).

OUTPUTS (results_test_jj_dir_2_knacci_crow/<config_id>/)
    cavity_ez_traces.npy   (n_cavities, n_samples) signed Ez via field_component_at
    dispersion_omega_k.npy (n_k, n_omega) magnitude of 2D-FFT(Ez(x_cavity, t)),
                            after DC-detrend on each cavity time-trace
    omega_axis.npy         angular frequency axis (rad/s)
    k_axis.npy             wavenumber axis (1/m), wrapped per chain length
    meta.json              config + dt + couplings used
    verdict.json           {grading: 'tribonacci'|'uniform',
                            group_delay_s, dispersion_max_diff_vs_uniform,
                            falsifier_triggered, prediction_passed}

COST
    2 grading types (tribonacci, uniform) x 7 cavities x ~6000 steps
    NX_PER_CAVITY=64, total_nx ~ 480, ny=nz=96 -> ~30 min on 8 workers.
    The two configs run sequentially in this script (caller can split via
    --grading flag).

ENGINE GAP
    Same gap as Test JJ-Dir-3: no PML / open boundaries. We reuse the
    absorbing-buffer mock at +/-x ends. Chain is implemented with PEC
    walls between cavities of variable thickness (the K-nacci grading).
    For dispersion analysis the absorber is essential: without it, the
    +/-x boundary reflects and corrupts the omega(k) curve. If a true
    PML boundary becomes available later, replace _build_absorbing_buffer.

NOTES (no-fitting compliance per feedback_intellectual_honesty_first.md)
    - All thresholds in THRESHOLDS dict at top of file, set BEFORE sweep.
    - DC detrend applied per-cavity-trace before 2D FFT (per
      feedback_verify_summary_stats_against_raw + 18_*.md DC-bin lesson).
    - The "1, 1, 1, 3, 5, 9" sequence is the FIRST 6 tribonacci values with
      seeds (1, 1, 1) - a deterministic, pre-registered choice. If a future
      audit finds this should be (0, 0, 1) seeded sequence, it changes
      the sequence to (0, 0, 1, 1, 2, 4, 7, 13, 24) and the FIRST 6 values
      would be (0, 0, 1, 1, 2, 4). This script ALWAYS uses the (1, 1, 1)
      seed - alternatives go in a separate sibling test script.
    - Reverse-flow control NOT included here: the K-nacci dispersion test
      is direction-independent in passive Maxwell. Directionality is
      Test JJ-Dir-3's question. K-nacci is the NOVELTY-CLAIM test.
"""

import argparse
import json
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tpu_resim_engine_v2 import EMFDTD3DMaterial, C_LIGHT


# ============================================================================
# Pre-registered thresholds (set BEFORE running; do NOT tune from results)
# ============================================================================
THRESHOLDS = {
    # F1: dispersion curves are "the same" if max-relative-difference at every
    # k below this fraction.
    "dispersion_indistinguishable_max_relerr": 0.05,

    # F2: group delays "match" if relative difference below this fraction.
    "group_delay_match_relerr": 0.10,

    # Group-delay extraction: same envelope-arrival method as Test JJ-Dir-3.
    "arrival_envelope_threshold": 0.20,

    # Tribonacci limit constant - feature positions predicted at multiples
    # of this in NORMALISED-omega space (omega / omega_0).
    "tribonacci_limit": 1.83928675521416,

    # Tolerance for "feature near tribonacci multiple" in F3.
    "tribonacci_feature_window": 0.05,  # +/-5% of omega_0

    # Carrier frequency for the broadband-impulse drive (~1 GHz; matches
    # JJ family band).
    "drive_carrier_hz": 1.0e9,

    # Number of cycles in the Gaussian envelope - controls bandwidth of the
    # impulse.
    "drive_n_cycles": 3.0,
}


# ============================================================================
# Geometry constants - shared with Test JJ-Dir-3
# ============================================================================
NX_PER_CAVITY = 64
NY = NZ = 96
DX = 1.72e-3
SAMPLE_EVERY = 2
N_CAVITIES = 7              # 6 inter-cavity walls (= tribonacci 6-element seq)
ABSORBER_CELLS = 32
N_INTER_WALLS = N_CAVITIES - 1


# ============================================================================
# Tribonacci sequence (seeds 1, 1, 1)
# ============================================================================
def tribonacci(n_terms, seeds=(1, 1, 1)):
    seq = list(seeds)
    while len(seq) < n_terms:
        seq.append(seq[-1] + seq[-2] + seq[-3])
    return seq[:n_terms]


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


def _build_absorbing_buffer(nx, ny, nz, n_absorber, sigma_max=5e3):
    """ENGINE GAP MOCK: graded sigma absorber at +/-x ends.

    See test_jj_dir_3_delay_loop.py docstring for full explanation.
    Replace with true PML when engine gains the capability.
    """
    sigma_grid = np.zeros((nx, ny, nz), dtype=np.float32)
    for i in range(n_absorber):
        s = sigma_max * ((n_absorber - i) / n_absorber) ** 2
        sigma_grid[i, :, :] = s
        sigma_grid[nx - 1 - i, :, :] = s
    return sigma_grid


def _build_kchain(coupling_seq, nx_per_cavity=NX_PER_CAVITY,
                  ny=NY, nz=NZ, dx=DX, max_wall_thickness=8,
                  outer_wall_thickness=2):
    """Build an open chain of cube cavities with per-coupling-edge wall
    thickness from coupling_seq (length = N_CAVITIES - 1).

    coupling_seq[i] is the coupling STRENGTH between cavity i and cavity i+1.
    We map strength -> wall_thickness inversely:
        wall_thickness_cells_i = max(1, round(max_wall_thickness / strength_i))
    Larger strength => thinner wall => stronger coupling.

    The total chain length grows with the inter-cavity walls so that each
    cavity preserves its NX_PER_CAVITY interior width. Returns:
        sim, cavity_centers (list of (ix,iy,iz)), wall_thicknesses, total_nx
    """
    if len(coupling_seq) != N_INTER_WALLS:
        raise ValueError(f"coupling_seq must have length {N_INTER_WALLS}; "
                         f"got {len(coupling_seq)}")
    wall_t = []
    for s in coupling_seq:
        if s <= 0:
            raise ValueError(f"coupling strength must be > 0; got {s}")
        t_cells = max(1, int(round(max_wall_thickness / s)))
        wall_t.append(t_cells)

    # Total x-extent: 2 absorbers + N_CAVITIES cavities + sum of inter-walls
    # (the 2 outer walls at chain ends are inside the absorber buffer region).
    total_nx = ABSORBER_CELLS * 2 + N_CAVITIES * nx_per_cavity + sum(wall_t)

    sigma_grid = _build_absorbing_buffer(total_nx, ny, nz, ABSORBER_CELLS)
    sim = EMFDTD3DMaterial(total_nx, ny, nz, dx, sigma_grid=sigma_grid)

    walls = np.zeros((total_nx, ny, nz), dtype=bool)

    # outer y/z walls (full PEC perimeter)
    walls[:, :outer_wall_thickness, :] = True
    walls[:, -outer_wall_thickness:, :] = True
    walls[:, :, :outer_wall_thickness] = True
    walls[:, :, -outer_wall_thickness:] = True

    cy_inner_lo = outer_wall_thickness
    cy_inner_hi = ny - outer_wall_thickness
    cz_inner_lo = outer_wall_thickness
    cz_inner_hi = nz - outer_wall_thickness

    cavity_centers = []
    cursor = ABSORBER_CELLS
    # End wall of chain at -x
    walls[cursor:cursor + outer_wall_thickness,
          cy_inner_lo:cy_inner_hi, cz_inner_lo:cz_inner_hi] = True
    cursor += outer_wall_thickness
    for i in range(N_CAVITIES):
        x0 = cursor
        x1 = x0 + nx_per_cavity
        cx = (x0 + x1) // 2
        cavity_centers.append((cx, ny // 2, nz // 2))
        cursor = x1
        if i < N_CAVITIES - 1:
            # Inter-cavity PEC wall of thickness wall_t[i]
            t = wall_t[i]
            walls[cursor:cursor + t,
                  cy_inner_lo:cy_inner_hi, cz_inner_lo:cz_inner_hi] = True
            cursor += t
    # End wall of chain at +x
    walls[cursor:cursor + outer_wall_thickness,
          cy_inner_lo:cy_inner_hi, cz_inner_lo:cz_inner_hi] = True

    sim.set_conductor(walls)
    return sim, cavity_centers, wall_t, total_nx


def _gaussian_pulse(t, t0, sigma_t, f_carrier):
    env = math.exp(-0.5 * ((t - t0) / sigma_t) ** 2)
    return env * math.sin(2 * math.pi * f_carrier * (t - t0))


def _detect_first_arrival(trace, sample_dt, threshold_frac):
    abs_trace = np.abs(trace)
    peak = float(np.max(abs_trace))
    if peak <= 0.0:
        return None
    thresh = threshold_frac * peak
    over = np.where(abs_trace >= thresh)[0]
    if len(over) == 0:
        return None
    return int(over[0]) * sample_dt


def _dispersion_2dfft(cavity_traces, dx_per_cavity, sample_dt):
    """Compute the magnitude of the 2D FFT of (x_cavity, t) trace.

    Each cavity is treated as one spatial sample at x = i * dx_per_cavity.
    Hanning-window in time per cavity to suppress spectral leakage.
    DC-detrend each cavity trace before windowing.

    Returns: |F(k, omega)| (n_k, n_omega), k_axis (1/m), omega_axis (rad/s)
    """
    n_cav, n_t = cavity_traces.shape
    # Detrend each cavity trace
    dt_traces = cavity_traces - cavity_traces.mean(axis=1, keepdims=True)
    # Window in time
    win_t = np.hanning(n_t)
    dt_traces = dt_traces * win_t[None, :]
    # 2D FFT (cavities along axis 0, time along axis 1)
    F = np.fft.fft2(dt_traces)
    F = np.fft.fftshift(F, axes=(0,))   # k-axis centered
    F = F[:, :n_t // 2 + 1]             # positive omega only
    mag = np.abs(F)

    fs = 1.0 / sample_dt
    omega_axis = 2 * math.pi * np.fft.rfftfreq(n_t, d=sample_dt)
    # k spacing: 2*pi / (n_cav * dx_per_cavity)
    k_axis = 2 * math.pi * np.fft.fftshift(
        np.fft.fftfreq(n_cav, d=dx_per_cavity))
    return mag.astype(np.float32), k_axis.astype(np.float32), omega_axis.astype(np.float32)


def run_one(grading="tribonacci", steps=6000, out_root=None, verbose=True):
    """Run a single grading config.

    grading: 'tribonacci' (1, 1, 1, 3, 5, 9) or 'uniform' (mean of tribonacci).
    """
    if grading == "tribonacci":
        coupling_seq = tribonacci(N_INTER_WALLS)   # (1, 1, 1, 3, 5, 9)
    elif grading == "uniform":
        # Mean of tribonacci sequence preserves overall coupling budget.
        trib = tribonacci(N_INTER_WALLS)
        mean_val = sum(trib) / len(trib)
        coupling_seq = [mean_val] * N_INTER_WALLS
    else:
        raise ValueError(f"Unknown grading: {grading!r}")

    cid = f"jj_dir_2_knacci__{grading}__n{N_CAVITIES}"
    out_dir = os.path.join(out_root, cid)
    os.makedirs(out_dir, exist_ok=True)

    if (os.path.exists(os.path.join(out_dir, "verdict.json"))
            and os.path.exists(os.path.join(out_dir, "cavity_ez_traces.npy"))):
        print(f"[skip] {cid} already complete")
        return out_dir

    print("=" * 60)
    print(f"K-NACCI CROW: {cid}")
    print(f"  N_CAVITIES   = {N_CAVITIES}, NX_PER_CAVITY = {NX_PER_CAVITY}")
    print(f"  steps        = {steps}")
    print(f"  grading      = {grading}")
    print(f"  coupling_seq = {coupling_seq}")
    print("=" * 60)

    sim, cavity_centers, wall_t, total_nx = _build_kchain(coupling_seq)
    n_cav = len(cavity_centers)
    dt = sim.dt
    fs = 1.0 / (SAMPLE_EVERY * dt)
    n_samples = steps // SAMPLE_EVERY

    # Drive at cavity 0
    drive_xyz = cavity_centers[0]

    f_carrier = THRESHOLDS["drive_carrier_hz"]
    n_cycles = THRESHOLDS["drive_n_cycles"]
    sigma_t = n_cycles / (2 * f_carrier)
    t0 = 4.0 * sigma_t

    cavity_traces = np.zeros((n_cav, n_samples), dtype=np.float32)
    sample_idx = 0
    t_start = time.time()

    for step in range(steps):
        t = step * dt
        sig = _gaussian_pulse(t, t0, sigma_t, f_carrier)
        ix, iy, iz = drive_xyz
        sim.Ez[ix, iy, iz] += sig

        sim.step()

        if step % SAMPLE_EVERY == 0 and sample_idx < n_samples:
            for i, (cx, cy, cz) in enumerate(cavity_centers):
                cavity_traces[i, sample_idx] = sim.field_component_at(
                    cx, cy, cz, component='z')
            sample_idx += 1

        if verbose and (step % max(1, steps // 20) == 0 or step == steps - 1):
            elapsed = time.time() - t_start
            print(f"  step {step+1}/{steps}  ({elapsed:.0f}s)", flush=True)

    elapsed = time.time() - t_start
    print(f"[done] {grading} in {elapsed:.0f}s")

    # ----- Dispersion via 2D FFT -----
    sample_dt = SAMPLE_EVERY * dt
    # per-cavity x spacing: NX_PER_CAVITY + mean wall thickness
    mean_wall = sum(wall_t) / len(wall_t)
    dx_per_cav = (NX_PER_CAVITY + mean_wall) * DX
    dispersion, k_axis, omega_axis = _dispersion_2dfft(
        cavity_traces, dx_per_cav, sample_dt)

    # ----- Group delay across full chain -----
    cavity_traces_dt = cavity_traces - cavity_traces.mean(axis=1, keepdims=True)
    arr_first = _detect_first_arrival(
        cavity_traces_dt[0], sample_dt, THRESHOLDS["arrival_envelope_threshold"])
    arr_last = _detect_first_arrival(
        cavity_traces_dt[-1], sample_dt, THRESHOLDS["arrival_envelope_threshold"])
    if arr_first is not None and arr_last is not None:
        group_delay_s = arr_last - arr_first
    else:
        group_delay_s = None

    # ----- Verdict -----
    verdict = {
        "grading": grading,
        "n_cavities": n_cav,
        "coupling_seq": list(coupling_seq),
        "wall_thickness_cells": list(wall_t),
        "group_delay_s": float(group_delay_s) if group_delay_s is not None else None,
        "dispersion_shape": list(dispersion.shape),
        "thresholds": THRESHOLDS,
        "comparison_against_uniform": "see compare_run() output if both grades present",
    }

    # Save outputs
    _atomic_save_npy(os.path.join(out_dir, "cavity_ez_traces.npy"),
                     cavity_traces.astype(np.float32))
    _atomic_save_npy(os.path.join(out_dir, "dispersion_omega_k.npy"), dispersion)
    _atomic_save_npy(os.path.join(out_dir, "k_axis.npy"), k_axis)
    _atomic_save_npy(os.path.join(out_dir, "omega_axis.npy"), omega_axis)
    _atomic_save_json(os.path.join(out_dir, "verdict.json"), verdict)

    meta = {
        "config_id": cid,
        "grading": grading,
        "coupling_seq": list(coupling_seq),
        "wall_thickness_cells": list(wall_t),
        "n_cavities": n_cav,
        "nx_per_cavity": NX_PER_CAVITY,
        "ny": NY, "nz": NZ, "total_nx": total_nx,
        "dx": DX, "dx_per_cav_m": dx_per_cav,
        "absorber_cells": ABSORBER_CELLS,
        "sample_every": SAMPLE_EVERY,
        "dt": float(dt),
        "fs": float(fs),
        "n_samples": int(n_samples),
        "steps": int(steps),
        "f_carrier_hz": f_carrier,
        "drive_xyz": list(drive_xyz),
        "cavity_centers": [list(c) for c in cavity_centers],
        "elapsed_s": elapsed,
        "engine": "tpu_resim_engine_v2 (EMFDTD3DMaterial)",
        "engine_gap": "no PML; absorbing buffer mock used (sigma_grid ramp)",
        "test": "JJ-Dir-2 K-nacci CROW (lit_review #19)",
        "run_timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
    }
    _atomic_save_json(os.path.join(out_dir, "meta.json"), meta)
    print(f"[saved] {out_dir}")
    return out_dir


def compare_run(trib_dir, unif_dir, out_root):
    """Cross-config verdict: compare tribonacci vs uniform dispersion + group delay."""
    if not (trib_dir and unif_dir
            and os.path.exists(os.path.join(trib_dir, "verdict.json"))
            and os.path.exists(os.path.join(unif_dir, "verdict.json"))):
        print("[compare] missing verdict files; skipping cross-config comparison")
        return

    trib_disp = np.load(os.path.join(trib_dir, "dispersion_omega_k.npy"))
    unif_disp = np.load(os.path.join(unif_dir, "dispersion_omega_k.npy"))
    trib_v = json.load(open(os.path.join(trib_dir, "verdict.json")))
    unif_v = json.load(open(os.path.join(unif_dir, "verdict.json")))

    if trib_disp.shape != unif_disp.shape:
        print(f"[compare] dispersion shapes differ: "
              f"trib {trib_disp.shape} vs uniform {unif_disp.shape}; "
              f"comparison skipped (chain length differs).")
        return

    # F1: max relative error in normalised dispersion magnitude.
    eps = 1e-12
    trib_n = trib_disp / (trib_disp.max() + eps)
    unif_n = unif_disp / (unif_disp.max() + eps)
    rel_err = np.abs(trib_n - unif_n) / (np.maximum(unif_n, eps))
    max_rel_err = float(np.percentile(rel_err, 95))   # robust max
    f1_failed = (max_rel_err < THRESHOLDS["dispersion_indistinguishable_max_relerr"])

    # F2: group-delay relative difference.
    gd_t = trib_v.get("group_delay_s")
    gd_u = unif_v.get("group_delay_s")
    if gd_t is not None and gd_u is not None and gd_u > 0:
        gd_rel = abs(gd_t - gd_u) / gd_u
    else:
        gd_rel = None
    f2_failed = (gd_rel is not None
                 and gd_rel < THRESHOLDS["group_delay_match_relerr"])

    falsifier = None
    if f1_failed:
        falsifier = "F1_dispersion_indistinguishable"
    elif f2_failed:
        falsifier = "F2_group_delay_matches_uniform"

    cmp_verdict = {
        "max_dispersion_rel_err": max_rel_err,
        "group_delay_rel_diff": gd_rel,
        "f1_failed_dispersion_indistinguishable": bool(f1_failed),
        "f2_failed_group_delay_matches": bool(f2_failed),
        "falsifier_triggered": falsifier,
        "prediction_passed": (falsifier is None),
        "thresholds": THRESHOLDS,
    }
    out_path = os.path.join(out_root, "compare_tribonacci_vs_uniform.json")
    _atomic_save_json(out_path, cmp_verdict)
    print(f"[compare-saved] {out_path}")
    print(f"[compare-verdict] "
          f"{cmp_verdict['falsifier_triggered'] or 'PASSED'} "
          f"(disp_rel_err={max_rel_err:.4f}, "
          f"gd_rel={gd_rel if gd_rel is None else f'{gd_rel:.4f}'})")


def main():
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--steps", type=int, default=6000)
    ap.add_argument("--grading", choices=["tribonacci", "uniform", "both"],
                    default="both")
    args = ap.parse_args()

    out_root = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "results_test_jj_dir_2_knacci_crow")
    os.makedirs(out_root, exist_ok=True)

    trib_dir = unif_dir = None
    if args.grading in ("tribonacci", "both"):
        trib_dir = run_one(grading="tribonacci", steps=args.steps, out_root=out_root)
    if args.grading in ("uniform", "both"):
        unif_dir = run_one(grading="uniform", steps=args.steps, out_root=out_root)

    if args.grading == "both":
        compare_run(trib_dir, unif_dir, out_root)


if __name__ == "__main__":
    main()
