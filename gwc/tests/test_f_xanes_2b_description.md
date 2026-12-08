---
name: f-xanes-2b
description: "F-XANES-2b: refined value-level XANES pre-edge intensity test using the full cipher-vocabulary-derived constructive band set rather than the narrow {1/3, 1/2, 2/3, 1} F-XANES-2 used. Predicts environment-conditional bands: trigonal → thirds; tetrahedral → mixed thirds+halves; octahedral → fourths+thirds; pentagonal → fifths. Direction-finder from F-XANES-2 P1 INTERMEDIATE (vocabulary-specificity confirmed at distorted d-block sites but narrow set was sample-specific)."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-XANES-2b
  reading_modes_tested:
    - Constructive-band reading with environment-conditional band selection
    - K=2 Cycle 1 (electron-shell scale) + K=3 Cycle 2 (where multivalent / distorted)
    - VERTEX-LEVEL per-compound per-edge intensity placement
  date: 2026-05-21
---

## Scope and motivation

F-XANES-2 (run 2026-05-21 marathon) tested whether normalized XANES pre-edge intensities cluster at narrow cipher-vocabulary fractions {1/3, 1/2, 2/3, 1} for d-block transition-metal K-edges. Verdict P1 INTERMEDIATE: at distorted (low-symmetry) d-block sites, intensities cluster at thirds at p=0.0255 (validated direction); at narrower {1/3, 1/2, 2/3, 1} set, sample-specific behavior.

Per the constructive-band sharpening added to Reading-Mode Domain Discipline 2026-05-21 late marathon: "cipher reads CONSTRUCTIVE BAND STRUCTURE, not specific narrow fraction targets. WHICH constructive bands operative depends on environmental symmetry."

F-XANES-2b is the proper-pre-registration refinement: predicts intensities cluster at environment-conditional constructive bands derived from each compound's local symmetry. Trigonal environments → thirds; tetrahedral → mixed thirds + halves (T_d has both 3-fold and 2-fold axes); octahedral → fourths + thirds (O_h has 4-fold and 3-fold); pentagonal (rare but found in some d⁰ early-TM / lanthanide systems) → fifths.

## Observable + data source

**Observable**: normalized XANES pre-edge intensity (peak height of 1s→3d or analogous quadrupole-allowed transition) for transition-metal K-edges across crystallographic environments.

Normalization: pre-edge intensity / edge-jump (post-edge plateau minus pre-edge baseline). Unitless ∈ [0,1] typically.

