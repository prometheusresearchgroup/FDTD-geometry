# F-NUCLEUS-ROTATION-V2 — Pre-Registration (Test Description First)

**Test ID:** F-NUCLEUS-ROTATION-V2
**Date locked:** 2026-05-22 (BEFORE execution; BEFORE V2 data re-pull/re-analysis)
**Parent test:** F-NUCLEUS-ROTATION-DEPTH-SPIN (executed 2026-05-21, locked verdict ANTI_DIRECTION — NOT modified by this test)
**Re-pass flagged by:** `external_research/compass_audit_batch2_2026-05-21.md` Test #10 row + session discussion 2026-05-22.
**Discipline anchors:** `[Let the Data Speak]`, `[Take the Time to Get It Right]`, `[Test Description First]`, `[[feedback_cipher_no_corrections]]`, `[[feedback_cipher_native_language_in_tests]]`, `[[feedback_falsifiers_are_direction_not_failure]]`, `[[vertex-level-vs-class-level]]`, `[[constructive-band-reading]]`, `[[feedback_intellectual_honesty_first]]`.

---

## 0. Why a V2 — what the original established and what remains open

The original F-NUCLEUS-ROTATION-DEPTH-SPIN returned ANTI_DIRECTION, but the audit + session discussion identified that the result carries REAL load-bearing structure:

1. **The depth axis genuinely reads nuclear rotation.** |ρ(d, ω_rot)| = 0.7968 across n=331, random-shuffle p = 0.0000. This is a real signal, not noise.
2. **The original locked sign was inverted.** Locked: deeper d → tighter rotation (higher ω_rot). Data: deeper d → looser rotation (larger 2J/ℏ²). This matches the V13-C late-evening 2026-05-20 depth-axis-inversion correction (`[[c-potential-dimensional-trajectory]]` §"Post-V13-cycle direction-finding additions").
3. **Two issues remained:**
   - (a) Bohr-Mottelson irrotational scaling (Null B, J_irrot ∝ M·R²·β²) beat the depth-d-only trend by Δρ = +0.131. The depth coordinate alone does not capture per-nucleus deformation variance.
   - (b) Magic-shell nuclei broke the continuous-d reading catastrophically: Pb-208 residual 3099%, Po-210 846%, Pb-204 574%. Closed-shell nuclei are non-rotors (their first 2⁺ is a particle-hole excitation, not a rotational band-head); a smooth depth coordinate cannot flag them.

The original §9.4 + §9.8 explicitly flag the corrected reading direction: **d × β₂ × frustration-cascade combined reading.** This V2 pre-registers and executes that combined reading.

**This test does NOT re-test the original falsified direction.** The inverse depth direction (deeper d → looser rotation, larger 2J/ℏ²) is **LOCKED** as a pre-registered input, ratified by the original |ρ|=0.797 result and the V13-C correction. V2 tests whether layering β₂ (structural amplitude) and the frustration-cascade (magic-shell handling) onto the inverse-depth axis produces a combined predictor that beats Bohr-Mottelson irrotational.

---

## 1. Cipher reading configuration (locked per CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21)

| Catalog axis | V2 setting | Justification |
|---|---|---|
| A1 direction | **INVERSE** (deeper d → larger 2J/ℏ², looser rotation) | A1 anchor #2 is this very test; original |ρ|=0.797 ratifies inverse; V13-C correction |
| A2 geometry | **Apex-overlay** (B5.x cross-d, K cones meet at shared apex) | A2 lock; original test config audited CORRECT |
| A3 K / cycle | K=2 Cycle 1 / K=3 Cycle 2 via Compton-trajectory d = 1 + κ·log₁₀(A) | unchanged from original; both κ run |
| A6 level | **VERTEX-LEVEL** — per-nucleus 2J/ℏ² value predictions | A6 lock; not class-level partitions |
| A7 reading mode | **#7 dimensional-trajectory** (depth d) + **#12 frustration cascade {5,7,9,11,13}** (magic-shell handling) | combined multi-layer read; §"Mandatory reads" #2 |
| B-config | B5.2 / B5.4 cross-d INVERSE, apex variant | inverse cone-size rule, apex-aligned |
| C-staging | C1 + C2 (Stage 1 identifies magic-shell proximity via cascade; Stage 2 applies combined predictor) | C1.3 cycle-boundary + cascade flag |
| E-rule | E.2 dynamical SUB-POSITION SUM (for any cascade integer use); the β₂ term is a measured structural amplitude, not a K-nacci magnitude | β₂ is a measured datum, not predicted by cipher; the test is whether cipher's d-MODULATION of β₂ beats plain BM |

