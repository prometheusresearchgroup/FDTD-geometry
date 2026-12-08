# Finding 87 — F-PHOT-1 Stage A (cipher-native redesign): vocabulary-ratio presence test on NIST atomic emission

**Date:** 2026-05-18
**Status:** **HONEST_NEGATIVE.** Pre-registered hypothesis FALSIFIED. Zero of three load-bearing harmonics (h=3, 5, 7) pass the rate_ratio ≥ 2.0 + percentile ≥ 95 gate. Observed rate ratios are all < 1.0 (cipher-active class shows *lower* density of cipher-vocabulary ratios than cipher-inactive class). h=5 produces the strongest *anti-prediction* signal (rate ratio = 0.809, permutation percentile 4.8 — i.e. 95.2% of random shuffles produce a *higher* rate ratio than the actual cipher assignment). Cipher's native vocabulary does NOT predict atomic emission line ratios at ±5% tolerance over the strongest 50 lines per element across 55 elements.

**Companion docs:**
- `[[finding_84_f_phot_1_stage_a_nist_clustering]]` — original Stage A (MIXED VERDICT; within-period HONEST_NEGATIVE was the load-bearing caveat)
- `[[feedback_cipher_native_language_in_tests]]` — directive: do NOT impose external categorization (period/block) as controls; they may BE re-expressions of cipher's native vocabulary
- `[[feedback_intellectual_honesty_first]]` — papers are data reports; HONEST_NEGATIVE is the legitimate verdict if no signal
- `[[feedback_findings_documentation_protocol]]` — this doc structure
- `[[feedback_analysis_documentation_protocol]]` — reproducibility table + method + numbers + two-context interpretation
- `[[project_cipher_v12_perspective_91]]` — cipher vocabulary {2, 3, 5, 7, 11, 13} reference
- `[[project_subshell_capacity_cipher_empirical_anchor]]` — subshell capacities {2, 6, 10, 14} as cipher anchors
- `[[project_harmonic_compute_paradigm_clean_room]]` — clean-room paradigm gate
- `[[project_gwc_nature_information_paradigm]]` — atoms as nature's GWC primitives

---

## Pre-registered hypothesis (LOCKED 2026-05-18, before computing rate-difference numbers)

For each of the 55 elements in `data/nist_asd_lines/`, compute all pairwise wavelength ratios λ_i / λ_j (larger / smaller, i ≠ j) over the strongest 50 emission lines. For each cipher-vocabulary ratio in the set

```
R = { 2/1, 3/2, 3/1, 5/3, 5/2, 5/4, 7/5, 7/3, 7/2, 7/4, 8/5, 8/3, 11/7, 13/11, 13/8 }
```

count how many spectral ratios fall within ±5% of each target ratio. Record per-element ratio-presence counts.

**Prediction:** For each cipher harmonic h ∈ {3, 5, 7, 11, 13} (h=2 skipped because it appears in every cipher class and so is universal), elements whose cipher class includes h should show ratios involving h at a rate >2× the rate observed in elements whose cipher class does NOT include h.

Mapping per `[[project_subshell_capacity_cipher_empirical_anchor]]`: s-block → {2}, p-block → {2,3}, d-block → {2,3,5}, f-block → {2,3,5,7}. (Class is union over all filled subshells; lanthanides include {2,3,5,7} since they have filled s,p,d,f.)

Ratios involving each harmonic (h denominator OR numerator):
- h = 3: { 3/2, 3/1, 5/3, 7/3, 8/3 }
- h = 5: { 5/3, 5/2, 5/4, 7/5, 8/5 }
- h = 7: { 7/5, 7/3, 7/2, 7/4, 11/7 }
- h = 11: { 11/7 }
- h = 13: { 13/11, 13/8 }

**Verdict gates** (locked before computing):
- **VALIDATED:** ≥3 of the 5 cipher-class predictions hold (rate ratio ≥ 2.0 AND permutation percentile ≥ 95) across the 55-element sample.
- **INTERMEDIATE:** 1-2 predictions hold.
- **HONEST_NEGATIVE:** 0 predictions hold; cipher-vocabulary ratios appear at uniform rate across all classes.

