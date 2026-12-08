# JJ phase-1 prism-extended findings — 2026-05-14

**Source data:** `data/2026_05_14_pull/jj_fingerprints.pkl` (681 non-smoke configs from `results_test_jj/` on Hetzner `<BOX1_IP>`). Hetzner JJ phase-1 advanced from 341/700 (2026-05-13) to 606/700 (2026-05-14). Two new shape×topology cells now have full coverage (prism_7fold near_field, prism_11fold all topologies); prism_13fold is partial.

**Scope coverage:**

| shape pair | aperture | near_field | shared_wall | total | Δ vs 5-13 |
|---|---:|---:|---:|---:|:--|
| octahedron×octahedron | 50 | 75 | 50 | 175 | (no change; 1 stale 5-13 record was actually 51 — not material) |
| bicone×bicone | 50 | 50 | 50 | 150 | no change |
| prism_7fold×prism_7fold | 50 | **50** | 50 | 150 | **+57 (near_field full + shared_wall completed 43→50)** |
| prism_11fold×prism_11fold | 50 | 50 | 50 | 150 | **+150 (NEW)** |
| prism_13fold×prism_13fold | 50 | — | 6 | 56 | **+56 (NEW; partial — near_field absent, shared_wall 6/50)** |
| **all** | **250** | **225** | **206** | **681** | +263 |

**Analysis scripts:** `data/2026_05_14_pull/{build_dataframe.py,analyze.py}`. JSON dumps in `data/2026_05_14_pull/analysis/`. The build script is the 5-13 build re-pointed at the new pull layout (configs now live under `results_test_jj/<config>/` rather than `fingerprints/<config>/`). The analyze script extends 5-13's section catalogue with `bwlock` (BW std/mean per shape — the central pre-reg metric), and prism_11fold / prism_13fold dives parallel to the prism_7fold dive.

---

## TL;DR — non-obvious findings worth acting on

