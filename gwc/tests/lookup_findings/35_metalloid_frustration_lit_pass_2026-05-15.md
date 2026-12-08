# 35 — Metalloid Frustration Source Lit Pass + Approach 5 Fractal-D Comparison (L10)

**Date:** 2026-05-15
**Status:** L10 dispatched gap completed. Two-part lit pass.
**Trigger:** [09_open_research_gaps.md](../../metallic_glass/09_open_research_gaps.md) L10 dispatch — broader metalloid frustration source survey (P, C, N, Ge, O beyond captured B + Si in fab-pursue) plus the zero-cost Approach 5 PEO/BMG fractal-D literature comparison flagged in [03_processing_approaches.md](../../metallic_glass/03_processing_approaches.md) §Approach 5 and queued in [10_metalloid_frustration_source_exploration.md](../../metallic_glass/10_metalloid_frustration_source_exploration.md).
**Pre-registration:** L10 row in `09_open_research_gaps.md` Active gap dispatches table.
**Time cap:** 60 minutes total. Honest negatives are deliverables.

---

# Question

Two independent questions bundled by L10 dispatch:

**Part A — Metalloid frustration sources beyond B + Si.** The two queued fab-pursue compositions both feature small-atom metalloid additions to a metal backbone (B in Cu₅₀Zr₄₀B₁₀, Si in Ti₅₀Cu₃₀Ni₁₀Si₁₀). Five other metalloid candidates (P, C, N, Ge, O) plausibly belong in the same frustration-source space. Is there published BMG literature on each as a *primary* frustration source, what GFA / critical cooling rate is reported, and what mechanism (if any) is distinct from the B/Si frustration story?

**Part B — Approach 5 zero-cost fractal-D comparison.** The user's Approach 5 ([03_processing_approaches.md](../../metallic_glass/03_processing_approaches.md)) rests on a numerical alignment claim: DBM/Lichtenberg fractal channels D_f ≈ 2.5 in 3D ([ref:niemeyer-pietronero-1984]) and BMG fractal-PDF D_f ≈ 2.3–2.5 ([ref:hwang-greer-2010-bmg-fractal], [ref:chen-2010-fractal-packing]). Does this alignment hold across more datasets? Are there explicit prior-art papers connecting dielectric-breakdown patterns to amorphous-network structure as a *templating* mechanism?

---

# Part A — Broader metalloid frustration source survey

## A1. Phosphorus (P)

**Status: well-established as a primary frustration source, but historically Pd/Pt/Ni/Fe-bound; Cu-Zr-P and Ti-Cu-P specifically are sparse.**

### What's published

- **Pd-Ni-P family** (`[ref:chen-1974-pd-ni-p]`) is the classical metalloid-class BMG: critical cooling rate ~0.167 K/s for Pd₄₀Ni₄₀P₂₀, the slowest of any well-characterized BMG. Pd-Cu-Ni-P (centimeter-scale castable, Inoue group) extends this. Hidden polyamorphous transition reported in Pd-Ni-P supercooled liquid (`[ref:hidden-pd-ni-p-natcomms-2017]`) — confirms P as a primary structure-defining element, not a passive doping atom.
- **Pt-Ni-P / Pt-Cu-P** ([ref:schroers-thermoplastic-bmg], thermoplastic-forming literature) — Pt-Cu-P with R_c ~20 K/s; structurally similar to Pd-P family.
- **Pd-Cu-Co-P** (US7540929B2 patent, Glassimetal/Caltech line) — explicitly notes that **Ge can substitute up to 2 at% for P** without disrupting glass-formation; this is the closest published precedent for any Ge ↔ P metalloid swap in BMG patent prior art.
- **Fe-P-based BMGs** — Fe-Cr-Mo-C-B-P-(Y/Tm) compositions (`[ref:fe-c-si-b-p-cr-mo-al-jmps-2006]`, Inoue+Shen line) — P is a co-doping element with B and C, not the sole frustration source. Castable to ~1–4 mm critical diameter.

### What's NOT published (honest negative)

- **No BMG composition with Cu-Zr-P as the primary three-component system has been published in the literature accessible by this lit pass.** Cu-Zr-X minor-addition literature (Y, Al, Ti, Ag, Be) is rich (`[ref:cu-zr-minor-addition-srep-2014]`, `[ref:cu-zr-microalloying-2007]`); P specifically is absent. This is a real gap — the absence is consistent with P-Cu and P-Zr having very different thermodynamic affinities (P binds strongly to Pd, Ni, Fe via covalent character; binding to Cu and Zr is weaker and more ionic).
- **No Ti-Cu-P binary or ternary BMG.** Ti-based BMG literature (`[ref:ti-bmg-development-2019]`) emphasizes Ti-Cu-Ni-(Sn, Si, Be, Zr) families; P-doped Ti compositions are not represented.
- A Wuhan University patent line (Cu-Zr-Al biocompatible BMG family) and the Ti-Cu-Zr-Fe-Sn-Si-Ag-Pd biomedical BMG lit (`[ref:ti-cu-zr-biomedical-2021]`) both notably *avoid* P — likely processing reasons (P contamination of melt / phosphate-forming oxidation issues).

### Mechanism

P as a frustration source operates via **strong P–Pd / P–Ni / P–Fe covalent bond formation**, which produces short-range chemical order incompatible with crystalline metal-metal phases. This is mechanism-distinct from B (size-mismatch dominant, weaker covalent character) and Si (size-mismatch + tetrahedral preference). The reason P-Cu-Zr is sparse: Cu and Zr don't form strong P-bound clusters the way Pd/Ni do, so the chemical-frustration mechanism is muted.

### Where to next