**Construction-equality discipline:** the combined predictor must beat (i) Bohr-Mottelson irrotational (the baseline to beat), (ii) hydrodynamic, (iii) random K-shuffle, (iv) β₂-only, (v) d-only — all locked nulls. β₂-only and d-only are the critical *component-isolation* nulls: a combined predictor that does not beat its own best single component is not promotable.

---

## 1.1 The frustration-cascade magic-shell reading (mode #12) — locked definition

Per `[[project_tlt_decoherence_framework]]` and the catalog (mode #12, "STRONGEST — nuclear magic-number cascade"), the frustration cascade {5,7,9,11,13} maps to the nuclear magic-number intruder-orbital structure: f₇/₂, g₉/₂, h₁₁/₂, i₁₃/₂ with degeneracies 8,10,12,14 = magic gaps. The cascade integers index the intruder orbitals that close the shells at the canonical magic numbers.

**Cipher-native magic-shell flag (LOCKED):** a nucleus is cascade-flagged as a "non-rotor / closed-shell" candidate when **Z OR N equals a canonical magic number** {2, 8, 20, 28, 50, 82, 126}, OR is within ±1 of one. The magic numbers are the shell closures the frustration cascade {5,7,9,11,13} terminates (per the f₇/₂…i₁₃/₂ intruder mapping). This is the cipher-native reading: the cascade does not predict rotation rate, it predicts WHICH nuclei are off the smooth rotor manifold (closed shells = non-rotors).

The frustration-cascade term is therefore a **binary structural gate** g_cascade(nucleus) ∈ {0, 1}: 1 if magic/near-magic (cascade-flagged non-rotor), 0 otherwise. This is the cipher-native magic-shell handling — it does not retune the trend, it identifies the corpus subset the smooth-d trend cannot cover.

This gate is fully determined by Z, N and the canonical magic set BEFORE any rotation data is pulled. It is locked here.

---

## 2. The combined predictor — functional form LOCKED before data

Per [Take the Time to Get It Right] + [Test Description First], the functional form and all free-parameter counts are locked here, BEFORE re-running the analysis.

### 2.1 Observables

- **O1 (primary):** 2J₁/ℏ² = 6/E(2⁺_1) [keV⁻¹]; equivalently ω_rot = E(2⁺_1)/2 [MeV/ℏ]. Full even-even corpus n=331 (Raman 2001 + Kibedi 2002 + ENSDF, RIPL-3 om-deformations.dat — same corpus as the original).
- **O2 (secondary):** backbending ω_c — DATA GAP per original §11.2 (not in RIPL-3 om-deformations). Carried as data-gap-noted; headline gate uses O1 only.
- **O3 (secondary):** g_R residual — DATA GAP per original §11.3. Carried as data-gap-noted; headline gate uses O1 only.

### 2.2 Combined predictor functional form (LOCKED)

The combined predictor for 2J₁/ℏ² is built in two stages:

**Stage 1 — cascade gate (mode #12).** Partition the corpus by g_cascade (§1.1):
- **Rotor manifold** (g_cascade = 0): open-shell nuclei, expected to follow a smooth collective-rotation law.
- **Cascade-flagged set** (g_cascade = 1): magic / near-magic nuclei, expected to be non-rotors (high E(2⁺), low 2J/ℏ²).

The combined predictor is FIT ONLY on the rotor manifold (g_cascade = 0). The cascade-flagged set is handled by a separate non-rotor prediction (see Stage 2b). This is the cipher-native magic-shell handling: the cascade removes non-rotors from the smooth fit rather than forcing them onto it.

**Stage 2a — combined d × β₂ predictor on the rotor manifold (LOCKED form):**

    log₁₀(2J/ℏ²)_pred  =  p · d  +  q · log₁₀(β₂)  +  s

A 3-parameter joint least-squares fit (p, q, s) across the rotor manifold. NO per-cycle break, NO per-element retuning. Locked rationale for each term:
- `p · d` — the inverse depth axis (A1 INVERSE; p is expected POSITIVE because larger 2J/ℏ² ↔ larger d ↔ looser rotation; deeper d → looser rotation is the locked inverse direction).
- `q · log₁₀(β₂)` — β₂ as a structural amplitude. Bohr-Mottelson's own J_irrot ∝ M·R²·β² motivates a β₂ power-law term; here cipher's d carries the M·R² mass/size scaling implicitly (d = 1 + κ·log₁₀(A)) and β₂ is layered as the independent deformation amplitude. The fit determines the β₂ EXPONENT q empirically — if q ≈ 2 the combined predictor recovers the BM β₂² scaling but with cipher's d replacing the explicit M·R²; if q ≠ 2 the cipher d-modulation differs from BM.
- `s` — intercept.

This is the *d-modulated β₂ reading*: cipher's depth coordinate and β₂ enter as independent log-linear terms, and the question the test answers is whether this 3-parameter combined form beats plain Bohr-Mottelson irrotational (also effectively a 1-2 parameter β₂²-scaling law).

**Stage 2b — cascade-flagged non-rotor prediction (LOCKED form):** for g_cascade = 1 nuclei, the cipher-native prediction is **"non-rotor"** — predicted 2J/ℏ² = the median 2J/ℏ² of the cascade-flagged set itself (a single locked constant per κ, i.e. cipher predicts these nuclei cluster at low 2J/ℏ² as a class, NOT on the smooth d-trend). This is a 1-parameter (median) prediction for the entire flagged class. The KEY test for the cascade term is whether removing these nuclei from the smooth fit AND predicting them as a low-2J/ℏ² cluster eliminates the catastrophic Pb-208/Po-210/Pb-204 residuals.

**Total free parameters:** 3 (Stage 2a fit p,q,s) + 1 (Stage 2b median constant) = 4. Bohr-Mottelson irrotational has 1 effective free parameter (overall normalization; the β₂² scaling and M·R² are fixed by physics). The combined predictor is allowed more parameters; the gates below require it to beat BM by a margin (Δρ ≥ +0.05) that is not trivially bought by parameter count — and the component-isolation nulls (β₂-only, d-only) directly test whether the extra parameters are load-bearing.

### 2.3 Construction-equality nulls (LOCKED)

| Null | Definition | Purpose |
|---|---|---|
| **Null B (PRIMARY baseline to beat)** | Bohr-Mottelson irrotational J_irrot = (9/(8π))·M·R²·β² ; R=1.2·A^(1/3) fm | the standard-physics scaling the combined reading must beat |
| **Null A** | Hydrodynamic J_hydro = (2/5)·M·R²·β²·(1−cos β)/(4π) (original locked form) | second standard-physics baseline |
| **Null d-only** | the original test's d-only quadratic predictor (3-param log₁₀ω = a·d + b·d² + c) | component-isolation: does adding β₂ help? |
| **Null β₂-only** | log₁₀(2J/ℏ²) = q'·log₁₀(β₂) + s' (2-param) | component-isolation: does adding d help? |
| **Null K-shuffle** | 10⁴ random shuffles of the K / cycle labels; recompute combined predictor | does the cascade/cycle structure carry signal? |
| **Null cascade-shuffle** | 10⁴ random re-assignments of the g_cascade flag (same count of flagged nuclei, random Z,N) | does the *specific* magic-number set matter, vs any random subset of equal size? |
| **Null random-d** | 10⁴ uniform random d' in [d_min,d_max]; recompute | confirms d signal is real (replicate of original Null C) |

All correlations are Spearman ρ (rank, average-rank ties) of predicted-2J/ℏ² vs observed-2J/ℏ² across the FULL corpus n=331 (rotor-manifold predictions from Stage 2a + cascade-flagged predictions from Stage 2b, recombined). Reporting full-corpus ρ ensures the cascade handling is scored honestly — a combined predictor that "fixes" the magic-shell nuclei only by excluding them from scoring would be cheating; they are scored, just predicted by Stage 2b.

---

## 3. Locked predictions

**P1 — Combined reading beats Bohr-Mottelson irrotational.**
Locked criterion: ρ(combined_pred, obs_2J) − ρ(Null_B_irrot, obs_2J) ≥ +0.05, full corpus n=331.

**P2 — Magic-shell outliers resolved.**
Locked criterion: the three original catastrophic outliers (Pb-208, Po-210, Pb-204) each have relative residual ≤ 0.50 (≤50%) under the combined predictor (down from 3099% / 846% / 574%). Additionally, the count of nuclei with relative residual ≥ 100% drops by ≥ 50% relative to the original (original had 54 such nuclei; V2 must have ≤ 27).

**P3 — Combined reading beats both component-isolation nulls.**
Locked criterion: ρ(combined) ≥ ρ(Null d-only) + 0.03 AND ρ(combined) ≥ ρ(Null β₂-only) + 0.03. (A combined predictor that does not beat its own best component is not a real combination.)

**P4 — Inverse depth direction holds under the combined reading.**
Locked criterion: the fitted depth coefficient p in Stage 2a is POSITIVE (larger d → larger 2J/ℏ² → looser rotation), AND ρ(d, 2J/ℏ²) restricted to the rotor manifold is positive (inverse direction confirmed). This is a confirmation gate, not a re-test of the falsified original sign.

**P5 — Cascade structure carries signal.**
Locked criterion: Null cascade-shuffle p < 0.05 (the specific magic-number set beats random equal-size subsets at flagging non-rotors), measured by: combined predictor full-corpus ρ with true g_cascade beats ρ with shuffled g_cascade in ≥ 95% of 10⁴ shuffles.

---

## 4. Verdict gates (LOCKED)

| Verdict | Condition |
|---|---|
| **VALIDATED** | P1 PASS (Δρ ≥ +0.05 vs BM irrotational) AND P2 PASS (magic-shell outliers resolved) AND P3 PASS (beats both component nulls) AND Null random-d p < 0.05 |
| **INTERMEDIATE** | P3 PASS (beats d-only by ≥ +0.03) but P1 FAIL (does not beat BM irrotational) — i.e. the combined reading improves on cipher's own d-only original but standard physics still wins |
| **HONEST_NEG** | P3 FAIL — the combined reading gives no improvement over d-only; the β₂ + cascade layers add nothing |
| **ANTI_DIRECTION** | P4 FAIL — the inverse depth direction does not hold under the combined reading (would contradict the original |ρ|=0.797 + V13-C; treated as a hard direction-finder) |

Outcome-agnostic: the combined reading MAY beat BM, MAY tie, MAY still lose. The gates are locked; the data adjudicates. Per `[[feedback_intellectual_honesty_first]]`, whichever verdict the data gives is reported prominently, including a still-losing result.

---

## 5. Method (locked execution steps)

1. Load corpus_with_d.json (n=331, from the original workdir — same Raman 2001 + Kibedi 2002 + ENSDF corpus, both κ calibrations already computed).
2. Compute g_cascade per nucleus from Z, N and canonical magic set {2,8,20,28,50,82,126} (±1 window). Lock this BEFORE touching rotation data — it is determined by Z,N only.
3. Partition: rotor manifold (g_cascade=0) vs cascade-flagged (g_cascade=1). Report counts per κ.
4. Stage 2a: 3-parameter joint LSQ fit log₁₀(2J/ℏ²) = p·d + q·log₁₀(β₂) + s on the rotor manifold only. Use |β₂| (the corpus stores beta2_observed; light-nucleus state-fit β₂>1 values are retained as in the original — flag count).
5. Stage 2b: cascade-flagged prediction = median observed 2J/ℏ² of the flagged set.
6. Recombine: full-corpus predicted-2J/ℏ² vector (rotor-manifold from 2a, flagged from 2b).
7. Compute Spearman ρ(combined_pred, obs_2J), full corpus.
8. Compute all nulls (§2.3): Null B, Null A, Null d-only, Null β₂-only, Null K-shuffle, Null cascade-shuffle, Null random-d.
9. Evaluate P1-P5 against locked criteria; assign verdict per §4.
10. Per-nucleus residual table; verify Pb-208/Po-210/Pb-204 specifically; count residual ≥ 100%.
11. Run both κ_Z57 and κ_Z8; report convergence/divergence.
12. If not VALIDATED, record direction-finders per `[[feedback_falsifiers_are_direction_not_failure]]`.

---

## 6. Data sources (carried from original; full citations in execution report + BIBLIOGRAPHY)

- [Raman2001_ADNDT], [KibediSpear2002_ADNDT], [RIPL3_OMdef_Fukahori2002] — E(2⁺) + β₂ corpus.
- [BohrMottelson1975_NuclearStructureVol2] — Null B irrotational form.
- [GreinerMaruhn1996_NuclearModels] — Null A hydrodynamic form.
- [Mayer1949_PR], [JensenSuess1949] — canonical magic numbers for g_cascade.
- [FRDM_Moller1995] — β₂ theoretical fallback (used in original corpus build).

---

## 7. Status

**PRE-REGISTRATION LOCKED 2026-05-22.** Functional form (§2.2), nulls (§2.3), predictions P1-P5 (§3), verdict gates (§4) all locked BEFORE execution. The inverse depth direction is a LOCKED INPUT (not re-tested). Execution report at `external_research/test_f_nucleus_rotation_v2_2026-05-22.md`.
