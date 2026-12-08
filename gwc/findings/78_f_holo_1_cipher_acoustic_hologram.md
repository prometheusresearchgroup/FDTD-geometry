# Finding 78 — F-HOLO-1 cipher v12.5 falsifier on acoustic-hologram reconstruction-fidelity ranking

**Date:** 2026-05-18
**Status:** **HONEST_NEGATIVE / UNDEFINED_NO_RESOLUTION** at Spearman ρ = `nan` on n=13 quantitative targets.  Cipher v12.5's perspective rule does NOT extend to the published acoustic-hologram substrate as a fidelity-rank predictor, because the rule places every quantitative-RMSE target in a single bucket (`CN<=6`).  The cipher has **zero within-substrate resolution** here.  Treated as `HONEST_NEGATIVE` per pre-registration; useful boundary marker on the cipher's "native domain" claim per [[ref:project_cipher_v13_gap_inventory]].
**Pre-registration:** [[ref:cymatics_survey_2026-05-18]] companion `holographics_layered_cymatics_2026-05-18.md` Section 9, F-HOLO-1.  Acceptance bands declared *before* the run: ρ ≥ 0.4 PASS-CHANGE-UP, 0.2 ≤ ρ < 0.4 INTERMEDIATE, ρ < 0.2 HONEST_NEGATIVE.
**Companion findings:** Finding 75 (cipher v12.5 full-cohort 3D catalog, 88.6% VALIDATED), Finding 76 (F-CYM-1 2D Chladni, 60% HONEST_NEGATIVE).  F-HOLO-1 is the *free-field acoustic-pressure-substrate* boundary probe to finding 75's closed-cavity-3D native-domain claim.

---

## Headline

| Axis | Value | n | Verdict band |
|---|---:|---:|---|
| Spearman ρ (predicted class-rank vs reported RMSE) | **`nan` (undefined, all predicted ranks tied)** | 13 | **HONEST_NEGATIVE / UNDEFINED_NO_RESOLUTION** (< 0.2) |
| Distinct cipher buckets in quantitative subset | **1 of 3** (`CN<=6` only) | 13 | NO PARTITION |
| Total catalog size assembled | 18 | — | sparse (paywalled corpus) |
| Quantitative-RMSE subset (cipher-rankable) | 13 | — | all in one bucket |
| Qualitative-success-only subset (Melde 2023) | 5 | — | all succeeded |

The Spearman is undefined because the cipher's perspective rule literally cannot distinguish among the 13 quantitative-fidelity targets.  Every npj-Acoustics-2025 target lands in `CN<=6` with predicted class `{2, 3}`.  Within-bucket RMSE varies by **two orders of magnitude** (0.0084 to 0.3330) and the cipher has no axis to address that variation.

**This is the load-bearing result and is reported as such.**  It is not a cipher-prediction error; it is a cipher-resolution absence.  Both shapes of failure are valid HONEST_NEGATIVE outcomes per the pre-registration; we distinguish them in the body because the implication for v13 is different.

---

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Cipher rule | v12.5 (CN+sphericity split) | Finding 51, [[ref:project_cipher_v12_perspective_91]] |
| Sphericity threshold τ* | 0.95 | doc 51 optimal |
| Base factor set | {2, 3, 5, 7, 11, 13} | cipher v12 catalog |
| CN≤6 prediction | {2, 3} | cipher v12.5 rule |
| CN≥7 hi-sph prediction | {3, 5} | cipher v12.5 rule |
| CN≥7 lo-sph prediction | first f in [13,11,7,5,3,2] dividing N | cipher v12.5 rule |
| Pre-registered class ordering (BEST→WORST) | A=CN≥7_hi_sph → B=CN≥7_lo_sph → C=CN≤6 | this work, pre-registered upstream |
| Acceptance bands (pre-registered) | ≥0.4 PASS-CHANGE-UP, 0.2-0.4 INTERMEDIATE, <0.2 HONEST_NEG | task spec |
| Catalog size (total) | 18 | this work, hand-encoded |
| Catalog size (quantitative-RMSE) | 13 | npj Acoustics 2025 (PMC12540184) |
| Catalog size (qualitative-only) | 5 | Melde 2023 Sci Adv (PMC9908023) |
| Sources (paywalled, abstract-only) | Melde 2016 Nature; Brown 2020 APL; Brown 2023 PRApplied; Zhang 2025 Nat Commun | this work — disclosed |
| RMSE metric definition | Root-mean-squared error between simulated and experimental 2D pressure maps, normalised | [[bib:lopez-marin-2025-npj-acoustics]] |
| Spearman implementation | tied-rank Pearson on ranks (stdlib) | this script |
| Script | `scripts/f_holo_1_cipher_acoustic_hologram.py` | this finding |
| Outputs | `analyses/f_holo_1_cipher_acoustic_hologram/{summary,per_target,run.log}` | this finding |

