---
name: non-convex-fdtd-builder
description: "T-16 pre-registration. Non-convex FDTD cavity mask builder using Möller-Trumbore ray-casting (Option A) as primary, with convex-decomposition (Option C) as a stella-specific cross-check. Unblocks stellated_octahedron (master.json ids 257-266) and future folded-geometry compute primitives. Standalone validation first; integration into engine_v2 is a separate, user-approved task."
metadata:
  type: builder_pre_registration
  status: PRE_REGISTERED
  related_task: T-16
  blocks_resolved: engine_gaps.md §1 (ConvexHull cannot represent non-convex polyhedra)
  feeds_into: tpu_resim_engine_v2 (deferred integration)
---

## Scope

Build an FDTD inside/wall mask for an arbitrary triangulated surface mesh, including non-convex polyhedra (stella octangula, future folded shapes). The current `tpu_resim_engine.build_polyhedral_cavity` uses `scipy.spatial.ConvexHull` and silently replaces non-convex inputs with their convex hull (see `data/engine_gaps.md` §1; the 10 stellated_octahedron entries 257-266 currently run as cubes).

Per the [Test Description First] protocol, this doc pre-registers the method choice, validation plan, expected failure modes, and acceptance criteria BEFORE the implementation runs. The findings doc (`tests/lookup_findings/53_non_convex_builder_2026-05-15.md`) reports the actual outcome.

## Method choice + rationale

**Selected: Option A — Möller-Trumbore ray-casting (parity test) as primary, Option C — convex-decomposition (boolean union of two tetrahedra) as a stella-specific cross-check.**

| Option | Pros | Cons | Chosen |
|---|---|---|---|
| A — Möller-Trumbore ray cast / parity | Standard FDTD-geometry technique, robust on closed manifolds, ~50 LOC, vectorizable | Numerical degeneracies at rays grazing vertices/edges (mitigation: jitter the ray direction) | YES (primary) |
| B — Generalized winding number (Jacobson 2013) | More robust to non-manifold surfaces | ~80 LOC, overkill when meshes are closed and manifold | NO |
| C — Convex decomposition + boolean union | Trivial: two convex hulls OR'd together | Only works for hand-decomposable shapes | YES (stella cross-check only) |

**Defensibility (user directive: "follow what the current field uses"):**
- Ray-cast parity (point-in-polyhedron via odd/even crossings of triangulated boundary) is the textbook FDTD method for non-canonical scatterer geometries: **Taflove & Hagness, *Computational Electrodynamics: The Finite-Difference Time-Domain Method*, 3rd ed. (Artech House, 2005), §10.4** ("Modeling of Geometrical Details" / "Mapping Curved Surfaces to the Yee Grid"). Standard practice across COMSOL, MEEP, gprMax, openEMS.
- Ray-triangle intersection uses **Möller & Trumbore, "Fast, Minimum Storage Ray-Triangle Intersection," *Journal of Graphics Tools* 2(1):21-28, 1997** — the canonical low-storage barycentric algorithm used in essentially every modern ray-tracer.
- Convex-decomposition cross-check needs no special citation; it follows from the fact that stella octangula is the union of two interpenetrating regular tetrahedra (Kepler, *Harmonices Mundi*, 1619; standard polyhedral geometry).

Both A and C produce the same mask up to single-cell boundary discretization on a well-formed stella; agreement is the validation gate.

## Parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Builder date | 2026-05-15 | this session |
| Primary algorithm | Möller-Trumbore ray-triangle intersection + parity | Möller & Trumbore 1997 |
| Cross-check algorithm | Convex decomposition (two tetrahedra), union of `build_polyhedral_cavity` masks | this work |
| Engine target | Standalone (NOT engine_v2 integration yet) | user constraint |
| Implementation path | `scripts/non_convex_cavity_builder.py` | this work |
| Ray direction | +x to +∞ | convention; jitter on degenerate hits |
| Grid for validation | 64³ cells | this work |
| Stella vertices (canonical) | 8 outer cube corners + 6 inner octahedral midpoints (14 total) | standard construction; see "Method — definitions" below |
| Stella triangulation | 24 outer "spike" triangles (3 per octahedral midpoint × 8, simplified to 24-tri convex-faces-of-each-tetrahedron view) | derived in implementation |
| Validation extension | ext = 1.00 (master.json id 260) | engine_gaps.md §1 |

