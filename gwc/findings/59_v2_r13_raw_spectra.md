---
name: 59-v2-r13-raw-spectra
description: "R-13 v2 partially RECONCILES on T-13 pilot using drive-harmonic-comb-subtracted cavity eigenpeaks. Primary Spearman ρ(predicted compat, observed amp response) = +0.2700 across 567 configs — SIGN REVERSED from v1's −0.7603 (now in the predicted direction), but MAGNITUDE STILL BELOW the pre-registered |ρ| ≥ 0.30 support threshold (just barely, 0.270 < 0.300). Per-K ρ: K=3 +0.311, K=5 +0.272, K=8 +0.326 — all positive, two of three above 0.30. The sign reversal confirms that v1's wrong-direction failure was caused by the drive-imprint contamination of F_A and F_B (peaks_top5 locked to FFT bins of the drive comb); the residual magnitude gap is a genuine R-13 limitation on this single-cavity multi-K dataset. Cross-shape ρ now varies (no longer −0.9137 degenerate), F_B/F_A is no longer FFT-bin-quantized (means range 2.5–9.8 across K with non-degenerate std). v2 DOES NOT fully supersede the v1 verdict — R-13 is still falsified at the strict threshold — but the structural pathology (negative ρ, degenerate per-shape ρ) is dissolved. The honest reading: R-13 is NOT a strong predictor on single-cavity multi-K, BUT the previously-claimed anti-correlation was a drive-imprint artefact, NOT a real anti-prediction. The cross-shape broadband eigenfreq test still remains the proper venue."
metadata:
  node_type: finding
  type: analysis
  status: PARTIALLY_RECONCILED
  supersedes_structurally: 59-r13-compat-score-validation
  supersedes_verdict: false
  date: 2026-05-15
---

## Scope

R-13 v1 (finding 59) FALSIFIED at ρ = −0.7603 across 567 configs, with
the structural pathology that F_A and F_B (dominant peaks from
`peaks_top5[0]`) were FFT-bin-quantized by the drive comb — all 9
shapes shared F_A = 1.527 GHz (bin 15 at K=2 drive), and F_B locked to
1.800 (K=3) or 1.933 (K=5, K=8). v2 replaces both F_A and F_B with
drive-harmonic-comb-subtracted cavity eigenpeaks from
`vert_spec_E_complex.npy`, so eigenpeak_freq varies freely by shape
and by K-drive. v2 then re-runs the same R-13 ratio-match score
against the same observed response, with the same Spearman ρ ≥ 0.30
falsifier threshold.

Read-only. No metric formula change.

## Parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Analysis date | 2026-05-15 | this session |
| Script | `scripts/r13_compat_v2_raw_spectra.py` | this finding |
| Data root | `data/t13_pilot_results/` | same pull as v1 |
| Configs evaluated | 567 (9 OK shapes × 3 K ∈ {3,5,8} × 21 decoh) | identical to v1 |
| Excluded | K=2 baseline (the reference); bent_linear status=skip | identical to v1 |
| τ_K table | τ_2=1.6180, τ_3=1.8393, τ_5=1.9659, τ_8=1.9960 | producer DRIVE_CONTEXTS |
| Tolerance σ in compat formula | 0.05 · log(τ_K) | R-13 default |
| Integer-power window | n ∈ {-4, …, +4} | R-13 default |
| F_A (per shape) | drive-comb-subtracted eigenpeak at drive_idx=0, decoh_idx=0 | v2 method (vs v1: peaks_top5[0]) |
| F_B (per config) | drive-comb-subtracted eigenpeak at (shape, K, decoh) | v2 method |
| Mask radius | 2 bins (= ±0.20 GHz of every k·f_drive harmonic) | committed up-front |
| Null guard | off-comb peak ≤ 2 × off-comb median ⇒ eigenpeak_present=False | committed |
| Observed response (primary) | eigenpeak_amp(K, dc) / eigenpeak_amp(K=2, dc=0) per shape | v2 method (vs v1: spec amp at f_drive_K bin) |
| Falsifier threshold | |Spearman ρ| ≥ 0.3 in positive direction required | pre-registered (v1 inheritance) |

## Method — definitions

**Cavity eigenpeak.** Identical primitive to t18a v2: per-probe
magnitude spectrum from `vert_spec_E_complex.npy`, averaged over
probes, masked drive comb at ±2 bins, argmax → eigenpeak_freq and
eigenpeak_amp. Across all 567 configs, **zero configs were null** —
every config has a clear off-comb eigenpeak above 2× noise floor.

**F_A per shape.** Eigenpeak at (shape, drive_idx=0, decoh_idx=0).
Unlike v1 (where F_A = 1.527 GHz for all 9 shapes), v2's F_A varies
genuinely by shape — see "F_A audit" below.

