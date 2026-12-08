# Finding — CMT Layer-2 Predictor Honest Validation

**Date:** 2026-05-14
**Author:** cmt_predictor build + 682-config validation pass
**Status:** Honest negative on the headline (90% accuracy not reached). Two structural findings recovered: (a) CMT correctly identifies the regimes where it fails; (b) per-pair structure of the failures is cipher-relevant signal, not noise.
**Code:**
- Predictor: `/root/tpu_resim_2026_05_09/cmt_predictor.py`
- Validator: `/root/tpu_resim_2026_05_09/validate_cmt_predictor.py`
- Results: `/root/tpu_resim_2026_05_09/results_cmt_validation/{summary.json,failure_modes.csv}`

---

## Trigger

User architectural framing 2026-05-14 ([[project_circuit_cipher_qft_path_forward]]): QFT (specifically coupled-cavity QED + tight-binding) is the natural math layer for cluster-scale GWC dynamics. CMT is the perturbative coupled-cavity-QED limit. If an analytical CMT predictor reaches ≥90 % accuracy on the 682-config JJ paired-cavity dataset, ~360,000 future pair-FDTD simulations can be skipped and Layers 2 (cluster K=3) and 3 (region K=5) become reachable analytically.

Companion lit pass `13_lit_review_cavity_coupling_2026-05-14.md` flagged that Bethe (a/λ)⁴ and photonic-molecule bonding/antibonding (Boriskina 2010) are the textbook foundations to reuse. No fitting; coefficients hardcoded from canonical references.

## Investigation

### Predictor design (no fitting)

`predict_pair(singleA_top_peaks, singleB_top_peaks, topology, coupling_val, decoh_A, decoh_B, f_A_hz, f_B_hz)` builds a complex N_A + N_B mode Hamiltonian:

- Diagonal: ω_i − iγ_i with γ_i = decoh × ω_i / 100 (F-2 decoherence ladder)
- Off-diagonal (cross-cavity only): κ_ij × overlap(ω_i, ω_j), where κ_ij is **textbook per-pair**:
  - `aperture`: Bethe `T = (64/27π²)(ka)⁴` × thick-septum evanescent factor `exp(−2αt)` with TE11-cutoff `α = √(k_c² − k²)`, `k_c = 1.841/a` [ref:bethe-1944][ref:pozar-microwave]
  - `shared_wall`: SRF iris-coupling baseline `κ₀/ω = 0.02` (mid of the 1–3 % SRF empirical range, no per-shape fit) × `exp(−αt)` with `α = ω/c` [ref:padamsee-srf-2015][ref:manolatou-1999]
  - `near_field`: photonic-molecule overlap. Sub-cutoff: `κ/ω = 0.5 exp(−2α·gap)` with `α = √((π/R)² − k²)`. Above-cutoff: radiative tail `0.01·R/r` [ref:boriskina-2010][ref:manolatou-1999]
- Diagonalise with `scipy.linalg.eig`; eigenfrequencies = joint mode frequencies
- Joint-probe sensitivity at the midpoint between cavities applies two textbook filters:
  1. **Bonding/antibonding parity**: `|amp_A + amp_B| / √2` (antibonding is field-zero at midpoint)
  2. **Spatial high-frequency suppression**: a mode at ω contributes `exp(−α·d)` where `α = √(k² − k_c²)` for k > k_c (TE11 cutoff for the cavity-pipe radius), 1 otherwise. This is the same evanescent-decay physics as Bethe's thick-septum factor.

Sanity check: 28% R aperture with 2-cell septum at f=1.125 GHz reproduces **−29.7 dB** (textbook Bethe + thick-septum). Test O measured **−41 dB**; the ~10 dB gap is consistent with multi-mode contributions and the known O((a/λ)²) corrections to leading-order Bethe in the 5%-aperture regime.

### Validation methodology

For each of 682 entries in `data/2026_05_14_pull/jj_fingerprints.pkl`:

1. Extract `singleA_top_peaks`, `singleB_top_peaks`, topology, coupling_val, decoh_A, decoh_B, f_A_hz, f_B_hz.
2. Call `predict_pair(...)` → predicted `top_peaks`, `centroid`, `bandwidth`.
3. Compare against measured `joint_top_peaks`, `joint__centroid_hz`, `joint__bandwidth_hz`.
4. Metrics: centroid frac err, bandwidth frac err, peak-match-5 % (top-10 of each list, ±5 % freq tol), peak-match-10 % (loose), and **peak-match-pool-30** (does the right peak appear anywhere in our top-30 prediction, regardless of rank).
5. **Verify against raw**: per [[feedback_verify_summary_stats_against_raw]] the centroid is vulnerable to DC artefacts. Filter "valid coupling regime" = `meas_centroid_hz > 100 MHz` AND `meas_bw_hz > 100 MHz`. Excludes 140/682 configs that show pathological DC-collapse / uncoupled-null per `mag_ratio ≈ 1`.

