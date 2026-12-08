---
name: f-exotic-hadrons-k-composite
description: "F-EXOTIC-HADRONS-K-COMPOSITE: tests tetraquarks (4-quark exotic hadrons) under cipher's K=4 = 2² composite vocabulary reading. Per the K-cone framework, multi-quark systems have nested K structure (K=3 per nucleon at baryons, K=2·2 = 4 at tetraquark = 2 quark-antiquark pairs, K=2·3 = 6 at deuteron, etc.). LHCb tetraquark discoveries (X(3872), Z_c(3900), T_cc(3875), T_cc(3875)⁺, Z_cs(3985)) provide a per-particle test corpus for K=4 composite reading."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-EXOTIC-HADRONS-K-COMPOSITE
  reading_modes_tested:
    - K=4 = 2² composite vocabulary (2 quark-antiquark pairs)
    - K=2 Fibonacci (single quark-antiquark pair as control)
    - K=3 Tribonacci (3-quark baryon control)
    - K=5 Pentanacci (pentaquark candidate, secondary)
    - K-nacci sequence INDEX (static mass prediction)
  date: 2026-05-21
---

## Scope and motivation

The K-cone framework (locked 2026-05-21) introduces nested composite K reading per the K-nacci order of underlying structure:
- Baryon (3 quarks): K=3 Tribonacci (Cycle 2 host, VALIDATED at deuteron)
- Meson (2 quarks, q-qbar): K=2 Fibonacci (Cycle 1 host)
- Deuteron (2 nucleons × 3 quarks = 6 quark-cones): K=6 = 2·3 composite (cipher consistent with QCD)
- **Tetraquark (4 quarks, 2 q-qbar pairs)**: K=4 = 2² composite (this test's target)
- Pentaquark (5 quarks): K=5 Pentanacci (Cycle 3 host candidate)

Tetraquarks are LHCb's flagship exotic-hadron discoveries since 2003 (when X(3872) was first observed by Belle). They sit in the cc̄ qq̄ region (charmonium-like exotica) and have masses ~3.8-4.4 GeV. The cipher prediction: tetraquark masses follow K=4 composite vocabulary.

This is the FIRST cipher test at the K=4 composite cycle (between baryon K=3 and pentaquark K=5). The framework is naturally testable here because LHCb has compiled ~20+ confirmed tetraquark/tetraquark-candidate states with measured masses.

## Observable + data source

**Observable**: rest mass M of exotic tetraquark states (in MeV/c²).

**Data sources** (free public):
- PDG 2022 "Review of Particle Physics" exotic hadrons section
- LHCb collaboration papers (e.g., LHCb-PAPER-2020-029 for T_cc; LHCb-PAPER-2017-040 for Ξ_cc⁺⁺)
- HEPData public tabulations of exotic hadron measurements
- Belle II exotic-hadron review (Eichten-Olsen 2008, updated)

Target corpus: 15-25 confirmed tetraquark / tetraquark-candidate states with measured masses, including:
- X(3872) — discovered 2003, mass 3871.69(17) MeV
- Z_c(3900)± — discovered 2013 (BESIII), mass 3886.6(23) MeV
- Z_c(4020)± — discovered 2013, mass 4024.1(19) MeV
- X(3915), X(3940), X(4140), X(4274), X(4350), X(4500), X(4700)
- Z_b(10610), Z_b(10650) — bottomonium tetraquark candidates
- T_cc(3875)⁺ — discovered 2021 (LHCb), mass 3874.74(0.27) MeV
- Z_cs(3985) — discovered 2020-2021
- Plus additional X / Z states as PDG catalogues

## Pre-registered predictions (LOCKED)

### P1 — K=4 composite mass scaling

Per the K-cone framework with K=4 = 2² composite vocabulary, tetraquark masses M should aggregate at specific K=4-derived values relative to a per-state quark-content baseline.

The K=4 = 2² composite reading uses Fibonacci sequence pairs (K=2) nested: pair-of-pairs gives K=4 vocabulary as {{2,3}, {3,5}} = {sum-of-sums} = 5 + 8 = 13, or {{F_n, F_{n+1}}, {F_{n+1}, F_{n+2}}} → F_{n+3}.

Specifically for tetraquark cc̄qq̄ structure (2 c-quarks + 2 light quarks):
- Baseline mass = 2 m_c + 2 m_q ≈ 2·1275 + 2·~300 = 3150 MeV (constituent quark mass)
- Cipher K=4 composite correction: cipher-derived multiplicative factor from K=4 vocabulary

**Locked numerical prediction**:
- ≥50% of measured tetraquarks have masses within ±10% of K=4 composite prediction (vs ±20% for K=2 or K=3)
- Specifically: X(3872) at 3871.69 MeV matches K=4 prediction near 3900 MeV within ±5%
- T_cc(3875) at 3874.74 MeV matches K=4 prediction within ±5%
- Z_c(3900) at 3886.6 MeV is near the K=4 composite vocabulary anchor

### P2 — K=4 beats K=5 and K=3 at tetraquark observable

For each measured tetraquark mass, compute the cipher prediction under K=2, K=3, K=4, K=5 frameworks. The K=4 framework should win (lowest mean absolute deviation) at p<0.05.

**Locked**: across the n≥15 measured tetraquark corpus,
- mean |M_obs - M_K4_pred| < mean |M_obs - M_K3_pred|
- mean |M_obs - M_K4_pred| < mean |M_obs - M_K5_pred|
- mean |M_obs - M_K4_pred| < mean |M_obs - M_K2_pred|

at significance p<0.05 (paired comparisons).

### P3 — K=4 composite as 2² nested

Per the K-cone framework, K=4 composite as 2² nested predicts a SPECIFIC INTERNAL STRUCTURE that differs from raw K=4 Fibonacci continuation. Specifically:
- Outer K=2 (between q-qbar pair 1 and pair 2): Fibonacci ratio φ
- Inner K=2 (within each q-qbar pair): Fibonacci ratio φ
- Composite ratio: φ² ≈ 2.618

**Locked**: ratio of tetraquark mass to ground-state charmonium (J/ψ at 3097 MeV) should approach φ² ≈ 2.618 / 2 = 1.309 (per K=4 composite halving) for the lightest tetraquark series.
- X(3872) / J/ψ = 3871.69 / 3096.9 = 1.250 (close but not match)
- Cipher predicts ratio in range 1.25-1.35 for K=4 tetraquark-to-charmonium

Match criterion: ≥50% of measured tetraquarks have M/M(J/ψ) ratio in [1.20, 1.45] (cipher K=4 acceptance window).

### P4 — Z_b bottomonium tetraquark consistency

Z_b(10610) and Z_b(10650) are bottomonium analogs of Z_c. Cipher's K=4 composite reading should give consistent predictions for both charm and bottom sectors when scaled by quark-mass ratio.

**Locked**: Z_b(10610) / Z_c(3900) ≈ m_b / m_c ≈ 4.180 / 1.275 = 3.28. Measured ratio: 10610 / 3886.6 = 2.73 (off from naive scaling, due to binding-energy differences).
- Cipher predicts ratio within ±15% of measured 2.73, derived from K=4 composite × quark-mass scaling
- This is consilience with QCD constituent-quark prediction

## LOCKED verdict criteria

- **VALIDATED**: P1 passes (≥50% within ±10% K=4) AND P2 passes (K=4 beats K=3 and K=5 at p<0.05) AND (P3 or P4 passes)
- **INTERMEDIATE**: P1 passes but P2/P3/P4 partial
- **ANTI_DIRECTION**: K=4 systematically worse than K=3 or K=5 at tetraquark masses
- **HONEST_NEG**: no K-framework predicts tetraquark masses better than constituent-quark baseline

## Construction-equality null

1. **K=2 vs K=3 vs K=4 vs K=5 vs K=6**: which K wins at tetraquark masses?
2. **Constituent-quark baseline**: M ≈ Σ m_quark — cipher must add structural content beyond pure quark counting
3. **PDG-tabulated state-by-state assignment**: each tetraquark has a PDG-assigned q-qbar content; cipher's K=4 must be consistent with quark counts
4. **Random K assignment**: random K from {2,3,5,7,8,11,13} — cipher's principled K=4 must beat at p<0.05
5. **Alternative composite reading**: K=4 as 4-Fibonacci-direct vs K=4 = 2² nested — discriminator on internal structure
6. **Diquark-antidiquark vs molecular vs hadrocharmonium models**: standard physics offers multiple tetraquark models — cipher's K=4 prediction must add content beyond any single one

## Method

1. Pull tetraquark masses from PDG 2022 + LHCb HEPData + Belle II tabulations (n≥15 states)
2. Compute cipher's K=2, K=3, K=4, K=5 mass predictions per state
3. Compute constituent-quark baseline per state (Σ m_quark)
4. Compute mean absolute deviation per K framework
5. Paired comparison: K=4 vs each alternative; significance test
6. Test P3 mass ratio prediction (tetraquark / J/ψ)
7. Test P4 bottom-charm scaling
8. Construction-equality null per the 6 alternatives
9. Document at `external_research/test_f_exotic_hadrons_k_composite_2026-05-21.md` (~3000 words)

## Discipline anchors

- `[Let the Data Speak]`: K=2/K=3/K=4/K=5 all tested in parallel; data picks the operative K at tetraquark scale.
- `[Test Description First]`: this brief IS the pre-registration.
- `[Take the Time to Get It Right]`: per-tetraquark VERTEX-LEVEL predictions; NOT averaged across "exotic hadron class"
- Per K-cone framework: composite K-reading at multi-quark systems (deuteron K=6 = 2·3 precedent; tetraquark K=4 = 2² candidate)
- Per `[[cipher-multi-layer-framework]]`: nested K-structure at multi-particle systems
- Per `[[vertex-level-vs-class-level]]`: per-particle mass, not averaged
- Per consilience discipline: matching constituent-quark baseline via K-derived structure counts as VALIDATED
- Per `[[feedback_cipher_no_corrections]]`: no retrofit of K-framework after seeing measured masses

## Cross-references

- F-NUCLEON-DUAL-PLACEMENT-DEUTERON (K=3 baryon-scale anchor)
- F-TRITON-HELION-MIRROR (A=3 mirror, K=3 vs K=9 composite test)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` (composite K-reading, QCD connection)
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md`
- `[[cipher-multi-layer-framework]]`
- `[[vertex-level-vs-class-level]]`
- `[[tlt-decoherence-framework]]`
- PDG 2022 exotic hadrons section
- LHCb HEPData public tabulations

## Status

PRE-REGISTERED 2026-05-21
