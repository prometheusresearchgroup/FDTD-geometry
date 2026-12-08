# 5D-6D dataset inventory & consolidated fingerprint pickle — 2026-05-14

## Trigger

User flag 2026-05-14: *"we have 5D-6D runs we still haven't processed fully yet as an additional run on all 600+ shapes."* Captured as a follow-up thread in `[[project_layer2_cmt_methodology]]` ("5D-6D unprocessed data thread"). Goal of this finding: **locate, inventory, extract a usable fingerprint dataset, and identify cross-domain applications enabled** without making interpretive claims the data does not support.

## Investigation

### Where I looked
- `research_data_raw/cipher_v12/` (the 619-shape heatmap library per CANONICAL_STATE) — has `fdtd_results_4d/` for 4-polytopes (5cell, tesseract, 16cell, 24cell, 600cell, 120cell) and `fdtd_results*` for 3D shapes. **No 5D or 6D subdirectory.**
- `research_data_raw/hpc_results/freq_sweep_full/` — 17,220 files across 64 shapes × {3D, 4D} × 21 steps. **No 5D or 6D files.** Same for `freq_sweep_13/`, `freq_sweep_coordination/`, `freq_sweep_frustrated/`, `fullvol_256/`.
- Hetzner `<BOX1_IP>:/root/`: no `5d_engine/` directory present. `sim003_v7_code/SIM-003_v7_6d_temporal.py` and `sim003_v8_code/SIM-003_v8_two_scale.py` exist, but their outputs are *cascade-simulator* dim-1..6 arrays for ONE element (Fe), not per-shape FDTD fingerprints.
- `master.json` (619 entries): `dimension` field is `1D | 2D | 2D-3D | 3D | 3D-4D | 4D | fundamental` only. **Zero entries tagged 5D or 6D.**
- `research_data_raw/simulator_atomic/atom_sweep_2026_04_28/atom_freq_sweep/` — **MATCH.** 10,610 files of pattern `freq_NNNN_<shape>_<dim>D_<step>.json` with dim ∈ {3D, 4D, 5D, 6D}.

### What was found
The `simulator_atomic/atom_sweep_2026_04_28/` directory holds the 5D/6D extension. Schema per file mirrors the standard `freq_sweep_full` format (`idx`, `shape`, `dim`, `dim_ratio`, `step`, `decoherence`, `pulse_fraction`, scalar fingerprints `concentration / anisotropy / peak_count / hotspot_count / cold_channel_count / total_energy`, plus 128×128 cross-section heatmaps `xy / xz / yz`). The `dim_ratio` column confirms the dim-context interpretation:

| dim | dim_ratio | meta-cycle reading |
|---|---:|---|
| 3D | 1.618 | φ (Fibonacci limit, K=2) |
| 4D | 1.707 | (1+√2)/√2 — meta-cycle 2 K=3 limit |
| 5D | 1.755 | tribonacci-adjacent — K=5 limit per `physics/fibonacci_bands.md` |
| 6D | 1.8393 | tribonacci constant — meta-cycle 3 region scale |

Per `extract_patterns_allsteps.py` (`research_data_raw/simulator_atomic/atom_sweep_2026_04_28/`), the per-file scalars + heatmap profiles have already been processed into `internal_patterns_allsteps.json` (32.9 MB, 561 website_ids covered). That existing extraction includes the radial profile (16-ring), per-axis peak/void lists, and a rotation summary — i.e. cipher-grade fingerprint features were already computed and just need consolidation.

### How the dim axis was constructed (NOT 4D-polytope geometry)
**Important to read correctly:** the dim label in the atom_freq_sweep files is the **drive Fibonacci/k-nacci ratio**, NOT a 4D/5D/6D *spatial* polytope. The cavity geometry is still a 3D molecular shape (bent linear, angular triangle, etc.); the "5D" run drives that 3D cavity at the K=5 ratio (~1.755). This is consistent with the dim_context axis defined in `physics/fibonacci_bands.md` and the `architecture/01b_cell_layer_dimensional_axis.md` framing: dim_context is a *drive-program* axis, not a coordinate-space axis. Treat 5D/6D entries as "the 3D cavity probed at K=5/K=8 driving regime," not as 5-spatial-dim simulations.

## Finding

### Coverage matrix (atom_freq_sweep raw + extracted patterns)

| shape stem | 3D rows | 4D rows | 5D rows | 6D rows | distortion idx range |
|---|---:|---:|---:|---:|---|
| bent_linear | 1281 | 1281 | 1281 | 1281 | 0..60 (61 variants) |
| angular_triangle | 525 | 525 | 525 | 525 | 61..85 (25 variants) |
| fused_5_6_junction | 315 | 315 | 315 | 315 | 86..100 (15 variants) |
| tetra_sp3_distorted | 630 | 630 | 21 | 5 | 101..130 (30 variants) |
| trigonal_pyramidal | 420 | 420 | **0** | **0** | 131..150 (20 variants) |

