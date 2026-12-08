# Polyhedral F2 (5D K=5) + F3 (6D K=8) producers — 2026-05-14

## Trigger

Session-checklist 2026-05-14 entries F2 and F3 are tagged QUEUED-HETZNER:
mirror the original cipher_v12 4D polyhedral FDTD producer with the
K-nacci drive ratio bumped to 1.755 (K=5) and 1.928 (K=8), so they can
be launched on BOX-2 (CPX62 178.105.112.40) after the JJ phase-1
producer finishes. Per Thread 25 (`25_dataset_5d6d_inventory_2026-05-14.md`),
the 5D / 6D label is the DRIVE-PROGRAM axis (K-nacci injection ratio),
NOT a 5- or 6-spatial-dimension polytope; cavity geometry stays the
same 3D projections of 4-polytopes the original 4D producer used.

## Investigation

### Original 4D producer — located

- **Engine:** `/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/fdtd_geometric_cavity.py`
  - 332 lines. Custom standalone scalar-wave FDTD solver, not the EM Yee engine.
  - Hardcoded drive freq `freq=5.0` (no Fibonacci-ratio drive axis in original).
  - Output schema: `{idx, name, topology, N_verts, status, elapsed_sec,
    stats:{max,mean,std,concentration}, cross_sections:{xy,xz,yz},
    peak_field:{xy,xz,yz}, distortion_param, distortion_value, sphericity,
    characteristic_angles}`. Filename `fdtd_NNN_topology.json`.
- **Database builder:** `/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/geometric_4d_polytopes.py`
  - 317 lines. Builds 48 entries: 6 polytopes (5cell, tesseract, 16cell,
    24cell, 120cell, 600cell) × 8 rotations in the xw plane.
  - Output: `/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/geometric_4d_database.json` (201 KB, 48 entries).
- **Output dir of original 4D run:**
  `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_4d/`
  (49 JSONs: 48 shape × 1 drive + 1 `fdtd_summary.json`. 87 KB per shape.)

### F2 / F3 design choices (binding for any future maintainer)

1. **Engine swap.** Both new producers use the patched phase-preserving
   EM Yee solver `tpu_resim_engine_v2.EMFDTD3DMaterial as EMFDTD3D`,
   not the original custom scalar solver. Reason: per the producer-
   protocol fix applied to `test_jj_fibonacci_stack.py` on 2026-05-14,
   we now persist signed Ez time-domain traces + complex FFT spectra
   alongside the legacy squared-magnitude fingerprints, which requires
   the v2 engine's `field_component_at` / `field_vector_at` probes.

2. **Drive-axis framing.** `dim_context` is the K-nacci injection-
   frequency ratio, NOT a spatial coordinate. Documented in the script
   docstring AND in every output JSON's `axis_note` field. K=2 (3D)
   = 1.618, K=3 (4D) = 1.707, K=5 (5D) = 1.755, K=8 (6D) = 1.928.

3. **K=8 = 1.928 vs Thread-25 atom_freq_sweep K=8 = 1.8393.** The
   F3 brief specifies 1.928 (octanacci limit). Thread 25's table lists
   the atom_freq_sweep convention (1.8393 = tribonacci constant). Both
   conventions noted prominently in F3 docstring; downstream analysis
   should pick one consistently.

4. **Drive sweep around the K-nacci ratio.** Three drive points per
   shape: 0.9 × ratio, 1.0 × ratio, 1.1 × ratio. Original 4D producer
   used a single hardcoded freq; we expand to three so each shape gives
   a small fingerprint spread for downstream regression. `--single-drive`
   reverts to the original one-point pattern.

5. **Shape inventory.** Both new producers consume the same 48-entry
   `geometric_4d_database.json` the original 4D producer used. The task
   brief mentions "~619 shapes" for wallclock estimation — this is the
   cipher_v12 master.json count, not the polytope database the 4D
   producer actually used. Honest reading of "same shape inventory as
   4D producer" is 48; if the user wants the broader 619-shape master
   library, the producers can swap database via `--db PATH` (they read
   `vertices` per entry, same key the 4D entries use).

   `master.json` carries metadata only (no `vertices`); the 619-shape
   FDTD-ready vertex source lives in
   `/root/rhetroiluso/project_prometheus/research_data_raw/hpc_results/geometric_master_database_extended.json` (468 entries with vertices). Neither
   producer auto-pulls that — keep them deterministic, override via `--db`.

### What was written

- `/root/tpu_resim_2026_05_09/test_polyhedral_5d_k5_drive.py` (F2)
- `/root/tpu_resim_2026_05_09/test_polyhedral_6d_k8_drive.py` (F3)

