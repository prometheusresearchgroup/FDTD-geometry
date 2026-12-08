# Candidate Primitives — Awaiting Rank Test

Shapes from the 619-shape fingerprint dictionary that have not yet been put through Test K2 (vertex spectrum independence under F-2 coherent drive). They live here until rank-tested.

## Test T wider vocabulary — COMPLETE 2026-05-11

All 6 candidates promoted (see `validated.md` and `marginal.md`):
- prism_7fold, prism_11fold, prism_13fold, dipyramid_12fold, 120cell → validated
- antiprism_8fold → marginal (rank 2)

**Pattern observed:** {N}-fold primitives in the frustration overtone set {5,7,9,11,13} and Fibonacci set {2,3,5,8,13} achieved full rank; {8}-fold (outside both sets) was degenerate. One data point but tracks the dimensional framework's prediction.

## 2D primitives (new axis, pending Test H1) — surfaced 2026-05-11

Per `architecture/01b_cell_layer_dimensional_axis.md`, 2D primitives are a fabrication-distinct primitive class native to the {2,3} band. None have been rank-tested under F-2. Initial candidate list:

| Shape | Dim | Expected band | Expected rank | Fabrication | Test |
|---|---|---|---|---|---|
| hex (single) | 2D | {2,3} | 3-6? | photolithography | H1 |
| 7-hex cluster (Level 1 node) | 2D | {2,3} → {3,5} (cluster bands) | unknown | photolithography | H2 |
| triangle (single, 3-vertex) | 2D | {2,3} early | 2-3? | photolithography | H1-variant |
| square (single, 4-vertex) | 2D | {2,3} boundary | 2-4? | photolithography | H1-variant |
| pentagonal disk (5-vertex) | 2D | {3,5} 2D-projected | 3-5? | photolithography | H1-variant |

All 2D primitives need:
- Puck-topology K2 rank test (conductive walls + ground + dielectric cap to recover Q)
- Cosine similarity to 3D primitive fingerprints to verify they're additive, not slices

Test H1 covers the single-hex case as the priority entry. H1-variants extend if H1 succeeds.

## High-priority 3D candidates (existing list)

Shapes called out in research memories as worth promoting:

- **Cuboctahedron / Icosahedron (CN=12)** — HPC-021/022 showed 5.3× energy concentration at resonance. Natural {3,5} band reader. Now in B1 test queue.
- **C60 (truncated icosahedron / fullerene)** — `project_fullerene_battery_breakthrough.md`: 6e at 0.45V steps, {5}-fold suppresses tunneling 10⁹×. May be a memory primitive at higher band. In B1.
- **24-cell (4D-projected)** — natural {5,8} band reader. Matter/antimatter triality means it offers branched paths a 3D primitive can't. In B1.
- **Stellated octahedron** — appears in rotational sweeps; geometry mixes octahedral and tetrahedral character. In B1.
- **HC lattice unit cell** — confirmed {2,3} transport mode with 6:4:3 harmonic drive. Native 2D primitive — overlap with H1.

## Promotion procedure

Same as `validated.md`:

1. Confirm shape exists in `research_data_raw/cipher_v12/master.json`.
2. Run F-2 protocol (3-source-point coherent drive, 128³, R_cells=29). For 2D primitives, use quasi-2D puck geometry (thin Z dimension + conductive top/bottom planes).
3. SVD on the readout matrix.
4. Rank ≥ N/2 + SVs ≥ 5% of max → `validated.md`. Rank < N/2 → `falsified.md`. Mixed or single-channel useful → `marginal.md`.

## Why this list matters

Most of the 619 shapes are NOT primitives. They are dictionary entries — fingerprints the compiler can index against. A primitive is specifically a shape that's usable as a cell-layer compute element with a known effective vertex count and rank profile. Today the validated list is short (7 3D primitives + 1 4D-projected). Expanding it via H1 (2D) + B1 (more 3D) is a clean, high-throughput task that doesn't require new physics — just running K2 on the candidate set.

## High-priority candidates from the 619-shape library

Shapes called out in research memories as worth promoting:

- **Cuboctahedron / Icosahedron (CN=12)** — HPC-021/022 showed 5.3× energy concentration at resonance. Natural {3,5} band reader. Likely a concentrator/memory element in the three-role architecture.
- **C60 (truncated icosahedron / fullerene)** — `project_fullerene_battery_breakthrough.md`: 6e at 0.45V steps, {5}-fold suppresses tunneling 10⁹×. May be a memory primitive at higher band.
- **24-cell (4D-projected)** — natural {5,8} band reader. Matter/antimatter triality means it offers branched paths a 3D primitive can't.
- **Stellated octahedron** — appears in rotational sweeps; geometry mixes octahedral and tetrahedral character. Untested.
- **HC lattice unit cell** — confirmed {2,3} transport mode with 6:4:3 harmonic drive. Native 2D primitive.

## Promotion procedure

Same as `validated.md`:

1. Confirm shape exists in `research_data_raw/cipher_v12/master.json`.
2. Run F-2 protocol (3-source-point coherent drive, 128³, R_cells=29).
3. SVD on the readout matrix.
4. Rank ≥ N/2 + SVs ≥ 5% of max → `validated.md`. Rank < N/2 → `falsified.md`. Mixed or single-channel useful → `marginal.md`.

## Why this list matters

Most of the 619 shapes are NOT primitives. They are dictionary entries — fingerprints the compiler can index against. A primitive is specifically a shape that's usable as a cell-layer compute element with a known effective vertex count and rank profile. Today the validated list is short (bicone + octahedron). Expanding it is a clean, high-throughput task that doesn't require new physics — just running K2 on the candidate set.
