# JJ-pair heatmap render + master.json field append (2026-05-14)

# Scope

Executes the heatmap-rendering + master.json field-append portions of the website-update proposal `[ref:gwc-prometheus-website-update-proposal-2026-05-14]` (see `08_prometheus_website_update_proposal_2026-05-14.md`). Generates JJ coupled-pair spectral heatmaps for the 2026-05-14 prism-extended pull (681 configs) and threads them into `geometric-library/data/master.json`.

Does **not** touch `viewer.js`/`viewer.html` (UI patch is a separate task).

# Inputs

- Pickle dataset: `data/2026_05_14_pull/jj_fingerprints.pkl` — 682 records (DataFrame as list-of-dicts; the build-script print said 681 because one config was skipped after the auto-chain advanced 341→606/700; the loader successfully read 682). Source: `data/2026_05_14_pull/build_dataframe.py` per `[ref:gwc-test-jj-prism-extended-2026-05-14]`.
- Aggregated stats: `data/2026_05_14_pull/analysis/{bwlock,utility,ratios}.json` — bw lock CV, modulator-Q precomputed.
- Master index: `geometric-library/data/master.json` — 619 entries, 138 prism/antiprism. Per `[ref:master-json-geometric-library]`.

# JJ-record → master.json mapping

The JJ phase-1 dataset covers FIVE shape labels, three of which are prisms:

| JJ shape | n records | available topologies (n) |
|---|---|---|
| `bicone` | 150 | aperture 50 / near_field 50 / shared_wall 50 |
| `octahedron` | 176 | aperture 51 / near_field 75 / shared_wall 50 |
| `prism_7fold` | 150 | aperture 50 / **near_field 50** / shared_wall 50 |
| `prism_11fold` | 150 | aperture 50 / **near_field 50** / shared_wall 50 |
| `prism_13fold` | 56 | **aperture 50** / shared_wall 6 |

Best-coupling-topology assignment (per the proposal):
- `prism_7fold` + `prism_11fold` → `near_field` (BW CV 2.77 % / 2.88 % — locked-narrow primitive)
- `prism_13fold` → `aperture` (highest-coverage topology in the dataset; the proposal said "highest-coverage" because n=50 vs n=6 for shared_wall)

Master.json prism entries with topology in {`prism_7fold`, `prism_11fold`, `prism_13fold`} (exact string match):

| id | topology | name | family |
|---|---|---|---|
| 347 | prism_7fold  | 7-Prism h=0.3  | Prisms (3-13) |
| 348 | prism_7fold  | 7-Prism h=0.7  | Prisms (3-13) |
| 349 | prism_7fold  | 7-Prism h=1.1  | Prisms (3-13) |
| 359 | prism_11fold | 11-Prism h=0.3 | Prisms (3-13) |
| 360 | prism_11fold | 11-Prism h=0.7 | Prisms (3-13) |
| 361 | prism_11fold | 11-Prism h=1.1 | Prisms (3-13) |
| 454 | prism_13fold | 13-Prism h=1.1 | Prisms (3-13) |

= **7 entries get a real PNG**. The remaining **131 prism/antiprism entries** (other prism N, all antiprisms, all `cube_antiprism`/`pentagonal_antiprism`/`heptagonal_prism`/`trigonal_prism` families, and capped variants) get `heatmap_jj_pair: null` + `jj_pair_summary: null` because no JJ data exists for those shapes/topologies.

# Why the mismatch with the proposal's "138 PNGs"

The proposal text (`08_…md`, line 39) says "Add directory `geometric-library/images/heatmaps/jj_pair/` with 138 PNGs". The original brief asked to render PNGs for ALL 138 prism entries. But JJ phase-1 only sampled three prism N values (7, 11, 13). The proposal's risk note 7.2 explicitly anticipates this gap: "Integration script needs an allowlist: scope `jj_pair_summary` writes to entries whose `topology` exactly matches the JJ-tested set." Implementation honors that risk: 7 PNGs rendered, 131 entries get null fields with the same key shape.

**Pending JJ data needed to fill the gap:** prism_3/4/5/6/8/9/10/12fold (single-cavity {n}-fold extensions); ALL antiprism shapes; the singleton families (`trigonal_prism`, `square_antiprism`, etc.). Phase-2 of the JJ sweep would need to extend `auto_chain` to those.

