# Cluster Layer — The Live Open Question

> This is THE differentiator vs Mythic / Lightmatter / Groq / Cerebras. Nothing in cluster layer is validated yet. The next concrete gate is the coupled-mode theory analytical sanity check (pen-and-paper math), not more sim.

## What a cluster IS (in the canonical framing)

A cluster is a group of cells driven cooperatively, sharing walls. Signal cascades from cell to cell via physical-radiation propagation through shared boundaries (Option B). Each cell in the cluster has its own readout. The cluster's aggregate fingerprint has cross-cell structure that no single cell produces.

A cluster is NOT:
- Two separate cavities connected by an aperture. Test O falsified that at −41 dB max coupling (1 part in 13,000). Aperture coupling (Option A) is dead.
- Cells driven independently and software-summed. That's just SIMD parallelism; loses the cross-scale coupling that makes this architecture novel.
- A bigger single cavity. The architectural multi-scale structure is the point.

## What we DO know about cluster coupling

- Aperture coupling at max aperture (28% R) is −41 dB. FALSIFIED for "meta-cavity that resonates as one." (Test O)
- Modes DO bleed through apertures (Jaccard 0.18–0.23) but energy transfer is far too weak.
- The remaining live mechanism is shared-wall radiation cascade between cells in a multi-chamber block.
- HPC-025 (EM cavity chain) and HPC-011 (stacking) approached this question but did not measure a clean coupling threshold.

## What we DON'T know

- Cross-scale coupling strength as a function of scale ratio and shared-wall geometry. UNCHARACTERIZED.
- Whether the cluster fingerprint is dominated by cell-scale modes, cluster-scale modes, or their multiplicative coupling. UNCHARACTERIZED.
- The threshold above which a coupling counts as a "real cluster" (working dimensional ladder) vs "noisy parallelism."
- Which cell primitives compose well into clusters (e.g., 12 bicones in a cuboctahedral arrangement vs 6 octahedra in a hex tiling).

## The gated next step

User committed 2026-05-10 evening: **coupled-mode theory analytical sanity check.** Pen-and-paper math first.

- Derive cross-scale coupling strength as a function of scale ratio and shared-wall aperture geometry.
- Cheapest falsifier for the multi-scale cascading claim.
- If math is encouraging → plan the FDTD geometry-builder extension (current engine only handles single convex polyhedra; multi-chamber shared-wall block is a builder change).
- If math is discouraging → architecture ceiling is single-cell compute (already validated). Pitch becomes "Mythic-class with 10–50× more states per element," not paradigm shift.

## After analytical gate, in order

1. FDTD multi-chamber geometry builder extension.
2. FDTD validation of layer-cascading mixing (drive cell layer + cluster layer with their own drive programs, observe new mixing at cluster boundary).
3. Bench prototype (machined aluminum multi-chamber block, ~$1–3K).

## Why this can't be sketched yet (in 3D)

You can't lay out a 3D cluster arrangement without knowing whether the coupling mechanism works at usable strength. Sketching a 3D arrangement now would be design-for-vapor. The analytical sanity check (DONE 2026-05-11 per `02_cluster_coupled_mode_analysis.md`) tells us whether the 3D architecture has a cluster layer at all. Test O2 (LAUNCHED 2026-05-11) is the experimental verification of the meta-resonance path.

## 2D shared-edge coupling — the alternative cluster mechanism

Surfaced 2026-05-11 per `architecture/01b_cell_layer_dimensional_axis.md`. In 2D primitives, cells share EDGES (1D boundaries), not walls (2D boundaries). Edge gaps are trivially controllable in photolithography. The "engineered window" mechanism that's painful in 3D becomes the DEFAULT in 2D.

This is a different cluster mechanism with its own validation requirement: Test H3 (shared-edge coupling sweep on 2-hex cluster). If H3 succeeds at −10 dB or better, the 2D path provides cluster coupling without any of the 3D gymnastics in `02_cluster_coupled_mode_analysis.md`.

Two cluster paths to consider:
- **3D cluster:** depends on Test O2 (meta-resonance drive at aperture), or fall back to engineered windows / graphite cavity.
- **2D cluster:** depends on Test H3 (shared-edge coupling). If successful, cluster mechanism is trivially manufacturable via photolithography mask parameters.

A successful 2D cluster path doesn't replace the 3D cluster path; it provides an additional architectural option. The Layer 1 cluster could be 2D hex clusters; Layer 2 region could lift into 3D structures driven by those 2D nodes.

## Cell primitives to compose into clusters (deferred, but parking the list)

Once cluster coupling is validated, these are the natural compositions to test:

- 12 bicones in a cuboctahedral arrangement (12-fold concentration per HPC-021/022)
- 6 octahedra in a hex tiling (factor-3 transport)
- N {7}-fold prisms in a ring (rotational element, HPC-039 self-resonance)
- 1 bicone center + 6 octahedral satellites (concentrator + transport)
- 24-cell of bicones (4D dim_context test)

Don't pre-decide. The coupling math will tell us which compositions are physically realizable.
