---
name: v13-b-v2-k3-cross-cycle-pitch
description: "V13-B-V2: Phase-2 re-pass of cipher v13 test V13-B (helical pitch / inter-shell rotation). The original V13-B ran the K=2 single-K pitch formula 360°/(2ℓ+1) uniformly and returned INTERMEDIATE with a serious construction-equality flag (the lanthanide TCTP corpus is geometrically locked at 60°). Compass audit batch 6 flagged that the d↔f-pair corpus crosses the cycle-1/2 boundary and the K=3 trigonal cone-overlay alternative pitch was NEVER tested as a discriminator. The corrected configuration re-pre-registers the K=3 trigonal apex-overlay angular spacing (120°, B3a.1) as a parallel prediction for the d↔f cross-cycle pairs, staged by C1.3 cycle-boundary identification, and asks whether K=3 or K=2 better fits the residual against the geometric-lock null."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: V13-B-V2
  alt_id: F-V13-B-K3-CROSS-CYCLE
  reading_mode: "Axis 3 helical pitch (mode #1/#3) — K=2 vs K=3 cone-overlay angular spacing run in parallel; B3a.1 K=3 trigonal apex-overlay; C1.3 cycle-boundary staging"
  date: 2026-05-22
  cluster: Phase-2 (V13-series re-pass batch)
  supersedes: none — NEW test; original V13-B locked verdict (INTERMEDIATE) NOT modified
---

## 1. Scope and provenance

V13-B (`external_research/test_v13_b_helical_pitch_crystal_structures_2026-05-20.md`) tested cipher v13 Axis 3, the inter-shell helical pitch, with the locked 3D-regime formula **pitch = 360°/(2ℓ+1)**. For d↔f transitions this gives 51.43° (ℓ=2). Verdict: **INTERMEDIATE** — median |Δ| = 8.57° (inside the VALIDATED band <10°) BUT downgraded by a load-bearing construction-equality flag: 11 of 25 compounds are lanthanide tricapped-trigonal-prism (TCTP) aquaions [Ln(H₂O)₉]³⁺ whose 60° cap-triangle/prism-triangle offset is a **geometric invariant of the polyhedron**, not a shell-physics observable. Any predictor returning ~60° matches; cipher's 51.43° is 8.57° off the geometric lock. A flat-60° null beats cipher on median (0.00°).

Compass audit batch 6 (`compass_audit_batch6_2026-05-21.md` §2 V13-B row, §3) flagged the re-pass: the corpus is dominated by d↔f pairs (lanthanide TCTP, actinocenes) that **cross the cycle-1/2 boundary** — under catalog A3, d-block valence is Cycle 1 (K=2) but f-block is the f-shell-emergence regime. The test ran K=2 uniformly. The catalog B3a.1 (K=3 trigonal apex-together, 120° angular spacing) was never applied to the d↔f cross-cycle pairs, and catalog C1.3 cycle-boundary staging was not used. The audit's corrected config: "C1.3 cycle-boundary staging — identify d↔f pairs as cycle-1/2 boundary; run K=3 trigonal (B3a.1, 120°) parallel with K=2."

This is a **NEW V2 test (V13-B-V2)**. The original V13-B locked verdict STANDS and is NOT modified. Outcome-agnostic.

## 2. f-block contamination caveat (acknowledged)

Per `external_research/lanthanide_imported_terminology_sanity_check_2026-05-22.md`, the "4f → Cycle 2 K=3" block-adjacency assignment is a periodic-table import. This test does NOT use n_f as a cipher coordinate and does NOT predict from block/period membership. What it DOES use is the cipher-native geometric distinction: a d↔f inter-shell rotation is a transition involving the ℓ=3 f-shell, and the K-cone-overlay framework supplies two candidate angular-spacing geometries — K=2 (2 cones, hourglass) and K=3 (3 cones, trigonal apex-overlay at 120°). The test is a DISCRIMINATOR between these two cipher-native geometries on the d↔f residual; it is NOT a claim that the f-block "is Cycle 2". The cycle-boundary staging (C1.3) is used only to flag that d↔f pairs are the regime where the K=2-vs-K=3 ambiguity is live — the staging identifies the AMBIGUITY, the data adjudicates.

## 3. Reading-mode, layer, observable (LOCKED)

