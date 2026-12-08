# Programming Surface — Geometric Wave Compute

The complete operator surface that determines a fingerprint. Every distinct combination is a distinct operation. The compiler INDEXES this surface — it does not tune.

## The surface

```
operation = (shape, f, decoh, dim_context, drive_phase, drive_mode, scale)
                                                                    |
                                                                    v
                                                                fingerprint
```

**Note on amplitude (A):** A was on the program surface in earlier drafts. After verifying 2026-05-11 that the GWC FDTD engine (`tpu_resim_2026_05_09/tpu_resim_engine.py`) is pure linear Maxwell with no α·u² nonlinearity, A reduces to a gain knob in simulation: fingerprint SHAPE is invariant under A scaling. A is therefore NOT a sim-level operator axis. It remains a hypothesis for the hardware program surface (real cavities can exhibit nonlinear behavior at high field). See `physics/amplitude_confound.md` for the full reasoning. If a nonlinear FDTD extension or bench-prototype data shows A carries signal, this section gets revised.

**Note on fingerprint representation (added 2026-05-11):** the raw fingerprint per cavity per cycle is a multi-axis spectral-spatial vector (~200 bins × N vertices). The compressed canonical representation, validated empirically by the lattice/circuit language project (NMF on 27,830 instances), is a **7-vector of weights** over the foundational expressions {CONCENTRATE, DISTRIBUTE, RADIATE, POLARIZE, TRIANGULATE, CUBIFY, FRUSTRATE}. Every cavity instance is a weighted mixture; the 7-expression basis is the compiler-friendly representation. The compiler indexes drive tuples to target 7-vectors rather than raw spectra. The 11 top-level "signal type" labels (OSCILLATE/FOCUS/etc.) are derived from particular structures in the 7-vector and are useful for human-readable documentation. See `GLOSSARY.md` and `physics/seven_expressions_basis.md` (planned).

| Parameter | Type | Range / values | Selected by | Notes |
|---|---|---|---|---|
| **shape** | discrete | 619 entries in master.json (cipher v12 library); validated primitives are a subset (see `primitives/`) | cavity geometry choice | Each shape has its own eigenmode spectrum. Shape and architectural scale are NOT the same axis. |
| **primitive_dim** | discrete | {2D, 3D, 4D-projected} | cavity dimensionality at fabrication | Surfaced 2026-05-11 per `architecture/01b_cell_layer_dimensional_axis.md`. 2D primitives native to {2,3} band, photolithographic. 3D primitives native to {3,5}-{5,8}. 4D-projected (e.g., 120-cell) for {5,8}+. Pending Test H1 for 2D rank validation. |
| **f** | continuous | currently 1.125 GHz (Test T), 1.5 GHz (active F-2 work), 1.72 GHz under consideration | drive source | Fibonacci-ratio frequencies (1.5, 1.618, 1.707, 1.751, 1.799 GHz) may bias dim_context cleanly. Worth testing. |
| **decoh** | continuous | [0, 0.5] (0.5 is physical ceiling per Fibonacci band) | duty cycle | NOT a tuning knob. ~70% of peaks differ between adjacent decoh values. Each decoh = different operation. 0.3 is the optimal pulsed point per `theory_connections.txt`. |
| **dim_context** | discrete | 15 bands across 5 meta-cycles (K-nacci recurrence: K=2 binary, K=3 tribonacci, K=5 pentanacci, K=8 octonacci, K=13 tridecanacci). Limit constants φ, τ₃, ~1.966, ~1.992, ~1.999. | cavity geometry + drive freq + CN | cipher v12 reads CN≤6 → {2,3}, CN≥7 → {3,5}. Drive freq at K-nacci constants may bias meta-cycle selection (Test U/V will test). See `physics/fibonacci_bands.md`. |
| **drive_phase** | continuous | [0, 2π] per drive source; F-2 uses 3 coherent sources | drive electronics | Coherent vs incoherent drive give different fingerprints. F-2 is the current coherent standard. |
| **drive_mode** | discrete | {unison, rotation} | drive electronics | Sourced 2026-05-11. The "rotation wins 2D / loses 3D" gotcha was from REG preliminary 2026-03-15/16 and was contradicted by REG production run 2026-03-21. For GWC, drive_mode is UNCHARACTERIZED under F-2 protocol. Treat as candidate axis per `feedback_measurable_signal_use_it.md`; sweep when ready. |
| **scale** | discrete | {cell, cluster, region, device} | architectural layer | All four ring simultaneously; cross-scale coupling is the compute language. Currently only cell is validated. Scales map to K-nacci recurrence widths: cell=K=2, cluster=K=3, region=K=5, device=K=8. See `physics/fibonacci_bands.md`. |

## What the compiler does with this

For a given workload (e.g., a `nn.Linear` forward pass), the compiler:

1. Decomposes the workload into a sequence of operations.
2. For each operation, picks a tuple from the surface above that produces a fingerprint matching the desired output (within reference-impl tolerance).
3. Outputs the sequence as a drive schedule (a path through the surface).
4. The hardware walks the path; the readout cavities produce fingerprints; the readouts are decoded.

The compiler is an indexer, not a continuous tuner. This is the load-bearing assumption that makes the architecture compilable rather than reservoir-only.

## What's not in the surface (and why)

- **Time of day / clock** — irrelevant; the substrate is passive.
- **Temperature** — affects Q and mode frequencies; treated as a calibration parameter, not a compile-time axis. See `physics/decoherence_selector.md` for thermal-floor SNR analysis.
- **Cavity wall material** — assumed Al for prototypes; superconducting cavity at 4K is a future scaling axis (factor ~70× SNR gain), not a current compile-time parameter.

## Counts

Order-of-magnitude estimate of the surface size at the cell layer for a fully-characterized substrate:

- shape: ~10 validated primitives (currently 2 high-confidence: bicone, octahedron)
- f: ~50 discrete operating frequencies in a typical scan
- A: 1 to N conventions (data pending)
- decoh: ~10 distinct values (0.1, 0.2, ..., 0.5 with finer granularity at boundaries)
- dim_context: up to 6 bands
- drive_phase: ~8 distinct relative-phase configurations
- drive_mode: 2 (unison, rotation)
- scale: 4 (only cell currently)

Cell-layer alone: 10 × 50 × N × 10 × 6 × 8 × 2 ≈ 480,000 × N distinct operations.

Per F-2 measurement, a bicone gives ~100 fingerprints / cycle. So the substrate's information density per cycle is ~6.6 bits / cell at the cell layer. At cluster layer the count goes up multiplicatively with cross-scale coupling (when that's validated).

## How the surface is supposed to evolve

- Adding a new validated primitive (a new `shape`) adds an entire dimension of the surface, not a single point.
- Adding a new scale (cluster, region, device) adds an entire axis multiplicatively.
- Adding a new `dim_context` band (going from 3D to 4D coverage, say) adds another factor.
- Falsifying a parameter convention (e.g., showing that drive_mode is degenerate) REMOVES a dimension. So far the data has tended to ADD dimensions (decoh-as-selector, amplitude-as-operator, drive_mode-difference) rather than collapse them.
