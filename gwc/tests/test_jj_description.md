# Test JJ — Fibonacci Stack with Mismatched Drive (Phase 1)

**Date:** 2026-05-11
**Pre-registered:** Yes (description written BEFORE coding per protocol)
**Audit status:** [UNAUDITED] — pending contrarian audit before launch

## Why this test exists

The Layer 2 (pair) circuit language is currently theoretical. Three derivation rules (R1_ADDITIVE, R2_INTERSECT, R3_MAX) in `data/letters/layer2_summary.json` predict joint identities from singles for 76,680 pair combinations, but none has been empirically validated against actual coupled-cavity FDTD data.

Test O / Test O2 tests one geometry (octahedron + octahedron, aperture only). Test JJ extends this to the full Layer 1 candidate pool across all three coupling topologies, with mismatched per-cell drive. This is the empirical realization of the K-nacci scale ladder at N=2.

## Pre-registered predictions

These are the predictions made BEFORE the test runs. They will be scored against actual results post-run.

### Prediction P1 — Coupling-topology fingerprint separation
**Claim:** The joint fingerprint at aperture-coupling, shared-wall-coupling, and near-field-coupling will differ by cos-distance > 0.1 from each other at the SAME shape pair. If they collapse onto each other (cos > 0.95), coupling topology doesn't matter — the joint mode is geometry-dominated, not coupling-mechanism-dominated.

### Prediction P2 — Emergence vs trivial superposition
**Claim:** At least ONE (shape, topology, drive) configuration will produce a joint fingerprint with cos-distance > 0.15 from R1_ADDITIVE prediction (singles summed). If NO configuration shows divergence > 0.05, Layer 2 is empirically trivial — singles + sum is sufficient and there's no "new" compute at the pair scale.

### Prediction P3 — Mismatched drive richness
**Claim:** Asymmetric (teeter-totter) per-cell drive will produce more distinct joint fingerprints (higher fingerprint variance across drive sweep) than symmetric drive. If mismatched drive collapses onto symmetric drive's fingerprint, the per-cell drive degree-of-freedom adds no compute value.

### Prediction P4 — Pathway orthogonality at the joint level
**Claim:** Joint fingerprints for hex pathway pairs (hex_prism + hex_prism) will differ from joint fingerprints for frustration pathway pairs (prism_7 + prism_7) by cos-distance > 0.20. If they collapse, the two pathways are NOT independent at the pair scale and Layer 2 has a single substrate.

### Prediction P5 — Cube_antiprism pathway-flip visible at pair level
**Claim:** cube_antiprism + cube_antiprism at twist=0° (CUBIFY-dominant) vs twist=40° (FRUSTRATE-dominant) will produce distinct joint fingerprints. The continuous twist parameter should sweep the joint identity across an arc connecting the two pathways. If the sweep is discontinuous or flat, the pathway-flip is single-cell-only and doesn't propagate.

### Prediction P6 — Fibonacci-stepped drive vs linear-stepped drive
**Claim:** Decoherence sweep at Fibonacci-ratio steps (Δ_i = 0.30·φ^(i-mid)) will produce a different joint-fingerprint trajectory than uniform-linear steps with the same endpoints. If indistinguishable, Fibonacci-stepping has no compute consequence at this scale. If the Fibonacci sweep has a clean structural signature (e.g., F-band drive selection per cipher v12), it validates the K-nacci recurrence as a compiler primitive.

## Phase 1 scope (this test)

Phase 1 is the N=2 (pair) test. Phases 2-5 extend to N=3, 5, 8, 13. Phase 1 must pass before Phases 2-5 launch.

### Cells (9 LOCKED)
1. hex_prism — 12 verts, {6}-fold 3D
2. planar hex sheet — 12+ verts on z=0 plane, {6}-fold 2D
3. octahedron — 6 verts, {3}-fold dominant (TRI archetype purest)
4. cube_antiprism — 8 verts, configuration-parametric (twist=0° → CUB; twist=40° → FRU)
5. bicone — 10 verts (2×{5}), f|t fundamental
6. prism_7 — 14 verts
7. dipyramid_9fold — 11 verts (= 3² recursion)
8. prism_11 — 22 verts
9. prism_13 — 26 verts

### Pair configurations
- 9 same-shape pairs (one for each cell)
- 4 selected cross-pathway pairs: hex_prism+prism_7, hex_prism+bicone, octahedron+prism_11, cube_antiprism@0°+cube_antiprism@40°
- Total: 13 pair configurations

### Coupling topologies (3, all per pair config)
- **Aperture** — septum with circular hole; aperture_r ∈ {0, 2, 4, 6, 8} cells
- **Shared wall** — cavities share a single face; wall thickness ∈ {0, 1, 2, 4, 8} cells (0 = merged, 8 = isolated)
- **Near-field** — vacuum gap between sealed cavities; gap ∈ {1, 2, 4, 8, 16} cells