## Method — definitions

**Möller-Trumbore ray-triangle intersection.** Given ray origin O, direction D, triangle (V0, V1, V2), the parameters (t, u, v) solve `O + t·D = V0 + u·(V1−V0) + v·(V2−V0)`. Hit condition: `t > 0`, `u ≥ 0`, `v ≥ 0`, `u + v ≤ 1`. Uses two edge vectors and a single cross product; no precomputed plane equation needed. Numerical degeneracy when D parallel to triangle plane (|det| < ε) — caller jitters D.

**Parity rule (Jordan curve theorem, 3D form).** For a closed, orientable triangulated surface S enclosing a region V and a point P not on S: a generic ray from P crosses S an odd number of times iff P ∈ V. Standard FDTD geometry-setup technique (Taflove & Hagness 2005 §10.4).

**Stella octangula — canonical 14-vertex construction.** Stella octangula is the compound of two regular tetrahedra inscribed in a cube. Outer 8 vertices = cube corners; inner 6 vertices = face centers of the cube (= vertices of the dual octahedron). Each tetrahedron has 4 outer corners; the 4 triangular faces of each tetrahedron meet the other at the 6 octahedral midpoints, producing 8 outer "spike" triangles per tetrahedron — 16 unsubdivided outer faces total, or 24 subdivided spike-triangles depending on parameterization. For the FDTD mask we use the 8 triangular faces of each tetrahedron (16 total triangles, parity-equivalent to the visible surface).

**Cavity mask conventions** (match v1 `build_polyhedral_cavity`):
- `inside_inner` — boolean (Nx, Ny, Nz), True where Yee cell is inside the inner cavity (radius_cells)
- `wall_mask` — boolean, True where Yee cell is in the wall layer (between radius_cells and radius_cells + wall_cells)
- `sim.set_conductor(wall_mask)` — applied identically to v1
- Return: `(inside_inner, wall_mask, int(inside_inner.sum()))` — identical signature to v1

## Pre-registered validation tests

**V1 — Convex sanity check.** Run the new builder on a tetrahedron (4 verts, 4 faces). Compare inside-mask cell count against `build_polyhedral_cavity` (v1, ConvexHull). Pass: cell counts agree within ±1% (small disagreement allowed due to ray-cast boundary discretization vs half-space-intersection boundary discretization).

**V2 — Stella vs convex hull.** Build stella octangula at ext=1.00, radius_cells=20, in a 64³ grid. Compare:
- `cells_nonconvex` — cell count from new builder
- `cells_convex_hull` — cell count from v1 builder fed the same 14 vertices (will collapse to convex hull = cuboctahedron-ish hull of cube + octahedron midpoints)
- Pass: `cells_nonconvex < cells_convex_hull` (non-convex stella has spike-shaped cavities, less filled volume than the convex hull).

**V3 — Ray-cast vs convex-decomposition cross-check.** Build stella via Option A (ray-cast) and Option C (boolean union of two tetrahedra built with v1 `build_polyhedral_cavity`). Pass: masks agree on ≥99% of grid cells (1% boundary slack for discretization differences at the inter-tetrahedron intersection seams).

**V4 — Audit geometry rendering.** Save the resulting stella inside-mask to `analyses/non_convex_validation/stella_audit.npy`. Eyeball check (mid-plane slice z=Nz/2 printed as ASCII grid in the findings doc): 8 visible "spike" arms, NOT a square outline.

**V5 — Bounding box check.** Stella ext=1.00 inscribes in a cube of side 2 (in normalized verts coords). Mask bounding-box dimensions should match cube_bbox to ±2 cells (the wall_cells thickness).

## Pre-registered failure modes

**F1 — Ray-vertex / ray-edge grazing degeneracy.** A ray passing through a vertex hits multiple triangles; a ray passing along an edge hits two triangles. Standard mitigation: jitter the ray direction by a tiny random vector when |det| < 1e-9 in the Möller-Trumbore computation. Implementation: per-cell retry with jitter; record # of jitter retries; if any cell exhausts retries, flag in findings.

