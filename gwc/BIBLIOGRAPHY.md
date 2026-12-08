# GWC Bibliography — top-level pointer

> The canonical project bibliography lives at
> `tests/lookup_findings/BIBLIOGRAPHY.md`.
>
> That file is the single source of truth for every reference cited by any
> finding doc in the project. It is maintained per the
> `[[feedback_findings_documentation_protocol]]` rules: every new external
> reference is slugged there before merging; slugs are immutable once
> published; every entry carries a `Used in:` map of all citing docs.
>
> This top-level pointer exists because some findings live outside
> `tests/lookup_findings/` (e.g. `findings/57_t17_phase2_dim_speed_verdict.md`)
> and need a project-root anchor.

## How to use

- **To cite a reference in a new finding doc**: use the inline form
  `[ref:slug-name]`. Add or update the entry in
  `tests/lookup_findings/BIBLIOGRAPHY.md` in the same commit. See its header
  for the full protocol.
- **To find what a slug points to**: open the canonical file and search for
  the slug.
- **To find what cites a reference**: look at the `Used in:` line on the
  reference's entry.

## Recently added (this session)

- 2026-05-15 — `[ref:taflove-hagness-2005]`, `[ref:garrett-mccumber-1970]`
  added for finding 57 (T-17 Phase 2 verdict). `[ref:steinberg-1993-photon-tunneling-time]`
  `Used in:` updated. See the maintenance log in
  `tests/lookup_findings/BIBLIOGRAPHY.md` for the dated entry.

## F-NESTED-K-CONE-APEX-V2 — Phase-2 apex-aligned nested-overlay re-pass (added 2026-05-21)

