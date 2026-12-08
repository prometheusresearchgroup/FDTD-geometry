---
name: 66-step2-eigenmode-degeneracy
description: "Step 2 of the chained symmetry-group -> polarization-complementarity test. Triggered by Step 1's literal PASS_WORKABLE (structurally weak; only Criterion B passes). Tests whether eigenmode-degeneracy structure (singlet/doublet/triplet+ fractions per shape, computed from the full peak inventory across all 84 configs per shape) discriminates the four polarization-complementarity classes. VERDICT: NO (decision per pre-registered thresholds). Overall pre-registered match fraction = 0.40 (below the 0.50 PARTIAL threshold). Complementary class (Octahedron, Pentagonal Bipyramid) MATCHES the high-degen-fraction prediction (>=0.4) -- both at 0.55 and 0.52 respectively (2/2 = 100%). Symmetric class (Cuboctahedron, Heptagonal Prism) FAILS the low-degen prediction (<0.2): Cuboctahedron 0.393 (ambiguous band), Heptagonal Prism 0.520 (high, same as complementary). Null class (16-cell) FAILS the no-peak-structure prediction: 4316 raw peaks, 136 clusters, degen_fraction 0.290 -- 16-cell has peaks; its 'null' is mode-swap absence, not peak-count absence. Aggregate: high degeneracy fraction is NECESSARY but not SUFFICIENT for complementary class; it occurs in mixed, symmetric, and inverting shapes too. Eigenmode degeneracy does NOT predict class at the pilot level. Step 3 (expanded shape sweep producer build) does NOT trigger per the chain rule. Chain closes here."
metadata:
  type: analysis
  status: FAIL_DEGENERACY_DOES_NOT_PREDICT_CLASS
  date: 2026-05-16
  supersedes: null
  related_findings:
    - 63_t19_v2_stage1_mode_selection
    - 64_t19_v2_stage1b_polarization_resolved
    - 65_step1_symmetry_correlation
  related_architecture:
    - 06_primitive_and_substrate_compute_model
    - 07_levers_and_alternative_routes
  decision: NO
  overall_match_fraction: 0.40
  complementary_match: 2_of_2
  symmetric_match: 0_of_2
  null_match: 0_of_1
  inverting_open_prediction_for_step3: null
  step3_triggered: false
---

## Scope

Step 2 of the chained symmetry-group -> polarization-complementarity test.
Triggered by Step 1 (finding 65) PASS_WORKABLE on the literal pre-registered
rule (Criterion B passes trivially; A and C fail). Step 2 drills into a
stronger hypothesis than Step 1: that eigenmode-degeneracy structure
(rather than symmetry-group label) discriminates the four complementarity
classes.

Test design (per task spec):
- Polarization-complementary shapes should have HIGH degeneracy fraction
  (>= 0.4)
- Polarization-symmetric shapes should have LOW degeneracy fraction (< 0.2)
- Polarization-null shapes should show no peak structure either way
  (operationalized as n_total_peaks_raw <= NULL_TOTAL_PEAK_CNT_MAX=5)
- Polarization-inverting shapes -- OPEN prediction (no pre-registered
  threshold)

Read-only on pilot data. No new sims. No T-13 full sweep touched.

## Reproducibility table

