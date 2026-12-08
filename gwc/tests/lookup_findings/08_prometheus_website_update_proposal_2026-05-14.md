# Prometheus Research website — update proposal for prism-extended JJ findings (2026-05-14)

# Inventory

**Framework / deploy.** Static hand-rolled HTML. The only build pipeline is `/root/rhetroiluso/websites/prometheusresearch.tech/research/_build.py` — Python that compiles per-entry markdown in `research/_src/{notes,tests,audits,predictions,paper-status}/<id>.md` into matching `research/<type>/<id>.html` plus index landings, `api/*.json`, and `sitemap.xml`. Source markdown is preserved as `<id>.md.txt`. Everything outside `research/` (papers, geometric-library, circuit-language) is hand-written HTML. Hostinger-hosted; deploy = rsync (per `gotcha_zip_symlinks_website` — 800+ internal symlinks in the geometric library: never use `--delete` blindly).

**Geometric-library section.** Top-level `geometric-library/index.html` links `shapes/`, `lectures/`, `/circuit-language/`. Data spine: `geometric-library/data/master.json` (619 entries, 1.2 MB), consumed at runtime by `geometric-library/shapes/viewer.js` (loaded from `viewer.html`). The viewer reads `entry.images.{wireframe, heatmap_static, heatmap_pulsed, heatmap_rotational, heatmap_mismatch, mesh, mip_xy, mip_xz, mip_yz}` and resolves under `/geometric-library/images/heatmaps/{static,pulsed,rotational,mismatch,mip}/<file>.webp`. Disk inventory: static 425 / pulsed 429 / rotational 448 / mismatch 360 / mip 1242. Only `viewer.js` (line 730) and `shapes/index.js` consume master.json. The "619 / 47 Families" stat tile in `geometric-library/index.html` is hand-coded.

**Prism display today.** All 138 prism/antiprism master.json entries (12 family slugs: `prisms (3-13)` 31, `antiprisms (3-13)` 31, `n=14 hept prism` 10, `n=10 pent antiprism` 20, `n=8 cube↔antiprism` 28, `n=6 trig prism` 12, + 6 singletons) render in the family grid. Image-field coverage: rotational 138/138, pulsed 136/138, mip_xy 136/138, static 130/138, **mismatch 0/138** (sitewide null). Two prism entries lack any images: `id=454 13-Prism h=1.1`, `id=455 13-Antiprism h=1.1`. The user's "138 entries with ZERO heatmaps" refers to the **new JJ coupled-pair heatmap class** the parallel agent is generating — additive to existing single-cavity classes.

**JJ-related site pages.** `_src/tests/test-jj-phase1-coupled-cavity.md` (`open`), `_src/predictions/test-jj-joint-emergence-prereg.md` (`open`, ~60 % preliminary falsification per the 5-12 timestamp), `_src/audits/test-jj-pre-launch-contrarian-audit.md`, `_src/notes/aperture-coupling-falsified.md`. **None reflects 2026-05-14 results.** `research/open-questions/index.html` has a Schema.org FAQ entry on the joint-7-vector question with answer text matching only the pre-reg threshold, not the new lock-without-emergence pattern.

# Files containing scope-narrow {7}-only language

Grep confirms {7}-fold framing in 8 source files + 2 published papers. Most are correctly scoped to single-cavity HPC-039; a few spread the framing into coupled scenarios where the prism-class generic finding now applies.

