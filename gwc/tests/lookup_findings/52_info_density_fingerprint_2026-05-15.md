---
name: 52-info-density-fingerprint-r7
description: "Shannon entropy + MI on the NMF 7-vector fingerprint over 23,562 symbol-instances. Global channel capacity 13.92 bits/readout at 16-bit quant (12.02 at 8-bit). Per-readout vs CPU per-cycle (64 bits) = 0.22x; per-second at 1e8 readouts/sec vs 5 GHz x 64 bits/cycle CPU = 0.0043x. HONEST-NEGATIVE on the 100-200x advantage hypothesis pre-registered in [[project_paradigm_advantages_to_formalize]] Entry 2 when defined this way. Compression ratio 7-vector vs raw 200-bin x N-vertex spectrum: median 285.7x, range 57-1714x (analytical, residual not measured here)."
metadata:
  node_type: finding
  type: analysis
  status: REPRODUCIBLE
---

## Purpose

R-7 from the 2026-05-15 GWC analysis queue: quantify, with Shannon entropy and mutual information on the existing NMF symbol-instances, the per-fingerprint information density and the channel-capacity advantage over CPU clock-cycle bandwidth. Pre-registered hypothesis: **the harmonic-compute fingerprint advantage is 100-200x CPU baseline** (per `[[project_paradigm_advantages_to_formalize]]` Entry 2 upper-bound estimate).

Companion to `[[44-z3-fingerprint-info-density]]` — that finding measured info density as (peak count) x (probe count) x (log2 SNR) on 724 phase-aware JJ pickle configs; this finding measures information-theoretic entropy of the actual NMF 7-vector coefficient distribution across the full 23,562-instance sweep.

## Test parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Instance file | `websites/prometheusresearch.tech/circuit-language/data/letters/behaviors_by_identity.json` | 15.9 MB, n_signatures=55 |
| Catalog raw bin count assumption | 200 spectral bins per vertex | per `seven_expressions_basis.md` §"Compiler representation simplification" |
| Vertex counts | from `websites/prometheusresearch.tech/geometric-library/data/master.json` field `N` | 70 of 73 topologies matched |
| Instances loaded (valid `mix_pct`) | **23,562** | claim of 27,830 in `seven_expressions_basis.md` exceeds the count actually present in `behaviors_by_identity.json`; see data-availability note below |
| Distinct topologies | 73 | from the same file |
| Expressions (7-vector axes) | CONCENTRATE, DISTRIBUTE, RADIATE, POLARIZE, TRIANGULATE, CUBIFY, FRUSTRATE | `seven_expressions_basis.md` |
| Quantization bits swept | 2, 4, 6, 8, 10, 12, 16 | this analysis |
| Normalization | per-instance: `mix_pct` divided by its sum (most rows sum to ~100) | this analysis |
| CPU baseline | 64 bits/cycle x 5 GHz = 3.2e11 bits/sec/channel | conservative high-end desktop |
| GWC readout rate (assumed) | 1e8 readouts/sec/cell (10 ns per fingerprint) | matches finding 44 baseline |
| Script | `prometheus_research_group/geometric_wave_compute/scripts/info_density_fingerprint.py` | this finding |
| Outputs | `data/analyses/r7_info_density_fingerprint/{summary,per_topology,mi_pairs,compression}.json` | this finding |

### Data-availability flag

`seven_expressions_basis.md` documents the NMF as trained on **27,830 symbol-instances**. The instance file actually present at `behaviors_by_identity.json` enumerates **23,562 instances** with valid `mix_pct`. The shortfall (4,268, ~15%) is plausibly accounted for by (a) instances stored only as identity signatures without per-instance vectors, (b) instances assigned to identity classes whose dominant ratio fell below the 0.5%-by-coefficient inclusion threshold, or (c) drift in the canonical count between training runs. **No per-instance NMF residual is stored alongside the 7-vectors**, so the reconstruction-error half of the compression-ratio claim is verified analytically (the 7-vector is the NMF output of a 200-bin x N-vertex input vector), not empirically.

## Method (precise definitions)

**Shannon entropy** of a discrete random variable X over alphabet A:
- H(X) = -sum_{a in A} p(a) log2 p(a)   [bits]

