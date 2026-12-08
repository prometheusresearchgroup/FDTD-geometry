# Cell-Layer Dimensional Axis — 2D / 3D / 4D-Projected Primitives

> Surfaced 2026-05-11. Primitives at the cell layer are not all the same dimensionality. 2D primitives (flat hex / hexagonal tiles), 3D primitives (bicone, octahedron, etc.), and 4D-projected primitives (120-cell) each access a different dim_context band natively, and each has a different fabrication path. This axis was implicit in earlier work; making it explicit unlocks substantial architectural simplification.

## The axis

Each cell-layer primitive has an intrinsic geometric dimensionality, distinct from the architectural scale axis (cell / cluster / region / device) and the dim_context band axis (which Fibonacci-pair the cavity reads in).

| Primitive dim | Native dim_context band | Example shapes | Fabrication |
|---|---|---|---|
| **2D (planar)** | {2,3} (meta-cycle 1, early) | hex, triangle, square, pentagonal disk | photolithography on substrate |
| **3D (volumetric)** | {3,5} or boundary | bicone, octahedron, dipyramid_12fold, icosahedron, cuboctahedron | machining, laser sintering, additive manufacturing |
| **4D-projected** | {5,8} (meta-cycle 2 onset) | 120-cell, 600-cell projection, 24-cell projection | multi-step 3D assembly |

The compiler picks (primitive_dim, shape) per operation. dim_context is biased by primitive_dim — a 2D hex naturally reads in {2,3}, a 3D bicone in {3,5}/{5,8}, a 4D-projected 120-cell at {5,8} and above.

## Why this matters

### 1. The biology parallel (validation reference)

Cortical compute uses exactly this architecture: cortical columns are hexagonally-tiled 2D sheets folded into 3D structure. The cortex's 2D sheet (~2.5 mm thick) covers the entire brain surface; functional units are vertically-stacked columns of ~100 μm diameter; horizontal connections form a hex lattice in the plane. This is the only natural example of substrate-level compute, and it independently arrived at "flat 2D layer with 3D composition above."

Not a metaphor. The architecture nature converged on for biological compute is 2D-tiled at the cell layer with 3D composition above. GWC adopting that structure is convergent design with biology — a strong external validation.

### 2. Manufacturing wins are large

A 2D hex sheet at microwave wavelength scales is photolithographic. Standard PCB-class fabrication can produce 10⁶ hex cells in one wafer run. The 3D bicone path requires individual machining or printing — orders of magnitude slower and more expensive.

Specifically:
- **2D hex substrate (sub-mm hex pitch on dielectric):** ~$500-2K per 6" wafer, ~10⁵-10⁶ cells per wafer
- **3D machined Al bicone (~5 cm scale):** ~$50-200 per cavity, ~1 cavity per machining session

This is a 10⁵-10⁶× manufacturing-density advantage at the cell layer for 2D. Even if 2D cells have lower individual capacity (smaller fingerprint dictionary per cell), the per-substrate compute capacity could exceed the 3D path by orders of magnitude.

### 3. Shared-edge coupling solves the 3D cluster problem

The coupled-mode analysis in `architecture/02_cluster_coupled_mode_analysis.md` showed that 3D shared-wall coupling requires either photolithographic windows in Al walls, alternative conductors (graphite), or drive at meta-resonance. None is trivial.

In 2D, cells share EDGES (1D boundaries), not walls (2D boundaries). Edge gaps are trivially controllable in photolithography: the etch mask defines them directly. Want strong coupling? Smaller gap. Want weak coupling? Larger gap. The "engineered window" mechanism from the 3D analysis becomes the DEFAULT in 2D.

This is the largest architectural simplification this axis offers. The cluster-layer gate (currently THE bottleneck per `02_cluster_layer.md`) drops from "needs new fabrication" to "set the mask parameters" in 2D.

### 4. Native band coverage at the cell layer

Adding 2D primitives gives the cell layer NATIVE {2,3}-band coverage. Previously the cell layer's validated primitives (bicone, octahedron, etc.) were all 3D and operated in {3,5} territory or near boundaries. A pure 2D hex primitive reads in {2,3} cleanly — completing the cell layer's band span at the bottom of the dim_context ladder.

The compiler now has cell-layer primitives spanning all of meta-cycle 1 (2D primitives) and the bottom of meta-cycle 2 (3D primitives at {3,5}-{5,8} boundary). 4D-projected primitives reach further into meta-cycle 2.

### 5. K-nacci ladder maps onto dim+scale jointly

Each architectural transition adds BOTH a K-nacci rung AND a dimensional rung. The natural staging:

| Layer | Primitive dim | Scale K | Meta-cycle | Fabrication path |
|---|---|---|---|---|
| Cell | 2D (hex) | K=2 | 1 ({2,3}) | photolithography |
| Layer 1 node (cluster) | 2D (hex cluster) | K=3 | 2 (early) | same wafer, larger pattern |
| Layer 2 (region) | 3D structures | K=5 | 3 | machined / printed cap above wafer |
| Layer 3 (device) | 4D-projected | K=8 | 4 | multi-tier 3D assembly |

Each layer transition both rises one K-nacci rung AND adds one dimension to the primitive. This is tightly coupled in a way the architecture didn't enforce before. Now it does.

## Honest concerns

