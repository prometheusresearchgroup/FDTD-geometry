# Decoherence as Program Selector

> Decoh is not a tuning knob. It is a discrete program selector. Different decoh values produce qualitatively different fingerprints, not variations of one fingerprint.

## The F-2 evidence

From `tpu_resim_2026_05_09/findings/test_f2_synthesis.md`, bicone @ freq=0.75× fundamental, swept decoh:

| decoh | # unique peaks | Shared with adjacent decoh |
|---:|---:|---:|
| 0.10 | 41 | (baseline) |
| 0.30 | 41 | 10 (24%) |
| 0.50 | 22 | 8 |
| 0.70 | 44 | 8 |
| 0.90 | 45 | 14 |

**~70% of peaks at one decoh do not exist at the adjacent decoh value.** Different decohs produce qualitatively different fingerprints.

## The hard ceiling: decoh ≤ 0.5

Per Fibonacci-band overflow physics, r=0.5 is the bandwidth ceiling within a band. Decoh > 0.5 starts overflowing accumulated energy into the next band. The cell operates AT or BELOW 0.5; overflow above 0.5 is a different operational regime.

## The d=0.5 dip — source artifact, not cavity property

Per Test M (`results_test_m/`):

| | d=0.10 | d=0.30 | d=0.50 | d=0.70 | d=0.90 |
|---|---:|---:|---:|---:|---:|
| Analytic source spectrum | 8 | 10 | 4 | 10 | 10 |
| Free-space FDTD | 10 | 10 | 3 | 10 | 10 |
| Bicone cavity FDTD | 76 | 79 | 44 | 83 | 79 |

The d=0.5 dip is a Fourier property of the modulated source: sinc(πd·n) zeroes out for even n at d=0.5, killing even-harmonic energy. The cavity FAITHFULLY AMPLIFIES this; it does not produce the dip itself.

**Patent 6 implication:** the original "discrete two-regime selector as cavity property" claim is invalid. Salvaged claim per Test Q: cavity provides ≥5× modal-density amplification of structured drive signals (white noise revealed all 81 modes; structured drives select subsets at 9.5× / 5× / 40× / 5× amplification depending on drive structure).

## Decoh + amplitude + frequency interact

At fixed decoh, scaling f changes the effective decoherence depth per cycle (see `frequency_scaling.md`). At fixed decoh + f, scaling amplitude changes the energy delivered during the pulse fraction (which interacts with the FDTD α·u² nonlinearity per `amplitude_confound.md`).

So decoh is "a program selector" only in combination with (f, A). The compiler picks the full tuple, not just decoh.

## Drive paradigm comparison — Test Q

| Drive type | Cavity peaks | Source peaks | Amplification |
|---|---:|---:|---:|
| Duty-cycled d=0.10 | 76 | 8 | 9.5× |
| White noise | 81 | 20 | 4.0× |
| Sine CW | 40 | 1 | 40× |
| Gaussian pulse | 5 | 1 | 5× |

White noise reveals the upper bound: bicone has 81 intrinsic modes. Different structured drives select different subsets of those 81. So the cell has at LEAST 81 distinguishable operational states per drive type (across all decoh + freq + drive_type combinations). The actual operational count per cycle is set by the drive, not the cavity.

## Open question: drive_mode (unison vs rotation)

**Sourced 2026-05-11 — and the gotcha as written is STALE / SUPERSEDED.**

Original gotcha: "Rotation drive beats unison in 2D (+39.4%) but LOSES in 3D (1.63× vs 2.08×)."

Origin: `/root/rhetroiluso/project_prometheus/research_data_raw/resonant_energy_generator/lattice_sim/results/experimental_results_log.txt`, lines 312–314 (2D, 2026-03-15) and lines 469–470 (3D, 2026-03-16). Both marked PRELIMINARY: "Quick test — production run will refine these numbers."

**Production run on 2026-03-21** (Hetzner: `reg_3d_production/spherical_3d_20260321_064116.json`) returned different numbers: rotation 0.965× bare vs unison 1.113× bare — **no rotation advantage in 3D**. The preliminary 1.63× vs 2.08× spread did NOT replicate.

**Status:**
- The 2D rotation advantage (+39.4%) is from REG preliminary, not yet validated.
- The 3D rotation disadvantage as cited is contradicted by the REG production run.
- Both come from the Resonant Energy Generator sim, NOT from active GWC F-2 cell-layer work. drive_mode for GWC primitives (bicone, octahedron) has never been swept under F-2 coherent drive protocol.

**Action:** treat drive_mode as an UNCHARACTERIZED axis for GWC cell-layer purposes. If we want drive_mode in the GWC programming surface, run a dedicated F-2 sweep on bicone and octahedron comparing unison vs rotation at matched peak amplitude (per the α·u² confound — see `amplitude_confound.md`).

Per `feedback_measurable_signal_use_it.md`, drive_mode stays on the program surface as a candidate axis. Whether it's a real axis or degenerate is data-pending. The compiler should not assume it's degenerate just because the REG preliminary contradicts itself.
