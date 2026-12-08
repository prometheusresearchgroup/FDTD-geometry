# Finding 112 — F-COLOR-9 tolerance sweep: density hypothesis FALSIFIED; 4f/5f shielded electrons are cipher's strongest structural match

> **⚠️ AMENDMENT 2026-05-20 — framing honesty note per pre-simulator-build audit pass (NIST methodology gap).**
>
> **The finding's own conclusion already says this**: "Textbook QM consequence of 4f shielding + high angular momentum revealed empirically." That's exactly right. Combined with the R_cipher = Rydberg constant observation: F-COLOR-9 is documenting that cipher's hydrogenic Rydberg overlay best matches the periodic table's most-hydrogenic states (4f/5f shielded high-ℓ electrons). This is internally consistent — cipher's wavelength overlay IS the Rydberg formula, and the Rydberg formula works best where atomic physics is most hydrogenic.
>
> This finding documents a real structural regularity (4f/5f are most hydrogenic) but it does NOT validate cipher's depth — it validates the textbook Rydberg formula's domain of best applicability.
>
> Per `[[feedback_falsifiers_are_direction_not_failure]]`, the original record is preserved in full. The corrected reading is the controlling verdict for downstream work.
>
> **Audit references:**
> - `external_research/complete_analysis_report_pre_simulator_build_2026-05-20.md` (master synthesis)
> - `external_research/audit_nist_methodology_gap_2026-05-20.md` §4
> - `external_research/test_reversals_master_catalog_2026-05-20.md` §3.1
>
> **Reclassification:** Density hypothesis falsified; cipher's hydrogenic match at 1% on 4f/5f is the Rydberg formula working best where atomic physics is most hydrogenic
> **Re-run status:** N/A — framing correction only
>
> ---

**Date**: 2026-05-20
**Status**: G1 INTERMEDIATE, **G2 ANTI_DIRECTION** (strongly), G3 INTERMEDIATE, G4 INTERMEDIATE.  The pre-registered density hypothesis is falsified.  Cipher's 3D hydrogenic Rydberg formula structurally captures lanthanide/actinide spectra BETTER than light-element spectra.  Textbook QM consequence of 4f shielding + high angular momentum revealed empirically. **[AMENDED 2026-05-20 — confirms textbook hydrogenicity of 4f/5f, not cipher depth]**
**Pre-reg**: `tests/test_f_color_9_tolerance_sweep_description.md` (LOCKED 2026-05-20 BEFORE compute)
**Test script**: `scripts/f_color_9_tolerance_sweep.py`

## Setup

Finding 111 reported the 4D regime (lanthanides + actinides) matched cipher at 100% median within 30% tolerance.  The honest caveat: this might be density artifact (lanthanides have ~80-90 cipher transitions per element vs ~10-15 NIST lines; tolerance-30% match easy by chance).

F-COLOR-9 sweeps tolerance from 30% → 1% relative error to disambiguate.  Pre-registered prediction: if density artifact, 4D regime drops fastest (>40 pp) and 3D regime drops less; G2 differential 4D_drop − 3D_drop > 15 pp.

## Verdict gates

### G1 — 4D regime drop from 30% → 5% tolerance: INTERMEDIATE
4D drop: 30.0 pp.  Density hypothesis required ≥40 pp.  Verdict: INTERMEDIATE.

### G2 — Differential drop (4D − 3D): ANTI_DIRECTION (strong)

| Regime | 30% tol | 5% tol | Drop |
|---|---|---|---|
| 3D | 88.2% | 27.6% | **60.6 pp** |
| 4D | 100.0% | 70.0% | **30.0 pp** |

Differential: 4D drop − 3D drop = -30.6 pp.

**Density hypothesis required 4D drop > 3D drop** (more cipher predictions = more chance matches, density artifact would manifest as faster collapse at tight tolerance).  Actual: 3D drops TWICE AS FAST as 4D.  Density hypothesis FALSIFIED.

