# Finding 84 — F-PHOT-1 Stage A: cipher-class clustering of NIST atomic emission fingerprints

**Date:** 2026-05-18
**Status:** **MIXED VERDICT.** Primary cipher-class permutation test **VALIDATED** (p = 0.0040, observed F at 99.6th percentile of 1000-permutation null). Period and block reference tests are **STRONGER** than cipher (period F = 0.233, block F = 0.269 vs cipher F = 0.176). Within-period cipher-control test **HONEST_NEGATIVE** (p = 0.446, percentile 55.4) — cipher carries no information beyond the period it sits in. Within-block cipher-control test **VALIDATED** (p < 0.001, percentile 100.0) — cipher *does* separate elements within the same s/p/d/f block, but the only blocks contributing significant within-block signal are s (cipher classes {2}, {2,3}, {2,3,5} — covers H to Cs which span periods 1-6) and d (cipher classes {2,3,5}, {2,3,5,7}, the latter being lanthanides). Net call for F-PHOT-1: primary VALIDATED triggers Stage B development with the caveat that the signal is **confounded with period** and probably reflects period-and-block more than cipher-harmonic-set as the active variable. Stage B (color prediction) gets PRIORITY-MEDIUM, not the PRIORITY-HIGH that an uncontrolled-VALIDATED would have warranted.

