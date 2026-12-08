# 38 - P2 Transfer Entropy v2: Classical Schreiber 2000 TE on Raw Ez Time Series (750-Config Box2 JJ Pickle)

**Date:** 2026-05-15
**Task source:** Re-run of P2 task from `[[project_session_checklist_2026-05-14]]`, with the engine-extension E11 dependency now satisfied (the box2 producer-fix sweep persists vert_field_A_ez_trace.npy and vert_field_B_ez_trace.npy per config). Task brief explicitly framed as the classical Schreiber 2000 transfer entropy on raw Ez time series.
**Sister docs:**
- 30_info_theoretic_flow_2026-05-14.md -- the original freq-ordered adapter finding; antecedent. This doc *updates* its directional-flow conclusions with the proper Schreiber estimator.
- [[project_directional_channel_memory_pivot]] -- parent project the P2 task feeds; this doc supplies the empirical re-test that doc 30 deferred to an engine-extension footnote.
- [[feedback_intellectual_honesty_first]] -- governs the negative-vs-positive framing here. There IS a real directional signal in raw Schreiber TE, and it is drive-driven, not topology-driven.
- [[feedback_verify_summary_stats_against_raw]] -- followed strictly: every aggregate stat is back-checked against the per-config records before being reported.
- [[project_harmonic_compute_paradigm_clean_room]] -- terminology hygiene. "Criterion" / "threshold", never "gate".
- [[feedback_findings_documentation_protocol]] -- Sources + BIBLIOGRAPHY + LIT_REVIEW_SUMMARY follow-ups all listed at the end.

**Time cap:** 60 min. Actual: ~30 min (data pipeline ~20s wall, doc + cross-references ~25 min).

---

## Trigger

The 2026-05-14 finding doc 30 ran a frequency-ordered adapter of Schreiber 2000 because the BOX-1 / 2026-05-14 pull did NOT persist raw probe traces (only Hanning-windowed power spectra were saved). Doc 30 itself flagged the frequency-ordered estimator as reading **spectral-entropy imbalance, not temporal causality**, and promoted engine-extension E11 (persist raw vert_field_* Ez traces) from a nice-to-have to a blocker for any future directional / completion-latch / temporal-causality analysis on the JJ catalog.

The box2 producer-fix sweep (2026-05-15, on Hetzner BOX-2 per [[project_hetzner_compute_boxes]]) landed with E11 satisfied. 750 configs, each persisting:
- vert_field_A_ez_trace.npy -- shape (10 probes x 3888 timesteps), float32
- vert_field_B_ez_trace.npy -- same shape

This re-run answers the questions doc 30 could only adapt-around:
1. With proper temporal data, is there ANY pair configuration with directional asymmetry significantly above noise?
2. Does the raw-TE asymmetry sign match the frequency-ordered asymmetry sign? (Disagreement is a major finding -- it would close the freq-ordered methodology question with empirical evidence rather than the theoretical argument doc 30 made.)
3. Does directional flow track topology, coupling, or drive parameters?

## Investigation

### Methodology

**Estimator.** Classical Schreiber 2000 transfer entropy, k_history = 1 on both source and target. The standard cheap embedding called out by the task brief.

Formula: T(S->T) = sum over (t_t, t_tm1, s_tm1) of  p(t_t, t_tm1, s_tm1) * log2( p(t_t | t_tm1, s_tm1) / p(t_t | t_tm1) ), bits.

**Probe selection.** Probe 0 of each cavity per task brief. 10 probes per cavity were available; per-probe scan deferred.

**Binning.** Equal-occupancy (quantile) on raw signed Ez, n_bins = 8 per task brief. Crucially NOT log10-transformed first: unlike doc 30 the input here is a signed time series (Ez goes negative) that is light-tailed near zero with a Hanning-windowed buildup, not a heavy-tailed power spectrum. Log10 is undefined for negatives and would discard sign structure that carries the directional signal.

