---
name: t19-architecture-d1-single-node-photonic-crystal-cluster
description: "T-19 v1 — SUPERSEDED 2026-05-16 by `tests/test_t19_v2_description.md`. The decoh-multiplexed compute model in `architecture/06_primitive_and_substrate_compute_model.md` reframed Architecture D's per-node selection: instead of fab-fixing each node to one cipher-v12-picked target Fibonacci-derivative frequency (v1's framing), the architecture now treats each chamber as multi-mode and uses runtime decoherence as a mode-selector. v2 directly tests that reframe and reorganizes the test into a 3-stage structure (Stage 1 analysis-only on T-13 data; Stage 2 PhC-interior sim conditional on Stage 1 PASS; Stage 3 full primitive conditional on Stage 2 PASS). This v1 description retained for git-history continuity and for re-activation if v2 Stage 1 FAILS (the fab-fixed v1 framing returns as the fallback). [ORIGINAL v1 DESCRIPTION:] T-19 Architecture D-1 component test: single isolated photonic-crystal cluster node — the compute primitive of Architecture D (icosidodecahedron v1, 30-node mixer, depth-5 K-ladder × 3 nodes/track, cipher-per-node heterogeneous interior). Validates four claims on the smallest meaningful geometry before any mixer / multi-node / bilateral / hierarchical scaling: (a) cluster-shell + photonic-crystal interior produces multi-scale nested resonance; (b) cavity rings at the cipher v12-predicted frequency within FFT bin precision; (c) cipher v12-selected heterogeneous interior tunes the node to its target Fibonacci-derivative frequency in the predicted direction; (d) the ENAQT intermediate-decoherence sweet spot — empirically supported in single-cavity setups by finding 58_v2 — manifests in this compound (shell + PhC interior) geometry. Three sweep arms (19a/19b/19c) compare shell-only vs shell+homogeneous-hex vs shell+cipher-picked-heterogeneous interiors. Description-only at this stage; sim launch is a separate decision."
metadata:
  type: simulation_validation
  status: SUPERSEDED
  superseded_by: test_t19_v2_description.md
  superseded_date: 2026-05-16
  superseded_reason: "decoh-multiplexed compute model (architecture/06) reframes per-node fab-fixed cipher selection as runtime decoh-controlled mode selection; v2 tests that reframe directly with 3-stage structure"
  related_test: T-19
  parent_thread: Architecture D v1 commit (questions.txt Discussion Log Turns 5–9 + 2026-05-16 lock-in)
  precursors:
    - T-13 (producer pattern, cavity-mask + probe placement, T-13 pilot validated id=8 Pentagonal Bipyramid as clean cavity)
    - T-18A/v2 (ENAQT support — finding 58_v2_t18a_raw_spectra, 63.89% prevalence of intermediate-decoh peak in single-cavity setups)
    - T-16 non-convex FDTD builder (finding 53_non_convex_builder_2026-05-15; required for non-convex interior lattice masks)
    - finding 61_cipher_v12_5_pilot_validation (cipher v12 validated at 80% on master.json catalog harmonics for the T-13 pilot 10-id set; per-node frequency prediction is the load-bearing claim T-19 tests)
    - R-12 C_potential / spiral-metric framework (Compton-radius coordinate per shape; T-19 reads target frequencies from cipher v12 which uses this coordinate)
  feeds_into:
    - D-2 (single node → single mixer vertex, downstream test)
    - D-3 through D-7 (full Architecture D component-wise validation chain)
    - Architecture D producer-build (cipher v12 picks 60 (shell, interior-lattice) tuples — T-19 validates the per-node selection method before committing to 30 fabrications)
  pre_registered_before_launch: 2026-05-16
---

## Status

**SUPERSEDED 2026-05-16 by `tests/test_t19_v2_description.md`.** The decoh-multiplexed compute model in `architecture/06_primitive_and_substrate_compute_model.md` reframed the load-bearing claim of this document. v1 (this document) treats each node as **fab-fixed to one cipher-v12-picked Fibonacci-derivative frequency** (single-mode per chamber); v2 treats each chamber as **multi-mode** and uses runtime decoherence as a mode-selector across the multi-mode spectrum. v2's three-stage test structure (Stage 1 analysis-only on T-13 data; Stage 2 PhC-interior sim conditional on Stage 1 PASS; Stage 3 full 30-node primitive conditional on Stage 2 PASS) replaces v1's single-stage three-sweep-arms structure.