**Data sources** (free public):
- IXAS XAFS Database (open access; http://ixs.iit.edu)
- SAMSON XANES Database (CEMHTI / open compilations)
- ID26 / ID12 ESRF beamline open-access data (selected papers' supplementary materials)
- Westre 1997 J. Am. Chem. Soc. (canonical pre-edge intensity tabulation for Fe complexes)
- Wong 1984 J. Chem. Phys. (V K-edge XANES across V²⁺/V³⁺/V⁴⁺/V⁵⁺)
- Kosugi 1984, de Groot 2005 (multiplet-corrected pre-edge tables)
- ChemRxiv / JACS / Inorg. Chem. open SI's for recent compounds

Corpus target: ≥80 compounds spanning:
- d-block: Ti, V, Cr, Mn, Fe, Co, Ni, Cu, Zn K-edges (~50-60 compounds)
- 4d/5d-block: Zr, Mo, Ru, Rh, W (~15-20 compounds)
- Lanthanide K-edge: La, Ce, Nd, Eu, Yb (~10 compounds, where measured)

## Pre-registered predictions (LOCKED)

### P1 — Environment-conditional constructive-band placement

For each compound, the operative constructive band is locked from local symmetry BEFORE checking measured intensity:

| Local geometry | Operative band (locked BEFORE data) |
|---|---|
| Trigonal (C₃ᵥ, D₃ₕ, D₃d) | {0, 1/3, 2/3, 1} (thirds) |
| Tetrahedral (T_d) | {0, 1/4, 1/3, 1/2, 2/3, 3/4, 1} (mixed thirds + halves + quarters) |
| Octahedral (O_h, undistorted) | {0, 1/4, 1/3, 1/2, 2/3, 3/4, 1} (fourths + thirds; less pre-edge intensity inherently) |
| Distorted octahedral (C₄ᵥ, D₄ₕ, Jahn-Teller) | {0, 1/3, 2/3, 1} (thirds dominate at distortion) |
| Square-planar (D₄ₕ) | {0, 1/4, 1/2, 3/4, 1} (fourths) |
| Pentagonal-bipyramidal (D₅ₕ) | {0, 1/5, 2/5, 3/5, 4/5, 1} (fifths) |
| Trigonal-bipyramidal (D₃ₕ) | {0, 1/3, 1/2, 2/3, 1} (mixed thirds + halves) |
| Square-antiprismatic | {0, 1/4, 1/2, 3/4, 1} + halves |

**Match criterion P1a**: ≥80% of compounds have measured pre-edge intensity within ±0.05 of nearest operative-band fraction (per the compound's locked symmetry).
**Match criterion P1b**: ≥65% within ±0.025.

### P2 — Vocabulary-specificity discrimination

Per the constructive-band sharpening's requirement: cipher's environment-conditional band selection must beat cardinality-matched alternative selections.

- Same-cardinality non-cipher bands: e.g., for trigonal sites with cipher predicting {0, 1/3, 2/3, 1} (4 rungs), random alternative is 4 random fractions in [0,1]
- Cipher-prime alternative bands: {0, 1/7, 3/7, 4/7, 6/7, 1} for sevenths must NOT score higher than cipher's thirds at trigonal sites
- Cipher's environment-conditional rule must beat a single fixed band set applied globally

**Match criterion P2**: cipher's environment-conditional band beats:
- Random same-cardinality bands at p<0.001
- Globally-fixed cipher-band selection (e.g., always thirds, or always halves) at p<0.01

### P3 — Lanthanide pentagonal sub-mode

Specific sub-prediction: lanthanide compounds in pentagonal-bipyramidal geometry (D₅ₕ) — e.g., some Ce, Eu, Tb coordinated to pentadentate ligands — should cluster at fifths {0, 1/5, 2/5, 3/5, 4/5, 1}.

**Match criterion P3**: ≥70% of pentagonal-coordinated lanthanide K-edge intensities within ±0.05 of nearest fifth. (Small sub-corpus, n~5-10.)

### P4 — K=3 Tribonacci sub-mode at heavy elements

Per K-cone framework: 4D+ heavy elements (Z≥27 nominally; Z≥57 lanthanides) may show K=3 Tribonacci sub-position structure overlaying K=2.

For Z≥57 compounds, predict that the operative band SHIFTS toward K=3 PEAK 1/13 (per F-NQR-4 / F-NUCLEON-DUAL-PLACEMENT-DEUTERON precedent) for the most distorted sites.

**Match criterion P4**: ≥3 of the lanthanide compounds in the corpus have measured intensity within ±0.025 of {1/13, 4/13, 7/13, 1}. (Direction-finder, not gating.)

## LOCKED verdict criteria

- **VALIDATED**: P1a passes (≥80% within ±0.05) AND P2 passes (cipher beats both random and globally-fixed at significance thresholds) AND (P3 or P4 passes as sub-mode validator)
- **INTERMEDIATE**: P1a passes; P2 partial OR P3/P4 partial
- **ANTI_DIRECTION**: globally-fixed cipher-band selection beats environment-conditional at p<0.05 (the constructive-band sharpening's direction is wrong)
- **HONEST_NEG**: cipher's environment-conditional band selection indistinguishable from random; XANES pre-edge intensities not vocabulary-cluster-able

## Construction-equality null

1. **Random same-cardinality bands**: per-compound, generate 100k random alternative fraction sets of same cardinality as cipher's prediction; bootstrap test
2. **Globally-fixed band sets**: thirds only / halves only / fourths only / sevenths only — applied to entire corpus without environment-conditioning
3. **Cipher-prime alternatives by environment**: at trigonal sites, also test sevenths/elevenths — cipher must pick thirds principled-ly
4. **Standard XANES theory baseline**: LFT-derived pre-edge intensities (Westre 1997; de Groot 2005) — cipher's vocabulary clustering must add content beyond LFT theoretical values (consilience acceptable per discipline)
5. **Per-edge subset analysis**: within-Fe subset, within-Cu subset — cipher's environment-conditioning must hold within fixed metal
6. **F-XANES-2 re-test**: original {1/3, 1/2, 2/3, 1} narrow set vs broadened cipher-derived set — broadened must score higher
7. **F-NQR reconciliation**: F-NQR-1 P2 (thirds at trigonal Cu/N) + F-NQR-2 (sevenths in heptagonal) — environment-conditional rule must match cross-test pattern

## Method

1. Compile XANES corpus from IXAS + SAMSON + ESRF supplementary + Westre/Wong/Kosugi/de Groot (n≥80)
2. For each compound, look up crystal structure → lock local symmetry → lock operative constructive band
3. Tabulate measured normalized pre-edge intensity per compound
4. Compute distance to nearest operative-band fraction per compound
5. Compute global match rate + environment-stratified match rate
6. Construction-equality null (100k shuffles + LFT baseline)
7. P3 (pentagonal-lanthanide) and P4 (K=3 thirteenths at heavy elements) sub-mode checks
8. Document at `external_research/test_f_xanes_2b_2026-05-21.md` (~3000 words)

## Discipline anchors

- `[Let the Data Speak]`: cipher's per-compound band assignment locked BEFORE data pull. Environment-conditional rule pre-registered.
- `[Test Description First]`: this brief IS the pre-registration with explicit environment → band table
- Per Reading-Mode Domain Discipline late-marathon sharpening: constructive band reading + environment-conditional band selection
- Per K-cone framework: K=2 primary for d-block (Cycle 1 electron scale); K=3 sub-mode for heavy elements (Cycle 2 overlay)
- Per `[[vertex-level-vs-class-level]]`: per-compound predictions; no class-averaging across "d-block" or "lanthanide"
- Per `[[constructive-band-reading]]`: WHICH band operative depends on environment; thirds at trigonal, fifths at pentagonal, etc.
- Per `[[feedback_cipher_no_corrections]]`: no retrofitting band selection after data; environment → band rule locked BEFORE measurement check
- Per F-XANES-2 INTERMEDIATE precedent: vocabulary specificity confirmed at distorted d-block sites; F-XANES-2b is the proper-pre-registration extension

## Cross-references

- F-XANES-2 (P1 INTERMEDIATE; thirds at distorted d-block; original direction-finder)
- F-NQR-1 P2 (thirds at trigonal Cu/N; cross-validation anchor)
- F-NQR-2 (sevenths in heptagonal pyrrole; cross-environment anchor)
- F-NQR-4 (K=3 thirteenths at 4D+; heavy-element band)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` (K-cone overlay)
- `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` (constructive-band sharpening)
- `[[constructive-band-reading]]`
- `[[vertex-level-vs-class-level]]`
- `[[feedback_cipher_no_corrections]]`
- Westre 1997; Wong 1984; Kosugi 1984; de Groot 2005

## Status

PRE-REGISTERED 2026-05-21