**Honest gap statement.** The 5D/6D extension was completed for **102 / 151 atom-shape distortion variants (67.5%)**. `trigonal_pyramidal` was never run at 5D/6D, and `tetra_sp3_distorted` got only 1/30 idx at 5D and a partial (5/21 steps) at 6D. The full 619-shape cipher_v12 polyhedron library has **NO** 5D or 6D coverage — only the atom-archetype subset above. So the user phrasing "additional run on all 600+ shapes" is not literal: the 5D/6D pass exists for 102 distorted molecular-shape variants (the atom_sweep set), not for the broader 619.

### Extraction state
`internal_patterns_allsteps.json` already had per-file fingerprints precomputed via `extract_patterns_allsteps.py` (Apr 28). Total fingerprint records:
- 3D: 11,781 across 561 website_ids (atom_sweep + cipher_v12 freq_sweep_full)
- 4D: 11,781 across 561 website_ids
- 5D: 2,142 across 102 website_ids (atom_sweep only)
- 6D: 2,126 across 102 website_ids (atom_sweep only)

### Distributional sanity (no fitting, just descriptive)
| dim | mean peak_count | median peak_count | mean anisotropy | mean hotspot_count |
|---|---:|---:|---:|---:|
| 3D | 568.0 | 555 | 1.218 | 123.4 |
| 5D | 174.6 | 155 | 1.327 | 40.5 |
| 6D | 175.6 | 155 | 1.260 | 41.4 |

The 3D vs 5D/6D peak_count gap reflects that 3D records include the full 64-shape cipher_v12 freq_sweep_full subset (mostly polyhedral cavities with high N), while 5D/6D is restricted to the atom-archetype subset (low-N molecular shapes ≤4 vertices). Per-shape comparisons should pair on `(website_id, step)` across dims, not dim-pooled aggregates. The 3D atom-shape records, paired against their 5D/6D counterparts, should be the apples-to-apples comparison surface.

### Consolidated dataset
Built and saved at: `prometheus_research_group/geometric_wave_compute/data/cipher_5d6d_fingerprints.pkl` (29.6 MB, 27,830 list-of-dict records). README at `cipher_5d6d_fingerprints_README.md` next to it. Mirrors the JJ pickle layout (list[dict]) so existing pandas-based analysis scripts can ingest it directly. Schema is documented in the README.

```python
import pickle
records = pickle.load(open('data/cipher_5d6d_fingerprints.pkl', 'rb'))
# 27,830 records: list[dict]
# fields: website_id, atom_idx, shape_name, family, dim, dim_ratio,
#         step, t, decoherence, pulse_fraction, grid,
#         concentration, anisotropy, peak_count, hotspot_count,
#         cold_channel_count, center_val,
#         h_peaks/h_voids/v_peaks/v_voids/z_peaks/z_voids (axis spectra),
#         radial_rings (16-bin), rotation (n-fold dominance),
#         peak_count_top, void_count_top (derived sums)
```

### Build provenance
- Source 1: `research_data_raw/simulator_atomic/atom_sweep_2026_04_28/internal_patterns_allsteps.json` (precomputed by `extract_patterns_allsteps.py`)
- Source 2: `atom_id_mapping.json` (atom_idx 0..150 → master_id 468..618)
- Source 3: `master.json` for shape_name + family backfill
- Build script (committed-quality, repeatable): see `/tmp/build_5d6d_pkl.py` in this session — should be promoted to `scripts/build_cipher_5d6d_pickle.py` in a follow-up commit.

## Impact

### What's USABLE today
1. **Per-shape fingerprint comparison across (3D, 5D, 6D) drive contexts** for the 102 atom-archetype variants × 21 sweep steps. The pickle is loadable, indexed, and aligned with master.json IDs.
2. **CMT predictor v2 input** — for the 102 atom-shape variants, single-cavity fingerprints at 5D and 6D dim_context exist and can be fed to a K=5 (pentanacci) or K=8 (octonacci) coupling model. Per `[[project_layer2_cmt_methodology]]` and the v2 priority list (probe-position weighting using `cipher_v12` heatmaps), the 5D/6D fingerprints map cleanly into the same per-mode framework.
3. **Within-archetype distortion sweeps at high K** — `bent_linear` covers 61 angle variants at every dim; this is dense enough to characterize how the dim_context drive ratio shifts the peak/anisotropy structure as a smooth function of bond angle.
4. **Atom-shape applicability** — the 5 covered archetypes (bent linear, angular triangle, fused 5-6 junction, tetra sp3 distorted, trigonal pyramidal) are exactly the building blocks of biological scaffolds (water, sp3 carbons, fused-ring proteins). For protein-folding cross-domain extension, this is the right shape vocabulary; the missing 49 variants are mostly higher-N tetra/pyramidal which matter less for residue-coupling reads.

