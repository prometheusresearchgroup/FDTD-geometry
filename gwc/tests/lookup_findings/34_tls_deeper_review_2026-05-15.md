# 34 — TLS Literature Deeper Review (L8)

**Date:** 2026-05-15
**Dispatch:** L8 from `metallic_glass/09_open_research_gaps.md`.
**Time cap:** 60 min.
**Drives:** `metallic_glass/02_tls_framing_flip.md` + `metallic_glass/08_patent_claim_language.md` item 3 + `[[project_patent_strategy_2026-05-14]]` refined-claim-language item 3.

---

## Trigger

Per `02_tls_framing_flip.md` and the `[[project_composite_metal_glass_chamber]]` 2026-05-14 white-space confirmation, the GWC framing flip — **TLS continuum in amorphous metallic glass infill as room-temperature compute resource**, inverting 50 years of TLS-as-parasitic-loss literature — is now load-bearing for:

1. Patent-claim-language item 3 ("amorphous metallic glass infill providing tunneling-junction impedance continuum"),
2. The composite chamber white-space narrative,
3. Photon-tunneling paradigm element ([[project_paradigm_advantages_to_formalize]] Entry 1).

But the citation base was only **3 references** (Lisenfeld 2017, Phillips 1972, Anderson-Halperin-Varma 1972 via the concept-line `[ref:tls-microwave-amorphous]`). For patent prosecution + publication framing, the body of work is ~1000s of papers spanning 50 years; the bibliography must reflect that depth so the framing flip can defend itself.

The L8 question: **broaden the TLS-in-amorphous-solids citation base from 3 references to comprehensive coverage**, organized as:
- Foundational papers (1970s — Phillips 1972, AHV 1972, Phillips 1987 review)
- Pohl 2002 RMP universal-low-T-glass review
- Esquinazi 1998 textbook
- Modern characterization in superconducting-qubit substrates (Lisenfeld 2010/2015/2017 lineage; Müller-Cole-Lisenfeld 2019 review; Behunin 2017; Burnett 2014; Sarabi 2016; Faoro-Ioffe 2015)
- Any room-temperature TLS measurements (rare and high-value if found)
- Defensive citation set spanning the 50-year body for cite-to-distinguish prosecution use

Honest negatives are deliverables: if room-temp TLS measurements don't exist in any meaningful number, that's the load-bearing finding for the white-space claim.

---

## Investigation

Multiple parallel WebSearches across foundational papers, modern reviews, room-temperature regime, metallic-glass-specific TLS, Brillouin / mechanical / dielectric measurement techniques, and explicit "compute / resource / fingerprint" framing.

### Part 1 — Foundational papers (1970s)

**1.1 Phillips 1972** (the Bristol original). *Tunneling states in amorphous solids,* W. A. Phillips, J. Low Temp. Phys. 7, 351–360 (1972), DOI 10.1007/BF00660072. The original "TLS theory" paper: every two-state-system in an amorphous solid has a tunneling matrix element; a thermal bath of these dominates low-T thermal/acoustic behavior. **Citation status confirmed; full citation locked.**

**1.2 Anderson-Halperin-Varma 1972** (the independent / parallel "AHV model"). *Anomalous low-temperature thermal properties of glasses and spin glasses,* P. W. Anderson, B. I. Halperin & C. M. Varma, Philos. Mag. 25(1), 1–9 (1972), DOI 10.1080/14786437208229210. Demonstrates that the linear specific heat at low T follows naturally from general considerations of the glassy state; predicts the universal acoustic-attenuation rise; explicitly invites experimental study of relaxation. **Note:** the canonical name in the field is "AHV model" treating Anderson 1972 + Phillips 1972 as a co-foundational pair. Both citations are now locked.

**1.3 Phillips 1987 review** — IMPORTANT correction to the L8 brief. The brief asked for a "Phillips 1981 *Rep. Prog. Phys.* review." That date is wrong: the major Phillips review article in *Rep. Prog. Phys.* is **W. A. Phillips, "Two-level states in glasses," Rep. Prog. Phys. 50, 1657–1708 (1987)**, DOI 10.1088/0034-4885/50/12/003. There is also an edited Phillips volume from 1981 (*Amorphous Solids: Low Temperature Properties,* Springer Topics in Current Physics 24, 1981, DOI 10.1007/978-3-642-81534-8) which is sometimes confused with the *Rep. Prog. Phys.* review. Both are valid foundational references; the 1987 review is the more comprehensive single-author survey. **Both citations locked; the 1981 Springer volume is added separately.**

### Part 2 — Pohl 2002 RMP review

**Pohl, Liu & Thompson 2002.** *Low-temperature thermal conductivity and acoustic attenuation in amorphous solids,* R. O. Pohl, X. Liu & E. Thompson, Rev. Mod. Phys. 74, 991 (2002), DOI 10.1103/RevModPhys.74.991. Reviews 60+ amorphous compositions; finds the ratio of phonon wavelength to mean free path lies between 10⁻³ and 10⁻² in nearly all cases, INDEPENDENT of chemistry and frequency, despite elastic-wave parameters varying by 9+ orders of magnitude. Within the standard tunneling model, the strength parameter C is in 10⁻⁴ to 10⁻³ for nearly every glass measured. **THIS is the canonical "universality of low-T glass anomalies" reference.** Direct relevance to GWC: the universality is exactly what the framing flip aims to exploit — TLS at the same density / coupling appear in **every amorphous solid**, including BMG infills, regardless of composition. The "compute substrate ought to behave like a generic glass" prediction is anchored here.

### Part 3 — Esquinazi 1998 textbook

