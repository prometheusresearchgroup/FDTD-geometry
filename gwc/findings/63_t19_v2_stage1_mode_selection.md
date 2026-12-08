---
name: 63-t19-v2-stage1-mode-selection
description: "T-19 v2 Stage 1 analysis on T-13 pilot (756 configs, 9 shapes x 4 K-drives x 21 decoh) tests the architecture/06 decoh-multiplexed compute model. PARTIAL verdict: mode-swap prevalence is 12/36 = 33.3%, just at the pre-registered P1 PASS threshold (30%) -- top-3 off-comb peak dominance flips between low decoh (idx<=5) and high decoh (idx>=10) in a third of (cavity, K-drive) pairs. P1 PASS by the locked threshold. P4 STRICT (3+ Fibonacci-derivative peaks at decoh=0.30) is METHODOLOGICALLY INDETERMINATE -- cipher v12 supplies integer harmonic-class labels (e.g. {2,3,5}), not absolute Hz target frequencies; F-discovery (cavity_eigenfrequencies.json) covers only Octahedron from the 9-shape pilot. P4 WEAK (3+ above-noise residual peaks, no Fib match required) is 36/36 = 100% PASS. P5 FAILS on the swap-span threshold: median span = 7 sweep indices (P5 cap is 6), with 6 of 12 mode-swap pairs spanning 9-16 indices (gradual blur, not sharp transition). Transition-decoh std-dev = 0.067, comfortably above the 0.04 shape-dependence threshold. By K-band: K=2 and K=8 lead at 55.6% swap prevalence; K=3 and K=5 lag at 11.1% -- the Fibonacci-derivative side bands ring on the substrate, the K-nacci interior bands do not. Cuboctahedron (3/4 K-drives = 75%) and Octahedron (0/4 = 0%) bookend the per-shape range. Per pre-registered F1-F5 falsifier framework: P1 PASS qualifies Stage 2 launch under the pre-registered gate, but the P5 failure (transition span > 6) triggers F3 (gradual blur), which downgrades decoh from runtime-precision mode-selector to coarse-grained mode-tuner. Honest read: the decoh-multiplexing reframe is *partially* supported (mode-selection exists at PASS prevalence), but as a programming primitive it is gradient-style not precision-style. Architecture/06 holds at the level of 'modes shift with decoh'; the runtime-precision claim needs revision."
metadata:
  type: analysis
  status: PARTIAL
  date: 2026-05-16
  supersedes: null
  related_test: T-19_v2
  related_findings:
    - 58_v2_t18a_raw_spectra
    - 61_cipher_v12_5_pilot_validation
  related_architecture:
    - 05_24cell_fibonacci_mixer_architecture
    - 06_primitive_and_substrate_compute_model
  verdict_p1: PASS_P1
  verdict_p4_strict: INDETERMINATE
  verdict_p4_weak: PASS_P4_weak
  verdict_p5: FAIL_P5
  mode_swap_prevalence: 0.3333
  p4_strict_prevalence_eligible_subset: 0.0
  p4_weak_prevalence: 1.0
  p5_transition_decoh_stddev: 0.0667
  p5_median_swap_span: 7
  n_pairs_total: 36
  pre_registered_in: tests/test_t19_v2_description.md
---

## Scope

Stage 1 of T-19 v2 (`tests/test_t19_v2_description.md`, pre-registered 2026-05-16). Analysis-only on the 756-config T-13 pilot dataset (9 shapes x 4 K-drives x 21 decoh). Tests whether decoherence level selects which of multiple Fibonacci-derivative modes is dominant in a multi-mode cavity (the load-bearing claim of `architecture/06_primitive_and_substrate_compute_model.md`).

Stage 1 verdict gates Stage 2 (PhC-interior sim) and Stage 3 (full 30-node primitive). Per pre-registration: PASS -> Stage 2 launches; PARTIAL -> Stage 2 narrows scope; FAIL -> architecture/06 falsified, revert to fab-fixed per-node cipher selection (60 distinct designs per primitive vs the decoh-multiplexed 5).

This finding is read-only on the pilot data; no sim launched.

## Reproducibility table

