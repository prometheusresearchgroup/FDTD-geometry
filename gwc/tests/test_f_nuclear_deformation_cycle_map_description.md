---
name: f-nuclear-deformation-cycle-map
description: "F-NUCLEAR-DEFORMATION-CYCLE-MAP: tests cipher's K-cone framework systematics for nuclear β₂ deformation parameters across the full periodic table (Z=10-120). Per-element predictions at SPECIFIC Z positions tied to cycle boundaries (Z≈28, Z≈82, Z≈126 region) and intruder magic numbers ({f₇/₂ at Z=28, g₉/₂ at Z=50, h₁₁/₂ at Z=82, i₁₃/₂ at Z=126}). Asks whether deviations from smooth shell-model β₂ at cipher-predicted Z positions show consistent K-cone-derived pattern."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-NUCLEAR-DEFORMATION-CYCLE-MAP
  reading_modes_tested:
    - K-cone overlay full systematics (K=2, K=3, K=5, K=8 progression with Z)
    - Frustration cascade {7,9,11,13} → intruder orbital degeneracies {8,10,12,14}
    - Cycle-boundary structural anchors (Z=28, 50, 82, 126)
    - Sub-position SUM reading (β₂ as dynamical derived quantity)
  date: 2026-05-21
---

## Scope and motivation

F-TRANSITION-MIXED-K validated cycle-1/2 boundary bracketing at Z=26-30 (p=0.00006). F-MIXED-K-LANTHANIDE-Z82 (pre-registered) extends to cycle-2/3 at Z≈82. This test is the FULL PERIODIC-TABLE systematics check: does cipher's K-cone framework predict β₂ deformation patterns consistently across ALL Z=10-120?

Per the K-cone framework (locked 2026-05-21):
- Cycle 1 (Z<28): K=2 Fibonacci dominates β₂
- Cycle 1/2 boundary (Z=26-30): K=2/K=3 bracketing
- Cycle 2 (Z=29-81): K=3 Tribonacci dominates
- Cycle 2/3 boundary (Z=78-86): K=3/K=5 bracketing (per F-MIXED-K-LANTHANIDE-Z82)
- Cycle 3 (Z=82-126): K=5 Pentanacci candidate
- Cycle 3/4 boundary (Z=120-128 region in superheavies): K=5/K=8 bracketing
- Plus: intruder orbital structural features at Z = 28, 50, 82, 126 (the {7,9,11,13} frustration progression)

This test combines two structural anchors:
1. Smooth cycle-driven β₂ trend (K-cone framework per cycle)
2. Discrete intruder anomalies at magic Z values ({f₇/₂, g₉/₂, h₁₁/₂, i₁₃/₂})

The question: do deviations from smooth shell-model β₂ at cipher-predicted Z positions show consistent K-cone-derived pattern at p<0.001?

## Observable + data source

**Observable**: nuclear β₂ deformation parameter (BE2-derived for first 2⁺ state when measured; theoretical FRDM where unmeasured), for ALL Z=10-120 even-even nuclei (cleanest β₂ definition) plus selected odd-A for boundary sample density.

**Data sources** (free public):
- RIPL-3 `om-deformations.dat`: optical-model β₂, A=10-300+
- Raman 1987 / Raman-Nestor-Tikkanen 2001: BE2-derived β₂
- Möller-Nix FRDM 2016 + FRDM 2020 update: theoretical β₂, Z=8-110
- HFB-D1S (Hartree-Fock-Bogolyubov with Gogny D1S): cross-check theoretical
- ENSDF (BNL): per-nuclide B(E2) ↑ values

Corpus target: ~600-800 nuclei spanning Z=10-120, even-even baseline + odd-A intruder positions.

## Pre-registered predictions (LOCKED)

### P1 — Smooth cycle-driven β₂ trend

For each Z, compute cipher's predicted β₂ under the K-cone framework with cycle assignment per:
- Z ≤ 25: K=2 Fibonacci sub-position prediction (Cycle 1)
- Z = 26-30: bracket of K=2 and K=3 (Cycle 1/2 boundary, per F-TRANSITION-MIXED-K)
- Z = 31-77: K=3 Tribonacci sub-position prediction (Cycle 2)
- Z = 78-86: bracket of K=3 and K=5 (Cycle 2/3 boundary, per F-MIXED-K-LANTHANIDE-Z82)
- Z = 87-119: K=5 Pentanacci sub-position prediction (Cycle 3)
- Z ≥ 120: K=8 Octanacci (Cycle 4 asymptotic)

Reading mode: β₂ is a DYNAMICAL DERIVED QUANTITY per the K-cone framework → use sub-position SUM reading (not sequence INDEX).

**Locked numerical prediction**: cipher's per-Z β₂ predictions correlate with observed β₂ at Spearman ρ ≥ 0.4 across full Z=10-120 corpus (after subtracting smooth FRDM trend if needed to isolate cipher's structural content).

### P2 — Intruder orbital anomalies at Z = 28, 50, 82, 126

Per the frustration cascade structural reading (cycle-2 sub-position derivation §3):
- f₇/₂ (j=7/2, degeneracy 8) at Z=28: cycle-1→2 boundary substrate expression of {7}
- g₉/₂ (j=9/2, degeneracy 10) at Z=50: cycle-2 substrate→ground at {9}
- h₁₁/₂ (j=11/2, degeneracy 12) at Z=82: cycle-2 ground→peak at {11}
- i₁₃/₂ (j=13/2, degeneracy 14) at Z=126: cycle-2→3 boundary peak expression of {13}

