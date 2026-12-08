---
name: f-constructive-band-nqr-xanes
description: "F-CONSTRUCTIVE-BAND-NQR-XANES: pre-registers the symmetry-conditional band selection rule for value-level cipher predictions. Tests whether cipher's environment-symmetry-derived constructive bands match observed value-level clustering across NQR η AND XANES intensity, simultaneously. Operationalizes the constructive-band sharpening of the Reading-Mode Domain Discipline."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-CONSTRUCTIVE-BAND-NQR-XANES
  reading_mode: Cone B + composite vocabulary (value-level), constructive-band reading
  date: 2026-05-21
---

## Scope

After F-NQR-2's ANTI_DIRECTION on narrow vocabulary + F-XANES-2's vocabulary-specificity confirmation on distorted subset, the user crystallized the methodological refinement: **cipher reads constructive band structure, with WHICH bands operative determined by environmental symmetry**.

This test pre-registers the FULL cipher-vocabulary-derived band selection rule and tests against TWO observables simultaneously (NQR η + XANES pre-edge intensity).

## The constructive-band selection rule (locked)

For each observable + environment, cipher predicts which constructive bands are operative based on:

1. **Environmental symmetry order N** (the local rotational symmetry order)
2. **Cipher primes available at that order**: {2, 3, 5, 7, 11, 13}
3. **Operative bands** = fractions {0, 1/N, 2/N, ..., (N-1)/N, 1} where N is a cipher prime aligned with environmental symmetry
4. **For mixed-symmetry environments**: cipher predicts band overlap from multiple primes

Specific environment-to-band mappings:
- **Trigonal symmetric (C3v, D3)**: N=3 → operative bands {0, 1/3, 2/3, 1}
- **Tetrahedral (Td)**: N=2 + N=3 mixed → operative bands {0, 1/2, 1/3, 2/3, 1}
- **Heptagonal (C7v, D7)**: N=7 → operative bands {0, 1/7, 2/7, 3/7, 4/7, 5/7, 6/7, 1}
- **Octahedral (Oh)**: N=2 + N=3 + N=4 mixed → operative bands {0, 1/4, 1/2, 1/3, 2/3, 3/4, 1}
- **Pentagonal (C5v, D5)**: N=5 → operative bands {0, 1/5, 2/5, 3/5, 4/5, 1}
- **Distorted-from-Oh (broken inversion)**: subset of Oh bands depending on specific distortion

## Pre-registered prediction (LOCKED)

For each compound in the test corpus:
1. Identify the local symmetry of the cipher-active site
2. Apply the operative band selection from the rule above
3. Compare observed value (η or intensity) to predicted operative bands
4. Match rate should exceed cardinality-matched random alternative band selections at p<0.05

## Test observables (parallel test on both)

**Observable A — NQR η** (from F-NQR-2 corpus expanded):
- Pyrrole-type aromatic N-H environments: predict heptagonal bands {1/7, 3/7, 4/7, 6/7}
- Trigonal Co²⁺ / Cu²⁺ environments: predict trigonal bands {1/3, 2/3}
- Axial Cl/Br: predict {0, 1}
- Mixed-symmetry crystals: predict band overlap

**Observable B — XANES pre-edge intensity** (from F-XANES-2 corpus expanded):
- Distorted Td / trigonal sites: predict {1/3, 1/2, 2/3, 1}
- Pure Oh sites: predict {0} (centrosymmetric → zero intensity, but redundant with QM)
- Distorted Oh sites: predict subset including {1/4, 1/2}
- Pentagonal sites (rare in d-block but possible in lanthanide): predict {1/5, 2/5}

## LOCKED verdict criteria

- **VALIDATED**: both observables show match rate ≥70% at the symmetry-conditional band selection; null comparison passes p<0.05 (random equally-cardinality band selections score worse)
- **INTERMEDIATE**: one observable validates; the other partial
- **ANTI_DIRECTION**: symmetry-conditional selection scores WORSE than random
- **HONEST_NEG**: no symmetry-conditional pattern

## Construction-equality null

For each compound:
- Cipher's symmetry-derived band selection
- Random equal-cardinality selection (from cipher vocabulary)
- Random equal-cardinality selection (from any small integers)
- Inverse-symmetry selection (e.g., heptagonal env predicted as trigonal — should fail)

The CRITICAL null: does the symmetry-environment-to-band mapping have independent predictive content, OR does any equal-cardinality cipher selection score similarly?

## Method

1. Compile corpus: NQR η data from F-NQR-2 corpus + additional pentagonal/heptagonal sources; XANES pre-edge data from F-XANES-2 corpus + additional
2. Classify each compound's cipher-active site local symmetry
3. Apply locked symmetry-conditional band selection
4. Compute match rate per observable + aggregate
5. Construction-equality null per the four formulations
6. Document at `external_research/test_f_constructive_band_nqr_xanes_2026-05-21.md` (~3000 words)

## Discipline anchors

- `[Let the Data Speak]`: gates LOCKED; rule LOCKED; no retrofitting
- `[Test Description First]`: this is the pre-registration
- Per constructive-band sharpening: this test IS the operationalization
- Per `[[feedback_cipher_no_corrections]]`: the symmetry-to-band rule is derived from cipher framework structure, NOT fit to past data

## Status

**PRE-REGISTERED 2026-05-21**. Queued for next session execution. If VALIDATED: operationalizes the constructive-band reading; promotes Cone B value-level layer with environment-conditional band selection to multi-observable confirmation under the proper interpretation.

## Cross-references

- `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` (with constructive-band sharpening added)
- F-NQR-1 P2 (initial narrow validation)
- F-NQR-2 ANTI_DIRECTION (narrow vocabulary not preferred)
- F-XANES-2 P1 (vocabulary-specificity at distorted subset)
- `[[cipher-multi-layer-framework]]` — Cone B + composite vocabulary layer
