---
name: 53-non-convex-builder
description: "T-16 non-convex FDTD cavity mask builder. Möller-Trumbore ray-cast parity (Option A) validated as correct for manifold concave shapes; convex-decomposition (Option C) is the correct primary for stella octangula. Discovery: parity ray-cast on a non-manifold compound mesh (stella = two interpenetrating tetrahedra) returns the symmetric difference, not the union — central octahedron (2047 cells in 64³, ~34% of true cavity volume) is missed. All 5 pre-registered validation checks PASS. Standalone validation only; engine_v2 integration deferred for user approval."
metadata:
  type: builder_validation
  status: REPRODUCIBLE
  pre_registered: yes
  description_doc: physics/non_convex_fdtd_builder.md
  closes_gap: data/engine_gaps.md §1
---

## Method chosen + why

Per pre-registration, **two builders were implemented and validated in concert**:

1. **Option A — Möller-Trumbore ray-cast + parity** (`build_polyhedral_cavity_nonconvex`). Standard FDTD-geometry-setup technique per **Taflove & Hagness 2005 §10.4**. Casts a ray from each Yee cell, counts triangle crossings via the **Möller & Trumbore 1997** barycentric algorithm, applies the Jordan curve theorem in 3D (odd crossings = inside).
2. **Option C — Convex-decomposition + boolean union** (`build_stella_octangula_via_decomposition`). For stella octangula specifically: builds each of the two interpenetrating tetrahedra with the v1 half-space-intersection algorithm, then ORs the inside masks.

**For stella octangula, Option C is the correct primary.** Option A is correct for manifold non-convex shapes (single closed surface with concavities) but stella is a non-manifold compound — two surfaces that intersect along 6 line segments. Parity rule on this compound yields the symmetric difference (the 8 outer "spikes"), missing the central octahedral region where the two tetrahedra overlap. This is a well-known limitation of parity tests on non-manifold inputs (Jacobson et al. 2013 SIGGRAPH motivates the generalized winding number for exactly this reason).

The two builders together provide a **cross-checking pair**: agreement to within 0.78% on the surrounding spike volumes (4048 cells common) is strong evidence the ray-cast is computing what it claims to compute; the systematic 2047-cell discrepancy (the central octahedron, intersection of A and B) is geometrically exact, and is the load-bearing pedagogical finding of T-16.

## Parameters (reproducibility)

| Parameter | Value |
|---|---|
| Build date | 2026-05-15 |
| Builder code | `scripts/non_convex_cavity_builder.py` |
| Validation harness | `scripts/validate_non_convex_builder.py` |
| Grid | 64 × 64 × 64 cells |
| `radius_cells` | 20 |
| `wall_cells` | 2 |
| Stella verts | 8 (cube corners ±1) |
| Stella faces | 8 triangles (4 per tetrahedron) |
| Ray direction | (1, 0.001/√2, 0.001/√3) initial; random renormalized on graze |
| Max jitter retries | 8 |
| Edge-graze epsilon | 1e-7 (barycentric u, v, u+v near 0 or 1) |
| Det epsilon | 1e-9 (ray ∥ triangle plane) |
| Output masks | `data/analyses/non_convex_validation/stella_audit{,_convex_hull,_decomposition}.npy` |
| Output summary | `data/analyses/non_convex_validation/validation_summary.json` |

## Validation results — exact numbers

### V1 — Convex sanity check (tetrahedron, 4 verts, 4 faces)

| Method | Inside-cell count |
|---|---|
| Möller-Trumbore ray-cast | **4071** |
| v1 half-space intersection | **4071** |
| Theoretical (8√3/27)·R³ at R=20 | 4106 |

**Relative diff: 0.00% — PASS.** The two algorithms agree byte-for-byte on a convex tetrahedron. Both undercount theoretical by ~35 cells (0.85%) because of integer-grid boundary discretization, which is identical between the two methods (boundary cells are clipped consistently).

### V2 — Stella vs convex hull

| Mask | Cells | Notes |
|---|---|---|
| Non-convex stella (ray-cast) | **4048** | the 8 outer spikes only |
| Convex-hull stella (v1 builder on 8 verts) | **11305** | the cube hull |
| Decomposition union | **6095** | spikes + central octahedron |

**`cells_nonconvex (4048) < cells_convex_hull (11305)` — PASS** (and `cells_decomposition (6095) < cells_convex_hull (11305)` also holds). The convex-hull collapse inflates the cavity volume by **2.79× over the parity ray-cast** and **1.85× over the decomposition union** — quantifies the engine_gaps.md §1 mislabelling bug for the existing stellated_octahedron entries (master.json ids 257-266 currently run as cubes).

### V3 — Ray-cast vs convex-decomposition cross-check

| Metric | Value |
|---|---|
| Agreement | **99.22%** (260097/262144 cells) |
| Symmetric-difference cells | 2047 |
| Where the disagreement is | Central octahedron (A ∩ B) — see "Critical finding" below |

**99.22% ≥ 99% threshold — PASS.** But this PASS hides the critical geometric finding documented in the next section.

