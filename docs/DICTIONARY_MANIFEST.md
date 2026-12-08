# Cipher v12 Fingerprint Dictionary — Manifest

**Created 2026-05-22.** This directory IS the GWC compiler's cell-layer
cost-model lookup table (`geometric_wave_compute/COMPILER_INTERFACE.md` §10).
This manifest is the schema spec the compiler's indexer needs.

## Total: 24,427 files, 16 subfolders

(Corrects the previously-cited "48,699 files / 335 shape×dim combos" — stale.)

## Subfolder roles

**Dictionary tiers** (the actual lookup table — index these):

| Subfolder | Files | Dim | Notes |
|---|---|---|---|
| `fdtd_results/` | 211 | 3D | Base 3D heatmap library — raw FDTD schema |
| `fdtd_results_4d/` | 49 | 4D | 4-polytopes (5-cell…600-cell), 8 rotations each |
| `fdtd_results_5d_box2/` | 10,472 | 5D | **The real 5D tier** (drive0/1/2 per shape) |
| `fdtd_results_6d_box2/` | 10,464 | 6D | **The real 6D tier** |

**⚠ Naming trap:** `fdtd_results_5d/` (8 files) and `fdtd_results_6d/` (8 files)
are **1-shape placeholder stubs** — NOT the 5D/6D data. The canonical 5D/6D
tiers are the `*_box2` folders. Treat the non-box2 `_5d`/`_6d` as deprecated.

**Variant experiments** (NOT lookup tiers — do not index as the base dictionary):

| Subfolder | Files | What it is |
|---|---|---|
| `fdtd_results_pulsed/` | 425 | pulsed-drive variant |
| `fdtd_results_rotational/` | 425 | rotational-drive variant |
| `fdtd_results_mismatch/` | 532 | geometry-dim ≠ frequency-dim cross runs |
| `fdtd_results_phase2/` | 167 | phase-2 variant runs |
| `fdtd_results_t13_pilot/` | 1,596 | T-13 pilot — derived_fingerprint schema |
| `fdtd_results_t13/` | 14 | T-13 sweep stub |
| `fdtd_time_fixed/` | 14 | time-fixed variant (13 shapes) |
| `fdtd_hires_13` / `_128` / `_192` | 14 each | hi-res spot-check — only 13 shapes, NOT the full catalog |

## Two file schemas

1. **Raw FDTD** (e.g. `fdtd_results/fdtd_001_triangle.json`, ~160 KB):
   `idx, name, topology, N_verts, status, stats{max,mean,std,concentration},
   cross_sections{xy,xz}` — `cross_sections` are large nested heatmap arrays;
   **no spectral peaks.**

2. **Derived fingerprint** (e.g. `*_t13*/derived_fingerprint_*.json`):
   `id, topology, drive_label, drive_idx, decoh_idx,
   peaks_top5[{freq_hz,magnitude,bin}], stokes_summary, poynting_summary,
   n_probes, n_freq, f_drive_hz, engine` — has peaks/Stokes, **no heatmap.**

A cost model needs a documented join between the two, or must pick one.

## ⚠ Load-bearing caveat — drive-harmonic contamination

`peaks_top5` frequencies are **integer multiples of the drive frequency**, not
cavity eigenmodes (findings 61/75). Any cost model indexing peak *positions*
reads the drive back to itself. Match on **relative magnitudes / Stokes
coupling / the true eigenmodes in `../../../prometheus_research_group/geometric_wave_compute/cipher_v12/cavity_eigenfrequencies.json`** — never on `peaks_top5` positions.

## Drive-frequency labels

`{3D = 1.50, 4D = 2.76, 5D = 2.95, 6D = 2.99} GHz` (finding 75).

## Cipher version note

Band assignment uses the **cipher v12.5** CN→band rule (validated 88.6% on its
native domain; hi-sphericity CN≥7 bucket fails at 3.8% — flag those operations
low-confidence). For the broader cipher framework, **cipher v13** is the current
primary version — see `geometric_wave_compute/cipher_v13/`. v12.5 stays canonical
for atomic-symmetry/shape classification; v13 owns the nuclear/quark/EWK/
group-theoretic extensions.