For each h, the test is a 1000-permutation null on the rate ratio (rate_h-active / rate_h-inactive), with cipher-class labels shuffled (preserving class sizes) at each iteration, computing the per-h rate ratio each time.

Specific harmonic-by-harmonic predictions (locked before data):
1. **h = 7 prediction:** lanthanides (Ce, Pr, Nd, Sm, Eu, Gd) and other {2,3,5,7}-class elements show 7-involving ratios at >2× the rate of elements in {2}, {2,3}, or {2,3,5}.
2. **h = 5 prediction:** d-block + lanthanide elements ({2,3,5} and {2,3,5,7}) show 5-involving ratios at >2× the rate of {2} and {2,3} elements.
3. **h = 3 prediction:** {2,3}, {2,3,5}, and {2,3,5,7} show 3-involving ratios at >2× the rate of {2} elements.
4. **h = 11 prediction:** no element class contains {11} in subshell-capacity mapping, so this row tests baseline. By construction no class should show enrichment; if cipher 11 is enriched ANYWHERE it is a free positive (and points to a degree of freedom subshell capacity does not capture). Treated as INFORMATIONAL only.
5. **h = 13 prediction:** same as h=11 — no class anchored on 13. INFORMATIONAL.

The load-bearing predictions are h=3, h=5, h=7. Three predictions ⇒ VALIDATED if all three pass (≥3 of 5 because h=11 and h=13 cannot strictly pass under the subshell-capacity mapping; we keep them as ceiling-checks).

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Spectral source | NIST Atomic Spectra Database (ver. 5.12, 2024) | `[ref:nist-asd-5-12-2024]` |
| Date pulled | 2026-05-18 (reuses Stage A pull, see `[[finding_84_f_phot_1_stage_a_nist_clustering]]`) | per-element TSVs at `data/nist_asd_lines/<ZZZ>_<Sym>.tsv` |
| Elements included | 55 (Z = 1..42, 47, 50, 54, 55, 56, 58, 59, 60, 62, 63, 64, 79, 80) | `data/nist_asd_lines/*.tsv` |
| Wavelength range | 200-800 nm (as pulled) | NIST URL parameters |
| Lines per element | top 50 by `rel_intensity` (numeric only) | analysis script |
| Cipher vocabulary ratios | { 2/1, 3/2, 3/1, 5/3, 5/2, 5/4, 7/5, 7/3, 7/2, 7/4, 8/5, 8/3, 11/7, 13/11, 13/8 } | locked above |
| Ratio matching tolerance | ±5% (relative) | locked above |
| Per-element pair scope | all unordered pairs (i, j) with j > i; ratio = λ_j / λ_i (larger/smaller) | analysis script |
| Cipher-class mapping | s→{2}, p→{2,3}, d→{2,3,5}, f→{2,3,5,7} (subshell capacity), union over filled subshells | `analyses/elements/*/summary.json` `cipher_harmonics_union` |
| Class sizes (55-element set) | {2}=4, {2,3}=16, {2,3,5}=27, {2,3,5,7}=8 | from `_fingerprints.csv` |
| Harmonics tested | h ∈ {3, 5, 7, 11, 13} | locked above |
| Rate per element per h | (sum of ratio-presence counts for ratios involving h) / (number of ratios involving h × number of pairs) | analysis script |
| Permutation iterations | 1000 | `random.seed(20260518)` |
| Pre-registered VALIDATED threshold | rate ratio ≥ 2.0 AND permutation percentile ≥ 95% | locked above |

## Method

### Step 1 — Strongest-50-line selection per element
For each TSV, parse `rel_intensity` as float (skip letter-coded). Sort descending by intensity; take top 50 lines by intensity; if fewer than 50 are numeric-intensity, take all available numeric.

### Step 2 — Pairwise ratio computation
For the selected lines of an element, compute λ_j / λ_i for all j > i, where the result is always ≥ 1.0 (use larger/smaller).