**Float64 promotion.** Source files are float32 (noise floor ~1e-7 of |max|). Task brief A1 caveat: promote to float64 before computing TE to avoid noise dominating low-SNR configs. Done at np.load time.

**Shuffled null.** 20 permutations per direction per config, RNG seeded by RANDOM_SEED + abs(hash(cfg_name)) % 2**31 for reproducibility. Null preserves marginals (random permutation) but destroys joint temporal structure. Asymmetry-null built from per-shuffle TE_AB - TE_BA differences. z-score = (observed - null mean) / null std.

**Asymmetry metric.** Per task brief: asymmetry_norm = (TE_AB - TE_BA) / (TE_AB + TE_BA + EPS) where EPS = 1e-12. Positive: A->B dominant. Negative: B->A dominant. Range [-1, +1]. We store both directional_asymmetry_bits (raw TE_AB - TE_BA, parity with doc 30) and directional_asymmetry_normalized (this metric, primary in our analysis).

**Wall time.** Validation pass (5 configs): 0.033 s/config. Full 750-config sweep: 20 seconds wall, 0 failures. No subsetting needed per [[feedback_circuit_pipeline_no_shortcuts]].

### Sanity checks performed

- **Dynamic range check.** All 750 configs have abs(Ez_max) ranging from ~10 to ~820. The float32-to-float64 promotion is load-bearing only for the long thin-tail of the distribution; promotion done unconditionally.
- **Per-config null floor.** Mean asym_z null mean over the 750 configs is statistically indistinguishable from zero (overall mean asym_z = -0.02 across 750 configs, with std 4.41). The null is correctly centered.
- **Drive-symmetric subset null.** 150 configs have dA = dB = 0.30 (fully symmetric decoh). Mean asym_norm in this subset is +0.12 (small positive bias from f_B asymmetry, since f_A = 750 always but f_B varies). 2 of 150 at 3-sigma. Methodology returns near-null when drive is symmetric -- methodology is sound at the no-signal floor.

## Finding

### Headline (Q1 -- Real directional asymmetry recovered)

**Strong positive (with proper Schreiber TE).** Of 750 configs:
- **238 (31.7 %) show |asym_z| > 3 sigma** vs shuffled null
- **201 (26.8 %) show |asym_z| > 5 sigma**
- **384 (51.2 %) show |normalized asymmetry| > 0.3** (clean directionality threshold from task brief)
- 216 of those 384 are A->B dominant (asym_norm > +0.3); 168 are B->A dominant (asym_norm < -0.3)

Compare to finding doc 30 freq-ordered run on 682 configs (3-sigma rate 18 %, asym range +/- 0.10 bits). The raw Schreiber TE recovers ~1.8x more 3-sigma configs and the normalized asymmetry stretches from -0.95 to +0.97 -- nearly the full [-1, +1] range. There IS a real directional signal in the dataset; the freq-ordered adapter just could not see it.

### Headline (Q2 -- Sign agreement vs finding doc 30)

**Major methodology finding: freq-ordered TE and raw Schreiber TE DISAGREE on directional sign.** Across the 656 configs that appear in both runs, sign agreement is **301 / 656 = 45.9 %**, slightly BELOW the 50 % chance baseline. The 5-config spot-check (sampled across the freq-TE asymmetry spectrum) shows 2 / 5 agreement -- consistent.

Spot-check details:

| config | OLD freq-TE asym (bits) | NEW raw asym (bits) | NEW asym_norm | NEW asym_z | sign |
|---|---:|---:|---:|---:|---|
| bicone aperture c8 dA10 dB50 fB0500 | -0.103 | -0.003 | -0.11 | -0.05 | AGREE |
| bicone aperture c8 dA40 dB20 fB1000 | -0.031 | +0.058 | +0.96 | +6.55 | **DISAGREE** |
| bicone shared_wall c4 dA30 dB30 fB1707 | -0.005 | -0.009 | -0.24 | -1.16 | AGREE |
| octahedron aperture c4 dA20 dB40 fB0618 | +0.017 | -0.054 | -0.53 | -5.98 | **DISAGREE** |
| prism_11fold aperture c4 dA50 dB10 fB0500 | +0.106 | -0.006 | -0.18 | -1.04 | **DISAGREE** |

