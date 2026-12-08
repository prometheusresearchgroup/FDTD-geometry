---
name: f-muonic-cross-nucleus-systematics
description: "F-MUONIC-CROSS-NUCLEUS-SYSTEMATICS: cross-nucleus systematic test of muonic atom transition energies for the K-nacci structure pattern at primary discriminator. Per the nucleus rotation hypothesis revision (Hypothesis B downgraded by F-MUONIC-CENTRAL-ABSENCE), per-element nuclear properties are flagged as proper observables for dual-placement testing. Asks: does the cycle-1 K=2 Fibonacci pattern appear in muonic transition energies across H, D, ³He, ⁴He, Be, B, C, O, Ne?"
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-MUONIC-CROSS-NUCLEUS-SYSTEMATICS
  reading_modes_tested:
    - K=2 Fibonacci (Cycle 1 host for light nuclei)
    - K=3 Tribonacci (Cycle 2, nucleon-internal nested for A>1)
    - K-nacci sub-position SUM (dynamical transition-energy observable)
    - Per-nucleus VERTEX-LEVEL prediction
    - Nucleus dual-placement (per Hypothesis B/D revision)
  date: 2026-05-21
---

## Scope and motivation

The nucleus rotation hypothesis was REVISED on 2026-05-21: Hypothesis B (nucleus orbits empty center) was DOWNGRADED at primary discriminator F-MUONIC-CENTRAL-ABSENCE (0/7 nuclei show predicted central dip >10%; standard shell-model HF predicts within 2% RMS). However, per-element dual-placement structure was PRESERVED — nucleus is NOT static/equal across elements; each element has specific dual-placement structure with atomic-level + nucleus-internal nested scales.

Per the K-cone framework + the nucleus dual-placement preservation, per-element nuclear properties become proper observables for the K-cone overlay testing. Muonic atoms are the cleanest probe because:
- Muon (mass 207× electron) orbits ~200× closer to nucleus than electron
- Muon's Bohr orbit at ⁵⁹⁵ fm vs electron's 53000 fm for hydrogen
- Muonic Lamb-shift measurements directly probe nuclear charge distribution
- Cross-nucleus muonic data is publicly available from CREMA + MUSE collaborations

Per the K-cone framework's static-vs-dynamical reading split: muonic transition energies are DYNAMICAL DERIVED QUANTITIES → use sub-position SUM reading (not sequence INDEX).

This test asks: does the cycle-1 K=2 Fibonacci pattern appear in muonic 1s-2s or 2p-2s transition energies across H, D, ³He, ⁴He, Be, B, C, O, Ne?

## Observable + data source

**Observable**: muonic atom transition energies (1s-2s, 2p-2s, 2p₁/₂-2s, 2p₃/₂-2s) in light nuclei.

**Data sources** (free public):
- CREMA collaboration publications (Pohl, Nature 2010; Antognini, Science 2013): muonic hydrogen + deuterium Lamb shifts
- MUSE (PSI / Switzerland): cross-nucleus muonic measurements
- Borie 2012 (muonic energy levels review): comprehensive theoretical/experimental comparison
- Krauth-Pohl 2021 update: muonic helium-3, helium-4
- PDG light-nuclei muonic data
- Open-access papers from Argonne / Mainz cross-nucleus campaigns

Target corpus: 9 nuclei: H (¹H), D (²H), ³He, ⁴He, ⁹Be, ¹¹B, ¹²C, ¹⁶O, ²⁰Ne. All with measured 2p-2s or 1s-2s transitions.

## Pre-registered predictions (LOCKED)

### P1 — K=2 Fibonacci pattern in muonic transition ratios

Per the K-cone framework with Cycle 1 host = K=2 Fibonacci for light nuclei, muonic transition energies should follow ratios derivable from K=2 Fibonacci sub-position sums.

Fibonacci sequence: {1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, ...}.
Pair sums (the K=2 recurrence): {1,1}=2, {1,2}=3, {2,3}=5, {3,5}=8, {5,8}=13, ...

For Cycle 1 sub-positions:
- 2D ground: pair sum {2,3} = 5
- 3D peak: pair sum {3,5} = 8

**Locked numerical prediction**: across the 9 target nuclei, ratios of muonic transition energies cluster at:
- E(transitionA) / E(transitionB) ∈ {5/3, 8/5, 13/8, 8/3, ...} (Fibonacci ratios) within ±2%
- Specifically the ratio of 2p-2s Lamb shift in muonic D vs muonic H should approach a Fibonacci ratio (or 1+φ-related)
- Cross-element ratios should aggregate at Fibonacci vocabulary

Specific check: muonic D Lamb shift / muonic H Lamb shift ≈ X. Cipher predicts X = φ or 1/φ or specific Fibonacci ratio.

### P2 — K=2 vs K=3 framework discrimination at A=1 vs A=3

A=1 (muonic H) is purely K=2 (electron-extension territory for light nuclei).
A=2 (muonic D) starts to mix K=2 + K=3 per F-NUCLEON-DUAL-PLACEMENT-DEUTERON.
A=3 (muonic ³He) should reflect deeper K=3 + nested-composite structure.