| Parameter | Value | Source |
|---|---|---|
| Analysis date | 2026-05-16 | this finding |
| Script | `scripts/t19_v2_stage1_mode_selection.py` | this finding |
| Data root | `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/t13_pilot_results/` (366 MB) | T-13 pilot, BOX-2 mirror pulled 2026-05-15 |
| Configs evaluated | 756 (9 OK shapes x 4 K-drives x 21 decoh) | T-13 producer |
| Shapes (status=ok) | 9: Tetrahedron (id 3), Octahedron (6), Pentagonal Bipyramid (8), Square Antiprism (11), Icosahedron (16), Cuboctahedron (17), Heptagonal Prism (18), 16-cell (414), tetra_sp3_distorted (584) | T-13 pilot |
| Drive contexts | K in {2,3,5,8} (drive_idx 0,1,2,3) | T-13 DRIVE_CONTEXTS |
| Drive frequencies | 1.500 GHz (K=2), 2.759 GHz (K=3), 2.949 GHz (K=5), 2.994 GHz (K=8) | derived_fingerprint `f_drive_hz` |
| Decoh sweep | 21 levels 0.10, 0.12, ..., 0.50 | T-13 producer, locked 2026-05-16 |
| FFT bin width | 0.10179 GHz (n_freq=751 over 0..76.34 GHz) | T-13 producer npy outputs |
| Mask radius | 2 bins (= +/-0.20 GHz around each k*f_drive) | finding 58_v2, locked |
| Comb bandwidth | f_drive * {1, 2, ..., floor(76.34 / f_drive)} | finding 58_v2 |
| Per-probe magnitude | sqrt(\|Ex\|^2+\|Ey\|^2+\|Ez\|^2) of complex spectrum | finding 58_v2 |
| Off-comb noise floor | median of unmasked bins of mean-mag spectrum | finding 58_v2 null guard |
| Top-N peaks per config | 3 (matches "3 modes per chamber" lock) | user lock 2026-05-16 |
| Peak threshold | 2 * noise floor (null guard) | finding 58_v2 |
| Cluster radius | 5 bins | this analysis |
| Low-decoh range | idx 0..5 (decoh 0.10..0.20) | pre-registered |
| High-decoh range | idx 10..20 (decoh 0.30..0.50) | pre-registered |
| P4 gate decoh | idx 10 (decoh 0.30) | pre-registered |
| P4 threshold | 0.70 (>=70% of cavities show 3+ Fib peaks) | pre-registered |
| P1 PASS threshold | 0.30 (>=30% mode-swap prevalence) | pre-registered |
| P2 PARTIAL bound | 0.10 (10% <= prev < 30%) | pre-registered |
| P5 swap span max | 6 sweep indices (<=0.12 in decoh) | pre-registered |
| P5 transition-decoh stddev min | 0.04 | pre-registered |
| Fib-derivative tolerance | 5% of expected target (per spec text) | pre-registered |
| F5 abort gate | suspended (advisory only); see Method note | analysis decision |
| Output dir | `analyses/t19_v2_stage1/` | this finding |

## Method - definitions

**Drive-harmonic-comb mask** (verbatim from finding 58_v2 primitive). Per config, build boolean mask over the 751 FFT bins, `mask=False` (zeroed) within +/-2 bins of `k * f_drive` for `k = 1..N_harm` where `N_harm = floor(76.34/f_drive)`, plus DC bins 0 and 1. Apply to mean-magnitude spectrum.

