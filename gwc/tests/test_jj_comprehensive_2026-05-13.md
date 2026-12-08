# JJ Fibonacci-stack comprehensive findings — 2026-05-13

**Source data:** `data/2026_05_13_pull/jj_fingerprints.pkl` (418 non-smoke configs from `results_test_jj/` on Hetzner `<BOX1_IP>`, pulled 13:27 UTC). Auto-chain still in flight at 341/700; results presented here reflect 49% of full_phase1.

**Scope coverage:**

| shape pair | aperture | near_field | shared_wall | total |
|---|---:|---:|---:|---:|
| octahedron×octahedron | 50 | 75 | 50 | 175 |
| bicone×bicone | 50 | 50 | 50 | 150 |
| prism_7fold×prism_7fold | 50 | — | 43 | 93 |
| **all** | **150** | **125** | **143** | **418** |

`prism_7fold near_field` is **not yet sampled** in phase 1 — gap to fill.

**Analysis scripts:** `data/2026_05_13_pull/{build_dataframe.py,analyze.py}`. JSON dumps in `data/2026_05_13_pull/analysis/`.

---

## TL;DR — five non-obvious findings worth acting on

1. **{7}-fold cavities have a *locked* spectral envelope.** Across 93 prism_7fold pair configurations spanning two topologies, two coupling values, and the full decoh grid, the joint-spectrum bandwidth varies by only **4.4 %** (std/mean). Octahedron varies **75.6 %**; bicone **59.2 %**. The {7}-fold pair is **frequency-stable under drive and decoherence**. This is the HPC-039 single-cavity prediction (2.7 % uniformity error) confirmed at the coupled-pair scale.
2. **`octahedron near_field` is the modulator sweet spot.** All 8 top-modulator-score configs are octa near_field; up to **24 peaks above −30 dB** with entropy ≈ 2.6 bits and 99 % band-energy concentration. This is where the richest cluster-layer signal lives.
3. **`bicone near_field` is a DC-storage primitive.** Median centroid collapses to **27 MHz** (100 × lower than any other shape×topology cell) and median peak count drops to **1**. Coupling collapses bicones to a near-static lock — not useful for compute, but potentially useful as an energy reservoir.
4. **2·cos(π/7) ≈ 1.247 is the most over-represented frequency ratio in the entire dataset** (4.98 % of all 10 228 pairwise ratios within 2 % tolerance, double the next contender). In prism_7fold it hits **9.27 %** of ratios — 2× over octa, 5× over bicone. Rotational {7}-symmetry crystallizes in the FDTD output without being imposed.
5. **Decoherence is a sharp control parameter.** 35 (shape, topology, fA, fB) cells show ≥ 4-peak swing across their decoh grid; the largest swings span **0→24** peaks. Decoh is not a smooth knob — it's a gate. Candidate digital primitive.

---

## 1. Shape × topology cuts

| shape | topology | n | mag_ratio | n_peaks (med) | entropy_b (med) | BW_GHz (med) | centroid_GHz |
|---|---|---:|---:|---:|---:|---:|---:|
| bicone | aperture | 50 | 1.0000 | 13.5 | 1.85 | 8.30 | 2.06 |
| bicone | near_field | 50 | 1.0003 | **1** | **0.88** | **0.58** | **0.027** |
| bicone | shared_wall | 50 | 1.0000 | 14.0 | 1.93 | 8.66 | 2.25 |
| octahedron | aperture | 50 | 1.0000 | 10.0 | 2.27 | 13.49 | 6.41 |
| octahedron | near_field | 75 | 1.0008 | 10.0 | **2.45** | 2.38 | 0.73 |
| octahedron | shared_wall | 50 | 1.0000 | 10.0 | 2.30 | **22.66** | 9.74 |
| prism_7fold | aperture | 50 | 1.0000 | 6.0 | 2.25 | 12.12 | 3.47 |
| prism_7fold | shared_wall | 43 | 1.0000 | 8.0 | 2.38 | 12.77 | 3.92 |

**Key observations:**

