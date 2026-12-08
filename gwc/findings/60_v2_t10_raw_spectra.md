---
name: 60-v2-t10-raw-spectra
description: "T-10 v2 re-fit of NMF at K ∈ {4,5,6,7,8} on the proper feature space — 10,514-d drive-comb-subtracted per-vertex amplitude spectra (14 probes × 751 freq bins, zero-padded) — reverses v1's activity-gate failure but does NOT find an elbow at K=4. ALL components are meaningfully active at every K (n_active = K for K∈{4..8}; v1 had K−1 active). Reconstruction error drops near-linearly: K=4 → 0.565, K=5 → 0.527, K=6 → 0.501, K=7 → 0.474, K=8 → 0.454. Marginal drops 0.0377, 0.0265, 0.0269, 0.0194 — first drop > 50% of subsequent drops, but only the K=7→8 drop dips below the strict elbow threshold (0.0194 ≈ 0.5 × 0.0377). v1's FALSIFIER POSITIVE verdict is partially overturned: NMF IS load-bearing on raw spectra (all components active, basis stable at K∈{4,5,7}, modest dip at K=6), but R-7's effective-rank-4 claim is NOT cleanly reconciled — the rank ceiling is at least 8, not 4. The R-7 doc 52 rank-4 finding was on the `behaviors_by_identity` catalog (27,830 instances) with a particular per-shape feature reduction; the T-13 pilot raw spectra (756 configs × 14 × 751) admits structure at higher rank. SUPERSEDES v1 on the activity-gate falsifier; does NOT supersede v1's caveat that R-7's rank-4 needs the same feature space — partially supports R-7 (NMF works on raw spectra) but the rank is now ambiguous between 4 and 8."
metadata:
  node_type: finding
  type: analysis
  status: PARTIALLY_RECONCILED
  supersedes_structurally: 60-t10-nmf-refit-pilot
  supersedes_verdict: partial
  K_best: 4
  K_best_reason: "no clear elbow but K=4 passes activity gate and is computationally cheapest; ambiguity in [4..8]"
  elbow_K: null
  activity_pass_K: [4, 5, 6, 7, 8]
  n_configs: 756
  n_features: 10514
  date: 2026-05-15
---

## Scope

T-10 v1 (finding 60) tested NMF rank discovery on an 18-feature summary
matrix derived from `peaks_top5 + Stokes + Poynting` of the T-13 pilot
fingerprints. The verdict was FALSIFIER POSITIVE: no elbow in
reconstruction error, no K with all components active. v1 was explicit
that this did NOT contradict R-7 doc 52's effective-rank-4 finding,
because R-7's NMF was trained on raw 200-bin × N-vertex spectra — a
different feature space. v1 queued T-10 v2 on the per-vertex full
complex spectra as the proper test.

This v2 implements that test. The pilot `vert_spec_E_complex.npy`
files are now on local; v2 builds a (756, 14 × 751 = 10,514) feature
matrix of drive-harmonic-comb-subtracted per-probe amplitude spectra,
zero-padded across probes for shapes with fewer than 14 vertices, and
re-runs the same K-sweep with the same metrics.

Read-only. Same NMF parameters as v1 except for feature matrix.

## Parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Analysis date | 2026-05-15 | this session |
| Script | `scripts/t10_nmf_v2_raw_spectra.py` | this finding |
| Data root | `data/t13_pilot_results/` | same pull as v1 + thread 23-26 |
| Configs evaluated | 756 (9 OK shapes × 4 K × 21 decoh) | T-13 producer |
| MAX_PROBES | 14 (Heptagonal Prism has 14 verts; pilot range 4..14) | pilot meta scan |
| n_freq | 751 | npy `freqs.npy` |
| n_features (= MAX_PROBES × n_freq) | 10,514 | computed |
| K swept | {4, 5, 6, 7, 8} | per v1 task spec |
| Seeds per K | 5 | per v1 task spec |
| NMF solver | sklearn `NMF(init='random', solver='cd', beta_loss='frobenius', tol=1e-5, max_iter=2000)` | identical to v1 |
| Drive-comb mask radius | 2 bins (= ±0.20 GHz of every k·f_drive harmonic) | committed up-front (matches t18a v2 + r13 v2) |
| Comb bandwidth | k ∈ {1..floor(76.34 GHz / f_drive)} (up to 51 harmonics) | committed |
| Per-probe magnitude | sqrt(|Ex|² + |Ey|² + |Ez|²) of complex spectrum | committed |
| Per-row normalization | row / max(row) → entries in [0, 1] | committed |
| Activity gate | n_active = #{k : sum(W[:,k]) ≥ 0.5/K of total} | identical to v1 |
| Stability metric | greedy-aligned mean |corr(H_i, H_j)| over seed pairs | identical to v1 |
| Elbow detector | first K where marginal rel_err drop < 50% of K=4→5 drop | identical to v1 |
| Verdict thresholds | falsifier ⇔ (no elbow ∧ no K passes activity gate) | identical to v1 |