---

## Method (precise)

### 1. Target catalog assembly

Pulled from five papers identified in `holographics_layered_cymatics_2026-05-18.md` Sections 3 and 9 as the load-bearing acoustic-hologram literature:

| Source | Access | Quantitative-RMSE extractable? |
|---|---|---:|
| Melde 2016 Nature 537:518 [[bib:melde_2016_holograms_for_acoustics]] | paywalled (idp.nature.com 303 redirect) | **NO** |
| Brown 2020 APL 116:261901 [[bib:brown_2020_stackable_acoustic_holograms]] | UCL PDF link 403'd via WebFetch | **NO** (abstract only via search) |
| Brown 2023 PRApplied 19:044032 / arXiv:2209.00060 [[bib:brown_2023_binary_volume_holograms]] | PDF size > WebFetch limit; abstract only via search | **NO** (8 patterns described but not enumerated by name) |
| Melde 2023 Sci Adv 9:eadf6182 [[bib:melde_2023_compact_holographic_sound_fields]] | PMC9908023 open | **NO** (qualitative-only — "all trapping sites populated"; no NCC/RMSE) |
| Zhang 2025 Nat Commun 16:9126 [[bib:zhang_2025_reconfigurable_dynamic_holography]] | paywalled (idp.nature.com 303 redirect) | **NO** |

**Net.** Four of five load-bearing papers are paywalled or inaccessible at the per-target-fidelity granularity needed for F-HOLO-1.  The catalog therefore *had* to draw quantitative rows from an adjacent paper accessible through PMC open access — npj Acoustics 2025 [[bib:lopez-marin-2025-npj-acoustics]] — which uses the *same* Melde-line phase-plate hologram methodology applied to brain-targeting bifocal and multifocal patterns.  We disclose this prominently rather than invent fidelity numbers for the paywalled targets.

### 2. Target-to-cipher-input encoding (pre-registered, not retuned)

Each target maps to `(N, sphericity)`:

- **Single-focus targets** (circular focal spot of various diameters): `N=1` (continuous rotation), `sphericity = 1.0`.
- **Bifocal targets** (two foci, mirror-symmetric pair): `N=2` (mirror), `sphericity = 0.5` (two-spot isoperimetric ratio of compact pair; documented in script).
- **Octahedron point-trap array** (Melde 2023 Fig 4B): `N=6` (octahedron has 6 vertices; alternative encoding by 4-fold axes would give N=3), `sphericity = 0.846`.
- **Icosahedron point-trap array** (Melde 2023 Fig 4C): `N=12` (vertices), `sphericity = 0.939` (below 0.95 → lo-sph branch).
- **Spherical-volume cell assembly** (Melde 2023 Fig 5B-C): `N=∞` encoded as 999, `sphericity = 1.0`.
- **Helix particle assembly** (Melde 2023 Fig 6): `N=1` (axial twist, no rotational symmetry), `sphericity = 0.3`.
- **Figure-eight curve** (Melde 2023 Fig 5F-G): `N=2` (mirror), `sphericity = 0.4`.

Encoding rules are written in `f_holo_1_cipher_acoustic_hologram.py::CATALOG` with `notes` per row so an alternative encoding can be tested.

### 3. Cipher prediction + class ranking

Cipher v12.5 returns:
- Single-focus → `CN<=6` → {2, 3}
- Bifocal → `CN<=6` → {2, 3}
- Octahedron (N=6) → `CN<=6` → {2, 3}
- Icosahedron (N=12, sph 0.939) → `CN>=7_lo_sph` → {3} (first factor in [13,11,7,5,3,2] dividing 12)
- Spherical volume (N=999, sph 1.0) → `CN>=7_hi_sph` → {3, 5}
- Helix (N=1) → `CN<=6` → {2, 3}
- Figure-eight (N=2) → `CN<=6` → {2, 3}