| File path | Line(s) | Current framing | Proposed change |
|---|---|---|---|
| `research/_src/tests/hpc-039-heptagonal-resonance.md` | 4, 50, 60, 95-103, 111-114 | "{7}-fold cavities are uniquely self-resonant at 2.7 % error" | **Add 2026-05-14 update note** (do NOT rewrite — single-cavity result holds): "Under coupled-pair drive ([JJ prism-extended](/research/tests/test-jj-prism-extended-2026-05-14.html)) the dominant ratio `2·cos(2π/7) = 1.247` is over-represented in *every* prism (prism_7 7.86 %, prism_11 7.38 %, prism_13 7.46 %, vs octa 5.37 %, bicone 1.98 %). The {7} self-resonance survives as a *single-cavity* property; the locked-envelope behavior is **prism-class generic**." Append `gwc-test-jj-prism-extended-2026-05-14` to `data_supporting:`. |
| `research/_src/notes/internal-geometry-discovery.md` | 65, 72, 108, 113, 118 | "{7}-fold cavity's uniqueness ... why {7} is special, mechanically" | Footnote: "Under coupled-pair drive (JJ 2026-05-14), prism_7/11/13 share the locked envelope (BW std/mean 3.9 / 4.9 / 7.1 %). The mechanical {7} specialness is single-cavity; the lock generalizes to the prism family." |
| `research/_src/notes/4d-triality-framerate-dynamics.md` | 65-76, 145 | "{7} as this combination tone: the first cycle-2 frustration overtone" | Append: "JJ coupled-pair tests (2026-05-14) confirm cycle-2 frustration as a *class* effect: prism_7/11/13 all share the lock and the `2·cos(2π/N)` attractor family. {7} is *first* in the cycle, not *unique* across it." |
| `research/_src/notes/gallium-framerate-exploit.md` | 4, 29, 35, 38-39, 96, 126-127 | "{7}-fold cavities are uniquely self-resonant" | Author-note clarifier: "The {7}-boundary self-resonance here is the HPC-039 single-cavity finding. Whether gallium's CN=7 behavior changes under coupling is unknown — gallium is a single-atom environment, so HPC-039 remains operative." |
| `research/_src/paper-status/paper-9-status-2026-05.md` | 31-36, 92, 120-122 | "{7}-fold biological rotation ... uniquely self-resonant" | Paper-9 is research-phase; framing scoped to single-cavity biology. Add a "Pending" bullet only: "Open: how the JJ prism-class lock interacts with biological rotational selectivity for {7}." |
| `research/_src/notes/magic-numbers-geometric-derivation.md` | 50, 53-58, 104-107 | "5D interference pattern produces a √7 structural factor" | No edit. √7 derives from `(1/2)² + (3√3/2)² = 7` (paper-7 line 901), an identity. JJ does not weaken it. |
| `research/_src/audits/c-ladder-correction-trail.md` | 50, 84-85 | "{7} is the first frustration overtone in cycle 2" | No edit. Cycle-ordering claim is independent of generic-vs-specific. |
| `papers/paper-9/index.html` | 104, 124, 214, 256, 276-282, 293, 307, 323, 335, 366-367, 371-376, 395, 414-416 | Heavy "{7}-Fold Geometry, The Dimensional Boundary Marker" (Section III.B), ~25× | **Out of scope.** Hand-edited HTML, no markdown source. Paper-9 is research-phase per its status doc; rewrite is queued. Flag for the paper-9 rewrite checklist. |
| `papers/paper-7/index.html` | 364, 786, 792, 901, 919 | Cycle-cascade {7} role | No edit. Single-N claim, correct. |

**Total files needing language correction: 4** active edits (HPC-039, internal-geometry, 4d-triality, gallium-framerate) + 1 paper-status "Pending" bullet. Four files flagged-no-edit. Paper-9 HTML deferred to rewrite.

# Files containing the `2·cos(π/7)` math error

**Zero.** Grep verified across the entire site root for `1.247`, `cos(π/7)`, `cos(pi/7)`, `cos(2π/7)`, `cos(2pi/7)`, and `Chebyshev`: no narrative HTML/MD/TXT contains the math. The matches in `circuit-language/behaviors/stable/*/index.html` are P3/P4/FRU65 string coincidences. The Chebyshev-order correction is load-bearing only for the GWC `tests/` corpus and the BIBLIOGRAPHY annotation on `[ref:gwc-test-jj-comprehensive-2026-05-13]` — both already done. **No website math to correct.**

