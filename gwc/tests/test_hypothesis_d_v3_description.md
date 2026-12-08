---
name: hypothesis-d-v3
description: "HYPOTHESIS-D-V3: Phase-2 re-pass of Hypothesis-D (doubly-magic charge-radius reading) under the corrected configuration identified by the 2026-05-21 compass audit (batch 7, Test 10). The original V1 (pairwise ratios) and V2 (K-cycle-aware pairwise ratios) both used PAIRWISE SPATIAL RATIOS, which pool two cycle-anchor scales and null-failed. V3 re-derives the observable cipher-natively as an INTEGRATED-NUCLEUS SINGLE-VALUE scalar per the catalog (no pairing): the per-nucleus self-referenced charge-radius scalar R_ch/(r_0 A^(1/3)) read against the cycle-resolved K-nacci INDEX vocabulary at the whole-nucleus cycle assignment. NEW test, NEW locked pre-reg. Original Hypothesis-D locked verdict (INTERMEDIATE / null-fail) STANDS unmodified."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: HYPOTHESIS-D-V3
  parent_test: HYPOTHESIS-D doubly-magic pairwise (locked INTERMEDIATE; verdict NOT modified); HYPOTHESIS-D-V2 K-cycle-aware pairwise (locked INTERMEDIATE; verdict NOT modified)
  reading_modes_tested:
    - "#7 dimensional-trajectory (whole-nucleus cycle assignment)"
    - "#15 K-nacci-per-cycle sub-position (INDEX reading at the integrated nucleus)"
    - "#13 cycle-1/2 structural split (whole-nucleus cycle identification)"
  date: 2026-05-21
---

## Scope and motivation

This is a Phase-2 re-pass, NOT a re-litigation. The original HYPOTHESIS-D test
(`test_hypothesis_d_doubly_magic_pairwise_2026-05-20.md`) returned a locked verdict of
INTERMEDIATE (7/15 pairwise ratios within ±5% of K-nacci vocabulary, but all four
construction-equality nulls failed, z = +0.21 to +0.99). The K-cycle-aware re-run
(HYPOTHESIS-D-V2, in `test_rerun_photonuc_v13c2_hypod_2026-05-21.md`) also returned
INTERMEDIATE (6/15, segregation made it worse). Both verdicts STAND; they are not modified.

The 2026-05-21 compass audit (`compass_audit_batch7_2026-05-21.md`, Test 10 row + detail
paragraph) found the corrected configuration: **both prior framings used PAIRWISE SPATIAL
RATIOS, which the audit diagnoses as the wrong observable** — "pairwise spatial ratios mix
two cycle-anchor scales." The audit's corrected config (verbatim):

> "the right observable is an **integrated-nucleus single-value property** (total mass,
> total spin, total magnetic moment) read at the whole-nucleus cycle assignment."

V3 re-derives the observable cipher-natively from the catalog and locks the prediction
BEFORE re-reading data. The data is already public (Angeli & Marinova 2013) and was pulled
for the original test; this re-pass re-reads the SAME corpus under the corrected
single-value configuration. No new data pull.

## Determining the integrated-nucleus single-value observable cipher-natively

The audit named three candidate single-value properties (total mass, total spin, total
magnetic moment). Two are eliminated by the physics of the test set:

- **Total spin J**: every one of the 6 doubly-magic nuclei (He-4, O-16, Ca-40, Ca-48,
  Sn-132, Pb-208) has ground-state J^π = 0^+ (all nucleon shells closed, fully spin-paired).
  J = 0 for all 6 → zero variance → not a usable per-nucleus observable.
- **Total magnetic moment μ**: J = 0 ⟹ μ = 0 for all 6 doubly-magic nuclei. Zero variance
  → not usable.
- **Total mass M**: M ≈ A·m_u to better than 1% for all nuclei (binding energy is a
  ~0.8% correction); M as a raw scalar is just A, carries no cipher-distinct content
  beyond the integer A which is already a magic-sum.

The audit's three named candidates are all degenerate or trivial for doubly-magic nuclei.
The remaining genuine per-nucleus single-value scalar is the **charge radius itself**,
read NOT as a pairwise ratio (the falsified V1/V2 observable) but as a **per-nucleus
self-referenced dimensionless scalar**. This is cipher-native for two reasons:

1. **It is single-value (one number per nucleus), not pairwise.** It does not pool two
   nuclei from two different cycles — the exact defect the audit flagged.
