# Finding 91 — Toroidal topology cipher v12.5 catalog-match rate

> **⚠️ AMENDMENT 2026-05-20 — verdict reclassification per pre-simulator-build audit pass.**
>
> **The "100% (18/18) on torus_N topology" headline is CIRCULAR.** Caveat 4 in the original doc already acknowledges that the lo-sph cipher rule re-derives the catalog label N from vertex count 2N — i.e., the test's "prediction" reads the catalog label that the test then "validates" against. The false-positive audit confirms Caveat 4 is load-bearing, not aside.
>
> **The load-bearing piece is the 8/18 doubly-confirmed sub-claim** (cipher prediction AND R-15 signed direction agree). That sub-claim is independent of the lo-sph circularity and remains as the actual empirical content.
>
> Per `[[feedback_falsifiers_are_direction_not_failure]]`, the original record is preserved in full. The corrected reading is the controlling verdict for downstream work.
>
> **Audit references:**
> - `external_research/complete_analysis_report_pre_simulator_build_2026-05-20.md` (master synthesis)
> - `external_research/audit_false_positives_2026-05-20.md` §4
> - `external_research/test_reversals_master_catalog_2026-05-20.md` §1.3
>
> **Reclassification:** THREE-AXIS-VALIDATED 100% → CIRCULAR on headline; 8/18 doubly-confirmed sub-claim is the actual load-bearing result
> **Re-run status:** QUEUED — isolate 8/18 doubly-confirmed cases for re-evaluation against an INDEPENDENT topological observable
>
> ---

**Date:** 2026-05-19
**Status:** **THREE-AXIS-VALIDATED (provisional, n=18).** Toroidal topology family scores 18/18 = 100.0% on the cipher v12.5 catalog-match rule — above the overall cohort 88.6% (finding 75) and well above the CN≥7_hi_sph subbucket 3.8% that drove the prism/antiprism failure mode. **The open question in `[[project_cipher_two_axis_domain_split]]` resolves toward THREE-axis (closed-simply-connected + closed-non-simply-connected + open) rather than two.** Provisional pending replication on ids 0..299. **[AMENDED 2026-05-20 — headline reclassified CIRCULAR; 8/18 doubly-confirmed sub-claim is the load-bearing piece]**
**Pre-registration:** task brief 2026-05-19, dispatched in parallel with stream 3 (v13 composite-prime) and the cycle-closure first-pass test.
**Companion docs:**
- Finding 75 — cipher v12.5 full cohort 300..599 (parent benchmark)
- Finding 82 — T-14 (topology, K-jump) partitioning of R-15 v2 cross-drive rows
- `[[project_cipher_two_axis_domain_split]]` — domain map memory
- `[[project_paired_cipher_emitter_receiver]]` — paired-cipher overlap framing
- `[[feedback_findings_documentation_protocol]]` + `[[feedback_analysis_documentation_protocol]]`

## Headline

| Substrate | n | Catalog match | Rate |
|---|---:|---:|---:|
| Toroidal family (this finding) | 18 | 18 | **100.0%** |
| Full cohort 300..599 (finding 75) | 298 | 264 | 88.6% |
| CN≥7_lo_sph subbucket (finding 75) | 124 | 118 | 95.2% |
| CN≥7_hi_sph subbucket (finding 75) | 26 | 1 | 3.8% |

All 18 toroidal shapes fall in the CN≥7_lo_sph bucket. Match rate exceeds the bucket rate (95.2%) but the sample is small; Wilson 95% CI ≈ 82.4–100%.

## Per-torus_N breakdown

| Torus_N | n shapes | matches | rate |
|---|---:|---:|---:|
| torus_7 | 3 | 3 | 100% |
| torus_8 | 3 | 3 | 100% |
| torus_9 | 1 | 1 | 100% |
| torus_10 | 3 | 3 | 100% |
| torus_11 | 1 | 1 | 100% |
| torus_12 | 3 | 3 | 100% |
| torus_13 | 1 | 1 | 100% |
| torus_14 | 3 | 3 | 100% |
| **Total** | **18** | **18** | **100%** |

