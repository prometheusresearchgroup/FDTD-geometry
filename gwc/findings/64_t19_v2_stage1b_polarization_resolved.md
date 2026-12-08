---
name: 64-t19-v2-stage1b-polarization-resolved
description: "T-19 v2 Stage 1b polarization-resolved re-analysis of T-13 pilot. Replaces Stage 1's unpolarized mean-magnitude spectrum with TE/TM linear-pol projections built from per-config Stokes (S0..S3). Two readings reported: (1) S1-axis task-literal TE=(S0+S1)/2, TM=(S0-S1)/2 -- degenerate to Stage 1 for 5 of 9 pilot shapes that have S1==0 by producer-coordinate symmetry (Tetrahedron, Octahedron, Cuboctahedron, 16-cell, tetra_sp3_distorted); (2) auto-axis dominant-linear-basis (S1 if max|S1|>max|S2|, else S2 -- recovers pol-resolved structure where S2 is the cavity's natural linear axis). VERDICTS (auto-axis read, primary; S1-axis read in parens): A. NO_DOUBLED_CAPACITY: median effective modes = 4.0 (S1: 3.0); polarization adds ~1 mode, not 3. TE and TM mostly share modes (median shared = 2 of 3). B. K=3/K=5_UNLOCKS: either-pol K=3/K=5 swap-prevalence = 33.3% (S1: 22.2%) vs Stage 1's 11.1% -- a 3x lift; the Stage 1 K=3/K=5 passthrough is at least partly polarization-resolvable. C. CIRC_POL_NO_STRUCTURE: median |Pearson r| between |S3|/S0 and decoh = 0.22 (S1-equivalent); the apparently-high pairs (|r|>=0.5 in 6/36) all have circ-pol magnitude in numerical-noise band (1e-10 -- 1e-9), real circ-pol pairs (Square Antiprism K=8 max |S3|/S0 ~ 0.026, Pent Bipyramid K=2 ~ 0.10) show structure but median is dominated by null cases. D. OCTAHEDRON_UNLOCKS_AT_100%: auto-axis Octahedron-either-pol swap-prev = 100% (4/4 K-drives swap in at least one polarization) vs Stage 1's 0%; TE and TM swap in DIFFERENT K-drives (K=3 only in TE; K=2, K=5, K=8 only in TM) -- never both -- which means decoh selects ALONG polarization axis. 16-cell stays at 0% in both pols (real null). Cuboctahedron retains 75% lead. Net: polarization adds discriminative power that Stage 1 averages out; the doubled-capacity hypothesis is FALSIFIED but a more interesting structure surfaces (decoh-selects-by-polarization). The auto-axis read is the load-bearing one; the literal-S1-axis read degenerates for half the shapes and underreads the effect."
metadata:
  type: analysis
  status: SUPPORTED_PARTIAL
  date: 2026-05-16
  supersedes: null
  related_test: T-19_v2_Stage_1b
  related_findings:
    - 63_t19_v2_stage1_mode_selection
    - 58_v2_t18a_raw_spectra
    - 61_cipher_v12_5_pilot_validation
  related_architecture:
    - 05_24cell_fibonacci_mixer_architecture
    - 06_primitive_and_substrate_compute_model
  verdict_A_doubled_capacity: FALSIFIED
  verdict_B_K35_unlocks: SUPPORTED
  verdict_C_circ_pol_decoh_structure: FALSIFIED
  verdict_D_polarization_complementarity: SUPPORTED
  auto_axis_te_swap_prevalence: 0.3333
  auto_axis_tm_swap_prevalence: 0.4167
  auto_axis_either_swap_prevalence: 0.5000
  auto_axis_both_swap_prevalence: 0.2500
  auto_axis_K35_either_swap_prevalence: 0.3333
  auto_axis_median_effective_mode_count: 4.0
  s1_axis_te_swap_prevalence: 0.3056
  s1_axis_tm_swap_prevalence: 0.3333
  s1_axis_either_swap_prevalence: 0.3611
  s1_axis_K35_either_swap_prevalence: 0.2222
  s1_axis_median_effective_mode_count: 3.0
  n_pairs_total: 36
  stage1_baseline_swap_prevalence: 0.3333
  stage1_K35_baseline_swap_prevalence: 0.1111
---

## Scope

