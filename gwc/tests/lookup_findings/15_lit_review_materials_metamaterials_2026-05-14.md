# GWC Materials & Metamaterials Literature Review — 2026-05-14

**Status:** Literature review, NOT a design decision. Honest mapping of established prior art onto the user's composite-chamber proposal so we know where the white space actually is before queueing JJ-Wall-σ / FSS / Plasma sweeps.
**Scope (this doc only):** materials & metamaterials at RF / microwave (0.3–30 GHz). Coupled-mode physics, photon trapping, and wave-compute history are covered by companion finding docs in this batch — not duplicated here.

---

# Question

For GWC walls beyond bare PEC, what does the established RF/microwave materials and metamaterials literature already settle, and what is genuinely novel about the user's proposal of a **crystalline metal frame + amorphous metallic-glass internal network** as a "super resonant chamber"?

Specifically: is this proposal closely paralleled by existing radar-absorbing material (RAM) honeycomb / foam-core architectures, or is the GWC framing pointing at a different design space?

---

# State of the art

## 1. Bulk metallic glass (BMG) at RF / microwave

The literature has two distinct camps:

**(a) Mechanical / structural BMG community** treats GHz response as either irrelevant or as a corrosion / surface-passivation question. Vitreloy 1 (Zr₄₁Ti₁₄Cu₁₂.₅Ni₁₀Be₂₂.₅) bulk DC resistivity is ~1756 nΩ·m → σ ≈ 5.7 × 10⁵ S/m, roughly **1/100 of pure Cu** (σ_Cu ≈ 5.96 × 10⁷ S/m), and BMGs are characterized as having "conductivity of a molten metal just above its melting point" [ref:wang-bmg-conductivity-2007] [ref:amorphous-metal-wikipedia]. This is a real, citable σ value — and it sits **near the upper edge of the JJ-Wall-σ test's pre-registered sweep [1e3, 1e4] S/m, but ~50× higher than the upper limit**. Important calibration.

**(b) RF / EMI-absorber community** has developed Fe-based BMGs aggressively, *but as flake / powder loaded into a polymer host*, not as bulk wall material. Key results in our band:
- Fe-Si-B-P-C glassy powders, mildly chemically corroded (10 min, pH 3.0), reflection loss −68.9 dB @ 8.88 GHz, 2.6 mm thick [ref:fesibpc-microwave-2020].
- FeSiBCCr (x=1.3) absorber: 8.25 GHz effective absorption bandwidth (X+Ku) @ 1.7 mm thick [ref:fesibccrx-broadband].
- FePCB metallic glass / graphene flakes: −45.3 dB @ 12.6 GHz, EAB 5.4 GHz [ref:fepcb-graphene-2016].
- FeSiBNbCu glass-covered amorphous wires: complex μ_r(ω) and ε_r(ω) measured 6–18 GHz [ref:fesibnbcu-wires].
- Fe-Si-B SMC natural ferromagnetic resonance ≈ 1.87 GHz; FeSiB/Ni-Zn ferrite μ_r 6–9 with loss tangent 0.20–0.44 at 0.5–1 GHz [ref:fesib-fmr].

**The Fe-based BMG / amorphous-ribbon (Metglas) community owns the GHz-magnetic-loss regime**; the mechanism is natural ferromagnetic resonance + interfacial polarization + eddy losses suppressed by ~3× higher resistivity vs. crystalline counterparts [ref:metglas-faq] [ref:greer-1995]. There is no public GHz characterization of the *Be-bearing Vitreloy* family the user originally proposed — Vitreloy is studied for mechanics, not for magnetics. **Pd₄₀Ni₄₀P₂₀ likewise has no GHz characterization in our search.**

## 2. Frequency-selective surfaces (FSS), high-impedance surfaces, metamaterial cloak

