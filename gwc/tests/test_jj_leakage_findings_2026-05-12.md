# Test JJ — Leakage, Novel-Tone, and Boundary-Hotspot Findings (first 100 configs)

**Date:** 2026-05-12
**Status:** Mid-sweep analysis (sweep still running, 99 of ~planned ~3-day total configs analyzed).
**Sim still running:** PID 2699390+ on Hetzner <BOX1_IP>, full sweep continues uninterrupted.
**Source data:** `/root/tpu_resim_2026_05_09/results_test_jj/<config_id>/` (per-config dirs with vert_spec, baseline_vert, joint_spectrum, freqs).
**Analysis script:** `/root/tpu_resim_2026_05_09/jj_leakage_analysis.py`.
**Summary CSV:** `/root/tpu_resim_2026_05_09/jj_leakage_summary.csv`.

## Motivation

Test JJ's pre-registered emergence metric (`cos_joint_vs_r1` from `derive_fingerprint`) sat at machine epsilon (10⁻¹⁰ to 10⁻¹⁶) across the entire rolling summary, with `emergence_flag=0` everywhere. Two reframes drove this analysis:

1. **Stable-base-layer hypothesis (Jonathan):** zero emergence in the global metric may not be a null result — it may be confirmation that single-cell fingerprints survive coupling untouched. If true, we'd want a sharper metric that doesn't average over the whole cavity.
2. **Spectral-leakage hypothesis (linear coupled-mode theory):** linear Maxwell coupling cannot produce frequency mixing. The signature it CAN produce is direct leakage — fA appears in cell B's spectrum, fB appears in cell A's. Top-peak binning erases small leakage peaks; per-bin power doesn't.

We computed three orthogonal metrics over the per-vertex spectra:

- **Direct leakage at the partner's drive frequency** (windowed power at fB in cell A, and fA in cell B)
- **Novel-tone emergence** in (joint − solo_sum), categorized by frequency against {fA, fB, sum, diff, 2fA, 2fB, 2fA−fB, 2fB−fA, 3fA−2fB, ...}
- **Per-vertex localization** of leakage (max-vertex / mean-vertex ratio, and which vertex ID dominates)

## Headline findings

### 1. Cells stay rigid under coupling

| Metric | Result |
|---|---|
| `cos_agg_cellA_vs_solo` | 1.0 (median, mean), std 1.6×10⁻¹¹, range [1.0, 1.0] |
| `cos_agg_cellB_vs_solo` | 1.0, std 1.0×10⁻¹¹ |
| `drift_A_top_mhz` | 0 (all configs) |
| `drift_B_top_mhz` | 0 (all configs) |

The aggregate spectrum of each cell, summed across its vertices, is identical to the solo-cell spectrum to 11 decimal places. The dominant cavity mode does not shift in the presence of the neighbor. **Confirms stable-base-layer hypothesis with high confidence.** This is good for GWC's architectural claim that each cell is a stable primitive whose function does not depend on cluster context.

### 2. Coupling signal is real, small, and lives in direct-leakage tones — not in intermodulation

Of 990 "novel" peaks examined (top-10 per config × 99 configs) in (joint − solo_sum):

| Category | Count | % | Interpretation |
|---|---|---|---|
| fA appearing in either cell | 151 | 15.3% | Direct leakage of cell A's drive |
| fB appearing in either cell | 96 | 9.7% | Direct leakage of cell B's drive |
| 2fB second harmonic | 13 | 1.3% | Likely native-mode response near 2fB, not true SHG |
| fA + fB (sum tone) | 4 | 0.4% | Negligible |
| 2fA, 2fA−fB, 2fB−fA, 3fA−2fB, 3fB−2fA | **0** | **0%** | **Zero true intermodulation** |
| unknown (see §3) | 674 | 68.1% | Mostly FFT-windowing artifact |

The intermodulation slots that would indicate nonlinearity are stone-cold empty. The engine is behaving as pure linear Maxwell exactly as `tpu_resim_engine.py` was confirmed to be on 2026-05-11 (see changelog: "GWC FDTD engine confirmed LINEAR"). The coupling signature is exclusively each drive leaking into the other cavity — the textbook coupled-mode-theory signature of weak linear coupling.

### 3. Most "novel" power is an FFT-leakage artifact, not physics

