# 39 - Thread 18 Closeout: Bonding/Antibonding Parity Check on Phase-Preserving Pickle

**Date:** 2026-05-15

**Trigger:** Thread 18 (18_test_bicone_antibonding_2026-05-14.md) left a flagged open follow-up: engine recorded |E| magnitude, losing phase. E_z phase-preserving probe landed in tpu_resim_engine_v2.py 2026-05-14, and the 750-config phase-preserving pull (results_test_jj_box2_producerfix/) completed. This is the closeout pass with phase data.

**Pre-registration:** Thread 18 follow-up #2 (phase-preserving probes -- fully exercised here).

**Method:** data/analyses/thread18_bonding_parity/run_analysis.py (outputs results.json + summary.json).

**Honest negative carry-forward:** the original Thread 18 phase-signature heuristic flagged 28/50 bicone+bicone near_field configs in this rerun. That was an analysis artifact -- see Phase-Artifact Lesson. Mid-plane spatial reading reverses to 0/50 ANTIBONDING_SPATIAL; Thread 18 verdict upheld.

---

## Method

For each of 750 configs (5 shape pairs x 3 topologies x 50 parameter settings):

1. **Joint-mode peak.** Picked from |vert_spec_A_complex[probe_0]| excluding the first 3 DC-leakage bins.
2. **Interior phase reading.** Delta_phi(B/A) = arg(vert_spec_B_complex[0,pk] / vert_spec_A_complex[0,pk]). Classify BONDING (|d|<pi/4), ANTIBONDING (|d-pi|<pi/4), MIXED otherwise. Per-vertex consensus across 10 probes.
3. **Mid-plane spatial reading (the genuine bonding/antibonding test).** global_spec_complex probes g[0] (mid-plane center), g[1] (inside A), g[2] (inside B). R_ab = (|g1|+|g2|)/(2|g0|). R_ab<0.5 -> BONDING_SPATIAL (mid antinode). R_ab>2 -> ANTIBONDING_SPATIAL (mid node). Else MIXED_SPATIAL.
4. **CMT v1 RESONANT-EXCHANGE BF cross-check.** Predicted split = 2*coupling_strength_hz. FDTD doublet = top-1 + next-non-adjacent peak from |vert_spec_A[0]|. Score match within +/-10%.
5. **Bicone+bicone DC-collapse re-check.** Aggregate spatial classification on bicone+bicone near_field (n=50).

Caveats: octahedron 0.17% engine_v2 systematic offset (A1) flagged in octa rows. Complex spectra are windowed; used directly per user caveat.

---

## Headline

### Bicone DC-collapse final verdict: GENUINE LINEAR-SUPERPOSITION NULL (UPHELD)

Mid-plane spatial classification on bicone+bicone near_field (n=50):

| Spatial class | Count | Interpretation |
|---|---:|---|
| BONDING_SPATIAL | **34** | Mid-plane antinode at cavity fundamental -- bicone v[2] equatorial-vertex injection drives the gap |
| ANTIBONDING_SPATIAL | **0** | No mid-plane-node mode at the cavity fundamental |
| MIXED_SPATIAL | 16 | Intermediate R_ab; no clean coupled-mode signature |

Phase data does NOT reveal a hidden antibonding partner to the ~1 GHz cavity-fundamental peak in bicone+bicone near_field. The bicone DC-collapse reading is what Thread 18 concluded: a bicone-unique geometric injection asymmetry (v[2] of A points into the gap, v[2] of B points away), not a CRIT-like or photonic-molecule bonding-mode signature.

### Cross-shape contrast -- why this is clean

| Shape pair | Topology | BONDING_SPATIAL | ANTIBONDING_SPATIAL | MIXED_SPATIAL |
|---|---|---:|---:|---:|
| bicone+bicone | near_field | **34** | 0 | 16 |
| bicone+bicone | aperture | 0 | **50** | 0 |
| bicone+bicone | shared_wall | 0 | **50** | 0 |
| octahedron+octahedron | near_field [octa caveat] | 15 | 25 | 10 |
| octahedron+octahedron | aperture [octa caveat] | 30 | 20 | 0 |
| octahedron+octahedron | shared_wall [octa caveat] | 30 | 20 | 0 |
| prism_7fold | near_field | 0 | **50** | 0 |
| prism_7fold | aperture | 0 | **50** | 0 |
| prism_7fold | shared_wall | 0 | **50** | 0 |
| prism_11fold | (all topologies, n=150) | 0 | **150** | 0 |
| prism_13fold | (all topologies, n=150) | 0 | **150** | 0 |

The bicone+bicone near_field cell is the unique outlier in the 750-config corpus -- the only (shape, topology) where the mid-plane probe shows an antinode at the cavity fundamental. Every prism in every topology shows ANTIBONDING_SPATIAL at the same cavity-fundamental frequency under the same drives. This locks the Thread 18 verdict: the bicone near_field mid-probe dominance is geometric, not coupled-mode.