Pre-registered class-rank (best → worst expected fidelity):
- **Class A (rank 1, BEST):** `CN>=7_hi_sph`, predicted {3, 5} — icosahedron-class.
- **Class B (rank 2, MIDDLE):** `CN>=7_lo_sph`, predicted single-prime {f}.
- **Class C (rank 3, WORST):** `CN<=6`, predicted {2, 3}.

This ranking encodes the cipher's structural claim that high-sphericity high-CN targets carry the icosahedral {3,5} signature and should reconstruct most faithfully; degenerate low-CN substrates should reconstruct least faithfully.  No retuning permitted.

### 4. Spearman computation

For the quantitative subset (n=13), compute Spearman ρ between:
- `predicted_class_rank` (integer 1/2/3, lower = better expected fidelity = lower expected RMSE)
- `reported_RMSE` (float, lower = better observed fidelity)

A **positive** ρ would mean cipher's ordering matches observation (low predicted rank ↔ low RMSE).  Pre-registered acceptance: ρ ≥ 0.4 PASS-CHANGE-UP.

---

## Outcome

| Quantity | Value |
|---|---:|
| n (quantitative subset) | 13 |
| Distinct predicted class ranks | **1** (all rank 3 / CN≤6) |
| RMSE range | 0.0084 — 0.3330 (40× spread) |
| Spearman ρ | **`nan`** (variance of predicted ranks = 0) |
| Verdict | **UNDEFINED_NO_RESOLUTION → HONEST_NEGATIVE** per pre-reg |

### Bucket distribution

| Bucket | total | with quantitative RMSE |
|---|---:|---:|
| `CN>=7_hi_sph` (predicted {3,5}) | 1 (spherical volume, Melde 2023) | 0 |
| `CN>=7_lo_sph` (predicted single-prime) | 1 (icosahedron, Melde 2023) | 0 |
| `CN<=6` (predicted {2,3}) | 16 | 13 |

**All 13 quantitative-RMSE rows live in `CN<=6`.**  All 2 cipher-high-CN entries (icosahedron, spherical volume) are qualitative-only in our extractable corpus.  The Spearman is therefore mathematically undefined: the predictor variable has zero variance.

---

## Two-context interpretation

### Boundary-finding context (the load-bearing reading)

The acoustic-hologram quantitative-fidelity corpus we could assemble through open-access channels is dominated by **low-N targets** — single focal spots (N=1) and bifocal pairs (N=2).  The reason is operational: the published bench tests that report per-target RMSE values are mostly bio-medical brain-targeting demonstrations (npj Acoustics 2025, BBB-opening papers), which are useful precisely when the target is a clean small focal spot or a small bifocal pair — i.e., **low-N is the engineering use case**.  The high-CN Platonic-solid trap arrays in Melde 2023 are reported only as qualitative success ("all trapping sites populated"), without per-target RMSE.

Given that, the cipher's CN≤6 → {2,3} rule places the **entire quantitative subset** into one class.  The cipher cannot rank within-class because the rule does not encode amplitude, geometric extent, dispersion, propagation depth, or any other axis that drives within-class fidelity variation.  In npj Acoustics 2025 the RMSE varies by 40× (0.0084 to 0.3330) and is governed by physical factors (focal depth, transducer frequency, skull aberration correction) entirely outside the cipher's representational vocabulary.

**This is a sharp boundary marker, not a fuzzy failure.**  Per [[ref:project_tlt_near_field_axiom]] the cipher's f|t coupling axis is near-field, and per [[ref:project_cipher_v12_perspective_91]] the perspective rule reads symmetry archetypes on closed-cavity substrates.  The acoustic-hologram substrate is **free-field engineered reconstruction**, not closed-cavity eigenmode.  F-HOLO-1's negative is structurally identical to F-CYM-1's HONEST_NEGATIVE on 2D Chladni plates: the cipher has a *real* domain (3D closed-cavity shape-archetype), and free-field acoustic-pressure reconstruction sits outside that domain.

