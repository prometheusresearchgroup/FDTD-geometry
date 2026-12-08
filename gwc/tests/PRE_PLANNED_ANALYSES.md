# Pre-Planned Analyses for In-Flight + Queued Tests

**Purpose:** every test currently running on BOX-1 or BOX-2 has a pre-planned analysis here so fresh sessions inheriting these results don't have to re-derive what to compute, what to compare against, or what gets unblocked downstream. Per user 2026-05-15: *"having a pre-planned analysis from everything we have discussed for each of these tests will be helpful so we're not coming back at them missing key and important items."*

**How to read:** each entry is structured (Test → Box → Status → Output → **Analysis plan** → Downstream impact → Cross-refs). When results land, work the analysis plan **in order**. Don't skip steps just because the headline number looks fine — the cross-checks catch artifacts that summary scalars hide (per `[[feedback_verify_summary_stats_against_raw]]`).

**Box assignments + standing rules:**
- BOX-1 (<BOX1_IP>): JJ phase-1 (original protocol) → wall-material chain → 6-test new battery
- BOX-2 (178.105.112.40): JJ phase-1 producer-fix re-run → F9 → F1 → HPC-039 → F2 → F3
- Both per `[[project_hetzner_compute_boxes]]`

---

## BOX-2 IN-FLIGHT

### T-B2-1 — JJ phase-1 producer-fix re-run

| Field | Value |
|---|---|
| **Box** | BOX-2 (PID 5963) |
| **Status** | IN-FLIGHT — launched 2026-05-15 ~00:10 UTC, ETA ~12 hr |
| **Output** | `results_test_jj/<config_id>/{vert_spec_*.npy, vert_spec_*_complex.npy, vert_field_*_ez_trace.npy, joint_spec_*.npy, baselineA/B_*}` (750 configs) |
| **What it produces NEW vs original pickle** | Phase-preserving Ez complex FFT + raw Ez time-domain trace per probe per config. Same configs as BOX-1's existing pickle (full_phase1 scope), with the producer-protocol fix applied (engine_v2 import + complex-FFT persistence + Ez trace persistence). |

**Analysis plan when complete:**