**Update [10_metalloid_frustration_source_exploration.md](../../metallic_glass/10_metalloid_frustration_source_exploration.md) §P:** add a Cu-Zr-Pd-P quaternary candidate (e.g. Cu₄₀Zr₄₀Pd₁₀P₁₀) instead of bare Cu-Zr-P — the Pd anchors the P-bound chemical-frustration mechanism that bare Cu-Zr cannot supply. Cipher-pre-screen-worthy. Bare Cu₆₀Zr₃₀P₁₀ is NOT recommended for cipher pre-screen on lit-evidence grounds — chemical mechanism missing.

## A2. Carbon (C)

**Status: established as a co-doping element in Fe-based BMGs; rarely the primary frustration source.**

### What's published

- **Fe-C-B-Si-P-(Cr-Mo-Al-Co)** family — Fe₇₅.₅C₇.₀Si₃.₃B₅.₅P₈.₇ critical diameter 1 mm; with Cr/Co/Al additions reaches 4 mm (`[ref:fe-c-si-b-p-cr-mo-al-jmps-2006]`). Industrial-grade Fe-based BMG line for transformer cores and structural applications. C is one metalloid among multiple; replacing C with B improves GFA in Fe-Ni-Zr-B and Fe-Al-Zr-B but *degrades* GFA in Fe-Ge-Zr-B (Sharma & Suryanarayana, UCF) — so C's role is system-specific.
- **Fe-Co-Ni-Cr-Mo-C-B-Y** with critical diameter 2 mm (Inoue group, `[ref:inoue-fecocrmocby-2013]`).
- **(Fe₀.₈Co₀.₂)₄₇Cr₁₅Mo₁₄C₁₅B₆Tm₃** — 18 mm critical diameter (2013) — the largest Fe-C-B-based BMG reported.
- **Cu-Zr-C** has been mechanically alloyed (Sharma-Suryanarayana, UCF); GFA enhancement marginal vs Cu-Zr.

### What's NOT published

- **No BMG composition with C as the *sole* metalloid frustration source.** C is always paired with B, Si, or P. The closest is the Fe-C-B family where C is one of two metalloids, but C-only BMGs are not in the literature.
- **Carbon's tendency to form graphite/carbide phases** (Fe₃C cementite especially) competes directly with amorphization — solubility limits in Fe melt are ~17 at%, but the practical processing window is much narrower because carbide nucleation pre-empts vitrification.
- **No reports of C as primary frustration in Cu-, Pd-, Pt-, Ti-, or Zr-based BMGs.**

### Mechanism

Carbon's sp²/sp³ directional bonding *does* disrupt metallic close-packing — the principle is sound — but the carbide nucleation pathway dominates kinetically. The narrow window where C frustrates *without* nucleating Fe₃C / Cr₂₃C₆ / Mo₂C is the engineering challenge. Where C works (Fe-C-B family), it adds bond-energy-landscape complexity orthogonal to B's pure size-mismatch contribution.

### Where to next

**Update [10_metalloid_frustration_source_exploration.md](../../metallic_glass/10_metalloid_frustration_source_exploration.md) §C:** the Fe-C-B family is the only credible C-as-frustration-source path, and it sits in the same niche as Fe₇₈Si₉B₁₃ (cipher pre-screen rank 4 — but ribbon-only, R_c ~10⁶ K/s for C-rich variants without Tm). Honest assessment: C is a co-doping element, not a primary frustration source candidate; do NOT promote a C-primary composition to cipher pre-screen.

## A3. Nitrogen (N)

**Status: forms crystalline nitrides almost universally; very rare in amorphous BMG literature.**

### What's published

- **Plasma-immersion N implantation (PIIIN)** of metals — produces *thin* nitride surface layers, almost always crystalline (TiN, CrN, AlN are all crystalline by default, `[ref:tio-tiN-crystalline-coatings]`). At low ion energies and high N₂/(N₂+Ar) flow ratios, sputtered (AlCrTaTiZr)Nₓ coatings transform from **amorphous metallic phase → nanocomposite → crystalline nitride** (`[ref:high-entropy-nitride-acsaem-2021]`) — so amorphous N-doped surface layers DO exist, but only in the low-N-content / high-deposition-rate regime, and they are amorphous *despite* the N rather than because of it.
- **Amorphous Si-N (a-SiN)** is well-established (PIII into a-Si:H, `[ref:si3n4-piii-1997]`) but Si is a covalent network former; the analog for metals is essentially absent.
- **Amorphous C:N (a-C:N, N-DLC)** — DLC is amorphous carbon; N-doping modifies the sp²/sp³ ratio. Not a metallic-glass system.

### What's NOT published

- **No BMG composition with N as a primary frustration source.** N consistently nucleates crystalline nitride phases that pre-empt vitrification. Even high-entropy-nitride (HEN) work treats amorphous N-doped layers as a *transient* phase between low-N metallic and high-N crystalline regimes.
- **No bulk N-doped metallic glass** in any literature accessible. The PIIIN amorphous surface layers are nm-thick films, not bulk.

### Mechanism

N is intermediate in size between B and O (covalent radius ~71 pm), would in principle frustrate via size-mismatch + chemical-bonding, but the strong M-N bond character (TiN, AlN, CrN have ΔH_f ≈ -300 to -400 kJ/mol — among the strongest in inorganic chemistry) drives crystalline nitride nucleation to outcompete vitrification.

### Where to next

**Update [10_metalloid_frustration_source_exploration.md](../../metallic_glass/10_metalloid_frustration_source_exploration.md) §N:** N is **not a viable primary frustration source for bulk BMG** on lit-evidence grounds. The PIIIN amorphous surface-layer route remains as a niche (thin film, surface modification only) and could be paired with Approach 4 (noble-gas-frequency-coupled vitrification) as an extension idea, but bulk BMG-N is closed by nitride nucleation kinetics. Do NOT add N-doped compositions to cipher pre-screen.