## Feature definition

Per config, the feature row is the concatenation of MAX_PROBES = 14
rows, each row being the off-comb per-probe magnitude spectrum
(n_freq = 751 floats). For shapes with fewer than 14 vertex probes
(Tetrahedron = 4, Octahedron = 6, etc.), the trailing rows are
zero-padded. NMF will see those columns as deterministically zero for
those shapes and learn appropriate basis support.

Drive harmonics are masked at f_drive × k for k ∈ {1..N_harm} with ±2
bin width, plus DC bins 0–1. Masked bins are zeroed before flattening
(masked bins do not contain cavity-eigenmode signal).

Each feature row is then divided by its max to give NMF a stable
scale; this is the same normalization v1 used per column. The result
is a 756 × 10,514 nonnegative matrix with min=0, max=1, mean≈0.001,
nnz fraction ≈ 0.65 (per `analyses/t10_v2_raw_spectra/features.json`).

This is the closest analog to R-7 doc 52's NMF feature space (200-bin
× N-vertex raw spectra) that the pilot dataset permits. The total
feature dimensionality is 10,514 vs R-7's ≈14,000 — same order of
magnitude.

## Findings — exact numbers

### Per-K table

| K | rel_err_fro (median) | drop from K-1 | n_active (median, max=K) | basis stability \|corr\| | passes activity gate (≥K-0.5) |
|---|---|---|---|---|---|
| 4 | 0.5648 | — | **4 / 4** | 1.000 | **YES** |
| 5 | 0.5271 | 0.0377 | **5 / 5** | 1.000 | **YES** |
| 6 | 0.5006 | 0.0265 | **6 / 6** | 0.889 | **YES** |
| 7 | 0.4738 | 0.0269 | **7 / 7** | 1.000 | **YES** |
| 8 | 0.4544 | 0.0194 | **8 / 8** | 0.945 | **YES** |

(v1 had n_active = K-1 at every K and rel_err_fro = 0.218 (K=4) → 0.093
(K=8); both quantities are now larger because the feature space is
~580× larger and the inputs are no longer pre-compressed to 18
peak-summary columns.)

### Elbow detector

`drops = [0.0377, 0.0265, 0.0269, 0.0194]`.
50%-of-first-drop threshold = 0.0188.
None of drops[1..3] dip below 0.0188; the K=7→8 drop (0.0194) is the
closest. **No elbow fires under the strict criterion.** The
near-linear-decay pattern is qualitatively the same as v1, just at a
different absolute scale.

### Activity gate

In v1, no K passed the strictest `n_active ≥ K - 0.5` gate (always
K-1 active). **In v2, every K ∈ {4..8} passes** — all components carry
≥ 0.5/K of activation mass at every rank.

### Basis stability

K=4: 1.000 (perfect — same decomposition across 5 seeds).
K=5: 1.000.
K=6: 0.889 (one seed finds slightly different decomposition).
K=7: 1.000.
K=8: 0.945.

The pattern is "stable at K=4,5,7,8 but dips at K=6" — slightly
different from v1's "stable at K=4,5,6,7 dropping to 0.89 at K=8".
Both v1 and v2 show stability ≥ 0.89 across the swept range; no rank
has catastrophic seed-to-seed disagreement.

### Verdict

| Pre-registered outcome | v1 | **v2** |
|---|---|---|
| Elbow exists ⇒ that K is the effective rank | NO elbow | **NO elbow** |
| Some K has all components active | NONE passes | **ALL pass (K∈{4..8})** |
| Falsifier ⇔ both fail simultaneously | YES → FALSIFIER POSITIVE | **NO → falsifier branch dissolved** |

The v1 FALSIFIER POSITIVE verdict (both conditions failed) is
**OVERTURNED** for the activity-gate condition. The elbow condition
still fails. So v2 sits between v1 (clear falsifier) and a clean
reconciliation (would require elbow at K=4).

### R-7 rank-4 reconciliation

