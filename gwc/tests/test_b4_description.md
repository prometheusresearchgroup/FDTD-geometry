# Test B4 — Q vs Drive Frequency on Bicone and Octahedron

**Status:** Designed 2026-05-11. Awaiting launch.
**Pre-registration per [Test Description First] protocol.**

## Question

Does cavity Q vary with drive frequency as Q ∝ f^(−1/2) — the surface-loss-limited scaling assumed by `physics/frequency_scaling.md` and `physics/thermal_scaling.md`?

## Background

`physics/frequency_scaling.md` extrapolates fingerprint distinguishability and decoherence behavior assuming surface losses dominate, which implies Q ∝ 1/√f. `physics/thermal_scaling.md` derives thermal headroom assuming the same. Neither has been measured in this simulator. The FDTD wall conductor in `EMFDTD3D.set_conductor` is a perfect electric conductor (PEC) — losses come from numerical dispersion and the boundary-of-cavity ringdown, not physical surface resistance. So whether the simulated Q follows the assumed 1/√f scaling is an *open empirical question*, not an a priori truth.

## Distinction from prior work

- Test E measured Q on a prism at one frequency. Single point; no scaling info.
- Test G2 measured convergence of fingerprint vs grid; not Q vs f.
- Test U swept drive at 5 Fibonacci frequencies but never extracted Q.

## Predictions (pre-registered)

**P1 (load-bearing):** Fit Q(f) ∝ f^α across 7 drive frequencies per shape. Expected α = −0.5 if surface-loss-limited. Acceptance band α ∈ [−0.7, −0.3]; outside that, the 1/√f scaling assumption needs revision.

**P2 (architectural):** Bicone and octahedron should produce similar α values (within 0.2). If they differ by > 0.4, the loss mechanism is shape-dependent and `physics/frequency_scaling.md` needs per-shape correction factors.

**P3 (boundary):** Below 0.75 GHz the cavity is below its f₀ ≈ 1.5 GHz fundamental resonance; Q estimation requires a clear FWHM and the dominant mode may be broad or not exist. At 0.5 GHz, expect either no resolvable dominant mode (treat as Q = NaN) or a very wide peak. This is informative, not a failure.

**P4 (numerical):** At 2.5 GHz the wavelength (~12 cm) approaches the cell pitch limits at 128³, R = 29. Numerical dispersion could artificially broaden the peak. If Q drops sharply at 2.5 GHz beyond the 1/√f trend, it's a numerical-dispersion artifact, not physics. Note: this is a known limitation of FDTD at the upper end.

## Falsification criteria

- α deviates from −0.5 by > 0.2 across both shapes: 1/√f assumption fails. Surface-loss model needs revision; downstream `physics/thermal_scaling.md` numbers are off.
- One shape gives α ≈ −0.5 and the other doesn't: shape-dependent loss; physics docs need per-shape annotations.
- Cannot resolve FWHM (peak too broad / too narrow / dominated by drive linewidth) at ≥ 3 of 7 frequencies: protocol is grid-/step-limited at the f range tested. Try 256³ for the high-f points, or 4500 steps for the low-f points.

## Configuration

- **Shapes:** bicone, octahedron.
- **Drive frequencies (GHz):** 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5. Seven points spanning sub- to super-fundamental.
- **Decoh:** 0.10. Drive_mode: unison.
- **Grid:** 128³, R_cells = 29, 3000 steps.
- **Q extraction:** for each (shape, f), drive at f and record per-vertex time series. Compute the aggregated spectrum (sum over vertices, post-transient half). Identify the dominant mode peak (highest power, within ±200 MHz of the drive). Q = f_peak / FWHM (full width at half-power, computed by interpolating the −3 dB points on either side of the peak).
- **Sample_every:** 2 (gives 1500 samples = good FFT resolution for FWHM).

**Total runs:** 2 shapes × 7 freqs = 14 simulations. Estimated wall ~35 min on idle Hetzner, ~70 min under contention.

## Important caveat

The FDTD engine has no physical surface resistance — walls are PEC. Q in this simulator is dominated by:
- Numerical dispersion (frequency-dependent, ~ N^(-2) for staircase boundary errors at high f).
- Mode leakage through grid-aliasing.
- Finite-duration transient and finite-grid windowing.

So the measured α is the *simulator's* effective Q scaling, NOT a real-material Q. The point is to find what the assumption used in the physics docs IS NUMERICALLY, then either accept the discrepancy (correct the docs) or add real surface-loss model to the engine (out of scope; future work).

## Analysis steps (pre-registered)

1. Per (shape, f): run sim, build per-vertex time series, aggregate spectrum, find dominant peak, compute FWHM, compute Q = f_peak/FWHM.
2. Per shape: plot log(Q) vs log(f). Linear least-squares fit; report α and R².
3. Report α_bicone, α_octahedron, mean ± half-range.
4. Compare to assumed α = −0.5; flag if outside ±0.2.
5. Update `physics/frequency_scaling.md` with the measured α and the note that the simulator's loss mechanism is dispersive, not surface-resistive.

## Outputs

- Script: `/root/tpu_resim_2026_05_09/test_b4_q_vs_f.py`
- Results: `/root/tpu_resim_2026_05_09/results_test_b4/test_b4_results.json`

## Linked work

- `physics/frequency_scaling.md` — depends on 1/√f assumption.
- `physics/thermal_scaling.md` — same dependency.
- `tests/pending.md` item 7 — "Cavity Q vs drive frequency".
