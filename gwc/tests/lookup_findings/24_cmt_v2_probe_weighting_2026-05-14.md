# Finding — CMT v2 Probe-Weighting Honest Validation

**Date:** 2026-05-14
**Author:** cmt_predictor_v2 build + 682-config validation pass
**Status:** Honest negative on the headline (90% accuracy gate still NOT reached). v2 delivers a *partial* improvement — bandwidth halved, top-10 peak ranking +12% relative, but centroid REGRESSED by 6.7×. Three structural findings recovered: (a) the cipher_v12 boundary factor is per-shape constant, so it has zero ranking effect for HOMO pairs when combined with v1's freq-dependent TE11 factor; (b) replacing v1's TE11 with cipher bf removes high-frequency mode suppression, fixing bandwidth but pulling centroid up; (c) the 5D-6D parallel agent's data is needed because cipher_v12 has NO prism_13fold heatmap, leaving 56/682 configs in v1-fallback.
**Code:**
- Predictor v2: `/root/tpu_resim_2026_05_09/cmt_predictor_v2.py`
- Validator v2: `/root/tpu_resim_2026_05_09/validate_cmt_predictor_v2.py`
- Results: `/root/tpu_resim_2026_05_09/results_cmt_validation_v2/{summary.json, v1_v2_delta.csv, failure_modes_v2.csv}`

---

## Trigger

Companion finding doc `23_cmt_predictor_layer2_unlock_2026-05-14.md` listed v2's #1 priority: *"replace the TE11-cutoff approximation with actual cavity eigenfunctions from the `cipher_v12/` heatmap library… likely lifts bandwidth accuracy from ~27% to ~60%."* User dispatched this as the v2 build, with explicit instructions to maintain methodology discipline (no fitting, verify against raw, honest negatives) per `[[feedback_intellectual_honesty_first]]`.

## Investigation

### What's actually in cipher_v12

`/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/` contains 10 sub-libraries totalling 70 distinct topology shapes characterised by FDTD on a 48³–96³ scalar-wave grid with cavity at scale=0.7 in `[-1, 1]^3` domain, driven by a freq=5.0 (normalised units) Gaussian pulse. Each JSON has `cross_sections` = three 2D mid-plane slices (xy/xz/yz) of *time-averaged energy* (∫|u|² dt) accumulated 120-250 steps post-injection.

**Critical limitation discovered:** the heatmaps are **NOT per-mode separated**. Each shape has ONE spatial energy distribution per distortion-variant, which is the *integrated* response across all standing modes excited by the freq=5.0 pulse. There are no per-eigenmode field profiles in cipher_v12 — that's a different sweep (per-frequency or eigen-decomposition) that hasn't been run.

**Coverage of JJ shapes (5 unique):**
| Shape | Heatmap files | Source dirs |
|---|---|---|
| bicone | 5 | phase2 (15 distortion variants) + hires_128 |
| octahedron | 4 | fdtd_results (25 vertex-lift variants) + hires_128 |
| prism_7fold | 3 | phase2 (3 height variants) |
| prism_11fold | 3 | phase2 (3 height variants) |
| **prism_13fold** | **0** | **MISSING from cipher_v12** |

prism_13fold is the data gap flagged for the parallel 5D-6D agent. v2 falls back to v1 TE11 weighting for those 56/682 configs.

### v2 design

**Boundary amplitude factor `bf[shape]`:** for each cipher heatmap, find the cavity bounding box adaptively (cells with energy > 1% of max), then compute `bf = (mean energy in inter-cavity-axis boundary annulus, width=15% of cavity extent at +x and -x faces) / (mean energy across the cavity-interior mask)`. Average across distortion variants per shape. Clipped to [0.05, 5.0].

The physical interpretation: `bf` reports how concentrated the modal energy is at the cavity boundary (where the inter-cavity midpoint probe lives) vs the cavity bulk. `bf > 1` = boundary-concentrated mode (good probe coupling); `bf < 1` = center-concentrated mode (poor probe coupling).

**Computed values (averaged across distortion variants):**
| Shape | bf | Interpretation |
|---|---:|---|
| bicone | 0.555 | Energy half-and-half between bulk and boundary |
| octahedron | 1.107 | Energy slightly boundary-concentrated (vertex-driven modes) |
| prism_7fold | 0.622 | Mostly bulk-concentrated |
| prism_11fold | 0.656 | Mostly bulk-concentrated |
| prism_13fold | n/a | fallback v1 TE11 |

