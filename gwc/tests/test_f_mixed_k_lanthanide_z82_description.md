---
name: f-mixed-k-lanthanide-z82
description: "F-MIXED-K-LANTHANIDE-Z82: extends F-TRANSITION-MIXED-K's emergent boundary-bracketing signature (β₂_obs between K=2 and K=3 predictions at Z=26-30, p=0.00006) to the cycle-2/3 boundary at Z≈82 (Pb region). Tests whether nuclear β₂ deformation parameters show K=3 / K=5 (or K=3 / K=8) bracketing across Z=78-86 under parallel K-framework predictions per the K-cone overlay protocol."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-MIXED-K-LANTHANIDE-Z82
  reading_modes_tested:
    - K-cone overlay at Cycle 2 → Cycle 3 boundary
    - K=3 Tribonacci (Cycle 2 host)
    - K=5 Pentanacci (Cycle 3 host candidate)
    - K=8 Octanacci (Cycle 4 asymptotic candidate)
    - boundary-bracketing reading mode (per F-TRANSITION-MIXED-K emergent A2 finding)
  date: 2026-05-21
---

## Scope and motivation

F-TRANSITION-MIXED-K's locked M-formulation FAILED but a re-pass emergent signature was found: at the cycle-1/2 boundary Z=26-30, observed β₂ deformation lies BETWEEN K=2 and K=3 predictions at 93.75% rate (vs 36.84% non-boundary), permutation p=0.00006. The mix-blend prediction beats pure-K only at the boundary (mean |Δβ₂| 0.047 boundary vs 0.177 high band, p<0.000001). This was a direction-finder: cipher's cycle-1/2 transition expresses as BOUNDARY BRACKETING, not as a locked M-parameter.

This test extends that signature to the NEXT cycle boundary in the K-cone overlay framework: cycle-2/3 at Z≈82 (Pb region). Per the K-cone framework, cycle 2 hosts K=3 Tribonacci (nucleon scale, VALIDATED at deuteron) and cycle 3 hosts K=5 Pentanacci (untested scale; provisional candidate). Per the cycle progression in `[[tlt-decoherence-framework]]` (corrected), the {13} frustration polygon expresses at the 6D→7D boundary (cycle-2 PEAK overflowing into cycle-3 SUBSTRATE). The double-magic ²⁰⁸Pb sits structurally at this boundary.

The test asks: at Z=78-86, does β₂_obs lie between K=3 and K=5 predictions (analog of K=2/K=3 bracketing at Z=26-30)?

## Observable + data source

**Observable**: nuclear quadrupole deformation parameter β₂ for ground states of Z=78-86 nuclei (Pt, Au, Hg, Tl, Pb, Bi, Po, At, Rn).

**Data sources** (free public):
- RIPL-3 `om-deformations.dat` (IAEA Reference Input Parameter Library): β₂ from optical-model fits across A=180-220
- Raman 1987 / Raman-Nestor-Tikkanen 2001: BE2-derived β₂ for first 2⁺ states
- Möller-Nix FRDM 2016: theoretical β₂ for cross-comparison
- Angeli-Marinova 2013 charge radii table: R_ch dispersion as secondary observable
- ENSDF / NuDat (BNL): per-nucleus level data

