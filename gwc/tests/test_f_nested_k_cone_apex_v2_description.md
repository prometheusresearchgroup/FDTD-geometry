---
name: f-nested-k-cone-apex-v2
description: "F-NESTED-K-CONE-APEX-V2 pre-registration: Phase-2 apex-aligned re-pass of the F-NESTED-K-CONE nested overlay tests. The compass audit (batch 2, Tests 12+13) found the F-NESTED-K-CONE dual-view (PARTIAL-DUAL) and the bandwidth confirmer (INVERSE-WINS-BANDWIDTH) were the ONLY two tests in the 63-test corpus using COMPLETE-OVERLAP geometry (weighted-sum Σ w_K·pred_single_K). The apex-overlay audit (APEX_VS_COMPLETE_OVERLAY_AUDIT_2026-05-21.md) locked apex-aligned geometry as dominant (13 anchors, 0 against; catalog A2). This re-pass re-runs both nested directions under the CORRECT geometry — apex-aligned nested K-cone overlay (B5.5.apex / B5.6.apex): K cones meet at a shared apex, fan out at 360°/K angular spacing — and adjudicates whether VALIDATED-DUAL-APEX locks or INVERSE-UNIVERSAL-APEX holds. NEW locked V2 test. Original locked verdicts (PARTIAL-DUAL, INVERSE-WINS-BANDWIDTH) STAND UNMODIFIED. Test Description First: this doc LOCKS the apex composite rule, corpus, nulls, verdict gates BEFORE execution."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED_LOCKED
  test_id: F-NESTED-K-CONE-APEX-V2
  date: 2026-05-21
  re_pass_of:
    - F-NESTED-K-CONE-DUAL-VIEW
    - F-NESTED-K-CONE-BANDWIDTH-CONFIRMER
  corrected_config: B5.5.apex (expansive-apex) / B5.6.apex (inverse-apex)
  original_config_flagged: complete-overlap weighted-sum (Σ w_K · pred_single_K)
  original_verdicts_preserved: true
  cipher_native: true
  related:
    - "[[k-cone-overlay-framework]]"
    - "[[apex-vs-complete-overlay-audit-2026-05-21]]"
    - "[[nested-k-cone-overlay-reading-mode-2026-05-21]]"
    - "[[nested-k-cone-overlay-inverse-reading-mode-2026-05-21]]"
    - "[[bicone-doubling-adjudicated-by-mossbauer]]"
    - "[[reading-mode-domain-discipline]]"
    - "[[vertex-level-vs-class-level]]"
    - "[[constructive-band-reading]]"
    - "[[feedback_cipher_no_corrections]]"
    - "[[feedback_falsifiers_are_direction_not_failure]]"
---

## Pre-registration frontmatter

**Test ID**: F-NESTED-K-CONE-APEX-V2
**Status**: PRE_REGISTERED_LOCKED. Locked BEFORE execution per `[Test Description First]`.
**Date pre-registered**: 2026-05-21
**Re-pass of**: F-NESTED-K-CONE-DUAL-VIEW (PARTIAL-DUAL) + F-NESTED-K-CONE-BANDWIDTH-CONFIRMER (INVERSE-WINS-BANDWIDTH)
**Corrected configuration**: apex-aligned nested K-cone overlay — B5.5.apex (expansive) / B5.6.apex (inverse) per `CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` Part B5
**Discipline anchors**: `[Let the Data Speak]`, `[Test Description First]`, `[Take the Time to Get It Right]`, `[[feedback_cipher_no_corrections]]`, `[[feedback_cipher_native_language_in_tests]]`, `[[feedback_falsifiers_are_direction_not_failure]]`, `[[reading-mode-domain-discipline]]`, `[[vertex-level-vs-class-level]]`.

**CRITICAL DISCIPLINE NOTE**: The original locked verdicts (PARTIAL-DUAL from F-NESTED-K-CONE-DUAL-VIEW; INVERSE-WINS-BANDWIDTH from the confirmer) are NOT modified by this test. They stand as the complete-overlap result. This V2 is a NEW test under the A2-locked apex geometry. Outcome-agnostic: it may confirm inverse-universal, resurrect bipolar dual-view, or show neither.

---

## 1. Why this re-pass exists

### 1.1 The audit finding