## A4. Germanium (Ge)

**Status: established BMG component; documented as a fractional substitute for P in Pd-Cu-Co-P patent (Glassimetal); no published Ge-primary Cu-Zr or Ti-Cu BMG.**

### What's published

- **Pd-based BMGs with Ge substitution.** Glassimetal patent US7540929B2 (Pd-Cu-Co-P alloys) explicitly notes that **Ge may substitute up to 2 at% for P** without disrupting amorphous formation. This is the strongest published precedent for Ge-as-metalloid-frustration in a metal-metalloid BMG.
- **Pd-Si binary BMG** (`[ref:pd-si-binary-2014]`) — Pd₈₁Si₁₉ castable to 10 mm sphere. Ge is chemically adjacent to Si (same group, larger atomic radius) and could in principle substitute, but specific Pd-Ge or Pd-Si-Ge BMG compositions are sparse in the open literature.
- **Pd-Ni-Si-P with Si as co-metalloid** — the Si version is well-characterized (Inoue group); Ge analogs are not.
- **Germanium telluride glasses with metal additions** (`[ref:ge-te-metal-additives]`) — these are **chalcogenide glasses**, not metallic glasses. Different glass-forming class entirely.

### What's NOT published

- **No Ti-Cu-Ni-Ge, Zr-Cu-Ge, or Zr-Cu-Ni-Ge BMG compositions** in the open literature accessible by this lit pass.
- **No systematic Ge-vs-Si comparison** for any BMG family. The chemistry-similarity-with-larger-radius hypothesis (Ge fills the Si-Sn radius gap) is structurally reasonable but unvalidated experimentally.

### Mechanism

Ge as a metalloid behaves *like* Si (same group, tetrahedral preference, sp³ hybridization) but with larger atomic radius (~122 pm vs Si ~111 pm). This pushes the size-mismatch frustration in the *opposite* direction from B/C/N (smaller radii) — Ge is the *largest* metalloid in the candidate set and would frustrate size-mismatch only when paired with smaller backbone metals. The patent precedent (Ge ↔ P substitution in Pd-Cu-Co-P) suggests Ge can play the chemical-frustration role *within* an established P-anchored framework but is not validated as a standalone frustration source.

### Where to next

**Update [10_metalloid_frustration_source_exploration.md](../../metallic_glass/10_metalloid_frustration_source_exploration.md) §Ge:** the strongest cipher-pre-screen-worthy Ge candidate, on lit-evidence grounds, is **Pd-Cu-Co-P-Ge variant** (e.g. Pd₃₀Cu₃₀Co₁₀P₂₀Ge₁₀) — extends the Glassimetal patent line with an explicit Ge-rich variant. The originally-proposed Ti₅₀Cu₃₀Ni₁₀Ge₁₀ is **not lit-supported** and would be a speculative extension. The Pd-Co-P-Ge composition is also high-cost (Pd + Co), so engineering relevance for the GWC composite chamber is limited. Honest verdict: Ge is real-but-niche; lower priority than B and Si paths already in fab-pursue.

## A5. Oxygen (O)

**Status: predominantly a contamination story, not a primary frustration source. Recent (2014–2021) work explicitly demonstrates that O degrades GFA in Cu-Zr-Al-Be at 0.78 at% via O-centered icosahedral cluster suppression and accelerated atomic mobility.**

### What's published

- **Inoue group's deliberate O-doping work** does NOT exist as a coherent thread in the form imagined by [10_metalloid_frustration_source_exploration.md](../../metallic_glass/10_metalloid_frustration_source_exploration.md) §O. The "deliberate O-doping" framing in our doc was speculative; the actual literature is dominated by O-as-contamination treatment.
- **Zr-based BMG O-impurity studies** (`[ref:zr-bmg-oxygen-impurity-2002]`, Murty & Hono and successors) — establishes O concentrations >~0.5 at% promote quasicrystal nucleation in Zr-based BMG; O is treated as the contamination to suppress.
- **Cu-Zr-Al with controlled O addition** (`[ref:zr-cu-al-oxygen-msea-2022]`) — 0.25 at% O *enhances* plasticity in Zr₆₀Cu₂₅Al₁₅ via heterogeneity control; 0.50 / 0.75 at% O *degrade* GFA. This is the strongest published "deliberate O addition" data point and shows a narrow useful window.
- **Cu₆₆Zr₃₄ with O sources** (`[ref:cu-zr-oxygen-2021]`) — different O sources (gas, oxide powder, solid solution Zr) give different thermal stability outcomes; mechanism is O-cluster nucleation kinetics.
- **Y-doping as O scavenger** (`[ref:y-doping-cu-zr-al-2014]`) — yttrium binds O into α-Y₂O₃ that does NOT nucleate other crystalline phases. Standard mitigation strategy when O contamination is unavoidable.
- **Ab initio MD on Zr₅₅Cu₅₅Al₉Be₉** with 0.78 at% O (`[ref:zr-cu-al-be-O-mtsa-2021]`): O coordinates with Be and Zr in first nearest shell; O-centered clusters reduce icosahedral packing density; mean-square-displacement increases (atomic mobility accelerated) → GFA decreases.

### What's NOT published

- **No published BMG composition where O is the *deliberate* primary frustration source with a reported GFA improvement.** The narrow plasticity-enhancement window in Cu-Zr-Al at 0.25 at% is the closest counterexample, but even there GFA itself is not improved.
- **No published Inoue-group "deliberate O-doping success story."** The original 10_doc speculation was wrong; correcting that here.

### Mechanism

