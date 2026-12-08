"""Smoke test for v2 engine phase-preserving probes.

Tests the two methods added 2026-05-14 to EMFDTD3DMaterial:
  - field_component_at(ix, iy, iz, component='z')
  - field_vector_at(ix, iy, iz)

Three checks:
  1. Both methods return correct values from the underlying Ex/Ey/Ez arrays.
  2. field_component_at agrees with raw array access on synthetic data.
  3. The DC-artifact pathology is fixed: a sinusoidal source produces a
     trace with zero mean in field_component_at vs non-zero mean in
     field_magnitude_at, demonstrating why this is the intended fix
     for the bicone DC-collapse incident (Thread 18).

Run: python3 tests/test_engine_v2_phase_preserving_probes.py
Expected: all three checks PASS.
"""

import os
import sys
import math
import numpy as np

# Allow running from tests/ subdir or from repo root.
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from tpu_resim_engine_v2 import EMFDTD3DMaterial


def check_1_basic_access():
    """Both probe methods return correct values from synthetic field arrays."""
    sim = EMFDTD3DMaterial(Nx=8, Ny=8, Nz=8, dx=1e-3)
    # Inject known signed values.
    sim.Ex[3, 4, 5] = 1.5
    sim.Ey[3, 4, 5] = -2.5
    sim.Ez[3, 4, 5] = 7.0

    ez = sim.field_component_at(3, 4, 5, component='z')
    ey = sim.field_component_at(3, 4, 5, component='y')
    ex = sim.field_component_at(3, 4, 5, component='x')
    vec = sim.field_vector_at(3, 4, 5)
    mag = sim.field_magnitude_at(3, 4, 5)  # inherited from v1

    assert ez == 7.0, f"field_component_at z: expected 7.0 got {ez}"
    assert ey == -2.5, f"field_component_at y: expected -2.5 got {ey}"
    assert ex == 1.5, f"field_component_at x: expected 1.5 got {ex}"
    assert vec == (1.5, -2.5, 7.0), f"field_vector_at: expected (1.5,-2.5,7.0) got {vec}"
    expected_mag = math.sqrt(1.5**2 + 2.5**2 + 7.0**2)
    assert abs(mag - expected_mag) < 1e-5, f"|E|: expected {expected_mag} got {mag}"

    # Default component is z.
    assert sim.field_component_at(3, 4, 5) == 7.0

    # Bad component raises.
    try:
        sim.field_component_at(3, 4, 5, component='w')
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for bad component")

    print("CHECK 1 PASS: field_component_at and field_vector_at return correct signed values.")


def check_2_default_value():
    """Probes return zero on a freshly initialized sim (sanity)."""
    sim = EMFDTD3DMaterial(Nx=4, Ny=4, Nz=4, dx=1e-3)
    assert sim.field_component_at(1, 1, 1, component='z') == 0.0
    assert sim.field_vector_at(1, 1, 1) == (0.0, 0.0, 0.0)
    assert sim.field_magnitude_at(1, 1, 1) == 0.0
    print("CHECK 2 PASS: fresh sim returns zero from all probes.")


def check_3_dc_artifact_fix():
    """Sinusoidal injection: signed component has ~zero mean; magnitude doesn't.

    This is the actual point of the gap fix. We inject a pure sinusoid into
    Ez at one cell over many timesteps, then take the time-mean of both
    probes. The signed probe should average to ~0; the magnitude probe
    must average to a positive value (this is the DC bin contamination
    that broke Thread 18).
    """
    sim = EMFDTD3DMaterial(Nx=4, Ny=4, Nz=4, dx=1e-3)
    n_steps = 1000
    f_hz = 5e9   # 5 GHz
    dt = sim.dt
    component_trace = np.zeros(n_steps, dtype=np.float64)
    magnitude_trace = np.zeros(n_steps, dtype=np.float64)

    for step in range(n_steps):
        t = step * dt
        # Inject pure sinusoid into Ez at one cell (no FDTD step — just
        # comparing what the probes would record from a clean signal).
        sim.Ez[2, 2, 2] = math.sin(2 * math.pi * f_hz * t)
        component_trace[step] = sim.field_component_at(2, 2, 2, component='z')
        magnitude_trace[step] = sim.field_magnitude_at(2, 2, 2)

    component_mean = float(component_trace.mean())
    magnitude_mean = float(magnitude_trace.mean())

    # |sin(x)| has mean 2/pi ≈ 0.6366; signed sin(x) has mean → 0 as cycles
    # → integer count. With Courant-limited dt and arbitrary n_steps the
    # signed mean is small but not exactly zero (sub-cycle residual). The
    # actual claim is RELATIVE: signed << magnitude.
    assert magnitude_mean > 0.5, \
        f"|E| mean should be ~0.6366 (=2/pi) for unit sinusoid; got {magnitude_mean}"
    suppression = magnitude_mean / max(abs(component_mean), 1e-12)
    assert suppression > 10, \
        (f"signed-component mean ({component_mean:.4e}) should be << magnitude mean "
         f"({magnitude_mean:.4e}); suppression ratio is only {suppression:.2f}x")
    print(f"  Magnitude time-mean: {magnitude_mean:.4f}  (theoretical 2/pi = {2/math.pi:.4f})")
    print(f"  Signed time-mean:    {component_mean:+.4e}  (sub-cycle residual)")
    print(f"  Mean suppression:    {suppression:.1f}x lower for signed probe")

    # Spectral consequence: FFT of the signed trace has clean bin at f_hz;
    # FFT of the magnitude trace has a giant DC bin contaminating centroid.
    sample_fs = 1.0 / dt
    freqs = np.fft.rfftfreq(n_steps, d=dt)
    spec_signed = np.abs(np.fft.rfft(component_trace))
    spec_mag = np.abs(np.fft.rfft(magnitude_trace))

    dc_fraction_signed = (spec_signed[0]**2) / (spec_signed**2).sum()
    dc_fraction_magnitude = (spec_mag[0]**2) / (spec_mag**2).sum()

    print(f"  Signed-component DC-bin energy fraction:    {dc_fraction_signed:.4e}")
    print(f"  Magnitude-probe   DC-bin energy fraction:   {dc_fraction_magnitude:.4e}")
    print(f"  DC suppression (signed vs magnitude):       "
          f"{dc_fraction_magnitude / max(dc_fraction_signed, 1e-30):.2e}x lower")

    # The signed probe should have far less DC contamination.
    assert dc_fraction_signed < dc_fraction_magnitude, \
        "signed probe should have less DC contamination than magnitude probe"

    print("CHECK 3 PASS: signed probe has ~zero mean; magnitude probe contaminates DC bin "
          "(this is the fix for Thread 18's DC-collapse artifact).")