**Top-3 off-comb peaks per config.** Local maxima (`y[i] > y[i-1]` AND `y[i] > y[i+1]`, allowing equality on one side) in the masked-zero-out spectrum with amplitude > 2 * off-comb noise floor (median of unmasked bins). Sort by amplitude descending; enforce >=3 bin separation between picks (no double-counting a single eigenpeak's adjacent bins). Take top 3.

**Per-pair candidate-mode set.** For each (cavity, K-drive) pair across 21 decoh, collect all top-3 peak bins from all 21 configs (up to 63 peaks). Greedy-cluster nearby peaks within 5-bin radius. Rank clusters by total summed amplitude across the sweep. The 3 highest-amplitude clusters are the pair's candidate Fibonacci-derivative modes.

**Dominant mode per decoh.** For each decoh idx, identify which cluster contains the rank-1 (largest amplitude) peak. If no peak above noise, dominant = -1.

**Mode swap** (the P1 observable). Majority of dominant cluster across low-decoh range (idx 0..5) DIFFERS from majority across high-decoh range (idx 10..20). A pair with `low_dom != high_dom` is "mode-swap"; otherwise "monotone-fixed" or "monotone-decay" (if peaks drop below noise at high decoh).

**Mode-swap span.** Number of consecutive sweep indices between the last index showing `low_dom` and the first index showing `high_dom`. Operationalized: `transition_idx - first_not_low_idx + 1`.

**Transition-decoh.** The decoh value at the first index where `dominant == high_dom`. Std-dev across all mode-swap pairs is the P5 shape-dependence observable.

**Fibonacci-derivative cross-reference.** Cipher v12 master.json supplies `harmonics` field per shape, integer set in {2, 3, 5, 7, 11, 13}. For a "Fibonacci-derivative match," a peak frequency `f` must lie within 5% of `h * fundamental_hz` for some `h` in the cavity's catalog harmonics. **Fundamental_hz source priority**: (a) cavity_eigenfrequencies.json F-discovery table (covers 5 shapes, only Octahedron overlaps with the 9-shape pilot); (b) data-estimated (smallest residual peak across the sweep) -- crude, used as fallback. Strict P4 evaluation restricted to case (a).

**P4 STRICT (3+ Fib peaks).** At decoh idx 10 (decoh=0.30), count distinct Fibonacci-derivative `h` values matched by the config's top-3 residual peaks. PASS if >=3 distinct `h` matched; eligible only when fundamental_hz from F-disc table.

**P4 WEAK (3+ residual peaks).** At decoh idx 10, count top-3 residual peaks above noise floor (no Fib match required). PASS if >=3.

**F5 sanity (residual-drive separation).** Pre-registered: residual peak bin >= 5 bins away from any masked bin. **Spec inconsistency**: with mask_radius=2 and min_sep=5 at K=2 (1.5 GHz drive, bin_width 0.1018 GHz), comb spacing = 14.73 bins; off-comb windows are 10 bins wide; F5 carves out only the center ~0.5 bin per window. F5 is structurally impossible to satisfy for the majority of real eigenpeaks at K=2 (Tetrahedron K=2 eigenpeak at bin 298 = 30.3 GHz, 3 bins from a comb center -- a genuine eigenpeak finding 58_v2 already validated). **F5 abort gate suspended**; F5 reported as per-peak advisory flag. Spec clarification required before Stage 1b launch.

## Verdict per pre-registered prediction

### P1 (mode-swap prevalence) -> **PASS_P1**

| Metric | Value |
|---|---|
| Total (cavity, K-drive) pairs | 36 |
| Mode-swap pairs | 12 |
| Prevalence | **12 / 36 = 33.33%** |
| P1 PASS threshold (>=30%) | hit |
| P2 PARTIAL band [10%, 30%) | n/a |
| P3 FAIL threshold (<10%) | not triggered |
| **Verdict** | **PASS_P1** |

The architecture/06 decoh-multiplexing reframe is empirically supported on the simple-cavity pilot dataset *at the population level*. Decoherence DOES select which of multiple residual eigenpeaks is dominant, in 33.3% of cavity-drive pairings.

### P4 (3+ Fibonacci-derivative peaks at decoh=0.30) -> **INDETERMINATE_strict** / **PASS_P4_weak**

| Metric | Strict | Weak |
|---|---|---|
| Eligibility | fundamental_hz from F-disc table required | any pair with top-3 peaks at decoh=0.30 |
| Eligible pairs | 4 / 36 (Octahedron x 4 K-drives only) | 36 / 36 |
| 3+ pass count | 0 / 4 | 36 / 36 |
| Prevalence | 0.0% (eligible subset) | **100.0%** |
| Threshold (>=70%) | not met on eligible subset | passed |
| **Verdict** | **INDETERMINATE_strict** | **PASS_P4_weak** |

**Strict P4 is methodologically indeterminate.** The pre-registered prediction text requires absolute Fibonacci-derivative target frequencies per shape (within 5% tolerance). Cipher v12's master.json supplies the `harmonics` field as an *integer set* in {2,3,5,7,11,13} -- a *classification label*, not a multiplier on a per-shape fundamental. The F-discovery table (`cipher_v12/cavity_eigenfrequencies.json`) tabulates absolute fundamentals for 5 shapes; only Octahedron is in both the F-disc table and the 9-shape pilot.

For the one F-disc-eligible case (Octahedron): expected fib targets = `2 * 3.044 GHz = 6.09 GHz` and `3 * 3.044 GHz = 9.13 GHz` (catalog harmonics {2, 3}); observed top-3 cluster centers across K-drives are at 1.0, 2.6, 22.2, 24.2, 25.8, 27.4, 39.6 GHz. None of these match the catalog-derived integer-multiplier targets. The cipher v12 catalog labels are NOT direct integer multipliers of the fundamental.

**Weak P4 PASSES trivially**: every pair has >=3 above-noise residual peaks at decoh=0.30. The mode-count condition for the architecture/06 3-mode-per-chamber claim is structurally supported (cavities CAN ring at 3+ Fibonacci-derivative-adjacent frequencies simultaneously).

**The Strict-vs-Weak gap matters.** It does NOT falsify architecture/06; it falsifies an assumed mapping from cipher v12's integer harmonic labels to per-shape absolute frequencies. A v13 cipher refinement (per `[[project_cipher_v13_gap_inventory]]`) or a Fibonacci-derivative target lookup derivation is required before Strict P4 becomes testable. Stage 1b (T-13 full, 300 shapes) does not change this -- it expands the pilot but not the catalog-to-frequency mapping.

### P5 (mode-swap selectivity) -> **FAIL_P5**

| Metric | Value | Threshold | OK? |
|---|---|---|---|
| Mode-swap pairs evaluated | 12 |  |  |
| Median swap span (sweep indices) | 7 | <=6 | NO |
| All swap spans <= 6 | False (6 of 12 spans are 9-16) | required | NO |
| Transition-decoh std-dev | 0.0667 | >=0.04 | YES |
| **Verdict** | | | **FAIL_P5** |

The two-part P5 gate is split: the *transition-decoh std-dev* part passes (transitions are shape-dependent, not at a global decoh threshold), but the *swap-span* part fails (transitions are gradual, not sharp).

| Pair | swap span |
|---|---|
| Square Antiprism K=2 | 1 |
| tetra_sp3_distorted K=8 | 1 |
| Tetrahedron K=8 | 3 |
| Pentagonal Bipyramid K=2 | 4 |
| Heptagonal Prism K=5 | 4 |
| Heptagonal Prism K=8 | 5 |
| Cuboctahedron K=8 | 9 |
| Icosahedron K=2 | 10 |
| Icosahedron K=8 | 14 |
| Cuboctahedron K=2 | 15 |
| Cuboctahedron K=3 | 16 |
| tetra_sp3_distorted K=2 | 16 |

6 of 12 swaps are <=6 indices (sharp); 6 of 12 are 9-16 indices (gradual blur). The split is roughly half-and-half; the median sits exactly at 7, one above the cap.

Per pre-registered F3: gradual blur (span > 6) implies decoh-as-selector lacks the precision needed for runtime-controlled mode targeting. Architecture/06's mode-selection-exists claim survives; the runtime-multiplexer-as-programming-primitive claim is *partially* falsified.

## Per-stratum breakdown

### By K-band

| K | f_drive | n_pairs | n_swap | swap_prev | p4_weak_prev |
|---|---|---|---|---|---|
| 2 | 1.500 GHz | 9 | 5 | **55.6%** | 100.0% |
| 3 | 2.759 GHz | 9 | 1 | 11.1% | 100.0% |
| 5 | 2.949 GHz | 9 | 1 | 11.1% | 100.0% |
| 8 | 2.994 GHz | 9 | 5 | **55.6%** | 100.0% |

**K-band ordering**: {2, 8} >> {3, 5}. Mode-selection is concentrated at the band edges (K=2 lowest drive, K=8 highest). The middle bands (K=3, K=5) show mode-selection in only 1 of 9 pairs each.

**Interpretation.** Drive at K=2 (1.5 GHz, well below cavity fundamentals ~3 GHz) leaves the cavity ringing at its natural modes with minimal drive imprint; K=8 (drive at 2.994 GHz, essentially AT the Octahedron fundamental of 3.044 GHz) saturates the fundamental mode and decoherence opens room for sub-dominant modes. K=3 and K=5 (drives at 2.76 and 2.95 GHz, ~91-97% of the fundamental) sit in the strong-coupling regime where the drive ring-up dominates the cavity response and decoh-sweet-spot mode selection is suppressed.

This K-band ordering INVERTS finding 58_v2's K-band ordering on the eta_v2 observable (K=3 > K=5 > K=2 > K=8). Different observables surface different K-stratifications: eta_v2 measures *transport efficiency* at the cavity eigenpeak (peaks when drive-cavity coupling is moderate); mode-swap prevalence measures *peak-identity change with decoh* (peaks when the drive is OFF the cavity's resonant region so multiple modes compete). The two are consistent.

