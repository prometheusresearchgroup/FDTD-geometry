# 30 — Information-Theoretic Flow Metrics on the 682-Config JJ Pickle

**Date:** 2026-05-14
**Task source:** `[[project_session_checklist_2026-05-14]]` item P2.
**Sister docs:** `[[project_directional_channel_memory_pivot]]` (this is the empirical re-test for that pivot, with vector-spectrum data instead of scalar |E|), `[[project_completion_latch_primitive]]` (sister memory-primitive class), `23_cmt_predictor_layer2_unlock_2026-05-14.md` (CMT-v1 hybridization-regime classifications consumed here), `[[feedback_intellectual_honesty_first]]` (governs the negative-result reporting), `[[feedback_verify_summary_stats_against_raw]]` (followed strictly here), `[[project_harmonic_compute_paradigm_clean_room]]` (terminology — "criterion" / "threshold", never "gate").
**Time cap:** 120 min. Actual: ~85 min.

---

## Trigger

`[[project_directional_channel_memory_pivot]]` reported (2026-05-14) that the prior direct-search for directional / bilateral channel candidates in the 682-config JJ pull came up null at the scalar-magnitude level: A↔B symmetry was preserved to numerical precision in the symmetric subset, and the asymmetry observed in non-symmetric subsets tracked drive parameters rather than topology. The standing question — *can we recover any directional-flow signature when we go beyond scalar |E| readouts?* — was carried forward as task P2 in `[[project_session_checklist_2026-05-14]]`. The expectation in the task brief was that per-vertex spectra (`vert_spec_A.npy` / `vert_spec_B.npy`) would supply the multi-channel data needed to compute Schreiber 2000 transfer entropy and answer:

1. Is there ANY pair configuration with directional asymmetry significantly above noise?
2. Does mutual information correlate with the CMT-v1 `hybridization_regime` (INDEPENDENT / PERTURBED / HYBRIDIZED / MERGED / CHAOTIC)?
3. Are there pairs where MI is high but CMT-v1 marked them INDEPENDENT — candidates for novel coupling not captured by κ/γ classification?

## Investigation

### Methodology constraint discovered up front (load-bearing)

`vert_spec_A.npy` and `vert_spec_B.npy` are **frequency-domain power spectra** (`|FFT|²`), shape `(10 vertices, 1945 freq bins)`, NOT raw time series. The raw `vert_field_A` / `vert_field_B` time-domain probe traces are computed in `test_jj_fibonacci_stack.py` lines 442-475 but are **not persisted to disk** — only their per-vertex Hanning-windowed power spectra are saved (`spec(x) = |rfft(x*hanning)|²`, lines 486-491). Phase information is therefore unavailable, and *temporal* ordering is unavailable across configs.

Consequence for transfer entropy: classical Schreiber 2000 T(A→B|t) requires temporal ordering of the source and target signals. Without raw time series, a literal Schreiber TE on this dataset is undefined. We compute two well-defined alternatives, with their interpretations made explicit:

1. **Mutual information** I(A_v; B_v) over vertex-spectrum samples — every frequency bin is a sample from the joint distribution of (sum-over-vertex-power in A, sum-over-vertex-power in B) at that frequency. This IS classical MI in the Cover-Thomas sense.

2. **Frequency-ordered transfer entropy** T_f(A→B) — Schreiber 2000 formulation but with frequency bin index k playing the role of time. T_f > 0 means A's spectral pattern at bin k-1 reduces uncertainty in B's bin k beyond what B's bin k-1 already provides. **NOT temporal causality.** Documented in code as such.

This constraint is a finding in itself: any future directional/temporal causality work must persist raw `vert_field_*` time series. An engine extension to persist time-domain probe traces is queued (added to `[[project_session_checklist_2026-05-14]]` engine extensions section as E11 below).

### Numerical methodology