Sorting unknown-category peaks by frequency, 60%+ cluster below 300 MHz at a 39 MHz comb (0, 39, 79, 118, 157 MHz...). 39 MHz is the FFT bin width for this simulation length (≈26 ns active time at SAMPLE_EVERY=2). The structure is windowing leakage from a near-DC envelope component (the F-2 pulse train's slow envelope), spreading across the lowest few bins. This is not "new tones from coupling" — it's spectral leakage in the analysis. **De-noting these as artifact: there is no genuine novel-tone emergence beyond direct fA/fB leakage.**

A second small cluster at ~10 GHz corresponds to native cavity modes (octahedron's top spectral content lives at 3–30 GHz per Test U baseline runs).

### 4. Coupling strength is topology-stratified — near-field dominates

Median `novel_total_power` (proxy for total coupling-induced spectral content, including FFT artifact and real leakage):

| Topology | n | Localization (max-vtx/mean-vtx) | Novel power median |
|---|---|---|---|
| aperture | 49 | **7.0×** (most concentrated) | 3.8 × 10⁵ |
| shared_wall | 25 | 5.7× | 6.1 × 10⁵ |
| **near_field** | **25** | 3.7× (most spread) | **1.2 × 10⁹** |

**Near-field coupling is ~3000× louder than aperture or shared-wall.** This is the strongest cluster-coupling signature observed in the entire test program — including the failed aperture-rescue attempt in Test O2.

The localization trend is geometrically clean: narrow coupling channels (aperture) funnel the leakage onto a few vertices; broad coupling (near-field) spreads it across many. Localization index is the right complement to novel-tone amplitude for characterizing cluster coupling.

### 5. Boundary hotspots are real and geometric

Per-vertex max-leakage tally across all configs:

| Cell | Max-leakage vertex distribution | Dominant vertex | Hit rate |
|---|---|---|---|
| A | {v0: 28, v2: 18, v1: 18, v4: 17, v5: 10, v3: 8} | v0 | 28% |
| B | {v2: 29, v0: 28, v1: 22, v3: 12, v4: 7, v5: 1} | v2 | 29% |

For octahedron primitives with separation along (say) +x: vertex 0 ≈ (+r, 0, 0) on cell A faces the neighbor; vertex 2 ≈ (0, +r, 0) on cell B sits near the coupling plane in the standard JJ geometry. The asymmetry of dominant vertex IDs between A and B is consistent with these being the **geometrically boundary-facing vertices**, not the bulk.

The localization is moderate (4–7×) not extreme (>100×), so the leakage is not strictly one-vertex — it's biased toward the boundary but distributes some content to the rest of the cavity. This matches the picture of a near-field decay from the boundary into the cavity interior.

## Implications for the cluster-layer arc

1. **Test JJ's `cos_joint_vs_r1` metric is the wrong instrument.** It averages over all vertices and the whole spectrum. The signal lives in 1–2 boundary vertices in narrow (50 MHz wide) bands at fA and fB. A bulk-average cosine will be ~1 always, regardless of coupling strength. The right metric for the rolling summary going forward:

   ```
   leakage_score = mean(amplitude_at_partner_drive_freq) / mean(solo_amplitude_at_same_freq)
   restricted to: boundary-facing vertices (geometric pre-filter)
   ```

   This should be added to `derive_fingerprint` alongside the existing metrics — does not invalidate prior runs.

2. **Near-field topology has 3000× more coupling power than aperture or shared-wall.** The cluster arc's path forward is **near-field-coupled-pair experiments**, not aperture-rescue. Recommend a follow-up test:

   - **Test JJ-NF (near-field separation sweep):** octahedron+octahedron at near-field topology, separation R = 1.5, 2.0, 2.5, 3.0, 3.5, 4.0 cell radii. Map leakage vs distance. Expectation: exponential decay with characteristic length ~ R_cavity, dominant on boundary vertices.

3. **The geometric circuit-language framing tightens.** The boundary vertex IS the circuit element. Inputs from neighbor cells arrive there. This maps directly onto the lattice/circuit project's "shared-edge coupling" framing for 2D primitives, and on `architecture/01b_cell_layer_dimensional_axis.md` Test H3 (2D shared-edge cluster path). The 3D version of the same architecture is: boundary-vertex coupling, not bulk-mode mixing.

4. **The "stable cells + boundary coupling" architecture is COMPUTATIONALLY desirable.** Cells preserve their function regardless of context (compositional). Coupling happens through well-defined I/O ports (boundary vertices). This is the textbook architecture of a tiled processor — VLSI cells on a substrate, neurons on a 2D cortex, register-to-bus on a CPU die. It's not surprising — but having empirical evidence that GWC primitives have this property is load-bearing for the architecture/01b primitive_dim claim.

## Implications for cipher v12 / TLT cross-reference

The bulk of the "novel" power was windowing artifact, but the structured 39 MHz comb is **itself geometric**: it's the resolution scale at which the F-2 pulse envelope interacts with the simulation window length. This is a reminder for the cipher v12 dim_context work — the Fibonacci-band claims involve very narrow frequency separations (per `physics/resolvability_ceiling.md`, pentanacci dims sit ~0.001 apart in ratio). Any future cluster-layer FDTD probing dim_context selectivity will need sample durations long enough that the FFT bin width is small compared to the inter-band spacing.

For the f_max_temporal + global_r ≈ FRAMERATE conservation prediction (SIM-003 v7), Test JJ does not bear on it directly — both quantities live in the same single-cell spectrum and would not be affected by linear cluster coupling of the type seen here.

## What this does NOT say

- It does not say cluster-layer emergence is impossible in GWC. It says **bulk-mode emergence does not happen in linear weakly-coupled cavity pairs**, which was the strong-form aperture-coupling claim from Patent 7. A weak boundary-localized coupling channel does exist, especially in near-field.
- It does not say shared-wall coupling is dead. The 25 shared_wall configs are weak (6×10⁵ novel power, similar to aperture), but this is for a default FDTD wall (presumably thick perfect conductor). With engineered wall materials (see §6 below), shared-wall coupling could be made much stronger. Materials physics — not geometry — is the next variable to vary in the shared-wall arc.
- It does not invalidate Test O / O2's "aperture coupling is dead at -41 dB" finding. It refines it: the leakage that DOES exist is geometrically localized and not detectable in bulk cosine metrics.

## Open follow-ups

- (Highest leverage) Add `boundary_vertex_leakage_score` to `derive_fingerprint` in the JJ script. Run on the remaining ~2 days of sweep.
- Spec Test JJ-NF (near-field separation sweep, see §1 implications, item 2).
- Spec Test JJ-Wall (shared-wall *material* sweep — replace the default wall conductor with thin-film / FSS / lower-σ / magnetic / dielectric to map the materials axis).
- Cross-reference: surface the per-vertex leakage data with the cross_project_analyses lattice/circuit "shared-edge coupling" framing (Q7/Q8 paused-work). The empirical pair-circuit data the lattice/circuit project was waiting on is being generated by JJ right now.