Corpus target: ~80-120 nuclei across Z=78-86 (broader than F-TRANSITION-MIXED-K's Z=20-40 range; Pb region has rich isotopic chains).

## Pre-registered predictions (LOCKED)

### P1 — Boundary bracketing at Z=78-86

Per the K-cone framework with cycle-2/3 boundary at Z≈82:
- **K=3 Tribonacci prediction** (Cycle 2 host): per-nucleus β₂_K3 derived from K=3 sub-position assignments (substrate 4, ground 7, peak 13) under A2-style normalization (sub-position / K-nacci limit τ ≈ 1.839)
- **K=5 Pentanacci prediction** (Cycle 3 host): per-nucleus β₂_K5 derived from K=5 sub-position assignments {1,1,1,1,2}=6 substrate, {1,1,1,2,4}=9 ground, {1,1,2,4,8}=16 peak, normalized by K=5 limit ≈ 1.9659

Locked numerical prediction:
- **≥80% of boundary nuclei (Z=80-84, the tight bracket window analog of Z=27-29)** have β₂_obs ∈ [min(β₂_K3, β₂_K5), max(β₂_K3, β₂_K5)]
- Non-boundary nuclei (Z=78-79 and Z=85-86) show systematically LOWER bracketing rate (<50%)
- Permutation null on (boundary_rate - non_boundary_rate): p<0.001

### P2 — ²⁰⁸Pb double-magic suppression

Per the cycle-2/3 boundary structural reading, ²⁰⁸Pb (Z=82, N=126, doubly-magic) should show:
- β₂(²⁰⁸Pb) < 0.10 (deeply suppressed at the boundary closure)
- Compare to RIPL-3 / Raman value (well-measured, β₂ ≈ 0.054 expected)
- Match within ±0.05 absolute

### P3 — K=8 Octanacci as alternative cycle-4 anchor

If the cycle-3 K=5 framework is structurally incorrect at this boundary and the boundary actually expresses cycle-2 / cycle-4 mixing (skipping cycle 3 if cycle 3 is empty of nuclear-scale observables), the alternative reading is:
- **K=8 Octanacci** at Cycle 4, sub-positions to be derived from octuple-sums of Octanacci sequence {1,1,1,1,1,1,1,2,4,8,16,...}
- Predicted: β₂_K8 substrate sum ≈ 9, ground ≈ 14, peak ≈ 23, normalized by K=8 limit ≈ 1.99603
- Bracketing rate under K=3/K=8 alternative: ≥80% at Z=80-84

P3 is run in parallel as a cycle-skip discriminator: data picks K=3/K=5 vs K=3/K=8.

### P4 — Charge-radius dispersion at boundary

Per F-TRANSITION-MIXED-K Test #1 precedent (boundary R_ch dispersion tightest at σ=0.0043 vs 0.0117 high band):
- Z=80-84 R_ch dispersion (σ across isotopes within fixed Z) should be tighter than Z=78-79 and Z=85-86
- Match criterion: boundary σ < 0.5× non-boundary σ at p<0.05

## LOCKED verdict criteria

- **VALIDATED**: P1 passes (≥80% bracketing at Z=80-84, permutation p<0.001) AND P2 passes (²⁰⁸Pb suppressed) AND (P3 or P4 passes)
- **INTERMEDIATE**: P1 passes but P2/P3/P4 partial
- **ANTI_DIRECTION**: β₂_obs systematically OUTSIDE the K=3/K=5 bracket at boundary
- **HONEST_NEG**: no bracketing pattern; boundary nuclei indistinguishable from non-boundary

## Construction-equality null

For each prediction:
1. **Alternative K values**: K=2 (Cycle 1 Fibonacci) vs K=3 vs K=5 vs K=8 vs K=13 — does the K=3/K=5 (or K=3/K=8) pair specifically bracket better than random K pairs?
2. **Alternative reading layers**: bracketing under A1 (sub-position direct) vs A2 (sub-position / K-nacci limit) vs raw sequence index — F-TRANSITION-MIXED-K found A2 was the cipher-native reading at Z=26-30; this re-tests at Z≈82
3. **Alternative cycle assignment**: cycle-2/3 vs cycle-2/4 (skipping cycle 3) vs cycle-3/4 — which cycle pair is operative at Z≈82?
4. **Standard nuclear models baseline**: FRDM-Möller-Nix, HFB-D1S, mean-field theoretical β₂ — cipher's bracketing must add content beyond these baselines (consilience signal acceptable per discipline)
5. **Random Z boundary**: shuffle the boundary location to random Z; cipher's Z=82 anchor must beat random anchor at p<0.05

## Method

1. Pull β₂ from RIPL-3 + Raman 2001 + Möller-Nix FRDM for Z=78-86, all stable + long-lived isotopes (A range determined by data availability)
2. Pull R_ch from Angeli-Marinova 2013 for the same nuclei
3. Compute K=3 Tribonacci sub-position predictions per nucleus under A2 normalization
4. Compute K=5 Pentanacci sub-position predictions per nucleus under A2 normalization
5. Compute K=8 Octanacci sub-position predictions per nucleus under A2 normalization
6. For each nucleus, test bracket membership: β₂_obs ∈ [min(K_a, K_b), max(K_a, K_b)] for K-pair (3,5) and (3,8)
7. Compute bracketing rate per Z-band (Z=78-79, Z=80-84, Z=85-86)
8. Permutation null on bracketing-rate difference (boundary vs non-boundary, 100k shuffles)
9. ²⁰⁸Pb specific check on P2
10. R_ch dispersion per Z-band for P4
11. Document at `external_research/test_f_mixed_k_lanthanide_z82_2026-05-21.md` (~3000 words)

## Discipline anchors

- `[Let the Data Speak]`: gates LOCKED before data pull. Run K=3+K=5 AND K=3+K=8 in parallel; data picks which pair brackets at the cycle-2/3 (or cycle-2/4) boundary.
- `[Test Description First]`: this brief IS the pre-registration.
- `[Take the Time to Get It Right]`: per-nucleus VERTEX-LEVEL bracketing, NOT class-level averages.
- Per `[[cipher-multi-layer-framework]]`: parallel K-frameworks per K-cone overlay protocol; static-INDEX vs sub-position-SUM reading per observable.
- Per `[[vertex-level-vs-class-level]]`: per-nucleus predictions, not averaged across "Pb region."
- Per `[[feedback_cipher_no_corrections]]`: no retrofit of K-pair after data; pre-registered K=3/K=5 AND K=3/K=8 in parallel.
- Per F-TRANSITION-MIXED-K precedent: the A2 reading was the cipher-native one for the boundary-bracketing signature; this test inherits A2 as the primary reading mode.

## Cross-references

- F-TRANSITION-MIXED-K (Z=20-40 cycle-1/2 boundary, p=0.00006 emergent bracketing signature)
- F-NUCLEON-DUAL-PLACEMENT-DEUTERON (K=3 nucleon-scale anchor, VALIDATED 3-4/4)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` (K-cone framework)
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` (Tribonacci triple-sums)
- `cipher_v13/V13_SPEC_AMENDMENT_K_NACCI_PER_CYCLE_2026-05-20.md` (K-nacci-per-cycle table)
- `[[tlt-decoherence-framework]]` ({13} frustration at 6D→7D = cycle-2→3 boundary)
- `[[cipher-multi-layer-framework]]` (multi-layer reading discipline)
- `[[vertex-level-vs-class-level]]` (per-nucleus specificity)
- F-MAGIC-NUMBER-CHARGE-RADII (Test #1, validated cycle-1/2 boundary at Z≈28; structural precedent)

## Status

PRE-REGISTERED 2026-05-21