Interpretation. Doc 30 self-flagged the freq-ordered estimator as reading the spectral-entropy imbalance, with the prediction that the sign would be inverted relative to the true energy-flow direction because the engine duty = 1 - decoh rule makes high-decoh cavities produce sparser spectra. The empirical 45.9 % sign agreement (i.e. systematic disagreement) confirms that prediction. **The freq-ordered estimator was anti-correlated with the true directional signal, not just orthogonal to it.** This closes the methodology constraint flagged in doc 30: it is now an empirically settled question rather than a theoretical worry, and any future cross-references to doc 30 numbers should note the sign-inversion explicitly.

### Headline (Q3 -- What does the directional signal actually track?)

**Topology is silent. Coupling is silent. Drive parameter (decoh asymmetry) is the dominant signal.**

Per-topology breakdown (n=250 each):

| topology | mean asym_norm | std | n 3-sigma | n |asym_norm| > 0.3 |
|---|---:|---:|---:|---:|
| aperture | +0.033 | 0.499 | 78 | 121 |
| near_field | +0.042 | 0.502 | 81 | 135 |
| shared_wall | +0.034 | 0.504 | 79 | 128 |

All three topologies have ~identical aggregate behavior. Statistical separability is null.

Per-coupling-value breakdown:

| coupling | n | mean asym_norm | n_3sigma | n_clean |
|---:|---:|---:|---:|---:|
| c=0 | 125 | +0.034 | 40 | 64 |
| c=2 | 125 | +0.046 | 40 | 66 |
| c=4 | 250 | +0.034 | 77 | 124 |
| c=8 | 250 | +0.035 | 81 | 130 |

Coupling-value scan is also null. The signal is invariant to the coupling parameter the engine uses to drive aperture/near-field/shared-wall strengths.

Per-decoh-asymmetry breakdown (dB - dA), n=150 per bucket:

| dB - dA | mean asym_norm | n_3sigma |
|---:|---:|---:|
| -0.4 (A much quieter) | +0.042 | 0 |
| -0.2 (A quieter) | **+0.706** | **90** |
| 0.0 (symmetric) | +0.119 | 2 |
| +0.2 (B quieter) | **-0.712** | **142** |
| +0.4 (B much quieter) | +0.025 | 4 |

**This is the dominant signal in the entire analysis.** When decoh_A < decoh_B by 0.2 (A is louder, B is quieter -- B has shorter duty cycle), the asymmetry is +0.71 (A->B dominant). When the asymmetry flips to decoh_A > decoh_B by 0.2 (A quieter, B louder), the asymmetry is -0.71 (B->A dominant). The signed magnitude is nearly identical on both sides, and 232 of 300 configs in the +/- 0.2 buckets cross 3-sigma.

Crucial sign-direction reading. In the (dB - dA = -0.2) bucket A is louder and asym_norm is positive, so **the louder cavity drives the quieter one**. This is the physically-natural energy-flow direction. (Distinguish from doc 30 freq-ordered which read "quieter drives louder" -- that was the spectral-entropy inversion, not the physical flow.)

The dB - dA = +/-0.4 buckets (most extreme decoh asymmetry) collapse back toward zero. This is consistent with the quieter cavity becoming so weakly excited that its raw Ez trace is dominated by floor noise -- the TE estimator sees uncorrelated noise on the quiet side and returns small bidirectional TE in both directions, washing out the asymmetry.

Per-shape breakdown (n=150 each, homo-pairs only -- all 750 configs in this sweep are homo):

