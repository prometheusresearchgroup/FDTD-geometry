# FLUID-1 — Fano q-parameter distribution per cipher class on autoionization line shapes (Pre-registration)

**Status:** PRE-REGISTERED 2026-05-20. User sign-off received on Sections 2 through 7 as written. Element corpus + cipher class definition + ANOVA design + directional prediction + verdict gates are LOCKED and CANNOT be changed after the first run. Companion to F-SPHERE-1; parallel atomic-side track per user 2026-05-20 — Track A in `[[fluid-band-photon-interaction]]`. Per `[Test Description First]`.

**Slug:** `fluid_1_fano_q_cipher_class_anova`
**Project:** Geometric Wave Compute / cipher v12.5
**Author:** GWC / cipher team
**Origin:** proposed by light-bands-through-liquid corpus research agent 2026-05-20 (see `external_research/light_bands_through_liquid_corpus_2026-05-20.md` Section 5).
**Discipline anchors:**
`[[feedback_cipher_no_corrections]]`, `[[feedback_cipher_per_electron_not_block_shell]]`, `[[feedback_cipher_native_vocabulary_no_pauli_imports]]`, `[[feedback_cipher_native_language_in_tests]]`, `[[feedback_intellectual_honesty_first]]`, `[[feedback_findings_documentation_protocol]]`, `[[feedback_falsifiers_are_direction_not_failure]]`, `[[fluid-band-photon-interaction]]`.

---

## 1. Hypothesis under test (one paragraph)

The Fano q-parameter quantifies the asymmetry of a resonance line shape (q → ∞: pure Lorentzian / symmetric; q → 0: window resonance; q ~ ±1: maximally asymmetric Fano profile). Asymmetry arises from discrete-state coupling to a continuum (Fano 1961). Per the fluid-band photon-interaction reframing (`[[fluid-band-photon-interaction]]`), cipher class — the per-electron cipher harmonic vocabulary appearing in an element — should predict the *coupling channel structure* of bound-electron states to continuum, and therefore should predict the |q| distribution measured in autoionization line shapes. Operationalized: cipher class group membership predicts |q| centroid via one-way ANOVA on the locked element corpus. **VALIDATED** at ANOVA F-test p < 0.01 AND between-class η² ≥ 0.30 AND directional Spearman ρ(|cipher class|, mean |q|) sign-consistent. **HONEST_NEG** at p > 0.10 OR η² < 0.10. Direction prediction registered Section 3.3 but is NOT load-bearing for primary verdict — primary is the unsigned ANOVA.

---

## 2. Cipher class extraction — LOCKED

Per `[[feedback_cipher_per_electron_not_block_shell]]`: cipher class for an element is the per-element `cipher_harmonics_union` field already present in `summary.json` — the set of primes from cipher's vocabulary `{2, 3, 5, 7, 11, 13}` that appear in the element's representation. **This is set-valued, not aggregated.**

For each element Z in the corpus (Section 3):
- Load `el = load_element_v13(Z)` from `_v13_common.py`
- Take `class_set_Z = frozenset(el.cipher_harmonics_union)`
- Group elements by `class_set_Z` for ANOVA

**Cardinality summary derived (not aggregated input):** `|class_set_Z|` ∈ {1, 2, 3, 4, 5, 6} — used only for the Section 3.3 directional secondary check.

---

## 3. Element corpus — LOCKED (n = 10)

Restricted to elements where published Fano-q values for autoionization resonances are well-established in the peer-reviewed literature. Per `[[feedback_intellectual_honesty_first]]`: corpus size is small but each row is a single canonical published q value or weighted mean across the literature.