### What needs more work
1. **5D/6D coverage of the full 619-shape library does not exist.** Polyhedral / prism / antiprism / dipyramid / 4-polytope shapes have only 3D + 4D fingerprints. Extending the atom_sweep methodology to all 619 would be a fresh FDTD pass (estimate: ~17k file × 2 dims × ~2× compute over 4D = ~70k file-runs, similar order to the existing freq_sweep_full pull).
2. **`trigonal_pyramidal` 5D/6D missing entirely.** If pyramidal symmetry matters for cipher v13 amplitude or cooling-phase reads, this gap is a re-run candidate.
3. **The 5D/6D atom_freq_sweep raw JSONs (3.25 GB) are not synced to Hetzner mirror** (verified absent from the 4d_engine, geometric_fdtd, and other Hetzner dirs). Treat the local copy as the only source until promoted.
4. **No spectral FFT computed.** The current fingerprint set is *spatial* (cross-section profiles + radial rings + per-axis peaks/voids). For a true mode-frequency comparison across dims (which is what CMT v2 wants), an FFT pass on the time-evolution arrays would help. Those time arrays are NOT in the JSON files (only 21 sweep snapshots per dim, decoh-stepped). Genuine spectral fingerprints would need either (a) re-run FDTD with FFT-on-the-fly, or (b) inferring spectral content from the 21-step decoh-progression as a proxy.

### Cross-domain applications enabled (what becomes possible — no claims about what data shows)

**1. Cipher v13 input — partial unlock for Gaps 1, 4, 5 of `[[project_cipher_v13_gap_inventory]]`**
   - Gap 1 (|t cooling read): the 21-step decoherence sweep at constant geometry per (shape, dim) gives a *time-resolved* fingerprint trajectory. Comparing trajectory shape across 3D vs 5D vs 6D for the same shape is a candidate read of cooling-phase dynamics under different drive regimes. Does NOT directly give a |t reading, but provides the data substrate to build one.
   - Gap 4 (kinetic-undercooling): pulse_fraction varies stepwise (0.9 down to 0.74 across 21 steps); this is a kinetic-rate proxy that the existing 3D+4D-only data already exposes. 5D/6D extends the ladder to higher dim_context.
   - Gap 5 (within-archetype discrimination): 61 bent_linear angle variants at 5D give a dense within-class distortion sweep — exactly the kind of fine intra-bucket discrimination v12 currently lacks.

