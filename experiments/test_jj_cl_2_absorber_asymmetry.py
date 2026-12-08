"""TEST JJ-CL-2 — Engineered-absorber asymmetry pair sim.

Pre-registered context: per [[project_completion_latch_primitive]] +
tests/lookup_findings/20_lit_review_completion_latch_2026-05-14.md.

Memory primitive class under test: completion-latch
(destination-matched amplification in passive cavity hierarchy).

Design: bicone × bicone aperture pair. Engineered Lorentz absorber
inserted in cavity B's interior at a target frequency. Test classical
reciprocity (Onsager) when destination-side mode-matching is enforced
asymmetrically.

Onsager reciprocity prediction (linear time-invariant reciprocal media):
  - For ALL configs, S_AB(ω) = S_BA(ω) — driving A and measuring at B
    should give the same transfer function as driving B and measuring at A.
  - This holds even when the medium is asymmetric (absorber only in B),
    provided the medium is reciprocal (which Lorentz dispersion IS).

Test design — 4 configs, all bicone × bicone aperture, identical geometry:
  C1 — SYMMETRIC NO ABSORBER (baseline).
       Verifies reciprocity holds at zero loss.
  C2 — SYMMETRIC Lorentz absorber (BOTH cavities).
       Verifies reciprocity holds at symmetric loss.
  C3 — ASYMMETRIC absorber in B only.
       LOAD-BEARING CHECK: Onsager predicts S_AB = S_BA still.
       If we observe S_AB ≠ S_BA above measurement noise, we've
       found a violation of classical reciprocity in this substrate
       — which would be either (a) a measurement artifact or (b)
       a clue toward the destination-matched amplification mechanism
       per [[project_completion_latch_primitive]].
  C4 — ASYMMETRIC absorber in A only.
       Mirror of C3; Onsager → same Δ as C3 by symmetry.

For each config:
  - Drive A at vertex apex with broadband pulse, measure Ez at B vertex.
    → S_AB(ω) = FFT(B response) / FFT(A drive)
  - Then RESET, drive B, measure A.
    → S_BA(ω) = FFT(A response) / FFT(B drive)
  - Compute Δ(ω) = |S_AB(ω) - S_BA(ω)| / |S_AB(ω) + S_BA(ω)|/2
    (relative asymmetry; should be ~0 under Onsager)

Falsification:
  - C1, C2 should show Δ < 0.05 across the cavity-fundamental band
    (Onsager + numerical-precision floor).
  - C3, C4 should ALSO show Δ < 0.05 if classical reciprocity holds.
  - If C3, C4 show Δ > 0.1 specifically AND C1, C2 show Δ < 0.05,
    that's a candidate signature of destination-matched amplification.

CLI:
  python test_jj_cl_2_absorber_asymmetry.py --smoke    # 1 config A-direction
  python test_jj_cl_2_absorber_asymmetry.py            # 4 configs × 2 dir = 8 sims, ~80 min
  python test_jj_cl_2_absorber_asymmetry.py --workers 4

Output: results_jj_cl_2/<config>/{
    direction_AB/{vert_field_A_ez_trace.npy, vert_field_B_ez_trace.npy,
                  vert_spec_complex_A.npy, vert_spec_complex_B.npy},
    direction_BA/...,
    transfer_functions.json,
    reciprocity_metric.json,
    meta.json}

Pre-registered analysis plan: PRE_PLANNED_ANALYSES.md §T-B2-9.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time

import numpy as np

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, THIS_DIR)

from tpu_resim_engine import C_LIGHT, injection_pulsed_ft  # noqa: E402
from tpu_resim_engine_v2 import EMFDTD3DMaterial  # noqa: E402

from test_jj_fibonacci_stack import (  # noqa: E402
    NX, NY, NZ, DX, R_CELLS, F_FUNDAMENTAL, SAMPLE_EVERY,
    get_shape, _compute_face_planes, _cavity_masks,
    get_vertex_positions,
)


OUT_DIR = os.path.join(THIS_DIR, "results_jj_cl_2")
os.makedirs(OUT_DIR, exist_ok=True)

SHAPE = "bicone"
APERTURE_CELLS = 4
N_STEPS = 4000

F_DRIVE = F_FUNDAMENTAL * 1.0
DECOH = 0.30

# Lorentz absorber params: narrow line at cavity fundamental.
ABSORBER_OMEGA_0_HZ = F_DRIVE * 2.0 * np.pi
ABSORBER_OMEGA_P_HZ = F_DRIVE * 2.0 * np.pi * 0.3
ABSORBER_GAMMA_HZ = ABSORBER_OMEGA_0_HZ / 20.0  # Q ~20 (narrow absorber)

ABSORBER_FILL_FRACTION = 0.10

CONFIGS = {
    "C1_symmetric_no_absorber": {"absorber_in_A": False, "absorber_in_B": False},
    "C2_symmetric_with_absorber": {"absorber_in_A": True, "absorber_in_B": True},
    "C3_asymmetric_B_only": {"absorber_in_A": False, "absorber_in_B": True},
    "C4_asymmetric_A_only": {"absorber_in_A": True, "absorber_in_B": False},
}


# ============================================================================
# Geometry build
# ============================================================================

def build_pair_with_absorber_config(absorber_in_A: bool, absorber_in_B: bool):
    """Build bicone × bicone aperture pair with optional Lorentz absorber
    in either / both cavity interiors. Returns (sim, vert_pos_A, vert_pos_B,
    inner_A, inner_B, walls)."""
    nx, ny, nz, dx = NX, NY, NZ, DX
    R = R_CELLS

    verts, faces = get_shape(SHAPE)
    fn, fdi, fdo = _compute_face_planes(verts, faces, R, 2)

    # Aperture-coupled pair: cavities touching with shared aperture window.
    sep = (2 * R + 0) / R  # touching for aperture
    sep_m = sep * R
    c_A = (nx // 2 - int(sep_m / 2), ny // 2, nz // 2)
    c_B = (nx // 2 + int(sep_m / 2), ny // 2, nz // 2)

    coords = np.mgrid[0:nx, 0:ny, 0:nz].astype(np.float32)
    inner_A, outer_A = _cavity_masks(coords, c_A, fn, fdi, fdo)
    inner_B, outer_B = _cavity_masks(coords, c_B, fn, fdi, fdo)
    walls_A = outer_A & ~inner_A
    walls_B = outer_B & ~inner_B
    walls = walls_A | walls_B

    # Carve aperture: clear walls cells within aperture-radius of the
    # midplane between the two cavities.
    midplane_x = nx // 2
    aperture_zone = np.zeros((nx, ny, nz), dtype=bool)
    aperture_zone[midplane_x - 1:midplane_x + 2, :, :] = True
    yy = coords[1] - ny / 2
    zz = coords[2] - nz / 2
    radial = np.sqrt(yy ** 2 + zz ** 2)
    aperture_mask = aperture_zone & (radial < APERTURE_CELLS)
    walls = walls & ~aperture_mask

    pec_mask = walls

    # Lorentz absorber masks per arm.
    interior_A = inner_A & ~walls
    interior_B = inner_B & ~walls

    rng = np.random.default_rng(seed=42)

    def make_fill(interior_mask):
        n_fill = int(ABSORBER_FILL_FRACTION * np.sum(interior_mask))
        m = np.zeros_like(interior_mask)
        candidates = np.argwhere(interior_mask)
        chosen = rng.choice(len(candidates), size=n_fill, replace=False)
        for k in chosen:
            ix, iy, iz = candidates[k]
            m[ix, iy, iz] = True
        return m

    lorentz_om0 = np.zeros((nx, ny, nz), dtype=np.float64)
    lorentz_omp = np.zeros((nx, ny, nz), dtype=np.float64)
    lorentz_gam = np.zeros((nx, ny, nz), dtype=np.float64)

    has_absorber = False
    if absorber_in_A:
        fill_A = make_fill(interior_A)
        lorentz_om0[fill_A] = ABSORBER_OMEGA_0_HZ
        lorentz_omp[fill_A] = ABSORBER_OMEGA_P_HZ
        lorentz_gam[fill_A] = ABSORBER_GAMMA_HZ
        has_absorber = True
    if absorber_in_B:
        fill_B = make_fill(interior_B)
        lorentz_om0[fill_B] = ABSORBER_OMEGA_0_HZ
        lorentz_omp[fill_B] = ABSORBER_OMEGA_P_HZ
        lorentz_gam[fill_B] = ABSORBER_GAMMA_HZ
        has_absorber = True

    sim_kwargs = {"pec_mask": pec_mask}
    if has_absorber:
        sim_kwargs.update({
            "lorentz_omega_0_grid": lorentz_om0,
            "lorentz_omega_p_grid": lorentz_omp,
            "lorentz_gamma_grid": lorentz_gam,
        })

    sim = EMFDTD3DMaterial(nx, ny, nz, dx, **sim_kwargs)

    vert_pos_A = get_vertex_positions(verts, c_A, R)
    vert_pos_B = get_vertex_positions(verts, c_B, R)

    return sim, vert_pos_A, vert_pos_B, interior_A, interior_B


# ============================================================================
# Run direction (drive → measure)
# ============================================================================

def run_direction(absorber_in_A: bool, absorber_in_B: bool,
                  drive_side: str, n_steps: int = N_STEPS, verbose: bool = True):
    """drive_side ∈ {"A", "B"}. Drives that side, records BOTH sides' Ez."""
    if verbose:
        print(f"  drive {drive_side}: building geometry...")
    sim, vert_pos_A, vert_pos_B, _, _ = build_pair_with_absorber_config(
        absorber_in_A, absorber_in_B)

    drive_pos = vert_pos_A[0] if drive_side == "A" else vert_pos_B[0]

    n_samples = n_steps // SAMPLE_EVERY
    vert_ez_A = np.zeros((len(vert_pos_A), n_samples), dtype=np.float32)
    vert_ez_B = np.zeros((len(vert_pos_B), n_samples), dtype=np.float32)

    dt = sim.dt
    duty = 1.0 - DECOH
    sample_idx = 0
    drive_amp = 0.01

    t0 = time.time()
    for step in range(n_steps):
        t = step * dt
        sig = injection_pulsed_ft(t, F_DRIVE, duty=duty) * drive_amp
        ix, iy, iz = drive_pos
        if 0 <= ix < NX and 0 <= iy < NY and 0 <= iz < NZ:
            sim.Ez[ix, iy, iz] += sig
        sim.step()
        if step % SAMPLE_EVERY == 0 and sample_idx < n_samples:
            for i, (vx, vy, vz) in enumerate(vert_pos_A):
                vert_ez_A[i, sample_idx] = sim.field_component_at(vx, vy, vz, component='z')
            for i, (vx, vy, vz) in enumerate(vert_pos_B):
                vert_ez_B[i, sample_idx] = sim.field_component_at(vx, vy, vz, component='z')
            sample_idx += 1
    elapsed = time.time() - t0

    fs = 1.0 / (SAMPLE_EVERY * dt)
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)
    w = np.hanning(n_samples)
    spec_A = np.array([np.fft.rfft(v * w) for v in vert_ez_A])
    spec_B = np.array([np.fft.rfft(v * w) for v in vert_ez_B])

    return {
        "freqs": freqs, "vert_ez_A": vert_ez_A, "vert_ez_B": vert_ez_B,
        "spec_A": spec_A, "spec_B": spec_B,
        "elapsed_s": elapsed, "n_samples": n_samples,
        "drive_side": drive_side,
    }