**v1 retention rationale**: this document is kept in the repo (not deleted) for two reasons. First, git-history continuity — Thread 28 (2026-05-16) of `tests/RESEARCH_TRAIL.md` references it. Second, if v2 Stage 1 FAILS (P3 triggers — mode-selection prevalence < 10% in T-13 data), the architecture/06 decoh-multiplexed proposal is invalidated and Architecture D returns to v1's fab-fixed framing as the fallback. This document is the pre-registration of that fallback test design.

**Use v2 going forward.** Pre-registration text below preserved as v1.

---

## Original v1 status (pre-supersession)

Per `[Test Description First]` protocol: this document is written BEFORE any T-19 producer code is written and BEFORE any sim launches. T-19 is the D-1 component test in the Architecture D test plan (`architecture/05_24cell_fibonacci_mixer_architecture.md`). Description-only at pre-registration time; sim launch is a separate decision after pre-registration is accepted.

## Scope

T-19 is the **smallest meaningful test of Architecture D's compute primitive**. Architecture D commits to a 30-node icosidodecahedron mixer organized around the depth-5 K-ladder (K ∈ {2, 3, 5, 8, 13}) × 2 signs × 3 nodes/track, with cipher v12 selecting both the outer shell and the interior lattice per node (heterogeneous interior). Before any of that complexity is fabricated or simulated, T-19 isolates a SINGLE node and asks four sequential questions:

1. **Does a photonic-crystal-interior cluster node ring at the cipher v12-predicted frequency at all?** (P1 / P2 / P3)
2. **Does the cipher v12-selected heterogeneous interior tune the node to its target Fibonacci-derivative frequency in the predicted direction, beyond what shell-only + homogeneous-interior choices achieve?** (P4)
3. **Does the ENAQT intermediate-decoherence sweet spot — empirically supported in T-18A/v2's single-cavity setup — also manifest in this compound (shell + PhC interior) geometry?** (P5)
4. **Does the spectrum show genuine multi-scale resonance (both shell-scale AND lattice-scale peaks), as the Architecture D foundational basis claims?** (P6)

If any of P1, P4, P5, or P6 fails, downstream Architecture D test arms (D-2 through D-9) should NOT launch until the failed primitive is understood. T-19 is the gate.

## Pre-registered predictions

**P1 (PASS).** Node resonance frequency matches cipher v12's per-node prediction within FFT bin width (~0.1 GHz at typical T-13-grade resolution: 128³ grid, 10k timesteps, dt ≈ 6 ps → bin width ~0.1 GHz; verify at producer build).

**P2 (PARTIAL).** Resonance frequency within 5% of cipher prediction but outside the FFT bin. Cipher v12 directionally correct but offset suggests systematic shift (interior-lattice loading shifting eigenfrequency beyond the shell-only eigenmode estimate). Documented as partial validation; downstream tests proceed but with adjusted expectations.

**P3 (FAIL).** Resonance frequency more than 5% off cipher prediction. Cipher v12's per-node prediction does not survive the compound geometry. Architecture D's design premise (cipher v12 picks per-node geometry → frequency lands at target) breaks; halt downstream and revise cipher selection method.

**P4 (Interior-lattice tuning, structural).** Across the three sweep arms (19a / 19b / 19c), interior choice shifts the dominant resonance peak in the predicted direction:
- 19a (shell only, no interior lattice) sets the baseline shell eigenfrequency.
- 19b (shell + homogeneous hex interior) shifts the peak by a *measurable* amount (≥ 1 FFT bin, ≤ 10%) versus 19a, in the direction predicted by photonic-crystal bandgap loading (typically downward in frequency due to effective-medium dielectric loading).
- 19c (shell + cipher-picked heterogeneous interior) shifts further OR lands closer to the cipher v12 target Fibonacci-derivative frequency than 19b. Specifically: |f_peak(19c) − f_target| < |f_peak(19b) − f_target| where f_target is cipher v12's prediction for this node's K-band-sign assignment.