1. **Sanity check vs BOX-1 pickle (existing original-protocol data).** For 5 randomly sampled configs, verify that `vert_spec_A` (squared-magnitude legacy field) on BOX-2 matches BOX-1 pickle's `vert_spec_A` to <1e-6 relative error. If mismatch, the patch broke backward compat and we have a problem (it shouldn't — engine_v2 contract guarantees).
2. **Verify phase preservation.** Pick one prism_7fold near_field config. Compute `np.angle(vert_spec_A_complex[probe_0, peak_0])` — should be a non-zero, non-trivial value (not all 0s, not all the same).
3. **Verify raw Ez trace consistency.** For one config, recompute `np.fft.rfft(vert_field_A_ez_trace[probe_0])` and confirm it matches `vert_spec_A_complex[probe_0]` to numerical precision (~1e-12). This proves the trace + complex FFT are mutually consistent.
4. **Sync results back to local + archive.** `rsync -avz root@178.105.112.40:/root/tpu_resim_2026_05_09/results_test_jj/ results_test_jj_box2_producerfix/` — this becomes the canonical phase-preserving pickle going forward.
5. **Re-run blocked downstream analyses.**
   - **P1 polarization** — finding doc 29 was honest-negative because Ex/Ey weren't in pickle; with `vert_spec_*_complex.npy` we get phase + Ez direction at minimum. Document that **full polarization (Stokes) still needs Ex/Ey/Ez vector probes**, not just Ez complex; flag for next-gen producer fix if needed.
   - **P2 transfer entropy** — finding doc 30 had to use frequency-ordered Schreiber adapter due to missing time series. With `vert_field_*_ez_trace.npy` we can run **classical Schreiber 2000 transfer entropy** properly. Re-run `info_flow_jj_682.py` against new pickle.
   - **Thread 18 bonding/antibonding parity** — at last we have phase. Identify pairs with bonding (in-phase) vs antibonding (anti-phase) joint mode; verify CMT v1's RESONANT-EXCHANGE coupling_mechanism predicts bonding/antibonding splittings correctly.
   - **CMT v3 per-mode eigen-decomposition** — DMD or PCA on the raw Ez time series. Per finding doc 24 priority #1, this should lift CMT v2's BW accuracy from 60% toward the 90% threshold (was the architectural limitation that made CMT v2 a partial improvement only).
   - **Thread 20 delayed-choice signature reorganization** — `analyze_jj_completion_latch_existing.py` (already on BOX-1's queue) gains phase data; should be re-run against BOX-2 pickle for the phase-aware version of its findings.

**Downstream impact:** unblocks 5 distinct analyses simultaneously. This is the single highest-leverage data-collection event in the current queue. **Failure mode to watch:** if backward-compat sanity (step 1) fails, abort downstream re-runs and diff the engine_v2 vs engine_v1 update step.

**Cross-refs:** `[[project_layer2_cmt_methodology]]` (CMT v2 partial-improvement context), `[[project_directional_channel_memory_pivot]]` (P2 directional-channel re-test), finding docs 18, 20, 24, 29, 30.

---

## BOX-2 QUEUED (orchestrator PID 6779 fires when T-B2-1 closes)

### T-B2-2 — F9: prism_13fold cipher_v12 entry generator

| Field | Value |
|---|---|
| **Box** | BOX-2 (orchestrator slot 1/5) |
| **Status** | QUEUED — fires when PID 5963 exits |
| **ETA** | ~30 min wallclock (7 distortion entries) |
| **Output** | `cipher_v12/fdtd_results_rotational/rot_{425..431}_prism_13fold.json` |

**Analysis plan when complete:**

1. **Verify schema match.** `python3 -c "import json; assert sorted(json.load(open('rot_425_prism_13fold.json')).keys()) == sorted(json.load(open('rot_326_prism_7fold.json')).keys()), 'schema mismatch'"`
2. **Sync to canonical cipher_v12 location** (already at the right path on BOX-2 → `rsync -avz root@178.105.112.40:.../fdtd_results_rotational/rot_4??_prism_13fold.json` to local).
3. **Re-run CMT predictor v2 validation.** Per the F9+HPC-039 agent's blocking note #5: `cd /root/tpu_resim_2026_05_09 && python3 validate_cmt_predictor_v2.py` — quantify the prism_13fold predictor match-rate gain on the 56/682 fallback configs. **Expected:** match rate for prism_13 configs lifts from v1-TE11-fallback baseline to cipher-bf-driven CMT v2 level.
4. **Update `[[project_cipher_v13_gap_inventory]]`** — Gap C6 (prism_13 has no cipher_v12 entry) gets STATUS=CLOSED.
5. **Update CMT v2 finding doc 24** — add a "post-F9 follow-up" section documenting the match-rate change.

**Caveats per F9+HPC-039 agent:**
- Sphericity is constant 0.59 (matches existing prism family entries; categorical for cmt_predictor so OK).
- Characteristic_angles is uniform ramp `180*(k+1)/(N+1)`; cardinality matches (13 values for N=13). Exact angular spectrum re-derivation deferred.

**Downstream impact:** closes CMT v2 Failure C; may also lift prism_13fold predictor accuracy in hetero-pair F1 results that include prism_13 as one of the shapes.

**Cross-refs:** finding doc 24 (CMT v2), `[[project_cipher_v13_gap_inventory]]` Gap C6, finding doc 33.

### T-B2-3 — F1: hetero-pair JJ sweep (270 configs)

| Field | Value |
|---|---|
| **Box** | BOX-2 (orchestrator slot 2/5) |
| **Status** | QUEUED |
| **ETA** | ~3 hr wallclock (270 configs at 16 workers) |
| **Output** | `results_test_jj/<config_id>/...` (270 hetero configs added to the BOX-2 producer-fix re-run dir) |

**Analysis plan when complete:**

1. **Validate hetero-pair coverage.** All 10 unordered pairs (5 shapes × 4 / 2 = 10) × 3 topologies × 3 decoh × 3 freq = 270. Confirm no shape_A == shape_B leaks via `python3 -c "import pickle; ..."`.
2. **Re-run CMT v2 predictor on hetero pairs only.** Per finding doc 24 Failure B: cipher boundary factor `combine_with_te11` collapses to constant on HOMO. **The hetero-pair set is the ONLY way to test whether cipher BF actually adds discrimination.** Compute pool-30 peak match for hetero only — should differ from HOMO baseline. If it doesn't, cipher BF is fundamentally non-discriminating; if it lifts to ≥0.6 (vs HOMO ~0.5), cipher BF works as intended.
3. **MODE-CONVERSION classification check.** The `coupling_mechanism` enum (per `circuit_language_v4.txt` line 277-284) was explicitly designed to pick up shape_A != shape_B + mode-character mismatch as MODE-CONVERSION. Run the populator (`populate_pair_notation_v4.py`) on the hetero pickle and verify MODE-CONVERSION configs > 0 (HOMO had 0). Distribution check: how many of the 270 fall into MODE-CONVERSION vs the other 7 mechanisms?
4. **Phase-preserving probe data benefits.** Same as T-B2-1 — hetero configs ALSO have complex FFT + raw Ez trace, enabling the 5 downstream analyses (P1, P2, Thread 18, CMT v3, Thread 20) on the hetero set too.
5. **Cipher BF discrimination on hetero.** This is the empirical test of CMT v2 Failure B. Document the result honestly in a new finding doc `34_cmt_v2_hetero_pair_validation_2026-05-XX.md`.

**Downstream impact:** decisive test of cipher v12 BF differentiation power. Either confirms CMT v2 Failure B is a HOMO-only artifact (cipher BF works on hetero) or establishes that cipher BF is fundamentally non-discriminating (need v13).

**Cross-refs:** finding doc 24 Failure B, `[[project_cipher_v13_gap_inventory]]` Gap C3 (within-vs-across-class discrimination), `circuit_language_v4.txt` MODE-CONVERSION enum.

### T-B2-4 — HPC-039: {7}-fold uniqueness with phase-preserving probes

| Field | Value |
|---|---|
| **Box** | BOX-2 (orchestrator slot 3/5) |
| **Status** | QUEUED |
| **ETA** | ~5-10 min wallclock (7 polygon orders N=3..9; faster than original 2 hr because 3D extruded vs 2D TM) |
| **Output** | `results_hpc039_phase_preserving/<polygon_order>/{vertex_spectra.npy, *_complex.npy, *_ez_trace.npy}` |

**Analysis plan when complete:**

1. **Compute uniformity error per polygon order.** For each N, compute the {N}-fold uniformity error (variance in N-fold spectral peak across angular probes / mean peak). Compare to the original HPC-039 published 2.7% claim for N=7.
2. **Honest reformulation note (per F9+HPC-039 agent's blocking note #1).** Re-run is 3D extruded prism, NOT 2D TM. If uniformity error doesn't reproduce 2.7% exactly, that's expected — different geometry. The test is *phase-preserving validation of the {7}-fold envelope-lock claim under 3D conditions*, not byte-equivalent reproduction.
3. **Per-vertex group-delay plots (NEW capability).** Compute group delay τ_g(ω) = -dφ/dω per vertex probe from `*_complex.npy`. Per F9+HPC-039 agent's blocking note #6, this is **analysis the original HPC-039 could NOT do** (no phase). For N=7 specifically, look for: do all 7 vertex probes share the same group-delay envelope (tightening the {7}-fold lock claim) or do they vary (weakening it)?
4. **Compare N=7 vs N=3,4,5,6,8,9 (the uniqueness claim).** {7}-fold should be the one that locks; others should not. Quantify via uniformity error ratio.
5. **Update `[[project_seven_fold_spectral_lock_jj]]`** with the phase-preserving-validation result. Specifically the CMT v1 confirmation (87-91% centroid error outside textbook) gains a phase-aware companion result.

**Caveat:** reduce noise from the 3D-vs-2D dimensional mismatch by anchoring to *relative* uniformity (N=7 vs N=others) rather than the absolute 2.7% number.

**Downstream impact:** tightens the {7}-fold envelope-lock novelty claim with phase-preserving evidence. Patent-claim language for novelty claim #4 (per `[[project_patent_strategy_2026-05-14]]`) gains independent phase-aware support.

**Cross-refs:** `[[project_seven_fold_spectral_lock_jj]]`, `[[project_patent_strategy_2026-05-14]]` claim #4, finding doc 33.

### T-B2-5 — F2: 5D polyhedral sweep at K=5 driving (1.755)

| Field | Value |
|---|---|
| **Box** | BOX-2 (orchestrator slot 4/5) |
| **Status** | QUEUED — uses extended 619-shape db |
| **ETA** | ~30-60 min wallclock at 16 workers |
| **Output** | `cipher_v12/fdtd_results_5d/fdtd_NNN_topology_drive*.json` (619 shapes × N drive points) |

**Analysis plan when complete:**

1. **Coverage check.** Confirm 619 shapes × N drive points all completed (no error rows in counts dict).
2. **Sync to canonical cipher_v12 location.**
3. **Closes Thread 25 partial-coverage gap.** Pre-F2: only 102 atom-archetype variants had 5D coverage. Post-F2: full 619-shape cipher coverage. Update `[[project_session_checklist_2026-05-14]]` C6 / Thread 25 follow-up status.
4. **Cross-domain extensions enabled.** Per `[[project_paradigm_advantages_to_formalize]]` and finding doc 25:
   - **Cipher v13 input** — Gaps C1, C4, C5 of `[[project_cipher_v13_gap_inventory]]` get partial unlock on full 619-shape coverage at K=5 driving.
   - **Protein folding hypothesis** — fibonacci-band-driven cavity response on amino-acid-related geometries; the 619-shape cipher has shapes that map to amino-acid backbone analogs. Cross-domain hypothesis surface opens.
   - **Biometal candidates** — Ti-Si-N, Ti-Zr-Hf prediction at K=5 driving (per `02_titanium_biometals_2026-05-14.md`).
   - **Composite chamber** — `[[project_composite_metal_glass_chamber]]` cross-domain prediction at K=5 driving.
5. **Verify drive ratio = 1.755** in output JSON metadata (sanity check that the K=5 ratio was applied, not the K=2 base).
6. **Compute per-shape concentration / anisotropy** at K=5 vs the existing K=2 baseline (3D-only sweep). Look for shapes whose concentration peaks shift dramatically between K=2 and K=5 — those are the shapes whose Layer-1 NMF basis decomposition will differ at 5D driving (relevant to Layer-1 NMF re-validation).

**Downstream impact:** closes the biggest gap in cipher_v12 coverage (5D for 619 shapes); enables cross-domain hypothesis-surfacing pass.

**Cross-refs:** finding doc 25 (5D-6D inventory), finding doc 32 (F2/F3 producer scripts), `[[project_cipher_v13_gap_inventory]]`.

### T-B2-6 — F3: 6D polyhedral sweep at K=8 driving (1.8393, tribonacci)

| Field | Value |
|---|---|
| **Box** | BOX-2 (orchestrator slot 5/5) |
| **Status** | QUEUED — uses extended 619-shape db |
| **ETA** | ~30-60 min wallclock |
| **Output** | `cipher_v12/fdtd_results_6d/fdtd_NNN_topology_drive*.json` |

**Analysis plan when complete:**

Same as F2 but at K=8 driving = 1.8393 (tribonacci constant; matches existing atom_freq_sweep dim_ratio per finding doc 25). Specific differences:

1. **Verify drive ratio = 1.8393** in output (NOT 1.928 — the brief value was an error per finding doc 32 reconciliation).
2. **K=8 is meta-cycle 3 region.** Per `physics/fibonacci_bands.md` cited in finding doc 25. Look for shapes whose 6D response indicates the meta-cycle-3 transition.
3. **Cross-K analysis.** Now that we have full 619-shape coverage at K=2, K=3, K=5 (post F2), K=8 (post F3), the K-nacci scale ladder hypothesis (per `[[project_chebyshev_knacci_recurrence_bridge]]`) gains testable predictions. Specifically: cell K=2 → cluster K=3 → region K=5 → device K=8 should show increasing scale separation in the cipher fingerprints — quantify this.
4. **Closes Thread 25 6D partial-coverage gap.** Update checklist.

**Downstream impact:** completes the K-nacci ladder data substrate. Combined with F2, enables full cross-K cipher analysis without further FDTD.

**Cross-refs:** finding doc 25, finding doc 32, `[[project_chebyshev_knacci_recurrence_bridge]]`.

---

## BOX-1 IN-FLIGHT (already documented)

### T-B1-1 — JJ phase-1 (original protocol)

| Field | Value |
|---|---|
| **Box** | BOX-1 (<BOX1_IP>) |
| **Status** | IN-FLIGHT — ETA ~2026-05-15 ~00:00 UTC |
| **Output** | `results_test_jj/<config_id>/...` (existing pickle) |

**Analysis plan:** existing pickle is the established baseline; downstream analyses (CMT v1+v2, Thread 18, Thread 19, Thread 20) already ran against it. **Use the existing analyses;** the new phase-preserving data lives on BOX-2 and is the upgrade path. No new analysis specifically for BOX-1's JJ phase-1 closure beyond existing.

### T-B1-2 — Wall-material chain (σ → FSS → Plasma)

| Field | Value |
|---|---|
| **Box** | BOX-1 (queued after JJ phase-1) |
| **Status** | QUEUED-HETZNER |
| **ETA** | ~6-9 hr after JJ phase-1 closes |
| **Output** | `results_test_jj_wall_*/` per script |

**Analysis plan when complete:** [TODO — wall-material analysis plan was not pre-registered in the original session checklist. Add when sigma/FSS/Plasma scripts are reviewed in detail. Standing rule: don't run analysis on wall-material results without first re-reading the per-test pre-registration in the queue script header.]

**Downstream impact:** unblocks the engine extensions for wall-material-aware FDTD (σ-grid, FSS surfaces, plasma cells); precondition for several deferred composite-chamber tests.

### T-B1-3 — 6-test new battery (BOX-1)

| Field | Value |
|---|---|
| **Box** | BOX-1 (queued after wall-material) |
| **Status** | QUEUED-HETZNER |
| **ETA** | ~10 hr after wall-material closes |
| **Per-test scripts** | bicone resim, cycle prism11 steadystate, JJ-Dir-1/2/3, JJ-CL-1, plus analyze-CL-3 in parallel |

**Analysis plans per test:**

| Sub-test | Analysis plan (brief) |
|---|---|
| **test_jj_bicone_resim_symmetric** (~30 min) | Thread 18 closeout: with symmetric injection + Ez probe, confirm bicone DC-collapse mag_ratio ≈ 1.0003 is genuine linear-superposition null (not artifact). Compute mag_ratio from the new symmetric-injection run; sanity-check against off-symmetry-plane probes for hidden antibonding modes. **Falsification:** if mag_ratio still ≈ 1 AND off-plane probes show ~10⁻⁴ vertex-mode field, the Thread 18 retraction holds — bicone × bicone near_field is genuinely uncoupled (not CRIT-evading). |
| **test_jj_cycle_prism11_steadystate** (~20 min, 40k steps) | Close cycle-attractor long-period loophole (per Thread 19): if at 40k steps prism_11 STILL doesn't show multi-state cycling, the cycle-attractor primitive remains FALSIFIED. **Falsification:** noise-control match ≥45% confirms FALSIFIED status. |
| **test_jj_dir_3_delay_loop** (~15 min) | Cheapest directional-channel existence proof. **Success:** measurable directional asymmetry (T(A→B) − T(B→A)) > 3σ above noise floor. **Falsification:** asymmetry ≈ 0 → directional-channel primitive (the cleanest candidate) doesn't exist either; back to the drawing board for `[[project_directional_channel_memory_pivot]]`. |
| **test_jj_dir_2_knacci_crow** (~30 min) | K-nacci scale-ladder validation at cluster K=3. **Success:** the predicted K=3 (tribonacci) ratio appears in the joint-cavity spectrum. **Falsification:** no K=3 lock → K-nacci ladder is K=2-only (cell-layer only), not extended to cluster scale. Major architectural impact. |
| **test_jj_dir_1_fmo_ladder** (~2.5 hr) | 3-cavity dephasing ladder, with reverse-flow control. **Success:** dephasing-induced unidirectionality with photon-energy preserved (FMO-style). **Falsification:** symmetric A→B and B→A → no FMO-like ladder, no biological precedent in our substrate. |
| **test_jj_cl_1_fink_mirror** (~6 hr) | Fink time-reversal-mirror classical existence proof for completion-latch primitive. **Success:** time-reversed broadcast focuses at original injection vertex above noise. **Falsification:** no focus → completion-latch primitive doesn't exist in our substrate. Major architectural impact. |
| **analyze_jj_completion_latch_existing** (~1 h, parallel) | Reorganize existing 682-config data for delayed-choice signature (Thread 20 cheapest test). No FDTD, just analysis. Look for postselection-conditional fingerprint asymmetry. |

**Downstream impact:** these 6 tests collectively determine the survival of TWO open memory-primitive classes (directional channel + completion-latch). If both fail, GWC's memory-architecture story needs major reframing; if either succeeds, the architectural surface area lost from cycle-attractor falsification is recovered.

**Cross-refs:** `[[project_directional_channel_memory_pivot]]`, `[[project_completion_latch_primitive]]`, `[[project_cycle_attractor_memory]]` (the falsified neighbor), `[[project_seven_fold_spectral_lock_jj]]` (the one validated primitive), Thread 18, 19, 20 finding docs.

---

## BOX-2 NEXT-WAVE QUEUE (post current 5-test slate)

### T-B2-7 — BC-Trap-Composite 3-arm test (NEW 2026-05-15, infrastructure-unblocked by Lorentz extension)

| Field | Value |
|---|---|
| **Box** | BOX-2 (queue after current 5-test slate closes) |
| **Status** | SCRIPT READY, NOT YET QUEUED — `test_bc_trap_composite.py` synced to BOX-2; smoke OK; full 3-arm run blocked by current queue using BOX-2 |
| **ETA** | ~30-45 min wallclock (3 arms × ~10 min each at single-FDTD-thread; can parallelize across arms with `--workers 3`) |
| **Output** | `results_bc_trap_composite/{vacuum,monolithic,bmg}/{fingerprint.json, *_complex.npy, *_ez_trace.npy, meta.json}` + `summary.json` |

**Analysis plan when complete:**

1. **ARM 1 (vacuum) sanity check.** mag_ratio should reproduce the existing JJ pickle's bicone+bicone__near_field baseline of ~1.0003 (within 5%). Validates that the engine setup matches the JJ producer's geometry exactly. **Failure mode:** if mag_ratio ≠ ~1.0, the bicone geometry / pulse / probe setup differs from the JJ pickle and the test isn't a like-for-like comparison.
2. **ARM 2 (monolithic-crystal) frequency-shift check.** With eps_r=50 in the fill region, the cavity fundamental shifts to f' = f / sqrt(eff_eps_r). Check the joint spectrum's peak frequency vs ARM 1's; quantify the shift and compare to the analytical Slater-perturbation prediction. **Validates** the engine's per-cell eps_r path.
3. **ARM 3 (BMG / Lorentz) — the load-bearing measurement.** Three derived metrics:
   - **Coupling κ from doublet splitting** in the joint spectrum (if Lorentz absorption introduces inter-cavity coupling): κ = (f_+ - f_-) / 2.
   - **Absorption fraction per pulse** = 1 - (energy in cavity at long-t / energy injected per pulse).
   - **Decay timescale τ** from envelope fit to the late-time Ez trace.
4. **Cross-arm verdict.** Per the post-CRIT-retraction baseline (`metallic_glass/07_photon_consumption.md`):
   - If ARM 3 shows κ > 0 AND absorption fraction > 0 (both measurable above ARM 1+2 floors) → **the composite chamber framing survives the test;** Lorentz BMG infill DOES introduce coupling + loss into a previously uncoupled, lossless system.
   - If ARM 3 shows κ ≈ 0 OR absorption ≈ 0 → **the framing fails empirically;** BMG infill at this composition / fill fraction doesn't introduce measurable EM perturbation. Either retune Lorentz parameters (higher ω_p, narrower γ) or revisit the architecture hypothesis.
5. **Phase-aware extension** (post-headline): use the persisted complex FFT to compute group delay τ_g = -dφ/dω at the cavity fundamental for ARM 3 only. Group delay encodes the Lorentz-resonance dispersion; a measurable τ_g would directly confirm the bound-electron resonance is engaging the field as designed.
6. **Update memories.** Per outcome:
   - ARM 3 SUCCESS → update [[project_composite_metal_glass_chamber]] CRIT story section with the measured κ + absorption (replace "TBD on first run" with empirical numbers); update `metallic_glass/01_composite_chamber_architecture.md` cross-application table; update `metallic_glass/08_patent_claim_language.md` with measured-value confidence boost on dependent claim 3.
   - ARM 3 FAILURE → document honest negative in `metallic_glass/07_photon_consumption.md`; revisit Lorentz parameters (the FIRST-RUN values in the test script are estimates, not derived; second pass with cipher v12 BMG-derived ω_0 / ω_p would tighten).

**Caveats baked into script:**
- First-run Lorentz parameters (ω_0 = bicone fundamental, ω_p = 0.3·ω_0, γ = ω_0/10) are ESTIMATES, not cipher-derived. If first run shows zero effect, retune before declaring failure.
- 10% volume fill fraction with random spatial distribution. Real BMG would be a continuous network — expected to have stronger effective coupling than this discrete-cell approximation.
- ARM 3 also persists complex FFT + raw Ez trace, so all the phase-aware analyses available to T-B2-1 are available here too.

**Cross-refs:** `metallic_glass/07_photon_consumption.md`, `metallic_glass/01_composite_chamber_architecture.md`, `[[project_composite_metal_glass_chamber]]`, `data/engine_gaps.md` Gap #3c (RESOLVED), `tests/test_engine_v2_lorentz.py` (engine validation).

---

### T-B2-8 — Photon-harvest 3-arm test (NEW 2026-05-15)

| Field | Value |
|---|---|
| **Box** | BOX-2 wave-2 (`queue_box2_wave2_after_wave1.sh` slot 2/3) |
| **Status** | SCRIPT READY — `test_photon_harvest_composite.py` synced to BOX-2; smoke OK; will fire when wave-1 + BC-Trap-Composite close |
| **ETA** | ~30 min wallclock (3 arms × ~10 min each at single-FDTD-thread) |
| **Output** | `results_photon_harvest/{vacuum,monolithic,bmg}/{fingerprint.json, vert_spec_complex.npy, vert_field_ez_trace.npy, center_field_ez_trace.npy, meta.json}` + `summary.json` |

**Pre-registered design:** single-cavity `prism_7fold` (Ti frame analog via PEC walls) + Pd₄₀Ni₄₀P₂₀ amorphous foam at **29% porosity** (matches spiral bulge floor per `[[project_spiral_bulge_floor_derivation]]`). 3-arm comparison: vacuum / monolithic-dielectric (eps_r=30) / Lorentz-Pd-Ni-P. Drive at cavity fundamental.

**Analysis plan when complete:**

1. **ARM 1 (vacuum) baseline.** Concentration factor + Q + 7-fold uniformity error — establishes the prism_7fold baseline against which composites are measured. Should reproduce `[[project_seven_fold_spectral_lock_jj]]` envelope-lock characteristics (uniformity error ~3% per HPC-039 published claim).
2. **ARM 2 (monolithic-dielectric) check.** Frequency-shifted but Q approximately preserved + 7-fold uniformity preserved. Validates that dielectric loading alone doesn't break the {7}-fold lock (geometric-only effect).
3. **ARM 3 (Lorentz-Pd-Ni-P) — load-bearing measurement.** Three-way verdict per `metallic_glass/06_photon_harvest.md` falsification signal:
   - **Absorption ratio (ARM 3 / ARM 1) ≥ 2×** — harvest narrative survives.
   - **Q drop (ARM 1 → ARM 3) < 50%** — harvest narrative survives.
   - **{7}-fold uniformity error stays small** (e.g. < 2× ARM 1 baseline) — frame-driven {7}-fold lock preserved despite amorphous infill.
   - All 3 must hold for harvest narrative to survive. Any 1 failure → narrative needs revision (likely Lorentz-parameter retune).
4. **Phase-aware extension.** Group delay τ_g(ω) at the cavity fundamental — measurable τ_g signature in ARM 3 only directly confirms Pd-Ni-P bound-electron resonance is engaging the field.
5. **Cross-application consistency.** Compare ARM 3 absorption + Q drop with ARM 3 of T-B2-7 (BC-Trap-Composite). Both use Lorentz-BMG; T-B2-7 at 10% fill in pair, T-B2-8 at 29% fill in single cavity. Lorentz-density scaling check: should track approximately linearly with fill fraction.

**Memories to update on outcome:**
- ARM 3 SUCCESS → update `metallic_glass/06_photon_harvest.md` predicted-vs-measured table; promote 5,000-8,000× concentration prediction from "predicted" to "measured" or revise.
- ARM 3 FAILURE → document in `metallic_glass/06_photon_harvest.md`; revisit Lorentz parameters or composition (Pd-Ni-P vs alternatives).

**Caveats:** First-run Lorentz parameters (ω_0 = bicone fundamental, ω_p = 0.4·ω_0, γ = ω_0/5) are FIRST-RUN ESTIMATES. If ARM 3 shows zero effect, retune before declaring failure. 29% fill via random spatial distribution is a DISCRETE-CELL approximation of a continuous foam; real Pd-Ni-P foam would be a continuous network.

**Cross-refs:** `metallic_glass/06_photon_harvest.md`, `[[project_seven_fold_spectral_lock_jj]]`, `[[project_spiral_bulge_floor_derivation]]`, `[[project_composite_metal_glass_chamber]]`, finding doc 03 (original photon-harvest derivation), finding doc 33 (HPC-039 phase-preserving — adjacent {7}-fold validation).

### T-B2-9 — JJ-CL-2 absorber-asymmetry test (NEW 2026-05-15)

| Field | Value |
|---|---|
| **Box** | BOX-2 wave-2 (`queue_box2_wave2_after_wave1.sh` slot 3/3) |
| **Status** | SCRIPT READY — `test_jj_cl_2_absorber_asymmetry.py` synced to BOX-2; smoke OK; will fire when wave-1 + BC-Trap-Composite + Photon-harvest close |
| **ETA** | ~80 min wallclock (4 configs × 2 directions = 8 sims × ~10 min each) |
| **Output** | `results_jj_cl_2/<config>/{direction_AB/, direction_BA/, transfer_functions.json, meta.json}` + `summary.json` |

**Pre-registered design:** bicone × bicone aperture pair, narrow-line Lorentz absorber (Q~20) at cavity fundamental, optionally inserted in cavity A and/or cavity B. 4 configs:

| Config | Absorber in A | Absorber in B | Onsager prediction |
|---|---|---|---|
| C1 symmetric, no absorber | NO | NO | reciprocity_delta ≈ 0 |
| C2 symmetric, both absorbers | YES | YES | reciprocity_delta ≈ 0 |
| C3 asymmetric, B only | NO | YES | reciprocity_delta ≈ 0 (LTI reciprocal) |
| C4 asymmetric, A only | YES | NO | reciprocity_delta ≈ 0 (mirror of C3) |

For each config: drive A measure B (S_AB) + drive B measure A (S_BA); compute reciprocity_delta = |S_AB − S_BA| / mean(S_AB, S_BA).

**Analysis plan when complete:**

1. **Onsager-reciprocity baseline (C1, C2).** reciprocity_delta < 0.05 expected (Onsager + numerical-precision floor). Validates the engine respects classical reciprocity in Lorentz-dispersive media.
2. **Asymmetric-absorber test (C3, C4).** **LOAD-BEARING.** Onsager predicts delta < 0.05 even when only B has the absorber.
   - If C3 + C4 BOTH show delta < 0.05 → classical reciprocity confirmed; the completion-latch primitive is NOT manifesting via spatial-asymmetric absorption. Memory primitive class needs different mechanism.
   - If C3 + C4 BOTH show delta > 0.10 in the SAME direction (e.g. always favoring drive→absorber-side direction) → candidate signature of completion-latch (destination-matched amplification).
   - If C3 vs C4 deltas differ in sign or magnitude beyond C1+C2 noise floor → likely a measurement / geometry artifact, not physics.
3. **Frequency-resolved transfer function.** Beyond the single-point S_AB(f_drive) metric, compute the full S_AB(ω) and S_BA(ω) spectra; check whether the Lorentz absorption notch shows up symmetrically in both directions.
4. **Phase-aware extension.** Group delay difference Δτ_g = τ_g_AB(ω) − τ_g_BA(ω) — non-zero phase asymmetry would be a stronger completion-latch candidate signature than amplitude asymmetry alone.

**Memories to update on outcome:**
- C3 + C4 both Onsager → update `[[project_completion_latch_primitive]]` to note classical-EM reciprocity holds in this substrate; the completion-latch mechanism is NOT spatial-asymmetric-absorption. Doesn't kill the primitive class but narrows the candidate mechanism set.
- C3 + C4 both show consistent delta > 0.10 → MAJOR finding. Update `[[project_completion_latch_primitive]]` with the candidate signature; **independently verify with re-run** (per `[[feedback_verify_summary_stats_against_raw]]`); pre-register the next-generation falsification test before announcing.

**Caveats:** Lorentz absorber Q ~20 is moderate; if effects are at the noise floor, retune absorber strength (ω_p) for stronger but still-narrow absorption. The pulse-driven approach (vs broadband white noise) gives finite spectral content at the cavity fundamental but not perfectly broadband — frequency-resolved S(ω) interpretation requires care near the pulse spectrum's edges.

**Cross-refs:** `[[project_completion_latch_primitive]]`, `tests/lookup_findings/20_lit_review_completion_latch_2026-05-14.md`, finding doc 26 (L6 — Steinberg 1993 + TSVF connection that motivates completion-latch as conditional-on-postselection), `data/engine_gaps.md` Gap #3c (RESOLVED — engine extension that unblocked this test).

---

## What's NOT covered here (deliberately)

- **Engine-extension-blocked tests** (BC-Trap-Composite, JJ-CL-2 absorber, F4/F7) — pre-planned analyses for these are in the per-test memories (e.g. `[[project_composite_metal_glass_chamber]]`); when the engine extensions land, port the analysis here.
- **Patent-strategy work** — gated as low-priority by user; analyses for patent-claim validation tests are tracked in `[[project_patent_strategy_2026-05-14]]` directly.
- **Cross-domain extensions** — protein folding, biometal stability, etc. — appropriately HELD until cluster-layer validation; cross-references documented but no detailed analyses pre-planned (would be premature).

## Maintenance discipline

- **When a test completes** and its analysis runs: update its entry here with the actual result (date + headline) and link to the new finding doc.
- **When a new test is queued** on either box: add an entry here BEFORE launching, with the analysis plan pre-registered.
- **When an analysis plan changes** (e.g. a new metric becomes relevant): update the entry; don't silently drift.

This doc is the single source of truth for "what we're going to do with the data when it lands." Don't bypass.

## Cross-references

[[project_session_checklist_2026-05-14]] (the master action queue this doc anchors to), [[project_hetzner_compute_boxes]] (BOX-1 + BOX-2 inventory + standing rule on parallel use), [[feedback_intellectual_honesty_first]] (analysis discipline), [[feedback_verify_summary_stats_against_raw]] (don't skip cross-checks), [[feedback_findings_documentation_protocol]] (every analysis produces a finding doc with the documentation discipline rules).