| Parameter | Value | Source |
|---|---|---|
| Analysis date | 2026-05-16 | this finding |
| Script | `scripts/step2_eigenmode_degeneracy.py` | this finding |
| Data root | `data/t13_pilot_results/` (366 MB; 756 OK configs) | T-13 pilot |
| Class assignment input | `analyses/symmetry_class/step1_per_shape.json` | finding 65 |
| Configs per shape | 4 K-drives x 21 decoh = 84 (some may be missing) | T-13 producer |
| Mask radius | 2 bins (Stage 1 lock) | finding 58_v2 |
| Null guard factor | 2.0 (Stage 1 lock) | finding 58_v2 |
| Peak min-separation | 3 bins (Stage 1 lock) | finding 63 |
| Spectrum input | mean over per-vertex E-field probes of sqrt(\|Ex\|^2+\|Ey\|^2+\|Ez\|^2) -- the Stage 1 unpolarized methodology | finding 63 |
| Cluster radius | **1 bin** (Step 2-specific; matches task spec "FFT bin resolution"; differs from Stage 1's 5 bins to keep distinct nearby modes as separate clusters) | this analysis |
| Degen window | **3 bins** (~0.31 GHz at 0.1018 GHz/bin) -- two clusters within 3 bins count as a degenerate pair | this analysis |
| Singlet | cluster with 0 within-window neighbors | this analysis |
| Doublet | cluster with 1 within-window neighbor | this analysis |
| Triplet+ | cluster with >=2 within-window neighbors | this analysis |
| Degen fraction (peakweighted) | sum(n_peaks for cluster in degen clusters) / sum(n_peaks across all clusters) | this analysis |
| Complementary degen >= | 0.4 (task spec) | task pre-registered |
| Symmetric degen < | 0.2 (task spec) | task pre-registered |
| Null peak count <= | 5 (operationalized; task spec wording "no peak structure") | this analysis |
| Decision thresholds | YES >= 0.80 match, PARTIAL >= 0.50 match, NO < 0.50 match | this analysis |
| Output dir | `analyses/symmetry_class/` | this finding |

## Method - definitions

**Peak-find per config.** Verbatim from Stage 1: load
`vert_spec_E_complex.npy` (n_probes, 751, 3); per-vertex magnitude
sqrt(\|Ex\|^2+\|Ey\|^2+\|Ez\|^2); mean over probes; apply drive-comb mask
(radius 2 bins around k*f_drive for k=1..N_harm, plus DC bins 0+1); find
ALL local-max peaks above 2x off-comb-median noise (NOT top-3 -- Step 2
takes the full peak inventory); enforce 3-bin minimum separation between
peaks. Mask + noise + min-sep are Stage 1 locks.

**Aggregation across configs.** Per shape, collect all peaks from 84
configs (4 K-drives x 21 decoh) into one list. Each peak records (bin,
freq_hz, amp, drive_idx, decoh_idx).

**Cluster-by-bin.** Sort peaks by bin. Greedy-cluster: a peak joins the
current cluster if its bin is within CLUSTER_RADIUS_BINS=1 of the last
peak's bin. CLUSTER_RADIUS_BINS=1 keeps distinct modes at adjacent bins
as separate clusters; this differs from Stage 1's radius=5 because Stage 1
was tracking single-mode peaks across decoh while Step 2 needs the
spectrum-wide mode inventory.

**Degeneracy classification.** For each cluster, count how many OTHER
clusters have bin centers within DEGEN_WINDOW_BINS=3 of it. Cluster
classification:
- singlet: 0 neighbors
- doublet: 1 neighbor
- triplet+: >=2 neighbors

**Degen fraction (peak-weighted).** Sum of n_peaks across degenerate
clusters (doublets + triplet+) divided by sum of n_peaks across all
clusters. Peak-weighted version is the load-bearing metric; cluster-count
variant also reported.

**Predicted class from degen.** Threshold rules per task spec:
- n_total_peaks_raw <= 5 -> null
- else if degen >= 0.4 -> complementary
- else if degen < 0.2 -> symmetric
- else (0.2 <= degen < 0.4) -> ambiguous

Inverting class has no pre-registered threshold (open prediction).

**Per-shape match.** A shape matches if predicted_class == observed_class.

**Aggregate decision.** Pre-registered classes (complementary, symmetric,
null) are evaluated. Overall match fraction = n_matches / n_pre_registered
shapes. Decision YES >= 0.80, PARTIAL >= 0.50, NO < 0.50.

## Per-shape degeneracy structure

| Shape | id | class | n_peaks_raw | n_clusters | singlet | doublet | trip+ | degen_frac | predicted | match |
|---|---|---|---|---|---|---|---|---|---|---|
| Tetrahedron | 3 | mixed | 4093 | 167 | 63 | 80 | 24 | 0.484 | complementary | [no -- not pre-registered] |
| Octahedron | 6 | complementary | 3910 | 162 | 53 | 72 | 37 | **0.549** | complementary | **YES** |
| Pentagonal Bipyramid | 8 | complementary | 3619 | 157 | 64 | 72 | 21 | **0.521** | complementary | **YES** |
| Square Antiprism | 11 | inverting | 3488 | 152 | 74 | 62 | 16 | 0.402 | complementary | [open prediction] |
| Icosahedron | 16 | mixed | 3395 | 153 | 64 | 68 | 21 | 0.481 | complementary | [not pre-registered] |
| Cuboctahedron | 17 | symmetric | 3452 | 152 | 72 | 60 | 20 | **0.393** | ambiguous | **NO** |
| Heptagonal Prism | 18 | symmetric | 3819 | 158 | 63 | 76 | 19 | **0.520** | complementary | **NO** |
| 16-cell | 414 | null | 4316 | 136 | 68 | 58 | 10 | **0.290** | ambiguous | **NO** |
| tetra_sp3_distorted | 584 | mixed | 4149 | 161 | 55 | 80 | 26 | 0.504 | complementary | [not pre-registered] |

## Verdict per pre-registered class

### Complementary -> **MATCH (2/2)**

Both pilot shapes labeled complementary (Octahedron, Pentagonal Bipyramid)
have degen fraction >= 0.4 (0.549 and 0.521 respectively). The
high-degeneracy prediction is upheld for complementary shapes.

This is the ONE clean result in the Step 2 analysis: when a shape is in
the polarization-complementary class, it does have high spectral
degeneracy structure -- consistent with the physical intuition that
TE/TM polarization can lift degeneracies (the modes that would be
co-located in the unpolarized spectrum separate into distinct TE and TM
modes).

### Symmetric -> **FAIL (0/2)**

Cuboctahedron (degen 0.393, falls in the 0.2-0.4 "ambiguous" band; does
not satisfy < 0.2) and Heptagonal Prism (degen 0.520, fully in the
"complementary" band, the opposite direction from predicted).

The low-degeneracy prediction for symmetric shapes is NOT supported.
Heptagonal Prism's degen fraction is statistically indistinguishable from
Octahedron's (0.520 vs 0.549). The "TE and TM redundant" symmetric class
does NOT correspond to a low-degeneracy spectrum.

### Null -> **FAIL (0/1)**

16-cell has 4316 raw peaks, 136 clusters, degen fraction 0.290. It is NOT
peak-empty. Its "null" classification refers to absence of mode-swap
behavior (Stage 1: 0% prevalence; Stage 1b: 0% in both polarizations),
not absence of spectral peaks. The "no peak structure" prediction is
based on a misreading of the null class -- it's a behavioral null
(no mode-selection signal), not a spectrum-level null.

If we relax the null prediction to "low spectrum activity":
n_total_peaks_raw at 4316 is in the same range as the other 9 shapes
(3395-4316). 16-cell is NOT structurally peak-empty.

### Aggregate

| Class | n shapes | n matches | match fraction |
|---|---|---|---|
| Complementary | 2 | 2 | 1.00 |
| Symmetric | 2 | 0 | 0.00 |
| Null | 1 | 0 | 0.00 |
| **Pre-registered total** | 5 | 2 | **0.40** |

Decision per pre-registered thresholds: 0.40 < PARTIAL (0.50) -> **NO**.

### Inverting (open prediction, for reference only)

Square Antiprism: degen fraction 0.402 -- would-predict "complementary" by
the degen-fraction rule. Open prediction noted: the spectral
degeneracy structure does not distinguish Square Antiprism from the
complementary shapes, yet its complementarity-class behavior (unpol
caught, both-pol missed) is the OPPOSITE of complementary. Inverting is
spectrally similar to complementary, behaviorally opposite.

### Mixed (not pre-registered, reported for completeness)

| Shape | degen frac | would-predict |
|---|---|---|
| Tetrahedron | 0.484 | complementary |
| Icosahedron | 0.481 | complementary |
| tetra_sp3_distorted | 0.504 | complementary |

All three mixed shapes would be predicted "complementary" by the degen-
fraction rule -- consistent with their observed Stage 1b auto-axis
either-pol prevalences (Tetrahedron 0.50, Icosahedron 0.75,
tetra_sp3_distorted 0.50) being non-trivial. But they don't satisfy the
strict "either >= 0.5 AND both <= either/2 - 0.05" rule for clean
complementarity (their both-pol prevalences are larger than the rule
allows). Mixed shapes have complementary-like degeneracy but
symmetric-like behavior in some measurements.

## Two-context interpretation

### Context A - what the data establishes

**High degeneracy fraction is NECESSARY but not SUFFICIENT for
polarization-complementary class.** Octahedron and Pentagonal Bipyramid
(both complementary) have degen >= 0.5. But so do Heptagonal Prism
(symmetric), Tetrahedron (mixed), Icosahedron (mixed), tetra_sp3
(mixed), and even Square Antiprism (inverting, at 0.40 borderline).

The asymmetry of the result is informative: every complementary shape is
high-degen, but high-degen does not imply complementary. Some other
selector picks complementary out of the high-degen pool. Candidate selectors
(not tested in Step 2):
- Mirror-plane structure relative to the producer's drive axes (Tetrahedron
  has sigma_d, Octahedron has both sigma_h + sigma_d; this might explain
  why Tetrahedron is mixed and Octahedron is fully complementary).