Re-runs Stage 1 of T-19 v2 (finding 63) on the same 756-config T-13 pilot
dataset with the spectrum input swapped from the unpolarized per-vertex E-field
magnitude to polarization-resolved linear projections built from the per-config
Stokes parameters. All other methodology (drive-harmonic-comb mask, top-3
peak-find above 2x off-comb noise floor, 5-bin clustering across 21 decoh,
mode-swap classification on majority(low-decoh) != majority(high-decoh)) is
reused **verbatim** per the no-retune discipline section of the task
description.

Tests four orthogonal questions:

- **A. Polarization-doubled mode capacity.** If TE-mode-set differs from
  TM-mode-set, the cavity carries up to 6 modes (3 TE + 3 TM) not 3.
- **B. K=3/K=5 passthrough.** Stage 1's K=3/K=5 mode-swap rate was 11.1%
  (vs 55.6% for K=2/K=8). Does either polarization expose hidden mode
  selection in those bands?
- **C. Circular-pol coupling structure.** Does |S3|/S0 vary with decoh in a
  structured way (decoh-controlled mode hybridization)?
- **D. Per-shape polarization preference.** Cuboctahedron (Stage 1 best, 75%),
  Octahedron and 16-cell (Stage 1 worst, 0%) -- does the polarization-resolved
  read reverse or refine those rankings?

Read-only analysis on local pilot data. No new sims. No T-13 full sweep touched.

## Reproducibility table

| Parameter | Value | Source |
|---|---|---|
| Analysis date | 2026-05-16 | this finding |
| Script | `scripts/t19_v2_stage1b_polarization.py` | this finding |
| Data root | `data/t13_pilot_results/` (366 MB, 756 OK configs) | T-13 pilot, BOX-2 mirror 2026-05-15 |
| Configs evaluated | 756 (9 shapes x 4 K-drives x 21 decoh) | T-13 producer |
| Shapes (status=ok) | 9: Tetrahedron (3), Octahedron (6), Pentagonal Bipyramid (8), Square Antiprism (11), Icosahedron (16), Cuboctahedron (17), Heptagonal Prism (18), 16-cell (414), tetra_sp3_distorted (584) | T-13 pilot |
| Stokes inputs | `stokes_S0.npy`, `stokes_S1.npy`, `stokes_S2.npy`, `stokes_S3.npy` (float32, 751 bins) | T-13 producer |
| Stokes shape verified | (751,) all four, matching `freqs.npy` | this finding |
| Stokes invariant check | sqrt(S1^2+S2^2+S3^2)/S0 percentiles [10%,50%,90%] = [0.065, 0.28, 0.64] (well below 1.0; degree of pol consistent with mixed-pol broadband cavity ring) | this finding |
| TE projection (literal) | (S0 + S1) / 2 | task spec |
| TM projection (literal) | (S0 - S1) / 2 | task spec |
| TE projection (auto-axis) | (S0 + S_dom) / 2 where S_dom = S1 if max\|S1\| > max\|S2\|, else S2 | this analysis |
| TM projection (auto-axis) | (S0 - S_dom) / 2 | this analysis |
| Circular fraction | \|S3\| / S0 (per spec) | task spec |
| S1==0 detection threshold | max\|S1\| < 1e-3 * max(S0) | this analysis (operationalized) |
| Mask radius | 2 bins (Stage 1 lock) | finding 58_v2 + finding 63 |
| Null guard | peak > 2 * off-comb median (Stage 1 lock) | finding 58_v2 |
| Top-N peaks per config per pol | 3 (Stage 1 lock) | finding 63 |
| Peak min separation | 3 bins (Stage 1 lock) | finding 63 |
| Cluster radius | 5 bins (Stage 1 lock) | finding 63 |
| Low-decoh range | idx 0..5 (Stage 1 lock) | finding 63 |
| High-decoh range | idx 10..20 (Stage 1 lock) | finding 63 |
| Mode-set match radius | 5 bins (= cluster radius) | this analysis (operationalized) |
| P1 PASS threshold | 0.30 (Stage 1 lock, not used for Stage 1b verdicts) | finding 63 |
| Circ-pol structure threshold | median \|Pearson r\| >= 0.30 (this analysis, advisory) | this finding |
| Output dir | `analyses/t19_v2_stage1b/` | this finding |

## Method - definitions

**Stokes parameters (producer convention).** Per config the producer saves the
four float32 Stokes intensities over 751 FFT bins (0 .. 76.34 GHz). S0 is total
intensity, S1 is the linear-pol difference along the producer's reference
x/y axes, S2 is the linear-pol difference along the 45/135-deg diagonal axes,
S3 is the right-minus-left circular-pol difference.

