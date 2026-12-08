# Finding 90: Cipher v13 Composite-Prime Vocabulary Extension - First Empirical Test

**Status:** **HONEST_NEGATIVE** on all three miss-list datasets (joint 4/38 = 10.5% recovery). False-positive flip-off rate is 109/264 = **41.3%** on v12.5-correctly-matched controls, **>4x the pre-registered 10% gate**. The composite-prime extension is **the wrong rule** under the divides-or-equals applies-rule.

**Companion:** Finding 75 (full cohort v12.5 validation 88.6%), Finding 81 (F-BUB-1 84.6%), Finding 76 (F-CYM-1 60.0%). This test extends those misses with the v13 candidate rule.

**Discipline:** Per `[[feedback_cipher_no_corrections]]`, every prior attempt to impose corrections on the cipher has REDUCED accuracy. This test extends that pattern with high confidence: the composite-prime extension under the most natural applies-rule (divides-or-equals) does not recover misses AND over-fires on cases the cipher already gets right. Confirms the cipher should stay at v12.5 vocabulary. Per `[[feedback_falsifiers_are_direction_not_failure]]`, this HONEST_NEGATIVE is preserved as a direction-finder, not a failure: it tells us a single divides-or-equals composite rule is the wrong form; if v13 is to recover the misses, the rule has to be structurally different (suggested directions in Follow-Up).

## Headline Numbers

| Dataset | Recovery | False-positive (flip-off) | Verdict |
|---|---|---|---|
| Finding 75 misses (n=34) | 4/34 = **11.8%** | 109/264 = **41.3%** | HONEST_NEGATIVE |
| F-BUB-1 misses (n=2) | 0/2 = **0.0%** | 109/264 = **41.3%** | HONEST_NEGATIVE |
| F-CYM-1 misses (n=2) | 0/2 = **0.0%** | 109/264 = **41.3%** | HONEST_NEGATIVE |
| JOINT (n=38) | 4/38 = **10.5%** | 109/264 = **41.3%** | HONEST_NEGATIVE |

Recovery gate: >=50%. False-positive gate: <=10%. Both gates failed by >4x.

## Reproducibility Parameters

| Parameter | Value | Source |
|---|---|---|
| Primary vocabulary | {2, 3, 5, 7, 11, 13} | cipher v12.5 (finding 75) |
| Composite vocabulary | {4,6,9,10,14,15,21,22,25,26,33,35,39,49,55,65,77,91,121,143,169} | 2-prime products of primary, <=200 |
| Composite arity | 2 (pairs with repetition) | this test (script default) |
| Composite max N | 200 | this test (script default) |
| Sphericity threshold | 0.95 | cipher v12.5 (unchanged) |
| Recovery gate | >=50% | pre-registered in this test |
| False-positive gate | <=10% | pre-registered in this test |
| Applies-rule | c in vocab AND (N%c==0 OR N==c) | natural divides-or-equals; pre-registered |
| Match rule (CN<=6) | observed.issubset(v13_pred) AND observed nonempty | extends v12.5 |
| Match rule (CN>=7_hi_sph) | v13_pred AND observed nonempty intersection AND observed.issubset(v13_pred) | stricter than v12.5's {3,5}-only |
| Match rule (CN>=7_lo_sph) | v13_pred.issubset(observed) AND v13_pred nonempty | identical structure to v12.5 |
| Datasets | finding 75 misses (n=34), F-BUB-1 misses (n=2), F-CYM-1 misses (n=2) | per Sources |
| False-positive control | v12.5-matched finding-75 cases (n=264) | per_shape.json filtered match_vs_catalog=True |

## Method

### Composite-prime vocabulary construction

Build the secondary vocabulary as all unordered pairs (with repetition) of primary-vocab primes whose product is <=200, minus the primary vocabulary itself:

```
PRIMARY = {2, 3, 5, 7, 11, 13}
COMPOSITE = {p*q : p,q in PRIMARY, p*q <= 200} - PRIMARY
         = {4, 6, 9, 10, 14, 15, 21, 22, 25, 26, 33, 35, 39, 49, 55, 65, 77, 91, 121, 143, 169}
```

### v13 predicted set

For a case with coordination number N and sphericity sph:

```
primary_pred = predict_v12_5(N, sph)   # unchanged v12.5 logic
secondary_pred = {c in COMPOSITE : c divides N OR c equals N}
v13_pred = primary_pred UNION secondary_pred
```

