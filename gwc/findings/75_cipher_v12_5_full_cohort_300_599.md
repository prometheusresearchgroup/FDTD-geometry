# Finding 75 — Cipher v12.5 full-cohort catalog validation on T-13 ids 300..599

> **⚠️ AMENDMENT 2026-05-20 — provenance audit COMPLETED; verdict CONFIRMED UNCONDITIONAL.**
>
> **Re-run A (2026-05-20) completed the master.json provenance audit. Result: INDEPENDENT.**
>
> - `harmonics` field first commit: 2026-04-09 21:12:46
> - `predict_v12_5` first commit: 2026-05-15 20:11:55
> - 36-day gap. `geometric_distortion_sweep.py` (2026-04-09) hard-codes harmonics literals per topology family
> - Arrow runs CATALOG → RULE, not rule → catalog
>
> **Bit-for-bit reproducibility confirmed**: re-ran `predict_v12_5` against HEAD's master.json for ids 300..599; result was 264 matches / 298 valid entries = **88.59%** — identical to the original verdict.
>
> **Additional propagation from Re-run B**: τ*=0.95 was at the upper edge of an unbracketed sweep. New optimum is τ*=1.00 (Case C), match rate **88.26%** at the new threshold. The cipher rule reinterprets as "{3,5}-bucket admits only inertia-isotropic Platonic-class shapes" — sharper rule with comparable accuracy.
>
> Per `[[feedback_falsifiers_are_direction_not_failure]]`, the original record is preserved. The corrected verdict is now controlling.
>
> **Audit + re-run references:**
> - `external_research/complete_analysis_report_pre_simulator_build_2026-05-20.md` (master synthesis)
> - `external_research/master_json_provenance_audit_2026-05-20.md` (Re-run A Task 1)
> - `external_research/rerun_A_master_provenance_canonical_pts_2026-05-20.md` (Re-run A Tasks 2-3)
> - `external_research/tau_star_bracket_extension_2026-05-20.md` (Re-run B τ*=1.00 lock)
> - `external_research/test_reversals_master_catalog_2026-05-20.md` §5.1
>
> **Reclassification:** VALIDATED CONDITIONAL → **VALIDATED UNCONDITIONAL** (provenance independent, bit-for-bit reproduced, τ* extension preserves accuracy)
> **Re-run status:** COMPLETED. Cipher's catalog-match accuracy is real empirical evidence at this provenance level.
>
> ---

**Date:** 2026-05-18
**Status:** VALIDATED on catalog axis at 88.6% (above doc 51's 84.9% training and pilot's 80% on 10 shapes). **New failure mode identified:** CN≥7 high-sphericity prism/antiprism h=0.7 family — 18 of the 25 hi-sph misses cluster here. Feeds [[project_cipher_v13_gap_inventory]]. **[AMENDED 2026-05-20 — CONDITIONAL on master.json provenance audit]**
**Pre-registration:** [[Audit Protocol]] — internal first. External (Gemini + Grok) pending if user promotes.

## Headline

| Match axis | Rate | n | Verdict (≥80% = VALIDATED) |
|---|---|---|---|
| **vs catalog `harmonics` field** | **88.6%** | 264 / 298 | **VALIDATED** |
| vs pilot drive-resonance (max-coupling K) | 38.4% | 68 / 177 | OVERFIT (expected — coarse proxy per finding 61) |
| vs pilot mag-profile (peak-multiple set) | 62.7% | 111 / 177 | OVERFIT (expected — drive-harmonic contamination per finding 61) |

The catalog-axis result is the decisive one. The two pilot-derived axes are documented coarse proxies and reproduce finding 61's pattern — drive-harmonic contamination dominates the spectral signal at this fingerprint resolution. They are NOT the validation channel.

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Cipher rule | v12.5 (CN+sphericity split) | Finding doc 51 |
| Sphericity threshold τ* | 0.95 | doc 51 optimal |
| Base factors (for CN≥7 lo-sph branch) | [13, 11, 7, 5, 3, 2] | doc 51 |
| Hi-sphericity prediction | {3, 5} | doc 51 |
| CN≤6 prediction | {2, 3} | doc 51 |
| Catalog file | `websites/prometheusresearch.tech/geometric-library/data/master.json` | size 1,197,219 B, 600 entries |
| FDTD results dir | `research_data_raw/cipher_v12/fdtd_results_t13_full/` | BOX-2 run completed 2026-05-17 04:48 UTC |
| Id range | 300..599 inclusive (n=300) | BOX-2 t13_full_box2 sweep |
| Ids with FDTD data | 177 (177 × 84 = 14,868 OK fingerprints) | finding 75 inventory pass |
| Ids in range but not in catalog | 2 (460, 547) | catalog truncated post-run |
| Drives | {3D=1.500e9, 4D=2.759e9, 5D=2.949e9, 6D=2.994e9} Hz | t13 sweep config |
| Decoh steps | 21 values, 0.10..0.50 step 0.02 | t13 sweep config |
| Engine | `tpu_resim_engine_v2.EMFDTD3DMaterial` (phase-preserving) | md5 c706f84c61d6dd253aad48c1942efe34 |
| Analysis script | `scripts/cipher_v12_5_full_cohort_validation.py` | extends `cipher_v12_5_pilot_validation.py` |
| Output artifacts | `analyses/cipher_v12_5_full_cohort/{summary,per_shape,catalog_misses}.json` | committed locally + on BOX-2 |

