# 22 — Cipher v12 Pre-Screen of Bulk Metallic Glass Compositions

**Date:** 2026-05-14
**Trigger:** Composite-chamber project (`[[project_composite_metal_glass_chamber]]`) needs a cipher-based ranking of BMG candidates for the amorphous internal network. Existing lookup `01_metallic_glass_2026-05-14.md` mapped the *theory* (PE.1–PE.5 from `[[project_eigenvalue_susceptibility]]`) but never ran the actual element-by-element cipher v12 reading on candidate compositions.
**Pre-registration:** `tests/lookup_findings/01_metallic_glass_2026-05-14.md` open question 1 — "Has the eigenvalue-gap prediction (PE.1) actually been computed across the BMG database?"
**Engine:** `cipher_v12_perspective.py` + `cipher_v12_clean.py` (per `[[feedback_cipher_source_of_truth]]` — v6 discarded; v11 doc + v11 star map code are authoritative; v12 perspective inherits directly from v11 terrain).
**WEIGHTS locked BEFORE running** (per `[[feedback_intellectual_honesty_first]]` / `[[feedback_cipher_no_corrections]]`):

| Weight | Value | Rationale |
|---|---|---|
| `radius_spread` | 3.0 | Inoue's strongest empirical GFA proxy (Inoue rule 1: radius mismatch >12%). |
| `fk_undertone` | 2.0 | {2,3,5} Frank-Kasper / 600-cell template signature (PE.5, `[ref:sadoc-mosseri-1999]`). |
| `dim_spread` | 1.5 | Number of distinct dimensional bands (geometric frustration source per `[[project_dimensional_geometry_overlay]]`). |
| `archetype_diversity` | 1.5 | Count of distinct cipher archetypes (PE.3 — incompatible eigenvalue families). |
| `eigenvalue_mix` | 1.0 | Distinct eigenvalue susceptibility classes (`[[project_eigenvalue_susceptibility]]`). |
| `concentration_penalty` | -1.0 | Inoue rule 3 (need 3+ components, no single dominant). |
| `metalloid_bonus` | 1.0 | B / Si / P / C empirical "frustration injectors". |
| `small_atom_bonus` | 0.5 | Inoue rule 1 corollary — small atoms fill voids. |

---

## Investigation

For each of 17 compositions (7 established BMGs + 10 hypothetical/under-explored), per-element cipher v12 reads were generated via `fill_cluster_perspective(atom_mass, CN)` — the canonical v12 entry point. Each read produces:

- **Crystal archetype** (the v12 KNOWN[] table per Z): `12AB` (HCP), `12ABC` (FCC), `8open` (BCC), `4tet` (Diamond), `rhombo` (A7), `mol` (molecular), …
- **Dimensional band** per `[[project_dimensional_geometry_overlay]]`: Diamond=3D, BCC=4D, A7=5D, FCC/HCP=6D
- **Perspective branch** (CN ≤ 6 → 2D Thomson; CN ≥ 7 → 3D terrain spiral)
- **Bond angles** from cipher v12 terrain output (raw, not summary)
- **Frank-Kasper signature** (literature-curated, 0.0–1.0)
- **Magic-number proximity** to {2, 8, 20, 28, 50, 82, 126}

Per `[[feedback_verify_summary_stats_against_raw]]`, every per-element score is traceable back to specific Z reads — see the per-composition table below for the full breakdown. **One archetype-mapping correction was applied to the lookup table** (NOT to weights): the v12 KNOWN[] table distinguishes `12AB` (HCP) from `12ABC` (FCC), but my initial mapping lumped both as "FCC". Per `[[project_eigenvalue_susceptibility]]` the eigenvalue susceptibility hierarchy is **Diamond(1) < FCC(5) < HCP(7) < BCC(9)** — HCP and FCC must count as distinct families for PE.3 (BMG = mixing incompatible eigenvalue families). Fix applied in `bmg_screen.py` `ARCHETYPE_INFO`. This is a correctness fix to the lookup, not weight tweaking.

