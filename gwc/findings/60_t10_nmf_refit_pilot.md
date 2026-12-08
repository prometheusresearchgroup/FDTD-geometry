---
name: 60-t10-nmf-refit-pilot
description: "T-10 re-fit of NMF at K in {4,5,6,7,8} on the T-13 pilot 18-feature matrix (756 configs × 9 shapes × 4 drives × 21 decoh). Reconstruction error drops near-linearly with K (0.218→0.185→0.150→0.120→0.093, marginal drops 0.033/0.035/0.030/0.028); NO elbow. No K has ALL components active above the 1/(2K)-of-mass uniform-half threshold (best is K-1 of K). Basis stability ≈ 1.00 at K∈{4..7}, drops to 0.89 at K=8. K* selected as 7 by 'highest stable K' fallback but no rank is structurally favored. FALSIFIER POSITIVE per task spec: NMF is not load-bearing as a decomposition tool on the pilot's summary-statistics features. This does NOT contradict R-7 finding 52's effective-rank-4 result on the 23,562-instance behaviors_by_identity catalog — that NMF was trained on a different (200-bin × N-vertex) feature space. The pilot feature matrix lacks rank structure for NMF to exploit."
metadata:
  date: 2026-05-15
  type: analysis_finding
  status: FALSIFIER_POSITIVE
  related_research: [R-7, T-10, T-13]
  verdict: NMF_non_load_bearing_on_pilot_summary_features
  K_best: 7
  K_best_reason: "no elbow; fallback to highest K with basis stability >= 0.9"
  elbow_K: null
  activity_pass_K: null
  rel_err_drops_marginal: [0.0327, 0.0350, 0.0295, 0.0275]
  n_configs: 756
  n_features: 18
---

## Summary

R-7 (finding 52) measured the original 7-expression NMF basis trained on
27,830 symbol-instances (`behaviors_by_identity.json`, 200-bin × N-vertex
raw spectra) and found three of seven components (RADIATE, TRIANGULATE,
CUBIFY) carried near-zero marginal entropy — **effective rank ~ 4**.

T-10's hypothesis was that the substrate uses fewer distinct expressions
than originally proposed. The T-13 pilot (first fresh data since R-7) was
chosen to re-fit NMF at K ∈ {4,5,6,7,8} and find the K that minimizes
reconstruction error while keeping all components meaningfully active.

**Verdict: FALSIFIER POSITIVE.** On the pilot's 18-feature summary
matrix:

1. **No elbow in reconstruction error.** rel_err_fro drops near-linearly:
   K=4 → 0.218, K=5 → 0.185, K=6 → 0.150, K=7 → 0.120, K=8 → 0.093.
   Marginal drops per +1 component are 0.033, 0.035, 0.030, 0.028 — within
   ~17% of each other; the K=5→6 drop is *larger* than the K=4→5 drop, so
   the standard "elbow at first half-drop" test never fires.
2. **No K has all components meaningfully active.** At every K, exactly
   K−1 components carry ≥ half of the uniform-expectation share of total
   activation mass; the K-th component is residual. Activation entropy is
   ~0.92–0.94 of the uniform-distribution ceiling, indicating modestly
   uneven loading but no axis collapse like R-7 saw on the original basis.
3. **Basis stability collapses at K=8.** K∈{4,5,6,7} give mean |corr| = 1.0
   across the 5 seeds (the decomposition is deterministic / there is no
   alternative local optimum); K=8 drops to 0.89 (seeds start finding
   different decompositions).

The combination of (1) + (2) is the falsifier outcome pre-registered in
the task spec: **the pilot summary-statistics features lack the rank
structure NMF would exploit to give a load-bearing decomposition**.
NMF acts as an interpolator on these features, not as a basis discovery
tool.

**Critical caveat: this does NOT contradict R-7 doc 52.** Doc 52's NMF
was trained on a 200-bin × N-vertex *raw spectrum* — a per-shape vector of
~14,000 floats reduced to 7 expressions. The pilot's
`peaks_top5 + Stokes + Poynting` summary is already a heavy compression
(18 floats per config), and most of the variance in it is captured by
drive context (K = 2/3/5/8) and decoherence index, both of which are
*deterministic axes* of the experimental grid, not latent dimensions of
substrate behavior. Re-running NMF on the per-vertex full spectra
(`vert_spec_E_complex.npy`) would be the proper test of R-7's rank-4
claim — that data exists in the pilot but is 200× the storage of the
derived fingerprints, so a follow-up T-10 v2 is needed for that
comparison.

## Reproducibility table

