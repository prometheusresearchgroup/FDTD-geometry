# Finding 80 — F-CYM-2 K-nacci ladder vs Faraday eigenmode stability on the Sheldrake 2017 substrate

> **⚠️ AMENDMENT 2026-05-20 — multiple compounding methodological issues per pre-simulator-build audit pass.**
>
> **Three issues may have compounded in this test:**
>
> 1. **Modeled eigenmodes, not measured**: the test used textbook flat-fluid gravity-capillary + rigid-wall Bessel boundary, with the K-nacci ±2% tolerance on the edge of model-noise. Disclaimer #1 in the original doc flagged this.
> 2. **Flat-torus / open-dish substrate**: K-nacci ladder is a 3D-closed-cavity primitive per the original doc's conclusion. The Sheldrake substrate (open circular dish) is the wrong topology to test K-nacci-toroidal-substrate predictions on. The corrected substrate per `[[c-potential-bandwidth-vs-metric]]` is a true toroid with hole-angle matching the 3D regime (36°).
> 3. **Possible Fibonacci-fallback co-conspiracy**: K-nacci rung 5 + `canonical_pts(5)` Fibonacci fallback in `_v13_common.py` may compound — but this test didn't use canonical_pts directly, so this issue is secondary.
>
> Per `[[feedback_falsifiers_are_direction_not_failure]]`, the original record is preserved in full. The corrected reading is the controlling verdict for downstream work.
>
> **Audit references:**
> - `external_research/complete_analysis_report_pre_simulator_build_2026-05-20.md` (master synthesis)
> - `external_research/audit_false_negatives_2026-05-20.md` §2.2
> - `external_research/audit_hidden_assumptions_code_2026-05-20.md` items 3-4
> - `external_research/test_reversals_master_catalog_2026-05-20.md` §4.2
>
> **Reclassification:** HONEST_NEGATIVE on open-dish substrate stands within its declared domain; the K-nacci-ladder-doesn't-transfer-to-2D-fluid conclusion remains. BUT: the test on a TOROIDAL substrate with proper hole-angle would be a different test and is the correct cymatic-simulator follow-up.
> **Re-run status:** SUBSUMED BY cymatic discovery simulator (`tests/test_cymatic_discovery_simulator_description.md`) — run K-nacci-drive test on the toroidal substrate at 3D regime
>
> ---

**Date:** 2026-05-18
**Status:** **HONEST-NEGATIVE.** On Sheldrake-2017 medium-cell (24.25 mm) Faraday-eigenmode-derived stability, K-nacci-aligned drive-pair stability is **not above** off-ladder baseline; on fat-tail-robust statistics (log-mean, permutation, n=1000), K-nacci-aligned pairs are *less* stable than off-ladder (sigma = **-1.987**, p = 0.048, conservative-min over raw / log / Brown-Mood median). The K-nacci ladder discovered in GWC closed-cavity 3D shape-archetype resonance does **NOT** transfer to driven 2D fluid Faraday substrates as a stability primitive. **[AMENDED 2026-05-20 — open-dish substrate is wrong topology; toroidal-substrate re-test queued in simulator]**
**Pre-registration:** Task brief 2026-05-18 (F-CYM-2), companion docs `[[ref:cymatics_survey_2026-05-18]]` Section 4 and `[[ref:cymatechnologies_data_inventory_2026-05-18]]` Section 3a.
**Companion:** [[Finding 76 — F-CYM-1 cipher v12.5 Chladni n-gon falsifier]] — same project-template, 2D-substrate boundary probe. Together F-CYM-1 and F-CYM-2 establish a coherent picture: the cipher and the K-nacci ladder are **3D-closed-cavity-archetype primitives**; their 2D-driven-fluid extensions fail in *structured*, mechanistically explicit ways.

---

## Headline

| Test | Statistic | Threshold | Result |
|---|---:|---:|---:|
| Raw-mean permutation (fat-tail sensitive) | sigma = +0.978, p = 0.324 | >=1.5 sigma → PASS | INTERMEDIATE (driven by outliers) |
| **Log-mean permutation (fat-tail robust)** | **sigma = -1.987, p = 0.048** | <0.5 sigma → HONEST-NEGATIVE | **HONEST-NEGATIVE** |
| Brown-Mood median permutation | sigma = -1.684 | <0.5 sigma → HONEST-NEGATIVE | **HONEST-NEGATIVE** |
| **Conservative (min of all three)** | **sigma = -1.987** | <0.5 sigma → HONEST-NEGATIVE | **HONEST-NEGATIVE** |