The compass audit batch 2 (`compass_audit_batch2_2026-05-21.md`, Tests 12 + 13) found that the F-NESTED-K-CONE dual-view and its bandwidth confirmer aggregate the K cones by a LOCKED weighted-sum:

```
pred_complete_overlap(c) = Σ_{K ∈ K-set(c)}  w_K · pred_single_K(c)
```

Per catalog A2 (`APEX_VS_COMPLETE_OVERLAY_AUDIT_2026-05-21.md` §1.11, §4.1), this weighted-sum aggregation IS **complete-overlap geometry** — K cones sharing the same symmetry axis and full envelope, range-overlapping readings on a shared scalar axis. It is the ONLY complete-overlap usage among the 63 audited tests. The catalog locked **apex-overlap as the dominant geometry** (A2: 13 anchors, of which 3 are forced-by-physics — Mössbauer EFG, V13-A chirality, T5.1 SU(3); 0 independent anchors support complete-overlap).

### 1.2 What apex geometry changes

Under **apex-overlap** the K cones of a cycle's K-set share ONLY an apex point and fan outward at 360°/K angular spacing — each K cone occupies a DISTINCT angular slot. They do NOT share a full envelope. Consequence (catalog A2 §4.1, verbatim): "each nucleus would be ANGULARLY ASSIGNED to one K's vertex ... the 'weights w_K' become categorical assignment probabilities, not continuous mixing coefficients."

The complete-overlap weighted-sum has NO angular-position interpretation. The apex composite rule must be DERIVED from the apex angular structure — Section 2.

---

## 2. The apex-aligned composite reading rule (cipher-native derivation)

### 2.1 Statement of the geometry

For a system in cycle c, the K-set is unchanged from the original pre-regs:

```
K-set(cycle c) = { 2, 3, 5, 8, ... }[1..c]
C1={2}; C2={2,3}; C3={2,3,5}; C4={2,3,5,8}
```

Under **apex-aligned** geometry: all |K-set| cones meet at a single shared apex. Each K cone fans out into its own angular slot; the K cone has angular spacing 360°/K between its own K sub-cones (canonical_pts(K) angular eigenmode per `[[bicone-doubling-adjudicated-by-mossbauer]]`), and the cone's HALF-VERTEX subtense (the angular sharpness of the cone wedge) is **θ_K = 180°/K** (half of the 360°/K full angular wedge).

This is cipher-native: the framework's "180°/120°/72°/45° angular spacing" language IS apex-overlap language (catalog A2; APEX audit §2.1). K=2 → 180° wedge (θ_2 = 90°); K=3 → 120° wedge (θ_3 = 60°); K=5 → 72° (θ_5 = 36°); K=8 → 45° (θ_8 = 22.5°).

### 2.2 The composite rule is a SELECTOR, not a SUM

Under complete-overlap, cones share an envelope, so the prediction is a continuous weighted blend across all K. **Under apex-overlap the cones do NOT share an envelope** — each K cone is a separate angular structure at a separate angular slot. There is no shared scalar axis to integrate the blend over. Cipher-native consequence:

> **The apex composite rule reads the observable at ONE K cone's angular vertex — the K cone selected by the observable's angular nature. The composite is an ARGMAX SELECTOR over K, not a Σ over K.**

This is the direct cipher-native translation of catalog A2 §4.1 ("per-element categorical K-vertex assignment, NOT continuous weighted mixing"). It is forced by the geometry: apex cones are angularly disjoint; you cannot sum a prediction across angularly-disjoint cones the way you can across concentric same-axis cones.

### 2.3 The selection rule — derived from apex angular sharpness

Each K cone has an angular sharpness set by its wedge subtense θ_K = 180°/K. Smaller K → wider wedge (more angular SPREAD = bandwidth/expression). Larger K → narrower wedge (tighter angular LOCALIZATION). This is exactly the bandwidth-vs-localization split, but now read GEOMETRICALLY off the apex wedge angle rather than off a concentric radius.

The two directions (the same two directions as the original expansive/inverse pre-regs, re-derived under apex geometry):

