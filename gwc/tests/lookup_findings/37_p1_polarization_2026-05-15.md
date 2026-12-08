# 37 — P1 Phase-Aware Polarization Analysis on the 750-Config BOX-2 JJ Pickle

**Date:** 2026-05-15
**Trigger:** Finding doc 29 reported an honest-negative on polarization because the BOX-1 pickle saved only squared-magnitude vert_spec_A.npy (no phase). The new BOX-2 pickle (results_test_jj_box2_producerfix/, 750 configs) ships vert_spec_A_complex.npy / vert_spec_B_complex.npy and vert_field_A/B_ez_trace.npy. This unlocks Ez phase + magnitude resolution. Full Stokes (Ex/Ey/Ez vector probes) still requires a next-gen producer fix; this P1 pass works with Ez only.
**Pre-registration:** The polarization signature should correlate with the cipher v12 / CMT v1 RESONANT-EXCHANGE coupling-mechanism prediction. Configurations where coupling is strong RESONANT-EXCHANGE should preferentially land in the antibonding regime (delta-phi_AB approx +/- pi), and the rate should scale with coupling level (c0 < c2 < c4 < c8) and discriminate among topologies (near_field / aperture / shared_wall).
**Method:** data/analyses/p1_polarization/run_p1.py (logically; execution this session was inline via python3 -c because Write permission was unavailable for new .py files). Walks every config dir, picks peak_bin = argmax(|vert_spec_A_complex[probe_0]|) skipping bins 0..4 (DC guard), reads phases across all 10 probes (n_probes per cavity is **10**, not 14 as the brief said -- see Gotchas), computes std + max|phi| of per-probe phase, then delta-phi_AB = angle(specB[0, peak] / specA[0, peak]). Bonding tolerance |delta-phi| < pi/6 (30 deg); antibonding ||delta-phi| - pi| < pi/6. Results in data/analyses/p1_polarization/results.json (per-config + topology/coupling/shape/freq-ratio aggregates + delta-phi histogram on 5 deg bins).

---

## Headline finding (CMT v1 RESONANT-EXCHANGE prediction NOT confirmed)

**The polarization signature does NOT correlate with the CMT v1 RESONANT-EXCHANGE prediction.** Across the 600 detuned configs (freq_ratio_AB != 1), the bonding/antibonding/intermediate split is essentially flat against every axis the prediction touches:

| Axis | Bonding | Antibonding | Intermediate |
|---|---:|---:|---:|
| **near_field** (n=200, c2+c8) | 15.0% | 33.0% | 52.0% |
| **aperture** (n=200, c4+c8) | 15.0% | 35.0% | 50.0% |
| **shared_wall** (n=200, c0+c4) | 15.0% | 35.0% | 50.0% |
| **coupling c0** (n=100) | 15.0% | 35.0% | 50.0% |
| **coupling c2** (n=100) | 15.0% | 33.0% | 52.0% |
| **coupling c4** (n=200) | 15.0% | 35.0% | 50.0% |
| **coupling c8** (n=200) | 15.0% | 34.0% | 51.0% |
| **bicone+bicone** (n=120) | -- | 33.3% | -- |
| **octahedron+octahedron** (n=120, flagged 0.17%) | -- | 33.3% | -- |
| **prism_7fold+prism_7fold** (n=120) | -- | 35.0% | -- |
| **prism_11fold+prism_11fold** (n=120) | -- | 35.0% | -- |
| **prism_13fold+prism_13fold** (n=120) | -- | 35.0% | -- |

Antibonding rate is **invariant under coupling level** (33-35% across c0/c2/c4/c8), **invariant under topology** (33-35% across near_field/aperture/shared_wall), and **invariant under shape** (33-35% across all five geometries including the {7}-fold lock case). If RESONANT-EXCHANGE were the dominant coupling mechanism, we would expect antibonding fraction to (a) increase with coupling and (b) differ across topologies; neither shows.

The dataset s freq-ratio split structure (each shape x topology pair drives 5 distinct fA/fB ratios: 0.439 / 0.75 / 1.0 / 1.214 / 1.5) gives a 1/5 ~ 20% floor for any drive-controlled outcome. The detuned 33-35% antibonding floor is consistent with passive 2-of-5 detuning-pair selection of antibonding-side configurations driven by drive geometry alone -- not by RESONANT-EXCHANGE physics.

### The ratio=1 spike is a drive-degeneracy artifact, not bonding-mode physics

The aggregate-all table shows a striking 100% bonding rate at freq_ratio_~1 (150 of 150 configs). Inspection: all 150 configs share a single drive condition **fA = fB = 1.125 GHz**. delta-phi_AB ~ 0 is forced by drive-frequency degeneracy -- both cavities are pinned to the same external drive phase, so the measured joint peak is the drive line and delta-phi_AB ~ 0 by construction. Median |delta-phi_AB| in this subset is **0.0000 rad** (30 of 150 configs have |delta-phi| < 0.01 rad); the rest spread by what looks like wall-reflection delay drift. This is a **driven response**, not a free joint-mode reading, and should not be cited as evidence of bonding-mode formation.