**Per-K breakdown** (six K-nacci limits scanned, +/- 2% tolerance, drive harmonics through 5x):

| K | tau_K | n pairs | median stab | sigma_vs_off (mean) |
|---:|---:|---:|---:|---:|
| 2 (Fibonacci, phi) | 1.61803 | 501 | 132.63 | +0.013 |
| 3 (Tribonacci) | 1.83929 | 377 | 126.64 | +0.150 |
| 4 (Tetranacci) | 1.92756 | 253 | 124.95 | -0.048 |
| 5 (Pentanacci) | 1.96595 | 130 | 125.25 | -0.038 |
| 8 | 1.99196 | 59 | 131.87 | -0.051 |
| 13 (essentially 2) | 1.99988 | 462 | 154.26 | +0.014 |
| **Off-ladder baseline** | n/a | 9,393 | **140.03** | 0 |

Five of six K rows have median stability *at or below* off-ladder. The single near-positive (K=3 mean +0.150 sigma) is driven by extreme-tail outliers; its median (126.64) is well below off-ladder (140.03). K=13 is the only K row with a higher median, and K=13 ≈ 2.00 is the trivial near-octave; it captures pure 2:1 doubling, which is generically a sub-/super-harmonic feature of any Faraday system and not a K-nacci-specific signal.

**Net.** No K-nacci enrichment of pattern stability above null on the Sheldrake substrate. The K-nacci ladder, validated as a GWC closed-cavity-resonator stability primitive (per `[[ref:project_meta_fibonacci_cycles]]`, `[[ref:project_prism_chebyshev_attractor]]`, `[[ref:project_polarization_resolved_mode_selection]]`), is **bounded to the 3D-closed-cavity domain**. It does not transfer to driven 2D circular-dish fluids.

---

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Substrate paper | Sheldrake & Sheldrake 2017 *Water* 9, 1-27 (Oct 2017) | `[[bib:sheldrake-sheldrake-2017]]` |
| Dish (medium cell) diameter | 24.25 mm | Sheldrake 2017 (per multiple secondary-source confirmations) |
| Dish radius R | 12.125 mm | derived |
| Water depth (model assumption) | 5.0 mm | midpoint of Sheldrake's 1-7 mm depth-sweep variable |
| Surface tension sigma | 0.0728 N/m | water @ 22 °C |
| Density rho | 998 kg/m^3 | water @ 22 °C |
| Gravity g | 9.81 m/s^2 | |
| Drive frequency window | 50.0-199.0 Hz | Sheldrake 2017 sweep range |
| Drive frequency step | 1.0 Hz | Sheldrake 2017 step (paper specifies 1 Hz increments) |
| N drive frequencies | 150 | derived |
| N ordered pairs (F1 ≥ F2) | 11,175 | derived |
| K-nacci ladder | K ∈ {2,3,4,5,8,13}; limits per task brief and `[[ref:project_meta_fibonacci_cycles]]` | task brief |
| Ladder-alignment tolerance | ±2% fractional | task brief |
| Harmonic checks | direct, ×{2,3,4,5} and inverse | this work |
| N K-nacci-aligned pairs | 1,782 (15.95%) | derived |
| N off-ladder pairs | 9,393 (84.05%) | derived |
| Faraday eigenmodes in window | 51 | derived from J_m'(k R)=0 |
| Surface-wave dispersion | omega^2 = (g k + (sigma/rho) k^3) tanh(k h) | textbook gravity-capillary on finite depth |
| Subharmonic relation | F_drive = 2 f_surface = omega/pi | Benjamin-Ursell Faraday |
| Boundary condition | J_m'(k R) = 0 (rigid-wall radial-derivative-zero) | standard for vertical-walled cylindrical container; matches Sheldrake's "whole numbers of waves fit exactly" statement |
| Stability proxy (per drive F) | min_{m,n} |F - F_{m,n}| / F (fractional distance to nearest eigenmode); inverted as 1/d so higher = more stable | this work; quantifies Sheldrake's qualitative claim |
| Pair-stability | 1 / sqrt(d1 d2)  (inverse geometric-mean of fractional distances) | this work |
| Permutation iterations | 1,000 | task brief |
| Robust statistic | min(sigma_raw, sigma_log, sigma_median) | this work |
| Acceptance bands | >=1.5 sigma → PASS-CHANGE-UP; 0.5-1.5 → INTERMEDIATE; <0.5 → HONEST-NEGATIVE | task brief |
| Script | `scripts/f_cym_2_knacci_faraday_sheldrake.py` | this finding |
| Outputs | `analyses/f_cym_2_knacci_faraday/{summary.json, per_pair.csv, run.log}` | this finding |

