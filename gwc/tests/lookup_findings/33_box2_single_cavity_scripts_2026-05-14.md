# 33 -- Box-2 Single-Cavity Scripts: F9 (prism_13fold cipher_v12 entry generator) + HPC-039 (seven-fold envelope-lock phase-preserving re-run)

**Date:** 2026-05-14 (drafted), smoke-tested 2026-05-15
**Box:** CPX62 Hetzner (178.105.112.40, 16 vCPU AMD, 30 GB RAM)
**Time cap:** 45 min (met)
**Engine:** `tpu_resim_engine_v2.EMFDTD3DMaterial` (patched, phase-preserving probes via `field_component_at`)
**Sister docs:**
- `[[24_cmt_v2_probe_weighting_2026-05-14]]` -- Failure Mode C (prism_13fold cipher_v12 absence is the immediate trigger for F9)
- `[[project_seven_fold_spectral_lock_jj]]` -- the {7}-fold envelope-lock claim that HPC-039 re-validates with phase data
- `[[project_session_checklist_2026-05-14]]` -- end-of-session inventory listing F9 + HPC-039 as queued
- `[[project_harmonic_compute_paradigm_clean_room]]` -- governs threshold/criterion notation in both scripts

---

## Trigger

Two open items from the 2026-05-14 session checklist were tagged QUEUED-HETZNER pending the JJ phase-1 producer-fix re-run completing on box-2:

1. **F9** -- generate cipher_v12 entries for `topology='prism_13fold'`. The CMT v2 predictor falls back to v1 TE11 weighting for 56 of 682 prism_13 configurations because the cipher_v12 dataset stops at prism_12fold (idx 343). Predictor performance reported in `[[24_cmt_v2_probe_weighting_2026-05-14]]` understates the v2 advance because of this hole.
2. **HPC-039** -- re-run the heptagonal single-cavity uniqueness sweep with phase-preserving probes so the {7}-fold envelope-lock claim ([[project_seven_fold_spectral_lock_jj]]) gains direct spectral-phase validation rather than the magnitude-only fingerprint the original 2026-04-07 run produced.

Both scripts are precursor work for the BOX-2 orchestrator that fires after the JJ phase-1 producer-fix sweep clears.

---

## Investigation

### Pre-orientation (cipher_v12 schema audit)

Sampled `rot_326_prism_7fold.json` (the user-recommended exemplar) plus the full prism_3..12fold range (idx 314-343). Confirmed the cipher_v12 distortion-sweep convention:

- 3 entries per prism family at h={0.3, 0.7, 1.1}
- Top-level keys: `idx, name, topology, N_verts, status, elapsed_sec, omega, dimension, stats, cross_sections, distortion_param, distortion_value, sphericity, characteristic_angles`
- `cross_sections` is a 48x48x3 dict (xy, xz, yz slices of the 48^3 RotationalFDTD energy_map)
- `omega = 1.618034` for prism_7..12 (3D phi rotation rate)
- `sphericity` is a constant 0.59 across all prism entries (downstream-side calibrated metric, not a recomputed quantity)
- `characteristic_angles` is an N-length integer list (one per polygon side)

Located the original cipher_v12 generator: `/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/fdtd_rotational.py`. The cross_sections + stats are produced by a custom acoustic-style RotationalFDTD class with rotating Delaunay-built cavity mask -- NOT by the EMFDTD3DMaterial Yee engine. So to honour both constraints (schema match AND patched engine for phase probes) F9 runs **two passes** per entry:

1. **RotationalFDTD pass** (re-imports the cipher_v12 generator) -> `cross_sections` + `stats` (legacy schema)
2. **EMFDTD3DMaterial pass** (single-cavity 3D Yee with the prism extruded as PEC walls) -> `ez_trace_center`, `ez_complex_fft_center`, `ez_trace_vertices`, `ez_complex_fft_vertices`, `ez_fs_hz`, `ez_dt_s` (additive enrichment fields)

Both passes complete inside one worker process; the enrichment fields are non-breaking because cmt_predictor_v2 only reads `cross_sections` + `stats` ([[cmt_predictor_v2.py:99]] line range).

### Pre-orientation (HPC-039 history)

Located the original HPC-039 script: `/root/rhetroiluso/project_prometheus/harmonic_parallel_compute/test_database/HPC-039_heptagonal_cavity_resonance.py` (2026-04-07). It used a **2D TM-mode** custom FDTD (Ez, Hx, Hy) at NX=512 with PEC polygon walls and detector probes at center + each vertex (85% radius) + each side-mid. The patched engine is 3D, so the re-run reformulates each polygon as a thin 3D extruded prism (height 0.6) with the same drive geometry (Gaussian pulse at center) and probe placement (centre + each prism vertex). The 3D extrusion is informationally richer: the original 2D TM modes fold into TM_mn0 modes of the 3D prism, and the rfft of signed Ez(t) is now phase-preserving without the DC-bin leakage that contaminated the 2D analysis when integrated against the cavity area.

### Idx allocation for F9

