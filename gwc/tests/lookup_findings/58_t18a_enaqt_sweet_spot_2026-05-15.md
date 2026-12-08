---
name: 58-t18a-enaqt-sweet-spot
description: "T-18A FALSIFIES classical-ENAQT in T-13 pilot data. Only 3/36 (8.3%) of η-vs-decoh curves show an intermediate peak — far below the pre-registered 30% threshold. 8 of 9 shapes give monotone-decay curves (η maximal at decoh=0.10, lowest loss); the lone exception is 16-cell, whose η is effectively flat at ~0.288 across all 21 decoh levels with peak position dominated by ~1e-5 numerical noise. By drive K: K=2 0/9, K=3 1/9, K=5 1/9, K=8 1/9 intermediate peaks. Honest-negative: in the Drude-loss-FDTD substrate with center injection + boundary readout, lowering decoherence monotonically wins. The FMO idiom (dephasing breaks coherent trap, restoring transport) does not appear classically in this geometry/probe layout."
metadata:
  node_type: finding
  type: analysis
  status: FALSIFIED
---

## Scope

T-18A pre-registered hypothesis: FMO-style ENAQT has a classical analog
in the GWC Drude-loss FDTD substrate. Pre-registered falsifier: < 30 %
of (shape, drive_K) curves show an intermediate-decoherence peak in
energy-transfer efficiency. Read-only analysis of T-13 pilot (756 OK
configs); no new simulations.

## Parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Analysis date | 2026-05-15 | this session |
| Script | `scripts/t18a_enaqt_sweet_spot_analysis.py` | this finding |
| Data root | `data/t13_pilot_results/` (366 MB local mirror of BOX-2 `cipher_v12/fdtd_results_t13_pilot/`) | pilot pull this session |
| Configs evaluated | 756 (10 shapes × 4 K × 21 decoh, minus 84 status=skip bent_linear) | T-13 producer |
| Shapes (status=ok) | 9 | Tetrahedron, Octahedron, Pentagonal Bipyramid, Square Antiprism, Icosahedron, Cuboctahedron, Heptagonal Prism, 16-cell, tetra_sp3_distorted |
| Curves per pair | 21 decoh points | 0.10, 0.12, …, 0.50 in steps of 0.02 |
| Drive contexts | K ∈ {2, 3, 5, 8} (drive_idx 0,1,2,3) | T-13 producer DRIVE_CONTEXTS |
| Drive injection | central Gaussian-spread 3×3×3 + sample probes at 0.85·R from origin along vertex directions | T-13 producer §`run_one` |
| n_probes per shape | 4–12 (= N_vertices) | per-config meta |
| Steady-state window | back half of time series (idx 375 .. 750 of n_samples=750) | committed up-front in script docstring |
| Donor energy | `sum_t |E_global_z(t)|^2` over steady-state window | committed |
| Acceptor energy | `mean_p sum_t (Ex^2 + Ey^2 + Ez^2)_p(t)` over steady-state window | committed |
| Efficiency η | `acceptor / donor` | committed |
| Peak detection | smoothed (3-pt box) argmax across 21 decoh indices | committed |
| Intermediate-peak rule | smoothed argmax ∈ [1, 19] (endpoints excluded) | committed |
| Falsifier threshold | < 30 % intermediate peaks ⇒ ENAQT classical falsified | pre-registered |

## Method — definitions

**Donor / acceptor.** Because the T-13 producer drives at the cavity
center (Gaussian-spread injection over a 3×3×3 stencil around grid
center) and reads at the 0.85·R vertex probes, the natural FMO map is:

- donor (drive site / "cavity A") ↔ central grid cell, available as
  the persisted `global_field_E_ez` scalar time series;
- acceptor (transport target / "cavity B") ↔ vertex probes at boundary,
  available as `vert_field_E` (N_probes, N_samples, 3).

There is no separate cavity B in T-13 pilot, so the metric measures
center→boundary transfer inside one cavity. This is the same FMO idiom
(directed transport across a substrate with dephasing); we drop the
two-cavity literal and keep the transport-with-dephasing physics.

