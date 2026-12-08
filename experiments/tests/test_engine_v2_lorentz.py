"""Smoke test: Lorentz oscillator dispersion in engine_v2.

Added 2026-05-15 for the amorphous-cell engine extension (gap #3c in
data/engine_gaps.md). Verifies:

  Check 1 — Backward compat: without material grids, engine behaves as v1
            (no Lorentz state allocated, no Drude state allocated).
  Check 2 — Lorentz-only instantiation: per-cell Lorentz parameters create
            the expected ADE state (Px, Py, Pz arrays + alpha/beta/xi
            coefficients).
  Check 3 — Drude+Lorentz combined: both can coexist; step dispatches to
            _step_with_drude_and_lorentz; both J and P evolve.
  Check 4 — Resonance signature: drive at omega_0 produces larger
            polarization response than drive at 3*omega_0 (off-resonance).
            This is the load-bearing physics check — Lorentz is useful
            specifically because it produces resonance-selective response.
  Check 5 — Stability rejection: omega_p * dt > 1.8 raises ValueError at
            construction.

Run: python3 tests/test_engine_v2_lorentz.py
"""
import os
import sys

import numpy as np

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
ENGINE_DIR = os.path.dirname(THIS_DIR)
sys.path.insert(0, ENGINE_DIR)

from tpu_resim_engine import C_LIGHT  # noqa: E402
from tpu_resim_engine_v2 import EMFDTD3DMaterial  # noqa: E402


N = 32
DX = 0.005
DT = 0.5 * DX / (C_LIGHT * np.sqrt(3.0))


def check_1_backward_compat():
    sim = EMFDTD3DMaterial(N, N, N, DX, dt=DT)
    assert not sim._material_active, "v2 should be inert without material grids"
    assert not sim._drude_active
    assert not sim._lorentz_active
    # Step a few times — should be byte-identical to v1.
    for _ in range(10):
        sim.step()
    print("Check 1 PASS — backward compat (no Lorentz/Drude state)")


def check_2_lorentz_only_instantiation():
    omega_0 = np.zeros((N, N, N), dtype=np.float64)
    omega_p = np.zeros((N, N, N), dtype=np.float64)
    gamma = np.zeros((N, N, N), dtype=np.float64)
    omega_0[10:20, 10:20, 10:20] = 5e9 * 2 * np.pi
    omega_p[10:20, 10:20, 10:20] = 1e10 * 2 * np.pi
    gamma[10:20, 10:20, 10:20] = 1e9 * 2 * np.pi

    sim = EMFDTD3DMaterial(
        N, N, N, DX, dt=DT,
        lorentz_omega_0_grid=omega_0,
        lorentz_omega_p_grid=omega_p,
        lorentz_gamma_grid=gamma,
    )
    assert sim._lorentz_active
    assert not sim._drude_active
    assert sim.Px.shape == (N, N, N)
    assert sim.Px_prev.shape == (N, N, N)
    assert sim._alpha.shape == (N, N, N)
    # Coefficients should be zero outside the Lorentz region.
    assert sim._alpha[0, 0, 0] == 0.0
    assert sim._xi[0, 0, 0] == 0.0
    # Coefficients should be non-zero inside.
    assert sim._alpha[15, 15, 15] != 0.0
    assert sim._xi[15, 15, 15] > 0.0

    for _ in range(50):
        sim.step()
    print("Check 2 PASS — Lorentz-only instantiation + 50-step run")


def check_3_drude_and_lorentz_combined():
    omega_0_l = np.zeros((N, N, N), dtype=np.float64)
    omega_p_l = np.zeros((N, N, N), dtype=np.float64)
    omega_p_l[10:20, 10:20, 10:20] = 1e10 * 2 * np.pi
    omega_0_l[10:20, 10:20, 10:20] = 5e9 * 2 * np.pi

    omega_p_d = np.zeros((N, N, N), dtype=np.float64)
    omega_p_d[5:10, 5:10, 5:10] = 5e9 * 2 * np.pi  # disjoint region from Lorentz

    sim = EMFDTD3DMaterial(
        N, N, N, DX, dt=DT,
        drude_omega_p_grid=omega_p_d,
        lorentz_omega_0_grid=omega_0_l,
        lorentz_omega_p_grid=omega_p_l,
    )
    assert sim._drude_active
    assert sim._lorentz_active

    # Drive a sinusoid in the centre and step. Both Drude J and Lorentz P
    # should evolve.
    omega_drive = 5e9 * 2 * np.pi
    for n in range(100):
        sim.Ez[16, 16, 16] += np.sin(omega_drive * n * DT) * 0.01
        sim.step()

    # Drude J should be non-zero in Drude region.
    drude_J_max = float(np.max(np.abs(sim.Jz[5:10, 5:10, 5:10])))
    # Lorentz P should be non-zero in Lorentz region.
    lorentz_P_max = float(np.max(np.abs(sim.Pz[10:20, 10:20, 10:20])))
    assert drude_J_max > 0.0, f"Drude J unchanged after 100 steps (max={drude_J_max})"
    assert lorentz_P_max > 0.0, f"Lorentz P unchanged after 100 steps (max={lorentz_P_max})"

    print(f"Check 3 PASS — Drude+Lorentz combined (Drude J max={drude_J_max:.3e}, "
          f"Lorentz P max={lorentz_P_max:.3e})")