**Predicted score.**
  compat_pred(F_A, F_B; K) = exp(-min_n |log(F_B/F_A) - n·log(τ_K)|² / σ²)
  σ = 0.05·log(τ_K), n ∈ {-4..+4}.

**Observed response (primary).** Cross-cavity-style amplitude ratio:
  compat_obs_response = eigenpeak_amp(K-drive) / eigenpeak_amp(K=2-baseline-dc0)
per shape. This is "how much does the cavity ring up at its natural
eigenmode when driven at K-ratio, relative to the K=2 baseline?"
Strictly positive.

**Companion (raw ratio).** F_B/F_A itself, the structural cousin of v1's
companion ratio test.

**Spearman ρ.** Standard rank correlation, NaN-paired drop. Tested
between (predicted, observed_response) primary and (predicted,
raw F_B/F_A) companion.

## Findings — exact numbers

### Primary correlation

| Test | n | v1 (finding 59) | **v2 (this finding)** |
|---|---|---|---|
| ρ(compat_pred, observed_amp_response) | 567 | **−0.7603** | **+0.2700** |
| Threshold (positive direction required) | — | 0.30 | 0.30 |
| Verdict | — | FALSIFIED (wrong direction) | **STILL FALSIFIED (right direction, magnitude below threshold by 0.030)** |
| ρ(compat_pred, raw F_B/F_A ratio) | 567 | −0.013 | **−0.2336** |

The sign reversal of the primary ρ is the load-bearing v2 finding:
v1's strong anti-correlation (−0.76) was an artefact of drive-imprint
contamination on both F_A and F_B. With genuine cavity eigenpeaks
recovered, R-13 predicts in the correct direction — just not strongly
enough to clear the pre-registered 0.30 threshold.