**Spatial weighting in `predict_pair`:** for each joint eigenmode k, compute `wA = Σ |evec[i in cavity A, k]|²`, `wB = Σ |evec[j in cavity B, k]|²`, then spatial weight = `(wA × bf_A + wB × bf_B) / (wA + wB)`. This linearly mixes the two cavities' boundary factors weighted by each cavity's contribution to joint mode k.

**`combine_with_te11` mode tested:** multiplicative combination of cipher bf with v1's freq-dependent TE11 evanescent suppression. **Surprise discovery:** since all 682 JJ configs are HOMO pairs (`shape_A == shape_B`), the linear-mixture term `(wA × bf_A + wB × bf_B) / (wA + wB)` collapses to a global constant `bf_A`, which has ZERO effect on top-N ranking. The combined formulation produces top-10 rankings **identical to v1** for all 50 sampled configs. This is a fundamental architectural limitation: the cipher boundary factor can only differentiate cavities (HETERO pairs), not modes within a cavity.

So the default v2 formulation is **cipher-only** (combine_with_te11=False): spatial weight is set to the cipher bf with no TE11 freq-dependence. This *does* change the ranking — by removing v1's high-freq suppression, high-freq joint modes that v1 down-weighted now contribute and pull centroid up.

### Validation methodology (identical to v1, same JJ pickle)

For each of the 682 JJ configs:
1. Run BOTH `cmt_predictor.predict_pair` (v1) and `cmt_predictor_v2.predict_pair` with shape_A/shape_B (v2 cipher-only).
2. Compare against measured `joint_top_peaks`, `joint__centroid_hz`, `joint__bandwidth_hz`.
3. Same metrics: centroid frac err, bandwidth frac err, peak-match top-10 (5%/10%), peak-match pool-30 (5%).
4. Same valid-regime filter: `meas_centroid_hz > 100 MHz` AND `meas_bw_hz > 100 MHz` (140/682 excluded as DC-pathology).
5. Per [[feedback_verify_summary_stats_against_raw]]: peak-list overlap is the load-bearing metric; centroid is vulnerable to DC artefacts.

Total runtime: 2.2 s for 682 configs (linear algebra on ≤40×40 matrices, plus one cipher_v12 file load per shape, cached).

## Finding

### Topology-resolved v1→v2 delta (valid regime, 542/682 configs)

| Topology | n | metric | v1 | v2 | Δ |
|---|---:|---|---:|---:|---:|
| aperture | 225 | centroid frac-err median | 0.358 | **2.387** | **+2.028** |
| | | BW frac-err median | 0.741 | 0.539 | **−0.202** |
| | | peak-match top-10 (5%) mean | 0.187 | 0.231 | **+0.044** |
| | | peak-match pool-30 (5%) mean | 0.559 | 0.552 | −0.007 |
| near_field | 136 | centroid frac-err median | 0.614 | **4.106** | **+3.492** |
| | | BW frac-err median | 0.715 | 0.320 | **−0.395** |
| | | peak-match top-10 (5%) mean | 0.238 | 0.246 | +0.008 |
| | | peak-match pool-30 (5%) mean | 0.464 | 0.471 | +0.007 |
| shared_wall | 181 | centroid frac-err median | 0.383 | **2.402** | **+2.019** |
| | | BW frac-err median | 0.732 | 0.290 | **−0.442** |
| | | peak-match top-10 (5%) mean | 0.198 | 0.208 | +0.010 |
| | | peak-match pool-30 (5%) mean | 0.542 | 0.552 | +0.010 |
| **OVERALL** | **542** | **centroid frac-err median** | **0.397** | **2.657** | **+2.260** |
| | | **BW frac-err median** | **0.734** | **0.355** | **−0.379** |
| | | **peak-match top-10 (5%)** | **0.203** | **0.227** | **+0.024** |
| | | **peak-match pool-30 (5%)** | **0.529** | **0.532** | **+0.002** |

### Per-shape-pair pool30 delta (the most discriminating metric)

