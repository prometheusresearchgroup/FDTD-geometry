# Canonical State — Geometric Wave Compute

**Last updated:** 2026-05-22 (near-field coupling formalized; engine + dictionary bookkeeping corrected — see changelog)
**Status:** Cell layer characterized + extended with 3 new validated primitives (icosa, C60, 24-cell-3Dproj). Cluster-via-aperture branch FALSIFIED with empirical meta-resonance data (Test O2). Live cluster paths: H3 (2D shared-edge), Test W (waveguide, not yet specced), Test JJ in-flight (Fibonacci stack pairs). Compiler still paused. White paper + Patents 5–12 deleted 2026-05-10 (drafted under confused framing). **2026-05-14 memory-layer audit** (post Test 3a/3b): three-class memory primitive framing collapses to one validated class (envelope-lock register, prism_7fold). Cycle-attractor class FALSIFIED at noise control. Fixed-point-trap class ORPHANED — bicone canonical retracted as artifact, and a sweep of all 682 JJ configs found 100 % in the uncoupled-regime null (`|mag_ratio − 1| < 0.001`), so no replacement candidate exists in current data. User pivot 2026-05-14: bilateral/directional propagation channel may be the right primitive class — lit-search + direct-search active.

This file is the single source of truth for "where are we right now." If it conflicts with anything else in this folder, this file wins.

## One-paragraph summary

GWC is a passive electromagnetic compute substrate where cavity geometry encodes operations and drive parameters (frequency, amplitude, decoherence, drive mode, phase) program which operation runs at each instant on the same hardware. Output is a multi-dimensional spectral-spatial fingerprint rather than a digit. Compute is hierarchical (cell → cluster → region → device) with cross-scale mode coupling as the compute language. Memory is intrinsic to mode persistence at different timescales. The cell layer is well-validated; the cluster layer (the differentiator vs Mythic / Lightmatter / Groq) is the live open question, gated on coupled-mode theory analytical work.

## What's true (sourced)

### Cell layer — validated

