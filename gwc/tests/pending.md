# Pending Tests

Ordered by priority. The first item is the gated next step.

## 1. Coupled-mode theory analytical sanity check (the gated next step)

Pen-and-paper math. NOT a simulation.

- Derive cross-scale coupling strength as a function of scale ratio and shared-wall aperture geometry.
- Inputs: assumed cell geometry, cluster arrangement (e.g., 6 octahedra in hex tiling, 12 bicones cuboctahedrally), shared-wall thickness, conductor properties.
- Outputs: predicted inter-cell coupling strength, predicted meta-resonance frequencies at the cluster scale, predicted hybrid-mode amplitudes.
- Falsifier: if math predicts coupling weaker than ~−20 dB across realistic geometries, the multi-scale cascading claim is dead. If math predicts ≥−10 dB, plan the FDTD builder extension.

Cheaper than any simulation; can falsify the cluster claim before any FDTD work.

## 2. Drive mode characterization for GWC cell-layer (sourced; gotcha is stale)

**Update 2026-05-11:** rotation/unison gotcha sourced to REG preliminary notes (lines 312–314, 469–470 of `resonant_energy_generator/lattice_sim/results/experimental_results_log.txt`, 2026-03-15/16). REG production run 2026-03-21 contradicted the 3D claim (rotation 0.965× vs unison 1.113× — no advantage). **The gotcha as written is STALE.**

Drive_mode for GWC primitives (bicone, octahedron) has never been swept under F-2. Needs:

- F-2 sweep on bicone and octahedron, comparing unison vs rotation drive at MATCHED PEAK AMPLITUDE (per the α·u² confound — see `physics/amplitude_confound.md`, which is also REG-sourced and may or may not apply to the GWC FDTD engine).
- Measure fingerprint distinguishability under each mode.
- If matched, drive_mode is degenerate, drop from program surface.
- If distinct, drive_mode is a real axis; compiler can specify.

Precondition: verify whether the GWC engine has the same α·u² quadratic nonlinearity as the REG engine. If yes, normalize peak A across drive modes before comparison. If no, the amplitude confound is REG-specific and the GWC drive_mode test is cleaner.

## 3. K2 rank test on Test T wider vocabulary

Already swept once at f=1.125 GHz, decoh=0.1 (`tpu_resim_2026_05_09/results_test_t/`).

Need: K2-style SVD on the [N × spectrum_bins] matrix for each of:
- prism_7fold (N=14)
- prism_11fold
- prism_13fold
- antiprism_8fold
- dipyramid_12fold
- 120cell

Each promotes to `validated.md` (rank ≥ N/2) or `falsified.md` (rank < N/2). Clean cell-layer expansion work; can run in parallel with item 1.

## 3a. Test JJ-Cycle — prism_11 time-domain probe (cycle-vs-static) — RESOLVED 2026-05-14: FALSIFIED at null control

> **Status:** RAN AND CLOSED 2026-05-14. See `tests/lookup_findings/17_test_jj_cycle_prism11_2026-05-14.md`. Greedy chain detector found an apparent 5-peak chain at period 1000 steps in `joint_mid`, but a 50-trial shuffled-noise null control reproduced it in **46 % of shuffles** — Type-I error of the algorithm, not a real attractor. Per the contingent action below: do **NOT** propose `CYCLE_REGISTER(N=25)` ADR. Memories `[[project_cycle_attractor_memory]]` updated with FALSIFIED block and steady-state caveat.
>
> **Outstanding follow-up (queued for next session):** confirmatory re-run at 20 000–40 000 steps. 23/25 peaks were still ramp-dominated at 5000 steps; the test rules out short-period cycles (period ≤ 1000) but cycles with period >> 5000 steps remain logically possible. ~20 min compute. **Does NOT revive the hypothesis** — confirms or extends the falsification.
>
> Original pre-registration preserved below for historical record.

---

Cheap follow-up to the JJ phase-1 prism-extended finding. Tests the cycle-attractor hypothesis from [[project_cycle_attractor_memory]] (user-introduced 2026-05-14): are prism_11fold near_field's 25 peaks visited in time-sequence (a multi-state attractor cycle, suitable as a memory primitive) or do they coexist statically (parallel modes, no cycle)?

**Config:**
- prism_11fold × prism_11fold paired-cavity, near_field topology, decoh_A = decoh_B = 30 (representative mid-grid).
- Drive at the locked centroid (~12 GHz region; pick the highest-bw_lock_cv config from `data/2026_05_14_pull/jj_fingerprints.pkl`).
- Run a long (~5000 step) FDTD trace WITH time-domain field recordings at vertex centers, not just the Prony-extracted spectrum.
- Output: time-series field at each vertex + spectrogram (STFT with ~200-step window).