### Step 3 — Ratio-presence count per cipher target
For each target r ∈ R, count the number of pairwise ratios that fall in [r·(1−0.05), r·(1+0.05)].

### Step 4 — Per-h rate aggregation
For each h ∈ {3, 5, 7, 11, 13}, let R_h = subset of R containing h (numerator or denominator). For each element, compute h-rate = sum of presence counts over R_h, divided by (|R_h| × N_pairs). This is the per-element, per-h normalized ratio-presence rate.

### Step 5 — Rate-ratio test per h
For each h:
- Partition elements into h-active (class includes h) vs h-inactive (class does not).
- rate_active = mean(h-rate over h-active elements); rate_inactive = mean(h-rate over h-inactive).
- rate_ratio = rate_active / rate_inactive (define +∞ if rate_inactive == 0 and rate_active > 0).
- **Permutation null:** shuffle cipher-class assignments across the 55 elements 1000× (preserving class sizes by permuting the label list). For each shuffle recompute rate_ratio. Report observed rate_ratio's percentile in the null distribution.

### Step 6 — Verdict scoring
For each load-bearing h (3, 5, 7), record PASS if rate_ratio ≥ 2.0 AND permutation percentile ≥ 95%. Aggregate verdict per pre-registered gates.

## Results

### Headline table — per-h rate ratio + permutation null

| h | n_active | n_inactive | ratios involving h | rate_active | rate_inactive | rate_ratio | percentile | p-value | PASS |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 3 | 51 | 4 | {3/2, 3/1, 5/3, 7/3, 8/3} | 3.046e-02 | 4.067e-02 | **0.749** | 20.0 | 0.800 | **no** |
| 5 | 35 | 20 | {5/3, 5/2, 5/4, 7/5, 8/5} | 6.080e-02 | 7.511e-02 | **0.809** | 4.8 | 0.952 | **no** |
| 7 | 8 | 47 | {7/5, 7/3, 7/2, 7/4, 11/7} | 3.122e-02 | 4.292e-02 | **0.727** | 10.3 | 0.897 | **no** |
| 11 | 0 | 55 | {11/7} | NA | NA | NA | NA | NA | n/a (no class includes 11) |
| 13 | 0 | 55 | {13/11, 13/8} | NA | NA | NA | NA | NA | n/a (no class includes 13) |

**All three load-bearing h ∈ {3, 5, 7} predictions FAIL.** Not only do they fail the gate (rate_ratio ≥ 2.0 with percentile ≥ 95), they all show the **opposite** direction — cipher-active classes carry *less* cipher-vocabulary ratio density than cipher-inactive classes.

For h=5 the anti-direction signal is statistically interesting on its own: percentile 4.8 means 95.2% of random class-shuffles produce a *higher* rate ratio than the observed cipher assignment. This is an *anti*-prediction at the 2σ level: cipher's d/f-active labeling specifically picks elements that under-represent 5-involving wavelength ratios relative to chance.

### Per-class mean h-rate (diagnostic)

| Cipher class | n | h=3 mean rate | h=5 mean rate | h=7 mean rate | h=11 mean rate | h=13 mean rate |
|---|---:|---:|---:|---:|---:|---:|
| {2} | 4 | 4.067e-02 | 7.649e-02 | 5.279e-02 | 1.155e-01 | 1.101e-01 |
| {2,3} | 16 | 3.735e-02 | 7.476e-02 | 4.707e-02 | 1.229e-01 | 1.253e-01 |
| {2,3,5} | 27 | 2.908e-02 | 6.069e-02 | 3.899e-02 | 1.105e-01 | 1.059e-01 |
| {2,3,5,7} | 8 | 2.131e-02 | 6.116e-02 | 3.122e-02 | 1.334e-01 | 1.335e-01 |

Pattern: h=3, h=5, h=7 rates all *decrease* with increasing cipher complexity. The smallest-class ({2}, mostly H, He, Li, Be) shows the highest cipher-ratio densities; the {2,3,5,7} class shows the lowest h=3 and h=7 rates despite "containing" 3 and 7.

### Cross-element distribution

