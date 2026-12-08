---
name: 49-mesh-completion-audit
description: "Filled the 177-entry shape_verts gap so all 619 master.json catalog entries have stored vertex data. But canonical-vertex audit reveals 178 pre-existing entries are geometric duplicates of their base shape (rotation/distortion params never applied to stored verts). 619 keyed entries; 464 geometrically distinct meshes. The user's Per-Catalog-Entry Pre-Rotated Mesh directive is partially satisfied: 442 new + 26 base shapes are distinct, but 178 rotation/distortion variants share their base shape's verts and need their parameters materialized."
metadata:
  node_type: finding
  type: data_engineering
  status: REPRODUCIBLE
---

## Audit scope

User directive 2026-05-15: "make sure that all 600+ shapes have their own unique mesh so we can run proper simulations." User chose "Per-catalog-entry pre-rotated mesh" granularity. This audit reports the state after the first-pass mesh-completion script ran.

## Parameters

| Parameter | Value |
|---|---|
| Audit date | 2026-05-15 |
| Catalog | `websites/prometheusresearch.tech/geometric-library/data/master.json` (619 entries) |
| Vertex storage | `websites/prometheusresearch.tech/geometric-library/data/shape_verts.json` (keyed by master id) |
| Backup taken before write | `shape_verts.json.bak_2026-05-15_mesh_completion` |
| Source 1 | `atom_distorted_library.json` (151 Series A-E chemistry distortion entries) |
| Source 2 | `geometric_master_database_extended.json` (468 producer DB entries) |
| Generators | 16-cell 4D plane rotation, Linear (Dimer), Equilateral Triangle |
| Canonicalization tolerance | 1e-9 absolute, sorted-tuple comparison |
| Script | `scripts/complete_shape_verts_619.py` |

## Findings — exact numbers

### Coverage

| State | Before | After |
|---|---|---|
| master entries with shape_verts key | 442 | **619** |
| master entries without shape_verts key | 177 | 0 |

Sources of newly added entries: 151 from `atom_distorted_library.json`, 16 from `extdb`, 8 16-cell plane-rotation variants generated inline, 1 Linear (Dimer) generated, 1 Equilateral Triangle generated.

### Uniqueness — the load-bearing problem

After canonicalization (sort vertices, round to 1e-9):

| Metric | Value |
|---|---|
| Distinct vertex sets | 464 |
| Catalog entries | 619 |
| Vertex-set collision groups | 30 |
| Entries involved in collisions | 185 |
| ├─ pre-existing entries | 178 |
| └─ newly added entries | 7 (all mathematically correct duplicates, see below) |

### Pre-existing collision groups (178 entries; the real gap)

| Topology / family | Group size | Mechanism |
|---|---|---|
| octahedron + dipyramid_4fold + Octahedron | 29 | `axial=*` distortion variants store the canonical octahedron — distortion never applied to verts |
| bicone + dipyramid_8fold + bicone_asymmetric | 28 | `angle=*` variants all share base bicone verts |
| trigonal_bipyramid + dipyramid_3fold | 19 | `axial=*` not applied |
| pentagonal_bipyramid + dipyramid_5fold | 19 | `pole=*` not applied |
| square_planar + Tetrahedron + tetrahedron + Square Planar | 18 | `aspect=*` / `elongation=*` not applied (and base-name aliasing) |
| stellated_octahedron | 10 | `ext=*` not applied (also engine-incompatible per `engine_gaps.md`) |
| 16cell (single-axis rot variants) | 8 | `rot=*` rotation never projected through to verts |
| dipyramid_6fold + Hexagonal Bipyramid | 4 | `pole=*` not applied |
| dipyramid_{7,9,10,11,12}fold | 3 × 5 = 15 | same `pole=*` pattern |
| other small groups | ~28 | similar patterns |

Total pre-existing collision entries: **178**.

### Newly added "collisions" — all mathematically correct

| Group | Reason coincides geometrically |
|---|---|
| id 0 (Linear Dimer) ≡ id 21 (Linear) | Both are the canonical N=2 linear dimer along z-axis — same geometry, two names |
| id 1 (Equilateral Triangle) ≡ id 22 (Triangle lift=0.00) ≡ id 547 (AngularTriangle a=120 b=120 c=120) | All three describe the same equilateral triangle in xy-plane |
| id 460 (16-cell rot=11.2° plane=xw) ≡ pre-existing 16-cell rot=11.2° | The pre-existing single-axis entry already used plane=xw implicitly |
| id 467 (16-cell rot=90.0° plane=zw) ≡ id 414 (16-cell rot=0.0°) | A 90° rotation in zw followed by w-drop projection yields the same 3D set as rot=0 |