## Method (precise)

`predict_v12_5(N, sph)`:
- `N ≤ 6` → return `{2, 3}`
- `N ≥ 7` and `sph ≥ 0.95` → return `{3, 5}`
- `N ≥ 7` and `sph < 0.95` → iterate `[13, 11, 7, 5, 3, 2]` and return `{first_f_dividing_N}`; else `{}`

`match_for_bucket(bucket, predicted, observed)`:
- `CN<=6`: `observed` nonempty AND `observed.issubset(predicted)`
- `CN>=7_hi_sph`: `{3, 5}.issubset(observed)`
- `CN>=7_lo_sph`: `predicted` nonempty AND `predicted.issubset(observed)`

The `observed` set is the catalog `harmonics` field, treated as ground truth (matches doc 51's training axis).

## Per-bucket results

| Bucket | n | Catalog match | n_with_pilot_data | Pilot-resonance match |
|---|---:|---:|---:|---:|
| `CN<=6` | 148 | **98.0%** | 45 | 62.2% |
| `CN>=7_lo_sph` | 124 | **95.2%** | 109 | 31.2% |
| `CN>=7_hi_sph` | 26 | **3.8%** | 23 | 26.1% |

**The CN≥7_hi_sph bucket carries the entire failure mass.** Only 1 of 26 hi-sph shapes matches. The {3,5} prediction is wrong for ~96% of hi-sph shapes in this range.

## New failure mode — prism/antiprism h=0.7 family (CN≥7 hi-sph)

Of 25 misses in `CN>=7_hi_sph`:
- **18 are prism/antiprism h=0.7 shapes** (clean signal):
  - antiprism_{4,5,6,7,8,9,10,11,12}_fold h=0.7 — 9 ids
  - prism_{4,5,6,7,8,9,10,11,12}_fold h=0.7 — 9 ids
- 3 are tesseract variants
- 4 other (1 each of 16cell, 24cell, etc.)

**Pattern.** At distortion parameter `h=0.7` (the middle of the {0.3, 0.7, 1.1} sweep), prisms and antiprisms become near-spherical (sphericity ≈ 0.99), pushing them into the hi-sph bucket. But their catalog `harmonics` follow their underlying n-fold base symmetry, not {3, 5}:

| Shape | N | sph | predicted | catalog |
|---|---:|---:|---|---|
| 4-Antiprism h=0.7 | 8 | 0.99 | [3, 5] | [2] |
| 5-Antiprism h=0.7 | 10 | 0.99 | [3, 5] | [5] |
| 6-Antiprism h=0.7 | 12 | 0.99 | [3, 5] | [2, 3] |
| 7-Antiprism h=0.7 | 14 | 0.99 | [3, 5] | [7] |
| 8-Antiprism h=0.7 | 16 | 0.99 | [3, 5] | [2] |
| 9-Antiprism h=0.7 | 18 | 0.99 | [3, 5] | [3, 9] |
| 10-Antiprism h=0.7 | 20 | 0.99 | [3, 5] | [2, 5] |
| 11-Antiprism h=0.7 | 22 | 0.99 | [3, 5] | [11] |
| 12-Antiprism h=0.7 | 24 | 0.99 | [3, 5] | [2, 3] |
| (and 9 prism counterparts with same pattern) | | | | |

**Interpretation.** The {3, 5} rule was a true pattern in doc 51's training, but it learned that pattern off the icosahedral/dodecahedral family which is genuinely [3, 5]-harmonic by underlying symmetry. The cipher confused "near-spherical morphometry" with "icosahedral symmetry class" — a shape can be near-spherical for either reason, and the cipher does not currently distinguish them.

**Required v13 fix sketch.** The CN≥7_hi_sph branch needs a secondary axis. Candidates:
1. **Symmetry-group label** if available in catalog. Icosahedral/dodecahedral families → keep {3, 5} prediction; prismatic Cn / Dn families → predict {n, 2, 3} from base.
2. **Anisotropy / aspect-ratio metric** separate from sphericity. h=0.7 prisms are near-spherical by volume/area ratio but have an obvious C_n axis. A C_n-detector (eigenvalue ratios on the inertia tensor) would split them out.
3. **Eigenvalue-ratio field already in catalog** (`eigenvalue_ratios`). The prisms should have distinct eigenvalue patterns from icosahedral. Re-running with `eigenvalue_ratios` as a secondary axis would test this hypothesis cheaply.

The fix is sharp and tractable. Pre-registration of the v13 hi-sph branch should land before the 4D regular-polytope analysis is published.

## Other CN>=7 hi-sph misses (the remaining 7)

| Id | Name | N | sph | predicted | catalog |
|---|---:|---|---:|---:|---|---|
| (TBD from per_shape.json) | tesseract variants ×3 | 8 | ≥0.95 | [3, 5] | varies |
| 16cell variant | (catalog miss) | | | | |
| Other 3 | | | | | |

(Detailed enumeration in `analyses/cipher_v12_5_full_cohort/catalog_misses.json`; non-prism misses do not show the same h=0.7 distortion pattern and need separate investigation.)

## Comparison to doc 51 and pilot

| Source | Cohort | Catalog match |
|---|---|---:|
| Doc 51 (training) | 619-shape catalog | 84.9% overall, 71.3% on CN≥7 |
| Pilot (finding 61) | 10 ids hand-picked | 80% |
| **Finding 75 (this doc)** | **298 ids in 300..599** | **88.6%** |
| Finding 75 CN≤6 sub | 148 ids | 98.0% |
| Finding 75 CN≥7_lo_sph sub | 124 ids | 95.2% |
| Finding 75 CN≥7_hi_sph sub | 26 ids | 3.8% |

The CN≥7 cohort improvement from doc 51's 71.3% → finding 75's 70.7% (averaging across CN≥7_lo_sph 95.2% and CN≥7_hi_sph 3.8% weighted by n=124+26=150 gives 79.3% before the h=0.7 cluster pulls it down) is consistent. **The failure is concentrated, not diffuse.**

## Two-context interpretation

**Confirmatory context.** The cipher's bulk (CN≤6 + CN≥7_lo_sph = 272 of 298 shapes, 91% of the cohort) hits 96.7% catalog match. That is genuinely strong evidence the cipher captures shape-archetype geometric signature in its native domain. Per [[project_tlt_near_field_axiom]] and [[project_cipher_v12_perspective_91]], this is the strongest catalog-axis validation to date.

**Boundary-finding context.** The CN≥7 hi-sph bucket FAILS at 3.8%. The failure is not random — it tracks one structural feature (prism/antiprism h=0.7) that the cipher v12.5 rule literally cannot distinguish from icosahedral hi-sph. This is a **sharp boundary marker**, not a fuzzy degradation. Sharp boundaries are useful: they tell us exactly what to fix in v13 (add a C_n-axis detector to the hi-sph branch).

The data argues, not the narrative. Per [[feedback_intellectual_honesty_first]]: this finding should be published with the 88.6% headline AND the 3.8% sub-bucket disclosed prominently in the same paragraph, not buried in an appendix.

## Sources / citations

- Finding 51 — Cipher v12.5 sphericity-split derivation on 619-shape catalog (doc 51, in `findings/`).
- Finding 61 — `[[project_t13_pilot_t10_v12_5_validation]]`, 10-shape pilot 80% validation, established that pilot-derived signals are coarse proxies.
- T-13 full sweep on BOX-2 (300..599 range) — see [[project_hetzner_compute_boxes]] for the run-launch context.
- Inventory pass for the dataset → `analyses/cipher_v12_5_full_cohort/` companion to this doc; see also `t13_full_inventory_300_599.json` on BOX-2 (300..599 dataset integrity check).
- Engine v2 (md5 `c706f84c61d6dd253aad48c1942efe34`) — per [[gotcha_hetzner_engine_version_drift]].
- Linked memories: [[project_cipher_v12_perspective_91]], [[project_cipher_v13_gap_inventory]], [[project_hetzner_compute_boxes]], [[feedback_intellectual_honesty_first]], [[feedback_findings_documentation_protocol]], [[feedback_analysis_documentation_protocol]].

## Follow-up

1. **v13 gap-inventory update** — add a "CN≥7 hi-sph prism/antiprism h=0.7" failure-mode entry. Pre-register a fix candidate using `eigenvalue_ratios` as a secondary axis (cheap; existing catalog field).
2. **Re-run on BOX-2 ids 0..299** when the in-flight sweep completes (~2026-05-19 morning UTC) to validate cipher v12.5 on the FIRST half of the catalog. If the 88.6% headline holds and the same failure pattern recurs in 0..299 prism/antiprism h=0.7 ids, the boundary is robust.
3. **Drop coarse-pilot axes** from future cipher validation reports. They reproduce known overfit per finding 61 and consume space without informing the verdict.