| Claim | Source |
|---|---|
| Bicone has 10 independent vertex channels under F-2 drive | Test K2 (`tpu_resim_2026_05_09/results_test_k2/`) — rank 10/10, all SVs ≥ 5% of max |
| Bicone has ~81 intrinsic modes; drive parameters select subsets | Test Q (`results_test_q/`) — white noise drive reveals 81 modes |
| ~100 distinguishable states per cycle (bicone) | K2 rank × ~10 peaks/vertex |
| Octahedron has 6 independent vertex channels | Test K2 — rank 6/6 |
| Engine accurate <2% on flat walls (polyhedral cavities) | Test J2 (`results_test_j2/`) — cubic cavity validation |
| Bicone fab-tolerant ±10% radius → 11% peak-count drift | Test H2 (`results_test_h2/`) |
| Fingerprint metric converges with FDTD grid (64³:57 → 192³:81 peaks) | Test G2 (`results_test_g2/`) — 6.2% diff last-two, asymptote may be 5–10% above 192³ |
| +64 dB SNR headroom at 1 W drive | SNR/power budget analysis 2026-05-10 (thermal floor −94 dBm/100MHz) |
| Statistical replicability ~3% CV under amplitude/position perturbation | Test N (`results_test_n/`) |
| Decoherence is a program selector, not a tuning knob (~70% peak turnover between adjacent decoh values) | Test F-2 + `findings/test_f2_synthesis.md` |
| Polyhedral cavity provides ≥5× modal-density amplification of structured drive | Test Q (revised Patent 6 claim post Test M source artifact) |
| Icosahedron has 12 independent vertex channels under F-2 drive (meanCos=0.46) | Test B1 (`results_test_b1/`, 2026-05-11) |
| C60 (truncated icosahedron) has rank 49/60 at 5% threshold, 217 unique peaks, INDEPENDENT (meanCos=0.49) | Test B1 |
| 24-cell 3D-projection has 15 independent vertex channels (meanCos=0.47) | Test B1 |
| Cuboctahedron has rank 12/12 but PARTIAL independence (meanCos=0.53 > 0.5) | Test B1 |
| G2 grid-convergence asymptote pinned at ~80-81 peaks (64→57, 96→69, 128→76, 192→81, 256→80) | Test C1 (`results_test_c1/`) |
| Drive_mode (unison vs rotation) is a real program-surface axis on octahedron (cos=0.83) but inconclusive on bicone (cos=0.91) — geometry-dependent | Test B2 (`results_test_b2/`) |
| Fingerprint shape is fully invariant under amplitude scaling (cos=1.00000 across A=0.01 to A=10; peak count identical) — A is gain knob, not program axis | Test B3 (`results_test_b3/`). Confirms `physics/amplitude_confound.md` |
| **prism_7fold pair joint spectrum has BW variance 4.4 % pooled / 2.8 % near_field — tightest lock in entire JJ dataset.** Drive-and-decoh-invariant. **Independently confirmed 2026-05-14 as outside textbook coupled-mode theory** — CMT v1 predictor has 87-91 % centroid error on prism_7fold across all topologies; the {7}-fold envelope lock is genuine new physics, not standard CCQED. | Test JJ comprehensive (`tests/test_jj_comprehensive_2026-05-13.md` § 7), JJ prism extended (`tests/test_jj_prism_extended_2026-05-14.md`), CMT v1 validation (`tests/lookup_findings/23_cmt_predictor_layer2_unlock_2026-05-14.md`) |
| **prism_11fold pair joint spectrum has BW variance 4.9 % pooled / 2.9 % near_field — comparable lock to prism_7. Near_field is a NEW compute primitive: 12 GHz wideband, 25-peak high-density modulator distinct from octa near_field.** | `tests/test_jj_prism_extended_2026-05-14.md` |
| **prism_13fold pair joint BW variance 7.1 % on partial n=56 of 150** — within prediction band 8-12 %, low edge. First-order Chebsyshev `2·cos(2π/13)` SUPPRESSED relative to octa baseline; **provisional Bessel/cylinder asymptotic regime hypothesis** ([[project_prism_13fold_bessel_regime]]) — needs full n=150 to confirm. | `tests/test_jj_prism_extended_2026-05-14.md` |
| **The lower-order Chebyshev ratio `2·cos(2π/N)` over-represents in joint spectra generically across the prism family ({5,7,11,13}) — NOT {7}-special.** Earlier "{7}-fold Fibonacci attractor" framing superseded; see [[project_prism_chebyshev_attractor]]. | JJ prism extended doc + 681-record dataframe `data/2026_05_14_pull/jj_fingerprints.pkl` |
| **bicone shared_wall hidden BW lock**: pooled 4.0 % CV, comparable to a 7-fold prism — masked in pooled-shape views. | `tests/test_jj_prism_extended_2026-05-14.md` |
| **Math correction:** 2026-05-13 doc's value `1.247` was labeled `2·cos(π/7)`; correct label is `2·cos(2π/7)` (i.e. second-order Chebyshev). `2·cos(π/7) ≈ 1.802` is a different number. Memory `[[project_two_cos_pi7_dominance]]` and minimal-polynomial `x³ + x² − 2x − 1 = 0` corrected. | Math review during JJ prism extended analysis 2026-05-14 |

### Cell layer — falsified / dropped

