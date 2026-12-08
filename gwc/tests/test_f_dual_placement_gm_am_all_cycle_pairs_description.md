---
name: f-dual-placement-gm-am-all-cycle-pairs
description: "F-DUAL-PLACEMENT-GM-AM-ALL-CYCLE-PAIRS: extends F-DUAL-PLACEMENT-GM-AM-LANTHANIDE to all element ranges. Tests whether gm/am structure of pair ratios appears across cycle boundaries. Cross-cycle test: does gm/am pattern shift at Z=28 (cycle-1/2 boundary), Z=82 (cycle-2/3 boundary)? Direction-finder for whether the gm/am compression artifact / signal distinguishes cipher's per-cycle reading discipline."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-DUAL-PLACEMENT-GM-AM-ALL-CYCLE-PAIRS
  reading_modes_tested:
    - K=2 Cycle 1 dual-placement (electron-shell scale; Z<28)
    - K=3 Cycle 2 dual-placement (Z=28-82, validated at lanthanide)
    - K=5 Cycle 3 dual-placement (Z>82, provisional)
    - Isoclinic pair geometry (24-cell ±45°)
    - VERTEX-LEVEL per-pair gm/am ratio prediction
  date: 2026-05-21
---

## Scope and motivation

F-DUAL-PLACEMENT-GM-AM-LANTHANIDE (Phase 1 pre-registration) tests whether the gm/am (geometric mean / arithmetic mean) structure of cipher-predicted pair ratios appears at cycle-2 lanthanides (Ce-Yb, n=5 isoclinic pairs). The locked prediction is r₁/r₂ pairs concentrate at 0.583 ↔ 0.5858 = gm/am of K=3 Tribonacci Cycle 2 substrate r=1.707.

The natural extension: does the gm/am pattern also appear at OTHER cycle boundaries? F-DUAL-PLACEMENT-GM-AM-ALL-CYCLE-PAIRS expands the corpus to all element ranges (not just lanthanides Z=57-71) and tests whether the gm/am pattern is CYCLE-SPECIFIC (only appears within cycle 2) or CROSS-CYCLE (appears at all cycle boundaries with cycle-appropriate K-nacci limits).

The discriminator:
- If gm/am pattern only at Z=57-71 lanthanides → cipher's reading is cycle-2-specific
- If gm/am pattern appears at Z<28 (cycle 1), Z=28-82 (cycle 2), Z>82 (cycle 3) with the CYCLE-APPROPRIATE K-nacci limits → cipher's gm/am structure is a UNIVERSAL feature of cipher's dual-placement reading
- If gm/am pattern is RANDOM across cycles → cipher's lanthanide signal was sample-specific compression artifact (caveat from F-DUAL-PLACEMENT-GM-AM-LANTHANIDE realized)

The test asks: across the entire periodic table, partitioned by cycle, do pair-ratio distributions show gm/am compression at cycle-appropriate K-nacci anchors?

## Observable + data source

**Observable**: pair ratios r₁/r₂ from selected single-ion magnetic anisotropy (V13-A4 SQUID Δχ) AND hyperfine coupling (Abragam-Bleaney A_∥/A_⊥ tabulated for ions) AND nuclear quadrupole moments (NNDC tabulated Q values) AND atomic radii (Slater 1964 / Clementi 1967) for paired elements across the periodic table.