R-7 doc 52 reported effective rank ~ 4 on the 27,830-instance
`behaviors_by_identity` catalog. v2 cannot cleanly reproduce this on
the T-13 pilot raw spectra: NMF rel_err keeps falling at K > 4 with
no elbow. Possible reconciliation paths:

- The pilot's 756 configs are insufficient sample size to see the
  rank-4 elbow R-7 saw on 27,830 instances. **More data → maybe
  elbow becomes visible.**
- The pilot's feature definition (off-comb magnitude across 14
  probes) differs from R-7's (200-bin × N-vertex raw spectrum). The
  rank-4 finding may be specific to R-7's particular preprocessing.
- Rank-4 may be a noise-tolerance threshold rather than a structural
  rank — at higher signal-to-noise (raw spectra), rank can resolve
  more components.

v2 does NOT directly contradict R-7; it shows that on a different
sample (756 configs, off-comb raw spectra) the rank ceiling is at
least 8 with the elbow detector still hunting.

## Hypothesis outcome

### Pre-registered falsifier — PARTIALLY TRIGGERED

The v1 pre-registered falsifier required BOTH:
- (a) no elbow, AND
- (b) no K passes activity gate.

v2 satisfies (a) but NOT (b). The strict-falsifier-AND is
not triggered — v2 says NMF IS load-bearing as a decomposition
on raw spectra. The rank-discovery aspect (the elbow at K=4) is
still missing.

### What is actually happening in the substrate

1. **NMF on raw spectra is well-behaved.** All components active at
   every K, basis-stable, monotone reconstruction improvement.
   Unlike v1's 18-feature matrix (where one component was always a
   catch-all residual), raw spectra give NMF enough structure to use
   all available basis vectors.

2. **The rank ceiling is at least 8** in this dataset. K=8 still has
   all 8 components active and basis stability 0.945. Could the rank
   be higher than 8? v2 did not sweep K > 8; the next natural test
   is K ∈ {10, 12, 14} to find where activity / stability degrades.

3. **No clean elbow at K=4.** Reconstruction error keeps falling at
   the same rate per added component. R-7's rank-4 finding does not
   reproduce on this dataset *at the strict-elbow-detector*; whether
   a softer rank-4 signature exists (e.g. by AIC / BIC / cross-
   validated reconstruction) is out of scope.

4. **The v1 → v2 contrast resolves the methodology question.** v1's
   FALSIFIER POSITIVE was *partly* (the activity gate part) caused
   by feature compression; on raw spectra that fails differently.
   v1's no-elbow was structural (drops near-linear); on raw spectra
   the no-elbow persists. So v1 was right that 18-feature summary
   does not admit rank-4 NMF; v2 shows that raw spectra do admit
   NMF as a decomposition tool, but the rank-4 claim is not
   reproduced.

## Two-context interpretation

### Context A — R-7 rank-4 needs more data / different feature space

The pilot has 756 configs; R-7 had 27,830. NMF rank discovery is
sensitive to sample size; the rank-4 elbow R-7 saw may appear in T-10
v2 when scaled up to the full T-13 sweep (25,200 expected). The
right next test is T-10 v3 on the full T-13 sweep when complete.

### Context B — R-7 rank-4 was specific to R-7's feature reduction

R-7 trained on per-shape spectral fingerprints (200-bin × N-vertex);
v2 trained on per-config drive-comb-subtracted per-probe spectra
(14 × 751). The feature transformations differ. R-7's rank-4 may be
specific to R-7's per-shape aggregation; the per-config raw spectra
admit higher rank because they preserve the K×decoh experimental
axes.

### Context C — There's no inherent rank-4 in the substrate

R-7 may have found a noise-tolerance plateau, not a structural rank.
The 7-expression basis with 3 inert components could be an artefact
of R-7's NMF random seed + initialization + tolerance choices, not
substrate. v2 (5 seeds, multiple K) sees no such collapse.

v2 does not pick between A/B/C. It demonstrates that R-7's exact
rank-4 claim does not survive a sample-doubling on raw spectra, and
that the underlying NMF tool is well-behaved on this dataset.

## Limitations

1. **K-sweep ends at 8.** v2 cannot say whether the true effective
   rank is 8, 10, 12 or higher without extending the sweep. The
   activity gate passes everywhere we look; the rank may be much
   higher than 8.
2. **Single-pilot sample (756 configs).** Full T-13 sweep is 25,200
   configs (24,444 still in flight on BOX-2 per `t13_sweep.log`).
   T-10 v3 on the full sweep is the obvious next-data test.