### Descriptive observations (not CMT-confirming)

- **Per-probe phase rotation across cavity A is large and ubiquitous.** Median phase_std across the 10 probes is **1.20 rad** (~ 69 deg); median phase_max_abs is **3.08 rad** (~ 176 deg). 100% of configs have max-probe-phase > pi/4; 93% have max > pi/2. Translation: at the joint-mode peak, the 10 probes around cavity A are NOT in phase -- the field structure is rotational / non-uniform, consistent with a higher-order azimuthal mode being the peak in most configs. **This is a real physical reading**, but it is also consistent with Ez-only probing of a cavity whose dominant peak has azimuthal phase variation (which is geometric, not RESONANT-EXCHANGE).
- **delta-phi_AB histogram (5 deg bins, all 750 configs):** dominant bins near 0 deg (102 + 78 counts at +/- 5 deg), secondary cluster near +/- pi (88 at +160 deg, 61 at +145 deg, 56 at +130 deg, 30+ at multiple +110 to +130 deg bins). The cluster near +/- pi *is* what an antibonding population would look like -- but as the by-coupling table shows, that cluster s count is constant across coupling level, so it is not RESONANT-EXCHANGE-driven.

### Honest-negative scope statement

This is **not** a falsification of CMT v1 RESONANT-EXCHANGE coupling. It is a falsification of the testable claim **"Ez-only phase relation at the joint-mode peak discriminates RESONANT-EXCHANGE coupling."** The richer claim -- RESONANT-EXCHANGE produces antibonding **Stokes vector** correlation across paired cavities (S1, S2, S3 anti-aligned) -- requires full Ex/Ey/Ez per-probe data and is still blocked on the next-gen producer fix. Carrying forward. Per [[feedback_intellectual_honesty_first]] and [[feedback_cipher_no_corrections]]: do not weaken CMT v1 on this evidence alone.

## Per-[[feedback_verify_summary_stats_against_raw]] discipline

The analysis read from vert_spec_A_complex directly (producer-windowed FFT, complex128). Spot-check raw structure was done up-front -- 10 probes x 1945 freq bins per cavity, 10 x 3888 trace samples. The 0.17% octahedron systematic offset (carried from BOX-1 vs BOX-2 reconciliation) was preserved as a separate aggregate; **the octahedron subset shows the same flat bonding/antibonding pattern (32%/28% all-configs / 33% detuned)** -- flagging it does not change the headline. The brief stated 14 probes; the data has 10 (see Gotchas). All flagged.

## Gotchas surfaced this pass

### G-1: Probe count mismatch with the task brief -- **10, not 14**

The task brief said 14 probes x 1945 freq bins. Every config in results_test_jj_box2_producerfix/ has vert_spec_A_complex.npy of shape **(10, 1945)** complex128 -- verified on at least one config per shape (bicone, octahedron, prism_7fold, prism_11fold, prism_13fold). The Ez trace is also (10, 3888). This does not affect the analysis (we average / std across however many probes exist), but it does mean any downstream tooling assuming 14-probe layout will silently truncate or error. **Recommended:** update the producer s probe-layout doc and any analysis-side schema check; treat probe count as specA.shape[0], not a hardcoded constant.

### G-2: ratio_~1 = fA = fB drive -- drive-degeneracy, not joint-mode bonding

All 150 configs in the freq_ratio ~ 1 bucket have **fA = fB = 1.125 GHz** (one drive condition replicated across 5 shapes x 3 topologies x 10 dimension pairs). delta-phi_AB ~ 0 is forced by drive-phase pinning, not by bonding-mode formation. **Recommended:** for any future bonding/antibonding analysis under drive, exclude freq_ratio ~ 1 unless explicitly studying drive-locked response. The 100% bonding signature there is geometrically uninformative.

### G-3: detuned drive ratio sorts bonding/antibonding by drive choice, not coupling

The 0% bonding / 40% antibonding split in the ratio_1.1-1.4 bucket (vs. 20% bonding / ~40% antibonding for ratio < 1) suggests the detuned drive ratio (specifically 1.214) puts the joint peak on the wrong side of cavity A s natural mode, biasing delta-phi_AB to roughly +/- pi. This is a **drive-geometry sorting effect** -- again not RESONANT-EXCHANGE physics, but it does mean the bonding/antibonding readout is heavily contaminated by drive-frequency choice. **Recommended:** future polarization tests should sweep a broader / continuous drive-ratio range, or, preferably, measure free-evolution joint-mode polarization after a pulse-then-decay protocol.

### G-4: Per-probe phase std at the peak is dominantly azimuthal-mode geometry, not polarization rotation

Median phase_std = 1.20 rad with only small / topology-shape-confounded variation across topology (1.01 rad near_field, 1.35 rad aperture, 1.45 rad shared_wall). A high per-probe phase std at the peak is consistent with the peak being a higher-order azimuthal mode where the 10 probes sample different azimuthal positions and therefore different phases -- entirely geometric. **Polarization analysis as defined in P1 conflates azimuthal-mode-structure with polarization-rotation; full Stokes (Ex/Ey/Ez at each probe) would separate them.**