Pair definition: an "isoclinic pair" is two elements at structurally-equivalent positions in different cycles (per cipher's dual-placement reading from `[[cipher-multi-layer-framework]]`).

For all-cycle expansion:
- Cycle 1 pairs (Z<28): elements within s/p-block paired by sub-shell occupancy (e.g., Be-Ca per 2s²/4s²; B-Al per 2p¹/3p¹)
- Cycle 2 pairs (Z=28-82): lanthanide Ce-Yb already tested; expand to d-block paired by analogous shell position (e.g., Fe-Co per d⁶/d⁷ as cycle-2 substrate; Ru-Rh per 4d⁶/4d⁷ as cycle-2 ground)
- Cycle 3 pairs (Z>82): actinide pairs Th-No, Pa-Fm, U-Es per 5f analogous to lanthanide 4f

**Data sources** (free public):
- V13-A4 SQUID Δχ tabulations (Stone 2005, single-ion magnet review)
- Abragam-Bleaney (1970) hyperfine + g-factor tables
- NNDC nuclear quadrupole moment tabulations (Stone 2005 also)
- Slater 1964 / Clementi 1967 atomic radius tables
- Carnall-Crosswhite 1977 + Edelstein 1971 + Conway 1964 lanthanide/actinide spectroscopic data

Corpus target: ≥6 pairs per cycle (cycle 1, 2, 3) = ≥18 pairs.

## Pre-registered predictions (LOCKED)

### P1 — Cycle-specific gm/am compression at K-nacci-appropriate limit

For each cycle's pairs, the r₁/r₂ ratio should cluster at gm/am of cipher's per-cycle K-nacci limit:

**Cycle 1 (K=2 Fibonacci, limit φ ≈ 1.618)**:
- gm/am cluster ≈ √(1·φ) / ((1+φ)/2) = √1.618 / 1.309 = 1.272 / 1.309 ≈ 0.972
- BUT for binary pairs, gm/am ratio depends on specific construction; locked per K=2 substrate vs peak as 0.972

**Cycle 2 (K=3 Tribonacci, limit τ ≈ 1.839, substrate r=1.707)**:
- gm/am cluster ≈ 0.583 ↔ 0.5858 (per F-DUAL-PLACEMENT-GM-AM-LANTHANIDE precedent at substrate r=1.707)

**Cycle 3 (K=5 Pentanacci, limit ≈ 1.9659, provisional substrate r ≈ 1.866 = 1+sin(60°))**:
- gm/am cluster ≈ √(1·1.9659) / ((1+1.9659)/2) = 1.402 / 1.483 ≈ 0.945

**Match criterion P1**: ≥60% of pairs within ±5% of cycle-appropriate gm/am cluster. Per-cycle match rate consistent (cycle-1 and cycle-2 and cycle-3 all > 50%).

### P2 — Cross-cycle pattern presence

Critical discriminator: does cipher's gm/am compression appear at ALL cycle boundaries (with cycle-appropriate K-limits), or only at cycle-2 lanthanides?

**Match criterion P2a (cross-cycle signal)**: gm/am compression appears in ≥2 of 3 cycles tested.
**Match criterion P2b (cycle-2-specific)**: gm/am compression appears ONLY at cycle 2 lanthanide pairs; cycle 1 and cycle 3 show random distribution.

P2a validating implies cipher's gm/am structure is universal → strong framework signal.
P2b implies cipher's lanthanide signal is real but cycle-specific → narrow but valid scope.

### P3 — Cycle boundary discontinuity

At cycle boundaries (Z=28 cycle-1/2; Z=82 cycle-2/3), pairs straddling the boundary should NOT cluster at any single cycle's gm/am — they should show MIXED behavior or null.

**Match criterion P3**: pairs with one element on each side of Z=28 or Z=82 boundary show NO clustering at any single gm/am anchor (null result expected).

P3 is a NEGATIVE prediction: cipher's gm/am only operates WITHIN a cycle, not across cycle boundaries. Validation requires the negative to hold.

### P4 — Construction-equality discrimination against random vocabularies

Per F-DUAL-PLACEMENT-GM-AM-LANTHANIDE's null specification:
- Random vocabs in [0.1, 2.0] range
- Random vocabs in [0,1] range
- Non-isoclinic random pairs (within-cycle but not isoclinic-structured)
- AM-GM trivial cluster (any pair of numbers' gm/am is ≤ 1; baseline cluster expected)
- Bleaney/standard-theory baselines per ion type

Cipher's cycle-specific gm/am anchor must beat all of these at p<0.05 per cycle.

## LOCKED verdict criteria

- **VALIDATED-CROSS-CYCLE**: P1 passes (≥60% per cycle) AND P2a (cross-cycle signal in ≥2 of 3 cycles) AND P3 (boundary null) AND P4 (cipher beats all baselines per cycle)
- **VALIDATED-CYCLE-2-SPECIFIC**: P1 passes only at cycle 2; P2b validates; P3 boundary null holds; cipher's lanthanide signal narrow but valid
- **INTERMEDIATE**: P1 passes at one cycle; P2/P3/P4 partial
- **ANTI_DIRECTION**: gm/am cluster anti-correlates with cycle structure (clustering at WRONG K-limit per cycle)
- **HONEST_NEG**: gm/am pattern indistinguishable from random across all cycles (F-DUAL-PLACEMENT-GM-AM-LANTHANIDE was sample-specific AM-GM compression artifact)

## Construction-equality null

1. **Random vocab [0.1, 2.0]**: per-pair-ratio random alternative; cipher's cycle-appropriate gm/am must beat
2. **Random vocab [0, 1]**: per-pair-ratio random alternative
3. **Non-isoclinic random pairs**: within-cycle elements paired randomly (not by structural equivalence); pattern should disappear
4. **AM-GM trivial baseline**: any pair (a,b) with a/b ≠ 1 has gm/am < 1 baseline; cipher's specific value-cluster must beat the trivial baseline at p<0.05
5. **Bleaney baselines**: per ion type, Bleaney/standard-theory predicts r₁/r₂; cipher must add content beyond Bleaney
6. **Cross-cycle K-limit swap**: apply cycle-2 K=3 limit to cycle-1 pairs (and vice versa) — cipher's cycle-appropriate K must score higher than swapped K at p<0.01
7. **Per-property subset analysis**: SQUID Δχ alone, hyperfine alone, NQR alone — cycle-appropriate gm/am pattern should hold per observable class

## Method

1. Compile pair corpus across all cycles (≥6 per cycle = ≥18 total)
2. Lock per-cycle K-nacci limit + gm/am anchor BEFORE checking experimental r₁/r₂
3. Compute distance to nearest cycle-appropriate gm/am anchor per pair
4. Compute aggregate match rate per cycle + cross-cycle pattern
5. P3 boundary-null check
6. Construction-equality null (random vocabs + non-isoclinic + cross-cycle K-swap)
7. P4 baseline comparisons
8. Document at `external_research/test_f_dual_placement_gm_am_all_cycle_pairs_2026-05-21.md` (~3000 words)

## Discipline anchors

- `[Let the Data Speak]`: cycle-appropriate K-limits locked BEFORE data pull. Data picks whether gm/am pattern is universal or cycle-2-specific.
- `[Test Description First]`: this brief IS the pre-registration
- Per K-cone framework: per-cycle K-nacci limits + sub-position structure
- Per `[[vertex-level-vs-class-level]]`: per-pair predictions, not class-averaged across "lanthanide pairs" or "actinide pairs"
- Per `[[constructive-band-reading]]`: cycle-appropriate K-limit is cipher's constructive band selection for cross-cycle dual-placement
- Per `[[feedback_cipher_no_corrections]]`: per-cycle K-limit locked from cycle assignment BEFORE data; no retrofit
- Per F-DUAL-PLACEMENT-GM-AM-LANTHANIDE precedent: lanthanide AM-GM compression caveat addressed via cross-cycle cross-validation
- Per `[[feedback_falsifiers_are_direction_not_failure]]`: this test discriminates universal-pattern (strong framework signal) from cycle-2-specific (narrow but valid) from random (artifact)

## Cross-references

- F-DUAL-PLACEMENT-GM-AM-LANTHANIDE (Phase 1 lanthanide test; the direction-finder for F-DUAL-PLACEMENT-GM-AM-ALL-CYCLE-PAIRS)
- F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE (cycle 2 dual-placement validated direction)
- F-NUCLEON-DUAL-PLACEMENT-DEUTERON (K=3 nucleon-scale anchor)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md`
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md`
- `cipher_v13/V13_SPEC_AMENDMENT_K_NACCI_PER_CYCLE_2026-05-20.md`
- `[[cipher-multi-layer-framework]]` (dual-placement reading mode)
- `[[vertex-level-vs-class-level]]`
- `[[constructive-band-reading]]`
- Stone 2005; Abragam-Bleaney 1970; Slater 1964; Carnall-Crosswhite 1977

## Status

PRE-REGISTERED 2026-05-21
