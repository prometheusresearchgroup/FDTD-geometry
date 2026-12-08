---
name: 40-cmt-v3-dmd-first-pass
description: "First-pass CMT v3 DMD implementation scores far worse than v2 on the v2 metric. Implementation works mechanically but likely has a methodology mismatch — DMD recovers physical eigenmodes (low GHz) while CMT v2's joint_top_peaks ground truth is dominated by high-freq FFT harmonics. Treat as a methodology spike, not a v3 deliverable."
metadata:
  node_type: finding
  type: methodology
  status: FIRST_PASS_NEEDS_DEEPER_WORK
---

## Headline

CMT v3 DMD predictor implemented from A5 agent's design spec, run on all 750 phase-preserving configs. Overall pool-30 peak match = **0.018** (mean); CMT v2 baseline on overlapping configs = **0.53**. Centroid frac-err median ≈ 1.0 (predicted centroid is essentially 0). **First-pass methodology is not v2-competitive.**

## What got built

- Code: `data/analyses/cmt_v3_dmd/cmt_v3_dmd.py` (SVD-based exact DMD per Schmid 2010 + Tu 2014, auto-rank by 95% variance with [4, 20] clamps, conjugate-pair folding, mode-balance joint-mode score).
- Outputs: `data/analyses/cmt_v3_dmd/results.json` (per-config), `summary.json` (aggregate + by-topology).
- Runtime: 15 s for 750 configs on local box.

## Diagnostic — why first-pass falls short

| Metric | v3 first-pass (mean) | CMT v2 baseline (median) | Verdict |
|---|---|---|---|
| pool30_match_5pct | 0.018 | 0.60 | -33× worse |
| bandwidth_frac_err | 0.99 | 0.54 | -2× worse |
| centroid_frac_err | 1.0 | 2.39 | comparable-bad |

**Most likely root cause: methodology mismatch.** Truth's `joint_top_peaks` ranks peaks by FFT amplitude, which on a 3888-step trace with dt = 6.55 ps puts the top-30 peaks dominated by **multi-GHz harmonics** (e.g. 37 GHz, 33 GHz in the sample config inspected). DMD recovers physical eigenmodes (low-GHz cavity resonances aligned with `joint_spectrum_summary.centroid_hz` ≈ 1-2 GHz). These two peak sets don't overlap; v3 is being measured on the wrong yardstick.

**Secondary candidate root causes (need investigation, not done in this spike):**
1. DMD amplitude estimation `b = pinv(Φ) @ X[:,0]` uses first snapshot, which is essentially zero (pulse not yet arrived) — should use SVD-dominant basis or a later snapshot.
2. Energy weighting `|b|² × ||Φ||²` may overweight low-freq modes (which DMD always recovers near zero eigenvalue magnitude).
3. Conjugate-pair folding tolerance `|f_j + f_i| < 1e3 Hz` is too tight given GHz scales — relative tolerance needed.
4. Predicted centroid is computed as energy-weighted mean of nondc DMD modes — but if DMD modes cluster near MHz (from drive-locked transients) rather than GHz (physical), centroid drops.

## What to do next (not done in this spike)

1. **Define v3 metric properly.** Compare predicted DMD eigenfrequencies against truth's `joint_spectrum_summary.centroid_hz` + secondary peaks at the centroid scale, NOT against the high-freq harmonic-dominated `joint_top_peaks` list. The v2 metric is appropriate for v2's spectral-summary-style prediction; v3's per-eigenmode prediction needs an eigenmode-comparison metric.
2. **Truncate trace to ringdown window.** Drop the initial pulse-arrival transient (first ~500 steps) and use only the free-evolution tail for DMD. The drive-locked portion has frequencies pinned to the source, not cavity eigenmodes.
3. **Use Hankel-DMD with delay embedding** if rank-limited DMD on 10 probes isn't enough. Adds time-delay embedding to disambiguate clustered modes.
4. **Cross-check against test_jj_fibonacci_stack's own joint-mode identification** (it must have one, since the spectrum is processed by the producer's `derived_fingerprint` builder).

## Honest assessment

Per `[[feedback_intellectual_honesty_first]]`: this is a first-pass spike that establishes the DMD machinery works mechanically (750 configs processed cleanly in 15 s) but does not yet score as a v2 successor. The agent who designed the methodology (A5) was blocked on writes; the parent agent (me) implemented the spec but ran out of session time to do the methodology-comparison refinement properly. **Treat this as a build-validated methodology spike, not a v3 release.**

## Sources

- A5 agent design spec (this session, 2026-05-15)
- Schmid (2010) DMD origin paper
- Tu et al. (2014) exact-DMD formulation
- CMT v2 baseline at `results_cmt_validation_v2/summary.json` (BOX-2)
- `[[project_layer2_cmt_methodology]]` for context
- `[[feedback_intellectual_honesty_first]]` for the honest-first-pass disposition

## Cross-references

`[[project_layer2_cmt_methodology]]`, `[[feedback_intellectual_honesty_first]]`, finding doc 24 (CMT v2 baseline)