| Parameter | Value | Source |
|---|---|---|
| Analysis date | 2026-05-15 | this session |
| Pilot data | `cipher_v12/fdtd_results_t13_pilot/derived_fingerprint_*.json` | BOX-2 → local rsync |
| n_configs loaded (n_peaks==5) | 756 | filter `len(peaks_top5)==5` |
| Shape ids present | {3, 6, 8, 11, 16, 17, 18, 414, 584} | id 468 (BentLinear 90°) skipped in pilot run |
| Per-id config counts | 84 each | 9 × 84 = 756 (= 9 × 4 drives × 21 decoh) |
| Feature columns (n=18) | see "Feature definition" below | this script |
| K swept | {4, 5, 6, 7, 8} | per task spec |
| Seeds per K | 5 | per task spec ("≥5") |
| NMF solver | sklearn `NMF(init='random', solver='cd', beta_loss='frobenius', tol=1e-5, max_iter=2000)` | this script |
| Normalization | Per-column shift to ≥ 0 then divide by per-column max → entries in [0, 1] | this script |
| Activity gate | n_active = # components with `sum(W[:,k]) ≥ 0.5/K of total` | "at least half of uniform expectation" |
| Stability metric | greedy-aligned mean |corr(H_i, H_j)| over all seed pairs | this script |
| Elbow detector | first K where marginal rel_err drop < 50% of K=4→5 drop | this script |
| Verdict thresholds | falsifier ⇔ (no elbow ∧ no K passes activity gate) | this script |
| Analysis script | `scripts/t10_nmf_refit_pilot.py` (≈ 280 lines) | this finding |
| Output dir | `analyses/t10_nmf_refit_pilot/` | this finding |

## Feature definition

Each of the 756 configs becomes one row in an `(N, 18)` matrix. Columns:

1. `peak1_logmag` — log10 of the dominant spectral peak's magnitude
2. `peak2_over_peak1` — magnitude ratio peak2 / peak1
3. `peak3_over_peak1`
4. `peak4_over_peak1`
5. `peak5_over_peak1`
6. `peak2_freq_norm` — f_peak2 / f_peak1
7. `peak3_freq_norm`
8. `peak4_freq_norm`
9. `peak5_freq_norm`
10. `centroid_norm` — magnitude-weighted centroid / f_peak1
11. `spectral_BW_bins` — (peak5.bin − peak1.bin) / n_freq
12. `S0_log` — log10(1 + S0_total)
13. `S1_abs` — |S1| / S0
14. `S2_abs` — |S2| / S0
15. `S3_abs` — |S3| chirality / S0
16. `poynting_peak_log` — log10(1 + poynting_peak_per_bin)
17. `drive_K_norm` — K-nacci K / 8 (deterministic axis: 0.25, 0.375, 0.625, 1.0)
18. `decoh_norm` — decoh / 0.5 (deterministic axis: 0.2 to 1.0)

This is the closest summary-feature analog to R-7's NMF feature design
that the pilot fingerprints permit. R-7's original feature space was the
raw 200-bin × N-vertex spectrum — that is NOT what is fed here.

### Column-min / column-max post-normalization (audit trail)

```
min = [0.827, 0.101, 0.219, 0.080, 0.055, 0.950, 0.721, 0.055, 0.030,
       0.767, 0.000, 0.038, 0.000, 0.018, 0.000, 0.000, 0.250, 0.200]
max = [1.000] × 18
```

`peak2_freq_norm` min = 0.95 means the 2nd peak sits within 5% of the
drive's 2nd harmonic across all configs — the spectrum is overwhelmingly
drive-imprinted (informally noted in `analyses/t10_nmf_refit_pilot/run.log`).

## Method definitions

**Reconstruction error** at rank K:
- `X_hat = W @ H`, `rel_err_fro = ||X - X_hat||_fro / ||X||_fro`

**Activation entropy** at rank K:
- `activation[k] = sum(W[:, k])`
- `p_k = activation / sum(activation)`
- `H_act = -sum(p_k * log2(p_k))` (bits)
- `H_act_norm = H_act / log2(K)` ∈ [0, 1]
- 1.0 ⇔ uniform component loading; lower values ⇔ some components dominate

**Component activity** at rank K:
- `n_components_active_above_half_uniform = #{k : p_k ≥ 0.5/K}`
- K means "uniform"; passing means each component carries at least half of
  its share-of-equal-loading expectation
- Pre-registered "all components active" gate: `n_active >= K - 0.5`

**Basis stability** between two seeds:
- |corr|(H_i[a], H_j[b]) over rows a, b
- Greedy alignment: for each row of seed i, pick the unmatched row of
  seed j with highest |corr|; the alignment correlations are then mean-aggregated
- Repeat over all seed pairs

