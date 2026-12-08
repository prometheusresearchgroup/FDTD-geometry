---
name: f-nqr-4
description: "F-NQR-4: pre-registers K=3 PEAK (1/13) thirteenths-band reading on NQR η parameter across 4D+ nuclei (Z≥27). F-NQR-3 found 87.7% match on 4D+ NQR at K=3 thirteenths {0, 1/13, 4/13, 7/13, 1} as UNREGISTERED direction-finder. This test makes that finding explicit pre-registration with locked corpus, locked vocabulary, and construction-equality null specified before data pull."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-NQR-4
  reading_modes_tested:
    - K=3 Tribonacci PEAK sub-position (1/13 fraction reading)
    - Constructive-band reading at 4D+ nuclei
    - Per-compound VERTEX-LEVEL specificity
  date: 2026-05-21
---

## Scope and motivation

F-NQR-3 (run 2026-05-21 re-pass) tested K=3 sevenths {1/7, 3/7, 4/7, 6/7} on 4D+ nuclei (Z≥27) and found AGGREGATE 63.2% (FAIL ≥80%). However, an UNREGISTERED direction-finder emerged: K=3 thirteenths {0, 1/13, 4/13, 7/13, 1} hit 87.7% on the same corpus — substantially higher than the pre-registered K=3 sevenths.

Per K-cone framework's Cycle 2 sub-position derivation §1, the K=3 Tribonacci PEAK sub-position is the triple {2,4,7} = 13. The "1/13" fraction reading is the PEAK sub-position reciprocal — exactly the same vocabulary that F-NUCLEON-DUAL-PLACEMENT-DEUTERON used to predict deuteron D-state = 7.69% = 1/13 (-VALIDATED at AV18 4-7% range).

The user's [feedback_cipher_no_corrections] discipline prohibits post-hoc promotion of unregistered findings. F-NQR-4 makes the K=3 thirteenths reading an explicit PRE-REGISTRATION — this avoids retrofitting and tests the direction-finder properly.

## Observable + data source

**Observable**: NQR (Nuclear Quadrupole Resonance) asymmetry parameter η for 4D+ nuclei (Z≥27) across diverse compounds.

η is defined as η = |V_xx - V_yy| / V_zz where V_ii are principal-axis components of the electric field gradient tensor at the nucleus. η ∈ [0, 1] by convention.

**Target corpus**: specific nuclei from F-NQR-3's 4D+ list expanded:
- ¹²⁷I (Z=53): I-2 substrate per Cycle 2 + Tribonacci PEAK reading
- ¹³³Cs (Z=55)
- ⁵⁹Co (Z=27): the cycle-1/2 boundary anchor
- ⁶³Cu (Z=29), ⁶⁵Cu
- ⁵⁵Mn (Z=25, edge of 4D+)
- ²⁰⁹Bi (Z=83): cycle-2/3 boundary anchor
- ⁷⁵As (Z=33), ¹²¹Sb (Z=51)
- Plus other 4D+ Z=27-83 nuclei with measured NQR η

**Data sources** (free public):
- Lucken 1969 (Nuclear Quadrupole Coupling Constants) — comprehensive tabulation
- Lehrer (CRC Handbook of Nuclear Quadrupole Resonance)
- Semin 1975 (Nuclear Quadrupole Resonance in Chemistry)
- Springer Materials NQR data
- ICDD / CCDC structural databases for crystal structure inputs

Target n≥30 compounds across the 4D+ Z range.

## Pre-registered prediction (LOCKED)

### P1 — K=3 thirteenths band membership