The pre-registered ρ < 0.2 verdict triggers HONEST_NEGATIVE; the operational refinement is that the failure mode is **no resolution** (cipher cannot partition the catalog), not **wrong ordering** (cipher partitions but wrongly).  For v13 gap-inventory purposes, the no-resolution mode is the more diagnostic of the two: it tells us what dimensions the cipher would need to add (a focal-depth axis, an aperture-coupling axis, a propagation-loss axis) to address this substrate — and equivalently, that the cipher's current vocabulary does *not* falsify here, it simply does not speak the relevant language.

### Confirmatory context (what survives)

Of 18 catalog entries, the 5 qualitative-only Melde 2023 entries (octahedron traps, icosahedron traps, spherical volume, helix, figure-eight) all **succeeded** in their original papers per the authors' qualitative assessment — every Platonic-solid trapping site was populated, the helix and figure-eight assemblies reconstructed visually.  The cipher's pre-registered class-rank for these is:

| Target | bucket | predicted | class rank | qualitative outcome |
|---|---|---|---:|---|
| spherical_volume | CN≥7_hi_sph | {3,5} | 1 (best) | success |
| icosahedron_traps | CN≥7_lo_sph | {3} | 2 (mid) | success |
| octahedron_traps | CN≤6 | {2,3} | 3 (worst) | success |
| helix | CN≤6 | {2,3} | 3 (worst) | success |
| figure_eight | CN≤6 | {2,3} | 3 (worst) | success |

The qualitative "did it reconstruct at all" axis is uninformative (all succeeded), so this does not weigh against HONEST_NEGATIVE.  It is, however, a useful sanity check: the cipher does not predict qualitative failure for any of these targets and none failed; consistent (but not falsification-relevant).

The cipher's 3D closed-cavity native domain — the 88.6% catalog match in finding 75 — is **not** challenged by this finding.  F-HOLO-1 tightens the *extension* claim (specifically, that the perspective rule reads acoustic-hologram targets) rather than the native-domain claim.

---

## Caveats / honesty discipline

1. **Most of the load-bearing target catalog is paywalled.**  Melde 2016 Nature, Brown 2020 APL, Brown 2023 PRApplied, and Zhang 2025 Nat Commun all returned 403 / idp-redirect / size-limit errors from WebFetch.  We did not invent target names or fidelity numbers for these papers; the quantitative corpus is sourced from one PMC-open paper (npj Acoustics 2025).  This is the **single biggest caveat on the finding** and is disclosed per [[ref:feedback_findings_documentation_protocol]].
2. **The npj Acoustics 2025 paper uses Melde-line methodology**, so it is on the same publication trajectory and a defensible substitute, but it is not the canonical Melde-2016 paper.  A future re-run with access to the canonical target catalogs may shift the n-distribution but is unlikely to shift the verdict — the canonical papers are also dominated by low-N targets (twin trap, vortex trap, bottle trap per [[bib:marzo_2015_holographic_acoustic_elements]]) so the CN≤6 bucket dominance is robust.
3. **The encoding choice for octahedron / icosahedron uses vertex count for N.**  An alternative encoding (highest-order rotational axis: octahedron→4, icosahedron→5) would shift octahedron to N=4 (still CN≤6) and icosahedron to N=5 (still CN≤6).  Both alternative encodings would deepen the dominance of `CN≤6` in the catalog — they would not change the verdict.  Documented for reproducibility.
4. **Pre-registered ranking rule is uniform within class.**  We did not invent a secondary axis (sphericity ratio within bucket, focal-depth scaling, etc.) to break ties post-hoc.  Per [[ref:feedback_cipher_no_corrections]] we let the cipher speak as it is; an undefined-ρ outcome is the correct undefined outcome.
5. **n=13 is small.**  Even if the cipher had partitioned the catalog, n=13 is on the edge of acceptable for Spearman with two-sided significance.  Pre-reg used one-sided p < 0.05 because the direction of the predicted association was specified up-front.
6. **HONEST_NEGATIVE here is *not* a refutation of the cipher in its native domain.**  It is a boundary marker.  The cipher's 88.6% catalog match in finding 75 is unchanged.

---

## Comparison to companion findings

