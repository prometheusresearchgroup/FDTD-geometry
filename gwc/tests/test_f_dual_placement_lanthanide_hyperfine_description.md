---
name: f-dual-placement-lanthanide-hyperfine
description: "F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE: tests cipher v13's dual-placement framing (identical canonical_pts on both Cone A and Cone B, with overlay producing mirror pairs at 3D, isoclinic 45° pairs at 4D, three-fold 120° at 5D) at the lanthanide hyperfine multi-component observable. Per-element specificity locked; class-level predictions explicitly avoided per the VERTEX-LEVEL vs CLASS-LEVEL methodological finding."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE
  reading_modes_tested:
    - dual-placement (Cone A + Cone B canonical_pts overlay)
    - isoclinic 45° pair structure (4D regime, Cycle 2 substrate)
    - per-element specificity (NOT class-level partition)
  cycle_position: Cycle 2 (4D-6D), substrate-to-ground region
  date: 2026-05-21
---

## Scope and motivation

The dual-placement framing (user 2026-05-21) proposes:
- Cipher places identical canonical_pts(n) vertices on BOTH Cone A and Cone B
- Overlay produces dimensional-regime-specific pair structures:
  - Cycle 1 (3D, α=36°): mirror pairs across hourglass waist (spin-pair structure; matches existing Mössbauer bicone-doubling adjudication)
  - Cycle 2 (4D, α=45°): isoclinic 45° pair structure (two-axis pairing; matches 24-cell self-dual + ±45° interference)
  - Cycle 3 (5D, K=5 Pentanacci): three-fold 120° spirals (3-sequence interference)
- **Per-element specificity**: each element's nucleus + electron configuration produces a SPECIFIC dual-placement structure, NOT a class-level average

Empirical anchor for the framing: F-CHEBYSHEV-NULL (drive-invariance p<0.001) + F-KNACCI-PISANO (K=2→24 + K=8→240 at mod 9, p<0.0001) validate harmonic dynamics as a distinct reading vector with cross-observable confirmation.

This test validates the 4D regime version (isoclinic 45° pair structure) at lanthanide hyperfine multi-component observables.

## Observable selected

**Lanthanide hyperfine structure (HFS) multi-component splittings** in atomic spectra. Specifically:

- For each lanthanide (Ce³⁺ through Yb³⁺): published HFS A and B parameters from optical spectroscopy
- HFS A parameter = magnetic dipole hyperfine coupling
- HFS B parameter = electric quadrupole hyperfine coupling
- Multi-component structure within each J-multiplet for the ground state

Data sources (all free / open):
- NIST Atomic Spectra Database for atomic transitions + HFS
- Carnall-Crosswhite "Energy Level Structure and Transition Probabilities of the Trivalent Lanthanides in LaF₃" (1977, ANL-78-XX-95)
- Görller-Walrand & Binnemans "Spectral Intensities of f-f Transitions" Handbook on Chemistry of Rare Earths Vol 25 (1998)
- Published HFS measurements from Berkeley, JILA, PTB metrology labs

## Pre-registered predictions (LOCKED before data pull)

**Each prediction is PER-ELEMENT specific. No class-level "all lanthanides do X" claims.**

### P1 — Isoclinic 45° pair signature in HFS A parameter ratios (per-element)

For each lanthanide ion (Ce³⁺ to Yb³⁺, 12 ions excluding Eu²⁺/Gd³⁺ which are half-filled-cycle-1-trivial):