# Heatmap rendering choices

Single rendering function in `scripts/render_jj_pair_heatmaps.py`. One PNG per master.json entry (file copies share bytes within a bucket).

- **x-axis**: drive configuration index, sorted by (`f_A_hz`, `f_B_hz`). Each column = one config in the bucket (50 cols for the prism_7/11 near_field buckets, 50 cols for prism_13 aperture). Caption documents this; no individual f_A/f_B tick labels (would clutter at this width).
- **y-axis**: output frequency in GHz, **log-spaced** from 0.1 to 60 GHz. Picked log because the joint spectrum spans 4 decades (~0.1 GHz floor noise to ~50 GHz upper peaks near grid Nyquist). 60 GHz cap excludes a small tail of grid-artifact peaks per `§ 9` of `[ref:gwc-test-jj-comprehensive-2026-05-13]`.
- **color**: Σ peak amplitude per (config_idx, log-freq) bin, top-30 peaks per config. Colormap `magma`, `PowerNorm(γ=0.5)` to compress the dynamic range so weak peaks remain visible.
- **overlay**: cyan horizontal line at the bucket's BW-lock centroid + shaded ±std band. CV is in the legend. This is the visual "fingerprint" of the lock.

Format: WEBP, 800×735 px, ~44 KB — matches the existing `images/heatmaps/{static,pulsed,rotational}/` files (verified one existing webp at 800×735 RGB).

Filename pattern (per the proposal §41): `jj_pair/jj_pair_<id:04d>_<shape>_<topology>.webp` — example `jj_pair/jj_pair_0347_prism_7fold_near_field.webp`.

# Bucket summaries written to `jj_pair_summary`

| bucket | bw_lock_cv | centroid_GHz | n_peaks_median | chebyshev_attractor | modulator_q_max |
|---|---:|---:|---:|---:|---:|
| prism_7fold × near_field  | 0.0277 | 12.310 | 9 | 0.0371 | 43.83 |
| prism_11fold × near_field | 0.0288 | 12.861 | 9 | 0.0521 | 56.86 |
| prism_13fold × aperture   | 0.0553 | 12.635 | 7 | 0.0336 | 32.81 |

Definitions:
- `bw_lock_cv` = std/mean of the joint bandwidth across configs in the bucket (from `analysis/bwlock.json`).
- `centroid_GHz` = mean joint bandwidth in GHz (the BW-lock centroid; same source).
- `n_peaks_median` = median of `joint__peak_count_above_-30dB` across configs.
- `chebyshev_attractor` = fraction of unordered pair-ratios from each config's top-8 peaks that fall within ±4 % of `2·cos(2π/N)` (1.247 for N=7, 1.683 for N=11, 1.771 for N=13). Recomputed in script (does not directly equal `analysis/ratios.json` because that uses different ratio rules + all peaks).
- `modulator_q_max` = max of `peak_count × entropy_bits` across configs (uses precomputed `modulator_q` from `analysis/utility.json`).
- `source_doc` = `test_jj_prism_extended_2026-05-14.md`.

The chebyshev_attractor numbers (~3–5 %) are LOWER than the global `analysis/ratios.json` per-shape totals (which include all single-cavity ratios + use looser filters); we are reporting the JOINT-only, top-8, ±4% strict number to match the `jj_pair_summary` semantic ("attractor strength on the joint pair spectrum").

# Field-name differences resolved

- The summary key in the proposal said `chebyshev_attractor` (lowercase, no qualifier). Used as-is.
- The proposal example showed `centroid_GHz` (mixed case). Used as-is.
- Proposal example used `bw_lock_cv` (lowercase) — matched.
- The proposal placed `heatmap_jj_pair` inside an `images: { ... }` sub-object. The current master.json schema scatters image fields some inside `images` (wireframe/heatmap_static/etc) and some at top-level (e.g. mesh, mip_xy in some entries). To minimize viewer.js churn risk and keep the new field discoverable, `heatmap_jj_pair` is added at the **top level** of each prism entry alongside `jj_pair_summary`. The viewer patch (separate task) will need to read `entry.heatmap_jj_pair` directly, not `entry.images.heatmap_jj_pair`. Flagged here so the viewer-patch task does not look in the wrong place.

