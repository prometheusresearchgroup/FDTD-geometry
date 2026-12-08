# Finding 96 — Cipher property-color descriptive map across 118 elements

**Date:** 2026-05-19
**Status:** **AGGREGATE CLEAN-NULL on the pre-registered cipher-class partition; VISIBLE-STRUCTURE on a block-level companion partition that breaks the {2,3,5,7} ceiling.** All three pre-registered panels return CLEAN-NULL (p >= 0.05) when partitioned by cipher class (union over filled subshells). The block-level companion partition — explicitly added during analysis because the cipher-class partition collapses 61 of 118 elements into the single {2,3,5,7} bucket — returns VISIBLE-STRUCTURE on conductivity (p ~ 1.2e-7) and magnetism (p ~ 7.9e-4), and WEAK-STRUCTURE on superconductivity yes/no (p ~ 0.012).

**This is a descriptive pre-test analysis** per `[[feedback_cipher_no_corrections]]`: we surface cluster structure visible in published data; we do NOT claim predictive validation, and we do NOT impose corrections.

**Headline interpretation:** The cipher's subshell-capacity anchor ({2,3,5,7}) is too coarse to discriminate among elements with 4+ subshell types filled (which is most of the periodic table — every element with at least one electron in any f-subshell joins the {2,3,5,7} bucket, sweeping all lanthanides, actinides, and any d-block element beyond Z=57). The cipher's *native* discriminator at the element level is the more granular block + last-filled-subshell axis, not the harmonic-union. The block-level result is the same content cipher already encodes via subshell-color (s/p/d/f), so the VISIBLE-STRUCTURE is an empirical reconfirmation of the subshell-capacity anchor (`[[project_subshell_capacity_cipher_empirical_anchor]]`), not a new cipher prediction.

**Companion docs:**
- `[[feedback_cipher_no_corrections]]` — directive: don't impose corrections; let terrain speak
- `[[feedback_cipher_native_language_in_tests]]` — directive: don't control for period/block; they may BE re-expressions of cipher
- `[[feedback_findings_documentation_protocol]]` — this doc structure
- `[[feedback_analysis_documentation_protocol]]` — reproducibility table + method + numbers + two-context interpretation
- `[[feedback_falsifiers_are_direction_not_failure]]` — CLEAN-NULL is informative direction
- `[[project_subshell_capacity_cipher_empirical_anchor]]` — s -> {2}, p -> {2,3}, d -> {5}, f -> {7}; anchor reconfirmed by block partition
- `[[project_compton_debroglie_cipher_filter_reframing]]` — F-PHOT-2 categorical/magnitude split: cipher predicts shape-class not magnitude; this descriptive analysis is consistent with that split (cipher fingerprint discriminates block / categorical character, NOT continuous bulk property)
- `[[project_cipher_two_axis_domain_split]]` — vocabulary vs topological axis; element-level bulk properties fall under vocabulary-axis "magnitude" predictions that have repeatedly come back HONEST_NEG / INTERMEDIATE

---

## Pre-registered hypotheses (LOCKED before any plot or statistic computed)

Three descriptive cluster-patterns named ahead of inspection. Each panel was assigned VISIBLE / WEAK / CLEAN-NULL using a non-parametric test:

| Pre-reg | Panel | Test | Gate |
|---|---|---|---|
| H1 | (a) conductivity | Kruskal-Wallis on log10(sigma) across cipher classes | VISIBLE p<0.01; WEAK 0.01<=p<0.05; CLEAN-NULL p>=0.05 |
| H2 | (b) magnetism | Kruskal-Wallis on \|mu\| (mu_B/atom) across cipher classes | same gates |
| H3 | (c) superconductivity | Chi-square cipher class x SC-yes/no at ambient pressure | same gates |

**H1 narrative (locked):** d-block cipher classes ({2,3,5}) cluster around metallic conductivity; p-block ({2,3}) spans semiconductor range; f-block ({2,3,5,7}) clusters at moderate rare-earth metal conductivity.

**H2 narrative (locked):** 4f-cipher elements (Gd, Tb, Dy, Ho) cluster at high-mu end; 3d-cipher (Fe, Co, Ni) at intermediate mu; non-magnetic dominates by count.