**Steady-state window.** The producer simulates 3000 FDTD steps,
sampling every 2 → 1500 samples in-buffer, downsampled to 750 for
persistence. The transient launch dominates the first half; the back
half is taken as steady state. This is the only choice made post-hoc
beyond what the assignment specified; it is consistent with standard
FMO transport-efficiency conventions.

**Probe-geometry robustness.** Mean over all probes (not max, not any
single port) so the metric is invariant to which vertex happens to land
on a node vs an antinode. Probes always sit at fractional 0.85 of the
cavity radius along the vertex directions — no preferred axis.

**Smoothing.** 3-point box (1/3, 1/3, 1/3), edge-repeated. Mild
de-noising sufficient to avoid argmax flipping on local-pair-of-neighbour
jitter. Smoothing was committed before peak detection (script comment
+ docstring); not tuned to find peaks.

**Intermediate vs endpoint.** Pre-registered: peak at idx 0 (= decoh
0.10, lowest in sweep) or idx 20 (= decoh 0.50, highest) is "monotone /
endpoint"; anything in [1,19] is "intermediate."

## Findings — exact numbers

### Overall

| Field | Value |
|---|---|
| n_curves total (= shapes × drives, all complete) | 36 |
| n_curves with intermediate peak | 3 |
| **fraction_intermediate** | **8.33 %** |
| Pre-registered threshold | 30 % |
| **Hypothesis status** | **FALSIFIED** (8.33 % « 30 %) |

### By drive K

| K (drive_idx) | n_curves | n_intermediate | frac | n_monotone_down | n_monotone_up | median_peak_idx | median_peak_decoh |
|---|---|---|---|---|---|---|---|
| 2 (idx 0) | 9 | 0 | 0.0 % | 8 | 1 | 0 | 0.10 |
| 3 (idx 1) | 9 | 1 | 11.1 % | 8 | 0 | 0 | 0.10 |
| 5 (idx 2) | 9 | 1 | 11.1 % | 8 | 0 | 0 | 0.10 |
| 8 (idx 3) | 9 | 1 | 11.1 % | 8 | 0 | 0 | 0.10 |

The one "monotone_up" entry is 16-cell at K=2 (peak at idx 20); the
three "intermediate" entries are 16-cell at K=3 (idx 19), K=5 (idx 19),
K=8 (idx 4). 16-cell is the sole shape contributing to the 8.3 %.

### By shape

| Topology | n_curves | n_intermediate | frac | median_peak_idx | median_peak_decoh |
|---|---|---|---|---|---|
| Tetrahedron | 4 | 0 | 0 % | 0 | 0.10 |
| Octahedron | 4 | 0 | 0 % | 0 | 0.10 |
| Pentagonal Bipyramid | 4 | 0 | 0 % | 0 | 0.10 |
| Square Antiprism | 4 | 0 | 0 % | 0 | 0.10 |
| Icosahedron | 4 | 0 | 0 % | 0 | 0.10 |
| Cuboctahedron | 4 | 0 | 0 % | 0 | 0.10 |
| Heptagonal Prism | 4 | 0 | 0 % | 0 | 0.10 |
| tetra_sp3_distorted | 4 | 0 | 0 % | 0 | 0.10 |
| **16-cell** | 4 | **3** | 75 % | 19 | 0.48 |

### Eta magnitudes & curve shapes (audit)

Two regimes appear in the raw η data:

1. **3D convex shapes (8 of 9)**: η ∈ [3·10⁻¹⁰, 1.2·10⁻⁷], monotonically
   *decreasing* with decoh on every curve. Example, Tetrahedron K=2:
   `eta = 3.06e-08, 2.34e-08, 1.85e-08, 1.50e-08, …, 1.65e-09`. The
   range fraction (max−min)/max is 0.91–0.998 across these 32 curves —
   the dynamic range is genuine, not numerical. Decoherence strictly
   hurts boundary transport.