### Q-factor in 2D is typically lower than 3D

Open-edge / planar resonators have higher radiative losses. Rough estimate: 2D microstrip resonator Q at room temp ~10² to 10³, vs 3D Al cavity ~10⁴. This compresses the resolvability ceiling 10-100× per `physics/resolvability_ceiling.md`.

**Mitigation:** use a CLOSED 2D resonator (puck topology). Conductive walls on all 6 hex sides + ground plane below + dielectric cap above. Mode is confined like a 3D cavity but the structure is fabricated 2D-style. Q recovers to ~10⁴ range. Standard microwave engineering technique (used in passive component design).

If puck topology works, the 2D primitive retains its fabrication advantages and recovers most of 3D's Q.

### No K2 rank data yet on 2D primitives

The current `primitives/validated.md` is entirely 3D. We don't know the effective rank of a single hex cavity under F-2 coherent drive. Could be up to N=6 (one channel per hex vertex), could be lower if symmetry breaks degenerate modes. Needs Test H1 (see `tests/pending.md`).

### "Additional compute mechanism" needs verification

The claim that 2D adds an axis the 3D primitives don't cover requires showing that 2D fingerprints are distinguishable from 3D fingerprints (not just rank-deficient slices). Test H1 + cosine similarity vs the existing 3D primitive fingerprint set tells us. If cosine < 0.5 across 3D primitives, 2D is genuinely additive. If cosine > 0.9 to some 3D primitive, 2D may be a slice.

## What this changes in existing files

| File | Change required |
|---|---|
| `PROGRAMMING_SURFACE.md` | Add `primitive_dim` as an explicit axis (discrete: 2D / 3D / 4D-projected) |
| `COMPILER_INTERFACE.md` | Note `primitive_dim` as new ISA axis; binding pending Test H1 |
| `primitives/validated.md` | Tag each primitive with its dim (current 7 all 3D except 120cell = 4D-projected) |
| `primitives/candidates.md` | Add 2D primitives (single hex, hex cluster, triangular, square, pentagonal) |
| `tests/pending.md` | Add H1 (single hex K2), H2 (7-hex cluster K2), H3 (shared-edge coupling) |
| `RELATED_RESEARCH.md` | Add biology parallel as cross-research entry (lattice/circuit project intersects directly) |
| `architecture/02_cluster_layer.md` | Note that 2D shared-edge coupling is the simpler cluster mechanism |

These are mechanical updates; will land alongside this file in the same session.

## Tests this triggers (Test H series, hex-foundation tests)

### Test H1 — Single hex K2 rank
- 2D hex cavity (conductive walls + ground plane + dielectric cap = puck topology)
- F-2 protocol: 3-source coherent drive
- Build [N=6 × spectrum_bins] readout matrix; SVD; report effective rank
- Hypothesis: rank ≥ 3 (a usable 2D primitive). Falsifier: rank ≤ 2 (degenerate).
- Cost: ~10-30 min FDTD on a 2D engine extension (current engine is 3D; might run a 3D engine with very thin Z dimension).

### Test H2 — 7-hex cluster K2
- 1 center hex + 6 nearest neighbors sharing edges (the Level 1 node geometry)
- Same F-2 protocol
- N=7 cavities, ~6×7 = 42 readout points
- Hypothesis: cluster-level fingerprint has cross-cell structure (rank > sum of individual cell ranks)
- Validates the cluster-from-cells path before any 3D cluster work

### Test H3 — Shared-edge coupling sweep
- Two adjacent hex cavities sharing an edge of variable gap (0 → 30% of edge length)
- Drive cavity 1, measure both cavities' response
- Hypothesis: coupling at meta-resonance ≥ −10 dB at small gaps; clear meta-resonance peak
- Cheaper than Test O2's 3D septum-aperture; if it works, validates the cluster mechanism for the 2D path

All three tests share the same FDTD machinery; main lift is the 2D / quasi-2D geometry builder.

## Where this lands in the architecture

This adds a parallel-path option to the existing 3D-primitive bench prototype. We can pursue:

- **3D-only path:** machined Al bicones at cell, multi-chamber 3D clusters above (Test O2 dependent).
- **2D-cell, 3D-composition path:** photolithographic hex cells at Layer 1, 3D structures lifted from Layer 1 nodes for Layer 2+ (Test H series dependent).
- **Hybrid:** 2D cell layer + 3D cluster lifting (combines manufacturing advantages of 2D with mode-density advantages of 3D).

The 2D path has manufacturing leverage; the 3D path has higher per-cell Q. Hybrid is probably the right answer: 2D for the cell layer (high cell count, cheap fabrication, native {2,3} band) + 3D for the cluster lifting (higher Q, richer mode structure, native {3,5}+ bands).

The compiler stays unchanged in interface; it just gets additional `primitive_dim` values to pick from. ISA enlarges, doesn't reshape.

## Source

Surfaced 2026-05-11 in dialog: "we can also look to create hexagonal structures through combination, but those structures are level 1 nodes (not unlike what we see in brain scans). Then layer two takes advantage of what we ultimately establish as layer 2 geometry, and so on. So the individual cells themselves can stay flat using 2d geometry as an additional compute mechanism."

The user's framing: 2D as additional compute mechanism, not a downgrade. The architectural reading: primitive_dim is an axis that interacts with scale and band but is independent of both.