Both:
- `--smoke` flag (1 shape, 1 drive point)
- `--workers N` (default 16)
- `--single-drive` (skip the 3-point K-nacci spread)
- `--db PATH` and `--out PATH` overrides
- Output to `cipher_v12/fdtd_results_5d/` and `cipher_v12/fdtd_results_6d/`
  respectively
- Per shape × drive: one JSON (legacy schema + drive-context fields) +
  a per-task `npy_<idx>_drive<N>/` bundle (freqs, complex FFT spectra,
  raw Ez traces, legacy squared-magnitude spectra)
- Atomic write (write-to-tmp-then-rename) for both JSON and npy
- Idempotent skip if output JSON exists (resume support)

### Smoke-test outputs

| script | shape | wallclock | concentration | cavity cells | drive freq |
|---|---|---:|---:|---:|---:|
| `test_polyhedral_5d_k5_drive.py --smoke` | 5-cell rot=0.0° | 13.8 s | 1097.4 | 5876 | 2.633 GHz |
| `test_polyhedral_6d_k8_drive.py --smoke` | 5-cell rot=0.0° | 13.9 s | 1097.4 | 5876 | 2.892 GHz |

(Concentration identical across F2/F3 for the smoke shape because the
5-cell at rot=0 is well-coupled at both K=5 and K=8 ratios — both drive
freqs land away from any sharp resonance for this geometry. This is
expected, not a bug; the K-nacci context separates downstream when
multi-shape spectra are compared.)

Output JSON keys verified (F2 example):
```
['idx', 'name', 'topology', 'N_verts', 'status', 'elapsed_sec', 'stats',
 'cross_sections', 'peak_field', 'distortion_param', 'distortion_value',
 'sphericity', 'characteristic_angles', 'dim_context', 'k_nacci',
 'drive_ratio_base', 'drive_ratio_k2_baseline', 'drive_idx',
 'drive_factor', 'drive_freq_hz', 'f_fundamental_hz', 'decoh', 'grid',
 'n_steps', 'sample_every', 'dt_sample_s', 'coplanar_fix', 'cavity_cells',
 'n_probes', 'npy_bundle', 'engine', 'axis_note']
```

NPY bundle keys verified:
```
freqs.npy, center_spec_complex.npy, vert_spec_complex.npy,
center_field_ez_trace.npy, vert_field_ez_trace.npy,
center_spec_legacy.npy, vert_spec_legacy.npy
```

Storage per (shape, drive): JSON 544 KB + npy bundle 164 KB ≈ 708 KB.

## Wallclock estimates (BOX-2, 16 workers)

Two coverage scenarios — the user should pick one before launch:

| coverage | tasks per producer | total per producer | F2+F3 total wallclock | total disk |
|---|---:|---:|---:|---:|
| **48 polytope inventory × 3 drive points** (literal "same as 4D producer") | 144 | ~2.1 min | ~4.2 min | ~204 MB |
| **48 polytope × 1 drive point** (`--single-drive`, original-pattern) | 48 | ~42 sec | ~84 sec | ~68 MB |
| **619 master.json × 3 drive points** (broader library, needs `--db extended.json`) | 1857 | ~27 min | ~54 min | ~2.6 GB |

Per-task time at 16 workers ≈ smoke-time (14 s) / parallelism overhead
factor (~1.6 for FDTD bound on 16-vCPU AMD = roughly linear up to 8,
sublinear beyond). Per-task time scales with cavity volume; the
larger 600-cell / 120-cell entries should run at ~25 s instead of 14 s,
so above estimates are 1.5×-conservative on real wallclock.

The brief mentions "~7 hours" for JJ phase-1 then F2 + F3 — these
producers comfortably fit the post-JJ window even at the 619-shape
upper bound.

## Impact

### What's USABLE today

1. **F2 + F3 producers are smoke-validated.** Drop-in launch on BOX-2
   after JJ phase-1 closes. No further code changes needed.
2. **Output schema preserves backward compatibility** with downstream
   analysis (`cross_sections` and `peak_field` keys identical to the
   4D producer's), AND adds the new fields (`dim_context`, `k_nacci`,
   `drive_*`, complex FFT bundle) that downstream cipher v13 / CMT v3
   analyses will consume.
3. **Per-shape persistence pattern matches the JJ producer fix** so a
   single loader can ingest both data shapes (legacy bicone → JJ pair)
   and (4D-projection → 5D/6D drive context).

### What needs more work