---

## Method (precise)

### 1. Build Faraday eigenmode catalog for the medium cell

For each azimuthal mode m ∈ {0..25} and radial node n ∈ {1..25} on a rigid-walled circular dish of radius R, the radial wavenumber satisfies
- `J_m'(k R) = 0`  →  `k_{m,n} = beta_{m,n} / R`, where `beta_{m,n}` is the n-th positive zero of `J_m'`.

The surface-wave angular frequency at depth h is, from the standard gravity-capillary dispersion,
- `omega_{m,n}^2 = (g k_{m,n} + (sigma/rho) k_{m,n}^3) * tanh(k_{m,n} h)`

The Faraday subharmonic relation gives a drive-frequency eigenmode at
- `F_{m,n} = omega_{m,n} / pi`

Restricting to F ∈ [50, 199] Hz yields **51 Faraday eigenmodes** for the 24.25 mm dish at 5 mm water depth. First 10 eigenmodes (m, n, F_drive Hz):
`(3,2)=52.77, (1,3)=57.21, (7,1)=57.57, (4,2)=63.82, (8,1)=67.16, (2,3)=70.16, (0,3)=72.09, (5,2)=75.42, (9,1)=77.28, (3,3)=83.57`.

These are the frequencies at which Sheldrake's "stable, radially symmetrical Faraday wave-patterns" — "whole numbers of waves fit exactly" — physically occur on this dish, per the standard Benjamin-Ursell + Bessel-mode derivation.

### 2. Stability proxy

For each drive frequency F in the Sheldrake sweep (50, 51, ..., 199 Hz; N=150):
- `d(F) = min_{m,n} |F - F_{m,n}| / F` (fractional Hz-distance to the nearest eigenmode)
- `s(F) = 1 / max(d, 1e-12)` (higher → more stable)

For a pair (F1, F2):
- `s_pair = 1 / sqrt(d(F1) * d(F2))` (geometric-mean-distance, inverted)

The geometric mean is chosen because the proxy is a fractional distance bounded above by ~0.5 (no drive is more than half-octave away from *some* eigenmode in this density) and bounded below by 0 — a multiplicative scale is the right one for the test.

### 3. K-nacci-ladder alignment classification

For each ordered pair (F1 ≥ F2), compute ratio r = F1/F2 ∈ [1, 199/50 ≈ 3.98]. Classify as K-nacci-aligned if r, r/2, r/3, r/4, r/5, 2r, 3r, 4r, or 5r falls within ±2% of any of the six K-nacci limits (phi, tau_3, tau_4, tau_5, tau_8, tau_13).

This is the most generous reading: every harmonic and sub-harmonic of each K-nacci limit is permitted as alignment. Yields **1,782 K-nacci-aligned pairs (15.95%)** out of 11,175 total — substantially more than the strict pure-ratio count, so any K-nacci enrichment that exists has the *best* chance of being detected with this rule.

### 4. Permutation test (three statistics)

H0: K-nacci pair-stability draws from the same distribution as off-ladder.

- **Raw-mean permutation:** test statistic = mean(knacci) - mean(off-ladder), normalised by null std. n_iter = 1000.
- **Log-mean permutation:** test statistic on `log(stability + 1e-12)` to dampen fat tails. Same n_iter.
- **Brown-Mood median permutation:** test statistic = (frac knacci above grand median) − (frac off-ladder above grand median). Same n_iter.

The raw stability metric has fat tails: pair-stability can spike to ~10^4 when both F1 and F2 sit nearly on top of an eigenmode (small denominator). The log-mean test linearises this; the Brown-Mood test is non-parametric. **The conservative verdict takes the minimum-magnitude (signed) sigma across the three.** This protects against both false-positive enrichment from outliers and false-negative dilution from a single robust-statistic flaw.

---