**F2 — Surface-coincident cells.** Cells whose center lies exactly on a triangle plane are ambiguous. Mitigation: include hits at t < ε as "outside" (one-sided convention, consistent with the v1 builder's `sd <= face_dist_inner` half-space convention).

**F3 — Open / non-manifold mesh.** If the input mesh has holes, parity is undefined. Mitigation: validate input by Euler-characteristic check (V − E + F = 2 for closed surface of genus 0). Stella octangula is genus 0; we expect 2 = V−E+F. Out of scope for T-16: handling non-manifold inputs (would require Option B winding number).

**F4 — Numerical sign disagreement between A and C on intersection seam.** At the inter-tetrahedron intersection cells (where one tetrahedron's wall passes through the other's interior), ray-cast and boolean-union may disagree by ≤ 1 cell in places. Acceptance criterion (V3) allows 1% disagreement.

## Acceptance criteria (binary)

| Check | Required | Source |
|---|---|---|
| V1 — convex sanity | Cell counts agree within ±1% | this doc |
| V2 — stella vs hull | `cells_nonconvex < cells_convex_hull` strictly | this doc |
| V3 — cross-check | A and C agree on ≥99% of cells | this doc |
| V4 — visual | 8-arm spike pattern in mid-plane slice | this doc |
| V5 — bounding box | matches cube bbox ±wall_cells | this doc |

All five must pass for T-16 to land as a builder. **Integration into `tpu_resim_engine_v2.py` is NOT part of T-16** and requires user approval as a separate task; the user directive is: "do NOT modify the engine directly yet — write as standalone for local validation first."

## Output artifacts

| Artifact | Path |
|---|---|
| Builder code | `scripts/non_convex_cavity_builder.py` |
| Stella audit mask | `data/analyses/non_convex_validation/stella_audit.npy` |
| Findings doc | `tests/lookup_findings/53_non_convex_builder_2026-05-15.md` |
| This pre-registration | `physics/non_convex_fdtd_builder.md` |

## Sources

1. **Taflove, A. & Hagness, S. C.**, *Computational Electrodynamics: The Finite-Difference Time-Domain Method*, 3rd edition (Artech House, 2005), §10.4 — Modeling of Geometrical Details / mapping arbitrary surface meshes onto the Yee grid via inside/outside ray-cast parity tests. **The FDTD reference for non-canonical geometries.**
2. **Möller, T. & Trumbore, B.**, "Fast, Minimum Storage Ray-Triangle Intersection," *Journal of Graphics Tools* 2(1):21-28, 1997 — canonical barycentric ray-triangle intersection used as the per-triangle inner loop of the parity test.
3. **Jacobson, A., Kavan, L. & Sorkine-Hornung, O.**, "Robust Inside-Outside Segmentation using Generalized Winding Numbers," *ACM Transactions on Graphics (SIGGRAPH)* 32(4), 2013 — alternative for non-manifold meshes; cited for completeness but not used in T-16 since the stella surface is closed and manifold.
4. **Kepler, J.**, *Harmonices Mundi*, 1619 — first description of the stella octangula as the compound of two interpenetrating regular tetrahedra. Standard polyhedral geometry; no further citation needed for the convex-decomposition cross-check.

## Cross-references

- `data/engine_gaps.md` §1 — the gap being closed
- `data_archive/hetzner_scripts/tpu_resim_engine.py:98` — `build_polyhedral_cavity` (v1, convex-only; this work's reference behavior for tetrahedron sanity check)
- Memory `[[feedback_findings_documentation_protocol]]` — findings doc protocol followed in the post-validation report
- Memory `[[project_dimensional_geometry_overlay.md]]` — stella octangula = compound of two interpenetrating tetrahedra; same construction logic as the dimensional-archetype mapping

## Not in scope (deferred)

- Integration into `tpu_resim_engine_v2.py` (user-gated next task)
- Re-simulation of master.json ids 257-266 (queued after integration)
- Handling of open/non-manifold meshes (would require Option B winding number)
- Performance optimization beyond what's needed for validation (current target: stella in 64³ runs in seconds, not minutes)
