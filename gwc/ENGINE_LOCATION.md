# GWC Simulation Engine — Where It Lives

**Last updated: 2026-05-22**

The FDTD engine that produces every GWC cell-layer and pair-layer result does
**not** live inside this project tree. This file records where it actually is,
so a reader of the canonical tree can find it.

## Canonical engine location

**`/root/tpu_resim_2026_05_09/`** — a local git repository (no remote).

| File | Role |
|---|---|
| `tpu_resim_engine.py` | **v1** — pinned 2026-05-09, frozen for reproducibility. 3D Yee FDTD, convex polyhedral cavities only. Do not modify. |
| `tpu_resim_engine_f64.py` | float64 clone of v1, for noise-floor work (Test P). |
| `tpu_resim_engine_v2.py` | **v2 — the live, actively-maintained engine.** `EMFDTD3DMaterial`: per-cell ε/σ/Drude/Lorentz, Berenger PML, phase/H-field/Poynting probes, hard-source injection, `build_two_cavity_pair_with_wall` (the pair-scale builder). |

## Backups (added 2026-05-22)

v2 previously had **no archived copy** — it existed only in the working tree of
the local-only git repo. Now backed up:

- `/root/rhetroiluso/data_archive/hetzner_scripts/tpu_resim_engine_v2.py.backup_2026-05-22`
- `root@<BOX1_IP>:/root/tpu_resim_2026_05_09/tpu_resim_engine_v2.py.backup_2026-05-22` (off-box)

v1 + f64 are also archived in `data_archive/hetzner_scripts/` (v1 verified byte-identical across copies).

## Known state (2026-05-22)

- The engine repo working tree is **not clean**: `tpu_resim_engine_v2.py` and
  `test_jj_fibonacci_stack.py` have uncommitted modifications, plus an untracked
  `STRATEGY_wall_material_build_2026_05_12.md`. Per the project's
  *git-commit-before-building* protocol, this should be committed.
- **No multi-chamber (N≥3) geometry builder exists** — v2 has only the 2-cavity
  pair builder. This is the gating blocker for cluster-layer tests. Estimated
  ~3–4 focused days to add `build_multi_chamber_cluster` (generalization of the
  existing pair builder; no solver rewrite).
- The non-convex cavity builder (`scripts/non_convex_cavity_builder.py`, validated)
  is **not integrated** into v2 — stellated-octahedron entries still sim as cubes.

## Recommendation

Adopt `/root/tpu_resim_2026_05_09/` as the canonical engine repo of record.
Either move/symlink it under `geometric_wave_compute/engine/`, or keep this
pointer current. Do **not** scatter further working copies — drift risk.
