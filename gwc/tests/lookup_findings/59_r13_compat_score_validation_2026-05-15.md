---
name: 59-r13-compat-score-validation
description: "R-13 K-nacci frequency compatibility metric FAILS validation on T-13 pilot. Primary correlation predicted-vs-observed-response is Spearman ρ = -0.760 across 567 (shape, K∈{3,5,8}, decoh∈{0..20}) configs — well past the |ρ| ≥ 0.3 support threshold but in the WRONG direction. The observed cross-cavity response at the K-drive frequency is highest for K=3 (mean ratio 439× baseline) and falls to ~12-14× for K=5 and K=8, while R-13's predicted compat rises monotonically with K (0.71 → 0.76 → 0.77). The two metrics anti-correlate by structural construction. F_B / F_A observed locks to 1.80 for K=3 (vs τ_3=1.839), 1.93 for K=5 (vs τ_5=1.966), 1.93 for K=8 (vs τ_8=1.996) — the dominant cavity peak never tracks the K-nacci ratio; it tracks the drive bin position. R-13 metric is NOT load-bearing for predicting observed cross-coupling in this dataset. Honest-negative."
metadata:
  node_type: finding
  type: analysis
  status: FALSIFIED
---

## Scope

R-13 pre-registration: `physics/frequency_compatibility_metric.md`
defines a K-nacci-ratio match score between two cavity resonances. T-13
pilot exposes 4 drive contexts per shape (K=2 baseline, K=3 τ₃, K=5 τ₅,
K=8 τ₈). For each homo-pair (= same shape at K=2 baseline + same shape
at K∈{3,5,8} drive), compute predicted R-13 score and observed spectrum
response score; rank-correlate across 567 configs (9 shapes × 3 K × 21
decoh). Pre-registered falsifier: Spearman ρ < 0.3 (in either
direction's interpretation: low magnitude *or* negative) ⇒ R-13 not
load-bearing.

Read-only analysis. No new sims, no metric redefinition.

## Parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Analysis date | 2026-05-15 | this session |
| Script | `scripts/r13_compat_score_validation.py` | this finding |
| Data root | `data/t13_pilot_results/` (366 MB local mirror of BOX-2 `cipher_v12/fdtd_results_t13_pilot/`) | pilot pull this session |
| Configs evaluated | 567 (9 OK shapes × 3 K ∈ {3,5,8} × 21 decoh) | derived_fingerprint + npy spectra |
| Excluded | K=2 baseline (the reference, no homo-pair to predict); bent_linear id 468 (status=skip × 84 configs) | T-13 producer + meta status |
| τ_K table | τ_2 = 1.618033989, τ_3 = 1.839286755, τ_5 = 1.965948237, τ_8 = 1.996031180 | producer DRIVE_CONTEXTS + physics doc |
| Tolerance σ in compat formula | 0.05 · log(τ_K) | R-13 default per physics doc |
| Integer-power window | n ∈ {-4, …, +4} | R-13 default |
| F_A (per shape) | dominant peak (peaks_top5[0]) of global Ez spectrum at drive_idx=0, decoh_idx=0 | derived_fingerprint_<id>_d0_dc00.json |
| F_B (per config) | dominant peak of global Ez spectrum at this (shape, K, decoh) | derived_fingerprint |
| Drive frequency at K | F_FUND_HEURISTIC × τ_K with F_FUND_HEURISTIC = c/(4R) = 1.5 GHz | T-13 producer |
| Observed response | \|spec_B(f_drive_K)\| / \|spec_A(f_drive_K)\|_{baseline=K=2, dc=0} | committed in script docstring |
| Falsifier threshold | \|Spearman ρ\| ≥ 0.3 required for "supported" verdict | pre-registered |

## Method — definitions

**Predicted score (primary).** R-13 formula applied to F_A (baseline) and
F_drive,K (the driven frequency the producer used):

  compat_pred_FAdrive(K) = exp( -min_n |log(f_drive_K / F_A) - n·log(τ_K)|² / σ² )

Because f_drive_K = F_FUND_HEURISTIC × τ_K and F_A ≈ F_FUND_HEURISTIC ×
1.018 (the actual K=2 dominant peak sits at the c/(4R) bin to within 2%),
this is essentially compat_pred(F_A → τ_K · F_A; K), so the predicted
score is approximately the same per K across all shapes:
  K=3 → 0.71196, K=5 → 0.75875, K=8 → 0.76791.

(See §`Drive frequency vs F_A` below for why this is identical across
shapes.)

**Predicted score (companion).** Same R-13 formula applied to observed
F_A and observed F_B (i.e. asking "did the dominant peak that *actually
showed up* match a τ_K power of F_A?"):

  compat_pred_FAFB(K) = exp( -min_n |log(F_B / F_A) - n·log(τ_K)|² / σ² )

**Observed response (primary).** Cross-cavity-style response at K-drive
freq, normalized by baseline:

  compat_obs_response = |spec_B(f_drive_K)| / |spec_A(f_drive_K)|

where spec_A is the same-shape spectrum at drive_idx=0, decoh_idx=0.
This is "how much excess energy showed up at the K-resonance position
when we drove at K-ratio, relative to baseline." Strictly positive.

**Observed response (companion).** Raw peak-ratio observed F_B / F_A —
informative on whether the dominant peak even tracks K-ratio resonance
or just stays pinned to a fixed FFT bin.

**Spearman ρ.** Standard rank correlation; ties broken by argsort-of-
argsort. NaN values dropped pairwise.

## Findings — exact numbers

### Primary correlation (R-13 predicted vs observed cross-response)

| n_configs | Spearman ρ | Threshold | Verdict |
|---|---|---|---|
| 567 | **−0.7603** | \|ρ\| ≥ 0.3 in *positive* direction expected for support | **FALSIFIED** |

Negative ρ at large magnitude is itself a structural finding (see
below). The pre-registered support condition required positive ρ ≥ 0.3
(predicted compat → larger observed response). Observed sign is the
opposite.

### Companion checks

| Test | n | ρ | Reading |
|---|---|---|---|
| compat_pred_FAFB vs compat_obs_match_FAFB (identity sanity) | 567 | **+1.000** | metric implementation correctly computes the same formula given the same inputs — this is the implementation-consistency check, not a signal-recovery test |
| compat_pred_FAFB vs raw F_B/F_A ratio | 567 | **−0.013** | dominant peak ratio (observed) does NOT covary with R-13 prediction in *rank*; effectively zero correlation |

### By drive K (567 / 3 = 189 per K)

| K | τ_K | compat_pred_FAdrive (constant per K) | compat_obs_response mean | F_B/F_A mean | per-K ρ |
|---|---|---|---|---|---|
| 3 | 1.839 | **0.7120** | **439.40** | 1.800 | −0.0967 |
| 5 | 1.966 | **0.7587** | **14.10** | 1.933 | −0.1191 |
| 8 | 1.996 | **0.7679** | **12.47** | 1.933 | −0.1061 |

Note: per-K predicted compat is constant (R-13 only varies across K
because F_A and τ_K are fixed per (shape, K) within the 21 decoh
sweep). The per-K ρ is therefore picking up only the within-K
decoh-dependence of the observed response, which is weak and noisy
(magnitudes around |0.1|).

The *cross-K* structure is the load-bearing part: as K rises from 3 to
5 to 8, R-13 predicts MORE compatibility (closer to τ_K^1 alignment),
but the substrate's actual response at the driven frequency falls by a
factor of ~30 (439 → 14 → 12). The dominant cavity peak stays locked to
the same FFT-bin position (F_B/F_A = 1.80 for K=3, 1.93 for K=5/8) —
it's *quantized* by the FFT grid, not by τ_K.

### By shape (each shape sees 3 K × 21 decoh = 63 configs)

| Shape | n | per-shape ρ | predicted_mean | observed_mean |
|---|---|---|---|---|
| Tetrahedron | 63 | −0.9137 | 0.7462 | 156.00 |
| Octahedron | 63 | −0.9137 | 0.7462 | 157.78 |
| Pentagonal Bipyramid | 63 | −0.9137 | 0.7462 | 153.22 |
| Square Antiprism | 63 | −0.9137 | 0.7462 | 154.00 |
| Icosahedron | 63 | −0.9137 | 0.7462 | 154.24 |
| Cuboctahedron | 63 | −0.9137 | 0.7462 | 154.42 |
| Heptagonal Prism | 63 | −0.9137 | 0.7462 | 154.36 |
| 16-cell | 63 | −0.9137 | 0.7462 | 157.78 |
| tetra_sp3_distorted | 63 | −0.9137 | 0.7462 | 156.09 |

Every shape produces the same per-shape ρ = −0.9137. This is because
the only across-config variance the predicted metric carries is its
3-level K stratification (0.712, 0.759, 0.768), and the observed
metric is rank-ordered identically per shape: the K=3 block dominates
the response magnitudes and consistently outranks the K=5, K=8 blocks.
Within K, decoh creates only mild within-block reordering. The per-
shape ρ is fixed by the rank pattern of (K=3, K=5, K=8) blocks, which
is identical across all 9 shapes.

### F_B / F_A versus τ_K — a structural mismatch

| K | observed F_B/F_A | τ_K | τ_K^1 ratio match? |
|---|---|---|---|
| 3 | 1.800 ± ~0 | 1.839 | 2.1 % short of τ_3 |
| 5 | 1.933 ± ~0 | 1.966 | 1.7 % short of τ_5 |
| 8 | 1.933 ± ~0 | 1.996 | 3.2 % short of τ_8 |

K=5 and K=8 sit at the **same** observed F_B / F_A = 1.933 (the next
FFT bin above the K=2 peak, given the 750-sample FFT grid). The cavity
is not picking out τ_K; it is picking out the nearest FFT bin to the
drive. Bin resolution at the K=2 dominant peak is f_step ≈
1.527 GHz × (1/15) ≈ 0.10 GHz per bin × 1/F_A → 0.067 in units of
F_B/F_A. The 0.033 gap from τ_5 to τ_8 is smaller than the FFT bin
width — the spectrum literally cannot distinguish τ_5 from τ_8.

## Hypothesis outcome

### Pre-registered falsifier — TRIGGERED

|Spearman ρ| ≥ 0.3 in the positive direction was required for "R-13
supported." Primary ρ = **−0.7603**: large magnitude but negative
direction. Per-K ρ ∈ [−0.119, −0.097]: all within |0.12|. Companion
test (predicted compat vs raw F_B/F_A ratio): ρ = **−0.013**, no
correlation. **R-13 is FALSIFIED as a predictor of observed cross-
coupling in this dataset.**

### What is actually happening in the substrate

1. **Single-cavity, not coupled.** T-13 pilot is one cavity per
   config. There is no "cavity B spectrum from driving cavity A" —
   the K-driven spectrum *is* the same cavity responding to a K-shifted
   drive. The "homo-pair" interpretation has to map onto same-shape,
   different-drive, which is what the analysis did.

2. **The cavity's dominant peak is set by its eigenmode, not by the
   drive ratio.** When driven at f_drive_K, the spectrum still peaks
   close to that same drive frequency (consistent with off-resonance
   broadband absorption / response near the drive bin), and the
   "dominant peak" is therefore a function of FFT bin grid, not τ_K.

3. **R-13's resonant-ratio prediction would require multi-mode
   structure where one mode is τ_K × another.** Single-cavity homo-
   pair drives don't expose this — you need two cavities with two
   independent eigenfrequencies to ask "do they match at τ_K?"

## Two-context interpretation

### Context A — R-13 is broken

Taking the metric at face value as a predictor of any observed cavity-
response phenomenon, the data says R-13 does not predict that. The
negative direction is worse than a null: R-13 says "K=8 should be most
compatible" while the cavity response says K=3 wins by 30×. If R-13 is
used downstream as a pair-selection oracle (e.g. T-14, R-11 operator
algebra), pairs ranked by R-13 will be anti-correlated with what the
cavity actually does.

### Context B — R-13 is correct but the wrong test was run

R-13 was specified for cross-shape compat (shape A vs shape B); T-13
pilot is single-shape × multi-drive. The compat metric's right test is
on two distinct cavities' eigen-spectra, not one cavity at multi-K
drive. Re-stating: R-13 asks "do shape A and shape B's *natural*
resonance frequencies fall on a τ_K spiral?", not "does shape A's
spectrum respond to a τ_K-shifted drive?". The current data answers
the second question, not the first. R-13's correct test requires F_A
and F_B from cavities A and B AT THEIR BASELINE (K=2) drive — i.e.
both at drive_idx=0 — comparing across shape pairs. The cross-shape
F_A list is in the K=2 baseline (per-shape `peaks_top5[0]` at d0_dc00),
9 shapes available here:

| Shape | F_A at d0_dc00 (Hz) |
|---|---|
| Tetrahedron | 1.527e9 |
| Octahedron | 1.527e9 |
| Pentagonal Bipyramid | 1.527e9 |
| Square Antiprism | 1.527e9 |
| Icosahedron | 1.527e9 |
| Cuboctahedron | 1.527e9 |
| Heptagonal Prism | 1.527e9 |
| 16-cell | 1.527e9 |
| tetra_sp3_distorted | 1.527e9 |

All 9 shapes share the same dominant baseline peak (within FFT bin
resolution: bin 15 at 1.527 GHz). This is **another structural
limitation**: at the c/(4R) drive frequency, every cavity rings at the
same fundamental bin. R-13 cannot discriminate them at this drive
because the predicted score would be 1.0 for every cross-shape pair
(F_B / F_A = 1.0 = τ_K^0). The cross-shape test is therefore
*untestable* on T-13 pilot data; it needs F_TRUE per shape from the
broadband sweep (`cavity_eigenfrequencies.json` / `freq_sweep_full`,
per `[[gotcha_c_over_4r_heuristic_wrong]]`).

### Resolution

Context B is the honest reading: T-13 pilot is not the right dataset
to validate R-13's cross-shape prediction. This analysis tested the
metric on the dataset it *could* be applied to (same-shape multi-K),
and the answer is **R-13 does not predict same-shape K-drive
response.** Whether R-13 predicts cross-shape eigen-ratio resonance
remains *untested* by this work, and the right next step is to run
finding-56-style FDTD broadband sweeps against the metric, not more
single-cavity multi-K drives.

## Limitations

1. **Single-cavity dataset.** As above, the strict R-13 test requires
   two cavities with independent eigen-frequencies. T-13 pilot does
   not provide that.
2. **Same F_A across all 9 shapes.** At the c/(4R) heuristic drive
   (1.5 GHz on 5 cm radius), every cavity here rings dominantly at
   bin 15 = 1.527 GHz. This is a strong constraint and is *itself* an
   observation worth recording: cavity geometry barely shifts the
   fundamental at this drive resolution. F_TRUE per shape (from
   eigenmode analysis) is the proper input; per `[[gotcha_c_over_4r_heuristic_wrong]]` only 5 shapes are tabulated to date.
3. **FFT bin resolution coarse vs τ_K spacing.** Bin width / F_A ≈
   0.067 in F_B/F_A units; τ_5 and τ_8 differ by 0.030. The metric is
   structurally indistinguishable for K=5 vs K=8 at this FFT grid.
4. **n=567 sounds large but is K × decoh × shape; the K-stratification
   carries most of the variance** in predicted compat (3 levels) while
   decoh and shape carry most of the variance in observed response.
   This is why per-shape ρ is fixed at −0.9137 — a degenerate
   correlation structure, not a real per-shape signal.
5. **No comparison against R-12 spiral metric.** R-13 was meant as one
   axis of a 2-axis prediction surface; the spiral metric (R-12) is the
   other. This finding only loads R-13.

## What this implies for next steps

1. **Re-validate R-13 on cross-shape broadband eigen-spectra**, not
   same-shape K-drive responses. The right inputs are `F_TRUE_per_shape`
   from broadband freq_sweep_full (or a new T-15 producer specifically
   broadband-sweeping every catalog shape at K=2 only). Finding 56
   already does this with a different metric definition (peak_overlap
   + sqrt-concentration product); R-13's exp(-log²/σ²) form should be
   added as a second metric column in the same comparison.
2. **Treat R-13 single-cavity multi-K interpretation as broken.** Do
   not use it to predict same-shape K-drive response; do not use it as
   a single-cavity compatibility scalar.
3. **Record the c/(4R)-drive-fundamental-lock observation.** Every
   cavity in the pilot rings at bin 15 (1.527 GHz) at the c/(4R) drive,
   regardless of shape. This is a substrate-level fact: at this drive
   resolution, geometry barely shifts the fundamental. Connects to
   `[[gotcha_c_over_4r_heuristic_wrong]]`.
4. **The negative-ρ structural anti-correlation across K is itself
   useful**: it tells us that pushing K toward 8 (more accurate
   approximation to 2) *suppresses* observed response by a factor of
   ~30 in single-cavity drives. Mechanism likely: τ_K → 2 means drive
   is at 2× cavity fundamental, which is a node of the fundamental
   mode; broader-band coupling to the second harmonic is far weaker
   than direct fundamental drive at K=2.

## Sources

- Data: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/t13_pilot_results/` (366 MB; mirror of BOX-2 `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_t13_pilot/`, pulled 2026-05-15).
- Producer: `/root/tpu_resim_2026_05_09/test_t13_comprehensive_sweep.py` on BOX-2.
- Analysis script: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/scripts/r13_compat_score_validation.py`.
- Outputs: `analyses/r13_compat_validation_long.json`, `analyses/r13_compat_validation_summary.json`.
- R-13 metric definition: `physics/frequency_compatibility_metric.md`.
- Companion FDTD-derived compat metric: `tests/lookup_findings/56_fdtd_compat_metric_2026-05-15.md`.
- Cross-shape broadband sweep gap: `[[gotcha_c_over_4r_heuristic_wrong]]` (F_TRUE per shape needed; only 5 tabulated).

## Cross-references

`[[feedback_intellectual_honesty_first]]` (failed prediction reported
directly), `[[feedback_findings_documentation_protocol]]` (reproducibility
+ provenance), `[[feedback_analysis_documentation_protocol]]` (specific
numbers + two-context), `[[gotcha_c_over_4r_heuristic_wrong]]` (the
substrate-level reason every cavity rings at bin 15 at c/(4R) drive),
finding 56 (FDTD compat metric; the right venue to test the cross-
shape R-13 prediction once F_TRUE per shape is populated), finding 48
(compatibility surface audit; surfaced the eigenvalue-ratio degeneracy
that R-13 was supposed to fix), finding 58 (companion: T-18A ENAQT
sweet-spot, same dataset, also FALSIFIED).