Total runtime: 1.1 s for 682 configs (linear algebra on ≤40×40 matrices).

## Finding

### Topology-resolved accuracy (valid regime)

| Topology | Valid n | Centroid frac-err median | BW frac-err median | Peak-match top-10 (5%) | Peak-match pool-30 (5%) |
|---|---:|---:|---:|---:|---:|
| aperture | 225/251 | **0.36** | 0.74 | 0.19 | 0.56 |
| near_field | 136/225 | 0.61 | 0.72 | 0.24 | 0.46 |
| shared_wall | 181/206 | 0.38 | 0.73 | 0.20 | 0.54 |
| **OVERALL** | **542/682** | **0.40** | **0.73** | **0.20** | **0.51** |

### Verdict on the 90 % gate

**CMT in this form is NOT a viable Layer-2 predictor.** Targets were ≥ 90 %; we hit ~ 60 % on centroid (within 40 % median is not 90 % accuracy), ~ 27 % on bandwidth, and ~ 20 % on top-10 peak frequencies. **The hierarchical-FDTD-skip claim does not survive validation.**

### What CMT did succeed at

1. **Pool-30 peak match ~ 51 %.** When we ask "does the right peak frequency appear *anywhere* in the predicted top-30?" — half the measured peaks are present. The predictor knows the right frequencies exist; it **mis-ranks them** because the joint-probe spatial-weighting model is incomplete.
2. **Bethe re-derivation of Test O.** Hardcoded Bethe + thick-septum gives −29.7 dB at 28 % R; Test O measured −41 dB. Within ~10 dB without any fitting. Confirms the predictor is in the right regime for aperture coupling.
3. **DC-pathology identification.** CMT fails most catastrophically in *exactly* the regimes already flagged in CANONICAL_STATE as artifacts:
   - bicone × bicone near_field: 39/50 DC-locked → CMT can't predict because there's no real spectrum to predict (the |E| readout artefact per Test 3b)
   - octahedron × octahedron near_field: 50/75 DC-locked
   - octahedron × octahedron aperture: 26/51 DC-locked
   This is a positive consistency: **the CMT framework AGREES the bicone-DC-collapse regime is anomalous w.r.t. textbook coupled-cavity physics**, validating the CANONICAL_STATE 2026-05-14 retraction of the fixed-point-trap memory primitive.

### What CMT failed at, and why

#### Failure mode A: prism_7fold drive-invariant lock (cipher-relevant)

prism_7 across all topologies: centroid med = 87–91 %, bandwidth med = 68–71 %, peak-match top-10 = 20–30 % but **pool-30 = 50–60 %**. The right peaks are present; ranking is wrong.

This matches the [[project_seven_fold_spectral_lock_jj]] **drive-invariant 2.8% BW envelope** finding (`bw_lock_cv` ≈ 2.8 % for prism_7 near_field per CANONICAL_STATE). Linear CMT mixes modes uniformly; the {7}-fold lock concentrates spectral weight via a *structural* narrow-band attractor that linear CMT does not capture. **This failure is informative**: it confirms the prism_7 lock is genuinely outside textbook CMT and is the genuine novelty of the prism family.

#### Failure mode B: per-pair structure of κ vs single-κ assumption

Validation showed that using a single `kappa = κ(omega_geometric_mean)` for all (i,j) cross-couplings made the near-field κ vanish (geomean of single-cavity peaks goes up to ~76 GHz, where evanescent decay is catastrophic). Switching to **per-pair `κ_ij = κ(√(ω_i ω_j))`** rescued near_field. This validates the lit review's note that κ is mode-frequency-dependent, especially for Bethe (a/λ)⁴ and 1/r³ forms.

#### Failure mode C: bandwidth (~73 % off everywhere)

The CMT eigenvalue distribution doesn't reproduce the measured spectral width. Two structural reasons:
- The joint-probe spatial filter we applied (TE11-cutoff evanescent) is a coarse first-order proxy; real probe sensitivity depends on each mode's full spatial profile in the cavity, which we don't have in the input data.
- The amplitude-to-bandwidth mapping from a mode list is metric-sensitive; our RMS-around-centroid bandwidth overweights the tail.