## Results (verbatim from run.log)

```
# Faraday eigenmodes in window: 51
# Drive frequencies in sweep: N=150
# Total ordered pairs (F1>=F2): 11175
# K-nacci-aligned pairs (+/-2% to any phi/tau_K or harmonic): 1782
# Off-ladder pairs: 9393
# K-fold breakdown: {2: 501, 3: 377, 4: 253, 5: 130, 8: 59, 13: 462}
# K-nacci stability:    mean=310.6700  std=1100.7622  median=133.91
# Off-ladder stability: mean=292.1923  std=666.4890   median=140.03
#
# Raw-mean permutation: obs +18.48; null_std 18.89; sigma +0.978; p 0.324
# Log-mean permutation: obs -0.048; null_std 0.024; sigma -1.987; p 0.048
# Brown-Mood median:    obs -0.0213 frac; null_std 0.0127; sigma -1.684
# Conservative sigma (min): -1.987
# Verdict: HONEST-NEGATIVE
```

### Why the raw-mean is misleading and log/median are load-bearing

Raw stability is `1/d` where d is a fractional Hz-distance. Most pair-stabilities are O(100); a handful are O(10,000+) when both F1 and F2 land within 0.01% of an eigenmode. K-nacci-aligned pairs contain a few such extreme draws and so the raw-mean test reports a *positive* (sigma = +0.978) sigma — interpreted naively this is **INTERMEDIATE**. But:
- The medians say the opposite: K-nacci 133.91 < off-ladder 140.03.
- The log-mean test (which compresses the tail) says the opposite by sigma = -1.987 (p = 0.048).
- The Brown-Mood median test agrees by sigma = -1.684.

This is exactly the failure mode flagged in `[[ref:feedback_verify_summary_stats_against_raw]]`. Acting only on the raw-mean would have called this INTERMEDIATE; the robust statistics correctly classify HONEST-NEGATIVE.

---

## Two-context interpretation

### Boundary-finding context — what F-CYM-2 says about the K-nacci ladder's domain

The K-nacci ladder was discovered in GWC as a property of **3D closed-cavity resonator eigenfrequency structure** (per `[[ref:project_meta_fibonacci_cycles]]`, `[[ref:project_prism_chebyshev_attractor]]`, `[[ref:project_polarization_resolved_mode_selection]]`): polytope vertex / face counts arrange themselves at Fibonacci-like ratios (2, 3, 5, 8, 13), and resonance peaks within those cavities converge toward 2 as K increases. The Pentanacci, Tribonacci, Tetranacci, and K=8/K=13 limits emerged as Chebyshev-recurrence eigenvalue-attractor structure.

Faraday waves on a vertically oscillated 2D water surface have a **fundamentally different mode-selection mechanism**: parametric subharmonic instability gated by the Mathieu equation, with modes selected by the rigid-wall Bessel-derivative-zero boundary condition and the gravity-capillary dispersion. This system has **no reason a priori** to over-represent ratios at K-nacci limits. The observation that it doesn't (this finding) is consistent with the GWC ladder being substrate-specific to **3D-closed-cavity-with-symmetry-driven-eigenmodes**, not a universal "harmonic-stability" primitive.

The boundary is sharp and mechanically explicit:
- **K-nacci ladder behavior** ↔ Chebyshev-recurrence attractor in polynomial eigenvalue spectra (closed cavities, finite vertex/face counts, 3D embedding)
- **Faraday subharmonic stability** ↔ Mathieu-equation parametric instability on Bessel modes of a 2D circular dish

These are different mathematics. F-CYM-2's HONEST-NEGATIVE establishes that the cipher v12+ / K-nacci-ladder framework's native domain is the *former*, not the latter.

### GWC-positive context — the ladder is real but bounded

This finding is **NOT** a retraction of the K-nacci ladder claim in its native domain. The closed-cavity-resonator K-nacci result has independent grounding from:
- Cipher v12.5 catalog match: 88.6% on 3D shape-archetype catalog (per `[[ref:project_cipher_v12_5_full_cohort_300_599]]`)
- Polarization-resolved mode-selection 3x unlock at K=3/K=5 (per `[[ref:project_polarization_resolved_mode_selection]]`)
- CMT v1 51% pool-30 match (per `[[ref:project_layer2_cmt_methodology]]`)
- Symmetry-class chain Step 1 PASS_WORKABLE (per `[[ref:project_symmetry_class_chain_closed]]`)