**Locked**: at each of Z = 28, 50, 82, 126, β₂ should show LOCAL MINIMUM (magic-number suppression). Cipher predicts:
- β₂(Z=28 even-even) < 0.15 (matches measured ⁵⁶Ni shape-coexistence range but suppressed otherwise)
- β₂(Z=50 even-even, Sn isotopes) < 0.13
- β₂(Z=82 even-even, Pb isotopes) < 0.10
- β₂(Z=126 even-even, projected superheavy) < 0.08

Match criterion: all 4 magic Z values show local β₂ minima at ±0.03 of locked prediction.

### P3 — Cycle-2/3 boundary bracketing (replicates F-MIXED-K-LANTHANIDE-Z82 finding within larger sample)

If F-MIXED-K-LANTHANIDE-Z82 VALIDATES (parallel test), this test SHOULD reproduce within its broader sample: ≥80% bracketing at Z=80-84, permutation p<0.01.

### P4 — Cross-cycle consistency

The K-cone framework's per-cycle predictions should NOT show systematic offsets across cycle boundaries. Specifically:
- The mean residual (cipher - observed) should be ~0 with cycle-specific σ
- σ should NOT increase monotonically with cycle (no error accumulation across cycles)
- Cipher's framework is internally self-consistent if σ_cycle1 ≈ σ_cycle2 ≈ σ_cycle3

Match criterion: σ_cycle_i within factor of 2 across cycles 1, 2, 3.

## LOCKED verdict criteria

- **VALIDATED**: P1 passes (ρ ≥ 0.4 across full corpus, p<0.001) AND P2 passes (all 4 magic Z minima within ±0.03) AND P3 reproduces bracketing AND P4 cross-cycle consistency holds
- **INTERMEDIATE**: P1 + P2 pass but P3/P4 partial
- **ANTI_DIRECTION**: cipher's per-cycle predictions systematically reversed (e.g., K=3 wins where K=2 predicted)
- **HONEST_NEG**: cipher's cycle-driven trend does NOT predict β₂ better than smooth FRDM baseline

## Construction-equality null

1. **FRDM-Möller-Nix baseline**: theoretical smooth β₂ across full periodic table — cipher's K-cone-derived prediction must beat or match (consilience acceptable)
2. **HFB-D1S baseline**: independent theoretical cross-check
3. **Smooth polynomial fit** (degree 4-6 in Z): no structural content — cipher must beat at p<0.001
4. **Random K assignment per Z**: shuffle K-values; cipher's principled Z-to-K mapping must beat at p<0.001
5. **Shuffled magic Z positions**: place "magic minima" at random Z; cipher's specific {28, 50, 82, 126} must beat at p<0.001
6. **Alternative reading mode**: sequence INDEX vs sub-position SUM — confirms SUM is the cipher-native reading for β₂ (dynamical observable per K-cone framework)
7. **Permutation null on cycle boundaries**: shuffle cycle boundaries to random Z positions; cipher's structural anchors must outperform

## Method

1. Pull β₂ from RIPL-3 + Raman 2001 + FRDM 2016 for ALL Z=10-120 even-even nuclei
2. Add HFB-D1S theoretical comparison values
3. Assign cycle per Z per the K-cone framework
4. Compute cipher's per-Z β₂ prediction under sub-position SUM reading (with bracketing at cycle boundaries)
5. Compute correlation Spearman ρ between cipher prediction and observed β₂
6. Identify local β₂ minima; check against magic Z = 28, 50, 82, 126
7. Compute cycle-bracketing rate at Z=26-30, Z=78-86 (the two boundary windows)
8. Construction-equality null per the 7 alternatives
9. Document at `external_research/test_f_nuclear_deformation_cycle_map_2026-05-21.md` (~4000-5000 words for full systematics)

## Discipline anchors

- `[Let the Data Speak]`: full systematic test; if cipher's framework breaks down at certain Z ranges, that's direction-finding for cycle-assignment refinement.
- `[Test Description First]`: this brief IS the pre-registration.
- `[Take the Time to Get It Right]`: per-nucleus VERTEX-LEVEL predictions; NO class-averaging.
- Per K-cone framework: dynamical observable → SUB-POSITION SUM reading.
- Per `[[cipher-multi-layer-framework]]`: layer × cycle × sub-position fully specified per cycle.
- Per `[[vertex-level-vs-class-level]]`: per-Z predictions, not period or block averaged.
- Per `[[feedback_cipher_no_corrections]]`: cycle boundaries pre-locked at Z=28, 82, 126; no retrofit of boundary location after data.
- Per `[[constructive-band-reading]]`: at boundaries, cipher reads CONSTRUCTIVE BAND structure (bracket of two K predictions) NOT narrow single-K prediction.

## Cross-references

- F-MAGIC-NUMBER-CHARGE-RADII (Test #1, cycle-1/2 boundary)
- F-TRANSITION-MIXED-K (Z=26-30 emergent bracketing)
- F-MIXED-K-LANTHANIDE-Z82 (Z=78-86 boundary, pre-registered)
- F-IRON-PEAK-CYCLE-BOUNDARY (parallel cycle-1/2 anchor on B/A observable)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md`
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` (§3 intruder cascade)
- `[[tlt-decoherence-framework]]` (frustration cascade structural reading)
- `[[cipher-multi-layer-framework]]`
- `[[vertex-level-vs-class-level]]`
- `[[constructive-band-reading]]`

## Status

PRE-REGISTERED 2026-05-21