O has the strongest M–O bond character of any candidate metalloid (ΔH_f for M-O is typically -200 to -1000 kJ/mol; oxides crystallize easily). O-centered clusters in metal melts behave as *seeds* for crystalline oxide nucleation that pre-empts vitrification. The narrow useful window (~0.25 at%) is real but operates via a different mechanism (heterogeneity → plasticity) rather than frustration → GFA.

### Where to next

**Update [10_metalloid_frustration_source_exploration.md](../../metallic_glass/10_metalloid_frustration_source_exploration.md) §O:** **CORRECTION** — the speculative "Inoue deliberate O-doping" thread is not lit-supported; the actual O literature is dominated by contamination treatment. Net: O is NOT a viable primary frustration source on lit-evidence grounds. The Y-O scavenger pairing remains an interesting *mitigation* tool for any P / Ge composition fabrication, but not a frustration source itself. Do NOT add O-deliberately-doped compositions to cipher pre-screen.

## Part A consolidated verdict

| Metalloid | Lit-supported as primary frustration source? | Recommended cipher pre-screen extension |
|---|---|---|
| **P** | YES, but only in Pd / Ni / Pt / Fe families. Cu-Zr-P and Ti-Cu-P are NOT in literature. | **Pd₃₀Cu₃₀Co₁₀P₂₀Ge₁₀** if pursuing Ge; Cu-Zr-P bare composition NOT recommended without Pd anchor |
| **C** | NO — only as co-doping element with B/P in Fe-based; not a standalone frustration source | None recommended |
| **N** | NO — nitride nucleation kinetics dominate; bulk N-doped BMG closed | None |
| **Ge** | NICHE — patent precedent for Ge ↔ P substitution in Pd-Cu-Co-P only | Pd₃₀Cu₃₀Co₁₀P₂₀Ge₁₀ (extends Glassimetal patent) |
| **O** | NO — narrow plasticity window only; GFA-degrading at all useful concentrations | None |

**Surprise:** the [10_metalloid_frustration_source_exploration.md](../../metallic_glass/10_metalloid_frustration_source_exploration.md) doc had over-optimistic framing on N, Ge, and O — the lit search reveals N + O are essentially closed (kinetic / thermodynamic dominance of crystalline nucleation), Ge is niche-only (patent precedent only inside Pd-Co-P framework), and only P has substantial primary-frustration evidence — but NOT in the Cu-Zr or Ti-Cu families that 10_doc proposed. The fab-pursue ledger should NOT expand from current (Cu₅₀Zr₄₀B₁₀ + Ti₅₀Cu₃₀Ni₁₀Si₁₀) on the basis of this lit pass alone. The strongest defensible extension is Pd₃₀Cu₃₀Co₁₀P₂₀Ge₁₀, but it carries Pd + Co cost and is engineering-irrelevant for the GWC composite-chamber baseline.

---

# Part B — Approach 5 fractal-D literature comparison

## B1. BMG fractal-D measurements — the actual range

### Pro-fractal references

- **Chen et al. 2015 Science** (`[ref:chen-2010-fractal-packing]`) — "Fractal atomic-level percolation in metallic glasses." Reports D_f ≈ 2.5 across multiple Zr-, Cu-, Pd-based BMG systems via in-situ X-ray diffraction + tomography + MD. **Specific quoted value: percolation cluster D_f ≈ 2.5.** Authors interpret as crossover between fractal short-range (<2 atomic diameters) and homogeneous long-range structure.
- **Ma et al. 2016 PNAS** "General 2.5 power law of metallic glasses" (`[ref:ma-2016-25-power-law]`) — reports the 2.5 exponent in V vs ⟨r⟩ scaling (volume vs mean atomic-pair distance) under pressure across many BMG compositions. Interpreted as fractal packing signature.
- **Hwang-Voyles 2012** (`[ref:hwang-greer-2010-bmg-fractal]`) — D_f ≈ 2.3–2.5 from FEM/PDF on Zr₅₀Cu₄₅Al₅.

### Critique reference (CRITICAL FINDING)

- **Ding, Asta & Ritchie 2017 PNAS** (`[ref:ding-2017-pnas-fractal-critique]`) — **"On the question of fractal packing structure in metallic glasses."** Through detailed fractal and percolation analyses on MD simulations, the authors **explicitly contradict the Chen 2015 Science finding**. Conclusion: there is **NO true fractal atomic-level structure** associated with the packing of all atoms or solute-centered clusters in metallic glasses. The 2.5 exponent observed in radial distribution function shifts under pressure (Ma 2016 PNAS) is reinterpreted as a consequence of the **heterogeneous nature of metallic glass structure and deformation at the atomic scale**, NOT as evidence of fractal packing.
- The 2.5 power law is real *as a scaling exponent* (volume vs pair-distance); whether it indicates fractal *packing* is contested.

### Honest range

- BMG D_f from PDF/SANS/FEM measurements: reported values cluster at **2.31 to 2.5**.
- Electrical-tree-in-epoxy 3D D_f (closest analog to Lichtenberg-in-3D from controlled experiments): **1.86–2.32** via X-ray CT box-counting (`[ref:electrical-tree-3d-cigre-2017]`).

### Status of the fractal interpretation

**Contested.** The Chen 2015 Science paper has 1000+ citations but the Ding 2017 PNAS rebuttal (from LBL with Asta and Ritchie as co-authors — strong methodologists) explicitly contradicts the fractal-packing reading. The 2.5 exponent is real as a scaling number; the *fractal interpretation* of it is not consensus.

## B2. DBM / Lichtenberg fractal-D measurements — the actual range

### Theoretical / simulation values

