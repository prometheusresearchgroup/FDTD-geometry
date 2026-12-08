---
name: t13-comprehensive-single-shape-sweep
description: "T-13 comprehensive Layer-1 single-shape saturation sweep. 600 distinct meshes × 4 drive contexts (3D / 4D / 5D-K=5 / 6D-K=8) × 21 decoh steps with phase-preserving (Ex,Ey,Ez) + (Hx,Hy,Hz) probes via engine_v2. Replaces T-1; supersedes the K=5/K=8 producers; closes A1+A4+A5+A8 in one comprehensive run. ~3.5 days wallclock on BOX-1+BOX-2 parallel."
metadata:
  type: simulation_sweep
  status: PRE_REGISTERED
  related_test: T-13
  feeds_into: T-10 (NMF re-fit), T-14 (pair connection), R-12 (spiral metric validation)
  pre_registered_before_launch: 2026-05-15
---

## Scope

Per `[Test Description First]` protocol: this document is written BEFORE the producer launches. T-13 is the Layer-1 saturation sweep that fills the gaps surfaced by audit doc 48 + the 2026-05-15 discussion.

**Single comprehensive run captures everything needed for downstream layer-1 analysis** — no re-sweep required for missing axes.

## Parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Date | 2026-05-15 | this session |
| Producer script | `scripts/producers/t13_comprehensive_sweep.py` (to be written) | this work |
| Engine | `tpu_resim_engine_v2.EMFDTD3DMaterial` | finite-σ + Drude + phase-preserving probes |
| Shape source | `geometric_master_database_extended_v2.json` (600 entries, id-keyed) | task #10 |
| Shape count | 600 distinct meshes (619 catalog post-de-dup of 19 semantic duplicates) | task #22 |
| Drive contexts | K=2 (1.000) + K=3 (τ₃) + K=5 (τ₅) + K=8 (τ₈) = K-nacci ladder | user 2026-05-15 + R-14 |
| K=3 drive ratio | τ₃ = 1.839286755214161 (16 digits from R-14) | R-14 |
| K=5 drive ratio | τ₅ = 1.965948236645485 (16 digits from R-14) | R-14 |
| K=8 drive ratio | τ₈ = 1.996031179735415 (16 digits from R-14) | R-14 |
| Decoherence steps | 21 (0.10, 0.12, ..., 0.50) | existing convention |
| Grid | 128³ (NX=128) | matches K=5/K=8 baseline |
| FDTD steps per config | 3000 | clean FFT |
| Probes per config | N_verts × (Ex, Ey, Ez, Hx, Hy, Hz) + global Ez | full Stokes |
| Workers per box | 16 | both Hetzner boxes |
| Box split | BOX-1: ids 0..299 (odd-balanced); BOX-2: ids 300..599 | both run parallel |
| Total configs | 600 × 4 × 21 = 50,400 | |
| Estimated wallclock | ~3.5 days BOX-1+BOX-2 parallel | 50K configs / (2 × 16 workers) × ~400s/config / 3600 / 24 ≈ 4 days |
| Storage estimate | ~50K configs × ~200KB/config ≈ 10 GB per box | feasible |
| Output dir | `cipher_v12/fdtd_results_t13/fdtd_NNN_<topology>_drive<D>_decoh<DC>.{json,npy}` | NNN = master id |

## Method — definitions

**Comprehensive config** — one (shape_id, drive_idx, decoh_idx) triple. Each emits:
- `meta.json` — shape metadata + drive params + grid params
- `vert_field_E.npy` — (N_verts, N_steps, 3) raw Ex/Ey/Ez time series at vertex probes
- `vert_field_H.npy` — (N_verts, N_steps, 3) raw Hx/Hy/Hz time series at vertex probes
- `vert_spec_E_complex.npy` — (N_verts, N_freq, 3) complex FFT of Ex/Ey/Ez at each probe
- `vert_spec_H_complex.npy` — (N_verts, N_freq, 3) complex FFT of Hx/Hy/Hz at each probe
- `global_field_E_ez.npy` — global Ez trace (for spectrum overview)
- `derived_fingerprint.json` — peak detection + Stokes params + 7-vector decomposition

**Stokes polarization parameters** computed per probe per frequency bin:
- S₀ = |E_x|² + |E_y|² + |E_z|² (total intensity)
- S₁ = |E_x|² − |E_y|² (linear horizontal/vertical)
- S₂ = 2 Re(E_x · E_y*) (linear ±45°)
- S₃ = 2 Im(E_x · E_y*) (circular)

