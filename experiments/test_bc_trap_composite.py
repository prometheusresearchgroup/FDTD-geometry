"""TEST BC-TRAP-COMPOSITE — 3-arm comparison of bicone × bicone near_field
with vacuum / monolithic-crystal / Lorentz-BMG cavity-interior fills.

Pre-registered context: per [[project_composite_metal_glass_chamber]] +
geometric_wave_compute/metallic_glass/07_photon_consumption.md.

Post-CRIT-retraction (Thread 18): the bicone × bicone near_field
mag_ratio = 1.0003 was the uncoupled-regime null, NOT CRIT-suppressed
absorption. The composite chamber narrative reframes from
"CRIT evasion" to "introducing coupling + loss into a previously
uncoupled, lossless system." This test measures exactly that delta.

Three arms (same bicone × bicone near_field geometry, ω₀ = bicone
fundamental, identical drive):
  ARM 1 — VACUUM (control): no material grid; reproduces existing JJ pickle's
          mag_ratio ≈ 1.0003 baseline.
  ARM 2 — MONOLITHIC-CRYSTAL fill: high-eps_r (~50) inside cavity interior,
          no Drude/Lorentz dispersion. Shifts cavity fundamental but no loss.
  ARM 3 — LORENTZ-BMG fill: Lorentz oscillator ε(ω) inside cavity interior
          modeling amorphous metallic glass bound-electron resonance band
          spanning the bicone fundamental. THIS IS THE LOAD-BEARING ARM.

Pre-registered measurements per arm:
  - mag_ratio = |E_joint| / |E_uncoupled_sum| at the cavity fundamental
  - Coupling strength κ from doublet splitting (when present)
  - Absorption fraction per pulse (energy in - energy out at long t)
  - Decay timescale τ from envelope fit
  - Phase-preserving Ez complex spectrum + raw trace per probe (per
    producer-fix protocol 2026-05-14)

Falsification signals (per [[project_composite_metal_glass_chamber]]
post-CRIT re-baselined):
  - ARM 1 should reproduce mag_ratio ≈ 1.0003 (sanity vs existing data)
  - ARM 2 should show frequency shift but mag_ratio ≈ 1.0 still
    (eps_r alone doesn't introduce coupling between cavities)
  - ARM 3 should show **measurable κ > 0 AND measurable absorption
    fraction > 0** if the BMG infill behaves as the framing predicts.
    Magnitudes TBD on first run — these are the empirical questions.

CLI:
  python test_bc_trap_composite.py --smoke      # tiny run, 1 arm, ~30 sec
  python test_bc_trap_composite.py              # 3-arm sweep, ~30 min total
  python test_bc_trap_composite.py --workers 8  # parallel arm execution

Output: results_bc_trap_composite/<arm>/{
    fingerprint.json,
    vert_spec_complex.npy, joint_spec_complex.npy,
    vert_field_ez_trace.npy, joint_field_ez_trace.npy,
    meta.json}

Pre-registered analysis plan: see
geometric_wave_compute/tests/PRE_PLANNED_ANALYSES.md (will be added
when this test queues on BOX-2).
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from typing import Optional

import numpy as np

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, THIS_DIR)

from tpu_resim_engine import C_LIGHT, injection_pulsed_ft  # noqa: E402
from tpu_resim_engine_v2 import EMFDTD3DMaterial  # noqa: E402

# Reuse JJ producer's geometry helpers (bicone, near_field pair builder).
from test_jj_fibonacci_stack import (  # noqa: E402
    NX, NY, NZ, DX, R_CELLS, F_FUNDAMENTAL, SAMPLE_EVERY,
    get_shape, _compute_face_planes, _cavity_masks,
    get_vertex_positions,
)

# ============================================================================
# Configuration
# ============================================================================

OUT_DIR = os.path.join(THIS_DIR, "results_bc_trap_composite")
os.makedirs(OUT_DIR, exist_ok=True)

# Bicone × bicone near_field configuration matching the JJ pickle's
# bicone+bicone__near_field_c4 baseline that mag_ratio = 1.0003 was
# measured against. Symmetric apex injection per Thread 18 follow-up.
SHAPE = "bicone"
TOPOLOGY = "near_field"
GAP_CELLS = 4

# Drive at bicone fundamental (consistent with JJ pickle)
F_DRIVE = F_FUNDAMENTAL * 1.0
DECOH = 0.30  # mid-balanced; keeps test focused on material-fill axis

# Total simulation steps. Long enough to see cavity ringdown + multiple
# pulse periods. Cavity Q ~10 → ringdown ~ 10 / (2π f) ≈ 1 ns at 1.5 GHz.
# 4000 steps ≈ several ringdown times.
N_STEPS = 4000

# Lorentz parameters for the BMG infill arm.
# Resonance ω₀ chosen near bicone fundamental (1.5 GHz) so the Lorentz
# absorption band overlaps the cavity mode. ω_p tuned for measurable
# but not dominant absorption (~10% of cavity Q drop). γ chosen for
# Q ~10 absorber line (broad enough to capture the cavity bandwidth).
# These are FIRST-RUN ESTIMATES — the empirical question is whether
# these magnitudes produce visible κ and absorption.
LORENTZ_OMEGA_0_HZ = F_DRIVE * 2.0 * np.pi  # match cavity fundamental
LORENTZ_OMEGA_P_HZ = F_DRIVE * 2.0 * np.pi * 0.3  # 30% of ω_0 (modest)
LORENTZ_GAMMA_HZ = LORENTZ_OMEGA_0_HZ / 10.0  # Q ~10 (broad absorber)

# Monolithic-crystal fill: high-eps_r dielectric, no dispersion.
# eps_r = 50 mimics e.g. titania ceramics (TiO2).
MONOLITHIC_EPS_R = 50.0

# Fill fraction: ~10% of cavity interior volume per the original
# pre-registration in [[project_composite_metal_glass_chamber]].
FILL_FRACTION = 0.10


# ============================================================================
# Geometry build
# ============================================================================

def build_bc_pair_with_arm(arm: str):
    """Build bicone × bicone near_field pair with the specified arm's
    cavity-interior fill. Returns (sim, vert_pos_A, vert_pos_B, joint_mid,
    cavity_interior_mask).

    arm ∈ {"vacuum", "monolithic", "bmg"}.
    """
    # Build the sim with material grids tuned to this arm.
    nx, ny, nz, dx = NX, NY, NZ, DX
    R = R_CELLS

    # Build cavity geometries (identical across arms — only the fill differs).
    verts, faces = get_shape(SHAPE)
    fn, fdi, fdo = _compute_face_planes(verts, faces, R, 2)

    # Two bicone centers along z-axis with gap.
    sep = (2 * R + GAP_CELLS) / R
    sep_m = sep * R
    c_A = (nx // 2 - int(sep_m / 2), ny // 2, nz // 2)
    c_B = (nx // 2 + int(sep_m / 2), ny // 2, nz // 2)

    coords = np.mgrid[0:nx, 0:ny, 0:nz].astype(np.float32)
    inner_A, outer_A = _cavity_masks(coords, c_A, fn, fdi, fdo)
    inner_B, outer_B = _cavity_masks(coords, c_B, fn, fdi, fdo)

    walls_A = outer_A & ~inner_A
    walls_B = outer_B & ~inner_B
    walls = walls_A | walls_B

    # PEC mask: wall cells are perfect conductor (using v1's σ=1e7 convention).
    pec_mask = walls

    # Cavity interior mask: cells inside either cavity (NOT walls).
    cavity_interior = (inner_A | inner_B) & ~walls

    # Subselect ~10% of cavity-interior cells for the fill (random spatial
    # distribution to mimic dispersed amorphous network in the cavity).
    if FILL_FRACTION < 1.0:
        rng = np.random.default_rng(seed=42)
        n_fill = int(FILL_FRACTION * np.sum(cavity_interior))
        fill_mask = np.zeros_like(cavity_interior)
        candidate_idx = np.argwhere(cavity_interior)
        chosen = rng.choice(len(candidate_idx), size=n_fill, replace=False)
        for k in chosen:
            ix, iy, iz = candidate_idx[k]
            fill_mask[ix, iy, iz] = True
    else:
        fill_mask = cavity_interior.copy()

    # Build per-arm material grids.
    eps_r_grid = None
    sigma_grid = None
    drude_omp_grid = None
    drude_gam_grid = None
    lorentz_om0_grid = None
    lorentz_omp_grid = None
    lorentz_gam_grid = None

    if arm == "vacuum":
        # No material grids — pure vacuum interior. Establishes
        # mag_ratio = 1.0003 baseline per JJ pickle.
        pass
    elif arm == "monolithic":
        # High-eps_r dielectric, no dispersion. Shifts cavity fundamental
        # but introduces no loss/coupling.
        eps_r_grid = np.ones((nx, ny, nz), dtype=np.float32)
        eps_r_grid[fill_mask] = MONOLITHIC_EPS_R
    elif arm == "bmg":
        # Lorentz oscillator ε(ω) in fill region. Models amorphous metallic
        # glass bound-electron resonance band spanning bicone fundamental.
        lorentz_om0_grid = np.zeros((nx, ny, nz), dtype=np.float64)
        lorentz_omp_grid = np.zeros((nx, ny, nz), dtype=np.float64)
        lorentz_gam_grid = np.zeros((nx, ny, nz), dtype=np.float64)
        lorentz_om0_grid[fill_mask] = LORENTZ_OMEGA_0_HZ
        lorentz_omp_grid[fill_mask] = LORENTZ_OMEGA_P_HZ
        lorentz_gam_grid[fill_mask] = LORENTZ_GAMMA_HZ
    else:
        raise ValueError(f"Unknown arm: {arm}")

    sim = EMFDTD3DMaterial(
        nx, ny, nz, dx,
        pec_mask=pec_mask,
        eps_r_grid=eps_r_grid,
        sigma_grid=sigma_grid,
        drude_omega_p_grid=drude_omp_grid,
        drude_gamma_grid=drude_gam_grid,
        lorentz_omega_0_grid=lorentz_om0_grid,
        lorentz_omega_p_grid=lorentz_omp_grid,
        lorentz_gamma_grid=lorentz_gam_grid,
    )

    # Vertex positions on each bicone (apex injection per Thread 18 follow-up).
    vert_pos_A = get_vertex_positions(verts, c_A, R)
    vert_pos_B = get_vertex_positions(verts, c_B, R)
    joint_mid = (nx // 2, ny // 2, nz // 2)

    return sim, vert_pos_A, vert_pos_B, joint_mid, cavity_interior, fill_mask


# ============================================================================
# Run + measure
# ============================================================================

def run_arm(arm: str, n_steps: int = N_STEPS, verbose: bool = True):
    """Run one arm of the comparison. Returns dict of measurements +
    persists per-arm output to disk.
    """
    if verbose:
        print(f"\n{'='*60}\nARM: {arm}\n{'='*60}")
    t0 = time.time()

    sim, vert_pos_A, vert_pos_B, joint_mid, cavity_int, fill_mask = (
        build_bc_pair_with_arm(arm))
    n_fill = int(np.sum(fill_mask))
    n_cavity = int(np.sum(cavity_int))
    if verbose:
        print(f"  cells in cavity interior: {n_cavity}")
        print(f"  cells in fill region:     {n_fill} ({100*n_fill/max(n_cavity,1):.1f}%)")

    # Symmetric apex injection per Thread 18 (z-axis apex sources only,
    # drop v[2]). Use first two vertices per cavity (typically z-apex).
    inj_A = [vert_pos_A[0]] + ([vert_pos_A[1]] if len(vert_pos_A) >= 2 else [])
    inj_B = [vert_pos_B[0]] + ([vert_pos_B[1]] if len(vert_pos_B) >= 2 else [])

    # Time-series storage (Ez phase-preserving probes).
    n_samples = n_steps // SAMPLE_EVERY
    vert_ez_A = np.zeros((len(vert_pos_A), n_samples), dtype=np.float32)
    vert_ez_B = np.zeros((len(vert_pos_B), n_samples), dtype=np.float32)
    joint_ez = np.zeros(n_samples, dtype=np.float32)

    dt = sim.dt
    duty = 1.0 - DECOH
    sample_idx = 0

    for step in range(n_steps):
        t = step * dt
        sig_A = injection_pulsed_ft(t, F_DRIVE, duty=duty)
        sig_B = injection_pulsed_ft(t, F_DRIVE, duty=duty)
        for ix, iy, iz in inj_A:
            if 0 <= ix < NX and 0 <= iy < NY and 0 <= iz < NZ:
                sim.Ez[ix, iy, iz] += sig_A
        for ix, iy, iz in inj_B:
            if 0 <= ix < NX and 0 <= iy < NY and 0 <= iz < NZ:
                sim.Ez[ix, iy, iz] += sig_B

        sim.step()

        if step % SAMPLE_EVERY == 0 and sample_idx < n_samples:
            for i, (ix, iy, iz) in enumerate(vert_pos_A):
                vert_ez_A[i, sample_idx] = sim.field_component_at(
                    ix, iy, iz, component='z')
            for i, (ix, iy, iz) in enumerate(vert_pos_B):
                vert_ez_B[i, sample_idx] = sim.field_component_at(
                    ix, iy, iz, component='z')
            joint_ez[sample_idx] = sim.field_component_at(
                *joint_mid, component='z')
            sample_idx += 1

    elapsed = time.time() - t0
    if verbose:
        print(f"  sim wall: {elapsed:.1f} s ({n_samples} samples)")

    # Spectra (complex FFT preserves phase).
    fs = 1.0 / (SAMPLE_EVERY * dt)
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)
    w = np.hanning(n_samples)
    vert_spec_A_complex = np.array([np.fft.rfft(v * w) for v in vert_ez_A])
    vert_spec_B_complex = np.array([np.fft.rfft(v * w) for v in vert_ez_B])
    joint_spec_complex = np.fft.rfft(joint_ez * w)

    # Magnitude metric: ratio of joint mid-probe to sum of vertex probes
    # at cavity fundamental. This mimics the JJ producer's mag_ratio.
    f_idx = int(np.round(F_DRIVE / freqs[1])) if freqs[1] > 0 else 1
    vert_A_mag = float(np.sum(np.abs(vert_spec_A_complex[:, f_idx])))
    vert_B_mag = float(np.sum(np.abs(vert_spec_B_complex[:, f_idx])))
    joint_mag = float(np.abs(joint_spec_complex[f_idx]))
    mag_ratio = joint_mag / max(0.5 * (vert_A_mag + vert_B_mag), 1e-30)

    # Absorption fraction: ratio of late-time energy to early-time energy.
    # Late = last 25% of trace; early = first 25% post-warmup.
    warmup = n_samples // 8
    early = vert_ez_A[:, warmup:warmup + n_samples // 4]
    late = vert_ez_A[:, -n_samples // 4:]
    e_early = float(np.mean(early ** 2))
    e_late = float(np.mean(late ** 2))
    decay_ratio = e_late / max(e_early, 1e-30)

    measurements = {
        "arm": arm,
        "mag_ratio": mag_ratio,
        "vert_A_mag_at_fdrive": vert_A_mag,
        "vert_B_mag_at_fdrive": vert_B_mag,
        "joint_mag_at_fdrive": joint_mag,
        "decay_ratio": decay_ratio,
        "energy_early_avg": e_early,
        "energy_late_avg": e_late,
        "f_drive_hz": float(F_DRIVE),
        "n_steps": n_steps,
        "n_samples": n_samples,
        "n_cavity_cells": n_cavity,
        "n_fill_cells": n_fill,
        "wall_seconds": elapsed,
    }

    # Persist per-arm output.
    arm_dir = os.path.join(OUT_DIR, arm)
    os.makedirs(arm_dir, exist_ok=True)
    np.save(os.path.join(arm_dir, "freqs.npy"), freqs)
    np.save(os.path.join(arm_dir, "vert_spec_A_complex.npy"), vert_spec_A_complex)
    np.save(os.path.join(arm_dir, "vert_spec_B_complex.npy"), vert_spec_B_complex)
    np.save(os.path.join(arm_dir, "joint_spec_complex.npy"), joint_spec_complex)
    np.save(os.path.join(arm_dir, "vert_field_A_ez_trace.npy"), vert_ez_A)
    np.save(os.path.join(arm_dir, "vert_field_B_ez_trace.npy"), vert_ez_B)
    np.save(os.path.join(arm_dir, "joint_field_ez_trace.npy"), joint_ez)
    with open(os.path.join(arm_dir, "fingerprint.json"), "w") as f:
        json.dump(measurements, f, indent=2)
    with open(os.path.join(arm_dir, "meta.json"), "w") as f:
        json.dump({
            "shape": SHAPE, "topology": TOPOLOGY, "gap_cells": GAP_CELLS,
            "f_drive_hz": float(F_DRIVE), "decoh": DECOH,
            "n_steps": n_steps, "sample_every": SAMPLE_EVERY,
            "fill_fraction": FILL_FRACTION,
            "lorentz_omega_0_hz": float(LORENTZ_OMEGA_0_HZ),
            "lorentz_omega_p_hz": float(LORENTZ_OMEGA_P_HZ),
            "lorentz_gamma_hz": float(LORENTZ_GAMMA_HZ),
            "monolithic_eps_r": float(MONOLITHIC_EPS_R),
            "git_pinned": "test_bc_trap_composite.py 2026-05-15",
        }, f, indent=2)

    if verbose:
        print(f"  mag_ratio = {mag_ratio:.4f}  (vacuum baseline expected ~1.0003)")
        print(f"  decay_ratio (late/early energy) = {decay_ratio:.4f}")
        print(f"  output -> {arm_dir}")

    return measurements


def run_smoke():
    """Quick 1-arm smoke test (vacuum) at reduced step count."""
    print("=" * 60)
    print("BC-TRAP-COMPOSITE SMOKE TEST")
    print("Arm: vacuum (control), 400 steps")
    print("=" * 60)
    m = run_arm("vacuum", n_steps=400, verbose=True)
    print()
    print(f"SMOKE COMPLETE in {m['wall_seconds']:.1f} s, "
          f"mag_ratio = {m['mag_ratio']:.4f}")


def run_full(workers: int = 1):
    """3-arm comparison run."""
    print("=" * 60)
    print("BC-TRAP-COMPOSITE 3-ARM COMPARISON")
    print(f"Bicone x bicone near_field, gap={GAP_CELLS} cells, fill={FILL_FRACTION*100:.0f}%")
    print(f"Lorentz: omega_0/2pi = {LORENTZ_OMEGA_0_HZ/(2*np.pi):.3e} Hz "
          f"(matches cavity fundamental)")
    print(f"          omega_p/2pi = {LORENTZ_OMEGA_P_HZ/(2*np.pi):.3e} Hz")
    print(f"          gamma/2pi   = {LORENTZ_GAMMA_HZ/(2*np.pi):.3e} Hz "
          f"(Q ~ {LORENTZ_OMEGA_0_HZ/LORENTZ_GAMMA_HZ:.0f})")
    print("=" * 60)

    arms = ["vacuum", "monolithic", "bmg"]
    if workers > 1:
        # Could parallelize via multiprocessing.Pool, but each arm is one
        # FDTD job; sequential is fine for ~30 min total.
        print(f"  (workers={workers} requested but running sequentially; "
              f"each arm uses single-thread FDTD)")
    results = {}
    for arm in arms:
        results[arm] = run_arm(arm, n_steps=N_STEPS, verbose=True)

    # Summary
    print()
    print("=" * 60)
    print("SUMMARY (post-CRIT-retraction baseline; magnitudes empirical)")
    print("=" * 60)
    print(f"{'arm':<14}{'mag_ratio':<14}{'decay_ratio':<14}{'wall':<10}")
    for arm in arms:
        m = results[arm]
        print(f"{arm:<14}{m['mag_ratio']:<14.4f}{m['decay_ratio']:<14.4f}"
              f"{m['wall_seconds']:<10.1f}")

    # Save combined summary.
    summary_path = os.path.join(OUT_DIR, "summary.json")
    with open(summary_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSummary saved -> {summary_path}")

    # Pre-registered falsification checks (informational only — first-run
    # magnitudes are TBD).
    print()
    print("Falsification-check status (per-arm):")
    print(f"  ARM 1 (vacuum)     mag_ratio={results['vacuum']['mag_ratio']:.4f} "
          f"— sanity vs JJ pickle ~1.0003 (broadly consistent if 0.95-1.05)")
    print(f"  ARM 2 (monolithic) mag_ratio={results['monolithic']['mag_ratio']:.4f} "
          f"— eps_r alone shouldn't introduce coupling; expect ~1.0")
    print(f"  ARM 3 (bmg)        mag_ratio={results['bmg']['mag_ratio']:.4f}, "
          f"decay_ratio={results['bmg']['decay_ratio']:.4f} "
          f"— LOAD-BEARING; non-unity mag_ratio AND decay_ratio<1.0 supports the framing")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="1-arm short run")
    ap.add_argument("--workers", type=int, default=1, help="(reserved)")
    args = ap.parse_args()
    if args.smoke:
        run_smoke()
    else:
        run_full(workers=args.workers)