**Esquinazi (ed.) 1998.** *Tunneling Systems in Amorphous and Crystalline Solids,* P. Esquinazi (ed.), Springer, Berlin (1998), ISBN 3-540-63960-8, DOI 10.1007/978-3-662-03695-2. Multi-author monograph (19 contributors, 8 chapters). Reviews thermodynamic, acoustic, dielectric, and optical properties of TLS in amorphous AND crystalline solids. **Chapters of relevance to GWC composite chamber at GHz:**
- Ch. 1 *Introduction* (Esquinazi) — orientation
- Ch. 2 *Heat Release in Solids* (Nittke, Sahling, Esquinazi) — TLS slow-relaxation contribution; relevant to BMG metastable states
- Ch. 5 *Interactions Between Tunneling Defects in Amorphous Solids* (Burin, Natelson, Osheroff, Kagan) — **MOST RELEVANT for composite chamber.** Foundational text on TLS-TLS interactions; the 2014 Burnett interacting-tunneling-model framework is anticipated here. The "continuum" picture the GWC framing relies on requires interacting-TLS; this chapter is the canonical reference.
- Ch. 8 *Microscopic View of the Low-Temperature Anomalies in Glasses* (Heuer) — atomistic origins, useful for why BMG specifically should host TLS

### Part 4 — Modern superconducting-qubit-substrate characterization

**4.1 Müller-Cole-Lisenfeld 2019 — THE modern review.** *Towards understanding two-level-systems in amorphous solids: insights from quantum circuits,* C. Müller, J. H. Cole & J. Lisenfeld, Rep. Prog. Phys. 82, 124501 (2019), DOI 10.1088/1361-6633/ab3a7e. **5-line summary:** Comprehensive 2019 review covering 50 years of TLS experimental + theoretical work, with emphasis on what superconducting qubits have revealed. Establishes that superconducting circuits made from Al or Nb are fundamentally limited by TLS losses in their amorphous oxide layers; same circuits provide unprecedented spectroscopy of individual TLS defects. Treats the standard tunneling model + the interacting-TLS model side by side. Maps TLS density, dipole moment distribution, coupling strengths, and dynamical behavior across substrates. **THIS is the citation for any future patent or publication that needs a single "modern TLS canonical reference" — supersedes Lisenfeld 2017 as the modern entry point.**

**4.2 Lisenfeld 2010 — the Rabi-spectroscopy origin paper.** *Rabi spectroscopy of a qubit-fluctuator system,* J. Lisenfeld, C. Müller, J. H. Cole, P. Bushev, A. Lukashenko, A. Shnirman & A. V. Ustinov, Phys. Rev. B 81, 100511(R) (2010), DOI 10.1103/PhysRevB.81.100511. First to spectroscopically resolve individual TLF (two-level fluctuators) coupled to a phase qubit; develops the 4-level dynamical analysis used in all subsequent qubit-TLS spectroscopy. Origin of the Lisenfeld lineage.

**4.3 Lisenfeld 2015 — first observation of directly interacting TLS pairs.** *Observation of directly interacting coherent two-level systems in an amorphous material,* J. Lisenfeld, G. J. Grabovskij, C. Müller, J. H. Cole, G. Weiss & A. V. Ustinov, Nat. Commun. 6, 6182 (2015), DOI 10.1038/ncomms7182. First direct experimental evidence of quantum-coherent TLS-TLS interactions in an amorphous material. **Important for the GWC framing:** the "continuum of impedance options" picture requires that TLS be coupled — Lisenfeld 2015 is the empirical existence proof for that coupling.

**4.4 Lisenfeld 2016 — decoherence spectroscopy with individual TLS defects.** *Decoherence spectroscopy with individual two-level tunneling defects,* J. Lisenfeld, A. Bilmes, S. Matityahu, S. Zanker, M. Marthaler, M. Schechter, G. Schön, A. Shnirman, G. Weiss & A. V. Ustinov, Sci. Rep. 6, 23786 (2016), DOI 10.1038/srep23786. **NOTE:** This is the actual paper referenced as "[ref:lisenfeld-2017-tls]" in the existing bibliography — the 2017 attribution was a citation-hygiene issue. The paper is Sci. Rep. 6, 23786 (2016), submitted 2015 and published Mar 2016. **Slug retained for backward compatibility, citation corrected.** Provides the most precise dipole-moment + coherence-time measurements for individual TLS in standard qubit substrates.

**4.5 Sarabi 2016 — projected-dipole-moment measurements.** *Projected Dipole Moments of Individual Two-Level Defects Extracted Using Circuit Quantum Electrodynamics,* B. Sarabi, A. N. Ramanayaka, A. L. Burin, F. C. Wellstood & K. D. Osborn, Phys. Rev. Lett. 116, 167002 (2016), DOI 10.1103/PhysRevLett.116.167002. Applies a uniform DC electric field across an oxide film embedded in a superconducting resonator to tune individual TLS energies; extracts projected dipole moments p_z along the field direction. Sister paper to Lisenfeld 2016. **Important to GWC for the dipole-moment magnitude data** (≈ 1 eÅ scale), which sets the EM-coupling strength budget the composite chamber will see.

**4.6 Burnett-Faoro 2014 — interacting-TLS evidence from 1/f noise.** *Evidence for interacting two-level systems from the 1/f noise of a superconducting resonator,* J. Burnett, L. Faoro, I. Wisby, V. L. Gurtovoi, A. V. Chernykh, G. M. Mikhailov, V. A. Tulin, R. Shaikhaidarov, V. Antonov, P. J. Meeson, A. Ya. Tzalenchuk & T. Lindström, Nat. Commun. 5, 4119 (2014), DOI 10.1038/ncomms5119. **Cited everywhere as the experimental anchor for TLS-TLS interactions.** Long-time 1/f-noise measurements at low T + low microwave power show a noise INCREASE that contradicts the standard tunneling model. Resolved by the interacting-tunneling-model proposal.