- Munk *Frequency Selective Surfaces: Theory and Design* (Wiley, 2000) is the foundational text [ref:munk-2000-fss-book]. Periodic Method of Moments + Chapter 9's "Circuit Analog Absorbers" are the direct ancestor of any patterned-PEC GWC wall.
- Pendry's 1999 SRR + Schurig et al. 2006 microwave cloak (*Science* 314, 977) realized first metamaterial cloak at ~8.5 GHz using SRR + Rogers Duroid substrate [ref:pendry-1999-srr] [ref:schurig-2006-cloak]. This is the canonical demonstration that an FSS array can synthesize an arbitrary spatial profile of (ε, μ).
- Sievenpiper 1999 mushroom EBG / high-impedance surface [ref:sievenpiper-1999]: array of vias + capacitive top patches, AC-blocking forbidden band, surface-wave suppression. Direct ancestor of any "patterned PEC" GWC wall idea — established 27 years.
- Complementary SRR (CSRR) + substrate-integrated waveguide (SIW) is the modern miniaturized form; CSRR-loaded SIW filters at 6.8 / 10.3 GHz with ≤2 dB IL [ref:csrr-siw].

## 3. Plasmonics (Maier text + MIM waveguide)

Maier *Plasmonics: Fundamentals and Applications* (Springer, 2007) is the canonical reference [ref:maier-2007-plasmonics]. SPP at metal–dielectric interface; MIM waveguides confine fields to sub-wavelength scales. **Frequency mismatch with our band:** SPP literature lives at IR/optical (~100s of THz). Spoof-SPP / designer plasmons are the GHz-down equivalent (Pendry et al. 2004). For GWC at 0.3–30 GHz, MIM-style sub-wavelength confinement requires *spoof* implementation; the user's "metallic-glass internal network" is not a spoof-SPP geometry as currently described. Flag for future thought, not load-bearing.

## 4. Plasma electronics — PDP heritage + reconfigurable plasma metasurfaces

- PDP heritage: front + back glass, Ne+10–15% Xe noble gas mixture, MgO protective dielectric layer ~500 nm, dielectric layer 20–40 µm, AC-driven ~kHz [ref:pdp-mikoshiba]. The architecture the user is invoking exists at industrial scale and was the substrate for ~$30B/yr market (until LCD overtook it). **The materials stack is mature: glass + MgO surface protection + low-pressure Ne/Xe at ~kHz.** Stepping it to GHz is the open piece.
- *Direct GHz prior art:* plasma-cylinder reconfigurable metasurfaces, Drude permittivity model, ε_r tunable via plasma source — full transmission via Kerker condition co-excitation [ref:plasma-metasurface-prresearch-2025] [ref:barbuto-2025-plasma-tubes] [ref:plasma-reconfigurable-2025-gec]. Plasma reflectors switchable on/off, low RCS when off [ref:plasma-antennas-intechopen]. **This is a live, peer-reviewed research field as of 2025.** Our JJ-Wall-Plasma test sits inside this active community, not in white space.
- Cold-plasma diagnostic: hairpin / cutoff resonator probes for n_e measurement, Drude with electron-neutral collision [ref:hairpin-resonator] [ref:cutoff-probe-2024] — these provide a route to *measure* an in-cavity plasma's effective ε_r in situ.

## 5. Composite EM materials — Maxwell-Garnett vs Bruggeman

- Maxwell-Garnett (host + dilute spherical inclusions, no resonance assumed) vs Bruggeman (self-consistent, all phases symmetric). MG fails near plasmonic resonance / percolation; Bruggeman handles the dense / coupled regime [ref:emt-wiki] [ref:emt-review-2023] [ref:em-composites-jap-2022]. **Direct relevance to GWC composite chamber:** if metallic-glass volume fraction in the composite is dilute (say <20%), MG is appropriate. If it's a percolating internal network (which is the user's framing), Bruggeman is the right model and we should expect resonance red-shifts and Fano-type spectral features purely from the homogenization — *not* from any cipher-derived geometry. This is a confounder we need to handle in JJ-Wall-σ post-processing.

## 6. Metamaterial absorbers

Landy et al. 2008, *PRL* 100, 207402 — first "perfect metamaterial absorber": ERR + cut-wire dual-resonator, dielectric-separated FR-4 substrate, 88% experimental absorption @ 11.5 GHz, FWHM ~4% (narrowband by design) [ref:landy-2008]. Subsequent broadband variants reach decade bandwidths via multilayer FSS / circuit-analog [ref:circuit-analog-absorber-review].

## 7. Switchable / dynamic metamaterials