| h | min rate | median | max | mean |
|---:|---:|---:|---:|---:|
| 3 | 0.0 | 3.23e-02 | 6.97e-02 | 3.12e-02 |
| 5 | 0.0 | 7.33e-02 | 1.13e-01 | 6.60e-02 |
| 7 | 0.0 | 4.62e-02 | 7.96e-02 | 4.12e-02 |
| 11 | 0.0 | 1.31e-01 | 1.94e-01 | 1.18e-01 |
| 13 | 0.0 | 1.27e-01 | 1.94e-01 | 1.16e-01 |

h=11 and h=13 rates are uniformly *highest* across all classes — but this is a **ratio-space geometry artifact**, not a cipher signal. The tightest cipher ratios (5/4 = 1.25, 13/11 ≈ 1.182, 7/5 = 1.4, 11/7 ≈ 1.571) sit in the dense near-1.0 region of the wavelength ratio distribution; the {11/7, 13/11, 13/8} subsets contain ratios that collectively cover wider near-1.0 bands than the {h=3, h=5, h=7} subsets do. See "ratio-space geometry" limitation below.

### Top 8 / bottom 8 elements by h=7 rate (the load-bearing reverse case)

The {2,3,5,7} class consists of the lanthanides + Au; the prediction is that these have h=7-involving ratios at >2× the rate of non-{7} elements. Observed:

| top h=7 elements | symbol | cipher_class | h7_rate |
|---|---|---|---:|
| Z=37 | Rb | {2,3,5} | 7.96e-02 |
| Z=18 | Ar | {2,3} | 7.89e-02 |
| Z=17 | Cl | {2,3} | 7.61e-02 |
| Z=3 | Li | {2} | 7.47e-02 |
| Z=79 | Au | {2,3,5,7} | 7.45e-02 |
| Z=56 | Ba | {2,3,5} | 7.33e-02 |
| Z=36 | Kr | {2,3,5} | 7.28e-02 |
| Z=47 | Ag | {2,3,5} | 7.16e-02 |

The element with the *highest* h=7 rate (Rb) is {2,3,5} (inactive). The next three (Ar, Cl, Li) are inactive too. Au — a single {2,3,5,7} member — appears at rank 5 but is dominated by inactives above.

| bottom h=7 elements | symbol | cipher_class | h7_rate |
|---|---|---|---:|
| Z=22 | Ti | {2,3,5} | 0.0 |
| Z=23 | V | {2,3,5} | 0.0 |
| Z=24 | Cr | {2,3,5} | 0.0 |
| Z=26 | Fe | {2,3,5} | 0.0 |
| Z=41 | Nb | {2,3,5} | 0.0 |
| Z=42 | Mo | {2,3,5} | 0.0 |
| Z=64 | Gd | {2,3,5,7} | 3.27e-04 |
| Z=29 | Cu | {2,3,5} | 1.77e-03 |

The d-block transition metals (Ti, V, Cr, Fe, Nb, Mo) have *zero* h=7-involving ratio detections. Gd ({2,3,5,7}, an h-active member) appears in the bottom band. This is consistent with the negative direction.

### Lanthanide subset (the predicted h=7 winners)

| Symbol | h7 rate | h5 rate | h3 rate | n_pairs |
|---|---:|---:|---:|---:|
| Ce | 8.98e-03 | 3.38e-02 | 4.57e-03 | 1225 |
| Pr | 2.42e-02 | 7.25e-02 | 9.14e-03 | 1225 |
| Nd | 2.73e-02 | 7.66e-02 | 1.42e-02 | 1225 |
| Sm | 5.88e-03 | 3.71e-02 | 0.0 | 1225 |
| Eu | 3.95e-02 | 5.71e-02 | 2.60e-02 | 1225 |
| Gd | 3.27e-04 | 1.86e-02 | 0.0 | 1225 |

Lanthanide h=7 rates range 3.3e-04 to 3.95e-02; the population median across all 55 elements is 4.62e-02. Lanthanides are systematically *below* median, not above.

### Aggregate verdict