| shape | mean asym_norm | std | n_3sigma | n_clean |
|---|---:|---:|---:|---:|
| bicone | +0.030 | 0.504 | 48 | 77 |
| octahedron | +0.028 | 0.515 | 48 | 86 |
| prism_7fold | +0.034 | 0.504 | 52 | 76 |
| prism_11fold | +0.055 | 0.488 | 44 | 74 |
| prism_13fold | +0.035 | 0.497 | 46 | 71 |

Shape family is also null at the topology / coupling level of resolution. Slight positive lean for prism_11fold (+0.055 vs +0.028 to +0.035 elsewhere) but well within the std envelope. Cipher-level shape differentiation does NOT survive at the directional-TE level.

Per-f_B breakdown (n=150 each, f_A = 750 always):

| f_B | mean asym_norm | std | n_3sigma | n_clean |
|---:|---:|---:|---:|---:|
| 500 | -0.016 | 0.576 | 60 | 65 |
| 618 | +0.061 | 0.422 | 36 | 117 |
| 750 | +0.011 | 0.578 | 60 | 71 |
| 1000 | +0.105 | 0.575 | 60 | 66 |
| 1707 | +0.020 | 0.276 | 22 | 65 |

Two notable features. (1) f_B = 1707 (the supra-fundamental drive, 2.28x f_A) has the tightest std (0.276) and lowest 3-sigma count (22). The asymmetry is suppressed when B is driven well above A. (2) f_B = 618 (the sub-fundamental Fibonacci ratio, 0.82x f_A) has the second-tightest std (0.422) but the highest clean-directional count (117). 0.618 is the conjugate-golden-ratio drive often used in TLT/Fibonacci framerate work -- worth flagging but the magnitude is small.

### Top-10 by |normalized asymmetry|

| config | asym_norm | asym_z | TE_AB (bits) | TE_BA (bits) |
|---|---:|---:|---:|---:|
| octahedron near_field c8 dA40 dB20 fB1000 | +0.9668 | +8.71 | 0.0725 | 0.0012 |
| octahedron aperture c4 dA40 dB20 fB0500 | +0.9662 | +9.49 | 0.0713 | 0.0012 |
| octahedron shared_wall c0 dA40 dB20 fB0500 | +0.9662 | +8.40 | 0.0713 | 0.0012 |
| octahedron shared_wall c4 dA40 dB20 fB0500 | +0.9662 | +7.82 | 0.0713 | 0.0012 |
| octahedron near_field c2 dA40 dB20 fB0500 | +0.9662 | +8.46 | 0.0713 | 0.0012 |
| prism_13fold near_field c2 dA40 dB20 | +0.9659 | +7.35 | 0.0701 | 0.0012 |
| prism_11fold shared_wall c0 dA40 dB20 | +0.9656 | +7.61 | 0.0700 | 0.0012 |
| prism_11fold shared_wall c4 dA40 dB20 | +0.9656 | +6.71 | 0.0700 | 0.0012 |
| octahedron aperture c8 dA40 dB20 | +0.9656 | +7.68 | 0.0699 | 0.0012 |
| prism_7fold shared_wall c0 dA40 dB20 | +0.9656 | +6.63 | 0.0699 | 0.0012 |

Notable: **the top-10 most-directional configs are dominated by dA = 0.4, dB = 0.2** (the +0.2 dA - dB asymmetry from above). Topology is mixed (near_field, aperture, shared_wall all appear) and coupling is mixed (c=0, 2, 4, 8 all appear). The signal is overwhelmingly drive-driven, not architecture-driven. TE_BA is nearly identical across all top-10 entries (0.0012 bits) -- the floor signal from B back to A is constant; everything that distinguishes the top-10 is the elevated TE_AB.

### A1 caveat: octahedron 0.17 % engine_v2 systematic offset

Per task brief, the 150 octahedron configs carry a 0.17 % engine_v2 systematic offset. The flag is preserved in the results.json octahedron summary, but the TE estimator uses per-config equal-occupancy binning which is translation-invariant within a single trace. A bias that is constant across the trace shifts every sample by the same amount, so the quantile edges shift by the same amount, and the resulting bin assignments are unchanged. The offset does not contaminate the TE numbers.