- VO₂ insulator-to-metal transition at ~340 K, sub-ps electrical/optical/thermal switching. Metasurface dynamically tuned from broadband absorber (97.2% in 0.535–1.3 THz) to >80% reflector by VO₂ phase state [ref:vo2-thz-metasurface-natsr-2019]. **VO₂ literature is dominated by THz, not 0.3–30 GHz.**
- Graphene-tuned: absorbance 80%→50% over 5–31 GHz via Fermi-level bias; >90% absorption 5–8 GHz at E_F=0.5 eV [ref:graphene-tunable-microwave].
- MEMS-cantilever SRR: stress-induced cantilever capacitance modulation, mm-wave tunable absorber [ref:mems-tunable-mmwave-2022].

## 8. Composite frame + internal absorber RAM (the closest established analog)

- C-RAM HC honeycomb absorbers (Cuming, Laird): Nomex/phenolic or fiberglass honeycomb core + lossy coating. Thermal-conversion of EM into heat. Anechoic-chamber industry workhorse [ref:cuming-cram-hc] [ref:laird-rfhc].
- Conductive-coated honeycomb 3D-printed: >90% absorption 5.65–40 GHz, 6 mm thick [ref:honeycomb-3dprint].
- CNT/CB/PU + aramid honeycomb: EAB (RL<−10 dB) of 15.5 GHz [ref:honeycomb-cnt-pu].
- FSS-enhanced composite honeycomb absorber (2024) — explicit FSS layer + honeycomb core [ref:fss-honeycomb-2024].

---

# Composite chamber: closest prior art

Eckert (TU Dresden) BMG composites — flagged in `[ref:eckert-bmg-composites]` — are **not** what the user is proposing. Eckert's work is about *in-situ* dendrites or β-Ti precipitates inside a BMG matrix to add tensile ductility. The user is proposing the inverse: a **crystalline outer frame** with an **amorphous inner network**.

The closer prior art is Hofmann's metal-frame-reinforced BMG and Wang's Ti6Al4V-honeycomb / Zr-BMG composite (2019, *Materials Research Letters*) [ref:metal-frame-bmg-mrl-2019]: monolithic Zr-BMG K_IC ≈ 80 MPa·m^(1/2), bending strength 780 MPa → with a Ti6Al4V honeycomb frame infiltrated by BMG, K_IC jumps to **213 MPa·m^(1/2)** (170% improvement) and bending strength to ~1030 MPa. **This is structurally identical to the user's proposal**, except every paper is mechanical — not a single GHz / EMI characterization in the cited literature.

Combined with the C-RAM HC / Laird RFHC honeycomb-absorber line, the **architecture is well-established** at the mechanical and at the RAM-absorber levels. The **GHz electromagnetic characterization of metal-frame + BMG-infill is the open territory**.

So: the user's idea is **not isomorphic** to RAM honeycomb absorbers in *intent* (RAM dissipates as heat; GWC concentrates resonance) — but the **fabrication architecture is essentially borrowed from RAM-honeycomb / metal-frame-BMG-composite established work**. We get to skip the manufacturability question. We still own the design-space question of *what frame geometry + what BMG composition resonates for GWC compute purposes*.

---

# Claim/technique mapping table