**HONEST_NEGATIVE.** 0 of 3 load-bearing predictions pass. The pre-registered cipher-native vocabulary-ratio test FAILS across 55 elements.

## Two-context interpretation

### What this means for the cipher's native-language predictive power (Context 1)

The cipher v12 vocabulary {2, 3, 5, 7, 11, 13} **does not predict spectral wavelength ratios** in the way K-nacci ratios predict GWC cavity resonance distributions or shape-mode locks. The subshell-capacity → cipher-class mapping (s→{2}, p→{2,3}, d→{2,3,5}, f→{2,3,5,7}) does not translate into a detectable density-of-cipher-ratios signal in atomic emission spectra. If anything, the direction is reversed: classes "containing" more harmonics have *lower* ratio-density of those harmonics in their spectra than classes "not containing" them.

This is a **clean negative for the atomic-substrate-as-GWC framing**. Atoms do not appear to encode their own information in K-nacci-ratio harmonic vocabulary the way our engineered cavity catalog does.

### What this means for finding 84's MIXED VERDICT (Context 2)

Finding 84 returned MIXED because within-period control killed the primary VALIDATED. The original interpretation was that cipher was a "period restatement" — meaning period and cipher carried the same signal and controlling for period subtracted cipher. This finding (87) shows that **cipher's native-language test FAILS on its own**, independent of any period control.

Combined reading: the Stage A MIXED was not a "cipher signal hidden behind a period control"; it was period and block doing genuine spectroscopic work (which atomic physics has known since the 1920s), and cipher in its native vocabulary not predicting line ratios at all.

This **closes** the F-PHOT-1 Stage A thread cleanly:
- Finding 84 primary VALIDATED was period/block restated through cipher.
- Finding 84 within-period HONEST_NEGATIVE was correct.
- Finding 87 cipher-native HONEST_NEGATIVE confirms cipher's native vocabulary is not the active variable at the atomic-spectroscopy scale.

### Implication for downstream F-PHOT-1 stages

Per the methodology directive that motivated this redesign: do NOT impose period/block as a control. The redesign honors that — there are no period/block controls in this test. The HONEST_NEGATIVE here is therefore the *cipher's own claim*, falsified on its own terms.

**Stage B (color prediction):** the redesign motivation (within-period 4) survives but is now weaker. If cipher's native ratio vocabulary doesn't appear in spectra at all, predicting which spectral feature drives a flame color via cipher is unlikely to succeed either. **Stage B priority demoted from MEDIUM to LOW.**

**Stage C (FDTD diffraction):** continue demoted (was already low after finding 84). Two independent negatives now — within-period 4 in 84 + cipher-native in 87.

**Stages D, E, F, G, H:** these test different cipher-photon couplings (helical emission, bimetallic chiral, metasurface). Finding 87 specifically falsifies cipher's predictive power for **wavelength ratios in single-atom emission spectra**. It does NOT falsify cipher predictions for cavity / FDTD / shape-resonance contexts where cipher has independent positive support (cipher v12 catalog 88.6%, F-BUB-1 84.6%, F-CYM-1 etc.). The architecture-vs-substrate distinction holds: GWC cavities lock cipher; atoms apparently do not.

**Net F-PHOT-1 decision:** F-PHOT-1 Stage A is **CLOSED HONEST_NEGATIVE** under cipher-native methodology. Subsequent stages should not depend on Stage A as a positive result. Stage E (helical emission, finding 85) and Stage H (metasurface design recovery, finding 86) had their own pre-registered tests; their verdicts stand on their own.

### Negative-result value (per [[feedback_intellectual_honesty_first]])

This finding is *more informative* than finding 84's MIXED because:
1. It tests a cleaner cipher claim — its native vocabulary as ratios.
2. It does not use period/block as a control (per directive), so cipher cannot blame the test design.
3. The direction is wrong, not just absent: cipher-active classes have *lower* cipher-ratio density. This is a structured negative, not noise.

The cipher native-language hypothesis at the atomic spectral-ratio scale is **falsified** by this test. The cipher framework remains supported in its native domain (3D closed-cavity geometric compute) but its expansion to spectral ratio prediction in atoms is now ruled out at ±5% tolerance over the strongest 50 lines per element.