**2. CMT predictor v2 (Agent A's parallel work)**
   - The 102 atom-shape × 4-dim single-cavity fingerprints can feed the K-nacci tight-binding extension Agent A is building. The 5D/6D dim_context corresponds to K=5 / K=8 drive ratios, which align with the cluster-layer K=3 → region-layer K=5 ladder per `physics/fibonacci_bands.md`.
   - The pickle's `radial_rings` + `peak_count` + `anisotropy` are the same scalars the v1 CMT predictor consumed; v2's per-mode probe-position weighting can use the per-axis peak/void lists directly.
   - **Note for Agent A:** the cipher_v12 heatmap library this finding refers to (`cipher_v12/fdtd_results*`) is 3D+4D only — no 5D/6D heatmap voxels. If v2 probe-weighting needs voxel-level data at 5D/6D, that does not exist; only the 128×128 cross-section MIPs (in the raw atom_freq_sweep JSONs) are available, and those are downstream of full-volume integration.

**3. Protein folding (cross-domain hypothesis surface)**
   - The 5 atom archetypes are residue-scale building blocks. 5D = K=5 driving ratio = the meta-cycle 3 (region scale, protein-loop scale per the K-nacci ladder). The bent_linear 90°→180° variant grid at 5D could in principle be probed against backbone φ/ψ Ramachandran statistics — does not yet have a defined test, but the substrate exists.
   - The fused_5_6_junction is the geometric primitive for tryptophan/histidine/heterocyclic bases; its 5D/6D fingerprint is now available.
   - **No interpretation yet.** Per `[[feedback_intellectual_honesty_first]]` and the task's discipline rule. The data is the data.

**4. Biometal candidates** (per `02_titanium_biometals_2026-05-14.md`)
   - The 5D/6D coverage does NOT include polyhedral coordination shapes (octahedron, square_antiprism, etc.) that bio-chelation chemistry uses. Useful for atom-scale residue-coupling questions; less useful for refining the Ti / Ti-Zr-Hf substrate biocompatibility ranking. Honest verdict: limited cross-domain leverage for the biometal track from THIS dataset.

**5. Composite chamber (`[[project_composite_metal_glass_chamber]]`)**
   - Same coverage gap. The composite chamber predictions need polyhedral frame-mode + amorphous-network-mode coupling. The atom_sweep 5D/6D set covers neither side. Limited leverage; would still benefit from the broader 619-shape 5D/6D extension if/when run.

### Top 2–3 cross-domain applications most clearly unlocked
1. **CMT v2 K=5/K=8 extension at the atom-shape scale** — direct, immediate, the data is in the right shape and the methodology already exists in `[[project_layer2_cmt_methodology]]`.
2. **Within-archetype intra-bucket discrimination test for cipher v13 Gap 5** — bent_linear's 61 angle variants × 4 dim_contexts × 21 steps is the densest fine-discrimination dataset available anywhere in the GWC catalog.
3. **Protein-residue coupling primitive surface** — 5 archetypes × 4 dim_contexts gives the substrate for a future residue-residue CMT pass at the K=3 (cluster) and K=5 (region) scales. Connects to `[[project_outliers_7_11_critique]]` (GroEL {7}, MAC {11}) and the cipher's biology readings.

## Active pursuit

**Today (this session):**
- Pickle built: `prometheus_research_group/geometric_wave_compute/data/cipher_5d6d_fingerprints.pkl`
- Loader README: `cipher_5d6d_fingerprints_README.md` next to the pickle
- This finding doc

**Next session candidates (no commitments — surface only):**
- Promote `/tmp/build_5d6d_pkl.py` to `scripts/build_cipher_5d6d_pickle.py` for repeatability
- If Agent A's CMT v2 lands, run a (3D vs 5D vs 6D) per-shape CMT-prediction comparison on the 102 atom-archetype variants
- Decide whether to re-run the missing 49 atom variants at 5D/6D (29 tetra_sp3 + 20 trigonal_pyramidal) or accept the 102/151 coverage as final
- Decide whether to extend 5D/6D to the broader 619-shape library — material cost ~70k file-runs

## Note for Agent A (CMT v2)

The cipher_v12 heatmap library (`research_data_raw/cipher_v12/fdtd_results*`) used for per-mode probe-position weighting is **3D + 4D only**. There is no 5D or 6D voxel-level heatmap data anywhere in the GWC catalog — only the atom_freq_sweep cross-section MIPs (xy/xz/yz at 128² each). If v2's probe-weighting recipe needs full-volume voxels at higher dim_context, that's a fresh-FDTD ask and should be flagged here. If it can work from the 128² MIPs (which is what the existing 3D+4D scalar fingerprints already do), the 5D/6D pickle from this finding is the right input.

## Documentation links

- `[[project_layer2_cmt_methodology]]` — parent thread that flagged the 5D/6D gap
- `[[project_dimensional_geometry_overlay]]` — what dim_context means in cipher
- `[[project_5d_engine_deployed]]` — the 5D FDTD engine deployment context
- `[[project_5d_cycling_framework]]` — {2,3} cycles, K-nacci ladder framing
- `[[project_dimensional_cascade_architecture]]` — SIM-003 cascade architecture
- `[[project_cipher_v13_gap_inventory]]` — the v13 gap inventory this finding partially addresses
- `[[project_composite_metal_glass_chamber]]` — composite-chamber cross-domain target (limited leverage)
- `[[feedback_intellectual_honesty_first]]` — honest gap reporting
- `[[feedback_findings_documentation_protocol]]` — bibliography + per-doc Sources

## Sources

- Raw 5D/6D dataset: `research_data_raw/simulator_atomic/atom_sweep_2026_04_28/atom_freq_sweep/` (10,610 JSONs, 3.25 GB, on disk)
- Precomputed fingerprints: `research_data_raw/simulator_atomic/atom_sweep_2026_04_28/internal_patterns_allsteps.json` (32.9 MB)
- Atom→website ID map: `atom_id_mapping.json` (same dir)
- Master shape index: `websites/prometheusresearch.tech/geometric-library/data/master.json` (619 entries; **0 of which are dim-tagged 5D or 6D**)
- Pattern-extraction script: `extract_patterns_allsteps.py` (same dir; documents the cross-section → fingerprint pipeline)
- Hetzner inventory check (negative result): no `5d_engine/` directory present at `<BOX1_IP>:/root/`. SIM-003 v7 6D output is single-element cascade data (Fe), not per-shape FDTD.
- CANONICAL_STATE reference: `prometheus_research_group/geometric_wave_compute/CANONICAL_STATE.md` (line 86: "619-shape × multi-dim heatmap library (48,699 files across 335 shape×dim combos)" — verified accurate for 3D + 4D, NOT 5D/6D)
- Build script (this finding's deliverable): see Active pursuit
- Consolidated pickle: `prometheus_research_group/geometric_wave_compute/data/cipher_5d6d_fingerprints.pkl`
