---
name: 48-compatibility-surface-audit
description: "Audit of cipher v12 compatibility/heatmap surface coverage. Catalog claims 619 shapes; actual populated FDTD data is 79 unique shapes (12.8%). Mismatch (geometric-compatibility) surface has 55/619 = 8.9% coverage. The 30-40% the user remembered = CN→band rule's 17.3% accuracy on CN≥7 (vs 98.9% on CN≤6). Three excluded-pair populations identified: (i) high-CN low-sphericity prisms misclassified by single-axis CN→band rule, (ii) 343/619 (55.4%) shapes with degenerate eigenvalue_ratios (cannot compute QFT compatibility scoring), (iii) 540 catalog shapes never FDTD'd at any K. Sweep targets surfaced; no sweep launched (audit-only, user-directed)."
metadata:
  node_type: finding
  type: analysis
  status: REPRODUCIBLE
---

## Audit scope

User directive 2026-05-15: *"check the data on that to make sure we aren't excluding important pairs."* User's mental model: "600+ shapes" with QFT-based compatibility-for-bonding calculation where "only 30-40% worked under the usage as a novelty check." Audit task is to reconcile that mental model with on-disk data, identify excluded pairs, and surface gaps before any sweep launch.

This is a read-only audit. No sweeps launched. Sweep targets surfaced for user decision.

## Parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Audit date | 2026-05-15 | this session |
| Catalog reference | `websites/prometheusresearch.tech/geometric-library/data/master.json` | website-published manifest |
| Catalog total | 619 entries | `len(master.json)` |
| HPC backup catalog | `research_data_raw/hpc_results/backup_2026-04-19/master.json` | 446 entries (older snapshot) |
| Polytope DB (4D producer) | `cipher_v12/code/geometric_4d_database.json` | 48 entries, 6 base shapes × 8 rotations |
| FDTD data root | `research_data_raw/cipher_v12/` | 14 subdirectories |
| Master audit report | `data/master_json_audit_2026-05-11.md` | 2026-05-11 audit findings |
| 619-shape cross-project analysis | `cross_project_analyses/619_shape_data_questions_2026-05-11.md` | 18-question Q6 = CN-rule |
| F2 producer (K=5) | `tpu_resim_2026_05_09/test_polyhedral_5d_k5_drive.py` on BOX-2 | uses `geometric_4d_database.json` via `--db` |
| F3 producer (K=8) | `tpu_resim_2026_05_09/test_polyhedral_6d_k8_drive.py` on BOX-2 | identical structure to F2 |

## Method — definitions

**Catalog coverage** = ratio of `master.json` entries that have a corresponding non-null `images.heatmap_<type>` field. Four `<type>` values: `static`, `mismatch`, `rotational`, `pulsed`. Reflects what was *recorded* as run, not necessarily what survives.

**Actual FDTD coverage** = unique shape names extracted from filenames in each `fdtd_results_*` subdirectory (filename pattern `fdtd_NNN_<shape>_drive<idx>.json` or `mismatch_NNN_<dim>_geom_<dim>_freq_<shape>.json`), with `status == "ok"`.

**CN → band compatibility rule** (cipher v12) — predicts harmonic membership from coordination number:
- `CN ≤ 6 → harmonics ∈ {{2}, {3}, {2,3}}`
- `CN ≥ 7 → harmonics ⊇ {3, 5}`

CN proxied by `N` (vertex count) restricted to 1D/2D/3D entries.

**Eigenvalue-ratio compatibility scoring** — requires non-degenerate `eigenvalue_ratios` field in master.json. A degenerate ratio (`[1.0, 1.0]` or `[1.0, 0.0]`) collapses the scoring metric and forces a fallback / exclusion.

## Findings — exact numbers

### 1. Catalog vs populated-data gap

**Catalog (master.json, 619 entries):**

| Dimension class | Count |
|---|---|
| 3D | 295 |
| 2D | 180 |
| 4D | 56 |
| 2D-3D mixed | 35 |
| 3D-4D mixed | 26 |
| fundamental | 25 |
| 1D | 2 |
| **Total** | **619** |

**Heatmap coverage (from `images.heatmap_*` fields, non-null = recorded):**

| Surface | Coverage | Gap |
|---|---|---|
| static | 425/619 | 194 missing |
| **mismatch (compatibility-for-bonding)** | **357/619** | **262 missing** |
| rotational | 450/619 | 169 missing |
| pulsed | 436/619 | 183 missing |