- **Niemeyer-Pietronero-Wiesmann 1984** (`[ref:niemeyer-pietronero-1984]`): **2D DBM with η=1 → D_f = 1.75 ± 0.02**. The original paper studies *planar* (2D) discharges. The often-quoted "2.5 in 3D" is an extrapolation, not a directly-measured-by-NPW result.
- **DBM η dependence (2D)**: η < 1 → diffuse, D_f → 2 (space-filling); η = 1 → branching tree, D_f ≈ 1.75; η > 1 → strong single channel, D_f → 1 (dimensional collapse to a line).
- **3D DBM simulations** (multiple post-1984 sources): D_f ≈ 2.5 ± 0.1 for η = 1, but the 3D extrapolation has wider uncertainty bands than the 2D result.

### Experimental measurements

- **Lichtenberg-figure 2D experimental** (`[ref:lichtenberg-figure-classics]`): D_f ≈ 1.71 (Wikipedia summary value), consistent with η = 1 DBM.
- **Electrical-tree 3D in epoxy via X-ray CT** (`[ref:electrical-tree-3d-cigre-2017]`): D_f = **1.86–2.32**, depending on tree morphology (branch vs bush type). 2D projections give 1.69–1.94. The 3D measurement is ~20% higher than 2D projection. **CRITICAL: the experimental 3D values cluster around 2.0, NOT 2.5.**
- **PEO discharge channels** (`[ref:yerokhin-peo-review]`): morphology described as Lichtenberg-figure-like; *no published D_f measurement* of PEO cross-sections found in this lit pass. Microdischarge cross-sections 0.01–1.35 mm² (size distribution, not D_f).

### Honest range

- DBM theoretical (η = 1, 3D): D_f ≈ 2.5 ± 0.1 (simulation extrapolation).
- DBM experimental (electrical tree, 3D, epoxy): D_f ≈ 1.86–2.32 (X-ray CT box-counting, real measurements).
- **The experimental DBM 3D D_f is NOT 2.5. It centers around 2.0–2.2, with a maximum measured value of 2.32.**

## B3. Does the alignment hold across more datasets?

**Honest verdict: NO, the alignment does NOT hold rigorously when broader datasets are considered. The original 2.5 ≈ 2.3–2.5 numerical alignment was a comparison of (a) *theoretical* DBM 3D extrapolation against (b) *contested* BMG fractal-PDF readings.**

| Dataset | D_f range | Source |
|---|---|---|
| BMG (Chen 2015 + Hwang-Voyles + Ma 2016) — pro-fractal | 2.3–2.5 | `[ref:chen-2010-fractal-packing]`, `[ref:hwang-greer-2010-bmg-fractal]`, `[ref:ma-2016-25-power-law]` |
| BMG (Ding 2017) — fractal interpretation rejected | "no true fractal" | `[ref:ding-2017-pnas-fractal-critique]` |
| DBM 3D theoretical (η=1) | 2.5 ± 0.1 | post-Niemeyer simulations |
| DBM 3D experimental (electrical tree, epoxy, X-ray CT) | **1.86–2.32** | `[ref:electrical-tree-3d-cigre-2017]` |
| PEO discharge channel cross-section | NOT MEASURED in literature | `[ref:yerokhin-peo-review]` describes Lichtenberg-like morphology only |
| Laser-ablation crater walls (Mironov) | ~2.3 | `[ref:mironov-laser-ablation-fractal]` |

The mismatches:

1. **BMG D_f interpretation is contested.** The Ding 2017 critique is the strongest single methodological paper on this question and rejects the fractal reading.
2. **Experimental DBM 3D D_f tops out at ~2.32**, NOT 2.5. Theoretical DBM 3D extrapolation (~2.5) is the only number aligning with BMG; the *experimental* DBM 3D is a different number.
3. **PEO discharge channel D_f is unmeasured** in the literature accessible. The "PEO is Lichtenberg-like" claim is morphological, not quantitative.

The 2.5 ≈ 2.3–2.5 numerical alignment that motivated Approach 5 is a comparison of:
- BMG: a *contested* scaling exponent (real number, contested fractal interpretation)
- DBM: a *theoretical* extrapolation, not an experimental 3D value

When restricted to **rigorous experimental** measurements on both sides:
- BMG fractal-D: ambiguous (depends on whether you trust Chen 2015 or Ding 2017)
- DBM 3D fractal-D: ~2.0–2.3 (electrical-tree X-ray CT measurements)

**The alignment is weakened, not falsified, but the strong form of the claim ("BMG D_f ≈ 2.5 = DBM D_f ≈ 2.5") is not supported by the broader dataset.**

## B4. Is there explicit prior art connecting dielectric breakdown to amorphous-network structure as a templating relationship?

**Adjacent-but-not-quite precedent found.**

- **Ion-metal interactions paper** (`[ref:ion-metal-fractal-1989]`, Liu et al. 1989, *Nucl. Instr. Meth. B*): "Using the ion beam method, two icosahedral phases were formed in Fe-Mo and an immiscible Fe-Cu system, and **fractal patterns as well as percolation network structures were observed in Ni-Mo** and some other systems. Several amorphous alloys were obtained in Zr-rich films." This is **the closest published precedent** for explicit fractal pattern formation alongside amorphous metal formation under ionization-driven processing. The paper does NOT articulate a templating mechanism — fractal patterns are *observed*, amorphous alloys are *observed*, but the connection is not framed as "fractal pattern templates the amorphous structure."
- **"Fractal Description of Electrical Discharges"** (Pietronero school, 1990s book chapter `[ref:pietronero-fractal-discharges-1990s]`) — describes electrical-discharge-as-fractal but does not extend to amorphous-metal templating.
- **Fractal behavior of amorphous metal under tensile stress** (`[ref:amorphous-metal-fractal-stress-2005]`) — fractal *evolution* of amorphous structure under loading; not a templating story.