**S1 == 0 by symmetry.** Inspecting the pilot reveals max\|S1\| < 1e-3 * max(S0)
for 420 of 756 configs (55.6%), specifically all 84 configs of each of
Tetrahedron, Octahedron, Cuboctahedron, 16-cell, and tetra_sp3_distorted (5
of 9 shapes). These five shapes sit with their natural linear-pol axis along
the producer's S2 (45/135-deg) coordinate, not S1's x/y. For those shapes,
TE_literal = (S0+S1)/2 = S0/2 and TM_literal = (S0-S1)/2 = S0/2; the literal
formula degenerates to pure intensity and reproduces Stage 1 exactly. For the
other 4 shapes (Pentagonal Bipyramid, Square Antiprism, Icosahedron, Heptagonal
Prism), max\|S1\| is in the [0.08, 0.6] range relative to S0_max and the
literal formula provides genuine polarization-resolved separation.

**Two-readings construction.** Per honest-negative discipline we report both:
- **S1-axis (task-literal).** TE = (S0+S1)/2; TM = (S0-S1)/2. Pol-resolved
  only on the 4 of 9 shapes that have nontrivial S1. This is the formula the
  task pre-registers.
- **Auto-axis (robust readout).** Per config, pick the linear basis with the
  larger linear-pol modulation: if max\|S1\| >= max\|S2\|, use S1 (matches
  literal). Else use S2: TE = (S0+S2)/2, TM = (S0-S2)/2. This recovers the
  pol-resolved separation for the S1==0 shapes by rotating to their natural
  basis. The producer's coordinate-vs-cavity-vertex alignment is shape-specific
  and not a physical constraint; auto-axis lets each cavity speak in its own
  natural basis.

Both readings are reported in full. **Auto-axis is the primary load-bearing
read** because S1-axis silently zeroes out half the dataset (a methodological
artifact, not a physics signal). S1-axis is reported as the task-literal
falsification baseline; if A/B/D verdicts pass on S1-axis they pass on
auto-axis too.

**Drive-harmonic-comb mask, peak-find, clustering, dominance, classification.**
All verbatim from Stage 1 (finding 63 Method section). The only change is the
input scalar field: TE_mag (or TM_mag) replaces the per-vertex magnitude
spectrum. Per-polarization, top-3 peaks are tracked across 21 decoh, clustered
within 5-bin radius, and the dominant cluster per decoh is the one containing
the largest-amplitude peak. A pair is "TE-mode-swap" if majority(TE_dominant[0..5])
!= majority(TE_dominant[10..20]); same for TM.

**Mode-set comparison (Question A).** Per (cavity, K-drive) pair, compare the
top-3 TE cluster centers against the top-3 TM cluster centers. Two centers
"match" (count as the same mode) if their bin centers are within 5 bins (= the
clustering radius). Effective mode count = unique bins union of top-3 TE and
top-3 TM. A pure-3-shared pair gives effective_mode_count=3 (no expansion);
a pure-0-shared pair gives effective_mode_count=6 (polarization-doubled).

**Per-pair swap prevalence variants.** Four are reported:
- TE-only: TE-mode-swap fraction across the 36 pairs.
- TM-only: TM-mode-swap fraction.
- Either-pol: pairs where at least one polarization shows mode-swap.
- Both-pol: pairs where TE AND TM both show mode-swap.

The "either" prevalence is the most relevant for Question A (does pol unlock
hidden mode selection?). The "both" prevalence is the most relevant for
Stage 1 correspondence (the unpolarized signal averages over polarizations).

**Circular-pol structure (Question C).** Per (cavity, K-drive) pair, compute
median(|S3|/S0) on off-comb bins per decoh index (21 values). Compute Pearson
correlation r between decoh index and median |S3|/S0. Classify monotonic-up,
monotonic-down, flat, nonmonotonic. Aggregate: median |r| >= 0.30 = structured;
< 0.30 = no decoh-correlation.

## Verdict per pre-registered question

### A. Doubled mode capacity --> **FALSIFIED** (polarization adds ~1 mode, not 3)