| # | Element | Z | Autoionization series | Reference for q | Expected `cipher_harmonics_union` |
|---|---|---|---|---|---|
| 1 | He | 2 | 2s2p ¹P° series | Madden & Codling 1965 PRL [ref:madden-codling-1965]; refined Domke 1995 [ref:domke-1995] | `{2}` |
| 2 | Ne | 10 | 2p⁵ns/nd series | Codling 1967 [ref:codling-1967]; Schulz 1996 [ref:schulz-1996-ne] | `{2, 3}` |
| 3 | Ar | 18 | 3p⁵nl series | Sorensen 1994 [ref:sorensen-1994-ar]; Schulz 1996 [ref:schulz-1996-ar] | `{2, 3}` |
| 4 | Kr | 36 | 4p⁵nl series | King 1977 [ref:king-1977-kr]; Aksela 1994 [ref:aksela-1994-kr] | `{2, 3, 5}` |
| 5 | Xe | 54 | 5p⁵nl series | King 1977 [ref:king-1977-xe]; Yoshii 2005 [ref:yoshii-2005-xe] | `{2, 3, 5}` |
| 6 | Ba | 56 | 6sns ¹S₀ series | Lucatorto 1981 [ref:lucatorto-1981]; Connerade 1998 [ref:connerade-1998] | `{2, 3, 5}` |
| 7 | Eu | 63 | 4f⁷6s autoionization | Connerade 1998 [ref:connerade-1998]; Cohen 1999 [ref:cohen-1999-eu] | `{2, 3, 5, 7}` |
| 8 | Yb | 70 | 6sns/6snd series | Lange 1991 [ref:lange-1991-yb]; Aymar 1996 [ref:aymar-1996-yb] | `{2, 3, 5, 7}` |
| 9 | Cs | 55 | 6snp series | Connerade 1998 [ref:connerade-1998] | `{2, 3, 5}` |
| 10 | Sr | 38 | 5sns ¹S₀ series | Wynne 1981 [ref:wynne-1981-sr]; Aymar 1987 [ref:aymar-1987-sr] | `{2, 3, 5}` |

**Locked.** No additions, no removals based on results. If a citation cannot be resolved during execution, the row is flagged DATA_LIMITED and reported; if 3+ rows hit DATA_LIMITED, the test verdict downgrades to DEBUG and is re-pre-registered with the available data.

### 3.1 Cipher class groupings expected (Section 2 → Section 3 outcome)

Expected group structure on n=10 corpus:
- `{2}`: He (n=1)
- `{2, 3}`: Ne, Ar (n=2)
- `{2, 3, 5}`: Kr, Xe, Ba, Cs, Sr (n=5)
- `{2, 3, 5, 7}`: Eu, Yb (n=2)

Group sizes are unbalanced; ANOVA F handles this. Welch's correction applied if variance homogeneity violated.

### 3.2 q-value extraction rule — LOCKED

For each element, take the median |q| across published Fano-fit values for the autoionization series listed in column 4. If multiple references disagree (within-element spread > 30%), report all values AND use the median. Refusing to fit if the primary source's q is sign-ambiguous (some series have q-sign convention differences).

**|q| is used, not signed q.** Sign of q depends on phase convention and choice of background; absolute value is the geometric content. This is the cipher-clean axis.

### 3.3 Directional prediction (secondary, not load-bearing for primary verdict)

If cipher class cardinality reflects channel-coupling richness, then **larger `|cipher_harmonics_union|` should predict more asymmetric (lower |q|) line shapes**. Secondary directional check: Spearman ρ(`|class_set|`, mean |q|) — predicted SIGN NEGATIVE if cipher's fluid-band-coupling reading is right.

**Important:** this directional prediction is a *secondary diagnostic*, NOT the primary gate. Cipher could legitimately predict that class membership explains |q| variance without that variance being monotone in cardinality. Section 7's primary gate is the unsigned ANOVA.

---

## 4. ANOVA design — LOCKED

- **One-way ANOVA** with cipher class (frozenset of harmonics union) as the categorical predictor and |q| as the continuous response.
- Equal-variance test (Levene): if p_Levene < 0.05, use **Welch's ANOVA**; else standard ANOVA.
- Report: F-statistic, p_F, η² = SS_between / SS_total (effect size).
- **Bootstrap robustness:** 10,000 bootstrap resamples on element labels (preserving class membership), report 95% CI on η².
- **Permutation null:** 10,000 random shuffles of cipher class assignment across elements; report p_perm = Pr(F_perm ≥ F_observed).

Random seed: 20260520 (date stamp, locked).

---

## 5. Output schema — LOCKED

- `analyses/fluid_1_fano_q_cipher_class_anova/per_element_table.csv` — Z, symbol, cipher_class (frozenset), |q| values per reference, median |q|, |class_set| cardinality, citation slugs
- `analyses/fluid_1_fano_q_cipher_class_anova/anova_results.json` — F, p_F, p_perm, η², 95% CI on η², Levene p, ρ_secondary, p_secondary, verdict
- `analyses/fluid_1_fano_q_cipher_class_anova/boxplot_q_by_class.png` — |q| by cipher class with per-element scatter overlay
- `analyses/fluid_1_fano_q_cipher_class_anova/run.log` — full reproducibility log
- `findings/<NN>_fluid_1_fano_q_cipher_class_anova.md` — finding doc per `[[feedback_findings_documentation_protocol]]`