| Our material proposal | Relevant prior art | What it shows | Implication for GWC |
|---|---|---|---|
| Crystalline metal frame + BMG internal network ("super resonant chamber") | Hofmann / Wang Ti6Al4V-honeycomb + Zr-BMG (2019) [ref:metal-frame-bmg-mrl-2019] | 170% K_IC improvement; manufacturable; mechanical only | **SUPPORTS** fabrication; **GENUINELY NOVEL** for GHz EM purposes |
| Composite chamber as broadband absorber | Cuming C-RAM HC, Laird RFHC, FSS-honeycomb [ref:cuming-cram-hc] [ref:fss-honeycomb-2024] | EAB 15+ GHz, 6 mm, narrow-Q heating mode | **REFUTES** if we want narrow-Q resonance; that mode is *opposite* to RAM |
| Vitreloy-1 BMG wall, σ ≈ 5.7×10⁵ S/m | DC resistivity ~1756 nΩ·m [ref:wang-bmg-conductivity-2007] | σ ~ 1/100 of Cu but well above [1e3, 1e4] S/m | **SETTLES** that JJ-Wall-σ sweet-spot at [1e3, 1e4] is ~50–500× *below* Vitreloy. Either expand sweep upper bound to ~10⁶ S/m or pick a different family (Fe-based BMG with intentional dielectric loading falls in a similar range, slightly lower) |
| Fe-based BMG (FeSiBPC, FePCB) for GWC walls | [ref:fesibpc-microwave-2020] [ref:fepcb-graphene-2016] | Strong magnetic loss at 8–13 GHz, EAB 5–8 GHz | **REFUTES** Fe-BMG as low-loss wall; **SUPPORTS** as deliberately-lossy floor / Q-spoiler |
| Glass-plasma-glass dynamic wall (JJ-Wall-Plasma) | Plasma-cylinder reconfigurable metasurface 2025 [ref:plasma-metasurface-prresearch-2025] [ref:barbuto-2025-plasma-tubes] | Drude-tunable ε_r via plasma source; switchable on/off | **SUPPORTS** the architecture; **NOVEL** in *coupling to a shaped resonant cavity* — the published work is metasurface arrays in free space, not cavity walls |
| Patterned PEC FSS wall (JJ-Wall-FSS) | Munk 2000; Pendry 1999 SRR; Sievenpiper 1999 EBG; Schurig 2006 cloak [ref:munk-2000-fss-book] [ref:sievenpiper-1999] [ref:schurig-2006-cloak] | Mature; FSS can synthesize arbitrary (ε, μ) spatial profile | **SETTLES** that the *technique* works; **NOVEL** is the *cipher-derived FSS pattern* |
| Effective-medium readout of composite | Maxwell-Garnett / Bruggeman [ref:emt-review-2023] [ref:em-composites-jap-2022] | Resonance red-shifts and Fano features arise from homogenization alone | **SETTLES** confounder: GWC must distinguish geometric-cipher resonance from EMT artifact in JJ-Wall-σ post-processing |
| Switchable VO₂ wall | VO₂ metasurface [ref:vo2-thz-metasurface-natsr-2019] | Sub-ps switching; THz-dominant literature | **GENUINELY NOVEL** at our 0.3–30 GHz band — VO₂ work is mostly THz |
| Graphene bias-tuned wall | [ref:graphene-tunable-microwave] | 5–31 GHz bias-tunable absorbance | Direct competitor to JJ-Wall-Plasma — simpler, no gas handling, established |

---

# Where established materials science settles design choices

1. **σ ceiling for "lossy but not absorbent" walls:** ~10⁶ S/m (Vitreloy-class BMG). Below this, magnetic-loss + interfacial polarization dominates. Above this, eddy-current loss takes over. The JJ-Wall-σ pre-registered sweep [1e3, 1e4] S/m is **deeply lossy regime** — closer to ITO / conductive polymer than to BMG. We should either (a) reframe the σ sweep as "deliberately-lossy floor wall" rather than "BMG-class wall," or (b) expand the upper bound to 10⁶–10⁷ S/m to cover the BMG regime properly.
2. **BMG T_g constraints:** Vitreloy 1 T_g ≈ 623 K; Mo-based BMG up to 1048 K [ref:inoue-takeuchi-2005]. Operating-temperature ceilings for the chamber are well-known. No surprises.
3. **Skin depth at 1 GHz, pure Cu:** ~2.1 µm. For Vitreloy-class BMG (σ ~ 100× lower): δ ~ 21 µm at 1 GHz, scaling as σ^(-1/2). **Wall coatings need to be ~3–5× skin depth for full opacity** → ~60–100 µm BMG coating @ 1 GHz, ~10 µm @ 30 GHz. Within thermal-spray / electrodeposition reach.
4. **PDP architecture:** glass + 500 nm MgO + 20–40 µm dielectric + Ne/Xe gas is the proven stack for plasma-in-cavity at industrial scale. We do not need to reinvent the substrate.
5. **Effective-medium ceilings:** for any composite with metallic inclusions >~10% by volume in a dielectric matrix, percolation effects dominate and the composite stops being well-described by Maxwell-Garnett. Bruggeman is mandatory above this fraction.