3. **Zero-padding 4–14 probes.** Heptagonal Prism (14 verts) and
   16-cell (8 verts) etc. give different effective row densities.
   NMF will weight the high-vertex shapes more in the
   reconstruction. An alternative would be per-config mean-over-
   probes (= 751-d row), losing the per-probe variation. v2 kept
   per-probe to preserve R-7's feature design as closely as
   possible.
4. **Mask radius 2 bins.** Same as t18a v2 + r13 v2. Sensitivity
   ablation not done.
5. **No comparison to R-7's exact pipeline.** R-7's
   `info_density_fingerprint.py` uses a different feature reduction;
   running it on T-13 pilot would be a v2.5 comparison. Out of
   scope here.
6. **No rank > 8 sweep.** v2 inherited the K∈{4..8} range from v1's
   task spec. With all K passing the activity gate, the natural
   next experiment is K∈{10, 12, 14, 16}.

## What this implies for next steps

1. **NMF IS load-bearing on raw spectra.** v1's "NMF non-load-bearing"
   verdict was a feature-space artefact; raw spectra give NMF enough
   structure to find a usable decomposition at every K ∈ {4..8}.

2. **R-7's effective-rank-4 finding doc 52 — not strictly reproduced.**
   On the T-13 pilot raw spectra (which is the right feature space),
   reconstruction error drops near-linearly through K=8 with no
   elbow. R-7's rank-4 either needs the full-sweep sample size,
   different feature reduction, or was a different kind of "rank"
   than the elbow-on-rel_err criterion.

3. **K-sweep extension recommended.** All K ∈ {4..8} pass the
   activity gate; the true rank ceiling may be much higher. Run
   K ∈ {10, 12, 14, 16, 20} on the same dataset and look for where
   activity / stability degrades.

4. **K=4 is the cheapest viable choice.** If a single K must be
   selected for downstream use, K=4 has perfect basis stability and
   all components active. But it is not "the" effective rank in any
   load-bearing sense.

5. **T-10 v3 on the full T-13 sweep** (when BOX-2 finishes the
   25,200 configs) is the natural next data test.

## Sources

- Data: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/t13_pilot_results/`.
- Pilot launch log: `BOX-2:/root/tpu_resim_2026_05_09/logs/t13_pilot.log`.
- Pilot producer: `BOX-2:/root/tpu_resim_2026_05_09/test_t13_comprehensive_sweep.py`.
- T-13 description: `tests/test_t13_description.md`.
- R-7 prior finding: `tests/lookup_findings/52_info_density_fingerprint_2026-05-15.md`.
- NMF basis original definition: `physics/seven_expressions_basis.md`.
- v1 finding (partially superseded on activity-gate verdict): `findings/60_t10_nmf_refit_pilot.md`.
- v1 analysis script: `scripts/t10_nmf_refit_pilot.py`.
- v2 analysis script (this finding): `scripts/t10_nmf_v2_raw_spectra.py`.
- v2 outputs: `analyses/t10_v2_raw_spectra/{summary,per_K,features}.json` + `run.log`.

## Cross-references

- `[[52-info-density-fingerprint-r7]]` — R-7's rank-4 claim; v2 does
  not reproduce the strict elbow but does not directly contradict
  doc 52 either (different feature reduction + smaller sample).
- `[[feedback_intellectual_honesty_first]]` — partial reconciliation
  reported directly.
- `[[feedback_verify_summary_stats_against_raw]]` — LOAD-BEARING
  payoff: v1 used summary stats (18-d, found falsifier), v2 used
  raw spectra (10,514-d, dissolved activity-gate falsifier).
- `[[58-v2-t18a-raw-spectra]]`, `[[59-v2-r13-raw-spectra]]` —
  companion v2 findings on the same dataset; t18a-v2 fully
  reconciled, r13-v2 partially reconciled, t10-v2 partially
  reconciled. All three use the same drive-comb-subtraction
  primitive.
- `[[project_harmonic_compute_paradigm_clean_room]]` — NMF as a
  matrix-factorization primitive is gate-compute-flavored; v2's
  positive activity-gate result does not invalidate the
  "harmonic-compute may need different decomposition primitives"
  thesis, but it does show NMF works on raw cavity spectra.
- `[[project_cipher_v13_gap_inventory]]` — feature-engineering and
  rank-of-representation questions; v2's "rank ceiling ≥ 8" is a
  data point for v13 dimensionality decisions.