- **Reading mode:** Axis 3 helical pitch (catalog A7 mode #1 / #3, internal-topology helical K-nacci spiral). Two parallel readings:
  - **K=2 reading (original):** pitch = 360°/(2ℓ+1). For d↔f (ℓ_low=2): **51.43°**. UNCHANGED from V13-B.
  - **K=3 reading (new):** the K=3 trigonal apex-overlay (catalog B3a.1) places 3 cones at a shared apex at angular spacing 360°/K = **120°**. The cipher-native K=3 inter-cone pitch for a cross-cycle d↔f transition is 120°. This is the catalog A2-locked apex-overlay angular spacing for K=3, the same 120° that anchors SU(3) color / deuteron / triton.
- **Configuration:** B1.3 internal-topology read for the K=2 reading; B3a.1.* (K=3 trigonal apex-together) for the K=3 reading.
- **C-staging:** C1.3 — Stage 1 identifies whether the compound's inter-shell transition crosses the cycle-1/2 boundary (d↔f, d↔d-with-f-participation in actinocenes). Stage 2 applies the K-appropriate pitch: cycle-1-only (d↔d) → K=2 51.43°-class; cross-cycle (d↔f) → BOTH K=2 51.43° and K=3 120° predictions are scored, and the data selects.
- **Deviation metric:** symmetry-folded |Δ| in [0, 360°/n_sym), n_sym = ring symmetry of the rotation axis. IDENTICAL to V13-B §2.2 — the only physically meaningful metric.
- **Observable:** azimuthal inter-shell rotation offset in crystal structures. REUSED verbatim from V13-B §4 — same 25-compound corpus, same per-compound observed angles, no re-pull.

## 4. Pre-registered predictions (LOCKED before data analysis)

**P1 — K=3 d↔f pitch (the LOAD-BEARING discriminator):** for the d↔f cross-cycle pairs, the K=3 trigonal pitch 120° folds against each compound's n_sym. For the lanthanide TCTP class (n_sym=3): 120° mod 120° = 0°; observed 60° → folded |Δ| = 60° (worse than K=2's 8.57°). For SAP (n_sym=4): 120° mod 90° = 30°; observed 45° → folded |Δ| = 15°. For actinocenes (n_sym=8): 120° mod 45° = 30°; observed 0° → folded |Δ| = 30°. **Pre-registered prediction: K=3 does NOT improve on K=2 for the d↔f corpus** — i.e. the K=2 51.43° reading remains the better cipher-native fit, and the K=3 alternative is empirically rejected as the d↔f pitch.

(This is an outcome-agnostic pre-registration: the prediction is computed from the locked 120° geometry against the locked corpus angles BEFORE adjudication. It happens to predict K=3 will lose; the test still locks the gate so the data confirms or overturns it.)

**P2 — the construction-equality flag is NOT resolved by K=3:** the TCTP 60° geometric lock is independent of K. Neither K=2 (51.43°) nor K=3 (120°) is the geometric invariant 60°. The K=3 alternative does not rescue V13-B's construction-equality concern; if anything K=3 lands further from the TCTP lock. Pre-registered: the construction-equality flag stands regardless of K.

**P3 — cross-cycle staging adds no discriminating power:** because the d↔f corpus is dominated by polyhedron-geometry-locked angles (TCTP 60°, SAP 45°, actinocene 0°), the C1.3 cycle-boundary staging cannot extract a K-discriminating signal — both K predictions are scored against angles that are geometric invariants. Pre-registered: the staging confirms the V13-B finding that the corpus lacks an INDEPENDENT (non-polyhedron-locked) rotation observable.

**Verdict gates (LOCKED):** VALIDATED <10° median |Δ|; INTERMEDIATE 10–30°; ANTI_DIRECTION ≥30° with systematic range error; HONEST_NEG scattered. IDENTICAL to V13-B.

**Construction-equality null (MANDATORY):** the K=3 120° prediction is scored against the SAME nulls as V13-B §5 — 0°/30°/36°/45°/60° flat, 360°/ℓ_low, random uniform. The discriminating question: does K=3 beat the flat-60° null on the d↔f corpus? (Pre-registered answer: no.)

## 5. LOCKED verdict criteria

- **VALIDATED:** K=3 pitch lands median |Δ| <10° on the d↔f corpus AND beats the flat-60° null AND the cross-cycle staging extracts a K-discriminating signal not explained by polyhedron geometry.
- **INTERMEDIATE:** K=3 pitch median |Δ| in 10–30° (does not improve on K=2's already-INTERMEDIATE standing), OR K=3 fits comparably to K=2 but the construction-equality flag still stands. This is the pre-registered most-likely outcome — it would mean K=3 was tested as the audit-flagged discriminator and did not change the verdict tier.
- **HONEST_NEG:** the d↔f corpus provides no K-discriminating signal because the angles are all polyhedron-geometry-locked — i.e. neither K can be adjudicated because the observable is not cipher-independent. This is the honest outcome if P3 holds strictly.
- **ANTI_DIRECTION:** K=3 120° is systematically wrong-ranged (≥30° median with structured error).

## 6. Discipline anchors

`[Let the Data Speak]`, `[Take the Time to Get It Right]`, `[Test Description First]`, `[[feedback_cipher_no_corrections]]`, `[[feedback_cipher_native_language_in_tests]]`, `[[feedback_falsifiers_are_direction_not_failure]]`, `[[feedback_fblock_cycle_assignment_imported]]` (no n_f coordinate; cycle-boundary staging used only to flag the K-ambiguity). Original V13-B locked verdict NOT modified. K=3 120° is the catalog A2-locked apex-overlay angular spacing, not a fitted value. Construction-equality null mandatory and IDENTICAL to V13-B.

## 7. Data sources

- 25-compound crystal-structure corpus: REUSED verbatim from `external_research/test_v13_b_helical_pitch_crystal_structures_2026-05-20.md` §4 (Seiler & Dunitz 1979/1980; Haaland & Nilsson 1968; Albertsson & Elding 1976; Helmholz 1939; Hennig et al. 2007; etc. — all already cited in the V13-B sources). No new data pull.
- K-cone angular spacing: `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md`; catalog A2 / B3a.1.