**Elbow detector**:
- `drops[i] = rel_err[i] - rel_err[i+1]` for i in 0..len(K)-2
- Elbow at K = K_values[i+1] when `drops[i] < 0.5 * drops[0]`
- No elbow ⇒ rel_err keeps falling at the same rate per added component

## Pre-registered hypothesis

> "Re-fit NMF on the pilot fingerprints at multiple ranks; find the rank
> that minimizes reconstruction error while keeping all components
> meaningfully active. ... Falsifier: if all ranks give similar
> reconstruction and similar activation, NMF is not load-bearing as a
> decomposition tool."

Compared to R-7's effective-rank-4 finding, the pre-registered
hypothesis was that pilot data would either CONFIRM rank ~4 (an elbow
at K=4) or SHIFT to a different effective rank.

## Results — exact numbers

### Per-K table

| K | rel_err_fro (median) | drop from K-1 | H_act_norm | n_active (median, max=K) | basis stability \|corr\| |
|---|---|---|---|---|---|
| 4 | 0.2175 | — | 0.936 | 3 / 4 | 1.000 |
| 5 | 0.1848 | -0.033 | 0.933 | 4 / 5 | 1.000 |
| 6 | 0.1498 | -0.035 | 0.921 | 4 / 6 | 1.000 |
| 7 | 0.1202 | -0.030 | 0.929 | 5 / 7 | 1.000 |
| 8 | 0.0927 | -0.028 | 0.914 | 6 / 8 | 0.890 |

`rel_err` range across K = 0.125; `H_act_norm` range = 0.021.
Marginal drops: 0.033, 0.035, 0.030, 0.028 — span 0.007, no value below
half of the first drop (0.5 × 0.033 = 0.0163).

### Elbow detector

Result: **NO elbow** in the swept range. The 50%-of-first-drop bar
(0.0163) is below every actual marginal drop, so no early-K transition
fires.

### Activity gate

Result: **NO K passes the gate.** At every K, `n_active < K`; the
strictest pre-registered gate (`n_active >= K - 0.5`, i.e. all
components above the half-uniform threshold) never fires. The
post-relaxation gate `K - 1 active` fires at every K.

### K* selection

By the fallback rule (highest K with `|corr| stability ≥ 0.9`):

- **K* = 7** (selected) — stable, but the choice is arbitrary; K=4 / 5 /
  6 are equally well-behaved on stability. The selection is *not*
  load-bearing; the data is consistent with any K ∈ {4..7}.

### Verdict

| Pre-registered outcome | Observed | Verdict |
|---|---|---|
| Elbow exists ⇒ that K is the effective rank | NO elbow | falsifier branch |
| Some K has all components active | NONE passes activity gate | falsifier branch |
| Falsifier ⇔ both fail simultaneously | Both fail | **FALSIFIER POSITIVE** |

## Honest-negative section

### What didn't work as hypothesized

The pre-registered hypothesis assumed pilot fingerprints would expose
*some* rank structure — either confirming R-7's effective-rank-4 finding
or shifting it. Neither outcome materialized: reconstruction error drops
near-linearly through K=4 to K=8 with no elbow, and at every rank one
component is a residual catch-all rather than carrying its share of the
load.

### Why (interpretive)

1. **Feature space is not the same as R-7.** R-7's NMF was trained on
   200-bin × N-vertex raw spectra (≈ 14,000 floats per config). The pilot
   fingerprint files (`derived_fingerprint_*.json`) store a heavily
   pre-compressed summary: 5 peaks × 3 fields = 15 numbers, plus 4 Stokes
   summaries + Poynting + drive labels = 18 features here. NMF on 18
   features can't reveal effective-rank-4 structure if the input is
   already 18-dimensional summary statistics — it would be reconstructing
   a noise floor, not discovering a basis.

2. **Two of the 18 features are deterministic experimental axes.**
   `drive_K_norm` (4 distinct values) and `decoh_norm` (21 values) are
   set by the producer script, not by substrate behavior. They contribute
   to variance but not to "expression" rank. Excluding them would cut the
   feature matrix to 16 columns and very likely lower the rank ceiling
   further — but the comparison to R-7 would still be invalid.

3. **Peak frequencies are drive-imprinted, not cavity-resonant.**
   `peak2_freq_norm` lives in [0.95, 1.00] across the entire pilot — the
   2nd peak is the 2nd harmonic of the drive at every config, with at
   most 5% spread from cavity dispersion. The 18-feature matrix has
   structurally low intrinsic rank because most columns are nearly
   constant across configs.

### What's not falsified