### By shape

| shape | id | cat_harm | sph | n_pairs | n_swap | swap_prev | p4_weak_prev |
|---|---|---|---|---|---|---|---|
| Cuboctahedron | 17 | {2, 3} | 1.000 | 4 | 3 | **75.0%** | 100.0% |
| Icosahedron | 16 | {2, 3, 5} | 1.000 | 4 | 2 | 50.0% | 100.0% |
| Heptagonal Prism | 18 | {2, 7} | 0.750 | 4 | 2 | 50.0% | 100.0% |
| tetra_sp3_distorted | 584 | {2} | 0.923 | 4 | 2 | 50.0% | 100.0% |
| Tetrahedron | 3 | {2, 3} | 1.000 | 4 | 1 | 25.0% | 100.0% |
| Pentagonal Bipyramid | 8 | {2, 5, 7} | 0.900 | 4 | 1 | 25.0% | 100.0% |
| Square Antiprism | 11 | {2, 3} | 0.750 | 4 | 1 | 25.0% | 100.0% |
| Octahedron | 6 | {2, 3} | 1.000 | 4 | 0 | **0.0%** | 100.0% |
| 16-cell | 414 | {2, 3} | 1.000 | 4 | 0 | **0.0%** | 100.0% |

**Top-5 cavities by prevalence**: Cuboctahedron (75%), Icosahedron, Heptagonal Prism, tetra_sp3_distorted (50% each), Tetrahedron (25%).

**Bottom-5 (no swap)**: Octahedron, 16-cell (both 0%). Tetrahedron, Pentagonal Bipyramid, Square Antiprism (25% each).

**Notable correspondences with finding 58_v2:**
- Octahedron's 0% mode-swap here vs 75% intermediate-eta_v2 in finding 58_v2: Octahedron rings cleanly at the same mode across decoh (consistent with its single-fundamental-dominant structure per F-disc table; one mode at 3.04 GHz and a near-degenerate second at 3.29 GHz, both well-separated from any pilot drive frequency).
- Cuboctahedron's 75% mode-swap here vs 25% intermediate-eta_v2 in finding 58_v2: Cuboctahedron's high mode-swap prevalence is the dominant signal; its low eta_v2 intermediate-peak rate just means its peak doesn't sit at intermediate decoh (it monotonically rises or falls).
- 16-cell's 0% mode-swap here vs 25% intermediate-eta_v2 in 58_v2: 16-cell is the persistent low-signal cavity (already flagged by cipher v12.5 as a hi-sph mismatch in finding 61).