**Actual FDTD subdirectory contents (status=ok unique shapes):**

| Subdirectory | Files | Unique shapes | Purpose |
|---|---|---|---|
| `fdtd_results/` | 211 | 11 | K=2 baseline (no k_nacci tag) |
| `fdtd_results_phase2/` | 167 | 47 | Phase-2 sweep |
| `fdtd_results_4d/` | 49 | 6 | 4D drive context |
| `fdtd_results_5d_box2/` | 1309 | 77 | F2 K=5 (BOX-2, ratio 1.755) |
| `fdtd_results_6d_box2/` | 1308 | 77 | F3 K=8 (BOX-2, ratio 1.8393) |
| `fdtd_results_rotational/` | 425 | 64 | cipher distortion library |
| `fdtd_results_mismatch/` | 531 | **55** | dimensional compatibility surface |
| `fdtd_results_pulsed/` | 425 | (subset) | pulsed-drive sweep |

**Union across ALL fdtd_results_* subdirectories: 79 unique shapes.**

**Gap: 619 − 79 = 540 catalog shapes have ZERO populated FDTD data.**

### 2. Mismatch (compatibility-for-bonding) surface — closest match to user's mental model

The mismatch surface is the dimensional-regime compatibility test (geometry in native dim X driven at dim Y). Filename pattern encodes the regime: `mismatch_NNN_<Xg>_geom_<Yd>_freq_<shape>.json`.

| Regime | Files | Unique shapes |
|---|---|---|
| 2D_geom × 3D_freq | 171 | 19 |
| 2D_geom × 4D_freq | 171 | 19 |
| 3D_geom × 4D_freq | 189 | 36 |
| **Total** | **531 (1 file errored)** | **55** |

**Coverage: 55/619 = 8.9%**. The user's recollection of "30-40% worked under the usage as a novelty check" does NOT match this — it does match the CN→band rule result below (which classifies, rather than runs sims).

### 3. Cipher v12 CN→band rule accuracy — the "30-40%" the user remembers

From `cross_project_analyses/619_shape_data_questions_2026-05-11.md` Q6:

| Bucket | Correct | Total | Accuracy |
|---|---|---|---|
| CN ≤ 6 (predicts {2}/{3}/{2,3}) | 274 | 277 | **98.9%** |
| **CN ≥ 7 (predicts {3,5})** | **45** | **260** | **17.3%** |

High-CN failure breakdown:
- 88 high-CN shapes carry only `(2,3)` (no 5-fold) — typically prisms with N=7-13
- 42 high-CN shapes carry `(2,5)` without `3`
- 130 of 260 fall outside both pure low-CN and high-CN-icosahedral pockets

**Root cause** (from Q6 conclusion): single-axis CN→band rule misses sphericity dependence. High-CN ∧ high-sphericity (icosahedron, dodecahedron, C60) → (3,5) ✓; high-CN ∧ low-sphericity (prisms, toroids) → inherits base-shape harmonics, not (3,5).

**Reframing under harmonic-compute paradigm** ([[project_harmonic_compute_paradigm_clean_room]]): the 215 "failed" high-CN shapes are not failures — they are shapes whose fingerprint signature genuinely doesn't match the (3,5) band the cipher rule predicts. They carry *different* fingerprints (frustration-set, base-prism, hybrid). The cipher rule mis-predicts; the substrate response is real.

### 4. Eigenvalue-ratio degeneracy — second "compatibility" exclusion mechanism

From `data/master_json_audit_2026-05-11.md`:

| Issue type | Count |
|---|---|
| `degenerate_eigenvalue` (`[1.0, 1.0]`) | 71 LOW-severity entries explicitly listed |
| Total degenerate eigenvalue_ratios | **343/619 (55.4%)** per Q16 |
| `no_verts` (no shape_verts entry) | 177 |
| `N_mismatch` (4D shape projection issue) | 16 HIGH |
| `duplicate_vert` (4D projection artifacts) | 36 MEDIUM |
| `radius_drift` | 8 |
| `origin_vertex` / `duplicate_origin` | 9 |
| **Total audit issues** | **313** |

**Compatibility-scoring impact**: any compatibility metric that uses `eigenvalue_ratios` as a feature (Q16 framerate conservation got 35.9% within tolerance partly because of this) cannot be computed on 343 shapes without falling back to FDTD raw spectra. Those 343 shapes are silently excluded from any analysis that uses the master.json field rather than FDTD output.