## Active pursuit

- **Re-queue full Stokes (Ex/Ey/Ez) analysis** once the next-gen producer ships vector probes -- vert_field_A_ex_trace.npy, vert_field_A_ey_trace.npy, etc. The RESONANT-EXCHANGE prediction s natural test is Stokes-vector anti-alignment across paired cavities, NOT scalar Ez phase. The P1 honest negative on Ez does not generalize to a Stokes negative.
- **Update CMT v1 status doc** to reflect that the Ez-only polarization test does not discriminate RESONANT-EXCHANGE; do not weaken the CMT v1 RESONANT-EXCHANGE hypothesis on this evidence alone (per [[feedback_cipher_no_corrections]] discipline; carries-forward in 24_cmt_v2_probe_weighting_2026-05-14.md).
- **Fix the probe-count mismatch (G-1)** in producer-side schema docs before the next analysis pass.
- **Re-run polarization analysis at free-decay peak**, not driven-response peak -- pulse cavity A only, let cavities ring down freely, FFT the tail, then look at delta-phi_AB. The driven-response framing is the wrong frame for bonding/antibonding classification (G-2, G-3).

## Sources

### External
None. This is an internal data audit + per-config metric computation on the BOX-2 pickle; no external references invoked.

### Internal
- Pickle: /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/results_test_jj_box2_producerfix/ -- 750 config dirs (bicone+bicone x 150, octahedron+octahedron x 150 [flagged 0.17% systematic], prism_7fold x 150, prism_11fold x 150, prism_13fold x 150). Per-config vert_spec_A_complex.npy shape (10, 1945) complex128, vert_spec_B_complex.npy same, vert_field_A_ez_trace.npy (10, 3888) float32, meta.json, derived_fingerprint.json, freqs.npy (1945,) float64 with max 76.34 GHz.
- Analysis results: /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/analyses/p1_polarization/results.json (per-config metrics + aggregates + delta-phi histogram). Driver was executed inline via python3 -c (Write permission unavailable for new .py files this session); algorithm is fully documented in the Method section above and reproducible from results.json metadata.
- Antecedent honest-negative: tests/lookup_findings/29_polarization_resolved_analysis_2026-05-14.md -- established that BOX-1 pickle had no phase data; this finding closes the BOX-2 successor pass.
- Companion (Layer-2 probe-weighting): tests/lookup_findings/24_cmt_v2_probe_weighting_2026-05-14.md -- sibling axis that also carried phase-preserving E_z probe as a blocker; this finding partially unblocks (Ez phase resolved) but full Stokes is still blocked.
- Companion (bicone antibonding precedent): tests/lookup_findings/18_test_bicone_antibonding_2026-05-14.md -- the |E|-vs-Ez precedent incident; this finding extends the same lesson into the phase domain.
- Memory pointers: [[feedback_verify_summary_stats_against_raw]], [[feedback_intellectual_honesty_first]], [[feedback_cipher_no_corrections]], [[project_harmonic_compute_paradigm_clean_room]], [[project_layer2_cmt_methodology]].

---

## Maintenance log entry (for BIBLIOGRAPHY.md)

- 2026-05-15 (P1 phase-aware polarization analysis on BOX-2 750-config JJ pickle): 37_p1_polarization_2026-05-15.md landed. **No new external slugs.** Pure internal phase-domain re-analysis of the BOX-2 pickle. **Headline finding (honest negative on the testable form):** the per-probe phase distribution at the joint-mode peak and the inter-cavity delta-phi_AB at the same peak do NOT correlate with the cipher v12 / CMT v1 RESONANT-EXCHANGE coupling-mechanism prediction. Across 600 detuned configs, antibonding rate is flat at 33-35% regardless of coupling level (c0/c2/c4/c8), topology (near_field/aperture/shared_wall), or shape (bicone / octahedron / prism_{7,11,13}). The 100% bonding rate at freq_ratio ~ 1 is a drive-degeneracy artifact (fA = fB = 1.125 GHz pins both cavities to the same drive phase), not bonding-mode physics. The detuned 33-35% antibonding floor is consistent with passive 2-of-5 drive-ratio sorting, not RESONANT-EXCHANGE. **Scope of negative:** falsifies Ez-only phase relation at the joint peak discriminates RESONANT-EXCHANGE coupling. Does NOT falsify CMT v1 RESONANT-EXCHANGE itself; the richer Stokes-vector test still requires full Ex/Ey/Ez vector probes (next-gen producer fix carried forward from 29 + 24). **New gotchas:** (G-1) probe count is 10, not 14 as stated in brief; (G-2) ratio_~1 = fA = fB drive is degenerate; (G-3) detuned drive geometry sorts bonding/antibonding by drive choice, not coupling strength; (G-4) per-probe phase std at peak is dominated by azimuthal-mode structure, not polarization rotation. Re-queue polarization analysis at free-decay peak rather than driven-response peak; full Stokes still gated on producer.
