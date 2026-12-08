# Test JJ-Cycle — prism_11 time-domain probe (cycle vs static) — 2026-05-14

> Pre-registration: `tests/pending.md` § 3a (the prism_11fold cycle-vs-static prediction set).
>
> **Question.** Does the prism_11fold + prism_11fold near_field paired-cavity's 25-peak structure visit modes in *time sequence* (multi-state attractor cycle, suitable as a memory primitive — `[[project_cycle_attractor_memory]]`) or do those 25 peaks coexist *statically* as parallel modes?

## Selected config (mirrored from the JJ phase-1 pickle)

Filter: `shape_A == 'prism_11fold' & shape_B == 'prism_11fold' & topology == 'near_field'` over `data/2026_05_14_pull/jj_fingerprints.pkl` (50 configs). Pre-reg called for "the highest bw_lock_cv" config and `decoh_A = decoh_B = 30 (representative mid-grid)`. The pickle does not store a `bw_lock_cv` column, so the proxy used was joint `bandwidth_hz / centroid_hz` (low value = tight relative spectral spread). Among the symmetric-decoherence configs (`dA == dB == 0.3`), the one with the highest peak-count among the lowest bw/centroid configs is:

- `prism_11fold+prism_11fold__near_field_c2__dA30_dB30__fA750_fB0500`
  - JJ pickle row: `nx=128`, `steps_used=5555`, `joint__centroid_hz=4.066 GHz`, `joint__bandwidth_hz=12.597 GHz`, `bw/centroid=3.098`, `joint__peak_count_above_-30dB=17`
- (f_A_hz, f_B_hz, decoh_A, decoh_B, coupling_val) = **(1.125 GHz, 0.750 GHz, 0.3, 0.3, 2)** — the JJ pickle stores f_X as `f_A_hz=1125 MHz, f_B_hz=750 MHz` despite the config-id encoding `fA0750_fB0500`; the run uses the pickle's `f_*_hz` values, which correspond to JJ's F-2 protocol drive frequencies.

Note: pre-reg cited "drive at the locked centroid (~12 GHz region)" — this turns out to refer to the **bandwidth / locked-envelope** centroid (12.86 GHz ± 2.9 % for prism_11fold near_field per `[ref:gwc-test-jj-prism-extended-2026-05-14]`), **not** the spectral centroid (~4 GHz). The drive frequency we use (1.125 GHz) matches JJ; the locked envelope appears at ~12 GHz on top of the broadband spectrum, exactly as JJ phase-1 reported.

## Method

### FDTD configuration (mirrors `test_jj_fibonacci_stack.run_pair_sim` near_field branch)

- Engine: `tpu_resim_engine.EMFDTD3D` v1, identical to the JJ phase-1 runs.
- Geometry: `nx=ny=nz=128`, `dx=1.7188 mm`, cavity radius `R=29` cells, separation `2*R + gap=2 cells` along x. Both cavities are prism_11fold (22 vertices each from `cipher_candidate_verts.json`), thin-walled (`wall_cells_outer=1`), vacuum gap between — the standard near_field topology.
- Drive (F-2 pulsed): cell A injects at `(50,64,82)`, `(50,64,45)`, `(47,72,82)` at f_A=1.125 GHz, duty 0.7. Cell B injects at `(110,64,82)`, `(110,64,45)`, `(107,72,82)` at f_B=0.750 GHz, duty 0.7.
- Steps: **5000** (per pre-reg, longer than the JJ default to catch cycles longer than the spectral window).
- `sample_every=2`, giving `n_samples=2500`, `dt=3.275e-12 s`, `fs=1.527e+11 Hz` (≈153 GHz Nyquist), freq resolution 61 MHz/bin in the post-FFT spectrum.
- **Critical addition vs JJ**: the FULL time-domain E-field magnitude trace is recorded at every readout vertex (22 vertices in cell A, 22 in cell B) plus the wall-midpoint joint probe — not just the Prony-extracted spectrum.

Source script: `/root/tpu_resim_2026_05_09/test_jj_cycle_prism11.py` (`--p1` runs the primary trace at `drive_amp_scale=1.0`; `--p3` would run the basin-stability sub-runs at ±10 % drive — gated on a positive P1 result).

Pair-sim wall-time: 303 s on the local box (vs ~2200 s for the JJ baseline at `nx=128`, `steps=5555` — we save the bulk of the JJ run-time by skipping the two single-cavity baselines, which are not needed for cycle-vs-static).

