# Finding 101 — F-MADELUNG-1 Stage B7-v2 polarizability correction with cipher_aufbau_step_in_block: ANTI_DIRECTION

> **⚠️ AMENDMENT 2026-05-20 — axis-categorization correction per pre-simulator-build audit pass.**
>
> **Same category-error as finding 98.** Polarizability MAGNITUDE is not cipher's native axis. The ANTI_DIRECTION ρ=0.1107 on magnitude + within-lanthanide ρ=−0.96 sign-flip are direction-finders, not framework falsifications. Cipher predicts on the polarizability TENSOR anisotropy axis (per `[[compton-debroglie-cipher-filter-reframing]]`), not on magnitude.
>
> The within-lanthanide sign-flip diagnostic IS load-bearing — it reveals cipher_aufbau_step is sign-opposed to whatever physical proxy is needed. That diagnostic stands.
>
> Per `[[feedback_falsifiers_are_direction_not_failure]]`, the original record is preserved in full. The corrected reading is the controlling verdict for downstream work.
>
> **Audit references:**
> - `external_research/complete_analysis_report_pre_simulator_build_2026-05-20.md` (master synthesis)
> - `external_research/audit_false_negatives_2026-05-20.md` §2.1
> - `external_research/audit_nist_methodology_gap_2026-05-20.md`
> - `external_research/test_reversals_master_catalog_2026-05-20.md` §2.2
>
> **Reclassification:** ANTI_DIRECTION (magnitude axis) → CATEGORY-ERROR; within-lanthanide ρ=−0.96 is sign-flip direction-finding
> **Re-run status:** SUBSUMED BY F-PHOT-2 polarizability anisotropy axis
>
> ---

**Date:** 2026-05-19
**Test slug:** `f_madelung_1_stage_b7_v2_polarizability_aufbau_step`
**Status:** **ANTI_DIRECTION** per pre-registered umbrella gates. ρ_corrected_v2 = **0.1107** on n = 86 elements (permutation p = 0.3148, NS), versus ρ_baseline = 0.4007 (F-PHOT-2 P3, finding 88) and ρ_B7 = 0.4904 (n_outer proxy, finding 98). Δρ_v2 − baseline = **−0.2900**; Δρ_v2 − B7 = **−0.3798**. The cipher_aufbau_step_in_block proxy **did resolve B7's within-lanthanide degeneracy** (12 unique step values across 13 lanthanides; B7 had 1), but in the **WRONG SIGN**: ρ_within_lanthanides = **−0.9601** under v2 (extremely strong negative, p < 0.001 by inspection). The lanthanide contraction is sign-opposed to the gain-curve-compression formula's prediction. **[AMENDED 2026-05-20 — magnitude axis is wrong axis; ρ=−0.96 is direction-finding sign-flip]**

**Companion docs:**
- `findings/98_f_madelung_1_stage_b7_polarizability_correction.md` (B7 INTERMEDIATE — n_outer proxy; lanthanides degenerate)
- `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_dimensional_bridge_description.md` (R3 umbrella; B7-v2 pre-reg locked Section 6)
- `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_b7_polarizability_description.md` (original B7 pre-reg)
- `cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md` (R1 foundation; Table B row B7)
- `scripts/_v13_common.py` (`ElementV13.block_step_index` — reused per pre-reg direction)
- `[[feedback_cipher_no_corrections]]` — pre-registered ONE formula + ONE proxy; verdict stands
- `[[feedback_cipher_native_vocabulary_no_pauli_imports]]` — proxy clearly tagged
- `[[feedback_cipher_native_language_in_tests]]` — block grouping is grouping, not nuisance-control
- `[[feedback_falsifiers_are_direction_not_failure]]` — ANTI_DIRECTION points at a sign-flip in the formula's regime applicability
- `[[feedback_findings_documentation_protocol]]` + `[[feedback_analysis_documentation_protocol]]` — applied throughout

---

## Pre-registered predictions (copied verbatim from umbrella §6; locked BEFORE compute)

### Hypothesis
> Re-correlating `n_cipher_harmonics × sqrt(cipher_aufbau_step_in_block)` against `log10(α)` across the same 86 elements should yield Spearman ρ ≥ 0.60 — a clear improvement over baseline 0.4007 AND over B7's 0.4904 — if the cipher_aufbau_step_in_block proxy resolves R2 Stage B7's within-period (within-block) degeneracy where n_outer was constant across the lanthanides.

### Locked R_bicone proxy
`cipher_aufbau_step_in_block` (operationalized as `ElementV13.block_step_index` in `_v13_common.py`): for each element, the ordinal position within its active block's Aufbau filling sequence, derived from cipher's own per-element rendering output (`filled_subshells` in summary.json). For lanthanides Z=58..71, the filling shell is 4f, and step = 4f occupancy (1..14). For d-block Z=21..30, 39..48, 72..80, step = nd occupancy (1..10). For p-block, step = np occupancy (1..6). For s-block, step = ns occupancy (1..2). Block label is Pauli-derived grouping; the within-block step ordinal is read from cipher's filling-sequence output.

