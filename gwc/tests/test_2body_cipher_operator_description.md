# Test description — first formal 2-body cipher operator (Form 2 set-product Cartesian; Forms 1 & 3 as fallbacks)

**Date pre-registered:** 2026-05-19
**Status:** PRE-REGISTERED before opening data. Per the [Test Description First] protocol, this document is written BEFORE the analysis script is run. Verdict gates committed here.
**Test owner:** Claude (this agent) under user (Jonathan Shelton) directive.
**Discipline anchors:**
- `[[feedback_cipher_no_corrections]]` — never impose corrections; let the terrain speak. If Form 2 fails, do NOT silently slide to Form 3 unless Form 3 is pre-registered as the fallback (it is, below).
- `[[feedback_cipher_native_language_in_tests]]` — do not use period/block/shell/HF as controls. All match measures live in cipher-native ratios / harmonic sets / pair products.
- `[[feedback_findings_documentation_protocol]]` + `[[feedback_analysis_documentation_protocol]]` — full reproducibility table + native-language only.
- `[[feedback_falsifiers_are_direction_not_failure]]` — HONEST_NEGATIVE is direction. Preserve verdict either way.

---

## Why a 2-body cipher operator at all (three convergent signals 2026-05-19)

1. **Finding 90 (Stream 3 composite-prime brute extension)** returned HONEST_NEGATIVE on the 38-case miss-list (10.5% recovery vs ≥50% gate, 41.3% flip-off vs ≤10% gate). But within the 2 genuine composite-vocabulary recoveries (ids 324 + 354, 9-prism/antiprism h=0.7), the observed-harmonic set is `{3,9}` — **co-occurring primes** that look exactly like a 2-body cipher pair-product signal (3 × 3 = 9; or 3 paired with the bound-cycle frequency 9 = 3·N/2 for N=18).
2. **Finding 91 (Stream 4 toroidal v12.5 match)** returned 18/18 = 100% provisional. Torus carries `π₁(T²) = ℤ × ℤ` — **two independent fundamental cycles natively in one geometric body.** The R-15 K-pair partition data (`signed_revival.json`) is *already* a 2-body cipher comparison along its K-pair axis (`2_vs_3`, `2_vs_5`, `2_vs_8`).
3. **Finding 92 (cycle-closure first-pass)** returned WEAK_INITIAL_SUPPORT with one clean anomaly at F87 atomic emission. The atom is a 2-body system in the simplest reading (electron + nucleus, or atom + photon). Single-body cipher failure at exactly this site is the load-bearing data point pointing at a 2-body operator as the next move.

All three signals point at the same operator class. This test formalizes it and tests on the **cheapest existing-data anchors** (no new sims).

---

## Pre-registered candidate operator forms

Three forms are pre-registered as candidate hypotheses. **Form 2 is the primary test;** Forms 1 and 3 are pre-registered as ranked fallbacks. Pre-registering all three in advance prevents post-hoc rule-switching under `[[feedback_cipher_no_corrections]]`.

### Form 1 — set intersection (weakest, already memory-bookmarked)

```
C_AB(form1) = (C_A ∩ C_B) / max(|C_A|, |C_B|)
```

Source: `[[project_paired_cipher_emitter_receiver]]`. This is the simplest pair-operator: emitter-receiver overlap normalized by larger basis size. Tests whether two systems "speak" via shared cipher-vocabulary subset. Not the primary test here because it cannot explain the {3,9} signature in finding-90 recoveries (intersection of two prime-vocabulary sets stays in the prime vocabulary; cannot produce composite 9).

### Form 2 — set-product Cartesian (PRIMARY)

```
C_AB(form2, N_bound) = {a · b : a ∈ C_A, b ∈ C_B, a · b ≤ N_bound}
```

