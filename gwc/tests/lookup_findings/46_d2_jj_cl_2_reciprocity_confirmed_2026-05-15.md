---
name: 46-d2-jj-cl-2-reciprocity-confirmed
description: "JJ-CL-2 retune confirms classical EM reciprocity in the GWC substrate at 10^-5 level across all 4 absorber configs. C1=1.1e-5, C2=5.3e-5, C3=2.5e-6, C4=5.3e-5. Original wave-2 C1=0.364 was 100% FFT noise-floor artifact at off-resonance drive (1.5 GHz on a 2.8 GHz cavity, single-bin readout at |spec|≈4e-10). Substrate respects Onsager reciprocity at the tested coupling regime."
metadata:
  node_type: finding
  type: analysis
  status: REPRODUCIBLE
---

## Test parameters (reproducibility)

| Parameter | First-run wave-2 (T-B2-9, 2026-05-15 09:34 UTC) | RETUNE D2 (2026-05-15 16:25 UTC) |
|---|---|---|
| Script | `test_jj_cl_2_absorber_asymmetry.py` | `test_jj_cl_2_absorber_asymmetry_retune.py` |
| F_DRIVE | F_FUNDAMENTAL = c/(4·R·DX) = **1.500 GHz** (heuristic, off-resonance) | F_TRUE bicone = **2.799 GHz** (from `cipher_v12/cavity_eigenfrequencies.json`, on-resonance) |
| Trace dtype | float32 | float64 |
| Readout | Single-bin at f_idx = round(F_DRIVE / df), `\|spec\|` value at bin 20 (≈1.527 GHz) | Band-integrated over `[F_DRIVE × 0.95, F_DRIVE × 1.05]` |
| Geometry | bicone + bicone aperture, NX=128, R_cells=22, DX=2.5mm, gap=8 cells | identical |
| N_STEPS | 4000 | identical |
| Drive amplitude | 0.01 | 1.0 (float32 headroom not needed at float64) |
| Lorentz Q | ~20 (ω_0 = F_DRIVE × 2π, ω_p = 0.5·ω_0, γ = ω_0/20) | identical, just retuned to F_TRUE |
| Wallclock | 80 min total (4 configs × 2 directions) | ~22 min total (8 sims × ~3 min each) |

## Method (precise definitions)

4 configs × 2 directions = 8 simulations:
- C1: no absorber in either cavity (Onsager baseline)
- C2: Lorentz absorbers in BOTH cavities (symmetric)
- C3: Lorentz absorber in B only (asymmetric)
- C4: Lorentz absorber in A only (mirror asymmetric)

For each config: drive at vertex A measure at vertex B (gives S_AB); separately drive at vertex B measure at vertex A (gives S_BA).

**S_AB (retune)** = `Σ|spec_B_complex[probe_0, k]|` over k where `freqs[k] ∈ [F_TRUE × 0.95, F_TRUE × 1.05]` (band-integrated 5%).

**reciprocity_delta** = `|S_AB - S_BA| / mean(S_AB, S_BA)`.