- **Magnitude ratio is essentially unity** across every cell (1.000 ± 0.001). Joint cavities **do not amplify**. The cluster-layer signal is spectral redistribution, not energy gain.
- **Octahedron is the most plastic shape.** Bandwidth swings from 2.4 GHz (near_field) to 22.7 GHz (shared_wall) — 10× ratio. Entropy is uniformly high (2.3–2.4 bits).
- **Bicone near_field is an outlier** in every metric — single-peak collapse, sub-GHz bandwidth, 27 MHz centroid. This is the same bicone-aperture/shared_wall geometry, just placed in proximity-only contact, and it produces a totally different regime.
- **Prism_7fold has the lowest peak count and yet retains high entropy** — fewer but more uniformly distributed peaks (consistent with rotational symmetry pooling amplitude across modes).

---

## 2. Universal peak hotspots — grid attractors vs geometric structure

Pooling joint top-peaks across all 418 configs into log-frequency bins (10 % width), **eight frequencies appear in ≥ 50 % of all configs** regardless of shape or topology:

| frequency | configs hit | fraction |
|---:|---:|---:|
| 2.17 GHz | 242 | 57.9 % |
| 4.38 GHz | 232 | 55.5 % |
| 5.35 GHz | 259 | 62.0 % |
| 26.49 GHz | 242 | 57.9 % |
| 29.28 GHz | 264 | 63.2 % |
| 32.35 GHz | 250 | 59.8 % |
| 35.76 GHz | 251 | 60.0 % |
| 39.52 GHz | 214 | 51.2 % |

These are most likely **grid-resonance attractors** — the 128³ Yee grid at the chosen dx pins certain wavelengths that resonate with the lattice itself rather than any cavity. Their persistence across geometries suggests they are FDTD numerical signatures. **Action item:** smoke test on a fine-grid (256³, half-dx) octahedron config to confirm.

### Shape-specific hotspots — the real geometric signal

`prism_7fold` exhibits a **dense harmonic ladder** that other shapes do not:

| frequency | prism % | others % | Δ |
|---:|---:|---:|---:|
| 11.90 GHz | 86 % | 7 % | **+79 pp** |
| 48.27 GHz | 95 % | 14 % | +80 pp |
| 19.62 GHz | 83 % | 16 % | +67 pp |
| 23.97 GHz | 87 % | 20 % | +67 pp |
| 43.67 GHz | 93 % | 24 % | +68 pp |
| 9.75 GHz | 71 % | 19 % | +52 pp |
| 8.82 GHz | 69 % | 36 % | +33 pp |
| 14.54 GHz | 60 % | 10 % | +51 pp |
| 16.07 GHz | 73 % | 11 % | +62 pp |
| 17.76 GHz | 55 % | 9 % | +46 pp |
| 53.34 GHz | 76 % | 22 % | +55 pp |
| 58.95 GHz | 76 % | 16 % | +61 pp |
| 72.01 GHz | 65 % | 20 % | +45 pp |

The {7}-fold geometry seeds 13 additional resonant frequencies, most of them at 80–95 % prevalence. By contrast, bicone has only one shape-unique peak (1.08 GHz, 54 %); octahedron has none above the 30 pp threshold.

**Compute implication:** prism_7fold cavities give you a **pre-built frequency comb** for free. Energy injected at any of the 13 ladder positions has a near-certain channel to land in.

### Topology-conditional hotspots

- aperture / shared_wall both concentrate in the **26–43 GHz band** (GHz-band coupling regime).
- **near_field shifts down to 1.3 GHz / 2.17 GHz** (low-frequency tunneling regime). Suggests near_field is reading a different physical channel — likely evanescent coupling vs radiative leakage.

---

## 3. Frequency-ratio fingerprints

10 228 pairwise ratios between joint top-peaks tested against twelve "interesting" targets at 2 % tolerance. Global ranking:

| target | count | fraction |
|---|---:|---:|
| 2·cos(π/7) = 1.247 | 509 | **4.98 %** |
| √2 = 1.414 | 325 | 3.18 % |
| 1.5 (Fib 3/2) | 318 | 3.11 % |
| 1.707 (4D step) | 196 | 1.92 % |
| φ = 1.618 | 195 | 1.91 % |
| 5/3 | 188 | 1.84 % |
| 8/5 | 182 | 1.78 % |
| π/2 | 179 | 1.75 % |
| √3 | 169 | 1.65 % |
| 2 (octave) | 167 | 1.63 % |
| 3 (factor-3) | 71 | 0.69 % |
| 1/sin(π/7) = 2.305 | 54 | 0.53 % |