def check_4_h_field_and_poynting():
    """H-field probes return correct values; Poynting vector S = E × H computes correctly."""
    sim = EMFDTD3DMaterial(Nx=8, Ny=8, Nz=8, dx=1e-3)
    # Inject known signed values into both E and H.
    sim.Ex[3, 4, 5] = 2.0; sim.Ey[3, 4, 5] = 0.0; sim.Ez[3, 4, 5] = 0.0
    sim.Hx[3, 4, 5] = 0.0; sim.Hy[3, 4, 5] = 3.0; sim.Hz[3, 4, 5] = 0.0

    # H-field component probes.
    assert sim.field_h_component_at(3, 4, 5, component='x') == 0.0
    assert sim.field_h_component_at(3, 4, 5, component='y') == 3.0
    assert sim.field_h_component_at(3, 4, 5, component='z') == 0.0
    assert sim.field_h_component_at(3, 4, 5) == 0.0  # default 'z'

    # H-field vector probe.
    assert sim.field_h_vector_at(3, 4, 5) == (0.0, 3.0, 0.0)

    # Poynting vector with E = (2,0,0), H = (0,3,0) → S = E × H = (0*0-0*3, 0*0-2*0, 2*3-0*0) = (0, 0, 6).
    sx, sy, sz = sim.poynting_vector_at(3, 4, 5)
    assert (sx, sy, sz) == (0.0, 0.0, 6.0), f"Poynting wrong: expected (0,0,6) got {(sx,sy,sz)}"

    # Bad component raises.
    try:
        sim.field_h_component_at(3, 4, 5, component='w')
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for bad H-component")

    print("CHECK 4 PASS: H-field probes + Poynting vector (S = E × H) compute correctly.")


def check_5_poynting_directional_signal():
    """A propagating-wave-style E,H configuration produces a Poynting vector
    pointing in the wave's propagation direction. This is the directional
    signal the directional-channel and completion-latch primitives need.
    """
    sim = EMFDTD3DMaterial(Nx=8, Ny=8, Nz=8, dx=1e-3)
    # Plane wave traveling in +z direction has E ⊥ H ⊥ k.
    # E = E_x x̂, H = H_y ŷ, both varying as cos(kz-ωt). Then S = E × H = E_x H_y ẑ.
    sim.Ex[2, 3, 4] = 1.0; sim.Hy[2, 3, 4] = 1.0
    sx, sy, sz = sim.poynting_vector_at(2, 3, 4)
    assert sx == 0.0 and sy == 0.0 and sz > 0, \
        f"+z-traveling plane wave should give S in +z direction; got {(sx,sy,sz)}"

    # Reverse the H-field sign → wave traveling in -z direction.
    sim.Hy[2, 3, 4] = -1.0
    sx, sy, sz = sim.poynting_vector_at(2, 3, 4)
    assert sx == 0.0 and sy == 0.0 and sz < 0, \
        f"-z-traveling plane wave should give S in -z direction; got {(sx,sy,sz)}"

    print("CHECK 5 PASS: Poynting vector correctly tracks energy-flow direction "
          "(forward and reverse plane-wave configurations).")


if __name__ == "__main__":
    print("=" * 70)
    print("Smoke test: v2 engine phase-preserving probes + H-field + Poynting")
    print("=" * 70)
    check_1_basic_access()
    check_2_default_value()
    check_3_dc_artifact_fix()
    check_4_h_field_and_poynting()
    check_5_poynting_directional_signal()
    print()
    print("ALL CHECKS PASSED.")
    print("Phase-preserving probes ready for use by:")
    print("  - bicone confirmatory re-sim (Thread 18 follow-up)")
    print("  - BC-Trap-Composite re-baselining")
    print("  - Test JJ-Dir-1 (FMO ladder)")
    print("  - Test JJ-Dir-2 (K-nacci CROW chain)")
    print("  - Test JJ-Dir-3 (delay loop)")
    print("  - Test JJ-CL-1 (Fink time-reversal mirror)")
    print()
    print("H-field + Poynting vector probes ready for use by:")
    print("  - directional-channel energy-flow analysis (post-processing)")
    print("  - completion-latch destination-flow analysis")
    print("  - magnonic / spin-wave coupling (when material extension lands)")
    print("  - mixed E-H mode characterization (TE / TM / WGM)")