Filtered to integer products in a bounded range (N_bound = max observable harmonic in the data, set to 200 to match finding 90's composite vocabulary upper limit).

Multiplicative algebra: most directly anchored in the three convergent signals (would naturally produce composite-prime harmonics from prime-prime pair products). The 9 in the {3,9} recovery is exactly 3·3, a Form-2 emission from the single-body cipher `{3}` operating with itself.

**Cipher-native sub-rule (predicted-set composition):**

For a shape with primary cipher prediction `C_A = primary_pred(N, sph)` (v12.5 logic, unchanged), build the secondary cipher prediction `C_B` from a candidate 2-body partner:

- **Candidate partner P1 (self-pair):** `C_B = C_A`. Pair-product of the shape's own primary cipher with itself. Captures internal self-coupling. The {3,9} = `{3·3}` recovery is this case.
- **Candidate partner P2 (N-derived):** `C_B = {2}`. The most universal companion (every cyclic substrate has the 2-fold symmetry as base). Pair products `{2a : a ∈ C_A}` lift the cipher one octave.
- **Candidate partner P3 (drive-paired for R-15):** `C_B = primary_pred(K_drive, sph_drive)`. For the R-15 toroidal cohort, the K_pair axis IS a paired-cipher axis. P3 sets `C_B` from the second K-drive (e.g., `K_pair=2_vs_8` means C_A from K=2 drive, C_B from K=8 drive).

All three are pre-registered. Each anchor below specifies which P-partner is the primary test.

**Form 2 final predicted set (for vocabulary-match rerun):**

```
C_AB(form2, P_i) = (C_A ∪ {a·b : a ∈ C_A, b ∈ C_B(P_i), a·b ≤ N_bound, a·b ≤ N})
```

The `a·b ≤ N` upper bound (case-N, not just N_bound) is added to prevent rule-blowup that drove finding 90's 41.3% flip-off rate; we only emit pair-products that could conceivably appear in the bound-cycle vocabulary of a case of size N.

**Match rules** retain the v12.5 bucket-aware structure (unchanged) but apply to the v12.5-extended-by-Form-2 predicted set:

- CN≤6: `observed.issubset(C_AB(form2)) AND observed nonempty`
- CN≥7_hi_sph: `(C_AB(form2) AND observed nonempty intersection) AND observed.issubset(C_AB(form2))` (symmetric extension; identical to finding-90's hi_sph rule for ablation parity)
- CN≥7_lo_sph: `C_AB(form2).issubset(observed) AND C_AB(form2) nonempty`

### Form 3 — non-commutative K-nacci recurrence (FALLBACK)

```
C_AB(form3)[n+1] = a · C_AB(form3)[n] − b · C_AB(form3)[n−1]
```

For some Chebyshev / K=2 form. Most consistent with `[[project_chebyshev_knacci_recurrence_bridge]]` (the math bridge `T_{n+1} = 2x·T_n − T_{n−1}` is K=2 Fibonacci-form).

Pre-registered as fallback only. Runs ONLY if Form 2 returns HONEST_NEGATIVE on both anchors AND the headline numbers visibly point at a non-commutative algebra (e.g., paired-cipher asymmetry where C_AB ≠ C_BA on the data).

---

## Data anchors (existing data only — no new sims)

| Anchor | Path | n | Use |
|---|---|---|---|
| **A1: Finding 75 misses** | `analyses/cipher_v12_5_full_cohort/catalog_misses.json` | 34 | Re-score under Form 2 (P1, P2). Count recoveries. |
| **A2: Finding 75 matched control** | `analyses/cipher_v12_5_full_cohort/per_shape.json` filtered `match_vs_catalog=True` | 264 | Re-score under Form 2. Count flip-offs. |
| **A3: Finding 90 stream-3 outputs** | `analyses/cipher_v13_composite_prime_first_test/per_case_finding_75.json` | 34 | Compare Form 2 recovery set to Form 90's composite-prime divides-or-equals recovery set for direct ablation. |
| **A4: R-15 toroidal partitions** | `analyses/t14_partition_by_topology_kjump/signed_revival.json` filtered torus topology | 8 | Apply Form 2 with partner P3 (K-pair); regress predicted overlap against measured signed_rho. |
| **A5: master.json catalog** | `websites/prometheusresearch.tech/geometric-library/data/master.json` | 600 (18 toroidal) | Observed harmonics per shape (`harmonics` field). |

---

## Pre-registered predictions per anchor

### Anchor A1 + A3 (finding 75 misses, recovery rate)

**Form 2 P1 (self-pair) prediction:**

- Predicts recovery for ids 324, 354 (9-prism/antiprism, N=18) because:
  - C_A = primary v12.5 = `{3, 5}`
  - C_B = C_A = `{3, 5}` (self-pair)
  - Pair products bounded by N=18: `{9, 15, 25}` filtered by ≤ N=18 → `{9, 15}` (25 dropped)
  - C_AB = `{3, 5} ∪ {9, 15} = {3, 5, 9, 15}`
  - Observed `{3, 9}` ⊂ `{3, 5, 9, 15}` → MATCH under symmetric hi_sph rule
- Predicts non-recovery for ids 312, 342 (5-prism/antiprism, N=10) because:
  - C_A = `{3, 5}`, self-pair → `{9, 15, 25}` filtered by ≤ N=10 → `{9}` (15, 25 dropped)
  - C_AB = `{3, 5, 9}`
  - Observed `{5}` ⊂ `{3, 5, 9}` → MATCH (extra recovery, NOT a finding-90 win attribute)
- Predicts recovery for dipyramid_12fold N=14 cases (ids 322, 352) IF observed contains a Form-2 product like `9 = 3·3 ≤ 14` or `15 = 3·5 > 14 dropped`:
  - C_A = `{7}` for hi_sph? Actually need to check bucket. Dipyramid is lo_sph; primary pred = `{7}` (largest base factor of 14). Self-pair → `{49}` dropped (>14). C_AB = `{7}`. No change. PREDICTED non-recovery.

**Form 2 P2 (×2-octave) prediction:**

- Predicts recovery for prism_7fold lo_sph cases with observed `{2}` because:
  - C_A = `{7}`, C_B = `{2}` → pair products = `{14}` filtered by ≤ N=14 → `{14}`
  - C_AB = `{7, 14}`
  - Observed `{2}` ⊂ `{7, 14}`? NO — observed `{2}` is a primary prime that Form 2 P2 *doesn't* produce. NOT recovered. **Consistent with finding 90's mechanism: composite vocabulary doesn't help if observed reads the unproduct primary.**

**Form 2 numerical predictions on Anchor A1+A3:**

| Metric | Pre-registered prediction |
|---|---|
| Recovery on ids 324, 354 | YES (the 2 genuine finding-90 recoveries) |
| Recovery on ids 312, 342 | YES (rule-symmetrization side effect, also recovered in finding 90) |
| Additional recoveries beyond finding 90's 4 | ≥1 (need a non-self-pair partner to recover lo_sph N=2k cases) |
| Total recovery rate | between 4/34 = 11.8% (parity with finding 90) and 12/34 ≈ 35% (if P2 ×2-octave also unlocks lo_sph N=2k) |

### Anchor A2 (finding 75 matched control, flip-off rate)

**Form 2 P1 (self-pair) prediction:**

- The 108 finding-90 flip-offs were CN≥7_lo_sph cases where the v13 rule mandatorily added composites the observed set lacked.
- Form 2 with the `a·b ≤ N` upper bound suppresses many of those: for low-N lo_sph cases (e.g., N=8 with C_A = {2}), self-pair products `{4}` ≤ 8 still adds 4 to the predicted set → still flip-off vs observed `{2}`.
- Pre-registered flip-off prediction: **5%–25%**. Better than finding 90's 41.3% (because the ≤N bound prevents the worst cases) but worse than 10% (because hi-N lo_sph cases still suffer the same predicted-superset-of-observed problem).

### Anchor A4 (R-15 toroidal cohort)

**Form 2 P3 (K-pair drive partner) prediction:**

- For each toroidal partition (8 rows), compute:
  - C_A = primary cipher prediction at K_drive_A (K=2 always for these rows)
  - C_B = primary cipher prediction at K_drive_B (3, 5, or 8)
  - Form-2 set-product C_AB
  - Predicted "cipher overlap" = |C_AB ∩ catalog_harmonics(topology)| / |C_AB|
- Regress predicted overlap (Form 2 product overlap with toroidal-N harmonics) against measured signed_rho (sign-aware revival strength).
- Pre-registered hypothesis: **Spearman ρ ≥ 0.5**. Form 2 cipher overlap predicts where signed-revival is strong vs weak.

---

## Verdict gates (LOCKED)

### Gate 1: Anchor A1+A3 recovery + Anchor A2 flip-off (joint Form-2 verdict)

| Verdict | Recovery rate (A1+A3, n=34) | Flip-off rate (A2, n=264) | Genuine recoveries beyond finding-90 |
|---|---|---|---|
| **VALIDATED** | ≥ 3/4 of finding-90's 2 genuine recoveries (= 2/34 = 5.9%) PLUS ≥30% recovery on remaining 32 (≈10/32) | ≤ 10% | yes (≥1) |
| **INTERMEDIATE** | EITHER explains the 2 recoveries but <30% additional, OR ≥30% additional but flip-off 10%–25% | 10%–25% | — |
| **HONEST_NEGATIVE** | doesn't explain the 2 recoveries, OR <30% additional with flip-off >25% | > 25% | — |

### Gate 2: Anchor A4 (R-15 toroidal Form-2 correlation)

| Verdict | Spearman ρ (predicted F2-overlap vs measured signed_rho) |
|---|---|
| **VALIDATED** | ρ ≥ 0.5 |
| **INTERMEDIATE** | 0.3 ≤ ρ < 0.5 |
| **HONEST_NEGATIVE** | ρ < 0.3 |

### Joint verdict (locked before run)

- Both Gate 1 + Gate 2 VALIDATED → Form 2 SUPPORTED, formalize and graduate
- One VALIDATED, one INTERMEDIATE → Form 2 PARTIAL, schedule second-data test (no Form 3 yet)
- Both INTERMEDIATE → Form 2 WEAK, consider Form 1 as control test
- Either HONEST_NEGATIVE → Form 2 HONEST_NEGATIVE; consider Form 3 fallback IF non-commutative asymmetry is visible in the data, otherwise stop

### Form 3 fallback trigger (pre-registered)

Run Form 3 ONLY IF:
1. Form 2 returns HONEST_NEGATIVE on Gate 1 AND Gate 2, AND
2. The Form-2 data visibly shows non-commutative pair behavior (e.g., on the K-pair axis, `2_vs_3` ≠ `3_vs_2` if both directions are tested, OR observed harmonics asymmetric in a way Form 2's commutative product cannot capture).

If both triggers fail, STOP. Do not escalate to Form 3 post-hoc.

---

## Pre-registered controls

1. **Native-language only.** No period/block/shell/HF as controls (per `[[feedback_cipher_native_language_in_tests]]`).
2. **Anchor A1 control = Anchor A2.** Same script run; recovery and flip-off are two metrics on the same population.
3. **Anchor A4 control = K-pair scrambling.** Compute predicted Form-2 overlap under a random K-pair shuffle (10 permutations) to bound the null-correlation distribution.
4. **No retroactive bucket changes.** v12.5 bucketing stays. Form 2 only modifies the predicted set, not the bucket assignment.

---

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Primary vocabulary | `{2, 3, 5, 7, 11, 13}` | cipher v12.5 (finding 75) |
| Form 2 N_bound | 200 | finding 90 composite limit |
| Form 2 case-N bound | `a·b ≤ N` | NEW, prevents finding-90's blowup |
| Form 2 partners pre-registered | P1 self, P2 ×2-octave, P3 K-pair | this doc |
| Sphericity threshold | 0.95 | v12.5 unchanged |
| Match rule (CN≤6) | `obs.issubset(C_AB) AND obs nonempty` | v12.5 logic, applied to Form-2 set |
| Match rule (CN≥7_hi_sph) | `(C_AB AND obs nonempty intersect) AND obs.issubset(C_AB)` | finding 90 hi_sph extension |
| Match rule (CN≥7_lo_sph) | `C_AB.issubset(obs) AND C_AB nonempty` | v12.5 unchanged |
| Gate 1 VALIDATED | ≥5.9% + ≥30% additional + ≤10% flip-off | this doc |
| Gate 2 VALIDATED | Spearman ρ ≥ 0.5 (Form-2 overlap vs signed_rho) | this doc |
| K-pair scramble null | 10 permutations | this doc |

---

## Outputs (committed paths before run)

- Test description doc: **`tests/test_2body_cipher_operator_description.md`** ← THIS DOC
- Script: `analyses/cipher_2body_operator/cipher_2body_form2.py`
- Per-case JSONs:
  - `analyses/cipher_2body_operator/per_case_finding_75_misses.json` (n=34, recovery test)
  - `analyses/cipher_2body_operator/per_case_finding_75_matched.json` (n=264, flip-off test)
  - `analyses/cipher_2body_operator/per_partition_toroidal_R15.json` (n=8 partitions)
- Summary: `analyses/cipher_2body_operator/summary.json`
- Finding doc: `findings/97_2body_cipher_operator_first_test.md`

---

## Discipline review checklist (pre-run sign-off)

- [x] Pre-registered all three Forms 1/2/3 in advance
- [x] Pre-registered verdict gates for Gate 1 + Gate 2 + joint verdict
- [x] Pre-registered Form 3 fallback trigger condition
- [x] Pre-registered case-N bound (Form 2 modification vs Form 90's blowup mechanism)
- [x] Pre-registered numerical predictions per anchor
- [x] Native-language only (no period/block/shell/HF controls)
- [x] Existing data only (no new sims)
- [x] Data paths verified in advance (A1–A5 all present and inspected for schema)
- [x] Both metrics (recovery + flip-off) committed as joint verdict, not separately

---

## Sources

- `[[ref:project_paired_cipher_emitter_receiver]]` — Form 1 source (set intersection paired-cipher framing)
- `[[ref:project_chebyshev_knacci_recurrence_bridge]]` — Form 3 algebra source
- `[[ref:90_v13_composite_prime_extension_first_test]]` — Form 2 ablation comparison anchor, false-positive bound source
- `[[ref:91_toroidal_cipher_v12_5_match_rate]]` — toroidal R-15 cohort context, π₁(T²) 2-body interpretation
- `[[ref:92_cycle_closure_hypothesis_first_pass]]` — F87 anomaly motivating multi-body operator
- `[[ref:75_cipher_v12_5_full_cohort_300_599]]` — A1+A2 source
- `[[ref:82_t14_partition_by_topology_kjump]]` — A4 source (R-15 signed-revival)
- `[[ref:feedback_cipher_no_corrections]]` — discipline anchor
- `[[ref:feedback_cipher_native_language_in_tests]]` — control discipline
- `[[ref:feedback_findings_documentation_protocol]]` — doc structure
- `[[ref:feedback_analysis_documentation_protocol]]` — reproducibility table
- `[[ref:feedback_falsifiers_are_direction_not_failure]]` — preserve HONEST_NEGATIVE as direction

**This document is LOCKED at write-time. No edits post-run.**