**Locked**: cipher's K=2 prediction wins for A=1 nuclei (muonic H); K=3 prediction begins to compete for A=2+ (D, ³He).
- Specifically: muonic D / muonic H ratio matches K=2 prediction within ±2% (atomic-level reading)
- Muonic ³He / muonic H ratio matches K=3 prediction within ±2% (composite nested reading kicks in)

### P3 — Magic-number suppression in muonic transitions

Per nuclear magic-number structure, doubly-magic ⁴He and ¹⁶O should show ANOMALOUSLY SUPPRESSED muonic transition energies relative to neighbors.

**Locked**: muonic ⁴He / muonic ³He should show non-monotonic kink (⁴He suppressed relative to mass-only scaling). Specifically:
- E(muonic ⁴He) / E(muonic ³He) < (A=4 mass) / (A=3 mass) × (Z=2 / Z=2) = 4/3
- The ratio should match a cipher K=3 Tribonacci sub-position {1,1,2}=4 / cycle-1-peak structure

Similarly muonic ¹⁶O should show a kink relative to ¹¹B / ¹²C scaling.

### P4 — Cycle-2/3 boundary or cycle-3 testability

Per the K-cone framework, light nuclei (Z<8) are firmly Cycle 1; ¹⁶O (Z=8) and ²⁰Ne (Z=10) approach Cycle 2 substrate territory.

**Locked**: at ¹⁶O / ²⁰Ne, cipher's K=2 prediction should begin to break down (cycle transition); the K=2 framework's predictions should systematically deviate by >5% for Z≥8 (consistent with cycle-1/2 boundary at Z≈28 being approached from below).

## LOCKED verdict criteria

- **VALIDATED**: P1 passes (ratios cluster at Fibonacci vocabulary at p<0.001) AND P2 passes (K=2 wins at A=1, K=3 begins to compete at A=3) AND (P3 or P4 passes)
- **INTERMEDIATE**: P1 passes; P2/P3/P4 partial
- **ANTI_DIRECTION**: ratios cluster AWAY from Fibonacci; cipher predicts wrong direction
- **HONEST_NEG**: no K-nacci pattern in muonic transitions beyond standard QED prediction

## Construction-equality null

1. **K=2 vs K=3 vs K=5 vs K=8**: which K wins at muonic transition observable? K=2 anchored for Cycle 1 light nuclei.
2. **Standard QED baseline**: muonic transitions follow precise QED + nuclear-finite-size corrections; cipher must add structural content beyond QED
3. **Random ratio targets**: random small integer ratios — cipher's Fibonacci specifically must beat at p<0.05
4. **Alternative reading mode**: sequence INDEX vs sub-position SUM — SUM should win (dynamical observable)
5. **Per-element vs across-element**: VERTEX-LEVEL per-nucleus predictions vs class-averaged "light nuclei" — VERTEX must win per discipline
6. **Cycle assignment alternatives**: assigning Z=8-10 nuclei to Cycle 1 (locked) vs Cycle 2 (alternative)

## Method

1. Pull muonic transition energies from CREMA + MUSE + Borie 2012 + Krauth-Pohl 2021 for 9 target nuclei
2. Compute cipher's K=2 Fibonacci sub-position sum predictions per transition
3. Compute K=3 Tribonacci alternative
4. Compute K=2 vs K=3 ratio predictions per nucleus
5. Compute observed ratios of muonic transition energies across nuclei
6. Test against cipher Fibonacci/Tribonacci vocabularies
7. Magic-number suppression check at ⁴He, ¹⁶O
8. Construction-equality null per the 6 alternatives
9. Document at `external_research/test_f_muonic_cross_nucleus_systematics_2026-05-21.md` (~3000 words)

## Discipline anchors

- `[Let the Data Speak]`: K=2 vs K=3 explicit parallel test; data picks which is operative at which A
- `[Test Description First]`: this brief IS the pre-registration
- `[Take the Time to Get It Right]`: per-nucleus VERTEX-LEVEL, not class-averaged
- Per K-cone framework: dynamical observable → SUB-POSITION SUM reading (per F-NUCLEON-DUAL-PLACEMENT-DEUTERON's D-state precedent)
- Per `[[cipher-multi-layer-framework]]`: multi-K parallel testing for A>1
- Per `[[vertex-level-vs-class-level]]`: per-nucleus predictions
- Per nucleus dual-placement preservation (post-Hypothesis-B revision): per-element nuclear properties are proper observables
- Per `[[feedback_cipher_no_corrections]]`: no retrofit; K-framework pre-locked per cycle assignment

## Cross-references

- F-MUONIC-CENTRAL-ABSENCE (Hypothesis B downgrade, 0/7 nuclei)
- F-NUCLEON-DUAL-PLACEMENT-DEUTERON (K=3 anchor; deuteron D-state = 7.69%)
- `[[project_nucleus_rotation_hypothesis]]` (post-revision dual-placement preservation)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` (static-vs-dynamical reading split)
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md`
- `[[cipher-multi-layer-framework]]`
- `[[vertex-level-vs-class-level]]`
- `[[tlt-decoherence-framework]]`
- CREMA Pohl 2010, Antognini 2013; MUSE; Borie 2012

## Status

PRE-REGISTERED 2026-05-21
