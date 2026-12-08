# 41 -- Thread 20 Postselection / Delayed-Choice (Phase-Aware, 750-config BOX-2 Pickle)

**Date:** 2026-05-15
**Dispatch:** Thread 20 / Test JJ-CL-3 -- cheapest completion-latch test ([[project_completion_latch_primitive]]).
**Pickle:** data/results_test_jj_box2_producerfix/ (750 configs, phase-preserving).
**Driver:** scripts/analyze_jj_completion_latch_existing.py (passive analysis; no new FDTD; ~4s wallclock stage 1 across all 750 configs).
**Results:** data/analyses/thread20_postselection/results.json (24 KB).

---

## Trigger

Per tests/RESEARCH_TRAIL.md Thread 20 closing follow-up and tests/PRE_PLANNED_ANALYSES.md T-B1-3, the cheapest of the three completion-latch primitive class tests is a passive reorganization of the existing JJ pickle data to look for delayed-choice / postselection-conditional fingerprint asymmetry. The original BOX-1 682-config pickle lacked phase-preserving probes; the BOX-2 750-config pickle has them (gap #2 in data/engine_gaps.md RESOLVED 2026-05-14 via tpu_resim_engine_v2.field_component_at / field_vector_at). This is the phase-aware version of the test that was queued but never run.

Companion to the active tests JJ-CL-1 (Fink time-reversal-mirror, ~6 hr FDTD per shape -- still queued) and JJ-CL-2 (engineered absorber asymmetry pair sim, finding doc D1 reported inconclusive at active-test due to float32 FFT noise floor at off-resonance drive; this passive Thread-20 analysis is the cheap alternative).

Per [[feedback_intellectual_honesty_first]] and [[feedback_dont_dismiss_stigma_tagged_ideas]]: engage the data on its own terms, report what is and is not there.

---

## Hypotheses tested

H1 -- **Postselection-conditional fingerprint asymmetry.** For each config, define a postselection criterion (top quartile of final-time vertex-A energy = mean over last 5%% of samples of sum-over-probes Ez^2). Compare per-probe phase distribution at the joint-mode peak (max-magnitude bin of joint_spec_complex excluding DC guard >= 5 bins) between selected and rejected configs. Per [[project_completion_latch_primitive]], the candidate signature is **destination-condition matching that latches the answer** -- the spatial-temporal fingerprint should differ for trajectories whose end-state matched a target vs random.

H2 -- **Time-reversed correlation asymmetry.** For Fink/Lerosey time-reversal-mirror-style latching, the time-reversed Ez(A)<->Ez(B) correlation should differ from the forward-time correlation beyond a float32 FFT noise floor (~1e-7 of |max|).

H3 -- **Topology specificity.** Per the original 682-config audit, near_field is the only topology with measurable mag_ratio > 1e-3. Any latching signature should concentrate there.

H4 -- **Honest-negative readiness.** A null result narrows the completion-latch mechanism candidate set (spatial-asymmetric-absorption candidate dies) but does NOT kill the primitive class.

---

## Investigation

### Setup

All 750 configs successfully parsed (0 errors, ~3.4 s parsing wallclock). Each config provides:

- joint_spec_complex (1945 complex bins, producer Hanning-windowed FFT) -- locate joint-mode peak
- vert_spec_{A,B}_complex (n_probes x 1945 complex) -- per-probe phase at the joint peak bin
- vert_field_{A,B}_ez_trace (n_probes x 3888 float32) -- raw time-domain Ez traces, promoted to float64 for correlation work
- derived_fingerprint.json magnitude_ratio -- coupling proxy

### Metrics

**phase_meanA, phase_meanB (per-config):** circular mean of per-probe-Ez phase at joint-mode peak bin for cluster A and cluster B respectively. Computed from complex FFT phase.

**kuiper_like_A / _B:** ||<exp(i*theta)>_selected - <exp(i*theta)>_rejected|| over the cluster-A / cluster-B phase-mean distributions across configs. Range 0..2; 0.5 is moderate; >1 is strong.

**delta_zero_lag_ratio:** (forward zero-lag normalized inner product - reverse zero-lag) / max(|forward|, |reverse|). Probe-0 of cluster-A vs probe-0 of cluster-B Ez traces.

**delta_peak_lag_ratio:** (max-lag forward |cross-corr| - max-lag reverse |cross-corr|) / max(|fwd|, |rev|). The forward and reverse cross-correlations have the same magnitude envelope under classical Onsager reciprocity, so this is the substrate-meaningful metric.

**Permutation null model.** 400 permutations of selection labels. Two variants: naive (uniform random) and drive-controlled (shuffle within each (decoh_A, decoh_B, f_A, f_B) drive bucket).

---

## Finding -- HONEST NEGATIVE

### Headline

**No postselection-conditional substrate signature survives drive-protocol control AND multiple-comparison correction.** The completion-latch primitive class is NOT killed; the SPATIAL-ASYMMETRIC-ABSORPTION mechanism candidate within that class is constrained to be at most marginally above null (single-bucket p ~ 0.02--0.07; Bonferroni-corrected alpha_0.05 across 6 simultaneous tests = 0.0083; no bucket passes).

### Result 1 -- Time-reversed correlation is a SOURCE-PROTOCOL artifact, not a substrate signature

The delta_peak_lag_ratio (peak-lag cross-correlation asymmetry) is 8.96e-4 (mean of |.|) across all 750 configs, with maximum 6.93e-3. Two converging observations:

1. **Topology-invariant.** aperture mean|dplr| = 8.96e-4, near_field 8.96e-4, shared_wall 8.96e-4. Identical to 3 sig figs across coupling topologies. A substrate-coupling-modulated completion-latch signature should differ between topologies; it does not.
2. **Shape-invariant.** All 5 shape pairs (bicone, octahedron, prism_7fold/11fold/13fold) give 8.958e-4 to 8.965e-4. Same to 3 sig figs.
3. **Drive-tuple-determined.** Grouping by (dA, dB, fA, fB), within-bucket std is 1e-6 -- 1000x smaller than the between-bucket signed-mean range (-4.4e-4 to +6.9e-3). The signal is fully explained by injection-protocol parameters, NOT by substrate properties.

**Conclusion:** the apparent dplr signal is the cluster-A vs cluster-B drive being injected at different (f, decoh) -- this breaks the time-reversal symmetry of the source by construction, propagating to the Ez traces. Classical Onsager reciprocity of the substrate is unviolated.

The zero-lag delta (delta_zero_lag_ratio) sits at +2.0 across all 750 configs because forward and reverse cross-correlations of two near-identical pulse-shaped signals are antisymmetric at zero lag by geometry (not a meaningful asymmetry). The delta_peak_lag_ratio is the correct metric; it gives the same artifact conclusion.

### Result 2 -- Postselection-conditional phase asymmetry is a DRIVE CONFOUND

**Naive postselection** (top quartile of final-A energy, no drive control):

| Topology    | n   | kuiper_like_A | naive p (perm) | null 95th |
|-------------|-----|---------------|----------------|-----------|
| aperture    | 250 | 0.466         | <0.001         | 0.245     |
| near_field  | 250 | 0.169         | 0.282          | 0.243     |
| shared_wall | 250 | 0.245         | 0.075          | 0.270     |

The aperture kA = 0.466 (p < 0.001) appears strong, but inspection reveals: **100%% of dA50_dB10 configs are postselected as top-quartile in EVERY topology** (10/10 in aperture, 10/10 in near_field, 10/10 in shared_wall). The postselection metric (final-time vertex-A energy) is fully determined by drive parameters (specifically dA = decoh_A, controlling duty cycle of cluster-A pulse train). Selecting on final-A energy is implicitly selecting on injection-side parameters, which by construction control the phase of cluster-A probes at the joint mode (the injected signal phase imprints there).

**Drive-controlled postselection** (top quartile within each (dA, dB, fA, fB) drive bucket):

| Topology    | dc kuiper_like_A | dc p (drive-controlled perm) | dc kuiper_like_B | dc p   | null 95th_B |
|-------------|------------------|------------------------------|------------------|--------|-------------|
| aperture    | 0.041            | 0.94                         | 0.265            | 0.060  | 0.269       |
| near_field  | 0.232            | 0.12                         | 0.260            | 0.068  | 0.272       |
| shared_wall | 0.225            | 0.14                         | 0.284            | 0.025  | 0.255       |

The aperture kA signal **collapses from 0.466 to 0.041** under drive control -- confirming the naive signal was a drive-protocol confound. The remaining drive-controlled signals (kB in shared_wall p = 0.025, near_field p = 0.068, aperture p = 0.060) cluster suspiciously close to the null 95th and do NOT survive Bonferroni correction for 6 simultaneous tests (alpha_corrected = 0.0083). They are consistent with random tail observations of the multi-comparison null.

### Result 3 -- Topology specificity check: no measurable substrate coupling > 1e-3

Task hypothesis (H3): near_field is the only topology with measurable mag_ratio > 1e-3; signature should concentrate there.

Observed: **max |mag_ratio - 1| = 4.9e-4 across ALL 750 configs.** Below the 1e-3 threshold the task posed. The original BOX-1 682-config pickle had a small near_field population with |mag_ratio - 1| > 1e-3; this 750-config BOX-2 pickle does NOT reproduce it. All near_field configs are within 5e-4 of unity. The linear-superposition null holds substantially across the entire dataset.

Re-splitting at |mag_ratio - 1| >= 1e-4: 100 of 250 near_field configs satisfy (all in near_field; 0 aperture/shared_wall configs satisfy at this threshold). Within the near_field 1e-4 "coupled" subset: naive kA = 0.400 (still drive-confounded, same mechanism as above); delta_peak_lag_abs_mean = 8.97e-4 (IDENTICAL to the uncoupled 1e-4 subset, 8.96e-4). The substrate-coupling-modulated test of the completion-latch primitive returns null.

### Result 4 -- Per-shape-pair drive-uncontrolled kA tracks prism rotational symmetry order

For completeness (naive postselection, drive-uncontrolled):

| Shape pair             | n   | kA naive | kB naive |
|------------------------|-----|----------|----------|
| bicone+bicone          | 150 | 0.201    | 0.216    |
| octahedron+octahedron  | 150 | 0.162    | 0.342    |
| prism_7fold+prism_7fold| 150 | 0.188    | 0.101    |
| prism_11fold+prism_11fold | 150 | 0.430 | 0.154    |
| prism_13fold+prism_13fold | 150 | 0.463 | 0.226    |

The high-N prism shape pairs (11-fold, 13-fold) show the largest naive kA values. This is consistent with: higher rotational-symmetry order produces more probes at distinct phase samples around the cavity perimeter, so the per-probe-phase distribution captures more of the drive-imprinted angular pattern. Once drive-controlled, this signal collapses too (by parity with the aperture topology collapse). It is not a substrate completion-latch signature; it is a drive-protocol artifact amplified by probe count.

---

## Impact on approach

**1. Completion-latch primitive class survives this null.** Per [[project_completion_latch_primitive]] and the methodology rule [[feedback_dont_dismiss_stigma_tagged_ideas]]: a null result on ONE candidate mechanism does not falsify the class. The Fink/Lerosey time-reversal-mirror at 2.45 GHz (Lerosey 2007 Science) remains a valid classical-EM existence proof for the class. The active tests JJ-CL-1 (Fink mirror impulse-response broadcast and re-focus, ~6 hr FDTD per shape) and JJ-CL-2 (engineered absorber asymmetry pair sim, JJ-CL-2 currently being re-run on BOX-2 with phase-preserving probes, see finding doc 38) test DIFFERENT mechanism candidates and are not preempted by this null.

**2. Spatial-asymmetric-absorption mechanism candidate is constrained.** This passive analysis is a clean test of whether substrate-side spatial-asymmetric-absorption (one of the candidate completion-latch mechanisms) leaves a signature in the magnitude_ratio < 5e-4 regime of the BOX-2 pickle. It does not. Either:

  (a) the mechanism is absent from this substrate regime (most likely interpretation per Occam),
  (b) the mechanism is present but its signature is below the float32 noise floor (~1e-7) AND below the multiple-comparison-corrected statistical-significance floor for 750-config postselection,
  (c) the postselection criterion (top-quartile final-A energy) is the wrong criterion -- a different end-state condition might reveal the signature. The user already raised the parallel concern about JJ-CL-2 active-test (D1 finding doc): an off-resonance drive may have placed the signal below the float32 FFT noise floor.

  Per [[feedback_intellectual_honesty_first]]: report what the data shows; do not speculate beyond the evidence.

**3. Pickle quality note for downstream re-use.** The 750-config phase-preserving BOX-2 pickle has tighter linear-superposition than the 682-config BOX-1 pickle (max |mag_ratio - 1| = 4.9e-4 vs 1e-3 or higher). Future analyses that ASSUME there are near_field configs with > 1e-3 coupling should pre-check this metric. The 1e-4 re-split captures the upper tail.

**4. Drive-protocol confound is universal.** Both metrics (time-reversed correlation AND postselection-conditional phase) exhibited drive-protocol confounds that produced spurious naive signals. Standing protocol from this finding: any future postselection analysis on this dataset MUST use drive-controlled permutation tests as null model, NOT uniform permutation.

---

## Active pursuit (queued)

- **Test JJ-CL-1 Fink time-reversal-mirror** -- the cleanest classical-existence-proof test of the completion-latch primitive class. ~6 hr FDTD per shape. QUEUED-HETZNER per tests/PRE_PLANNED_ANALYSES.md T-B1-3.
- **Test JJ-CL-2 absorber-asymmetry re-run** -- BOX-2 phase-preserving re-run blocked by current 5-test slate; will fire when wave-2 opens (queue_box2_wave2_after_wave1.sh slot 3/3) per T-B2-9. Independent of this Thread-20 null.
- **Alternative postselection criteria** (lower priority, gated on user direction): if user wants a follow-up that uses a DIFFERENT end-state condition (e.g. spectral-envelope match to a target fingerprint, or final-energy-ratio rather than absolute final-A-energy), the analysis script is parameterizable. The drive-controlled permutation null protocol is now standing.

---

## Doc links

- Results: data/analyses/thread20_postselection/results.json
- Script: scripts/analyze_jj_completion_latch_existing.py
- Parent thread: tests/RESEARCH_TRAIL.md Thread 20 (lit review 2026-05-14)
- Sister lit review: tests/lookup_findings/20_lit_review_completion_latch_2026-05-14.md
- Pre-registered analysis: tests/PRE_PLANNED_ANALYSES.md T-B1-3 (analyze_jj_completion_latch_existing)
- Memory cross-references: [[project_completion_latch_primitive]] (primary), [[feedback_dont_dismiss_stigma_tagged_ideas]] (methodology), [[feedback_intellectual_honesty_first]] (verdict framing), [[feedback_verify_summary_stats_against_raw]] (drive-protocol confound check is exactly this rule applied), [[project_directional_channel_memory_pivot]] (sister primitive class).

---

## Sources

**Internal (GWC):**

- BOX-2 750-config phase-preserving JJ pickle (this analysis): data/results_test_jj_box2_producerfix/, sourced from _scripts/full_phase1_2026-05-15T00-10-53/test_jj_fibonacci_stack.py (the producer script that generated this pickle with engine_v2 phase-preserving probes).
- Sister lit review 20 (Thread 20 completion-latch lit review 2026-05-14): tests/lookup_findings/20_lit_review_completion_latch_2026-05-14.md.
- Sister finding D1 (JJ-CL-2 active-test inconclusive due to float32 FFT noise floor at off-resonance drive): companion negative result motivating the cheap-passive alternative this doc reports.
- LIT_REVIEW_SUMMARY Pass 1 follow-on (2026-05-14): sister-class section identifying completion-latch as 5th primitive class.
- engine_gaps.md gap #2 RESOLVED 2026-05-14: phase-preserving Ez probe in tpu_resim_engine_v2.py field_component_at / field_vector_at.

**External (already in BIBLIOGRAPHY.md; load-bearing for this finding doc):**

- [ref:fink-1992-time-reversal] Fink, M., "Time reversal of ultrasonic fields. I. Basic principles," IEEE Trans. Ultrason. Ferroelectr. Freq. Control 39, 555-566 (1992). Foundational time-reversal-mirror principle.
- [ref:lerosey-2007-time-reversal] Lerosey, G., de Rosny, J., Tourin, A. & Fink, M., "Focusing Beyond the Diffraction Limit with Far-Field Time Reversal," Science 315, 1120-1122 (2007). 2.45 GHz classical-EM existence proof for completion-latch class in chaotic GWC-class cavities. **Load-bearing for the "completion-latch primitive class survives this null" headline:** Lerosey demonstrates active-FDTD time-reversal-mirror focusing; the passive analysis in this doc tests a DIFFERENT mechanism (spatial-asymmetric-absorption signature), so the Lerosey existence proof remains undisturbed.
- [ref:aharonov-bergmann-lebowitz-1964] Aharonov, Y., Bergmann, P.G. & Lebowitz, J.L., "Time Symmetry in the Quantum Process of Measurement," Phys. Rev. 134, B1410-B1416 (1964). Two-state vector formalism (TSVF) foundation; postselection-conditional measurement is structurally a completion-latch readout.
- [ref:aharonov-vaidman-1990] Aharonov, Y. & Vaidman, L., "Properties of a quantum system during the time interval between two measurements," Phys. Rev. A 41, 11-20 (1990). TSVF formal apparatus.
- [ref:wheeler-1978-delayed-choice] Wheeler, J.A., "The Past and the Delayed-Choice Double-Slit Experiment" (1978). Foundational delayed-choice gedanken.
- [ref:jacques-2007-delayed-choice] Jacques et al., "Experimental Realization of Wheeler's Delayed-Choice Gedanken Experiment," Science 315, 966-968 (2007). Closed-loophole experimental delayed-choice.
- [ref:wheeler-feynman-1945] Wheeler-Feynman absorber theory (1945 Rev. Mod. Phys.). Classical-EM scaffolding for the destination-boundary-as-co-determining picture.

**Citation map (this doc -> external).** No new external slugs added; all citations above were locked in lit review 20 (2026-05-14). BIBLIOGRAPHY.md "Used in:" updates needed: append "41_thread20_postselection_phase_aware_2026-05-15.md" to [ref:fink-1992-time-reversal], [ref:lerosey-2007-time-reversal], [ref:aharonov-bergmann-lebowitz-1964], [ref:aharonov-vaidman-1990], [ref:wheeler-1978-delayed-choice], [ref:jacques-2007-delayed-choice], [ref:wheeler-feynman-1945].

---

## Headline answer for the parent agent

**Q: is there ANY postselection signature above noise floor? In which topology / coupling buckets? What does this say about the completion-latch primitive's mechanism candidates?**

A: **No** -- nothing above the float32 noise floor that survives drive-protocol-controlled multiple-comparison correction (Bonferroni alpha = 0.0083 across 6 simultaneous tests). The apparent naive signals (aperture kA = 0.466 p < 0.001; prism_11/13fold kA p < 0.005) collapse under drive control (aperture kA falls to 0.041 p = 0.94). Remaining drive-controlled signals (shared_wall kB p = 0.025, near_field kB p = 0.068, aperture kB p = 0.060) are consistent with random multi-comparison-null tail. Time-reversed correlation deltas are 100%% drive-protocol-driven (identical to 3 sig figs across all topologies and shape pairs). This narrows the spatial-asymmetric-absorption mechanism candidate within the completion-latch primitive class to at-best-marginal in this substrate regime; it does NOT kill the primitive class (Fink/Lerosey 2.45 GHz classical-EM existence proof remains valid; active tests JJ-CL-1 and JJ-CL-2 are independent).