| Claim | What replaced it | Source |
|---|---|---|
| `square_planar` is a 4-channel switching primitive | DEGENERATE: rank 1 under F-2 coherent drive | Test K2 |
| `bicone_asymmetric` is a separate primitive | DATA BUG: identical vertex JSON to `bicone` | Test K2 + manual JSON inspection |
| `trigonal_pyramidal` has 4 effective vertices | 3 effective: vertex 4 sits at a true geometric mode node (confirmed under float64) | Test P (`results_test_p/`) |
| Patent 6: "discrete two-regime selector" property of cavity | SOURCE ARTIFACT: the d=0.5 dip is in the modulated source spectrum (sinc cancellation of even harmonics at duty 0.5), not the cavity. Cavity faithfully amplifies it. | Test M (`results_test_m/`) |
| Patent 7: aperture-coupled cavities form a Level-1 meta-cavity | Coupling at max aperture (28% R) is −41 dB. Far too weak for "two cavities resonating as one." Aperture coupling FALSIFIED. Shared-wall radiation cascade (Option B) is the remaining live mechanism. | Test O (`results_test_o/`) |
| Patent 7 rescue: meta-resonance drive lifts aperture coupling | FALSIFIED. Test O2 (5 sub-runs at 28%R and 21%R with κ-derived meta± drives) all measured -38.7 to -40.3 dB. Meta-resonance drives slightly WORSE than f0_control. Aperture branch closed. | Test O2 (`results_test_o2/`, 2026-05-11) |
| Hypothesis: Fibonacci-pair drive ratios select dim_context band (1.5=2D, φ=3D, 1.707=4D, 1.751=5D, 1.799=6D) | At cell layer: FAILS for bicone + 120cell. Cavity native band dominates regardless of drive ratio (response_band="6D" for all 10 sweep configs except f_1321=1.799 which matches by construction). Drive-frequency-as-band-selector is not the cell-layer band mechanism. Open: may still hold at cluster layer. | Test U (`results_test_u/`) |
| Square-planar drive_mode rotation universally inferior in 3D (REG-stale gotcha) | RESOLVED — Test B2 shows drive_mode IS axis on octahedron (cos=0.83), inconclusive on bicone. Geometry-dependent, not universally inferior. REG-era stale gotcha now empirically replaced for GWC primitives. | Test B2 |

### Memory primitives — class audit (2026-05-14)

| Class | Status | Source |
|---|---|---|
| **Envelope-lock register** (prism_7fold near_field, drive-invariant `bw_lock_cv` ≈ 2.8 %) | **VALIDATED** | `tests/test_jj_prism_extended_2026-05-14.md` + [[project_seven_fold_spectral_lock_jj]] |
| **Fixed-point trap** (originally bicone × bicone near_field DC-collapse) | **ORPHANED 2026-05-14** — bicone canonical retracted as `\|E\|`-spectrum + uncoupled-null artifact (Test 3b); sweep of all 682 JJ configs found **100 %** with `\|mag_ratio − 1\| < 0.001`, no replacement candidate exists in current data | `tests/lookup_findings/18_test_bicone_antibonding_2026-05-14.md` + `data/2026_05_14_pull/jj_fingerprints.pkl` query + [[project_directional_channel_memory_pivot]] |
| **Multi-state attractor cycle** (proposed on prism_11fold near_field 25-peak structure) | **FALSIFIED at noise control 2026-05-14** — Test 3a greedy chain detector reproduced apparent 5-peak chain in 46 % of shuffled-noise nulls; steady-state caveat (>5000 steps) outstanding but does not revive the hypothesis | `tests/lookup_findings/17_test_jj_cycle_prism11_2026-05-14.md` + [[project_cycle_attractor_memory]] |
| **Bilateral / directional propagation channel** (user pivot 2026-05-14: hold by motion-along-path rather than static lock) | **OPEN — 3 candidates queued (Tests JJ-Dir-1/2/3): FMO ladder, K-nacci CROW chain, microwave delay-loop. All gate on `E_z` probe (now landed).** | [[project_directional_channel_memory_pivot]] + `tests/lookup_findings/19_lit_review_directional_channel_memory_2026-05-14.md` |
| **Completion-latch** (user lightning-leader insight 2026-05-14: many exploratory branches held simultaneously; resolution gated by destination-condition match) | **OPEN — 3 candidates queued (Tests JJ-CL-1/2/3): Fink time-reversal-mirror in single GWC cavity, engineered-absorber-boundary asymmetry pair, delayed-choice signature reorganization of existing 682-config JJ data (no new FDTD, ~1h).** Classical-EM existence proof via Fink-Lerosey 2.45 GHz sub-wavelength focusing. All gate on `E_z` probe (now landed). | [[project_completion_latch_primitive]] + `tests/lookup_findings/20_lit_review_completion_latch_2026-05-14.md` |