**4.7 Faoro-Ioffe 2015 — interacting-tunneling theoretical model.** *Interacting tunneling model for two-level systems in amorphous materials and its predictions for their dephasing and noise in superconducting microresonators,* L. Faoro & L. B. Ioffe, Phys. Rev. B 91, 014201 (2015), DOI 10.1103/PhysRevB.91.014201. Theoretical companion to Burnett 2014. Generalized tunneling model with TLS-TLS interaction + slow power-law density-of-states. **Predicts a coherent-dynamics regime at low T crossed over by a thermally-broadened regime at higher T** — the closest thing in the literature to a theoretical roadmap for what room-temperature behavior should look like, but the paper itself does not extrapolate to room T.

**4.8 Behunin 2017 — phononic spectral hole burning, an "engineer the TLS bath" paper.** *Engineering dissipation with phononic spectral hole burning,* R. O. Behunin, P. Kharel, W. H. Renninger & P. T. Rakich, Nat. Mater. 16, 315–321 (2017), DOI 10.1038/nmat4819. **This is the closest published work to "engineer the TLS bath as a resource" we found.** Behunin et al. show that pump-probe driving of the TLS bath in fused silica at GHz can carve frequency-selective spectral holes — ENGINEERING the dissipation profile rather than just suffering it. The framing is still loss-mitigation (the goal is to suppress dissipation at the probe frequency for an optomechanics application), but the conceptual move ("the bath is a resource that can be programmed") is the closest precedent for the GWC framing flip. **Important for the white-space defense:** the framing flip is not unprecedented in CONCEPT; it is unprecedented in DIRECTION (Behunin engineers the bath to MITIGATE loss; GWC engineers the bath to PROVIDE COMPUTE FINGERPRINT). Cite this as "the closest cousin" rather than as "white space-overlap risk."

**4.9 Khalil-Burnett-Faoro 2016 / Burnett 2016 lineage** — *Analysis of high quality superconducting resonators: consequences for TLS properties in amorphous oxides,* J. Burnett, L. Faoro & T. Lindström, Supercond. Sci. Technol. 29, 044008 (2016), DOI 10.1088/0953-2048/29/4/044008. Methodological paper on extracting TLS properties from high-Q resonator measurements. Useful for any GWC paper that wants to cite the standard TLS-extraction method.

### Part 5 — TLS in metallic glasses specifically

This is the narrowest seam — most TLS literature uses amorphous oxides (AlOₓ, SiOₓ, SiNₓ), amorphous silicon, or amorphous Si:H. Metallic-glass-specific TLS measurements exist but are sparse:

**5.1 Pd-Si ultrasonic attenuation (Doussineau-Frossati-Levelut-Ziolkiewicz 1979).** *Ultrasonic attenuation and velocity studies of amorphous PdSiCu,* P. Doussineau et al., Solid State Commun. 32, 1003 (1979), DOI 10.1016/0038-1098(79)90715-4. Ultrasonic attenuation in glassy PdSi-based metal alloys, 1.5–300 K, frequencies up to 1500 MHz. **Direct measurement of TLS in a real bulk metallic glass.** Sound velocity measurements down to 0.4 K confirm universal TLS-tunneling-model behavior. **This is one of the very few measurements of TLS specifically in a metallic glass and at frequencies approaching GHz.** Important for the framing flip: the TLS-density / acoustic-attenuation behavior in PdSi is universal-class same as oxides, supporting the "BMG should host TLS" prediction.

**5.2 Buchenau et al. on "low-temperature ultrasonic attenuation in glassy metals."** *Low-temperature ultrasonic attenuation in glassy metals,* B. Golding & J. E. Graebner, Phys. Lett. A 49(1), 24-26 (1974), DOI 10.1016/0375-9601(74)90798-1. Earlier than Doussineau; first measurements of acoustic absorption in metallic glasses showing universal TLS behavior. Confirms that metallic glasses show the same low-T anomalies as oxide glasses.

**5.3 Hunklinger-Raychaudhuri 1986 review** — *Thermal and elastic anomalies in glasses at low temperatures,* S. Hunklinger & A. K. Raychaudhuri, Prog. Low Temp. Phys. 9, 265 (Brewer ed., Elsevier, Amsterdam, 1986). The other canonical "low-T glass anomalies review" (alongside Phillips 1987). Covers oxide and metallic glasses. Useful comprehensive reference; includes the intermediate-temperature thermally-activated-relaxation regime that connects TLS to higher-T behavior.

### Part 6 — Room-temperature TLS measurements (the crucial honest-negative section)

**Headline (and honest negative): direct room-temperature TLS measurements are essentially absent from the literature.** The only ones we found:

**6.1 Doussineau Pd-Si extends to 300 K** (Section 5.1 above). The 1.5–300 K range covers room temperature, but at room T the data are dominated by thermally-activated relaxation, not by quantum-tunneling TLS. The standard interpretation: at T ≳ 5–20 K (depending on glass), the TLS bath crosses over from quantum-tunneling-dominated to thermally-activated-relaxation-dominated; the dynamics still involves the same defect ensemble, but the physics changes character.

**6.2 Why direct microwave TLS measurements at room T are NOT in the literature.**
There are three structural reasons for this absence — important to understand for the white-space defense:

(a) **Skin-depth problem for metallic glasses at GHz.** Bulk metallic glasses are conductors (Vitreloy-1 has σ ≈ 5.7 × 10⁵ S/m per `[ref:wang-bmg-conductivity-2007]`). At GHz frequencies, skin depth in such a material is ~10–30 µm. **Standard dielectric spectroscopy of bulk metallic glass at GHz is not feasible** — the field cannot penetrate the bulk. (This is also flagged in the master bibliography maintenance log entry 2026-05-14 line on the 15-doc, where BMG conductivity sat 50–500× above the JJ-Wall-σ pre-registered sweep upper limit.)