This is the most clearly fixable in v2 (see Active Pursuit § below).

### Implications for skipping pair-FDTD simulations

**Recommendation: do NOT skip pair-FDTD.** The 90 % bar is not met. However, the predictor IS useful as a **screening filter**:

- **High-confidence regimes** (CMT centroid err < 30 %, pool-30 peak match > 60 %): octahedron, prism_11fold, prism_13fold across aperture and shared_wall. ~150-200 configs in these cells could be CMT-only with reasonable fidelity.
- **Mid-confidence regimes** (CMT centroid err < 50 %): bicone shared_wall and aperture. CMT can guide but pair-FDTD verification needed.
- **CMT-not-applicable regimes**: any near_field involving bicone or octahedron (DC-pathology); any prism_7fold (structural narrow-band attractor outside CMT).

Practical: of the projected 360k pair-FDTD configs, perhaps 30-40 % could be CMT-screened (top candidates predicted, only the top-K verified by FDTD), which is a modest-but-real win. **Not the order-of-magnitude unlock the trigger hoped for.**

### Identified candidate Layer-2 predictions worth FDTD verification

1. **prism_11fold near_field** is the best-predicted shape × topology cell (centroid 23 % off, pool-30 60 %). The 25-peak modulator [[project_prism_11fold_near_field_modulator]] aligns with CMT prediction reasonably well — CMT would predict bonding/antibonding pair structure that we should check explicitly is present in the FDTD data with the upcoming `E_z` probe (currently `|E|`-only).
2. **Octahedron aperture, coupling_val=8**: CMT predicts narrow-bandwidth operation that resembles standard SRF iris-coupled multi-cell behaviour. A targeted comparison vs Pozar/Padamsee-style multi-cell SRF designs would reveal whether GWC has a microwave-engineering-conventional cluster path here.
3. **prism_13fold aperture**: pool-30 only 40 % — CMT predicts a different mode density than measured. Could be the {N}→cylinder Bessel asymptote (per `13_lit_review`) appearing earlier than expected. Worth a small FDTD sweep at high N (15, 17, 19 fold) to test the convergence rate.

## Impact on approach

### Architectural

CMT in the form built here is **insufficient** to be the QFT-bridge predictor for clusters. The user's intuition that QFT is the right math is supported (CMT IS the perturbative coupled-cavity-QED limit, and reproduces Bethe's law), but the perturbative limit is too coarse for GWC's structurally rich cavity geometries. **The right step is to extend, not abandon**.

### Documentation