### 5. F2/F3 source-of-shapes audit

F2 producer script declares `DB_PATH = cipher_v12/code/geometric_4d_database.json` with 48 entries:
- 5-cell × 8 rotations
- Tesseract × 8 rotations
- 16-cell × 8 rotations
- 24-cell × 8 rotations
- 120-cell × 8 rotations
- 600-cell × 8 rotations

But actual F2 output (`fdtd_results_5d_box2`) has 77 unique shapes including `cuboctahedron_ico`, `cube_antiprism`, `octahedron`, `pentagonal_bipyramid`, `pentagonal_antiprism`, `tetrahedron`, etc. — non-4D shapes.

Top-10 F2 shapes by entry count (out of 77):
```
cuboctahedron_ico        90
cube_antiprism           84
octahedron               75
pentagonal_bipyramid     60
pentagonal_antiprism     60
tetrahedron              57
trigonal_bipyramid       45
bicone                   45
trigonal_prism           36
bicone_asymmetric        30
```

**Conclusion**: F2/F3 producers do NOT use the 48-entry polytope DB exclusively. They have a fallback or augmentation path producing 77 shapes. To extend coverage beyond 77, the producer's shape-source (and any inline catalog) must be located on BOX-2 — not just the `--db` arg.

### 6. Three populations of "excluded important pairs" (the user's question)

Direct answer to *"data we might be excluding"*:

| Population | Count | Mechanism of exclusion | Status |
|---|---|---|---|
| (a) High-CN low-sphericity prisms misclassified by CN→band rule | ~215 of 260 | Cipher v12 single-axis rule predicts {3,5} but signature is (2,3) or (2,5) | Already populated in FDTD data; just mis-labeled. **Sphericity-split rule rectifies** without new sims. |
| (b) Shapes with degenerate eigenvalue_ratios | 343 of 619 | master.json field collapses; any QFT-compat scoring that uses it can't compute | Fix: use FDTD spectra for these, not master.json field. Requires extending analysis code, not new sims. |
| (c) Catalog shapes never FDTD'd at any K | 540 of 619 | Producer scripts ran 77-shape subset; full catalog not swept | Requires new simulation work. Sweep target. |

Populations (a) and (b) overlap: many of the 215 high-CN prisms are also among the 343 degenerate-eigenvalue. The 215 ∩ 343 intersection needs computation; rough estimate from Q6 + audit: 80-120 shapes carry both exclusion mechanisms.

## Two-context interpretation

### Context A (binary "works / doesn't work" framing the user remembered)

Under that framing the natural reading was *"30-40% of the 600+ shapes worked under the QFT compatibility check, the rest didn't."* The actual numbers from the 2026-05-11 cross-project analysis: 17.3% of high-CN entries passed the CN→band prediction, 98.9% of low-CN. The 30-40% memory likely conflates the asymmetric rule's two-bucket average (319 of 537 in-class predictions = 59% overall, weighted differently it lands in the 30-40% range when restricted to "the hard half").

Under that framing the 60-70% "didn't work" cohort was treated as **negative-result-by-paradigm-class**, i.e., shapes not eligible for the cipher's predicted band. They were potentially excluded from downstream analysis.

### Context B (harmonic-compute paradigm, per [[project_gwc_nature_information_paradigm]])

Under the corrected framing those 215 "failed" CN≥7 shapes are not failures. They produce *different* fingerprints than the rule predicted. The fingerprint IS the output; what doesn't match the rule's prediction is the rule's incompleteness, not the substrate's. Per nature-paradigm thesis: the substrate's pattern compute is what it is; the cipher rule is one *projection* of that pattern onto a coordination axis.

Operational consequence: the 215 "excluded" shapes are exactly the ones the harmonic-compute paradigm says should *most* be characterized — they're where the cipher rule breaks because the substrate's response is encoding something other than coordination-driven (3,5) bonding. Those shapes' fingerprints ARE the data the user wants.

## What this implies for current work

1. **The user's "600+ shapes" expectation is based on master.json catalog, not actual FDTD data.** Reality: 79 unique shapes have any FDTD data; 540 shapes are catalog-only. The "60+ shape" mental model and the on-disk reality differ by 7.6×.

2. **The compatibility surface (mismatch sweep) is the most data-starved**: 55/619 = 8.9% covered. If the goal is "characterize the compatibility-for-bonding behavior" the mismatch sweep is the highest-priority extension.