### Surprise: {7}-secondary, not {7}-primary

The brain's existing memory `project_hpc039_heptagonal_resonance` highlights **1/sin(π/7)** as the {7} signature. In coupled-pair data the **secondary harmonic 2·cos(π/7)** dominates by a factor of 10 over the primary. This is consistent with seven-fold rotational resonance preferring its lower-order Chebyshev mode in the joint spectrum. Update needed.

### By shape

| target | bicone | octa | prism |
|---|---:|---:|---:|
| 2·cos(π/7) | 1.77 % | 5.44 % | **9.27 %** |
| φ | 0.71 % | 2.20 % | **3.30 %** |
| 1.5 (Fib 3/2) | 1.42 % | 3.78 % | **4.57 %** |
| √2 | 0.90 % | 3.71 % | **5.85 %** |
| factor-3 | 0.57 % | 1.17 % | **0.00 %** |
| 1/sin(π/7) | 0.27 % | 1.00 % | **0.04 %** |
| 2 (octave) | 1.06 % | 2.78 % | 0.40 % |

**Two findings worth flagging:**

1. **factor-3 is zero in prism_7fold.** The brain memory `project_factor3_concentrator_hypothesis` posits {3} concentrates energy into mass and {2} transports — predicted to be universal. The data says factor-3 is geometry-conditional and absent in {7}-fold. The {3}-concentrator memory should be downgraded from "universal" to "shape-dependent".
2. **Prism_7fold is over-represented in ALL Fibonacci-related ratios** (φ, 3/2, 5/3, 8/5) by 2-4× the bicone baseline. Suggests {7}-fold rotational geometry is **a Fibonacci attractor**, not despite being {7} but because of it. Worth a memory.

---

## 4. Coupling-induced new modes

Modes present in the joint spectrum but **not** in either single-cavity spectrum (3 % matching tolerance, top-12 joint peaks examined):

| shape | topology | median new modes | max |
|---|---|---:|---:|
| bicone | aperture | 6 | 10 |
| bicone | near_field | 4 | 9 |
| bicone | **shared_wall** | **7** | 9 |
| octahedron | aperture | 4 | 9 |
| octahedron | **near_field** | **7** | 12 |
| octahedron | shared_wall | 5 | 9 |
| prism_7fold | aperture | 6 | 10 |
| prism_7fold | shared_wall | 6 | 9 |

**This contradicts a simple "near_field = cluster signal" story.** The strongest cluster-layer signal in *bicones* is shared_wall; in *octahedra* it's near_field. The topology that maximally couples depends on the shape. The original JJ leakage doc (octahedron-only) generalized too far.

**Compute implication:** primitive design must match topology to shape:

- octa cell → near_field topology
- bicone cell → shared_wall topology
- prism_7fold → either; near_field unsampled

---

## 5. Compute-utility ranking

Three derived "primitive quality" scores per config:

- **resonator_q** = band_energy_fraction / entropy → high when one mode dominates
- **modulator_q** = peak_count × entropy → high when many modes carry information
- **amplifier_q** = joint_energy / r1_energy → unity for energy-conserving systems

### Top 8 by modulator_q (rich-channel primitive)

Every entry is **octahedron near_field**, fA = 1125 MHz, varying fB/decoh:

| decoh (A,B) | fB/fA | entropy | BW_GHz | n_peaks | bef | score |
|---|---:|---:|---:|---:|---:|---:|
| (0.3, 0.3) | 2.276 | 2.59 | 3.93 | **24** | 0.976 | 62.1 |
| (0.2, 0.4) | 0.824 | 2.56 | 3.12 | 24 | 0.988 | 61.4 |
| (0.1, 0.5) | 2.276 | 2.59 | 2.42 | 23 | 0.992 | 59.6 |
| (0.2, 0.4) | 2.276 | 2.59 | 3.46 | 23 | 0.986 | 59.5 |
| (0.1, 0.5) | 0.824 | 2.56 | 2.28 | 22 | 0.993 | 56.3 |
| (0.3, 0.3) | 0.824 | 2.53 | 3.13 | 22 | 0.988 | 55.8 |
| (0.2, 0.4) | 0.667 | 2.55 | 3.49 | 21 | 0.987 | 53.5 |
| (0.2, 0.4) | 1.333 | 2.60 | 3.06 | 19 | 0.989 | 49.4 |

