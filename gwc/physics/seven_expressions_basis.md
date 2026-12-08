# The Seven Foundational Expressions — Canonical Fingerprint Basis

> Surfaced 2026-05-11. The lattice/circuit language project established empirically (via non-negative matrix factorization on 27,830 symbol-instances) that every observed cavity response decomposes into a weighted mixture of seven foundational expressions. This is the compiler-friendly compressed representation of the fingerprint.

## The seven

- **CONCENTRATE** — energy collects in localized regions
- **DISTRIBUTE** — energy spreads uniformly across the cavity
- **RADIATE** — energy emits outward from points or axes
- **POLARIZE** — energy aligns along a preferred axis
- **TRIANGULATE** — energy forms 3-symmetric / triangular patterns
- **CUBIFY** — energy forms 4-symmetric / cubic patterns
- **FRUSTRATE** — energy is geometrically prevented from settling (5-fold or higher frustration)

## How they were established

Source: `/websites/prometheusresearch.tech/circuit-language/behaviors/index.html`. The circuit-language project ran NMF on 27,830 fingerprint instances (419 shapes × multi-dim sweep × multi-drive). The decomposition reveals that 7 archetypes are sufficient additive basis: every instance reconstructs as a non-negative weighted sum.

This is an EMPIRICAL claim, not a theoretical assumption. The data reduced to 7 dimensions naturally. Each archetype is interpretable as a physically meaningful behavior.

## Why this matters for GWC

### Compiler representation simplification

Raw fingerprint: ~200 spectral bins × N vertices (per shape per drive) = ~2000 floats per measurement.

Compressed fingerprint: 7-vector of expression weights. ~285× smaller representation, physically interpretable.

The compiler's cost model becomes: pick `(shape, f, decoh, drive_phase, drive_mode, dim_context)` such that the resulting 7-vector matches the workload's target 7-vector within tolerance. The search space is much smaller; the indexing is much faster; the targets are interpretable.

### Mixture, not commitment

The geometry RARELY commits to a single archetype. A bicone is not "100% RADIATE" — it's something like "60% RADIATE + 25% POLARIZE + 15% OSCILLATE-via-CONCENTRATE-DISTRIBUTE cycling." Each shape's signature is a CHARACTERISTIC mixture across drive variations.

This means:
- Different (f, decoh) values on the same shape produce DIFFERENT mixtures — exactly the decoherence-as-program-selector finding from F-2 work, restated in the 7-basis
- Two different shapes can produce the SAME mixture at the right drive — primitive substitution is possible
- The compiler can blend operations by blending drive parameters, with the 7-vector telling it how the blend lands

### The 11 signal labels become derived

The OSCILLATE / FOCUS / CHANNEL / DISTRIBUTE / POLARIZE / TWIST / LAYER / CONVERT / FRUSTRATE / TRAP / CIRCULATE labels in `circuit-language/data/vocabulary.json` are top-level dominant-behavior identifiers, useful for documentation. Each label corresponds to particular structure in the 7-vector:

| Signal | Likely 7-vector dominance |
|---|---|
| OSCILLATE | CONCENTRATE + DISTRIBUTE alternating in time |
| FOCUS | CONCENTRATE high, others low |
| CHANNEL | POLARIZE high along one axis |
| DISTRIBUTE | DISTRIBUTE high, low concentration |
| POLARIZE | POLARIZE high, axial preference |
| TWIST | POLARIZE + chiral phase relationship |
| LAYER | DISTRIBUTE within layers, CONCENTRATE between |
| CONVERT | TRIANGULATE ↔ CUBIFY mode-switching with f |
| FRUSTRATE | FRUSTRATE high, no stable mixture settling |
| TRAP | CONCENTRATE in symmetric containment |
| CIRCULATE | RADIATE around a ring topology |

(Speculative mapping — needs empirical verification. The NMF decomposition output per-shape vectors should be directly available from the circuit-language project data files.)

## Connection to the cluster-layer (2-shape) work

When two single-shape primitives are coupled, the joint mode is a NEW 7-vector that emerges from how the individual 7-vectors interact through the coupling.

The 2-shape "language" becomes well-defined:

```
shape_A 7-vector ⊕ coupling κ ⊕ shape_B 7-vector → joint 7-vector
```

The cluster-layer FDTD experiments (Test O2, Test H3) can directly measure the joint 7-vector and discover the operator. This was paused in the lattice/circuit project because the empirical data didn't exist; GWC's cluster work IS that data.

## Connection to K-nacci scale mixing

K-nacci recurrence per scale (cell K=2 binary, cluster K=3 tribonacci, region K=5 pentanacci, device K=8 octonacci) tells how states EVOLVE across cycles.

The 7-expression decomposition tells what STATE looks like at any one cycle.

These are orthogonal:
- 7-vector at time t (basis representation of fingerprint at one cycle)
- K-nacci accumulation: 7-vector at t+1 = K-nacci recurrence on the last K cycles' 7-vectors

The compiler emits drive schedules that walk through 7-vector space according to the K-nacci recurrence rule for the active scale.

## Connection to dim_context / Fibonacci bands

The 7-expression basis lives at the cell-layer signal level. dim_context bands ({2,3}, {3,5}, {5,8}, etc.) live at the cavity-eigenvalue-spectrum level. These are different objects:

- 7-vector: how the cavity's response decomposes into archetypes at a given drive
- dim_context: which Fibonacci-pair organizing topology the cavity's eigenvalue spectrum sits in

A cavity in {3,5} band can produce different 7-vectors at different drives. A cavity in {5,8} band has a different ACCESSIBLE 7-vector space than one in {2,3} band — but both decompose into the same 7 expressions.

## What needs to happen next

1. **Pull the actual per-shape 7-vector data from the circuit-language project.** Path: `/websites/prometheusresearch.tech/circuit-language/behaviors/identities/` has the empirical instance counts by identity (e.g., `CON-DIS-FRU`, `DIS-CON-POL`, etc.). Each identity is the rank-ordered list of dominant expressions. This is the data; we need to convert it into 7-vectors per (shape, drive) instance.

2. **Re-cast the GWC primitives' fingerprints in 7-vector form.** Validated primitives (bicone, octahedron, prism_7/11/13, dipyramid_12, 120cell) each get a representative 7-vector. Probably already in the circuit-language data if those shapes appear in the 27,830 instances.

3. **Update the cost model design in the geometric_compiler interface.** ADR 0009 (cost model = dictionary-indexed combinatorial) extends: indexing happens in 7-vector space, not raw spectra. Update `COMPILER_INTERFACE.md`.

4. **For the cluster-layer experiments (Test O2 running, Test H3 planned)**, plan the analysis to extract joint 7-vectors from the coupled-cavity FDTD data. This will produce the operator that maps single-cavity 7-vectors to joint 7-vectors — the 2-shape language.

## Source

- `/websites/prometheusresearch.tech/circuit-language/index.html` — "The Seven Foundational Expressions" section
- `/websites/prometheusresearch.tech/circuit-language/behaviors/index.html` — NMF analysis, 27,830 symbol-instances
- `/websites/prometheusresearch.tech/circuit-language/behaviors/identities/` — empirical identity catalog
- User clarification 2026-05-11