- **Binning:** equal-occupancy (quantile) bins on `log10(power)` because the spectra span ~20 orders of magnitude (min `4.86e-10`, max `8.97e+11` in the first config inspected). Without log-pre-transform, MI would be dominated by the top ~10 freq bins and miss tail structure. `n_bins = 8` (chosen so `log2(n_bins) = 3.0` is a clean upper bound).
- **DC bin dropped** before binning, to avoid the bicone DC-collapse artifact (`[[project_bicone_near_field_dc_collapse]]`) contaminating MI estimates.
- **Aggregation:** 10-vertex spectra summed to a single per-cavity (n_freq,) signal. This matches how `joint_total_energy` / `magnitude_ratio` are built downstream and keeps MI / TE comparable to existing scalar metrics. Per-vertex MI tensors were considered but deferred per scaling-budget considerations.
- **Shuffled null:** 20 permutations of `b_bins` per config, yielding null distributions for MI, T_f(A→B), T_f(B→A), and the asymmetry T_f(A→B) - T_f(B→A). Z-score = (observed - null mean) / null std. **Required > 3σ for significance, > 5σ for "strong".**
- **Per-config seed** derived from config name hash for reproducibility.
- Estimator: **discrete plug-in MI** (no kernel/KSG estimator — sample size 1944 freq bins after DC drop, 8 bins per axis ⇒ 64 joint cells, ~30 samples per cell on average; plug-in is well-conditioned at this density and the shuffled-null subtracts the small-sample bias floor.)
- **Compute scaling decision.** Validation pass: 5 configs timed at 0.026 s/config; full 682-config sweep projected at ~18 s, observed at 19 s. Two-core machine handled it without sampling. No subsetting needed. Shuffled-null × 20 was the dominant cost (95% of per-config time) — a future increase to 100 nulls is feasible (~95 s full sweep).

### Numerical sanity checks performed (per [[feedback_verify_summary_stats_against_raw]])

- **Methodology integrity check 1** (zero-asymmetry expectation): for the 27 fully-symmetric configs (`shape_A = shape_B`, `f_A = f_B`, `decoh_A = decoh_B`), mean |asymmetry| = 0.00406 bits, mean |asym_z| = 0.518, **0 of 27 configs at 3σ**. The metric correctly returns null when the system is symmetric. Methodology is sound at the no-signal floor.
- **Methodology integrity check 2** (MI saturation): only 3 configs reached MI ≥ 2.99 bits (out of `log₂(8) = 3.00` bits ceiling). All 3 are fully-symmetric drive (matched `decoh` AND matched `f`) on `dA30_dB30__fA750_fB0750` configs. This is a binning-saturation artifact, not novel coupling — it shows that A and B spectra are nearly identical (joint distribution along the diagonal). Reported separately to avoid contaminating novel-coupling claims.

## Finding

### Headline (Q1 — Directional asymmetry)

**Honest negative.** Of 682 configs, **123 (18.0%) show |asymmetry z-score| > 3σ vs shuffled null and 39 (5.7%) show |z| > 5σ**, but every single significant case is **explained by drive-parameter asymmetry, not topology** — and the directional sign is **inverted** relative to what physical-causality intuition predicts.

Specifically:
- Symmetric-decoh subset (n=135): only **3.7%** at 3σ.
- Asymmetric-decoh subset (n=547): **21.6%** at 3σ.
- Among 3σ asymmetric-decoh cases, **95.8% (113 of 118) point in the "quieter cavity drives the louder cavity" direction**, i.e. *opposite* to the energy-flow intuition.

The sign-inversion is a **methodology consequence, not physics**: the engine's `duty = 1 − decoh` rule means high-decoh cavities receive shorter pulse-on intervals and produce sparser spectra; sparser spectra have lower marginal entropy and are mechanically "more predictive" in the freq-ordered Schreiber estimator. Spectral T_f therefore reads back the entropy ratio rather than the energy-flow direction. **This means the freq-ordered TE on this dataset is not a directional-flow probe at all; it is a spectral-entropy-imbalance probe.**

The result is concordant with the prior `[[project_directional_channel_memory_pivot]]` finding: **the existing JJ pull lacks the signal needed to identify a directional / bilateral channel candidate**. Adding multi-vertex spectra did not change the conclusion; only persisting raw time-domain probe traces (engine extension E11 below) would change it.

### Sub-finding (Q2 — MI vs CMT regime)

**Honest negative with a twist.** Mutual information does NOT track the CMT-v1 `hybridization_regime` in the predicted direction. Mean MI per regime:

| Regime | n | mean MI (bits) | mean MI z-score |
|---|---|---|---|
| INDEPENDENT | 612 | **0.426** | 96.4 |
| PERTURBED | 66 | **0.288** | 69.5 |
| CHAOTIC | 4 | 0.114 | 24.5 |