### Drive: teeter-totter (f, decoh) sweep
- Decoh teeter-totter: cell A swept 0.10 → 0.50 in steps; cell B = 0.60 - decoh_A (balanced at 0.30 each)
- f teeter-totter: f_A = f_0; f_B sweeps {0.5, 0.618, 0.75, 0.85, 1.0, 1.17, 1.32, 1.5, 1.618, 1.707, 2.0} × f_0
- Step types: BOTH uniform linear AND Fibonacci-ratio. Run both, compare per Prediction P6.

### Readout (both, compared)
- **Per-cell:** field magnitude time-series at each cell's vertex positions (vertex-spectrum matrix)
- **Joint:** field magnitude time-series at the SHARED region (aperture / wall / gap interior)
- **Global:** field magnitude time-series at grid center + 6 grid-symmetric probe points
- **Single-cell baseline:** Each shape ALONE in same grid, same drive — for R1_ADDITIVE comparison

### Compute budget
- 128³ resolution, ~3500 steps per sim, ~5 min wall per sim at 8 cores
- Phase 1 sims: 13 pair configs × 3 topologies × 5 coupling values × 11 drive points × 2 step types ≈ 4,290 sims
- + baselines: 9 shapes × 11 drive × 2 step ≈ 200 sims
- Total: ~4,500 sims at 128³, ~3 days wall time on 8 cores

### Output structure
`results_test_jj/` with one subdirectory per pair config × topology × step type. Each contains:
- `meta.json` — full config (cells, topology, coupling param, drive params)
- `vertex_spectra.npy` — per-cell vertex spectrum matrix (n_verts × n_freqs)
- `joint_spectrum.npy` — joint-region spectrum
- `global_spectrum.npy` — global probe spectrum
- `singles_baseline.json` — paired singles' spectra for R1 comparison
- `derived_fingerprint.json` — n_peaks_unique, peak_freqs, peak_amps, vertex SVD rank, joint vs singles cos-distance

## Pass/fail criteria

### Phase 1 PASSES if:
- Smoke test runs end-to-end at 128³ in under 10 minutes (one pair config)
- ≥ 4,000 of the ~4,500 sims complete without crash
- At least one configuration satisfies Prediction P2 (joint ≠ R1_ADDITIVE by cos > 0.15)
- Prediction P1 holds (topology variants are separable)

### Phase 1 FAILS / TRIGGERS REDESIGN if:
- All joints collapse onto R1_ADDITIVE (no emergence) → Layer 2 trivial
- Topology variants are indistinguishable → coupling mechanism doesn't matter
- Numerical instability (NaN, overflow) in > 5% of sims → engine issue at coupled geometry

### Phase 1 INCONCLUSIVE if:
- Mixed results: emergence in some configs but not others → need finer-grained taxonomy

## Audit protocol

Per memory `[Audit Protocol]`: this test description is the pre-registration. The sim script will be drafted, then a contrarian audit run before launch. Audit must specifically check:

1. **Joint readout is actually joint, not just per-cell averaged.** The joint region must be the inter-cavity volume (aperture, gap, wall interface), NOT the sum-of-cells.
2. **R1_ADDITIVE baseline is computed correctly.** Same shapes, same drives, but DECOUPLED. Not "cells with κ=0 still in same grid."
3. **No data leakage between sims.** Each sim must reinitialize the EMFDTD3D grid; no state carry-over.
4. **Drive injection per cell is actually independent.** Each cell receives its OWN f and decoh, not shared.
5. **Boundary conditions don't dominate.** Cavities must be far enough from grid edges (≥ 5 cells) to avoid PEC-edge reflections.
6. **Septum / wall / gap geometry is what we think.** Visualize the wall mask for each topology at a representative coupling parameter; manually verify.
7. **Cos-distance comparison normalization.** Spectra must be normalized identically across joint vs R1_ADDITIVE before cos-distance. Otherwise we're comparing magnitudes, not shapes.
8. **Fingerprint metric is not coupling-dependent by construction.** If the "joint fingerprint" happens to encode the aperture radius geometrically (e.g., peak count depending on aperture cell-count), we're measuring the parameter, not the physics.
9. **NaN-handling in vertex sampling.** If a vertex falls in a wall cell (PEC), the field there is forced to zero. Sample slightly OFF vertex (frac=0.85 as in Test O) to avoid.
10. **Statistical power.** With ~4,500 sims and ~50 distinct configs, we have ~90 sims per config. Variance estimates need this baseline.

After contrarian fixes, smoke test runs; then full Phase 1 launches.

## Cross-references
- `cross_project_analyses/circuit_language_v3_questions_2026-05-11.md` § Test JJ
- `architecture/02_cluster_layer.md` (the architectural target)
- `architecture/02_cluster_coupled_mode_analysis.md` (shared-wall coupled-mode math)
- `physics/decoherence_selector.md` (drive sweep philosophy)
- `data/letters/layer2_summary.json` (R1/R2/R3 derivation rules to compare against)
- Test O / Test T precedents in `/root/tpu_resim_2026_05_09/`