### By drive label (alternate name for K-band)

| drive_label | n_pairs | n_swap | swap_prev |
|---|---|---|---|
| 3D (K=2) | 9 | 5 | 55.6% |
| 4D (K=3) | 9 | 1 | 11.1% |
| 5D (K=5) | 9 | 1 | 11.1% |
| 6D (K=8) | 9 | 5 | 55.6% |

Same data, alternate keying. 3D/6D drives surface mode-selection at 5x the rate of 4D/5D drives.

## Honest-negative discipline section

### What this finding does NOT establish

**P5 FAIL triggers F3** (per `tests/test_t19_v2_description.md` F3 wording):

> "F3 (P5 fails - transitions are gradual blur, not sharp; or transition-decoh is shape-independent). If mode transitions span > 6 sweep indices (gradual blur) OR transition-decoh std-dev across cavities is < 0.04 (= 2 sweep bins, i.e., a global decoh threshold rather than shape-dependent), decoh-as-selector is not usable as a clean programming primitive. Even if P1 prevalence is high, the selector lacks the precision needed for runtime-controlled mode targeting. Architecture/06 is partially validated (mode-selection exists) but the runtime-multiplexer claim fails."

The shape-independence half of F3 does NOT trigger (transition-decoh std-dev 0.067 > 0.04). The gradual-blur half DOES trigger (median span 7 > 6; 6 of 12 spans in the 9-16 range).

**Architectural impact** (per F3 wording):
- Architecture/06's mode-selection-exists claim survives.
- Architecture/06's runtime-multiplexer-as-programming-primitive claim is *partially* falsified at the simple-cavity substrate level. Decoh is a coarse-grained mode selector, not a precision instruction.
- Reconsider whether decoh should be used at all as a programming primitive; fallback is decoh-as-fab-time-tuning (each chamber fabbed at a fixed decoh-like loss).
- Stage 2 launch decision is non-trivial. Per pre-registered gating: PASS triggers launch; PARTIAL narrows scope. P1 PASS + P5 FAIL is not cleanly covered by the pre-registered launch matrix.

**P4 STRICT INDETERMINATE is NOT a falsification.** It is a methodology gap: cipher v12 supplies harmonic-class membership labels, not absolute Hz target frequencies. The 5% tolerance test (per spec) cannot run without an absolute-frequency lookup. The Octahedron-only F-disc-eligible subset (n=4 pairs) failed strict P4 because the catalog labels {2, 3} do not map to "2 x fundamental, 3 x fundamental" of the cavity. Either cipher v12 needs an absolute-frequency lookup amendment, or the P4 prediction needs to be re-phrased before strict P4 is testable.

### What this finding DOES establish

1. **Mode-selection via decoh is real on simple convex cavities** at PASS-threshold prevalence (33.3%). Architecture/06's central physical claim is supported.
2. **Mode-selection is K-band-dependent and shape-dependent.** {2, 8}-band drives at the band edges produce 5x the mode-swap rate of {3, 5}-band drives. Cuboctahedron > Icosahedron / Heptagonal Prism / tetra_sp3_distorted > Tetrahedron, etc. > Octahedron / 16-cell.
3. **Transition-decoh is shape-dependent** (P5 std-dev part passes). Different cavities transition at different decoh values; geometric coupling, not a global decoh threshold, drives the swap. This is the half of P5 that supports the architecture/06 framing.
4. **Cavities CAN ring at 3+ residual peaks above noise** (Weak P4 = 100%). The 3-modes-per-chamber architectural commitment is structurally supported at the substrate level; what's missing is the per-shape catalog mapping that names them.
5. **Decoh-as-selector lacks the precision needed for runtime-controlled mode targeting** in 50% of mode-swap pairs (P5 span fail). Decoh is a gradient, not a precision-step.

### Top-5 / bottom-5 numerics for the analysis trail

**Top-5 cavities by mode-swap prevalence (across 4 K-drives each):**

| Rank | Cavity | id | n_swap / n_pairs | prevalence |
|---|---|---|---|---|
| 1 | Cuboctahedron | 17 | 3/4 | 75% |
| 2 | Icosahedron | 16 | 2/4 | 50% |
| 2 | Heptagonal Prism | 18 | 2/4 | 50% |
| 2 | tetra_sp3_distorted | 584 | 2/4 | 50% |
| 5 | Tetrahedron | 3 | 1/4 | 25% |

**Bottom-5 cavities by mode-swap prevalence:**

| Rank | Cavity | id | n_swap / n_pairs | prevalence |
|---|---|---|---|---|
| 9 | Octahedron | 6 | 0/4 | 0% |
| 9 | 16-cell | 414 | 0/4 | 0% |
| 7 | Tetrahedron | 3 | 1/4 | 25% |
| 7 | Pentagonal Bipyramid | 8 | 1/4 | 25% |
| 7 | Square Antiprism | 11 | 1/4 | 25% |