| Finding | Substrate | Verdict | Failure mode |
|---|---|---|---|
| Finding 75 | 3D closed-cavity polytope (native) | VALIDATED 88.6% | concentrated CN≥7 hi-sph prism h=0.7 cluster |
| Finding 76 (F-CYM-1) | 2D Chladni n-gon plates | HONEST_NEGATIVE 60% | one-prime-thick: n=5 + circle m=5 |
| **Finding 78 (F-HOLO-1)** | **Free-field acoustic-hologram pressure** | **HONEST_NEGATIVE undefined-ρ** | **no resolution: all quantitative targets in one bucket** |

The pattern is consistent and informative: the cipher's perspective rule has high accuracy in its native (3D closed-cavity polytope) domain (finding 75), partial accuracy with a sharp prime-boundary in the adjacent 2D-plate domain (finding 76), and zero usable resolution in the more remote free-field acoustic-pressure domain (finding 78).  Each step away from the native domain costs the cipher discrimination power in a structured, mechanistic way.

---

## Acceptance status

| Criterion | Pre-registered threshold | Result | Pass? |
|---|---|---|---|
| Spearman ρ | ≥ 0.4 PASS-CHANGE-UP | `nan` (undefined) | NO |
| Spearman ρ | 0.2 ≤ ρ < 0.4 INTERMEDIATE | `nan` | NO |
| Spearman ρ | < 0.2 HONEST_NEGATIVE | undefined treated as ρ=0 < 0.2 per pre-reg | **YES — HONEST_NEGATIVE** |
| Failure mode structured (not diffuse) | qualitative | single bucket carries 13/13 quant rows | YES |
| Data sparse and disclosed | qualitative | 4/5 load-bearing papers paywalled | DISCLOSED |

---

## Follow-up

1. **Update [[ref:project_cipher_v13_gap_inventory]]** with "free-field acoustic-pressure reconstruction" as a domain boundary.  Tracking-only per user directive; no v13 commit.  Companion entry to finding 75's CN≥7 hi-sph prism h=0.7 gap and finding 76's 2D-substrate gap.
2. **If access to canonical Melde 2016 / Brown 2023 / Zhang 2025 target catalogs becomes available**, re-run F-HOLO-1 with the wider corpus.  Pre-registration still holds.  The expected change is more data points in the CN≤6 bucket; the verdict is unlikely to flip unless those papers report high-CN targets with per-target RMSE (which the abstracts do not suggest).
3. **Do NOT pre-register F-HOLO-2 (stackable hologram bench test) yet** — the hardware path requires a collaborator with an ultrasonic bench (Bristol / UCL / Max Planck Stuttgart per the predecessor doc), and the conceptual sharpening from F-HOLO-1's UNDEFINED_NO_RESOLUTION outcome is already captured.  F-HOLO-2 should wait for an external collaborator or for the cipher v13 to add a focal-depth / aperture-coupling axis.
4. **Sister-project cross-link**: Add finding 78 to the next GPG end-of-session landings doc — it is the acoustic sibling to the GPG OAM directed-beam fringe sketch [[ref:project_oam_cylindrical_directed_beam_fringe]] and the same "free-field reconstruction is outside the cipher's native vocabulary" boundary applies symmetrically.

---

## Sources / citations

External (peer-reviewed, slugged per [[ref:feedback_findings_documentation_protocol]]):