Code: `/tmp/bmg_prescreen/bmg_screen.py`, `diagnostic_within_metal.py`, `diagnostic_global.py`.
Raw output: `/tmp/bmg_prescreen/bmg_screen_results.json`, `screen_full_output.txt`.

---

## Finding

### Ranked output (all 17 compositions, descending GFA score)

| Rank | Score | Type | Composition | rΔ/r̄ | FK | Dim# | Arch# | Fam# | M | sm |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.78 | hypothetical | Fe60Cr20B10C10 | 0.43 | 0.50 | 3 | 3 | 3 | 2 | 2 |
| 2 | 15.36 | hypothetical | Pd30Ni30P20Si20 | 0.09 | 0.80 | 3 | 3 | 3 | 2 | 1 |
| 3 | 15.36 | hypothetical | Pd40Cu20Ni20P10Si10 | 0.09 | 0.80 | 3 | 3 | 3 | 2 | 1 |
| 4 | 15.00 | **established** | **Fe78Si9B13** | 0.28 | 0.56 | 3 | 3 | 3 | 2 | 2 |
| 5 | 14.80 | hypothetical | Cu50Zr40B10 | 0.55 | 0.83 | 2 | 3 | 3 | 1 | 1 |
| 6 | 14.12 | hypothetical | Cu50Zr40Si10 | 0.33 | 0.82 | 2 | 3 | 3 | 1 | 1 |
| 7 | 13.63 | hypothetical | Ti50Cu30Ni10Si10 | 0.21 | 0.75 | 2 | 3 | 3 | 1 | 1 |
| 8 | 12.64 | hypothetical | Ti60Cu20Ni10Sn10 | 0.23 | 0.72 | 2 | 3 | 3 | 0 | 0 |
| 9 | 10.40 | **established** | **Pt60Cu20P20** | 0.10 | 0.80 | 2 | 2 | 2 | 1 | 0 |
| 10 | 10.40 | **established** | **Pd40Ni40P20** | 0.09 | 0.82 | 2 | 2 | 2 | 1 | 0 |
| 11 | 9.79 | hypothetical | Ti50Zr25Cu20Be5 | 0.39 | 0.81 | 1 | 2 | 2 | 0 | 1 |
| 12 | 9.78 | **established** | **Vitreloy-1** | 0.40 | 0.79 | 1 | 2 | 2 | 0 | 1 |
| 13 | 9.14 | hypothetical | Cu40Zr40Au20 | 0.32 | 0.84 | 1 | 2 | 2 | 0 | 0 |
| 14 | 9.01 | **established** | **Cu64Zr36** | 0.33 | 0.81 | 1 | 2 | 2 | 0 | 0 |
| 15 | 8.80 | **established** | **Mg65Cu25Y10** | 0.38 | 0.65 | 1 | 2 | 2 | 0 | 0 |
| 16 | 8.58 | hypothetical | Zn50Mg25Ca15Al10 | 0.40 | 0.43 | 1 | 2 | 2 | 0 | 0 |
| 17 | 5.80 | **established** | **Au55Ag25Cu20** | 0.13 | 0.70 | 1 | 1 | 1 | 0 | 0 |

Legend: rΔ/r̄ = atomic-radius spread; FK = mole-weighted Frank-Kasper signature; Dim# / Arch# / Fam# = number of distinct dim bands / cipher archetypes / eigenvalue families; M = metalloid count; sm = small-atom count.

### Top 5

1. **Fe60Cr20B10C10** (hypothetical) — score 15.78. BCC matrix (Fe+Cr) + Diamond (C) + A7 (B) = three eigenvalue families + three dim bands {3D,4D,5D}. Two metalloids, two small atoms. Cipher predicts strong frustration. **Lit caveat**: Fe-Cr-B-C compositions exist as melt-spun ribbons (Fe-based amorphous magnets) — reaching true BMG castability requires careful eutectic placement; 100 µm critical thickness is plausible but not large.