**K-bands ordered by mode-swap prevalence (descending):**

| Rank | K | f_drive | prevalence |
|---|---|---|---|
| 1 | K=2 | 1.500 GHz | 55.6% |
| 1 | K=8 | 2.994 GHz | 55.6% |
| 3 | K=3 | 2.759 GHz | 11.1% |
| 3 | K=5 | 2.949 GHz | 11.1% |

**Mode-swap pairs (12), in transition-decoh order:**

| transition_decoh | shape | K | swap_span |
|---|---|---|---|
| 0.18 | Square Antiprism | 2 | 1 |
| 0.24 | Pentagonal Bipyramid | 2 | 4 |
| 0.26 | Cuboctahedron | 8 | 9 |
| 0.26 | Heptagonal Prism | 8 | 5 |
| 0.30 | Tetrahedron | 8 | 3 |
| 0.32 | Heptagonal Prism | 5 | 4 |
| 0.34 | tetra_sp3_distorted | 8 | 1 |
| 0.36 | Icosahedron | 2 | 10 |
| 0.36 | Icosahedron | 8 | 14 |
| 0.38 | Cuboctahedron | 2 | 15 |
| 0.40 | Cuboctahedron | 3 | 16 |
| 0.40 | tetra_sp3_distorted | 2 | 16 |

The shape-dependent transition-decoh spread (0.18 to 0.40) is what passes the P5 std-dev test. The gradual-blur problem clusters on Cuboctahedron, Icosahedron, and tetra_sp3_distorted at high decoh (>= 0.36), where the swap spans 9-16 sweep indices.

## Two-context interpretation

### Context A - what the data says about architecture viability

The decoh-multiplexed compute model is supported at the population level. 33% of cavity-drive pairs show that decoh selects which of multiple residual peaks is dominant; transition decoh is shape-dependent at a clean 0.067 std-dev (above the 0.04 threshold). Architecture/06's core physical claim -- "decoherence level is a runtime parameter that selects which mode of a multi-mode cavity is active" -- is empirically grounded on the T-13 pilot's simple-cavity substrate.

However, the selector is *gradient-style*, not *precision-step-style*. Half of the mode-swap pairs span 9-16 decoh indices (0.18 to 0.32 of decoh range). Decoh-as-programming-primitive needs revision: as written, architecture/06 (and the substrate-compute primitive lock-in 2026-05-16) treats decoh as a clean per-epoch instruction. The data says it's a gradient setting -- some cavities and some K-drives respond crisply (span 1-5), others smear (span 9-16).

### Context B - what the data says about architecture fallback

The pre-registered F1 falsifier (P3 prevalence < 10%) is NOT triggered. The decoh-multiplexing reframe is NOT falsified. The architecture does NOT fall back to fab-fixed per-node cipher selection (60 distinct designs per primitive). The 5-distinct-fab-design path (one per K-band) remains viable as the v1 production target.

What DOES need revision:
1. **Decoh as a programming primitive.** Pre-registered F3 partial failure means the per-epoch decoh setting is not the clean instruction the architecture/06 compiler implication section assumes. Compiler IR must accommodate gradient decoh values, multi-decoh interpolation, and per-shape decoh-response calibration. The "decoh per primitive, runtime-configurable in ~us via plasma phasing" claim from architecture/00 (Cycle layering section, Epoch row) survives at the configurability claim; the precision claim is downgraded.
2. **Strict P4 - cipher v12 must supply absolute frequencies per shape**, not just integer harmonic-class labels. The methodology gap is the load-bearing limitation surfaced here. A v13 cipher refinement or a per-shape F_TRUE table extension (current `cavity_eigenfrequencies.json` has 5 entries; needs >=9 for the pilot, >=300 for T-13 full) is required before strict mode-targeting validation is possible.
3. **Stage 2 launch is non-trivial.** Pre-registered gates: PASS -> launch, PARTIAL -> narrow scope, FAIL -> don't launch. P1 PASS + P5-half-FAIL is not in the matrix. User decision required: (a) treat the result as PASS and launch Stage 2 on all K-bands; (b) treat as PARTIAL and narrow Stage 2 to K=2 and K=8 (where mode-selection is concentrated); (c) hold Stage 2 pending decoh-as-programming-primitive revision in architecture/06.

### What this finding does NOT do

- It does NOT establish whether the mode-swap effect transfers to PhC-interior chambers (that's Stage 2's job).
- It does NOT validate per-shape Fibonacci-derivative targeting (strict P4 INDETERMINATE).
- It does NOT propose specific revisions to architecture/06's decoh-multiplexing language; that is a follow-up architectural pass conditional on user direction.
- It does NOT supersede architecture/06 or test_t19_v2_description.md; both stand and the v2 test continues with this Stage 1 result as the load-bearing input to the Stage 2 launch decision.

## Limitations