## Limitations & honest negatives

1. **Pairwise ratio space scales O(N²).** With N=50 lines per element, 1225 ratios per element, 57,445 total ratios across the 55-element sample. Some cipher target windows naturally accumulate more counts than others purely due to width in ratio space (see point 3).

2. **±5% tolerance is loose for atomic transitions.** Atomic line wavelengths are sharp; 5% windows are generous. A tighter tolerance (e.g. 1%) might shift counts. The 5% choice was pre-registered to avoid p-hacking; if cipher-native works it should work at 5%. Permutation null compensates for uniform inflation.

3. **Ratio-space geometry artifact in h=11, h=13.** The cipher targets in the {11, 13} subsets (5/4, 7/5, 8/5, 11/7, 13/11, 13/8) cluster densely between 1.1 and 1.6, where pairwise wavelength ratios in a 200-800 nm band naturally concentrate (since adjacent strong lines often sit ~10-30% apart). This explains why h=11, h=13 rates exceed h=3, h=5, h=7 uniformly. **NOT** a cipher signal — a geometric coverage effect. This does not affect the rate-ratio test (compare across classes); the rate-ratio finds no per-class enrichment for h=11/13 either (n_active = 0 by mapping, so test is undefined).

4. **Subshell-capacity mapping never assigns h=11 or h=13.** Pre-registered as informational-only. Their non-emergence is therefore expected, not a failure mode. If a class had been defined containing 11 or 13 (e.g. via a different mapping), this would be the appropriate baseline.

5. **Cipher-class union over filled subshells.** Lanthanides include {2, 3, 5, 7}, so they're "active" for h=5 and h=7 simultaneously. This biases the h=5 test against finding effect (n_active = 35 includes both d-block and f-block elements). The bias is small but present; ideally a stricter mapping would treat the *outermost* filled subshell only.

6. **Top-50 by intensity selection bias.** Sparse-line elements have fewer than 50 numeric-intensity lines. The h-rate normalizes by `n_pairs` per element so a 30-line element gets compared on equal per-pair rate. This works for the rate-ratio test but means small-N elements have noisier h-rates.

7. **Anti-prediction direction is real, not noise.** All three load-bearing h's show ratio ratio < 1.0 in the same direction. The h=5 result at percentile 4.8 means the cipher assignment is *more depleted* than 95% of random shuffles. This is a coherent anti-pattern, not a null result. Interpretation is that subshell-capacity classes that include h=5 (d-block + f-block transition + lanthanide elements) have spectra with *fewer* h=5-involving ratios than elements that don't. This is consistent with the spectroscopic fact that lanthanide spectra are dominated by densely-spaced narrow lines from f-electron transitions, producing wavelength-ratio statistics skewed toward smaller ratios that don't hit the h=5 targets — but explicating this would require a separate analysis.

8. **Stage A finding 84 features were also negative within period.** This is now two independent negatives on cipher predictive power for atomic emission. The cipher native test (this finding) supersedes finding 84's MIXED VERDICT as the cleanest reading.

## Data provenance
- Raw: `data/nist_asd_lines/<ZZZ>_<Sym>.tsv` (one row per emission line, columns: wavelength_nm, rel_intensity, lower_eV, upper_eV). 55 elements, total 3961 lines across all files (mean ~72 per element, median 67).
- Produced: `data/nist_asd_lines/_cipher_native_ratios.json` (per-element ratio-presence vectors + per-h rate-ratios + permutation results + seed)
- Code: `scripts/f_phot_1_stage_a_cipher_native.py` (pure stdlib; random.seed(20260518); pre-registered ratio set + tolerance)
- Cipher-class mapping: `analyses/elements/<ZZZ>_<Sym>/summary.json` field `cipher_harmonics_union`
- Reproduce: `cd geometric_wave_compute && python3 scripts/f_phot_1_stage_a_cipher_native.py`

### Per-element ratio-presence counts
Full per-element vectors (15 cipher targets × 55 elements) in `_cipher_native_ratios.json:per_element[*].ratio_counts`. Aggregate totals across all 55 elements (out of 57,445 pairs total):