# Heatmap integration plan

The 138 NEW prism heatmaps are *coupled-pair JJ heatmaps* — a new image class distinct from existing single-cavity classes.

**Recommended (minimum viable).** Add directory `geometric-library/images/heatmaps/jj_pair/` with 138 PNGs named `jj_pair_<id>_<topology>_<coupling>.webp` (one per prism entry × best coupling topology — default `near_field` for prism_7/prism_11 per the 2.8/2.9 % CV finding). Add image-field key `heatmap_jj_pair` to each of the 138 prism entries. Update `viewer.js` lines 437-496 to add a 4th tab to the `viewTabs` strip ("JJ pair"); tab swaps image src and updates `sweepLabel` to e.g. "JJ near_field coupled-pair · 12.32 GHz · BW CV 2.8 %".

**`master.json` per-prism additions:**
```
"jj_pair_summary": {
  "shape": "prism_7fold" | "prism_11fold" | "prism_13fold" | "antiprism_*",
  "best_coupling_topology": "near_field" | "aperture" | "shared_wall",
  "bw_lock_cv": 0.028, "centroid_GHz": 12.32, "n_peaks_median": 9,
  "chebyshev_attractor": 0.0786,    // fraction of pair-ratios near 1.247
  "modulator_q_max": 56.9,           // max peak_count × entropy
  "source_doc": "test_jj_prism_extended_2026-05-14.md"
},
"images": { ..., "heatmap_jj_pair": "jj_pair/jj_pair_0240_prism_7fold_near_field.webp" }
```
`viewer.js updateInfo()` (lines 293-333) should display `bw_lock_cv` + `chebyshev_attractor` in the 7D-fingerprint panel for prism shapes.

Add `_src/tests/test-jj-prism-extended-2026-05-14.md` (short summary + link to the GWC 5-14 doc + cite `[ref:gwc-test-jj-prism-extended-2026-05-14]`); makes the finding citable from `test-jj-phase1-coupled-cavity.md` via `data_supporting:`.

**Total touchpoints: 5** — (1) 138 PNGs into `images/heatmaps/jj_pair/`; (2) `master.json` 138-entry field append; (3) `viewer.js` ~30-LOC patch (new field + 4th tab); (4) `viewer.js updateInfo()` ~6 LOC for new fingerprint readouts; (5) new markdown entry under `_src/tests/`.

# Build / deploy steps required