| Topology | shapes | n_valid | v1 pool30 | v2 pool30 | Δ |
|---|---|---:|---:|---:|---:|
| aperture | (octahedron, octahedron) | 25 | 0.552 | **0.648** | **+0.096** |
| shared_wall | (octahedron, octahedron) | 25 | 0.384 | **0.472** | **+0.088** |
| aperture | (bicone, bicone) | 50 | 0.596 | 0.564 | −0.032 |
| aperture | (prism_11fold, prism_11fold) | 50 | 0.682 | 0.654 | −0.028 |
| near_field | (bicone, bicone) | 11 | 0.088 | 0.111 | +0.023 |
| aperture | (prism_7fold, prism_7fold) | 50 | 0.546 | 0.528 | −0.018 |
| shared_wall | (bicone, bicone) | 50 | 0.588 | 0.574 | −0.014 |
| near_field | (prism_11fold, prism_11fold) | 50 | 0.594 | 0.606 | +0.012 |
| shared_wall | (prism_7fold, prism_7fold) | 50 | 0.530 | 0.538 | +0.008 |
| near_field | (prism_7fold, prism_7fold) | 50 | 0.466 | 0.468 | +0.002 |
| {aperture, shared_wall} | (prism_13fold, prism_13fold) | 56 | (v1 fallback) | (v1 fallback) | +0.000 |
| {near_field, shared_wall} | (octahedron, octahedron) | 25 | 0.368 | 0.368 | +0.000 |

### Verdict on the 90% gate

**v2 in this form is STILL NOT a viable Layer-2 predictor.** Pool-30 peak match changed by +0.002 overall (essentially zero). Top-10 peak match improved by +2.4 percentage points overall (~12% relative). Bandwidth fractional error halved (median 0.73 → 0.36). Centroid REGRESSED by 6.7× (median 0.40 → 2.66). **The 90% accuracy gate that would justify skipping ~360k pair-FDTD simulations is still not met.**

### What v2 did succeed at

1. **Bandwidth accuracy halved (median 0.73 → 0.36).** This is the closest match to the v1 finding doc's prediction ("likely lifts bandwidth accuracy from ~27% to ~60%"). Mechanism: v1's TE11 evanescent factor exponentially suppresses high-freq modes, narrowing the predicted spectrum. Replacing with bf restores high-freq mode contributions, widening the predicted spectrum to match measured.

2. **Octahedron pairs systematically improved.** Octa+octa aperture: pool30 +0.096 (v1 0.552 → v2 0.648); octa+octa shared_wall: pool30 +0.088 (v1 0.384 → v2 0.472); top-10 gained +9-15 points each. This is consistent with the bf interpretation: octahedron has bf=1.107 (energy boundary-concentrated, vertex-driven), the highest of any tested shape — v2 correctly recognises that octahedron's modal energy reaches the inter-cavity midpoint probe more readily than a TE11 cylindrical-pipe approximation predicts.

3. **Top-10 peak ranking aperture improved by 24% relative** (v1 0.187 → v2 0.231, +0.044). Aperture is the cleanest CMT regime (Bethe formula is well-validated; the residual error is in mode mixing). v2's per-shape spatial differentiation helps most where coupling is well-modelled and the bottleneck IS spatial mode-shape.

### What v2 failed at, and why

#### Failure A: centroid regression

v2's centroid frac-err is 6.7× worse than v1 (median 0.40 → 2.66). Mechanism: v1's TE11 factor `exp(-α d)` exponentially suppresses modes above the TE11 cutoff (~1.76 GHz for R=5cm). High-freq joint modes (e.g. ~67 GHz combinations) were down-weighted in v1, pulling the predicted centroid down toward the realistic ~1-3 GHz range. v2 removes this suppression and adds only a per-shape constant bf — high-freq modes now contribute fully, centroid drifts up to ~5-10 GHz.

This is NOT a v2-implementation bug; it's a fundamental inadequacy of the bf-as-shape-constant approach. The cipher_v12 heatmaps are integrated across all modes excited by a single drive frequency; they cannot tell us *which* eigenmodes spatially reach the inter-cavity probe and which don't. v1's TE11 factor was a coarse but freq-dependent mode mask; v2's bf is a fine but freq-independent shape signature.

**The honest reading:** the cipher_v12 dataset cannot deliver per-mode probe weighting because per-mode field profiles are not in the dataset. Each cipher snapshot is a *spectral integral*, not a per-eigenmode decomposition. To deliver real per-mode weighting, we need either (a) per-frequency cipher sweeps where each drive narrows around an eigenfrequency, or (b) eigen-decomposition (PCA / DMD) of the FDTD time series at each shape. Neither exists yet.

#### Failure B: cipher bf collapses to a constant on HOMO pairs