2. **16-cell** (4D cross-polytope, distortion=0): η ≈ 0.288 to within
   ~10⁻⁵, essentially flat across all 21 decoh levels. The smoothed
   argmax positions (idx 4, 19, 19, 20 for K=8, K=5, K=3, K=2) are
   noise-dominated: the range fraction is 0.0001–0.00006, so the
   "intermediate peak" classifier fires but the peak height above the
   curve baseline is invisible.

Both regimes argue against classical ENAQT. Regime 1 says decoherence
is straightforwardly harmful. Regime 2 says decoherence is effectively
neutral — the cavity already saturates at the same value regardless of
Drude loss.

### Why the 16-cell anomaly is not evidence FOR ENAQT

The 16-cell intermediate-peak classification is a label artefact:

- η_min / η_max range fraction is 0.0001 (K=2), 0.00006 (K=3), 0.00006
  (K=5), 0.00005 (K=8). The peak above the baseline is in the fifth
  decimal place.
- Drive amplitude varies by a factor of ~2 across K (drive_freq goes
  from 1.5 GHz to 2.99 GHz) yet steady-state η stays clamped at 0.2878
  → cavity saturation, not directed transport.
- Compare to 3D shapes where the range fraction is ≥ 0.9: there's a
  real signal in those, and it points the wrong way.

Honest reading: 16-cell needs follow-up to characterize *why* it
saturates flat, but the 8.3 % intermediate-peak rate including 16-cell's
ambiguous classification is well below threshold either way.

## Hypothesis outcome

### Pre-registered falsifier — TRIGGERED

8.33 % of (shape, drive_K) η-vs-decoh curves show an intermediate peak.
Threshold for support was ≥ 30 %. **FALSIFIED.**

### What the data shows instead

For every 3D convex shape in the pilot, transport efficiency is
strictly monotone-decreasing in decoherence. The FMO mechanism (dephasing
breaks a coherent trap) does not have an observable classical
counterpart in this substrate / probe layout. The 16-cell exception is
a flat-saturation regime, not an intermediate peak.

## Two-context interpretation

### Context A — ENAQT is genuinely classical-substrate-irrelevant

The FMO mechanism may rely specifically on quantum coherence between
exciton states (vs single-electron-density propagation) and on the
chromophore-bath structure with discrete vibrational modes. A
continuum Drude-loss medium with a single point drive may simply not
exhibit the trap-breaking dynamics ENAQT needs. The negative result
here is consistent with FMO needing *quantum* dephasing of multi-state
superpositions, not classical loss.

### Context B — The metric and/or geometry hides an ENAQT signature

Two structural choices could mask an effect that nonetheless exists:

1. Center→boundary transport in a single cavity is a different problem
   from cavity-A → cavity-B transport in a coupled system. The user's
   original framing mentioned cross-cavity transfer; the T-13 pilot is
   single-cavity. A two-cavity follow-up (T-14 or T-19-class) with
   independent injection at A and integrated readout at B would be the
   true cross-cavity ENAQT test. The 16-cell saturation is a hint that
   a different observable (e.g. center-vs-boundary phase relation, not
   integrated energy) could carry a signal the energy-ratio metric
   washes out.
2. The Drude loss in this engine sets the dephasing scale via `duty`
   (1 − decoh). The decoh range 0.10–0.50 may be off the FMO-analogous
   sweet spot — too coarse a sweep, or starting already past the
   coherent-trap regime. The fact that η is *highest* at decoh=0.10
   (the lowest in the sweep) is consistent with the sweet spot, if it
   exists, sitting at decoh < 0.10 (below sweep floor).

These are honest alternatives; this finding does NOT redefine the
metric to chase either. T-13 was the agreed-upon pilot; the metric was
committed up front; the answer is "no classical-ENAQT signature on the
geometry the producer actually exposed." Follow-ups can address Context
B with new sims; this finding stops here.

## Limitations

1. **Single-cavity substrate.** As above, this is not the literal
   two-cavity FMO geometry. The hypothesis-as-stated allowed the
   substitution (donor=center, acceptor=boundary) on physics grounds.
   A coupled-cavity producer would be needed to falsify ENAQT in the
   strictest A→B sense.