**Compton-radius coordinate** (per R-14 / Section E2): for each shape, r_shape = F_TRUE / F_REF where F_TRUE is the dominant peak frequency at K=2 baseline drive and F_REF is the cell-layer base (octahedron F_TRUE ≈ 1.5 GHz).

**Spiral angle θ_shape** (per R-14): θ = 2π · log_τ_K(r_shape) — the angular position on the K-arity spiral. Computed offline from the K=2 baseline data.

**7-vector decomposition** — apply existing NMF model (rank-7, trained on 27,830 symbol-instances) to per-config power spectrum. Output: 7-coefficient vector (CONCENTRATE, DISTRIBUTE, RADIATE, POLARIZE, TRIANGULATE, CUBIFY, FRUSTRATE).

## Pre-registered predictions

**P1.** All 600 shapes complete FDTD without crash. 10 stella octangula entries (ids 257-266) will FAIL with current convex-hull builder (per `[[gotcha_engine_convex_hull_stella]]`) → require T-16 non-convex builder to land first. **Workaround if T-16 not ready**: skip stella entries (10/600 = 1.7% gap, documented).

**P2.** Each shape's K=2 baseline (decoh=0.30) produces a clean dominant-mode peak in global Ez spectrum. F_TRUE values cluster by topology family.

**P3.** 7-vector NMF coefficients per shape are roughly stable across the 4 drive contexts (geometry-imposed, not drive-imposed); they DRIFT under decoherence sweep within each drive context.

**P4.** Stokes parameter S₃ (circularity) is non-zero only for chiral geometries — antiprism families, helical, twisted prisms. Predicted ~5-10% of shapes show S₃ > 0.1.

**P5.** Per R-14 P7: pairs of shapes with F_TRUE ratio = φⁿ (golden-ratio multiples) appear in different topology families. This is testable from T-13's K=2 baseline output before T-14 launches.

**P6.** R-14 P5 prediction: cell-layer (K=2) vs cluster-layer (K=3) pitch jump 1.266 should manifest as a discrete jump in 7-vector trajectory direction when comparing K=5 drive vs K=8 drive context. Pre-registered: trajectory direction in 7-vector space rotates by ≈ 28° between K=5 and K=8 drives.

## Honest-negative discipline

**F1.** If T-13 completion ratio < 95% (excluding stella), there's a producer bug. Halt and debug.

**F2.** If 7-vector NMF coefficients are NOT geometry-stable across drives (P3 fails), the 7-axis basis may be drive-dependent — refit needed before downstream analysis.

**F3.** If P5 (φⁿ ratios in F_TRUE) doesn't appear, the Compton-spiral hypothesis is wrong — R-12 spiral metric formalization needs re-examination before T-14.

**F4.** If FDTD takes > 600 s/config average (vs 400 s prediction), revise wallclock estimate to ~5 days.

## Dependencies

- Task #10 extdb v2 — DONE 2026-05-15
- T-12 engine v2.1 — engine ALREADY has E+H vector probes per 2026-05-14 (subsumed)
- Task #5 producer refactor — THIS task
- T-16 non-convex builder — required only for stella entries; otherwise skip 10/600
- Hetzner queue capacity — BOX-1 + BOX-2 must finish current queues first

## Sources

- Per-shape Compton-radius framing: questions.txt Section E2, R-14 findings doc 50
- 7-vector basis: `physics/seven_expressions_basis.md`
- Phase-preserving probes: `tpu_resim_engine_v2.py` lines 880-970, finding doc 18, 30, 39
- Producer pattern: `test_polyhedral_5d_k5_drive.py` (existing template)
- Drive ratios: `physics/knacci_rg_flow_results.json` (R-14 output)
- Box assignments: `[[project_hetzner_compute_boxes]]`

## Cross-references

R-14 (provides drive ratios + spiral pitch), R-12 (consumes T-13 K=2 baseline for Compton-radius mapping), T-10 (NMF re-fit on T-13 phase-aware data), T-14 (uses T-13 K=2 fingerprints as cluster-pair inputs), `[[gotcha_c_over_4r_heuristic_wrong]]` (use F_TRUE from cavity_eigenfrequencies.json, not c/(4R)), `[[gotcha_phi_inverts_multi_path]]` (relevant for downstream T-14 analysis, not T-13).