INDEPENDENT has the **highest** mean MI. PERTURBED has lower MI than INDEPENDENT. CHAOTIC (n=4, take with grain of salt) has the lowest. Naïve expectation was the opposite: more coupling ⇒ more shared structure ⇒ higher MI.

The interpretation: **MI on per-cavity power spectra here measures shared spectral content from common drive, not physical inter-cavity coupling**. INDEPENDENT configs in the CMT-v1 sense include many matched-drive cases (`f_A = f_B`, identical injection patterns), which produce highly correlated spectral shapes despite having near-unity `magnitude_ratio` (i.e., the joint energy IS the additive baseline — no real coupling). PERTURBED in CMT-v1 means cooperativity ≥ 0.01 with γ-derived linewidth; many of these have detuned drive pairs (f_A ≠ f_B), which suppresses shared spectral structure and lowers MI.

This is a **load-bearing finding**: it falsifies the working hypothesis that I(A;B) on the existing fingerprint data could serve as a CMT-independent coupling detector. **MI on power-spectrum data tracks drive-frequency match, not cavity coupling.**

### Sub-finding (Q3 — High-MI-but-INDEPENDENT outliers)

After excluding the 3 fully-symmetric MI-saturated cases, the top-MI INDEPENDENT configs are:

| Config | MI (bits) | mi_z | mag_ratio | CMT mechanism |
|---|---|---|---|---|
| bicone+bicone__shared_wall_c4__dA30_dB30__fA750_fB0750 | 2.974 | +730 | 1.0000001 | RESONANT-EXCHANGE |
| bicone+bicone__aperture_c4__dA30_dB30__fA750_fB0750 | 2.974 | +687 | 1.0000003 | RESONANT-EXCHANGE |
| prism_11fold+prism_11fold__shared_wall_c4__dA30_dB30__fA750_fB0750 | 2.898 | +533 | 0.9999999 | RESONANT-EXCHANGE |
| prism_7fold+prism_7fold__aperture_c4__dA30_dB30__fA750_fB0750 | 2.721 | +631 | 1.0000003 | RESONANT-EXCHANGE |
| octahedron+octahedron__near_field_c8__dA30_dB30__fA750_fB0750 | 2.589 | +559 | 1.0008 | DETUNED-PARTIAL |

All ~12 of the high-MI-INDEPENDENT cases share the `dA30_dB30__fA750_fB0750` signature: **identical drive (matched decoh, matched f)**. Their `magnitude_ratio` is within 1e-6 of unity in 11 of 12 cases — i.e. fully consistent with the uncoupled-additive null. This is shared-input MI, not coupling MI. **Zero novel-coupling candidates surface from this cut.**

### Per-topology breakdown

| Topology | n | MI mean | Asym mean | 3σ asym fraction |
|---|---|---|---|---|
| aperture | 251 | 0.375 | -0.0054 | 22% (asym-decoh subset) |
| near_field | 225 | 0.466 | +0.0005 | 13% (asym-decoh subset) |
| shared_wall | 206 | 0.395 | -0.0064 | 26% (asym-decoh subset) |

`near_field` has the **highest mean MI** (0.466) AND the **lowest mean asymmetry** (≈ 0). Plausible mechanism: evanescent field penetration produces shared spectral content (high MI) with a roughly bidirectional character (low asym). This matches `[[project_completion_latch_primitive]]` and the L6 photon-tunneling-as-compute-primitive thread (`26_photon_tunneling_as_compute_primitive_2026-05-14.md`) — near_field is where bonding/antibonding splittings live, which IS a shared-mode signature. **This is the only positive cross-check in the entire analysis.**

### Per-shape-pair breakdown (asymmetric-decoh subset, isolating drive-induced channel)

The cleanest "no asymmetry" combos — **i.e., the configurations where directional flow is most decisively absent** — are:

| Shape × Topology | n | 3σ asym | mean asym_z |
|---|---|---|---|
| **prism_11fold near_field** | 40 | 1 (2.5%) | -0.14 |
| **prism_7fold near_field** | 40 | 1 (2.5%) | -0.75 |
| bicone near_field | 40 | 6 (15%) | -0.15 |