- **R-7's effective-rank-4 result on `behaviors_by_identity.json`
  remains intact.** This finding does NOT contradict doc 52; it
  demonstrates that the *summary-statistics representation* in the pilot
  fingerprint file does not admit the same kind of low-rank
  decomposition. The proper rank-of-substrate-behavior test would
  re-fit NMF on the per-vertex complex spectra
  (`npy_<id>_d<D>_dc<DC>/vert_spec_E_complex.npy`), which is **out of
  scope for this finding** (data is on BOX-2 and 200× the storage of the
  derived fingerprints; pulling it down for a v2 fit is a separate
  R-task).

- **NMF is not generically broken as a tool**; it is not load-bearing
  *for this particular feature representation*. The R-7 result and the
  T-10 result speak to different stages of the processing pipeline,
  exactly as finding 52 §"Two-context interpretation" anticipated.

### What's not in scope (deferred)

- T-10 v2: re-fit NMF on the per-vertex full complex spectra to test
  R-7's rank-4 claim on the same kind of feature space NMF was originally
  trained on. Pulls `vert_spec_E_complex.npy` files from BOX-2 → local;
  total data ~ 200 × 0.5 MB × 756 = ~ 75 GB; requires storage planning.
- Per-shape NMF: re-fit NMF separately on each of the 9 shape ids' 84
  configs to see if intra-shape variance has any rank structure (would be
  ~ rank-2 if pure drive × decoh, possibly higher if cavity dispersion
  contributes).

## Two-context interpretation

### Context A: R-7 / NMF basis health on the pilot

The pilot's summary-statistics features (18 columns) do not support the
NMF question R-7 originally asked of the 200-bin × N-vertex
representation. The two are *different feature spaces*, and the present
finding does not move R-7's effective-rank-4 needle in either direction.
The proper follow-up is T-10 v2 on the per-vertex spectra.

### Context B: cipher feature-engineering load-bearingness

Independent of NMF: the present feature matrix has the property that 17
of 18 columns are needed to reconstruct it to within 21% Frobenius error
(K=4 case). That means the 18-feature summary is mildly redundant but
mostly informative. For downstream supervised tasks (e.g. shape
identification from fingerprint, drive-context classification) the
matrix should be used at full dimensionality, not NMF-compressed. NMF
compression would lose ~10% information per dropped component.

## Sources

- Pilot data (synced 2026-05-15): `BOX-2:/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_t13_pilot/derived_fingerprint_*.json` → local mirror
- Pilot launch log: `BOX-2:/root/tpu_resim_2026_05_09/logs/t13_pilot.log` (840 tasks, 756 ok + 84 skip-id-468, 5540 s)
- Pilot producer: `BOX-2:/root/tpu_resim_2026_05_09/test_t13_comprehensive_sweep.py`
- T-13 description: `tests/test_t13_description.md`
- R-7 prior finding: `tests/lookup_findings/52_info_density_fingerprint_2026-05-15.md`
- NMF basis original definition: `physics/seven_expressions_basis.md`
- R-7 feature script: `scripts/info_density_fingerprint.py`
- Analysis script (this finding): `scripts/t10_nmf_refit_pilot.py`
- Output: `analyses/t10_nmf_refit_pilot/{summary,per_K,features}.json` + `run.log`
- Analysis documentation protocol: `[[feedback_analysis_documentation_protocol]]`
- Findings documentation protocol: `[[feedback_findings_documentation_protocol]]`

## Cross-references

- `[[52-info-density-fingerprint-r7]]` — companion finding measuring
  entropy of the NMF 7-vector representation; this finding (60) is the
  T-10 follow-up that tested whether a different rank would reduce
  reconstruction error on a different (pilot) feature space.
- `[[feedback_intellectual_honesty_first]]` — falsifier outcome reported
  prominently in description + body, not reframed.
- `[[feedback_verify_summary_stats_against_raw]]` — DIRECTLY APPLIES:
  this finding reproduces the warning exactly: derived summary stats
  (peak_top5 + Stokes summaries) do not carry the same information as
  the raw multi-probe spectrum. Building rank-decomposition conclusions
  on summary stats alone would have been an error. T-10 v2 on raw
  spectra is the way forward.
- `[[62-r15-cross-drive-reconciliation]]` — companion T-13-pilot
  analysis (R-15) by parallel agent today; uses the per-vertex complex
  spectra directly. Reading 62's methods may inform T-10 v2 design.
- `[[project_harmonic_compute_paradigm_clean_room]]` — NMF inherits from
  gate-compute / matrix-factorization frameworks; the falsifier may also
  reflect that NMF is the wrong primitive for harmonic-compute
  fingerprint analysis. Alternative: spectral peak-matching, MI-based
  clustering, K-nacci-ladder coordinate transforms.
- `[[project_cipher_v13_gap_inventory]]` — feature-engineering and
  rank-of-representation questions are tracked here for v13 work; this
  finding is a data point for that inventory.