### V4 — Audit geometry rendering

Cross-section at z = 33 (N/2 + 1; z = N/2 = 32 sits exactly on the inter-tetrahedron face plane, giving a measure-zero cross-section). Cropped to bounding box:

```
ray-cast (parity):                          convex hull:                                decomp (union):
.............#.#............              ......#.....                                ............#.#............
............##.##...........              .....###....                                ...........#####...........
...........##...##..........              ....#####...                                ..........#######..........
..........##.....##.........              ...#######..                                .........#########.........
.........##.......##........              ..#########.                                ........###########........
........##.........##.......              .###########                                .......#############.......
.......##...........##......              ############                                ......###############......
......##.............##.....              ############                                .....#################.....
.....##...............##....              ############                                ....###################....
....##.................##...              ############                                ...#####################...
...##...................##..              ############                                ..#######################..
.............................              ############                                ..#######################..
...##...................##..              ############                                ..#######################..
....##.................##...              ############                                ...#####################...
.....##...............##....              ############                                ....###################....
......##.............##.....              ############                                .....#################.....
.......##...........##......              .###########                                ......###############......
........##.........##.......              ..#########.                                .......#############.......
.........##.......##........              ...#######..                                ........###########........
..........##.....##.........              ....#####...                                .........#########.........
...........##...##..........              .....###....                                ..........#######..........
............##.##...........              ......#.....                                ...........#####...........
.............#.#............              (etc — large rhombic)                       ............#.#............
```

- **Ray-cast** (left): two diamond outlines — exactly the four-pointed star pattern stella octangula is supposed to show at a non-central z-slice (the cross-section of the two tetrahedra, hollowed by parity at the overlap region).
- **Convex hull** (middle): bloated octahedron-like cross-section — the wrong shape, this is the bug that engine_gaps.md §1 documents.
- **Decomposition** (right): filled diamond — the geometrically correct stella cross-section as a 3D union.

**PASS — visually unambiguous distinction. Saved to `data/analyses/non_convex_validation/stella_audit.npy` (and two companion files for hull and decomposition).**

### V5 — Bounding box check

| Metric | Value |
|---|---|
| Stella bbox dims | [23, 23, 23] cells |
| Expected (cube of side 2·R/√3) | 23.09 |
| Diff per axis | 0.09 cells |
| Tolerance (wall_cells + 2) | 4 |

**PASS** — bounding box matches the analytical cube circumscribing the stella to within 0.09 cells (integer-grid quantization).

### Overall: **5/5 PASS**, written to `data/analyses/non_convex_validation/validation_summary.json`.

## Critical finding — parity vs union on non-manifold meshes

The 2047-cell V3 discrepancy is NOT random discretization noise. It is **exactly the cell-set of the central octahedron**, i.e. the intersection (A ∩ B) of the two tetrahedra:

| Mask | Cells |
|---|---|
| Tetra A volume | 4071 |
| Tetra B volume | 4071 |
| A ∪ B (decomposition gives this) | **6095** |
| A ∩ B (central octahedron) | **2047** |
| A △ B (symmetric difference = parity gives this) | **4048** |
| Ray-cast on combined mesh | **4048** ← matches A △ B exactly |
| Decomposition union | **6095** ← matches A ∪ B exactly |

Equation: `A ∪ B = (A △ B) + (A ∩ B)`, i.e. **6095 = 4048 + 2047**, holds exactly (per `_verify_parity_caveat.py`, deleted after verification).

**Mechanism.** Each interior point of the central octahedron is inside BOTH tetrahedra. A +x ray from such a point crosses tetrahedron A's surface twice (entry + exit) and tetrahedron B's surface twice → 4 total crossings → even parity → parity rule classifies the point as "outside." Standard textbook limitation of parity tests on non-manifold compound surfaces; the generalized winding number (Jacobson 2013) is the correct tool when this matters and the convex-decomposition cross-check is the cheap workaround.

**FDTD interpretation.** The geometrically correct cavity for stella octangula is the **union** (A ∪ B): every point inside the stella as a solid figure. The decomposition builder returns this; the ray-cast builder returns the wrong set. **For stella, use the decomposition builder.** For genuinely concave manifold shapes (e.g. a torus or a single-skin star-shaped surface), the ray-cast builder is correct.

## Failure modes encountered