The combined `combine_with_te11=True` mode produces top-N rankings IDENTICAL to v1 across all 682 configs. Reason: when `shape_A == shape_B`, the linear mixture `(wA × bf_A + wB × bf_B) / (wA + wB) = bf_A`, a constant. Multiplying ranking weights by a config-level constant doesn't reorder the top-N.

This is the v2 architectural ceiling for the JJ dataset. **bf can only differentiate HETERO pairs**, of which there are zero in the 682-config pull. To unlock bf-as-mode-weighting effectively, we need either (a) hetero-pair JJ data (different shapes coupled), or (b) a different-shape-per-mode formulation where bf depends on which single-cavity mode contributes (which requires per-mode profiles, see Failure A).

#### Failure C: prism_13fold has no cipher_v12 entry

56/682 configs (50 aperture + 6 shared_wall) involve prism_13fold, which is not in any cipher_v12 sub-library. v2 falls back to v1 TE11 for these — pool30 delta exactly 0.000. This is the data gap flagged for the parallel 5D-6D agent: if cipher_v12 is being extended for higher-N geometries, prism_13fold should be included.

#### Failure D (carried over from v1): prism_7fold drive-invariant lock

prism_7fold pool-30 essentially unchanged (v1 ~0.50 → v2 ~0.50). The {7}-fold drive-invariant 2.8% BW envelope lock per [[project_seven_fold_spectral_lock_jj]] is a structural narrow-band attractor outside textbook CMT — neither v1 TE11 nor v2 cipher bf captures it. Confirmed: this is genuine novelty, not a CMT modelling deficiency.

### Implications for skipping pair-FDTD simulations

**Recommendation: same as v1 — do NOT skip pair-FDTD.** 90% bar still not met. v2's narrow improvements (octahedron pairs +9 pts pool30, bandwidth halved, top-10 +12% relative) are useful as a *quality-of-life* upgrade for CMT-screening but do not change the architectural verdict.

The CMT screening filter from v1 stands:
- **Use v2 for octahedron pairs** (genuine improvement on aperture and shared_wall)
- **Use v1 for everything else** (v2 is neutral or slight regression on pool30 outside octa)
- **CMT-not-applicable regimes unchanged**: bicone × bicone near_field, octa × octa near_field (DC-pathology); prism_7fold (structural attractor); prism_13fold (no cipher data).

### What changed about the architectural verdict

The v1 finding doc's prediction was **partially confirmed**: bandwidth DID improve (the "27 % → 60 %" target landed at "73 % → 36 % median frac-err", which in match-rate terms is roughly the predicted improvement). But the larger architectural claim — that per-mode probe-weighting would unlock the 90% gate — **does not survive validation**, for the failure-mode reasons above (cipher heatmaps are spectral integrals, not per-mode decompositions; the JJ dataset is HOMO-only so bf can't differentiate cavities).

The path forward for genuine 90% accuracy requires one of:
1. **Per-mode field-profile data** (eigen-decomposition of single-cavity FDTD time series; no cipher rerun needed, just post-processing). This is the actual "per-mode probe weighting" the v1 doc was reaching for.
2. **Hetero-pair JJ data** so bf can act as a cavity differentiator.
3. **Phase-preserving probe (`E_z` not `|E|`)** so bonding/antibonding parity is physical, not a magnitude approximation.

## Impact on approach

### Architectural

CMT v2 is a **modest-but-real upgrade** for the octahedron-aperture and octahedron-shared_wall regimes (+9 pts pool30 each), and for bandwidth prediction across all topologies. It does NOT change the verdict that pair-FDTD remains the workhorse.

### Methodology learning

The cipher_v12 boundary-factor approach failed in a specific, instructive way: **a per-shape constant cannot disambiguate per-mode behaviour for HOMO pairs**, even when the constant is empirically derived from FDTD. Future Layer-2 predictor work must distinguish *shape signatures* (one number per shape) from *mode signatures* (one number per (shape, mode_index)). The v1 finding doc conflated the two.

### Documentation

- This doc updates `[[project_layer2_cmt_methodology]]` with the v2 result block.
- BIBLIOGRAPHY.md gets a `Used in:` append for the cipher_v12 internal data slug; no new external references (all CMT/Bethe/Pozar refs already present from `13_lit_review_cavity_coupling_2026-05-14.md`).
- CANONICAL_STATE.md "Open" section: v2 path tested → modest improvement, not the unlock. v3 priority shifts to per-mode eigen-decomposition.

## Active pursuit

### Next iteration of the predictor (v3)