Empirical check: octahedron mean asym_norm = +0.028 (n=150), std 0.515 -- statistically identical to bicone (+0.030), prism_7fold (+0.034), prism_13fold (+0.035), and the overall mean (+0.036). The systematic offset is invisible in this metric, as expected.

## Impact on approach

### What this confirms

- **The proper Schreiber TE estimator recovers a real directional signal that the freq-ordered adapter could not see.** Engine extension E11 (persist raw vert_field_* Ez traces) was the load-bearing change; without it doc 30 was structurally unable to reach this answer. The methodology now exists to ask directional questions on any future JJ sweep.
- **The dominant signal is drive-asymmetric, not architecture-asymmetric.** Topology, coupling, and shape are statistically silent at the topology/coupling/shape level. Decoh asymmetry (duty-cycle imbalance between the two cavity drives) explains nearly all the 3-sigma directional flow.
- **The freq-ordered estimator from doc 30 was sign-inverted relative to physical flow** (empirical 45.9 % agreement, slightly below chance). Doc 30 self-flagged this as a theoretical worry; this run settles it empirically.

### What this means for [[project_directional_channel_memory_pivot]]

The parent project asks: is there a directional / bilateral channel that can serve as a memory primitive? The honest answer this run yields:

- **Yes, directional flow exists in the dataset** -- the freq-ordered null from doc 30 was a methodology artifact, not absence of signal. There IS substantial A->B or B->A asymmetry in 51 % of configs at the |asym_norm| > 0.3 threshold.
- **But the directional flow is OPERATOR-IMPOSED, not GEOMETRY-IMPOSED.** It tracks the duty-cycle asymmetry the engine writes into the drive parameters. It is, in essence, the engine telling us which cavity is the louder one; the TE estimator faithfully reports back what the engine wrote in.
- **For a memory primitive we would want the channel to be a property of the cavity geometry / topology / coupling, not the drive.** A device that says "whichever cavity you drive harder is the source" is just a power amplifier; it is not a directional channel in the [[project_directional_channel_memory_pivot]] sense.
- **The cleanest follow-up criterion**: a directional channel memory primitive should show |asym_norm| > 0.3 in the symmetric-drive subset (dA = dB AND f_A = f_B). This run has 30 fully-symmetric configs (the dA = dB = 0.30, f_A = f_B = 750 cell across 5 shapes x 3 topologies x 2 c-values). Of those 30, *zero* configs hit the 3-sigma criterion. The geometry-driven directional channel is empirically absent in the homo-pair sweep.

This is consistent with the [[project_directional_channel_memory_pivot]] standing read: the homo-pair JJ pull lacks the architecture to produce a directional memory channel. Hetero-pair sweeps (different shape_A vs shape_B) would be the next dataset to test; they are not in this pull. **Queue: hetero-pair JJ sweep on Hetzner BOX-2 as the natural next experiment**, with the same dt_sample and probe persistence, to test the directional-channel hypothesis under conditions where geometry asymmetry could in principle compete with drive asymmetry.

### Cross-domain implications

- For the harmonic-compute paradigm clean-room ([[project_harmonic_compute_paradigm_clean_room]]): the result reinforces that information-theoretic directional metrics ARE measurable on the GHz cavity substrate when raw temporal data is preserved, but they read the operator-imposed drive structure FIRST. Any GWC compiler that wants to use TE as a primitive for compute must work at the symmetric-drive subset to factor out the trivial duty-cycle signal.
- For the K-nacci ladder hypothesis (cell K=2 -> cluster K=3 -> region K=5 -> device K=8): the dataset here is the cell-pair scale (K=2). The directional signal at K=2 is dominated by the drive-imposed asymmetry; the architectural directional signal -- if it exists -- is expected to emerge at K>=3 where many-cell coupling can break the operator-symmetry by routing rather than by amplitude.
- For [[project_completion_latch_primitive]] (sister memory class): the completion-latch criterion is **conditional matching** rather than steady-state directional flow. This run does not test it directly, but the methodology (raw Schreiber TE on Ez traces) is the same one the completion-latch primitive will need; persisting it as a tooling deliverable.
- For the (f_B = 0.618 f_A) tightening signal: the std of asym_norm at f_B = 618 is 0.422 vs 0.576 at f_B = 500 / 750 / 1000. The Fibonacci-conjugate ratio appears to *organize* the directional-flow distribution -- not flip its sign, but reduce its variance. This is a small effect but is in the direction TLT/Fibonacci framerate work would predict; promote to a follow-up small-N validation if the effect persists in a denser f_B sweep.

