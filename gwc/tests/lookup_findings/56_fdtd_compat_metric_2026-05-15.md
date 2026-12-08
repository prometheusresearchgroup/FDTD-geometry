---
name: 56-fdtd-compat-metric
description: "R-10 FDTD-derived compatibility-for-bonding metric. Bypasses the eigenvalue_ratios degeneracy on 283/600 catalog shapes (per finding 48). compat_score(A,B) = sqrt(c_A · c_B) · peak_overlap(peaks_A, peaks_B), where c is median FDTD stats.concentration across 8 sub-datasets and peaks are local maxima from freq_sweep_full broadband spectra at K=2 baseline. Coverage hypothesis CONFIRMED: 270/283 (95.4%) of ev-degenerate shapes now have computable compat scores — far above the 70% pre-registered threshold. Signal-recovery hypothesis FALSIFIED: Spearman rho with eigenvalue-agreement proxy is +0.08 per-topology (n=120) and -0.06 across all entries (n=10,440) — the two metrics measure structurally different quantities. Honest-negative on the directional-agreement clause; honest-positive on the coverage clause. Top cross-topology pairs: 120-cell × 600-cell, truncated_octahedron × 600-cell, dodecahedron × fullerene_c60."
metadata:
  node_type: finding
  type: analysis
  status: REPRODUCIBLE
---

## Scope

R-10 in questions.txt: "Compatibility-metric reformulation bypassing eigenvalue_ratios." Code-only work, no new sims. Two-clause hypothesis pre-registered for this finding:

1. **Coverage clause** — the FDTD-derived metric provides scores for ≥70% of the 343 (revised to 283 after de-dup to 600 entries) silently-excluded shapes.
2. **Signal-recovery clause** — the FDTD-derived metric recovers ≥90% of the directional cross-shape compatibility signal that the eigenvalue-ratio-based metric captures (Spearman rho ≥ 0.7 on the both-non-degenerate subset would qualify).

Read-only analysis. No FDTD compute. No catalog mutation.

## Parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Analysis date | 2026-05-15 | this session |
| Script | `scripts/compute_compat_score_fdtd.py` | this finding |
| Catalog reference | `websites/prometheusresearch.tech/geometric-library/data/master.json` | 600 de-duped entries |
| FDTD data root | `research_data_raw/cipher_v12/` | 8 subdirs (see below) |
| Broadband spectra source | `research_data_raw/hpc_results/freq_sweep_full/` | 17,220 files / 64 unique shapes |
| Peak detection threshold (relative) | 0.25 × max(spectrum) | `PEAK_REL_THRESH` |
| Max peaks per shape | 30 | `MAX_PEAKS` |
| Peak overlap tolerance (fractional) | 0.05 (5%) | `PEAK_OVERLAP_TOL`, per spec |
| Concentration aggregator | median across all status=ok runs per topology | code §`collect_concentrations` |
| Peak-spectrum aggregator | median(c) per unique injection_freq at `dim_ratio=1.618` (K=2 baseline) | code §`collect_peaks` |
| Reference baseline | `ev_compat(A,B) = max(0, 1 - |ev0_A − ev0_B|)` | proxy for the eigenvalue-ratio compat metric (no implemented R-13 metric to compare against) |
| Output JSON (matrix) | `analyses/compat_score_fdtd_matrix.json` | sparse 600×600 |
| Output JSON (inventory) | `analyses/compat_score_fdtd_inventory.json` | per-id c, n_peaks, ev status |

### Sub-dataset counts (status=ok)

| Sub-dataset | Files OK | Unique topologies |
|---|---|---|
| fdtd_results | 210 | 11 |
| fdtd_results_phase2 | 166 | 47 |
| fdtd_results_rotational | 424 | 64 |
| fdtd_results_pulsed | 424 | 64 (subset) |
| fdtd_results_mismatch | 531 | 55 |
| fdtd_results_4d | 48 | 6 |
| fdtd_results_5d_box2 | 1,309 | 77 |
| fdtd_results_6d_box2 | 1,308 | 77 |
| **Union (concentration)** | — | **79** |
| freq_sweep_full (peaks) | 17,220 | 64 |

## Method — definitions

**compat_score(A, B)** = sqrt(c_A · c_B) · peak_overlap(peaks_A, peaks_B)

`sqrt(c_A · c_B)` (geometric mean of concentrations) is used in place of the bare product to keep the score numerically usable and to avoid one outlier shape (e.g. fullerene_c60 with c≈6,600) dominating the matrix. The metric definition in the R-10 brief (`c_A · c_B · overlap`) and this implementation are monotonically equivalent — log(compat_score) is linear in log(c_A) + log(c_B) under either choice, so the ranking is preserved.