**Implication for architecture-summary text.** The "Memory is intrinsic to mode persistence at different timescales (cell≈register, cluster≈working, region≈cache, device≈program state)" framing in the Architecture section below remains valid as a *scale claim*, but the *primitive-class enumeration* underneath it is currently: 1 validated (envelope-lock), 1 orphaned (fixed-point), 1 falsified (cycle-attractor), 1 in-search (directional channel). White papers and patent claims should not assert three validated primitive classes.

### Architecture

| Claim | Source |
|---|---|
| Four scales compute simultaneously (cell, cluster, region, device) with cross-scale mode coupling as compute language | `project_geometric_compute_hierarchical_architecture.md` (canonical, 2026-05-09 surfaced explicitly 2026-05-10) |
| Memory is intrinsic to mode persistence at different timescales (cell≈register, cluster≈working, region≈cache, device≈program state) | Same |
| **Inter-cell coupling channel = near-field (reactive/probe-mediated).** Aperture coupling (Option A) falsified (Test O/O2). Standard shared-wall radiation cascade analytically dead (machined Al d/δ_s > 700) and empirically weak under PEC walls. Near-field is the empirically dominant channel: ~3000× aperture/shared-wall power, and a boundary-localized coupling signal confirmed by JJ re-analysis (Wilcoxon p ≈ 1.9×10⁻⁶, 2026-05-22). OPEN: this is a linear coupling channel, not yet collective compute emergence — promotion gated on a near-field N≥3 test. | `physics/near_field_coupling.md`; Test O/O2; JJ leakage 2026-05-12 + re-analysis 2026-05-22 |

### Dim_context (Fibonacci band axis, from cipher v12 + TLT)

| Claim | Source |
|---|---|
| The dim_context axis has 15 bands across 5 meta-cycles. Meta-cycle m uses K-nacci recurrence with K = F(m+2) (i.e., K = 2, 3, 5, 8, 13). Limit constants approach 2 at the super-meta-cycle close. | User clarification 2026-05-11 + `physics/fibonacci_bands.md` |
| Cell layer = meta-cycle 1 (K=2 binary), cluster = meta-cycle 2 (K=3 tribonacci), region = meta-cycle 3 (K=5 pentanacci), device = meta-cycle 4 (K=8 octonacci) | Same |
| Framerate per band = Fibonacci/8: 2/8, 5/8, 8/8=c, 13/8, 21/8, 34/8 (verified for dims 1–6; generalization to dims 7–15 is OPEN) | SIM-003 v7 |
| Conserved sum: `f_max_temporal(d) + global_r(d) ≈ FRAMERATE[d]` | SIM-003 v7 prediction P6 |
| Each band has r=0.5 overflow ceiling; excess cascades into next band | TLT-001 + SIM-003 v3/v7 |
| Cipher v12.5 CN→band rule: CN≤6 → {2,3}; CN≥7 + high-sphericity → {3,5}; CN≥7 + low-sphericity → largest factor of N. Validated 88.6% on native domain (hi-sph CN≥7 bucket 3.8% — low-confidence). | `cipher_v12/` docs; findings 61/75 |
| The multi-dim heatmap library (**24,427 files**, 16 subfolders) at `research_data_raw/cipher_v12/` is the cell-layer fingerprint dictionary. Caveat: `peaks_top5` are drive harmonics, not eigenmodes — index magnitudes / `cavity_eigenfrequencies.json`, not peak positions. | Direct file count 2026-05-22; `research_data_raw/cipher_v12/DICTIONARY_MANIFEST.md` |
| Thermal regime sets meta-cycle reach: room-temp Al → meta-cycles 1–3; cryogenic 4K SC Nb → meta-cycles 1–5. 4K is two orders of magnitude warmer than quantum-compute's 20 mK requirement; much cheaper. | `physics/thermal_scaling.md` |