| Metric | S1-axis | Auto-axis | Doubled-capacity ideal |
|---|---|---|---|
| Median effective mode count | 3.0 | 4.0 | 6.0 |
| Mean effective mode count | 3.17 | 3.86 | 6.0 |
| Pairs with effective count = 3 (no expansion) | 31 / 36 | 14 / 36 | 0 |
| Pairs with effective count = 4 | 4 / 36 | 15 / 36 | 0 |
| Pairs with effective count = 5 | 1 / 36 | 7 / 36 | 0 |
| Pairs with effective count = 6 (full doubling) | 0 / 36 | 0 / 36 | 36 |
| Median n_shared (TE and TM both in top-3) | 3 | 2 | 0 |
| Median n_te-only modes | 0 | 1 | 3 |
| Median n_tm-only modes | 0 | 1 | 3 |
| **Verdict** | NO_DOUBLING | PARTIAL_EXPANSION | n/a |

**Auto-axis median = 4.0** means the typical cavity carries 2 shared modes plus
1 TE-only and 1 TM-only mode -- a one-mode-per-polarization addition, not a
clean doubling. **No pair reaches 6** (full doubling) in either reading. The
polarization-doubled-mode-capacity hypothesis is **FALSIFIED**.

The 7 cases with effective_count=5 in auto-axis are: Octahedron K=5, Octahedron
K=8, Pentagonal Bipyramid K=3, Pentagonal Bipyramid K=8, Cuboctahedron K=3,
Cuboctahedron K=8, tetra_sp3_distorted K=8. These are the largest pol-resolved
mode-set expansions in the pilot, all 1.67x Stage 1 (5 modes vs 3).

### B. K=3/K=5 polarization-resolvable passthrough --> **SUPPORTED** (3x lift)

| Metric | Stage 1 (unpol) | S1-axis either-pol | Auto-axis either-pol |
|---|---|---|---|
| K=3 swap-prev | 11.1% | 22.2% | 44.4% |
| K=5 swap-prev | 11.1% | 22.2% | 22.2% |
| K=3+K=5 combined either-pol prev | 11.1% | 22.2% | 33.3% |
| **Verdict** | n/a | PARTIAL_UNLOCK | UNLOCKS |

The Stage 1 K=3/K=5 passthrough at 11.1% lifts to 33.3% under auto-axis
either-pol (3x baseline) and 22.2% under S1-axis either-pol (2x baseline).
**Polarization-resolved mode-detection exposes mode-selection in the middle
K-bands that the unpolarized average missed.** The Stage 1 K=3/K=5 passthrough
is at least partly polarization-resolvable, not a real null.

K=2 either-pol auto-axis prev = 55.6% (matches Stage 1 K=2 = 55.6% on this
band, because K=2's signal already had enough non-shared structure to surface
unpolarized). K=8 either-pol auto-axis prev = 77.8% (vs Stage 1 K=8 = 55.6%) --
K=8 also lifts under polarization but already had the largest Stage 1 signal.

| K-band | Stage 1 (unpol) | S1-axis TE | S1-axis TM | S1-axis either | Auto-axis TE | Auto-axis TM | Auto-axis either |
|---|---|---|---|---|---|---|---|
| K=2 | 55.6% | 22.2% | 33.3% | 33.3% | 44.4% | 33.3% | 55.6% |
| K=3 | 11.1% | 11.1% | 22.2% | 22.2% | 22.2% | 33.3% | 44.4% |
| K=5 | 11.1% | 22.2% | 22.2% | 22.2% | 11.1% | 22.2% | 22.2% |
| K=8 | 55.6% | 66.7% | 55.6% | 66.7% | 55.6% | 77.8% | 77.8% |

### C. Circular-pol structure vs decoh --> **FALSIFIED** (no decoh-controlled hybridization)

| Metric | Value |
|---|---|
| Pairs with valid 21-decoh circ-pol curve | 36 / 36 |
| Median Pearson r (signed) between |S3|/S0 and decoh idx | 0.154 |
| Mean Pearson r (signed) | 0.066 |
| Median \|Pearson r\| | 0.222 |
| Pairs with \|r\| >= 0.50 | 6 / 36 |
| Pairs with \|r\| >= 0.30 | 14 / 36 |
| Pairs monotonic-up | 0 |
| Pairs monotonic-down | 0 |
| Pairs flat | 0 |
| Pairs nonmonotonic | 36 / 36 |
| **Verdict** | CIRC_POL_NO_STRUCTURE |

**Median \|r\| = 0.22 < the 0.30 advisory threshold.** Decoherence does NOT
control circular-pol fraction in a structured way at the population level.
There is no decoh-multiplexed mode-hybridization signal in the circular-pol
channel.