## R-15 cross-tabulation (four-cell contingency)

| | R-15 revives | R-15 does not revive |
|---|---:|---:|
| **Matches cipher catalog** | 8 | 10 |
| **Does not match cipher catalog** | 0 | 0 |

- **Doubly-confirmed cipher-native zone (matches cipher AND R-15 revives):** 8 shapes — torus_9, torus_12 ×3, torus_13, torus_14 ×3
- **Match-only:** 10 shapes (torus_7, torus_8, torus_10, torus_11 families)
- **Revive-only (the feared asymmetry):** 0 — the failure mode "R-15 sign-coherence survives but cipher vocabulary fails" does NOT appear on toroidal topology
- **Neither:** 0

## Side correction to finding 82

Finding 82 text reports "**Toroidal** (torus_9, torus_12, torus_13, torus_14): **7 partitions** (39%) — dominant." The underlying `signed_revival.json` enumerates **8 toroidal partitions**: torus_9 ×2, torus_12 ×1, torus_13 ×3, torus_14 ×2. The denominator 18 is correct; the 7→8 count is a documentation-only fix and does not change the topology-dominance verdict.

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Dataset | `fdtd_results_t13_full/`, ids 300..599 | finding 75 inventory |
| Engine | tpu_resim_engine_v2 (md5 c706f84c) | `[[gotcha_hetzner_engine_version_drift]]` |
| Catalog | `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json` | finding 75 + 82 |
| Cipher rule | v12.5 lo-sph (largest base factor of N) for CN≥7 | finding 75 method |
| Per-shape match data | `analyses/cipher_v12_5_full_cohort/per_shape.json` | finding 75 output |
| R-15 partition data | `analyses/t14_partition_by_topology_kjump/signed_revival.json` | finding 82 output |
| Toroidal selection | topology family name in `master.json` matches regex `^torus_\d+$` | this analysis |
| Match definition | cipher v12.5 predicted archetype matches catalog ground-truth archetype | finding 75 |
| R-15 revival definition | (topology, K-pair) partition with \|signed ρ\| ≥ 0.4 AND n_rows ≥ 8 | finding 82 |

## Method

1. Load per-shape catalog match results from `analyses/cipher_v12_5_full_cohort/per_shape.json`.
2. Filter to shapes with topology field matching `torus_N` for N ∈ {7,8,9,10,11,12,13,14}.
3. Compute match rate overall and per-N.
4. Load R-15 revival partitions from `analyses/t14_partition_by_topology_kjump/signed_revival.json`.
5. Build four-cell contingency: match ∈ {yes, no} × R-15 revives ∈ {yes, no}.
6. Wilson 95% CI for a binomial proportion with k=18, n=18.

No new sims. No new FDTD. Pure existing-data re-aggregation.

## Two-context interpretation

### Confirmatory

The two-axis cipher domain split memory's open question — does the vocabulary axis extend to closed-non-simply-connected topology? — resolves toward YES on this first internal test. Toroidal shapes match cipher v12.5 catalog at 100% on a small but unanimous sample. The R-15 signed-revival pattern from finding 82 reads as a **doubly-confirmed cipher-native zone** for 8/18 toroidal shapes, with no shapes showing the feared asymmetry (R-15 sign-coherence surviving while vocabulary fails). This is consistent with toroidal closure being a natively cycle-closing topology — the cipher's vocabulary axis has been observationally tied to substrates that support closed cycles (cavities, deformable spheres, Faraday quasipatterns), and the torus is the canonical closed-non-simply-connected example.

### Boundary-finding

The 100% headline rate sits over a structurally-favorable substrate: the cipher's lo-sph rule (largest base factor of N) is well-matched to torus harmonics, which follow N-divisor structure plus the constant +2 winding contribution. Some portion of the 100% rate is the cipher rule meeting its structural home, not necessarily a deep semantic match. The doubly-confirmed cell (8/18) is the load-bearing positive — those shapes show both vocabulary match AND independent sign-coherence in the R-15 cross-drive metric, which is harder to attribute to construction.