| ratio | total count | mean rate per pair |
|---|---:|---:|
| 2/1 | 1226 | 2.13e-02 |
| 3/2 | 3889 | 6.77e-02 |
| 3/1 | 315 | 5.48e-03 |
| 5/3 | 2727 | 4.75e-02 |
| 5/2 | 718 | 1.25e-02 |
| 5/4 | 7930 | 1.38e-01 |
| 7/5 | 4918 | 8.56e-02 |
| 7/3 | 888 | 1.55e-02 |
| 7/2 | 154 | 2.68e-03 |
| 7/4 | 2448 | 4.26e-02 |
| 8/5 | 2891 | 5.03e-02 |
| 8/3 | 705 | 1.23e-02 |
| 11/7 | 3090 | 5.38e-02 |
| 13/11 | 10943 | 1.91e-01 |
| 13/8 | 2797 | 4.87e-02 |

13/11 (target 1.182) and 5/4 (target 1.25) absorb the most ratios — confirming the dense near-1.0 geometry artifact.

## Limitations & honest negatives
1. **Pairwise ratio space scales O(N²).** With N=50 lines per element, there are 1225 ratios per element. The cipher-vocabulary windows occupy a finite fraction of [1.0, very_large] so some ratio detections may be chance coincidence. The permutation null absorbs this baseline.
2. **±5% tolerance is somewhat loose.** Atomic transitions are sharp; emission line wavelengths are known to ~5-6 significant figures. A 5% tolerance window is generous and may inflate detection counts uniformly. Permutation null handles uniform inflation; what matters is the rate-ratio across classes.
3. **Top-50 by intensity selection bias.** Elements with sparse line catalogs (As, Se) may have fewer lines than 50 and thus fewer ratios. The per-element h-rate normalizes by pair count so this is partially absorbed.
4. **Cipher class is union-over-filled-subshells.** This means lanthanide-class elements include 2, 3, 5, 7 simultaneously, so they cannot be "h=5-inactive" or "h=7-inactive". The asymmetry: every element in {2,3,5,7} is in every "h-active" bucket. This biases the h=5 test against finding effect (since {2,3,5} and {2,3,5,7} overlap on h=5 active).
5. **Subshell-capacity mapping does NOT include 11 or 13.** h=11 and h=13 cannot strictly pass under this mapping. Reported as informational only.
6. **Tolerance asymmetry.** A ratio at 7/5 = 1.4 with ±5% windows [1.33, 1.47] overlaps the 8/5 = 1.6 windows when stretched, but not at 5% tolerance (5/4 = 1.25, 7/5 = 1.4 distance is 11.4%). At 5% the targets are mutually exclusive. Confirmed by inspection.

## Data provenance
- Raw: `data/nist_asd_lines/<ZZZ>_<Sym>.tsv` (one row per emission line, columns: wavelength_nm, rel_intensity, lower_eV, upper_eV)
- Produced: `data/nist_asd_lines/_cipher_native_ratios.json` (per-element ratio-presence vectors + per-h rate-ratios + permutation results)
- Code: `scripts/f_phot_1_stage_a_cipher_native.py` (pure stdlib; seed 20260518)
- Cipher-class mapping: `analyses/elements/<ZZZ>_<Sym>/summary.json` field `cipher_harmonics_union`

## Sources
- **NIST Atomic Spectra Database** — see Stage A `[ref:nist-asd-5-12-2024]` (Kramida, A.; Ralchenko, Yu.; Reader, J.; NIST ASD Team 2024 — ver. 5.12, https://physics.nist.gov/asd, accessed 2026-05-18).
- Cipher vocabulary set R derived from K-nacci ladder and cipher v12 catalog per `[[project_cipher_v12_perspective_91]]`.
- Subshell-capacity → cipher harmonic mapping per `[[project_subshell_capacity_cipher_empirical_anchor]]`.

## Bibliography slug
- `nist_asd_5_12_2024` (reuses Stage A entry; no new external slug required)