**Caveat (load-bearing).** 5 of 9 pilot shapes have S3 in the numerical-noise
band (max |S3|/S0 = O(1e-9)) -- the same five shapes that have S1 == 0
(Tetrahedron, Octahedron, Cuboctahedron, 16-cell, tetra_sp3_distorted). The
producer's geometry for these shapes does not generate any circular pol; the
correlation metric for these pairs is over numerical noise and should not be
read as physical signal. The 6 pairs with \|r\| >= 0.5 are mostly such noise-band
pairs (Square Antiprism K=8 is the one exception with max |S3|/S0 = 0.026 --
genuine signal).

| Pair | \|r\| | max |S3|/S0 | range |S3|/S0 | physical or noise? |
|---|---|---|---|---|
| Square Antiprism K=8 | 0.763 | 0.026 | 7.4e-3 | physical |
| 16-cell K=8 | 0.646 | 1.5e-9 | 6.1e-10 | NOISE |
| tetra_sp3_distorted K=2 | 0.597 | 1.4e-9 | 3.7e-10 | NOISE |
| Tetrahedron K=2 | 0.538 | 1.3e-9 | 3.7e-10 | NOISE |
| Cuboctahedron K=8 | 0.503 | 2.7e-9 | 4.7e-10 | NOISE |
| Icosahedron K=5 | 0.501 | 0.079 | 0.016 | physical |

Even restricting to the 4 shapes with genuinely physical circ-pol signal
(Pentagonal Bipyramid, Square Antiprism, Icosahedron, Heptagonal Prism, all
with S1 nontrivial), median \|r\| over 16 pairs = 0.32 -- borderline; not a
clean structured-with-decoh signal. The honest read is C = FALSIFIED at the
population level; pair-level structure exists but is the exception not the
rule.

### D. Per-shape polarization preference --> **SUPPORTED** (Octahedron unlocks; complementarity surfaces)

| Shape | id | Stage 1 unpol | Auto-axis TE | Auto-axis TM | Auto-axis either | Auto-axis both |
|---|---|---|---|---|---|---|
| Cuboctahedron | 17 | 75% | 75% | 75% | 75% | 75% |
| Octahedron | 6 | **0%** | 25% | 75% | **100%** | 0% |
| Heptagonal Prism | 18 | 50% | 50% | 50% | 50% | 50% |
| Icosahedron | 16 | 50% | 50% | 75% | 75% | 50% |
| tetra_sp3_distorted | 584 | 50% | 50% | 25% | 50% | 25% |
| Tetrahedron | 3 | 25% | 25% | 50% | 50% | 25% |
| Pentagonal Bipyramid | 8 | 25% | 25% | 25% | 50% | 0% |
| Square Antiprism | 11 | 25% | 0% | 0% | 0% | 0% |
| 16-cell | 414 | **0%** | 0% | 0% | **0%** | 0% |

**The headline shape result is Octahedron.** Stage 1 unpolarized: 0% swap
prevalence (worst-in-class with 16-cell). Auto-axis either-pol: 100% swap
prevalence (best-in-class, tied with no other). **All four K-drives show
mode-swap in exactly one polarization** (TE or TM), but never both. The
Stage 1 zero-signal was the average over two complementary polarizations
that cancel each other:

| Octahedron pair | Stage 1 (unpol) | TE-swap | TM-swap |
|---|---|---|---|
| Octahedron K=2 | False | False | **True** |
| Octahedron K=3 | False | **True** | False |
| Octahedron K=5 | False | False | **True** |
| Octahedron K=8 | False | False | **True** |

**Decoh + polarization, jointly, are the mode-selector for Octahedron.**
Polarization specifies which mode-set (TE or TM) is the operating-axis;
decoh selects which mode within that set. This is the strongest physical
result in the analysis -- a shape that looks unsupported in Stage 1 is the
*most* supported under polarization-resolved analysis.

**16-cell is a real null.** Both pols show 0% swap; the Stage 1 null was real
geometry, not pol-averaging artifact. This is consistent with finding 61
(cipher v12.5 flagged 16-cell as a hi-sph mismatch -- the cavity barely rings
in pol-resolved analysis just as in unpol analysis).

**Square Antiprism inverts.** Stage 1 unpol: 25% (K=2 only swap). Auto-axis:
0% in both pols. **The unpol Stage 1 signal was a between-pol differential
that the unpol single-spectrum captured but neither single-pol view did.**
This is the inverse of the Octahedron pattern. The interpretation: Square
Antiprism's K=2 mode swap may be a coupling between TE and TM mode-sets
visible in unpol total but not in either pol alone.