- `[[bib:melde_2016_holograms_for_acoustics]]` — Melde, K., Mark, A. G., Qiu, T. & Fischer, P. (2016). "Holograms for acoustics." *Nature* 537:518-522. doi:10.1038/nature19755.  **Paywalled** via idp.nature.com 303 redirect; abstract-level metadata only via Google Scholar.
- `[[bib:brown_2020_stackable_acoustic_holograms]]` — Brown, M. D., Cox, B. T. & Treeby, B. E. (2020). "Stackable acoustic holograms." *Applied Physics Letters* 116:261901. doi:10.1063/5.0009829.  UCL PDF link 403'd; abstract via web search ("two holograms each designed to generate a distinct distribution of acoustic foci").
- `[[bib:brown_2023_binary_volume_holograms]]` — Brown, M. D., Cox, B. T. & Treeby, B. E. (2023). "Binary Volume Acoustic Holograms." *Phys. Rev. Applied* 19:044032. arXiv:2209.00060.  Abstract describes 8 distinct diffraction patterns dependent on direction; pattern names not in open abstract.
- `[[bib:melde_2023_compact_holographic_sound_fields]]` — Melde, K., Choi, H., Wu, Z., Palagi, S., Qiu, T. & Fischer, P. (2023). "Compact holographic sound fields enable rapid one-step assembly of matter in 3D." *Science Advances* 9:eadf6182.  PMC9908023.  **Open access** — supplied octahedron, icosahedron, spherical volume, helix, figure-eight target names; no per-target RMSE.
- `[[bib:zhang_2025_reconfigurable_dynamic_holography]]` — Zhang, M., Jin, B., Hua, Y. et al. (2025). "Reconfigurable dynamic acoustic holography with acoustically transparent and programmable metamaterial." *Nature Communications* 16:9126.  **Paywalled** via idp.nature.com 303 redirect.
- `[[bib:lopez-marin-2025-npj-acoustics]]` — Lopez-Marin et al. (2025). "Evaluating the accuracy of acoustic holograms for precise spatial targeting within the brain." *npj Acoustics*.  PMC12540184.  **Open access**.  Source of the n=13 quantitative-RMSE rows in the catalog (single-focus 5/12/20 mm diameter; bifocal 7/15/68 mm separation; bifocal at 15/34/74 mm depth; high-freq 3 mm bifocal; human-skull 12/20/37 mm bifocal).  This is the load-bearing fidelity-metric source.
- `[[bib:marzo_2015_holographic_acoustic_elements]]` — Marzo, A. et al. (2015). "Holographic acoustic elements for manipulation of levitated objects." *Nature Communications* 6:8661.  Cited for the twin-trap / vortex-trap / bottle-trap primitive set (canonical low-N target archetypes).

Internal cross-references:

- `[[ref:holographics_layered_cymatics_2026-05-18]]` — pre-registration source, Section 9, F-HOLO-1.
- `[[ref:cymatics_survey_2026-05-18]]` — companion survey (Chladni / Faraday / walkers / levitation).
- `[[ref:project_cipher_v12_perspective_91]]` — CN≤6 → 2D-read, CN≥7 → 3D-read perspective rule.
- `[[ref:project_cipher_v13_gap_inventory]]` — recipient of F-HOLO-1 boundary marker (tracking only).
- `[[ref:project_cipher_v13_m025_first_positive]]` — M025-style PASS-CHANGE-UP scoring template.
- `[[ref:project_tlt_near_field_axiom]]` — f|t near-field axiom; consistent with free-field substrate being outside cipher domain.
- `[[ref:project_gwc_nature_information_paradigm]]` — paradigm framing.
- `[[ref:feedback_findings_documentation_protocol]]` — bibliography/sources/citation-map discipline.
- `[[ref:feedback_analysis_documentation_protocol]]` — reproducibility / two-context structure.
- `[[ref:feedback_intellectual_honesty_first]]` — narrative honesty; let the data argue.
- `[[ref:feedback_cipher_no_corrections]]` — do not retune cipher post-hoc.
- `[[ref:feedback_dont_dismiss_stigma_tagged_ideas]]` — engage physics under cymatic-adjacent framings.
- Finding 51 — cipher v12.5 sphericity-split derivation.
- Finding 75 — cipher v12.5 full-cohort 88.6% 3D validation; companion native-domain reference.
- Finding 76 — F-CYM-1 60% HONEST_NEGATIVE on 2D Chladni n-gon plates; companion 2D-substrate boundary probe.

---

**Net.**  F-HOLO-1 closes HONEST_NEGATIVE / UNDEFINED_NO_RESOLUTION.  The cipher v12.5 perspective rule does not extend to the published free-field acoustic-hologram substrate as a fidelity-rank predictor.  The failure mode is *zero within-bucket resolution*: every quantitative-RMSE target lands in `CN≤6`, the cipher predicts uniform {2,3}, and observed RMSE varies by 40× along axes (focal depth, transducer frequency, skull aberration correction) entirely outside the cipher's representational vocabulary.  This is a clean boundary marker — the third in a structured progression (finding 75 native VALIDATED 88.6%, finding 76 2D-plates HONEST_NEGATIVE 60%, finding 78 free-field HONEST_NEGATIVE undefined-ρ) that tightens what the cipher does and does not encode without retracting any native-domain claim.  Catalog disclosure (4/5 load-bearing papers paywalled, n=13 quantitative from one PMC-open adjacent paper) is the single biggest caveat and is reported prominently rather than papered over.
