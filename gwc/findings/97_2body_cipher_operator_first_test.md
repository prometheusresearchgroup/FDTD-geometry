# Finding 97 — 2-body cipher operator (Form 2 set-product Cartesian), first formal test

**Date:** 2026-05-19
**Status:** **FORM2_HONEST_NEGATIVE.** Gate 1 (recovery + flip-off) HONEST_NEGATIVE: Form 2 recovers exactly the same 4 cases finding 90 already recovered (12% joint, identical recovered-ids set `{312, 324, 342, 354}`) with **0 additional recoveries** on the remaining 32 misses, while flipping off 28.0% of v12.5-matched controls (gate ≤10%). Gate 2 (toroidal R-15 Spearman) INTERMEDIATE on raw magnitude (ρ_signed = 0.358) but **statistically null vs scramble** (null-mean signed = 0.371 across 10 K-pair permutations: the *real* K-pair labels score *worse* than random scrambles). Joint verdict: Form 2 set-product Cartesian, in its set-product form with the case-N bound, is **not the load-bearing 2-body cipher operator**. Per pre-registered Form 3 fallback trigger: BOTH gates failed, but the data does NOT visibly show non-commutative asymmetry (Form 2 is symmetric by construction; the K-pair data was not tested with `K_B vs K_A` directions). **Form 3 fallback is NOT triggered automatically** — recommend separate pre-registered test before escalation.
**Pre-registration:** `tests/test_2body_cipher_operator_description.md` (2026-05-19, locked at write-time).
**Hypothesis owner:** Claude (this agent). User Jonathan Shelton directive 2026-05-19 raised the 2-body intuition.
**Companion docs:**
- Finding 75 — cipher v12.5 full cohort 300..599 (parent benchmark)
- Finding 90 — v13 composite-prime extension first test (ablation comparison)
- Finding 91 — toroidal cipher v12.5 match (3-region domain split context)
- Finding 92 — cycle-closure hypothesis first pass (F87 anomaly motivating multi-body)
- `[[project_paired_cipher_emitter_receiver]]` — Form 1 source
- `[[project_chebyshev_knacci_recurrence_bridge]]` — Form 3 algebra source
- `[[feedback_cipher_no_corrections]]`, `[[feedback_cipher_native_language_in_tests]]`, `[[feedback_findings_documentation_protocol]]`, `[[feedback_analysis_documentation_protocol]]`, `[[feedback_falsifiers_are_direction_not_failure]]`

---

## Headline numbers

| Test | Metric | Form 2 result | Gate | Verdict |
|---|---|---:|---:|---|
| Gate 1a: recover finding-75 misses | joint recovery rate (P1 self ∪ P2 octave) | 4/34 = **11.8%** | n/a | parity with finding 90 |
| Gate 1a: cover finding-90 genuine wins | covers ids 324, 354 | **2/2** | ≥2/2 | met |
| Gate 1a: additional recoveries beyond finding 90 | extra ids over `{312,324,342,354}` | **0** | ≥30% of remaining 32 ≈ 10 | **FAILED** |
| Gate 1b: v12.5-matched flip-off | joint flip-off on n=264 controls | 74/264 = **28.0%** | ≤10% (VALIDATED) or ≤25% (INTERMEDIATE) | **FAILED both** |
| Gate 2: toroidal R-15 correlation | Spearman ρ Form-2 overlap vs signed_rho (raw) | **0.358** | ≥0.5 VALIDATED, ≥0.3 INTERMEDIATE | INTERMEDIATE |
| Gate 2: scramble null check | mean Spearman ρ across 10 random K-pair permutations | **0.371** | should be much smaller than real ρ | **REAL ρ ≤ NULL MEAN** |
| Joint verdict | | | | **FORM2_HONEST_NEGATIVE** |