---

## 6. Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Element corpus | n=10 (He, Ne, Ar, Kr, Xe, Ba, Eu, Yb, Cs, Sr) | locked Section 3 |
| Cipher class field | `el.cipher_harmonics_union` as frozenset | `_v13_common.py` |
| |q| extraction | median across cited references per row | locked Section 3.2 |
| ANOVA type | one-way, Welch correction if Levene p < 0.05 | locked Section 4 |
| Effect size | η² = SS_between / SS_total | locked Section 4 |
| Bootstrap count | 10,000 | locked Section 4 |
| Permutation count | 10,000 | locked Section 4 |
| Random seed | 20260520 | locked Section 4 |
| Secondary direction prediction | ρ(`|class_set|`, mean |q|) NEGATIVE | locked Section 3.3 |

---

## 7. Verdict gates — LOCKED

| Verdict | Conditions |
|---|---|
| **VALIDATED** | p_F < 0.01 AND p_perm < 0.01 AND η² ≥ 0.30 AND `ρ_secondary < 0` AND `p_secondary < 0.05` |
| **INTERMEDIATE_PRIMARY** | p_F < 0.05 AND η² ≥ 0.15 (signal present, direction not necessarily confirmed) |
| **INTERMEDIATE_DIRECTIONAL** | p_F ≥ 0.05 but `ρ_secondary < −0.5` AND `p_secondary < 0.05` (direction strong but unsigned ANOVA weak) |
| **HONEST_NEGATIVE** | p_F ≥ 0.10 AND η² < 0.10 AND `\|ρ_secondary\| < 0.30` |
| **ANTI_DIRECTION** | p_F < 0.05 AND `ρ_secondary > +0.5` (between-class variance significant but in WRONG direction — larger class = more symmetric, opposite to fluid-band-coupling prediction) |
| **DEBUG** | corpus drops below n=7 OR primary citations unresolvable for 3+ elements |

---

## 8. Two-context interpretation

Per `[[feedback_analysis_documentation_protocol]]`:

**Context 1 — within cipher-native framing.** FLUID-1 tests whether cipher class — the per-electron cipher-vocabulary signature — predicts the autoionization line-shape asymmetry distribution. VALIDATED means cipher's fluid-band-coupling reading rescues atomic-axis prediction at the *line-shape* level even after line-position tests (findings 84/87) failed. HONEST_NEG means line-shape asymmetry is also not cipher's native axis on atoms — directs toward cymatic-fluid substrate (Track B in `[[fluid-band-photon-interaction]]`) instead.

**Context 2 — within the atomic-axis test sequence.** Cipher has been tested ~6 times on atoms (findings 84, 85 E1, 87, 88, 94, 96) with mixed results clustering wrong-axis. FLUID-1 is the first peer-reviewed-data atom-axis test on the LINE-SHAPE axis (vs. line-position axis tested previously). A clean positive would be a substantial atom-axis confirmation; a clean negative sharpens the active-amplification axis (`[[cipher-active-amplification-axis]]`) as the next correction direction per `[[feedback_falsifiers_are_direction_not_failure]]`.

---

## 9. Sign-off requirement

This pre-reg is DRAFT until user confirms:
- §2 cipher class extraction (use `cipher_harmonics_union` as frozenset, per-element not per-block)
- §3 element corpus (n=10 noble gases + alkalis + alkaline earths + lanthanides with published Fano-q)
- §3.2 |q| extraction rule (median across references; refuse sign-ambiguous primary sources)
- §3.3 directional secondary prediction (more cipher = more asymmetric = lower |q|)
- §4 ANOVA design (one-way Welch, η² effect size, 10K bootstrap + permutation)
- §7 verdict gates (especially the multi-verdict structure: VALIDATED requires primary AND directional; INTERMEDIATE splits into primary-only and directional-only)

Once user signs off, DRAFT → PRE-REGISTERED and execution proceeds.

---

## 10. Out of scope (separate pre-regs if pursued)

- FLUID-2: sub-Doppler hyperfine pattern integer-class match (alkali D-lines) — separate pre-reg
- FLUID-3: OAM-atom coupling lineshape class prediction (Tabosa-Petrov 1999 corpus) — separate pre-reg
- FLUID-CYMATIC: cymatic-fluid substrate empirical anchor (Track B in `[[fluid-band-photon-interaction]]`) — separate pre-reg
- Sign-resolved q analysis: requires phase-convention reconciliation across primary sources; deferred

These are catalogued for future work, NOT executed under FLUID-1.