### Cycle-detection logic (`/root/tpu_resim_2026_05_09/analyze_jj_cycle_prism11.py`)

For each of two views (`joint_mid` = wall-midpoint trace, `aggregate` = sum across all 44 vertex traces + joint):

1. Identify the top-25 spectral peaks from the JOINT static spectrum at -40 dB threshold (matches JJ `derive_fingerprint` schema), skipping the first 3 freq bins to avoid DC-floor dominance.
2. STFT each time-domain trace with `nperseg=200` samples (≈400 steps), `noverlap=100` (50 %) — yields 26 STFT windows over the 2500-sample trace.
3. For each peak, sample STFT amplitude at the peak's frequency bin (averaged ±1 bin for robustness).
4. **Drop the first 2 STFT windows** (drive ramp-up transient): the pulsed F-2 drive takes ~2 windows to settle.
5. **Detrend each peak's amplitude trace** (subtract linear fit): a steady ramp-up to steady state is *not* cycling, it's the cavity filling. A real cycle survives detrending as oscillation around the trend.
6. **De-duplicate STFT-bin collisions**: with 61 MHz freq resolution in `joint_spec` but ~763 MHz STFT bin width, multiple top-25 peaks land in the same STFT bin and read identical traces (perfect spurious correlation 1.000). Keep only the highest-power peak per STFT bin.
7. **Cycle-chain detection**: greedy search for a permutation chain (peak A → peak B → peak C → ... → peak A) where each "leads" relationship has lag ≥ 1 STFT window (no lag-0 trivial common-mode), correlation magnitude ≥ 0.40, and total chain period in [10, 1000] steps per pre-reg.
8. **NULL CONTROL**: re-run the cycle-chain detector on 50 trials of time-shuffled residuals (each peak's amplitude trace independently permuted in time, preserving its marginal distribution). If the same detector finds chains in shuffled noise at rate ≥ 5 %, the "real" chain is consistent with noise.

Verdict gate: `CONFIRMED` only if a chain is found AND the null control's chain-finding rate is < 5 %. Otherwise `FALSIFIED_AT_NULL_CONTROL`, `MIXED_INCONCLUSIVE`, or `FALSIFIED`.

## Results

### Peak inventory

The 25 top peaks (joint spec, -40 dB, skip DC) span 1.10 – 59.30 GHz at **61 MHz** freq resolution. Notably-positioned peaks include 1.10, 4.52 (highest power), 12.03, 12.34 (drive bands), 18.02, 24.74, 35.67 (primary cavity envelope), and a tail to 56.25, 59.30 GHz.

### Time-domain summary

The pair sim's joint-midpoint trace shows a **classic pulsed-cavity build-up**: amplitude grows monotonically from ~0 at step 0 to a steady-state level that is reached only in the last ~5 STFT windows of the 26-window trace. Nearly every top-25 peak shows the same shape — slow growth, then plateau-with-noise.

Quantitatively:
- **23/25** peaks (joint_mid) and **25/25** peaks (aggregate) are "ramp-dominated" (linear trend > 50 % of mean amplitude over the post-transient window). The trace has not reached spectral steady state at 5000 steps.
- After detrending, only **1/25** peaks has residual CV < 0.20 (the static threshold); the rest have residual CV ≥ 0.20 (raw noise on top of the ramp). After bin-deduplication, 20/21 unique peaks remain "cycling" by this threshold.

### Spectrogram observations

Spectrogram PNGs (joint_mid, aggregate views) and per-peak amplitude traces are saved in `/root/tpu_resim_2026_05_09/results_test_jj_cycle_prism11/jj_cycle__prism_11fold__near_field_c2__dA30_dB30__fA1125_fB0750/` (`spectrogram_*.png`, `peak_amp_traces_*.png`). They show the ramp-and-plateau behaviour described above; no visual permutation between peaks is apparent.

### Cycle-chain verdict — joint_mid view

| Metric | Value |
|---|---|
| top peaks tracked | 25 |
| unique STFT bins | 21 (4 bin-collisions in top-25) |
| ramp-dominated peaks | 23 / 25 |
| residual-CV cycling peaks (post-dedup) | 20 / 21 |
| greedy chain found | Yes — 5 peaks (3.73, 4.52, 18.02, 43.55, 56.25 GHz), tau = 1 STFT window, period = 5 windows = **1000 steps** |
| chain max pair-correlation | 0.89 |
| **null-control chain rate (50 shuffled trials)** | **23/50 = 0.46** |
| null-control max chain length | 5 |

The null control finds a chain of identical length (5 peaks) in **46 % of time-shuffled noise trials**. The "detected chain" is therefore **not statistically distinguishable from the chain detector finding spurious cycles in white noise**.

### Cycle-chain verdict — aggregate view

The aggregate view (sum of all 45 traces) finds **no chain at all** — no significant pairwise lags with lag ≥ 1 after bin-collision filter. This is the SNR-best view; the absence of any chain there confirms the joint_mid "chain" is noise.

### Final verdict — P1: FALSIFIED (at null-control)

Per pre-registered P1: "the 25 spectral peaks appear sequentially in the spectrogram — one or a few active per ~T-window, with cyclic re-entry." **Falsified.**

The 25 peaks all build up together as the cavity fills with energy, then plateau with stochastic noise. No permutation cycle is detectable above what the chain-detection algorithm produces on shuffled white noise. The joint_mid greedy chain (period 1000 steps) sits at the upper edge of the pre-reg [10, 1000] window and is a Type-I error of the greedy search.

### P3 (basin stability) — not run

P3 is gated on P1 confirmation. Since P1 is falsified, the ±10 % drive perturbation re-runs were not executed.

## What this changes

### For `[[project_cycle_attractor_memory]]`

- The hypothesis that prism_11fold near_field's 25-peak structure is a **multi-state attractor cycle** is **falsified** at this config (decoh = 0.3 symmetric, drive at JJ-canonical fA = 1.125 GHz / fB = 0.750 GHz, 5000 FDTD steps).
- The **memory primitive class** *multi-state attractor cycle* is therefore **not validated** by this test. Per the parent memory's table, only the two empirically-validated classes remain:
  1. *Fixed-point trap* (bicone × bicone near_field DC-collapse, `[[project_bicone_near_field_dc_collapse]]`).
  2. *Envelope-lock register* (prism_7fold near_field, `[[project_seven_fold_spectral_lock_jj]]`).
- Caveat — **single-config falsification with a modest trace length**. The trace was 5000 steps; 23/25 peaks were still ramp-dominated. The cavity has *not yet reached spectral steady state*, so the test only rules out *short-period* cycles that should have manifested within the build-up window. Cycles with period >> 5000 steps remain logically possible but the pre-reg's window was [10, 1000] steps, which is *firmly inside* the trace and yielded a noise-indistinguishable result.
- The 25-peak structure is therefore best characterized as **parallel-mode** — all 25 modes coexist, building up together, with stochastic noise on top — exactly the P1-falsifier outcome the pre-reg named.

### For `[[project_composite_metal_glass_chamber]]`

- The composite-chamber design's "cycle attractors as a memory primitive" line of reasoning loses its strongest GWC-side data point. The architectural cases that depend on cycle-register mechanics (loop zones implemented via dedicated cells with N-state cycles) lose empirical grounding for prism_11fold as the implementation candidate.
- The composite-chamber cases that depend on **fixed-point traps** (BC-Trap-Composite at bicone × bicone near_field) and **envelope locks** (prism_7fold) are unaffected.
- Practical implication: the composite chamber's memory-primitive role should be re-grounded on the two validated classes, *not* multi-state cycles. The amorphous internal network's hypothesized clocking role for cycle re-injection is now *speculative without supporting GWC primitive evidence*.

### For the geometric_compiler `TASKS.md` — CYCLE_REGISTER ADR

- **Do not propose `CYCLE_REGISTER(N=25, drive_basin=...)` ADR.** The pre-reg's contingent action ("If P1 confirms: propose `CYCLE_REGISTER` ADR") is not triggered.
- **Do propose**, separately and on independent grounds, the `CONDITIONAL_DRIVE` / closed-loop ISA extension surfaced in `[ref:gwc-collatz-compiler-2026-05-14]` § ISA-level — that ask is justified by other test data (decoh sharp-gates) and is unaffected by this falsification. It does not require `CYCLE_REGISTER` to be valid.

## Open follow-ups

1. **Trace length**: re-run at 20 000 – 40 000 steps to verify steady-state behavior. The current 5000-step trace is dominated by the cavity build-up. A confirmation-grade test should let the cavity reach plateau and only then look for cycling in steady state. *Compute cost*: ~20 min at 20 000 steps; recommended before a final cycle-attractor obituary is filed.
2. **Other prism orders**: pre-reg specified "Consider whether prism_11fold is the right physical implementation or if different N's give different cycle lengths (test prism_7 and prism_13 with same protocol)." Given P1 falsifies on prism_11, the priority of testing prism_7 / prism_13 in the same protocol drops — but if the parent memory's "cells as numbers + multi-track loop zones" idea is to be revisited, prism_7 (the tightest envelope-lock primitive) is the most natural retest target.
3. **Decoherence sweep**: this test fixed `decoh = 0.3` (mid-grid). Re-test at high-decoh sharp-gate cells (where octa near_field shows 0 ↔ 24 peak switching, per `[ref:gwc-test-jj-comprehensive-2026-05-13]` § 6) to check whether *those* 0 ↔ 24 transitions are time-sequenced or merely spectrum-aggregated artifacts of multiple decoh trials being pooled.
4. **Bicone DC-collapse hidden cycle (parent memory open question 3)**: the user's prior speculation about a 2- or 3-state cycle hidden under the apparent fixed-point. Untested by the present run — would need a separate trace on a bicone × bicone near_field config with the same time-domain recording.

## Sources

Internal:
- Pre-registration: `geometric_wave_compute/tests/pending.md` § 3a.
- JJ phase-1 dataset: `data/2026_05_14_pull/jj_fingerprints.pkl` (681-record local pickle).
- Engine + JJ test reference: `/root/tpu_resim_2026_05_09/tpu_resim_engine.py`, `/root/tpu_resim_2026_05_09/test_jj_fibonacci_stack.py` (the `run_pair_sim` near_field branch this test mirrors).
- Vertex library: `/root/tpu_resim_2026_05_09/cipher_candidate_verts.json` (prism_11fold = 22 vertices).
- Test artifacts: `/root/tpu_resim_2026_05_09/results_test_jj_cycle_prism11/jj_cycle__prism_11fold__near_field_c2__dA30_dB30__fA1125_fB0750/` (full time-domain traces, spectrograms, `cycle_analysis.json`).
- Test scripts: `/root/tpu_resim_2026_05_09/test_jj_cycle_prism11.py` (FDTD runner), `/root/tpu_resim_2026_05_09/analyze_jj_cycle_prism11.py` (cycle-vs-static analyser, with shuffled-noise null control).
- Memory cross-refs: `[[project_cycle_attractor_memory]]`, `[[project_composite_metal_glass_chamber]]`, `[[project_prism_11fold_near_field_modulator]]`, `[[project_bicone_near_field_dc_collapse]]`, `[[project_seven_fold_spectral_lock_jj]]`, `[[project_jj_compute_primitive_catalog]]`, `[[project_meta_fibonacci_cycles]]`, `[[project_chebyshev_knacci_recurrence_bridge]]`.

External (slugged in `BIBLIOGRAPHY.md`):
- `[ref:gwc-test-jj-prism-extended-2026-05-14]` — the source for the prism_11fold near_field 25-peak finding and the 12.86 GHz / 2.9 % BW CV envelope.
- `[ref:gwc-test-jj-comprehensive-2026-05-13]` — the source for octa near_field 0 ↔ 24 sharp-gate behaviour and the 35-cell decoh-gate count cited in the cycle-attractor parent memory.
- `[ref:gwc-collatz-compiler-2026-05-14]` — the lookup-finding doc that originally surfaced the `CONDITIONAL_DRIVE` ask separately from cycle-register mechanics.

## To add to BIBLIOGRAPHY.md

The three internal-refs cited above are GWC `tests/` documents that are heavily cited and should be slugged in `BIBLIOGRAPHY.md` if not already present. Two of them (`[ref:gwc-test-jj-comprehensive-2026-05-13]` and `[ref:gwc-test-jj-prism-extended-2026-05-14]`) are existing slugs in the bibliography per cross-references in finding docs 11 and others. `[ref:gwc-collatz-compiler-2026-05-14]` would point at `tests/lookup_findings/04_collatz_compiler_2026-05-14.md`.

No new external papers / databases were cited in this run — the test is purely an internal-data probe.