def run_config(config_name: str, n_steps: int = N_STEPS, verbose: bool = True):
    cfg = CONFIGS[config_name]
    if verbose:
        print(f"\n{'='*60}\nCONFIG: {config_name}")
        print(f"  absorber_in_A={cfg['absorber_in_A']} absorber_in_B={cfg['absorber_in_B']}")
        print('='*60)

    # Direction A→B: drive A, measure both.
    run_AB = run_direction(cfg["absorber_in_A"], cfg["absorber_in_B"], "A", n_steps, verbose)
    # Direction B→A: drive B, measure both.
    run_BA = run_direction(cfg["absorber_in_A"], cfg["absorber_in_B"], "B", n_steps, verbose)

    # Compute transfer functions S_AB(ω) and S_BA(ω) at cavity fundamental.
    # Using vertex 0 of each cavity as the canonical probe.
    freqs = run_AB["freqs"]
    f_idx = int(np.round(F_DRIVE / freqs[1])) if freqs[1] > 0 else 1

    drive_amp = 0.01
    # Drive spectrum amplitude at the cavity fundamental (the broadband
    # pulse has finite spectral content; use the actual measured drive
    # spectrum for normalization). For simplicity, use the source-vertex
    # spectrum as the drive proxy.
    drive_spec_A_in_AB = np.abs(run_AB["spec_A"][0, f_idx])
    drive_spec_B_in_BA = np.abs(run_BA["spec_B"][0, f_idx])
    response_B_in_AB = np.abs(run_AB["spec_B"][0, f_idx])
    response_A_in_BA = np.abs(run_BA["spec_A"][0, f_idx])

    S_AB = response_B_in_AB / max(drive_spec_A_in_AB, 1e-30)
    S_BA = response_A_in_BA / max(drive_spec_B_in_BA, 1e-30)

    reciprocity_delta = abs(S_AB - S_BA) / max(0.5 * (S_AB + S_BA), 1e-30)

    measurements = {
        "config": config_name,
        "absorber_in_A": cfg["absorber_in_A"],
        "absorber_in_B": cfg["absorber_in_B"],
        "S_AB": float(S_AB),
        "S_BA": float(S_BA),
        "reciprocity_delta": float(reciprocity_delta),
        "f_drive_hz": float(F_DRIVE),
        "n_steps": n_steps,
        "wall_seconds_AB": run_AB["elapsed_s"],
        "wall_seconds_BA": run_BA["elapsed_s"],
    }

    cfg_dir = os.path.join(OUT_DIR, config_name)
    os.makedirs(cfg_dir, exist_ok=True)
    np.save(os.path.join(cfg_dir, "freqs.npy"), freqs)

    for direction, run in (("AB", run_AB), ("BA", run_BA)):
        d = os.path.join(cfg_dir, f"direction_{direction}")
        os.makedirs(d, exist_ok=True)
        np.save(os.path.join(d, "vert_field_A_ez_trace.npy"), run["vert_ez_A"])
        np.save(os.path.join(d, "vert_field_B_ez_trace.npy"), run["vert_ez_B"])
        np.save(os.path.join(d, "spec_A_complex.npy"), run["spec_A"])
        np.save(os.path.join(d, "spec_B_complex.npy"), run["spec_B"])

    with open(os.path.join(cfg_dir, "transfer_functions.json"), "w") as f:
        json.dump(measurements, f, indent=2)
    with open(os.path.join(cfg_dir, "meta.json"), "w") as f:
        json.dump({
            "shape": SHAPE, "topology": "aperture",
            "aperture_cells": APERTURE_CELLS,
            "f_drive_hz": float(F_DRIVE), "decoh": DECOH,
            "n_steps": n_steps, "sample_every": SAMPLE_EVERY,
            "absorber_omega_0_hz": float(ABSORBER_OMEGA_0_HZ),
            "absorber_omega_p_hz": float(ABSORBER_OMEGA_P_HZ),
            "absorber_gamma_hz": float(ABSORBER_GAMMA_HZ),
            "absorber_fill_fraction": float(ABSORBER_FILL_FRACTION),
            "absorber_in_A": cfg["absorber_in_A"],
            "absorber_in_B": cfg["absorber_in_B"],
            "git_pinned": "test_jj_cl_2_absorber_asymmetry.py 2026-05-15",
        }, f, indent=2)

    if verbose:
        print(f"  S_AB = {S_AB:.4e}, S_BA = {S_BA:.4e}")
        print(f"  reciprocity_delta = {reciprocity_delta:.4f} "
              f"(Onsager → ~0; >0.1 = candidate violation)")

    return measurements