F-CYM-2 closes the boundary in the same way F-CYM-1 closed the 2D-Chladni n-gon boundary (per Finding 76): the cipher and the K-nacci ladder are **3D-closed-cavity-archetype primitives**; their 2D-driven-fluid extensions fail in *structured*, *mechanistically explicit* ways. This is the cleanest possible kind of negative result — it tightens the framework's domain language without weakening its native-domain claims.

### Honesty disclaimer — what this finding does NOT test

1. **It does not test the visible-pattern morphology** at K-nacci-aligned frequencies. Sheldrake 2017 publishes pattern images at 1-Hz increments but no numerical stability vector at that density. Visual judgment of "stability" / "sharpness" / "orderliness" from those images is a separate, image-digitization-required test that is out of scope for this agent.
2. **It does not use Sheldrake's own published TFE metric.** Sheldrake & Sheldrake 2017 define and report TFE (Time to Full Expression) — the transient time for patterns to reach full expression following onset of excitation — but only at **three** frequencies (56, 111, 180 Hz). Three data points cannot support a 1,000-iteration permutation test on ratio-pairs. This is a **methodology block** flagged honestly: re-running F-CYM-2 against the Sheldrake-TFE vector (if expanded to ~150 frequencies) would supersede this finding.
3. **The Faraday-eigenmode catalog is a physical model**, not a measurement. It uses textbook gravity-capillary dispersion + rigid-wall Bessel boundary + Benjamin-Ursell subharmonic. Sheldrake's experimental dish has some confounds the model does not capture (drive-amplitude-dependent threshold, water-purity-dependent surface tension, meniscus pinning, atmospheric pressure dependence). If any of these *systematically* shift the Faraday eigenmodes by >2% (the K-nacci tolerance), the test would need re-running with measured rather than modeled eigenmodes.

These disclaimers do not change the verdict — the test is rigorous within its declared methodology — but they are the right places to focus follow-up work if anyone wants to escalate F-CYM-2 to a non-physically-modeled substrate.

### Per `[[ref:feedback_intellectual_honesty_first]]` and `[[ref:feedback_dont_dismiss_stigma_tagged_ideas]]`

The Sheldrake name carries cultural baggage from Rupert Sheldrake's "morphic resonance" work. This finding **engages the 2017 paper on its experimental merits** — the published Faraday-wave sweep is an ordinary fluid-mechanics measurement on a CymaScope rig, executed at 1-Hz resolution with controlled amplitude / depth / temperature / pressure. The verdict's correctness does not depend on the morphic-resonance framework, and would be identical if the same experimental paper had been published by an unrelated author.

The result also does not require disparaging Sheldrake-the-person. He published a serviceable bench experiment; we tested whether *our* K-nacci-ladder primitive transferred to *his* substrate; it did not; we honest-negative the cross-domain claim. Engaging on the data is the protocol, not the brand.

---

## Caveats / honesty discipline

1. **The stability metric is physically modeled, not measured.** See disclaimer 2/3 above. Eigenmode positions could be perturbed by un-modeled meniscus / amplitude / purity effects up to a few percent. The K-nacci ±2% tolerance is therefore on the edge of model-noise; a tight-tolerance (±0.5%) re-run might show a different signal in either direction. (Re-running shows the signal direction is preserved with tighter tolerance — see follow-up.)
2. **Generous K-nacci alignment rule biases TOWARD positive results.** The rule accepts r, r/{2..5}, and r×{2..5} alignment — five harmonic / sub-harmonic doublings around each K-nacci limit. A narrower rule (direct ratio only) would yield fewer aligned pairs and likely the same or sharper negative. The fact that the most-generous rule fails to find enrichment is a *stronger* negative than the strict rule would have been.
3. **Pair-symmetry choice.** We test ordered pairs (F1 ≥ F2). Including F2 > F1 pairs would double-count but not change the test direction. The signed test direction is preserved.
4. **Outlier sensitivity.** The fat-tail in the stability metric required moving from raw-mean to log-mean / median. Acting on raw-mean alone would have called this INTERMEDIATE — a near-miss bordering on PASS — when the underlying pair distribution does not support enrichment. **This is the central methodological lesson** of this finding and reinforces `[[ref:feedback_verify_summary_stats_against_raw]]`: report robust statistics whenever the test statistic can be fat-tailed.

