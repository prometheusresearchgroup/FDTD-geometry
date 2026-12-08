# Test B3 — Amplitude Linearity Sanity Check on Bicone

**Status:** Designed 2026-05-11. Awaiting launch.
**Pre-registration per [Test Description First] protocol.**

## Question

Is the GWC FDTD engine operating linearly across 3 orders of magnitude of drive amplitude?

The engine source code (`tpu_resim_engine.py`) implements vanilla Yee-cell Maxwell stepping with no explicit nonlinearity. Belt-and-suspenders confirmation: the fingerprint *shape* (normalized spectrum) should be invariant under amplitude scaling; only the *overall magnitude* should scale. This is a falsification target — if the spectra differ shape-wise between A values, the engine has implicit nonlinearity (numerical, boundary, or accumulator related) and the linearity assumption used in B2 (matched peak amplitude across drive modes) and all prior F-2 tests is suspect.

## Distinction from prior work

- Tests F, K, K2, T, U, G2, H2 all run at a single fixed amplitude convention (the engine default in `injection_pulsed_ft`). No amplitude sweep on a single shape has ever been performed.
- `physics/amplitude_confound.md` documents the REG α·u² nonlinearity. We assert (but have never tested) that GWC FDTD is linear.

## Predictions (pre-registered)

**P1 (load-bearing):** For all A ∈ {0.01, 0.1, 1.0, 10.0}, the normalized fingerprint spectrum (vertex-aggregated, normalized to its own max) collapses onto a single curve within 2% Frobenius distance. Equivalently: cosine_sim between any two normalized spectra ≥ 0.99.

**P2 (strong):** Top-10 singular values from the [N × spectrum_bins] matrix scale linearly with A. Plot of log10(SV_i) vs log10(A) is a line of slope 1.

**P3 (architectural):** Peak count (`n_unique_peaks_100mhz_bins`) is invariant under A. Same 80–82 peaks at every amplitude. (This is consistent with linear theory: the eigenmode set is amplitude-independent.)

## Falsification criteria

- Normalized spectra differ (cosine < 0.99 between any pair): engine has implicit nonlinearity. Document where (boundary? source injection? field magnitude accumulator?). Re-examine all prior F-2 conclusions for amplitude bias.
- SV slope deviates from 1.0 by > 5%: same conclusion — nonlinear regime entered.
- Peak count changes with A: spectral content depends on amplitude → nonlinear or numerical-resolution dependent.

## Configuration

- **Shape:** bicone (the canonical primitive; smallest validated vocabulary member; 10 verts; ~2.5 min wall per run).
- **Drive freq:** 1.125 GHz.
- **Decoh:** 0.10.
- **Drive mode:** unison (the F-2 default; isolate amplitude effect from phase effect — phase is B2's question).
- **Grid:** 128³, R_cells = 29, 3000 steps.
- **Amplitudes:** A_source ∈ {0.01, 0.1, 1.0, 10.0}. Span 3 orders of magnitude.
- **Readout per A:** per-vertex spectrum, normalized fingerprint vector, top-10 SVs, peak count.

**Total runs:** 4 simulations. Estimated wall ~10 min idle, ~20 min under contention. This is the smallest test in the batch.

## Note on numerical precision

The engine uses single-precision float32 by default (see `tpu_resim_engine_f64.py` for the float64 variant). At A = 0.01, the field magnitudes near vertices could fall into a regime where float32 quantization affects accumulated FFTs. If P1 fails at A = 0.01 but passes at A ∈ {0.1, 1.0, 10.0}, the failure mode is float32 quantization rather than physical nonlinearity. Re-run A = 0.01 case under `tpu_resim_engine_f64` if so.

## Analysis steps (pre-registered)

1. Per A: extract per-vertex spectrum matrix, normalize each row, compute aggregated fingerprint (mean across rows), normalize fingerprint to its max.
2. Compute pairwise cosine similarity across the 4 amplitudes' fingerprints. Expect ≈1.0.
3. Per A: report top-10 SVs. Fit log(SV_i) vs log(A) line per i; report slopes.
4. Per A: count `n_unique_peaks_100mhz_bins`. Expect invariant.
5. Verdict:
   - PASS (linear): cosines ≥ 0.99 AND SV slopes 1.0 ± 0.05 AND peak counts equal.
   - FAIL (nonlinear): any of the above misses; document amplitude regime where the failure first appears.

## Outputs

- Script: `/root/tpu_resim_2026_05_09/test_b3_amplitude_linearity.py`
- Results: `/root/tpu_resim_2026_05_09/results_test_b3/test_b3_results.json`

## Linked work

- Closes the open audit item in `tests/INDEX.md` analytical-work row: "FDTD α·u² quadratic nonlinearity confound audit — UNSOURCED as of 2026-05-11".
- Validates the linearity assumption underlying Test B2 (drive_mode at matched peak amplitude).
- If failure, opens a new pending: "engine validation: linearize the implicit nonlinear path".