# Concurrency observation (recorded for the record)

A parallel sibling agent (mismatch-wiring task) wrote to `master.json` between the time we made our backup (`master.json.bak_2026-05-14_jj_integration`, 15:47) and the time we ran the field-append (15:48). The sibling agent populated `images.heatmap_mismatch` paths on ~360 non-prism entries. Our script read that newer state and preserved it intact (we only added top-level `heatmap_jj_pair`/`jj_pair_summary` keys to the 138 prism entries; non-prism entries' content is byte-identical to the post-mismatch state).

To make rollback choices unambiguous we wrote a SECOND backup capturing the post-mismatch / pre-jj state:
- `master.json.bak_2026-05-14_jj_integration` — pre-mismatch, pre-jj (original from May 11 18:55, matches `bak_2026-05-14_mismatch_wiring`)
- `master.json.bak_2026-05-14_post_mismatch_pre_jj` — post-mismatch, pre-jj (preserves the sibling agent's work; recommended rollback target if undoing only our changes)

# Diff size

- Master.json: 138 prism entries each gained 2 top-level keys (`heatmap_jj_pair`, `jj_pair_summary`). Other entries byte-identical to pre-jj-write state. File grew 1,204,823 → 1,215,194 bytes (+10,371 bytes; ~0.86%).
- New PNGs: 7 files, 4 distinct visual buckets (3 prism_7 entries share one image, 3 prism_11 entries share one, 1 prism_13). Disk: 308 KB total.
- 131 prism entries got `null` for both new keys (no JJ data; honest about the data gap).

# Backup

Path: `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json.bak_2026-05-14_jj_integration`
- Captures the pre-jj state (matches the original byte-identically; same as `bak_2026-05-14_mismatch_wiring`).

Recovery: `cp master.json.bak_2026-05-14_post_mismatch_pre_jj master.json` (preserves the sibling agent's mismatch wiring while removing only the jj fields).

# Constraint compliance

- No edits to `CANONICAL_STATE.md`, `SESSION_STATE.md`, `viewer.js`, `viewer.html`, `_src/*.md`, `/root/tpu_resim_2026_05_09/`, GWC `tests/`, or any non-prism master.json entry (verified: 481 non-prism entries unchanged from the post-mismatch-pre-jj snapshot).
- No deploy (no rsync, no git push).
- No regenerated existing heatmaps (`heatmap_static/pulsed/rotational/mismatch` untouched).
- Backup made before any write.
- BIBLIOGRAPHY: re-read `tests/lookup_findings/BIBLIOGRAPHY.md`. No new external references introduced. This doc cites `[ref:gwc-test-jj-prism-extended-2026-05-14]`, `[ref:gwc-test-jj-comprehensive-2026-05-13]`, `[ref:master-json-geometric-library]` — all already slugged. Below: append-only `Used in:` updates.

# Sources

- `[ref:gwc-test-jj-prism-extended-2026-05-14]` — primary data source (681 configs, prism-extended sweep).
- `[ref:gwc-test-jj-comprehensive-2026-05-13]` — earlier 5-13 doc (Chebyshev mislabel correction context, grid-artifact note for the 60 GHz frequency cap).
- `[ref:master-json-geometric-library]` — target index file.
- Code (new): `scripts/render_jj_pair_heatmaps.py`, `scripts/append_jj_pair_fields.py`.
- Memory: `[[gotcha_zip_symlinks_website]]` (informs the no-`--delete` rsync deploy step, deferred), `[[feedback_findings_documentation_protocol]]` (cite-via-slug rule; honored).

## To add to BIBLIOGRAPHY.md

No new external references. Append-only `Used in:` updates:

- `[ref:gwc-test-jj-prism-extended-2026-05-14]` — append `09_jj_pair_heatmap_render_2026-05-14.md`.
- `[ref:gwc-test-jj-comprehensive-2026-05-13]` — append `09_jj_pair_heatmap_render_2026-05-14.md`.
- `[ref:master-json-geometric-library]` — append `09_jj_pair_heatmap_render_2026-05-14.md`.

Maintenance log entry:
- 2026-05-14 (jj-pair heatmap render): `09_jj_pair_heatmap_render_2026-05-14.md` landed. No new external slugs. `Used in:` updates for the three internal slugs above.