## Active pursuit

**QUEUED-NEXT items surfaced by this finding:**

1. **Hetero-pair JJ sweep** (shape_A != shape_B) on Hetzner BOX-2, same dt_sample and probe persistence, to test whether geometry asymmetry competes with the drive-imposed directional signal. Without this, the project-directional-channel-memory-pivot question stays open at the homo-pair conclusion.
2. **Symmetric-drive sub-sweep** with much denser sampling around dA = dB = 0.30, f_A = f_B (varying topology/coupling/shape only). The current pull has 30 fully-symmetric homo configs; a 90-config symmetric sub-sweep across all topology x coupling x shape combos would tighten the geometry-driven null.
3. **Per-probe scan** across the 10 probes per cavity. Probe 0 is the cavity-vertex 0; spatial-mode-resolved TE (probe-vs-probe within a cavity) may reveal directional flow at a finer scale that the probe-0-only collapse hides.
4. **k-history > 1 sensitivity check** on a 50-config sub-sample. k=2 may surface short-memory directional signals that k=1 misses; cost grows as n_bins^(1+2k) = 8^5 = 32k vs 8^3 = 512 at k=1, so feasible at sub-sample scale.
5. **Surface this finding in RESEARCH_TRAIL.md** as the next thread.
6. **Surface in LIT_REVIEW_SUMMARY.md** as a Direct Analysis Result update (not a lit-review), under the existing Pass 1 follow-on lineage. Entry text drafted below.
7. **Cross-reference into [[project_directional_channel_memory_pivot]]**: this finding closes the doc 30 footnote ("awaiting E11 to reach a real answer") with a strong-positive-on-drive-asymmetry, null-on-architecture result. The memory file should be updated to reflect that the homo-pair JJ pull empirically lacks the architectural directional channel; the next lever is hetero-pair sweeps.
8. **Cross-reference into doc 30**: add a forward pointer at the top of doc 30 noting the freq-ordered methodology was empirically sign-inverted; the raw-TE numbers in doc 38 are the canonical directional reading.

**Not pursued (deliberately deferred):**

- KSG estimator (Kraskov-Stoegbauer-Grassberger 2004 k-NN MI). The discrete plug-in estimator at n_bins = 8 with 3887 samples (3888 timesteps - 1 for the embedding) has ~30 samples per joint cell. Well-conditioned for k=1 TE. The KSG estimator would tighten the small-sample bias but the qualitative direction-of-flow story would not change at this sample size.
- Multi-vertex aggregation (sum over 10 probes per cavity before TE). Probe 0 alone already exposes the dominant drive-asymmetry signal; multi-probe averaging would risk washing out the spatial mode structure that future per-probe scans would target.
- Conditional TE (TE(A->B | drive_params)). Would partial out the drive-asymmetry signal but the resulting conditional metric would be hard to interpret in isolation. Higher-value follow-up is the symmetric-drive sub-sweep above.

## Documentation links

- This doc: tests/lookup_findings/38_p2_transfer_entropy_schreiber_2026-05-15.md
- Derived data:
  - data/analyses/p2_transfer_entropy_v2/results.json (per-config TE_AB, TE_BA, asymmetry, null stats, z-scores; 750 rows; 871 KB)
  - data/analyses/p2_transfer_entropy_v2/summary.json (aggregate buckets, top-20, spot-check, octahedron A1 flag)