2. **decoh ∈ [0.10, 0.50] is the producer's range.** The classical
   ENAQT analog might sit at decoh < 0.10 (the η-curves are still
   declining at idx=0); a finer-grained sweep below 0.10 would
   characterize that boundary. Cannot be done without re-running.
3. **3 of 9 shapes are coplanar / near-coplanar in 4D** (Pentagonal
   Bipyramid, Heptagonal Prism, …); the cavity-mask `coplanar_fix`
   path is invoked for some. These cases still produce monotone-decay
   η-curves like the rest, so the conclusion is robust to this engine
   detail.
4. **n_curves = 36** is small for stratified conclusions. Per-K
   breakdown rests on 9 curves each; the 1/9 intermediate-peak rate in
   K=3/5/8 is entirely the 16-cell. Removing 16-cell drops the overall
   fraction to 0/32 = 0 %.
5. **No estimate of the sweet-spot location** is computed (because no
   intermediate peak exists outside noise). If a future re-run produces
   the signature, this script can be re-used with the same metric.

## What this implies for next steps

1. **Do not promote classical-ENAQT to a working model.** The pilot
   data does not support it. Cipher / GWC framings can drop the FMO
   analog as a load-bearing assumption.
2. **Two-cavity coupled-mode producer (T-19 candidate).** If the user
   still wants to test ENAQT in this substrate, the right shape is
   coupled cavities A and B with independent injection at A and an
   integrated detector at B. T-14 producer machinery (R-12 / R-13 axes)
   is the natural place to fold this in if it's pursued.
3. **The 16-cell flat-saturation regime is interesting on its own.** η
   ≈ 0.288 ± 10⁻⁵ across 21 decoh levels and 4 drive contexts is an
   anomaly worth a separate look: what makes the 4D cross-polytope
   cavity *decoherence-insensitive*? Cross-references R-15 homo-pair
   work and the 16-cell entries in master.json (id 414).
4. **All other 3D cavities prefer low decoh.** This is consistent with
   the prevailing GWC paradigm (resonance lives in low-loss, crystalline
   substrates); decoherence is a sink not a sweet spot.

## Sources

- Data: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/t13_pilot_results/` (366 MB; mirror of BOX-2 `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_t13_pilot/`, pulled 2026-05-15).
- Producer: `/root/tpu_resim_2026_05_09/test_t13_comprehensive_sweep.py` on BOX-2 (single-cavity, center injection, vertex probes).
- Analysis script: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/scripts/t18a_enaqt_sweet_spot_analysis.py`.
- Outputs: `analyses/t18a_enaqt_efficiency_long.json`, `analyses/t18a_enaqt_peaks_by_curve.json`, `analyses/t18a_enaqt_summary.json`.
- T-13 description: `tests/test_t13_description.md` (pre-registration of producer).
- FMO ENAQT references collected here:
  - `[ref:rebentrost-mohseni-aspuru-guzik-2009]` (canonical ENAQT in FMO; Spec/Cir analysis of optimal dephasing window).
  - `[ref:plenio-huelga-2008]` (dephasing-assisted transport in networks).
  - `[ref:fmo-engel-2007]` (long-lived quantum coherence in FMO, the original measurement).
- Companion gotcha: `[[gotcha_c_over_4r_heuristic_wrong]]` (drive frequency in T-13 is the c/(4R) heuristic × τ_K; downstream re-anchor to F_TRUE doesn't change this finding because the metric is structural across decoh, not absolute frequency).

## Cross-references

`[[feedback_intellectual_honesty_first]]` (this finding is reported as a
clean falsification, not buried or reframed), `[[feedback_findings_documentation_protocol]]` (per-doc reproducibility + sources), `[[feedback_analysis_documentation_protocol]]` (parameter table + method defs + specific numbers + provenance + two-context). Related: finding 56 (FDTD compat metric, similar single-cavity / cross-cavity framing distinction), R-13 finding 59 (companion analysis on the same dataset), `[[project_gwc_state_of_project_2026-05-14]]` (this is a load-test of the FMO-classical-analog framing that has been circulating in plasma / harmonic-compute discussions; result: drop it).