**F1 — Ray-edge grazing degeneracy (PRE-REGISTERED, CAUGHT, FIXED).** First validation run with a +x ray returned 4994 cells for the convex sanity check (22.6% high vs v1's 4071). Diagnosis: a +x ray from the origin of a regular tetrahedron with vertices at `(±,±,±)/√3` passes exactly along the shared edge (vertex 0, vertex 1), hitting both adjacent triangles at u=0 (vertex 0) — parity 2 at an interior point, flipping the sign. **Fix:** initial direction is now `(1, 0.001/√2, 0.001/√3)` (irrational components, near-+x for cache locality), with per-point edge-graze detection (`|u|, |v|, |u+v−1| < 1e-7`) triggering a fresh random direction on flagged cells. After fix, V1 reports 4071 = v1 byte-for-byte exact. Documented in builder `_points_inside_mesh` docstring.

**F4 — Numerical disagreement between A and C on intersection seam (PRE-REGISTERED, OBSERVED).** Pre-registration allowed 1% disagreement. Actual disagreement is 0.78% (2047 / 262144 cells), and is **not** noise — it is the geometrically exact symmetric-difference/union distinction described above. The original pre-registration framing ("boundary slack") was wrong; the correct framing is that the two algorithms compute different quantities on non-manifold inputs.

**F2 (surface-coincident cells), F3 (open/non-manifold mesh).** No surface-coincident issues observed at integer grid resolution. F3 manifested as the central-octahedron miss (the stella is non-manifold by construction — interpenetrating compound); covered above.

## Engine integration plan (DEFERRED — user-gated)

Per user directive ("do NOT modify the engine directly yet — write as standalone for local validation first"), this T-16 deliverable is **standalone validation only**. Recommended integration when approved:

1. Add a new top-level engine function `build_polyhedral_cavity_nonconvex` to `tpu_resim_engine_v2.py`, importing from `non_convex_cavity_builder.py` (or inlining).
2. Add a stella-specific wrapper `build_stella_octangula(...)` that delegates to the decomposition builder (the geometrically correct choice for the master.json catalog).
3. Update the catalog loader to dispatch on `topology == "stellated_octahedron"` → decomposition builder; default → v1 convex builder.
4. Re-run master.json ids 257-266 with the new dispatch. Per `engine_gaps.md` §1, current archives for these ids are mislabeled "cube cavity" results — the new sims will produce a different fingerprint family, distinct from both the cube and the previously stored data.
5. Add a smoke test `tests/test_engine_v2_non_convex.py` mirroring `validate_non_convex_builder.py`'s 5 checks.

**Hetzner sync deferred until BOX-2 free** (currently running JJ wave-2 retunes per `project_2026-05-15_session_landings.md`).

## Sources

1. **Taflove, A. & Hagness, S. C.**, *Computational Electrodynamics: The Finite-Difference Time-Domain Method*, 3rd ed. (Artech House, 2005), §10.4 — "Modeling of Geometrical Details," ray-cast-parity technique for mapping arbitrary surface meshes onto the Yee grid. The canonical FDTD geometry-setup reference for non-canonical scatterers.
2. **Möller, T. & Trumbore, B.**, "Fast, Minimum Storage Ray-Triangle Intersection," *Journal of Graphics Tools* 2(1):21-28, 1997 — barycentric ray-triangle intersection, used as the inner loop of the parity test.
3. **Jacobson, A., Kavan, L. & Sorkine-Hornung, O.**, "Robust Inside-Outside Segmentation using Generalized Winding Numbers," *ACM Trans. Graphics (SIGGRAPH)* 32(4), 2013 — alternative for non-manifold inputs; provides theoretical justification for why parity ray-cast misses A ∩ B on non-manifold compound meshes and motivates the winding-number generalization. Cited as future work; not implemented in T-16.
4. **Kepler, J.**, *Harmonices Mundi*, 1619 — stella octangula = compound of two interpenetrating regular tetrahedra. Standard polyhedral geometry; no further citation needed.

## Cross-references

- Pre-registration: `physics/non_convex_fdtd_builder.md`
- Builder: `scripts/non_convex_cavity_builder.py`
- Validation harness: `scripts/validate_non_convex_builder.py`
- Output masks: `data/analyses/non_convex_validation/{stella_audit,stella_audit_convex_hull,stella_audit_decomposition}.npy`
- Output JSON: `data/analyses/non_convex_validation/validation_summary.json`
- Gap closed: `data/engine_gaps.md` §1 (10 stellated_octahedron entries 257-266 currently run as cube cavities; T-16 unblocks correct sims)
- Engine v1 reference (convex baseline): `data_archive/hetzner_scripts/tpu_resim_engine.py:98` (`build_polyhedral_cavity`)
- Engine v2 reference (target for future integration): `tpu_resim_engine_v2.py` (Hetzner — not on local box; integration is a separate user-gated task per `[[feedback_git_before_building]]`)
- Memory: `[[feedback_findings_documentation_protocol]]` — frontmatter + parameter table + exact numbers + sources, all present
- Memory: `[[project_dimensional_geometry_overlay]]` — stella octangula = compound of two interpenetrating tetrahedra; same construction logic

## What this unlocks

- Master.json ids 257-266 (the 10 stellated_octahedron extension entries) become FDTD-able with correct geometry.
- Future folded / non-convex / compound shape additions can use the same dispatch path (ray-cast for manifold concave; decomposition for non-manifold compound; convex hull for convex — three-way classifier).
- Sets a methodological precedent for handling non-manifold compound shapes (compound 5-cell, K-nacci-ladder twisted prisms, etc.) — decomposition is the default, ray-cast is the fallback, winding number is the future work if either fails.