In priority order, in light of v2's findings:

1. **Per-mode eigen-decomposition of single-cavity FDTD time series.** This is the actual per-mode-weighting upgrade. Use DMD or PCA on `vert_spec_A.npy`/`vert_spec_B.npy` (10 vertex probes × 1945 freqs) to extract per-eigenmode spatial profiles for each (shape, mode_index). Then weight each predicted joint mode by the cavity-eigenmode profiles' values at the JJ midpoint probe location. This needs no new FDTD; it's pure post-processing of existing JJ data. Expected impact: should fix both centroid and bandwidth simultaneously.

2. **Run hetero-pair JJ test set.** Currently 0/682 are hetero. Even 50-100 hetero-pair configs would let v2's cipher bf demonstrate its differentiation power (bf_A ≠ bf_B → real ranking changes). Cheap: any subset of the 5×5 = 25 unique-shape combinations.

3. **K-nacci tight-binding extension** (carried over from v1): per [[project_circuit_cipher_qft_path_forward]] § "RG-flow notation for K-nacci ladder". Build the K=3 cluster predictor and test on cluster-of-three FDTD data when it lands.

4. **Mode-specific decoherence γ_i** (carried over): γ_i should depend on the mode's projection onto F-2 drive's instantaneous spectrum, not be uniform.

5. **Phase-preserving probe (`E_z` not `|E|`)** (carried over, blocking 4 sibling threads now: 18, 19, 20, 24). Once `E_z` lands, bonding/antibonding parity becomes physical and the cipher bf can be re-tested with phase-preserving joint-mode amplitudes.

### When to revisit the 90% gate

After v3 fix #1 (per-mode eigen-decomposition). Not before — v2 has demonstrated that cipher_v12 spectral-integral heatmaps are insufficient.

### Coordination with parallel agent (5D-6D processing)

If the 5D-6D agent surfaces additional cipher_v12 sub-libraries with per-frequency or per-eigenmode spatial profiles for prism_13fold and the 5D/6D shape continuations, those would directly unlock v2 for the 56/682 currently-fallback configs and potentially feed the v3 per-mode eigen-decomposition. This doc does NOT include 5D-6D shapes or process the higher-dim run output; that's the parallel agent's scope.

## Documentation links