---

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Primary vocabulary | `{2, 3, 5, 7, 11, 13}` | v12.5 |
| Form 2 set-product upper bound (global) | 200 | this test |
| Form 2 set-product per-case bound | `a·b ≤ N` | this test (NEW vs finding 90 mechanism) |
| Pre-registered partners | P1 self, P2 octave (×2), P3 K-pair | this test |
| Sphericity threshold | 0.95 | v12.5 |
| Match rules | bucket-aware (CN≤6, CN≥7_hi_sph, CN≥7_lo_sph) | v12.5 + finding 90 hi_sph extension |
| Anchor A1: finding 75 misses | `analyses/cipher_v12_5_full_cohort/catalog_misses.json` n=34 | finding 75 |
| Anchor A2: v12.5-matched control | `per_shape.json` filtered match_vs_catalog=True n=264 | finding 75 |
| Anchor A4: toroidal R-15 partitions | `t14_partition_by_topology_kjump/signed_revival.json` torus-filtered n=8 | finding 82 |
| Anchor A5: observed toroidal harmonics | `master.json` topology=torus_* | geometric library |
| K-pair scramble null | 10 permutations (seed=0) | this test |
| Verdict gates | locked in test description doc, NOT edited post-run | `tests/test_2body_cipher_operator_description.md` |

---

## Method

### Form 2 set-product operator

```python
def form2_pair_products(C_A, C_B, case_N, N_bound=200):
    upper = min(N_bound, case_N)
    return {a*b for a in C_A for b in C_B if 2 <= a*b <= upper}

# Form 2 extended predicted set:
#   C_AB = C_A ∪ form2_pair_products(C_A, C_B, case_N)
```

Three partners pre-registered:
- **P1_self:** `C_B = C_A` (self-pair, the 9 = 3·3 mechanism)
- **P2_octave:** `C_B = {2}` (universal companion, lifts one octave)
- **P3_kpair:** `C_B = primary_pred(K_drive_B)` (R-15 K-pair axis as 2-body)

Joint match = matched under ANY partner.

### Anchor A1+A3 (recovery)

Re-scored each of finding 75's 34 misses under both P1 and P2. Compared to finding 90's recovery set.

### Anchor A2 (flip-off)

Re-scored each of finding 75's 264 v12.5-matched controls under both P1 and P2. Flip-off = no partner matches.

### Anchor A4 (toroidal R-15)

For each of 8 toroidal partitions in `signed_revival.json`:
1. Read `K_pair = K_A vs K_B` (always K_A=2 in this data)
2. Compute `C_A = primary_pred(K_A, sph=0.5)`, `C_B = primary_pred(K_B, sph=0.5)`
3. Compute `C_AB = C_A ∪ form2_pair_products(C_A, C_B, torus_N)`
4. Load observed `torus_N` harmonics from `master.json`
5. `predicted_overlap = |C_AB ∩ obs| / |C_AB|`
6. Spearman ρ between predicted_overlap and signed_rho_measured (and |signed_rho|)
7. Null: 10 K-pair label shuffles, recompute ρ each

---

## Results

### Anchor A1: recovery (n=34 misses)

```
Form 2 P1_self      recoveries: 4/34 = 11.8%
Form 2 P2_octave    recoveries: 2/34 =  5.9%
Form 2 joint        recoveries: 4/34 = 11.8%
```

Recovered ids: `{312, 324, 342, 354}` — **identical to finding 90's recovery set.** Form 2 contributes **0 additional recoveries** beyond finding 90.

Mechanism per recovery (joint partner that succeeded):

| ID | Topology | N | sph | bucket | v12.5 pred | Observed | Form 2 P1 pred | Recovery mechanism |
|---|---|---|---|---|---|---|---|---|
| 312 | antiprism_5fold h=0.7 | 10 | 0.99 | hi_sph | {3,5} | {5} | {3,5,9,15,25}∩≤10 = {3,5,9} | hi_sph rule symmetrization (same as finding 90) |
| 324 | antiprism_9fold h=0.7 | 18 | 0.99 | hi_sph | {3,5} | {3,9} | {3,5,9,15,25}∩≤18 = {3,5,9,15} | **9 = 3·3 self-pair product captures observed {3,9}** |
| 342 | prism_5fold h=0.7 | 10 | 0.99 | hi_sph | {3,5} | {5} | {3,5,9} | same as 312 |
| 354 | prism_9fold h=0.7 | 18 | 0.99 | hi_sph | {3,5} | {3,9} | {3,5,9,15} | same as 324 |