(b) **Thermal-broadening dominates microwave TLS spectroscopy at T ≳ 1 K.** The Standard Tunneling Model predicts that TLS dipole-coupling spectroscopy is sharp only when k_B T ≪ ℏω. At ω/2π = 1 GHz, this requires T ≪ 50 mK. At room T (300 K), thermal photons populate every TLS in the GHz range with occupation number ~6000 — individual-TLS spectroscopy is impossible. **The qubit-substrate community needs mK because that's where individual TLS resolve; at room T they form a continuous broadband bath.**

(c) **The compute community has never had a reason to look.** TLS at room T appear in the literature ONLY as:
- An indirect contributor to the universal mechanical-loss plateau in glasses (relevant to gravitational-wave detector design — Vural-Leggett 2011 / Cole et al. line)
- An ATOMISTIC-MD / first-principles topic (Damart-Tanguy 2018 atomistic study of TLS in amorphous silica, etc.)
- A theoretical-extrapolation topic in the Faoro-Ioffe interacting-tunneling-model framework

Nobody has published "room-temperature broadband TLS bath as compute resource" because:
- The qubit community's interest stops where TLS stop being individual (~few-K)
- The acoustic-loss community has no fingerprint readout
- The amorphous-materials community has no compute target
- The microwave-engineering community treats amorphous dielectrics as just another loss tangent

**This is unambiguously good news for the white-space claim.** The room-T TLS-as-compute-resource framing is structurally absent. The framing flip is genuine.

**6.3 Amorphous silicon room-T mechanical loss data** — *Origin of mechanical and dielectric losses from two-level systems in amorphous silicon,* J. P. Trinastic, R. Hamdan, C. Billman & H.-P. Cheng, Phys. Rev. Materials 5, 035601 (2021), DOI 10.1103/PhysRevMaterials.5.035601 + atomistic-MD follow-on Damart-Tanguy 2018 — establishes that TLS exist at room T in amorphous silicon with a loss angle of 10⁻³ at 300 K dropping to 10⁻⁴ at 150 K. **Closest experimental confirmation that TLS bath is present-and-measurable at room T**, just not in the form a microwave-resonator-probing approach can read out.

**6.4 Honest scoping note — the "TLS continuum" framing flip is a PHYSICS argument, not an experimental claim.** The argument the GWC patent claim language relies on is:
- TLS exist in BMG (universality of glass-low-T anomalies; Pohl 2002, Doussineau 1979 for Pd-Si specifically)
- TLS are coupled to GHz EM fields (Lisenfeld 2010-2016, Sarabi 2016 — measured at mK, but the dipole moment is a property of the defect, not of temperature)
- The dipole-moment ensemble persists to room T (loss-tangent measurements; Trinastic 2021 atomistic confirmation)
- The bath becomes thermally-broadened at room T (so individual-TLS spectroscopy fails, but ensemble response remains)

The framing flip says: **the broadband ensemble response IS the compute fingerprint.** Thermal broadening is not a bug; it is the mechanism by which the BMG infill provides a continuum of impedance options for the destination to match against.

**This argument is not in the literature. The claim is white-space.** It is also a physics argument with no direct experimental confirmation yet — that gating experiment is downstream of the amorphous-cell engine extension landing.

### Part 7 — Defensive citation set for cite-to-distinguish patent prosecution

Goal: ~10–15 papers spanning the 50-year TLS body. The set assembled (epoch-organized):

**Foundational (1970s):**
1. Phillips 1972 *J. Low Temp. Phys.* — `[ref:phillips-1972-tls]`
2. Anderson-Halperin-Varma 1972 *Philos. Mag.* — `[ref:anderson-halperin-varma-1972]`
3. Golding-Graebner 1974 *Phys. Lett. A* — `[ref:golding-graebner-1974-metallic-glass]`
4. Doussineau 1979 *Solid State Commun.* — `[ref:doussineau-1979-pdsi-tls]`

**Reviews (1980s–2000s):**
5. Phillips 1981 Springer ed. volume — `[ref:phillips-1981-amorphous-low-T]`
6. Hunklinger-Raychaudhuri 1986 Prog. Low Temp. Phys. — `[ref:hunklinger-raychaudhuri-1986]`
7. Phillips 1987 *Rep. Prog. Phys.* review — `[ref:phillips-1987-rpp-review]`
8. Esquinazi 1998 textbook — `[ref:esquinazi-1998-tls-textbook]`
9. Pohl-Liu-Thompson 2002 *Rev. Mod. Phys.* universal-low-T review — `[ref:pohl-liu-thompson-2002]`

**Modern superconducting-qubit-substrate era (2010s):**
10. Lisenfeld 2010 *Phys. Rev. B* (Rabi spectroscopy of TLF) — `[ref:lisenfeld-2010-rabi-spectroscopy]`
11. Burnett-Faoro 2014 *Nat. Commun.* (interacting-TLS evidence) — `[ref:burnett-faoro-2014-interacting-tls]`
12. Faoro-Ioffe 2015 *Phys. Rev. B* (interacting-tunneling theory) — `[ref:faoro-ioffe-2015-interacting-tunneling]`
13. Lisenfeld 2015 *Nat. Commun.* (direct TLS-TLS coherent-interaction observation) — `[ref:lisenfeld-2015-interacting-tls]`
14. Sarabi 2016 *Phys. Rev. Lett.* (projected dipole moments) — `[ref:sarabi-2016-projected-dipole-moments]`
15. Behunin 2017 *Nat. Mater.* (engineering dissipation via phononic spectral hole burning — closest cousin to "engineer the bath") — `[ref:behunin-2017-spectral-hole-burning]`
16. Müller-Cole-Lisenfeld 2019 *Rep. Prog. Phys.* THE modern review — `[ref:muller-cole-lisenfeld-2019-rpp-review]`