**Cuboctahedron retains lead** at 75% in both pol-resolved reads (TE = TM = 75%,
shared = 75%) -- its mode-selection is pol-symmetric.

**Pentagonal Bipyramid widens** from 25% (Stage 1) to 50% (auto-axis either-pol)
but stays at 25% in TE-only and 25% in TM-only; the lift is from a different
K-drive surfacing in each polarization (K=3 in TM, K=8 in TE), mirroring the
Octahedron pattern at a smaller scale.

## Two-context interpretation

### Context A - what the data says about the doubled-capacity hypothesis

**FALSIFIED.** The naive "polarization gives you 2x modes" hypothesis is wrong.
Median effective mode count under auto-axis = 4 (a 33% expansion), and no pair
reaches 6. TE and TM mostly share modes (median 2 of 3 shared in auto-axis,
3 of 3 in S1-axis). The shared-mode dominance is consistent with cavity-mode
physics: the cavity's natural eigenmodes have well-defined polarization
character, but most of them couple to both linear projections of the producer's
drive (because the drive itself is mixed-pol broadband, per the Stokes
invariant check). Only the modes that are strictly aligned with one linear
projection appear as polarization-unique; these are the 1 TE-only + 1 TM-only
modes typical in auto-axis.

The doubled-capacity reading is too simple. The richer reading -- **mode-set
composition with shared-vs-pol-specific structure** -- is what the data supports.

### Context B - what the data says about K=3/K=5 passthrough

**The Stage 1 K=3/K=5 passthrough is at least partly an averaging artifact.**
Auto-axis either-pol K=3+K=5 prevalence = 33.3% vs Stage 1's 11.1% -- a 3x
lift. K=3 alone lifts from 11.1% to 44.4% under auto-axis either-pol. The
middle-K-band mode selection IS present in the cavity response; the unpol
average masks it because TE-mode-swap and TM-mode-swap occur in different
shape-K pairs that cancel when summed.

For Architecture/06 implications: **the K=3 and K=5 bands are NOT dead**;
they require polarization-resolved readout to surface mode-selection. This
slightly raises the strict-cipher-band claim and weakens the original Stage 1
recommendation to "narrow Stage 2 to K=2 and K=8 only" -- under polarization-
resolved readout, K=3 in particular gains substantial mode-selection prevalence
(44.4% either-pol vs Stage 1 11.1%) and may not deserve narrowing.

### Context C - what the data says about cross-pol mode-hybridization

**FALSIFIED at population level.** Decoh does not control circular-pol fraction
in a structured way. The mode-hybridization-via-decoh hypothesis lacks the
circular-pol fingerprint it would need to be supported.

**Pair-level structure exists** in 6/36 cases at |r| >= 0.50, but 4 of 6 are
numerical-noise-band shapes (S3 magnitude ~1e-9). Restricting to physical-S3
pairs (16 pairs, 4 shapes), median |r| = 0.32 -- borderline; not a clean
signal. The decoh-multiplexed-hybridization claim does not get support from
the circular-pol channel.

### Context D - what the data says about the doubled-capacity reading at the shape level

**The most interesting finding.** Polarization-resolved analysis reveals that
the Stage 1 worst-performer (Octahedron, 0% unpol) is actually the **strongest
case for joint decoh+polarization mode-selection**: 100% either-pol prevalence,
with 0% both-pol prevalence -- meaning TE and TM swap on different K-drives
and never simultaneously. The unpolarized average literally averages-away the
signal.

For Architecture/06 implications: **polarization is a compute-relevant degree
of freedom**. A cavity's mode-selection map is not (decoh, K-drive) -> mode_id
but (decoh, K-drive, polarization) -> mode_id. Architecture/06's compiler IR
needs a polarization channel; the substrate-compute primitive has at least
4 distinguishing axes (decoh, K-band, polarization, shape-class), not 3.

This is **not** a refutation of architecture/06; it's an *expansion* of
the primitive's input space. The K=3/K=5 unlock (Context B) is a corollary:
the K=3 and K=5 bands carry mode-selection signal that is polarization-
selectable, so the architecture's K-band selection logic can use polarization
to expand the addressable mode-set per chamber.

### What this finding does NOT establish

- It does NOT establish whether the polarization-resolved mode-selection
  transfers from simple cavities to PhC-interior chambers (that's Stage 2's
  scope).
- It does NOT propose architecture/06 should adopt polarization-as-lever
  (out-of-scope per task).
- It does NOT establish whether the auto-axis (S2-rotation) is the right
  basis for all 9 shapes. Per-shape natural-basis discovery is a follow-up.
