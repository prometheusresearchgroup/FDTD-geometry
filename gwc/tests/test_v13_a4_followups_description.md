---
name: v13-a4-followups
description: "V13-A4 follow-ups (combined): re-tests V13-A4 lanthanide moments with three direction-finders from F-LANTHANIDE-MOMENTS-K3 INTERMEDIATE: (1) Landé-coupled index round(2J_atomic) rather than nuclear-spin; (2) K=6 Hexanacci adversarial null; (3) actinide 5f extension. Combined as one test because all three follow-ups address the same V13-A4 corpus with parallel additional reading modes."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: V13-A4-FOLLOWUPS
  reading_modes_tested:
    - K=3 Tribonacci sequence INDEX (Landé-coupled J_atomic-based)
    - K=6 Hexanacci (adversarial null at composite 2·3 vocabulary)
    - K=3 Tribonacci PEAK 1/13 (per F-NQR-4 / F-NUCLEON-DUAL-PLACEMENT precedent)
    - VERTEX-LEVEL per-ion magnetic moment prediction
    - Cycle 3 extension to actinide 5f
  date: 2026-05-21
---

## Scope and motivation

F-LANTHANIDE-MOMENTS-K3 (run 2026-05-21 marathon) tested K=3 Tribonacci reading on lanthanide effective magnetic moments (μ_eff) from V13-A4 SQUID susceptibility data. Verdict: INTERMEDIATE — K=3 prediction beat K=2 at some specific ions (Sm³⁺, Eu³⁺) but did not pass aggregate threshold for full VALIDATED. Three follow-up direction-finders were surfaced:

