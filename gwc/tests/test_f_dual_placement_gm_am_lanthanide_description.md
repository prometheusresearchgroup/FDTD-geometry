---
name: f-dual-placement-gm-am-lanthanide
description: "F-DUAL-PLACEMENT-GM-AM-LANTHANIDE: tests geometric-mean / arithmetic-mean structure of lanthanide HFS A pair ratios with gm/am as the pre-registered primary observable. Direction-finder from F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE: Ce-Yb gm/am = 0.583 matches cipher 4D vocabulary 0.5858 to 0.4% (4/5 lanthanide pairs within 5% of cipher vocab, but UNREGISTERED). This test pre-registers the gm/am observable explicitly, with the AM-GM compression caveat addressed via explicit null."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-DUAL-PLACEMENT-GM-AM-LANTHANIDE
  reading_modes_tested:
    - Dual-placement reading at lanthanide HFS A (24-cell isoclinic 4D substrate)
    - K=3 Tribonacci Cycle 2 SUBSTRATE vocabulary
    - gm/am ratio as constrained per-pair observable
    - Per-isoclinic-pair VERTEX-LEVEL specificity
  date: 2026-05-21
---

## Scope and motivation

F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE was INTERMEDIATE: cipher's locked 4D vocabulary {0.293, 0.586, 0.707, 0.854, 1.0, 1.414, 1.707, 2.0} matched 3/5 isoclinic pairs at the |A| ratio level, but a random 8-element vocabulary matched at the same 3/5 rate (p=0.22, FAIL adversarial null).

However, an UNREGISTERED direction-finder emerged in the re-pass: the geometric-mean / arithmetic-mean ratio gm/am = 2√(|A₁A₂|)/(|A₁|+|A₂|) for isoclinic mirror pairs hit cipher 4D vocabulary at 4/5 pairs within 5% — most strikingly Ce-Yb at gm/am = 0.583 vs cipher 0.5858 (0.4% off).

Per the [feedback_cipher_no_corrections] discipline, the gm/am direction-finder cannot be post-hoc promoted. F-DUAL-PLACEMENT-GM-AM-LANTHANIDE makes the gm/am observable an EXPLICIT PRE-REGISTRATION with construction-equality null addressing the AM-GM compression caveat.

The AM-GM compression caveat: gm/am ≤ 1 by AM-GM inequality, and gm/am → 1 as |A₁|/|A₂| → 1. For typical lanthanide consecutive-element |A| ratios of 1-5×, gm/am is naturally compressed near 0.85-1.0. The Ce-Yb pair at 0.586 is the outlier (largest spread). The cluster near 0.85 is partly structural. F-DUAL-PLACEMENT-GM-AM-LANTHANIDE addresses this with an explicit "neighbor-ion ratio ≈ 1" trivial-baseline null.

## Observable + data source

**Observable**: gm/am ratio = 2√(|A₁A₂|)/(|A₁|+|A₂|) for isoclinic mirror pairs of lanthanide trivalent ions in solid hosts (typically LaF₃, LaCl₃, single-crystal compounds).

**Pair definition** (isoclinic mirror): the 24-cell isoclinic geometry pairs ions such that each pair sits at ±45° in the cycle-2 substrate. For lanthanides (Z=58-71), the paired electronic configurations are:
- Ce³⁺ (4f¹) — Yb³⁺ (4f¹³): mirrors at ±45° from half-filled center
- Pr³⁺ (4f²) — Tm³⁺ (4f¹²)
- Nd³⁺ (4f³) — Er³⁺ (4f¹¹)
- Pm³⁺ (4f⁴) — Ho³⁺ (4f¹⁰)
- Sm³⁺ (4f⁵) — Dy³⁺ (4f⁹)

Plus actinide extension:
- Pa⁴⁺ (5f¹) — No³⁺ (5f¹³) — if data exists
- U³⁺ — Md³⁺ etc.