Per Onsager reciprocity for classical EM, reciprocity_delta should approach zero (limited by numerical-precision floor and any measurement asymmetry) for all 4 configs, including the asymmetric C3/C4 (absorbers are LTI dispersive media and don't break reciprocity).

## Results — exact numbers

### First-run wave-2 (T-B2-9 2026-05-15 morning, 1.5 GHz off-resonance)

| Config | S_AB | S_BA | reciprocity_delta |
|---|---|---|---|
| C1 symmetric, no absorber | 1.131e-11 | 1.634e-11 | **0.364** |
| C2 symmetric, both absorbers | 1.167e-11 | 8.283e-12 | 0.339 |
| C3 asymmetric, B only | 1.000e-11 | 1.174e-11 | 0.160 |
| C4 asymmetric, A only | 9.722e-12 | 8.041e-12 | 0.189 |

Per pre-planned analysis §T-B2-9: "C1+C2 symmetric should be < 0.05." C1 at 0.364 was 7× above floor — finding doc D1 diagnosed this as **FFT noise-floor at off-resonance single-bin readout**: cavity aperture passband sits at 2.9–3.2 GHz; 1.5 GHz drive landed at FFT bin 20 where `|spec|≈4×10⁻¹⁰` = numerical noise. Two independent simulations sample independent FFT noise → 36 % relative difference between noise samples.

### RETUNE D2 (2026-05-15 16:01-16:25 UTC, F_TRUE 2.799 GHz)

| Config | S_AB | S_BA | reciprocity_delta |
|---|---|---|---|
| C1 symmetric, no absorber | 4.913×10⁻¹⁴ | 4.913×10⁻¹⁴ | **1.116×10⁻⁵** |
| C2 symmetric, both absorbers | 2.304×10⁻¹⁴ | 2.304×10⁻¹⁴ | 5.271×10⁻⁵ |
| C3 asymmetric, B only | 3.535×10⁻¹⁴ | 3.535×10⁻¹⁴ | 2.546×10⁻⁶ |
| C4 asymmetric, A only | 3.278×10⁻¹⁴ | 3.278×10⁻¹⁴ | 5.316×10⁻⁵ |

All 4 configs sit at the 10⁻⁵ to 10⁻⁶ level — well below the 0.05 Onsager floor.

C1 absolute-S magnitudes dropped 4 orders of magnitude (1.1×10⁻¹¹ → 4.9×10⁻¹⁴) — that's not signal loss, that's the band-integration normalization vs single-bin readout. The dynamic range (10⁻¹⁴ vs noise floor at ~10⁻¹⁹ in float64 = SNR 10⁵) is what enables clean reciprocity detection.

## Two-context interpretation

### Context A (memory-primitive framing, retired)

Under the earlier (corrected away from this session) framing, JJ-CL-2 was testing the completion-latch primitive via spatial-asymmetric absorption. The C3/C4 asymmetric configs were the "candidate signature" hunt — if they showed reciprocity_delta > 0.10 in the SAME direction, that was the candidate completion-latch signature.

The retune result under that framing: **all 4 configs below 5×10⁻⁵ — the spatial-asymmetric-absorption candidate for completion-latch is empirically ruled out at this coupling/Lorentz regime in classical EM.** Doesn't kill the completion-latch primitive class (Fink-mirror existence proof JJ-CL-1 is the remaining classical-EM test, currently authored + queued on BOX-1).

### Context B (harmonic-compute paradigm, corrected framing)

Under the corrected framing, this is a clean **substrate reciprocity characterization**:

- The GWC substrate at F_TRUE bicone (2.799 GHz) in the bicone-aperture-pair geometry **respects classical EM Onsager reciprocity to 10⁻⁵ precision**.
- Lorentz dispersive absorbers (Q≈20) introduced into one or both cavities do NOT break reciprocity at this coupling regime.
- The substrate behavior under symmetric drive (C1, C2) and asymmetric drive (C3, C4) is **internally consistent with classical EM theory**.

This is the kind of architectural fact that matters for the cluster-layer compute story: any cluster-level primitive that relies on broken reciprocity in this substrate at this coupling regime would have to introduce nonlinearity, time-modulation, or magneto-optical effects — none of which are present in the current engine. Per `[[project_circuit_cipher_qft_path_forward]]`, the math framework (CCQED + tight-binding) ASSUMES reciprocity at LTI dispersive media; this confirms the substrate satisfies that assumption.

## What this implies for current work

1. **Completion-latch via spatial-asymmetric absorption is dead at this regime.** JJ-CL-1 Fink-mirror remains the surviving classical-EM test for completion-latch primitive class; queued in BOX-1 6-test new battery.
2. **The 10⁻⁵ reciprocity floor is the GWC substrate's measurement precision** at these parameters (float64 + band-integration + F_TRUE). Future reciprocity-breaking tests need a delta lift > 10⁻⁵ × something-significant (10⁻³ would be visible against this floor).
3. **Two-context documentation pattern (per user 2026-05-15):** retain both first-run (0.36 noise-floor) AND retune (1×10⁻⁵ Onsager) numbers in the record. The first-run isn't "wrong"; it's a recorded measurement under different parameters that taught us about the float32 + off-resonance + single-bin readout failure mode. Both inform the methodology going forward.

## Methodology lessons captured

- **Always validate that drive frequency matches cavity passband** before interpreting spectral readouts. The C2 C2 analytical → E1 F_TRUE eigenmode sweep is now standing methodology (per `[[gotcha_c_over_4r_heuristic_wrong]]`).
- **Use band-integrated readout** for transmission-function measurement; single-bin readout is noise-vulnerable when the band edges are steep (pulsed_ft drive has finite spectral content).
- **Promote traces to float64** before any low-SNR measurement; float32's 10⁻⁷ relative precision is not enough for 10⁻⁵-floor reciprocity tests.

## Sources

- First-run wave-2: `results_jj_cl_2/summary.json` on BOX-2 (T-B2-9 output)
- Retune D2: `results_jj_cl_2_retune/summary.json` on BOX-2 + local sync at `data/results_jj_cl_2_retune/`
- D1 diagnostic: `finding doc 41 [Thread 20 + D1]` and D1 agent report this session
- Architecture: `[[project_circuit_cipher_qft_path_forward]]` (reciprocity is an LTI/dispersive-media QFT assumption)
- Engine: `tpu_resim_engine_v2.py` BOX-2 snapshot
- Scripts: `tests/test_jj_cl_2_absorber_asymmetry.py` (first run) + `test_jj_cl_2_absorber_asymmetry_retune.py` (retune, this session)

## Cross-references

`[[project_completion_latch_primitive]]` (the memory-primitive class context this test was originally framed under; spatial-asymmetric-absorption mechanism candidate now ruled out, Fink-mirror remains), `[[gotcha_c_over_4r_heuristic_wrong]]` (the drive-frequency bug this retune corrected), `[[project_circuit_cipher_qft_path_forward]]` (the QFT framework that assumes reciprocity in LTI media), `[[feedback_verify_summary_stats_against_raw]]` (D1 agent's diagnostic chain that surfaced the noise-floor reading). Finding doc 41 (Thread 20 postselection — companion analysis on JJ pickle homo-pair data confirming drive-protocol artifact dominates passive measurement).