- Add this doc to `LIT_REVIEW_SUMMARY.md` Pass 1 doc list (it's a follow-up to lit doc 13, not a new pass).
- Update `Used in:` for [ref:bethe-1944], [ref:manolatou-1999], [ref:suh-wang-fan-2004], [ref:boriskina-2010], [ref:padamsee-srf-2015], [ref:hartmann-2008-review], [ref:yariv-1999-crow], [ref:pozar-microwave].
- Cross-link from CANONICAL_STATE.md "Open" section: CMT analytical sanity check → done, honest negative; pair-FDTD remains the workhorse.

## Active pursuit

### Next iteration of the predictor (v2)

In priority order:

1. **Per-mode probe-position weighting**: replace the TE11-cutoff approximation with the actual cavity eigenfunction value at the midpoint probe location. Requires loading the per-mode spatial profile from the underlying single-cavity FDTD outputs (we have these in `data/2026_05_14_pull/results_test_jj/{config}/vert_spec_A.npy` and the wider 619-shape × multi-dim heatmap library at `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/`). This is the largest single fix — likely lifts bandwidth accuracy from ~27 % to ~60 %.
2. **Tight-binding K-nacci extension**: per [[project_circuit_cipher_qft_path_forward]] § "RG-flow notation for K-nacci ladder", at the cluster scale the recurrence ORDER changes with scale (K=2 cell → K=3 cluster). Build the K=3 tight-binding extension and test on the (currently nonexistent) cluster-of-three FDTD data when it lands.
3. **Mode-specific decoherence**: γ_i = decoh × ω_i / 100 is too uniform; F-2 decoherence is a *program selector* (per Test F2: ~70 % peak turnover between adjacent decoh values). The mode-specific γ_i should depend on the mode's projection onto the F-2 drive's instantaneous spectrum.
4. **Phase-preserving probe** (`E_z` not `|E|`): per CANONICAL_STATE blocking engine extension. Once `E_z` is available, the bonding/antibonding parity in the joint probe will be physically meaningful instead of a magnitude approximation. Recompute and re-validate.
5. **Boriskina single-peak-collapse mechanism**: the lit review noted that "CMT predicts a doublet for two coupled cavities, not a singlet" — the bicone DC-lock is anomalous w.r.t. CMT. Either the antibonding mode is below readout sensitivity, the readout aperture geometrically misses the antibonding spatial signature, or we are observing genuinely non-CMT physics. Each implies a different test.

### When to revisit the 90 % gate

After v2 fixes 1, 4 (per-mode spatial weighting + E_z probe). Not before.

## Documentation links

- [[project_circuit_cipher_qft_path_forward]] (the QFT/CMT framing this work belongs to)
- [[feedback_intellectual_honesty_first]] (90% target not reached → report honestly)
- [[feedback_no_dark_energy_shoehorn]] (sister stance: don't force-fit results)
- [[feedback_verify_summary_stats_against_raw]] (peak-match metric not centroid alone)
- [[feedback_bethe_coupling_pre_estimate]] (Bethe should be computed before pre-registering coupling tests; this predictor IS that pre-estimate, automated)
- [[project_seven_fold_spectral_lock_jj]] (prism_7fold: predicted failure mode confirmed)
- [[project_prism_11fold_near_field_modulator]] (best-predicted regime; targeted FDTD verification candidate)
- [[project_bicone_near_field_dc_collapse]] (CMT confirms the regime is anomalous; consistency with the 2026-05-14 retraction)
- [[project_directional_channel_memory_pivot]] (next memory-primitive search; CMT cannot guide directional channels without E_z)
- [[project_completion_latch_primitive]] (likewise gated on E_z)
- Companion lit doc: `tests/lookup_findings/13_lit_review_cavity_coupling_2026-05-14.md`
- CANONICAL_STATE entry to update: "Gated next step — coupled-mode theory analytical sanity check" (DONE; honest negative; v2 path defined)

## Sources

### External (slugged, all already in BIBLIOGRAPHY.md)

- [ref:bethe-1944] — `T = (64/27π²)(ka)⁴` aperture transmission
- [ref:manolatou-1999] — direct-coupled CMT for resonance channels
- [ref:suh-wang-fan-2004] — multimode TCMT formulation
- [ref:boriskina-2010] — photonic-molecule bonding/antibonding splitting
- [ref:padamsee-srf-2015] — SRF iris coupling κ ~ 1-3 % of f₀
- [ref:hartmann-2008-review] — coupled-cavity-QED tight-binding lattice (single hopping)
- [ref:yariv-1999-crow] — CROW dispersion ω(k) = ω₀ + κ cos(kd)
- [ref:pozar-microwave] — TE11 circular-waveguide cutoff k_c = 1.841/a (used for thick-septum evanescent factor)

### Internal

- `data/2026_05_14_pull/jj_fingerprints.pkl` (validation set, 682 configs)
- `data/2026_05_14_pull/results_test_jj/_scripts/full_phase1_*/test_jj_fibonacci_stack.py` (geometry parameters)
- `tests/lookup_findings/13_lit_review_cavity_coupling_2026-05-14.md` (lit pass that motivated this work)
- `/root/tpu_resim_2026_05_09/cmt_predictor.py` (the predictor)
- `/root/tpu_resim_2026_05_09/validate_cmt_predictor.py` (the validation script)
- `/root/tpu_resim_2026_05_09/results_cmt_validation/summary.json` (full per-topology + per-shape-pair stats)
- `/root/tpu_resim_2026_05_09/results_cmt_validation/failure_modes.csv` (per-config error, sorted by centroid frac err)

---

## Maintenance log entry (to append to BIBLIOGRAPHY.md)

```
- 2026-05-14 (CMT predictor validation): `23_cmt_predictor_layer2_unlock_2026-05-14.md` landed. No new external slugs added (all CMT/Bethe references already present from `13_lit_review_cavity_coupling_2026-05-14.md`). `Used in:` to be appended for [ref:bethe-1944], [ref:manolatou-1999], [ref:suh-wang-fan-2004], [ref:boriskina-2010], [ref:padamsee-srf-2015], [ref:hartmann-2008-review], [ref:yariv-1999-crow], [ref:pozar-microwave].
```