---

# What is genuinely novel about our composite proposal

After this survey, three claims survive as actual white space:

1. **Cipher-geometry-driven internal network topology** — Hofmann's frame is a generic honeycomb / capillary array; the user's proposal is to use one of the GWC-validated archetypes ({7}-prism, 120-cell, bicone) as the geometric template for the *internal* BMG network. No paper in this survey does this.
2. **Coupling a BMG composite chamber to a coherent drive at the prism-7fold lock frequency (`bw_lock_cv ~ 2.8%`).** All BMG microwave-absorption literature uses incoherent broadband drive (network analyzer S₁₁ sweep). Coherent drive at the chamber's eigenmode is the GWC contribution.
3. **Glass-plasma-glass dynamic wall integrated with a shaped-cavity resonator.** Plasma-cylinder metasurfaces (2025) sit in *free space*; PDP architecture is a *display* not a resonator. The integration of PDP heritage into a GWC-shaped resonant cavity for switchable mode coupling is — based on this survey — not yet published.

Items 1 and 3 are patentable directions if validated; item 2 is a measurement protocol, not a patent.

---

# Engineering risks the literature flags

1. **BMG surface oxidation.** Zr-based BMG forms a 940 nm ZrO₂-rich passivation film at 593 K [ref:bmg-oxidation-corrosion-2011] [ref:bmg-oxidation-xps-2008]. Beneficial for chemical durability, **but a 940 nm ZrO₂ layer is a 940 nm dielectric on top of a finite-σ conductor — at 30 GHz this is ~λ/300 thick, electrically thin, but it shifts ε_r at the surface and we will see it as a small frequency offset in JJ-Wall-σ. Must be calibrated, not assumed away.**
2. **BMG conductivity is well above the JJ-Wall-σ sweep range.** Either expand sweep or relabel.
3. **Plasma frequency drift.** Cold-plasma ω_p depends on n_e, which drifts with chamber pressure, gas purity, electrode age, temperature. For GHz operation requiring stable Drude wall, n_e stability of <1% is needed, which requires actively controlled pressure + density feedback (cutoff-probe diagnostics) [ref:cutoff-probe-2024] [ref:hairpin-resonator]. Non-trivial engineering.
4. **Effective-medium artifacts mistaken for cipher resonance.** Bruggeman homogenization alone produces red-shifts and Fano features. Post-processing of JJ-Wall-σ must subtract the Bruggeman-predicted spectrum before claiming cipher signal.
5. **Beryllium toxicity in Vitreloy 1.** Be₂₂.₅ is the workhorse composition but Be is a regulated carcinogen. Pd₄₀Ni₄₀P₂₀ is the safer alternative — but Pd is expensive (~$30/g). Cu-Zr-Al BMGs are the cost-and-safety compromise but with reduced GFA.
6. **BMG internal networks at scale.** Casting a structured metallic-glass network inside a metal frame requires either (a) thermoplastic forming above T_g [ref:schroers-thermoplastic-bmg], or (b) infiltration of molten BMG into the frame (Wang 2019). Both are established but neither is cheap or fast.

---

# Sources

External literature pulled in this finding doc. New entries are flagged for `BIBLIOGRAPHY.md` below.

Existing slugs reused: `[ref:greer-1995]`, `[ref:johnson-1999]`, `[ref:inoue-acta-2000]`, `[ref:inoue-takeuchi-2005]`, `[ref:eckert-bmg-composites]`, `[ref:schroers-thermoplastic-bmg]`, `[ref:klement-willens-duwez-1960]`, `[ref:falk-langer-stz]`, `[ref:gwc-test-jj-comprehensive-2026-05-13]`, `[ref:gwc-test-jj-prism-extended-2026-05-14]`.

Internal cross-refs: `gotcha_zip_symlinks_website`, `project_glass_plasma_coupling_node`, `project_plasma_phasing_geometric_nudging`, `project_internal_geometry_discovery`.

---

## To add to BIBLIOGRAPHY.md

### [ref:munk-2000-fss-book]
- Citation: Munk, B.A., *Frequency Selective Surfaces: Theory and Design* (Wiley, 2000).
- Type: book
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Periodic Method of Moments. Ch. 9 = Circuit Analog Absorbers. The foundational reference for any patterned-PEC GWC wall design.