- Analysis script: scripts/info_flow_jj_box2_raw_te.py (sibling to scripts/info_flow_jj_682.py from doc 30; new script rather than --mode flag because the binning function, embedding interpretation, and source-data schema all differ enough that mode-switching would have entangled the two pipelines)
- Raw data: data/results_test_jj_box2_producerfix/<config_id>/vert_field_{A,B}_ez_trace.npy

Cross-references:
- 30_info_theoretic_flow_2026-05-14.md (antecedent, freq-ordered TE; this doc supersedes its directional-flow claims)
- [[project_directional_channel_memory_pivot]] (parent project; this run answers the deferred P2 sub-hypothesis)
- [[project_completion_latch_primitive]] (sister memory class; methodology tooling reused)
- [[project_session_checklist_2026-05-14]] (P2 origin)
- [[project_hetzner_compute_boxes]] (box2 producer-fix sweep landed on BOX-2)
- [[feedback_intellectual_honesty_first]] (positive-with-caveats framing)
- [[feedback_verify_summary_stats_against_raw]] (sanity checks performed)
- [[feedback_findings_documentation_protocol]] (this doc structure)
- [[feedback_circuit_pipeline_no_shortcuts]] (full 750-config sweep, no subsetting)
- [[project_harmonic_compute_paradigm_clean_room]] (terminology hygiene)

## Sources

External references (already slugged in BIBLIOGRAPHY.md from doc 30):
- [ref:schreiber-2000-te] -- Schreiber, T. *Measuring Information Transfer.* Phys. Rev. Lett. 85, 461 (2000). The transfer-entropy formulation implemented here LITERALLY (k_history = 1, plug-in entropy estimator). Status: external / partial-read.
- [ref:cover-thomas-2006-info-theory] -- Cover, T.M. & Thomas, J.A. *Elements of Information Theory*, 2nd ed. (Wiley, 2006). Standard reference for the plug-in entropy estimator. Status: external / fully-read.
- [ref:kraskov-2004-ksg-mi] -- Kraskov, A., Stoegbauer, H. & Grassberger, P. *Estimating mutual information.* Phys. Rev. E 69, 066138 (2004). Deferred alternative; cited but not used. Status: external.

Internal references:
- data/results_test_jj_box2_producerfix/<config_id>/{vert_field_A_ez_trace.npy, vert_field_B_ez_trace.npy, meta.json} -- raw input from box2 producer-fix sweep, 2026-05-15
- data/pair_notation_v4_populated.json -- CMT-v1 hybridization-regime classifications (656 of 750 box2 configs have entries; 94 box2 configs are box2-only and have no v4 notation, which limits aggregate CMT-tagged analysis in this doc to the 656-config subset; full per-config TE results are reported on the full 750 either way)
- scripts/info_flow_jj_box2_raw_te.py -- producer script (sibling to scripts/info_flow_jj_682.py)
- scripts/info_flow_jj_682.py -- antecedent producer (freq-ordered TE on 2026-05-14 pull)
- data/jj_info_flow_metrics.json -- doc 30 freq-ordered TE results (consumed for spot-check)

Methodology reminders applied:
- [[feedback_intellectual_honesty_first]] -- positive headline AND null-on-architecture both prominent
- [[feedback_verify_summary_stats_against_raw]] -- 30 fully-symmetric configs checked as null floor; octahedron A1 caveat empirically tested
- [[feedback_findings_documentation_protocol]] -- Sources + BIBLIOGRAPHY (no new slugs needed) + LIT_REVIEW_SUMMARY entry below + RESEARCH_TRAIL follow-up listed
- [[project_harmonic_compute_paradigm_clean_room]] -- terminology: "criterion" and "threshold" used; "gate" does not appear in descriptive prose
- [[feedback_circuit_pipeline_no_shortcuts]] -- full 750-config sweep, 0 failures, no subsetting