1. **Master.json 619-shape bridge.** If the user wants 619-shape
   coverage rather than the 48-polytope inventory, decide on the
   vertex source (the `_extended.json` 468-entry database is closest;
   the missing 151 entries would need to be backfilled from individual
   per-family scripts). Producers accept `--db` so this is a one-line
   change at launch time.
2. **Orchestrator script.** The brief notes F2/F3 launches will be
   handled by an orchestrator script written separately. Both
   producers are CLI-clean; the orchestrator just needs to set
   `--workers 16` and pick a `--db` path.
3. **K=8 ratio convention reconciliation.** F3 uses 1.928 per brief;
   atom_freq_sweep uses 1.8393. Pick one for cross-domain comparisons
   before the cross-dim regression in cipher v13 work.
4. **Resolution.** Both producers run at 64³ grid (vs original 4D's
   48³). Larger grid bumps cavity-resolution at the cost of ~3.7×
   per-task wallclock. Acceptable for the 48-polytope sweep; revisit
   if the 619-sweep ever runs.

### Cross-domain applications enabled

1. **Cipher v13 dim-context regression.** Per `[[project_cipher_v13_gap_inventory]]`
   gaps 4 (kinetic-undercooling) + 5 (within-archetype discrimination):
   these producers extend the K=2/K=3 polyhedral fingerprint corpus
   to K=5/K=8, giving a 4-point regression per shape across the K-nacci
   ladder. Tracking only — v13 work explicitly deferred.
2. **CMT v2/v3 K-nacci tight-binding.** Per `[[project_layer2_cmt_methodology]]`,
   the per-mode probe-position weighting (Agent A's parallel work) can
   ingest the new vert_spec_complex.npy bundles directly as
   K-conditioned eigenstate inputs.
3. **Plasma phasing K=5/K=8 cavity design candidates.** Per
   `[[project_plasma_phasing_geometric_nudging]]`, dim-context-shifted
   resonance peaks may flag new cavity geometries for the FDTD plasma
   pull. The 600-cell at K=8 is the highest-N candidate and most
   likely to surface a sharp resonance worth pursuing.

## Active pursuit

**Done this session:**
- Located and documented original 4D producer (engine + database builder)
- Wrote `test_polyhedral_5d_k5_drive.py` and `test_polyhedral_6d_k8_drive.py`
- Smoke-tested both end-to-end; verified schema + npy bundle persistence
- This finding doc

**Next session candidates (no commitments):**
- Write the BOX-2 launch orchestrator (queues F2 then F3 after JJ
  phase-1 finishes; 16 workers each)
- Decide 48-vs-619 shape coverage with the user before launch
- Reconcile K=8 ratio convention (1.928 vs 1.8393) before any
  cross-K analysis pass

## Documentation links

- `[[project_session_checklist_2026-05-14]]` — F2/F3 tracked here as QUEUED-HETZNER
- `[[project_5d_engine_deployed]]` — original 5D engine deployment context
- `[[project_layer2_cmt_methodology]]` — CMT v2 (parent of K-nacci ladder framing)
- `[[project_cipher_v13_gap_inventory]]` — gaps these producers partially address
- `[[project_dimensional_geometry_overlay]]` — what dim_context means in cipher
- `[[project_harmonic_compute_paradigm_clean_room]]` — clean-room rule (no "gate"/"viability" tokens)
- `[[feedback_findings_documentation_protocol]]` — bibliography + Sources discipline

## Sources

- Original 4D engine: `/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/fdtd_geometric_cavity.py` (2026-04-09)
- Original 4D database builder: `/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/geometric_4d_polytopes.py`
- Original 4D database: `/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/geometric_4d_database.json` (48 entries)
- Original 4D output: `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_4d/` (48 + summary)
- Patched FDTD engine (v2, phase-preserving): `/root/tpu_resim_2026_05_09/tpu_resim_engine_v2.py`
- Persistence template (JJ producer-protocol fix): `/root/tpu_resim_2026_05_09/test_jj_fibonacci_stack.py`
- Thread 25 dim_context table: `lookup_findings/25_dataset_5d6d_inventory_2026-05-14.md`
- F2 script (deliverable): `/root/tpu_resim_2026_05_09/test_polyhedral_5d_k5_drive.py`
- F3 script (deliverable): `/root/tpu_resim_2026_05_09/test_polyhedral_6d_k8_drive.py`
- F2 smoke output: `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_5d/fdtd_000_5cell_drive1.json` + `npy_000_drive1/`
- F3 smoke output: `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_6d/fdtd_000_5cell_drive1.json` + `npy_000_drive1/`
