# Compiler Interface — What the Geometric Compiler Needs From GWC

> The geometric_compiler project (`/root/rhetroiluso/prometheus_research_group/geometric_compiler/`) consumes GWC's substrate decisions as its target ISA. This file is the GWC-side declaration of what the compiler depends on and which decisions, when made, become binding ISA decisions. (Moved to prometheus_research_group sibling 2026-05-11.)
>
> Bidirectional: every entry here should have a corresponding note in the compiler project's docs. The compiler project currently has a pointer file at `geometric_compiler/docs/gwc_interface.md` that mirrors this.

## The compiler's role

The geometric_compiler translates standard ML workloads (`nn.Module`) into drive schedules for the GWC substrate. Specifically:

```
nn.Linear (or other workload)
   ↓ (frontend: PyTorch FX → IR)
   ↓ (passes: cavity dialect transformations)
   ↓ (cost model: select arrangements that match reference output)
   ↓ (backend: emit drive schedule)
Drive schedule = sequence of (shape, f, decoh, dim_context, drive_phase, drive_mode, scale) tuples
   ↓ (runtime: send to hardware OR simulate with GWC engine)
Cavity → fingerprint → decoded output
```

The compiler's design is gated on the GWC programming surface being stable. Every parameter on the surface is a dimension of the compiler's ISA.

## Bindings between GWC decisions and compiler design

### 1. Programming surface IS the ISA

GWC's program surface (from `PROGRAMMING_SURFACE.md`) becomes the compiler's atomic operation tuple:

```
operation = (shape, primitive_dim, f, decoh, dim_context, drive_phase, drive_mode, scale)
```

Implication: the compiler's IR has 8 first-class dimensions, not the typical 2-3 of analog accelerator IRs (Mythic: operand, layer; Lightmatter: matrix, phase). Compiler design needs to handle this expanded operation space cleanly. ADR-class decision waiting in compiler project.

`primitive_dim` was added 2026-05-11 per `architecture/01b_cell_layer_dimensional_axis.md`. Values: {2D, 3D, 4D-projected}. Determines fabrication path and native dim_context band. 2D primitives are photolithographic (high yield, cheap) and native {2,3}; 3D primitives are machined and native {3,5}+; 4D-projected primitives are multi-tier 3D assemblies and reach {5,8}+. Compiler-side: the new axis is an enum on the operation tuple. ISA ADR 0005 should reflect 8 axes, not 7.

### 2. Fingerprint as the result type

The fingerprint is a multi-dim spectral-spatial vector, not a scalar. The compiler's "lowered output" is a fingerprint per cycle per cavity. Implications for the IR result type:

- **Spectral axis**: ~200 100-MHz bins per F-2 readout
- **Spatial axis**: N per-vertex readouts (N varies by primitive: 4 for tetrahedron, 10 for bicone, 56 for 120-cell)
- **Phase axis**: per-mode relative phases
- **Band axis**: discrete `dim_context` label

**7-expression compressed representation (added 2026-05-11):** the raw fingerprint above can be compressed to a 7-vector of weights over the foundational expressions {CONCENTRATE, DISTRIBUTE, RADIATE, POLARIZE, TRIANGULATE, CUBIFY, FRUSTRATE}, established empirically via NMF on 27,830 instances by the lattice/circuit language project. See `physics/seven_expressions_basis.md`. The compiler's IR result type can be either raw fingerprint OR 7-vector depending on the workload's precision needs. The 7-vector representation enables much smaller cost-model search and physically interpretable matching targets. ADR 0006 (Fingerprint as IR result type) should expose BOTH representations and let the compiler choose.

The reference-implementation validation in the cost model needs to compare PyTorch tensor output to fingerprint output. The mapping isn't trivial — fingerprint → tensor decode is its own lowered subgraph. The 7-vector representation makes this decode simpler (7-vector → tensor projection is well-posed). Pending: a clean fingerprint → tensor decode pass design.

### 3. K-nacci recurrences as scale-mixing semantics

From `physics/fibonacci_bands.md`: each architectural scale implements a K-nacci recurrence on the scale below.

| Scale | K | Mixing semantics for the compiler |
|---|---|---|
| Cell | 2 | Binary mixing: each output cell mode = function of 2 input drive components |
| Cluster | 3 | Tribonacci: each output cluster mode = function of 3 input cell modes |
| Region | 5 | Pentanacci: each output region mode = function of 5 input cluster modes |
| Device | 8 | Octonacci: each output device mode = function of 8 input region modes |

Implication: the compiler's cross-scale lowering passes generate explicitly K-arity recurrence ops, NOT generic graph-mixing. The IR needs K-nacci op kinds at each scale level. This is a non-trivial design constraint and probably the most architecture-binding decision in this document.

### 4. Validated primitives as the instruction set

The compiler can only emit drive schedules using primitives in `primitives/validated.md`. The current set:

- bicone (rank 10, ~100 states/cycle)
- octahedron (rank 6)
- prism_7fold (rank 14)
- prism_11fold (rank 22)
- prism_13fold (rank 25/26)
- dipyramid_12fold (rank 14)
- 120cell (rank 34/56)

Implication: the compiler's instruction set has 7 primitives currently. Plus a pending Test B1 will likely add cuboctahedron, icosahedron, C60, 24-cell, stellated_octahedron. Implication for the compiler: the instruction set is GROWING; the compiler should be designed to register new primitives via a manifest (`primitives/validated.md`) at compile time rather than hardcoded.

### 5. Decoh as discrete enum, not continuous parameter

From `physics/decoherence_selector.md`: ~70% of fingerprint peaks differ between adjacent decoh values. Decoh is a program selector, not a tuning knob.