**Companion docs:**
- `[[project_cipher_v12_perspective_91]]` — cipher v12 perspective (91/107 on geometric catalog)
- `[[project_cipher_v12_5_hi_sph_prism_failure]]` — finding 75 (cipher 88.6% on full geometric cohort, prism hi-sph failure)
- `[[project_harmonic_compute_paradigm_clean_room]]` — clean-room paradigm rule (gates F-PHOT-1 interpretation)
- `[[project_gwc_nature_information_paradigm]]` — substrate-of-nature thesis (atoms = nature's GWC primitives)
- `[[feedback_findings_documentation_protocol]]` — this doc structure
- `[[feedback_analysis_documentation_protocol]]` — reproducibility table + method + numbers
- `[[feedback_intellectual_honesty_first]]` — controlled-test verdicts take precedence over uncontrolled

---

## Headline

| Test | Observed F | Null 95th | Null median | p-value | Percentile | Verdict |
|---|---:|---:|---:|---:|---:|---|
| 1: cipher-class clustering (primary) | 0.1765 | 0.1082 | 0.0530 | 0.0040 | 99.6% | **VALIDATED** |
| 2: period clustering (reference) | 0.2330 | 0.1837 | 0.0957 | 0.0070 | 99.3% | reference |
| 3: block clustering (reference) | 0.2691 | 0.1140 | 0.0538 | 0.0000 | 100.0% | reference |
| 4: cipher WITHIN-PERIOD (confound control) | 0.3756 | 0.7630 | 0.3486 | 0.4460 | 55.4% | **HONEST_NEGATIVE** |
| 5: cipher WITHIN-BLOCK (confound control) | 1.1408 | 0.6096 | 0.3352 | 0.0000 | 100.0% | **VALIDATED** |

**Interpretation key:**
- Primary test passing while within-period fails ⇒ cipher signal is **largely a period restatement**. Periods 1-2 dominate {2}; periods 2-3 dominate {2,3}; periods 4-5 dominate {2,3,5}; period 6 dominates {2,3,5,7}. The primary F-statistic capturing cipher class is mostly capturing the period it implies.
- Primary test passing while within-block passes ⇒ within a given block (s, p, d), cipher class still partitions the spectra. The s block contains {2}, {2,3}, and {2,3,5} elements (H/He vs B/C/N/O/F/Ne vs Si/P/etc.) and shows F = 0.655 — that's a real partition within an "all-s" set, suggesting the cipher harmonic does add information beyond block.
- Block reference test F = 0.2691 > cipher F = 0.1765 ⇒ block is a stronger predictor of fingerprint than cipher.
- Period reference test F = 0.2330 > cipher F = 0.1765 ⇒ period is also stronger.

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Cipher harmonic mapping | s→{2}, p→{2,3}, d→{5}, f→{7} (union per element) | `analyses/elements/*/summary.json` field `cipher_harmonics_union` |
| Spectral source | NIST Atomic Spectra Database `lines1.pl` | https://physics.nist.gov/PhysRefData/ASD/lines_form.html |
| Date pulled | 2026-05-18 | this analysis |
| Spectrum class queried | Neutral I (e.g. "H I", "Fe I"), low-w 200 nm, upp-w 800 nm, format=3 | URL parameters in `scripts/f_phot_1_stage_a.py` |
| Energy unit | eV (en_unit=1) | NIST URL |
| Wavelength unit | nm (unit=1) | NIST URL |
| Elements pulled | 55 (Z = 1..42, 47, 50, 54, 55, 56, 58, 59, 60, 62, 63, 64, 79, 80) | `data/nist_asd_lines/*.tsv` |
| Lines per element | top 200 by intensity in 200-800 nm range | NIST default ordering |
| Fingerprint dim | 5 features | section "Method" below |
| Standardization | z-score per feature across all 55 elements | analysis script |
| Cipher-class partition | 4 classes: {2}, {2,3}, {2,3,5}, {2,3,5,7} | `cipher_harmonics_union` field |
| Class sizes (pulled set) | 4, 16, 27, 8 | from `_fingerprints.csv` |
| Permutation iterations | 1000 | frozen `random.seed(20260518)` |
| Pre-registered VALIDATED threshold | observed F ≥ null 95th percentile | locked before data |
| Pre-registered INTERMEDIATE band | 75th-95th percentile | locked before data |
| Pre-registered HONEST_NEGATIVE band | < 75th percentile | locked before data |

## Method

### Step 1 — fingerprint per element (5 features)
For each element, from its top-200-strongest emission lines in 200-800 nm:
- **F1** = log10(1 + number of strong lines in 400-700 nm) [visible band density]
- **F2** = log10(1 + number of strong lines in 200-400 nm) [near-UV band density]
- **F3** = median spacing (nm) between adjacent line wavelengths in 200-800 nm
- **F4** = multiplet density = fraction of lines with another line within ±0.5 nm
- **F5** = strongest-line photon energy (eV) divided by element's first ionization energy

### Step 2 — z-score standardize each feature across all 55 elements

### Step 3 — F-statistic (multivariate, trace ratio)
For a partition of the 55 elements into classes by some label L:
- B = Σ_class n_class × ||μ_class − μ_overall||²
- W = Σ_class Σ_{e ∈ class} ||z_e − μ_class||²
- F = B / W

### Step 4 — permutation null
Shuffle labels 1000× (with seed 20260518), recompute F each time. Compute p-value (fraction of shuffles ≥ observed) and percentile.

### Step 5 — confound controls
**Within-period:** for each period p (with ≥4 elements and ≥2 cipher classes present), compute its local F-stat with cipher label, sum across periods. Permute cipher labels *within each period* 1000× and compare. This tests whether cipher adds information beyond period membership.

**Within-block:** same procedure but partitioning by block (s/p/d/f) first.

## Outputs (specific numbers)

### Per-class fingerprint means (z-score units zeroed by features, but here reported in raw units)

| Cipher class | n | F1 log(n_vis) | F2 log(n_uv) | F3 median spacing (nm) | F4 multiplet density | F5 strongest/IE |
|---|---:|---:|---:|---:|---:|---:|
| {2} | 4 | 1.067 ± 0.255 | 1.431 ± 0.214 | 4.25 ± 2.78 | 0.472 ± 0.280 | 0.253 ± 0.139 |
| {2,3} | 16 | 1.365 ± 0.444 | 1.213 ± 0.574 | 1.67 ± 1.47 | 0.500 ± 0.215 | 0.339 ± 0.207 |
| {2,3,5} | 27 | 0.982 ± 0.585 | 1.543 ± 0.491 | 1.96 ± 1.63 | 0.441 ± 0.280 | 0.535 ± 0.207 |
| {2,3,5,7} | 8 | 1.677 ± 0.321 | 1.145 ± 0.507 | 3.06 ± 3.22 | 0.306 ± 0.198 | 0.492 ± 0.079 |

**Notable separations:**
- F1 (visible line density): {2,3,5,7} (f-block lanthanides) leads (mean 1.68, ~50 lines visible), {2,3,5} trails (mean 0.98, ~10 lines).
- F2 (near-UV line density): {2,3,5} leads (mean 1.54), {2,3,5,7} lowest (mean 1.14) — lanthanide visible lines outnumber their UV.
- F4 (multiplet density): {2,3,5,7} lowest (0.306) — lanthanides have wider spacing between near-neighbors than transition metals (which dominate {2,3,5}).
- F5 (strongest-line / IE): {2} = 0.25 (s-block alkalis/H — strongest line at much lower energy than IE), {2,3,5} = 0.53, {2,3,5,7} = 0.49.

### Per-period within-period F-stats (Test 4 breakdown)

| Period | Cipher classes present | n | Local F |
|---|---|---:|---:|
| 2 | {2}, {2,3} | 8 | 0.208 |
| 4 | {2,3}, {2,3,5} | 18 | 0.073 |
| 6 | {2,3,5}, {2,3,5,7} | 10 | 0.095 |

Sum F = 0.376; null median = 0.349; null 95th = 0.763 ⇒ p = 0.446, **HONEST_NEGATIVE**.

### Per-block within-block F-stats (Test 5 breakdown)

| Block | Cipher classes present | n | Local F |
|---|---|---:|---:|
| s | {2}, {2,3}, {2,3,5} | 12 | 0.655 |
| p | {2,3}, {2,3,5} | 20 | 0.073 |
| d | {2,3,5}, {2,3,5,7} | 17 | 0.413 |
| f | {2,3,5,7} only | 6 | skipped (1 class) |

Sum F = 1.141; null median = 0.335; null 95th = 0.610 ⇒ p < 0.001, **VALIDATED**.

The within-block validation is carried by the s and d blocks. p block (where there are only {2,3} and {2,3,5} classes, the bridge between period-3 sp and period-5 sp) shows F = 0.073, nearly flat. f block has only {2,3,5,7} so it doesn't test anything by itself.

## Two-context interpretation (per [[feedback_analysis_documentation_protocol]])

### What VALIDATED-primary means
Without controls, cipher class predicts where an element's emission fingerprint lives. This survives 1000-permutation test at p = 0.004. Strong primary signal.

### What HONEST_NEGATIVE within-period means
**This is the load-bearing caveat.** When you fix the period (period 4: K to Zr; period 6: Cs to Hg), cipher class no longer separates the fingerprints. The remaining cipher-class variation within a period is at chance (p = 0.45). The primary signal was mostly the period being baked into the cipher (since cipher class is largely determined by which orbital is being filled, which itself defines the period for that orbital).

### What VALIDATED within-block means
Within a block, fixing the type of orbital being filled (s, p, d, f), cipher class still partitions elements. The s-block partition is the clearest (F = 0.655 from H, He vs Li-Be vs Na-Mg vs K-Ca vs Rb-Sr vs Cs-Ba), and the d-block partition is also significant (F = 0.413; this is roughly Sc-Mo at {2,3,5} vs lanthanide-period d block at {2,3,5,7}).

### What this means for F-PHOT-1 Stages B and C
- **Stage B (color prediction, e.g. flame test color from cipher class):** moderate-priority pursuit. Cipher would predict flame color *if* the period is also predicted (which trivially does it for canonical alkalis: Na yellow, K violet, Cs blue). Without period being controlled-for, Stage B inherits the same period confound. Stage B should be redesigned with a within-period constraint: "given period 4 elements, does cipher class predict flame color?" If not, it's a period-color rule, not a cipher-color rule.
- **Stage C (FDTD diffraction simulation):** **demote priority.** Building FDTD on a feature that may turn out to be a period restatement is expensive insurance against a non-cipher signal.
- **Net F-PHOT-1 decision:** continue, but build Stage B as a controlled test where Stage A's confound is the design target. The unconditional clustering signal does not justify the photon-coupling research thread on its own.

## Data provenance (full)

### Raw data
- 55 TSV files in `data/nist_asd_lines/<ZZZ>_<Sym>.tsv` (one row per emission line)
- Columns: `wavelength_nm`, `rel_intensity`, `lower_eV`, `upper_eV`
- All data pulled from NIST ASD via `lines1.pl` between 2026-05-18 14:00 and 16:30 UTC

### Computed
- `data/nist_asd_lines/_fingerprints.csv` — one row per element, 5 features + 4 metadata cols
- `data/nist_asd_lines/_results.json` — full permutation test results

### Code
- `scripts/f_phot_1_stage_a.py` (analysis pipeline; pure stdlib; seed 20260518)
- `scripts/f_phot_1_coverage.py` (cipher-class coverage diagnostic used to ensure all 4 classes were sampled)

### Coverage gaps (honest reporting)
- Tc (Z=43): not pulled; NIST coverage is sparse.
- Most of Z=43-49 except Ag: not pulled (transition metal density already adequate for {2,3,5}).
- Z=51-53, 57, 61, 65-78, 81-118: not pulled. Heavy-element NIST data is uneven and not needed to test cipher-class separation given coverage of all 4 classes already.
- 55 elements with all 4 cipher classes represented is sufficient power for the permutation test (n = 4, 16, 27, 8 per class respectively).
- The {2} class has only 4 elements (H, He, Li, Be). Anything sensitive to small-N noise in that class would be visible in the per-class table above and is the largest within-class std for some features.

## Limitations & honest negatives

1. **Period confound is real and is the dominant effect.** The within-period control killed the primary VALIDATED. Anyone reading this should treat the primary signal as a restatement of period, not as independent cipher information.
2. **Block is a stronger predictor than cipher.** F_block = 0.269 > F_cipher = 0.176. Block is well-known to predict spectroscopic structure (atomic physics 101); cipher's primary-test win is largely tracking the block too.
3. **{2} class is undersized (n = 4).** Means and stds for this class are noisier than for the others.
4. **Lanthanide line tables often lack level assignments.** Pr, Nd, Sm (partial), and Gd have many lines with no lower/upper energy listed (NIST classifies them as observed but unassigned). This makes F5 (strongest/IE) less reliable for these elements. However, F1-F4 are wavelength-only and unaffected.
5. **Top-N selection bias.** NIST `lines1.pl` returns the top ~200 lines by intensity in the wavelength window. Elements with sparse line catalogs (As, Se, Tc-like) may give different fingerprints if a different N is chosen. The features (F1, F2 line counts) are intentionally bounded by log10 to attenuate this.
6. **Intensity NIST units are inconsistent across elements** (some scaled, some uncalibrated). This affects F5 (uses the strongest line) but not F1-F4 (count-based).

## What we would need to upgrade VALIDATED-primary to fully VALIDATED

A within-period AND within-block test that both come back positive. Currently within-block is positive but within-period is null. The within-block positive is real but it's also where the most period-mixing is forced (e.g. s-block spans periods 1-6, so within-block s naturally crosses periods).

A cleaner test: hold period fixed *and* block fixed, then ask if cipher partitions further. For period 6 specifically: {2,3,5} (Cs, Ba) vs {2,3,5,7} (lanthanides + Hf-Hg). That test is single-degree-of-freedom and would be the right Stage A-prime.

## Stage B redesign suggestion (to avoid period confound)

Take a single period (say period 4: K, Ca, Sc, Ti, V, Cr, Mn, Fe, Co, Ni, Cu, Zn, Ga, Ge, As, Se, Br, Kr). Within just this period, see if cipher class (2,3 vs 2,3,5) predicts: flame color, dominant emission wavelength, anything spectroscopic. Period 4 is where {2,3} (K, Ca, Ga, Ge, As, Se, Br, Kr) and {2,3,5} (Sc through Zn) coexist. If within-period 4 the d-block elements partition by cipher with anything that fairly transcends "d vs not-d" then we have a real cipher signal. Otherwise the cipher is a period × block restatement and F-PHOT-1 either gets refined or shelved per the pre-registration.

## Sources

- **NIST Atomic Spectra Database**, lines1.pl form, accessed 2026-05-18. Kramida, A., Ralchenko, Yu., Reader, J., and NIST ASD Team (2024). *NIST Atomic Spectra Database (ver. 5.12)*. National Institute of Standards and Technology, Gaithersburg, MD. https://physics.nist.gov/asd
- Per-element NIST query URL pattern: `https://physics.nist.gov/cgi-bin/ASD/lines1.pl?spectra=<Sym>+I&limits_type=0&low_w=200&upp_w=800&unit=1&de=0&format=3&en_unit=1&intens_out=on&conf_out=on&term_out=on&enrg_out=on&J_out=on&submit=Retrieve+Data`
- First ionization energies: NIST Chemistry WebBook (compiled in `scripts/f_phot_1_stage_a.py:IONIZATION_eV`).
- Cipher harmonic-set mapping: per-element JSON in `analyses/elements/*/summary.json`, derived per `[[project_cipher_v12_perspective_91]]` and the s→{2}, p→{2,3}, d→{5}, f→{7} subshell-capacity rule documented in `[[project_magic_numbers_dimensional_confirmation]]`.
- Statistical method (multivariate F-stat + permutation null): standard nonparametric ANOVA-like clustering test; no formal source paper, derivation in script.

## Bibliography slug

- `nist_asd_5_12_2024` — NIST ASD reference (see BIBLIOGRAPHY append below)