### [ref:pendry-1999-srr]
- Citation: Pendry, J.B., Holden, A.J., Robbins, D.J. & Stewart, W.J., "Magnetism from Conductors and Enhanced Nonlinear Phenomena," *IEEE Trans. Microw. Theory Tech.* 47, 2075 (1999).
- Type: paper (foundational)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Original split-ring resonator → negative permeability proposal. Direct ancestor of all metamaterial-cloak SRR work.

### [ref:schurig-2006-cloak]
- Citation: Schurig, D., Mock, J.J., Justice, B.J., Cummer, S.A., Pendry, J.B., Starr, A.F. & Smith, D.R., "Metamaterial Electromagnetic Cloak at Microwave Frequencies," *Science* 314, 977 (2006).
- Type: paper (foundational)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: First experimental microwave cloak, ~8.5 GHz, SRR + Rogers Duroid. Demonstrates FSS arrays can synthesize arbitrary (ε, μ) spatial profile.

### [ref:sievenpiper-1999]
- Citation: Sievenpiper, D., Zhang, L., Broas, R.F.J., Alexopolous, N.G. & Yablonovitch, E., "High-Impedance Electromagnetic Surfaces with a Forbidden Frequency Band," *IEEE Trans. Microw. Theory Tech.* 47, 2059 (1999).
- Type: paper (foundational)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Mushroom EBG / high-impedance ground plane. AC-blocking forbidden band. Direct ancestor of patterned-PEC GWC wall.

### [ref:landy-2008]
- Citation: Landy, N.I., Sajuyigbe, S., Mock, J.J., Smith, D.R. & Padilla, W.J., "Perfect Metamaterial Absorber," *Phys. Rev. Lett.* 100, 207402 (2008).
- Type: paper (foundational)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: First "perfect" MM absorber. ERR + cut-wire dual-resonator, 88% experimental absorption @ 11.5 GHz, FWHM 4%. Narrowband-by-design comparison point for GWC's high-Q resonance mode.

### [ref:maier-2007-plasmonics]
- Citation: Maier, S.A., *Plasmonics: Fundamentals and Applications* (Springer, 2007).
- Type: book
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Canonical plasmonics text. SPP at metal–dielectric interface, MIM waveguides. Native band IR/optical; spoof-SPP needed for GHz adaptation.

### [ref:vo2-thz-metasurface-natsr-2019]
- Citation: Liu, M., Plum, E., Li, H. et al., "Switchable Multifunctional Terahertz Metasurfaces Employing Vanadium Dioxide," *Sci. Rep.* 9, 4187 (2019).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: VO₂ insulator-to-metal switching, broadband absorber→reflector tuning 0.535–1.3 THz. Establishes VO₂ as canonical phase-change MM material at THz.

### [ref:graphene-tunable-microwave]
- Citation: Multiple sources: Frontiers in Physics 8:303 (2020); J. Appl. Phys. 135, 043103 (2024).
- Type: concept-line (graphene tunable absorber)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Bias-tunable graphene absorber, 5–31 GHz tuning, >90% absorption 5–8 GHz at E_F=0.5 eV. Direct competitor to JJ-Wall-Plasma.

### [ref:mems-tunable-mmwave-2022]
- Citation: MEMS-actuated SRR mm-wave tunable absorber (Sensors / various 2022).
- Type: concept-line
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Stress-induced MEMS cantilever capacitive modulation of SRR.

### [ref:cuming-cram-hc]
- Citation: Cuming Microwave C-RAM HC honeycomb absorber series (Nomex/phenolic + lossy coating).
- Type: industrial datasheet / product
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Established RAM honeycomb-absorber architecture. Closest fabrication analog to the user's composite-chamber proposal.

### [ref:laird-rfhc]
- Citation: Laird RFHC treated honeycomb-core absorbers.
- Type: industrial datasheet / product
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Same as Cuming line; alternate vendor.