### Cipher version pointer (2026-05-22)

GWC consumes the cipher framework in two places — keep both versions in view:

- **Cipher v12 / v12.5** — `geometric_wave_compute/cipher_v12/` docs + the
  `research_data_raw/cipher_v12/` fingerprint dictionary. **Canonical for
  atomic-symmetry / shape classification** (the CN→band rule, the cell-layer
  cost-model dictionary). This is what the compiler indexes today.
- **Cipher v13** — `geometric_wave_compute/cipher_v13/` (+ `external_research/`
  synthesis docs). **The current primary version** — the clear winner: it owns
  the nuclear / quark / EWK / group-theoretic / dimensional-trajectory
  extensions, the K-nacci-per-cycle correction, the apex-overlay /
  argmax-selector lock, and the dimensional-tower frontier. v13 supersedes v12
  as the framework of record; v12.5 is retained only as the validated
  atomic-symmetry classifier feeding the cell layer.

When a doc cites "cipher," it should now point to **v13** for framework/theory
and to **v12.5** specifically for shape-band classification.

## What's open (the next moves)

### Gated next step — coupled-mode theory analytical sanity check

User committed 2026-05-10 evening: derive cross-scale coupling strength as a function of scale ratio and shared-wall aperture geometry. Pen-and-paper math BEFORE any further FDTD or fab. Cheapest falsifier for the multi-scale cascading claim.

### BLOCKING engine extension (promoted 2026-05-14) — phase-preserving probe (`E_z` not `|E|`)

Three independent research threads now gate on this single engine change:
1. Bicone confirmatory re-sim with symmetric injection (Thread 18 follow-up)
2. BC-Trap-Composite re-baselining off the actual `~1.0003` linear-superposition null
3. All three queued directional-channel tests JJ-Dir-1/2/3 (FMO ladder, delay-loop, K-nacci CROW chain — see `tests/lookup_findings/19_lit_review_directional_channel_memory_2026-05-14.md`)

The `|E|` magnitude probe (current engine default) systematically erases phase information — it created the bicone DC-collapse artifact (Thread 18) and renders the JJ catalog blind to A↔B directional asymmetry (median asym 0.0000 across all three topologies including aperture, which is structurally one-way). Without `E_z` no directional/bilateral memory primitive can be empirically identified in any new sweep, no matter the sweep size.

### Standing architectural rule (added 2026-05-14)

Any proposed memory primitive — especially directional/bilateral candidates — must answer: *"where does the operator control where the held information sits, and when it's read."* Curvature-imposed field-location (the toroid / WGM / ring failure mode — corroborated empirically by plasma research and by 2026-05-14 lit review) is NOT an acceptable answer. Excludes: closed-loop curved cavities at cluster layer. Preserves: chains, ladders, Y-junctions, open-ended waveguide segments, dephasing ladders, CROWs with end-terminations.

### Cluster layer — never measured

- Cluster-layer fingerprint dictionary (multiple cells driven cooperatively, output read at cluster level)
- Cross-layer mixing characterization (cell outputs entering cluster, cluster mixing them, observing the new fingerprint)
- Multi-stage cascade data (cell → cluster → region with sensors at each)

### Region and device layers

Downstream of cluster validation. Do not draw or sketch yet.

### Operating-convention questions (data-driven, not pre-decided)

Per user feedback `feedback_measurable_signal_use_it.md`, these are NOT either-or:

- **Amplitude (A)**: RESOLVED 2026-05-11 — GWC FDTD engine is linear Maxwell, so A is a gain knob in sims (fingerprint shape invariant under A scaling). A removed from sim-level program surface. Re-introduced if/when nonlinear engine extension or bench-prototype data shows A carries signal. The REG α·u⁴ confound does NOT propagate to GWC. See `physics/amplitude_confound.md`.
- **Primitive_dim (2D / 3D / 4D-projected)**: New axis surfaced 2026-05-11. Per `architecture/01b_cell_layer_dimensional_axis.md`. 2D primitives are photolithographic and native {2,3}; 3D are machined and native {3,5}+; 4D-projected are multi-tier and native {5,8}+. Pending Test H1 (single hex K2) for 2D rank validation. If H1 succeeds, primitive_dim is a real program-surface axis with massive manufacturing leverage (10⁵-10⁶× density advantage at 2D cells). Test H3 (shared-edge coupling) may also unlock a 2D cluster path simpler than 3D meta-resonance.
- **Drive mode**: unison vs rotation. The "rotation beats unison in 2D (39.4%), loses in 3D (1.63× vs 2.08×)" gotcha was sourced 2026-05-11 to REG preliminary notes (2026-03-15/16) and is **STALE / SUPERSEDED** by the REG production run (2026-03-21, no rotation advantage in 3D). Drive_mode for GWC primitives has never been swept under F-2 — UNCHARACTERIZED for cell-layer purposes. See `physics/decoherence_selector.md`.
- **Drive frequency**: arbitrary GHz vs Fibonacci-ratio GHz (1.5, 1.618, 1.707, 1.751, 1.799). Worth probing whether band-ratio drive frequencies bias `dim_context` cleanly.

### Wider-vocabulary primitives — Test T pending; JJ phase-1 prism extended DELIVERED

`tpu_resim_2026_05_09/results_test_t/test_t_results.json` swept prism_7fold, prism_11fold, prism_13fold, antiprism_8fold, dipyramid_12fold, 120cell at f=1.125 GHz, decoh=0.1 — **single-cavity** characterization. Test T results have NOT yet been integrated into `primitives/{validated,marginal,falsified}.md`.

**RESOLVED at the coupled-pair scale 2026-05-14:** JJ phase-1 prism extended analysis delivered the coupled-pair characterization for prism_7/11/13 (entries added to "Cell layer — validated" above). Single-cavity Test T integration is still outstanding but lower-priority — JJ data subsumes it for the cluster-coupling question. Action: when next touching `primitives/`, fold the prism_7/11/13 single-cavity Test T data in alongside the coupled-pair JJ findings.

## What's been deleted

- `prometheus_research_group/papers/WHITE_PAPER_geometric_wave_compute.md` — deleted 2026-05-10 (confused framing).
- `prometheus_research_group/patents/geometric_wave_compute_outlines/` — entire directory of 8 patent outlines deleted 2026-05-10 (drafted under confused framing).
- Patents 1 (TPU) and 2 (Generator/Battery) remain filed at USPTO. Patent 6 needs rebuild post Test M.

## Confidence levels

- **High confidence:** cell-layer bicone characterization, F-2 fingerprint methodology, decoh-as-selector, +64 dB SNR margin, engine accuracy on flat walls.
- **Medium confidence:** Fibonacci-band reading of dim_context (theory + SIM-003 sims, not yet directly measured in a GWC cavity drive experiment).
- **Low confidence / unresolved:** cluster-layer claims (never measured), rotation-vs-unison drive mode trade in 3D (gotcha unsourced), amplitude convention choice (data pending).

## How to keep this file fresh

- Land any state-changing finding in `changelog.md` first.
- If the finding changes a "what's true" or "what's open" entry, edit this file in the same session.
- Bump the "Last updated" date at the top.
- Never leave a citation slot blank. If you can't cite it, mark `UNSOURCED` so it gets re-derived or removed.