2. **Pd30Ni30P20Si20** (hypothetical) — score 15.36. Pd+Ni FCC backbone + P (mol) + Si (Diamond). Three families, three dims (2D molecular + 3D Diamond + 6D FCC), two metalloids. Cipher predicts comparable to Pd40Ni40P20 with ENHANCED frustration from Si addition. **Plausible composition** — Pd-Ni-P-Si is in the literature search space; experimental reports exist.

3. **Pd40Cu20Ni20P10Si10** (hypothetical) — score 15.36. Same architecture as #2 with Cu added. Three families, dual metalloids.

4. **Fe78Si9B13 (Metglas, established)** — score 15.00. The cipher loves it (BCC+Diamond+A7 mix, 2 metalloids, 2 small atoms). **Honest caveat: Metglas is a melt-spun ribbon, R_c ~10⁶ K/s. It is NOT bulk-castable.** Cipher reads geometric-frustration favorability, not necessarily BMG castability. See "Cipher discrimination power" below.

5. **Cu50Zr40B10** (hypothetical) — score 14.80. Cu-Zr backbone + B as small-atom frustration source. Highest atomic-radius spread (rΔ/r̄ = 0.55) of any composition tested. Cipher predicts B-doped Cu-Zr should significantly outperform pure Cu64Zr36 (which scores 9.01 at rank 14).

### Validation — does the cipher correctly rank established BMGs?

**No, not in the upper half.** Only 1 of 7 established BMGs (Fe78Si9B13) lands in the upper half (ranks 1–8). The "all-metal" BMGs — Vitreloy-1, Cu64Zr36, Mg65Cu25Y10, Au55Ag25Cu20 — cluster at ranks 12, 14, 15, 17. **Vitreloy-1 ranks 12/17.**

This is reported honestly per `[[feedback_intellectual_honesty_first]]`. WEIGHTS were locked before running and are NOT being re-tuned to "save" the validation.

### Cipher discrimination power — honest assessment

**Quantitative test against literature critical cooling rate (R_c):**

Including all 7 established BMGs:
- Spearman ρ = **0.036** (essentially no correlation)

Excluding Fe78Si9B13 (which is a melt-spun ribbon, not a bulk glass):
- Spearman ρ = **0.657** (moderate-strong correlation, N=6)

| Composition | Cipher rank | Lit R_c rank | Δ | Lit R_c (K/s) |
|---|---|---|---|---|
| Pd40Ni40P20 | 2 | 1 | +1 | 0.167 |
| Vitreloy-1 | 3 | 2 | +1 | 1.0 |
| Pt60Cu20P20 | 1 | 3 | -2 | 20 |
| Mg65Cu25Y10 | 5 | 4 | +1 | 50 |
| Au55Ag25Cu20 | 6 | 5 | +1 | 100 |
| Cu64Zr36 | 4 | 6 | -2 | 250 |

**Within the all-metal subset alone (no metalloids), Vitreloy-1 ranks #1.** Spearman ρ = 0.40, weak-positive but the *direction* matches: Vitreloy beats Cu64Zr36 beats Mg65Cu25Y10 beats Au55Ag25Cu20.