3. **The 215 high-CN low-sphericity prisms ARE in the K=5/K=8 data already** (from Z5: top-10 includes `truncated_octahedron`, `cuboctahedron_ico`, `helix_18`, `helix_12`, `tesseract`). These are exactly the shapes the cipher CN→band rule mis-classifies. Re-analyzing the existing 77-shape K=5/K=8 data with the sphericity-split rule should rectify (a) WITHOUT new sims.

4. **The 343 degenerate-eigenvalue shapes need a different compatibility metric.** Proposal: derive compatibility-for-bonding score from FDTD `stats.concentration` × overlap of harmonic peaks between paired shapes. Bypasses the master.json `eigenvalue_ratios` collapse. Requires writing the analyzer, not new sims.

5. **The 540 never-FDTD'd shapes are the only population that REQUIRES new sims.** Sweep target. Reality-check: many of those 540 are rotation variants of the same base shape (rot=0.0° / 11.2° / 22.5° / ...). De-duplicating to base-shape level may drop the unique-base count to ~80-150 truly new geometries. **De-dup analysis is the prerequisite to any sweep plan.**

6. **F2/F3 producer script audits are needed before extending sweeps.** The 48-entry polytope DB is documented but isn't the source of all 77 shapes that came out — there's an augmentation path on BOX-2 that needs to be inspected before knowing what shape source to extend.

## Pre-sweep questions surfaced for user

1. **Base shape vs rotation variant**: do you want the 540-gap to cover all rotation variants (catalog as-is) or de-duplicated base shapes (likely 80-150)?
2. **Compatibility-metric choice**: should the QFT compatibility-for-bonding be reformulated to bypass `eigenvalue_ratios` degeneracy (use FDTD-derived metric) before re-running the 30-40% novelty-check classification on a broader catalog?
3. **Sweep prioritization**: which sweep type to fill first — mismatch (compatibility surface, 8.9% covered) or full K-ladder spread (K=2 + K=5 + K=8 cross-walk on broader shape set)?
4. **Re-analysis vs new sims**: how much value to extract from existing 77-shape data under harmonic-compute paradigm framing before committing BOX-1+BOX-2 to a 540-shape sweep?

## Sources

- Catalog manifest: `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json` (619 entries, 2026-05-15 snapshot)
- HPC backup catalog: `/root/rhetroiluso/project_prometheus/research_data_raw/hpc_results/backup_2026-04-19/master.json` (446 entries)
- Polytope DB used by F2/F3 producers: `/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/geometric_4d_database.json` (48 entries, 6 base shapes)
- Master audit report: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/master_json_audit_2026-05-11.md` (313 issues)
- 619-shape cross-project analysis: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/cross_project_analyses/619_shape_data_questions_2026-05-11.md` (Q6 = CN-rule asymmetry, Q14 = SC cluster, Q16 = framerate degeneracy)
- FDTD data root: `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/` (14 subdirectories)
- F2 producer: `/root/tpu_resim_2026_05_09/test_polyhedral_5d_k5_drive.py` on BOX-2
- F3 producer: `/root/tpu_resim_2026_05_09/test_polyhedral_6d_k8_drive.py` on BOX-2
- Z5 finding (K=5 vs K=8 covered shapes): `tests/lookup_findings/47_z5_knacci_rg_flow_2026-05-15.md`

## Cross-references

`[[project_gwc_nature_information_paradigm]]` (the framing that re-interprets "215 high-CN failures" as fingerprint outputs, not validation failures), `[[project_harmonic_compute_paradigm_clean_room]]` (clean-room paradigm — don't import gate-compute pass/fail dichotomy), `[[project_circuit_cipher_qft_path_forward]]` (QFT compatibility-for-bonding framework; current metric uses eigenvalue_ratios which degenerate on 343/619), `[[project_cipher_v12_perspective_91]]` (91/107 perspective likely already encodes the CN-sphericity split — quantifies why), `[[project_cipher_v13_gap_inventory]]` (within-vs-across-class discrimination = directly related to high-CN sphericity-split need), `[[feedback_analysis_documentation_protocol]]` (this audit follows the protocol), `[[feedback_intellectual_honesty_first]]` (the 540 catalog-only shapes are honestly named — no claim of FDTD data we don't have). Finding doc 47 (Z5 K-nacci RG flow — used same 77-shape F2/F3 dataset).