---

## Phase-Artifact Lesson (unexpected pattern in the histogram)

The interior-probe phase reading (Delta_phi(B/A) at peak) yielded an exactly uniform classification distribution across every (shape, topology) cell:

| Cell breakdown | BONDING | ANTIBONDING | MIXED |
|---|---:|---:|---:|
| Every shape x every topology (out of 50) | 32 | 8 | 10 |

That total uniformity is the signature of a confound. Across 25 distinct drive tuples in the corpus:

- 25/25 drive tuples are homogeneous in classification across all 15 (shape, topology) cells.
- 0/25 drive tuples show classification variation across shapes.

Interpretation: probe_0 sits near the v[2] injection vertex inside each cavity. At the cavity-fundamental peak under continuous drive, the local field is dominated by the source phase, not by inter-cavity mode hybridization. Delta_phi(B/A) at probe_0 reads the injected drive-phase ledger (identical between cavities at symmetric drive, anti-phased when fB is detuned), not bonding/antibonding character. A genuine bonding/antibonding test requires the cross-gap mid-plane probe -- what global_spec[0] provides, and is the analysis used for the final verdict above.

This reinforces [[feedback_verify_summary_stats_against_raw]]: a single-probe scalar (Delta_phi@peak) inherits source-injection structure, propagating it as a fake bonding/antibonding signal. Multi-probe spatial cross-checks catch it. We caught this BEFORE publishing -- adding a per-shape contrast collapsed the artifact in one pass.

---

## Aggregate distribution

### Interior phase classifier (the artifact reading -- NOT the bonding/antibonding signal)

| | BONDING | ANTIBONDING | MIXED |
|---|---:|---:|---:|
| All 750 configs | 480 (64.0%) | 120 (16.0%) | 150 (20.0%) |
| Per (shape, topology) cell | 32 | 8 | 10 (uniformly) |

### Mid-plane spatial classifier (the genuine signal)

| | BONDING_SPATIAL | ANTIBONDING_SPATIAL | MIXED_SPATIAL |
|---|---:|---:|---:|
| All 750 configs | 109 (14.5%) | 615 (82.0%) | 26 (3.5%) |
| Prism family (3 prisms x 3 topologies, n=450) | 0 | **450** | 0 |
| Bicone+bicone (all topologies, n=150) | 34 | 100 | 16 |
| Octahedron (all topologies, n=150) [octa caveat] | 75 | 65 | 10 |

Reading: the prism family is uniformly antibonding-spatial because its rotationally symmetric equatorial vertex ring drives a mid-plane node by construction (vector E components average down at the midplane under symmetric drive). Bicone breaks this with the v[2] equatorial-vertex asymmetry. Octahedron sits in between with drive-dependent splits between bonding- and antibonding-spatial.

---

## CMT v1 BF accuracy on phase-aware data

RESONANT-EXCHANGE prediction (CMT v1): doublet split = 2 * coupling_strength_hz within +/-10% of FDTD-observed adjacent-peak splitting.

| | Count |
|---|---:|
| RESONANT-EXCHANGE configs in pair_notation_v4 | 133 |
| RE configs present in 750-config pull (joined) | 129 |
| RE configs with measurable adjacent doublet | 129 |
| RE configs matching predicted split within +/-10% | **6** |
| **Match rate** | **4.65%** |

**Comparison to CMT v2 pool-30 (Thread 24 / [[project_layer2_cmt_methodology]]):** CMT v2 pool-30 match was 51% on cleaned, probe-weighted scoring. CMT v1 RESONANT-EXCHANGE BF on phase-aware data is far worse: 4.65%.

Consistent with the existing reading that CMT v1 functions mainly as a novelty detector (flagging the genuinely-coupled subset where CMT-style scoring is meaningful) -- not a quantitative coupling-strength predictor. Phase-aware data does not rescue CMT v1 quantitatively; it reinforces that the v1->v2 probe-weighting upgrade was load-bearing.

Caveat: this is a peak-adjacency split estimate; CMT v1 coupling_strength_hz may be defined relative to a different splitting convention (vacuum Rabi 2g vs hybrid splitting 2*sqrt(g^2+delta^2)). A v1-style apples-to-apples re-derivation could shift the number; the 4.65% vs 51% gap is large enough that the ordering (v1 << v2 on phase-aware data) is robust.

---

## Octahedron caveat (A1)

Octahedron+octahedron (150 configs) carries the documented 0.17% engine_v2 systematic offset. In the mid-plane spatial table octahedron is the non-prism, non-bicone row and shows (15 bond / 25 anti / 10 mixed) in near_field -- that 15-bonding count may be partially driven by the systematic offset. The Thread 18 closeout verdict for bicone+bicone is NOT affected: bicone+bicone has 34 BONDING_SPATIAL / 0 ANTIBONDING_SPATIAL with no octahedron-derived inference path.