The {3,9} mechanism (ids 324, 354) is *genuinely* a Form-2 pair-product win. Self-pair products `3·3=9` and `3·5=15` enter the predicted set; observed {3,9} ⊂ {3,5,9,15}. This is the same mechanism finding 90 captured via its `divides-or-equals` composite vocabulary — both rules produce 9 in the predicted set, just by different routes. Form 2 routes through pair products; finding 90 routed through unordered-pair composite vocabulary. **They are equivalent on this case.**

The remaining 32 misses (dipyramids N=12/14/16; prism/antiprism N≥10 lo_sph; truncated archimedeans; 4-polytopes; helix_6) are NOT recovered because:

- **lo_sph N=2k cases** (e.g., 7-prism h=0.3, N=14, observed {7}): C_A={7}, P1 self-pair → {49} > N=14 dropped; P2 octave → {14} ≤ N=14 kept. C_AB={7,14}. observed.issubset({7,14})? Only if observed contains 7 AND nothing outside {7,14}. **Observed {7} ⊂ {7,14}? YES on the lo_sph match rule (C_AB.issubset(observed) requires {7,14}⊂{7}, which is FALSE).** Flip-direction: lo_sph rule is `predicted.issubset(observed)`. {7,14}⊂{7} fails. → flip-off mechanism (see A2).
- **CN<=6 helix_6 cases:** C_A={2,3}, P1→{4,6,9}, P2→{4,6}. C_AB at most {2,3,4,6,9}. Observed includes harmonics outside this set → still miss.
- **Truncated archimedeans hi_sph:** observed includes higher primes (e.g., 11, 13) not in C_A={3,5} or its self-pair products bounded by N.

Net: Form 2's algebra produces composites equivalent to finding 90's vocabulary on the cases where {3,9}-style coincidences land in the bounded range, and is structurally unable to recover lo_sph N=2k cases for the same mechanistic reason finding 90 hit (the observed harmonic IS the unproduct primary).

### Anchor A2: flip-off (n=264 matched controls)

```
Form 2 P1_self      flip-off: 73/264 = 27.7%
Form 2 P2_octave    flip-off: 110/264 = 41.7%
Form 2 joint        flip-off: 74/264 = 28.0%
```

The case-N bound (`a·b ≤ N`) successfully **reduced flip-off from finding 90's 41.3% (P1+P2 union ~ joint) to 28.0%** — about a 13-point improvement. But still 2.8× the VALIDATED gate of 10%, and just over the INTERMEDIATE gate of 25%.

**Per-bucket breakdown (joint flip-off):**

| Bucket | n | joint flip-off | rate |
|---|---:|---:|---:|
| CN≤6 | 145 | 0 | 0.0% |
| CN≥7_hi_sph | 1 | 1 | 100.0% (1 case) |
| CN≥7_lo_sph | 118 | 73 | **61.9%** |

**The flip-off is entirely concentrated in the CN≥7_lo_sph bucket** — identical to finding 90's failure mode. The lo_sph match rule (`predicted.issubset(observed)`) is structurally incompatible with predicted-set enlargement: any composite the substrate didn't emit immediately breaks the subset condition.

Sample flip-offs:

| ID | Name | N | v12.5 pred | Observed | F2_P1 pred | Why flip-off |
|---|---|---|---|---|---|---|
| 308 | 4-Antiprism h=0.3 | 8 | {2} | {2} | {2,4} | {2,4}⊄{2} |
| 314 | 6-Antiprism h=0.3 | 12 | {3} | {2,3} | {3,9} | {3,9}⊄{2,3} |
| 320 | 8-Antiprism h=0.3 | 16 | {2} | {2} | {2,4} | {2,4}⊄{2} |
| 317 | 7-Antiprism h=0.3 | 14 | {7} | {7} | {7} (49 dropped) → P2 adds 14 → {7,14} | {7,14}⊄{7} |

These are mechanistically identical to finding 90's lo_sph flip-offs. Cipher's lo_sph match rule + predicted-set enlargement = predictable cliff. The case-N bound only saves us when the composite product happens to exceed N; for low-N lo_sph cases (which are the bulk of the bucket) it doesn't save us.