**Predictions:**
- P1 (cycle): the 25 spectral peaks appear sequentially in the spectrogram — one or a few active per ~T-window, with cyclic re-entry. Cycle period in [10, 1000] steps. Falsifier: all 25 peaks coexist throughout the trace.
- P2 (cycle period predictability): if cycle exists, period roughly matches a Pisano-period-like number related to the prism index N=11 and the modular structure of the drive harmonics.
- P3 (basin stability): cycle persists under ±10% drive perturbation (reaches the same attractor from nearby starting conditions). Falsifier: small perturbation moves the system to a different cycle or breaks it into noise.

**If P1 confirms:** propose `CYCLE_REGISTER(N=25, drive_basin=...)` ADR for the geometric_compiler. Consider whether prism_11fold is the right physical implementation or if different N's give different cycle lengths (test prism_7 and prism_13 with same protocol).

**If P1 falsifies:** the cycle-attractor memory hypothesis is wrong; multi-state cycles are not a GWC primitive. Bicone DC-collapse and prism_7 envelope-lock remain the only validated memory mechanisms.

**Cost:** small. Reuses existing prism_11fold configs from JJ pull; only adds time-domain recording. Estimated ~30 min compute. Can run on local box.

**Gated on:** JJ phase-1 closing on Hetzner (~2026-05-15, frees the worker pool). Or run locally now if priority — local box is idle.

## 3b. Bicone DC-collapse antibonding-mode re-analysis (CRIT check)

Cheap re-analysis of EXISTING JJ data, no new simulation. Tests two hypotheses raised by the 2026-05-14 lit-review pass:

- **Photonic-molecule prediction** (Boriskina 2010, `[ref:boriskina-2010]`): two coupled cavities should produce a **doublet** (bonding + antibonding modes split by κ). Our bicone × bicone near_field DC-collapse shows a **singlet** at 27 MHz. Where's the antibonding mode?
- **CRIT prediction** (Smith-Boyd 2004, `[ref:smith-boyd-2004]`): two coupled cavities can destructively interfere on-resonance absorption. mag_ratio = 1.0003 (energy conserved) is suspiciously consistent. If CRIT is the mechanism, the composite-chamber BC-Trap-Composite test predictions need revision (per `[[project_composite_metal_glass_chamber]]` CRIT addendum).