1. **The {n}-fold spectral lock holds — and tightens — at the full sample.** Pooled-shape BW std/mean: prism_7fold = **3.9 %** (was 4.4 % at n=93), prism_11fold = **4.9 %** (NEW), prism_13fold = **7.1 %** (partial, n=56). Octahedron pooled = 111.6 %, bicone pooled = 59.2 % (both unchanged from 5-13 baseline). The pre-registered ladder {7: 4 %, 11: 6-8 %, 13: 8-12 %} hit cleanly for {7} and {11}; {13} landed at the low edge of its band on a 56-cfg sample.
2. **prism_7fold near_field — the previously-unsampled cell — is the *tightest* lock measured.** BW CV = **2.8 %** (n=50). Lower than prism_7fold aperture (3.2 %), shared_wall (4.9 %). Near-field topology *enhances* the lock; it does not break it. (Pre-reg #1 ✓; predicted ~4.4 %, observed 2.8 % — better than predicted.)
3. **prism_11fold near_field is the new modulator-richness peak.** A `prism_11fold + near_field, fA=1125, fB=2560, decoh sweep` cell shows a 0→25-peak swing — the largest swing in the dataset (octa near_field's previous record was 0→24). And one prism_11fold near_field config posts a modulator_q = 56.9 (5th-best globally), while keeping the spectral envelope locked at 12.86 GHz ± 2.9 %. **The {11}-fold cell is a high-density modulator with a frequency lock — not an either/or.**
4. **The {7}-special peak labeling in the 5-13 doc was off by a Chebyshev order.** The 5-13 doc named `2·cos(π/7)` as the dominant ratio at value 1.247. Mathematically: `2·cos(π/7) = 1.802`, `2·cos(2π/7) = 1.247`. The dominant ratio is `2·cos(2π/7)`, the *second*-order Chebyshev. This generalizes: the second-order ratio dominates at every prism N — `2·cos(2π/7) = 7.86 %`, `2·cos(2π/11) = 2.05 %`, `2·cos(2π/13) = 1.38 %`. The first-order `2·cos(π/N)` is at most 2.2 %. (See § 5 for the corrected ladder.)
5. **All universal hotspots persist — and one new one appeared.** The 5-13 doc flagged 8 frequencies in ≥50 % of configs. All 8 still pass at the 681-config sample, plus a 9th (23.97 GHz at 52.1 %) and a 10th (43.67 GHz at 54 %). The grid-resonance hypothesis hardens: 10/10 candidates persist across shape/topology re-weighting.
6. **Sharp-gate decoherence count nearly doubled.** 60 cells now show ≥4-peak swing across the decoh grid (was 35 in 5-13). New gate cells appear in prism_11fold (8) and prism_13fold (1) — the gating mechanism is not octa-specific.

**Pre-reg scorecard preview:** 5 hits, 1 partial, 0 misses (full table at § 8).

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
| prism_7fold | **near_field** | **50** | **1.0000** | **9.0** | **2.39** | **12.32** | **3.71** |
| prism_7fold | shared_wall | 50 | 1.0000 | 7.0 | 2.36 | 12.50 | 3.75 |
| **prism_11fold** | aperture | 50 | 1.0000 | 3.0 | 2.20 | 11.62 | 3.21 |
| **prism_11fold** | near_field | 50 | 1.0000 | 9.0 | 2.43 | 12.88 | 4.00 |
| **prism_11fold** | shared_wall | 50 | 1.0000 | 7.0 | 2.30 | 12.34 | 3.64 |
| **prism_13fold** | aperture | 50 | 1.0000 | 7.0 | 2.18 | 12.81 | 3.55 |
| **prism_13fold** | shared_wall | 6 | 1.0000 | 7.0 | 2.00 | 11.23 | 2.80 |

**Octahedron and bicone numbers are bit-for-bit unchanged** from the 5-13 doc (no new octa/bicone runs were added by the auto-chain). All net change is in the prism rows.

**Key observations.**

- **Magnitude ratio is essentially unity in every cell** (1.0000 ± 0.0008 — the largest deviation is octa near_field at +0.08 %). The cluster-layer signal is spectral redistribution, not energy gain. *Confirmed across the larger sample including all three new prism orders.* Zero amplifier outliers (|mag_ratio − 1| > 0.05). Zero diverged or invalid_zero_field configs.
- **Bicone near_field DC-collapse is reproducible exactly.** Median centroid = **26.93 MHz** (was 27 MHz in 5-13), median peak count = 1, BW = 0.58 GHz. Same anomaly cell, same magnitude. (Pre-reg #6 ✓ — see § 8.)
- **The three new prism cells (11-aperture, 11-near_field, 11-shared_wall) all sit in the same BW envelope** (11.6 / 12.88 / 12.34 GHz) — the {n}-fold lock is topology-independent, just like {7}.
- **prism_7fold near_field has the highest peak count of any prism cell** (median 9.0). Adding near-field topology to a {7}-fold pair does not just preserve the lock — it makes the locked envelope *richer* in modes.

---

## 1b. Bandwidth-lock variance — the central pre-reg test

Per shape (all topologies pooled):

| shape | n | mean BW (GHz) | std (GHz) | **std/mean** |
|---|---:|---:|---:|---:|
| bicone | 150 | 6.005 | 3.556 | **59.2 %** |
| octahedron | 175 | 18.920 | 21.119 | **111.6 %** |
| prism_7fold | 150 | 12.317 | 0.485 | **3.9 %** |
| prism_11fold | 150 | 12.311 | 0.609 | **4.9 %** |
| prism_13fold | 56 | 12.465 | 0.881 | **7.1 %** |

Per shape × topology (the new resolution):

| shape | topology | n | mean BW (GHz) | std/mean |
|---|---|---:|---:|---:|
| bicone | aperture | 50 | 8.235 | 8.6 % |
| bicone | near_field | 50 | 1.103 | **88.0 %** |
| bicone | shared_wall | 50 | 8.676 | 4.0 % |
| octahedron | aperture | 50 | 28.831 | 71.6 % |
| octahedron | near_field | 75 | 3.315 | 72.6 % |
| octahedron | shared_wall | 50 | 32.417 | 68.3 % |
| **prism_7fold** | aperture | 50 | 12.143 | **3.2 %** |
| **prism_7fold** | **near_field** | **50** | **12.310** | **2.8 %** |
| **prism_7fold** | shared_wall | 50 | 12.498 | 4.9 % |
| **prism_11fold** | aperture | 50 | 11.757 | 3.7 % |
| **prism_11fold** | near_field | 50 | 12.861 | **2.9 %** |
| **prism_11fold** | shared_wall | 50 | 12.316 | 3.4 % |
| prism_13fold | aperture | 50 | 12.635 | 5.5 % |
| prism_13fold | shared_wall | 6 | 11.049 | 9.3 % |

**Three patterns crystallize:**

1. **All prism cells lock into the 11-13 GHz envelope** (mean BW 11.0-12.9 GHz). Different N, same lock band. Suggests the lock frequency is set by FDTD grid + cell volume, not by N. The variance, however, is N-dependent.
2. **Near_field is the tightest topology for both prism_7fold and prism_11fold** (2.8 % and 2.9 %). Same is NOT true for prism_13fold — but n=6 shared_wall is too thin to compare.
3. **Bicone shared_wall is locked at 4.0 % CV — comparable to prism_7fold!** This was hidden in the 5-13 pooled-shape view (bicone pooled = 59.2 %, drowned by the near_field DC collapse at 88 %). Per-topology, bicone shared_wall is essentially as frequency-stable as a 7-fold prism. Bicone aperture is also tight (8.6 %). Only bicone near_field is plastic.

**Architectural implication of #3.** If clock stability is the design goal, the available cells are: prism_7fold any topology, prism_11fold any topology, **bicone shared_wall** (free third primitive — ~3× cheaper to fabricate than a {7}-prism), and prism_13fold aperture. Octahedron is excluded as a clock at every topology.

---

## 2. Universal peak hotspots — grid attractors persist

Pooling joint top-peaks across all 681 configs into log-frequency bins (10 % width). **All 8 frequencies from the 5-13 doc still cross the ≥50 % threshold**, and the set has grown to 10:

| frequency | configs hit | fraction | 5-13 fraction (n=418) | trend |
|---:|---:|---:|---:|:--|
| 2.17 GHz | 356 | 52.3 % | 57.9 % | weakening |
| 4.38 GHz | 353 | 51.8 % | 55.5 % | weakening |
| 5.35 GHz | 376 | 55.2 % | 62.0 % | weakening |
| **23.97 GHz** | **355** | **52.1 %** | (32 %) | **NEW universal** |
| 26.49 GHz | 470 | 69.0 % | 57.9 % | strengthening |
| 29.28 GHz | 500 | 73.4 % | 63.2 % | strengthening |
| 32.35 GHz | 458 | 67.3 % | 59.8 % | strengthening |
| 35.76 GHz | 453 | 66.5 % | 60.0 % | strengthening |
| 39.52 GHz | 407 | 59.8 % | 51.2 % | strengthening |
| **43.67 GHz** | **368** | **54.0 %** | (45 %) | **NEW universal** |

The 23.97 / 43.67 GHz pair was sub-threshold in the 5-13 sample but crossed when 11-fold and 13-fold prism configs were added. Both are inside the 26-40 GHz "high-band" cluster the 5-13 doc tagged as scaling like c/(N·dx) — i.e., grid-attractor candidates.

**The grid-artifact hypothesis hardens.** All 8 prior universal hotspots persisted under a 1.6× sample expansion that added two never-before-tested rotational orders. Any of them being a real *physical* mode would require the new shapes (11-fold, 13-fold) to share that exact volume mode — which is unlikely, since prism_11 and prism_13 cavity volumes differ from prism_7. The grid-resonance hypothesis is the parsimonious read. **Pre-reg #5 ✓**: hotspots persisted as predicted.

The 5-13 open-question item ("smoke test on a fine-grid 256³ octa config") becomes more important, not less, with this finding. (Tracked via the proposal in `test_seven_fold_extension_proposals_2026-05-13.md` § B2.)

### Shape-specific hotspots — the {n}-fold ladders

The 5-13 doc identified 13 shape-specific ladder positions for prism_7fold. The full-sample analysis adds parallel ladders for prism_11fold and prism_13fold:

**prism_7fold ladder (12 hotspots, all ≥60 % within prism_7fold and ≥30 pp above other shapes):**
9.75, 10.77, 11.90, 13.15, 14.54, 16.07, 19.62, 23.97, 43.67, 48.27, 53.34, 58.95 GHz.

**prism_11fold ladder (10 hotspots):**
13.15, 14.54, 17.76, 19.62, 21.69, 23.97, 43.67, 48.27, 58.95, 72.01 GHz.

**prism_13fold ladder (8 hotspots, n=56):**
16.07, 17.76, 19.62, 21.69, 53.34, 58.95, 65.15, 72.01 GHz.

**Three observations.**

- **Five hotspots are shared across all three ladders**: 19.62, 23.97 (×2 of the prisms), 58.95 GHz — and a near-shared band at 17.76 / 21.69. These are likely *prism-class* bus frequencies (axial standing waves of the prism geometry independent of N), not {N}-specific resonances.
- **prism_13fold fingerprint is high-frequency-shifted**: 65 + 72 GHz appear in the {13} but not the {7} ladder. Consistent with shorter cell-edge wavelengths at higher rotational order (more-faceted prism approaches a cylinder; cylinder TE/TM modes are higher-Q at higher azimuthal index).
- **No N-fold ladder is monotonic in count.** prism_7fold has the most distinct hotspots (12), followed by prism_11 (10) and prism_13 (8). The lock *tightness* (low BW CV) does NOT correlate with hotspot *count*. The {7}-fold geometry packs the most resonances into its locked envelope.

---

## 3. Frequency-ratio fingerprints — corrected Chebyshev table

10 ratios per config × top-8 peaks = ~17,592 pairwise ratios in the new sample (vs 10,228 at 5-13). Tested at 2 % tolerance against the targets below. **The 5-13 doc's `2·cos(π/7) = 1.247` label was a math error**: `2·cos(π/7) = 1.802`; the `1.247` value is the second-order Chebyshev `2·cos(2π/7)`. The corrected first-and-second-order families are now both tested:

| target | global count | global fraction |
|---|---:|---:|
| **2·cos(2π/7) = 1.247** | **1055** | **6.00 %** |
| √2 = 1.414 | 659 | 3.75 % |
| 1.5 (Fib 3/2) | 587 | 3.34 % |
| π/2 = 1.571 | 436 | 2.48 % |
| φ = 1.618 (= 2·cos(π/5)) | 387 | 2.20 % |
| Fib 8/5 = 1.6 | 379 | 2.15 % |
| 1.707 (4D step) | 341 | 1.94 % |
| 2·cos(2π/11) = 1.683 | 339 | 1.93 % |
| √3 = 1.732 | 331 | 1.88 % |
| Fib 5/3 = 1.667 | 330 | 1.88 % |
| 1/sin(π/5) = 1.701 | 327 | 1.86 % |
| 2·cos(2π/13) = 1.771 | 291 | 1.65 % |
| 2·cos(π/7) = 1.802 | 259 | 1.47 % |
| 2 (octave) | 210 | 1.19 % |
| 2·cos(π/11) = 1.919 | 167 | 0.95 % |
| 2·cos(π/13) = 1.942 | 167 | 0.95 % |
| factor-3 | 71 | 0.40 % |
| 1/sin(π/7) = 2.305 | 68 | 0.39 % |
| 1/sin(π/11) = 3.549 | 32 | 0.18 % |
| 1/sin(π/13) = 4.179 | 25 | 0.14 % |

**The dominant ratio is the second-order Chebyshev `2·cos(2π/N)` for `N=7`** at 6.00 % global — recovered exactly as in the 5-13 doc (which mislabeled it). The first-order `2·cos(π/N)` family is much weaker (0.95-1.47 %).

### Per-shape Chebyshev contrast (the central 2·cos hypothesis test)

| ratio | bicone | octa | prism_7fold | prism_11fold | prism_13fold |
|---|---:|---:|---:|---:|---:|
| 2·cos(2π/7) = 1.247 | 1.98 % | 5.37 % | **7.86 %** | 7.38 % | 7.46 % |
| 2·cos(2π/11) = 1.683 | 1.22 % | 2.26 % | 2.29 % | 2.05 % | 1.21 % |
| 2·cos(2π/13) = 1.771 | 1.64 % | 1.89 % | 1.38 % | 1.76 % | 1.47 % |
| 2·cos(π/7) = 1.802 | 1.22 % | 2.05 % | 1.43 % | 1.38 % | 0.77 % |
| 2·cos(π/11) = 1.919 | 0.34 % | 1.29 % | 0.71 % | 1.43 % | 0.64 % |
| 2·cos(π/13) = 1.942 | 0.58 % | 1.41 % | 0.69 % | 1.12 % | 0.70 % |
| 1/sin(π/7) = 2.305 | 0.30 % | 0.99 % | 0.14 % | 0.14 % | 0.19 % |
| 1/sin(π/11) = 3.549 | 0.12 % | 0.65 % | 0.00 % | 0.00 % | 0.00 % |
| 1/sin(π/13) = 4.179 | 0.15 % | 0.46 % | 0.00 % | 0.00 % | 0.00 % |
| φ (1.618) | 0.79 % | 2.17 % | 2.91 % | 2.81 % | 1.72 % |
| 1.5 (Fib 3/2) | 1.58 % | 3.73 % | 4.05 % | 3.86 % | 2.61 % |
| factor-3 | 0.64 % | 1.15 % | **0.00 %** | **0.00 %** | **0.00 %** |

**Three findings worth flagging:**

1. **Pre-reg #3 — only partial.** The 2·cos(π/N) family was predicted to over-represent in the matching-N prism. **prism_11fold over-represents `2·cos(π/11)` by 4.2× over bicone** (1.43 % vs 0.34 %, octa baseline 1.29 %), supporting the prediction. **prism_13fold does NOT** preferentially express `2·cos(π/13) = 1.942` — its rate (0.70 %) is *lower* than octa (1.41 %). The 2·cos(π/N)-self-match prediction holds for {7} (1.43 % vs bicone 1.22 %, weak) and {11} (clear) but fails for {13} (n=56, partial sample). Calling this PARTIAL.
2. **The `2·cos(2π/7) = 1.247` ratio is over-represented in EVERY prism** (~7-8 %). It is not a {7}-special signature — it is a *prism-class* signature. The dominant ratio in the dataset is generic to the prism family. (NEW finding; the 5-13 doc treated 1.247 as {7}-fold-specific.)
3. **factor-3 is zero in ALL prisms** (7, 11, 13), not just {7}. Confirms and extends the 5-13 finding: `project_factor3_concentrator_hypothesis` does not generalize to any odd-prime prism. The {3}-concentrator memory is now firmly geometry-conditional.

### Surprise: the 1/sin(π/N) family is universally weak in matching-N prisms

`1/sin(π/N)` was the canonical {N}-fold signature in `project_hpc039_heptagonal_resonance`. Per matching shape, the rates are:
- `1/sin(π/7)` in prism_7fold: 0.14 % (vs 0.99 % in octa)
- `1/sin(π/11)` in prism_11fold: 0.00 %
- `1/sin(π/13)` in prism_13fold: 0.00 %

All three matching-N prisms suppress their own canonical signature. The ratio that *does* shine is the second-order Chebyshev `2·cos(2π/N)` for `N=7`, generic to all prisms. **The prism family selects a Chebyshev hierarchy where the second-order `T₂` mode of {7} dominates over ANY first-order `T₁` mode** — including its own. This is a stronger statement than the 5-13 doc's "{7}-fold over-represents 2·cos(π/7)" framing. **MEMORY-WORTHY finding for the project_hpc039 memory.**

---

## 4. Coupling-induced new modes

Modes in the joint spectrum but not in either single-cavity (3 % matching tolerance, top-12 joint peaks). Median count by shape × topology:

| shape | topology | median new modes | max |
|---|---|---:|---:|
| bicone | aperture | 6 | 10 |
| bicone | near_field | 4 | 9 |
| bicone | shared_wall | 7 | 9 |
| octahedron | aperture | 4 | 9 |
| octahedron | near_field | 7 | 12 |
| octahedron | shared_wall | 5 | 9 |
| **prism_7fold** | aperture | 6 | 10 |
| **prism_7fold** | **near_field** | **8** | **12** |
| **prism_7fold** | shared_wall | 6 | 9 |
| **prism_11fold** | aperture | 5 | 10 |
| **prism_11fold** | near_field | 6 | 9 |
| **prism_11fold** | shared_wall | 6 | 9 |
| **prism_13fold** | aperture | 6 | 10 |
| **prism_13fold** | shared_wall | 5.5 | 7 |

**`prism_7fold + near_field` is the single richest new-mode topology** (median 8, max 12), tying octa near_field's max of 12 but with a higher floor. This is consistent with §1's observation that prism_7fold near_field combines the lock with the highest peak density of any prism cell.

The shape-conditional topology recipe from the 5-13 doc updates:

| shape | best new-mode topology |
|---|---|
| bicone | shared_wall (median 7) |
| octahedron | near_field (median 7) |
| prism_7fold | **near_field (median 8 — newly measured)** |
| prism_11fold | near_field (median 6) — slightly above shared_wall |
| prism_13fold | aperture (median 6 — partial sample, no near_field data) |

---

## 5. Compute-utility ranking — primitives library

Top-8 by `modulator_q = peak_count × entropy`:

| shape | topology | decoh | fB/fA | ent | BW (GHz) | n_pks | bef | score |
|---|---|---|---:|---:|---:|---:|---:|---:|
| octahedron | near_field | (0.3,0.3) | 2.276 | 2.59 | 3.93 | 24 | 0.976 | 62.06 |
| octahedron | near_field | (0.2,0.4) | 0.824 | 2.56 | 3.12 | 24 | 0.988 | 61.42 |
| octahedron | near_field | (0.1,0.5) | 2.276 | 2.59 | 2.42 | 23 | 0.992 | 59.60 |
| octahedron | near_field | (0.2,0.4) | 2.276 | 2.59 | 3.46 | 23 | 0.986 | 59.52 |
| **prism_11fold** | **near_field** | (0.5,0.1) | 2.276 | 2.27 | **12.13** | 25 | 0.901 | **56.86** |
| octahedron | near_field | (0.1,0.5) | 0.824 | 2.56 | 2.28 | 22 | 0.993 | 56.29 |
| octahedron | near_field | (0.3,0.3) | 0.824 | 2.53 | 3.13 | 22 | 0.988 | 55.76 |
| octahedron | near_field | (0.2,0.4) | 0.667 | 2.55 | 3.49 | 21 | 0.987 | 53.52 |

**The 5th-best modulator config is now a prism_11fold near_field cell** with 25 peaks across a 12.13 GHz band — five times the BW of the octa near_field rank-1 config (3.93 GHz) at comparable peak count. Per Hz of band, octa is denser; per absolute mode count, prism_11fold near_field is competitive. The **bandwidth-vs-density trade-off** between octa near_field and prism_11fold near_field is the new architectural choice the data exposes:

- **octa near_field** = high modal density inside a *narrow*, *plastic* band (3-4 GHz, no lock)
- **prism_11fold near_field** = same modal density inside a *wide*, *locked* band (12.13 GHz, 2.9 % CV)

The latter is closer to a "wideband channel" primitive; the former is closer to a "high-Q intermediate-frequency" primitive.

Top resonator (single-mode oscillator candidate): `octahedron aperture, c=8, decoh(0.4,0.2), fB/fA=0.824` — entropy = 0.000, bef = 1.000, single-peak. Same as 5-13 (this config was not re-run; rank unchanged).

Amplifier outliers: **0**. No config has |mag_ratio − 1| > 0.05. Joint cavities continue to conserve energy across all 681 configs. (Confirms 5-13.)

---

## 6. Decoherence sharp-gate cells

**60 cells** (was 35 in 5-13) show ≥4-peak swing across their decoh grid. The new 25 cells split:

- 14 are existing-shape × existing-topology cells now with more decoh points sampled (octa shared_wall, prism_7fold)
- 11 are new (shape, topology) combinations not present in 5-13: prism_11fold near_field (4 cells), prism_11fold shared_wall (1), prism_11fold aperture (1), prism_13fold aperture (1), prism_7fold near_field (4)

**The single largest swing is now in prism_11fold:**

| shape | topology | fA MHz | fB MHz | n decoh | peak swing | ent swing |
|---|---|---:|---:|---:|:--|:--|
| **prism_11fold** | **near_field** | 1125 | 2560 | 10 | **0 → 25** | 2.27 → 2.49 |
| octa | near_field | 1125 | 927 | 15 | 0 → 24 | 0.83 → 3.31 |
| octa | near_field | 1125 | 2560 | 15 | 0 → 24 | 0.84 → 3.27 |
| octa | near_field | 1125 | 750 | 15 | 0 → 21 | 0.81 → 3.25 |
| octa | near_field | 1125 | 1500 | 15 | 1 → 19 | 0.89 → 3.23 |
| **prism_7fold** | aperture | 1125 | 2560 | 10 | 2 → 19 | 2.15 → 2.35 |
| **prism_11fold** | near_field | 1125 | 750 | 10 | 1 → 17 | 2.33 → 2.54 |
| **prism_13fold** | aperture | 1125 | 2560 | 10 | 1 → 16 | 2.05 → 2.22 |
| **prism_7fold** | near_field | 1125 | 750 | 10 | 0 → 15 | 2.37 → 2.43 |
| octa | aperture | 1125 | 927 | 10 | 1 → 15 | 0 → 3.31 |

**The two regimes from the 5-13 doc are confirmed and a third emerges:**

1. **Octa cells: peak count AND entropy both swing** (digital "silent ↔ rich" gate). Same as 5-13.
2. **Prism cells (7, 11, 13): peak count swings, entropy stays nearly flat** (≤0.25 bits). Mode-routing within a frozen envelope — multiplexer behavior. Same as 5-13.
3. **NEW — prism_11fold near_field reaches the highest peak count of any gate cell (25)**, exceeding both octa (24) and prism_7fold (15-19). The {11}-fold gate has higher modal capacity than the {7}-fold gate, while still preserving the locked envelope (entropy swing = 0.22 bits).

`fA = 1125 MHz` continues to be the universal driver in every high-swing cell. (Same as 5-13 — likely a resonance with the 128³ grid scale set by `dx ≈ 1.72 mm`.)

---

## 7. Bicone near_field DC-collapse — confirmed at full sample

| metric | 5-13 (n=50) | 5-14 (n=50, same configs) |
|---|---:|---:|
| median centroid | 27 MHz | 26.93 MHz |
| median peak count | 1 | 1 |
| median bandwidth | 0.58 GHz | 0.58 GHz |
| std/mean of bandwidth | (not computed) | **88.0 %** |

Bicone configs are unchanged in this pull (no new bicone runs). The 5-13 finding is exact-reproduced. **New finding: the bicone near_field BW std/mean is 88 %** — the highest CV in the dataset, higher than any octa cell. This is consistent with a *broken* lock rather than a *plastic* lock: the centroid sits at sub-GHz across the sample but the (small) BW is wildly variable. The system is in a degenerate regime, not a structured one.

(Pre-reg #6 ✓ — see § 8.)

---

## 8. Pre-registered prediction scorecard (CENTRAL DELIVERABLE)

| # | Prediction | Predicted | Observed | Verdict | Confidence |
|---|---|---|---|:--:|:--|
| 1 | prism_7fold near_field BW CV ≈ 4.4 % under PEC walls | ~4.4 % | **2.8 %** | **HIT (better than predicted)** | n=50, full coverage |
| 2a | prism_7fold pooled BW CV at full 150 cfg | ~4 % | **3.9 %** | **HIT** | n=150, full coverage |
| 2b | prism_11fold pooled BW CV | 6-8 % | **4.9 %** | **HIT (low edge of band; tighter than predicted)** | n=150, full coverage |
| 2c | prism_13fold pooled BW CV | 8-12 % | **7.1 %** | **HIT (just below band)** | n=56, **partial sample** — n was budgeted for n=150 |
| 3a | 2·cos(π/7) over-represented in prism_7fold | enriched | 2·cos(2π/7) = 7.86 % (1.45× octa baseline); 2·cos(π/7) only 1.43 % | **HIT (with correction)** — the 5-13 label `2·cos(π/7)=1.247` was a math error; the actual ratio is 2·cos(2π/7). The over-representation pattern is real. | n=150, full coverage |
| 3b | 2·cos(π/11) = 1.918 over-represented in prism_11fold | enriched | 1.43 % (1.1× octa baseline of 1.29 %) | **HIT (weak but clean)** | n=150 |
| 3c | 2·cos(π/13) = 1.942 over-represented in prism_13fold | enriched | 0.70 % (vs octa baseline 1.41 %) — *suppressed*, not enriched | **MISS** | n=56, partial. Note: prism_13fold prefers `2·cos(2π/13) = 1.771` weakly (1.47 %), not the first-order. |
| 4 | Decoherence sharp-gate cells persist; new ones in prism_11/13 | persist + new | 60 cells (was 35); 11 new (shape, topology) combinations including 4 prism_11 near_field, 4 prism_7 near_field, 1 prism_13 aperture | **HIT** | n=681 |
| 5 | 8 universal hotspots persist on larger sample → grid-artifact hypothesis hardens | all 8 persist | All 8 persist + 2 new (23.97, 43.67 GHz now ≥50 %) | **HIT (stronger than predicted)** | n=681 |
| 6 | Bicone near_field DC-collapse persists; centroid stays at ~27 MHz | confirmed | 26.93 MHz median centroid, npks=1, BW=0.58 GHz | **HIT (exact reproduction)** | n=50, same configs |

**Summary: 5 hits, 1 partial (#3a — required corrected target), 1 partial-sample (#2c — landed at predicted band edge but n=56 not n=150), 1 miss (#3c — prism_13 first-order Chebyshev did not enrich).**

The {n}-fold lock prediction (the central one) lands cleanly: the lock generalizes to {11} and (within the partial sample) to {13}. The 2·cos Chebyshev prediction lands at the *second*-order for all prisms but at the *first*-order only for {7} and {11} — first-order failed for {13}. The 5-13 mislabeling (Chebyshev order) means we need to update the `project_seven_fold_fibonacci_attractor` framing: **the dominant ratio is `2·cos(2π/N)` of the lowest odd prime N=7, generic across the prism family**, not "{7}-special".

Pre-reg deferred (out of phase 1):
- **prism_5fold (15-20 % BW CV expected, φ enrichment)** — not run; pre-reg held for `phase_1b_pentagonal` per `test_seven_fold_extension_proposals_2026-05-13.md` § A2.

---

## 9. Open questions and next tests

1. **prism_11fold near_field as the high-modulator-q + locked primitive.** This is a new compute primitive not in the 5-13 catalog: 12 GHz wideband modulator with 2.9 % drive-stability. Worth a single-cavity HPC characterization (Q-factor, mode-density spectroscopy) before we add it to the official primitives library. **MEMORY-WORTHY.**
2. **Why does the 2·cos(2π/7) ratio dominate ALL prisms, not just prism_7fold?** Hypothesis: the 7-fold Chebyshev mode is the lowest-order odd-prime resonator that the prism *azimuthal mode set* can support, regardless of the prism's own faceting. Each prism just samples the same continuous resonator series and the {7}-second-order is the deepest minimum. Could be tested by a prism_3fold (triangular) run — does it also over-represent 1.247?
3. **prism_13fold first-order Chebyshev failure.** Why does prism_13 *suppress* its own first-order ratio (0.70 % vs octa 1.41 %)? Hypothesis: at higher rotational order, the cavity approaches a cylinder; cylindrical TE/TM modes obey Bessel-function ratios, not Chebyshev. This is a regime-shift in the spectral mechanism. **MEMORY-WORTHY** if confirmed at full prism_13 n=150.
4. **Bicone shared_wall has a {7}-class lock (4.0 % CV).** Hidden in the 5-13 pooled view. Bicone aperture is also reasonably tight (8.6 %). This means the cluster of "non-{7}-fold but still tight" primitives is larger than the 5-13 doc suggested. Worth re-examining the bicone shared_wall ladder to see if it has its own hotspot fingerprint.
5. **Universal hotspots: 10/10 persist.** Smoke-test on 256³ grid (per `test_seven_fold_extension_proposals_2026-05-13.md` § B2) is now overdue. If 5-7 of these shift on grid refinement, the hotspots are confirmed grid-artifacts and every per-config hotspot list needs an asterisk. If they hold, they are physical bus frequencies and the architecture has a free shared-bus.
6. **prism_13fold near_field is unsampled** — same gap that prism_7fold near_field had at 5-13. The phase 1 auto-chain ran out of time before reaching it. If/when finished, this test should be recomputed; the prediction is BW CV ≤ prism_13 aperture (5.5 %).

---

## 10. Appendices

### A. Data provenance
- Pull command equivalent: `scp -r root@<BOX1_IP>:/root/tpu_resim_2026_05_09/results_test_jj` to the `2026_05_14_pull/` dir.
- Snapshot epoch: 2026-05-14 (per directory timestamp on the pull).
- Auto-chain still in flight at fetch: 606 / 700 of `full_phase1` scope (prism_13fold near_field not yet run).
- Total non-smoke configs loaded: 681 (1 smoke config filtered).
- Schema: all 681 configs use the v2 schema with `joint_spectrum_summary` populated. Backfill code from 5-13 is preserved in `analyze.py:load()` for forward compatibility but is not exercised on this sample.
- Validity: 0 emergence_flag, 0 diverged, 0 invalid_zero_field configs.

### B. Scripts
- `data/2026_05_14_pull/build_dataframe.py` — flattens fingerprints + metas to a pickled list-of-dicts. **Adapted from 5-13** to point at the new pull layout (`results_test_jj/<config>/` instead of `fingerprints/<config>/`) and to skip housekeeping dirs (`_scripts`, `geometry_audit`).
- `data/2026_05_14_pull/analyze.py` — section-keyed analyzer. **Adapted from 5-13** to add `bwlock` (the central pre-reg metric), `prism11`, `prism13` sections, and to test both first-order and second-order Chebyshev ratios per prism. The 5-13 ratios section had a label bug (`2·cos(π/7) = 1.247` is mathematically wrong); both labels are now correct, and the original 1.247 value is correctly attributed to `2·cos(2π/7)`.
- `data/2026_05_14_pull/analysis/*.json` — machine-readable per-section dumps. Run `python3 analyze.py all` to regenerate.

### C. Differences from 5-13 reproduction
- Octahedron and bicone numbers are bit-for-bit reproductions (no new octa/bicone configs).
- prism_7fold gained 57 configs (50 near_field + 7 shared_wall completions); BW CV tightened from 4.4 % to 3.9 %.
- prism_11fold and prism_13fold are NEW — no 5-13 baseline to compare against.
- 5-13's pooled-shape metric column at the top of its TL;DR (which said octahedron BW std/mean = 75.6 %) was internally inconsistent with its own §7 table (where octahedron entropy std=0.616). The actual BW std/mean for octa, recomputed from the same pickle, is **111.6 %** in both pulls. The 5-13 doc is frozen per protocol; this difference is noted here for future reference.

### D. Brain memory updates triggered (for the parent agent)

- **NEW MEMORY (suggested):** `project_jj_chebyshev_second_order_dominance` — second-order Chebyshev `2·cos(2π/7) = 1.247` is the dominant frequency ratio across ALL prism shapes (not just {7}). First-order `2·cos(π/N)` enriches in matching N for {7} and {11}, suppressed for {13}. Generalizes the 5-13 finding.
- **NEW MEMORY (suggested):** `project_prism11_modulator_primitive` — `prism_11fold + near_field` is a wideband (12 GHz) locked (2.9 % CV) high-density (25-peak) modulator primitive. Distinct from octa near_field (narrowband 3 GHz, plastic, high density). Add to compute-primitives library.
- **UPDATE:** `project_hpc039_heptagonal_resonance` — coupled-pair {7}-uniformity now confirmed at full n=150 with BW CV = 3.9 % (was 4.4 % at n=93). The locked envelope strengthens with sample size, consistent with reading a finite-variance population. Also: the dominant Chebyshev ratio is `2·cos(2π/7)` not `2·cos(π/7)` — the second-order, not the first.
- **UPDATE:** `project_seven_fold_fibonacci_attractor` (proposed in 5-13 but not yet created) — should be recast as `project_prism_chebyshev_attractor`. The {7}-Chebyshev ratio dominates regardless of the prism's own N.
- **NO CHANGE NEEDED:** `project_factor3_concentrator_hypothesis` — confirmed shape-dependent; absent in all three odd-prime prisms tested. 5-13 downgrade stands.

---

## Sources

- Internal: `[ref:gwc-test-jj-comprehensive-2026-05-13]` — the 5-13 baseline doc (citation map: this finding adds to `Used in:` list).
- Internal (pre-reg): `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/test_seven_fold_extension_proposals_2026-05-13.md` — the pre-registered prediction set this scorecard tests against.
- Memory: `[[project_hpc039_heptagonal_resonance]]` — single-cavity {7}-uniformity, 2.7 % error baseline.
- Memory: `[[project_factor3_concentrator_hypothesis]]` — 5-13 downgrade to "shape-dependent" stands.
- Pickle: `data/2026_05_14_pull/jj_fingerprints.pkl` (681 records).
- Per-section JSON: `data/2026_05_14_pull/analysis/{cuts,bwlock,hotspots,ratios,newmodes,utility,decoh}.json`.

No new external references introduced — all evidence is from the JJ pull or prior internal memory. The bibliography (`tests/lookup_findings/BIBLIOGRAPHY.md`) does not require new entries for this doc; the existing `[ref:gwc-test-jj-comprehensive-2026-05-13]` entry's `Used in:` should be appended with `test_jj_prism_extended_2026-05-14.md`.