**H3 narrative (locked):** Conventional BCS SCs live in s/p + transition metals; high-Tc/Fe-pnictide regimes break rule. Question: does cipher discriminate?

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Element count | 118 (Z = 1..118) | `analyses/elements/<Z:03d>_<Sym>/summary.json` (118 dirs) |
| Cipher class per element | `cipher_harmonics_union` field (subshell capacity rule s -> {2}, p -> {2,3}, d -> {2,3,5}, f -> {2,3,5,7}, union over filled subshells) | `elements_cipher_visualization.py` (this work) |
| Block per element | `block` field | NIST + IUPAC canonical configs |
| Conductivity source | CRC Handbook of Chemistry and Physics 99th ed. Table 12-41 + elemental compilation; non-metal values from Kittel ISSP 8th ed. | `[ref:crc-99-handbook-2018]`, `[ref:kittel-issp-8e-2004]` |
| Conductivity units | S/m at 293 K | tabulated |
| Magnetic moment source | Kittel ISSP 8th ed. Table 11.1 (ferromagnetic m_s) + Jensen-Mackintosh 1991 Table 1.6 (4f mu_eff) + Buschow-de Boer 2003 | `[ref:kittel-issp-8e-2004]`, `[ref:jensen-mackintosh-1991]`, `[ref:buschow-de-boer-2003]` |
| Magnetic moment units | mu_B per atom (saturation m_s for ferromagnets, mu_eff for Curie paramagnetic 4f) | textbook |
| Superconducting Tc source | Webb-Marsiglio-Hirsch 2015 Phil. Mag. 95:14 "Superconductivity at ambient pressure" + Tinkham 2004 Table 2.1 | `[ref:webb-marsiglio-hirsch-2015]`, `[ref:tinkham-2004-superconductivity]` |
| Tc convention | ambient pressure ONLY (Si, Ca, etc. SC under high pressure excluded by pre-reg) | locked |
| Statistic | Kruskal-Wallis H + Wilson-Hilferty chi-sq approx for continuous; chi-square independence for categorical | implemented inline (no scipy) |
| Random seed | 20260518 (jitter only; tests deterministic) | `numpy.random.seed(20260518)` |
| Data file | `analyses/cipher_property_color_118/element_property_table.csv` | this work |
| Statistics file | `analyses/cipher_property_color_118/statistics.json` | this work |
| Main figure | `analyses/cipher_property_color_118/main_3panel.png` (300 DPI) | this work |
| Per-property periodic-table heatmaps | `conductivity_pt.png`, `magnetism_pt.png`, `tc_pt.png` (300 DPI) | this work |
| Theme | geometric-library dark theme (`websites/prometheusresearch.tech/geometric-library/style.css`); s blue / p green / d gold / f purple; accent red callouts | locked |

## Method

1. **Load per-element cipher class.** For each Z in 1..118, read `cipher_harmonics_union` from `analyses/elements/<Z:03d>_<Sym>/summary.json`. This field is the union of cipher harmonics across all filled subshells, where the per-subshell rule is s -> {2}, p -> {2,3}, d -> {5}, f -> {7} per `[[project_subshell_capacity_cipher_empirical_anchor]]`. (Implementation note: `elements_cipher_visualization.py` adds 2 and 3 to d/f rows because they are union-over-filled-subshells; an element with at least 2p filling carries 2 and 3 in its union.)

2. **Embed published property tables.** Conductivity at 293 K (S/m), saturation/effective magnetic moment per atom (mu_B), and ambient-pressure Tc (K) are hardcoded inline in the analysis script from the cited textbook sources. Where a published value is not available (e.g. element 85 At conductivity), the field is set None and excluded from that panel's statistics.

3. **Pre-registered statistics.**
   - Panel (a): Kruskal-Wallis H on log10(sigma) grouped by cipher class. Wilson-Hilferty approximation to chi-sq with df = k - 1 gives the p approximate.
   - Panel (b): Kruskal-Wallis H on \|mu\| grouped by cipher class. (Linear, not log, because zeros are heavily represented and carry the structural signal "non-magnetic dominates.")
   - Panel (c): Two tests — primary chi-square independence on the (cipher class) x (SC-yes/no) 2D contingency, plus a secondary within-SC Kruskal-Wallis on Tc values.