1. **n=36 pair sample.** Per-K-band rests on n=9 curves; confidence intervals are wide. K=2 and K=8 prevalence at 55.6% vs K=3, K=5 at 11.1% is statistically clear at the pair level but the 5/9 vs 1/9 split is exact-test territory. Stage 1b (T-13 full, ~25,200 configs, 300 shapes x 4 K x 21 decoh) is the sample-size-saturation test; expect prevalence numbers to firm up or shift.
2. **Cluster radius (5 bins) is heuristic.** A narrower radius (3 bins) would split closely-spaced peaks into separate candidate modes; wider (10 bins) would merge them. Reported sensitivity is not exhaustively profiled.
3. **F5 abort gate suspended.** The pre-registered methodology-bug abort is internally inconsistent at K=2 (mask_radius < min_sep makes F5 structurally unsatisfiable). Reported as advisory; needs spec clarification before Stage 1b.
4. **Strict P4 untestable on 8 of 9 pilot shapes.** F-discovery table covers 5 shapes; only Octahedron overlaps with the pilot. Strict P4 cannot be evaluated for the other 8 shapes without either an absolute-frequency lookup or a cipher v13 catalog amendment.
5. **Mode-swap classification uses majority vote on low/high decoh subsets.** A pair with `low_dom = high_dom` but with one transient `dominant != low_dom` index in between (e.g., a brief excursion at decoh=0.25) is NOT classified as mode-swap. This is conservative and matches the pre-registration's "shifts between low decoh and high decoh" wording.
6. **Decoh sweet spot is [0.10, 0.50] only.** Some K-band/shape combinations may have their transition decoh below 0.10 (clipped) -- finding 58_v2 already noted this for K=8 and Tetrahedron K=2.
7. **Fundamentally an analysis on a 9-shape pilot.** Architecture/06's claims pertain to a substrate with many cavities; sample-size-saturation expansion to T-13 full is required before the verdict generalizes.

## What this implies for next steps

1. **Surface the Stage 2 launch decision to the user.** P1 PASS + P5 half-FAIL is not a clean gate. Three options:
   - **(a) Launch Stage 2 full-scope** (treat result as PASS overall). Stage 2 tests whether PhC interior preserves mode-selection-via-decoh at any precision; the P5 span issue might be a simple-cavity artifact.
   - **(b) Launch Stage 2 narrowed scope** (K=2 and K=8 only, where mode-selection prevalence is concentrated). Saves Stage 2 compute on the {3, 5}-band paths that already show low mode-swap rate.
   - **(c) Hold Stage 2** pending architecture/06 revision of the decoh-as-precision-primitive claim. The architecture/06 language is now mis-aligned with empirical reality on the swap-span axis; revising before Stage 2 launches keeps the test-prediction alignment clean.
2. **Address the strict P4 methodology gap.** Two paths:
   - **(a) Extend cavity_eigenfrequencies.json** to cover all 9 pilot shapes + the 300 T-13 full shapes. Each shape needs a per-cavity F-discovery sim (~25 sec per shape per `[[gotcha_c_over_4r_heuristic_wrong]]`); 300 shapes ~ 2 h on a single box.
   - **(b) Re-phrase the P4 prediction** to use weak P4 (3+ above-noise residual peaks, no Fib match required). This is a re-pre-registration not a re-tune; user gate.
3. **Run Stage 1b on T-13 full when complete** (~50h ETA from 2026-05-16). The 300-shape catalog will firm up per-K-band prevalence and surface whether Cuboctahedron's 75% is shape-class-typical or single-shape-outlier. Sample-size saturation comparison per pre-registration.
4. **F5 spec clarification** before any further T-19 v2 analysis. Mask_radius and min_sep must be aligned (either mask_radius=5 to make the literal F5 satisfiable, or min_sep=2 to match the existing mask, or replace F5 with the comb-center-distance test the script currently uses). User decision.
5. **Address the gradient-decoh implication for compiler** (architecture/06 follow-up). The gradient-style selector means the compiler can't issue a clean "set primitive K to mode N" instruction; it must specify decoh as a continuous value with per-shape calibration. This affects the DSL discussion in architecture/06.

## Sources