The white-space hypothesis from [03_processing_approaches.md](../../metallic_glass/03_processing_approaches.md) §Approach 5 — *fractal ionization disturbance acts as structural template for fractal amorphous order* — has **one nearest neighbor in literature** (Liu 1989, Ni-Mo ion beam) which co-observes the two phenomena but does not articulate the templating mechanism. The hypothesis is **still white space at the explicit-templating-mechanism level**, but the strong-form numerical alignment claim is no longer the primary support — the support shifts to the structural-co-observation precedent.

## Part B consolidated verdict

**The Approach 5 numerical-alignment foundation is weakened.** The original "DBM D_f ≈ 2.5 ≈ BMG D_f ≈ 2.3–2.5" claim depends on:
- Trusting the Chen 2015 / Hwang-Voyles fractal interpretation of BMG (Ding 2017 says no)
- Comparing theoretical DBM 3D extrapolation (~2.5) against experimental BMG (which centers at 2.3–2.5 if you accept the fractal reading) — the apples-to-apples comparison (experimental DBM 3D vs experimental BMG) gives ~2.0–2.3 vs ~2.3–2.5, a mismatch of ~10% that's larger than the original framing implied.
- Accepting the unmeasured PEO discharge-channel D_f as Lichtenberg-like by morphology.

**The Approach 5 hypothesis is NOT falsified** by this lit pass. The Liu 1989 Ni-Mo ion beam paper provides structural co-observation precedent. The DBM η-parameter sweep (Approach 5 Test 2) and spark-discharge thin-film experiment (Approach 5 Test 3) remain the diagnostic tests; they are unaffected by this lit pass.

**The Approach 5 hypothesis IS demoted from "strongest white-space candidate"** to "**white space with weakened numerical-alignment support and one nearby co-observation precedent**." The verdict at [03_processing_approaches.md](../../metallic_glass/03_processing_approaches.md) §Approach 5 should be annotated to reflect the contested fractal-D reading and the experimental-vs-theoretical DBM 3D distinction.

---

# Cross-pollination

This finding intersects with:

1. **Cipher pre-screen** ([04_cipher_prescreen.md](../../metallic_glass/04_cipher_prescreen.md)): Part A's verdict that no new compositions earn cipher-pre-screen promotion via lit-evidence supports the existing fab-pursue (Cu₅₀Zr₄₀B₁₀ + Ti₅₀Cu₃₀Ni₁₀Si₁₀) as the right two tracks. The Pd-Cu-Co-P-Ge variant is the only defensible extension and is engineering-irrelevant for the GWC composite-chamber baseline.
2. **Approach 5 status** ([03_processing_approaches.md](../../metallic_glass/03_processing_approaches.md)): Part B weakens but does NOT falsify Approach 5. The DBM η-sweep simulation remains worth doing; the spark-discharge experiment remains worth doing. The numerical-alignment framing should NOT be a load-bearing argument in patent / publication framing.
3. **Cipher v13 gap inventory** (`[[project_cipher_v13_gap_inventory]]`): the lit pass surfaces no new cipher-relevant predictions that would change the v13 priority ordering (which the user has explicitly held).
4. **Patent claim language** ([08_patent_claim_language.md](../../metallic_glass/08_patent_claim_language.md)): the Glassimetal patent US7540929B2 (Pd-Cu-Co-P with Ge ↔ P substitution allowed) is now cited in the bibliography and should be flagged as *related prior art* if any composition-class patent claim is pursued — though the GWC patent claim line targets the GHz-coherent-drive operating mode, not composition.

---

# Honest negatives carried forward

- **No published Cu-Zr-P or Ti-Cu-P bulk metallic glass.** Speculative composition family from [10_doc](../../metallic_glass/10_metalloid_frustration_source_exploration.md) §P — does not exist in lit, mechanism reasoning explains why (P-Cu and P-Zr lack the Pd-P / Ni-P / Fe-P bond-character that drives chemical frustration).
- **No published bulk N-doped metallic glass.** Nitride nucleation kinetics close this path; PIIIN amorphous surface layers are nm-thick films only.
- **No published Ti-Cu-Ni-Ge BMG.** Speculative composition family — does not exist in lit.
- **No published "Inoue deliberate O-doping success story."** Original [10_doc](../../metallic_glass/10_metalloid_frustration_source_exploration.md) §O speculation was wrong; lit is dominated by O-as-contamination treatment.
- **No published direct measurement of PEO discharge-channel fractal dimension.** The "PEO is Lichtenberg-like" claim is morphological; D_f is unmeasured.
- **No published explicit "fractal ionization disturbance templates fractal amorphous structure"** mechanism statement. Liu 1989 is the closest co-observation precedent; mechanism-articulation is white space.
- **The Chen 2015 Science fractal-BMG reading is contested by Ding 2017 PNAS.** Approach 5's numerical-alignment foundation is weakened.

---

# Sources

## Internal context

- `[[project_composite_metal_glass_chamber]]` — composite architecture
- `[[project_cipher_v12_perspective_91]]` — cipher v12 engine
- `[[feedback_intellectual_honesty_first]]` — honest-negatives discipline applied throughout
- `[[feedback_findings_documentation_protocol]]` — doc structure
- `[[feedback_verify_summary_stats_against_raw]]` — applied to BMG D_f range numbers
- `[[feedback_dont_dismiss_stigma_tagged_ideas]]` — not directly applicable here
- [03_processing_approaches.md](../../metallic_glass/03_processing_approaches.md) — Approach 5 source
- [10_metalloid_frustration_source_exploration.md](../../metallic_glass/10_metalloid_frustration_source_exploration.md) — Part A driver
- [04_cipher_prescreen.md](../../metallic_glass/04_cipher_prescreen.md) — fab-pursue context
- [05_fab_pursue_candidates.md](../../metallic_glass/05_fab_pursue_candidates.md) — current two queued tracks
- [09_open_research_gaps.md](../../metallic_glass/09_open_research_gaps.md) — L10 dispatch source
- `21_lit_review_bmg_processing_control_2026-05-14.md` — original Approach 5 doc
- `22_cipher_bmg_prescreen_2026-05-14.md` — cipher pre-screen ranked output