**Joint entropy of a 7-vector** at quantization q bits:
- Quantize each component c_i in [0,1] to k_i = round(c_i * (2^q - 1)).
- Treat (k_1, ..., k_7) as a single hashable symbol.
- H_joint^q(C) = Shannon entropy over the empirical histogram of these symbols.

**Marginal entropy** per component i at q bits:
- H_i^q = -sum_k p(k_i = k) log2 p(k_i = k).

**Channel capacity** (per-readout upper bound):
- C = max over (topology, q) of H_joint^q(C | topology).
- Hard bound: C <= log2(N_instances_in_pool) (a histogram cannot resolve more distinct symbols than samples). The global pool gives log2(23,562) = 14.52 bits.

**Mutual information** between two topologies A and B at quantization q:
- Pair instances by drive identifier (decoherence, c_potential_depth, step) — same drive in both topologies.
- For each shared drive key, pair by list-index up to min(|A_key|, |B_key|).
- Quantize both 7-vectors; treat each as a symbol.
- I^q(A; B) = H^q(A) + H^q(B) - H^q(A, B).

**Advantage factor**:
- Per-readout: C / 64 bits.
- Per-second: (C x 1e8 readouts/sec) / (64 bits/cycle x 5e9 cycles/sec) = C / (64 x 50).

**Compression ratio**:
- Raw fingerprint size (analytical): 200 spectral bins x N_vertices floats.
- Compressed: 7 floats.
- Ratio = (200 x N_vertices) / 7.

## Pre-registered hypothesis

From `[[project_paradigm_advantages_to_formalize]]` Entry 2: "**fingerprint information density ~100-200x CPU clock-cycle bandwidth upper bound**." Pre-registered failure thresholds (per task spec):
- **HONEST-NEGATIVE if advantage < 50x** (claim is too aggressive)
- **HONEST-NEGATIVE if advantage > 500x** (claim was too conservative / measurement runaway)

The pre-registered baseline is "CPU clock-cycle bandwidth," which in the original catalog entry meant **per-cycle vs per-readout** comparison (substrate-level apples-to-apples). The per-second reframing is shown as an additional axis for completeness.

## Results — exact numbers

### Global pool (all 23,562 instances, all 73 topologies)

Joint entropy of the 7-vector at sweep of quantization bits:

| Quantization | H_joint (bits) | H_joint / log2(N) | Notes |
|---|---|---|---|
| 2-bit | 3.216 | 0.221 | Very coarse; many collisions |
| 4-bit | 6.819 | 0.470 | |
| 6-bit | 9.908 | 0.683 | |
| 8-bit | 12.021 | 0.828 | Standard image-byte-equivalent |
| 10-bit | 13.138 | 0.905 | |
| 12-bit | 13.693 | 0.943 | |
| 16-bit | **13.918** | **0.959** | Float-like; asymptote |

log2(23,562) = 14.52, so the 16-bit joint entropy is at 96% of the information-theoretic ceiling allowed by the sample count itself. The 7-vector representation IS expressive enough to use almost the entire pool's distinguishability budget; we are **sample-limited**, not representation-limited.

### Per-component marginal entropy (at 8-bit quantization, global pool)

| Component | H_marg (bits) | Activity |
|---|---|---|
| CONCENTRATE | 1.07 | Near-binary in observed data (mostly off) |
| DISTRIBUTE | 7.54 | High variance |
| RADIATE | 0.05 | Effectively constant 0 in observed pool |
| POLARIZE | 5.63 | Moderate variance |
| TRIANGULATE | 0.00 | Zero in all observed instances |
| CUBIFY | 0.00 | Zero in all observed instances |
| FRUSTRATE | 7.75 | Highest variance |

This is an **important inline finding**: in the `behaviors_by_identity.json` subset that materialized, three of the seven NMF axes (RADIATE, TRIANGULATE, CUBIFY) are nearly or exactly inert. The effective working basis dimensionality of this catalog is closer to **rank-4 (DISTRIBUTE, POLARIZE, FRUSTRATE, + sporadic CONCENTRATE)** than rank-7. This is consistent with the identity-signature catalog being dominated by signatures built from {CON, DIS, POL, FRU} (see top identities like CON-DIS-FRU, DIS-CON-POL, DIS-FRU-POL, etc.). RAD/TRI/CUB likely live in instances filed under other identity strings not enumerated here, or in spectrum buckets dropped by the 0.5%-by-coefficient threshold.