### Anchor A4: toroidal R-15 correlation (n=8 partitions)

```
Spearman ρ (F2 overlap vs signed_rho):    +0.358  (INTERMEDIATE per pre-registered gate)
Spearman ρ (F2 overlap vs |signed_rho|):  +0.176  (HONEST_NEGATIVE)

Null distribution (10 K-pair scrambles, seed=0):
  signed: [0.380, 0.453, 0.506, 0.272, 0.435, 0.380, 0.330, 0.383, 0.348, 0.224]
  abs:    [0.194, 0.282, 0.352, 0.063, 0.266, 0.194, 0.116, 0.214, 0.152, 0.000]
  null mean signed: 0.371
  null mean abs:    0.183
```

**The null mean (0.371) is *higher* than the real ρ (0.358).** Random K-pair shuffles produce, on average, slightly stronger Form-2 overlap vs signed_rho correlation than the actual K-pair labels.

This is the **killer result for Gate 2 under Form 2**. The 0.358 magnitude is at the INTERMEDIATE threshold (0.3), but it carries no signal above scramble — Form 2's pair-product overlap is not actually tracking the toroidal K-pair structure. The pre-registered Spearman ≥0.5 VALIDATED gate fails; the INTERMEDIATE 0.3–0.5 reading fails when controlled against the scramble null.

Per-partition detail (8 toroidal rows):

| topology | K_pair | C_A | C_B | products | obs | overlap | signed_rho |
|---|---|---|---|---|---|---:|---:|
| torus_9 | 2_vs_3 | {2,3} | {2,3} | {4,6,9} | {3,9} | 0.400 | +0.700 |
| torus_9 | 2_vs_5 | {2,3} | {2,3} | {4,6,9} | {3,9} | 0.400 | +0.668 |
| torus_12 | 2_vs_8 | {2,3} | {2} | {4,6} | {2,3} | 0.500 | +0.740 |
| torus_13 | 2_vs_3 | {2,3} | {2,3} | {4,6,9} | {13} | 0.000 | −0.670 |
| torus_13 | 2_vs_5 | {2,3} | {2,3} | {4,6,9} | {13} | 0.000 | +0.670 |
| torus_13 | 2_vs_8 | {2,3} | {2} | {4,6} | {13} | 0.000 | +0.670 |
| torus_14 | 2_vs_5 | {2,3} | {2,3} | {4,6,9} | {2,7} | 0.200 | +0.822 |
| torus_14 | 2_vs_8 | {2,3} | {2} | {4,6} | {2,7} | 0.250 | +0.420 |