These 7 are not data quality issues — they are correct geometric coincidences that the catalog separately names for found_in / family / search-coverage reasons.

## Two-context interpretation

### Context A — "is the mesh count complete?"

Yes. 619/619 master entries have stored vertex data with non-empty arrays. The 177-entry gap that triggered this audit is closed.

### Context B — "is each pre-rotated mesh actually distinct?"

No. 178 pre-existing entries share verts with their base shape. Under the user-chosen "Per-catalog-entry pre-rotated mesh" semantics, those 178 need their `distortion_param` / `distortion_value` actually applied to generate distinct vertex coordinates. The catalog's `axial`, `aspect`, `pole`, `ext`, `rot` parameters are metadata-only in current storage.

The newly added 151 chemistry-distortion entries (Series A-E from `atom_distorted_library.json`) DO have their parameters materialized — each `bent_linear`, `tetra_sp3_distorted`, `angular_triangle`, `trigonal_pyramidal`, `fused_5_6_junction` variant has unique verts. That pattern (build script applies the distortion) is the template the 178 pre-existing entries need.

## What this implies for next steps

1. **Phase 1 (this audit) is done.** 619/619 stored. 442+10 = 452 distinct + 167 newly-distinct (151 ADL + 16 extdb) = 619 stored, 464 distinct.

2. **Phase 2 needs a parameter-materialization pass** for the 178 pre-existing collision entries. This is per-family generator work analogous to `build_atom_distorted_library.py`. Estimated effort: ~6 generator functions (octahedron axial, bicone angle, bipyramid axial/pole, square aspect / tet elongation, stellated_octahedron ext, 16-cell single-axis rot, plus per-dipyramid pole).

3. **Stella octangula caveat unchanged.** 10 stellated_octahedron entries are non-convex; engine still cannot FDTD them per `data/engine_gaps.md` — Phase 2 makes them geometrically distinct but engine-incompatible until a non-convex builder lands.

4. **Producer-side path (Track B from this session)** is now simpler than originally feared: the producer can load `shape_verts.json` by master id directly. The 468-entry `geometric_master_database_extended.json` it currently uses is a separate format keyed by name; converting it to the master-id-keyed format is mechanical once Phase 2 lands.

## Pre-Phase 2 questions surfaced for user

1. **Phase 2 scope.** Materialize all 178 collision entries, or only the ones whose distortion is empirically meaningful (drop stella, drop the metadata-only aliasing pairs)?
2. **16-cell single-axis vs plane.** The 8 pre-existing 16-cell single-axis entries (id 415-421) plus my 8 new plane-specified ones (id 460-467) overlap at θ=11.2°/xw. Keep both name conventions or unify to plane-explicit?
3. **Producer DB regeneration.** After Phase 2 lands, regenerate `geometric_master_database_extended.json` from the unified shape_verts (this is what the F2/F3 producer reads on BOX-2)?

## Sources

- Catalog: `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json` (619 entries, 2026-05-15)
- Vertex storage: same dir, `shape_verts.json` (now 619 entries; backup at `.bak_2026-05-15_mesh_completion`)
- Atom distorted library: `/root/rhetroiluso/project_prometheus/plasma_phasing/biology/12_atom_shape_extension/atom_distorted_library.json` (151 entries)
- Atom library generator: same dir, `build_atom_distorted_library.py` (template for Phase 2)
- Producer DB: `/root/rhetroiluso/project_prometheus/research_data_raw/hpc_results/geometric_master_database_extended.json` (468 entries; what F2/F3 producer reads)
- Completion script (this audit): `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/scripts/complete_shape_verts_619.py`
- Prior audit: `tests/lookup_findings/48_compatibility_surface_audit_2026-05-15.md` (the 540-missing FDTD finding that triggered this work)
- Engine gaps: `data/engine_gaps.md` (stella octangula non-convex limitation)

## Cross-references

`[[feedback_findings_documentation_protocol]]` (this audit follows the protocol), `[[feedback_analysis_documentation_protocol]]` (parameter table + method definitions + specific output numbers + sources), `[[feedback_intellectual_honesty_first]]` (honestly flagging that 178 entries are mesh-incomplete despite 619/619 keyed coverage), finding doc 48 (the audit that triggered this work).