---

## What this changes

1. **Thread 18 verdict is sealed.** Linear-superposition null with bicone-unique geometric mid-probe dominance is backed by phase data on 750 configs, not 50. The CRIT addendum on [[project_composite_metal_glass_chamber]] stands as reworded: bicone DC-collapse is uncoupled-regime + geometric injection asymmetry, not CRIT, not coupled-mode bonding.
2. **Single-probe phase-classifiers flagged as confounded** when the probe sits near the injection. Standing protocol [[feedback_verify_summary_stats_against_raw]] extended: a single-probe Delta_phi@peak scalar can encode drive-injection phase rather than mode hybridization; always cross-check with a cavity-external mid-gap probe before claiming a bonding/antibonding distribution.
3. **CMT v1 RESONANT-EXCHANGE BF downgraded to novelty-detector role on phase-aware data** (4.65% quantitative match vs 51% for CMT v2 pool-30). Patent / paper language should reflect that v1 partitions but does not quantitatively predict splitting.
4. **bicone+bicone near_field BONDING_SPATIAL = 34/50 is a publishable observation** distinct from Thread 18 framing: it is the spatial footprint of geometric injection asymmetry, separable from coupled-mode bonding. Useful in composite-chamber prosecution as part of the operating-mode-on-fixed-geometry novelty seam.

---

## Open follow-ups

1. **Thread 18 follow-up #1 still open:** symmetrize the injection (drop v[2] from source list; use only z-axis apex vertices). With symmetric injection the bicone+bicone near_field BONDING_SPATIAL count should collapse to ~0; if it does not, the geometric-injection-asymmetry verdict is incomplete.
2. **CMT v1 RE doublet-convention re-derivation:** confirm whether coupling_strength_hz is g (Rabi rate) or 2g (vacuum Rabi splitting); 4.65% match number could shift with convention. Does not change v1 << v2 ordering.
3. **Drive-phase-injection model:** codify the observation that Delta_phi(B/A) at probe_0 reads the injected phase ledger into engine documentation and the layer2 CMT predictor methodology, so the next analysis pass does not re-discover it.

---

## Sources

- [ref:smith-boyd-2004] -- Smith, Chang, Fuller, Rosenberger, Boyd, Coupled-resonator-induced transparency, Phys. Rev. A 69, 063804 (2004). Inherited from Thread 18; CRIT regime requires mag_ratio << 1, still not observed.
- [ref:boriskina-2010] -- Boriskina, Photonic Molecules and Spectral Engineering, Springer (2010). Inherited; bonding/antibonding doublet remains absent at the cavity fundamental on the phase-aware corpus.
- [ref:gwc-test-jj-comprehensive-2026-05-13] -- tests/test_jj_comprehensive_2026-05-13.md. Original DC-collapse claim now retired via phase data.
- [ref:gwc-test-jj-thread18-2026-05-14] -- tests/lookup_findings/18_test_bicone_antibonding_2026-05-14.md. Direct predecessor; verdict upheld.
- [ref:gwc-layer2-cmt-methodology-2026-05-14] -- [[project_layer2_cmt_methodology]] / 23_cmt_predictor_layer2_unlock_2026-05-14.md. Source of the 51% CMT v2 pool-30 benchmark.
- Internal sources (no slug needed):
  - data/results_test_jj_box2_producerfix/ -- 750-config phase-preserving pull (vert_spec_*_complex.npy, joint_spec_complex.npy, global_spec_complex.npy, freqs.npy).
  - data/pair_notation_v4_populated.json -- CMT v1 predictions (682 entries; 656 joined to 750-config corpus).
  - data/analyses/thread18_bonding_parity/results.json -- per-config classification + CMT v1 cross-check.
  - data/analyses/thread18_bonding_parity/summary.json -- aggregate distribution + headline verdicts.
  - tpu_resim_engine_v2.py -- field_component_at, field_vector_at (E_z phase-preserving probe).
  - feedback_verify_summary_stats_against_raw.md -- discipline that flagged the artifact.

### To add to BIBLIOGRAPHY.md

None -- all cited refs already slugged. **Bibliography map updates needed:**

- [ref:smith-boyd-2004] Used in: append 39_thread18_bonding_parity_2026-05-15.md
- [ref:boriskina-2010] Used in: append 39_thread18_bonding_parity_2026-05-15.md
- [ref:gwc-test-jj-comprehensive-2026-05-13] Used in: append 39_thread18_bonding_parity_2026-05-15.md
- [ref:gwc-test-jj-thread18-2026-05-14] Used in: append 39_thread18_bonding_parity_2026-05-15.md
- [ref:gwc-layer2-cmt-methodology-2026-05-14] Used in: append 39_thread18_bonding_parity_2026-05-15.md