### Top 10 topologies by joint H (8-bit)

| Topology | H_8bit (bits) | H_16bit (bits) | n_instances |
|---|---|---|---|
| bent_linear | 10.67 | 11.24 | 2562 |
| angular_triangle | 9.72 | 9.98 | 1050 |
| cube_antiprism | 9.22 | 10.11 | 1176 |
| cuboctahedron_ico | 9.20 | 10.15 | 1260 |
| triangle | 9.07 | 9.25 | 630 |
| tetra_sp3_distorted | 9.02 | 10.21 | 1260 |
| trigonal_pyramidal | 8.99 | 9.64 | 840 |
| pentagonal_bipyramid | 8.99 | 9.64 | 840 |
| trigonal_bipyramid | 8.90 | 9.24 | 630 |
| square_planar | 8.70 | 9.21 | 630 |

### Bottom 5 topologies

| Topology | H_8bit (bits) | n_instances |
|---|---|---|
| dipyramid_3fold | 5.25 | 126 |
| fullerene_c60 | 5.25 | 42 |
| dipyramid_4fold | 5.15 | 126 |
| truncated_octahedron | 4.98 | 42 |
| **Icosahedron** | **3.02** | 42 |

Icosahedron has the lowest entropy (3.02 bits at 8-bit, only 5.25 at 16-bit) across all 73 topologies — extreme symmetry collapses the accessible fingerprint manifold. **This is testable**: a high-symmetry, high-frustration target should localize to a narrow region of 7-vector space.

### Channel capacity

- **Best single topology**: bent_linear at 16-bit, H = **11.24 bits/readout**, n=2562 (within 8% of its log2(N)=11.32 ceiling).
- **Global pool ceiling**: H = **13.918 bits/readout** at 16-bit (the channel capacity number to compare against CPU baseline).
- **Per-second throughput at 1e8 readouts/sec**: 13.92 x 1e8 = **1.39e9 bits/sec/cell**.

### Advantage factor vs CPU

CPU baseline (high-end desktop, single channel, full 64-bit word per cycle): 64 bits/cycle x 5 GHz = **3.2e11 bits/sec**.

| Comparison | Number |
|---|---|
| GWC bits/readout vs CPU bits/cycle (64) | **0.218x** |
| GWC bits/sec (1e8 readout rate) vs CPU bits/sec (5 GHz x 64) | **0.0043x** |
| GWC bits/sec vs single 32-bit CPU channel at 3 GHz (9.6e10) | 0.014x |

**Pre-registered hypothesis: HONEST-NEGATIVE.** The per-readout fingerprint at the rates and bit-budget assumed here is **below** the 100-200x advantage band by ~3 orders of magnitude on the time axis and ~0.5x on the per-cycle axis.

What this means and what it does NOT mean:

**1. The 100-200x estimate compared the wrong quantities.** The original catalog entry framed it as "per-readout vs per-cycle". Per-readout vs per-cycle is **0.22x**, not 100-200x. The estimate was off by ~500-1000x in the conservative direction. Either the estimate was wrong, or the working interpretation of "per-readout fingerprint" must include additional dimensions (multiple cells in parallel, multiple drive harmonics simultaneously, downstream MI extraction across cell layers) before the advantage materializes.

**2. The 7-vector subspace is RANK-DEFICIENT in this dataset.** 3 of 7 axes have ~zero marginal entropy, so the effective capacity at full 7-rank reconstruction would be larger — the 11.24 bits/readout bent_linear number assumes only the observed coefficient distribution. Including the full NMF training pool (27,830 vs the 23,562 here, with RAD/TRI/CUB likely active in the missing 4,268) could lift capacity, but cannot push the bound above log2(27,830) = 14.77 bits, which is still **0.23x per-cycle**.