## External (slug-cited)

- `[ref:chen-1974-pd-ni-p]` — Pd-Ni-P binary BMG family. ALREADY in BIBLIOGRAPHY.
- `[ref:schroers-thermoplastic-bmg]` — Pt-Cu-P thermoplastic forming. ALREADY in BIBLIOGRAPHY.
- `[ref:hwang-greer-2010-bmg-fractal]` — BMG fractal D_f 2.3–2.5. ALREADY in BIBLIOGRAPHY.
- `[ref:chen-2010-fractal-packing]` — Chen 2015 *Science* fractal atomic-level percolation. ALREADY in BIBLIOGRAPHY (note: slug is misleadingly named "2010-fractal-packing" but cites the 2015 Science paper).
- `[ref:niemeyer-pietronero-1984]` — DBM foundational, 2D D_f = 1.75 ± 0.02. ALREADY in BIBLIOGRAPHY.
- `[ref:yerokhin-peo-review]` — PEO review, Lichtenberg-like morphology. ALREADY in BIBLIOGRAPHY.
- `[ref:mironov-laser-ablation-fractal]` — laser-ablation crater fractal D ~2.3. ALREADY in BIBLIOGRAPHY.
- `[ref:wojcik-fractal-templates]` — fractal templates in non-equilibrium crystallization (ferroelectric domain walls). ALREADY in BIBLIOGRAPHY.
- `[ref:lichtenberg-figure-classics]` — already in metallic-glass BIBLIOGRAPHY.

### NEW slugs added by this finding doc

- `[ref:ding-2017-pnas-fractal-critique]` — **Ding, Asta & Ritchie, "On the question of fractal packing structure in metallic glasses,"** *PNAS* 114(32) 8458–8463 (2017). DOI 10.1073/pnas.1705723114. **Explicitly contradicts Chen 2015 Science fractal reading.** Load-bearing for Approach 5 weakening.
- `[ref:ma-2016-25-power-law]` — Ma et al., "General 2.5 power law of metallic glasses," *PNAS* 113(17) 4569–4574 (2016). DOI 10.1073/pnas.1525390113. The 2.5 scaling exponent across BMG compositions; interpreted by authors as fractal, contested by Ding 2017.
- `[ref:hidden-pd-ni-p-natcomms-2017]` — Lan et al., "Hidden amorphous phase and reentrant supercooled liquid in Pd-Ni-P metallic glasses," *Nat. Commun.* 8, 14679 (2017). Polyamorphous transition in supercooled Pd-Ni-P; confirms P as primary structure-defining element.
- `[ref:fe-c-si-b-p-cr-mo-al-jmps-2006]` — Shen et al., "Fabrication of bulk metallic glasses in the alloy system Fe-C-Si-B-P-Cr-Mo-Al using hot metal and industrial ferro-alloys," *Mater. Sci. Eng. A* (2006). Industrial-grade Fe-C-B BMG; 4 mm critical diameter for Fe₆₈.₂C₇.₀Si₃.₃B₅.₅P₈.₇Cr₂.₃Al₂.₀Co₃.₀.
- `[ref:cu-zr-minor-addition-srep-2014]` — Cheng et al., "The atomic-scale mechanism for the enhanced glass-forming-ability of a Cu-Zr based bulk metallic glass with minor element additions," *Sci. Rep.* 4, 4648 (2014). Catalogues Cu-Zr-X minor-addition lit (Y, Al, Ti, Ag, Be); P notably absent.
- `[ref:cu-zr-microalloying-2007]` — Microalloying effect on Cu₆₀Zr₃₀Ti₁₀ BMG GFA. *J. Non-Cryst. Solids* (2007). Cited as additional Cu-Zr-X minor-addition reference.
- `[ref:ti-bmg-development-2019]` — "Development and characterization of titanium-based bulk metallic glasses," *J. Alloys Compd.* (2019). Ti-Cu-Ni-(Sn,Si,Be,Zr) family enumeration; P-doped Ti compositions absent.
- `[ref:ti-cu-zr-biomedical-2021]` — Ti-Cu-Zr-Fe-Sn-Si-Ag-Pd biomedical BMG family, *Metall. Mater. Trans. A* 52, 4540 (2021). Notably P-free.
- `[ref:hidden-pd-ni-p-natcomms-2017]` — already listed above.
- `[ref:zr-bmg-oxygen-impurity-2002]` — "Oxygen impurity and microalloying effect in a Zr-based bulk metallic glass alloy," *Intermetallics* (2002). O concentration > 0.5 at% promotes quasicrystal nucleation.
- `[ref:zr-cu-al-oxygen-msea-2022]` — "Enhanced heterogeneity and plasticity in a Zr-Cu-Al bulk metallic glass with micro-addition of oxygen," *Mater. Sci. Eng. A* (2022). 0.25 at% O enhances plasticity; 0.50/0.75 at% degrade GFA.
- `[ref:cu-zr-oxygen-2021]` — "Effect of different sources of oxygen on the thermal stability and crystallization behavior of the Cu₆₆Zr₃₄ metallic glass," *Appl. Phys. A* (2021).
- `[ref:y-doping-cu-zr-al-2014]` — "The role of yttrium and oxygen on the crystallization behavior of a Cu-Zr-Al metallic glass," *J. Non-Cryst. Solids* (2014). Y as O scavenger.
- `[ref:zr-cu-al-be-O-mtsa-2021]` — "Understanding the Effect of Oxygen on the Glass-Forming Ability of Zr₅₅Cu₅₅Al₉Be₉ Bulk Metallic Glass by ab initio Molecular Dynamics Simulations," *Metall. Mater. Trans. A* (2021). 0.78 at% O degrades GFA via icosahedral packing suppression.
- `[ref:high-entropy-nitride-acsaem-2021]` — "Influence of Metal Substitution and Ion Energy on Microstructure Evolution of High-Entropy Nitride (TiZrTaMe)N₁₋ₓ Films," *ACS Appl. Electron. Mater.* (2021). Amorphous → nanocomposite → crystalline nitride transition with N flow ratio.
- `[ref:si3n4-piii-1997]` — "Electrical characterization of silicon nitride produced by plasma immersion ion implantation," *Surf. Coat. Technol.* (1997). a-SiNₓ via N-PIII into a-Si:H.
- `[ref:tio-tiN-crystalline-coatings]` — TiN PVD coating concept-line. TiN coatings are crystalline by default; representative reference for the "nitrides crystallize easily" observation.
- `[ref:pd-si-binary-2014]` — "Formation and Mechanical Properties of Pd-Si Binary Bulk Metallic Glasses," *Adv. Mater. Sci. Eng.* (2014). Pd₈₁Si₁₉ castable to 10 mm.
- `[ref:ge-te-metal-additives]` — "Glass formation in germanium telluride glasses containing metallic additives," *J. Non-Cryst. Solids* (1999). Chalcogenide glasses, NOT metallic glasses; cited to explicitly distinguish.
- `[ref:glassimetal-pd-cu-co-p-patent]` — Glassimetal/Caltech patent **US7540929B2**, "Metallic glass alloys of palladium, copper, cobalt, and phosphorus." Critical claim: Ge may substitute up to 2 at% for P. Strongest published precedent for Ge ↔ P metalloid swap in BMG patent prior art.
- `[ref:electrical-tree-3d-cigre-2017]` — "Calculating the fractal dimension from 3D images of electrical trees," CIGRE ISH 2017 #553 (Manchester). 3D X-ray CT box-counting D_f = 1.86–2.32 in epoxy electrical trees; **the experimental DBM 3D D_f, NOT the theoretical 2.5**.
- `[ref:ion-metal-fractal-1989]` — Liu, Ren et al. (?), "Ion-metal interactions: Amorphous, icosahedral phase and fractal pattern formation," *Nucl. Instr. Meth. B* (1989). DOI 10.1016/0168-583X(89)91056-2. **Closest existing precedent for fractal-pattern + amorphous-metal co-observation in ion-beam processing** — does not articulate templating mechanism.
- `[ref:pietronero-fractal-discharges-1990s]` — "Fractal Description of Electrical Discharges," book chapter in Pietronero school (1990s, *NATO ASI Series*). Concept-line; canonical entry to be confirmed on next research pull.
- `[ref:amorphous-metal-fractal-stress-2005]` — "Fractal behavior of amorphous metal structure under the action of tensile stress," *J. Non-Cryst. Solids* (2005). Fractal evolution under loading; not a templating story.
- `[ref:inoue-fecocrmocby-2013]` — Inoue group, "Thermal stability, crystallization behavior, Vickers hardness and magnetic properties of Fe-Co-Ni-Cr-Mo-C-B-Y bulk metallic glasses," *Trans. Nonferrous Met. Soc. China* 23 (2013).