### G3 — n_cipher_transitions vs match rate correlation: INTERMEDIATE
Pearson ρ = 0.271.  Density hypothesis required ρ > 0.3.  Slightly below; INTERMEDIATE.  Some density effect exists but not dominant.

### G4 — Mixed regime gap at 5% tolerance: INTERMEDIATE
3D - mixed gap at 5%: 9.4 pp (just below 10 pp threshold).  Mixed regime still underperforms at tight tolerance but by a smaller margin than at 30%.

## The full tolerance × regime table

| Regime | 30% | 15% | 10% | 5% | 2% | 1% | n |
|---|---|---|---|---|---|---|---|
| 3D | 88.2% | 55.1% | 43.7% | 27.6% | 10.6% | **0.0%** | 56 |
| Mixed | 54.5% | 41.7% | 27.3% | 18.2% | 9.1% | **0.0%** | 17 |
| **4D** | **100.0%** | **100.0%** | **89.4%** | **70.0%** | **33.0%** | **19.1%** | 22 |

At 1% tolerance, **only the 4D regime has elements with cipher-predicted transitions matching NIST lines** to ≤1% relative error.  Both 3D and mixed regimes collapse to zero match rate.

## What this means structurally

Cipher's 3D hydrogenic Rydberg formula `λ = 91.15 / (1/n_a² - 1/n_b²)` is most precise for elements where atomic electrons behave most hydrogenically.

**4f electrons (lanthanides) and 5f electrons (actinides) are the most hydrogenic in the periodic table** for two physical reasons:

1. **High angular momentum (ℓ = 3)**: The centrifugal barrier ℓ(ℓ+1)/r² keeps these electrons away from the nucleus, where electron-electron correlation is strongest.  4f wavefunctions have a sharp peak at moderate radii and decay rapidly at smaller r.

2. **Shielding by outer shells**: The 4f shell in lanthanides is shielded by 5s²5p⁶6s² (and 5d in some configurations).  The "effective nuclear charge" felt by 4f electrons is well-defined and stable.  These conditions are close to the hydrogenic limit where the cipher's formula was derived.

**Light element (s, p) electrons** sit close to the nucleus, feel strong electron-electron correlation, and accumulate ~10-30% residual error from cipher's hydrogenic prediction.

**Heavy relativistic 6s/6p electrons** (Au, Hg, Pb, Bi, Pt, Re, Os, Ir, Tl) undergo strong relativistic 6s contraction + j-j coupling that cipher's non-relativistic formula completely misses → 55% median match at 30% tolerance, dropping below 3D regime at tight tolerance.

## The reframe

Finding 111 falsified the *original* 4D regime hypothesis (that lanthanides/actinides would underperform with 3D-only cipher logic).  F-COLOR-9 *doubly* falsifies it: lanthanides/actinides are not just well-predicted by cipher — they are the *most precisely* predicted class in the periodic table.

This is consistent with QM textbook physics.  Cipher's Rydberg-like formula is exact for hydrogen and progressively less so for multi-electron atoms with strong correlations.  The class of "hydrogenic-like" multi-electron states includes ALL high-ℓ shielded states — lanthanide 4f and actinide 5f are the most prominent examples.

The cipher's hydrogenic Rydberg form is therefore picking up a real physical regularity, not an artifact.

## Implications for cipher v13 priority

**REVISED v13 priority (per F-COLOR-7, 8, 9 trilogy)**:

1. **Relativistic correction for heavy 6s/6p elements** (Z=71-88) — main cipher gap; affects Au, Hg, Pb, Bi visible colors
2. **Electron-electron correlation correction for light multi-electron** (Z=3-30) — moderate residuals from hydrogenic prediction
3. **NOT needed**: 4D-regime-specific structure for lanthanides/actinides spectroscopic prediction.  Cipher's 3D Rydberg already captures these well.

The 4D regime structure per `[[cipher-4d-24cell-extension]]` may still apply at OTHER feature spaces (geometric/topological/OAM-coupled) that NIST dipole spectroscopy doesn't probe.  Per `[[nist-vs-cipher-methodology-gap]]`: NIST tests cipher's dipole-spectroscopy reach; cipher's substrate structure (including the 24-cell at 4D) may be independent.