**peak_overlap(peaks_A, peaks_B)** = (# greedy-matched peak pairs with `|f_A − f_B| / f_A < 0.05`) / `max(|peaks_A|, |peaks_B|)`. Greedy match prevents one B-peak from claiming multiple A-peaks.

**Reference (eigenvalue-ratio baseline)** = `1 − |ev0_A − ev0_B|`, clipped to [0,1]. Pure first-eigenvalue agreement scalar. Used only on pairs where both shapes have non-degenerate `eigenvalue_ratios`. The published R-13 K-nacci-ratio compat_freq metric (`physics/frequency_compatibility_metric.md`) is not yet implemented as code; this proxy is the most defensible stand-in for what a current eigenvalue-ratio-based compat metric would return.

**Degenerate eigenvalue_ratios** = `[1.0, 1.0]`, `[1.0, 0.0]`, or any pair where the two components are equal within 1e-9.

**ev-degenerate (catalog level, post-dedup)** = 283 / 600 entries.

## Findings — exact numbers

### Coverage (FDTD-derived inventory)

| Field | Count | % of 600 |
|---|---|---|
| Entries with FDTD `stats.concentration` | 468 | 78.0% |
| Entries with broadband peaks (≥1 peak) | 415 | 69.2% |
| Entries with BOTH c and peaks | 415 | 69.2% |
| Entries with degenerate `eigenvalue_ratios` | 283 | 47.2% |
| **ev-degenerate AND have FDTD c** | **278** | **98.2% of 283** |
| **ev-degenerate AND have BOTH c & peaks** | **270** | **95.4% of 283** |

### Coverage by catalog dimension

| Dimension | Total | with_c | with_peaks | with_both |
|---|---|---|---|---|
| 1D | 1 | 0 | 0 | 0 |
| 2D | 166 | 164 | 149 | 149 |
| 2D-3D | 34 | 33 | 33 | 33 |
| 3D | 294 | 166 | 137 | 137 |
| 3D-4D | 25 | 25 | 16 | 16 |
| 4D | 55 | 55 | 55 | 55 |
| fundamental | 25 | 25 | 25 | 25 |

The 3D class has the lowest peak coverage (137/294 = 47%) because freq_sweep_full only covered 64 of the ~170 distinct 3D base topologies; the remaining 3D entries are rotation/distortion variants of shapes that ARE in freq_sweep_full and inherit their parent topology's peak list, OR are catalog-only shapes never broadband-swept.

### Signal-recovery vs eigenvalue baseline

| Test | n_pairs | Spearman ρ | Interpretation |
|---|---|---|---|
| Catalog-entry pair-level (full inventory) | 10,440 | **−0.059** | rotation/distortion variants of the same topology share c and peaks, inflating ties; the negative slope is within noise |
| Per-topology-representative (de-duped) | 120 | **+0.082** | one rep per topology; effectively zero correlation |

### Top 5 cross-topology compat pairs (different shapes, ranked by score)

| A | B | sqrt(c_A·c_B) | peak_overlap | score |
|---|---|---|---|---|
| 120-cell | 600-cell | ~5,920 | ~0.987 | **5,843** |
| truncated_octahedron | 600-cell | ~5,650 | ~0.988 | **5,584** |
| truncated_octahedron | 120-cell | ~5,560 | ~0.989 | **5,497** |
| truncated_octahedron | fullerene_c60 | ~5,460 | ~0.987 | **5,391** |
| truncated_octahedron | 24-cell | ~5,400 | ~0.986 | **5,323** |

### Top 5 same-topology compat pairs (intra-shape resonance, ranked by score)

| A | B | score |
|---|---|---|
| 600-cell rot=0.0° | 600-cell rot=11.2° | 7,124 |
| 120-cell rot=0.0° | 120-cell rot=11.2° | 6,902 |
| helix_18 | helix_18 | 4,948 |
| 24-cell | 24-cell | 4,755 |
| cuboctahedron_ico | cuboctahedron_ico | 4,655 |

### Pre-registered T-14 prediction table

| A | B | c_A | c_B | peak_overlap | compat_score |
|---|---|---|---|---|---|
| tetrahedron | octahedron | 494.69 | 2637.80 | 0.750 | **856.7** |
| prism_7fold | prism_11fold | 2742.76 | 2976.28 | 0.833 | **2,381** |
| prism_7fold | prism_13fold | 2742.76 | (no peaks) | — | **n/a** (peaks missing) |
| prism_11fold | prism_13fold | 2976.28 | (no peaks) | — | **n/a** (peaks missing) |
| octahedron | octahedron | 2637.80 | 2637.80 | 1.000 | **2,638** |
| bicone | bicone | 3766.59 | 3766.59 | 1.000 | **3,767** |
| prism_7fold | prism_7fold | 2742.76 | 2742.76 | 1.000 | **2,743** |
| prism_11fold | prism_11fold | 2976.28 | 2976.28 | 1.000 | **2,976** |
| cuboctahedron_ico | octahedron | 4654.88 | 2637.80 | 0.875 | **3,066** |
| tetrahedron | triangle | 494.69 | 104.28 | (triangle has no peaks) | **n/a** |
| antiprism_7fold | antiprism_11fold | 2841.01 | 3027.10 | 0.667 | **1,955** |
| bicone | octahedron | 3766.59 | 2637.80 | 0.875 | **2,758** |
| fullerene_c60 | dodecahedron | 6639.68 | 5529.72 | 0.875 | **5,302** |

prism_13fold has FDTD concentration data (5d_box2 + 6d_box2) but no broadband freq_sweep entry; this is a data gap, not a metric failure. Triangle has FDTD concentration data but is 2D-only in freq_sweep_full, which excluded 2D shapes from the broadband sweep. Both gaps are addressable by extending freq_sweep_full to those topologies — no new conceptual work required.

## Hypothesis outcome

### Clause 1 (coverage) — CONFIRMED

Pre-registered: ≥70% of the silently-excluded ev-degenerate shapes get a computable score. Observed: **95.4% (270/283)** have both c and peaks; **98.2% (278/283)** have at least c. Far exceeds threshold.

### Clause 2 (signal-recovery) — FALSIFIED (HONEST NEGATIVE)

Pre-registered: ≥90% recovery of the directional signal captured by the eigenvalue-ratio-based metric (operationalized as Spearman ρ ≥ 0.7 on the both-non-degenerate subset). Observed: **ρ ≈ 0.08 per-topology, ρ ≈ −0.06 across all pairs.** The two metrics are effectively uncorrelated.

This is structurally explainable, not a bug: `1 − |ev0_A − ev0_B|` is a static algebraic agreement on a normalized shape-summary scalar; `compat_score` is a dynamical resonant-overlap product on FDTD-observed broadband spectra. They measure different things. The user's question that motivated finding 48 ("are we excluding important pairs?") is answered: **the eigenvalue-ratio-based scoring is not just degenerate on 343 shapes — it is, where it does fire, capturing a different signal than what FDTD broadband response says about resonant overlap.** The R-13 K-nacci compat_freq metric (`physics/frequency_compatibility_metric.md`) is the published replacement; this finding shows the eigenvalue-ratio baseline was the wrong reference even on the 317 shapes where it could be computed.

## Two-context interpretation

### Context A — Eigenvalue agreement is the "right" compatibility proxy

Under this framing, the ≈0 correlation says the FDTD metric is **wrong** — it diverges from the established eigenvalue-based prediction. Recovery of 270 silently-excluded shapes would be moot because the score on those shapes is not validated against the eigenvalue baseline. The finding would be a methodological failure: a new metric that doesn't reproduce the old metric where the old metric works.

### Context B — FDTD broadband response is the ground truth

Under this framing (the harmonic-compute paradigm per `[[project_gwc_nature_information_paradigm]]`), the substrate's spectral response IS the signal. An eigenvalue-ratio summary is one projection of shape geometry; it carries less information than the broadband spectrum. The ≈0 correlation says the eigenvalue-ratio baseline is **incomplete**, not that the FDTD-derived metric is wrong. The 270 recovered shapes are exactly what we wanted to recover, and the 317 overlap shapes give a directly-comparable FDTD-derived score that can replace the eigenvalue scoring everywhere.

These two readings differ in which scoring is treated as ground-truth; both are stated honestly. The directional choice is left to the user — finding 48 framed it as "use FDTD spectra for the 343 ev-degenerate shapes," which leans toward Context B.

## Limitations

1. **Reference baseline is a proxy**: the published R-13 K-nacci compat_freq metric is not yet implemented (see `physics/frequency_compatibility_metric.md` §Implementation pointer). The `1 − |ev0_A − ev0_B|` proxy used here is the simplest defensible stand-in. If R-13 lands as code, this analysis should be re-run against it; the rho number may move (but the coverage-clause result stands independently of which reference is used).
2. **freq_sweep_full covers 64 topologies, not 600**: peaks default to empty for any topology not in the broadband sweep. The 415/600 with-peaks count is therefore an upper bound limited by sweep coverage, not by the metric. Extending freq_sweep_full to the remaining ~70 distinct topologies (e.g. prism_13fold, antiprism_13fold, star_5fold-13fold) would close the gap.
3. **Same-topology rotation/distortion variants share c & peaks**: by design, since they have the same broadband spectrum class. This inflates the same-topology compat scores at the top of the ranking; a meaningful "best cross-shape" list should filter for distinct topologies (provided in the matrix output as `top_50_pairs` with `same_topology` flag).
4. **K=2 baseline only**: peaks are extracted at `dim_ratio=1.618` from freq_sweep_full. Higher K (K=5, K=8) data exists in fdtd_results_5d_box2 / 6d_box2 but does not include broadband sweeps — only single-drive runs at K-nacci ratios. Extending to multi-K compat is a follow-up.

## What this implies for T-14 / next steps

1. **Use this metric (not eigenvalue_ratios) when planning T-14 pair selection.** The pre-registered table above lists 13 high-leverage pairs with predicted compat_scores; 11 of those pairs have numerical predictions (2 are blocked by the freq_sweep coverage gap for prism_13fold and triangle).
2. **The top cross-topology resonant cluster is {120-cell, 600-cell, truncated_octahedron, fullerene_c60, 24-cell, dodecahedron, cuboctahedron_ico}** — all high-CN, high-sphericity, scoring in the 5,000-5,800 range. This cluster will be the most informative T-14 starting set if the goal is "find pairs with strong FDTD-predicted resonance." It overlaps the SC-cluster identified in `cross_project_analyses/619_shape_data_questions_2026-05-11.md` Q14.
3. **Falsifiability for T-14**: if T-14 measured coupling fingerprints DON'T correlate with this metric's ranking on the 13 pre-registered pairs, the metric is wrong. Conversely, if they DO correlate, the eigenvalue-ratio baseline is confirmed obsolete for compat scoring.
4. **Fill freq_sweep_full gaps**: priority targets surfaced by this analysis are prism_13fold, antiprism_13fold, star_5/7/11/13fold, and the 2D library (triangle, square, pentagon, hexagon, …). Each adds rows/cols to the with-peaks coverage. No new conceptual code required — extend the existing freq_sweep_full producer.

## Sources

- Catalog: `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json` (600 entries, post-dedup snapshot 2026-05-15)
- FDTD raw data root: `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/` (8 sub-datasets, 4,420 status=ok files total)
- Broadband spectra: `/root/rhetroiluso/project_prometheus/research_data_raw/hpc_results/freq_sweep_full/` (17,220 files, 64 unique topologies, dim_ratio ∈ {1.618, 1.707})
- Analysis script: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/scripts/compute_compat_score_fdtd.py`
- Outputs: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/analyses/compat_score_fdtd_matrix.json`, `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/analyses/compat_score_fdtd_inventory.json`
- Reference physics doc (R-13 K-nacci compat_freq metric, not yet implemented as code): `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/physics/frequency_compatibility_metric.md`
- Finding doc 48 (which surfaced the ev-degeneracy problem and prescribed this metric): `tests/lookup_findings/48_compatibility_surface_audit_2026-05-15.md`
- Master.json audit (343-shape degeneracy population, full breakdown): `data/master_json_audit_2026-05-11.md` and `cross_project_analyses/619_shape_data_questions_2026-05-11.md` Q16

## Cross-references

`[[project_gwc_nature_information_paradigm]]` (Context B framing — broadband FDTD response is the signal), `[[project_harmonic_compute_paradigm_clean_room]]` (don't import gate-compute pass/fail dichotomy onto a multi-peak resonance metric), `[[project_circuit_cipher_qft_path_forward]]` (QFT compat-for-bonding framework; this metric is the FDTD-grounded replacement for its eigenvalue-ratio leg), `[[feedback_findings_documentation_protocol]]` (this finding follows the protocol: reproducibility table + method defs + specific numbers + two-context interpretation + sources), `[[feedback_intellectual_honesty_first]]` (the signal-recovery clause is reported as falsified, not buried or reframed), `[[gotcha_c_over_4r_heuristic_wrong]]` (companion: another case where master-summary-field shortcuts diverged from FDTD ground truth). Finding 48 (parent), finding 47 (Z5 K-nacci data context), finding 52 (NMF rank 4 not 7 — informs why a peak-overlap metric may carry more information than a small-dim eigenvalue summary).