The two prism near_field combos are the cleanest directional-null cases in the entire dataset. This is concordant with the `[[project_cycle_attractor_memory]]` falsification of the multi-state cycle hypothesis on prism_11fold near_field — the data is *consistently* parallel-modes-not-propagation in this subspace. The information-theoretic lens confirms what the fingerprint scalar already showed.

The "noisiest" asymmetry combo is `prism_13fold shared_wall` (n=6, 5/6 at 3σ, mean asym_z = -4.76), but n=6 is too small to interpret and the directional signal sits in the same drive-asymmetry-driven band as everything else.

## Impact on approach

- **Confirms** `[[project_directional_channel_memory_pivot]]` finding: the current 682-config JJ pull cannot identify a directional-channel memory primitive candidate at any layer (scalar, vector spectrum, or information-theoretic). The data is silent because the engine's persistence layer drops the signal we'd need.
- **Falsifies** the working hypothesis that information-theoretic metrics (MI, freq-ordered TE) on power spectra could substitute for missing temporal data. They cannot. Spectral MI tracks drive-frequency match; spectral T_f tracks spectral-entropy imbalance. Neither is a coupling/causality detector for this problem.
- **Promotes engine extension E11** (persist `vert_field_A` / `vert_field_B` raw time-domain probe traces) from "nice to have" to "blocker for any future directional / completion-latch / temporal-causality analysis on the JJ catalog". Without this, future re-pulls cost the same compute and yield the same null. This is the single most important deliverable to fold into the next Hetzner sweep.
- **Concordance signal**: `near_field` has the highest mean MI and ~zero mean asymmetry across topologies, consistent with the photon-tunneling / bonding-antibonding picture from L6. This is the only positive empirical cross-check in the analysis and strengthens the L6 white-space-confirmed conclusion.
- **Anti-concordance for CMT-v1**: PERTURBED having lower MI than INDEPENDENT is NOT a falsification of CMT-v1 (the CMT regime is derived from cooperativity = 4g²/(γ_A·γ_B), which is a fundamentally different observable). It's a falsification of the *mapping* from spectral MI to CMT regime; both are valid measures of different things.
- **No "novel coupling not captured by κ/γ" candidates** surface in this analysis. Q3 returns zero hits after excluding drive-symmetry MI-saturation artifacts. This is consistent with the broader finding that the 682-config JJ pull sits in the uncoupled-regime null (`magnitude_ratio` within 0.08% of unity across the entire sweep, see `[[project_directional_channel_memory_pivot]]`).

## Active pursuit

**QUEUED-NEXT items added by this finding:**

1. **Engine extension E11 (NEW): persist raw `vert_field_A` / `vert_field_B` time-domain probe traces** alongside the existing power spectra, with a configurable downsample factor to keep disk cost bounded. Add to `[[project_session_checklist_2026-05-14]]` engine-extensions section. Estimated cost: ~10 LOC in `test_jj_fibonacci_stack.py` after the spec() block; storage cost per config ~150 KB at current sample rate (10 vert × 1945 samples × 8 B). Full 682-config sweep ~100 MB additional storage. Rsync-affordable.
2. **Re-run P2 (this analysis) on a small re-pull** (~50 representative configs spanning the 5 shape-pairs × 3 topologies) once E11 lands. Real Schreiber TE then becomes computable. Pre-register the same Q1-Q3 questions. Expected wall time after E11: same ~20 s.
3. **Surface this finding in `RESEARCH_TRAIL.md` Thread 27** (next thread number after the existing trail).
4. **Surface in `LIT_REVIEW_SUMMARY.md`** as a methodology-result not a lit-review (separate "Direct Analysis Results" section if not yet present, or appended to the current Pass-1-follow-on table with a "Methodology / Analysis" tag).
5. **Cross-reference into `[[project_directional_channel_memory_pivot]]`**: this finding closes the "P2 with vector data" sub-hypothesis with a null result; the memory file should be updated to reflect that the only remaining lever is engine extension E11.