- **Expansive-apex (B5.5.apex)**: bandwidth/expression direction. The observable reads from the K cone with the WIDEST angular wedge = the SMALLEST K in the cycle's K-set. Cipher-native rationale: bandwidth/expression observables are angular-spread observables; the widest-wedge cone carries the broadest angular expression. **Selector: K* = min(K-set(c))**, i.e. K* = 2 for every cycle with |K-set|≥1.
  - Refinement (vertex-level, locked): expansive-apex is NOT a flat "always K=2." The widest OPERATIVE wedge is selected per the observable's cycle. For C1 the only cone is K=2. For C2/C3/C4 the bandwidth-expression read takes the widest wedge — K=2 — UNLESS the observable's own angular structure (its cycle-c sub-position) points at a deeper cone. Because the bandwidth axis is the EXPRESSION/SPREAD axis and the widest wedge dominates spread, the locked expansive-apex selector is **K* = min(K-set(c)) = 2**. (This is the apex-geometry analog of the complete-overlap expansive weights peaking at K=2: w_2 = 0.554 > 0.446 at C2, 0.420 largest at C3, 0.358 largest at C4. The argmax of the locked expansive weights IS K=2 at every cycle — apex geometry SHARPENS that argmax to a hard selection.)

- **Inverse-apex (B5.6.apex)**: localization direction. The observable reads from the K cone with the NARROWEST angular wedge = the LARGEST K in the cycle's K-set. Cipher-native rationale (Compton/de Broglie 1/f localization, `[[compton-debroglie-cipher-filter-reframing]]`): localization observables are tight-angular observables; the narrowest-wedge cone carries the deepest localization. **Selector: K* = max(K-set(c))**, i.e. K* = K_c, the cycle's own K-nacci order (C1→2, C2→3, C3→5, C4→8).
  - This is the apex-geometry analog of the complete-overlap inverse weights peaking at the cycle's highest K: w_inv at C2 = {0.4468, **0.5532**}, C3 = {0.2518, 0.3118, **0.4364**}, C4 = {..., **0.3729** at K=8}. The argmax of the locked inverse weights IS K_c at every cycle — apex geometry SHARPENS that argmax to a hard selection.

### 2.4 Why the SELECTOR is the correct cipher-native apex rule (not post-hoc)

1. **Forced by geometry.** Apex cones are angularly disjoint (catalog A2; APEX audit §1.11). A weighted sum requires a shared envelope; apex cones have none. The only geometrically-admissible composite is "read at one cone."
2. **The argmax of the LOCKED complete-overlap weights.** The expansive-apex selector K*=min and inverse-apex selector K*=max are NOT new free choices — they are exactly the argmax of the already-locked w_K (expansive) and w_K_inv (inverse) weight vectors from the original pre-regs. Apex geometry converts the soft weighted blend into a hard argmax of the SAME weight structure. No new parameter is introduced; the apex rule is the zero-temperature limit of the locked complete-overlap rule.
3. **Cipher-native angular basis.** Wedge subtense θ_K = 180°/K is the framework's own apex angular-spacing language (catalog A2; "120°/72°/45°"). The bandwidth↔widest-wedge, localization↔narrowest-wedge mapping is the apex-geometry restatement of the catalog's bandwidth-vs-metric duality.
4. **No retrofitting.** The selectors are locked here BEFORE execution. K* = min(K-set) for expansive-apex; K* = max(K-set) for inverse-apex.

### 2.5 Apex composite rule — LOCKED

```
pred_expansive_apex(c) = pred_single_K( K* = min(K-set(c)) )         # widest wedge
pred_inverse_apex(c)   = pred_single_K( K* = max(K-set(c)) = K_c )   # narrowest wedge
```

where `pred_single_K` is the SAME single-K reading rule used in the original dual-view + confirmer (Section 3.2). Only the COMPOSITION changes — argmax-select replaces weighted-sum. The single-K reading rules are inherited UNCHANGED so the V2 is a clean head-to-head with the complete-overlap result.

**Worked apex selectors (LOCKED):**

| Cycle | K-set | Expansive-apex K* (min) | Inverse-apex K* (max) |
|---|---|---|---|
| C1 | {2} | 2 | 2 |
| C2 | {2,3} | 2 | 3 |
| C3 | {2,3,5} | 2 | 5 |
| C4 | {2,3,5,8} | 2 | 8 |

Note: at C1 the two apex views COINCIDE (single cone). At C2/C3/C4 they diverge — this is where the test discriminates.

---

## 3. Observable corpus (SAME as original dual-view + bandwidth confirmer)

