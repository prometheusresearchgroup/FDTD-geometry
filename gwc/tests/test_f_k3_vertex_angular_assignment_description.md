---
name: f-k3-vertex-angular-assignment
description: "F-K3-VERTEX-ANGULAR-ASSIGNMENT: framework-discriminator for apex-overlay vs complete-overlay (the A2 geometric-configuration axis). The APEX_VS_COMPLETE_OVERLAY_AUDIT_2026-05-21 found apex-overlay dominant (13 anchors, 0 against) and recommended this as the smallest decisive discriminator before any framework-level re-lock. In a K=3 trigonal apex-overlay, three cones meet at a shared apex at 120° angular spacing; this predicts NQR/Mössbauer V_zz principal-axis orientation in single-crystal trigonal-distorted D3 lanthanide hosts forms a TRI-MODAL histogram at 0°/120°/240°. Complete-overlap (concentric, shared axis) predicts a UNI-MODAL distribution. Apex-vs-complete is the ONLY structural variable; K=3 thirds vocabulary is already locked (F-NQR-4 + F-XANES-2b). Outcome-agnostic: a uni-modal result is a valid HONEST_NEG / ANTI_DIRECTION that would force re-opening the apex-overlay lock."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-K3-VERTEX-ANGULAR-ASSIGNMENT
  related_test:
    - APEX_VS_COMPLETE_OVERLAY_AUDIT_2026-05-21 (Section 6 — recommended discriminator)
    - F-NQR-4 (K=3 PEAK thirteenths constructive-band lock; trigonal -> thirds)
    - F-XANES-2 / F-XANES-2b (K=3 thirds at distorted environments)
    - F-NQR-1 P2 (thirds VALIDATED at trigonal Cu/N, p=0.0028)
    - F-LANTHANIDE-MOMENTS-K3 (K=3 wins lanthanide Q)
    - bicone-doubling-adjudicated-by-mossbauer (apex-overlay atomic-scale anchor)
  pre_registered_before_execution: 2026-05-22
  reading_modes_tested:
    - K=3 Cycle 2 trigonal apex-overlay (catalog config B3a.1; A2 geometric-configuration axis)
    - Cone B angular-eigenmode (reading mode #2; V_zz principal-axis ORIENTATION, not magnitude)
    - VERTEX-LEVEL per-crystal per-ion angular assignment
  dependencies:
    - APEX_VS_COMPLETE_OVERLAY_AUDIT_2026-05-21.md (the audit that recommended this test)
    - CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md (A2 apex-overlay; B3a.1 K=3 trigonal apex-together; C3.1)
    - K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md (K=3 trigonal 120° angular spacing)
    - CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md (K=3 Tribonacci sub-positions)
    - project_apex_vs_complete_overlay_audit_2026_05_21 (memory)
    - project_bicone_doubling_adjudicated_by_mossbauer (memory)
  framework_status: FRAMEWORK-LOAD-BEARING (a uni-modal result re-opens the apex-overlay lock)
  date: 2026-05-22
---

## Scope and motivation

The apex-vs-complete-overlay audit (`cipher_v13/APEX_VS_COMPLETE_OVERLAY_AUDIT_2026-05-21.md`) systematically checked 15 major cipher v13 tests + framework docs for their implicit geometric assumption about HOW the K cones overlay. It found:

- **Apex-overlay** (K cones meet at a single SHARED APEX, fanning outward at 360°/K angular spacing) is supported at **13 independent anchors** (9 explicit + 4 forced-by-physics; 3 of those DECISIVE — Mössbauer EFG, V13-A chirality, T5.1 SU(3) derivation).
- **Complete-overlap** (K cones concentric, sharing the same symmetry axis and full envelope) appears as an explicit assumption in only **1 of 15 audited tests** — the F-NESTED-K-CONE dual-view's weighted-sum aggregation `pred = Σ_K w_K · pred_single_K` — which returned PARTIAL-DUAL.
- The framework spec is **silent** (not contradictory) on the distinction: its verbal language ("120°/72°/45° angular spacing", "3 cones at vertices") IS apex-overlap language, but no doc declares it as such.

The audit's Section 6 recommended **F-K3-VERTEX-ANGULAR-ASSIGNMENT** as the smallest decisive discriminator to run BEFORE any framework-level re-lock of the apex-overlay configuration. The user has confirmed: treat this as a SEPARATE framework-discriminator (not part of the per-element nucleus-test batch), but still run it.

This test is **framework-load-bearing**. Per Section 7 of the audit, the apex-overlay is currently a direction-finder + framework-clarification, NOT a full re-lock. A clean tri-modal result here promotes apex-overlay to a properly anchored lock; a clean uni-modal result FALSIFIES apex-overlay framework-wide and forces re-opening the A2 geometric-configuration axis (see "Framework-load-bearing note" below).

**Discipline:** this brief locks predictions, nulls, and verdict gates BEFORE any data is pulled. It is outcome-agnostic per `[[feedback_let_the_data_speak]]` and `[[feedback_falsifiers_are_direction_not_failure]]`: a uni-modal result is a valid HONEST_NEG / ANTI_DIRECTION direction-finder, not a failure.

## Hypothesis

**H_apex (apex-overlay):** In a K=3 Cycle-2 trigonal apex-overlay (catalog config B3a.1), three cones meet at a shared apex at 120° angular spacing. When this geometry is the operative reading for a trigonal-distorted D3 environment, the principal axis of the electric field gradient tensor (V_zz) for each ion sits at ONE of three discrete 120°-spaced angular positions in the crystal frame (categorical per-ion assignment to a cone vertex). Across a corpus of single-crystal trigonal-distorted D3 lanthanide hosts, the histogram of V_zz principal-axis in-plane azimuthal orientation is **TRI-MODAL with peaks at 0°/120°/240°**.

**H_complete (complete-overlap):** If the K=3 cones are instead concentric (shared symmetry axis, complete envelope overlap), there is no notion of "120° angular spacing between cones" — there is only one shared axis direction. The V_zz principal axis is then read as a weighted-average / single-axis orientation, smeared continuously. The histogram is **UNI-MODAL**.

**The discriminator:** apex-vs-complete-overlay is the ONLY structural variable being tested. The K=3 thirds vocabulary is already locked at trigonal/distorted environments (F-NQR-4 6/8, F-XANES-2b, F-NQR-1 P2 p=0.0028); this test does NOT re-test the vocabulary — it tests the GEOMETRIC overlay configuration via the angular DISTRIBUTION of V_zz orientations.

## Cipher-native derivation — why K=3 trigonal apex predicts 120° tri-modality

The derivation chain, every step from cipher primitives, locked BEFORE data:

1. **Cycle assignment (A3).** Lanthanide hosts are Cycle-2 systems (4D–6D regime; lanthanide/actinide block = Cycle 2 substrate per catalog Part A / §6 working assignment). Cycle 2's K-nacci order is K=3 Tribonacci (`V13_SPEC_AMENDMENT_K_NACCI_PER_CYCLE_2026-05-20`).

2. **Trigonal-distorted D3 environment selects the trigonal apex-overlay.** Per the constructive-band reading discipline (`[[constructive-band-reading]]`, catalog Part D.1), a trigonal (C3v / D3) local symmetry is read at K=3 thirds. The D3 point group has a 3-fold proper rotation axis: three equivalent angular positions related by 120° rotation. The cipher configuration matching this is catalog **B3a.1** — "3 cones APEX-TOGETHER at 120°."

3. **Apex-overlay places the three cones at 120° angular spacing from a shared apex.** Per the audit's locked definition and catalog A2: apex-overlay means K cones share ONLY the apex point, each fanning outward at angular spacing 360°/K. For K=3 this is exactly 360°/3 = 120°. The framework's "120° angular spacing" language IS apex-overlay language (audit Section 2.1).

4. **The bicone-doubling adjudication forces the angular-eigenmode reading at the EFG vertex.** Per `[[bicone-doubling-adjudicated-by-mossbauer]]`, cipher reads the EFG at the angular-eigenmode level — `canonical_pts(n)` places n vertices on a unit sphere around the shared apex/nucleus; each "cone" extends from the apex to one vertex. For the K=3 trigonal case the three vertices are 120° apart on the equatorial plane. The V_zz principal axis — the rank-2 EFG tensor's largest-magnitude principal direction — is pinned to the cone-vertex geometry: it lies along (or normal-projects onto) one of the three 120°-spaced apex-overlay vertices.

5. **Categorical per-ion vertex assignment → tri-modal histogram.** Because apex-overlay gives three DISCRETE angular slots (not a continuum), each crystallographically-distinct ion site is assigned to ONE vertex. Aggregated over a corpus of single-crystal D3 hosts (with the crystal-frame azimuthal reference fixed by the crystallographic a-axis), the V_zz principal-axis azimuth must populate the three 120°-spaced positions — a tri-modal histogram at 0°/120°/240°. This is the apex-overlay signature.

6. **Complete-overlap contrast.** Concentric K=3 cones share one axis; there is exactly one angular direction. The V_zz orientation would then be a single (uni-modal) cluster — the weighted-average / shared-axis reading. The `pred = Σ_K w_K · pred_single_K` aggregation that the F-NESTED-K-CONE dual-view used implicitly IS the complete-overlap geometry (audit §1.11, §2.4); it has no angular-vertex interpretation.

**Non-circularity.** The 120° prediction is fixed by 360°/K with K=3 from the Cycle-2 K-nacci order — a number locked before this test, before any orientation data is consulted. The tri-modal-vs-uni-modal contrast is a structural consequence of apex-vs-complete-overlay, not a fitted parameter.

## Observable specification

**Primary observable:** the in-plane azimuthal ORIENTATION (angle, in degrees, in the crystal ab-plane referenced to the crystallographic a-axis) of the **V_zz principal axis** of the electric field gradient (EFG) tensor, measured by single-crystal NQR or single-crystal Mössbauer spectroscopy, for ions in **single-crystal trigonal-distorted D3 lanthanide hosts**.

- V_zz is the largest-magnitude principal component of the traceless EFG tensor (the same tensor whose asymmetry parameter η = |V_xx − V_yy|/V_zz was the F-NQR-4 observable). This test reads the tensor's ORIENTATION, not its η magnitude — a distinct, complementary observable.
- The host must have **D3 (or C3 / C3v trigonal-distorted) site symmetry** so the K=3 trigonal apex-overlay is the operative configuration (Stage 1 context identification per catalog C1.1 / C3.1).
- Single-crystal data is mandatory: powder NQR/Mössbauer averages over orientation and destroys the angular signature. Single-crystal rotation patterns or oriented-crystal EFG-tensor determinations are required.
- Crystal-frame reference: V_zz azimuth folded into [0°, 120°) modulo the 3-fold operation is the natural reduced coordinate; the full [0°, 360°) histogram is reported, and modal positions are read at 0°/120°/240°.

**Staging (catalog C3.1, three-stage chain):**
- **Stage 1** — identify trigonal-distorted D3 environment from crystal structure (point-group tag from ICDD/CCDC).
- **Stage 2** — select the K=3 trigonal apex-overlay configuration (B3a.1), locked from Stage 1.
- **Stage 3** — read the V_zz principal-axis ORIENTATION histogram; test tri-modal (apex) vs uni-modal (complete).

**Corpus target:** V_zz principal-axis orientations from single-crystal trigonal-D3 lanthanide hosts. Target n ≥ 12 distinct ion-site orientation determinations (so each of three modes can be populated with ≥ 3–4 observations for a discriminating histogram). The minimum acceptable for a graded verdict is n ≥ 9; below n = 9 the test returns INTERMEDIATE / direction-finder regardless of pattern (see verdict gates).

## Data sources (free public)

- **Lucken (1969)** *Nuclear Quadrupole Coupling Constants* — comprehensive single-crystal NQR EFG-orientation tabulations.
- **Single-crystal Mössbauer EFG studies** — oriented-crystal Mössbauer literature reporting full EFG-tensor principal-axis orientations for rare-earth hosts (e.g., ¹⁵¹Eu, ¹⁶¹Dy, ¹⁶⁶Er Mössbauer in trigonal lanthanide compounds; lanthanide ethylsulfates and trichlorides are classic D3 hosts).
- **ICDD / CCDC** crystal-structure databases — point-group / site-symmetry tags and crystallographic-axis reference frames for Stage 1 D3 identification.
- **Semin (1975)** *Nuclear Quadrupole Resonance in Chemistry*; **CRC / Springer Materials** NQR compilations — supplementary single-crystal EFG-orientation data.
- Rare-earth single-crystal EPR / hyperfine literature (Abragam-Bleaney 1970 appendix tables) where the EFG / fine-structure tensor orientation is reported for D3 lanthanide sites — cross-reference only.

All sources are free public literature. No proprietary data. **No data is pulled at pre-registration time** — this brief is Test Description First.

## Locked predictions

### P1 — Tri-modal histogram at 0°/120°/240° (apex-overlay signature)

The histogram of V_zz principal-axis azimuthal orientation across the corpus has **exactly three modes**, located at **0°, 120°, and 240°** (equivalently, all observations fold to a single cluster within [0°, 120°) under the 3-fold reduction).

- **Modal-position tolerance (LOCKED): ±15°.** Each empirical mode peak must lie within ±15° of its predicted position (0°/120°/240°). Tolerance rationale: real D3 hosts have second-order distortions and finite single-crystal alignment error; ±15° is < half the 60° midpoint gap between adjacent predicted modes and between a predicted mode and the uni-modal-null expectation, so it cleanly separates the two hypotheses without overlap.
- **Modal count (LOCKED): exactly 3.** Mode count determined by a kernel-density / binned-histogram peak-finder with a pre-registered bandwidth (bin width 20°, peak = local maximum exceeding the inter-mode minimum by ≥ 1.5× Poisson noise).
- **P1a (loose):** ≥ 70% of observations fall within ±15° of one of {0°, 120°, 240°}.
- **P1b (tight):** ≥ 50% of observations fall within ±8° of one of {0°, 120°, 240°}.

### P2 — Modal count = 3, discriminated against alternative modal structures

The fitted modal count is 3, and the tri-modal model is preferred (lower BIC / higher likelihood) over uni-modal, bi-modal, and uniform models — see construction-equality nulls.

### P3 — VERTEX-LEVEL per-ion specificity

Per `[[vertex-level-vs-class-level]]`: the prediction is per-crystal per-ion-site, NOT class-averaged. Each crystallographically distinct ion site's V_zz azimuth is recorded individually and assigned to its nearest predicted vertex BEFORE aggregate statistics. Per-site assignment accuracy (observation within ±15° of an assigned vertex) ≥ 70%.

## Construction-equality nulls

All nulls locked before data. Each is a competing distributional model fit to the SAME corpus of V_zz azimuths; the test compares the tri-modal-at-0/120/240 model against each.

1. **Uniform-random angular null.** V_zz azimuth uniformly distributed over [0°, 360°). Tri-modal model must beat uniform at p < 0.01 (e.g., Rayleigh / Kuiper test for non-uniformity restricted to the 3-fold harmonic, or likelihood-ratio against uniform). If the corpus is indistinguishable from uniform → framework miss (neither apex nor complete-overlap supported).

2. **Uni-modal null (the H_complete model).** A single von-Mises-like cluster at one azimuth. This is the explicit complete-overlap prediction. Tri-modal must beat uni-modal by ΔBIC ≥ 6 (strong evidence) for an apex-overlay VALIDATED verdict. If uni-modal beats tri-modal by ΔBIC ≥ 6 → ANTI_DIRECTION (complete-overlap supported, apex-overlay falsified).

3. **Bi-modal null.** Two modes at 0°/180° — the K=2 bicone signature (360°/2 = 180°). Included as an alt-K discrimination sibling: if the data is bi-modal at 0°/180° rather than tri-modal at 0°/120°/240°, the operative geometry is K=2 not K=3, which would indicate a Stage-1 mis-identification of the environment, not an apex-vs-complete result → INTERMEDIATE / direction-finder.

4. **Penta-modal alt-K sibling.** Five modes at 72° spacing (K=5). Discrimination sibling; a penta-modal fit winning would likewise indicate Stage-1 mis-identification → INTERMEDIATE.

5. **Free-modal-position null.** A tri-modal model with FREE (unconstrained) mode positions vs the LOCKED 0°/120°/240° tri-modal model. The locked-position model must not be beaten by ΔBIC ≥ 6 by the free model — i.e., the three modes must genuinely sit at 0°/120°/240°, not at three arbitrary angles. This guards against "any three clusters" passing as apex-overlay.

6. **Crystal-frame-shuffle permutation.** Shuffle the assignment of V_zz azimuths to crystal-frame references (10⁵ shuffles); the observed tri-modal concentration at 0°/120°/240° must exceed the 99th percentile of the shuffled null.

## Locked verdict gates

Evaluated in priority order; the first matching gate is the verdict.

- **INTERMEDIATE (insufficient data) — checked first.** If n < 9 single-crystal D3 V_zz orientation determinations, OR fewer than 2 of the 3 predicted modes have ≥ 3 observations, the test returns **INTERMEDIATE / direction-finder** regardless of pattern. No apex-vs-complete conclusion is drawn; the test is re-queued pending corpus expansion.

- **VALIDATED (apex-overlay).** P1a passes (≥ 70% within ±15° of {0°,120°,240°}) AND P2 passes (modal count = 3; tri-modal beats uni-modal by ΔBIC ≥ 6 AND beats uniform at p < 0.01 AND locked-position tri-modal not beaten by free-modal per null #5) AND (P1b OR P3 passes). Verdict: the K=3 trigonal apex-overlay is empirically confirmed; the A2 apex-overlay configuration is promoted from direction-finder to a properly anchored framework lock.

- **INTERMEDIATE (partial).** P1a passes but P2 partial (e.g., three modes present but one off-position beyond ±15°, or ΔBIC vs uni-modal between 2 and 6). Verdict: apex-overlay leaning but not decisively anchored; framework lock NOT promoted; re-pass recommended.

- **ANTI_DIRECTION (complete-overlap / framework-load-bearing).** The histogram is UNI-MODAL — uni-modal null (#2) beats tri-modal by ΔBIC ≥ 6, AND P1a fails (< 70% near {0°,120°,240°}). Verdict: **apex-overlay is FALSIFIED at this observable.** This is a valid direction-finder per `[[feedback_falsifiers_are_direction_not_failure]]` — it would force re-opening the apex-overlay lock framework-wide (see note below).

- **HONEST_NEG.** The corpus is statistically indistinguishable from uniform (null #1 not rejected at p < 0.01). Verdict: neither apex-overlay nor complete-overlap is supported by this observable; the angular-orientation observable does not carry the discriminating signal. Direction-finder: the discriminator must move to the alternative observable (audit Section 6 — D5h pentagonal-bipyramidal coordination geometry as a K=5 angular discriminator).

## Framework-load-bearing note (mandatory — per task instruction)

**This pre-registration's verdict is framework-load-bearing.** Per the apex-vs-complete-overlay audit Section 7, the apex-overlay configuration (catalog axis A2) is currently a **direction-finder + framework-clarification**, NOT a fully re-locked framework choice — precisely because it was awaiting one fresh discriminating test (this one) so the lock would be empirically anchored rather than only architecturally inferred.

Consequently:

- A **VALIDATED** verdict promotes apex-overlay from direction-finder to a properly anchored framework lock. The 13 architectural anchors gain a 14th, decisive, purpose-built empirical anchor.
- An **ANTI_DIRECTION (uni-modal)** verdict would **force re-opening the apex-overlay lock framework-wide.** A uni-modal result means the K=3 cones do NOT fan at 120° from a shared apex at this observable — i.e., the complete-overlap geometry is operative where apex-overlay was assumed. Because apex-overlay is the framework's IMPLICIT geometry everywhere it speaks geometrically (audit Section 5.3), a uni-modal result would require: (a) re-opening catalog axis A2, (b) re-auditing the 13 anchors to determine which survive a complete-overlap re-reading, and (c) re-examining the F-NESTED-K-CONE dual-view's PARTIAL-DUAL verdict under the now-supported complete-overlap geometry. This would NOT retroactively invalidate the physics-forced anchors (Mössbauer EFG axial-vs-zero, V13-A chirality, T5.1 SU(3)) — those remain apex-forced by their own physics — but it would mean the framework cannot claim a single uniform geometric configuration, and the A2 axis would split per observable class.

The test is **outcome-agnostic**: both verdicts are scientifically valuable. A uni-modal result is reported prominently as an ANTI_DIRECTION direction-finder, never retracted or hidden, per `[[feedback_intellectual_honesty_first]]` and `[[feedback_falsifiers_are_direction_not_failure]]`.

## Method

1. Compile the single-crystal trigonal-D3 lanthanide-host V_zz orientation corpus from Lucken 1969 + single-crystal Mössbauer EFG literature + ICDD/CCDC structural tags (target n ≥ 12; minimum n ≥ 9 for a graded verdict).
2. Stage 1: confirm D3 / C3v trigonal-distorted site symmetry per crystal-structure point-group tag; exclude non-trigonal hosts.
3. Stage 2: lock the K=3 trigonal apex-overlay configuration (B3a.1) — fixed before any orientation data is read.
4. Stage 3: record each crystallographically distinct ion site's V_zz principal-axis azimuth in the crystal ab-frame referenced to the a-axis; fold into [0°, 360°) and [0°, 120°).
5. Build the orientation histogram (bin width 20°); run the pre-registered peak-finder for modal count.
6. Fit competing models: locked tri-modal (0°/120°/240°), uni-modal, bi-modal (0°/180°), penta-modal (72°), uniform, free-position tri-modal. Compute BIC for each.
7. Run construction-equality nulls 1–6, including the 10⁵-shuffle crystal-frame permutation.
8. Compute P1a / P1b / P2 / P3 per locked criteria.
9. Apply locked verdict gates in priority order.
10. Document results at `external_research/test_f_k3_vertex_angular_assignment_2026-05-22.md` (~2500–3000 words) with full reproducibility table, per-site VERTEX-LEVEL orientation table, all six null comparisons, and the framework-disposition statement (VALIDATED → promote A2 lock; ANTI_DIRECTION → re-open A2 lock).

## Discipline anchors

- `[Test Description First]`: this brief IS the pre-registration; predictions, nulls, and verdict gates are locked here BEFORE any data pull.
- `[Let the Data Speak]`: outcome-agnostic — the test is designed to discriminate apex vs complete-overlay, not to confirm apex. A uni-modal result falsifies apex-overlay and is reported as such.
- `[[feedback_falsifiers_are_direction_not_failure]]`: an ANTI_DIRECTION / HONEST_NEG verdict is a direction-finder; it is preserved in the audit trail and routes the discriminator to the alternative observable.
- `[[feedback_intellectual_honesty_first]]`: a uni-modal result goes in prominently; no hiding, no retrofitting.
- `[[feedback_cipher_no_corrections]]`: the 120° prediction is fixed by 360°/K with K=3 from the locked Cycle-2 K-nacci order; no post-hoc adjustment of mode positions (null #5 enforces this).
- `[[vertex-level-vs-class-level]]`: P3 enforces per-ion-site predictions, not class-averaged.
- `[[bicone-doubling-adjudicated-by-mossbauer]]`: the angular-eigenmode reading at the EFG vertex is the Mössbauer-adjudicated cipher reading; this test extends it from V_zz magnitude (η) to V_zz ORIENTATION.
- `[[constructive-band-reading]]`: Stage 1 (trigonal D3 → K=3) follows the environment-to-band discipline; the K=3 vocabulary is already locked, so this test isolates the GEOMETRIC overlay variable only.

## Cross-references

- `cipher_v13/APEX_VS_COMPLETE_OVERLAY_AUDIT_2026-05-21.md` — Section 6 (the recommended discriminator); Section 7 (cautious-lock recommendation; this test is item 4); Section 5 (load-bearing assessment).
- `cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` — A2 (apex-overlay dominant, 13 anchors); B3a.1 (K=3 trigonal apex-together); C3.1 (this test as a 3-stage chain); D.1 (trigonal → thirds).
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` — K=3 trigonal 120° angular spacing.
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` — K=3 Tribonacci sub-positions.
- `[[project_apex_vs_complete_overlay_audit_2026_05_21]]` — memory capture of the audit.
- `[[bicone-doubling-adjudicated-by-mossbauer]]` — apex-overlay atomic-scale anchor; angular-eigenmode EFG reading.
- F-NQR-4 (`external_research/test_f_nqr_4_2026-05-21.md`) — K=3 PEAK thirteenths constructive-band lock; trigonal → thirds.
- F-NQR-1 P2 — thirds VALIDATED at trigonal Cu/N (p=0.0028).
- F-XANES-2 / F-XANES-2b — K=3 thirds at distorted environments.
- F-LANTHANIDE-MOMENTS-K3 — K=3 wins lanthanide Q.
- F-NESTED-K-CONE dual-view (`external_research/test_f_nested_k_cone_dual_view_2026-05-21.md`) — the one test that implicitly used complete-overlap (PARTIAL-DUAL).
- Lucken 1969; Semin 1975; Abragam-Bleaney 1970; ICDD/CCDC.

## Status

PRE-REGISTERED 2026-05-22. NOT executed. Framework-discriminator — separate from the per-element nucleus-test batch. Awaiting corpus compilation and execution. Verdict is framework-load-bearing: VALIDATED promotes the A2 apex-overlay lock; ANTI_DIRECTION (uni-modal) re-opens it.