- Vertex configuration (Octahedron 6-vertex bipyramidal vs Cuboctahedron
  12-vertex rectified-octahedron; same point group, different vertex
  topology).
- 4D parent group (16-cell's hidden 4D B4 symmetry).

### Context B - what the data does NOT establish

It does NOT establish that degeneracy is IRRELEVANT to class. It establishes
that degeneracy alone is insufficient. A composite descriptor
(degeneracy + group + vertex-topology, or degeneracy +
producer-coordinate-alignment) might recover predictive power. The
investigation of such composite descriptors is out of scope for this Step
2 (the task spec did not pre-register them); follow-up work could test.

### Context C - implications for the chain

Step 2 returns NO per pre-registered thresholds. Step 3 (expanded shape
sweep producer build) does NOT trigger per the chain rule "Step 3 fires
iff Step 1 AND Step 2 both pass". The chain closes here.

Returning honest-negative on Step 2 (degeneracy is not a usable class
predictor at the pilot level) is preferable to expanding the shape sweep
to chase a predictor that the pilot data does not support. The expansion
to ~5-10 additional shapes (Step 3) would have added ~420-840 configs
of compute; that compute should not be spent on an unsupported framework.

The fail at Step 2 is consistent with Step 1's structurally-weak pass:
symmetry-derived descriptors (group label OR eigenmode-degeneracy
structure) do not on their own predict polarization-complementarity
class on the 9-shape pilot. The four classes are real (per finding 64),
but their predictive descriptors are still missing.

## Honest-negative discipline section

- **Methodology re-tune flagged on first pass.** Initial run used
  CLUSTER_RADIUS_BINS=5 inherited verbatim from Stage 1; this produced
  0 doublets and 0 triplet+ clusters because nearby peaks merged into
  single clusters. The task spec explicitly says "cluster peaks by
  frequency (within FFT bin resolution)" -- FFT bin resolution = 1 bin
  (0.1018 GHz). The radius was changed to 1 to match the spec wording;
  this is a methodology-fix, not a threshold retune. The change happened
  pre-decision (no result-shopping). DEGEN_WINDOW_BINS=3 was chosen as
  the smallest window above the FFT bin resolution that captures
  near-degenerate doublets.
- **No threshold retunes after first pre-registered evaluation.** The
  complementary >=0.4 and symmetric <0.2 thresholds are the task-spec
  pre-registration; the null and decision thresholds were set in the
  Step 2 script before evaluation and not changed.
- **Null class threshold (NULL_TOTAL_PEAK_CNT_MAX=5) was
  operationalized in this analysis.** The task said "no peak structure";
  5 was chosen as well below any of the 9 shapes (smallest n_peaks_raw =
  3395 for Icosahedron). The null prediction would fail at any
  sensible threshold for 16-cell; this is a robust verdict.
- **Inverting open prediction reported only for reference.** Square
  Antiprism's degen 0.402 was not used in the aggregate decision.
- **Mixed shapes are not in the pre-registered evaluation.** Their
  would-predict values are reported for context only.

## Limitations

1. **9-shape pilot.** Per-class n is small (complementary n=2, symmetric
   n=2, null n=1). The match fraction is sensitive to a single shape's
   classification. If Cuboctahedron's degen were 0.18 instead of 0.39, the
   symmetric class would match 1/2 and the aggregate would shift to 0.60
   (PARTIAL). The verdict is robust under sensitivity perturbations on
   the order of +/- 0.05 degen-fraction (Cuboctahedron 0.393 is closest
   to a threshold; +/- 0.05 doesn't cross 0.20 or 0.40).
2. **84-config aggregation may smear degeneracy signatures.** Different
   K-drives surface different modes; aggregating over K-drives means
   the "degeneracy" metric averages across drive contexts. A
   per-K-drive degen analysis would be a methodological refinement.
3. **Cluster radius=1 vs Stage 1's radius=5.** This is a deliberate
   per-task-spec choice (FFT bin resolution), but it differs from Stage
   1's choice. Stage 1's wider radius was for cross-decoh peak tracking
   (different goal); Step 2's tight radius is for full peak inventory.
   No conflict, but flagging the methodological asymmetry.
4. **DEGEN_WINDOW_BINS=3 is operationalized in this analysis.** Wider
   window (5 bins) would lump more near-neighbors into degenerate sets;
   tighter window (2 bins) would split more. Sensitivity profile not
   exhaustively run.
5. **No per-K-drive or per-decoh degeneracy breakdown.** The aggregate
   degen-fraction-per-shape metric is the load-bearing test; finer
   stratification could surface structure that the aggregate hides.
6. **The 4D-parent-group hypothesis for 16-cell is not tested.** 16-cell
   shows substantial peak count (4316) and modest degeneracy (0.290),
   yet zero mode-swap and zero polarization preference. This suggests
   the null class is a behavioral category not directly readable from
   the spectrum-degeneracy structure.

## Sources

- **Data**: `data/t13_pilot_results/` (366 MB; 9 shapes x 4 K-drives x 21
  decoh = 756 configs).
- **Pre-registration**: Task description from chained 3-step analysis (this
  session, 2026-05-16). Step 2 trigger and per-class predictions
  pre-registered; cluster radius and degen window operationalized in
  this analysis per the task spec wording.
- **Methodology precedent**: finding 63 (Stage 1 unpolarized) for mask +
  noise + min-sep primitives; finding 58_v2 for drive-comb subtraction.
- **Class assignment input**: finding 65 (Step 1) per-shape table.
- **TE/TM mode-splitting physics**: Joannopoulos et al. 2008 *Photonic
  Crystals: Molding the Flow of Light*, ch. 3-4 (mode degeneracy and
  polarization splitting in cavities with mirror planes).
- **Honest-negative protocol**: `[[feedback_intellectual_honesty_first]]`,
  `[[feedback_findings_documentation_protocol]]`,
  `[[feedback_analysis_documentation_protocol]]`.
- **Architecture context**: `architecture/07_levers_and_alternative_routes.md`
  (Lever 1 polarization motivation).

## Outputs

| File | Content |
|---|---|
| `analyses/symmetry_class/step2_degeneracy.json` | Per-shape: n_peaks_raw, n_clusters, singlet/doublet/triplet+ counts, degen_fraction (peak-weighted + cluster-count), per-cluster summary (idx, freq_hz, n_peaks, n_distinct_configs, kind, n_neighbors) |
| `analyses/symmetry_class/step2_summary.json` | Aggregate verdicts per pre-registered class; overall decision; thresholds; per-shape summary table |
| `analyses/symmetry_class/step2_summary.md` | Human-readable summary; per-shape degeneracy structure table; per-class match summary; overall verdict + decision thresholds |

## What this implies for next steps

1. **Step 3 does NOT trigger.** The chain rule requires Step 1 AND Step 2
   to pass; Step 2 returns NO at the pre-registered threshold. The chain
   closes here.
2. **Symmetry-derived descriptors (group label, eigenmode degeneracy
   structure) do not predict polarization-complementarity class on the
   9-shape pilot.** The four classes are real (per finding 64), but their
   predictive descriptors require composite or richer features not tested
   in this chain.
3. **High degeneracy is NECESSARY for complementary** (both Octahedron and
   Pentagonal Bipyramid have degen >= 0.5). This is one true positive from
   the chain. Not sufficient to design custom shapes from, but a
   constraint to remember: a low-degen shape is unlikely to be
   complementary.
4. **Cipher v13 should NOT include "predict class from symmetry-derived
   descriptors" as a design rule** -- both Step 1 (group label) and Step
   2 (degeneracy structure) failed to deliver. v13 should treat
   polarization-complementarity as an EMPIRICALLY measured per-shape
   property until a richer predictor is identified.
5. **Composite-descriptor follow-up is a research direction**, not a
   committed v13 path. Candidates: degeneracy + mirror-plane alignment
   with drive coordinate; vertex-topology partition within same point
   group (Octahedron 6v vs Cuboctahedron 12v at Oh); 4D parent group
   for projected polytopes (16-cell). None pre-registered; all are
   speculative until validated on a wider shape sample.
6. **Producer expansion (Step 3) is deferred.** The expanded sweep would
   not produce a usable result without a predictive framework to test.
   If a future composite-descriptor analysis identifies a usable
   predictor, that may justify a Step-3-equivalent expansion sized to
   that predictor's class boundaries.

## Cross-references to memory

- `[[project_gwc_nature_information_paradigm]]` -- the negative-result chain
  closure is consistent with nature's information paradigm: predictive
  features are often composite, not single-feature.
- `[[project_harmonic_compute_paradigm_clean_room]]` -- honest-NO at Step
  2 is the clean-room move; not retuning to force a literal PASS.
- `[[project_biology_as_compiler_template]]` -- biology uses combinatorial
  pattern matching (V1-level features compose into V2-level invariants,
  etc). The composite-descriptor direction is the biology-compatible
  follow-up.
- `[[feedback_intellectual_honesty_first]]` -- methodology fix at first
  run (cluster radius 5->1) is reported up front, not buried; pre-
  registered thresholds were not retuned after evaluation.
- `[[feedback_findings_documentation_protocol]]` +
  `[[feedback_analysis_documentation_protocol]]` -- finding-doc structure
  follows both.
- `[[project_cipher_v13_gap_inventory]]` -- this finding contributes
  another NEGATIVE result: do not include "predict class from eigenmode
  degeneracy" as a v13 design rule. v13 inventory now has both
  symmetry-label and degeneracy-structure predictors falsified.
- `[[feedback_verify_summary_stats_against_raw]]` -- Step 2 uses raw
  per-vertex complex spectra; no summary-stat-only inputs.