1. **Landé index correction**: V13-A4's original index choice used a nuclear-spin proxy, not Landé-coupled total angular momentum J_atomic. Per the bicone-doubled angular-eigenmode reading (Mössbauer-anchored), J_atomic should be the correct index. Index = round(2J_atomic).
2. **K=6 Hexanacci adversarial null**: K=6 = 2·3 composite (per K-cone framework's composite vocabulary). If K=6 outperforms K=3 on the same corpus, the K=3 prediction was capturing only PART of the structural content; the composite reading is more complete.
3. **Actinide 5f extension**: lanthanide 4f is Cycle 2 K=3 by F-NUCLEON-DUAL-PLACEMENT-DEUTERON precedent; actinide 5f should be Cycle 3 K=5 per cycle progression. Extending V13-A4 to actinides tests cipher's cycle progression at the next K-nacci step.

V13-A4-FOLLOWUPS combines all three as one test because all address the same V13-A4 corpus with parallel additional reading modes. The combined test discriminates which (if any) of the three direction-finders is the cipher-native reading for f-block magnetic moments.

## Observable + data source

**Observable**: effective magnetic moment μ_eff (in units of μ_B Bohr magnetons) for trivalent lanthanide (Ln³⁺) and actinide (An³⁺) ions in diamagnetic host matrices, measured via SQUID susceptibility χ(T) → fit to Curie-Weiss → μ_eff = √(8 χT).

Specific anchors:
- Ce³⁺ to Yb³⁺ (lanthanide 4f¹ to 4f¹³)
- Pa⁴⁺ / U³⁺ / Np³⁺ / Pu³⁺ / Am³⁺ / Cm³⁺ to No³⁺ (actinide 5f¹ to 5f¹³)
- Diamagnetic hosts: LaCl₃, La₂Mg₃(NO₃)₁₂·24H₂O, ThO₂ analog matrices

**Data sources** (free public):
- Stone 2005 (single-ion magnet review with lanthanide tabulations)
- Carnall-Crosswhite 1977 (lanthanide spectroscopic data with moments)
- Edelstein 1971 (actinide tabulations)
- Conway 1964 (actinide review)
- Bleaney 1972 (Bleaney-Brown lanthanide hyperfine + moment compilation)
- Open-access supplementary materials of recent SQUID studies (Inorg. Chem., ChemRxiv)

Corpus target:
- Lanthanide: 13 Ln³⁺ ions (Ce-Yb, excluding non-magnetic Lu)
- Actinide: 8-10 An³⁺ ions where measured (limited by actinide availability)

## Pre-registered predictions (LOCKED)

### P1 — Landé-coupled index reading at K=3

For each Ln³⁺ / An³⁺ ion, locked index = round(2J_atomic) where J_atomic is the Russell-Saunders coupled total angular momentum (from L+S coupling per ground state term).

Cipher's μ_eff prediction at K=3 Tribonacci with Landé index reading:
- Pull T_index from K=3 sequence {1, 1, 2, 4, 7, 13, 24, 44, 81, ...} where index = round(2J)
- μ_eff_cipher = T_index × scale_factor (with scale_factor derived from g_J × √(J(J+1)) baseline)

Example: Pr³⁺ (4f², J=4, L=5, S=1): round(2·4) = 8 → T_8 = 81. With appropriate scale factor, T_8 should match measured μ_eff = 3.58 μ_B.

**Match criterion P1**: ≥7 of 13 lanthanide ions match cipher's K=3 Landé-index prediction within ±10%. The Landé-corrected index should outperform V13-A4's original nuclear-spin proxy by ≥20 percentage points.

### P2 — K=6 Hexanacci adversarial null

K=6 Hexanacci sequence {1, 1, 1, 1, 1, 1, 6, 11, 21, 41, 81, ...}. Composite K=6 = 2·3 captures both spin-pair K=2 AND tribonacci K=3 nested structure (per K-cone framework's composite vocabulary).

**Adversarial null criterion P2a**: if K=6 outperforms K=3 on the SAME corpus at the same Landé-coupled index reading, the composite reading is operative.
**Adversarial null criterion P2b**: K=6 does NOT outperform K=3 → K=3 Cycle 2 is the correct cycle assignment for 4f lanthanides.

Specifically: per-ion match rate at K=6 vs K=3. The framework expects K=3 to win (per F-NUCLEON-DUAL-PLACEMENT-DEUTERON's K=3 validation), so K=6 winning would be a structural surprise.

### P3 — Actinide 5f extension at K=5 Pentanacci

For An³⁺ 5f¹ to 5f¹³ ions, cipher predicts CYCLE PROGRESSION: 4f Cycle 2 K=3 → 5f Cycle 3 K=5.

K=5 Pentanacci sequence {1, 1, 1, 1, 1, 5, 9, 16, 29, 53, ...}. With Landé-coupled index round(2J_atomic), cipher's μ_eff prediction for actinides.

Example: U³⁺ (5f³, J=9/2): round(2·9/2) = 9 → S_9 = 53. With scale factor, S_9 should match measured μ_eff.

**Match criterion P3**: ≥5 of 8-10 actinide ions match K=5 Pentanacci prediction within ±15% (looser tolerance due to actinide data uncertainty).
**Cross-cycle discriminator**: K=5 at actinides outperforms K=3 at actinides by ≥15 percentage points (cycle progression validates).

### P4 — Construction-equality discrimination

Per Reading-Mode Domain Discipline, alternative reading modes considered:
- K=2 Fibonacci (Cycle 1 host, the V13-A4 original reading)
- K=3 Tribonacci with nuclear-spin index (V13-A4 original)
- K=3 Tribonacci with Landé J index (this test's P1)
- K=5 Pentanacci with Landé J index (this test's P3)
- K=6 Hexanacci composite (this test's P2)
- Standard Russell-Saunders + Landé g-factor + Hund's rules baseline (textbook prediction)

Cipher's best-K reading must beat random K-shuffles at p<0.05.

## LOCKED verdict criteria

- **VALIDATED-LANDE-CORRECTION**: P1 passes (≥7/13 within ±10%) AND P2b (K=6 does NOT outperform K=3) AND P3 passes (≥5/10 actinides at K=5) AND P4 (cipher beats RS+Landé baseline)
- **VALIDATED-COMPOSITE**: P1 passes AND P2a (K=6 outperforms K=3) AND P3 passes — cipher's reading is the composite K=6 = 2·3 at 4f, K=10 = 2·5 at 5f
- **VALIDATED-CYCLE-PROGRESSION**: P3 passes strongly (K=5 at actinides outperforms K=3 by ≥15pp) — cycle progression confirmed regardless of other predictions
- **INTERMEDIATE**: P1 OR P3 passes alone
- **ANTI_DIRECTION**: Landé-index correction WORSENS K=3 reading (V13-A4's original nuclear-spin proxy was correct, not Landé J)
- **HONEST_NEG**: none of the three follow-ups improves on V13-A4 baseline

## Construction-equality null

1. **V13-A4 baseline replication**: replicate V13-A4's original nuclear-spin index reading on the same corpus; cipher's Landé-corrected version must beat (P1)
2. **K=6 vs K=3 head-to-head**: per-ion match rate; permutation null (100k shuffles) on the index assignment
3. **K=5 vs K=3 head-to-head at actinides**: per-ion match rate; permutation null
4. **Random K**: K ∈ {2, 3, 4, 5, 6, 7, 8} — cipher's specific K-per-cycle must beat random K
5. **Standard RS + Landé + Hund baseline**: textbook ion-by-ion μ_eff prediction (Carnall-Crosswhite curves); cipher must add content beyond textbook (consilience acceptable per discipline)
6. **Per-J-value subset**: within-J subset (all ions with J=4, J=9/2, etc.); cipher's prediction should hold within fixed J
7. **Cross-cycle K-swap**: apply K=5 to lanthanides and K=3 to actinides (wrong assignment); cipher's correct assignment should beat by ≥10pp

## Method

1. Compile lanthanide + actinide μ_eff corpus from Stone 2005 + Carnall-Crosswhite + Edelstein + Conway (n=13 Ln + 8-10 An)
2. Lock Landé J_atomic per ion from ground-state Russell-Saunders term BEFORE checking experimental μ_eff
3. Compute K=3 Tribonacci Landé-index prediction per Ln³⁺
4. Compute K=5 Pentanacci Landé-index prediction per An³⁺
5. Compute K=6 Hexanacci composite prediction per Ln³⁺ (adversarial null)
6. Score P1 + P2 + P3 + P4
7. Construction-equality null (100k permutation shuffles)
8. Document at `external_research/test_v13_a4_followups_2026-05-21.md` (~3500 words; three direction-finders combined)

## Discipline anchors

- `[Let the Data Speak]`: all three follow-ups locked BEFORE data re-pull. K=3 vs K=6 adversarial null is critical; we don't know a priori which wins.
- `[Test Description First]`: this brief IS the pre-registration with explicit Landé-index rule + K-per-cycle table
- Per K-cone framework: cycle progression with Z-band → K-per-cycle locked from cycle assignment (4f at Cycle 2 K=3; 5f at Cycle 3 K=5)
- Per `[[vertex-level-vs-class-level]]`: per-ion predictions, not class-averaged across "lanthanides" or "actinides"
- Per Reading-Mode Domain Discipline: Landé-coupled J_atomic is the cipher-native index for angular-eigenmode reading at f-block (re-pass on V13-A4 INTERMEDIATE direction-finder)
- Per `[[feedback_cipher_no_corrections]]`: index assignment locked from Russell-Saunders coupling BEFORE data; no retrofit
- Per Bicone-doubling structural lock (Mössbauer-anchored 2026-05-20): canonical_pts(occupancy/2) = angular-eigenmode at Landé J_atomic, not raw electron count

## Cross-references

- V13-A4 (lanthanide moments INTERMEDIATE; original direction-finder)
- F-LANTHANIDE-MOMENTS-K3 (the INTERMEDIATE re-test that surfaced the three follow-ups)
- F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE (cycle 2 dual-placement; cross-validation anchor)
- F-NUCLEON-DUAL-PLACEMENT-DEUTERON (K=3 nucleon-scale validation)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md`
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md`
- `cipher_v13/V13_SPEC_AMENDMENT_K_NACCI_PER_CYCLE_2026-05-20.md`
- `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md`
- `[[cipher-multi-layer-framework]]`
- `[[vertex-level-vs-class-level]]`
- `[[bicone-doubling-adjudicated-by-mossbauer]]` (canonical_pts(occupancy/2) = Landé-coupled angular reading)
- Stone 2005; Carnall-Crosswhite 1977; Edelstein 1971; Conway 1964; Bleaney 1972

## Status

PRE-REGISTERED 2026-05-21