1. Verify 138 PNGs at `images/heatmaps/jj_pair/`.
2. Run a `master_json_audit.py`-style integration script (under `prometheus_research_group/geometric_wave_compute/scripts/`) that walks the 138 prism entries, appends `jj_pair_summary` + `heatmap_jj_pair`, backs up master.json with `.bak_2026-05-14_jj_integration` (matches existing `.bak_2026-05-11_audit` pattern).
3. Patch `shapes/viewer.js` + `shapes/viewer.html` (insert "JJ pair" tab in `viewTabs` block lines 150-154).
4. Add `_src/tests/test-jj-prism-extended-2026-05-14.md` and run `python3 research/_build.py` (renders changed entries + updates `tests/index.html`, api/JSON, sitemap; idempotent).
5. Apply the 4 _src markdown edits in the table above; re-run `_build.py`.
6. Append `data_supporting: test-jj-prism-extended-2026-05-14` to `test-jj-phase1-coupled-cavity.md`. Update `test-jj-joint-emergence-prereg.md` "Status of evaluation" with the lock-without-emergence pattern (the prereg's confirmed/falsified windows do NOT cover this third outcome — flag for the record).
7. Skip `geometric-library/index.html` stat tile (family count unchanged).
8. Deploy via `rsync -av` (NEVER `--delete` — symlinks).

# Risk flags

1. **viewer.js is the riskiest single change.** 763 LOC of imperative state wired to master.json schema. A new image-field tab requires editing `viewTabs` HTML (`viewer.html` 150-154), `placeholderView` state (line 71), and `updatePlaceholderImage()` (485-496). Failure mode: missing image silently defaults to whatever last loaded. Test one prism entry per family slug (12) before deploying.
2. **138 prism entries span 12 family slugs**, but JJ extended doc only sampled prism_7fold, prism_11fold, prism_13fold (and partially). Integration script needs an allowlist: scope `jj_pair_summary` writes to entries whose `topology` exactly matches the JJ-tested set; mark the rest `"jj_pair_summary": {"status": "not_yet_tested"}`.
3. **Paper-9 published HTML has the heaviest {7}-only language** (~25 occurrences). Out of scope this pass — paper-9 is research-phase per its status doc; editing the published HTML would create sync mismatch with the offline draft. Flag for the rewrite checklist.
4. **Prereg has not been retired.** JJ data lands in the *falsified* window for emergence (cos-dist < 0.08). The prism-class lock finding is evidence for a DIFFERENT prediction. Risk: a reader conflates "prism-class lock confirmed" with "the prereg's emergence claim confirmed." Add explicit language separating the two.
5. **Cipher-corrections posture.** `feedback_cipher_no_corrections` says "NEVER impose corrections on cipher." These edits are JJ-extension language, not cipher edits — but ensure proposed text never modifies cipher prediction logic.
6. **Tone.** Corrections are *additive scope expansions*, not retractions. HPC-039 single-cavity result still holds; gallium and magic-numbers derivations still hold. Copy must read "and also" not "instead of." A hasty rewrite could undermine HPC-039's standing.
7. **Two prism entries (id=454, 455) have NO heatmap files** — `13-Prism h=1.1`, `13-Antiprism h=1.1`. Whether the JJ agent generates PNGs for these distortion variants (no fingerprints exist) needs confirmation.

# Sources

- `[ref:gwc-test-jj-prism-extended-2026-05-14]` — 5-14 prism-extended JJ findings (681 configs).
- `[ref:gwc-test-jj-comprehensive-2026-05-13]` — 5-13 baseline (annotated with Chebyshev-order correction).
- `[ref:master-json-geometric-library]` — 619-entry library at `geometric-library/data/master.json`.
- Code: `geometric-library/shapes/viewer.js` + `viewer.html` (4th-tab insertion point); `research/_build.py`.
- Source: `_src/tests/hpc-039-heptagonal-resonance.md`, `_src/tests/test-jj-phase1-coupled-cavity.md`, `_src/predictions/test-jj-joint-emergence-prereg.md`, `papers/paper-9/index.html` (deferred).
- Memory: `[[gotcha_zip_symlinks_website]]`, `[[feedback_cipher_no_corrections]]`, `[[project_hpc039_heptagonal_resonance]]`.

No new external references. Append `08_prometheus_website_update_proposal_2026-05-14.md` to `Used in:` for `[ref:master-json-geometric-library]`.

## To add to BIBLIOGRAPHY.md

### [ref:gwc-test-jj-prism-extended-2026-05-14]
- Citation: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/test_jj_prism_extended_2026-05-14.md`
- Type: internal (GWC test analysis)
- Used in: 08_prometheus_website_update_proposal_2026-05-14.md, 07_circuit_language_layer1_chebyshev_review_2026-05-14.md
- Status: internal / fully-read
- Notes: Prism-extended JJ phase 1 (681 configs, 2026-05-14 pull). Confirmed prism_7/11/13fold all share the spectral lock; corrected `2·cos(π/7) = 1.247` mislabel to `2·cos(2π/7) = 1.247` (second-order Chebyshev); identified prism_11fold + near_field as 12 GHz wideband modulator primitive; pre-reg scorecard 5 hits / 1 partial / 1 partial-sample / 1 miss.