### [ref:honeycomb-3dprint]
- Citation: 3D-printed honeycomb skeleton + carbon-fiber/CNT/resin coating, >90% absorption 5.65–40 GHz, 6 mm thick. (Composite Structures 2020 / similar.)
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:honeycomb-cnt-pu]
- Citation: CNT/CB/PU + aramid honeycomb composite absorber, EAB 15.5 GHz.
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:fss-honeycomb-2024]
- Citation: Novel FSS-Enhanced Composite Honeycomb Absorber, *Polymers* 16(23), 3312 (2024).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Explicit FSS layer + honeycomb core — closest published architecture to GWC composite-chamber-with-patterned-PEC-wall.

### [ref:metal-frame-bmg-mrl-2019]
- Citation: Wang, X. et al., "Metal Frame Reinforced Bulk Metallic Glass Composites," *Materials Research Letters* 8(2), 60–66 (2019/2020). DOI 10.1080/21663831.2019.1695684.
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: **Closest published architecture to the user's composite-chamber proposal.** Ti6Al4V honeycomb frame infiltrated by Zr-BMG; K_IC 80→213 MPa·m^(1/2) (170% improvement); bending strength 780→1030 MPa. **Mechanical only — zero EM characterization.** GWC's GHz characterization is the white space.

### [ref:fesibpc-microwave-2020]
- Citation: Fe-Si-B-P-C glassy powders microwave absorption under chemical corrosion, *J. Non-Cryst. Solids* 547, 120304 (2020).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: RL −68.9 dB @ 8.88 GHz, 2.6 mm. Mild corrosion enhances loss via interfacial polarization.

### [ref:fesibccrx-broadband]
- Citation: FeSiBCCrx (x=1.3) absorber, EAB 8.25 GHz @ 1.7 mm thick, X+Ku band.
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:fepcb-graphene-2016]
- Citation: Flake-shaped FePCB metallic glass / graphene composites, *Composites Part A* 81, 31–37 (2016). RL −45.3 dB @ 12.6 GHz.
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:fesibnbcu-wires]
- Citation: Microwave absorption properties of FeSiBNbCu glass-covered amorphous wires, *Rare Metal Materials and Engineering* (2014).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: μ_r(ω), ε_r(ω) measured 6–18 GHz.

### [ref:fesib-fmr]
- Citation: FeSiB SMC natural ferromagnetic resonance ~1.87 GHz; FeSiB/Ni-Zn ferrite composite, *J. Alloys Compd.* (2021).
- Type: concept-line
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Anchors GHz μ_r(ω) baseline for Fe-based amorphous magnets.

### [ref:metglas-faq]
- Citation: Metglas Inc. (Proterial) datasheets and FAQ.
- Type: industrial datasheet
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Commercial amorphous-ribbon source. ~3× higher resistivity vs crystalline counterpart, low-loss soft magnetic.

### [ref:wang-bmg-conductivity-2007]
- Citation: Wang, G. et al., "Electrical Conductivity of a Bulk Metallic Glass Composite," *Appl. Phys. Lett.* 91, 154101 (2007).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Anchors Vitreloy-class σ ≈ 5.7 × 10⁵ S/m. Critical calibration for JJ-Wall-σ sweep range.

### [ref:amorphous-metal-wikipedia]
- Citation: Wikipedia, "Amorphous metal" / "Metglas".
- Type: reference (not peer-reviewed)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Used for cross-checking BMG conductivity-of-molten-metal claim. Verify against [ref:wang-bmg-conductivity-2007] before citing in publications.

### [ref:bmg-oxidation-corrosion-2011]
- Citation: "The effect of oxidation on the corrosion resistance and mechanical properties of a Zr-based metallic glass," *Corrosion Science* (2011).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Zr-BMG oxidation kinetics, two-stage rate law 433/593 K, 940 nm ZrO₂-enriched film.

### [ref:bmg-oxidation-xps-2008]
- Citation: "XPS study of the initial oxidation of the bulk metallic glass Zr46.75Ti8.25Cu7.5Ni10Be27.5," *J. Mater. Sci.* (2008).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:csrr-siw]
- Citation: Multiple — CSRR-loaded SIW filters (Microw. Opt. Tech. Lett. 2008; Micromachines 2026).
- Type: concept-line
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Modern miniaturized FSS / metamaterial filter realization. CSRR + SIW = compact ~6.8/10.3 GHz filter, ≤2 dB IL.

