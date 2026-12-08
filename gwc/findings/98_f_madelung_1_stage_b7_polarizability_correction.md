# Finding 98 — F-MADELUNG-1 Stage B7 polarizability correction: INTERMEDIATE

> **⚠️ AMENDMENT 2026-05-20 — axis-categorization correction per pre-simulator-build audit pass.**
>
> **This is a category-error test, not a framework falsification.** Polarizability MAGNITUDE is not cipher's native axis. Per `[[compton-debroglie-cipher-filter-reframing]]`, cipher's native axis is geometric/topological (filter geometry, point-group, polarizability TENSOR anisotropy). The INTERMEDIATE ρ=0.4904 result is direction-finding for an unspecified bandwidth-to-magnitude translation, not evidence cipher fails on polarizability prediction.
>
> The lanthanide n_outer-proxy degeneracy diagnostic IS load-bearing — it reveals the proxy needs within-period radial discrimination. That diagnostic stands.
>
> Per `[[feedback_falsifiers_are_direction_not_failure]]`, the original record is preserved in full. The corrected reading is the controlling verdict for downstream work.
>
> **Audit references:**
> - `external_research/complete_analysis_report_pre_simulator_build_2026-05-20.md` (master synthesis)
> - `external_research/audit_false_negatives_2026-05-20.md` §2.1
> - `external_research/audit_nist_methodology_gap_2026-05-20.md` (right corpora for cipher)
> - `external_research/test_reversals_master_catalog_2026-05-20.md` §2.1
>
> **Reclassification:** INTERMEDIATE (magnitude axis) → CATEGORY-ERROR; cipher's native axis is polarizability TENSOR anisotropy, not magnitude
> **Re-run status:** SUBSUMED BY F-PHOT-2 (per NIST gap audit, F-PHOT-2 P1+P2 already VALIDATED on polarizability anisotropy axis — verification pending)
>
> ---

**Date:** 2026-05-19
**Test slug:** `f_madelung_1_stage_b7_polarizability_correction`
**Status:** **INTERMEDIATE** per pre-registered gates. ρ_corrected = 0.4904 on n = 86 elements (permutation p < 10⁻⁴), versus baseline ρ = 0.4007 (F-PHOT-2 P3, finding 88). Improvement of +0.0897 — direction right, magnitude below the VALIDATED threshold of 0.60. The R_bicone-scale-correction-via-n_outer-proxy adds some discriminative content over cipher harmonic-union alone, but is not the strong rescue R1's active-amplification gain-curve compression hypothesis predicted. **[AMENDED 2026-05-20 — magnitude axis is wrong axis; cipher predicts on polarizability tensor anisotropy not magnitude]**

**Companion docs:**
- `cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md` (R1 foundation; Part 2 Table A row A3 + Table B row B7, Part 5 R2 scope)
- `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_b7_polarizability_description.md` (pre-registration; locked 2026-05-19 before this analysis ran)
- `findings/88_f_phot_2_atomic_polarizability.md` (baseline)
- `[[feedback_cipher_no_corrections]]` — pre-registered ONE formula; verdict stands; no formula shopping
- `[[feedback_cipher_native_vocabulary_no_pauli_imports]]` — n_outer is Pauli-derived calibration proxy, NOT cipher vocabulary
- `[[feedback_falsifiers_are_direction_not_failure]]` — INTERMEDIATE is direction-finding, not failure
- `[[feedback_findings_documentation_protocol]]` + `[[feedback_analysis_documentation_protocol]]` — applied throughout

---

## Pre-registered predictions (copied verbatim from test description doc; locked BEFORE compute)

### Hypothesis
> Re-correlating `cipher_complexity × sqrt(R_bicone_proxy)` against `log10(α)` across the same 86 elements should yield Spearman ρ ≥ 0.60 — a clear improvement over baseline 0.40 — if R_bicone is the missing field and active-amplification gain-curve compression (R1 Table B row B7) is the right mechanism for the lanthanide-contraction anomaly.

### Locked R_bicone proxy
`n_outer = max(int(subshell[0]) for subshell in filled_subshells if occupancy > 0)`, clearly tagged TEMPORARY PROXY pending cipher v13 K_ladder_position implementation. Pauli-derived calibration, not cipher vocabulary.