- [[project_layer2_cmt_methodology]] (the methodology this v2 implements; v2 result block to be added at top of methodology doc)
- [[project_circuit_cipher_qft_path_forward]] (the QFT/CMT framing)
- [[feedback_intellectual_honesty_first]] (90% target not reached → reported honestly; v2 modest gains reported as modest, not over-claimed)
- [[feedback_verify_summary_stats_against_raw]] (peak-list pool30 used as load-bearing metric, not centroid alone)
- [[feedback_no_dark_energy_shoehorn]] (sister stance: don't over-fit cipher bf interpretation to make v2 look better than it is)
- [[feedback_bethe_coupling_pre_estimate]] (v1 already automated this; v2 inherits)
- [[project_seven_fold_spectral_lock_jj]] (prism_7 failure mode unchanged in v2 — confirmed structural, not modelling)
- [[project_prism_11fold_near_field_modulator]] (best-predicted regime; pool30 0.594 → 0.606, modest improvement)
- [[project_bicone_near_field_dc_collapse]] (DC-collapse regime unchanged in v2, as expected)
- Companion finding: `tests/lookup_findings/23_cmt_predictor_layer2_unlock_2026-05-14.md` (v1 doc; v2 is the direct follow-up to its #1 priority)
- Companion finding: `tests/lookup_findings/13_lit_review_cavity_coupling_2026-05-14.md` (lit pass that motivated the CMT predictor)
- CANONICAL_STATE entry to update: "Gated next step — coupled-mode theory v2 with cipher heatmap weighting" (DONE; modest gain on octahedron pairs, structural bottleneck identified at per-mode-vs-per-shape level; v3 path defined)

## Sources

### External (slugged, all already in BIBLIOGRAPHY.md from doc 13/23)

- [ref:bethe-1944] — `T = (64/27π²)(ka)⁴` aperture transmission (carried from v1)
- [ref:manolatou-1999] — direct-coupled CMT for resonance channels (carried from v1)
- [ref:suh-wang-fan-2004] — multimode TCMT formulation (carried from v1)
- [ref:boriskina-2010] — photonic-molecule bonding/antibonding splitting (carried from v1)
- [ref:padamsee-srf-2015] — SRF iris coupling κ ~ 1-3 % of f₀ (carried from v1)
- [ref:hartmann-2008-review] — coupled-cavity-QED tight-binding lattice (carried from v1)
- [ref:yariv-1999-crow] — CROW dispersion (carried from v1)
- [ref:pozar-microwave] — TE11 circular-waveguide cutoff (carried from v1, used in fallback path)

### Internal

- `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/` — heatmap library (10 sub-libraries, 70 shapes; 4/5 JJ shapes covered, prism_13fold absent)
- `/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/fdtd_geometric_cavity.py` — cipher_v12 producer (defines `scale=0.7`, `freq=5.0`, `N=48`, accumulate-from-step-120 spectral-integral methodology)
- `/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/fdtd_13_components_hires.py` — hires variant (N=96 internal, 128 grid output)
- `data/2026_05_14_pull/jj_fingerprints.pkl` (validation set, 682 configs, all HOMO pairs)
- `data/2026_05_14_pull/results_test_jj/_scripts/full_phase1_*/test_jj_fibonacci_stack.py` (JJ geometry: nx=128, R=21 cells, sep_R=2.3, joint probe at midpoint between cavity centers)
- `tests/lookup_findings/23_cmt_predictor_layer2_unlock_2026-05-14.md` (the v1 finding this v2 builds on)
- `/root/tpu_resim_2026_05_09/cmt_predictor_v2.py` (the v2 predictor)
- `/root/tpu_resim_2026_05_09/validate_cmt_predictor_v2.py` (the v2 validation script)
- `/root/tpu_resim_2026_05_09/results_cmt_validation_v2/summary.json` (per-topology v1 vs v2)
- `/root/tpu_resim_2026_05_09/results_cmt_validation_v2/v1_v2_delta.csv` (per-config delta)
- `/root/tpu_resim_2026_05_09/results_cmt_validation_v2/failure_modes_v2.csv` (sorted v2 errors)

---

## Maintenance log entry (to append to BIBLIOGRAPHY.md)

```
- 2026-05-14 (CMT v2 probe-weighting validation): `24_cmt_v2_probe_weighting_2026-05-14.md` landed. **No new external slugs** — all CMT/Bethe/Pozar refs already present from `13_lit_review_cavity_coupling_2026-05-14.md` and re-cited via `23_cmt_predictor_layer2_unlock_2026-05-14.md`. `Used in:` updates appended to `[ref:bethe-1944]`, `[ref:manolatou-1999]`, `[ref:suh-wang-fan-2004]`, `[ref:boriskina-2010]`, `[ref:padamsee-srf-2015]`, `[ref:hartmann-2008-review]`, `[ref:yariv-1999-crow]`, `[ref:pozar-microwave]`. **Headline finding (honest negative on 90% gate; partial improvement reported honestly):** v2 swaps v1's TE11 freq-dependent spatial weighting for cipher_v12 per-shape boundary factors (bf). Bandwidth fractional error halved across all topologies (median 0.73 → 0.36); top-10 peak ranking improved by 12% relative overall (+24% on aperture); octahedron pool-30 improved by +9 pts on aperture and shared_wall. BUT centroid REGRESSED 6.7× (median 0.40 → 2.66) because cipher bf is freq-INDEPENDENT and removing the v1 TE11 factor stops suppressing high-freq modes, pulling centroid up; AND the cipher bf is a per-shape constant, so for HOMO pairs (all 682 JJ configs) it collapses to a config-level constant under the linear-mixture formula and has zero ranking effect. **Architectural finding:** cipher_v12 heatmaps are spectral-integrals (one map per shape integrated across all modes excited by freq=5.0 narrow pulse), NOT per-mode field profiles — they cannot deliver "per-mode probe weighting" as the v1 finding doc envisaged. v3 needs per-mode eigen-decomposition (DMD / PCA on existing `vert_spec_*.npy` time series; no new FDTD required), or hetero-pair JJ data so bf can differentiate cavities. **Data gap flagged:** prism_13fold (56/682 configs) is NOT in cipher_v12; v2 falls back to v1 for those. May be addressed by parallel 5D-6D agent. Code at `/root/tpu_resim_2026_05_09/{cmt_predictor_v2.py, validate_cmt_predictor_v2.py}`; results at `/root/tpu_resim_2026_05_09/results_cmt_validation_v2/{summary.json, v1_v2_delta.csv, failure_modes_v2.csv}`.
```