Per the brief: run on the SAME observable corpus as the original dual-view + bandwidth confirmer, plus the β₂ Z=70-90 corpus.

### 3.1 Localization classes (inverse-apex's native domain)

- **L1 — Nuclear charge radii r_ch**: 12 Z-stratified anchor nuclei (Z=6,20,28,40,50,58,64,70,82,92,94,96), Angeli-Marinova 2013. Same set as dual-view §4.1.
- **L2 — Binding energy per nucleon B/A**: same 12 anchors, AME2020. Same set as dual-view §4.2. (Carried for completeness; the dual-view found the locked B/A formula is wrong-axis — flagged, see §6.)
- **L3 — Lanthanide Q magnitude**: 14 lanthanide ions, Stone 2014, via F-LANTHANIDE-MOMENTS-K3 results.json. Same set as dual-view §4.3.

### 3.2 Bandwidth classes (expansive-apex's native domain)

- **B1 — PDR mode count**: 34 nuclei, F-PDR-1 corpus (Tonchev/Savran NRF compilation). Same PRIMARY corpus as the bandwidth confirmer §4.
- **B2 — β₂ deformation Z=70-90**: 72 nuclei, RIPL-3 Raman2. Same set as dual-view §4.4. (β₂ is the boundary class — primarily bandwidth-class per the inverse pre-reg §2; carried as the bandwidth confirmer's GDR analog was degenerate-range, PDR is the cleaner bandwidth observable.)

### 3.3 Single-K reading rules (LOCKED, inherited verbatim from original tests)

- **r_ch**: `r_ch_K = 1.2 · A^{1/3} · (τ_2/τ_K)^{1/3}` (dual-view §3.1).
- **B/A**: `B/A_K = 15.78 · (τ_K/τ_8)` (dual-view §3.1; flagged wrong-axis but kept for head-to-head parity).
- **Q**: `Q_K = (3/√(5π)) · Z · ⟨r²⟩ · (1/sub_K_ground)`, ⟨r²⟩ = (1.2·A^{1/3})²·0.01 b (dual-view §3.1).
- **β₂**: `β₂_K = 1/(sub_K × τ_K)`, sub by magic-shell adjacency d_min ≤2 substrate / 3-4 ground / ≥5 peak (dual-view §3.1; F-MIXED-K precedent).
- **PDR mode count**: `pred_K = SUBPOS[K][sub]`, sub by magic-shell adjacency (bandwidth confirmer §3.1; F-PDR-1 P2 sub-position SUM reading).

K-nacci sub-position SUMs (LOCKED): K=2 {2,3,5}; K=3 {4,7,13}; K=5 {6,9,16}; K=8 {9,14,23}. τ_K: 2→1.6180, 3→1.8393, 5→1.9659, 8→1.9960.

Cycle assignment: `d = 1 + κ_Z57·log₁₀(A)`, κ_Z57 = 1.0717; C1 d<3, C2 3≤d<6, C3 6≤d<9, C4 d≥9 (same as both original tests).

---

## 4. Construction-equality nulls (LOCKED, minimum 5)

### N1 — Single-K=2 reading
Standard K-cone overlay with K=2 only. (At C1, identical to both apex views.)

### N2 — Single-K=3 reading
Standard K-cone overlay with K=3 only.

### N3 — Single-K=5 / Single-K=8 reading (per cycle's K_c)
Standard single-K reading at the cycle's highest K (K=5 for C3, K=8 for C4).

### N4 — Complete-overlap weighted-sum (the ORIGINAL geometry, head-to-head)
The original dual-view weighted-sum `Σ w_K · pred_single_K` for BOTH expansive and inverse weights. This is the PRIMARY discriminating null: does apex geometry change the result vs complete-overlap? (Direct re-use of the locked w_K / w_K_inv vectors.)

### N5 — Random-K selector null (universal)
For each record, select K* uniformly at random from the cycle's K-set. 1000 trials, seed 20260521. Report p = fraction of random-selector trials beating each apex view's mean rel_err.

### N6 — Anti-apex (selector reversed)
Expansive-apex reads K*=max; inverse-apex reads K*=min (the reversed selectors). Direction-finder: if anti-apex beats the locked apex selectors, the bandwidth↔widest-wedge / localization↔narrowest-wedge mapping is wrong.

### N7 — Best-single-K oracle (lower bound)
Per record, the single-K with smallest rel_err. Aggregate mean = oracle lower bound. (Apex views CANNOT beat this by construction when the apex selector ≠ the per-record-best K; reported for context.)

---

## 5. Verdict gates (LOCKED before data)

### 5.1 Per-class gates (apply both original pre-regs' locked gates)

Per the expansive pre-reg §5 and inverse pre-reg §6, adapted to the apex-selector composite:

- **Localization class** (L1, L3 primary; L2 carried-but-flagged): inverse-apex wins if inverse-apex mean rel_err < expansive-apex mean rel_err AND inverse-apex beats random-K null (N5) at p<0.05, on a majority of localization sub-classes.
- **Bandwidth class** (B1 PDR primary, B2 β₂ secondary): expansive-apex wins if expansive-apex mean rel_err < inverse-apex mean rel_err AND expansive-apex beats random-K null (N5) at p<0.05, on the PRIMARY bandwidth corpus (B1 PDR).

### 5.2 DUAL-VIEW META-VERDICT (5-class structure, apex-labelled)

| Meta-verdict | Trigger |
|---|---|
| **VALIDATED-DUAL-APEX** | inverse-apex wins localization class AND expansive-apex wins bandwidth class, each clearing the random-K null at p<0.05 |
| **INVERSE-UNIVERSAL-APEX** | inverse-apex wins BOTH localization AND bandwidth classes |
| **PARTIAL-DUAL-APEX** | one direction wins its native class; the other does not clear gates |
| **EXPANSIVE-UNIVERSAL-APEX** | expansive-apex wins both classes |
| **CROSS-CLASS-INVERTED-APEX** | expansive-apex wins localization AND inverse-apex wins bandwidth |
| **HONEST_NEG-DUAL-APEX** | neither apex view wins decisively on any class |

### 5.3 Head-to-head with complete-overlap (the re-pass question)

Pre-locked comparison: for each class, report whether the apex meta-verdict MATCHES or DIFFERS from the complete-overlap result (PARTIAL-DUAL dual-view; INVERSE-WINS-BANDWIDTH confirmer). The re-pass adjudicates:
- If apex result = INVERSE-UNIVERSAL-APEX → confirms the complete-overlap finding (inverse wins both axes); apex geometry does NOT resurrect the bipolar dual-view.
- If apex result = VALIDATED-DUAL-APEX → apex geometry RESURRECTS the bipolar dual-view; the complete-overlap weighted-sum was smearing the bandwidth-axis signal.
- If apex result = PARTIAL-DUAL-APEX or HONEST_NEG-DUAL-APEX → neither; apex geometry confirms the framework state is unresolved.

### 5.4 Anti-apex gate
If anti-apex (N6) beats the locked apex selectors on a class, the bandwidth↔widest / localization↔narrowest mapping is FALSIFIED for that class — logged as a direction-finder, not a framework pivot.

---

## 6. Pre-locked predictions (worked, before data)

Per `[Test Description First]`, the apex selectors give DETERMINISTIC predictions per class (argmax-select, not blend):

- **L1 r_ch**: expansive-apex always reads K=2 (largest r_ch prediction, R0·A^{1/3} hard-sphere); inverse-apex reads K_c (K=3 for C2 nuclei, contracted radius). Since r_ch_obs is systematically SMALLER than the K=2 prediction (dual-view §4.1 found ~25% over), inverse-apex (contracted, K_c) is pre-predicted to beat expansive-apex on r_ch. CONSISTENT with the complete-overlap inverse-wins-r_ch.
- **L3 Q**: expansive-apex reads K=2 (Q_K2, sub_2 small → large Q); inverse-apex reads K_c. The complete-overlap test found inverse beat expansive 14/14 on Q. Under apex, inverse-apex reads a higher-K (larger sub → smaller Q) which is the contraction direction. Pre-predicted: inverse-apex beats expansive-apex on Q.
- **B1 PDR mode count**: expansive-apex reads K=2 (SUBPOS[2] = {2,3,5}, low values); inverse-apex reads K_c (SUBPOS[3]={4,7,13} for C2, higher values). PDR mode counts observed are 8-22 — HIGH. Inverse-apex's higher-K prediction is closer to the observed high counts. Pre-predicted: inverse-apex beats expansive-apex on PDR mode count — CONSISTENT with the bandwidth confirmer's INVERSE-WINS-BANDWIDTH.
- **B2 β₂**: expansive-apex reads K=2 (β₂_K2 = 1/(2·τ_2) ≈ 0.309, large); inverse-apex reads K_c (β₂_K3 ≈ 0.136 for C2). β₂_obs at Z=70-90 spans 0.01-0.35. The narrower inverse-apex prediction sits near the median; pre-predicted ambiguous, leaning inverse on mean.

**Pre-locked expectation (honest, outcome-agnostic)**: the apex selectors are pre-predicted to give INVERSE-UNIVERSAL-APEX — because the expansive-apex K*=min=2 selector reads the WIDEST/SHALLOWEST cone, whose single-K=2 predictions are the FARTHEST from every observed corpus (r_ch over-predicts, Q over-predicts, PDR under-predicts, β₂ over-predicts), while inverse-apex's K_c selector reads tighter predictions closer to the data. BUT this is a prediction, not the verdict — the data adjudicates. If the data instead shows expansive-apex winning the bandwidth class (PDR or β₂), VALIDATED-DUAL-APEX locks. The test is genuinely outcome-agnostic.

---

## 7. Cipher-native discipline check

**Cipher-native**: K-set per cycle (K-cone overlay framework); apex angular geometry + wedge subtense θ_K=180°/K (catalog A2 apex-overlay lock); argmax-selector composite (forced by apex disjointness; = zero-temperature limit of the locked w_K); single-K reading rules (inherited verbatim from the locked original tests); cycle assignment κ_Z57 (F-NUCLEUS-ROTATION-DEPTH-SPIN).

**Borrowed (flagged)**: Planck h / eV in the dim-quadratic (inherited, multiplicative-uniform); a_V = 15.78 MeV in the B/A formula (inherited, flagged wrong-axis in the dual-view — L2 carried but not promotable).

**NOT in this pre-reg (anti-fitting)**: no new free parameter; the apex selectors K*=min / K*=max are the argmax of the ALREADY-LOCKED w_K vectors. No per-observable selector tuning. No retrofitting of the original locked verdicts.

---

## 8. Re-pass discipline for misses

Per `[[reading-mode-domain-discipline]]` Component 2: every miss documented in the execution report's audit trail; compute what each single-K + the complete-overlap (N4) predict for the same observable; if a single-K or complete-overlap would have validated, that is direction-finding evidence (framework-reach boundary or wrong-axis observable). No retroactive reclassification; no post-hoc apex-variant invention.

---

## 9. Cross-references

- `cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` — B5.5/B5.6 apex configs; A2 apex-overlay lock
- `cipher_v13/APEX_VS_COMPLETE_OVERLAY_AUDIT_2026-05-21.md` — apex-vs-complete-overlay audit (§4.1 the dual-view critical case)
- `external_research/compass_audit_batch2_2026-05-21.md` — Tests 12+13 RE-PASS-NEEDED flag
- `tests/test_f_nested_k_cone_overlay_description.md` — expansive complete-overlap pre-reg (locked w_K)
- `tests/test_f_nested_k_cone_overlay_inverse_description.md` — inverse complete-overlap pre-reg (locked w_K_inv)
- `external_research/test_f_nested_k_cone_dual_view_2026-05-21.md` — PARTIAL-DUAL (locked, preserved)
- `external_research/test_f_nested_k_cone_bandwidth_confirmer_2026-05-21.md` — INVERSE-WINS-BANDWIDTH (locked, preserved)
- `[[bicone-doubling-adjudicated-by-mossbauer]]` — apex-overlap angular-eigenmode anchor
- `[[feedback_falsifiers_are_direction_not_failure]]`, `[[feedback_cipher_no_corrections]]`, `[[vertex-level-vs-class-level]]`

---

## 10. Status

**PRE_REGISTERED_LOCKED 2026-05-21.** Apex composite rule (argmax-selector), corpus, nulls, verdict gates locked BEFORE execution. The original PARTIAL-DUAL / INVERSE-WINS-BANDWIDTH verdicts are NOT modified. Execution report: `external_research/test_f_nested_k_cone_apex_v2_2026-05-21.md`.

**END OF PRE-REGISTRATION DOCUMENT — LOCKED 2026-05-21**