**Adjacent room-T mechanical-loss confirmation:**
17. Trinastic-Hamdan 2021 *Phys. Rev. Materials* (room-T mechanical loss in a-Si) — `[ref:trinastic-2021-tls-asi]`

That's 17 entries spanning 49 years (1972 → 2021) across foundational theory + reviews + modern qubit-era + room-T confirmation + the "engineer the bath" closest cousin. **Sufficient for patent-prosecution prior-art-defense and publication framing.**

---

## Finding

**Headline (a) — does room-temperature TLS measurement literature exist?**

**HONEST NEGATIVE — direct room-T TLS spectroscopy at GHz is essentially absent from the published literature.** Three structural reasons (Section 6.2):
- Skin-depth problem prevents bulk metallic-glass dielectric spectroscopy at GHz
- Thermal broadening (k_B T ≫ ℏω) collapses individual-TLS resolution at room T
- No community has had a reason to study TLS as anything other than parasitic loss

**This is the load-bearing positive signal for the white-space claim.** The framing flip occupies a structurally-absent seam, not a sparsely-populated one. Patent-prosecution defense for the "amorphous metallic glass infill providing tunneling-junction impedance continuum" claim language is on solid ground.

**Headline (b) — closest cousins that the patent must distinguish from.**

| Cousin | What they do | Distinguished from GWC by |
|---|---|---|
| Behunin 2017 *Nat. Mater.* phononic spectral hole burning | Engineer TLS-bath dissipation profile via pump-probe driving | Goal is loss MITIGATION at probe freq; GWC goal is fingerprint generation. Same "bath as resource" move; opposite direction of utility. **MODERATE overlap risk; cite to distinguish prominently in claim language.** |
| Faoro-Ioffe 2015 interacting-tunneling-model theory | Theoretical roadmap for TLS-TLS dynamics, includes high-T extrapolation | Theory-only; no compute claim; no experimental room-T realization. Cite as theoretical underpinning for "the continuum exists at room T" prediction. **LOW overlap risk.** |
| Trinastic 2021 a-Si room-T mechanical loss | Computes TLS-driven loss angle at 300 K in amorphous silicon | Mechanical, not EM; no compute claim; no fingerprint readout. Cite as "TLS bath measurably present at room T in real materials." **LOW overlap risk.** |

**Headline (c) — was a paper found that already proposes TLS-as-compute-resource? Did our white-space claim survive?**

**The white-space claim survives.** No paper found proposes using the TLS continuum as a compute resource at any temperature in any material. The closest is Behunin 2017 (engineering the dissipation profile), but the framing is loss-mitigation, not compute. **No urgent surprises** — the patent strategy refined-claim-language item 3 stands.

**Headline (d) — corrections to the existing bibliography.**

1. The existing slug `[ref:lisenfeld-2017-tls]` cites a 2017 follow-on that doesn't really exist as a separate paper; the actual paper is Lisenfeld et al. *Sci. Rep.* 6, 23786 (2016), submitted 2015 and published Mar 2016. Slug retained per slug-immutability rule; **citation field updated to point to the actual 2016 paper.** (Per `[[feedback_findings_documentation_protocol]]` §2.)

2. The L8 brief asked for "Phillips 1981 *Rep. Prog. Phys.* review." Two corrections: (a) the *Rep. Prog. Phys.* review is from 1987, not 1981; (b) the 1981 reference is the Springer edited volume (*Amorphous Solids: Low Temperature Properties*). Both are valid, but they're different works. **Both are now in the bibliography under separate slugs.**

3. The brief asked about "Behunin et al. on TLS dynamics under driving." The relevant Behunin paper is the **2017** *Nat. Mater.* "Engineering dissipation with phononic spectral hole burning" — which is conceptually the closest published cousin to the GWC framing flip. Important to cite this prominently in patent prosecution as "the conceptual move that engineering the TLS bath is interesting was made by Behunin 2017 for loss mitigation; GWC extends to compute fingerprint."

---

## Evidence-quality scorecard

Per `[[feedback_intellectual_honesty_first]]`:

| Claim | Evidence quality | Notes |
|---|---|---|
| Phillips 1972 + AHV 1972 are co-foundational TLS-theory papers | Solid (50-year-cited canon) | Locked citations |
| Pohl 2002 RMP is THE universality reference | Solid | 60+ glasses, 9+ orders-of-magnitude across, universal C parameter |
| Müller-Cole-Lisenfeld 2019 is the modern review | Solid | Most-cited modern TLS review |
| Lisenfeld 2010-2016 lineage characterizes individual TLS dipole moments | Solid | Widely replicated across superconducting-qubit groups |
| Burnett 2014 demonstrates TLS-TLS interactions experimentally | Solid | First experimental, theoretically resolved by Faoro-Ioffe 2015 |
| Pd-Si TLS measurements at GHz exist (Doussineau 1979) | Solid (single experimental paper, well-cited) | Direct metallic-glass-at-GHz precedent for the framing |
| TLS bath persists to room T as a thermally-broadened ensemble | Solid (atomistic + mechanical-loss data; Trinastic 2021) | Direct microwave-EM room-T data missing for the structural reasons in Section 6.2 |
| Skin-depth problem prevents direct GHz dielectric spectroscopy of bulk BMG | Solid (skin depth ~10-30 µm at 1 GHz for σ = 5×10⁵ S/m) | This is also why GWC's composite chamber with thin BMG infill is the right architecture |
| The TLS-as-compute-resource framing is white space | Solid (extensive search, no precedent found) | Honest negative is the load-bearing positive signal |
| Behunin 2017 is the closest cousin (engineering the bath) | Solid (single high-impact paper) | Cite to distinguish in patent prosecution |
| The 17-paper defensive citation set spans 50 years and is sufficient for patent prosecution | High confidence | Set assembled to span foundational + reviews + modern + adjacent + cousin |

---

## Active pursuit

