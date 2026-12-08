# Cell Layer — The Foundation

> Everything built up from cluster, region, and device relies on this layer being right. If we get the cell layer wrong, no amount of architectural cleverness above it recovers. This file is the one to keep most honest.

## What the cell IS

A cell is a single passive electromagnetic cavity (~5 cm at microwave drive frequencies). When driven, its eigenmode structure rings; the readout at vertex / surface sensors is a multi-dimensional spectral-spatial fingerprint. The cell is a compute primitive: one drive → one fingerprint → one operation.

It is NOT:
- A bit. Not a trit. Not a k-ary digit.
- A neuron analog. The cell doesn't accumulate weighted inputs and emit a scalar — it transforms a drive vector into a fingerprint vector via wave physics.
- A reservoir alone. The cell is structured and engineered; a reservoir has random fixed weights. The cell's geometry is the "weights."

## What the cell is for

The cell's role in the four-layer architecture is to convert a `(f, A, decoh, dim_context, drive_phase, drive_mode)` drive tuple into a fingerprint that depends deterministically on cell geometry + drive. The fingerprint is the substrate's atomic compute output. Cluster, region, and device operations are higher-order constructions over compositions of cell fingerprints.

## How a cell is measured

The F-2 protocol is the current cell-layer characterization standard:

- **Drive**: 3-source-point coherent drive at frequency f, amplitude A, duty cycle decoh.
- **Readout**: spectrum captured at each of N vertices (or surface sensor positions).
- **Metric**: `n_unique_peaks_100mhz_bins` — the count of distinct spectral peaks when binned at 100 MHz resolution. CONVERGED with grid (G2: 192³ → 81 peaks for bicone, last-two diff 6.2%).
- **Independence test (K2)**: build [N × spectrum_bins] matrix, SVD → effective rank. Rank counts how many of the N vertices are truly independent readout channels under coherent drive.
- **Replicability (N)**: ~3% CV under amplitude / position perturbation across seeds.

This protocol replaces the legacy on/off ratio metric, which did not converge with grid (76% spread). Any cell-layer claim citing the legacy metric is on shaky ground and should be re-derived under F-2.

## The cell-layer programming surface (subset of the full surface)

| Parameter | Notes for cell-layer use |
|---|---|
| shape | The 619-shape fingerprint dictionary is indexed here. Each primitive in `primitives/validated.md` is a usable shape. |
| f | Drive carrier. 1.125 GHz (Test T), 1.5 GHz (active F-2 work). Each f selects a different mode subset of the cavity. |
| A | Operator-level amplitude. Convention pending data (see `physics/amplitude_confound.md`). |
| decoh | 0.1 to 0.5. Each value is a different operation. 0.3 is the canonical pulsed point. |
| dim_context | Cipher v12 lens reads CN to bias band. Drive freq at Fibonacci ratios (1.5, 1.618, 1.707, 1.751, 1.799 GHz) may further bias. |
| drive_phase | F-2 standard is coherent 3-source. Other phase configurations not yet swept. |
| drive_mode | Unison vs rotation. Both produce measurably different fingerprints; treat as separate operations. |

## Cell-layer validated claims (citation-backed)

Pulled from `CANONICAL_STATE.md`, with the source test in each row.

| Claim | Cited source |
|---|---|
| Bicone: 10 independent vertex channels, rank 10/10 under F-2 | Test K2 |
| Octahedron: 6 independent vertex channels, rank 6/6 | Test K2 |
| Bicone has ~81 intrinsic modes; drive parameters select subsets | Test Q white-noise probe |
| ~100 distinguishable states / cycle for bicone | K2 rank × peaks/vertex |
| Fingerprint metric converges with grid | Test G2 (64³:57 → 192³:81) |
| Engine accurate <2% on flat walls | Test J2 cubic validation |
| Fab-tolerant ±10% radius → 11% drift | Test H2 |
| +64 dB SNR headroom at 1 W drive | SNR/power analysis |
| ~3% CV under perturbation | Test N |
| Decoh is a program selector | Test F-2 |