def check_4_resonance_signature():
    """Drive a Lorentz medium at omega_0 vs at 3*omega_0; on-resonance drive
    should produce larger polarization response than off-resonance.

    This is the load-bearing physics check. Lorentz earns its keep
    specifically because it produces frequency-selective response.
    """
    omega_0_val = 5e9 * 2 * np.pi
    omega_0 = np.zeros((N, N, N), dtype=np.float64)
    omega_p = np.zeros((N, N, N), dtype=np.float64)
    gamma = np.zeros((N, N, N), dtype=np.float64)
    # Wider region for stronger response.
    omega_0[8:24, 8:24, 8:24] = omega_0_val
    omega_p[8:24, 8:24, 8:24] = 5e9 * 2 * np.pi  # stay below CFL
    gamma[8:24, 8:24, 8:24]   = 0.1 * omega_0_val  # narrow line, Q ~10

    def drive_and_measure_polarization(omega_drive):
        sim = EMFDTD3DMaterial(
            N, N, N, DX, dt=DT,
            lorentz_omega_0_grid=omega_0,
            lorentz_omega_p_grid=omega_p,
            lorentz_gamma_grid=gamma,
        )
        # Drive sinusoid for many cycles to build up steady-state response.
        n_cycles = 10
        n_steps_per_cycle = int(2 * np.pi / (omega_drive * DT))
        n_steps = n_cycles * n_steps_per_cycle
        # Sample the polarization magnitude after warm-up.
        warmup = n_steps_per_cycle * 5
        peak_P = 0.0
        for n in range(n_steps):
            sim.Ez[5, 16, 16] += np.sin(omega_drive * n * DT) * 0.01
            sim.step()
            if n >= warmup:
                p_mag = float(np.max(np.abs(sim.Pz[8:24, 8:24, 8:24])))
                if p_mag > peak_P:
                    peak_P = p_mag
        return peak_P

    P_on_resonance  = drive_and_measure_polarization(omega_0_val)
    P_off_resonance = drive_and_measure_polarization(3.0 * omega_0_val)

    ratio = P_on_resonance / max(P_off_resonance, 1e-30)
    print(f"Check 4: P(on-resonance) = {P_on_resonance:.3e}, "
          f"P(off-resonance, 3*omega_0) = {P_off_resonance:.3e}, ratio = {ratio:.2f}x")

    # On-resonance should be at least 2x off-resonance for Q~10.
    # Lorentz line shape: |chi(omega)|^2 = omega_p^4 / ((omega_0^2-omega^2)^2 + (gamma*omega)^2)
    # At omega = omega_0: |chi|^2 = omega_p^4 / (gamma * omega_0)^2
    # At omega = 3*omega_0: |chi|^2 = omega_p^4 / ((1-9)^2 * omega_0^4 + (3*gamma*omega_0)^2)
    #                              ≈ omega_p^4 / (64 * omega_0^4) for narrow line.
    # Ratio ~ (omega_0^2 / (gamma * omega_0))^2 / (1/64)
    #       ~ 64 * (omega_0/gamma)^2 = 64 * Q^2 for our setup.
    # So ratio should be much > 1; we set a conservative 2x threshold
    # because this is a small-grid coarse simulation.
    assert ratio > 2.0, f"Lorentz resonance not selective: ratio = {ratio:.2f} (need >2)"
    print("Check 4 PASS — Lorentz produces selective resonance response")


def check_5_stability_rejection():
    """Stability check: omega_p * dt > 1.8 should raise ValueError."""
    huge_omega_p = np.zeros((N, N, N), dtype=np.float64)
    huge_omega_p[16, 16, 16] = 100.0 / DT  # > 100 in (omega_p * dt) units
    omega_0 = np.zeros((N, N, N), dtype=np.float64)
    omega_0[16, 16, 16] = 1.0  # arbitrary
    try:
        EMFDTD3DMaterial(
            N, N, N, DX, dt=DT,
            lorentz_omega_0_grid=omega_0,
            lorentz_omega_p_grid=huge_omega_p,
        )
    except ValueError as e:
        msg = str(e)
        assert "stability" in msg.lower() or "cfl" in msg.lower(), \
            f"Wrong ValueError: {msg}"
        print(f"Check 5 PASS — stability rejection raised ValueError as expected")
        return
    raise AssertionError("Check 5 FAIL — stability rejection NOT raised on omega_p*dt=100")


if __name__ == "__main__":
    print("=" * 64)
    print("Engine v2 Lorentz dispersion smoke test")
    print("=" * 64)
    check_1_backward_compat()
    check_2_lorentz_only_instantiation()
    check_3_drude_and_lorentz_combined()
    check_4_resonance_signature()
    check_5_stability_rejection()
    print("=" * 64)
    print("All 5 checks PASS")
    print("=" * 64)