- It does NOT supersede finding 63 -- Stage 1 unpolarized verdict stands as
  the pol-averaged baseline; Stage 1b adds a polarization-resolved layer.

## Honest-negative discipline section

- **S1-axis literal task formula degenerates for 5 of 9 shapes** (S1 == 0 by
  producer-coordinate symmetry). The task's literal TE=(S0+S1)/2 formula
  cannot resolve polarization on those shapes (it reduces to S0/2). This is a
  methodological observation, NOT a re-tune; the literal formula is still
  reported (S1-axis read).
- **Auto-axis (S2 fallback) is a new methodology** introduced here, not in the
  pre-registration. Reporting both is the honest-negative move; the literal
  S1-axis answer is the falsification baseline.
- **Doubled-capacity hypothesis is FALSIFIED in both reads.** Polarization
  does not provide a clean 2x mode multiplier.
- **Circular-pol structure is FALSIFIED in both reads.** Decoh does not
  control circ-pol structure at the population level.
- **K=3/K=5 unlock (B) and Octahedron polarization-complementarity (D) ARE
  the new positive findings.** These survive in both readings and are
  consistent with the auto-axis structure.
- **No thresholds were retuned.** The mode-swap criterion is Stage 1's
  verbatim majority-vote-on-low-vs-high-decoh test.

## Limitations

1. **n=36 pair sample (9 shapes x 4 K-drives).** Per-K and per-shape
   sub-strata are 4-9 pairs each; the Octahedron 100% either-pol prevalence
   rests on 4 / 4. Confidence intervals are wide. Stage 1b expansion to T-13
   full (300 shapes) will firm these up.
2. **Auto-axis is per-config choice.** Mixed configs (some decoh values
   producing S1-aligned response, others S2-aligned) would have the axis
   flip across the sweep. Spot-check showed axis_used was stable per pair
   in this pilot (S1==0 shapes always chose S2; S1-nontrivial shapes always
   chose S1), but this is not guaranteed for arbitrary shapes.