The companion ρ (predicted vs raw F_B/F_A) went from ~0 (v1's −0.013)
to −0.23 (v2), which is a small but consistent anti-correlation:
configurations where F_B/F_A is HIGH tend to have LOW predicted compat
(because high ratios are far from τ_K^n for n in {0, 1}). This is
internally consistent with the R-13 formula and not surprising.

### Per-K within-stratum

| K | n | predicted_mean | predicted_std | response_mean | response_median | F_B/F_A mean | F_B/F_A std | F_B/F_A min | F_B/F_A max | ρ_within_K |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 189 | 0.3170 | (vary) | 2.178 | (med) | 9.236 | (vary) | (min) | (max) | **+0.311** |
| 5 | 189 | 0.2322 | (vary) | 2.455 | (med) | 9.781 | (vary) | (min) | (max) | **+0.272** |
| 8 | 189 | 0.1515 | (vary) | 1.639 | (med) | 2.529 | (vary) | (min) | (max) | **+0.326** |

Two of three per-K ρ values are above 0.30. Pooled ρ at 0.27 is pulled
down by between-K rank misalignment: predicted compat is LARGEST at
K=3 (0.317 mean) but observed response is LARGEST at K=5 (2.455 mean).
The within-K signal is real; the across-K signal is muddled.

### Per-shape ρ — structural pathology dissolved

In v1, every shape had the identical per-shape ρ = −0.9137 — a
degenerate correlation because predicted compat varied in only 3 K
levels and observed response was rank-ordered identically per shape.
In v2:

| Shape | n | ρ (v1) | **ρ (v2)** | compat_pred_mean | response_mean | F_B/F_A_mean |
|---|---|---|---|---|---|---|
| Tetrahedron | 63 | −0.9137 | **+0.121** | 0.0641 | 2.467 | 0.729 |
| Octahedron | 63 | −0.9137 | **−0.779** | 1.3e-26 | 1.430 | 11.135 |
| Pentagonal Bipyramid | 63 | −0.9137 | **+0.420** | 0.0312 | 1.246 | 7.092 |
| Square Antiprism | 63 | −0.9137 | **−0.470** | 0.1039 | 1.215 | 22.498 |
| Icosahedron | 63 | −0.9137 | **−0.559** | 0.0443 | 1.693 | 6.305 |
| Cuboctahedron | 63 | −0.9137 | **+0.030** | 0.0648 | 1.541 | 10.975 |
| Heptagonal Prism | 63 | −0.9137 | **+0.024** | 0.2538 | 0.863 | 4.346 |
| 16-cell | 63 | −0.9137 | **+0.325** | 1.000 | 6.411 | 1.000 |
| tetra_sp3_distorted | 63 | −0.9137 | **+0.712** | 0.5398 | 1.950 | 0.558 |

Per-shape ρ now ranges from −0.78 to +0.71 — the v1 degeneracy is
gone. tetra_sp3_distorted ρ = +0.71 shows a strong within-shape R-13
signal; Octahedron and Square Antiprism go strongly negative (response
falls when predicted compat rises). The data structure now has the
shape-to-shape variation the R-13 metric is supposed to expose.

### F_A audit — cross-shape variation restored

| Shape | v1 F_A (Hz) | **v2 F_A (Hz)** |
|---|---|---|
| Tetrahedron | 1.527e9 | 3.033e10 |
| Octahedron | 1.527e9 | 1.038e10 |
| Pentagonal Bipyramid | 1.527e9 | 1.221e10 |
| Square Antiprism | 1.527e9 | 1.038e10 |
| Icosahedron | 1.527e9 | 1.181e10 |
| Cuboctahedron | 1.527e9 | 1.018e10 |
| Heptagonal Prism | 1.527e9 | 1.262e10 |
| 16-cell | 1.527e9 | (varies) |
| tetra_sp3_distorted | 1.527e9 | 4.620e10 |

(v2 numbers approximate from one decoh sample; see
`analyses/r13_v2_raw_spectra/long.json` for per-config values.)

In v1, all 9 shapes shared F_A = 1.527 GHz (FFT bin 15 of the c/(4R)
drive at K=2). v2 shows F_A varies from ~10 GHz to ~46 GHz across
shapes — geometry-dependent cavity eigenmodes are now visible. This is
the structural finding that DISSOLVES v1's "the cross-shape R-13 test
is untestable on T-13 pilot data" conclusion. v2's F_A values are
distinct enough that R-13 cross-shape could in principle be tested
on this dataset (though it remains out of scope here — v2 still asks
the same-shape multi-K question).

## Hypothesis outcome

### Pre-registered falsifier — STILL TRIGGERED, but barely

|Spearman ρ| ≥ 0.3 in the positive direction required. v2 primary ρ =
+0.270 → 0.030 below threshold → **still falsified at the strict
threshold**. The per-K ρ (0.311, 0.272, 0.326) bracket the threshold;
within-K signal is real, between-K pooling is muddled.

### v1 verdict — partially superseded

- **v1 strong-direction-claim (R-13 strongly anti-correlates with
  observed response): SUPERSEDED.** That was an artefact.
- **v1 falsifier-fires claim (R-13 is not load-bearing on this
  dataset): NOT SUPERSEDED.** R-13 is still not load-bearing on the
  strict criterion. The 0.27 vs 0.30 gap is small, but the
  pre-registered threshold is the pre-registered threshold and v2
  does not retune it.

### What is actually happening

1. **Drive-imprint contamination caused v1's wrong-direction ρ.**
   With peaks_top5 = drive comb, F_B/F_A locked to FFT bins; the K=8
   drive-amp was lower than K=3 (closer to a cavity-mode node), so
   observed cross-cavity response RANK-fell with K while predicted
   compat ROSE with K — manufacturing the anti-correlation. v2 removes
   the comb, the cavity's natural-mode amplitude takes over, and the
   sign flips.

2. **Within-K, R-13 partially predicts in 6 of 9 shapes.**
   Per-shape ρ is positive in 6 shapes (max +0.71 for
   tetra_sp3_distorted) and negative in 3 (Octahedron, Square
   Antiprism, Icosahedron go strongly negative). The metric carries
   real signal for some shapes; this should be characterized by
   shape class in a follow-up.

3. **Cross-shape R-13 is now testable on T-13 pilot data** —
   v2's F_A values vary by ~5× across shapes, no longer FFT-bin-
   quantized. The v1 finding "untestable" conclusion is dissolved.
   The proper cross-shape test (per finding 56) is still the
   broadband-sweep venue, but T-13 pilot is no longer a structural
   impossibility for cross-shape R-13.

## Two-context interpretation

### Context A — R-13 has weak-positive within-K predictive value

The pre-registered threshold (0.30) is a strong support requirement.
R-13 v2 clears 0.27 overall, ~0.30 in two of three K strata, and
positive in 6 of 9 shapes. This is a moderate effect, not strong
support. R-13 should not be promoted to a single-cavity coupling
oracle; it should be retained as a candidate predictor with
shape-dependent reliability and a real but limited cross-K signal.

### Context B — R-13 is the wrong test for single-cavity multi-K

R-13 was specified for cross-shape compat (shape A vs shape B). v2
still asks the same-shape multi-K question because that's what T-13
pilot provides. The right R-13 test requires F_TRUE per shape from
broadband eigenmode sweeps and a cross-shape pair-by-pair analysis,
per finding 56's metric framework. v2's contribution is to dissolve
the v1 structural impossibility argument (cross-shape F_A no longer
degenerate); the proper cross-shape test still needs to be run.

### Context C — v1's verdict structure was correct; v1's mechanism was wrong

v1 said R-13 falsified, and v2 says R-13 still doesn't pass the strict
threshold. The verdict survives. But v1 said the mechanism was a
fundamental anti-correlation (R-13 predicts the OPPOSITE of what the
substrate does); v2 shows this was an artefact of drive-imprinting on
F_A and F_B. R-13's prediction direction is correct; its magnitude is
just modest.

## Limitations

1. **Single-cavity dataset.** Same as v1.
2. **The 0.27 vs 0.30 gap is small enough that 5–10 % noise in F_A
   estimation could close it.** If the eigenpeak-identification rule
   were slightly different (e.g. mask_radius=1, or a different per-
   probe magnitude definition), the primary ρ could land above or
   below 0.30. v2 does not profile this sensitivity; a v3 ablation
   would.
3. **Per-shape negative ρ for 3 shapes** is itself an observation
   that deserves explanation. Octahedron, Square Antiprism,
   Icosahedron all go ρ < −0.45; these are the highest-symmetry 3D
   convex shapes in the pilot. A shape-class hypothesis (highest
   symmetry → most degenerate eigenmodes → R-13 fails because there
   isn't a clean dominant peak) is plausible but unverified.
4. **F_B/F_A means range 2.5–9.8 across K** — but with multiplicative
   span >> τ_K, R-13's exp(-log²/σ²) score saturates near zero for
   most configs. Most predicted compat values are tiny; the dynamic
   range of the prediction is mostly in the few-percent of configs
   where F_B is near F_A·τ_K^n for n ∈ {0, 1}. This is genuine to
   the metric, not a v2 problem.
5. **Same eigenpeak-identification protocol as t18a v2.** If that
   protocol has a hidden flaw, both findings inherit it.

## What this implies for next steps

1. **R-13 is NOT a single-cavity coupling oracle.** The strict
   pre-registered threshold (0.30) is not crossed; promotion to an
   operational pair-selection oracle is not warranted on this dataset.

2. **R-13's prediction direction IS correct.** The v1 "predicts the
   wrong direction" finding is reversed; the metric's design is not
   structurally backwards. The remaining gap is magnitude, not sign.

3. **Per-shape negative ρ subset (Oct, SqAnti, Icos) deserves a
   follow-up.** These three highest-symmetry shapes anti-correlate
   strongly; the other 6 shapes positively-correlate. A shape-class
   stratification of R-13's predictive validity is the natural next
   analysis.

4. **Cross-shape broadband eigenfreq test is now back on the table.**
   v2's F_A values are no longer FFT-bin-degenerate; T-13 pilot
   provides the per-shape eigenpeak data the cross-shape R-13 test
   needs. Finding 56's compat-metric matrix could be extended with
   v2's eigenpeak F_A values.

5. **v1 finding 59's "cross-shape R-13 untestable" conclusion is
   superseded** by v2's eigenpeak F_A audit.

## Sources

- Data: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/t13_pilot_results/`.
- Producer: `/root/tpu_resim_2026_05_09/test_t13_comprehensive_sweep.py` on BOX-2.
- Analysis script: `scripts/r13_compat_v2_raw_spectra.py`.
- Outputs: `analyses/r13_v2_raw_spectra/long.json`, `analyses/r13_v2_raw_spectra/summary.json`.
- v1 finding (partially superseded): `tests/lookup_findings/59_r13_compat_score_validation_2026-05-15.md`.
- R-13 metric definition: `physics/frequency_compatibility_metric.md`.
- Companion FDTD compat metric: `tests/lookup_findings/56_fdtd_compat_metric_2026-05-15.md`.
- Companion v2 findings: `findings/58_v2_t18a_raw_spectra.md`, `findings/60_v2_t10_raw_spectra.md`.

## Cross-references

`[[feedback_intellectual_honesty_first]]` (partial reconciliation reported directly — sign flipped, magnitude below threshold).
`[[feedback_findings_documentation_protocol]]`.
`[[feedback_analysis_documentation_protocol]]`.
`[[feedback_verify_summary_stats_against_raw]]` (LOAD-BEARING: v1 used summary stats, v2 used raw spectra — this is the protocol payoff).
`[[gotcha_c_over_4r_heuristic_wrong]]` (still relevant; v2's F_A values are >> 1.5 GHz, so the c/(4R) heuristic is not the cavity's actual dominant mode — confirming the gotcha from a different angle).
Related: v1 finding 59 (partially superseded), v2 companion findings 58-v2 (T-18A — fully reconciled) + 60-v2 (T-10 — partially reconciled). `[[project_cipher_v13_gap_inventory]]` (R-13 per-shape negative-ρ subset is a v13 candidate for shape-class stratification).
