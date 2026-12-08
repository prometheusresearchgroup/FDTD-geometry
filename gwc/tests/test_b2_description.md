# Test B2 — Drive_mode Sweep (Unison vs Rotation) at Matched Peak Amplitude

**Status:** Designed 2026-05-11. Awaiting launch.
**Pre-registration per [Test Description First] protocol.**

## Question

Is `drive_mode` (unison vs rotation of the 3 F-2 source phases) a real programming axis for GWC, or is it degenerate at matched peak amplitude?

## Background — why the gotcha is stale

The "rotation +39.4% in 2D, loses in 3D" gotcha was sourced to REG preliminary notes (`resonant_energy_generator/lattice_sim/results/experimental_results_log.txt`, lines 312–314 and 469–470, 2026-03-15/16). The REG production run on 2026-03-21 then contradicted the 3D claim: rotation 0.965× vs unison 1.113×. The gotcha as written is stale.

GWC has *never* tested drive_mode under F-2 protocol with matched amplitude. The GWC FDTD engine (`tpu_resim_engine.py`) is verified linear Maxwell (no α·u² quadratic — see `physics/amplitude_confound.md` for the REG-specific confound). So the REG amplitude-confound objection does not apply to GWC: this is a clean phase-only test, provided we normalize PEAK amplitude across modes.

## Distinction from prior work

- Test Q compared structured vs unstructured drive paradigms broadly, found that the cavity has 81 intrinsic modes and structured drives select subsets. Q used the existing F-2 unison default; rotation was not isolated.
- Test K2 / Test T all use F-2 unison.
- No prior GWC test contrasts unison vs rotation at the same shape and same peak amplitude under F-2.

## Predictions (pre-registered)

**P1 (strong):** GWC engine is linear Maxwell. Therefore at *matched peak amplitude*, unison and rotation should produce fingerprints whose spectra are linearly related — but with different mode selection. Cosine similarity between unison and rotation fingerprints (per shape) is the load-bearing number.

**P2 (load-bearing):** If cosine_sim(unison, rotation) ≥ 0.95 → drive_mode is *degenerate* at the F-2 readout. Compiler should drop drive_mode from `PROGRAMMING_SURFACE.md`.

**P3 (load-bearing):** If cosine_sim(unison, rotation) < 0.85 → drive_mode is *a real axis*. The 0.0° / 120° / 240° rotating phase selects an azimuthal mode (m ≠ 0) class, while unison selects axial (m = 0). Compiler gets a discrete 2-value `drive_mode` parameter.

**P4 (architectural):** Bicone and octahedron should give the SAME verdict on drive_mode degeneracy (both are validated cell-layer primitives, both have full rank under unison). If one shape's drive_mode is degenerate and the other's is not, the axis is shape-dependent — interesting but more research is needed before claiming `drive_mode` as a clean primitive-independent axis.

## Falsification criteria

- Cosine 0.85–0.95 (intermediate): test is inconclusive, needs longer integration or higher grid res.
- One shape says degenerate, the other says axis: drive_mode is not a clean programming-surface parameter without conditioning on shape.

## Amplitude normalization (the critical detail)

Each F-2 drive sums field contributions from 3 sources. At a given step, the field at a vertex is the linear superposition of waves from each source. The *peak* field at the most-constructive vertex is what we want matched between modes.

**Unison:** all 3 sources fire `sin(2π f t)` (after the duty-on phase). Peak constructive sum at the cavity center is `3 × A_source × ⟨attenuation⟩`.

**Rotation:** sources fire `sin(2π f t + 0)`, `sin(2π f t + 2π/3)`, `sin(2π f t + 4π/3)`. The peak at the center is `3 × A_source × ⟨attenuation⟩ × 0 = 0` (vector sum of 3 unit vectors at 120° is zero, so phases also cancel at the center). But at off-center symmetric points the peak is non-zero and smaller than unison.

**Calibration step:** before the main run, do a 50-step probe per (shape, mode) at A_source = 1.0. Measure the peak |Ez| across the cavity interior during steps 30–50 (after transient). Define `peak_factor(mode)`. Then in the main run set `A_source(mode) = A_target / peak_factor(mode)` to match peak |Ez| across modes.

If calibration is unstable (e.g., the rotation peak grows non-monotonically), fall back to the simpler convention: normalize the *RMS injected amplitude* per source equal. Document which normalization was used.

## Configuration

- **Shapes:** bicone, octahedron (both fully validated under K2).
- **Drive modes:** unison (0°, 0°, 0°), rotation (0°, 120°, 240°).
- **Drive freq:** 1.125 GHz (matches Test T, K2).
- **Decoh:** 0.10.
- **Grid:** 128³, R_cells = 29, 3000 steps.
- **Calibration:** 50-step probe per (shape, mode) to measure peak factor, then scale A_source.
- **Main run readout:** per-vertex spectrum (200 bins), SVD → effective rank, peak count, top-10 SVs, fingerprint vector for cross-mode cosine similarity.

**Total runs:** 2 shapes × 2 modes = 4 simulations + 4 calibration probes. Estimated wall ~10 min on idle Hetzner, ~20 min under contention.

## Analysis steps (pre-registered)

1. Calibrate peak factors per (shape, mode).
2. Run main simulations at matched peak amplitude.
3. For each (shape, mode): extract effective_rank_5pct, peak count, top SVs, RMS dynamic range.
4. For each shape: compute cosine_sim(unison_fingerprint, rotation_fingerprint) where fingerprint = aggregated normalized spectrum vector across all vertices.
5. Verdict per shape: DEGENERATE (cos ≥ 0.95), AXIS (cos < 0.85), INCONCLUSIVE (0.85–0.95).
6. If both shapes say AXIS, add `drive_mode: {unison, rotation}` to `PROGRAMMING_SURFACE.md`.
7. If both say DEGENERATE, retire the rotation/unison gotcha as confirmed-stale and document `drive_mode = unison-only` as the cell-layer convention.

## Outputs

- Script: `/root/tpu_resim_2026_05_09/test_b2_drive_mode.py`
- Results: `/root/tpu_resim_2026_05_09/results_test_b2/test_b2_results.json`

## Linked work

- `physics/amplitude_confound.md` — REG-specific; this test confirms GWC has none.
- `tests/pending.md` item 2 — "Drive mode characterization for GWC cell-layer (sourced; gotcha is stale)".
- `PROGRAMMING_SURFACE.md` — `drive_mode` axis pending validation.