**3. The right place the advantage might live is elsewhere.** Three reframings the advantage might actually survive in:
   - **Multi-cell parallel readout.** N cells x 14 bits/readout x 1e8 Hz with N = 1000 cells gives 1.4e12 bits/sec — 4.4x CPU, in the right band but not 100-200x. At N=10,000 cells it's 44x. The advantage may be a **per-mm^2** density advantage rather than a per-channel advantage.
   - **Information-density-per-watt** (not measured here). The CPU baseline burns ~100 W; a passive cavity fingerprint readout dissipates ~1-10 mW per cell — the **energy-per-bit** ratio is where harmonic-compute likely wins by orders of magnitude, but this is a SEPARATE metric not addressed by Shannon entropy of the coefficient distribution.
   - **Programmability-per-bit / interpretability-per-bit.** A CPU word is opaque; a 7-vector is physically interpretable. Lower raw bandwidth but higher meaningful bandwidth — this is a qualitative advantage Shannon entropy cannot measure.

**4. Finding 44 result still stands but is measuring a different thing.** Finding 44's "median 694 bit-equiv per readout" is built from (peak_count x probe_count x log2_SNR) — that's a count of **distinguishable resolvable states in the raw spectrum**, not the entropy of the NMF-compressed 7-vector after compression. The NMF compression discards by construction (rank-7 from rank-200x N approximation), so the 7-vector entropy of 14 bits should be expected to be much lower than the raw spectrum's 694 bit-equiv. **Both numbers are correct**; they measure information density at different stages of the processing pipeline.

### Mutual information between topology pairs (top 10 at 8-bit quantization)

| A | B | I (bits) | H_A | H_B | n_pairs |
|---|---|---|---|---|---|
| bent_linear | angular_triangle | 9.21 | 9.52 | 9.72 | 1050 |
| angular_triangle | triangle | 8.87 | 9.08 | 9.07 | 630 |
| angular_triangle | trigonal_pyramidal | 8.76 | 9.48 | 8.99 | 840 |
| angular_triangle | pentagonal_bipyramid | 8.76 | 9.48 | 8.99 | 840 |
| angular_triangle | trigonal_bipyramid | 8.69 | 9.08 | 8.90 | 630 |
| bent_linear | cube_antiprism | 8.68 | 9.66 | 9.22 | 1176 |
| cube_antiprism | angular_triangle | 8.68 | 8.99 | 9.72 | 1050 |
| trigonal_bipyramid | triangle | 8.67 | 8.90 | 9.07 | 630 |
| bent_linear | cuboctahedron_ico | 8.65 | 9.75 | 9.20 | 1260 |
| bent_linear | triangle | 8.60 | 8.83 | 9.07 | 630 |

**Bottom 5** (Icosahedron dominates the bottom — n=42, very localized 7-vector):
- square_planar x Icosahedron: 1.99 bits
- dipyramid_3fold x Icosahedron: 2.12 bits
- dipyramid_5fold x Icosahedron: 2.17 bits
- heptagonal_prism x Icosahedron: 2.17 bits
- dipyramid_4fold x Icosahedron: 2.21 bits

**2,628 valid pairs total** (n >= 20). Median I = 6.15 bits, p90 = 6.72 bits.

The high MI values (top pairs ~8.5-9.2 bits) confirm that **shape-shape fingerprints are highly redundant under common drive** — same drive on different shapes produces highly correlated 7-vectors. This is the "primitive substitution" prediction from `seven_expressions_basis.md` §"Mixture, not commitment" made quantitative.

**Information-theoretic primitive substitution check**: H(angular_triangle | bent_linear) at 8-bit = H(angular_triangle) - I = 9.72 - 9.21 = **0.51 bits**. Knowing the bent_linear fingerprint at the same drive determines the angular_triangle fingerprint to within ~1.4 distinguishable states out of 1050. **Substitution is essentially noise-limited** at the 8-bit quantization for this pair.

### Compression ratio

The raw fingerprint dimensionality the NMF was trained on is 200 spectral bins x N_vertices floats. The 7-vector is rank-7. Analytical compression ratios per topology (using master.json `N`):

| Statistic | Compression ratio |
|---|---|
| min | 57.1x (tetrahedron-like N=2) |
| median | **285.7x** (matches `seven_expressions_basis.md` estimate) |
| max | 1714.3x (largest polytopes, N=60) |
| fallback (no vertex count, 3 topologies) | 28.6x (single-probe baseline) |

