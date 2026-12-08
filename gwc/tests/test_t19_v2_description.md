---
name: t19-v2-decoh-multiplexed-mode-selection
description: "T-19 v2 SUPERSEDES T-19 v1 (test_t19_description.md). The decoh-multiplexed compute model from architecture doc 06 (primitive_and_substrate_compute_model.md) fundamentally changes what we test. v1 asked whether a fab-fixed cipher-v12-picked per-node geometry rings at its target frequency. v2 asks the load-bearing question for the new compute model: does decoherence level select which of multiple Fibonacci-derivative modes is dominant in a multi-mode cavity? If yes, decoh is a runtime mode-selector primitive — programs use decoh as a programmable instruction and fab complexity collapses from 30 distinct chamber designs per Architecture D to 5 (one per K-band, multi-mode-capable). If no, decoh is just a noise floor and the architecture falls back to fab-fixed per-node geometries (architecture/06's central proposal is invalidated). Three-stage test structure: Stage 1 = analysis-only on T-13 pilot (now) + T-13 full (when complete), tests mode-selection-via-decoh on simple cavities; Stage 2 = new sim with PhC-interior chambers (conditional on Stage 1 PASS); Stage 3 = full 30-node icosidodecahedron-mixer assembly (conditional on Stage 2 PASS). Locked decisions (user, 2026-05-16): 3 modes per chamber, cross-K-band routing via common-substrate cascade + spectral filtering (biology-native), T-13 decoh sweep range reused (21 levels at [0.10, 0.12, ..., 0.50]). Description-only at this stage; Stage 1 analysis launch is a separate decision."
metadata:
  type: simulation_validation
  status: PRE_REGISTERED
  supersedes: test_t19_description.md
  related_test: T-19
  date: 2026-05-16
  parent_thread: Architecture D v1 commit (questions.txt Discussion Log Turns 5-12 + 2026-05-16 lock-in) + decoh-multiplexing reframe (architecture/06)
  precursors:
    - T-13 pilot (already local at data/t13_pilot_results/, 756 OK configs; raw vert_spec_E_complex.npy per config; the data substrate for Stage 1 analysis)
    - T-13 full (running on BOX-2 ~50h remaining; output at /root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_t13_full/; Stage 1 reruns against this when complete)
    - finding 58_v2_t18a_raw_spectra (drive-harmonic-comb subtraction primitive; 63.89% intermediate-decoh peak prevalence; the methodology Stage 1 borrows verbatim)
    - finding 61_cipher_v12_5_pilot_validation (cipher v12 80% catalog-match rate on T-13 pilot; supplies the per-shape Fibonacci-derivative target frequencies for mode-cross-reference)
    - architecture/05_24cell_fibonacci_mixer_architecture.md (Architecture D physical spec; 30-node icosidodecahedron, depth-5 K-ladder x 3 nodes/track)
    - architecture/06_primitive_and_substrate_compute_model.md (compute model + decoh-as-runtime-multiplexer reframe; this test's reason-for-existing)
    - test_t19_description.md (v1, now SUPERSEDED; the fab-fixed per-node-geometry framing this test replaces)
    - T-16 non-convex FDTD builder (finding 53; required for Stage 2 PhC-interior masks)
    - T-18B noise-drive method (broadband Gaussian noise drive; settling diagnostic; F-discovery pre-sweep)
  feeds_into:
    - D-2 through D-9 (downstream Architecture D test arms; Stage 3 IS the v1 primitive validation)
    - Architecture D producer-build (Stage 2/3 producer specs depend on Stage 1 verdict)
    - architecture/06 decoh-multiplexing reframe (Stage 1 falsifies or validates the central proposal)
  pre_registered_before_launch: 2026-05-16
---

## Status

Per `[Test Description First]` protocol: this document is written BEFORE any T-19 v2 code is written and BEFORE any sim or analysis launches. T-19 v2 is the D-1 component test for Architecture D under the decoh-multiplexed compute model (architecture/06).

**v1 supersession.** T-19 v1 (`tests/test_t19_description.md`) is marked SUPERSEDED in same-session edit. v1's premise — that each node is fab-fixed to a cipher v12 per-node selection ringing at one target Fibonacci-derivative frequency — was the architecture-doc-05-original framing. Architecture doc 06 reframed each chamber as multi-mode and proposed decoh as the runtime mode-selector. v2 directly tests that reframe.

## Scope

T-19 v2 supersedes v1 because the decoh-multiplexed compute model from `architecture/06_primitive_and_substrate_compute_model.md` fundamentally changes what we are testing.

v1 asked: does a fab-fixed cipher-picked per-node geometry ring at its target Fibonacci-derivative frequency within FFT-bin precision? (Single-mode-per-chamber model.)

v2 asks: **does decoherence level select which of multiple Fibonacci-derivative modes is dominant in a multi-mode cavity?** (Multi-mode-per-chamber model with runtime decoh as mode-selector.)

If yes (Stage 1 P1 holds): decoh is a programmable instruction. Programs encode "use mode N of chamber K" by setting decoh per primitive. Fab complexity collapses from 30 distinct chamber designs per Architecture D primitive (30 nodes x 1 cipher-pick each) to **6 distinct fabricated parts** total (5 chamber designs, one per K-band + 1 mixer). The architecture/06 central proposal is validated and the decoh-multiplexing path is open for v2/v3 of the substrate.

If no (Stage 1 P3 triggers): decoh is just a noise floor. Cavities must be fab-tuned to single eigenfrequencies and the architecture falls back to v1's fab-fixed per-node cipher selection (30 cipher picks). Architecture doc 06's central proposal is invalidated. Architecture doc 05 stands.

v2 is the load-bearing test for which of those worlds we live in.

## Three-stage test structure

Stage 1 is analysis-only on existing T-13 data; Stages 2 and 3 launch only on the prior stage's PASS verdict.

| Stage | Substrate | Trigger | Cost | Decision gate |
|---|---|---|---|---|
| **Stage 1** | T-13 pilot + T-13 full (simple convex cavities, no PhC interior) | Stage 1 launched immediately on this pre-registration's acceptance | local analysis only (no sim launch) | If Stage 1 PASS (P1, P4, P5) -> Stage 2 launches. If Stage 1 FAIL (P3) -> Architecture D returns to v1 fab-fixed framing; architecture/06 invalidated. |
| **Stage 2** | New sim: PhC-interior chambers (homogeneous hex first; heterogeneous deferred to Stage 3) | Conditional on Stage 1 PASS | ~10-15 h single-box at 16 workers (analogous to T-19 v1 budget; 63 configs scope) | If Stage 2 PASS (P6) -> Stage 3 launches. If Stage 2 FAIL -> PhC complexity breaks mode-selection; revert to simple-cavity Architecture D v1. |
| **Stage 3** | New sim: 30-node icosidodecahedron-mixer assembly (Architecture D primitive) | Conditional on Stage 2 PASS | Producer rebuild; multi-node mask construction; substantially larger than Stages 1-2 | If Stage 3 PASS -> Architecture D primitive validated at full scope; D-2 through D-9 launch with v2's mode-selection assumption baked in. |

## Pre-registered predictions

### Stage 1 predictions (analysis on T-13 simple-cavity data)

**P1 (PASS).** Across **>= 30% of (cavity, K-drive) pairs** in T-13 data (post drive-harmonic-comb subtraction per finding 58_v2 methodology), the **dominant Fibonacci-derivative mode in the off-comb spectrum shifts when decoh varies through the ENAQT sweet-spot range** ([0.14, 0.30] per finding 58_v2 medians). "Dominant" = largest residual amplitude after comb subtraction. "Shift" = the argmax bin in the residual spectrum lands on a different Fibonacci-derivative target between low decoh (<= 0.20) and high decoh (>= 0.30) for the same cavity + K-drive pair. The 30% threshold mirrors finding 58_v2's pre-registered threshold (which read out at 63.89% on the integrated-eta observable; mode-selection is a stricter observable, so 30% is the conservative bar).

**P2 (PARTIAL).** Mode-selection prevalence in [10%, 30%) — the sweet spot exists but is narrow or only manifests on a subset of cavity shapes / K-bands. Stage 2 launches on Stage-1 PARTIAL with a narrowed shape/K-band scope.

**P3 (FAIL).** Mode-selection prevalence < 10%. The dominant residual peak is decoh-independent across cavities. **Decoh-multiplexing is falsified at the substrate level.** Architecture doc 06's central proposal does not hold; revert to architecture doc 05's fab-fixed per-node selection framing. No Stage 2 launch.

**P4 (mode count).** **Each cavity supports >= 3 Fibonacci-derivative modes above the off-comb noise floor** (2 x off-comb median, same null guard as finding 58_v2) with the drive-harmonic-comb subtraction primitive applied. "Fibonacci-derivative mode" = a peak in the residual (off-comb) spectrum within FFT-bin tolerance (~0.1 GHz) of one of the cavity's K-band Fibonacci-derivative target frequencies (looked up from cipher v12 catalog per shape). Reported per cavity; threshold passes if **>= 70% of cavities show 3+ such peaks above floor at decoh = 0.30** (the T-18B/T-13 mid-decoh reference point).

**P5 (selectivity).** **Mode transitions between decoh levels are reasonably sharp, not gradual blur.** Operationalized: for each (cavity, K-drive) pair classified as showing mode-selection under P1, the decoh range over which the dominant mode swaps is <= 6 sweep indices wide (corresponding to <= 0.12 in decoh — about a quarter of the sweep range). **Additionally: the transition decoh is shape-dependent** (different cavities transition at different decoh values), indicating that geometric coupling to mode structure — not a global decoh threshold — is what drives the swap. Verified by computing the std-dev of transition-decoh across cavities; **transition-decoh std-dev >= 0.04** (= 2 sweep bins) is the pass threshold.

### Stage 2 prediction (PhC-interior sim)

**P6 (PhC robustness).** PhC-interior chamber maintains the mode-selection-via-decoh property observed in Stage 1 simple cavities. Pass criterion: P1's prevalence rate measured on the Stage-2 PhC dataset is within a factor of 2 of the Stage-1 rate measured on the same cavity outer shell (the Stage-1 reference cavity is the same Pentagonal Bipyramid id=8 used as Stage-2 outer shell). PhC complexity may attenuate the effect, but it must not wash it out entirely.

### Stage 3 prediction (full primitive)

Stage 3 predictions deferred to a Stage-3 sub-description; this v2 document pre-registers the Stage 3 scope but the specific prediction text depends on Stage 2 outcomes (which K-bands transferred cleanly, which need re-tuning, how many modes per chamber were validated). Stage 3 description will land before Stage 3 launch as a separate pre-registration document under this same T-19 v2 umbrella.

## Honest-negative protections (F-cases)

**F1 (Stage 1 P3 triggers — decoh-multiplexing falsified).** If Stage 1 prevalence < 10%, the decoh-multiplexed compute model from architecture/06 does NOT hold at the substrate level. Architecture D returns to the v1 fab-fixed per-node cipher selection framing (30 cipher picks per primitive, ~30 distinct chamber designs). Architecture/06's central proposal is invalidated and the document is marked SUPERSEDED. Stages 2 and 3 do NOT launch. Downstream Architecture D test arms D-2 through D-9 launch only after T-19 v1's pre-registered predictions are re-validated under the fab-fixed framing (which may require a separate T-19 v3 pre-registration).

**F2 (P4 fails — cavities don't support 3+ modes above floor).** If < 70% of cavities show 3+ Fibonacci-derivative modes above the off-comb noise floor at decoh = 0.30, the substrate physics does not support 3-mode operation at the modes-per-chamber count the user locked. Mode count is re-opened: candidate revisions are 2-modes-per-chamber (which limits the architecture's Fibonacci derivative reach within a K-band) or relax the threshold to "Fibonacci-derivative-adjacent" peaks (which weakens the mode-targeting claim). User decision required before Stage 2.

**F3 (P5 fails — transitions are gradual blur, not sharp; or transition-decoh is shape-independent).** If mode transitions span > 6 sweep indices (gradual blur) OR transition-decoh std-dev across cavities is < 0.04 (= 2 sweep bins, i.e., a global decoh threshold rather than shape-dependent), decoh-as-selector is not usable as a clean programming primitive. Even if P1 prevalence is high, the selector lacks the precision needed for runtime-controlled mode targeting. Architecture/06 is partially validated (mode-selection exists) but the runtime-multiplexer claim fails. Reconsider whether decoh should be used at all as a programming primitive; fallback is decoh-as-fab-time-tuning (each chamber fabbed at a fixed decoh-like loss).

**F4 (Stage 2 P6 fails — PhC interiors break mode-selection).** If Stage 2 prevalence is < 50% of Stage 1 prevalence on the matched outer shell, PhC interiors wash out the mode-selection-via-decoh effect. Architecture D loses the multi-scale resonance claim from architecture/05 (point 3 of "What this would establish if validated"). Fallback: simple-cavity nodes only (no PhC interior); Architecture D primitive is single-scale per node; Stages 3 launches with simple-cavity nodes only.

**F5 (methodology bug check).** Confirm drive-harmonic-comb subtraction primitive is correctly applied per finding 58_v2 (mask radius 2 bins = +/-0.20 GHz, mask DC bins 0+1, mask k*f_drive for k=1..N_harm). Confirm Stage 1 is analyzing **off-comb residual peaks**, NOT drive-imprinted summary peaks (the T-13 pilot bug that v1 finding 58 hit). Implementation requirement: Stage 1 analysis script must produce a sanity-check output showing the per-config drive-fundamental bin position alongside the residual-peak bin position, with a hard assertion that residual-peak bin is at least 5 bins away from any masked bin. If the assertion fails on any config, Stage 1 aborts with a methodology-bug-fix gate; finding 58_v2's gotcha is not re-introduced.

## Method — Stage 1 (analysis-only on T-13 data)

### Data sources

| Dataset | Location | Status | Configs |
|---|---|---|---|
| T-13 pilot | `data/t13_pilot_results/` (local mirror of BOX-2 `cipher_v12/fdtd_results_t13_pilot/`) | local, available now | 756 OK (9 shapes x 4 K-drives x 21 decoh) |
| T-13 full | BOX-2 `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_t13_full/` | running on BOX-2, ~50h remaining | 300 shapes x 4 K-drives x 21 decoh = 25,200 expected configs |

Stage 1 launches first against the **pilot** (immediately available; same dataset finding 58_v2 used). When T-13 full completes, **Stage 1 reruns against the full dataset** and the comparison is reported (see "Comparison runs within Stage 1" below).

### Per-config processing pipeline

For each (cavity, K-drive, decoh) tuple in the dataset:

1. **Load** `vert_spec_E_complex.npy` (shape: n_probes x 751 x 3). This is the per-vertex complex spectrum across the 0..76.34 GHz FFT band (bin width 0.10179 GHz).
2. **Compute per-probe magnitude spectrum**: `sqrt(|Ex|^2 + |Ey|^2 + |Ez|^2)` per (probe, bin). Average over probes -> shape (751,). (Same primitive as finding 58_v2 method definition.)
3. **Apply drive-harmonic-comb subtraction**: build boolean mask, `mask=False` within +/-2 bins of `k * f_drive` for `k = 1..N_harm = floor(76.34 / f_drive)`; also mask DC bins (idx 0, 1). Zero out masked bins in the per-probe-magnitude spectrum.
4. **Identify top 3 non-drive-harmonic peaks** in the residual (off-comb) spectrum. Peak-find using a local-max criterion (peak > 2 bins on either side; peak amplitude > 2 x off-comb median noise floor, matching the finding 58_v2 null-guard). Sort by amplitude; take top 3.
5. **Cross-reference top 3 peaks to expected Fibonacci-derivative target frequencies** for the cavity's K-band assignment. Cipher v12 supplies the per-shape Fibonacci-derivative catalog (finding 61_cipher_v12_5_pilot_validation supplies the lookup table for the 9 pilot shapes; for T-13 full this extends to 300 shapes via the cipher v12 catalog). A peak is "Fibonacci-derivative" if it lies within 1 FFT bin (+/-0.10 GHz) of a target frequency for this cavity's K-band.

### Per-cavity tracking

For each cavity (across the 21 decoh sweep, fixed K-drive):

6. **Identify dominant Fibonacci-derivative mode per decoh level**: of the 3 top peaks, which one is largest in amplitude AND is classified as Fibonacci-derivative? Record its target Fibonacci-derivative label (e.g., F_5, F_6, F_7 in this K-band's catalog) per decoh level.
7. **Classify the (cavity, K-drive) pair's decoh-vs-dominant-mode pattern** as one of:
   - **monotone-fixed**: same Fibonacci-derivative is dominant across all 21 decoh levels (no mode-selection).
   - **mode-swap**: the dominant Fibonacci-derivative changes between low decoh (idx <= 5, decoh <= 0.20) and high decoh (idx >= 10, decoh >= 0.30). This is the P1-positive case.
   - **monotone-decay**: dominant peak shrinks to noise floor at some decoh threshold and no swap occurs (no mode-selection; possibly indicates Stage 1 P3 for this pair).
   - **other**: any other pattern (e.g., 3-way swap, swap-and-back, etc.). Reported for follow-up.

### Aggregate prevalence

8. **Compute fraction of (cavity, K-drive) pairs classified as mode-swap.** This is the P1 observable.
9. **Stratify by K-band, by shape, by drive frequency** to identify which conditions favor mode-selection. Reported in K-stratified, shape-stratified, and (K, shape)-joint tables (same format as finding 58_v2).
10. **Compute transition-decoh per mode-swap pair**: the decoh index at which the dominant Fibonacci-derivative changes. Std-dev of this across pairs is the P5 selectivity check.

### Outputs (Stage 1)

- `analyses/t19_v2_stage1/mode_selection_per_config.json` — long-format, per-config classifications.
- `analyses/t19_v2_stage1/mode_selection_by_pair.json` — per-(cavity, K-drive)-pair classifications.
- `analyses/t19_v2_stage1/prevalence_summary.json` — overall + by-K + by-shape prevalence rates.
- `analyses/t19_v2_stage1/transition_decoh_distribution.json` — transition-decoh per pair, std-dev, shape-stratified.
- `analyses/t19_v2_stage1/sanity_check_drive_residual_separation.json` — F5 methodology-bug check output.
- `analyses/t19_v2_stage1/summary.md` — human-readable verdict (P1 / P2 / P3) + by-K + by-shape headlines.

## Method — Stage 2 (PhC-interior sim, conditional on Stage 1 PASS or PARTIAL)

### Geometry construction

- **Outer shell**: Pentagonal Bipyramid (cipher v12 master.json id = 8), 5 cm cavity scale (radius 0.05 m), matching T-13 / T-18B convention and T-19 v1 default. (v1 noted the "id 18" -> id 8 typo correction; v2 inherits the correction. Pentagonal Bipyramid is the intended shape per finding 61: CN=7, sph=0.900, harmonics {2,5,7}.)
- **Interior lattice**: **homogeneous hexagonal photonic crystal honeycomb** (homo-PhC only in Stage 2). Heterogeneous interior is **deferred to Stage 3** under the decoh-multiplexed framing — the whole point of decoh-multiplexing is that we don't need heterogeneous interiors to get per-Fibonacci-derivative precision; if Stage 2 validates mode-selection on homo-PhC, heterogeneous interiors become unnecessary (architecture/06 fab-implications table: ~5 distinct fab designs, not the 60 in architecture/05's v1).
- **Hex lattice pitch**: chosen so the hex-lattice bandgap center sits in the upper half of the broadband drive window (a ~= 1.5 mm -> bandgap center ~7-10 GHz at typical PhC dielectric contrast 11.6:1 Si:air). Final value locked at producer-build per cipher v12 catalog match for the cavity's K-band Fibonacci-derivative target.

### Drive

- **3 photon entry ports** on shell boundary at distinct positions (polar apex + 2 equatorial vertices at 144 deg offset on Pentagonal Bipyramid), same as T-19 v1.
- **Drive type**: common bandlimited Gaussian noise across all 3 entry ports, T-18B style. All 3 ports receive same noise realization (common-mode noise drive).
- **Drive bandwidth**: F_TRUE x {0.5, 1, 1.5, 2}. F_TRUE per arm from F-discovery pre-sweep (Pentagonal Bipyramid not in `cavity_eigenfrequencies.json`, per gotcha_c_over_4r_heuristic_wrong).

### Probes

- **8 sensor probes per chamber**: 1 at geometric center + 7 at shell vertices (5 equatorial + 2 polar), matching T-19 v1 vertex+center layout. Additional **sub-probes near hex lattice sites** inside the PhC (count locked at producer-build; up to 6 additional probes depending on lattice geometry, same probe budget as T-19 v1 arm 19b).
- Probe placement collision rule: if a vertex probe and a lattice probe collide within 1 grid cell, vertex probe takes precedence and lattice probe shifts to next-nearest lattice center.

### Settling

- **>= 10000 timesteps** post-transient (per T-18B Q-vs-window caveat; longer than T-19 v1's 5000-timestep floor because Stage 2 must resolve mode-swap signatures cleanly, not just amplitude differences).
- Settling-diagnostic Pearson r between two halves of the post-transient window > 0.85 required before per-config result is accepted.

### Decoh sweep

- **21 levels [0.10, 0.12, ..., 0.50]** — reused from T-13 pilot and T-13 full, locked by user 2026-05-16.

### Per-config analysis

- Repeat the Stage 1 analysis pipeline (drive-harmonic-comb subtraction; top-3 residual peak identification; Fibonacci-derivative cross-reference; per-decoh dominant-mode tracking; mode-swap classification).
- **Compare** Stage 2 PhC-interior prevalence to Stage 1 simple-cavity prevalence on the matched Pentagonal Bipyramid shape and K-band.

### Outputs (Stage 2)

- `cipher_v12/fdtd_results_t19_v2_stage2/fdtd_NNN_decohDC.{json,npy}` — per-config FDTD outputs.
- `analyses/t19_v2_stage2/mode_selection_per_config.json` + `mode_selection_by_pair.json` + `prevalence_summary.json` + `summary.md` — same structure as Stage 1.
- `analyses/t19_v2_stage2/phc_vs_simple_cavity_comparison.md` — direct comparison of Stage 2 PhC results to Stage 1 matched-shape results.

## Method — Stage 3 (full primitive, conditional on Stage 2 PASS)

### Scope

Stage 3 builds and tests the full 30-node icosidodecahedron-mixer assembly per architecture/05 — Architecture D v1 primitive. This is the substrate-validation test under the decoh-multiplexed framing.

### Geometry construction

- **30 input nodes**: 5 K-bands x 2 signs x 3 nodes/track = 30. Each node is a PhC-interior chamber (Stage 2-validated design, per-K-band: 5 distinct chamber designs, one per K-band). Antipodal-axis-ring placement carries Fib / anti-Fib sign opposition (anti-Fib = pi-phase-shifted drive on the same physical chamber).
- **6 distinct fabricated parts total**: 5 chamber designs (one per K-band) + 1 icosidodecahedron mixer. Decoh-multiplexed: per-node Fibonacci-derivative-target selection is runtime-set via decoh, not fab-fixed.
- **Central mixer**: icosidodecahedron from cipher v12 catalog (30 vertices, 60 edges, 32 faces).
- **Wiring**: each of 30 nodes -> one icosidodecahedral vertex. 10 three-fold rotation axes carry the 10 K-band-sign tracks; antipodal axis pairs carry Fib / anti-Fib sign opposition; 3 vertices per axis ring carry the 3 consecutive Fibonacci derivatives.

### Cross-K-band routing (LOCKED 2026-05-16: common-substrate cascade with spectral filtering)

User decision (2026-05-16): **option 3 = common-substrate cascade with spectral filtering** is the v2 commitment for cross-K-band routing. Biology-native: K-bands share substrate; separation happens via spectral readout, not physical isolation. Implementation:

- All 5 K-band chambers share the same physical substrate (one common 3D dielectric region containing 30 chambers).
- Cross-K-band coupling happens through substrate (no isolation walls between K-bands).
- Readout at icosidodecahedron face centers applies spectral filtering: each face-center probe records the full broadband response; per-K-band output extracted post-hoc by FFT band-filtering.
- This contrasts with option 1 (physical isolation per K-band, isolated chambers + dedicated waveguides) and option 2 (orthogonal substrates, one per K-band, stacked).

### Drive

- **30 input ports** across 30 nodes (one entry port per node, simplification from Stage 2's 3-per-node for tractability at full-substrate scale; per-node port-count revisited in Stage 3 sub-description).
- **Input pattern**: sweep across **N input patterns** (specific N locked in Stage 3 sub-description; user gate on input-pattern set).
- **Decoh per primitive**: sweep across 21 levels [0.10, 0.12, ..., 0.50] independently per primitive (i.e., decoh is a per-node parameter, not a global parameter). For Stage 3 v1, simplification: same decoh on all 30 nodes per cycle (a "global decoh" sweep), with per-node-independent decoh deferred to Stage 3 v2.

### Probes

- **32 readout points at icosidodecahedron face centers**: 20 triangular face centers + 12 pentagonal face centers. All 32 read simultaneously per cycle.

### Per-config analysis

- For each (input pattern, decoh) tuple: record 32-dim complex output vector.
- Validate: does the full primitive map input -> output through decoh-controlled mode selection? Specifically: does varying decoh (at fixed input pattern) produce a structured output-space trajectory (not random)? Does the trajectory correspond to the per-node mode-swap pattern observed in Stages 1 and 2 (i.e., the substrate-level effect is the composition of per-node effects)?

### Outputs (Stage 3)

- `cipher_v12/fdtd_results_t19_v2_stage3/fdtd_pattern_NN_decohDC.{json,npy}` — per-config FDTD outputs.
- `analyses/t19_v2_stage3/output_vector_trajectories.json` — per-input-pattern output trajectory across decoh sweep.
- `analyses/t19_v2_stage3/primitive_validation_summary.md` — substrate-level validation verdict.

### Stage 3 producer is a fundamentally different sim than Stages 1-2

Stages 1-2 simulate ONE chamber at a time (single FDTD volume, single mask, single material). Stage 3 simulates 30 chambers + 1 mixer in a shared volume with cross-K-band coupling. **Stage 3 requires a new producer build** (not incremental on Stage 2's single-chamber producer). User decision required before Stage 3 launch: producer architecture (single-volume 30-chamber + mixer mask, or multi-volume with explicit cross-volume coupling). Recommended: **new producer**, per user-spec note.

## Parameters table (reproducibility)

### Stage 1 (analysis-only)

| Parameter | Value | Source |
|---|---|---|
| Date | 2026-05-16 (pre-registration) | this session |
| Pilot data root | `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/t13_pilot_results/` (366 MB) | mirror of BOX-2 fdtd_results_t13_pilot, pulled 2026-05-15 |
| Full data root | `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_t13_full/` (BOX-2) | T-13 full producer, ~50h remaining 2026-05-16 |
| Pilot configs | 756 (9 shapes x 4 K x 21 decoh) | T-13 producer |
| Full configs | 25,200 expected (300 shapes x 4 K x 21 decoh) | T-13 producer |
| Drive contexts | K in {2, 3, 5, 8} | T-13 DRIVE_CONTEXTS |
| Decoh sweep | 21 levels (0.10, 0.12, ..., 0.50) | T-13 pilot convention; locked by user 2026-05-16 |
| FFT bin width | 0.10179 GHz (n_freq=751 over 0..76.34 GHz) | T-13 producer npy outputs |
| Mask radius | 2 bins = +/-0.20 GHz around each k*f_drive | finding 58_v2 |
| Comb bandwidth | f_drive x {1, 2, ..., floor(76.34 / f_drive)} | finding 58_v2 |
| Per-probe magnitude | sqrt(|Ex|^2 + |Ey|^2 + |Ez|^2) | finding 58_v2 |
| Off-comb noise floor | 2 x median of unmasked bins | finding 58_v2 null guard |
| Top-N peaks | 3 (matches locked decision "3 modes per chamber") | user lock 2026-05-16 |
| Fibonacci-derivative target tolerance | 1 FFT bin (+/-0.10 GHz) | this test |
| Cipher v12 catalog | `cipher_v12/master.json` + per-shape Fibonacci-derivative lookup from finding 61 | finding 61 |
| Output dir | `analyses/t19_v2_stage1/` | this test design |

### Stage 2 (PhC-interior sim, conditional)

| Parameter | Value | Source |
|---|---|---|
| Engine | `tpu_resim_engine_v2.EMFDTD3DMaterial` | engine_v2 (2026-05-14) |
| Shape source | `geometric_master_database_extended_v2.json` | task #10 |
| Default shape | id = 8 (Pentagonal Bipyramid) | finding 61 + T-19 v1 |
| Grid | 128^3 (NX = 128) | T-13 / T-18B baseline |
| Cavity radius | 0.05 m | T-13 / T-18B baseline |
| dt | engine-derived (~6 ps) | engine_v2 default |
| N_STEPS | 10000 (extend to 20000 if Q >= 5000) | T-18B settling protocol |
| Transient discard | first 1000 steps | T-18B convention |
| Sample every | 2 | T-13 / T-18B convention |
| Interior lattice | homogeneous hexagonal honeycomb (homo-PhC only in Stage 2) | this test, decoh-multiplexing framing |
| Hex lattice pitch | a ~= 1.5 mm (locked at producer-build for K-band match) | photonic-crystal bandgap estimate |
| Drive type | bandlimited Gaussian noise, common across 3 ports | T-18B style |
| Drive bandwidth | F_TRUE x {0.5, 1, 1.5, 2} | per-arm F-discovery |
| Drive amplitude | matched (J0 = 1.0) | T-13 / T-18B convention |
| Decoh sweep | 21 levels (0.10, 0.12, ..., 0.50) | locked by user 2026-05-16 |
| Photon entry ports | 3 (polar apex + 2 equatorial vertices at 144 deg) | T-19 v1 |
| Probes | 8 vertex-and-center + up to 6 hex-lattice sub-probes | T-19 v1 arm 19b |
| F_TRUE source | F-discovery pre-sweep | gotcha_c_over_4r_heuristic_wrong + T-18B |
| Output dir | `cipher_v12/fdtd_results_t19_v2_stage2/` | this test design |
| Total configs | 21 decoh x 1 shape x 1 arm = 21 configs (small; PhC homo-only) | sweep design |
| Estimated wallclock | ~5-7 h single-box at 16 workers (21 configs x ~400-700 s/config / 16) | T-13 throughput baseline; PhC interior adds ~50% overhead |

### Stage 3 (full primitive, conditional)

Stage 3 parameter table deferred to Stage 3 sub-description; depends on Stage 2 results (which K-bands transferred cleanly, hex pitch per K-band, per-node port count).

## Comparison runs within Stage 1 (sample-size dependence check)

Stage 1 runs twice: once on T-13 pilot (immediately available, 756 configs / 9 shapes), once on T-13 full when complete (25,200 configs / 300 shapes).

| Run | Substrate | Configs | When |
|---|---|---|---|
| **Stage 1a** | T-13 pilot (9 shapes x 4 K x 21 decoh) | 756 | launches on this pre-registration's acceptance |
| **Stage 1b** | T-13 full (300 shapes x 4 K x 21 decoh) | 25,200 | launches when T-13 full completes on BOX-2 (~50h from 2026-05-16) |

**Comparison observable**: does the P1 prevalence rate change with sample size?

- If Stage 1a prevalence approx-equals Stage 1b prevalence: the test is sample-size-saturated; the 9-shape pilot is representative of the 300-shape catalog.
- If Stage 1b prevalence > Stage 1a (more cavities found showing mode-swap): the pilot understated the effect; the broader cavity catalog reveals more mode-selection-friendly shapes.
- If Stage 1b prevalence < Stage 1a: the pilot was a favorable subset; the effect is rarer in the broader catalog. **Stage 2 launch decision uses Stage 1b prevalence**, not Stage 1a.

This comparison directly tests whether the 9-pilot result is statistical-power-limited — a known concern (finding 58_v2's per-K breakdown rests on n=9 curves per stratum, wide confidence intervals).

## Sources

- **Architecture D v1 commit:** `architecture/05_24cell_fibonacci_mixer_architecture.md` — Default v1: 30-node icosidodecahedron, depth-5 K-ladder x 3 nodes/track. Lists D-1 through D-9 test arms; T-19 v2 is the D-1 component under the decoh-multiplexed framing.
- **Decoh-multiplexed compute model:** `architecture/06_primitive_and_substrate_compute_model.md` — primitive-vs-substrate framing; decoh as runtime mode-selector multiplexer; fab implications (5 designs vs 30 per architecture). This document is the direct cause of T-19 v2 superseding v1.
- **T-19 v1 (SUPERSEDED):** `tests/test_t19_description.md` — the fab-fixed per-node-cipher-selection framing this test replaces.
- **Cipher v12 validation:** `findings/61_cipher_v12_5_pilot_validation.md` — 80.0% catalog-match rate on T-13 pilot 10-id set; supplies per-shape Fibonacci-derivative target frequencies for Stage 1's mode cross-reference step.
- **ENAQT empirical support / drive-harmonic-comb subtraction primitive:** `findings/58_v2_t18a_raw_spectra.md` — 23/36 = 63.89% intermediate-decoh peak prevalence; mask radius 2 bins; per-probe magnitude spectrum methodology. Stage 1 borrows this primitive verbatim.
- **T-13 pilot data:** `data/t13_pilot_results/` (local mirror, 366 MB; 9 shapes x 4 K x 21 decoh = 756 OK configs). Stage 1a substrate.
- **T-13 full sweep:** BOX-2 `cipher_v12/fdtd_results_t13_full/` (running 2026-05-16; ~50h remaining; 300 shapes x 4 K x 21 decoh expected). Stage 1b substrate.
- **T-16 non-convex builder:** `tests/lookup_findings/53_non_convex_builder_2026-05-15.md` — Moller-Trumbore parity for manifold non-convex; convex-decomposition for non-manifold compounds. Required for Stage 2 PhC-interior mask construction.
- **T-18B noise-drive method:** `tests/test_t18b_description.md` — bandlimited Gaussian noise drive; settling diagnostic; F-discovery pre-sweep. Stage 2 inherits this drive method.
- **F_TRUE source priority:** `cipher_v12/cavity_eigenfrequencies.json` — 5 tabulated geometries (Pentagonal Bipyramid NOT included; F-discovery required at Stage 2 producer-build).
- **Engine v2:** `tpu_resim_engine_v2.EMFDTD3DMaterial` — phase-preserving E+H vector probes, finite-sigma + Drude support, landed 2026-05-14.
- **Classical-EM Hilbert space:** Jackson, *Classical Electrodynamics* — cavity-mode Hilbert space foundation for the operator-network compute model in architecture/06.
- **Reservoir computing:** Jaeger 2001 GMD Tech Report; Maass et al. 2002 Neural Computation 14:2531 — operator-network compute precedent the decoh-multiplexed model borrows from.
- **Photonic crystals:** Yablonovitch 1987 Phys Rev Lett 58:2059; Krauss 2003; Notomi 2008 Rep Prog Phys 73:096501 — Stage 2 hex-PhC interior physics.

## Cross-references to memory

Same set as architecture/06 (the parent compute-model document):

- `[[project_gwc_nature_information_paradigm]]` — foundational thesis; T-19 v2 is the smallest test that Architecture D's decoh-multiplexed compute primitive realizes nature's information paradigm.
- `[[project_harmonic_compute_paradigm_clean_room]]` — analog-purity constraint; decoh-as-runtime-multiplexer is a non-gate primitive consistent with clean-room.
- `[[project_biology_as_compiler_template]]` — biology compiler template; decoh-multiplexed framing is hair-cell-tonotopy-like (universal cell, context-tuned).
- `[[project_meta_fibonacci_cycles]]` — K-nacci recurrence math underlying Fibonacci-derivative target frequencies.
- `[[project_drive_comb_subtraction_t18a_reversal]]` — drive-harmonic-comb primitive Stage 1 borrows verbatim.
- `[[project_completion_latch_primitive]]` — related memory primitive direction; decoh-multiplexed mode-selector is a different primitive class.
- `[[project_glass_plasma_coupling_node]]` — plasma phasing as runtime decoh modulator candidate (us-switchable Q).
- `[[gotcha_c_over_4r_heuristic_wrong]]` — F_TRUE source priority for Stage 2 producer-build.
- `[[feedback_verify_summary_stats_against_raw]]` — Stage 1 uses per-probe raw complex spectra (not summary scalars), per the methodology that finding 58_v2 established.
- `[[feedback_findings_documentation_protocol]]` — Sources + cross-refs structure used here.
- `[[project_hetzner_compute_boxes]]` — BOX-1 / BOX-2 availability for Stage 2 / Stage 3 sim launches (Stage 1 is local-only).

## Decisions made during pre-registration

These are surfaced for user review. Recommendations in parentheses.

1. **Run Stage 1 on pilot now vs. wait for T-13 full?** (Recommend: run on pilot now, augment with full when available.) Pilot is already local (366 MB); analysis is read-only; no compute cost. Running on pilot now provides an immediate Stage 1 verdict and a sample-size-dependence baseline when full lands.

2. **Is the 30% P1 threshold the right value?** (Recommend: same as T-18A v2 used.) Finding 58_v2 used 30% threshold on the simpler eta_v2 observable (which read 63.89%). Mode-selection is a stricter observable (requires a swap, not just a non-monotonic curve), so 30% is the conservative carry-over. The P2 PARTIAL band [10%, 30%) gives room for narrow-but-real effects.

3. **Include hetero-PhC arm in Stage 2 or defer to Stage 3?** (Recommend: defer; Stage 2 is homo-PhC only.) The whole motivation of decoh-multiplexing is to ELIMINATE the need for heterogeneous interior (per architecture/06's fab-implications table). Testing hetero-PhC at Stage 2 reintroduces the architecture/05-original framing that architecture/06 explicitly supersedes. Defer hetero-PhC comparison to Stage 3 (as part of "does the 30-node primitive validate without per-node fab differences?").

4. **Does Stage 3 need a new producer or can it be incremental on Stage 2?** (Recommend: new producer.) Primitive assembly is a fundamentally different sim than single chamber: 30 chambers + 1 mixer in shared substrate, cross-K-band coupling, 32-probe readout. Stage 2's single-chamber producer is not extendable; Stage 3 producer is a clean rewrite. User-spec note already flagged this; recommendation confirms.

5. **Stage 2 launches on Stage 1 PASS or also on Stage 1 PARTIAL?** (Recommend: launch on PASS; on PARTIAL, narrow scope.) On Stage 1 PARTIAL (P2 prevalence in [10%, 30%)), the narrowed Stage 2 scope is: build Stage 2 cavities only for the K-bands and shape families that DID show mode-selection in Stage 1. This avoids spending Stage-2 compute on cavities where the simple-cavity test already showed no effect.

6. **Stage 3 scope is pre-registered here but specific Stage 3 predictions deferred to a Stage 3 sub-description.** (No recommendation; this is an explicit scope choice.) The Stage 3 prediction text depends on Stage 2 outcomes (which K-bands transferred cleanly, how many modes per chamber were validated, what input patterns the user wants to sweep). Locking Stage 3 prediction text now would either be too vague to test or risk pre-registration drift when Stage 2 lands.

7. **Stage 1 is methodology-bug-gated (F5).** The drive-harmonic-comb subtraction must be verified per-config before mode-selection classification is accepted. This is a hard assertion in the Stage 1 producer; failure of the assertion aborts Stage 1. Recommendation: this is non-optional; the T-13 pilot bug that v1 finding 58 hit was the drive-imprint-on-summary-stats; finding 58_v2's reversal proved methodology is load-bearing on this dataset.

## NOTE - 2026-05-16 scope expansion (Stage 2 includes hetero-PhC arm 2c)

Original v2 description (above) deferred heterogeneous-PhC interior to Stage 3 because Stage 2's budget was sized for homo-PhC only on a single shape. After Stage 1 PARTIAL verdict (`findings/63_t19_v2_stage1_mode_selection.md`), the user narrowed Stage 2 to K=2 and K=8 only (the two K-bands that showed mode-selection at 55.6% prevalence each; K=3 and K=5 lag at 11.1%). The K-band narrowing reduced Stage 2 config count enough to absorb the hetero-PhC arm WITHIN Stage 2 budget. User authorization (2026-05-16): "narrowed K-bands gave us budget" -> include 2c heterogeneous-PhC arm in Stage 2.

Stage 2 scope as actually launched (revised 2026-05-16):

- **Shapes**: 4 (Cuboctahedron id=17, Pentagonal Bipyramid id=8, Icosahedron id=16, tetra_sp3_distorted id=584) - Stage 1's top-4 mode-swap winners (75%, 25%, 50%, 50% prevalence). Pentagonal Bipyramid retained as the doc-05 default v1 outer-shell anchor even though its Stage-1 prevalence is mid-pack (25%); pre-registered shape for P6's matched-shape comparison.
- **K-drives**: 2 (K=2 and K=8 only; K=3 and K=5 deferred).
- **Chamber variants**: 3 per shape:
  - **2a** simple cavity (no PhC interior; baseline matched to Stage 1).
  - **2b** homogeneous hexagonal honeycomb PhC interior (the v2-description-original Stage 2 scope).
  - **2c** heterogeneous PhC interior - cipher v12 picks 3 lattice constituents per chamber (rod-diameter variations sized to the shape's catalog harmonics; e.g. Cuboctahedron harmonics {2,3} -> 2-constituent rod pattern; Icosahedron {2,3,5} -> 3-constituent; etc.). Heterogeneity test arm originally pre-registered for Stage 3; brought forward.
- **Decoh sweep**: 21 levels [0.10..0.50] unchanged.
- **Total configs**: 4 shapes x 2 K-drives x 3 variants x 21 decoh = **504 configs**.
- **Expected wallclock**: ~7-10 min on BOX-1 at 8 workers (~7-15 s/config; PhC variants add ~50% over simple-cavity baseline).

**Hetero-PhC arm (2c) interpretation under decoh-multiplexing framing.** If 2c shows comparable or higher mode-selection prevalence than 2b, that's evidence that hetero-PhC ENHANCES mode-targeting (which would still allow architecture/06's 5-fab-design path because hetero-pattern can be a per-K-band fab-fixed feature). If 2b == 2c, hetero-PhC is unnecessary (architecture/06's central simplification stands). If 2c << 2b, hetero-PhC destroys mode-selection and architecture/06's framing is preferred.

Stage 3 description revision: hetero-PhC moves from "Stage 3 includes heterogeneous comparison" to "Stage 3 selects the Stage-2-winning PhC variant per K-band." The pre-registered Stage 3 scope (full 30-node primitive) is unchanged.

## Out of scope (explicit)

- **DO NOT launch any sim from this drafting work.** Sim launch is a separate decision. Stage 2 and Stage 3 sims are gated on Stage 1 verdict + user gate.
- **DO NOT launch Stage 1 analysis from this drafting work.** Stage 1 ANALYSIS can run on local pilot data anytime; that's a separate task gate.
- **DO NOT modify T-13 full currently running on BOX-2.** Stage 1b reuses T-13 full outputs as a read-only data source.
- **DO NOT modify architecture docs 05 or 06.** They are already aligned with T-19 v2's framing as of this pre-registration.
- **DO NOT touch T-18C task.** It is still deferred.
- **DO NOT decide between cipher v12's top-3 catalog matches for any Stage 2 chamber design.** Catalog selections lock at Stage 2 producer-build, not in description.
- **DO NOT extend T-19 v2 to bilateral / differential / single-photon scope.** Those are D-3 / D-7 (downstream Architecture D test arms), not T-19 v2. T-19 v2's value is precisely that it tests decoh-multiplexing on the smallest meaningful scope first (single chamber, Stage 1) before scaling up.

## NOTE - 2026-05-16 second scope expansion (Stage 2 K=3 added)

Following T-19 v2 Stage 1b polarization-resolved analysis (finding 64), K=3 was revealed to be active at 44.4% either-pol prevalence (up from 11.1% unpolarized in Stage 1). Stage 2 was previously narrowed to K=2 and K=8 only; this expansion adds K=3 to bring the active-K-band coverage to {K=2, K=3, K=8}.

User decision: Option I (expand Stage 2 to include K=3 before daemon fires) committed 2026-05-16.

Revised Stage 2 scope:
- 4 shapes x 3 K-drives x 3 variants x 21 decoh = 756 configs total
- 189 configs per shape, 252 per K-drive
- Expected wallclock at 8 BOX-1 workers: ~11-23 min
- All other parameters unchanged: shapes (Cuboctahedron, Icosahedron, tetra_sp3_distorted, Pentagonal Bipyramid), 2a/2b/2c variants, 21 decoh levels [0.10..0.50]

K=5 remains excluded as still-passthrough at 22.2% either-pol prevalence (below 30% activity threshold).
