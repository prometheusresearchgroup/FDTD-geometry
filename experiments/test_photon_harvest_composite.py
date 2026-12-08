"""TEST PHOTON HARVEST — single-cavity {7}-prism Ti + Pd-Ni-P amorphous foam
at 29% porosity, 3-arm comparison.

Pre-registered context: per geometric_wave_compute/metallic_glass/06_photon_harvest.md
+ [[project_composite_metal_glass_chamber]] §"Cross-application load-bearing 2".

Architecture: {7}-fold prism (Ti frame analog, here PEC walls) + Pd₄₀Ni₄₀P₂₀
amorphous foam at 29% porosity. The 29% number is not arbitrary — matches
the spiral bulge floor per [[project_spiral_bulge_floor_derivation]].

Three arms (single prism_7fold cavity, broadband incoming pulse):
  ARM 1 — VACUUM (control): no fill; baseline concentration via {7}-FRUSTRATE
          envelope lock per [[project_seven_fold_spectral_lock_jj]].
  ARM 2 — MONOLITHIC-DIELECTRIC fill: high-eps_r (~30) at 29% volume; tests
          whether geometry alone preserves the {7}-fold lock.
  ARM 3 — LORENTZ-Pd-Ni-P fill: Lorentz oscillator ε(ω) at 29% volume,
          ω_0 set near {7}-fold cavity fundamental for resonant absorption.
          THIS IS THE LOAD-BEARING ARM for the photon-harvest claim.

Pre-registered measurements per arm (per 06_photon_harvest.md):
  - Concentration factor: peak field magnitude at center / incident pulse amplitude
  - Q factor: cavity fundamental peak / FWHM
  - {7}-fold envelope preservation: 7-vertex spectral peak alignment metric
    (the same uniformity-error metric HPC-039 uses)
  - Absorption fraction = 1 - (energy in cavity at long-t / energy injected)
  - Phase-preserving Ez complex spectrum + raw trace

Falsification signal (per 06_photon_harvest.md):
  - ARM 3 should show ≥2× absorption with <50% Q drop and {7}-FRUSTRATE
    preserved (uniformity error stays small, e.g. <10%) vs ARM 1.
  - If ARM 3 shows EITHER >50% Q drop OR uniformity-error explosion OR
    <2× absorption increase → harvest narrative fails on this composition.

Biological precedent: FMO + lipid membrane (rigid 7-chromophore cage in
amorphous lipid membrane). Per L6 finding 26 + 19-doc.

CLI:
  python test_photon_harvest_composite.py --smoke
  python test_photon_harvest_composite.py
  python test_photon_harvest_composite.py --workers 8

Output: results_photon_harvest/<arm>/{
    fingerprint.json,
    vert_spec_complex.npy, joint_spec_complex.npy,
    vert_field_ez_trace.npy, joint_field_ez_trace.npy,
    meta.json}

Pre-registered analysis plan: see PRE_PLANNED_ANALYSES.md §T-B2-8 (added
when this test queues on BOX-2 wave-2).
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

# ============================================================================
# Configuration
# ============================================================================

OUT_DIR = os.path.join(THIS_DIR, "results_photon_harvest")
os.makedirs(OUT_DIR, exist_ok=True)

SHAPE = "prism_7fold"
N_STEPS = 4000

# Drive at the {7}-fold cavity fundamental.
F_DRIVE = F_FUNDAMENTAL * 1.0
DECOH = 0.30  # mid-balanced

# Fill fraction: 29% per the spiral bulge floor derivation.
FILL_FRACTION = 0.29

# Lorentz parameters for the Pd-Ni-P amorphous foam arm.
# ω_0 set at the cavity fundamental — designed to absorb ON resonance.
# ω_p tuned for ~30% absorption depth (load-bearing parameter; first-run estimate).
# γ chosen for Q ~5 (broad enough to cover the cavity FWHM).
LORENTZ_OMEGA_0_HZ = F_DRIVE * 2.0 * np.pi
LORENTZ_OMEGA_P_HZ = F_DRIVE * 2.0 * np.pi * 0.4  # 40% of ω_0 (stronger than BC-Trap)
LORENTZ_GAMMA_HZ = LORENTZ_OMEGA_0_HZ / 5.0  # Q ~5 (broader absorber)

# Monolithic-dielectric fill: titania-like.
MONOLITHIC_EPS_R = 30.0


# ============================================================================
# Geometry
# ============================================================================

def build_single_cavity_with_arm(arm: str):
    """Build single prism_7fold cavity with the specified arm's fill.
    Returns (sim, vert_pos, center, fill_mask).

    arm ∈ {"vacuum", "monolithic", "bmg"}.
    """
    nx, ny, nz, dx = NX, NY, NZ, DX
    R = R_CELLS

    verts, faces = get_shape(SHAPE)
    fn, fdi, fdo = _compute_face_planes(verts, faces, R, 2)

    center = (nx // 2, ny // 2, nz // 2)

    coords = np.mgrid[0:nx, 0:ny, 0:nz].astype(np.float32)
    inner, outer = _cavity_masks(coords, center, fn, fdi, fdo)
    walls = outer & ~inner
    pec_mask = walls

    cavity_interior = inner & ~walls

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

    eps_r_grid = None
    lorentz_om0 = None
    lorentz_omp = None
    lorentz_gam = None

    if arm == "vacuum":
        pass
    elif arm == "monolithic":
        eps_r_grid = np.ones((nx, ny, nz), dtype=np.float32)
        eps_r_grid[fill_mask] = MONOLITHIC_EPS_R
    elif arm == "bmg":
        lorentz_om0 = np.zeros((nx, ny, nz), dtype=np.float64)
        lorentz_omp = np.zeros((nx, ny, nz), dtype=np.float64)
        lorentz_gam = np.zeros((nx, ny, nz), dtype=np.float64)
        lorentz_om0[fill_mask] = LORENTZ_OMEGA_0_HZ
        lorentz_omp[fill_mask] = LORENTZ_OMEGA_P_HZ
        lorentz_gam[fill_mask] = LORENTZ_GAMMA_HZ
    else:
        raise ValueError(f"Unknown arm: {arm}")

    sim = EMFDTD3DMaterial(
        nx, ny, nz, dx,
        pec_mask=pec_mask,
        eps_r_grid=eps_r_grid,
        lorentz_omega_0_grid=lorentz_om0,
        lorentz_omega_p_grid=lorentz_omp,
        lorentz_gamma_grid=lorentz_gam,
    )

    vert_pos = get_vertex_positions(verts, center, R)

    return sim, vert_pos, center, cavity_interior, fill_mask


# ============================================================================
# Run + measure
# ============================================================================

def run_arm(arm: str, n_steps: int = N_STEPS, verbose: bool = True):
    if verbose:
        print(f"\n{'='*60}\nARM: {arm}\n{'='*60}")
    t0 = time.time()

    sim, vert_pos, center, cavity_int, fill_mask = build_single_cavity_with_arm(arm)
    n_fill = int(np.sum(fill_mask))
    n_cavity = int(np.sum(cavity_int))
    if verbose:
        print(f"  cells in cavity interior: {n_cavity}")
        print(f"  cells in fill region:     {n_fill} ({100*n_fill/max(n_cavity,1):.1f}%)")

    # Drive at vertex 0 (apex) — broadband resonant excitation.
    inj = vert_pos[0]

    n_samples = n_steps // SAMPLE_EVERY
    vert_ez = np.zeros((len(vert_pos), n_samples), dtype=np.float32)
    center_ez = np.zeros(n_samples, dtype=np.float32)

    dt = sim.dt
    duty = 1.0 - DECOH
    sample_idx = 0
    drive_amp = 0.01

    for step in range(n_steps):
        t = step * dt
        sig = injection_pulsed_ft(t, F_DRIVE, duty=duty) * drive_amp
        ix, iy, iz = inj
        if 0 <= ix < NX and 0 <= iy < NY and 0 <= iz < NZ:
            sim.Ez[ix, iy, iz] += sig
        sim.step()
        if step % SAMPLE_EVERY == 0 and sample_idx < n_samples:
            for i, (vx, vy, vz) in enumerate(vert_pos):
                vert_ez[i, sample_idx] = sim.field_component_at(vx, vy, vz, component='z')
            center_ez[sample_idx] = sim.field_component_at(*center, component='z')
            sample_idx += 1

    elapsed = time.time() - t0
    if verbose:
        print(f"  sim wall: {elapsed:.1f} s ({n_samples} samples)")

    # Spectra (complex, phase-preserving)
    fs = 1.0 / (SAMPLE_EVERY * dt)
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)
    w = np.hanning(n_samples)
    vert_spec_complex = np.array([np.fft.rfft(v * w) for v in vert_ez])
    center_spec_complex = np.fft.rfft(center_ez * w)

    # Concentration factor: peak |E_center| / drive amplitude.
    concentration = float(np.max(np.abs(center_ez))) / max(drive_amp, 1e-30)

    # Q factor at cavity fundamental from center spectrum.
    f_idx = int(np.round(F_DRIVE / freqs[1])) if freqs[1] > 0 else 1
    spec_mag = np.abs(center_spec_complex)
    if f_idx < len(spec_mag) - 5:
        peak_val = spec_mag[f_idx]
        # FWHM estimate: walk outward from peak until magnitude < peak/sqrt(2).
        half_max = peak_val / np.sqrt(2.0)
        i_lo = f_idx
        while i_lo > 0 and spec_mag[i_lo] > half_max:
            i_lo -= 1
        i_hi = f_idx
        while i_hi < len(spec_mag) - 1 and spec_mag[i_hi] > half_max:
            i_hi += 1
        fwhm_hz = freqs[i_hi] - freqs[i_lo] if i_hi > i_lo else freqs[1]
        Q_factor = float(F_DRIVE / max(fwhm_hz, freqs[1]))
    else:
        Q_factor = 0.0

    # {7}-fold uniformity error: standard deviation of |vert_spec[i, f_drive]|
    # across the 7 vertex probes / mean. Smaller = better {7}-fold lock.
    n_verts = len(vert_pos)
    if n_verts >= 7 and f_idx < vert_spec_complex.shape[1]:
        vert_amps_at_drive = np.abs(vert_spec_complex[:, f_idx])
        if np.mean(vert_amps_at_drive) > 0:
            uniformity_error = float(
                np.std(vert_amps_at_drive) / np.mean(vert_amps_at_drive))
        else:
            uniformity_error = 1.0
    else:
        uniformity_error = float('nan')

    # Absorption fraction: 1 - (late energy / early energy).
    warmup = n_samples // 8
    early = vert_ez[:, warmup:warmup + n_samples // 4]
    late = vert_ez[:, -n_samples // 4:]
    e_early = float(np.mean(early ** 2))
    e_late = float(np.mean(late ** 2))
    decay_ratio = e_late / max(e_early, 1e-30)
    absorption_fraction = max(0.0, 1.0 - decay_ratio)

    measurements = {
        "arm": arm,
        "concentration_factor": concentration,
        "Q_factor": Q_factor,
        "uniformity_error_7fold": uniformity_error,
        "absorption_fraction": absorption_fraction,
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

    arm_dir = os.path.join(OUT_DIR, arm)
    os.makedirs(arm_dir, exist_ok=True)
    np.save(os.path.join(arm_dir, "freqs.npy"), freqs)
    np.save(os.path.join(arm_dir, "vert_spec_complex.npy"), vert_spec_complex)
    np.save(os.path.join(arm_dir, "center_spec_complex.npy"), center_spec_complex)
    np.save(os.path.join(arm_dir, "vert_field_ez_trace.npy"), vert_ez)
    np.save(os.path.join(arm_dir, "center_field_ez_trace.npy"), center_ez)
    with open(os.path.join(arm_dir, "fingerprint.json"), "w") as f:
        json.dump(measurements, f, indent=2)
    with open(os.path.join(arm_dir, "meta.json"), "w") as f:
        json.dump({
            "shape": SHAPE, "f_drive_hz": float(F_DRIVE), "decoh": DECOH,
            "n_steps": n_steps, "sample_every": SAMPLE_EVERY,
            "fill_fraction": FILL_FRACTION,
            "lorentz_omega_0_hz": float(LORENTZ_OMEGA_0_HZ),
            "lorentz_omega_p_hz": float(LORENTZ_OMEGA_P_HZ),
            "lorentz_gamma_hz": float(LORENTZ_GAMMA_HZ),
            "monolithic_eps_r": float(MONOLITHIC_EPS_R),
            "git_pinned": "test_photon_harvest_composite.py 2026-05-15",
        }, f, indent=2)

    if verbose:
        print(f"  concentration  = {concentration:.2f}x")
        print(f"  Q factor       = {Q_factor:.1f}")
        print(f"  7-fold uniform err = {uniformity_error:.4f} (smaller=better lock)")
        print(f"  absorption frac    = {absorption_fraction:.4f}")
        print(f"  output -> {arm_dir}")

    return measurements


def run_smoke():
    print("=" * 60)
    print("PHOTON-HARVEST SMOKE TEST (vacuum only, 400 steps)")
    print("=" * 60)
    m = run_arm("vacuum", n_steps=400, verbose=True)
    print(f"\nSMOKE COMPLETE in {m['wall_seconds']:.1f} s")


def run_full(workers: int = 1):
    print("=" * 60)
    print("PHOTON-HARVEST 3-ARM COMPARISON")
    print(f"{SHAPE} cavity, {FILL_FRACTION*100:.0f}% fill")
    print(f"Lorentz: omega_0/2pi = {LORENTZ_OMEGA_0_HZ/(2*np.pi):.3e} Hz "
          f"(at cavity fundamental)")
    print(f"          Q (absorber) ~ {LORENTZ_OMEGA_0_HZ/LORENTZ_GAMMA_HZ:.0f}")
    print("=" * 60)

    arms = ["vacuum", "monolithic", "bmg"]
    if workers > 1:
        print(f"  (workers={workers} ignored; arms run sequentially)")
    results = {}
    for arm in arms:
        results[arm] = run_arm(arm, n_steps=N_STEPS, verbose=True)

    print()
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"{'arm':<14}{'conc':<10}{'Q':<10}{'7-fold err':<14}{'absorbed':<12}{'wall':<10}")
    for arm in arms:
        m = results[arm]
        print(f"{arm:<14}{m['concentration_factor']:<10.2f}{m['Q_factor']:<10.1f}"
              f"{m['uniformity_error_7fold']:<14.4f}"
              f"{m['absorption_fraction']:<12.4f}{m['wall_seconds']:<10.1f}")

    summary_path = os.path.join(OUT_DIR, "summary.json")
    with open(summary_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSummary saved -> {summary_path}")

    print()
    print("Falsification-check status:")
    v, m, b = results["vacuum"], results["monolithic"], results["bmg"]
    abs_ratio = b['absorption_fraction'] / max(v['absorption_fraction'], 1e-6)
    Q_drop = (v['Q_factor'] - b['Q_factor']) / max(v['Q_factor'], 1e-6)
    print(f"  ARM 3 (bmg) absorption ratio vs vacuum = {abs_ratio:.2f}x "
          f"(target ≥2x for harvest narrative survival)")
    print(f"  ARM 3 Q drop vs vacuum = {Q_drop*100:.1f}% "
          f"(target <50% for harvest narrative survival)")
    print(f"  ARM 3 7-fold uniformity error = {b['uniformity_error_7fold']:.4f} "
          f"(target stays <{2*v['uniformity_error_7fold']:.4f} = 2x vacuum baseline)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--workers", type=int, default=1)
    args = ap.parse_args()
    if args.smoke:
        run_smoke()
    else:
        run_full(workers=args.workers)