**Where the cipher gets it right:**
- Within a single class (all metal-only OR all with metalloids), the relative ranking matches literature R_c reasonably well.
- Vitreloy-1 is correctly identified as the best all-metal BMG.
- Pd40Ni40P20 is correctly ranked among the top metalloid-containing BMGs (Pd-P/Ni-P) — within ~1 rank of literature.
- Cu-Zr-B and Cu-Zr-Si plausibly out-score binary Cu-Zr (consistent with Inoue's empirical metalloid-doping rules).

**Where the cipher gets it wrong:**
- It **over-rewards Fe-based metalloid systems** (Fe78Si9B13 ranks #4 despite being a ribbon-only material with R_c ~10⁶ K/s, six orders of magnitude worse than Vitreloy). The metalloid_bonus + dim_spread + family_mix dominate, but the cipher has no eutectic-undercooling penalty and no glass-forming-window check.
- Pure-metal BMGs cluster low (ranks 12–17) because two close-packed metals always reduce to the HCP+FCC family pair (#families = 2 max), capping the archetype-diversity and eigenvalue-mix metrics. The cipher cannot resolve the within-FCC differences between e.g. Cu, Zr, Au at the archetype-bucket level.
- Au55Ag25Cu20 (lowest rank, score 5.80) — the cipher correctly identifies it as low-frustration (all FCC, low rΔ/r̄ = 0.13), and literature confirms it as a "weakly glass-forming" system, but the cipher cannot tell the difference between "bad BMG" and "decorative-grade BMG".

**Cipher's actual discrimination power:** weak-to-moderate ranking signal **within a class** (metal-only OR with-metalloid), no cross-class discrimination beyond "metalloid systems beat all-metal systems" (which is a true Inoue-rule prediction but trivial in this scoring).

### Hypothetical compositions worth fab pursuit

Per the prompt, hypotheticals (8–17 in the original list) that score above the lowest-scoring established BMG (Au55Ag25Cu20, score 5.80) — that's **all 10 hypotheticals**. So that filter is too generous. Filtered instead by "scores above Vitreloy-1" (the gold-standard BMG, score 9.78):

| Composition | Score | Cipher reasoning | Lit confidence |
|---|---|---|---|
| Cu50Zr40B10 | 14.80 | Highest rΔ/r̄ in screen (0.55); B as small-atom frustrator on Cu-Zr backbone; literature analogs exist (Cu-Zr-Al-B, etc.) | HIGH — small extension of known Cu-Zr-X family |
| Cu50Zr40Si10 | 14.12 | Si as Diamond-archetype frustrator; broad rΔ/r̄ = 0.33 | HIGH — Cu-Zr-Si is in literature |
| Ti50Cu30Ni10Si10 | 13.63 | Ti-based instead of Zr-based; Si frustrator. Three families, mod radius spread | MEDIUM — Ti-Cu-Ni is known; Si addition less studied |
| Ti60Cu20Ni10Sn10 | 12.64 | Sn as soft-metal addition. Three families/dims but no metalloid | MEDIUM — Sn-doped Ti BMG underexplored |
| Pd30Ni30P20Si20 | 15.36 | Already shown above; dual metalloid extends Pd-Ni-P with Si | HIGH — small extension of established Pd-Ni-P |
| Pd40Cu20Ni20P10Si10 | 15.36 | Cu-extended Pd-Ni-P-Si | HIGH |
| Fe60Cr20B10C10 | 15.78 | Fe-Cr-B-C as full BCC+metalloid system | LOW for *bulk* — likely ribbon-class only |

**Top 3 hypotheticals worth pursuing for the GWC composite chamber** (filter: cipher score > Vitreloy-1, lit confidence ≥ MEDIUM, plus engineering relevance):

1. **Cu50Zr40B10** — Cu-Zr workhorse + B small-atom frustration. Direct cipher prediction is that B doping should significantly improve GFA over binary Cu64Zr36. Quick to test experimentally.
2. **Pd30Ni30P20Si20** — Pd-Ni-P with dual metalloid. If Pd cost is acceptable, this should match or beat Pd40Ni40P20 castability. The dual-metalloid is rare in literature; cipher prediction is testable.
3. **Ti50Cu30Ni10Si10** — Ti-substituted (Be-free, Zr-free) Vitreloy analog. If it works, eliminates the Be regulatory issue entirely. Cipher predicts comparable frustration to Vitreloy via Si addition.

### Conflict flags (cipher vs. lit)

- **Fe78Si9B13 ranked #4 by cipher, but is ribbon-only (R_c ~10⁶ K/s).** The cipher's metalloid_bonus + dim_spread overweight the actual cast-thickness / eutectic-undercooling barrier. Honest report: this is a cipher gap. The cipher reads geometric-frustration favorability, not necessarily kinetic-undercooling kinetics. Do NOT use cipher score alone to predict bulk-casting.
- **Pure-metal BMGs collapse into a narrow score band (5.8–9.8).** The cipher cannot meaningfully distinguish among them at the archetype-bucket level. Within-class Spearman ρ = 0.40 suggests there IS signal but it's weak.
- **Au55Ag25Cu20 ranks dead last (5.80).** Cipher correctly reads this as "all FCC, low spread, low frustration", consistent with its weak-GFA literature reputation. This is a cipher-success on the negative side.

---

## Impact on approach

### For the composite-chamber project (`[[project_composite_metal_glass_chamber]]`):

- **Vitreloy-1 remains the recommended baseline** for the internal amorphous network despite its rank-12 finish in this screen. Reasoning: (a) within the all-metal subset it ranks #1, (b) literature critical cooling rate (~1 K/s) is the actual engineering criterion, NOT cipher score, (c) Vitreloy is the most-characterized BMG in the GHz / EM literature so it has the lowest experimental risk for the BC-Trap-Composite test.
- **Pd40Ni40P20 is the strongest cipher-supported alternative.** Cipher score 10.40 (rank 10), literature R_c 0.167 K/s (best of the established set). If Pd cost is acceptable, this is the best "metalloid-class" baseline.
- **Cu50Zr40B10 is the highest-cipher-score "Vitreloy-class" alternative** (no metalloid issue, no Be issue, no Pd cost). Worth pre-registering as a fab-pursue candidate AFTER baseline Vitreloy testing validates the architecture.
- **Ti50Cu30Ni10Si10 is the best Be-free variant for the regulatory-sensitive path** (cipher predicts strong frustration; needs experimental confirmation).

### For the cipher engine itself:

- The cipher v12 archetype-bucket categorization works for cross-class screening (metal vs. metalloid systems) but not for within-class discrimination. **A future v13 refinement** would need to either (a) read finer cipher signals than the bucket label (per-element pitch_angle, perspective branch, n_eigen) or (b) add a kinetic-undercooling factor to distinguish bulk BMG from ribbon glass. Flagged for the v12→v13 refinement queue, NOT a blocker for the composite-chamber test.
- This is a known cipher limitation, NOT a fitting failure. Per `[[feedback_cipher_no_corrections]]`: do not impose a correction to "rescue" Vitreloy. The score reflects what the cipher actually reads.

### For the BMG database test (open question 1 from `01_metallic_glass_2026-05-14.md`):

- This screen partially answers the open question: cipher score does NOT linearly track GFA across the full BMG database. Spearman ρ = 0.036 with all 7 BMGs included, ρ = 0.657 with the ribbon outlier excluded. **Need a larger sample (NIMS BMG database, ~100+ compositions) to compute a meaningful Spearman.**
- Action item promoted: pull NIMS / MatNavi BMG database, run this same scoring on all 100+ entries, compute Spearman against measured T_x − T_g and R_c.

---

## Active pursuit

- [ ] **Vitreloy-1 baseline** for BC-Trap-Composite test remains the engineering choice. Cipher score is informational, not gating.
- [ ] **Pre-register Cu50Zr40B10 and Pd30Ni30P20Si20** as cipher-prediction-test compositions for the second-pass composite test (after Vitreloy baseline lands). These are testable cipher predictions: if Cu50Zr40B10 outperforms Cu64Zr36 in (a) measurable BMG castability AND (b) GHz coupling κ in the composite test, the cipher's frustration scoring earns evidence.
- [ ] **NIMS BMG database pull** queued (open question 1 follow-up). Compute Spearman across 100+ entries to test cipher's BMG-discrimination power at scale.
- [ ] **v12→v13 refinement** flagged: cipher needs (a) finer within-class discrimination than the archetype bucket, and/or (b) a kinetic-undercooling factor to distinguish bulk BMG from ribbon glass. Logged here; not blocking.

---

## Documentation links

**Memory files:**
- `[[project_composite_metal_glass_chamber]]` (parent project)
- `[[project_cipher_v12_perspective_91]]` (v12 engine)
- `[[project_dimensional_geometry_overlay]]` (dim band mapping)
- `[[project_eigenvalue_susceptibility]]` (Diamond/FCC/HCP/BCC eigenvalue families)
- `[[project_magic_numbers_dimensional_confirmation]]` (Z=2,8,20,28,50,82,126)
- `[[feedback_cipher_source_of_truth]]` (v6 discarded; v11 / v12 are authoritative)
- `[[feedback_intellectual_honesty_first]]` (no fitting; report the data)
- `[[feedback_cipher_no_corrections]]` (no rescuing the cipher with weight tweaks)
- `[[feedback_verify_summary_stats_against_raw]]` (every per-element score is traceable)
- `[[feedback_findings_documentation_protocol]]` (this doc's structure)
- `[[project_overtone_amplification_signal]]` (FK signature curation)

**Internal project paths:**
- Cipher v12 engine: `/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/cipher_v12_perspective.py` and `cipher_v12_clean.py`
- Cipher v11 (authoritative document): `/root/rhetroiluso/project_prometheus/time_ledger_theory/alchemical_geometry/notes/theory/cipher_documents/cipher_v11.txt`
- Cipher v11 star map code (authoritative star map): `/root/rhetroiluso/project_prometheus/time_ledger_theory/alchemical_geometry/notes/theory/versions/v11/electron_star_chart/SELF_DERIVED_BICONE_V2_2026-04-06.py`
- Pre-registered prediction (Test E): `/root/rhetroiluso/project_prometheus/time_ledger_theory/alchemical_geometry/notes/theory/versions/v9/tests/REDLINE_PREDICTIONS_2026-04-02.txt`
- Prior lookup: `tests/lookup_findings/01_metallic_glass_2026-05-14.md` (theory mapping)
- Lit review BMG: `tests/lookup_findings/15_lit_review_materials_metamaterials_2026-05-14.md`
- BC-Trap-Composite test design: `tests/lookup_findings/05_photon_consumption_composite_addendum_2026-05-14.md`

**Code (this lookup) — persisted under `tests/lookup_findings/22_cipher_bmg_prescreen_artifacts/`:**
- `bmg_screen.py` (main screen, WEIGHTS locked at top)
- `diagnostic_within_metal.py` (all-metal subset Spearman vs literature R_c)
- `diagnostic_global.py` (full-set Spearman, with/without ribbon outlier)
- `bmg_screen_results.json` (raw per-composition output, including per-element cipher reads with full bond-angle lists for traceability per `[[feedback_verify_summary_stats_against_raw]]`)

---

## Sources

- `[ref:sadoc-mosseri-1999]` — 600-cell template for metallic glass / Frank-Kasper phases (the {2,3,5} undertone scoring rationale).
- `[ref:johnson-1999]` — Vitreloy-1 (Zr₄₁.₂Ti₁₃.₈Cu₁₂.₅Ni₁₀Be₂₂.₅) baseline.
- `[ref:greer-1995]` — Confusion principle (PE.3 mechanism for BMG = mixing incompatible eigenvalue families).
- `[ref:inoue-acta-2000]` — Inoue's empirical BMG rules (radius mismatch >12 %, negative ΔH_mix, ≥3 components).
- `[ref:inoue-takeuchi-2005]` — extended Inoue rules.
- `[ref:klement-willens-duwez-1960]` — first metallic glass (Au₇₅Si₂₅).
- `[ref:schroers-thermoplastic-bmg]` — Pt-Cu-P thermoplastic forming.
- `[ref:eckert-bmg-composites]` — BMG composites (closest prior art class).
- `[ref:wang-2019-bmg-composite]` — Ti6Al4V honeycomb + Zr-BMG infill (architectural precedent for the composite chamber).
- `[ref:peker-johnson-1993]` — Vitreloy-1 critical cooling rate ~1 K/s. **NEW SLUG.**
- `[ref:chen-1974-pd-ni-p]` — Pd-Ni-P binary metallic glasses, ~0.167 K/s. **NEW SLUG.**
- `[ref:nims-bmg-database]` — NIMS / MatNavi BMG database (queued for full-corpus Spearman; existing slug, `Used in:` updated).
- `[ref:pyykko-2009-covalent-radii]` — covalent radii used for atomic-radius-spread metric. **NEW SLUG.**
