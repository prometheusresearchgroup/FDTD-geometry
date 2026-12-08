# Glossary — Geometric Wave Compute

Every term that needs precision. If a term in another file is ambiguous, define it here first.

## Architectural scale terms

- **Cell** — single passive electromagnetic cavity, ~5 cm at microwave drive frequencies. The compute primitive. Currently ~100 distinguishable states per cycle for a bicone (validated).
- **Cluster** — group of cells driven cooperatively, sharing walls (Option B cascade mechanism). NOT separate cavities connected by an aperture (Option A, falsified by Test O at −41 dB max coupling). The cluster's aggregate fingerprint has cross-cell structure that no single cell produces.
- **Region** — group of clusters, with cluster-to-cluster meta-resonance modes.
- **Device** — full processor with global modes spanning the entire structure.

## Drive parameter terms (the programming surface)

- **shape** — the cavity geometry. One of the 619 entries in `research_data_raw/cipher_v12/master.json` or wider. Each shape has its own eigenmode spectrum and fingerprint family.
- **f (drive frequency)** — the carrier frequency of the pulse train. Currently 1.125 GHz (Test T) and 1.5 GHz operating points in the active sim work. Scaling f changes period, decay time, mode subset excited, energy-per-pulse coupling, and band bias — see `physics/frequency_scaling.md`.
- **A (amplitude)** — pulse amplitude. Explicit operator in the f+A|t framework. Convention (constant E-field, constant energy-per-pulse, constant peak power) is data-driven and may be multi-convention. See `physics/amplitude_confound.md`.
- **decoh (decoherence / duty cycle)** — pulse-on / total-period ratio. Range 0 to 1. The hard physical ceiling is 0.5 (Fibonacci-band overflow ceiling, see `physics/fibonacci_bands.md`). Optimal pulsed operating point is 0.3 (from `theory_connections.txt`). **Decoh is a program selector, not a tuning knob** — F-2 data shows ~70% of peaks differ between adjacent decoh values.
- **dim_context (Fibonacci band)** — which Fibonacci-pair band the cavity reads in. {2,3} for 2D, {3,5}=φ for 3D, {5,8}=1.707 for 4D, {8,13} for 5D, {13,21} for 6D. Set by cavity eigenvalue ratio class and biased by drive frequency. cipher v12: CN≤6 → {2,3} dominates, CN≥7 → {3,5} dominates.
- **drive_phase** — relative phase between modes / drive sources in a multi-source coherent drive (F-2 uses 3 source points).
- **drive_mode** — unison vs rotation. The cells receive the same drive (unison) or a phase-rotated drive (rotation). Recent gotcha says rotation beats unison in 2D (39.4%) but loses in 3D (1.63× vs 2.08×). Both are valid readings per `feedback_measurable_signal_use_it.md`.

## Output terms

- **fingerprint** — multi-dimensional spectral-spatial readout of the cavity per cycle. Axes: spectral (which eigenfrequencies excited), spatial (heatmap of standing-wave maxima), phase (relative phase between modes), and (composite) `dim_context` band the response sits in.
- **fingerprint dictionary** — the lookup table the compiler indexes against. The 619-shape × multi-dim heatmap library IS the cell-layer fingerprint dictionary (48,699 files / 335 shape×dim combos at `research_data_raw/cipher_v12/`).
- **7-expression decomposition** — empirical canonical representation of any fingerprint as a weighted mixture of seven foundational expressions: **CONCENTRATE, DISTRIBUTE, RADIATE, POLARIZE, TRIANGULATE, CUBIFY, FRUSTRATE**. Derived via non-negative matrix factorization (NMF) on 27,830 symbol-instances by the lattice/circuit language project (canonical at `/websites/prometheusresearch.tech/circuit-language/behaviors/`). Each shape × (f, decoh) instance produces a different mixture vector. The geometry rarely commits to a single archetype; mixtures are the rule, not the exception. This is the compressed compiler-friendly fingerprint representation: 7-vector instead of ~200-bin spectrum × N-vertex array.
- **signal type (11 labels)** — top-level dominant-behavior labels assigned per shape: OSCILLATE, FOCUS, CHANNEL, DISTRIBUTE, POLARIZE, TWIST, LAYER, CONVERT, FRUSTRATE, TRAP, CIRCULATE. **Derived from** the 7-expression decomposition (a shape's dominant signal label corresponds to particular structure in its 7-vector). Useful at the human-readable layer but the compiler operates on the 7-expression basis.
- **n_unique_peaks_100mhz_bins** — the F-2 fingerprint metric. Number of unique spectral peaks when the cavity response is binned at 100 MHz resolution. CONVERGED with grid (G2: 192³ → 81 peaks for bicone).
- **effective vertex count / effective rank** — the number of *independent* vertex readout channels under F-2 coherent drive. Measured by SVD of the [N × spectrum_bins] matrix. Bicone = 10. Octahedron = 6. Trigonal_pyramidal = 3 (not 4). Square_planar = 1 (degenerate).

## Operator framework terms (from cipher v11/v12 + TLT)

- **f|t** — the base operator: a pulse of frequency f, then a rest interval t (decoherence). Equilibrium state, cold, amplitude drained. What crystallography measures. cipher v12 target.
- **f+A|t** — formation state. Hot, amplitude present, under pressure. cipher v11 reads this. In GWC: this IS the operator the cavity sees in real-time drive. Amplitude is an explicit degree of freedom, not implicit in f.
- **r (decoherence ratio)** — accumulated fraction of channel capacity. Hard ceiling at r=0.5 per Fibonacci band. When local r reaches 0.5, the excess overflows into the next band.
- **framerate per band** — `{2/8, 5/8, 8/8, 13/8, 21/8, 34/8}` for d=1..6. 8/8 ≡ c. Conserved sum: `f_max_temporal(d) + global_r(d) ≈ FRAMERATE[d]`.

## Test naming

- **F-2** — frequency-fingerprint readout protocol. 3-source-point coherent drive. THE current cell-layer characterization standard.
- **Test K2** — vertex spectrum independence under F-2 drive (replaces legacy Test K which was a measurement artifact).
- **Test G2** — fingerprint convergence study (replaces legacy Test G which used the falsified on/off metric).
- **Test H2** — fingerprint fabrication tolerance (replaces legacy Test H, wrong bicone).
- **Test J2** — cubic cavity engine validation (replaces Test J's sphere staircase artifact).
- **Legacy on/off ratio metric** — DEPRECATED. Did not converge with grid (76% spread). Replaced by F-2 fingerprint metric. Any doc still using on/off ratio is using the wrong paradigm.

## Substrate vs digit terms

- **NOT binary / ternary / k-ary.** Bits and trits are 1-D digit primitives. The cavity output unit is `(band, fingerprint)` where fingerprint is a continuous vector with spectral, spatial, phase axes.
- **{N}-fold rotor** — a cavity with N-fold rotational symmetry. {7}-fold is a frustration overtone inside whatever Fibonacci band the cavity is in. **NOT dimension N.** See `project_compute_dimensional_framing.md` in memory.

## Adjacent project terms

- **Geometric Compiler** — translates `nn.Module` to GWC drive schedules. Indexes against the fingerprint dictionary.
- **dim_context** vs **architectural scale** — orthogonal axes. dim_context is which Fibonacci band a cavity reads in. Architectural scale is whether you're at the cell, cluster, region, or device level. A cell can read in any band; a cluster can read in any band; etc.