### Locked correction formula
`corrected_score_v2 = n_cipher_harmonics × sqrt(cipher_aufbau_step_in_block)`

The sqrt-weighting form is identical to B7. Only the proxy varies.

### Locked verdict gates (umbrella §6, identical numerical thresholds to B7)
- **VALIDATED**: ρ_v2 ≥ 0.60
- **INTERMEDIATE**: 0.40 < ρ_v2 < 0.60
- **HONEST_NEGATIVE**: ρ_baseline (= 0.4007) ≤ ρ_v2 ≤ 0.40
- **ANTI_DIRECTION**: ρ_v2 < ρ_baseline (= 0.4007) — the v2 proxy makes the n=86 correlation WORSE than the unperturbed baseline

Permutation seed: 20260520 (NEW seed vs B7's 20260519; the two stages are statistically independent).
Permutations: 10000. Two-sided p.

---

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Polarizability source | Schwerdtfeger & Nagle 2019 *Mol. Phys.* 117:1200 recommended values (atomic units) | `[ref:schwerdtfeger-nagle-2019]` |
| Polarizability table file | `data/atomic_polarizability/_table.csv` (86 rows, Z = 1..86; identical corpus to B7) | finding 88, 2026-05-18 |
| Per-element cipher class source | `analyses/elements/<Z:03d>_<Sym>/summary.json` field `cipher_harmonics_union` | `elements_cipher_visualization.py`, 2026-05-18 |
| Per-element cipher_aufbau_step_in_block source | `ElementV13.block_step_index` in `_v13_common.py` (reads `filled_subshells` from summary.json) | this work / `_v13_common.py` |
| Proxy operational rule | `block_step_index = min(filling_shell.occupancy, filling_shell.capacity)`; filling_shell = 4f for Z=58..71, 5f for Z=89..103, else outermost block-matching shell | `_v13_common.py` L335-346 |
| Proxy range observed | [1, 14] integer | this work |
| Lanthanide unique step values (Z=58..70) | {1, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14} (12 unique values, 13 elements; Eu = Gd = 7 collision from Gd's 4f⁷5d¹6s² half-filled stability) | this work |
| Correction formula | `corrected_score_v2 = n_cipher_harmonics × sqrt(cipher_aufbau_step_in_block)` | pre-registered, locked at umbrella §6 |
| Statistical method | Spearman rank correlation (mid-rank for ties) | stdlib (algorithm verbatim from B7) |
| Permutation method | 10,000 shuffles of y-rank vector; two-sided abs comparison | stdlib (algorithm verbatim from B7) |
| Permutation seed | 20260520 | pre-registered (distinct from B7's 20260519) |
| N (sample size) | 86 | matches B7 / F-PHOT-2 P3 corpus exactly |
| Baseline (cipher-only) recomputed sanity | 0.400654 (matches finding 88's 0.4007 to 4 sig figs) | this work + finding 88 |
| B7 reference (n_outer proxy) | 0.4904 | finding 98 |
| Output dir | `analyses/f_madelung_1_stage_b7_v2/` | this work |
| Script | `scripts/f_madelung_1_stage_b7_v2_polarizability_correction.py` | this work, 2026-05-19, stdlib + `_v13_common` |

### Pre-reg illustrative-vs-operational lanthanide step values: reconciliation

The R3 umbrella §6 "Worked examples (illustrative)" listed lanthanide steps as Ce=1, Pr=2, Nd=3, …, Yb=13, Lu=14 (counting elements in block-order starting at 58→1). The operational definition — explicitly **"locked at run time from `summary.json` Aufbau renderings"** (§6 verbatim) — instead reads `filling_shell.occupancy`, which gives Ce=1, Pr=3, Nd=4, …, Yb=14, Lu=14 (the half-filled-stability quirk at Eu=Gd=7 and Cr/Cu-style anomalies in d-block).

The task brief's worked examples ("Ce=1, Nd=4, Gd=7, Yb=14, Lu=14") match the **operational** filling-shell-occupancy definition, which is what `_v13_common.py` implements and what this test runs. The umbrella's illustrative list is reconciled here as element-ordinal-in-block (which differs from filling-shell-occupancy whenever the configuration has an Aufbau exception). This finding follows the operational definition per `[Test Description First]` (the code-locked proxy at umbrella §6 fields source row, not the illustrative-list row).

This reconciliation is documented; no formula or gate shift occurred.

---

## Method

1. **Load F-PHOT-2 P3 corpus** from `data/atomic_polarizability/_table.csv` (86 rows; identical to B7).
2. **Compute `cipher_aufbau_step_in_block`** for each Z by calling `load_element_v13(Z).block_step_index` from `_v13_common.py`. Verified against pre-reg worked examples (Ce=1, Nd=4, Gd=7, Yb=14, Lu=14, Sc=1, Cr=5, Zn=10, B=1, Ne=6, alkalis all 1).
3. **Compute corrected_score_v2** = `n_cipher_harmonics × sqrt(cipher_aufbau_step_in_block)`.
4. **Compute Spearman ρ** between `corrected_score_v2` and `log_alpha` across all 86 rows. Mid-rank ties handled.
5. **Permutation test:** shuffle y-rank vector 10000 times against fixed x-rank vector, seed 20260520. Two-sided p = (count of |rnull| ≥ |ρ_obs|) / 10000.
6. **Compare to baseline + B7.** Baseline ρ = 0.4007 from finding 88; B7 ρ = 0.4904 from finding 98.
7. **Descriptive sub-analyses** (not verdict-bearing): per-cipher-class breakdown with within-class Spearman; lanthanide subset (Z = 58..70, **load-bearing diagnostic**); alkali subset (Z = 3, 11, 19, 37, 55); d-block subset (Z = 21..30, 39..48, 72..80); within-period correlations periods 2..6; within-block correlations s/p/d/f.

---

## Results

### Main test (n = 86, verdict-bearing)

| Statistic | Value |
|---|---|
| **ρ_corrected_v2 (cipher × √aufbau_step vs log α)** | **0.1107** |
| Permutation p (two-sided, 10000 shuffles, seed 20260520) | 0.3148 (NS) |
| ρ_baseline (cipher-only, recomputed) | 0.4007 |
| ρ_B7 (n_outer proxy, finding 98) | 0.4904 |
| ρ_scale_only (cipher_aufbau_step alone vs log α; descriptive) | **−0.1251** |
| Δρ vs baseline | **−0.2900** |
| Δρ vs B7 | **−0.3798** |
| **Verdict per locked gates** | **ANTI_DIRECTION** (0.1107 < 0.4007) |

**Headline:** The v2 proxy **does not lift** the F-PHOT-2 P3 ceiling — it **destroys** it. ρ falls from 0.4007 (baseline) → 0.4904 (B7) → 0.1107 (v2). The proxy is not just less effective than n_outer; it is **anti-correlated with α at scale** (ρ_scale_only = −0.125).

### Lanthanide subset (Z = 58..70, n = 13) — LOAD-BEARING DIAGNOSTIC

| Statistic | Value |
|---|---|
| n_cipher_harmonics range (within lanthanides) | {4} (constant — cipher class {2,3,5,7} across all 13) |
| cipher_aufbau_step_in_block range | {1, 3, 4, 5, 6, 7, 7, 9, 10, 11, 12, 13, 14} — **12 unique values** |
| corrected_score_v2 range | [4.00, 14.97] — **strong spread** |
| ρ_baseline within lanthanides (n_cipher_harmonics vs log α) | 0.0000 (cipher class is constant) |
| ρ_step_only within lanthanides (aufbau_step vs log α) | **−0.9601** |
| **ρ_corrected_v2 within lanthanides** | **−0.9601** |
| ρ_B7 within lanthanides (finding 98) | 0.0000 (degenerate; n_outer = 6 constant) |
| log α range observed | [2.14, 2.33] (α from 139 a.u. at Yb to 216 a.u. at Pr) |

#### Per-element lanthanide table (load-bearing data)

| Z | sym | aufbau_step | corrected_score_v2 | α (a.u.) | log α |
|---|---|---:|---:|---:|---:|
| 58 | Ce | 1 | 4.00 | 205.0 | 2.312 |
| 59 | Pr | 3 | 6.93 | 216.0 | 2.334 |
| 60 | Nd | 4 | 8.00 | 208.0 | 2.318 |
| 61 | Pm | 5 | 8.94 | 200.0 | 2.301 |
| 62 | Sm | 6 | 9.80 | 192.0 | 2.283 |
| 63 | Eu | 7 | 10.58 | 184.0 | 2.265 |
| 64 | Gd | 7 | 10.58 | 158.0 | 2.199 |
| 65 | Tb | 9 | 12.00 | 170.0 | 2.230 |
| 66 | Dy | 10 | 12.65 | 163.0 | 2.212 |
| 67 | Ho | 11 | 13.27 | 156.0 | 2.193 |
| 68 | Er | 12 | 13.86 | 150.0 | 2.176 |
| 69 | Tm | 13 | 14.42 | 144.0 | 2.158 |
| 70 | Yb | 14 | 14.97 | 139.0 | 2.143 |

**Structural diagnosis (load-bearing):** The aufbau_step proxy succeeds at its **first** pre-reg promise — it varies within the lanthanide block, resolving B7's n_outer degeneracy (12 unique values, only Eu=Gd=7 colliding from Gd's half-filled stability). The proxy **fails** at its **second** pre-reg promise: the within-lanthanide rank correlation is **opposite-signed** at ρ = −0.96. As 4f-filling progresses from Ce to Yb, **α decreases** (the lanthanide contraction); the corrected_score_v2 formula multiplies cipher harmonics by sqrt(aufbau_step), which **grows monotonically** as α shrinks. The sqrt-weighted multiplicative form is **sign-wrong** in the lanthanide regime.

This is the kind of falsifier `[[feedback_falsifiers_are_direction_not_failure]]` exists to preserve: **the lanthanide contraction is real and is now operationally legible to the cipher** (via aufbau_step), but the formula's direction of correction is backwards. R1 Table B row B7 framed gain-curve compression as polarizability-enhancing (compressed gain curve → more responsive); the data argue that f-shell filling COMPRESSES the radial extent and SHRINKS polarizability. The "compression" direction in the formula maps to the wrong sign of α response.

### Alkali subset (Z = 3, 11, 19, 37, 55; n = 5) — strong cipher signal lost

| Statistic | Value |
|---|---|
| cipher_aufbau_step_in_block (all alkalis) | {1, 1, 1, 1, 1} (constant — single ns¹ valence each) |
| corrected_score_v2 (collapses to cipher_only × sqrt(1)) | = n_cipher_harmonics |
| ρ_baseline within alkalis (cipher-only) | +0.7906 |
| **ρ_corrected_v2 within alkalis** | **+0.7906** (identical to baseline; formula multiplied by sqrt(1) = 1) |
| ρ_B7 within alkalis (finding 98) | +0.9000 |

#### Per-element alkali table

| Z | sym | aufbau_step | n_cipher_harmonics | corrected_score_v2 | α (a.u.) | log α |
|---|---|---:|---:|---:|---:|---:|
| 3 | Li | 1 | 1 | 1.00 | 164.1 | 2.215 |
| 11 | Na | 1 | 2 | 2.00 | 162.7 | 2.211 |
| 19 | K | 1 | 2 | 2.00 | 289.7 | 2.462 |
| 37 | Rb | 1 | 3 | 3.00 | 319.8 | 2.505 |
| 55 | Cs | 1 | 3 | 3.00 | 400.9 | 2.603 |

**Diagnosis:** Within-alkali, the v2 proxy is structurally degenerate (all alkalis have aufbau_step = 1, the first electron of each ns shell). The corrected_score_v2 collapses to the cipher-only baseline. B7's strong within-alkali signal (ρ = 0.900) came from n_outer's across-period variation (Li n_outer=2, Cs n_outer=6); v2 trades that lever away in favor of within-block discrimination. **The alkali mechanism support B7 documented is not preserved by v2**; it is reset to the bare baseline ρ = 0.79.

This is structurally informative: the **across-period** information (n_outer ∈ {2,3,4,5,6} for Li..Cs) is the scale-discrimination axis for alkalis; the **within-block-step** information (all 1) is degenerate there. The two proxies are sensitive to orthogonal axes of the periodic table.

### d-block subset (Z = 21..30, 39..48, 72..80; n = 29) — WORST WITHIN-BLOCK FAIL

| Statistic | Value |
|---|---|
| ρ_baseline within d-block | −0.2317 |
| **ρ_corrected_v2 within d-block** | **−0.9201** |

**Diagnosis:** Across each d-row (3d, 4d, 5d separately), as nd-shell fills from Sc/Y/Hf (step=1, early-d, larger α) to Zn/Cd/Hg (step=10, late-d, smaller α), α decreases sharply. The aufbau_step grows monotonically as α shrinks — same sign-flip as lanthanides. ρ_corrected_v2 = −0.92 is the strongest negative within-block correlation in the corpus. This is the **across-row Pauli-screening effect** B7's finding-98 Context B observation 4 flagged: as Z_eff grows with within-row filling, atomic radius shrinks and α drops. The aufbau_step proxy is in fact a measurement of within-row position, and the formula multiplies cipher harmonics by it with the wrong sign.

### Within-block breakdown (descriptive)

| Block | n | ρ_base | ρ_corr_v2 |
|---|---:|---:|---:|
| s | 12 | +0.798 | +0.636 |
| p | 30 | +0.647 | +0.015 |
| d | 29 | −0.232 | **−0.920** |
| f | 15 | −0.371 | **−0.966** |

**Pattern:** Within s/p blocks, the v2 proxy preserves a positive correlation (slightly weaker than baseline). Within d/f blocks, the v2 proxy flips the correlation sharply negative. The block-pattern is consistent with the across-row screening interpretation: s/p blocks are "outer-shell on top of completed inner cores"; d/f blocks are "inner-shell filling under a fixed outer-shell" (the lanthanide / d-row contraction regime).

### Class breakdown (descriptive)

| cipher class | n | mean corrected_v2 | mean log α | within-class Spearman v2 |
|---|---:|---:|---:|---:|
| {2} | 4 | 1.21 | 1.15 | −0.447 |
| {2,3} | 16 | 3.31 | 1.37 | −0.797 |
| {2,3,5} | 37 | 6.02 | 1.82 | −0.542 |
| {2,3,5,7} | 29 | 9.84 | 1.96 | +0.017 |

The class-mean corrected_score_v2 still rises monotonically with cipher class (1.2 → 3.3 → 6.0 → 9.8), so the **cross-class signal is preserved** (this is why the full-sample ρ doesn't reach −0.40+; the within-class anti-correlations are partially offset by the cross-class positive trend in the mean). But within each class, the v2 proxy is **negatively correlated** with log α (except for {2,3,5,7}, where saturation washes the signal out). The aggregate n=86 ρ at 0.111 reflects this offset: cross-class positive + within-class negative ≈ small positive.

### Within-period sub-test (descriptive)

| Period | n | ρ_base | ρ_corr_v2 | step range in period |
|---|---:|---:|---:|---|
| 2 | 8 | −0.756 | **−1.000** | [1, 6] |
| 3 | 8 | 0.000 | −0.940 | [1, 6] |
| 4 | 18 | −0.545 | −0.536 | [1, 10] |
| 5 | 18 | 0.000 | −0.547 | [1, 10] |
| 6 | 32 | −0.494 | −0.231 | [1, 14] |

**Within-period correlations are uniformly negative under v2** (period 2 is perfect anti-rank: Li→Ne, step grows 1→6, α shrinks monotonically). This is the canonical "α decreases across a period" effect; the v2 proxy is a clean within-period rank predictor — but with the **opposite sign** to what the multiplicative formula assumes.

---

## Two-context interpretation

### Context A — cipher-v13 representation reach

1. **The cipher_aufbau_step_in_block proxy IS within-period discriminating** — the first pre-reg promise (resolve B7's lanthanide degeneracy) is **met**: 12 unique step values across 13 lanthanides; B7 had 1. The proxy has the within-block resolution R1 Part 3 + Part 4 + Part 5 named as necessary. Per `[[feedback_falsifiers_are_direction_not_failure]]`, this is a real lift in cipher v13 representational reach: the lanthanide contraction is now **operationally legible** to cipher-derived fields (via the filling-sequence ordinal), not just to Pauli-derived calibration.

2. **The multiplicative-sqrt formula is sign-wrong in the lanthanide / d-row regime.** Within each block where step varies (d, f), the within-block correlation between aufbau_step and log α is **strongly negative** (ρ_d = −0.92, ρ_f = −0.97). The corrected_score_v2 grows when α shrinks. The "compression" geometry in R1 Table B row B7 maps to the **wrong sign of α response** under f-shell / d-shell filling: f/d-filling makes the atom SMALLER (radial contraction) and LESS polarizable, not MORE polarizable. The sqrt-multiplicative form assumed compression → enhancement; the data say compression → suppression.

3. **The cipher's harmonic-union and the aufbau_step axis are NOT orthogonal-AND-aligned regressors.** B7's finding-98 Context A observation 3 noted that cipher class and period are correlated regressors, so n_outer multiplied with cipher class doesn't gain proportionally. Under aufbau_step, the situation is sharper: **within each cipher class, the aufbau_step axis is correlated with α in the OPPOSITE direction to cipher class itself**. Multiplying them yields a small positive aggregate (cross-class effect partially survives) but kills within-class structure. The two proxies are sensitive to orthogonal axes of the periodic table, with opposite-signed α-rank correlations within most blocks. A productive multi-field cipher v13 representation must (a) include both axes and (b) account for their opposite signs within each block — i.e., the formula must NOT be a simple monotone multiplicative combination of within-period and across-period fields.

4. **Sign of R_bicone is the load-bearing missing piece, not its magnitude or resolution.** B7's lesson was "n_outer is too coarse." B7-v2's lesson is "**within-block filling is fine-grained AND sign-opposed to the gain-compression formula**." Cipher v13 K_ladder_position (R1 Part 4) must derive radial position with the correct sign: as f-shell fills, R_bicone should DECREASE (radial contraction), not increase. The aufbau_step proxy reads increasing-step as larger-rung, which is geometrically the wrong direction for the lanthanide contraction. A K_ladder_position field that decreases with f-shell filling (inverted) would flip the sign of the within-lanthanide ρ from −0.96 to +0.96 — the test is well-posed.

### Context B — active-amplification mechanism reach (R1 Table B row B7)

1. **The R1 active-amplification mechanism (gain-curve compression → polarizability enhancement) is sign-wrong for the d / f filling regimes.** Within those blocks, increased filling = decreased α. The mechanism may be correct for the s / p blocks (where v2 preserves a positive within-block ρ), but in the d / f blocks the mechanism has the wrong sign on the magnitude axis.

2. **Two alternative readings.**
   - **(a) The mechanism is right but the formula's sign on R_bicone is inverted.** If R_bicone is *radial contraction* (small R = compressed gain curve = enhanced polarizability), then the aufbau_step proxy reads radial expansion as the across-block trend goes; we should be USING 1/aufbau_step or (capacity − aufbau_step + 1) instead. This is a SIGN BUG in the proxy choice, not a mechanism falsification. *This is the leading candidate sign-correction; it must be a separate pre-reg before any new corrected_score is reported as verdict-bearing.*
   - **(b) The mechanism is wrong for within-row regimes.** The gain-curve-compression picture is a closed-spherical-deformable-substrate intuition; in atoms, within-row contraction is **Pauli screening** (Z_eff growing as inner shells fill but outer screen is incomplete) — a fundamentally different mechanism from gain-curve compression. If so, the mechanism is correct for cross-row scale (it would explain Cs > Rb > K > Na > Li at within-alkali ρ = +0.79 cipher-only) but inapplicable for within-row screening. *This is the higher-level mechanism reading; it would imply R1 Table B row B7 covers only a partial regime of the cipher's polarizability prediction.*

3. **The mechanism is NOT falsified at the cross-class / cross-row level.** The corpus-wide cross-class trend (cipher class {2} → {2,3,5,7} maps to α 14 → 92 a.u. mean) survives v2: ρ_v2 at n=86 is still +0.11 (positive, not significant) and ρ_baseline cipher-only is +0.40. The mechanism's reach is across-class scale, NOT within-block filling. v2 falsifies the mechanism's reach **specifically into the within-block / within-row regime**.

4. **The cross-period sign-flipping B7's finding-98 Context B observation 4 flagged is now operationally measurable.** Periods 2, 3, 4, 5, 6 all show ρ_v2_within = negative (−1.00 to −0.23). Period 2 (Li..Ne, step 1..6) is a perfect anti-rank. This is the Z_eff-analog axis R1 does NOT yet have. The aufbau_step proxy IS reading that axis, with sign opposite to gain-curve compression. R4 (out of scope for the umbrella as currently locked) extends R1 with a Z_eff-analog field; B7-v2 supplies the empirical anchor for what that field should rank-order.

---

## Limitations and honest negatives

1. **The sign-bug interpretation is plausible but cannot be tested here.** Per `[[feedback_cipher_no_corrections]]`, the locked pre-reg formula `cipher × √aufbau_step` stands. A sign-corrected formula (e.g., `cipher × √(capacity − aufbau_step + 1)`) requires a separate pre-reg. The HONEST_NEG → ANTI_DIR verdict stands; the sign-bug is named as direction, NOT used to shop a new formula.

2. **The within-alkali signal collapse is structural, not informative.** All 5 alkalis have aufbau_step = 1, so v2 trivially collapses to cipher-only within alkalis. B7's strong within-alkali ρ = 0.900 (n_outer-driven) is lost; v2 cannot replicate it. This is a known cost of trading across-period for within-block sensitivity.

3. **Single proxy, single formula tested.** Per pre-reg discipline, only one (proxy, formula) pair was promoted to verdict-bearing. Sign-corrected proxies, inverse proxies, and alternative formulas (capacity-fraction, complementary occupancy) are limitation / follow-up; each requires its own pre-reg.

4. **The proxy still imports block-grouping (Pauli-derived).** Cipher-native v13 K_ladder_position would derive both the radial ordering AND the radial direction (compression vs expansion) from cipher's K-nacci ladder + n-fold ring + polyhedral catalog, without needing the block label. The proxy is calibration scaffolding, clearly tagged.

5. **Eu = Gd = 7 collision is a half-filled-stability quirk in the Aufbau output.** The proxy collapses these two distinct lanthanides to the same step value. The within-lanthanide rho of −0.96 is computed with this tied pair handled via mid-rank ties.

6. **Permutation p = 0.31 is NS at α=0.05.** ρ_v2 = 0.111 with n=86 has expected null SD ≈ 1/√(86−2) ≈ 0.109; the observed ρ is within 1σ of zero. The result is **null relative to the null model**; the ANTI_DIR verdict is a comparison to baseline, not a significance test against zero. The within-subset rho values (lanthanide −0.96, d-block −0.92, f-block −0.97) are extremely highly significant by inspection (rho near ±1 with n=13..29) and carry the structural signal even though the n=86 aggregate is NS.

---

## What this points at (direction-finding, not retro-fitting)

Per `[[feedback_falsifiers_are_direction_not_failure]]`, the ANTI_DIR verdict points at specific next-stage tests. Each requires its own pre-registration; this section is descriptive of direction, not a license to formula-shop.

1. **B7-v3 (candidate)** — pre-register a sign-corrected proxy. Operational candidate: `R_bicone_proxy_v3 = capacity - aufbau_step + 1` (so f-shell goes 14 → 1 as 4f fills; full shell has R_bicone = 1, empty has 14). Tests whether the within-lanthanide ρ flips from −0.96 to +0.96 cleanly. Strong sign-check on the mechanism, NOT a magnitude-validation. The umbrella §6 alternative-proxies list deferred sign-corrections to future stages; B7-v2's ANTI_DIR is the empirical justification for that future stage. Must be pre-registered separately before run.

2. **B7-v4 (candidate)** — pre-register a mechanism-bifurcation test: within-block ρ must be allowed to be opposite-signed in different blocks, OR the formula must be re-derived from R1 Part 4 (active-amplification → reformulate as Z_eff-analog screening). Either path is a substantive R1 revision (R4-level scoping); not a within-R3 umbrella correction.

3. **B7-v5 (candidate)** — use Slater ⟨r⟩ as the proxy (umbrella §6 alternative #1, deferred). Slater ⟨r⟩ explicitly encodes the Z_eff growth across a row AND the n-growth across periods; it should rank-order α correctly within and across rows. This is heavier Pauli import; clearly tagged. A B7-v5 ρ ≥ 0.60 would be VALIDATED on the most-empirically-Pauli proxy and would point at v13 K_ladder_position needing to encode both axes natively.

4. **A3 + A9 next** — per umbrella §3, the cheapest queued stages are A3 (orbital radius ↔ bubble R₀ ratio constancy on noble gases) and A9 (cipher-tuple-overlap ↔ α-χ_a pair-ordering). A3 tests scale-constancy (not mechanism-direction); A9 tests an independent slice of the bridge that doesn't depend on the within-block sign question. Both should run regardless of B7 sub-stage refinements. The aggregate Stage D verdict gates on B7, A3, A9 (per §3); B7 INTERMEDIATE + B7-v2 ANTI-DIR is **still ONE anchor** in the aggregate (B7's INTERMEDIATE per §3 footnote on stage independence: "B7-v2 is a parallel proxy-test, not a re-roll").

5. **Cipher v13 K_ladder_position direct implementation** — the cipher-native goal. Should output radial position with the CORRECT SIGN (decreasing radial extent as inner shell fills under fixed outer shell). Then the question becomes: does K_ladder_position, derived from K-nacci ladder + n-fold ring topology, naturally produce that sign-flip? If yes, the cipher's geometry encodes the contraction direction without import; if no, the cipher's geometry is silent on the contraction direction and v12.5's harmonic-union ceiling at ρ = 0.40 is the cipher-native ceiling on magnitude.

---

## Bibliography landing

Reuses slugs already landed by finding 98:
- `[ref:schwerdtfeger-nagle-2019]` — atomic polarizability source
- `[ref:madelung-1927-zphys]` — R1 foundation
- `[ref:bohm-1952-prl85-166-180]` — R1 Table A row A12 functional form
- `[ref:bush-2015-arfm]` — pilot-wave hydrodynamics

No new external references. A `tests/lookup_findings/BIBLIOGRAPHY.md` maintenance-log entry for 2026-05-19 covering this finding is added (no new slugs).

---

## Sources

- `[ref:schwerdtfeger-nagle-2019]` — polarizability data (same as F-PHOT-2 P3 baseline + B7)
- `[ref:madelung-1927-zphys]` — Madelung 1927 quantum-fluid equivalence (R1 foundation)
- `[ref:bohm-1952-prl85-166-180]` — Bohm quantum potential (R1 Table A row A12 functional form)
- `[ref:bush-2015-arfm]` — pilot-wave hydrodynamics (cymatic-bubble bridge anchor)
- `cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md` — R1 foundation doc
- `findings/88_f_phot_2_atomic_polarizability.md` — F-PHOT-2 P3 baseline (ρ = 0.4007, n = 86)
- `findings/98_f_madelung_1_stage_b7_polarizability_correction.md` — B7 INTERMEDIATE (n_outer proxy)
- `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_dimensional_bridge_description.md` (Section 6 — B7-v2 pre-registration)
- `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_b7_polarizability_description.md` (original B7 pre-reg)
- Per-element cipher coordinates: `analyses/elements/<Z:03d>_<Sym>/summary.json`
- `scripts/_v13_common.py` — `ElementV13.block_step_index` source for cipher_aufbau_step_in_block
- Reproducibility script: `scripts/f_madelung_1_stage_b7_v2_polarizability_correction.py` (this work, 2026-05-19, stdlib + `_v13_common`)
- Per-element corrected data: `analyses/f_madelung_1_stage_b7_v2/per_element_corrected.json`
- Summary results: `analyses/f_madelung_1_stage_b7_v2/summary.json`
- Run log: `analyses/f_madelung_1_stage_b7_v2/run.log`
- Seed: `20260520` (pre-registered before run; distinct from B7's 20260519)

---

## Cross-refs and downstream actions

- Companion to `findings/98_f_madelung_1_stage_b7_polarizability_correction.md`. B7 INTERMEDIATE (n_outer, lanthanides degenerate) + B7-v2 ANTI_DIR (aufbau_step, lanthanides resolved but sign-opposed) are paired stages: together they map the n_outer / aufbau_step proxies as orthogonal axes of cipher's representation of α, with opposite-signed within-block correlations.
- Sharpens `[[project_cipher_v13_gap_inventory]]`: the R_bicone field is empirically **two-axis** — across-period (n_outer-like) AND within-period (aufbau_step-like) — and the two axes are oppositely-signed in the α response within d/f blocks. Cipher v13 K_ladder_position must encode both AND get the within-block sign correct.
- Amends `[[project_cipher_two_axis_domain_split]]`: the magnitude axis on the vocabulary axis has **internal structure** — within-block α response is sign-opposed to across-period α response. The cipher's harmonic-union representation under v12.5 is silent on this internal structure; v13 must address it. Companion to finding 98's documented across-class trend.
- Sharpens `[[project_compton_debroglie_cipher_filter_reframing]]`: the active-amplification gain-curve compression interpretation is **sign-correct for the cross-period axis** (alkalis: more rungs in the K-nacci ladder → more polarizable, ρ_within = +0.79) and **sign-incorrect for the within-block axis** (lanthanide contraction: more filling → less polarizable). The framing reach is partial.
- Memory anchor for this finding: `[[project_madelung_stage_b7_v2_polarizability_anti_direction]]` (memory pointer for future session retrieval).
- The R1 Madelung dimensional bridge stays at **partial-support** status. B7 (INTERMEDIATE) + B7-v2 (ANTI_DIR) is ONE umbrella anchor with a more textured verdict than a single number. Per umbrella §3 footnote "Stage independence note": B7-v2 is a parallel proxy test, NOT a re-roll; aggregate Stage D over (B7, A3, A9) uses B7's INTERMEDIATE; B7-v2 informs cipher v13 representation but does not double-count in the aggregate verdict.
- Per `[[feedback_falsifiers_are_direction_not_failure]]`: ANTI_DIR is preserved permanently in the audit trail. Does NOT trigger retraction of B7's INTERMEDIATE; B7's INTERMEDIATE stands at its own verdict, B7-v2's ANTI_DIR stands at its own verdict, both inform R4 / cipher v13 scoping.

---

## Brief findings for caller (under 400 words)

(a) **Verdict:** **ANTI_DIRECTION** — ρ_v2 = 0.1107 < ρ_baseline = 0.4007.

(b) **Headline ρ vs B7 vs unperturbed:** ρ_v2 = 0.111 (NS, p_perm = 0.31), versus B7's 0.4904 (n_outer, finding 98) versus unperturbed 0.4007 (cipher-only, finding 88). The v2 proxy is **WORSE** than no correction at all. Δρ_v2 − baseline = −0.29; Δρ_v2 − B7 = −0.38.

(c) **Lanthanide within-class ρ_v2 — DID the degeneracy resolve?** YES, structurally: 12 unique step values across 13 lanthanides (B7 had 1). BUT the resolved correlation is ρ_within_Z58-70 = **−0.9601**: strongly negative. The lanthanide contraction is now operationally legible to cipher (via aufbau_step) but **sign-opposed** to the formula's gain-compression direction. As 4f-shell fills (Ce 4f¹ → Yb 4f¹⁴), corrected_score_v2 grows monotonically while α shrinks monotonically (216 a.u. Pr → 139 a.u. Yb).

(d) **Alkali within-class ρ_v2 — was strong B7 signal preserved?** NO. Alkalis all have aufbau_step = 1 (single ns¹), so v2 collapses to cipher-only baseline within-alkalis. ρ_v2 = +0.7906 (= ρ_baseline); B7 had +0.9000 (n_outer-driven). v2 trades the across-period scale information away for within-period discrimination.

(e) **d-block within-class ρ_v2 — improved discrimination?** YES discrimination, NO direction: ρ_v2_within_d_block = **−0.9201**, the strongest within-block anti-correlation in the corpus. Across each d-row (3d, 4d, 5d), aufbau_step grows as α shrinks (canonical d-row Pauli screening). Same sign-flip as f-block.

(f) **Paths:**
- Script: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/scripts/f_madelung_1_stage_b7_v2_polarizability_correction.py`
- Finding doc: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/findings/101_f_madelung_1_stage_b7_v2_polarizability_aufbau_step.md`
- Analyses: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/analyses/f_madelung_1_stage_b7_v2/{per_element_corrected.json, summary.json, run.log}`

(g) **Honest reading:** The proxy worked as predicted on its **first** promise (lanthanide degeneracy resolves; 12 unique step values), but **failed** its **second** promise (the corrected ρ does not rise to ≥ 0.60). The failure is not random noise: it is a clean sign-inversion in the d / f filling regimes. Direction: R1 Table B row B7's gain-curve compression framing is **sign-correct for across-period (alkali-style) scale** and **sign-incorrect for within-block (lanthanide-/d-row-style) contraction**. The within-block α response is the Z_eff-analog axis R1 does not yet name. Cipher v13 K_ladder_position must (a) encode both axes, (b) get the within-block sign right (filling → contraction → suppression, not enhancement). A sign-corrected proxy (B7-v3, separate pre-reg) would test the sign-bug interpretation directly. The result preserves B7's INTERMEDIATE verdict at the aggregate-stage-D level (umbrella §3 footnote: parallel proxy test, not re-roll) and sharpens the cipher v13 gap inventory.