def run_smoke():
    print("=" * 60)
    print("JJ-CL-2 SMOKE TEST (C1 symmetric no absorber, A-direction only, 400 steps)")
    print("=" * 60)
    sim_result = run_direction(False, False, "A", n_steps=400, verbose=True)
    print(f"  smoke direction A complete: max|spec_B| at fdrive idx ~ "
          f"{np.max(np.abs(sim_result['spec_B'])):.3e}")
    print("SMOKE COMPLETE")


def run_full(workers: int = 1):
    print("=" * 60)
    print("JJ-CL-2 ABSORBER-ASYMMETRY (4 configs × 2 directions = 8 sims)")
    print(f"Lorentz absorber: omega_0/2pi = {ABSORBER_OMEGA_0_HZ/(2*np.pi):.3e} Hz, "
          f"Q = {ABSORBER_OMEGA_0_HZ/ABSORBER_GAMMA_HZ:.0f}")
    print("=" * 60)

    if workers > 1:
        print(f"  (workers={workers} ignored; configs run sequentially)")

    results = {}
    for cfg_name in CONFIGS.keys():
        results[cfg_name] = run_config(cfg_name, n_steps=N_STEPS, verbose=True)

    print()
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"{'config':<32}{'S_AB':<14}{'S_BA':<14}{'recip_delta':<14}")
    for cn, m in results.items():
        print(f"{cn:<32}{m['S_AB']:<14.4e}{m['S_BA']:<14.4e}{m['reciprocity_delta']:<14.4f}")

    summary_path = os.path.join(OUT_DIR, "summary.json")
    with open(summary_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSummary saved -> {summary_path}")

    print()
    print("Onsager-reciprocity falsification check:")
    for cn, m in results.items():
        verdict = "OK (Onsager holds)" if m['reciprocity_delta'] < 0.05 else (
            "MARGINAL" if m['reciprocity_delta'] < 0.10 else
            "CANDIDATE VIOLATION (verify; could be artifact OR completion-latch signature)")
        print(f"  {cn}: delta = {m['reciprocity_delta']:.4f} → {verdict}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--workers", type=int, default=1)
    args = ap.parse_args()
    if args.smoke:
        run_smoke()
    else:
        run_full(workers=args.workers)
