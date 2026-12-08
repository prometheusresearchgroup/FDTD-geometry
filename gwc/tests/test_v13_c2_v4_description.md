---
name: v13-c2-v4-pair-sum
description: "V13-C2-V4 (F-V13-C2-PAIR-SUM): Phase-2 re-pass of cipher v13 test V13-C2 (f-block dipole-allowed transition counts) under the E.8 pair-sum reading rule. Tests whether the K=3 sub-position power-set pair-sum {4,7}=11 (cone-count=2) predicts f-block per-shell transition counts, with a mandatory construction-equality null against random non-Tribonacci pair-sums, the K=2 {5,8}=13 alternative, and the canonical singles {4,7,13}."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: V13-C2-V4
  alt_id: F-V13-C2-PAIR-SUM
  reading_mode: Cone A frequency-range count (mode #1) read through E.8 combination-sum E-rule (mode #15 K-nacci-per-cycle sub-position); cone-count = 2
  date: 2026-05-21
  cluster: Phase-2 C5
  supersedes: none — NEW test; original V13-C2 + V13-C2-sub-pos + V13-C2-V3 verdicts NOT modified
---

## 1. Scope and provenance

V13-C2 (Cone A frequency-range / dipole-allowed transition count per shell) and its sub-position re-run returned HONEST_NEG; V13-C2-V3 returned INTERMEDIATE/partial. Compass audit batch 6 (§2, §3) flagged a HIGH-priority re-pass: the locked Tribonacci substrate pair {2,4}=6 misses f-block transition counts by 85%, but the pair {4,7}=11 lands a bullseye (|error|=0.10). In V13-C2-V3 the pair {4,7}=11 was pre-registered and hit 0.9%, but at that time it was a flagged post-hoc-flavoured reading lacking a derivational license.

The Stage-0 Catalog Adjudication (`cipher_v13/CATALOG_ADJUDICATION_2026-05-21.md`, Gap 1) formalized **pair-sum as cipher-native E-rule E.8** (catalog Part E E.8): the K=3 Tribonacci sub-position power-set sum lattice {4,7,11,13,17,20,24}, generated as the 2³−1 non-empty subset-sums of the three canonical K=3 sub-position SUMs {4,7,13} (substrate {1,1,2}=4, ground {1,2,4}=7, peak {2,4,7}=13). The cone-count correspondence: in the A2-locked K=3 trigonal apex-overlay, reading 1 cone → single sub-position; 2 cones → pair-sum; 3 cones → triple-sum (24). {4,7}=11 is the pair-sum of substrate(4) + ground(7), read with cone-count=2.

This is a **NEW V2 test (V13-C2-V4)** of V13-C2's f-block observable under the E.8 pair-sum reading. The original locked verdicts (V13-C2 HONEST_NEG; V13-C2-sub-pos HONEST_NEG; V13-C2-V3 INTERMEDIATE) STAND and are NOT modified. Outcome-agnostic: the E.8 pair-sum config may VALIDATE or may still fail.

## 2. The 11-adjudication (Stage 0 confirmed in pre-reg)

11 appears in two cipher structures: pair-sum {4,7}=11 (E.8 / reading mode #15, DYNAMICAL, two-cone-coupled) and frustration-cascade 11 within {5,7,9,11,13} (reading mode #12, STATIC, cycle-boundary). Per the Adjudication §1.5 operational disambiguation rule, the operative mode is selected by the observable class:

- **Pair-sum 11 (mode #15)** owns DYNAMICAL multi-cone derived counts/ratios on 4D+ systems.
- **Frustration-cascade 11 (mode #12)** owns cycle-boundary gaps and intruder-orbital numbers (h₁₁/₂, magic-82).

V13-C2's f-block per-shell dipole-allowed transition COUNT is a dynamical derived count on 4D+ f-block elements — it is a **mode #15 pair-sum observable**. V13-C2-V4 is therefore owned by the E.8 pair-sum rule, NOT the cascade. (The cascade reading of 11 would require the observable to be a 5D→6D boundary gap, which a per-shell transition count is not.) This pre-reg confirms the Adjudication §1.5 disambiguation.

## 3. Reading-mode, layer, observable (LOCKED)

- **Reading mode:** Cone A frequency-range / expressible-mode count (catalog A7 mode #1) read through the E.8 combination-sum E-rule (mode #15 K-nacci-per-cycle sub-position). Cycle 2, K=3 Tribonacci.
- **Cone-count:** **2** — pre-registered from the observable's physical structure per E.8 restriction 2. Justification: the f-block per-shell dipole transition count is a derived count that couples two trigonal cones — the substrate cone (4D cycle-2 entry) and the ground cone (5D). Lanthanide/actinide f-shells straddle the cycle-1/2 boundary into early cycle 2; the per-shell count is the joint two-cone (substrate+ground) readout. This cone-count is fixed BEFORE pulling data; it is not selected to fit.
- **Observable:** dipole-allowed E1 transition count per shell per element (Δℓ=±1, n_dest ≤ n_valence+2), `mean_per_shell_across_element = total_resonance_count / n_valence`, averaged over the cipher 4D_fblock class. REUSED verbatim from `analyses/v13_c2/transition_count_results_v2.json` — same observable as V13-C2 / V13-C2-V3. No re-computation of transition counts; this is a pure prediction-side test.
- **Element scope:** f-block 4D_fblock class = lanthanides Z=57–71 + actinides Z=89–92 (n=19, the elements with full Madelung filling data in the V13-C2 corpus).

## 4. Pre-registered predictions (LOCKED before data pull)

**Primary prediction (E.8 pair-sum, cone-count=2):**
- f-block per-shell transition count ≈ **11** = {4,7} pair-sum (substrate-SUM 4 + ground-SUM 7), E.8 mode #15.

**Sub-corpus predictions (cycle-segregated):**
- Lanthanides Z=57–71 (cycle-2, K=3): pair-sum **11** ({4,7}, cone-count=2).
- Actinides Z=89–92 (deeper into cycle 2 / cycle-2→3 boundary, peak cone): single-cone peak **13** ({2,4,7}=13, cone-count=1). Per the Adjudication §1.7, the actinide shift to 13 (peak single, one-cone) is consistent — actinides read deeper into the cycle.

**Tolerance:** ±20% (same gate as V13-C2 / V13-C2-V3).

**Construction-equality null (MANDATORY, per E.8 restriction 4).** The pre-registered pair-sum 11 must beat:
1. **Random non-Tribonacci pair-sums of matched magnitude** — enumerate all pairs {a,b} of distinct positive integers with a,b ∈ [1,13] whose sum lies in a magnitude band around 11; tally what fraction land within ±20% of the f-block observed mean. The E.8 pair {4,7} must beat the random-pair hit structure.
2. **K=2 {5,8}=13 alternative** — the catalog's K=2 Cycle-1 pair-sum (also = the original V13-C2 prediction and the K=3 peak single 13). Per E.8 restriction 1, the K=2 lattice is NOT licensed for E.8; this is the explicit competing reading the pair-sum must out-predict on |error|.
3. **Canonical singles {4,7,13}** — the three single-cone sub-position SUMs (E.2). The pair-sum 11 (cone-count=2) must beat each single (cone-count=1) on |error| against the f-block mean.

## 5. LOCKED verdict criteria

- **VALIDATED:** f-block pair-sum 11 within ±20% AND pair-sum 11 beats ALL of (random non-Tribonacci pair-sums on hit structure, K=2 {5,8}=13, canonical singles {4,7,13}) on |error| against the f-block observed mean AND the cycle-segregated sub-corpus predictions (lanthanide→11, actinide→13) both hold within ±20%.
- **INTERMEDIATE:** pair-sum 11 within ±20% but does NOT cleanly beat all null comparators, OR the lanthanide prediction holds but the actinide segregation does not.
- **HONEST_NEG:** pair-sum 11 fails ±20%, OR no improvement over the original V13-C2 / V13-C2-V3 readings.
- **ANTI_DIRECTION:** observed values systematically wrong-signed vs the E.8 pair-sum predictions.

## 6. Discipline anchors

`[Let the Data Speak]`, `[Take the Time to Get It Right]`, `[Test Description First]`, `[[feedback_cipher_no_corrections]]`, `[[feedback_cipher_native_language_in_tests]]`, `[[feedback_falsifiers_are_direction_not_failure]]`. Original locked verdicts NOT modified. Cone-count=2 is pre-registered from observable physical structure, not fitted (E.8 restriction 2). Construction-equality null mandatory (E.8 restriction 4). E.8 applies ONLY to Cycle-2 K=3 (restriction 1); the K=2 {5,8}=13 reading is included strictly as a null comparator, not as a licensed E.8 prediction.

## 7. Data sources

- f-block transition-count JSON: `analyses/v13_c2/transition_count_results_v2.json` (original V13-C2 v2 output, dipole-counting code `build_transition_counts_v2.py`), REUSED unchanged.
- NIST ASD Madelung filling / electron configurations: via the original V13-C2 corpus (CRC Handbook 97th ed. + NIST ASD; cited in V13-C2 bibliography).