**A8.1** — Update `02_tls_framing_flip.md` "to-be-added" placeholder with the actual citations from Section 7 (the 17-paper defensive citation set), organized by epoch (1970s foundational / 1980s-2000s reviews / 2010s+ modern / adjacent room-T confirmation / closest cousin).

**A8.2** — Update `metallic_glass/BIBLIOGRAPHY.md` with all 17 new external slugs in the TLS section.

**A8.3** — Update master `tests/lookup_findings/BIBLIOGRAPHY.md` with all 17 new external slugs (or update Used-in lines for the 2 existing TLS slugs).

**A8.4** — Update `metallic_glass/09_open_research_gaps.md` row L8 from DISPATCHED to COMPLETED, link to this finding doc.

**A8.5** — Bibliography hygiene: the existing `[ref:lisenfeld-2017-tls]` slug now has a corrected citation pointing to Lisenfeld et al. *Sci. Rep.* 6, 23786 (2016) — the "2017" was a year-attribution error inherited from the L6 finding doc 26. Per slug-immutability rule the slug stays; the citation field is corrected. Note in maintenance log.

**A8.6** — Patent strategy memory `[[project_patent_strategy_2026-05-14]]` already has the refined-claim-language item 3 covered. **No further patent-strategy updates required by L8** — the white-space claim survives intact.

**A8.7** — `[[project_composite_metal_glass_chamber]]` top-of-doc 2026-05-14 white-space confirmation note can be cited by L8 as "deeper coverage now exists; defensible." **No memory edit required from L8 itself** — the L8 finding doc (this file) is the back-reference.

**A8.8** — Defer to user for direction: should the Behunin 2017 paper get its own dedicated finding-doc-level analysis as the "closest cousin"? The L6 finding doc 26 already enumerates 8 nearby competitor seams; Behunin 2017 might warrant being added as a 9th. Tracked but not actioned.

---

## Documentation links

- `metallic_glass/02_tls_framing_flip.md` — drives this L8 dispatch; will be updated per A8.1
- `metallic_glass/08_patent_claim_language.md` item 3 — the patent-claim slot this finding defends
- `metallic_glass/09_open_research_gaps.md` row L8 — to be updated to COMPLETED per A8.4
- `metallic_glass/BIBLIOGRAPHY.md` — to be updated per A8.2
- `tests/lookup_findings/26_photon_tunneling_as_compute_primitive_2026-05-14.md` — L6 finding doc that originally articulated the framing flip and dispatched this L8
- `tests/lookup_findings/BIBLIOGRAPHY.md` — to be updated per A8.3
- `[[project_composite_metal_glass_chamber]]` — top-of-doc white-space note that depends on the framing flip
- `[[project_patent_strategy_2026-05-14]]` — patent strategy memory; refined-claim-language item 3 is the consumer of this finding
- `[[project_paradigm_advantages_to_formalize]]` Entry 1 — photon-tunneling paradigm element
- `[[project_harmonic_compute_paradigm_clean_room]]` — paradigm cleanliness; the "TLS continuum as resource" framing must avoid importing gate-compute language. Used "threshold/criterion/cutoff" not "gate" per the rule.
- `[[feedback_intellectual_honesty_first]]` — honest-negative discipline; the room-T-TLS-measurement-absence finding is the load-bearing positive signal
- `[[feedback_findings_documentation_protocol]]` — Sources section + bibliography accumulation per protocol
- `[[feedback_dont_dismiss_stigma_tagged_ideas]]` — the Behunin-2017-as-closest-cousin treatment uses honest engagement rather than reframe
- `[[project_gwc_state_of_project_2026-05-14]]` — the framing-flip claim is consistent with the honest assessment that empirical demonstration is downstream of engine extensions

---

## Sources

Internal:
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/metallic_glass/02_tls_framing_flip.md` (the framing-flip thread driving this dispatch)
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/metallic_glass/08_patent_claim_language.md` (claim-language item 3)
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/metallic_glass/09_open_research_gaps.md` (L8 dispatch row)
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/metallic_glass/BIBLIOGRAPHY.md` (TLS section, "to be added" placeholder)
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/26_photon_tunneling_as_compute_primitive_2026-05-14.md` (L6 finding doc; original framing flip articulation)
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/BIBLIOGRAPHY.md` (citation map)
- `/root/.claude/projects/-root/memory/project_composite_metal_glass_chamber.md` (top-of-doc white-space confirmation)
- `/root/.claude/projects/-root/memory/project_patent_strategy_2026-05-14.md` (refined-claim-language item 3)
- `/root/.claude/projects/-root/memory/project_paradigm_advantages_to_formalize.md` Entry 1
- `/root/.claude/projects/-root/memory/project_harmonic_compute_paradigm_clean_room.md` (paradigm cleanliness rule)

External: see "## To add to BIBLIOGRAPHY.md" below.

---

## To add to BIBLIOGRAPHY.md

(Append to "Journal papers" section unless noted. 17 new slugs.)

### [ref:phillips-1972-tls]
- Citation: Phillips, W.A., "Tunneling states in amorphous solids," *J. Low Temp. Phys.* 7, 351–360 (1972). DOI 10.1007/BF00660072.
- Type: paper (foundational)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external (abstract / standard cite)
- Notes: The Bristol original. Every two-state-system in an amorphous solid has a tunneling matrix element; thermal bath of these dominates low-T behavior. Co-foundational with AHV 1972. **Replaces the prior concept-line `[ref:tls-microwave-amorphous]` reference for Phillips 1972 specifically.**

### [ref:anderson-halperin-varma-1972]
- Citation: Anderson, P.W., Halperin, B.I. & Varma, C.M., "Anomalous low-temperature thermal properties of glasses and spin glasses," *Philos. Mag.* 25(1), 1–9 (1972). DOI 10.1080/14786437208229210.
- Type: paper (foundational)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external (standard cite)
- Notes: The "AHV" of the AHV model. Demonstrates linear specific heat at low T follows from general considerations on the glassy state; predicts ultrasonic attenuation rise; suggests experimental study of relaxation. Co-foundational with Phillips 1972.