**Data sources** (free public):
- Stone 2005 "Table of Nuclear Magnetic Dipole and Electric Quadrupole Moments" — comprehensive HFS A values
- NIST ASD (Atomic Spectra Database): per-ion HFS A from optical spectroscopy
- Carnall-Crosswhite 1977: LaF₃-host HFS A for lanthanides
- Conway 1964: actinide HFS A (where measured)
- Edelstein 1971: actinide ground-state HFS

Target n=5 lanthanide pairs (well-measured) + 1-2 actinide pairs (if data available).

## Pre-registered prediction (LOCKED)

### P1 — gm/am cluster at K=3 Cycle 2 vocabulary

Per the K-cone framework, K=3 Tribonacci Cycle 2 SUBSTRATE vocabulary is derived from 24-cell isoclinic ±45° geometry:
- {0.293 (1-sin45°), 0.586 (1/(1+sin45°)), 0.707 (cos45°), 0.854 ((1+sin45°)/2), 1.0, 1.414 (√2), 1.707 (1+sin45°), 2.0}

**Locked numerical prediction**: across n=5 lanthanide pairs (and any actinide pair additions), gm/am ratios cluster at cipher's K=3 Cycle 2 SUBSTRATE vocabulary within ±5%.

Specifically:
- ≥3 of 5 lanthanide pairs match cipher vocab within ±5%
- The Ce-Yb pair (replicating F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE's 0.583 vs 0.5858) replicates within ±5% on fresh data pull
- Adversarial null discrimination: cipher's specific 8-element vocab must beat random 8-element vocab sampled from [0.1, 2.0] at p<0.01

### P2 — AM-GM compression caveat addressed

The structural compression issue means that for pairs with |A₁|/|A₂| close to 1, gm/am clusters near 0.85-1.0 trivially.

**Locked test**: compute the "neighbor-ion trivial baseline" — random pairs of lanthanide |A| values with NO isoclinic mirror structure (i.e., random Ce-Pr, Nd-Tb, Sm-Lu etc. non-isoclinic combinations) — and verify that:
- Random-pair gm/am DOES NOT cluster at cipher vocab at the same rate
- Specifically: random non-isoclinic pairs match cipher vocab at <40% rate; isoclinic mirror pairs at ≥60%
- Discrimination p<0.05

### P3 — Construction-equality null discrimination at p<0.01

Cipher's specific cycle-2 substrate vocabulary must beat random 8-element vocabularies:
- Random vocab from [0.1, 2.0]: cipher must score higher at ≥3/5 pairs at p<0.05
- Random vocab from [0, 1] (constrained to gm/am physical range): cipher must score higher at p<0.05
- Random equi-spaced 8-fraction set: cipher must score higher
- The CRITICAL null comparing cipher's specific 4D-substrate fractions against random equally-cardinality alternatives

### P4 — Bleaney g_J × ⟨r⁻³⟩_4f baseline

Standard physics predicts HFS A from Bleaney's formula. Compute Bleaney prediction per ion, then form Bleaney-predicted gm/am per pair. Cipher must:
- Beat Bleaney prediction at gm/am match rate, OR
- Add structural content (cipher's vocab matches measured gm/am better than Bleaney's prediction does)

## LOCKED verdict criteria

- **VALIDATED**: P1 passes (≥3/5 within ±5%) AND P2 passes (isoclinic > non-isoclinic discrimination) AND P3 passes (cipher beats random at p<0.05) AND P4 passes (cipher adds content beyond Bleaney)
- **INTERMEDIATE**: P1 passes; P2/P3/P4 partial
- **ANTI_DIRECTION**: gm/am scores LOWER than non-isoclinic random pairs
- **HONEST_NEG**: cipher's specific 4D-substrate vocab doesn't beat random vocabs at gm/am observable

## Construction-equality null

1. **Random 8-element vocabs from [0.1, 2.0]**: 100,000 trials; cipher's specific vocab must score in top 5% (p<0.05)
2. **Random 8-element vocabs from [0, 1]** (physically constrained to gm/am range): same null
3. **Non-isoclinic random lanthanide pair selections**: discriminates whether the isoclinic mirror structure carries content
4. **Bleaney g_J × ⟨r⁻³⟩_4f baseline**: cipher must add structural content beyond standard atomic physics
5. **Alternative K-cycle vocabulary**: K=2 Fibonacci vs K=3 Tribonacci vs K=5 Pentanacci vocabs — discriminates which K is operative at lanthanide gm/am
6. **AM-GM trivial structural prediction**: gm/am clusters near 0.85-1.0 trivially when ratios near 1; cipher must beat the "trivial cluster" baseline at the spread (e.g., Ce-Yb at 0.586)

## Method

1. Pull |A| values for lanthanide trivalent ions from Stone 2005 + NIST ASD + Carnall-Crosswhite 1977
2. Pull actinide |A| values from Edelstein 1971 + Conway 1964 (where data exists)
3. Form 5 lanthanide isoclinic mirror pairs (Ce-Yb, Pr-Tm, Nd-Er, Pm-Ho, Sm-Dy)
4. Form 1-2 actinide isoclinic mirror pairs (if data permits)
5. Compute gm/am per pair
6. Compute distance to nearest cipher 4D-substrate vocab fraction
7. Compute Bleaney-predicted gm/am per pair as baseline
8. Construction-equality null per the 6 alternatives
9. AM-GM compression caveat check (Component P2)
10. Document at `external_research/test_f_dual_placement_gm_am_lanthanide_2026-05-21.md` (~3000 words)

## Discipline anchors

- `[Let the Data Speak]`: gm/am pre-registered as primary observable BEFORE data; not promoted post-hoc. The Ce-Yb 0.583 ↔ 0.5858 match is the empirical anchor that motivated explicit pre-registration.
- `[Test Description First]`: this brief IS the pre-registration; null formulations specified in detail; AM-GM compression caveat explicitly addressed.
- `[Take the Time to Get It Right]`: per-pair VERTEX-LEVEL; isoclinic mirror structure tested vs non-isoclinic random pairs to discriminate structural content.
- Per `[[feedback_cipher_no_corrections]]`: F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE-V2's adversarial-null failure stands; this is a NEW pre-registration on a DIFFERENT observable (gm/am, not |A| pair ratio), NOT a retrofit of the prior verdict.
- Per K-cone framework: cycle 2 SUBSTRATE r = 1+sin(45°) = 1.707 emerges from 24-cell isoclinic ±45°; gm/am vocabulary derives from this geometry
- Per `[[cipher-multi-layer-framework]]`: dual-placement reading mode at 4D substrate, RATIO observable per Cycle 2 SUBSTRATE characterization
- Per `[[constructive-band-reading]]`: cipher reads constructive band structure; here at K=3 Cycle 2 SUBSTRATE 8-band vocabulary
- Per `[[vertex-level-vs-class-level]]`: per-pair specificity, NOT averaged across "lanthanides"

## Cross-references

- F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE (INTERMEDIATE; gm/am unregistered direction-finder)
- F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE-V2 (re-run; INTERMEDIATE; actinide extension decisive on Pu³⁺)
- F-FRUSTRATION-CASCADE-LANTHANIDE-ACTINIDE-BA (parallel test on cycle-boundary |B/A|)
- F-NUCLEON-DUAL-PLACEMENT-DEUTERON (K=3 nucleon-scale precedent)
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` (§4 RATIO observable identification; gm/am direction-finder rationale)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md`
- `cipher_v13/V13_SPEC_AMENDMENT_K_NACCI_PER_CYCLE_2026-05-20.md`
- `[[bicone-doubling-adjudicated-by-mossbauer]]` (electron-scale dual-placement precedent)
- `[[c-potential-dimensional-trajectory]]` (cycle structure)
- `[[cipher-multi-layer-framework]]`
- `[[constructive-band-reading]]`
- `[[vertex-level-vs-class-level]]`
- `[[feedback_cipher_no_corrections]]`
- Stone 2005; NIST ASD; Carnall-Crosswhite 1977; Edelstein 1971

## Status

PRE-REGISTERED 2026-05-21