The `divides-or-equals` applies-rule is the natural symmetric form: a composite c "applies" to case N if either N is a multiple of c (geometric factor) or N itself IS the composite under test (case where the composite is the literal N). Examples:
- N=10 (5-prism, 5-antiprism): primary={3,5}, secondary={10}, v13={3,5,10}
- N=14 (7-prism, 12-dipyramid): primary={3,5} or {7}, secondary={14}, v13 enlarges accordingly
- N=18 (9-prism): primary={3,5}, secondary={6,9}, v13={3,5,6,9}
- N=24 (24-cell, 12-prism): secondary={6,12 not in vocab, 9 doesn't divide 24} = {6} for divides

### Match rules

Bucket-aware, extending v12.5's three-bucket rule with the v13 predicted set. The CN<=6 and CN>=7_lo_sph buckets retain identical structure (observed.issubset(predicted) and predicted.issubset(observed) respectively, with predicted now = v13_pred). The CN>=7_hi_sph bucket's v12.5 rule is asymmetric ({3,5}.issubset(observed) only); for v13 we use a stricter symmetric extension: both (v13_pred AND observed nonempty intersection) AND (observed.issubset(v13_pred)) - so v13 can only ADD passes, never remove them, relative to v12.5 in this bucket.

### Datasets

- **Finding 75 misses (n=34):** loaded from `cipher_v12_5_full_cohort/catalog_misses.json`. All 34 catalog-axis misses from the BOX-2 second-half sweep (ids 300..599, n=298 total). Buckets: 25 CN>=7_hi_sph (prism/antiprism h=0.7 family + truncated archimedeans + tesseract/16cell/24cell), 6 CN>=7_lo_sph (dipyramids), 3 CN<=6 (helix_6).
- **F-BUB-1 misses (n=2):** loaded from `f_bub_1_cipher_bubble_shape_mode/per_case.json`, encoding_A, filtered cipher_match=False. Both are bubble shape-mode n=5 cases (Dollet 2008 n=5, Cattaneo 2024 wall_n5).
- **F-CYM-1 misses (n=2):** loaded from `f_cym_1_chladni/per_plate.json`, filtered match=False. Pentagon (n=5) and circle (m up to 5 in first 5 modes).
- **False-positive control (n=264):** loaded from `cipher_v12_5_full_cohort/per_shape.json`, filtered match_vs_catalog=True. The 264 v12.5-correctly-matched shapes from finding 75's 298-shape full cohort.

### Output script

`analyses/cipher_v13_composite_prime_first_test/cipher_v13_composite_prime_extension.py` (this finding's source script; see Reproducibility table for default flags). Outputs `summary.json`, `per_case_finding_75.json`, `per_case_f_bub_1.json`, `per_case_f_cym_1.json`, `false_positive_flipped_off.json`, `run.log`.

## Results

### Recovery on miss-lists

```
finding 75 (n=34): recovered  4, still miss 30 -> 11.8%
F-BUB-1    (n= 2): recovered  0, still miss  2 ->  0.0%
F-CYM-1    (n= 2): recovered  0, still miss  2 ->  0.0%
JOINT      (n=38): recovered  4                -> 10.5%
```

The 4 finding-75 recoveries are all in CN>=7_hi_sph bucket:

| ID | N | Topology | Observed | v12.5 pred | v13 secondary | v13 pred | Recovery mechanism |
|---|---|---|---|---|---|---|---|
| 312 | 10 | antiprism_5fold | {5} | {3,5} | {10} | {3,5,10} | observed {5} already in v12.5; this is a hi_sph rule extension, not a vocabulary win |
| 324 | 18 | antiprism_9fold | {3,9} | {3,5} | {6,9} | {3,5,6,9} | 9 added to vocab, now observed.issubset(v13_pred) |
| 342 | 10 | prism_5fold | {5} | {3,5} | {10} | {3,5,10} | same as 312 |
| 354 | 18 | prism_9fold | {3,9} | {3,5} | {6,9} | {3,5,6,9} | same as 324 |

**Reading:** ids 312 and 342 are recoveries due ONLY to my CN>=7_hi_sph match-rule change (the v12.5 rule {3,5}.issubset(observed) was the failure; under v13's symmetric rule, observed={5} subset of {3,5,10} passes). These would also "recover" if I just symmetrised v12.5's hi_sph rule without adding any composites. So only ids 324 and 354 are genuine composite-vocabulary wins. The genuine composite-vocabulary recovery rate is **2/34 = 5.9% on finding 75**.

### Per-bucket recovery (finding 75)

| Bucket | Recovered | Total | Rate |
|---|---|---|---|
| CN>=7_hi_sph | 4 | 25 | 16.0% |
| CN>=7_lo_sph | 0 | 6 | 0.0% |
| CN<=6 | 0 | 3 | 0.0% |

### Per-topology recovery (finding 75, all 27 topologies)

`prism_5fold`, `antiprism_5fold`, `prism_9fold`, `antiprism_9fold` each 1/1. All other 23 topologies 0/n. In particular every topology with N=2k (k an odd prime in {5,7,11,13}) - dipyramid_12fold, prism_6fold, antiprism_6fold, prism_7fold, antiprism_7fold, prism_8fold, antiprism_8fold, prism_10fold, antiprism_10fold, prism_11fold, antiprism_11fold, prism_12fold, antiprism_12fold - fails recovery despite the composite vocabulary containing 14=2*7, 22=2*11, 26=2*13.

### F-BUB-1 misses (n=2)

Both observed_n=5 cases. Under cipher v12.5 encoding (cipher_input_N=observed_n=5, sphericity=1.0), bucket=CN<=6. Primary predict={2,3}. Secondary applicable to N=5: empty (composite vocabulary has no entry that divides 5 or equals 5). v13 prediction unchanged from v12.5 - **the rule structurally cannot recover these cases under the divides-or-equals applies-rule**, because the observed harmonic 5 IS the primary prime and the case-N happens to equal 5 itself.

This is the same mechanism as F-CYM-1 misses below.

### F-CYM-1 misses (n=2)

- Pentagon: N=5, sphericity=1.0, bucket=CN<=6, primary={2,3}, secondary (applies to N=5) = empty, v13={2,3}. Observed={2,3,5}, contains 5 outside v13. STILL MISS.
- Circle: N=1, sphericity=1.0, bucket=CN<=6, primary={2,3}, secondary (applies to N=1) = empty (no composite divides 1 or equals 1 in the vocab), v13={2,3}. Observed={2,3,5}. STILL MISS.

### False-positive flip-off control (CRITICAL HONESTY CHECK)

```
v12.5-matched control n=264
v13 FLIPPED OFF (was matched, now miss): 109 / 264 = 41.3%  (gate <= 10%, FAILED by 4x)
v13 extended set but still matched     :  39 / 264 = 14.8%
v13 unchanged from v12.5               : 116 / 264
```

109 of 264 cases that v12.5 correctly classifies are broken by v13. This is **>4x the pre-registered 10% false-positive gate**. All but one flip-off (108/109) occur in the CN>=7_lo_sph bucket, where the match rule is `predicted.issubset(observed)`: enlarging predicted with composites that the observed harmonic set lacks immediately fails the subset-containment.

**Examples:**
- id 308 (4-Antiprism h=0.3): N=8, sph=0.59, bucket=CN>=7_lo_sph. v12.5 pred={2} subset observed={2}: MATCH. v13 pred={2,4} not subset observed={2}: MISS.
- id 314 (6-Antiprism h=0.3): N=12, sph=0.59. v12.5={3} subset {2,3}: MATCH. v13={3,4,6} not subset {2,3}: MISS.
- id 317 (7-Antiprism h=0.3): N=14, sph=0.59. v12.5={7} subset {7}: MATCH. v13={7,14} not subset {7}: MISS.

The pattern is unambiguous: every low-sphericity case that observed only the primary prime gets broken when v13 mandatorily adds composites the substrate didn't produce.

### Verdicts

| Test | Verdict | Reason |
|---|---|---|
| finding 75 alone | HONEST_NEGATIVE | rec=11.8% < 50%, fp=41.3% > 10% |
| F-BUB-1 alone | HONEST_NEGATIVE | rec=0.0% < 50% |
| F-CYM-1 alone | HONEST_NEGATIVE | rec=0.0% < 50% |
| JOINT | HONEST_NEGATIVE | rec=10.5% < 50%, fp=41.3% > 10% |

## Two-Context Interpretation

### Confirmatory context (what this finding validates)

1. **The historical pattern continues.** `[[feedback_cipher_no_corrections]]` says: every prior attempt to impose corrections on the cipher REDUCED accuracy. This v13 candidate is no exception. 41.3% of v12.5-correct cases break under the v13 rule; the cipher is structurally fragile to vocabulary inflation under the divides-or-equals applies-rule.
2. **The boundary at finding 75's CN>=7_hi_sph prism/antiprism h=0.7 family is NOT a vocabulary problem.** The composite vocabulary contains 14=2*7, 22=2*11, 26=2*13 (the products visible in 7-prism, 11-prism, 13-prism) but these don't recover the misses because the observed harmonics in those cases are the unproduct primary primes themselves (7, 11, 13), and the v13 rule asymmetrically extends predicted not observed. The boundary is mechanistic: prism/antiprism h=0.7 with N=2k for k in {7,11,13} report observed = {k} OR {2}, never {2k}, so the composite extension provides no traction. **This is informative about the substrate, not the cipher.**
3. **The bubble n=5 and Chladni pentagon misses are structurally untouchable** by divides-or-equals composite extension, because their case-N is itself a primary prime with no composite-vocab applicable. These cases need a fundamentally different rule (vocabulary on the observed axis, not the predicted axis).
4. **F-BUB-1 and F-CYM-1's "v13 fix sketch" (predicted += {first_f_dividing_N})** mentioned in their own finding docs is also incompatible with the divides-or-equals composite rule tested here. Their proposed fix would have predicted={2,3,5} for N=5 cases, which is a primary-prime extension (5 is already in primary vocab), not a composite extension. This test correctly identifies that the proposed-but-untested CN<=6 patch from those findings is on a different axis than the composite-prime extension here.

### Boundary-finding context (what this rules out)

1. **A single divides-or-equals composite-vocabulary extension is the wrong rule shape.** The CN>=7_lo_sph flip-off rate of 108/124 = 87% in that bucket alone tells us that ENLARGING the predicted set without simultaneously changing the match-direction (subset of observed) is structurally incompatible with the cipher's existing logic. If v13 is to recover misses, EITHER:
   (a) the match rule must change (e.g., "primary OR secondary covers observed", weakening predicted.issubset(observed)), OR
   (b) the secondary axis must apply only when primary fails (gate-and-fallback architecture, not always-on union).
2. **The h=0.7 prism/antiprism boundary needs an orthogonal mechanism, not vocabulary.** Per finding 75 (28% catalog match on CN>=7_hi_sph), the failure is a sphericity-classification miscalling: h=0.7 prisms have geometric sphericity=0.99 (above threshold) but their observed harmonics behave like CN>=7_lo_sph. The fix candidate is a **sphericity-threshold adjustment** or **family-aware classifier**, not vocabulary extension. Pre-register only if a separate test motivates it.
3. **The bubble/Chladni n=5 boundary needs a different rule entirely.** Both findings 81 and 76 already noted the proposed fix is "add first_f_dividing_N to CN<=6 prediction", which is a primary-prime extension on the predicted axis, not composite. That fix - if pre-registered separately - is the next test in this lineage, not this one.

## Sources

### Internal data sources

- `[[ref:analyses_cipher_v12_5_full_cohort_catalog_misses]]` - finding 75 miss list (n=34). Path: `prometheus_research_group/geometric_wave_compute/analyses/cipher_v12_5_full_cohort/catalog_misses.json`.
- `[[ref:analyses_cipher_v12_5_full_cohort_per_shape]]` - finding 75 per-shape results, used for the v12.5-matched control (n=264). Path: `prometheus_research_group/geometric_wave_compute/analyses/cipher_v12_5_full_cohort/per_shape.json`.
- `[[ref:analyses_f_bub_1_per_case]]` - F-BUB-1 per-case results, encoding A, filtered cipher_match=False (n=2). Path: `prometheus_research_group/geometric_wave_compute/analyses/f_bub_1_cipher_bubble_shape_mode/per_case.json`.
- `[[ref:analyses_f_cym_1_per_plate]]` - F-CYM-1 per-plate results, filtered match=False (n=2). Path: `prometheus_research_group/geometric_wave_compute/analyses/f_cym_1_chladni/per_plate.json`.
- `[[ref:websites_geometric_library_master]]` - catalog of cipher harmonics per shape (master.json). Path: `websites/prometheusresearch.tech/geometric-library/data/master.json`.

### Internal cross-references

- `[[ref:project_cipher_v12_perspective_91]]` - cipher v12 native domain claim (91/107 ALL on training cohort).
- `[[ref:project_cipher_v13_gap_inventory]]` - tracking inventory of v12.5 limitations; this test explicitly addresses the "composite-prime products absent from primary vocabulary" item.
- `[[ref:feedback_cipher_no_corrections]]` - the operational discipline this test was forced to confront and which it confirms.
- `[[ref:feedback_cipher_native_language_in_tests]]` - used cipher-native (catalog-harmonic, predicted-set) features only; no period/block/shell/HF controls.
- `[[ref:feedback_findings_documentation_protocol]]` - this doc's structure.
- `[[ref:feedback_analysis_documentation_protocol]]` - reproducibility table + specific numbers.
- `[[ref:feedback_falsifiers_are_direction_not_failure]]` - HONEST_NEGATIVE preserved as direction-finder.
- `[[ref:75_cipher_v12_5_full_cohort_300_599]]` - source of finding-75 miss list.
- `[[ref:76_f_cym_1_chladni_falsifier]]` - F-CYM-1 finding.
- `[[ref:81_f_bub_1_cipher_bubble_shape_mode]]` - F-BUB-1 finding.

### External / bibliography

No new external citations. All cited prior findings carry their own bibliographies.

## Follow-Up

This HONEST_NEGATIVE closes the "divides-or-equals composite-vocabulary" candidate cleanly. Three directions the data points us in:

1. **DO NOT pursue divides-or-equals composite extension further.** The 41.3% false-positive flip-off rate is a definitive failure mode for that rule shape. Add to `[[project_cipher_v13_gap_inventory]]` under "candidates falsified": *divides-or-equals composite vocabulary with always-on union*.

2. **Test the F-BUB-1/F-CYM-1 proposed primary-prime CN<=6 patch in a separate pre-registered test.** Both findings 81 and 76 sketched a fix on the predicted axis (add first_f_dividing_N to CN<=6 prediction). This is a different rule than what was tested here. Pre-register it separately if user decides to pursue; expected impact: +1 on F-CYM-1 pentagon (5 enters predicted), no change on F-BUB-1 (case-N=5 is already a primary prime), zero impact on finding 75 (which has its misses in CN>=7 buckets, not CN<=6).

3. **Test the prism/antiprism h=0.7 sphericity-threshold issue as a separate boundary probe.** 18/25 of finding 75's CN>=7_hi_sph misses are this family. Geometric sphericity = 0.99 misclassifies these as CN>=7_hi_sph when their observed harmonics behave like CN>=7_lo_sph. Candidate: a family-aware classifier or a kinetic-undercooling-style adjustment (similar to the cipher_v12.5 sphericity-split itself). Pre-register only if user motivates.

4. **DO NOT pursue gate-and-fallback architecture (apply composite only when primary fails) without separate pre-registration.** That would be a different test and is on the v13 gap inventory's "candidates not yet tested" list. Don't bundle it into a retroactive fix to this test.

## Data Provenance

- Run date: 2026-05-19
- Compute environment: local Python 3, no Hetzner sim run; works on existing v12.5 analysis outputs only
- Script: `analyses/cipher_v13_composite_prime_first_test/cipher_v13_composite_prime_extension.py`
- Output dir: `analyses/cipher_v13_composite_prime_first_test/`
- Files: `summary.json`, `per_case_finding_75.json`, `per_case_f_bub_1.json`, `per_case_f_cym_1.json`, `false_positive_flipped_off.json`, `run.log`
- Author: Claude (Opus 4.7 1M context) under user (Jonathan Shelton) directive

**Net.** v13 composite-prime extension under the divides-or-equals applies-rule fails HONEST_NEGATIVE: 10.5% joint recovery (gate >=50%, fails by >4x) AND 41.3% false-positive flip-off (gate <=10%, fails by >4x). The cipher's terrain again resists corrections. Per `[[feedback_cipher_no_corrections]]`, this is the expected outcome; per `[[feedback_falsifiers_are_direction_not_failure]]`, it sharpens v13 search direction by ruling out the most natural composite-vocabulary form. Cipher stays at v12.5.