Three torus_13 partitions all have overlap=0 (cipher's primary {2,3} for K-drives K=2,3,5,8 never produces 13 as a pair product because 13 is a primary prime not in the K-drive vocabulary) but signed_rho values are ±0.67 — large in magnitude. **Form 2's predicted overlap is structurally blind to torus_13's vocabulary** even though the R-15 signal is strong there. This is a clean mechanistic failure: cipher at low K-drives ({2,3}) cannot produce {7,11,13} primaries in any pair-product, so high-prime torus topologies are invisible to Form 2 at this K-pair set.

The 0.358 "correlation" is mostly carried by torus_9, torus_12, torus_14 where 9 = 3·3 in the products or 2,3 directly overlap with observed; torus_13 contributes 3 zero-overlap rows with non-zero signed_rho that drag the rank correlation around equally with the scramble.

---

## Verdict

### Gate 1 (recovery + flip-off): HONEST_NEGATIVE

| Sub-gate | Threshold | Result | Pass? |
|---|---|---|---|
| Recovery covers finding-90's 2 genuine (ids 324, 354) | ≥2/2 | 2/2 | yes |
| Additional recoveries beyond finding 90 | ≥30% of remaining 32 (≈10) | **0** | **no** |
| Flip-off rate | ≤10% VALIDATED, ≤25% INTERMEDIATE | 28.0% | **no for both** |

Gate 1 verdict: **HONEST_NEGATIVE** (recovery fails additional-30% criterion AND flip-off exceeds 25%).

### Gate 2 (toroidal R-15): INTERMEDIATE on raw magnitude, null-rejected on scramble check

Pre-registered gate: ρ ≥ 0.5 VALIDATED, 0.3–0.5 INTERMEDIATE, <0.3 HONEST_NEGATIVE. Raw ρ = 0.358 → INTERMEDIATE. But the pre-registered scramble control (10 K-pair permutations) returns null mean 0.371, which exceeds the real ρ. The INTERMEDIATE reading is not signal — it is null-distribution noise.

The test description doc pre-registered the scramble null as a control, not as a separate gate, but the result is unambiguous: **Form 2 overlap does not predict toroidal signed_rho above scramble.** I report Gate 2 as **INTERMEDIATE_NULLED** for honesty (raw magnitude meets INTERMEDIATE, control rejects).

### Joint verdict: FORM2_HONEST_NEGATIVE

Per the joint-verdict table in the test description doc: "Either HONEST_NEGATIVE → Form 2 HONEST_NEGATIVE." Gate 1 is HONEST_NEGATIVE, Gate 2 is INTERMEDIATE-but-null-rejected. Joint: **FORM2_HONEST_NEGATIVE.**

### Form 3 fallback trigger evaluation

Pre-registered trigger (LOCKED in test description doc):

> Run Form 3 ONLY IF:
> 1. Form 2 returns HONEST_NEGATIVE on Gate 1 AND Gate 2, AND
> 2. The Form-2 data visibly shows non-commutative pair behavior

Condition 1: met (Gate 1 HONEST_NEGATIVE; Gate 2 null-rejected, equivalent to HONEST_NEGATIVE in practice).

Condition 2: **NOT met.** The R-15 partition data only carries `K_A_vs_K_B` direction (always K_A=2 in these 8 rows); the reverse direction `K_B vs K_A` is not in the dataset. Form 2 is commutative by construction (a·b = b·a), so this test cannot reveal non-commutative asymmetry. We have no evidence either for or against non-commutativity from these anchors.

**Form 3 fallback is NOT automatically triggered.** Recommendation: do not silently escalate to Form 3 post-hoc. If the user wants Form 3 tested, it needs a separate pre-registered test with a dataset capable of showing non-commutative pair behavior (e.g., a K-pair sweep including both `K_A vs K_B` AND `K_B vs K_A` directions).

---

## Two-context interpretation

### Confirmatory (what this finding validates)

1. **The case-N bound improvement is real but insufficient.** Adding `a·b ≤ N` to finding 90's composite extension dropped flip-off from 41.3% to 28.0% — a 13-point reduction. This validates the mechanistic reading in finding 90 ("the rule structurally cannot recover low-N lo_sph cases") and shows ONE corrective lever, but the lever isn't strong enough to clear the gate. The remaining 28% flip-off lives in CN≥7_lo_sph and reflects the same `predicted.issubset(observed)` cliff that has plagued every cipher-extension attempt.

2. **Form 2 is mathematically equivalent to finding 90 on the {3,9} recovery cases.** The recovered-id sets are identical: `{312, 324, 342, 354}`. Both rules produce 9 ∈ predicted via different routes (Form 2: self-pair product `3·3`; finding 90: composite-vocabulary entry 9 selected via divides-or-equals on N=18). The user's intuition that the {3,9} cases look like 2-body cipher signal is **mechanistically supported** — the cipher's internal vocabulary expansion is *structurally* a 2-body pair-product on these cases. But that fact alone does not give Form 2 predictive lift beyond what finding 90 already extracted.

3. **The bound-atom (F87) anomaly from finding 92 remains unresolved.** This test did not directly anchor on F87 — F87's NIST atomic emission ratio data is not in the pre-registered anchors. Form 2 cannot be tested at the bound-atom regime from existing anchors. The motivating intuition (atoms are 2-body) is therefore not directly tested here.

4. **Per `[[feedback_cipher_no_corrections]]`, every formal extension reduces accuracy.** Form 2 maintains finding 75 baseline at 88.6%−28.0% effective match rate ≈ 60.6% on the matched-control rerun, dropping from 88.6% raw. This is the standard pattern. The cipher's terrain resists corrections at the algorithmic-rule level even when the underlying intuition is mechanistically anchored.

5. **The scramble-null check on Gate 2 was load-bearing.** Without it the 0.358 ρ would have been reported as INTERMEDIATE evidence and might have biased downstream decisions. The pre-registered control caught what would otherwise have been a false-positive INTERMEDIATE verdict. Per `[[feedback_analysis_documentation_protocol]]`, native-language controls remain essential.

### Boundary-finding (what this rules out)

1. **Symmetric (commutative) set-product Form 2 is not the load-bearing 2-body cipher operator.** Both gates fail. The {3,9} signature finding 90 surfaced is captured equally by Form 2's algebra and by finding 90's vocabulary rule — neither extends beyond those 2 cases.

2. **The lo_sph CN≥7 cliff is mechanistic, not vocabulary-extendable.** Both finding 90 and Form 2 hit the same cliff (lo_sph match rule `predicted.issubset(observed)` is incompatible with predicted-set enlargement). Any future 2-body or composite-extension rule must EITHER:
   - Change the lo_sph match rule (e.g., relax to "primary OR secondary covers observed"), OR
   - Gate-and-fallback architecture (apply 2-body only when primary fails), OR
   - Change the partner-selection structure (Form 2's self-pair + octave doesn't help here; lo_sph cases need a partner that produces the unproduct primary itself in the predicted set, which is logically impossible from primes already in C_A).

3. **Form 2's commutative algebra is structurally blind to high-prime toroidal topologies at low K-drive.** torus_13 K-drives are {2,3,5,8} — cipher's primary at these K's is {2,3}, which cannot pair-product to 13. **Any 2-body cipher operator that takes only the K-drive-cipher as partner cannot recover torus_13.** This is a clean structural limit, not a tuning issue.

4. **The 28% flip-off rate is the cliff, not a gradient.** Per-bucket: CN≤6 = 0% (pristine), CN≥7_lo_sph = 61.9%. The bucket boundary is where the rule shape is incompatible with predicted-set enlargement. This is *valuable diagnostic information* for any future Form-3 (or beyond) attempt: do not expand the predicted set in lo_sph without simultaneously relaxing the match-direction.

5. **The scramble-null result on Gate 2 places a strong constraint on the toroidal-2body hypothesis from finding 91.** The intuition there (torus has π₁(T²) = ℤ × ℤ, natively 2-body) is not testable via the K-pair primary-cipher-product overlap measure used here. A different 2-body operator (e.g., one that uses topology-derived rather than K-drive-derived partners) would be the next candidate.

---

## Caveats / honesty discipline

1. **Form 2 was the simplest of three pre-registered forms.** Per `[[feedback_cipher_no_corrections]]`, all three were committed in advance. Form 1 (set intersection) and Form 3 (non-commutative K-nacci recurrence) remain pre-registered but UNTESTED in this run. Form 1 would not produce composite-prime harmonics by construction (intersection stays within the primary basis), so it cannot mechanistically explain the {3,9} recovery — explicitly known before this test, which is why Form 2 was the primary. Form 3 remains the most promising fallback but requires a dataset with the algebraic structure to test (non-commutative pair behavior). Neither was opportunistically run after seeing Form 2's verdict.

2. **The scramble null was 10 permutations only.** With n=8 toroidal partitions and 3 K_pair values, the permutation space is finite. A 10-shuffle null is a coarse instrument. A larger n (e.g., 100) might shift the null mean ±0.05; the conclusion that real ρ does not exceed null mean is robust at this magnitude but a longer null run would tighten the claim.

3. **Anchor A4 is small (n=8).** Toroidal R-15 partitions cap at 8 from finding 82's partition data. The Gate 2 verdict (whether INTERMEDIATE or HONEST_NEGATIVE after null-rejection) is statistically thin. A larger toroidal cohort (e.g., the ids 0..299 second-half from finding 91's follow-up #1) would strengthen the conclusion.

4. **The {3,9} signature analysis is post-hoc consistent but does NOT validate Form 2.** Finding 90 already recovered ids 324, 354 via different algebra. Form 2's parity with finding 90 on those cases is not a Form-2 win; it is "Form 2 contains finding 90 as a sub-operator on this case." The genuine test was whether Form 2 *extends beyond* finding 90, and the answer is no (0 additional recoveries).

5. **Form 2 was not tested on F87 atomic emission data.** The F87 anomaly motivated the 2-body framing in the task brief and finding 92, but the existing-data anchors here are all 3D-cavity / toroidal-cavity substrates. To test Form 2 (or any 2-body operator) on the F87 anomaly, a separate test with NIST atomic emission ratio anchors is required. Pre-registered as recommended follow-up below.

6. **The case-N bound prevented worst-case flip-off but its scope is unprincipled.** Bounding pair products by `a·b ≤ N` was a design choice in this test to avoid finding 90's blowup. The bound is arbitrary at this stage — case-N happens to be available in the per-shape data and makes physical sense as a vocabulary horizon, but a different bound (e.g., `a·b ≤ N/2` or `a·b ≤ max_observed_harmonic`) would change the result quantitatively. This is a tunable parameter, and tunable parameters in cipher rules are a `[[feedback_cipher_no_corrections]]` warning sign. Reported transparently.

7. **No independent replication.** Single agent, single run. Per discipline, this is a first-pass finding; promotion to any framework status requires audit or independent rerun.

---

## Follow-up

1. **DO NOT escalate to Form 3 silently.** The pre-registered trigger required visible non-commutative asymmetry in the data, which the existing anchors cannot show. If user motivates Form 3, write a separate pre-registered test with a dataset capable of resolving commutativity.

2. **DO NOT run Form 1 post-hoc as a substitute test.** Form 1 (set intersection) was pre-registered as a candidate but cannot explain the {3,9} signal by construction. Running it now would be confirmation-fishing.

3. **Open question: F87 atomic emission 2-body test.** The finding 92 anomaly (bound atoms = cyclic but cipher native vocabulary fails) is the most informative outstanding 2-body test target. If atoms are 2-body (electron + nucleus, or atom + photon), a 2-body cipher operator on NIST atomic emission line ratios *might* recover cipher's anti-direction signal there. Pre-register before running. Anchors: F87's existing NIST data + Schwerdtfeger-Nagle polarizability (F88).

4. **Toroidal n=18 R-15 full-cohort test.** Finding 91 noted the BOX-2 ids 0..299 sweep should add toroidal cases. When that lands, re-run Anchor A4 with the larger n. If the real ρ stays at-or-below scramble mean across the larger cohort, Form 2 on the K-pair axis is definitively HONEST_NEGATIVE. If it rises, the small-n null artifact reading flips.

5. **lo_sph match-rule relaxation as a separate test.** Both finding 90 and this finding identify the lo_sph `predicted.issubset(observed)` cliff as the failure mode for predicted-set enlargement. A pre-registered test of the relaxed rule (e.g., "primary OR secondary covers observed" replacing the strict subset) would isolate this single design choice. Companion to the gap inventory.

6. **Update `[[project_cipher_v13_gap_inventory]]`** — add Form 2 set-product Cartesian (with case-N bound) as a falsified candidate. The {3,9} recovery is captured by both finding 90 and Form 2 but neither extends beyond it.

7. **Update `[[project_paired_cipher_emitter_receiver]]` memory bookmark** — note this first formal test outcome. Form 1 (intersection-based, the bookmark's original Form) remains untested. Form 2 (set-product) returned FORM2_HONEST_NEGATIVE on existing 3D-cavity + toroidal anchors. Both gates failed.

8. **Do NOT yet commit a new memory bookmark for finding 97.** Per `[[feedback_intellectual_honesty_first]]`, HONEST_NEGATIVE on a small-sample first-pass test is direction-finding, not a load-bearing claim. The finding stays in the finding-doc record; memory promotion is user discretion.

---

## Sources

### Internal data
- `[[ref:analyses_cipher_v12_5_full_cohort_catalog_misses]]` — `analyses/cipher_v12_5_full_cohort/catalog_misses.json`, n=34
- `[[ref:analyses_cipher_v12_5_full_cohort_per_shape]]` — `analyses/cipher_v12_5_full_cohort/per_shape.json`, n=298 (264 matched)
- `[[ref:analyses_t14_partition_by_topology_kjump_signed_revival]]` — `analyses/t14_partition_by_topology_kjump/signed_revival.json`, 8 toroidal partitions
- `[[ref:websites_geometric_library_master]]` — `websites/prometheusresearch.tech/geometric-library/data/master.json`, 18 toroidal shapes

### Internal cross-references
- `[[ref:75_cipher_v12_5_full_cohort_300_599]]`
- `[[ref:90_v13_composite_prime_extension_first_test]]` — ablation comparison
- `[[ref:91_toroidal_cipher_v12_5_match_rate]]` — motivating π₁(T²) 2-body interpretation
- `[[ref:92_cycle_closure_hypothesis_first_pass]]` — F87 anomaly motivating multi-body
- `[[ref:project_paired_cipher_emitter_receiver]]` — Form 1 source (untested in this finding)
- `[[ref:project_chebyshev_knacci_recurrence_bridge]]` — Form 3 source (untested in this finding)
- `[[ref:project_cipher_v12_perspective_91]]` — bucket scheme
- `[[ref:project_cipher_v13_gap_inventory]]` — falsified-candidates tracking
- `[[ref:feedback_cipher_no_corrections]]`
- `[[ref:feedback_cipher_native_language_in_tests]]`
- `[[ref:feedback_findings_documentation_protocol]]`
- `[[ref:feedback_analysis_documentation_protocol]]`
- `[[ref:feedback_falsifiers_are_direction_not_failure]]`
- `[[ref:feedback_intellectual_honesty_first]]`

### Test description (pre-registered)
- `tests/test_2body_cipher_operator_description.md` — locked at write-time 2026-05-19, this finding scores against its locked gates without edits.

### External / bibliography
No new external citations. All cited prior findings carry their own bibliographies.

---

## Data provenance

- **Run date:** 2026-05-19
- **Compute environment:** local Python 3, no Hetzner sim run; works on existing v12.5 + v13 + R-15 + master.json data only
- **Script:** `analyses/cipher_2body_operator/cipher_2body_form2.py`
- **Output dir:** `analyses/cipher_2body_operator/`
- **Files:**
  - `summary.json` (all three anchors + verdict)
  - `per_case_finding_75_misses.json` (n=34)
  - `per_case_finding_75_matched.json` (n=264)
  - `per_partition_toroidal_R15.json` (n=8)
- **Pre-registered gates:** `tests/test_2body_cipher_operator_description.md` (write-time 2026-05-19; not edited post-run)
- **Author:** Claude (Opus 4.7 1M context) under user (Jonathan Shelton) directive

---

**Net.** First formal 2-body cipher operator test returns FORM2_HONEST_NEGATIVE. Form 2 (set-product Cartesian, P1 self-pair ∪ P2 octave, with case-N bound) recovers exactly the same 4 cases finding 90 recovers (no additional recoveries on the remaining 32 misses), with 28.0% flip-off on v12.5-matched controls (gate ≤10% VALIDATED; ≤25% INTERMEDIATE; both failed). Toroidal R-15 Spearman correlation 0.358 raw meets INTERMEDIATE threshold but the pre-registered scramble null mean (0.371) exceeds the real ρ — null-rejected. The case-N bound did successfully drop flip-off 13 points from finding 90 (41.3% → 28.0%), validating that mechanism but not clearing the gate. Form 3 fallback NOT automatically triggered (commutativity-testing data not present in existing anchors). Recommended next: separate pre-registered test of Form 2 on F87 atomic emission ratio data (the actual motivating anomaly from finding 92); lo_sph match-rule relaxation as an isolated test; toroidal R-15 re-run on full cohort once BOX-2 ids 0..299 land. **The 2-body cipher operator class remains open as a research direction — Form 2 is just the simplest member of the class, and it fails. This is information, not failure.**