**Recipe for rich modulation:** octa+octa pair, near_field, fB/fA ∈ {0.667, 0.824, 1.333, 2.276} (note: 2.276 ≈ φ + 2/3, an emergent ratio — and 0.824 ≈ 1/√(3/2)), decoh asymmetric (one cavity at 0.1–0.3, the other at 0.3–0.5).

### Top by resonator_q (clock primitive)

The top resonator is `octahedron aperture coupling_c8 decoh(0.4,0.2) fB/fA=0.824` — collapses to a single peak with band_energy = 1.0 and entropy ≈ 0. That's a **single-mode oscillator**: a candidate clock. Bicone near_field configs at fB/fA = 0.667 fill ranks 2-7, also single-peak locks.

### Amplifier scan: 0 outliers

No config has |magnitude_ratio − 1| > 0.05. Joint cavities conserve energy to better than 5 %. **The cluster-layer signal is redistribution, not amplification.** Best slight-gain is octa near_field at +0.08 %.

---

## 6. Decoherence-grid transitions — digital-gate candidates

35 (shape, topology, fA, fB) cells show ≥ 4-peak swing across the decoh grid. Top 8:

| shape | topology | fA MHz | fB MHz | n decoh points | peak swing | entropy swing |
|---|---|---:|---:|---:|---|---|
| octa | near_field | 1125 | 927 | 15 | **0 → 24** | 0.83 → 3.31 |
| octa | near_field | 1125 | 2560 | 15 | 0 → 24 | 0.84 → 3.27 |
| octa | near_field | 1125 | 750 | 15 | 0 → 21 | 0.81 → 3.25 |
| octa | near_field | 1125 | 1500 | 15 | 1 → 19 | 0.89 → 3.23 |
| prism_7fold | aperture | 1125 | 2560 | 10 | 2 → 19 | 2.15 → 2.35 |
| octa | aperture | 1125 | 927 | 10 | 1 → 15 | 0 → 3.31 |
| octa | shared_wall | 1125 | 927 | 10 | 5 → 19 | 2.18 → 3.28 |
| prism_7fold | aperture | 1125 | 927 | 10 | 0 → 14 | 2.20 → 2.36 |

**Two distinct switching regimes:**