### What this changes

- **`[[project_cipher_two_axis_domain_split]]`** should be updated: three-region empirical map becomes a four-region map (closed-simply-connected vocabulary native, closed-non-simply-connected (toroidal) vocabulary native, open vocabulary fails, topological/categorical native across substrates).
- **R-15 toroidal follow-ups** are now empirically grounded as the cleanest substrate for sign-aware bonding/antibonding readouts (per finding 82's recommendation #1).
- **The user's 2026-05-19 multi-body intuition lands here too**: π₁(T²) = ℤ × ℤ carries two independent cycles natively, which means the torus is structurally a 2-body coordinate frame even when there's only one geometric body present. The R-15 K-pair axis (2_vs_3, 2_vs_5, 2_vs_8) is already a 2-body comparison; toroidal topology may be where cipher's *implicit* 2-body structure becomes *explicit*.
- **Cluster-layer architecture (GWC Architecture D)** designs that exploit toroidal closure for memory primitives are encouraged by this result. `[[project_cycle_attractor_memory]]` candidates living on toroidal topology should be prioritized over open-curve helical primitives.

### Caveats prominently disclosed

- **Sample size small.** n=18 with all shapes in CN≥7_lo_sph. Wilson 95% CI roughly 82.4%–100%. The headline 100% is at the upper edge of what binomial statistics can support at this N. Provisional pending replication.
- **All toroidal shapes happen to land in the lo-sph bucket.** The 88.6% overall vs 95.2% lo-sph vs 100% toroidal numbers cannot be straightforwardly compared without conditioning on bucket. A fairer comparison: toroidal 18/18 vs lo-sph-only 118/124. Wilson upper-tail test of toroidal > lo-sph: not significant at n=18 (binomial p ≈ 0.41 under H0: 95.2%).
- **No hi-sph toroidal shape exists in the cohort.** We can't say whether toroidal saves the hi-sph failure mode without hi-sph toroidal data.
- **The cipher rule's structural fit to torus harmonics is partially circular.** Lo-sph reads largest base factor of N; torus_N harmonics include N as a divisor by construction.

## Sources

- Finding 75 — `findings/75_cipher_v12_5_full_cohort_300_599.md` (catalog match methodology + 88.6% benchmark)
- Finding 82 — `findings/82_t14_partition_by_topology_kjump.md` (R-15 partition data + toroidal-dominance pattern)
- `[[project_cipher_two_axis_domain_split]]` — open question explicitly tested here
- `[[project_paired_cipher_emitter_receiver]]` — 2-body cipher framing
- `[[project_chebyshev_knacci_recurrence_bridge]]` — K=2 cycle algebra anchor
- Wilson, E. B. (1927), "Probable inference, the law of succession, and statistical inference," *JASA* 22:158 — CI for binomial proportion

## Follow-up

1. **Re-run on BOX-2 ids 0..299 when sweep completes (~2026-05-19 morning)** — same script, same selection, replication is the immediate next check. If toroidal stays at or near 100% on the second half, the verdict promotes to VALIDATED (non-provisional).
2. **Fix finding 82 text** — update "7/18" → "8/18" toroidal revival partitions to match `signed_revival.json`.
3. **Update `[[project_cipher_two_axis_domain_split]]` memory** — add this finding as the resolution of the open question and revise the empirical map to four regions.
4. **Toroidal-only R-15 sign-aware follow-up** — restrict to the 8 doubly-confirmed shapes; design a bonding/antibonding ordering test on those specifically.
5. **Multi-body cipher candidate test** — torus's native 2-cycle structure (π₁(T²) = ℤ × ℤ) makes it the cleanest substrate for testing whether a 2-body cipher operator predicts R-15 signed ρ from the (K_A, K_B) pair. Pre-register before running.

## Outputs

- This finding doc — `findings/91_toroidal_cipher_v12_5_match_rate.md`
- Per-N tabulation — embedded in this doc; agent computation only, no separate JSON written.
- Four-cell contingency — embedded in this doc.