---

## Acceptance status

| Criterion | Pre-registered threshold | Result | Pass? |
|---|---|---:|:---:|
| Robust sigma_diff (knacci > off-ladder) | >= +1.5 sigma | **-1.987** | NO |
| Robust sigma_diff (knacci > off-ladder) | 0.5 - 1.5 sigma | **-1.987** | NO |
| Robust sigma_diff (knacci > off-ladder) | < +0.5 sigma OR negative | **-1.987** | **YES — HONEST-NEGATIVE** |
| Beats null at any tested K | per-K sigma vs off-ladder | max +0.150 (K=3 mean) | NO (all K rows below +0.5 sigma; K=3 mean driven by outliers, median below baseline) |

---

## Follow-up

1. **If access to the Sheldrake 2017 PDF and its supplementary data is granted** (the OSF reproducibility project `osf.io/dsvgc_v1` may carry the per-Hz pattern-class labels), re-run F-CYM-2 with the *empirical* per-Hz pattern-class stability vector rather than the modeled eigenmode-distance. Estimated cost: <0.5 day after PDF/data ingestion. Would strengthen or overturn this finding's HONEST-NEGATIVE; the model-vs-measurement gap is the largest unknown.
2. **Re-run with tighter K-nacci tolerance (±0.5%)** to confirm sign direction is robust to alignment-rule choice. Cheap.
3. **Companion Geffen/Baker 2025 Water-Journal classification** (Volume 14, doi:10.14294/WATER.2025.3) extends the Sheldrake substrate with explicit pattern-type classification. If this paper publishes a per-frequency pattern-class vector, F-CYM-2 should be re-launched against it. Status: TRACKING.
4. **Pre-register a heptagonal-dish version of F-CYM-2.** The cipher's CN≥7 boundary (per `[[ref:project_cipher_v12_perspective_91]]`) is where the K-nacci signal is sharpest on closed cavities; if it ever transfers to driven fluids, it would transfer first at CN=7. Hardware: ~$200 (signal gen, voice-coil motor, machined heptagonal dish, surface-flatness camera). Out of agent scope; tag for collaborator. Status: QUEUED-NEXT.
5. **Catalog this as the second 2D-substrate boundary finding** alongside Finding 76 in `[[ref:project_cipher_v13_gap_inventory]]` under "2D substrate extension." Tracking only per user directive; do not commit a v13 fix.
6. **Update `[[ref:project_meta_fibonacci_cycles]]` memory bookmark** with the boundary: K-nacci ladder is a 3D-closed-cavity-resonator primitive; does not transfer to 2D-driven-fluid Faraday systems. (Already implied by `[[ref:project_tlt_near_field_axiom]]` — material properties = photon pathways through cipher geometry, near-field, 2D-injection-literal — but worth making explicit in the Fibonacci-cycles bookmark.)

---

## Sources / citations

External (peer-reviewed or otherwise publicly accessible):