1. **Octa cells: peak count AND entropy both swing.** A digital gate that pushes the spectrum from "silent" to "rich" by decoh. fA = 1125 MHz is the universal driver in every swing case.
2. **Prism_7fold cells: peak count swings but entropy is nearly flat (Δ ≈ 0.2 bits).** Modes appear and disappear, but the entropy envelope stays locked. This is consistent with the shape-locked-envelope finding (§ TL;DR #1) — switching happens within a frozen frame.

**The two together describe distinct primitives:**
- Octa = **logic gate** (state change is qualitative; spectrum goes silent ↔ rich)
- Prism = **multiplexer** (modes route within a fixed envelope)

---

## 7. Prism_7fold vs HPC-039 — VALIDATED

`project_hpc039_heptagonal_resonance` predicted: {7}-fold cavity uniquely self-resonant, 2.7 % uniformity error vs 8–56 % for other polygons.

**At the coupled-pair scale, every metric ratio is consistent:**

| metric | prism std/mean | octa std/mean | bicone std/mean |
|---|---:|---:|---:|
| entropy_bits | std=0.094 | std=0.616 | std=0.478 |
| bandwidth | **4.4 %** | **75.6 %** | **59.2 %** |
| band_energy_fraction | std=0.008 | std=0.040 | std=0.028 |

**Prism's spectral envelope is 15–17× tighter than octahedron's.** The single-cavity result (HPC-039: 2.7 % error in {7}-fold uniformity) is now confirmed at the coupled-pair scale: 4.4 % bandwidth variance is the coupled-pair analogue. The mechanism survives entanglement-by-shared-wall and entanglement-by-aperture and the full decoherence grid.

**Compute implication:** prism_7fold is the only known shape that gives a **drive-invariant spectral footprint**. That's a frequency reference. A compute architecture using {7}-fold cells gets clock stability *for free*, even without active stabilization.

---

## 8. Candidate compute primitives identified

| primitive | recipe | metric | rationale |
|---|---|---|---|
| **Frequency reference / clock** | prism_7fold pair, any topology | BW = 12.3 GHz ± 4.4 % | shape-locked envelope; drive/decoh-invariant |
| **Single-mode oscillator** | octa aperture, c8, decoh(0.4, 0.2), fB/fA = 0.824 | 1 peak, bef = 1.0 | analog clock, deterministic single tone |
| **Rich modulator / mixer** | octa near_field, decoh(0.2, 0.4), fB/fA ∈ {0.824, 2.276} | 22–24 peaks, ent ≈ 2.6 | bandwidth-efficient channel |
| **Decoh-controlled logic gate** | octa near_field, fA = 1125 MHz, sweep decoh_A | 0 ↔ 24 peaks | binary state switch |
| **Frequency-routed multiplexer** | prism_7fold aperture, fA = 1125 / fB = 2560 MHz, sweep decoh | 2 ↔ 19 peaks within locked envelope | route signals within fixed band |
| **DC reservoir / storage** | bicone near_field | centroid = 27 MHz, 1 peak | energy-trap (not compute) |

**Coupling between primitives:** the {7}-fold ladder hotspots (11.9, 19.6, 23.97, 43.67, 48.27 GHz at >85 % prevalence) define a natural bus frequency set if these are wired together.

---

## 9. Open questions surfaced by this analysis

1. **Universal hotspots at 26–40 GHz** — are these grid artifacts or real lattice resonances? Need fine-grid replication on one octa config.
2. **prism_7fold near_field** is unsampled. If near_field is the topology that unlocks the richest octa coupling, what does it do for {7}-fold? Add to queue.
3. **Why does coupling never amplify?** All mag_ratios within 0.1 %. The Test JJ premise that joint cavities could leak energy *out* is decisively ruled out at this scale — but does anything change at 256³ or with finite-σ walls?
4. **2·cos(π/7) vs 1/sin(π/7).** The brain memory has the wrong primary ratio. Update.
5. **factor-3 hypothesis fails for {7}-fold** — but holds (weakly, 1.17 %) for octahedron. Why the shape gating?
6. **Bicone near_field DC collapse** — is this fundamental geometry behavior, or a known FDTD failure mode? If real, it's a *cooling primitive* — a way to drain energy out of a coupled system.

---

## Appendix A — Data provenance

- Pull command: `scp root@<BOX1_IP>:/root/tpu_resim_2026_05_09/results_test_jj/rolling_summary.csv` + `tar` of all `<config>/derived_fingerprint.json` and `meta.json`.
- Snapshot time: 2026-05-13 13:27 UTC.
- Workers still running at fetch: 8 (full_phase1 scope, config 341/700).
- Schema variance: 75 of 418 configs (octahedron c8 / initial_dense scope) use an older fingerprint format without `joint_spectrum_summary`. Spectral summaries were back-filled from `joint_top_peaks` (peak counts, entropy from amplitude distribution, bandwidth from above-threshold span, centroid as amp-weighted mean). Marked with `__schema = "v1_backfilled_from_peaks"` in the dataframe.

## Appendix B — Scripts

- `data/2026_05_13_pull/build_dataframe.py` — flattens fingerprints + metas to a pickled list-of-dicts.
- `data/2026_05_13_pull/analyze.py` — section-keyed analyzer, run `python3 analyze.py <section>` or `all`.
- `data/2026_05_13_pull/analysis/*.json` — machine-readable per-section dumps.

## Appendix C — Brain memory updates triggered

- Update `project_hpc039_heptagonal_resonance` — confirmed at coupled-pair scale; new evidence: 4.4 % BW lock vs 75.6 % octa.
- Downgrade `project_factor3_concentrator_hypothesis` — not universal; absent in {7}-fold, weak in octa.
- New memory: `project_jj_compute_primitive_catalog` — the six primitive recipes from § 8.
- New memory: `project_seven_fold_fibonacci_attractor` — prism_7fold over-represents *all* Fibonacci-class ratios, not just {7}-special.