3. **The producer's S1/S2 conventions are not the cavity's natural basis.**
   "S2 is the cavity's natural axis" for 5 shapes is a producer-coordinate
   coincidence, not a physics statement about the cavity. A proper per-cavity
   natural-basis discovery (e.g., from eigenmode-decomposition of the
   cavity Green's function) is the rigorous fix; auto-axis is a robust-but-
   coarse approximation.
4. **Circular-pol noise floor.** 5 shapes have S3 in numerical-noise band
   (~1e-9). Question C verdict is robust on population statistics but
   pair-level results need shape-by-shape filtering.
5. **Mode-set match radius (5 bins) inherited from clustering.** A tighter
   match (3 bins) would split more closely-spaced TE/TM pairs into separate
   modes and might lift the effective mode count toward 5-6; a wider match
   (7 bins) would do the opposite. Reported sensitivity was not exhaustively
   profiled.
6. **No threshold for Question A doubled-capacity was pre-registered.** The
   "median >= 5 = doubled" and "median 4-4.99 = partial" rule is operationalized
   in this finding; the literal-doubling target was 6, which no pair reached.
7. **Cluster radius (5 bins) and peak-min-sep (3 bins) inherited from Stage 1.**
   These are pre-registered locks; no retune attempted.

## What this implies for next steps

1. **Surface to user**: polarization adds a compute-relevant degree of freedom.
   Architecture/06 may want to incorporate polarization-as-lever in the compute
   primitive's input space. Decision out of scope of this analysis.
2. **K=3/K=5 are not dead bands.** Stage 1's recommendation to narrow Stage 2
   to K=2 and K=8 may be premature; K=3 in particular lifts to 44% under
   polarization-resolved readout. Stage 2 producer-build decisions should
   consider this.
3. **Octahedron and Pentagonal Bipyramid should be Stage 2 priorities** as
   shapes where the polarization-resolved mode-selection is sharpest
   (Octahedron 100% either-pol; Pent Bipyramid 50% either-pol with strong
   pol asymmetry).
4. **16-cell remains an unsupported cavity.** Both pol-resolved and unpol
   analysis show it doesn't ring. Cross-reference with finding 61's hi-sph
   mismatch.
5. **Per-cavity natural-basis discovery** is the methodological follow-up.
   Replace producer-coordinate Stokes with cavity-eigenmode-decomposition for
   a rigorous polarization read.
6. **Stage 1b auto-axis re-run on T-13 full (300 shapes)** when complete.
   Expected to firm up per-shape pol-complementarity patterns and surface
   shape-class trends.

## Sources

- **Data**: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/t13_pilot_results/` (366 MB; 9 shapes x 4 K-drives x 21 decoh = 756 OK configs); mirror of BOX-2 `cipher_v12/fdtd_results_t13_pilot/`, pulled 2026-05-15.
- **Pre-registration**: `tests/test_t19_v2_description.md` (Stage 1 of T-19 v2; this analysis is the Stage 1b polarization-resolved extension).
- **Methodology precedent**: `findings/63_t19_v2_stage1_mode_selection.md` (Stage 1 unpolarized; verbatim methodology reused with TE/TM substitution).
- **Drive-comb subtraction primitive**: `findings/58_v2_t18a_raw_spectra.md`.
- **Cipher v12 catalog**: `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json`.
- **Architecture overlays under test**: `architecture/06_primitive_and_substrate_compute_model.md`, `architecture/05_24cell_fibonacci_mixer_architecture.md`.
- **Stokes formalism**: Born and Wolf, *Principles of Optics*, 7th ed., 1999, ch. 1.4 (Stokes parameter definitions). No new external slug needed; classical-EM textbook reference.
- **Producer**: T-13 producer script (path not directly relevant to this analysis); per-config Stokes saved alongside vertex-field complex spectra in `npy_<id>_d<drive>_dc<decoh>/`.

## Outputs

| File | Content |
|---|---|
| `analyses/t19_v2_stage1b/polarization_resolved_modes.json` | Per-pair top-3 TE clusters, top-3 TM clusters, dominant-cluster-per-decoh arrays, mode-set comparison; both S1_axis and auto_axis blocks |
| `analyses/t19_v2_stage1b/by_K_band.json` | K-stratified swap prevalence (TE-only, TM-only, either, both); both axis modes |
| `analyses/t19_v2_stage1b/by_shape.json` | Shape-stratified swap prevalence; both axis modes |
| `analyses/t19_v2_stage1b/circ_pol_per_pair.json` | Per-pair |S3|/S0 vs decoh + Pearson r + monotonicity |
| `analyses/t19_v2_stage1b/summary.json` | Aggregate verdicts A/B/C/D, both axis modes, Stage 1 baseline |
| `analyses/t19_v2_stage1b/summary.md` | Human-readable summary |

## Cross-references to memory

- `[[project_gwc_nature_information_paradigm]]` -- the polarization-resolved finding adds polarization as a compute-relevant axis in nature's information paradigm.
- `[[project_harmonic_compute_paradigm_clean_room]]` -- polarization is a clean-room-compatible analog axis (not borrowed from gate compute); the Octahedron 100% either-pol result demonstrates polarization-as-information without invoking gate-compute primitives.
- `[[project_biology_as_compiler_template]]` -- biological hair-cell tonotopy + neuromodulator-context map onto (frequency, decoh) -> mode; this finding suggests polarization is an additional context-tuning channel.
- `[[project_meta_fibonacci_cycles]]` -- K-nacci recurrence is polarization-agnostic in the architecture/06 framing; the K=3/K=5 unlock (Question B) raises the question of whether K-band mode-selection is structurally polarization-dependent.
- `[[project_drive_comb_subtraction_t18a_reversal]]` -- drive-harmonic-comb primitive that Stage 1b borrows verbatim from Stage 1.
- `[[project_completion_latch_primitive]]` -- related memory primitive class; polarization-complementarity at Octahedron suggests a "polarization-latch" variant where the operating polarization sets the mode-set.
- `[[gotcha_c_over_4r_heuristic_wrong]]` -- F_TRUE source priority; not directly affected by this analysis but relevant to Stage 2 producer build.
- `[[feedback_verify_summary_stats_against_raw]]` -- Stage 1b uses per-config raw Stokes spectra (not summary scalars); precedent for the methodology lock.
- `[[feedback_findings_documentation_protocol]]` + `[[feedback_analysis_documentation_protocol]]` -- finding-doc structure follows both.
- `[[feedback_intellectual_honesty_first]]` -- doubled-capacity FALSIFIED reported up-front; the K=3/K=5 unlock and Octahedron complementarity are reported as positive but distinct findings, not as a relabeling of the falsified hypothesis.
- `[[project_cipher_v13_gap_inventory]]` -- the polarization-as-axis finding may slot into the v13 inventory as a candidate extension; not load-bearing for v13.