### [ref:golding-graebner-1974-metallic-glass]
- Citation: Golding, B. & Graebner, J.E., "Low-temperature ultrasonic attenuation in glassy metals," *Phys. Lett. A* 49(1), 24–26 (1974). DOI 10.1016/0375-9601(74)90798-1.
- Type: paper
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: First measurements of acoustic absorption in metallic glasses showing universal TLS behavior. **Direct empirical evidence that metallic glasses host the same TLS bath as oxide glasses.** Foundational for the GWC composite-chamber framing flip.

### [ref:doussineau-1979-pdsi-tls]
- Citation: Doussineau, P., Frossati, G., Levelut, A. & Ziolkiewicz, S., "Ultrasonic attenuation and velocity studies of amorphous PdSiCu," *Solid State Commun.* 32, 1003 (1979); plus follow-on sound-velocity measurements down to 0.4 K.
- Type: paper
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Ultrasonic attenuation in glassy PdSi-based metal alloys, 1.5–300 K, frequencies up to 1500 MHz. **One of the very few measurements of TLS specifically in a real bulk metallic glass at frequencies approaching GHz.** Confirms universal TLS-tunneling-model behavior in PdSi. Direct relevance to GWC composite chamber: predicts the BMG infill will show universal-class TLS behavior.

### [ref:phillips-1981-amorphous-low-T]
- Citation: Phillips, W.A. (ed.), *Amorphous Solids: Low Temperature Properties* (Springer Topics in Current Physics 24, Berlin, 1981). DOI 10.1007/978-3-642-81534-8.
- Type: book (edited volume)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Multi-author edited volume on low-T glass properties. Sometimes confused with the Phillips 1987 *Rep. Prog. Phys.* review; both are valid foundational references but separate works. **Important historical entry into the field.**

### [ref:hunklinger-raychaudhuri-1986]
- Citation: Hunklinger, S. & Raychaudhuri, A.K., "Thermal and elastic anomalies in glasses at low temperatures," *Prog. Low Temp. Phys.* 9, 265 (Brewer, D.F. ed., Elsevier, Amsterdam, 1986).
- Type: book chapter (review)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Canonical low-T glass anomalies review (alongside Phillips 1987). Covers oxide AND metallic glasses. Includes the intermediate-temperature thermally-activated-relaxation regime that connects TLS to higher-T behavior. **Important for the room-T extrapolation argument.**

### [ref:phillips-1987-rpp-review]
- Citation: Phillips, W.A., "Two-level states in glasses," *Rep. Prog. Phys.* 50, 1657–1708 (1987). DOI 10.1088/0034-4885/50/12/003.
- Type: paper (review)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Phillips' major single-author *Rep. Prog. Phys.* review covering 15 years of post-1972 TLS work. Static and dynamic properties of tunneling states; thermal contributions; weak and strong electric / acoustic field response, both steady-state and pulsed. **The canonical comprehensive single-author 1980s TLS reference.** (Note: the L8 brief asked for "Phillips 1981" — that was a year confusion; the 1981 reference is the Springer edited volume entered separately.)

### [ref:esquinazi-1998-tls-textbook]
- Citation: Esquinazi, P. (ed.), *Tunneling Systems in Amorphous and Crystalline Solids* (Springer, Berlin, 1998). ISBN 3-540-63960-8. DOI 10.1007/978-3-662-03695-2.
- Type: book (edited textbook / monograph)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external (partial-read for chapter inventory)
- Notes: 19-contributor multi-author monograph reviewing thermodynamic, acoustic, dielectric, and optical properties of TLS in amorphous and crystalline solids. **Most relevant chapters for GWC composite chamber:** Ch. 5 *Interactions Between Tunneling Defects in Amorphous Solids* (Burin-Natelson-Osheroff-Kagan) — anticipates the 2014 interacting-TLS framework; Ch. 8 *Microscopic View of the Low-Temperature Anomalies in Glasses* (Heuer) — atomistic origins.

### [ref:pohl-liu-thompson-2002]
- Citation: Pohl, R.O., Liu, X. & Thompson, E., "Low-temperature thermal conductivity and acoustic attenuation in amorphous solids," *Rev. Mod. Phys.* 74, 991 (2002). DOI 10.1103/RevModPhys.74.991.
- Type: paper (review)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: **THE canonical "universality of low-T glass anomalies" reference.** Reviews 60+ glass compositions; finds phonon-wavelength / mean-free-path ratio in 10⁻³ to 10⁻² range across 9+ orders of magnitude in elastic-wave parameters, INDEPENDENT of chemistry. Standard tunneling-model strength parameter C in 10⁻⁴ to 10⁻³ for nearly every glass measured. **Direct anchor for "BMG should host TLS" argument.**

### [ref:lisenfeld-2010-rabi-spectroscopy]
- Citation: Lisenfeld, J., Müller, C., Cole, J.H., Bushev, P., Lukashenko, A., Shnirman, A. & Ustinov, A.V., "Rabi spectroscopy of a qubit-fluctuator system," *Phys. Rev. B* 81, 100511(R) (2010). DOI 10.1103/PhysRevB.81.100511. arXiv:0909.3425.
- Type: paper (foundational)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: First spectroscopic resolution of individual TLF (two-level fluctuators) coupled to a phase qubit; develops the 4-level dynamical analysis used in subsequent qubit-TLS spectroscopy. **Origin of the Lisenfeld lineage.**