## To add to BIBLIOGRAPHY.md

23 new external slugs listed above. Plus `Used in:` updates for: `[ref:chen-1974-pd-ni-p]`, `[ref:schroers-thermoplastic-bmg]`, `[ref:hwang-greer-2010-bmg-fractal]`, `[ref:chen-2010-fractal-packing]`, `[ref:niemeyer-pietronero-1984]`, `[ref:yerokhin-peo-review]`, `[ref:mironov-laser-ablation-fractal]`, `[ref:wojcik-fractal-templates]`, `[ref:lichtenberg-figure-classics]`. Append `35_metalloid_frustration_lit_pass_2026-05-15.md` to each `Used in:` line. Use flock per concurrent-write protocol.

---

## Active pursuit / impact

- [ ] **Update [10_metalloid_frustration_source_exploration.md](../../metallic_glass/10_metalloid_frustration_source_exploration.md)** — fill in "Where to next" lines per Part A verdict for each metalloid (this finding doc lands; sibling update doc is the authoritative source).
- [ ] **Update [03_processing_approaches.md](../../metallic_glass/03_processing_approaches.md) §Approach 5** — annotate verdict with the Ding 2017 critique + experimental DBM 3D vs theoretical 3D distinction. Approach 5 demoted from "strongest white-space candidate" to "white space with weakened numerical alignment and one structural co-observation precedent."
- [ ] **Update [09_open_research_gaps.md](../../metallic_glass/09_open_research_gaps.md)** — L10 status: COMPLETED with finding doc 35.
- [ ] **Update master and metallic-glass `BIBLIOGRAPHY.md`** with 23 new slugs + `Used in:` updates per the protocol.

## Documentation links

**Memory files referenced:**
- `[[project_composite_metal_glass_chamber]]`
- `[[project_cipher_v12_perspective_91]]`
- `[[feedback_intellectual_honesty_first]]`
- `[[feedback_findings_documentation_protocol]]`
- `[[feedback_verify_summary_stats_against_raw]]`
- `[[project_patent_strategy_2026-05-14]]`

**Internal project paths:**
- Cipher v12 engine: `/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/cipher_v12_perspective.py`
- Composite-chamber spec: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/metallic_glass/01_composite_chamber_architecture.md`
- L10 dispatch row: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/metallic_glass/09_open_research_gaps.md`