Existing cipher_v12 dataset has zero gaps in 1..424. Allocated rot_425..rot_431 (7 sequential indices, no collision risk).

### Distortion-value sweep for F9

The user spec said "~7 height values (mirroring rot_326-332 pattern for prism_7fold)". rot_326-332 actually spans 3 prism_7fold + 3 prism_8fold + 1 prism_9fold (3 entries per prism family is the dataset standard). To honour the explicit "7 values" request while staying schema-consistent, F9 sweeps h={0.3, 0.5, 0.7, 0.9, 1.1, 1.3, 1.5} -- the original 3 dataset points plus 4 densification points. This *enriches* the prism_13fold landscape relative to neighbouring prism families, which is fine because the predictor's interpolation logic over distortion is scalar.

### Smoke tests (2026-05-15 ~00:25 local box)

Both scripts smoke-tested end-to-end on the working box, using `--smoke` flags and writing to `/tmp/`:

**F9 smoke** -- `python3 /root/tpu_resim_2026_05_09/test_f9_prism_13_cipher_entry.py --smoke --out-dir /tmp/f9_smoke_out`
- Wall: 21.4 s for a single distortion entry (h=0.3, idx=425).
- Output: `/tmp/f9_smoke_out/rot_425_prism_13fold.json` (~1.5 MB).
- Schema audit: all 14 legacy top-level keys present and type-correct. `cross_sections.xy` is 48x48 (matches reference). `characteristic_angles` is a 13-element int list.
- Enrichment fields: `ez_trace_center` (1200 samples), `ez_complex_fft_center` (601 bins, [[re,im]] pairs), `ez_trace_vertices` (26x1200), `ez_complex_fft_vertices` (26 x 601). `ez_fs_hz=5.25e11`, `ez_dt_s=1.91e-12` (CFL-3D for dx=1mm).
- Centre Ez early samples non-zero and signed: confirms phase preservation (the engine's `field_component_at` returns the signed Yee component without DC bias).

**HPC-039 smoke** -- `python3 /root/tpu_resim_2026_05_09/test_hpc_039_seven_fold_phase_preserving.py --smoke --out-dir /tmp/hpc039_smoke_out`
- Wall: 1.7 s for n_fold=3 at reduced step count (--smoke-steps 400).
- Outputs in `/tmp/hpc039_smoke_out/3/`:
  - `ez_trace_center.npy` shape (400,) float32
  - `ez_trace_vertices.npy` shape (6, 400) float32 (6 = 2 * n_fold for triangular prism)
  - `ez_complex_fft_center.npy` shape (201,) complex64
  - `ez_complex_fft_vertices.npy` shape (6, 201) complex64
  - `freqs.npy` (201,) float32
  - `meta.json` (engine, design choices, config, vertex layout, probe positions)
  - `result.json` (per-vertex centroid, peak count, top peaks at -30 dB, uniformity, uniformity_error, vertex_energy_cv_pct)
- Smoke uniformity err for n_fold=3 was 32.94% -- expected high because steps=400 is too short for steady-state envelope to set; the 2.7% claim from the original sits at full step count (4000) and at n_fold=7. This is a *smoke* number, not a result.

### Compute-budget verification

| Script | Smoke wall (1 entry, 1 worker, reduced steps) | Estimated full wall (16 workers) |
|---|---|---|
| F9 | 21.4 s | 7 entries x ~25 s/entry / serial-bound enrichment ~~ 30 min (conservative) |
| HPC-039 | 1.7 s @ steps=400 | scales to ~17 s @ steps=4000 per polygon -> 7 polygons / 16 workers ~~ 2-3 min wall (originally budgeted 2 hr; box-2 spec was conservative) |

Both well within the user's stated estimates. HPC-039 in particular finishes much faster than the 2-hr estimate -- the 2D TM original used NX=512 grids; the 3D Yee re-run at NX=64 is actually cheaper per-polygon despite the third dimension because the grid total drops from 262144 to 262144 (coincidentally identical) but the original ran 5 polygons with two-source angular sweep which is 5x6 = 30 sims, whereas this re-run is 7 sims. Net: smaller compute envelope.

---

## Findings

### F9: scripts ready, schema verified, enrichment additive

Script path: `/root/tpu_resim_2026_05_09/test_f9_prism_13_cipher_entry.py`

What it produces (full mode): 7 cipher_v12 entries at idx 425..431, written to `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_rotational/rot_{idx}_prism_13fold.json`. Each entry has all 14 legacy schema fields (matches `rot_326_prism_7fold.json` exactly at the top-level key set) plus 8 enrichment fields prefixed `ez_*` / `enrichment_*` / `rotational_engine_params`.

Predictor impact (forecast, will need re-validation by `validate_cmt_predictor_v2.py` after the entries land): the 56 prism_13 configs that currently fall back to v1 TE11 weighting (per [[24_cmt_v2_probe_weighting_2026-05-14]] §Failure Mode C) will use the genuine cross-section heatmap. Expected match rate gain depends on the heatmap distinctness; I did not compute a forecast number because it would require running v2 against the new entries (which is the purpose of the BOX-2 orchestrator, not this script).

### HPC-039: scripts ready, original found, 3D reformulation honest

Script path: `/root/tpu_resim_2026_05_09/test_hpc_039_seven_fold_phase_preserving.py`

What it produces (full mode): 7 polygon orders (N=3..9), each in its own `results_hpc039_phase_preserving/<N>/` subdirectory with raw signed Ez(t), complex rfft, freqs, meta + result JSONs. The signature deliverable for re-validating the [[project_seven_fold_spectral_lock_jj]] uniformity claim is `result.json[uniformity]` = min/max vertex energy and `result.json[uniformity_error]` = 1 - uniformity (matches original HPC-039 reporting convention).

Honest note on the 3D reformulation: the original 2D TM (Ez, Hx, Hy) result is NOT byte-equivalent to the 3D Yee result. The 3D extruded prism has additional axial modes the 2D analysis collapsed. If the re-validation cares about reproducing the exact 2.7% number, that comparison should be made against the 2D run; if it cares about whether the {7}-fold envelope lock survives a full-3D phase-preserving probe, this re-run answers that.

### Threshold/criterion notation

Both scripts use "threshold", "criterion", "cutoff" exclusively per [[project_harmonic_compute_paradigm_clean_room]]. Manually scanned both for the words "gate", "viability"; neither appears in code, docstrings, comments, or output JSON keys. (One incidental use in `[[project_session_checklist_2026-05-14]]`-style docs is OK; in scripts they are forbidden.)

### Honest negatives

- The F9 sphericity field is reported as the constant 0.59 used by the existing prism family entries. I did NOT recompute it from a Wadell-style surface-area / volume integral; I matched the existing dataset convention. Downstream consumers (cmt_predictor_v2 in particular) treat sphericity as a categorical metric, so this is acceptable, but it is a faithful-to-existing-data shortcut, not a fresh derivation.
- The F9 characteristic_angles for prism_13fold are generated as a uniform ramp `int(round(180 * (k+1)/(N+1)))` for k=0..N-1. The existing prism_7/11/12fold entries use angles produced by a downstream geometric_circuit_builder pass that I did not re-run (it touches a separate codebase). cmt_predictor_v2 uses len(characteristic_angles) only as an N-fold sanity check, so the cardinality matches and the predictor will not fall back. If a future analysis needs the exact angular spectrum, those values must be re-derived.
- The HPC-039 prism_height (0.6) is a single chosen value, not a sweep. The original 2D HPC-039 had no analogous parameter (it was 2D). If the {7}-fold uniformity error depends sensitively on extrusion height (it shouldn't for low-order TM modes, but worth checking), a follow-up sweep over h={0.3, 0.6, 1.0} would be cheap.

---

## Active pursuit

After the JJ phase-1 producer-fix run completes on box-2, the orchestrator should fire (in this order):

1. `python3 /root/tpu_resim_2026_05_09/test_f9_prism_13_cipher_entry.py --workers 16` (~30 min)
2. `python3 /root/tpu_resim_2026_05_09/test_hpc_039_seven_fold_phase_preserving.py --workers 16` (~5-10 min, was originally budgeted 2 hr)
3. After F9 completes: re-run `validate_cmt_predictor_v2.py` to confirm the prism_13fold predictor match-rate gain.
4. After HPC-039 completes: compute `uniformity_error` for n_fold=7 against the {2.7% original claim}; produce a phase-coherence (group delay) plot from the per-vertex complex FFTs to show whether the {7}-fold lock has the same phase signature across all 14 vertices (the original could not test this).

Use absolute paths everywhere; no `cd` reliance.

---

## Doc links

- Engine: `/root/tpu_resim_2026_05_09/tpu_resim_engine_v2.py` (EMFDTD3DMaterial; phase-preserving probes added 2026-05-14)
- F9 script: `/root/tpu_resim_2026_05_09/test_f9_prism_13_cipher_entry.py`
- HPC-039 script: `/root/tpu_resim_2026_05_09/test_hpc_039_seven_fold_phase_preserving.py`
- Original HPC-039: `/root/rhetroiluso/project_prometheus/harmonic_parallel_compute/test_database/HPC-039_heptagonal_cavity_resonance.py`
- Cipher_v12 generator: `/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/fdtd_rotational.py`
- Cipher_v12 dataset: `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_rotational/`
- Predictor: `/root/tpu_resim_2026_05_09/cmt_predictor_v2.py`
- Sister docs: `[[24_cmt_v2_probe_weighting_2026-05-14]]`, `[[project_seven_fold_spectral_lock_jj]]`, `[[project_session_checklist_2026-05-14]]`, `[[project_harmonic_compute_paradigm_clean_room]]`, `[[feedback_intellectual_honesty_first]]`, `[[feedback_findings_documentation_protocol]]`

---

## Sources

No new external references were introduced by these scripts; all sources are internal-codebase references (engine, generator, predictor, original test) plus the existing brain memo cross-links above. No update to BIBLIOGRAPHY.md is required.