2. **The self-reference is intra-nucleus.** The cipher-native dimensionless scalar is
   `s = R_ch / (r_0 · A^(1/3))`, the charge radius divided by the uniform-sphere
   scaling baseline. This is the SAME observable Test #11 (magic-number charge radii
   cycle-aware, VALIDATED 2/3) used — `R/(1.2·A^(1/3))` — which the catalog (A1 anchor
   #4, F-lock #9) lists as a validated cycle-boundary anchor. Test #11 read the
   cycle-1/2 SPLIT in `s`; Hypothesis-D-V3 reads the per-nucleus VALUE of `s` against
   the K-nacci INDEX vocabulary at the whole-nucleus cycle assignment — a different,
   complementary claim on the same established single-value observable.

**The integrated-nucleus single-value observable (LOCKED): `s_i = R_ch,i / (r_0 · A_i^(1/3))`**
with `r_0 = 1.2 fm` (the standard textbook constant, identical to Test #11; NOT fitted).

## Cipher-native prediction — what `s` should equal at the integrated nucleus

Per catalog E.1 (static INDEX rule): "Direct K-nacci sequence element at index n …
Static-pair magnitudes (binding energy, mass)." The charge radius is a static magnitude
observable, so the INDEX rule (E.1), not the dynamical SUB-POSITION SUM (E.2), governs.

Per catalog A3 + C1.3, the whole-nucleus cycle assignment is set by Z relative to the
cycle boundaries (Z = 8 cycle-1 magic; Z = 28 cycle-1/2 boundary substrate; Z = 82
cycle-2/3 boundary). The integrated-nucleus reading assigns each doubly-magic nucleus to
ONE cycle and reads `s` against THAT cycle's K-nacci limit ratio:

| Nucleus | Z | Whole-nucleus cycle (C1.3) | Cycle K-nacci | K-nacci limit r |
|---|---|---|---|---|
| He-4   |  2 | Cycle 1 (Z ≤ 8 cycle-1 magic) | K=2 Fibonacci | φ = 1.6180 |
| O-16   |  8 | Cycle 1 (Z = 8 cycle-1 magic) | K=2 Fibonacci | φ = 1.6180 |
| Ca-40  | 20 | Cycle 1 (Z = 20 cycle-1 magic) | K=2 Fibonacci | φ = 1.6180 |
| Ca-48  | 20 | Cycle 1 (Z = 20 cycle-1 magic) | K=2 Fibonacci | φ = 1.6180 |
| Sn-132 | 50 | Cycle 2 (Z = 50 cycle-2 magic) | K=3 Tribonacci | τ = 1.8393 |
| Pb-208 | 82 | Cycle 2 (Z = 82 cycle-2/3 boundary) | K=3 Tribonacci | τ = 1.8393 |

This whole-nucleus cycle assignment follows the catalog's nuclear magic-number cycle
partition (catalog G.6: "nuclear magic-numbers Cycle 1 = peak (2,8,20), Cycle 2 =
substrate via intruder cascade (28, 50, 82, 126)"). Z ∈ {2,8,20} → Cycle 1; Z ∈ {50,82}
→ Cycle 2. This partition was LOCKED in the catalog before this test.

**The single-value cipher prediction (LOCKED):** the integrated-nucleus self-referenced
scalar `s` is a UNIFORM-CONSTANT cipher target — a uniform charge sphere has `s = 1` by
construction; cipher's claim is that the integrated DOUBLY-MAGIC nucleus, being a
closed-shell standing-wave geometry, sits at a cycle-specific K-nacci value, NOT at the
trivial uniform `s = 1`. Specifically, per the K-nacci INDEX rule (E.1) the integrated
nucleus expresses the cycle's K-nacci HALF-LIMIT (the waist scaling from
`[[project_nucleus_rotation_hypothesis]]`: waist radius = R/2, so the integrated-nucleus
self-referenced scalar is predicted at r/2):

- **Cycle-1 nuclei (He-4, O-16, Ca-40, Ca-48):** predicted `s = φ/2 = 0.8090`
- **Cycle-2 nuclei (Sn-132, Pb-208):** predicted `s = τ/2 = 0.9197`

These two values are LOCKED. They are derived from the cycle K-nacci limits (φ, τ) by
the half-limit waist rule, NOT fitted. φ/2 and τ/2 were the exact cipher candidates checked
(and found non-matching) in the F-MUONIC-CENTRAL-ABSENCE density-ratio test — that test
read a DIFFERENT observable (ρ_center/ρ_peak); here they are applied to the self-referenced
charge-radius scalar `s`.

## Pre-registered predictions (LOCKED)

### P1 — Cycle-1 doubly-magic nuclei sit at φ/2

**P1 (LOCKED):** for He-4, O-16, Ca-40, Ca-48 the scalar `s = R_ch/(1.2·A^(1/3))` is
within ±5% relative of φ/2 = 0.8090. PASS if ≥ 3 of 4 within tolerance.

### P2 — Cycle-2 doubly-magic nuclei sit at τ/2

**P2 (LOCKED):** for Sn-132, Pb-208 the scalar `s` is within ±5% relative of
τ/2 = 0.9197. PASS if 2 of 2 within tolerance.

### P3 — Cycle assignment discriminates (the integrated-nucleus claim)

**P3 (LOCKED):** the cycle-1 mean `s` is closer to φ/2 than to τ/2, AND the cycle-2
mean `s` is closer to τ/2 than to φ/2 (the whole-nucleus cycle assignment carries
predictive content — cycle-1 and cycle-2 nuclei are separated in `s`).

### P4 — Construction-equality null

**P4 (LOCKED):** the cipher 2-value target set {φ/2, τ/2} assigned BY CYCLE must beat
random 2-value target sets (drawn uniform in the observed `s` range) assigned by the
same cycle partition, at p < 0.05 over 100,000 Monte-Carlo trials. The metric is the
summed absolute relative deviation of all 6 nuclei from their cycle-assigned target.

## LOCKED verdict criteria

- **VALIDATED:** P1 PASS AND P2 PASS AND P3 PASS AND P4 PASS (p < 0.05).
- **INTERMEDIATE:** P1 + P2 + P3 PASS but P4 fails (p ≥ 0.05) — the single-value
  reading is directionally right but not distinguishable from random under the null.
- **HONEST_NEG:** P1 or P2 fails — the integrated-nucleus single-value reading does
  not validate; Hypothesis D is a genuine framework boundary at this observable too.
- **ANTI_DIRECTION:** P3 fails — the cycle assignment carries NO predictive content
  (cycle-1 and cycle-2 nuclei are not separated in `s`, or are separated the wrong way).

## Construction-equality nulls

- **N1 — random cycle-target null (= P4):** cipher {φ/2, τ/2} vs random 2-value sets,
  100k trials.
- **N2 — uniform-sphere null:** is `s` simply ≈ 1 for all 6 (trivial uniform sphere,
  no cipher content)? If observed `s` ≈ 1 ±5%, the cipher half-limit prediction is
  falsified by the trivial baseline. Reported explicitly.
- **N3 — single-target vs cycle-split:** does a SINGLE target (one value for all 6)
  fit as well as the cycle-split {φ/2, τ/2}? If yes, the "integrated-nucleus cycle
  assignment" adds nothing (P3 is then vacuous). The cycle-split must beat the best
  single target on summed |deviation|.
- **N4 — INDEX vs SUB-POSITION-SUM:** confirm E.1 INDEX (half-limit r/2) is the
  operative rule, not E.2 SUM; the SUM reading is checked and must not beat INDEX.

## Method

1. Re-read the 6 doubly-magic charge radii from
   `test_magic_number_charge_radii_workdir/iaea_charge_radii.csv` (Angeli & Marinova
   2013 compilation, identical to the original Hypothesis-D test).
2. Compute `s_i = R_ch,i / (1.2 · A_i^(1/3))` for each nucleus.
3. Score P1 (cycle-1 vs φ/2), P2 (cycle-2 vs τ/2), P3 (cycle separation).
4. P4 / N1: random cycle-target Monte-Carlo, 100k trials.
5. N2, N3, N4 construction-equality nulls.
6. Document at `external_research/test_hypothesis_d_v3_2026-05-21.md`.

## Discipline anchors

- `[Test Description First]`: this brief IS the V3 pre-registration; targets φ/2, τ/2
  and the cycle partition are LOCKED above BEFORE data re-read.
- `[Let the Data Speak]`: outcome-agnostic. VALIDATE / INTERMEDIATE / HONEST_NEG /
  ANTI_DIRECTION all valid. The integrated-nucleus reading may still fail — Hypothesis
  B/D was downgraded at the density-profile discriminator (F-MUONIC-CENTRAL-ABSENCE);
  this re-pass tests a DIFFERENT observable and may confirm a genuine framework boundary.
- `[[feedback_cipher_no_corrections]]`: φ/2, τ/2 are catalog-DERIVED (cycle K-nacci
  limits × half-limit waist rule), not retrofitted. The cycle partition {2,8,20}|{50,82}
  is the catalog's pre-locked nuclear magic-number cycle assignment.
- `[[feedback_falsifiers_are_direction_not_failure]]`: a HONEST_NEG here is a valid
  framework-boundary direction-finder.
- Original Hypothesis-D + Hypothesis-D-V2 locked verdicts (both INTERMEDIATE) are
  NOT modified.

## Cross-references

- `external_research/test_hypothesis_d_doubly_magic_pairwise_2026-05-20.md` (original V1, locked INTERMEDIATE)
- `external_research/test_rerun_photonuc_v13c2_hypod_2026-05-21.md` (V2 K-cycle-aware, locked INTERMEDIATE)
- `external_research/compass_audit_batch7_2026-05-21.md` Test 10 (where this re-pass was flagged)
- `external_research/test_f_muonic_central_absence_2026-05-21.md` (Hypothesis B/D density-profile discriminator)
- `external_research/test_magic_number_charge_radii_cycle_aware_2026-05-20.md` (Test #11, VALIDATED, same `s` observable)
- `cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` (A3, C1.3, E.1, G.6)
- `[[project_nucleus_rotation_hypothesis]]` (Hypotheses A/B/C/D; waist = R/2 half-limit rule)

## Status

PRE-REGISTERED 2026-05-21 (V3 re-pass; observable `s = R_ch/(1.2·A^(1/3))` and targets
{φ/2, τ/2} by cycle locked above BEFORE data re-read)