Companion doc: `external_research/test_f_nested_k_cone_apex_v2_2026-05-21.md`; pre-reg `tests/test_f_nested_k_cone_apex_v2_description.md`. Phase-2 re-pass of the two F-NESTED-K-CONE tests (dual-view PARTIAL-DUAL + bandwidth confirmer INVERSE-WINS-BANDWIDTH) flagged by `compass_audit_batch2_2026-05-21.md` Tests 12+13 as the ONLY two tests in the 63-test corpus using complete-overlap geometry (weighted-sum Σ w_K·pred_single_K). Corrected config: apex-aligned nested K-cone overlay (catalog B5.5.apex / B5.6.apex; A2 apex-overlay lock) — the complete-overlap weighted-sum is replaced by a cipher-native argmax-SELECTOR composite (K cones angularly disjoint at a shared apex cannot be summed; expansive-apex selects K*=min(K-set)=2 widest wedge, inverse-apex selects K*=max(K-set)=K_c narrowest wedge; the selectors are the argmax of the already-locked complete-overlap weight vectors = zero-temperature limit, no new free parameter). Verdict: INVERSE-UNIVERSAL-APEX — inverse-apex wins localization (L1 charge radii 9/12 per-record p=0.002; L3 lanthanide Q 14/14 p=0.001) AND the primary bandwidth corpus (B1 PDR mode count 32/34 p=0.000); B2 β₂ leans inverse on mean but stays ambiguous (null p=0.066, mean-vs-count split). VALIDATED-DUAL-APEX NOT triggered (expansive-apex lost B1 0/34). Apex geometry did NOT change the framework-level result vs the complete-overlap weighted-sum — it SHARPENED it (margins 7-9× larger) and explained the complete-overlap "single-K beats nested" puzzle: the apex argmax collapses each apex view onto a single-K reading, recovering single-K_c (the cycle's own K-nacci order, read by inverse-apex) as the operative cone where the complete-overlap blend smeared it. Recommended framework status: demote the bipolar dual-view permanently; lock the inverse-apex single-K_c selector as the operative nested-overlay reading. Original locked verdicts (PARTIAL-DUAL, INVERSE-WINS-BANDWIDTH) NOT modified.

[no new external references — the V2 re-pass re-reads the verbatim original dual-view + bandwidth-confirmer corpora with no new data pull: nuclear charge radii (Angeli & Marinova 2013, At. Data Nucl. Data Tables 99, 69 — already cited under the F-NESTED-K-CONE / charge-radii bibliography entries); AME2020 binding energies (Wang, Huang, Kondev, Audi, Naimi 2021, Chinese Physics C 45, 030003 — already cited); lanthanide nuclear electric quadrupole moments (Stone 2014, At. Data Nucl. Data Tables 111-112, 1 — already cited); PDR mode counts (F-PDR-1 corpus — Tonchev et al. 2017 PRL 119, 132502; Savran, Aumann, Zilges 2013 PPNP 70, 210 — already cited); RIPL-3 Raman2 β₂ Z=70-90 (Raman, Nestor, Tikkanen 2001, At. Data Nucl. Data Tables 78, 1 — already cited). The V2 re-pass is a re-reading of existing data under the corrected apex-aligned argmax-selector configuration; no new primary literature introduced.]

## F-CONVERGENT-PRECISION-FORECASTER (added 2026-05-22)

Test docs: pre-reg `tests/test_f_convergent_precision_forecaster_description.md`; execution report `external_research/test_f_convergent_precision_forecaster_2026-05-22.md`. Tests whether the φ-continued-fraction convergent ladder can be flipped from a defensive audit discriminator (A8/H6a) into a forward precision-forecaster. Verdict HONEST_NEG (held-out 1/5 hits = flat-null, log-log r=+0.12 — the ladder is a post-hoc classification, not a forward predictive tool; the framework does NOT gain architecture-derived error bars). New external reference:

[Hurwitz1891_MathAnn] Hurwitz, A. 1891. Über die angenäherte Darstellung der Irrationalzahlen durch rationale Brüche. *Mathematische Annalen* 39: 279-284. [Hurwitz's theorem: every irrational α has infinitely many rational approximations p/q with |α−p/q| < 1/(√5·q²), and √5 is the best constant — the best-rational-approximation bound underlying the convergent error ladder. Used to derive the q-driven forecaster RULE F.]

[internal-corpus / already-cited references — no new external citation needed: continued-fraction convergents-as-best-approximations theory from Hardy & Wright 2008 (*An Introduction to the Theory of Numbers*, 6th ed., Theorem 171 — already cited under the Fibonacci Derivations Part 2 entry). Held-out precisions re-read from existing test reports: test_f_quark_spin_depth_2026-05-21.md, test_f_muonic_cross_nucleus_systematics_2026-05-21.md, test_f_exotic_hadrons_k_composite_2026-05-21.md (all SU(6), PDG 2024, CREMA Lamb-shift, Engfer-Schneuwly/Borie 2012 sources already cited under their respective bibliography entries). Ladder framework: FIBONACCI_DERIVATIONS_PART2_2026-05-21.md, FIBONACCI_FINDINGS_SYNTHESIS_2026-05-21.md, CIPHER_VS_CONVENTIONAL_BASELINES_2026-05-22.md — all internal.]

## CYCLE-1 FIBONACCI MORPHOLOGY — the 1D→2D→3D build-up (added 2026-05-22)

Companion doc: `cipher_v13/CYCLE1_FIBONACCI_MORPHOLOGY_2026-05-22.md`. Foundational source inspection probing whether Cycle 1 (1D/2D/3D) has a per-dimension interference/harmonic morphology — the Cycle-1 analogue of Structure C (`STRUCTURE_C_READING_LAYER_2026-05-22.md`, documented only for Cycle 2's 4D/5D/6D). Finding: Cycle 1 HAS a per-dimension BUILD morphology (the Fibonacci-pair ladder `{1,1}→{2,3}→{3,5}`, the framerate build `3/8→5/8→8/8`, the pentagonal-frustration assembly chain `f|t→{3}→curvature→{5}→φ`, and the single-bridge 2D→3D overtone cascade `{2,3,5,7,11}`), but does NOT generate a Structure-C-style two-bridge INTERFERENCE sequence — the anti-Fibonacci bridge is a 4D overflow product, so Cycle 1 is structurally single-bridge ("binary / either-or"). The "Fibonacci that builds the Fibonacci" = the META-Fibonacci recurrence-order structure `2,3,5,8,13` (already in v13). Recommendation: v13 should formalize the Cycle-1 overtone-cascade/filter layer, explicitly as a single-bridge harmonic layer and NOT as a fabricated mirror of Structure C. No locked verdicts modified.

[no new external references — foundational source inspection of internal TLT/cipher documents only: `pentagonal_frustration_proof.txt` (Euler's formula 1758, Gauss-Bonnet 1848 — classical theorems, no citation slug needed; STEP 7 Fibonacci-pair ladder), `dimensional_progression_v2.txt`, `dimensional_overflow_mechanisms.txt`, `dimensional_formulas_extrapolated.txt`, `FIBONACCI_INTERFERENCE_DIMENSIONAL_2026-04-02.txt` (Structure-C source; 2D→3D overtone cascade), `DIMENSIONAL_RATIO_FRAMEWORK_COMPLETE_2026-04-12.txt` (meta-Fibonacci recurrence orders). The F_{2k}=F_k·L_k Lucas-doubling identity is Lucas 1878 — already cited under the FIBONACCI_DERIVATIONS_PART1 entry. No new primary literature introduced.]

---

## F-SQRT7-5D-RATIO — Structure C √7/φ-power empirical validation test (2026-05-22)

Test docs: pre-reg `tests/test_f_sqrt7_5d_ratio_description.md`; execution report `external_research/test_f_sqrt7_5d_ratio_2026-05-22.md`. The pre-registered √7/φ-power test of Structure C (the per-dimension interference reading layer, Tier 3 of the v13 Cycle-2 stack). Tests whether the √7 per-dimension factor — Structure C's unique 5D tag — appears in a measured 5D-hosted ratio observable above the per-cycle K-blind baseline and a random-irrational null. Primary observable O1 = ΔΣ/L_q (quark-spin/quark-orbital, 5D ground/4D substrate cross-layer ratio) = 2.000 measured; lands exactly on the rational K-blind 4D factor 2, NOT on the locked Structure-C prediction √7/2 = 1.3229 (P1 FAIL 33.86%). √7 loses the construction-equality null on all three counts (Null A K-blind baseline fits O1 exactly; Null B random-irrational post-hoc-scan trap p≈1.00; Null C wrong-layer 4D factor fits exactly). Verdict TOOL-AVAILABLE ONLY (negative) — Structure C stays a reading layer, the √7 tag is a structural fingerprint not a validated empirical win.

[no new external references — the test reuses the F-QUARK-SPIN-DEPTH / F-PROTON-SPIN-CRISIS observable set: HERMES2007_DeltaQ, COMPASS2010_Gamma1, COMPASS2017_DeltaQ, DSSV2009, DSSV2019, Constantinou2021_Lattice_Lq — all already cited under their respective F-QUARK-SPIN-DEPTH / F-PROTON-SPIN-CRISIS bibliography entries.]