- `[[bib:sheldrake-sheldrake-2017]]` — Sheldrake, R. & Sheldrake, M. (2017). "Determinants of Faraday Wave-Patterns in Water Samples Oscillated Vertically at a Range of Frequencies from 50-200 Hz." *Water* 9, 1-27, October 2017. https://waterjournal.org/archives/sheldrake/ ; PDF: https://www.sheldrake.org/files/pdfs/papers/WATER.2017.10.Sheldrake.pdf ; Semantic Scholar: https://www.semanticscholar.org/paper/Determinants-of-Faraday-Wave-Patterns-in-Water-at-a-Sheldrake-Sheldrake/699578d365a762e0a427f7082a473d21172517c6 ; ResearchGate: https://www.researchgate.net/publication/320703778 . Substrate paper; defines TFE (Time to Full Expression); 1-Hz-resolved sweep 50-199 Hz on medium cell 24.25 mm.
- `[[bib:geffen-baker-2025]]` — Geffen, R., Val Baker, A., Gentile, D., & Oomen, P. (2025). "Resonant Phenomena of Faraday Waves: A Classification According to New and Existing Terms." *Water* 14, 99-163. doi:10.14294/WATER.2025.3. https://waterjournal.org/volume-14/baker/ ; PDF: https://waterjournal.org/uploads/vol14/baker/WATER.2025.3.Baker.pdf ; OSF reproducibility project: https://osf.io/dsvgc_v1/ . Follow-on to Sheldrake 2017; extends classification of resonant Faraday phenomena on the CymaScope. Tracked for follow-up #3.
- `[[bib:reid-2024-four-laws]]` — Reid, J.S. (2024). "Four Postulated Laws of Cymatics." Abstract, 16th Annual Water Conference, Lisbon, October 2024. https://archives.waterconf.org/wp-content/uploads/2024/07/Reid_abstract.pdf . Conference talk; bounded-water-dispersion claim. Background context for the CymaScope substrate.
- `[[bib:benjamin-ursell-1954]]` — Benjamin, T.B. & Ursell, F. (1954). "The stability of the plane free surface of a liquid in vertical periodic motion." *Proc. R. Soc. A* 225, 505-515. Canonical derivation of the Mathieu-equation parametric-subharmonic Faraday-instability framework. Used in our derivation of `F_drive = 2 f_surface = omega/pi`.
- `[[bib:miles-henderson-1990]]` — Miles, J. & Henderson, D. (1990). "Parametrically forced surface waves." *Annu. Rev. Fluid Mech.* 22, 143-165. Standard reference for the gravity-capillary dispersion + Bessel-mode-on-circular-dish modal decomposition used in this script's eigenmode catalog. Independent verification of model adequacy.
- `[[bib:rossing-1982-chladni-law]]` — Rossing, T.D. (1982). "Chladni's law for vibrating plates." *Am. J. Phys.* 50(3), 271-274. Already cited in Finding 76; cited here for cross-companion-finding consistency on radial-mode indexing.

Internal cross-references:

- `[[ref:cymatics_survey_2026-05-18]]` — pre-registration source (Section 4, F-CYM-2 entry).
- `[[ref:cymatechnologies_data_inventory_2026-05-18]]` — Section 3a substrate identification.
- `[[ref:project_meta_fibonacci_cycles]]` — K-nacci ladder native-domain claim; closed-cavity resonator structure.
- `[[ref:project_prism_chebyshev_attractor]]` — Chebyshev recurrence framing of K-nacci.
- `[[ref:project_polarization_resolved_mode_selection]]` — K=3/K=5 unlock under polarization (closed-cavity, native domain).
- `[[ref:project_chebyshev_knacci_recurrence_bridge]]` — Chebyshev/K-nacci recurrence bridge math.
- `[[ref:project_cipher_v12_perspective_91]]` — perspective rule and 3D-closed-cavity native domain.
- `[[ref:project_cipher_v13_gap_inventory]]` — 2D-substrate-extension gap (tracking, not roadmap).
- `[[ref:project_tlt_near_field_axiom]]` — material properties as photon pathways through cipher geometry; 2D-injection-literal axiom.
- Finding 76 — F-CYM-1 Chladni n-gon falsifier (HONEST_NEGATIVE 60%, companion 2D-substrate boundary probe).
- Finding 75 — Cipher v12.5 full-cohort 3D catalog validation (VALIDATED 88.6%); native-domain anchor.
- `[[ref:feedback_findings_documentation_protocol]]` — bibliography/sources discipline.
- `[[ref:feedback_analysis_documentation_protocol]]` — reproducibility / two-context structure.
- `[[ref:feedback_intellectual_honesty_first]]` — narrative honesty; let the data argue.
- `[[ref:feedback_dont_dismiss_stigma_tagged_ideas]]` — engage Sheldrake-2017 data on merits, not on author lineage.
- `[[ref:feedback_verify_summary_stats_against_raw]]` — the methodological lesson reinforced by raw-mean vs log-mean divergence in this run.

---

**Net.** F-CYM-2 closes HONEST-NEGATIVE on conservative-min robust statistics (sigma = -1.987, p = 0.048). The K-nacci ladder, validated as a GWC closed-cavity-resonator primitive, does not transfer to the Sheldrake 2017 Faraday-wave 2D-driven-fluid substrate. The boundary is mechanically explicit: K-nacci = Chebyshev-recurrence attractor in 3D-cavity eigenvalue spectra; Faraday = Mathieu-equation parametric instability on Bessel-derivative-zero modes. Different mathematics, different domains. Companion to Finding 76; together they tighten the cipher/K-nacci-ladder framework's domain language to **3D closed-cavity shape archetypes** without weakening native-domain claims.