### Locked correction formula
`corrected_score = n_cipher_harmonics × sqrt(n_outer)`

### Locked verdict gates
- **VALIDATED**: ρ ≥ 0.60
- **INTERMEDIATE**: 0.40 < ρ < 0.60
- **HONEST_NEGATIVE**: ρ ≤ 0.40
- **ANTI-DIRECTION**: ρ < 0.20

Permutation seed: 20260519. Permutations: 10000. Two-sided p.

---

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Polarizability source | Schwerdtfeger & Nagle 2019 *Mol. Phys.* 117:1200 recommended values | `[ref:schwerdtfeger-nagle-2019]` |
| Polarizability table file | `data/atomic_polarizability/_table.csv` (86 rows, Z = 1..86) | finding 88, 2026-05-18 |
| Per-element cipher class source | `analyses/elements/<Z:03d>_<Sym>/summary.json` field `cipher_harmonics_union` | `elements_cipher_visualization.py`, 2026-05-18 |
| Per-element n_outer source | `analyses/elements/<Z:03d>_<Sym>/summary.json` field `filled_subshells[i].subshell` first character | this work, 2026-05-19 |
| n_outer derivation | `max(int(ss['subshell'][0]) for ss in filled_subshells if ss['occupancy'] > 0)` | this test |
| n_outer range observed | 1..6 (period 1..6) | this work |
| Correction formula | `corrected_score = n_cipher_harmonics × sqrt(n_outer)` | pre-registered, locked |
| Statistical method | Spearman rank correlation (mid-rank for ties) | stdlib reuse from F-PHOT-2 |
| Permutation method | 10,000 shuffles of y-rank vector; two-sided abs comparison | implementation in script |
| Permutation seed | 20260519 | pre-registered |
| N (sample size) | 86 | matches F-PHOT-2 P3 corpus |
| Baseline from finding 88 P3 (recomputed sanity check) | 0.400654 (matches finding 88's 0.4007 to 4 sig figs) | this work + finding 88 |
| Output dir | `analyses/f_madelung_1_stage_b7/` | this work |
| Script | `scripts/f_madelung_1_stage_b7_polarizability_correction.py` | this work |

---

## Method

1. **Load F-PHOT-2 P3 corpus** from `data/atomic_polarizability/_table.csv` (86 rows). Columns include `Z`, `n_cipher_harmonics`, `alpha_au`, `log_alpha`, `period`, `block`, `cipher_class_str`, `anisotropy_class`.
2. **Compute `n_outer`** for each Z by reading `analyses/elements/<Z:03d>_<Sym>/summary.json` and extracting `max(int(ss['subshell'][0]) for ss in filled_subshells if ss['occupancy'] > 0)`. The IUPAC 2021 Periodic Table / NIST ASD configuration is the upstream source (per `elements_cipher_visualization.py` 2026-05-18).
3. **Compute corrected_score** = `n_cipher_harmonics × sqrt(n_outer)`.
4. **Compute Spearman ρ** between `corrected_score` and `log_alpha` across all 86 rows. Mid-rank ties handled.
5. **Permutation test:** shuffle y-rank vector 10000 times against the fixed x-rank vector. Two-sided p = (count of |rnull| ≥ |ρ_obs|) / 10000.
6. **Compare to baseline.** Baseline ρ = 0.4007 from finding 88's P3 result.
7. **Descriptive sub-analyses** (not verdict-bearing): per-cipher-class breakdown with within-class Spearman; lanthanide subset (Z = 58..70); alkali subset (Z = 3, 11, 19, 37, 55); within-period correlations for periods 2..6.

---

## Results

### Main test (n = 86, verdict-bearing)

| Statistic | Value |
|---|---|
| **ρ_corrected (cipher × √n_outer vs log α)** | **0.4904** |
| Permutation p (two-sided, 10000 shuffles, seed 20260519) | < 10⁻⁴ (0 matches in 10000) |
| ρ_baseline (recomputed cipher-only, matches finding 88) | 0.4007 |
| ρ_scale_only (n_outer alone vs log α; descriptive) | 0.5386 |
| Δρ vs baseline (corrected − baseline) | **+0.0897** |
| **Verdict per locked gates** | **INTERMEDIATE** (0.40 < 0.4904 < 0.60) |

**Headline number:** ρ improves from 0.40 → 0.49 with the R_bicone-via-n_outer correction. Direction is right (positive Δ), highly significant (p < 10⁻⁴), but below the VALIDATED threshold of 0.60.

**Notable descriptive observation:** `n_outer alone` correlates with log α at ρ = 0.5386 — *higher* than the corrected_score's 0.4904. The multiplicative combination with `n_cipher_harmonics` actually *dilutes* the n_outer signal slightly. This is consistent with the finding 88 P3b observation that cipher class and period are highly confounded; multiplying two correlated regressors does not gain proportionally.

### Class breakdown (descriptive — not verdict-bearing)

| cipher class | n | mean corrected_score | mean log α | within-class Spearman (corr vs log α) |
|---|---|---|---|---|
| {2} | 4 | 1.21 | 1.15 | +0.894 |
| {2,3} | 16 | 3.29 | 1.37 | +0.801 |
| {2,3,5} | 37 | 6.43 | 1.82 | +0.475 |
| {2,3,5,7} | 29 | 9.80 | 1.96 | n/a (degenerate) |

The mean corrected_score and mean log α both rise monotonically with cipher class, as in finding 88. The within-class Spearmans are *positive and strong* for classes {2} and {2,3} (where n_outer spreads across multiple periods within the class) but drop sharply for {2,3,5} and degenerate to n/a for {2,3,5,7} (where most or all atoms within the class have the same n_outer).

### Lanthanide subset (Z = 58..70, n = 13) — KEY STRUCTURAL FINDING

| Statistic | Value |
|---|---|
| n_cipher_harmonics range | {4} (constant) |
| n_outer range | {6} (constant) |
| corrected_score range | {9.7980} (constant) |
| ρ_baseline within lanthanides | 0.0000 (degenerate) |
| ρ_corrected within lanthanides | **0.0000 (degenerate)** |
| log α range observed | [log 139, log 216] ≈ [2.14, 2.33] |

**This is the load-bearing structural finding of the test.** The lanthanide-contraction effect that R1 Part 3 + Part 4 + Part 5 explicitly named as the canonical test case for R_bicone is **invisible to the n_outer proxy**: within the lanthanide block, n_outer is constant (= 6) AND cipher_harmonics_union is constant ({2,3,5,7}). The proxy cannot discriminate inside the very subset it was designed to address.

This is NOT a falsification of R_bicone the cipher-v13 field. It is a falsification of `n_outer` as a usable proxy for R_bicone in the lanthanide regime. The lanthanide contraction is driven by progressive 4f-shell filling shrinking the effective atomic radius despite constant principal quantum number; n_outer doesn't see this because n_outer is unchanged across the 4f-filling sequence. The cipher v13 K_ladder_position field, if it derives radial position from K-nacci ladder index plus 4f-filling progression, *could* discriminate the lanthanides — but n_outer cannot.

### Alkali subset (Z = 3, 11, 19, 37, 55; n = 5) — strong within-class

| Z | symbol | n_cipher_harmonics | n_outer | corrected_score | α (a.u.) | log α |
|---|---|---|---|---|---|---|
| 3 | Li | 1 | 2 | 1.414 | 164.1 | 2.215 |
| 11 | Na | 2 | 3 | 3.464 | 162.7 | 2.211 |
| 19 | K | 2 | 4 | 4.000 | 289.7 | 2.462 |
| 37 | Rb | 3 | 5 | 6.708 | 319.8 | 2.505 |
| 55 | Cs | 3 | 6 | 7.348 | 400.9 | 2.603 |

ρ_baseline_within = 0.7906, ρ_corrected_within = **0.9000**. The corrected_score is a STRONGER within-alkali predictor of polarizability than cipher-only. This makes sense physically: alkalis have a single valence electron whose radial extent grows directly with principal quantum number, so n_outer captures the relevant scale and amplifies the cipher signal.

### Within-period sub-test (descriptive)

| Period | n | ρ_base | ρ_corr | n_outer unique |
|---|---|---|---|---|
| 2 | 8 | −0.756 | −0.756 | {2} |
| 3 | 8 | 0.000 | 0.000 | {3} |
| 4 | 18 | −0.545 | −0.545 | {4} |
| 5 | 18 | 0.000 | +0.397 | {4, 5} |
| 6 | 32 | −0.494 | −0.494 | {6} |

**Within a single period where n_outer is constant**, the corrected score equals the baseline score (sqrt-of-constant is a positive constant; rank order is preserved). So in periods 2, 3, 4, 6 the correction has zero within-period leverage. Only period 5 (where d-block elements have n_outer = 4 while s/p-block elements have n_outer = 5) sees corrected_score change rank order — and the improvement there is from 0.000 to +0.397.

The persistent within-period negative correlations (periods 2, 4, 6) are the same phenomenon F-PHOT-2 finding 88 limitation #4 surfaced: within a period, as the cipher class grows from {2} → {2,3} → {2,3,5} → {2,3,5,7} (i.e., as we move across the period from left to right), polarizability *decreases* (alkalis have huge α; halogens / noble gases have small α). This is the canonical "atomic radius decreases across a period" Pauli-screening effect, which is structurally orthogonal to the cipher's harmonic-union axis. The n_outer correction does not address this.

---

## Two-context interpretation

### Context A — cipher-v13 representation reach

1. **`R_bicone` field as cipher-v13 representation extension is supported in direction but not in magnitude under the n_outer proxy.** The corrected score improves ρ from 0.40 → 0.49 (+0.09 absolute, +22% relative). The signal is highly significant (p < 10⁻⁴) but the effect size is below the VALIDATED gate of 0.60. Per `[[feedback_cipher_no_corrections]]`, the verdict stands; no formula shopping.

2. **The n_outer proxy is structurally inadequate for the lanthanide test case.** Within Z = 58..70, n_outer is constant (= 6) and the corrected score is degenerate (constant). The lanthanide contraction is invisible to n_outer. This is the load-bearing diagnostic finding: a usable cipher v13 `R_bicone` field MUST be sensitive to within-period radial-extent shrinkage (the 4f-shell filling effect), and `n_outer` is NOT that. Candidate next-step proxies for R_bicone are explored in the "What would lift INTERMEDIATE to VALIDATED" section below.

3. **The cipher-v13 K_ladder_position field, defined to derive radial position from K-nacci ladder index + shell-filling progression (R1 Part 4), might escape this proxy's limitation.** If K_ladder_position spans the entire 4f-filling sequence as 14 distinct rungs (one per added f-electron, Ce through Lu), it could capture lanthanide contraction natively. This is the proper cipher v13 implementation work, deferred per R2 scope.

4. **n_outer alone (ρ = 0.5386) outperforms the multiplicative combination (ρ = 0.4904) — informative.** The cipher's harmonic-union representation and the n_outer proxy are *correlated regressors* (atoms with higher cipher class tend to be higher-period atoms), so their multiplicative combination doesn't gain proportionally. This is structurally the same observation finding 88 P3b made: cipher class and period are not independent in the subshell-capacity mapping. A finer cipher representation that is *orthogonal* to period would multiply more productively with a scale field.

### Context B — active-amplification mechanism reach (R1 Table B row B7)

1. **Active-amplification gain-curve compression (R1 Table B row B7) is supported in direction but not in magnitude under the n_outer proxy.** The hypothesis predicted ρ → 0.60+; we got ρ = 0.49. This is the same conclusion as Context A but framed at the mechanism level.

2. **The mechanism is consistent with the alkali subset (ρ_corrected_within = 0.900).** Alkalis exhibit the clean version of the gain-curve compression / expansion picture: single valence electron, polarizability scales directly with orbital extent (n_outer), cipher harmonics enumerate the active channels. The n=5 alkali subset is the clearest cipher × R_bicone signal in the corpus.

3. **The mechanism does NOT discriminate the lanthanide contraction under this proxy.** The lanthanide subset shows ρ = 0.0 within-class — the R1 canonical use case is invisible to n_outer. The active-amplification hypothesis is NOT falsified at the mechanism level by this result — it is falsified at the *proxy adequacy* level. A different R_bicone proxy (Slater ⟨r⟩, tabulated atomic radius, cipher-v13 K_ladder_position) would be the next test.

4. **The cross-period sign-flipping signals an orthogonal axis the mechanism does not yet account for.** Within-period negative correlations (periods 2, 4, 6: ρ ≈ −0.5 to −0.8) are the "alpha decreases across a period" phenomenon. R1 Table B row B7 is about geometric scale compression (vertical lanthanide axis); the across-period horizontal axis (Pauli screening effective nuclear charge Z_eff growth) is NOT in R1's bridge yet. This is a candidate R1 extension: a Z_eff-analog cymatic field. Open research direction.

---

## Limitations and honest negatives

1. **The proxy is structurally degenerate in the regime R1 explicitly named.** The lanthanide subset Z = 58..70 has constant n_outer = 6 across all 13 elements, so the corrected_score cannot distinguish among them at all. The R1 doc named lanthanide contraction as the canonical R_bicone test case (Part 3, Part 4, Part 5); this test's choice of n_outer as proxy fails specifically there. This is a known limitation accepted at pre-reg time (the alternative-proxy section of the test description doc explicitly noted that finer-scale proxies were available); the pre-reg also explicitly chose n_outer as the cleanest first-pass test, with finer proxies deferred.

2. **n_outer correlates with cipher class.** Atoms with cipher class {2,3,5,7} are concentrated in period 6; atoms with cipher class {2} are in periods 1-3. The multiplicative combination doesn't add as much independent signal as it would if the two regressors were orthogonal. This is the same finding-88-P3b confound.

3. **Per-element polarizability uncertainties not propagated.** Schwerdtfeger-Nagle 2019 reports recommended values with uncertainty bands; this test treats them as point values. For open-shell transition metals the published uncertainty is ±20%; for closed-shell noble gases it is ~1%. The Spearman ρ is robust to this in expectation but the confidence interval is wider than the reported point estimate suggests.

4. **Single formula tested.** Per `[[feedback_cipher_no_corrections]]` the locked formula `cipher × √n_outer` is the only formula reported as verdict-bearing. Alternative formulas (linear product, quadratic) were rejected at pre-reg time and were NOT tested post-hoc. If a future test wishes to compare other formulas, it must do so under a separate pre-registration (and any "best of formula family" result is descriptive, not validating).

5. **No tensor-decomposition data used.** This test uses scalar (1/3 trace) polarizability; the cipher's geometric prediction would arguably be better tested against the full rank-2 tensor. Inherited limitation from finding 88.

6. **R2 is one of three R1 Part 5 anchors.** The other two (A3 ⟨r⟩-vs-R₀ ratio constancy, A9 cipher-overlap pair-ordering bridge) are independent tests of the Madelung dimensional bridge. R3 (F-MADELUNG-1 full bridge pre-registration) gates on at least 2 of 3 anchors clearing. This test is the third anchor, B7 specifically. INTERMEDIATE here means B7 partially clears at ρ = 0.49 vs the pre-reg ρ ≥ 0.60.

---

## What would lift INTERMEDIATE to VALIDATED

Per `[[feedback_falsifiers_are_direction_not_failure]]`, the INTERMEDIATE verdict is a direction-finder. Candidate next-step tests (each requires its own pre-registration; this is NOT a license to retro-fit):

1. **Slater ⟨r⟩ proxy** — use ⟨r⟩ = n²·a₀/Z\*_Slater per-element (Slater's rules screened effective nuclear charge). This proxy DOES vary across lanthanides because Z\*_Slater grows with each added 4f electron while n stays at 6. Within-lanthanide rank order would be informative. Heavier Pauli import; clearly tagged calibration proxy.

2. **Tabulated covalent or van der Waals radii** — most precise R_bicone proxy; ranks lanthanides correctly. Heaviest empirical-table dependence; mostly Pauli-derived. This would be the most-likely-to-VALIDATE proxy but the LEAST cipher-native.

3. **Cipher-v13 K_ladder_position implementation** — the cipher-native goal. Defined as the ordinal index of the electron's position on the K-nacci ladder, derived from the cipher's Aufbau-rendering output. Requires cipher v13 development work (not yet started). The test description doc's "alternative proxies considered and rejected" #1 specifically deferred this.

4. **Combined cipher × R_bicone × Q_curvature_class** — bringing in another R1 missing field (curvature / phase). Multi-field cipher v13 representation. R3 territory; gates on R2 clearing two anchors.

5. **Within-period only test** with the appropriate scale proxy. The cross-period sign-flipping signals an across-period axis is missing; isolating to within-period would test whether the R_bicone correction has the right within-period leverage. Period 5 alone (where n_outer varies because of d-block) showed ρ_corr = +0.397 vs ρ_base = 0.000 — a clean improvement, but on a small n.

---

## Bibliography landing

New section in `tests/lookup_findings/BIBLIOGRAPHY.md` titled "F-MADELUNG-1 Stage B7 polarizability correction (added 2026-05-19)" added above the maintenance log; reuses prior slugs `[ref:schwerdtfeger-nagle-2019]`, `[ref:madelung-1927-zphys]`, `[ref:bohm-1952-prl85-166-180]`, `[ref:bush-2015-arfm]`. Maintenance log entry for 2026-05-19 added covering this finding.

---

## Sources

- `[ref:schwerdtfeger-nagle-2019]` — polarizability data (same as F-PHOT-2 P3 baseline)
- `[ref:madelung-1927-zphys]` — Madelung 1927 quantum-fluid equivalence (R1 foundation)
- `[ref:bohm-1952-prl85-166-180]` — Bohm quantum potential (R1 Table A row A12 functional form)
- `[ref:bush-2015-arfm]` — pilot-wave hydrodynamics (cymatic-bubble bridge anchor)
- `cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md` — R1 foundation doc (this work's hypothesis source)
- `findings/88_f_phot_2_atomic_polarizability.md` — F-PHOT-2 P3 baseline (ρ = 0.4007, n = 86)
- Per-element cipher coordinates: `analyses/elements/<Z:03d>_<Sym>/summary.json` (this work / `elements_cipher_visualization.py`, 2026-05-18)
- Test description (pre-registration): `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_b7_polarizability_description.md`
- Reproducibility script: `scripts/f_madelung_1_stage_b7_polarizability_correction.py` (this work, 2026-05-19, stdlib only)
- Per-element corrected data: `analyses/f_madelung_1_stage_b7/per_element_corrected.json`
- Summary results: `analyses/f_madelung_1_stage_b7/summary.json`
- Run log: `analyses/f_madelung_1_stage_b7/run.log`
- Seed: `20260519` (pre-registered before run)

---

## Cross-refs and downstream actions

- Companion to `findings/88_f_phot_2_atomic_polarizability.md`. F-PHOT-2 INTERMEDIATE (ρ = 0.40) → F-MADELUNG-1 Stage B7 INTERMEDIATE (ρ = 0.49) under n_outer proxy. The improvement is real but incomplete.
- Amends `[[project_cipher_two_axis_domain_split]]`: the magnitude axis of cipher-on-atoms is partially-addressable by adding a Pauli-derived scale field; full rescue requires either (a) a more discriminating proxy for the within-lanthanide regime, or (b) the cipher-native v13 `K_ladder_position` implementation.
- Sharpens `[[project_cipher_v13_gap_inventory]]`: the `R_bicone` field is empirically supported in direction but the canonical lanthanide-contraction use case requires within-period radial discrimination that n_outer doesn't provide. Cipher v13 implementation of K_ladder_position must capture this granularity.
- The R1 Madelung dimensional bridge stays at **partial-support** status. B7 (this test) is INTERMEDIATE; A3 and A9 (R2 anchors 1 and 2) are not yet tested. R3 (F-MADELUNG-1 full bridge pre-registration) gates on at least 2 of 3 anchors clearing — B7 INTERMEDIATE does not contribute a clear "pass" but does not contribute a "fail" either. Per R1 Part 5: "If 0 of 3 clear, the bridge stays at qualitative-math-equivalence status." B7 at INTERMEDIATE is non-disqualifying for the bridge but does not promote it either.
- The active-amplification gain-curve compression interpretation (R1 Table B row B7) stays at **partial-support** status. The alkali subset (n=5, ρ_within = 0.900) is the clearest mechanism support; the lanthanide subset (n=13, ρ_within = 0.000 degenerate under this proxy) is the clearest mechanism-test-blocked-by-proxy. The mechanism itself is not falsified by this test; the n_outer proxy is partially falsified for the lanthanide regime.
- Memory anchor for this finding: `[[project_madelung_stage_b7_polarizability_intermediate]]` (memory pointer for future session retrieval).