**Three candidate explanations of the singlet:**
1. Antibonding mode exists but is below readout sensitivity (small Q gap)
2. Readout aperture sits at the symmetry plane where antibonding has a NODE (geometric blind spot)
3. Genuinely non-CMT regime (the dynamics are outside coupled-mode theory's validity)

**Re-analysis design:**
- Source: `data/2026_05_14_pull/jj_fingerprints.pkl` (681-record local dataframe). Filter to bicone × bicone near_field configs (50 configs).
- For each config, re-run the Prony / spectral analysis but NOW also extract the SPATIAL field pattern at multiple readout points across the symmetry plane and adjacent planes. Look for any peak whose spatial signature has a node at the symmetry plane (= antibonding signature).
- Output: per-config table of (centroid frequency, Q, peak count, "antibonding-detected: Y/N at this readout offset").

**Predictions:**
- P1 (hypothesis 1): antibonding peak appears at 27 MHz × √(1 + 2κ/ω₀) for some κ; smaller Q than bonding by ~10× (low SNR explains the prior miss). Falsifier: no peak in the [27 MHz, 540 MHz] band at any readout location.
- P2 (hypothesis 2): antibonding peak is detectable when readout sits ≥ 1 cell-radius off the symmetry plane. Falsifier: same null result at off-plane readouts.
- P3 (hypothesis 3): no doublet structure under any readout; coupled-mode theory does not describe this regime. Composite chamber CRIT analysis must be revisited from scratch.

**Cost:** ~15-30 min of analysis (Python script reading the existing pickle). NO new FDTD time. Can run on local box now.

**Why priority 3b** (right after the prism_11 cycle test): they're sibling re-analyses of existing data, both sharpening hypotheses for tests behind them in the queue. Both should run before the wall-material queue fires on Hetzner, since both inform the JJ-Wall-σ analysis.

## 4. Fibonacci-ratio drive frequency hypothesis

Sweep drive frequency across f₀ × {1.500, 1.618, 1.707, 1.751, 1.799} on a multi-band-capable shape (e.g., 120-cell). Measure which mode subset and eigenvalue ratio class dominates at each.

- Confirms: drive frequency is a clean lever for selecting `dim_context`.
- Falsifies: drive frequency just selects mode subset; `dim_context` is locked at fabrication.

If confirmed, the compiler gets a discrete 5-value `band` parameter on the program surface.

## 5. Test U — Waveguide-coupled pair at meta-resonance

The first real cluster-layer test, if coupled-mode theory math passes.

- Two cavities (bicone or octahedron) joined by a waveguide rather than a septum + aperture.
- Sweep drive frequency to find the coupled-cavity meta-resonance.
- Measure energy transfer between cavities at the meta-resonance.
- Acceptance: ≥ −10 dB coupling (vs Test O's −41 dB) AND a measurable meta-resonance peak distinct from individual cavity peaks.

Costs nothing if Test O's FDTD framework is reused with waveguide geometry.

## 6. Amplitude convention sweep

Sweep f at three amplitude conventions (constant E, constant energy-per-pulse, constant peak power) on a fixed shape (bicone).

- If conventions produce degenerate fingerprints → pick one.
- If conventions produce distinct fingerprints → all three become operations the compiler can specify (per `feedback_measurable_signal_use_it.md`).

## 7. Cavity Q vs drive frequency

Sweep f for the validated primitives (bicone, octahedron), measure Q at each operating point. Confirms or refines the 1/√f surface-loss assumption used in `frequency_scaling.md`.

## 8. 256³ fingerprint asymptote

Test G2 converged at 192³ → 81 peaks but the count was still monotonically increasing. Run one more grid step (256³) to confirm the true asymptote.

Low priority — convergence is already adequate for current claims.

## 9. End-to-end synthetic workload (out of scope for current phase)

Compile a 3-layer MLP onto cavity drive schedules, run on FDTD-as-hardware. Biggest single credibility lift; converts the substrate from "promising primitives" to "working pipeline."

Out of scope until cluster validation completes. Worth designing now so the eventual run is ready.

## Test H series — 2D primitives (dimensional axis, surfaced 2026-05-11)

Per `architecture/01b_cell_layer_dimensional_axis.md`. Validates the 2D primitive class as additive (not degenerate) at the cell layer.

### Test H1 — Single hex K2 rank under F-2

**Question:** Does a single 2D hex cavity (puck topology: conductive walls + ground plane + dielectric cap) have effective rank ≥ 3 under F-2 coherent drive?

**Config:**
- Quasi-2D hex resonator. Hex edge length set to give similar fundamental mode frequency as the validated 3D bicone (~1 GHz). Z-thickness ~5-10× smaller than xy extent (puck topology).
- Conductive walls on all 6 hex sides + top and bottom planes (lossy boundary at edges to mimic real fab).
- F-2 protocol: 3-source coherent drive at f=1.125 GHz (matching Test T), decoh=0.1, 3000 steps.
- Readout at 6 vertex positions (hex corners) and 1 center.
- SVD of [7 × spectrum_bins] matrix.

**Predictions:**
- P1: effective rank ≥ 3 at 5% threshold. Falsifier: rank ≤ 2.
- P2: top SV / 2nd SV ratio < 3 (well-distributed, not one dominant mode). Falsifier: ratio > 5 (dominance, similar to antiprism_8fold).
- P3: cosine similarity to bicone fingerprint < 0.5. Falsifier: cosine > 0.9 (2D is a slice of 3D bicone, not additive).

**Engine note:** current `tpu_resim_engine.py` is 3D. Use it with a thin Z dimension + conductive top/bottom planes to simulate puck topology rather than implementing a separate 2D engine.

### Test H2 — 7-hex cluster K2 (Level 1 node)

**Question:** Does a cluster of 7 hexes (1 center + 6 neighbors sharing edges) produce cluster-scale fingerprint structure that exceeds the sum of individual hex fingerprints?

**Config:**
- 7 hexes in standard hex-cluster arrangement. Shared edges at fixed gap (representing the "edge coupling" mechanism).
- Same F-2 protocol; 3 sources drive the central hex.
- Readout at each of the 7 hex centers + 6 outer vertices = 13+ readout points.
- SVD of [N_readout × spectrum_bins] matrix.

**Predictions:**
- P1: cluster effective rank ≥ 1.5× single-hex rank. Falsifier: cluster rank ≈ single rank (cells are decoupled or fully correlated).
- P2: cluster fingerprint has spectral peaks NOT present in single-hex fingerprint (cross-cell modes). Falsifier: cluster spectrum = single-hex spectrum (no new modes).

**Why this matters:** validates the 2D cluster mechanism (shared-edge coupling) BEFORE any 3D cluster work. If H2 succeeds, the 2D path provides a cluster-validation route independent of Test O2.

### Test H3 — Shared-edge coupling sweep (the 2D analog of Test O2)

**Question:** Does 2D shared-edge coupling between two hex cavities produce ≥ −10 dB energy transfer at meta-resonance?

**Config:**
- 2 adjacent hex cavities sharing one edge.
- Edge gap swept across [0% (closed), 10%, 20%, 30%, 50%] of edge length.
- Drive cavity 1 at the predicted meta-resonance frequency for each gap setting.
- Measure E_field in both cavities.

**Predictions:**
- P1: coupling at 30% gap and meta-resonance drive ≥ −10 dB. Falsifier: coupling ≤ −20 dB.
- P2: clear meta-resonance peak appears at ω₀ ± κ for non-zero gap. Falsifier: only original cavity peaks present.

**Why this matters:** if H3 succeeds, 2D shared-edge coupling REPLACES the engineered-window / alternative-conductor / 3D-meta-resonance gymnastics of `02_cluster_coupled_mode_analysis.md`. The cluster-layer gate would land trivially in 2D.

### H-series priority

H1 first (gates everything; if 2D hex is degenerate, the dim axis is just a manufacturing story, not a compute story). H2 if H1 passes. H3 in parallel with H2 (no dependency between them).