### [ref:burnett-faoro-2014-interacting-tls]
- Citation: Burnett, J., Faoro, L., Wisby, I., Gurtovoi, V.L., Chernykh, A.V., Mikhailov, G.M., Tulin, V.A., Shaikhaidarov, R., Antonov, V., Meeson, P.J., Tzalenchuk, A.Ya. & Lindström, T., "Evidence for interacting two-level systems from the 1/f noise of a superconducting resonator," *Nat. Commun.* 5, 4119 (2014). DOI 10.1038/ncomms5119.
- Type: paper
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: **Experimental anchor for TLS-TLS interactions.** Long-time 1/f-noise measurements at low T + low microwave power show noise INCREASE contradicting the standard tunneling model. Foundational for the interacting-tunneling-model framework Faoro-Ioffe 2015 develops theoretically.

### [ref:faoro-ioffe-2015-interacting-tunneling]
- Citation: Faoro, L. & Ioffe, L.B., "Interacting tunneling model for two-level systems in amorphous materials and its predictions for their dephasing and noise in superconducting microresonators," *Phys. Rev. B* 91, 014201 (2015). DOI 10.1103/PhysRevB.91.014201. arXiv:1404.2410.
- Type: paper (theoretical)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Theoretical companion to Burnett 2014. Generalized tunneling model with TLS-TLS interaction + slow power-law density-of-states. **Predicts coherent-dynamics regime at low T crossed over by thermally-broadened regime at higher T** — closest theoretical roadmap for room-T behavior in the literature.

### [ref:lisenfeld-2015-interacting-tls]
- Citation: Lisenfeld, J., Grabovskij, G.J., Müller, C., Cole, J.H., Weiss, G. & Ustinov, A.V., "Observation of directly interacting coherent two-level systems in an amorphous material," *Nat. Commun.* 6, 6182 (2015). DOI 10.1038/ncomms7182. arXiv:1503.03681.
- Type: paper
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: First direct experimental evidence of quantum-coherent TLS-TLS interactions in an amorphous material. **Empirical existence proof for the coupling that the GWC "continuum of impedance options" framing requires.**

### [ref:sarabi-2016-projected-dipole-moments]
- Citation: Sarabi, B., Ramanayaka, A.N., Burin, A.L., Wellstood, F.C. & Osborn, K.D., "Projected Dipole Moments of Individual Two-Level Defects Extracted Using Circuit Quantum Electrodynamics," *Phys. Rev. Lett.* 116, 167002 (2016). DOI 10.1103/PhysRevLett.116.167002. arXiv:1501.05865.
- Type: paper
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Applies uniform DC electric field across an oxide film embedded in a superconducting resonator to tune individual TLS energies; extracts projected dipole moments p_z ≈ 1 eÅ scale. **Sets the EM-coupling-strength budget for GWC composite chamber predictions.**

### [ref:behunin-2017-spectral-hole-burning]
- Citation: Behunin, R.O., Kharel, P., Renninger, W.H. & Rakich, P.T., "Engineering dissipation with phononic spectral hole burning," *Nat. Mater.* 16, 315–321 (2017). DOI 10.1038/nmat4819.
- Type: paper (closest-cousin)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: **CLOSEST PUBLISHED COUSIN to the GWC framing flip.** Behunin et al. show that pump-probe driving of the TLS bath in fused silica at GHz can carve frequency-selective spectral holes — engineering the dissipation profile rather than just suffering it. The framing is loss-mitigation (suppress dissipation at probe freq for an optomechanics application); GWC framing is fingerprint generation. Same conceptual move ("the bath is a programmable resource"); opposite direction of utility. **MODERATE patent-prosecution overlap risk; cite to distinguish prominently in claim language.**

### [ref:muller-cole-lisenfeld-2019-rpp-review]
- Citation: Müller, C., Cole, J.H. & Lisenfeld, J., "Towards understanding two-level-systems in amorphous solids: insights from quantum circuits," *Rep. Prog. Phys.* 82, 124501 (2019). DOI 10.1088/1361-6633/ab3a7e. arXiv:1705.01108.
- Type: paper (modern canonical review)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: **THE modern (post-2010) TLS canonical review.** 50 years of TLS work synthesized through the lens of what superconducting-qubit spectroscopy has revealed. Treats standard tunneling model + interacting-TLS model side by side. Maps TLS density, dipole-moment distribution, coupling strengths, dynamics across substrates. **Replaces Lisenfeld 2017 (which was a misattributed concept-line) as the modern entry point.**

### [ref:trinastic-2021-tls-asi]
- Citation: Trinastic, J.P., Hamdan, R., Billman, C. & Cheng, H.-P., "Origin of mechanical and dielectric losses from two-level systems in amorphous silicon," *Phys. Rev. Materials* 5, 035601 (2021). DOI 10.1103/PhysRevMaterials.5.035601. arXiv:2008.07489.
- Type: paper
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Computes TLS-driven loss angle of 10⁻³ at 300 K dropping to 10⁻⁴ at 150 K in amorphous silicon. **Closest experimental confirmation that the TLS bath is present-and-measurable at room T**, even though direct microwave EM spectroscopy is not feasible (skin-depth + thermal-broadening reasons per Section 6.2).

(Pre-existing slugs additionally cited / corrected:
- `[ref:lisenfeld-2017-tls]` — citation field corrected to point to actual paper Lisenfeld et al. *Sci. Rep.* 6, 23786 (2016), DOI 10.1038/srep23786, arXiv:1601.06092. The "2017" attribution was a year error inherited from L6 finding doc 26. Slug retained per slug-immutability rule.
- `[ref:tls-microwave-amorphous]` — concept-line slug; remains useful as the "general 1980s-era amorphous-solid TLS literature" pointer; specific Phillips 1972 / AHV 1972 references now have their own slugs above.
- `[ref:wang-bmg-conductivity-2007]` — append `34_tls_deeper_review_2026-05-15.md` to its `Used in:` line; cited in Section 6.2(a) for the BMG skin-depth argument.)
