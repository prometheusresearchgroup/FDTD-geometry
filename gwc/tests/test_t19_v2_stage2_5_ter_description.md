---
name: t19-v2-stage2-5-ter-drive-frequency-scan
description: "Stage 2.5-ter is the pre-registered drive-frequency falsification test for the TLT frequency-drive-dimensional-lift hypothesis. Per finding 74 (lit review): orthodox synthetic-dim/Floquet theory predicts smooth crossover and (nN±1) HHG selection; TLT real-dim-coupling predicts a sharp drive-frequency threshold for cycle-crossing AND preferential {7,9,11,13} harmonic locking distinct from orthodox HHG selection rules. Stage 2.5-ter REFINED 2026-05-16 scans drive frequency at f_0, 4·f_0 (non-K control), 7·f_0 (frustration-prime cycle-2 operational), 8·f_0 (K-Fibonacci cycle-2 formal), 13·f_0 (K=13/prime-13 cycle-3 coincidence) on 3 cipher-v12 K=2 chambers (Pentagonal Bipyramid id=8 sph=0.900, tetra_sp3_distorted id=584 sph=0.923, Cuboctahedron id=17 sph=1.000) using the Stage 2 simple-cavity FDTD engine (variant 2a). Two prediction axes — K-Fibonacci formal {2,3,5,8,13,21,34} and frustration-prime operational {7,9,11,13} — are distinct and must be probed independently at cycle-2 (Drive C 7× resolves operationally, Drive D 8× resolves formally). Three measurements per drive: (1) mode-swap prevalence via Stage 1b auto-axis primitive (finding 64); (2) harmonic-order spectrum of probe response (drive-comb-subtracted per [[project_drive_comb_subtraction_t18a_reversal]]); (3) K-nacci recurrence-structure secondary readout — peak-spacing distribution + consecutive-ratio vs τ_K dominant K-nacci root in band [0.5·f_drive, 1.5·f_drive] — applied uniformly across all drives including non-K control B to establish baseline per [[feedback_intellectual_honesty_first]]. Six verdicts pre-registered (V0 orthodox-only/cycle-locking falsified, V1 frust-prime axis primary, V2 K-Fib axis primary, V3 both axes load-bearing strongest-TLT, V4 TLT supported combined cycle-2+cycle-3, V5 counter/suppression, V6 indeterminate). Substrate apples-to-apples with Stage 2 (3 of Stage 2's 4 shapes; Icosahedron id=16 excluded to keep compute trim). Numerical caveats: SAMPLE_EVERY=1 (Stage 2 uses 2) → post-sample Nyquist ~152 GHz, all drives safe; mesh resolution at Drives C/D/E degraded (3-8 cells/λ for C/D, 1.9-4.5 for E) — acceptable for peak-rank + recurrence-structure (ratio) readout but not precise spectral magnitude. Pre-registered before code: outcomes binding regardless of which interpretation they support."
metadata:
  type: simulation_falsification
  status: PRE_REGISTERED
  parent: T-19 v2 Stage 2
  related_test: T-19 v2 Stage 2 (PhC interior); Stage 1b (auto-axis polarization analysis); T-18A (drive-comb subtraction)
  date: 2026-05-16
  pre_registered_before_launch: 2026-05-16
  refined: 2026-05-16 (5-drive grid; two-axis distinction; recurrence-structure secondary readout; 6-verdict scheme)
  precursors:
    - findings/74_frequency_drive_dimensional_lift_lit.md (the lit review that established the test design)
    - physics/frequency_drive_dimensional_lift_hypothesis.md (the hypothesis being tested)
    - findings/61_cipher_v12_5_pilot_validation.md (K=2 chamber selection by sphericity)
    - findings/64_t19_v2_stage1b_polarization_resolved.md (auto-axis methodology; project-wide primitive #2)
    - scripts/t19_v2_stage1b_polarization.py (auto-axis implementation; reuse as-is)
    - scripts/test_t19_v2_stage2_phc.py (Stage 2 producer; the FDTD engine pattern Stage 2.5-ter adapts)
    - cipher_v12/cavity_eigenfrequencies.json (would supply f_0 but Stage 2 shapes are NOT tabulated; F-discovery per shape applies, same as Stage 2)
    - findings/58_v2_t18a_raw_spectra.md (drive-harmonic-comb subtraction primitive)
  feeds_into:
    - finding 74 verdict closure (test outcome binds the lit-review pre-registered verdicts)
    - architecture/07 K-nacci ladder framing (verdict speaks to whether drive-programmed K-ladder access is real)
    - patent strategy (if TLT-supporting: 5th bound axis "K-nacci-quantized drive ladder" graduates to claim novelty trio per finding 74)
---

## Status

Per `[Test Description First]` protocol: this document is written BEFORE the Stage 2.5-ter producer and BEFORE its launch. Pre-registered verdicts below are binding.

## Scope

Stage 2.5-ter is the **frequency-drive dimensional-lift falsification test** pre-registered in finding 74 §"Stage 2.5 / Stage 3 falsification test design" (finding 74 lines 236-299). It is a *small* test (~3-8 minutes on BOX-1 8 workers, total compute 252 configs) inserted between Stage 2 and T-13-full in the BOX-1 queue chain. It does NOT replace Stage 2.5-bis (plasma; finding 72) or alter the in-progress Stage 2 PhC-interior sweep. The 3 chambers are a strict sphericity-spread subset of Stage 2's 4 (id=8, id=584, id=17; Icosahedron id=16 excluded only to keep compute trim — Stage 2 covers it for apples-to-apples reference).

The hypothesis being tested (per `physics/frequency_drive_dimensional_lift_hypothesis.md`): drive frequency above a TLT-cycle-crossing threshold dynamically accesses a higher cycle (K=3 / K=5 / K=8 structure) that the static eigenmode count cannot host AND the harmonic-order spectrum preferentially locks to frustration primes {7, 9, 11, 13}, distinct from orthodox HHG (nN±1) selection rules.

The orthodox corpus (per finding 74) is sufficient to design a clean falsification test. The hypothesis is interpretation-distinguishing, not signature-establishing: orthodox synthetic-dim/Floquet + non-perturbative HHG already cover the empirical signatures the TLT framing predicts EXCEPT for two specifics: (a) a sharp drive threshold (vs orthodox smooth crossover) and (b) frustration-prime preferential locking (vs (nN±1) selection rule). Stage 2.5-ter Drives C and D test those two specifics directly.

## Method

### Substrate

Three cipher v12 K=2 chambers, simple cavity (Stage 2 variant 2a; no PhC interior):

| id | topology | sphericity | CN | catalog harmonics | role |
|----|----------|-----------:|---:|-------------------|------|
| 8 | Pentagonal Bipyramid | 0.900 | 7 | {2, 5, 7} | low-sphericity anchor; the architecture doc-05 default v1 outer shell |
| 584 | tetra_sp3_distorted | 0.923 | 4 | {2} | mid-sphericity; K=2 pure |
| 17 | Cuboctahedron | 1.000 | 12 | {2, 3} | high-sphericity; Stage 1 mode-swap winner |

Excluded from Stage 2.5-ter (used in Stage 2): Icosahedron id=16 (sph 1.000) — excluded only to halve high-sphericity compute since id=17 already anchors the top of the range. Stage 2 runs id=16 at Drive A (= f_0); inter-test comparability preserved at the baseline.

Sphericity span: 0.900 → 0.923 → 1.000. Per finding 61, sphericity drives K-selection in cipher v12.5; sweeping sphericity within K=2 lets us check whether any drive-induced K-jump scales with sphericity (a TLT prediction: low-sphericity chambers should hit the threshold first).

### Two prediction axes — K-Fibonacci formal vs frustration-prime operational (refined 2026-05-16)

The prior build conflated two ladders. They are distinct:

| Ladder | Values | Source | Cycle-2 access |
|---|---|---|---|
| K-Fibonacci formal | {2, 3, 5, 8, 13, 21, 34} | Recurrence depth a_n = Σ a_{n-i}, i=1..K. K = Fib(3..9). | K=8 (Drive D) |
| Frustration-prime operational | {7, 9, 11, 13} | 2j of cycle's intruder orbital (f_{7/2}, g_{9/2}, h_{11/2}, i_{13/2}). From magic-number derivation. | prime 7 (Drive C) |

They only coincide at cycle-5 (K=34 / prime 13). Cycle-2 must be probed at BOTH 7× (Drive C) AND 8× (Drive D); cycle-3 is probed at 13× (Drive E). The prior single-Drive-D=13× config could not distinguish these.

### Five drive conditions

For each chamber, drive frequency = N × first eigenpeak f_0, where f_0 is rediscovered per chamber via the broadband-impulse F-discovery pass shared with Stage 2 (per `[[gotcha_c_over_4r_heuristic_wrong]]`; the Stage 2 PILOT_SHAPE_IDS are NOT in `cipher_v12/cavity_eigenfrequencies.json`, so F-discovery applies).

| label | multiplier | role | hypothesis discriminant | mesh status |
|-------|-----------:|------|-------------------------|-------------|
| Drive A | 1·f_0 | baseline | resonant fundamental; both orthodox + TLT predict response | full mesh |
| Drive B | 4·f_0 | NON-K, NON-PRIME control (load-bearing falsifier of cycle-locking) | orthodox HHG (nN±1) expected; cycle-locking predicts NO abrupt structure | full mesh (~6-15 cells/λ) |
| Drive C | 7·f_0 | frustration-prime cycle-2 operational (NEW) | TLT-frust-prime: abrupt structure; orthodox: no preferential 7× signal | mesh-degraded (~3.6-8.3 cells/λ); peak-rank + recurrence-structure readout |
| Drive D | 8·f_0 | K-Fibonacci cycle-2 formal (NEW) | TLT-K-formal: abrupt structure WITH τ_8 recurrence; chi^(K): single 8× peak without recurrence | mesh-degraded (~3.1-7.3 cells/λ); peak-rank + recurrence-structure readout |
| Drive E | 13·f_0 | K=13 / prime-13 coincidence; cycle-3 | TLT: abrupt structure WITH τ_13 recurrence; orthodox: (nN±1) | mesh severely degraded (~1.9-4.5 cells/λ); peak-rank + recurrence-structure readout |

**Drive B (4×) is the LOAD-BEARING falsifier of cycle-locking.** Signal at Drive B contaminates every other reading. Document explicitly when reporting verdicts. Drive 2× (prior build's Drive B) is DROPPED — second-harmonic baseline doesn't test either ladder and Stage 2 already covers fundamental-region response; compute is reallocated to Drives C/D.

### Numerical caveats (load-bearing — see Stage 2.5-ter producer header)

1. **Mesh resolution at expected F_TRUE = 3-7 GHz (DX = 1.72 mm)**:

   | drive | f_drive range | cells/λ range | classification |
   |---|---|---|---|
   | A (1×) | 3-7 GHz | 25-58 | excellent |
   | B (4×) | 12-28 GHz | 6-15 | acceptable |
   | C (7×) | 21-49 GHz | 3.6-8.3 | DEGRADED |
   | D (8×) | 24-56 GHz | 3.1-7.3 | DEGRADED |
   | E (13×) | 39-91 GHz | 1.9-4.5 | SEVERELY DEGRADED |

   Pre-registered concession: Drives C/D/E verdicts interpreted on PEAK RANK + RECURRENCE-STRUCTURE (consecutive-ratio τ_K), NOT spectral magnitude. The verdict still discriminates: rank ordering + τ_K ratio are qualitatively different from (nN±1) regardless of mesh-induced amplitude noise.

2. **Nyquist.** SAMPLE_EVERY=1 → post-sample fs ~ 305 GHz, Nyquist ~152 GHz. All five drives are safely below Nyquist across the expected F_TRUE range. Pre-flight skip-and-log applied if any (shape, drive) lands above Nyquist (defensive only).

3. **Drude/material physics at THz/optical.** At F_TRUE ~ 7 GHz the higher-order drives lie below optical bands; Drive E = 91 GHz is well within metal-PEC regime. The Stage 2 engine is non-dispersive PEC (σ=1e7); no Drude correction at this engine level. Flagged for downstream interpretation only.

### Sweep grid

| axis | values | count |
|------|--------|------:|
| shape ids | [8, 584, 17] | 3 |
| drives | [A, B, C, D, E] = [1, 4, 7, 8, 13] × f_0 | 5 |
| variants | [2a] only (no PhC; Stage 2's 2b/2c are out of scope for Stage 2.5-ter) | 1 |
| decoh indices | [0, 2, 4, 6, 10, 14, 20] = 7-point coarse grid covering Stage 2's 21-point range | 7 |
| total configs | 3 × 5 × 1 × 7 | **105** |

Decoh grid choice: 7-point coarse (decoh values 0.10, 0.14, 0.18, 0.22, 0.30, 0.38, 0.50) covers the same range as Stage 2's 21-point. Coarser grid is justified because Stage 2.5-ter's measurement is drive-frequency-axis-primary; decoh sweep is secondary (used only to compute mode-swap prevalence as Stage 1b does). 7 points is the minimum to robustly classify mode-swap pairs (Stage 1's `LOW_DECOH_IDX_MAX` / `HIGH_DECOH_IDX_MIN` need at least 2 each end + 3 mid).

### Measurements

#### Measurement 1: mode-swap prevalence per drive condition

Apply Stage 1b's auto-axis methodology (`scripts/t19_v2_stage1b_polarization.py::stokes_to_pol_pair(mode='auto')`) to the per-config probe spectra. For each (shape, drive) pair, sweep decoh and compute:

- per-decoh dominant cluster (function `dominant_cluster_per_decoh` reused verbatim)
- low/high decoh majority cluster (`classify_pair` reused verbatim)
- is_mode_swap boolean

**Pre-registered metric:** mode-swap prevalence per drive condition = fraction of (shape, drive) pairs with `is_mode_swap = True` out of 3 pairs (1 per shape). Same threshold convention as Stage 1b. **Note small denominator (3 pairs per drive condition)**: prevalence reported as raw fraction; binomial confidence interval reported in analysis-time per honest-discipline.

#### Measurement 2: harmonic-order spectrum of response field (PRIMARY readout)

For each config, compute the FFT of the center-probe Ez time-series (already saved as `npy_bundle/global_field_E_ez.npy` in Stage 2's output convention). Identify peaks via the producer's `detect_peaks` primitive. For each peak, compute its harmonic order relative to f_0 (NOT f_drive — the f_0 normalization is what makes the {7,9,11,13} signature comparable across drives).

Apply **drive-comb subtraction** (per `[[project_drive_comb_subtraction_t18a_reversal]]`): the broadband Gaussian noise drive at f_drive deposits a comb of peaks at the drive's harmonics; those are the *injected* spectrum, not the cavity *response*. Subtract by masking off comb bins at integer multiples of f_drive ± 2 bins. Default ON for Drives C/D/E where drive-harmonic contamination is most likely; OFF for Drives A/B.

For each (shape, drive) pair, record:

- top-10 cavity-response peak harmonic orders (relative to f_0)
- match against orthodox HHG (nN±1) odd-integer ladder fraction
- match against TLT frustration-prime {7, 9, 11, 13} fraction

**Pre-registered metric (primary):** TLT-vs-orthodox harmonic-locking discriminant = (TLT_fraction − orthodox_fraction) per (shape, drive) pair.

#### Measurement 3: K-nacci recurrence-structure (SECONDARY; refined 2026-05-16)

Peak-rank alone (Measurement 2) cannot distinguish ordinary chi^(K) nonlinear up-conversion — which always yields a peak at the drive multiplier (8-photon process produces some 8× response) — from genuine K-nacci-recurrence cycle-promotion. The TLT-specific signature is that response at a K-Fibonacci multiplier exhibits **K-nacci recurrence structure**: a comb of peaks whose consecutive-frequency ratios approach the dominant root τ_K of x^K = Σ_{i=1..K-1} x^{K-i}.

**Tabulated τ_K values used by the analyzer:**

| K | τ_K | note |
|--:|---:|---|
| 7 | 1.9836 | heptanacci |
| 8 | 1.9919 | octonacci (Drive D target) |
| 13 | 1.9998 | (Drive E target) |
| 4 | 1.9276 | tetranacci (NOT used as comparison for Drive B — B is non-K-target; see honest-discipline note below) |

For each (shape, drive, decoh) config, the analyzer computes within band f ∈ [0.5·f_drive, 1.5·f_drive]:

1. Local-max peak locations and magnitudes (drive-comb-subtracted if `comb_subtract_applied`).
2. Consecutive-peak frequency ratios r_i = f_{i+1}/f_i.
3. Median ratio compared to τ_K(target) within tolerance ±5%.
4. Peak count vs K-specific threshold.

**Cycle-promotion gate** (true iff all of: ratio_match=True AND peak_count ≥ K-specific threshold):

| drive | target K | min peaks | τ_K target |
|---|---:|---:|---|
| C (7×) | 7 | 5 | 1.9836 |
| D (8×) | 8 | 6 | 1.9919 |
| E (13×) | 13 | 10 | 1.9998 |
| B (4×) | None (control) | — | — (no expected ratio; baseline) |
| A (1×) | None | — | — (baseline) |

**Honest-discipline note** (per `[[feedback_intellectual_honesty_first]]`): the recurrence-structure analyzer is applied UNIFORMLY across every drive, including the non-K control Drive B (4×) and the fundamental Drive A. This establishes the baseline noise distribution — peak counts, irregular-ratio distributions — against which the K-multiplier drives are scored. Drive B is *not* expected to satisfy any τ_K signature; if it does (e.g., median ratio drifts toward τ_4 = 1.928 by accident), the test as a whole is contaminated and verdicts cannot be cleanly resolved. The analyzer records `kfib_target=None` for non-K drives and returns `cycle_promotion_signature=None` (not False), to keep the audit trail clean.

**Pre-registered metric (secondary):** for each K-Fibonacci drive (C/D/E), `cycle_promotion_signature` = True/False derived from peak-count + ratio-match conjunction. Verdict primary axis is harmonic-locking peak-rank; the recurrence-structure signature is the cycle-promotion-vs-chi^(K) distinguishing secondary.

### Output schema

Per-config outputs follow Stage 2 schema verbatim:
- `fdtd_<shape>_<topology>_drive<drive_idx>_2a_decoh<dc>.json` — config record
- `derived_fingerprint_<shape>_d<drive_idx>_2a_dc<dc>.json` — derived metrics
- `npy_<shape>_d<drive_idx>_2a_dc<dc>/` — full vert_E + vert_H + global_Ez + spectra + noise_drive

Plus Stage 2.5-ter-specific summary:
- `stage2_5_ter_summary.json` — per (shape, drive) mode-swap classification, harmonic-order spectrum, comb-subtraction flag, discriminant values

## Pre-registered verdicts (BINDING; refined 2026-05-16)

The non-K Drive B (4×) is the **load-bearing falsifier of cycle-locking**. Signal there contaminates all other readings; every verdict below explicitly conditions on Drive B behavior.

### V0: ORTHODOX-ONLY / CYCLE-LOCKING FALSIFIED
- Mode-swap prevalence and harmonic-spectrum peaks scale SMOOTHLY across the 1× → 4× → 7× → 8× → 13× sequence; no sharp threshold at K-Fibonacci or frustration-prime multipliers.
- Top-10 harmonics across Drives C/D/E follow (nN±1) per Neufeld 2018, NOT preferentially on {7,9,11,13}.
- No recurrence-structure (τ_K consecutive-ratio match) at K-multiplier drives (C/D/E) above the non-K control Drive B baseline.
- **Verdict text:** "Stage 2.5-ter outcome consistent with orthodox synthetic-dim/Floquet + (nN±1) HHG. Cycle-mapping prediction FAILS. Synthetic-dim engineering may still be real but the cycle-mapping interpretation receives no empirical lift. Architecture/07 K-nacci ladder framing stays interpretation-only, not architecturally load-bearing."

### V1: FRUSTRATION-PRIME AXIS PRIMARY
- Drive C (7×) shows abrupt structure: harmonic-locking discriminant ≥ +0.3 vs Drive B; AND/OR mode-swap prevalence ≥ Drive B + 2/3.
- Drive D (8×) does NOT show abrupt structure (discriminant ≤ Drive B + 0.1; no τ_8 recurrence-structure signature).
- Drive B (4×) shows NO abrupt structure.
- **Verdict text:** "Frustration resolution is the operational axis for cycle-2 transition. K-Fibonacci formalism is bookkeeping. Architecture/07 reframed: drive-programmed K-ladder access operates on the prime-{7,9,11,13} axis, not the {2,3,5,8,13,21,34} K-formal axis. Patent strategy updates: K-nacci drive ladder is prime-indexed."

### V2: K-FIBONACCI AXIS PRIMARY
- Drive D (8×) shows abrupt structure WITH recurrence-structure signature: cycle_promotion_signature=True (≥6 peaks in band [4·f_0, 12·f_0], consecutive-ratio within ±5% of τ_8 ≈ 1.992).
- Drive C (7×) does NOT show abrupt structure.
- Drive B (4×) shows NO abrupt structure.
- **Verdict text:** "K-formal is the operational axis for cycle-2 transition. Frustration primes are downstream consequence of the K-Fibonacci recurrence structure. Architecture/07 K-ladder framing receives empirical lift on the {2,3,5,8,13,21,34} axis directly. Patent strategy updates: K-nacci drive ladder is recurrence-indexed."

### V3: BOTH AXES LOAD-BEARING (STRONGEST TLT-SUPPORTING OUTCOME)
- Drive C (7×) AND Drive D (8×) BOTH show abrupt structure (per V1/V2 criteria each).
- Drive D additionally shows τ_8 recurrence-structure signature.
- Drive B (4×) does NOT.
- **Verdict text:** "Cycle-2 transition resolves BOTH operationally (prime 7) AND formally (K=8). Frustration-prime axis and K-Fibonacci axis are co-load-bearing, not redundant. Strongest TLT-supporting outcome from Stage 2.5-ter. Major IP / publication implication. Triggers Stage 3 expansion (cycle-crossing follow-up at higher cycles + plasma substrate cross-check via Stage 2.5-bis). Architecture/07 K-ladder framing receives empirical lift on BOTH axes."

### V4: TLT EMPIRICALLY SUPPORTED (COMBINED CYCLE-2 + CYCLE-3)
- Drive E (13×) shows abrupt structure WITH recurrence-structure τ_13 signature (≥10 peaks in band [6.5·f_0, 19.5·f_0], consecutive-ratio within ±5% of τ_13 ≈ 1.9998).
- AT LEAST ONE cycle-2 axis (Drive C OR Drive D) also shows abrupt structure per V1/V2 criteria.
- Drive B (4×) does NOT show abrupt structure.
- **Verdict text:** "Frustration-prime locking {7,9,11,13} preferential vs orthodox (nN±1) — cycle-2 (operationally OR formally) AND cycle-3 both supported. TLT real-dim-coupling supported across at least two cycles. First published case of frustration-prime-preferential harmonic locking. Triggers Stage 3 multi-cycle confirmation."

### V5: COUNTER / HYPOTHESIS FALSIFIED AT THIS SUBSTRATE
- Drives C, D, E all show LESS total field energy than Drives A, B (off-resonance suppression dominates).
- **Verdict text:** "Stage 2.5-ter falsifies frequency-drive-dimensional-lift at simple-cavity K=2 substrate. High-drive regime suppresses, not lifts. Hypothesis FALSIFIED for this substrate class; reroute investigation to plasma substrate (Stage 2.5-bis, finding 72)."

### V6: MIXED / INDETERMINATE
- Outcome falls outside V0-V5 decision regions.
- **Verdict text:** "Stage 2.5-ter result indeterminate at small denominator (n=3 per drive). Document specific failure mode and pre-register follow-up. Common failure modes: (a) Drive B contaminates with abrupt structure (cycle-locking falsified by mechanism leakage; V0 implied but mechanism unclear); (b) Drive D peak-rank shows {7,9,11,13} signal but τ_8 recurrence-structure absent — chi^(K) up-conversion without cycle-promotion; (c) only one of three shapes flips — substrate-specificity question."

## Test outline

1. **Producer build (this session, refined 2026-05-16).** `scripts/test_t19_v2_stage2_5_ter_drive_freq_scan.py`, sibling of Stage 2 producer. Variant 2a only; 5 drive conditions (refined from 4); auto-axis Stokes computation hook into the analysis-time post-processing (the per-config sim outputs the raw vert_E/vert_H, the analysis is downstream). Recurrence-structure secondary readout (τ_K consecutive-ratio in band) built into per-config producer output.
2. **Smoke test locally** (1 config, ~10-20 s).
3. **Deploy to BOX-1** (<BOX1_IP>, /root/tpu_resim_2026_05_09/).
4. **Chain into BOX-1 queue:** `scripts/queue_stage2_5_ter_after_stage2.sh` — daemon waits for Stage 2 sentinel, then fires Stage 2.5-ter, then drops its own sentinel. Daemon reads the producer file from disk at fire time (NOT snapshot at arm time), so in-place producer updates propagate to the actual run.
5. **Expected wall time:** 105 configs × ~15-30 s/config (SAMPLE_EVERY=1 ≈ 2× slower than Stage 2's 7-15 s) / 8 workers (BOX-1 8 vCPU, NOT 16) ≈ **4-7 minutes total**.
6. **Analysis launch:** SEPARATE analysis script (Stage 1b-style), to be written when the sim completes. Will aggregate per-config `recurrence_structure_metrics` + `harmonic_locking_metrics` + mode-swap classification across (shape, drive) into the 6-verdict decision table.

## Sources

- `findings/74_frequency_drive_dimensional_lift_lit.md` (the lit review establishing the test design; lines 236-299 are §"Stage 2.5 / Stage 3 falsification test design"; verdicts copied from §"Discriminants")
- `physics/frequency_drive_dimensional_lift_hypothesis.md` (hypothesis being tested)
- `findings/61_cipher_v12_5_pilot_validation.md` (K=2 chamber sphericity selection rule)
- `findings/64_t19_v2_stage1b_polarization_resolved.md` (auto-axis methodology)
- `findings/58_v2_t18a_raw_spectra.md` (drive-comb-subtraction primitive)
- `scripts/test_t19_v2_stage2_phc.py` (Stage 2 producer; engine reused)
- `scripts/t19_v2_stage1b_polarization.py` (auto-axis Stokes implementation)
- `cipher_v12/cavity_eigenfrequencies.json` (would supply f_0 but Stage 2 shapes NOT tabulated; F-discovery applies)

## What this test does NOT establish

- Does NOT test PhC-interior chambers (Stage 2 variants 2b/2c) under drive scan. If a Drive C K-jump appears, follow-up on PhC-interior is queued separately.
- Does NOT test plasma substrate at all. Stage 2.5-bis (plasma; finding 72) is parallel/queued separately.
- Does NOT replace Stage 3 (full 30-node icosidodecahedron-mixer assembly).
- Does NOT supersede Stage 2; Stage 2 runs to completion BEFORE Stage 2.5-ter.
- 3-shape pilot denominator is small. A negative result here does NOT close the hypothesis at the level of the K=2 substrate class; only a wider follow-up could.
- Drives C/D/E mesh-resolution is DEGRADED to SEVERELY DEGRADED across the F_TRUE range (1.9-8.3 cells/λ). Magnitude estimation is not reliable; rank-ordering + τ_K consecutive-ratio readouts are the supported readouts. Mesh-refined re-runs on V1/V2/V3/V4 positive shapes are the queued follow-up.
- Does NOT test the cycle-as-3D-triplet recursion structure independently; that is queued separately.
- Does NOT distinguish τ_K-recurrence-structure from a separate K-nacci ladder shifted by an additive offset; the ratio test is invariant to overall scaling but not to additive bias. If a positive V2/V3/V4 result is found, follow-up testing peak-spacing distributions (not just ratios) is queued.
- Drive 2× (second harmonic), Drive 3× (3rd harmonic), Drive 5× (K=5 cycle-3 formal-near), Drive 9×/11× (frust-prime cycle-3/cycle-4 ops) are NOT tested at Stage 2.5-ter to keep compute trim; the 5-drive grid is chosen for the cycle-2 (Drives B/C/D) vs cycle-3 (Drive E) cross-cut. If V3 or V4 returns positive, follow-up at 5×, 9×, 11× is queued for confirmation of the {7,9,11,13} / {2,3,5,8,13,21,34} structure.