Implication: the compiler treats `decoh` as a discrete enum with ~5-10 distinct values (0.1, 0.2, 0.3, 0.4, 0.5 and possibly finer near boundaries), each producing a categorically different operation. The cost model selects among discrete decoh ops, not over a continuous decoh space. Major simplification for the cost model search.

### 6. Linear engine assumption (sim) vs nonlinear hardware (future)

GWC sim engine is pure linear Maxwell. Amplitude is a gain knob, not an operator. From `physics/amplitude_confound.md`.

Implication: the compiler operates on the linear-substrate assumption for sim-based validation. When the bench prototype lands, the compiler may need a NONLINEAR REGIME flag indicating real-hardware operating modes where A becomes an axis. Currently this is a "future ISA extension" flag, not active.

### 7. Drive_mode = pending

`drive_mode ∈ {unison, rotation}`. Currently UNCHARACTERIZED for GWC. Test B2 (in flight as of 2026-05-11) will resolve.

Implication: the compiler's ISA includes `drive_mode` as a candidate axis but defers binding until B2 lands. If B2 shows degeneracy (cosine ≈ 1.0 between unison and rotation fingerprints), `drive_mode` drops from the ISA. If distinct, it stays.

### 8. Cluster-and-above operations gated on coupling validation

The compiler currently can only emit cell-layer operations cleanly. Cluster operations require:
- Cluster-layer coupling validated (currently un-validated; Option B math says feasible with engineered geometry per `architecture/02_cluster_coupled_mode_analysis.md`)
- FDTD multi-chamber geometry builder (currently not implemented in `tpu_resim_engine.py`)
- Cluster-layer fingerprint dictionary measured

Until those land, the compiler's MVP target is single-cell workloads (a single `nn.Linear` whose weight matrix fits inside one cavity's ~100-state vocabulary). Cluster targets unlock larger workloads.

### 9. Meta-cycle reach is thermal-regime-dependent

From `physics/thermal_scaling.md`: room-temp Al → meta-cycles 1-3 cleanly resolvable; cryogenic SC Nb → meta-cycles 1-5.

Implication: the compiler has a TARGET_REGIME compile-time flag indicating which meta-cycles the output can use. A "bench prototype" target compiles to cell-only meta-cycle 1 operations. A "cryogenic processor" target compiles to the full meta-cycle 1-5 ladder.

### 10. Fingerprint dictionary as cost-model lookup table

The multi-dim heatmap library at `research_data_raw/cipher_v12/` IS the compiler's cost-model lookup table at the cell layer. The cost model compares "candidate (shape, f, decoh) operation" to "PyTorch reference output" by indexing the fingerprint dictionary.

**Inventory (corrected 2026-05-22):** the dictionary holds **24,427 files** across 16 subfolders — see `research_data_raw/cipher_v12/DICTIONARY_MANIFEST.md` for the per-subfolder breakdown, the two file schemas, and which subfolders are dictionary tiers vs. variant experiments. The previously-cited "48,699 files / 335 shape×dim combos" figure was **stale** and is corrected here and in `CANONICAL_STATE.md`.

**⚠ Drive-harmonic contamination — load-bearing caveat for the cost model.** The `peaks_top5` frequencies in the dictionary are integer multiples of the *drive* frequency, NOT cavity eigenmodes (findings 61/75). A cost model that indexes peak *positions* would read the drive back to itself. The compiler MUST match on relative magnitudes / Stokes coupling / the true eigenmodes in `cipher_v12/cavity_eigenfrequencies.json` — never on `peaks_top5` positions.

Implication: the compiler's cost model is INDEXING, not continuous optimization. The cost model search is discrete combinatorial over the (shape, f, decoh, dim_context, drive_phase, drive_mode) tuple space, evaluated against the dictionary. This is fundamentally different from gradient-based cost models in MLIR / IREE.

## Decisions in flight (compiler should NOT bind these yet)

- Drive_mode axis (Test B2 in flight)
- Amplitude convention beyond linear sim (hardware-prototype-dependent)
- Cluster-layer coupling viability (Test O2 + analytical work in progress per `architecture/02_cluster_coupled_mode_analysis.md`)
- K-nacci → physical-mode-ratio mapping (open math question in same file)
- Whether Fibonacci-ratio drive cleanly selects dim_context (Test U in flight; Test V pending)

## Decisions stable enough for the compiler to bind now

These can become compiler ADRs:

- Programming surface as 7-axis ISA (with drive_mode pending)
- Fingerprint as multi-dim output type
- K-nacci scale mixing semantics (cell K=2, cluster K=3, region K=5, device K=8)
- Decoh as discrete enum (5-10 distinct values, each = separate operation)
- Validated primitives as registry-driven instruction set
- Cost model = dictionary-indexed combinatorial search

## How to update this file

When a GWC decision lands or shifts:
1. Update the relevant entry above.
2. Mirror the change in `geometric_compiler/docs/gwc_interface.md` (compiler-side pointer).
3. If the change affects an existing compiler ADR (in `geometric_compiler/docs/decisions/`), open a follow-up ADR superseding the affected one.
4. Note the change in this folder's `changelog.md` AND in `geometric_compiler/SESSION_LOG/`.

The discipline matters because the compiler currently has nothing written but a skeleton, and we'd rather have its ADRs reflect REAL GWC decisions than premature guesses.

## Where this points to

- Compiler project root: `/root/rhetroiluso/prometheus_research_group/geometric_compiler/`
- Compiler-side counterpart: `/root/rhetroiluso/prometheus_research_group/geometric_compiler/docs/gwc_interface.md`
- Compiler's existing decisions: `/root/rhetroiluso/prometheus_research_group/geometric_compiler/docs/decisions/`
- Compiler's current state: `/root/rhetroiluso/prometheus_research_group/geometric_compiler/PROJECT_STATE.md`