**P5 (ENAQT sweet spot, per finding 58_v2).** In the cross-port energy transfer spectrum (port-A drive, port-B+port-C cross-port readouts), the ratio η_v2 = (off-comb cavity eigenpeak amplitude at acceptor probes) / (on-comb drive max) shows a non-monotonic curve over the 21-decoh sweep, with an intermediate-decoherence peak at decoh ∈ [0.20, 0.40] (the empirically supported sweet-spot range from finding 58_v2; median values K=3 → 0.24, K=5 → 0.26, K=8 → 0.14, K=2 → 0.14). Pass criterion: at least one of the three port-pair configurations (A→B, A→C, B→C) shows a clear intermediate-peak signature (peak height ≥ 1.2 × endpoint average).

**P6 (Multi-scale nested resonance).** The 19c spectrum (cipher-picked heterogeneous interior) shows TWO distinct resonance peaks at substantially different frequencies (separation ≥ 2× FFT bin width), one near the shell-scale eigenfrequency (matching 19a baseline within ~10%) and one near the lattice-scale (sub-mm-equivalent) resonance band predicted by the homogeneous-hex bandgap structure. Pass criterion: bimodal spectrum with both peaks identifiable above the noise floor at decoh = 0.30 (matched to T-13/T-18B convention).

## Honest-negative protections (F-cases)

**F1.** If P1 fails AND P2 fails (i.e., P3 holds — frequency > 5% off cipher prediction), the per-node prediction method does not translate from cipher v12's classification-on-isolated-shell training to the PhC-cluster compound geometry. Halt downstream Architecture D work; revise cipher v12 selection method (likely: add an effective-medium interior-loading correction term, retrain on T-19's compound geometry data) before resuming D-2.

**F2.** If P4 fails — interior lattice choice does NOT shift resonance in the predicted direction, or shifts but heterogeneous-vs-homogeneous comparison shows no precision advantage — the case for 60-cipher-selections-per-architecture fab complexity (30 nodes × 2 cipher tuples each, shell + interior) loses its empirical basis. The architecture collapses to homogeneous-interior v1 (shell-cipher only), reducing fab complexity by 2× but losing the per-Fibonacci-derivative precision claim. Decision: re-open architecture decision 1 ("homogeneous vs heterogeneous interior").

**F3.** If P5 fails — no intermediate-decoh sweet spot in this compound geometry — finding 58_v2's classical-ENAQT support is **setup-specific** (drive-from-center, probe-at-vertex single-cavity setup) rather than universal across compute geometries. The "noise as resource" framing for Architecture D (per `[[project_paradigm_advantages_to_formalize]]` Entry 3) loses its T-19 anchor. Note: F3 does NOT falsify T-18A/v2 directly — it adds geometry-conditional scope. Reconsider noise-drive operation mode for Architecture D.

**F4.** If P6 fails — spectrum shows only single-scale resonance, no nested shell+lattice peaks — the "multi-scale resonance per node" claim in Architecture D's foundational basis (point 3 of "What this would establish if validated") is unsupported. Collapse back to single-cavity model: each node is a shell cavity with the PhC interior contributing only effective-medium dielectric loading, NOT independent lattice-scale resonance. Architecture D survives but loses one of its differentiating claims relative to single-cavity GWC.