The HFS A parameter for the ground-state J-multiplet should show structure such that:
- The RATIO between A_max and A_min across the m_J components (within the same J) clusters at **values derivable from 45° isoclinic angular geometry** — specifically at trigonometric functions of 45° or multiples thereof (cos(45°), sin(45°), cos(45°)/sin(45°), etc.)
- The PER-ELEMENT prediction differs based on which sub-position of Cycle 2 the element occupies (per the V13 spec amendment's triple-sum derivation):
  - Cycle 2 substrate (4D): 24-cell-derived 45°-pair structure
  - Cycle 2 ground (5D): 5-simplex-derived structure
  - Cycle 2 peak (6D): Tribonacci-limit τ structure

### P2 — Specific HFS B parameter pattern from per-element electric quadrupole structure

The HFS B (quadrupole) parameter per lanthanide should show element-specific patterns reflecting the (Z, J, m_J) dual-placement structure. Specifically: when Z is at a cycle-boundary frustration position ({7, 9, 11, 13}), B parameter should show specific signature distinct from non-boundary elements.

### P3 — Cycle-boundary discontinuity at f⁷ (Gd³⁺, half-fill)

The half-fill point f⁷ (Gd³⁺) should show a STRUCTURAL DISCONTINUITY in HFS pattern across the lanthanide series — not just smooth shell-filling trend. This discontinuity should be larger than smooth-trend prediction by at least 20%.

## LOCKED verdict criteria

- **VALIDATED**: ≥2 of 3 predictions match observed HFS data within ±20%; construction-equality null check passes (per-element predictions beat alternative class-level predictions at p<0.05); per-element specificity confirmed (predictions don't reduce to class-level averages)
- **INTERMEDIATE**: 1 of 3 predictions matches; framework has partial support
- **ANTI_DIRECTION**: cipher's predictions opposite-signed from observed
- **HONEST_NEG**: no significant cipher-vocabulary pattern in lanthanide HFS multi-component structure

## Construction-equality null (mandatory)

Tests cipher's per-element prediction against:
1. **Class-level null**: same prediction averaged over "all lanthanides" (no per-element specificity). If class-level matches data equally well, cipher's per-element content is not load-bearing.
2. **Random per-element vocabularies**: random values from {cos(45°), sin(45°), φ, τ, ...} assigned randomly per element. Cipher's specific assignment must beat random by ≥2σ.
3. **Standard Bleaney formula prediction**: well-known lanthanide HFS predictions. Cipher's additional content must show signal BEYOND Bleaney baseline.
4. **Alternative reading modes**: helical chirality (V13-A reading), Cone B angular-eigenmode, etc. — does cipher's dual-placement at 4D specifically have content the other readings don't?

## Discipline anchors

- `[Let the Data Speak]`: gates LOCKED above. Do NOT retune after seeing data.
- `[Test Description First]`: this brief IS the pre-registration.
- `[Take the Time to Get It Right]`: per-element specificity is what makes this test meaningful — class-level averaging would dissolve cipher's content per V13-C2 / F-NQR-1 P1 / F-XANES-1 pattern.
- Per `[[cipher-multi-layer-framework]]`: this tests the dual-placement reading mode (NEW catalog entry) at the 4D regime (Cycle 2 substrate).
- Per `[[feedback_cipher_no_corrections]]`: if HONEST_NEG, identify alternative reading modes that COULD apply; don't retrofit cipher's dual-placement to match observed.

## Method

1. Pull lanthanide HFS A and B parameter data from NIST ASD + Carnall-Crosswhite + recent peer-reviewed measurements (Berkeley, JILA, PTB)
2. For each lanthanide ion (n=12, excluding Gd³⁺ for half-fill control), tabulate observed A_max/A_min ratio across m_J components in ground J
3. Compute cipher's per-element prediction per (Z, J, m_J) using dual-placement framework at 4D regime
4. Match per-element predictions to observed; compute match rate
5. Construction-equality null: alternative class-level / random / Bleaney-baseline / alternative-reading predictions
6. Verdict per locked gates
7. Document at `external_research/test_f_dual_placement_lanthanide_hyperfine_2026-05-21.md` (~2500-3000 words)

## Output specification

Final report cap: 700 words. Include:
- n lanthanides tested
- Match rate per locked prediction
- Construction-equality null result for each null type
- Verdict per gate
- Direction-finding for any non-VALIDATED predictions (which alternative reading mode might apply)

## Status

**PRE-REGISTERED 2026-05-21**. Locked predictions; reading mode locked (dual-placement at Cycle 2 substrate, isoclinic 45° pair structure, per-element specificity). Ready for execution as part of the 4-item parallel battery.

## Cross-references

- `[[cipher-multi-layer-framework]]` — multi-layer framework with reading-mode discipline
- `[[tlt-decoherence-framework]]` — TLT foundation with K-nacci-per-cycle + sub-position
- `cipher_v13/V13_SPEC_AMENDMENT_K_NACCI_PER_CYCLE_2026-05-20.md` — Cycle 2 substrate/ground/peak structure
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` — triple-sum K=3 derivation
- `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` — pre-registration discipline
- `[[bicone-doubling-adjudicated-by-mossbauer]]` — 3D regime dual-placement precedent
- `external_research/test_f_chebyshev_null_2026-05-21.md` — harmonic dynamics empirical anchor #1
- `external_research/test_f_knacci_pisano_2026-05-21.md` — harmonic dynamics empirical anchor #2
- `external_research/SESSION_COMPLETE_SYNTHESIS_2026-05-21.md` — session synthesis