## Cell-layer falsified / dropped claims (also citation-backed)

| Old claim | Resolution | Cited source |
|---|---|---|
| square_planar is a multi-channel primitive | DROP: rank 1 under F-2 | Test K2 |
| bicone_asymmetric is a separate primitive | DROP: identical JSON to bicone | manual JSON inspection |
| trigonal_pyramidal has 4 effective vertices | Use 3: vertex 4 at true geometric mode node | Test P (float64) |
| Patent 6 "discrete two-regime selector" of cavity | Source artifact, not cavity property | Test M |
| Patent 7 aperture-coupled meta-cavity | −41 dB at max aperture, falsified | Test O |
| Test G on/off ratio metric | Replaced by F-2 fingerprint metric | Test G2 |

## What the 619-shape library IS (and IS NOT) at the cell layer

**IS**: the fingerprint dictionary. 48,699 files / 335 shape×dim combos at `research_data_raw/cipher_v12/`. For each shape × `dim_context`, the multi-dim FDTD heatmap encodes the cell's response signature. This is the compiler's lookup table at the cell layer.

**IS NOT**: a list of all primitives. Most of the 619 shapes have NOT been rank-tested under F-2 coherent drive. Only the primitives in `primitives/validated.md` are usable today. The remaining shapes are CANDIDATES whose effective vertex count and SV spectrum is unknown.

## Open questions at the cell layer

| Question | Why it matters | Path to closure |
|---|---|---|
| Source of the rotation-vs-unison gotcha (3D loses 1.63× vs 2.08×) | drive_mode is a programming-surface axis; without a source we can't trust the trade | Search bots dispatched 2026-05-11 |
| Amplitude convention (constant E vs constant energy vs constant power) | Quadratic FDTD nonlinearity makes the choice non-trivial; affects every f-scaled comparison | Likely multi-convention per `feedback_measurable_signal_use_it.md`. Needs directed sim or audit of existing data. |
| Wider-vocabulary primitives from Test T | prism_7fold, prism_11fold, prism_13fold, antiprism_8fold, dipyramid_12fold, 120cell at 1.125 GHz / decoh=0.1 — not yet analyzed into the validated/marginal/falsified roster | Read `tpu_resim_2026_05_09/results_test_t/test_t_results.json`, run K2-style rank test on each, update `primitives/` |
| Drive-frequency at Fibonacci ratios (1.5, 1.618, 1.707, 1.751, 1.799 GHz) | Hypothesis: band-ratio drive frequencies bias dim_context cleanly | Directed sim: same cell, sweep drive freq across Fibonacci ratios, measure which band lights up |
| Fingerprint asymptote above 192³ | G2 showed convergence but peak count still monotonically increasing; true asymptote may be 5–10% above 81 | One more grid step (256³) on bicone |
| Per-shape effective Q vs drive frequency | Skin depth scales 1/√f; affects rest-interval decoherence depth at higher f | Sweep f at fixed shape, measure Q at each operating point |

## The discipline for keeping this file honest

- Every "validated claim" row must keep its cited source. If the source is deleted or invalidated, the row moves to falsified or is removed.
- New primitives go through F-2 + K2 before being added. No exceptions.
- Cluster-layer claims do not belong in this file. If a finding emerges from a cluster-layer test, it lives in `architecture/02_cluster_layer.md`.

## Why this layer is the foundation

The user said it cleanly on 2026-05-11:

> "This should help us understand the underlying cell level of the architecture. Everything that is built up from there relies on the foundation we set at the ground level."

If we get the cell wrong, we propagate wrong assumptions into cluster, region, device. Specifically:
- If amplitude convention is mis-chosen, every f-scaled fingerprint comparison at higher layers inherits the confound.
- If we treat a degenerate primitive (like square_planar) as multi-channel, every cluster built from it carries that error.
- If we name {7}-fold as a "dimension" instead of an overtone, the dim_context axis at higher layers gets corrupted.

This is why the next gated step (coupled-mode theory analytical sanity check for cluster coupling) waits on the cell layer being trusted.