**F5 (Fabrication-equivalent risk in sim).** If T-19 returns null because the PhC-interior FDTD mask construction fails (e.g., T-16 non-convex builder's heterogeneous-interior extension is incomplete, ray-cast parity returns wrong volume on the compound shell + interior-lattice mask, or the engine_v2 cavity-mask path crashes on the doubly-nested geometry), do NOT conflate with physics failure. Halt T-19; close the builder gap first (open a T-16-extension finding); re-launch T-19 only after the builder is independently validated on the shell+lattice compound. Pre-registered diagnostic: T-19 producer MUST run a builder-only check (cavity-mask volume, lattice-region volume, intersection volume = 0 expected within tolerance) before the FDTD timestep loop launches; abort with a clear "builder failure" code if any check fails.

## Method — geometry construction

**Outer shell.** Pentagonal Bipyramid (cipher v12 master.json id = 8) at 5 cm cavity scale (cavity radius 0.05 m, matching T-13 / T-18B convention). Rationale: id 8 was clean in the T-13 pilot, has CN = 7 (lo-sph) per finding 61, harmonics {2, 5, 7}, and is a 3D-native shape with no projection ambiguity. The user-spec referenced "id 18" but id 18 is Heptagonal Prism per master.json (decision noted at end). Pentagonal Bipyramid is the intended shape.

**Interior lattice.** Three sweep arms (see "Comparison runs" below):
- **19a:** no interior lattice (control / shell-only baseline).
- **19b:** homogeneous hexagonal honeycomb interior. Lattice pitch chosen so the hex-lattice bandgap center sits in the upper half of the broadband drive window (specifically: hex lattice with site spacing a ≈ 1.5 mm → bandgap center ~7–10 GHz at typical PhC dielectric contrast 11.6:1 Si:air; final value locked at producer-build based on cipher v12 catalog match).
- **19c:** heterogeneous interior. Cipher v12 selects one of its top-3 catalog matches for the cluster's target Fibonacci-derivative frequency band, placed at each interior lattice site (per-site selection, not per-node). Default node K-band-sign assignment for this test: K=2, +Fib, node index 0 (the K=2 +Fib track's first Fibonacci derivative — exact F_n value locked at producer-build per the architecture doc's "specific values per K need T-19 pilot" decision). The cipher v12 top-3 selections are locked at producer-build time, NOT at description time.

**Photon entry ports.** 3 ports at distinct shell-boundary positions. For Pentagonal Bipyramid (5 equatorial + 2 polar vertices = 7 total), the 3 ports are placed at: (i) one polar vertex (apex), (ii) one equatorial vertex, (iii) the equatorial vertex 144° around from (ii) (two equatorial steps along the pentagon, to maximize port separation). Each port can be independently driven; for T-19's primary run, all 3 receive the same broadband Gaussian noise drive.

**Sensor probes.** 8 probes inside the cluster:
- 1 at the geometric center of the cavity
- 1 at each of the 7 shell vertices (5 equatorial + 2 polar = 7 vertex probes)
- Total: 1 + 7 = 8 probes (the spec called for 6 additional hex-lattice-center probes; with 8 total only the 1 center + 7 vertex probes fit cleanly. The hex-lattice-center probes are added in 19b/19c as **additional** probes — 8 vertex-and-center + N_lattice_centers, where N_lattice_centers ≤ 6 depending on lattice-site geometry. Probe count varies by arm; documented per-arm in producer build.)
- If a vertex probe and a lattice probe collide within 1 grid cell, the vertex probe takes precedence and the lattice probe shifts to the next-nearest lattice center.

## Method — drive and measurement

**Drive.** Common bandlimited Gaussian noise across all 3 entry ports, in the T-18B noise-drive style (per finding `[[project_paradigm_advantages_to_formalize]]` Entry 3 and pre-registered T-18B method). All 3 ports receive the SAME noise realization (common-mode noise drive — closer to the eventual "ambient noise" Architecture D operation mode than per-port-independent noise). Bandlimited Gaussian generated via numpy.random.normal seeded per (shape_id, arm_label) for reproducibility, then 4th-order Butterworth bandpass filtered.

**Drive bandwidth.** F_TRUE × {0.5, 1, 1.5, 2}. F_TRUE for Pentagonal Bipyramid is NOT in the current `cavity_eigenfrequencies.json` table (only bicone, prism_7/11/13, octahedron are tabulated). Two options at producer build:
- **Preferred:** run a short coherent F-discovery pre-sweep (800 timesteps, broadband Gaussian impulse, single-probe global Ez FFT, dominant peak = F_TRUE) per finding 58_v2's protocol and the T-18B precedent.
- **Fallback:** use shape-family-map estimate (bipyramid-class → 2.799 GHz from bicone tabulation) and document the F_TRUE source in the producer output.
- F-discovery is run for arms 19a, 19b, 19c independently (interior-lattice loading shifts F_TRUE). All three F_TRUE values are saved to derived_fingerprint.

**Decoherence sweep.** 21 decoh levels matching T-13 pilot convention (0.10, 0.12, …, 0.50). At each decoh level, all three arms run.

**Settling.** ≥ 5000 timesteps post-transient (per T-18B's analysis-Q caveat); discard first 1000 as transient. Total simulation length 10000 timesteps if cavity Q (estimated from a single decoh = 0.30 ringdown test) is < 5000; otherwise 20000 timesteps (per T-18B F4 / F6 settling diagnostic). Settling-diagnostic Pearson r between two halves of the post-transient window > 0.85 required before per-config result is accepted.

**Measurement.**
- Per-probe complex spectrum (Ex, Ey, Ez complex FFT after Hann window on the post-transient 9000-or-19000 timestep window) for all 8+ probes.
- Per-port cross-spectrum: complex cross-correlation between the drive trace at port A and the response trace at ports B and C; same for B↔C. This is the energy-transfer-across-ports observable for P5.
- Apply drive-harmonic-comb subtraction per finding 58_v2 to extract the off-comb cavity eigenpeak signal. The drive in T-19 is broadband noise, not coherent — the "comb" is implicit (continuous spectrum), so the subtraction reduces to a residual-spectrum-vs-input-spectrum normalization. Implementation locked at producer-build.

## Parameters table (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Date | 2026-05-16 (pre-registration) | this session |
| Engine | `tpu_resim_engine_v2.EMFDTD3DMaterial` (E + H vector probes) | engine_v2 (2026-05-14) |
| Shape source | `geometric_master_database_extended_v2.json` | task #10 |
| Default shape | id = 8 (Pentagonal Bipyramid, CN=7, sph=0.900, harmonics {2,5,7}) | finding 61 pilot validation table row 8 |
| Grid | 128³ (NX = 128) | matches T-13 / T-18B baseline |
| Cavity radius | 0.05 m | matches T-13 / T-18B baseline |
| dt | engine-derived from grid (~6 ps) | engine_v2 default |
| N_STEPS | 10000 (with extension to 20000 if Q ≥ 5000) | T-18B settling protocol |
| Transient discard | first 1000 steps | T-18B convention |
| Sample every | 2 | T-13 / T-18B convention |
| Sweep arms | 3 (19a / 19b / 19c) | this test design |
| Drive type | bandlimited Gaussian noise, common across 3 ports | T-18B style |
| Drive bandwidth | F_TRUE × {0.5, 1, 1.5, 2} per arm | per arm F-discovery + cipher v12 prediction |
| Drive amplitude | matched (J0 = 1.0) | T-13 / T-18B convention |
| Decoh sweep | 21 levels (0.10, 0.12, …, 0.50) | T-13 pilot convention |
| Photon entry ports | 3 (polar apex + equatorial vertex A + equatorial vertex C at 144° offset) | this test design |
| Probes | 8 vertex-and-center (1 center + 7 shell vertices) + per-arm hex-lattice-center probes (≤ 6) | this test design |
| F_TRUE source | F-discovery pre-sweep per arm (Pentagonal Bipyramid not in cavity_eigenfrequencies.json) | gotcha_c_over_4r_heuristic_wrong + finding 58_v2 |
| Output dir | `cipher_v12/fdtd_results_t19/fdtd_NNN_arm{a,b,c}_decoh<DC>.{json,npy}` | this test design |
| Total configs | 3 arms × 21 decoh × 1 shape = 63 configs (small) | sweep design |
| Estimated wallclock | ~10–15 h single-box at 16 workers (~400 s/config × 63 / 16) | T-13 throughput baseline |

## Comparison runs (sweep arms within T-19)

| Arm | Shell | Interior | Tests |
|---|---|---|---|
| **19a** | Pentagonal Bipyramid (id 8) | NONE (vacuum interior) | Baseline shell eigenfrequency; required for P1 / P2 / P3 against cipher v12 shell-only prediction, and for the 19b-vs-19a delta in P4 |
| **19b** | Pentagonal Bipyramid (id 8) | homogeneous hex honeycomb | Tests whether interior matters AT ALL (vs 19a); contributes to P4 (homogeneous lattice arm) and P6 (multi-scale candidate, bimodal expected) |
| **19c** | Pentagonal Bipyramid (id 8) | heterogeneous, cipher v12 top-3 catalog matches at lattice sites | Tests whether cipher-picked heterogeneous interior outperforms homogeneous hex (vs 19b); load-bearing for P4's strong-version test AND P6 (heterogeneous interior may sharpen lattice-scale peak) |

**Comparison logic.**
- 19b vs 19a tests P4 weak version: "does any interior matter?" If 19b ≈ 19a (peak unchanged), interior is acting only as vacuum-equivalent dielectric loading and the photonic-crystal claim is broken at this scale.
- 19c vs 19b tests P4 strong version: "does cipher-picked heterogeneous interior outperform homogeneous hex?" The whole 60-design-fab-complexity claim of Architecture D rests on this.
- 19a vs 19b vs 19c collectively tests P6: does adding interior produce a SECOND peak (lattice-scale resonance separate from shell-scale)? Pass = bimodal in 19b and 19c, unimodal in 19a.

## Sources

- **Architecture D v1 commit (2026-05-16):** `architecture/05_24cell_fibonacci_mixer_architecture.md` — Default v1: 30-node icosidodecahedron, depth-5 K-ladder × 3 nodes/track, cipher-per-node heterogeneous.
- **Cipher v12 validation:** `findings/61_cipher_v12_5_pilot_validation.md` — 80.0% catalog-match rate on T-13 pilot 10-id set; Pentagonal Bipyramid (id 8) entry: CN=7, sph=0.900, lo-sph, harmonics {2,5,7}, K-best {3} miss (the empirical-K limitation noted in doc 61 — peaks_top5 = drive harmonics, NOT cavity eigenmodes; T-19 uses F-discovery + drive-harmonic-comb subtraction to read true eigenpeaks, NOT empirical-K from drive-imprinted peaks).
- **ENAQT support:** `findings/58_v2_t18a_raw_spectra.md` — 23/36 = 63.89% prevalence of intermediate-decoherence η_v2 peak in T-13 single-cavity configs. Median sweet-spot decoh: K=3 → 0.24, K=5 → 0.26, K=8 → 0.14, K=2 → 0.14.
- **T-16 non-convex builder:** `tests/lookup_findings/53_non_convex_builder_2026-05-15.md` — Möller-Trumbore parity for manifold non-convex; convex-decomposition for non-manifold compounds. Required for heterogeneous interior mask construction in 19c.
- **R-12 C_potential / spiral metric:** `physics/c_potential_metric.md` — Compton-radius coordinate used in cipher v12 per-shape frequency assignment.
- **T-13 producer pattern:** `tests/test_t13_description.md` + `scripts/producers/t13_comprehensive_sweep.py` — cavity-mask building, probe placement, atomic save, derived_fingerprint structure.
- **T-18B noise-drive method:** `tests/test_t18b_description.md` — bandlimited Gaussian noise drive method, settling diagnostic, F-discovery pre-sweep protocol.
- **F_TRUE table:** `cipher_v12/cavity_eigenfrequencies.json` — 5 tabulated geometries (Pentagonal Bipyramid NOT included, F-discovery required).
- **Engine v2:** `tpu_resim_engine_v2.EMFDTD3DMaterial` — phase-preserving E+H vector probes, finite-σ + Drude support, landed 2026-05-14.
- **Architecture D test plan:** `architecture/05_24cell_fibonacci_mixer_architecture.md` § "Test plan (component-wise validation)" D-1 entry.

## Cross-references to memory

- `[[project_gwc_nature_information_paradigm]]` — foundational thesis; T-19 is the smallest test that Architecture D's compute primitive realizes nature's information paradigm in substrate.
- `[[project_harmonic_compute_paradigm_clean_room]]` — analog-purity constraint; T-19 uses noise drive (not gate-style coherent input) consistent with this.
- `[[project_meta_fibonacci_cycles]]` — K-nacci recurrence underlying the Fibonacci-derivative target frequencies cipher v12 picks.
- `[[gotcha_c_over_4r_heuristic_wrong]]` — F_TRUE source priority: use cavity_eigenfrequencies.json or F-discovery, NOT c/(4R) heuristic.
- `[[project_paradigm_advantages_to_formalize]]` — T-18B-style noise drive ties to the passive-compute paradigm advantage; T-19 inherits this drive method.
- `[[project_hetzner_compute_boxes]]` — BOX-1 / BOX-2 capacity. T-19 launch deferred pending box availability; BOX-1 currently saturated by jj_wall_sigma, BOX-2 by T-13 full sweep.
- `[[feedback_findings_documentation_protocol]]` — Sources + cross-refs structure used here.
- `[[feedback_verify_summary_stats_against_raw]]` — applied: T-19 uses per-probe raw complex spectra, not summary scalars, for P5 / P6 readout (per finding 58_v2's correction of v1's drive-imprint artifact).
- `[[feedback_bethe_coupling_pre_estimate]]` — not directly applicable (no aperture coupling in T-19), but the analogous pre-check is the photonic-crystal bandgap estimate; documented at producer build.

## Out of scope (explicit)

- **DO NOT launch sim.** T-19 is description-only at this stage. Sim launch is a separate decision after pre-registration is accepted by user.
- **DO NOT propose D-2 or later test arms in this document.** D-2 through D-9 are downstream tests with their own descriptions to be written separately. T-19 is the single-step pre-registration for D-1 only.
- **DO NOT decide between cipher v12's top-3 catalog matches for arm 19c.** The actual catalog selections lock at producer-build, not in description. This document specifies that cipher v12 picks them and the selection method is its existing 80%-validated rule.
- **DO NOT modify the running T-13 full sweep on BOX-2 or jj_wall_sigma on BOX-1.** T-19 launch is queued behind both, per existing box-availability rules.
- **DO NOT renumber the architecture filename.** It remains `05_24cell_fibonacci_mixer_architecture.md` for git history continuity even though content has shifted to icosidodecahedron.
- **DO NOT extend T-19 to bilateral / mixer / multi-node scope.** Those are D-2+ tests. T-19's value is precisely that it isolates the single-node primitive.

## Decisions made during pre-registration that were not pre-specified

1. **Shape ID disambiguation.** The user spec said "Pentagonal Bipyramid, id 18". Per master.json + finding 61: Pentagonal Bipyramid is id = 8; id = 18 is Heptagonal Prism. Defaulted to id = 8 (Pentagonal Bipyramid) on the assumption that the shape name was intended and the id was a typo. Flagged here for verification before producer build.

2. **F_TRUE source.** Pentagonal Bipyramid is not in `cavity_eigenfrequencies.json`. Defaulted to F-discovery pre-sweep per arm (the T-18B precedent) rather than a fallback heuristic, since F-discovery overhead (~30 s/arm) is trivial relative to the 21-decoh × 3-arm sweep.

3. **Probe count under spec conflict.** The spec called for "1 at geometric center, 1 at each shell vertex, 6 at hex-lattice centers" for 8 probes total. Pentagonal Bipyramid has 7 shell vertices, so 1 + 7 = 8 already fills the budget. Resolved by treating "8 probes" as the vertex+center base and adding the hex-lattice probes as a per-arm extension (≤ 6 additional in 19b/19c, 0 additional in 19a). Per-arm probe count documented in producer output.

4. **Drive-port placement on Pentagonal Bipyramid.** Spec said "3 ports at distinct shell positions (think faces of bipyramid)". Pentagonal Bipyramid has 10 triangular faces but only 7 vertices; "faces" are not natural drive points for a vertex-probed cavity. Defaulted to vertex-coincident ports (polar apex + 2 equatorial vertices at 144° offset) to keep drive and probe geometry consistent. Face-centered ports remain a producer-build option if the vertex-port placement underperforms in early diagnostics.

5. **F4 (extended settling) policy.** Default 10000 timesteps; extend to 20000 if cavity Q ≥ 5000 (from a single decoh = 0.30 pre-ringdown check), matching T-18B's F4 / F6 protocol. This is a producer-time decision, not a description-time decision.