The 285x median empirically matches the prior estimate. **The empirical NMF reconstruction error (residual) is NOT measured in this finding** — the instance file stores only the rank-7 output, not the input spectrum. Measuring residual would require re-running NMF training with stored residual, which is out of scope for R-7's "no FDTD compute" constraint. Flagged for future R-task if reconstruction error is needed.

## Two-context interpretation

### Context A: paradigm-advantages catalog

This finding **closes Entry 2's measured-bandwidth column with an honest-negative outcome** at the originally framed (per-readout vs per-cycle) comparison: 0.22x. The catalog entry needs revision to specify which axis the advantage is claimed on. Three candidate reframings (parallel-cell, energy-per-bit, interpretability-per-bit) are surfaced above as research directions; energy-per-bit in particular is likely where the actual structural advantage lives and should be made the new Entry 2.

### Context B: NMF basis health

The marginal-entropy result (RAD, TRI, CUB ~zero in this 23,562-instance pool) is **diagnostic, not damning**. It tells us either:
1. The identity-signature filter in `behaviors_by_identity.json` selects against {RADIATE, TRIANGULATE, CUBIFY}-dominant instances, in which case the basis is fine and the catalog merely undersamples 3 of 7 axes.
2. The NMF training found 3 axes that are mathematically necessary for reconstruction but practically rarely activated, in which case a rank-4 basis (DIS, POL, FRU, CON-as-modulator) may suffice for the compiler representation, with substantial further compression beyond the analytical 285x median.

This is a **lookup item for finding 53** (or a v2 NMF retrain with rank-4 vs rank-7 reconstruction-error comparison): check the 4,268 missing instances and verify whether RAD/TRI/CUB show up there.

## Sources

- **Primary input**: `/root/rhetroiluso/websites/prometheusresearch.tech/circuit-language/data/letters/behaviors_by_identity.json` (15.9 MB, 55 identity signatures, 23,562 valid `mix_pct` instances)
- **Catalog**: `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json` (600 entries, 70 topology->N matches)
- **Basis definition**: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/physics/seven_expressions_basis.md`
- **Pre-registered claim**: `[[project_paradigm_advantages_to_formalize]]` Entry 2 (100-200x CPU clock-cycle bandwidth)
- **Companion finding**: `[[44-z3-fingerprint-info-density]]` (724-config phase-aware JJ pickle, peak-count x probe-count x log2-SNR methodology)
- **Script**: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/scripts/info_density_fingerprint.py`
- **Per-config outputs**: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/analyses/r7_info_density_fingerprint/{summary,per_topology,mi_pairs,compression}.json`

## Cross-references

- `[[project_paradigm_advantages_to_formalize]]` — Entry 2 marked **NEEDS REVISION**: the 100-200x bandwidth claim, at the originally specified per-readout-vs-per-cycle framing, fails honest-negative. Candidate replacement framings (multi-cell parallel, energy-per-bit, interpretability-per-bit) tabled for compiler-side investigation.
- `[[project_harmonic_compute_paradigm_clean_room]]` — reinforces "do not import gate-system frameworks": this finding shows the natural CPU-comparison axes (bits/cycle, bits/sec) don't capture the GWC advantage. Energy-per-bit or interpretability-per-bit may be the clean-room metric.
- `[[44-z3-fingerprint-info-density]]` — independent companion measurement at the raw-spectrum stage of the pipeline (694 bit-equiv/readout median); the 14-bit NMF-compressed result here is the **post-compression** counterpart, consistent with rank-7 lossy compression of a 694-bit-equiv input.
- `[[feedback_intellectual_honesty_first.md]]` — failed pre-registered prediction goes in prominently in the description and the body, as documented here.
- `[[gotcha_c_over_4r_heuristic_wrong]]` — does NOT apply (no FDTD here), but stylistic parallel: an estimated upper bound (c/4R; 100-200x) failed against empirical measurement; document and move on.
- `[[feedback_findings_documentation_protocol]]` and `[[feedback_analysis_documentation_protocol]]` — followed throughout (parameters table, method definitions, specific output numbers, sources, cross-references, honest-negative on pre-registered hypothesis).