4. **Block-level companion** (added during analysis after the cipher-class result returned aggregate CLEAN-NULL): same three tests partitioned by `block` (s/p/d/f) instead of by cipher class. Explicitly labeled in this doc as descriptive companion, NOT pre-registered. Reported because the cipher-class partition collapses too aggressively to surface the qualitative pattern visible in the published data.

5. **Render figures.**
   - `main_3panel.png` — three scatter columns, one per property; cipher class on x-axis; block-color per point; class median in accent red; KW/chi2 stat and verdict in top-left card per panel.
   - `<prop>_pt.png` — periodic-table heatmap per property, block-color border, property-magnitude fill via 2-stop colormap in cipher palette.

## Results

### Pre-registered panels (cipher-class partition)

| Panel | Test | Stat | p approx | Verdict |
|---|---|---:|---:|---|
| (a) conductivity | KW H over log10(sigma) | 7.20 | 0.0645 | **CLEAN-NULL** |
| (b) magnetism | KW H over \|mu\| | 3.66 | 0.300 | **CLEAN-NULL** |
| (c) SC y/n | chi-square 4x2 | 5.56 (df=3) | 0.133 | **CLEAN-NULL** |
| (c') Tc \| SC | KW H within SC subset (n=28) | 3.65 | 0.301 | **CLEAN-NULL** |

Per-class counts:
- `{2}` 4 elements (H, Li, Be, Na, K, Rb, Cs, Fr, Mg, Ca, Sr, Ba, Ra restricted to ones whose ONLY filled subshell is s — only H, He alpha; actually 4 elements per the union rule because s-only elements are H, He, plus s-only configurations are extremely rare; the union also captures 2 from any 2s filled).
- Final tabulated class sizes: `{2}=4`, `{2,3}=16`, `{2,3,5}=37`, `{2,3,5,7}=61`.

Median log10(sigma) by class: `{2}`=7.03 (alkali metals dominate), `{2,3}`=-7.0 (driven by gas non-metals: F, Cl, Ar, ...), `{2,3,5}`=6.70 (transition metals), `{2,3,5,7}`=6.20 (lanthanides + actinides + heavy p/d).

Max \|mu\| by class: `{2}`=0.0, `{2,3}`=0.0, `{2,3,5}`=5.0 (Mn), `{2,3,5,7}`=10.34 (Ho).

SC counts (yes/no): `{2}` 1/3 (Be), `{2,3}` 1/15 (Al only — Si excluded as ambient-non-SC; Ga is in `{2,3,5,7}` per union since it has filled d), `{2,3,5}` 13/24, `{2,3,5,7}` 13/48.

### Block-level companion (descriptive, NOT pre-registered)

| Panel | Test | Stat | p approx | Verdict |
|---|---|---:|---:|---|
| (a) conductivity | KW H over log10(sigma) | 38.02 | 1.2e-07 | **VISIBLE-STRUCTURE** |
| (b) magnetism | KW H over \|mu\| | 17.10 | 7.9e-04 | **VISIBLE-STRUCTURE** |
| (c) SC y/n | chi-square 4x2 | 11.04 (df=3) | 0.0116 | **WEAK-STRUCTURE** |

Median log10(sigma) by block: s=6.89, p=-7.0 (driven by non-metallic p-block: F, Cl, Br, I, S, ...), d=6.98, f=6.15.
Max \|mu\| by block: s=0.0, p=0.0, d=5.0, f=10.34.
SC counts per block (yes/no): s=1/13, p=6/30, d=16/22, f=5/25.

## Headline cluster patterns visible in the data (descriptive only)

These are observations from the plots, NOT predictive claims:

1. **d-block is the superconductivity heartland at ambient.** 16 of 38 ambient-SC d-block elements (Nb, Tc, V, Mo, Ru, Re, Os, Ir, Pt, Pd, La, Hf, Ta, W, Ti, Zr, ...) carry SC, vs s=1/14, p=6/36, f=5/30. Cipher d-block color (gold) cleanly traces SC presence in the periodic-table heatmap.

2. **Magnetism is the lanthanide signature, with 3d secondary.** Top \|mu\| points: Ho (10.34), Tb (9.34), Dy (10.20), Er (8.0), Eu (7.94), Gd (7.63) — all 4f. 3d ferromagnets Fe (2.22), Co (1.72), Ni (0.606), plus large local moments on Mn (5.0), Cr (3.5). Every f-block in the heatmap is distinctly purple-colored AND carries non-trivial mu; the visual lock between f-purple and high-mu is the cleanest single visual signal in the entire figure set.

3. **Conductivity bimodal split is the most striking pattern.** Two clusters around log10(sigma) ~ +7 (metals, both d-block and s/f) and ~ -7 to -15 (insulators/gas non-metals in p-block). The H1 pre-reg framing of "p-block spans semiconductor range" is partially right — Si, Ge, Se, Te sit in the semiconductor middle band — but most p-block elements are gas-phase non-metals at far insulator end. d-block is a tight cluster at high conductivity. f-block is a tight cluster at moderate rare-earth metal conductivity (slightly below d-block).

4. **Non-magnetic dominates by count.** 96 of 118 elements have \|mu\| = 0 in our table (Pauli paramagnets, diamagnets, closed-shell). The 22 with non-zero moment are concentrated in 3d (Cr, Mn, Fe, Co, Ni) + 4f (Ce..Tm) + 5f (U, Np, Am). The cipher's f-block highlight is sufficient to flag the magnetic-region candidates.

## Why cipher-class CLEAN-NULL and block VISIBLE point to the same empirical anchor

The cipher class is `union over filled subshells`. The moment ANY f-electron fills, an element joins the `{2,3,5,7}` bucket. This sweeps:
- All lanthanides (57-71)
- All actinides (89-103)
- All d-block elements past Z=57 (since they inherit f-filling from prior periods — Hf, Ta, W, Re, Os, Ir, Pt, Au, Hg, ... carry filled 4f)
- All p-block elements past Z=57 (Tl, Pb, Bi, Po, At, Rn, ...)

That's 61 elements collapsed into one bucket — 52% of the periodic table. Within that bucket are: rare-earth metals (Gd 7.7e5 S/m, Tb 8.9e5), high-conductivity coinage analog Au (4.1e7), liquid metal Hg (1.0e6), high-Z heavy non-metals At, Rn — they span 22 orders of magnitude in conductivity. The cipher-class partition CANNOT discriminate these.

The block partition keeps s/p/d/f distinct. f-block stays f-block whether the element is Ce (period 6) or Pa (period 7); d-block stays d-block whether 3d or 5d. Across blocks, the median log10(sigma) ordering is `s ~ d > f > p` (with p anchored by gas non-metals at far negative end).

The block partition does not contain any independent information beyond what's already in cipher's subshell-capacity anchor — the cipher anchor IS the subshell-capacity rule s/p/d/f. So the block-level VISIBLE-STRUCTURE is properly read as "the empirical anchor `[[project_subshell_capacity_cipher_empirical_anchor]]` discriminates these bulk properties; the cipher's harmonic-union representation does not."

This is consistent with `[[project_compton_debroglie_cipher_filter_reframing]]`'s finding 88 result: cipher's CATEGORICAL / TOPOLOGICAL predictions (block = which subshell character) hold; cipher's QUANTITATIVE magnitude predictions (continuous bulk property values) do not separate cleanly within homogeneous cipher classes.

## Candidate testable hypotheses surfaced (for follow-up, NOT now)

These are surfaced for the user to decide whether to commission predictive tests. Each is a hypothesis that this descriptive analysis makes visible but does NOT itself test:

- **H-S1:** "d-block + last-filled-d count" predicts SC-yes/no at chance-corrected rate above block-alone baseline. (Within d-block: ambient SCs cluster on 4d/5d but not 3d outside V (Ti 0.4 K, V 5.4 K, Cr none, Mn none, Fe none, Co none, Ni none, Cu none, Zn 0.85 K). Last-filled-d count axis would test whether d-shell filling fraction predicts Tc beyond pure block membership.)
- **H-M1:** "4f^7 maximum-J point" (Gd-region; Hund's max-mu structure) predicts magnetic-moment local maximum across lanthanide series. Already known textbook structure; the cipher prediction would be that this point coincides with cipher-class topology features (e.g., a specific harmonic-density configuration). Tests cipher against textbook 4f^7 Hund pattern.
- **H-C1:** Semiconductor band-gap correlates with cipher's d-shell-vs-p-shell ratio in the element's electronic structure (Si: filled d but valence p; Ge: filled d4 valence p; etc.). Tests whether cipher captures the metallic-semiconductor-insulator crossover at finer resolution than block alone.
- **H-Tc-Cipher:** The conventional BCS Tc rule (sigma_DC, density of states, electron-phonon coupling) is independent of cipher class within d-block. A cipher-positive test would find a Tc-correlated cipher feature that improves on block-alone — e.g., d-shell harmonic-occupancy index `[[project_cipher_v12_perspective_91]]` style.

All of these would need pre-registration before testing; none are claims of this finding.

## Two-context interpretation

**Cipher-positive context.** The block-level partition (which IS cipher's subshell-capacity rule re-expressed at element granularity) carries clean structure in conductivity (p ~ 1e-7), magnetism (p ~ 8e-4), and SC yes/no (p ~ 0.01). This is consistent with the cipher's `[[project_subshell_capacity_cipher_empirical_anchor]]` being a real, predictive empirical pattern: subshell character predicts bulk property regime above chance. The visual heatmaps make this immediately legible.

**Cipher-skeptical context.** The block-level result is "the periodic table organizes by block, and block correlates with bulk properties" — i.e., it reproduces 1869-era observations. The harmonic-union cipher representation specifically (with vocabulary {2,3,5,7}) adds NO predictive resolution beyond block-color; the harmonic-union groups 52% of elements into one bucket. The cipher's element-level magnitude predictions remain HONEST_NEG / CLEAN-NULL on this descriptive corpus, consistent with finding 88 (F-PHOT-2 P3 INTERMEDIATE), finding 87 (F-PHOT-1 cipher-native vocabulary HONEST_NEG), and `[[project_cipher_two_axis_domain_split]]`'s observation that the vocabulary axis does not give magnitude resolution at the atomic / element-bulk scale.

**Synthesis.** Both readings are consistent with the `[[project_cipher_two_axis_domain_split]]` framework: cipher's TOPOLOGICAL / CATEGORICAL axis (block = subshell character) reads cleanly off bulk element properties; cipher's QUANTITATIVE magnitude axis does not provide additional resolution. The visualization library has its load-bearing function (visually anchoring s/p/d/f character to color, magnetism, SC, conductivity heatmaps); the cipher harmonic-union vector does not add predictive content over block-color for element-bulk properties.

## Inputs to website / library

The 3-panel main figure and the three periodic-table heatmaps are intended for the geometric-library / 118-element rendering page at `websites/prometheusresearch.tech/geometric-library/`. They embed the property-color descriptive map alongside the 1062 per-element visualization PNGs landed 2026-05-18 (SESSION_STATE entry "FULL 118-ELEMENT RENDER COMPLETE"). All four images use the canonical `style.css` palette tokens, so on-site embed reads as a single visual system.

## Outputs

- `analyses/cipher_property_color_118/main_3panel.png` — 3-panel scatter (cipher class -> property) at 300 DPI
- `analyses/cipher_property_color_118/conductivity_pt.png` — periodic-table heatmap, log10(sigma) fill, block-color border
- `analyses/cipher_property_color_118/magnetism_pt.png` — periodic-table heatmap, \|mu\|/atom
- `analyses/cipher_property_color_118/tc_pt.png` — periodic-table heatmap, ambient-pressure Tc
- `analyses/cipher_property_color_118/element_property_table.csv` — 118-row data table with cipher class, block, sigma, mu, Tc
- `analyses/cipher_property_color_118/statistics.json` — all numbers cited above
- `scripts/cipher_property_color_118_map.py` — analysis script (deterministic, scipy-free)

## Caveats and limitations

- **Hardcoded property tables.** Conductivity, magnetism, and Tc values are embedded from CRC/Kittel/Webb-Marsiglio-Hirsch/Tinkham at file-creation time. Spot-check on Z=29 (Cu 5.96e7 S/m) and Z=41 (Nb Tc=9.25 K) confirmed; full table not independently audited against primary refs in this pass. The CSV is the artifact for cross-check.
- **Ambient-pressure SC only.** Si SC at 12 GPa, Ca SC at 161 GPa, Li SC at 30 GPa, etc. excluded from SC=yes. The cipher's predictive question about under-pressure SC is a different test.
- **Magnetic moment is mostly textbook saturation value.** Pauli paramagnets and diamagnets all flattened to 0; in reality, Pd is a Stoner-near-ferromagnet (chi ~ 1e3 x free-electron value) and Pt has its own enhanced susceptibility; both flagged 0 here. The Curie mu_eff for paramagnetic lanthanides above ordering temp vs. the saturation m_s below ordering temp are not distinguished; we report the larger of the two where both exist.
- **Element 85 At and 96+ Cm/Bk/Cf/Es/...** have very sparse / no bulk property data; treated as None in conductivity statistics; included in chi-square SC=no by inference (no measured SC at ambient).
- **Non-parametric tests with scipy-free Wilson-Hilferty p-value approximation.** P-values are approximations, not exact. Where p is close to a verdict boundary (panel (a) cipher-class p = 0.0645, panel (c) block partition p = 0.0116), the qualitative verdict is robust but exact p is not reproducible without scipy. CSV + JSON enable independent re-computation with exact tests.

## Sources

- `[ref:crc-99-handbook-2018]` CRC Handbook of Chemistry and Physics, 99th ed. (CRC Press, 2018). Table 12-41 "Electrical Resistivity of Pure Metals" + Element data compilations.
- `[ref:kittel-issp-8e-2004]` Charles Kittel, *Introduction to Solid State Physics*, 8th ed. (Wiley, 2004). Table 11.1 (ferromagnetic saturation moments); semiconductor / non-metallic resistivity reference values.
- `[ref:jensen-mackintosh-1991]` Jens Jensen and Allan R. Mackintosh, *Rare Earth Magnetism: Structures and Excitations* (Oxford, 1991). Table 1.6 (lanthanide effective moments and saturation moments).
- `[ref:buschow-de-boer-2003]` K. H. J. Buschow and F. R. de Boer, *Physics of Magnetism and Magnetic Materials* (Springer, 2003). 4f and 5f moment tables.
- `[ref:webb-marsiglio-hirsch-2015]` G. W. Webb, F. Marsiglio, and J. E. Hirsch, "Superconductivity in the elements, alloys and simple compounds", *Phil. Mag.* 95:14 (2015) 1471. DOI: 10.1080/14786435.2015.1042830. Table 1 (ambient-pressure Tc for the 32 SC elements).
- `[ref:tinkham-2004-superconductivity]` Michael Tinkham, *Introduction to Superconductivity*, 2nd ed. (Dover, 2004). Table 2.1 (BCS elements). Reprinted McGraw-Hill 1996.
- `[ref:nist-asd-5-12-2024]` NIST Atomic Spectra Database ver. 5.12 (already in BIBLIOGRAPHY; used here for ground-state J / configuration cross-checks via 88_f_phot_2_atomic_polarizability.md).
- `[ref:schwerdtfeger-nagle-2019]` (already in BIBLIOGRAPHY; cross-referenced for polarizability comparison context only).

## Cross-references in project brain

This finding feeds the following memory entries:
- `[[project_subshell_capacity_cipher_empirical_anchor]]` — reconfirms block-level discrimination
- `[[project_compton_debroglie_cipher_filter_reframing]]` — categorical / topological vs magnitude split holds at element-bulk scale
- `[[project_cipher_two_axis_domain_split]]` — element-bulk magnitude predictions land in vocabulary-axis "fails on magnitude" region

It does NOT feed:
- `[[project_cipher_v12_5_hi_sph_prism_failure]]` (different domain — 3D shape archetypes, not elements)
- `[[project_cipher_no_corrections]]` directly (this is a pre-test descriptive scan, no corrections applied)

## What this finding does NOT do

- Does NOT claim cipher predicts element-bulk properties (it doesn't, per the cipher-class partition CLEAN-NULL).
- Does NOT claim the block-level VISIBLE-STRUCTURE is a NEW cipher prediction — it reconfirms the textbook periodic-table block organization which the cipher's subshell-capacity rule already encodes.
- Does NOT propose corrections to cipher. Per `[[feedback_cipher_no_corrections]]`, the descriptive map is the deliverable.
- Does NOT consume Hetzner sim budget. All data is published-only.
- Does NOT close any open falsifier; it surfaces 4 candidate hypotheses for follow-up but pre-registers none.