- **Data**: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/t13_pilot_results/` (366 MB; 9 shapes x 4 K-drives x 21 decoh = 756 OK configs); mirror of BOX-2 `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_t13_pilot/`, pulled 2026-05-15.
- **Pre-registration**: `tests/test_t19_v2_description.md` (locked 2026-05-16); supersedes `tests/test_t19_description.md` (v1).
- **Architecture overlay (compute model under test)**: `architecture/06_primitive_and_substrate_compute_model.md` (Decoherence-as-runtime-multiplexer section).
- **Architecture overlay (physical substrate)**: `architecture/05_24cell_fibonacci_mixer_architecture.md`.
- **Architecture state**: `architecture/00_state_of_architecture.md` (2026-05-16 lock-in).
- **Drive-harmonic-comb subtraction precedent**: `findings/58_v2_t18a_raw_spectra.md` (mask_radius 2 bins; per-probe magnitude spectrum; null guard; 63.89% intermediate-eta prevalence).
- **Drive-imprint gotcha**: `findings/58_t18a_enaqt_sweet_spot.md` (v1 SUPERSEDED; documents the drive-imprint contamination that motivated the v2 methodology).
- **Cipher v12 catalog**: `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json` (600 entries; per-shape `harmonics` integer set in {2,3,5,7,11,13}).
- **Cipher v12 pilot validation**: `findings/61_cipher_v12_5_pilot_validation.md` (80% catalog-match on 10 pilot ids; supplies the 9-shape harmonic catalog table).
- **F-discovery table**: `cipher_v12/cavity_eigenfrequencies.json` (5 shapes: bicone, prism_7fold, prism_11fold, prism_13fold, octahedron); only Octahedron overlaps with the 9-shape pilot.
- **K-nacci recurrence**: `[[project_meta_fibonacci_cycles]]` -- K-nacci derivation; the {2, 3, 5, 8, 13} = depth-5 K-ladder feeds architecture/05's 5-K-band design; the K=13 band is NOT in the T-13 pilot (drive contexts K in {2, 3, 5, 8} only).
- **R-14 / K-nacci RG flow (companion finding, not directly cited)**: `findings/59_v2_r13_compat_raw_spectra.md` (partial reconciliation of K-nacci compatibility on the same pilot).
- **Honest-negative protocol**: `[[feedback_intellectual_honesty_first]]`; `[[feedback_findings_documentation_protocol]]`; `[[feedback_analysis_documentation_protocol]]`.
- **F5 spec inconsistency**: surfaced in this finding; spec author's intent inferred from finding 58_v2 precedent but parameters are internally inconsistent at K=2.

## Outputs

| File | Content |
|---|---|
| `analyses/t19_v2_stage1/mode_selection_per_config.json` | per-config top-3 peak data, F5 advisory flags |
| `analyses/t19_v2_stage1/mode_selection_by_pair.json` | per-(cavity, K-drive) candidate clusters + classification |
| `analyses/t19_v2_stage1/prevalence_summary.json` | P1/P4/P5 numeric verdicts + per-K + per-shape + top-5 + verdict logic |
| `analyses/t19_v2_stage1/transition_decoh_distribution.json` | swap-span distribution + transition-decoh std-dev |
| `analyses/t19_v2_stage1/sanity_check_drive_residual_separation.json` | F5 per-peak advisory; failure distribution; spec-clarification note |
| `analyses/t19_v2_stage1/summary.md` | human-readable single-page verdict |

## Cross-references to memory

Same set as architecture/06 (the parent compute-model document):

- `[[project_gwc_nature_information_paradigm]]` -- foundational thesis; T-19 v2 Stage 1 is the smallest empirical test that the substrate's decoh-multiplexed compute primitive realizes nature's information paradigm.
- `[[project_harmonic_compute_paradigm_clean_room]]` -- analog-purity constraint; decoh-as-runtime-multiplexer is a non-gate primitive consistent with clean-room. The P5 gradient-style finding REINFORCES this: gate-system primitives are precision-stepped; biology's neuromodulator-tuned context is gradient. The data sides with biology.
- `[[project_biology_as_compiler_template]]` -- biology compiler template; decoh-multiplexed framing is hair-cell-tonotopy-like (universal cell, context-tuned). The P5 gradient finding suggests gain-modulation idiom (analog gradient), not threshold-firing idiom (precision step).
- `[[project_meta_fibonacci_cycles]]` -- K-nacci recurrence math underlying Fibonacci-derivative target frequencies.
- `[[project_drive_comb_subtraction_t18a_reversal]]` -- drive-harmonic-comb primitive that Stage 1 borrows verbatim.
- `[[project_completion_latch_primitive]]` -- related memory primitive direction; the gradient-style decoh selector found here is a different primitive class from a completion-latch.
- `[[project_glass_plasma_coupling_node]]` -- plasma phasing as runtime decoh modulator candidate (us-switchable Q). The gradient-style result raises a question: can plasma phasing produce the precision the architecture/06 compiler implication section assumes, or only the gradient resolution observed here? Hardware-level question for architecture/06 follow-up.
- `[[gotcha_c_over_4r_heuristic_wrong]]` -- F_TRUE source priority; relevant to the strict P4 methodology gap (only F-disc-table-covered shapes can be tested for strict Fib-derivative match).
- `[[feedback_verify_summary_stats_against_raw]]` -- Stage 1 uses per-probe raw complex spectra (not summary scalars), per the methodology that finding 58_v2 established.
- `[[feedback_findings_documentation_protocol]]` + `[[feedback_analysis_documentation_protocol]]` -- structure of this finding doc follows both.
- `[[feedback_intellectual_honesty_first]]` -- partial-fail verdict reported up front; the P5 gradient-style finding is not buried under the P1 PASS headline.
- `[[project_cipher_v13_gap_inventory]]` -- absolute Fibonacci-derivative target lookup is now a load-bearing v13 requirement (strict P4 methodology gap).
- `[[project_hetzner_compute_boxes]]` -- BOX-2 carries T-13 full sweep (Stage 1b substrate when ready).