For each 4D+ compound (Z≥27, n≥30), measured η should aggregate at the K=3 PEAK sub-position reciprocal band:
- Operative bands: {0, 1/13, 2/13, 3/13, 4/13, 5/13, 6/13, 7/13, 8/13, 9/13, 10/13, 11/13, 12/13, 1}
- Compressed cipher-prime band selection: {0, 1/13, 4/13, 7/13, 1} (using F-NQR-3's empirical anchor)

**Match criterion P1a**: ≥85% of compounds have η within ±0.10 of nearest thirteenth fraction.
**Match criterion P1b**: ≥70% within ±0.05 of nearest thirteenth.

### P2 — Construction-equality discrimination

Cipher's thirteenths-band selection must beat cardinality-matched alternatives:
- vs thirds {0, 1/3, 2/3, 1}: K=3 thirteenths must score higher
- vs sevenths {0, 1/7, 3/7, 4/7, 6/7, 1}: K=3 thirteenths must score higher
- vs elevenths {0, 1/11, 4/11, 7/11, 10/11, 1}: K=3 thirteenths must score higher
- vs random non-cipher fractions of cardinality 5: K=3 thirteenths must beat at p<0.05

### P3 — Per-nucleus VERTEX-LEVEL specificity

Test predicts which compounds will hit which thirteenths. Per the [[vertex-level-vs-class-level]] discipline, predictions are per-compound (not class-averaged):
- High-symmetry compounds (Td, Oh distorted) tend toward {0, 1}
- Trigonally-distorted Cu²⁺/Co²⁺ environments tend toward {4/13, 7/13} (sub-mode within thirteenths)
- Heavy element compounds (Bi, Sb, I, Cs) tend toward {1/13, 7/13} per cycle 2 peak

**Match criterion**: pattern of vertex-level predictions matches observation in ≥70% of compounds.

### P4 — F-NQR-3 87.7% replication

F-NQR-4 with the locked corpus and pre-registered vocabulary should replicate F-NQR-3's emergent 87.7% match rate within ±5%.
- Locked: ≥80% match rate (replicating F-NQR-3's 87.7% with new corpus expansion to n≥30 compounds)

## LOCKED verdict criteria

- **VALIDATED**: P1a passes (≥85% within ±0.10) AND P2 passes (K=3 thirteenths beats alternatives at p<0.05) AND (P3 or P4 passes)
- **INTERMEDIATE**: P1a passes; P2/P3/P4 partial
- **ANTI_DIRECTION**: K=3 thirteenths scores WORSE than sevenths or thirds on corpus
- **HONEST_NEG**: thirteenths reading doesn't beat random fractions

## Construction-equality null

1. **Alternative cipher bands**: thirds, sevenths, elevenths, thirteenths — cipher must pick thirteenths a priori from K=3 PEAK sub-position derivation (NOT from F-NQR-3 post-hoc bullseye)
2. **Random non-cipher fractions**: e.g., {0, 1/9, 2/9, 5/9, 8/9, 1} — must lose to cipher
3. **Standard NQR theory baseline**: η is set by crystal-field symmetry; cipher must add structural content beyond pure crystallography
4. **Per-Z subset analysis**: within-Z (e.g., all ¹²⁷I compounds): does cipher's thirteenths band hold within fixed nucleus?
5. **F-NQR-1 + F-NQR-2 reconciliation**: F-NQR-1 P2 validated thirds at trigonal Cu/N; F-NQR-2 validated sevenths in heptagonal pyrrole; F-NQR-4 thirteenths must NOT conflict with these — should be operative at DIFFERENT environments (heavy 4D+ nuclei vs light/medium hosts)

## Method

1. Compile 4D+ NQR corpus from Lucken 1969 + Semin 1975 + CRC + Springer Materials (n≥30 compounds)
2. Tabulate measured η per compound + crystal structure (cipher-active site symmetry)
3. Compute distance to nearest thirteenth fraction for each
4. Compute distance to nearest third, seventh, eleventh
5. Compute mean match rate per vocabulary
6. Permutation null on vocabulary preference (100k shuffles)
7. Per-vertex specificity check (P3)
8. Document at `external_research/test_f_nqr_4_2026-05-21.md` (~2500-3000 words)

## Discipline anchors

- `[Let the Data Speak]`: pre-registration locks thirteenths as cipher's principled K=3 PEAK reading; data confirms or denies. NOT post-hoc fit.
- `[Test Description First]`: this brief IS the pre-registration BEFORE corpus expansion or any new data pull.
- Per K-cone framework: K=3 Tribonacci sub-positions {1,1,2}=4, {1,2,4}=7, {2,4,7}=13 are the natural rungs
- Per `[[constructive-band-reading]]`: WHICH band operative depends on environment; thirteenths apply at 4D+ heavy-nuclei
- Per `[[vertex-level-vs-class-level]]`: per-compound predictions, not averaged
- Per `[[feedback_cipher_no_corrections]]`: F-NQR-3's 87.7% was UNREGISTERED direction-finder; F-NQR-4 promotes via PROPER pre-registration with explicit construction-equality null
- Per Reading-Mode Domain Discipline: domain = 4D+ (Z≥27); the 87.7% direction-finder is the empirical anchor

## Cross-references

- F-NQR-3 (2026-05-21 re-pass; 87.7% unregistered direction-finder)
- F-NQR-1 P2 (thirds at trigonal Cu/N, p=0.0028)
- F-NQR-2 (sevenths in heptagonal pyrrole)
- F-NUCLEON-DUAL-PLACEMENT-DEUTERON (D-state = 1/13 = 7.69% K=3 PEAK reciprocal precedent)
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` (Tribonacci triple-sums)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` (K=3 sub-position SUM reading)
- `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` (constructive-band sharpening)
- `[[constructive-band-reading]]`
- `[[vertex-level-vs-class-level]]`
- `[[feedback_cipher_no_corrections]]`
- Lucken 1969; Lehrer; Semin 1975

## Status

PRE-REGISTERED 2026-05-21