### [ref:emt-wiki]
- Citation: Wikipedia, "Effective medium approximations."
- Type: reference
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: MG vs Bruggeman summary. Verify against textbook source before publication.

### [ref:emt-review-2023]
- Citation: "A comprehensive review on effective medium theories to find effective dielectric constant of composites," *J. Electromagn. Waves Appl.* 37, 2 (2023).
- Type: paper (review)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:em-composites-jap-2022]
- Citation: "Electromagnetic composites: From effective medium theories to metamaterials," *J. Appl. Phys.* 132, 101101 (2022).
- Type: paper (review)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:circuit-analog-absorber-review]
- Citation: "Design and analysis of a multi-layer circuit absorber with ultra-wideband and polarization insensitivity," *Sci. Rep.* (2025).
- Type: paper (modern review/design)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Modern ultra-wideband CA absorber design. Successor of Munk Ch. 9.

### [ref:pdp-mikoshiba]
- Citation: Mikoshiba, S., "Plasma Display Panel (PDP)," in *Handbook of Display Industry* (Wiley); plus Boeuf, J.P., "Plasma display panels: physics, recent developments and key issues," *J. Phys. D: Appl. Phys.* 36 (2003).
- Type: book chapter + review paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: PDP heritage architecture: glass + 500 nm MgO + 20–40 µm dielectric + Ne/Xe noble gas. Mature, industrial-scale. Substrate for any GWC glass-plasma-glass wall.

### [ref:plasma-metasurface-prresearch-2025]
- Citation: "Reconfigurable metasurface based on plasma cylinders," *Phys. Rev. Research* 7, 013287 (2025).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: **Direct, current prior art for JJ-Wall-Plasma.** Drude-like plasma scatterers, tunable ε_r via plasma source.

### [ref:barbuto-2025-plasma-tubes]
- Citation: Barbuto, M. et al., "Modeling and Characterization of Plasma Tubes as Building Blocks for Reconfigurable and Programmable Metasurfaces," *Adv. Electron. Mater.* (2025) 2500605.
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:plasma-reconfigurable-2025-gec]
- Citation: "Plasma-Based Metastructures for Reconfigurable Microwave Devices," 78th Annual Gaseous Electronics Conference (2025).
- Type: conference
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:plasma-antennas-intechopen]
- Citation: "Reconfigurable Antennas Based on Plasma Reflectors and Cylindrical Slotted Waveguide," IntechOpen chapter.
- Type: book chapter
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:hairpin-resonator]
- Citation: "Electron Density Measurement with Hairpin Resonator in Low Pressure Plasma," arXiv:1812.11457.
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Diagnostic technique for in-situ n_e measurement; required for stable JJ-Wall-Plasma operation.

### [ref:cutoff-probe-2024]
- Citation: "Measurement of electron density in high-pressure plasma using a microwave cutoff probe," *J. Appl. Phys.* 136, 243301 (2024).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

---

# Wrap-up notes for next session

- **Closest established analogue to the composite chamber:** Wang 2019 Ti6Al4V honeycomb + Zr-BMG composite (mechanical only) **+** Cuming/Laird C-RAM HC + FSS-honeycomb absorbers (RAM only). The fabrication architecture is established; the *narrow-Q resonance use case* is the white space.
- **Biggest engineering risk:** BMG conductivity sits at ~5.7 × 10⁵ S/m, **50–500× above** the JJ-Wall-σ pre-registered sweep upper limit (1e4 S/m). The sweep range needs to be either expanded to 10⁶–10⁷ S/m or the test relabeled as "deliberately-lossy floor wall" rather than "BMG-class wall." If we don't fix this, JJ-Wall-σ won't actually probe the BMG operating point we care about.
- **Bruggeman / Maxwell-Garnett confounder:** any composite wall analysis at >10% metal-inclusion volume fraction must subtract the EMT-predicted spectrum before claiming cipher-derived resonance. Otherwise we will see Fano features and red-shifts that are pure homogenization artifacts.
- **JJ-Wall-Plasma sits in an active 2025 research field**, not in white space. Our distinguishing contribution must be the *coupling to a shaped resonant cavity*, not the plasma-Drude-wall concept itself.