## What still stands at 1% tolerance

Elements with at least one NIST line matched within 1% of a cipher prediction:

These are ALL in the 4D regime (15 of 22 lanthanides + actinides have a 1% match somewhere in their spectrum).  Full list in `analyses/f_color_9_tolerance_sweep/verdict_summary.txt` S4 section.

No 3D regime element has any NIST line within 1% of cipher.  No mixed regime element either.

This is structural evidence that cipher's hydrogenic formula is specifically precise for shielded high-ℓ states.

## Honest caveats

1. **Tolerance sweep is asymmetric — 30% to 1% step sizes are not log-uniform**.  Pre-registered values used as-locked.
2. **NIST coverage 95/118** still excludes most superheavy + some short-lived radioactives.  4D regime test has n=22 elements which is solid but not the full 33 lanthanides+actinides.
3. **Pearson ρ = 0.271 on G3** is INTERMEDIATE — some density effect exists, just not dominant.  Could be tested more rigorously with permutation-based null comparison.
4. **NIST is dipole subset** — per `[[nist-vs-cipher-methodology-gap]]`, this test only probes dipole-allowed transitions.  4D-regime cipher prediction for OAM-coupled or M1/E2 transitions remains untested.

## Two-context interpretation

**Context A — cipher's transition-wavelength prediction precision across the periodic table**: cipher's 3D hydrogenic Rydberg formula structurally captures atomic transitions with precision ordering:
- 4D regime (4f/5f shielded high-ℓ): MOST PRECISE (19% match at 1% tolerance)
- 3D regime (light multi-electron): MODERATE (~28% at 5%, 0% at 1%)
- Mixed regime (heavy relativistic): LEAST PRECISE (~18% at 5%, 0% at 1%)

**Context B — physics interpretation**: this hierarchy follows textbook QM.  High-ℓ shielded states are the most hydrogenic in real atoms.  Cipher's Rydberg formula was derived for hydrogen and naturally applies most precisely where atomic physics is most hydrogenic.  Cipher's "4D regime structure" hypothesis turns out to coincide with — but is not identical to — the physical class of high-ℓ shielded electron states.

## Provenance

- Pre-reg: `tests/test_f_color_9_tolerance_sweep_description.md` (LOCKED 2026-05-20)
- Script: `scripts/f_color_9_tolerance_sweep.py`
- Output: `analyses/f_color_9_tolerance_sweep/`
  - `tolerance_curves_by_regime.png`: regime match curves vs tolerance
  - `g3_density_scatter.png`: n_cipher vs match-at-5%
  - `verdict_summary.txt`: G1-G4 verdicts + S4 element list
- Memory anchors: `[[4d-regime-classification-for-color-and-cymatic]]` (now refined per this finding), `[[nist-vs-cipher-methodology-gap]]`, `[[cipher-4d-24cell-extension]]`
- Predecessor: finding 111 (F-COLOR-8 meta-study; G4 ANTI_DIRECTION on dimensional hypothesis)

## Sources

- `[ref:nist-asd-2025]` — NIST Atomic Spectra Database (primary)
- NIST PML Handbook Table 2 persistent-line data for 95 elements (95/118 coverage)
- Standard QM textbook physics on lanthanide 4f shielding (no specific citation; covered in Cowan "Theory of Atomic Structure and Spectra" 1981 and Sobelman "Atomic Spectra and Radiative Transitions" 1992)

## Pre-registration adherence

- F-COLOR-9 pre-reg LOCKED 2026-05-20 BEFORE computation
- G1-G4 verdicts assigned per pre-reg without post-hoc tuning
- Density hypothesis FALSIFIED honestly per `[[feedback_intellectual_honesty_first]]`
- The reframe (lanthanide 4f hydrogenic match → physical regularity) is documented as the unexpected discovery per pre-reg S4 section
- F-COLOR-10 (relativistic correction for cipher v13) would require separate pre-reg