**Not pursued (deliberately deferred):**
- Per-vertex MI tensors (10×10 vertex pairs across A and B). Adds ~100× compute at MI level, would multiply the same artifact (drive-frequency-match-as-MI) without adding new signal. Defer until E11 lands.
- KSG estimator (Kraskov-Stögbauer-Grassberger 2004 nearest-neighbor MI). Would tighten the small-sample bias estimate but wouldn't change the qualitative null. Defer.
- Higher-order TE history k > 1. Same null reason. Defer.
- Conditional MI I(A_v ; B_v | drive_params) — interesting follow-up because it would partial out the drive-frequency-match contamination. Tagged for the post-E11 re-run; less informative than just doing the re-run on raw time series.

## Documentation links

- This doc: `tests/lookup_findings/30_info_theoretic_flow_2026-05-14.md`
- Derived data: `data/jj_info_flow_metrics.parquet` (primary, 124 KB, 682 rows × 33 cols) and `data/jj_info_flow_metrics.json` (JSON fallback first written when pyarrow was not available; pyarrow subsequently installed and parquet generated; both kept in sync as of this writing)
- Analysis script: `scripts/info_flow_jj_682.py`
- Diagnostic scripts: `scripts/info_flow_diagnostic.py`, `scripts/info_flow_diagnostic2.py`
- Cross-references:
  - `[[project_directional_channel_memory_pivot]]` (parent)
  - `[[project_completion_latch_primitive]]` (sister)
  - `[[project_cycle_attractor_memory]]` (consistent with falsification of cycle on prism_11fold near_field)
  - `[[project_bicone_near_field_dc_collapse]]` (DC bin drop justification)
  - `[[project_layer2_cmt_methodology]]` (CMT-v1 regime classifications consumed)
  - `[[project_session_checklist_2026-05-14]]` (P2 origin; engine extension E11 destination)
  - `[[feedback_intellectual_honesty_first]]` (negative-result reporting)
  - `[[feedback_verify_summary_stats_against_raw]]` (methodology integrity checks)
  - `[[feedback_findings_documentation_protocol]]` (this doc structure)
  - `[[project_harmonic_compute_paradigm_clean_room]]` (terminology hygiene)
- BIBLIOGRAPHY entries added: `[ref:schreiber-2000-te]`, `[ref:cover-thomas-2006-info-theory]`, `[ref:kraskov-2004-ksg-mi]`. See updates in `BIBLIOGRAPHY.md`.

## Sources

External references (slugged in `BIBLIOGRAPHY.md`):
- `[ref:schreiber-2000-te]` — Schreiber, T. *Measuring Information Transfer.* Phys. Rev. Lett. 85, 461 (2000). The transfer-entropy formulation used in `transfer_entropy_freq_ordered`. Status: external / partial-read.
- `[ref:cover-thomas-2006-info-theory]` — Cover, T.M. & Thomas, J.A. *Elements of Information Theory*, 2nd ed. (Wiley, 2006). Standard reference for plug-in MI estimator and joint/conditional entropy definitions used here. Status: external / fully-read.
- `[ref:kraskov-2004-ksg-mi]` — Kraskov, A., Stögbauer, H. & Grassberger, P. *Estimating mutual information.* Phys. Rev. E 69, 066138 (2004). Cited as deferred alternative estimator; not used in this run. Status: external.

Internal references:
- `data/2026_05_14_pull/results_test_jj/<config_id>/{vert_spec_A,vert_spec_B,freqs}.npy` — raw input
- `data/2026_05_14_pull/jj_fingerprints.pkl` — 682-record manifest
- `data/pair_notation_v4_populated.json` — CMT-v1 hybridization-regime classifications
- `data/2026_05_14_pull/results_test_jj/_scripts/full_phase1_2026-05-12T04-33-07/test_jj_fibonacci_stack.py` lines 442-491 — engine code defining `vert_field_*` (in-memory) and `vert_spec_*` (persisted)

Methodology reminders applied:
- `[[feedback_intellectual_honesty_first]]` — null result is the headline, not a footnote
- `[[feedback_verify_summary_stats_against_raw]]` — 27-fully-symmetric integrity check; 3-MI-saturated cases isolated from novel-coupling claims
- `[[feedback_findings_documentation_protocol]]` — Sources / BIBLIOGRAPHY / RESEARCH_TRAIL / LIT_REVIEW_SUMMARY follow-ups all listed
- `[[project_harmonic_compute_paradigm_clean_room]]` — "criterion" / "threshold" used; "gate" word does not appear in any descriptive prose
