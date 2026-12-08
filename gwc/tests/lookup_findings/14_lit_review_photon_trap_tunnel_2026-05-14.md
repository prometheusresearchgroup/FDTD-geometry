# Lit Review — Photon Trapping, Absorption, Tunneling (GWC)

**Date:** 2026-05-14
**Scope:** Areas 1-8 of the photon-trap/absorb/tunnel brief. Sister agents own wave-compute history, cavity/coupled-mode physics proper, materials, math. No overlap with those.
**Time cap:** 45 min.

---

## # Question

Does the prior literature on photon trapping, absorption, and tunneling (a) support, (b) refute, (c) settle, or (d) leave open the GWC claims around the bicone PV concentrator (3,428× at 35° apex), the bicone × bicone near_field DC-collapse (mag_ratio = 1.0003 at 27 MHz), the {7}-fold cavity uniformity (HPC-039, 2.7%), the composite-chamber sink hypothesis, and the 100% photon-consumption goal?  And — the user's freshly-raised question — is the bicone × bicone DC-collapse a photon-tunneling phenomenon under a different name?

---

## # State of art (per area)

**1. Vantablack / CNT forest absorbers.** Surrey NanoSystems CVD vertically-aligned carbon-nanotube forest, ~99.965% visible-band absorption [ref:vantablack-surrey]. Mechanism: photon enters between sub-µm tubes, undergoes many graphite-wall bounces, dissipates as heat. This is *broadband random-walk absorption with bulk loss*, not mode engineering. The trick is multi-scale corrugation that drops effective n→1 (no Fresnel reflection) at the front surface plus a deep lossy interior.

**2. Electromagnetic black holes / metamaterial absorbers.**
- Landy et al. 2008: first "perfect" metamaterial absorber, 88% measured / 96% simulated at 11.5 GHz, sub-wavelength unit cell with collocated electric + magnetic resonators [ref:landy-2008].
- Narimanov & Kildishev 2009: optical "black hole" — graded-index radial profile that funnels all incident waves to a lossy core, theoretical near-100% [ref:narimanov-kildishev-2009].
- Cheng/Cui/Jiang/Cai 2010: experimental 60-ring metamaterial omnidirectional absorber, 99% at microwave [ref:cheng-cui-2010].
- Genov-Zhang-Zhang 2009: "celestial mechanics in metamaterials" — Schwarzschild-form transformation-optics absorbers, photon-sphere formation [ref:genov-zhang-2009].

**3. Photonic crystal slow-light / cavity confinement.** Yablonovitch 1987 (PBG concept) [ref:yablonovitch-1987]; Krauss 2008 PC slow-light review [ref:krauss-2008]. Modern PC slabs reach Q ~ 10⁶ at V ~ (λ/n)³, Purcell factor F_p ∝ Q/V. The Q × (1/V) tradeoff has been pushed but never broken: Q grows with mode delocalization, V shrinks with localization, so single-mode, single-cavity bounds the Purcell figure-of-merit roughly at the diffraction limit (V ≳ (λ/2n)³) [ref:purcell-tradeoff-2022].

**4. Anderson localization for waves.** Anderson 1958 (electrons in disordered lattice) [ref:anderson-1958]; John 1987 — strong photon localization in disordered dielectric superlattices [ref:john-1987]; Wiersma et al. 1997 *Nature* — first claim of 3D photon localization [ref:wiersma-1997]; Schwartz et al. 2007 *Nature* — clean 2D demonstration in a photonic lattice with imposed disorder, transverse Anderson localization at index contrast Δn ~ 10⁻⁴ [ref:schwartz-2007]; Segev-Silberberg-Christodoulides 2013 review [ref:segev-silberberg-2013].

**5. Photon tunneling / FTIR.** Newton 1675 (first observation, "Opticks"). Modern theory: Carniglia-Mandel 1971 quantized evanescent modes [ref:carniglia-mandel-1971]; experimental photon-counting through a sub-λ air gap confirms exponential decay with classical-electrodynamics agreement. Spielmann et al. 1994 *PRL* — optical-pulse tunneling through a photonic bandgap stack, group-delay measurement that triggered the superluminal/Hartman debate [ref:spielmann-1994]. Hartman effect: tunneling-time saturation with barrier thickness, resolved by Winful 2006 as a stored-energy lifetime, not a transit time [ref:winful-2006]. Nimtz microwave-tunneling experiments (4.7c "Mozart 40th" through 11.4 cm undersized waveguide) — agree with Maxwell, no causality violation [ref:nimtz-2008].

**6. Evanescent coupling between cavities.** Microsphere ↔ tapered-fiber whispering-gallery coupling, Gorodetsky-Ilchenko 1999 [ref:gorodetsky-ilchenko-1999]: critical coupling regime (intrinsic Q = coupling Q ⇒ 100% on-resonance power transfer into the WGM). Coupled-resonator-induced transparency, Smith-Chang-Fuller-Rosenberger-Boyd 2004 [ref:smith-boyd-2004]: two coupled high-finesse cavities show absorption *cancellation* on resonance via destructive interference — classical analogue of EIT.

**7. Polariton / exciton-polariton trapping.** Deng-Haug-Yamamoto 2010 *RMP* review [ref:deng-haug-yamamoto-2010]: matter-light hybrid trapped via the photonic component (microcavity) plus the excitonic component (QW potential), confinement geometries arbitrarily engineered.

**8. Tunneling at GHz vs optical.** Same Maxwell physics, different geometric scale. Evanescent decay length 1/κ ≈ λ/(2π√(n²sin²θ − 1)). At 27 MHz our free-space λ ≈ 11 m; at 30 GHz λ ≈ 1 cm; at optical λ ≈ 500 nm. *Decay length scales with λ*, so a tunneling gap that is 1 µm at optical is ≈ 2 cm at 30 GHz and ~20 m at 27 MHz. Skin depth in metals at 27 MHz in copper is ~12 µm — relevant if the bicone walls are conductive. Microwave-tunneling experiments (Nimtz, Enders) all live in this regime [ref:nimtz-2008] [ref:fractional-tunneling-2013].

---

## # The tunneling angle the user raised

**Question:** is the bicone × bicone near_field DC-collapse a photon-tunneling phenomenon under a different name?

**Yes — with a precise caveat.** Two non-touching microwave cavities exchanging energy across a sub-λ near-field gap *is* evanescent-coupling, and evanescent-coupling *is* the classical electromagnetic version of photon tunneling. FTIR (frustrated total internal reflection) is the textbook example: a photon trapped inside one prism by TIR escapes into a second prism placed within ~λ via the evanescent tail. Carniglia-Mandel 1971 [ref:carniglia-mandel-1971] formalized the quantized-photon picture. Photon-counting experiments confirm the exponential gap dependence with classical-EM agreement. So when our two bicones — neither touching — show a single high-Q peak with mag_ratio ≈ 1.0003 (energy conserved, redistributed into one mode), the most economical mainstream description is: **evanescent near-field coupling that hybridizes two single-cavity modes into one normal mode** — same physics class as coupled microcavities with normal-mode (Rabi) splitting [ref:coupled-cavity-rabi]. The *fact* that we see a single peak rather than a doublet says we are at a degeneracy or in the over-damped/critically-coupled regime — not that there is no tunneling.

**Argue the other side, fairly.** Naming the bicone pair "tunneling" alone is incomplete because:
1. *Tunneling* in the strict sense implies a barrier with classically forbidden transmission. The air gap between two near-field bicones is not classically forbidden for far-field radiation; it is just a region where one cavity's bound mode has decayed and the other's begins. The "tunneling" framing is most apt when the bicones each support trapped/bound modes whose evanescent tails overlap — i.e., when each is operating near a TIR-like or below-cutoff condition. If our bicones radiate freely, this is just antenna-to-antenna near-field coupling and the tunneling vocabulary is over-claim.
2. The DC-collapse single peak with mag_ratio = 1.0003 says energy is *conserved and concentrated* — i.e., **no loss into a sink**. Tunneling doesn't help us absorb. Tunneling just says the energy can move across the gap. So the tunneling reframe upgrades the *mechanism* description but does not, by itself, get us the photon-consumption goal.
3. Coupled-resonator-induced transparency [ref:smith-boyd-2004] is the *opposite* of what we want — two coupled cavities can suppress on-resonance absorption. Our 1.0003 number is suspiciously consistent with a CRIT-like regime where the second cavity is under-loaded, not with a true sink.

**Net verdict on the renaming question: YES, with a refinement.** The bicone × bicone DC-collapse near-field is most accurately described as *evanescent / near-field photon-tunneling coupling between two cavities, in the strong-coupling regime where mode hybridization produces a single dominant peak*. We are doing photon tunneling without the name. **But** that reframe alone does not deliver the sink. To convert the trap into a sink we need either: (a) place a lossy load inside the receiver bicone (analogous to critical-coupling absorption in WGM-fiber systems [ref:gorodetsky-ilchenko-1999]) — the BMG-fill composite addendum is consistent with this; or (b) operate intentionally *off* CRIT — single-cavity absorption with a matched lossy core. Photon tunneling is the *transport* mechanism; absorption is a separate ingredient that must be added.

---

## # Claim/technique mapping table

| GWC claim | Prior art | What prior art shows | Implication for GWC |
|---|---|---|---|
| Bicone PV concentrator 3,428× at 35° apex | Geometric-optics concentration limits + DRA near-field studies | EM concentration scales with aperture/area ratios; values of 10²-10⁴ at sub-λ tip apexes are well-precedented in field-enhancement literature | **SUPPORTS** — the magnitude is in-family with broadband near-field concentrators; novelty is the specific 35°-apex optimum, not the existence of strong concentration |
| Bicone × bicone DC-collapse mag_ratio = 1.0003 (trap, not sink) | Coupled-resonator normal-mode splitting; CRIT [ref:smith-boyd-2004] | Two coupled high-Q cavities can either split into a doublet, hybridize into one strongly-coupled mode, or *cancel* absorption | **SETTLES** — mainstream physics already explains this as evanescent inter-cavity coupling in a single-peak regime. The trap-not-sink result is *expected* in this framework |
| {7}-fold cavity uniformity 2.7% (HPC-039) vs 8-56% other polygons | Photonic-crystal cavity Q × V, slow-light dispersion engineering [ref:krauss-2008]; Anderson-localization aperiodicity [ref:schwartz-2007] | High-symmetry / high-degeneracy polygonal cavities support degenerate-mode families; aperiodic seven-fold strongly suppresses lattice-coupled escape channels | **SUPPORTS / GENUINELY NOVEL** — the *uniqueness* claim of {7} (vs {6}, {8}, {12}) does not appear to have a clean published precedent at single-cavity scale. We should publish |
| Composite chamber {crystalline frame + BMG internal} → mag_ratio 0.10-0.30 (sink) | Critical-coupling absorption in WGM-fiber [ref:gorodetsky-ilchenko-1999]; perfect metamaterial absorber [ref:landy-2008]; black-hole absorber [ref:narimanov-kildishev-2009] | Loss matched to coupling rate gives 100% on-resonance absorption | **SUPPORTS** — BMG-as-internal-loss is a sensible "lossy core" for the bicone trap; the architecture echoes graded-loss black-hole absorbers but at *one frequency*. Plausible |
| 100% photon consumption (zero reflection) | Vantablack 99.965% [ref:vantablack-surrey]; Cui 99% omnidirectional [ref:cheng-cui-2010]; black-body limit | Broadband: never quite 100%, ceiling is multi-scale corrugation + bulk loss. Narrowband resonant: 100% is achievable at the resonance peak via critical coupling | **SETTLES** — narrowband, single-frequency 100% is established physics (critical coupling). Broadband 100% is an open problem with a known approximate ceiling |
| Photon-tunneling reframe of bicone × bicone | FTIR [ref:carniglia-mandel-1971]; Nimtz microwave evanescent waveguide [ref:nimtz-2008]; coupled-cavity hybridization | Two cavities exchanging energy through an evanescent gap is the classical-EM definition of photon tunneling | **SETTLES** — the bicone × bicone *is* photon tunneling; that physics is well-developed and bounded by Maxwell |

---

## # Where photon-trapping literature settles a question (we don't need to test)

1. **Single-frequency 100% absorption is achievable** when the cavity is critically coupled to a matched loss. Landy 2008 [ref:landy-2008], Narimanov-Kildishev 2009 [ref:narimanov-kildishev-2009], and Cui 2010 [ref:cheng-cui-2010] collectively settle this. We do not need to re-prove that a perfect resonant absorber can exist — only show our composite hits the matching condition.
2. **Broadband 100% absorption is bounded by the Vantablack regime** (≈99.97% over visible band) and no narrow-band resonant approach has beaten it. If GWC needs broadband, multi-scale corrugation (a Vantablack-style architecture) is the reference, not single resonance.
3. **Two non-touching cavities exchange energy through their evanescent fields**, with exponential gap dependence — Carniglia-Mandel + decades of WGM-fiber work [ref:gorodetsky-ilchenko-1999]. We do not need a separate experiment to confirm tunneling exists in our bicone pair; we need to *measure* the gap-dependence to verify we are in the strong-coupling regime.
4. **Hartman-effect saturation of tunneling time** [ref:winful-2006]: tunneling delay is a stored-energy lifetime, not a transit time. If GWC ever cites apparent superluminal behavior across the gap, the literature already explains it — do not over-claim.

## # Where GWC's claims push beyond established physics (the contribution)

1. **{7}-fold uniqueness at single-cavity scale.** Photonic-crystal literature studies symmetry through *lattice* properties; HPC-039's claim of unique self-resonance for an isolated heptagonal cavity (vs hexagon/octagon/dodecagon) is not, to my literature search, a settled or even commonly-asked question. This is the most defensible novel contribution.
2. **A geometry-first cipher mapping** from element/composition → optimal cavity polygon. The metamaterial-absorber literature is geometry-agnostic at the unit-cell-shape level (it cares about resonance frequency and impedance match, not the symmetry order of the cell). Cipher's prediction that internal cavity *symmetry order* matters is an extension.
3. **Composite crystalline-frame + amorphous-internal architecture as a photonic absorber.** Existing critical-coupling absorbers tune a single homogeneous cavity. The two-phase composite (BMG fill at ~10% inside a crystalline frame) as a *tunable loss medium* is a new combinatorial space.

## # Limits we should not violate

- **Q × V cannot be arbitrarily small**. Diffraction sets V ≳ (λ/2n)³ in dielectric cavities. Sub-diffraction confinement requires plasmonic/MIM structures, which carry Ohmic loss [ref:purcell-tradeoff-2022].
- **Single-frequency absorption ≤ 100%** at exact resonance, on-axis. Off-resonance and off-axis, it falls fast.
- **Broadband absorption ≤ ~99.97%** with current best material (Vantablack class) [ref:vantablack-surrey].
- **Tunneling does not produce energy** — Hartman saturation is a *delay*, not a velocity gain. No claim of "tunneling-enhanced concentration" should imply more output power than input [ref:winful-2006].
- **Critical-coupling absorption requires impedance / loss matching** — over-coupled or under-coupled cavities reflect or pass-through. mag_ratio = 1.0003 is consistent with an *under-coupled* sink and may need either gap-tuning or load adjustment.

---

## # Sources

- [ref:vantablack-surrey] — already in BIBLIOGRAPHY.md
- [ref:yablonovitch-1987] — already in BIBLIOGRAPHY.md
- [ref:anderson-1958] — already in BIBLIOGRAPHY.md
- [ref:narimanov-kildishev-2009] — already in BIBLIOGRAPHY.md
- [ref:landy-2008] — NEW
- [ref:cheng-cui-2010] — NEW
- [ref:genov-zhang-2009] — NEW
- [ref:krauss-2008] — NEW
- [ref:purcell-tradeoff-2022] — NEW
- [ref:john-1987] — NEW
- [ref:wiersma-1997] — NEW
- [ref:schwartz-2007] — NEW
- [ref:segev-silberberg-2013] — NEW
- [ref:carniglia-mandel-1971] — NEW
- [ref:spielmann-1994] — NEW
- [ref:winful-2006] — NEW
- [ref:nimtz-2008] — NEW
- [ref:gorodetsky-ilchenko-1999] — NEW
- [ref:smith-boyd-2004] — NEW
- [ref:deng-haug-yamamoto-2010] — NEW
- [ref:coupled-cavity-rabi] — NEW (concept-line, no single canonical paper)
- [ref:fractional-tunneling-2013] — NEW

Internal cross-refs:
- `[[project_internal_geometry_discovery]]` — second-geometry inside cavities (companion to area 3, 6)
- `03_metallic_glass_photon_harvest_composite_addendum_2026-05-14.md` — BMG-fill composite chamber claim (mag_ratio 0.10-0.30 hypothesis)
- `05_photon_consumption_geometry_2026-05-14.md` — original photon-consumption framing
- `05_photon_consumption_composite_addendum_2026-05-14.md` — composite extension
- HPC-027/028 (bicone PV concentrator), HPC-039 ({7}-fold uniformity)

---

## To add to BIBLIOGRAPHY.md

(Append to "Journal papers" section unless noted.)

### [ref:landy-2008]
- Citation: Landy, N.I., Sajuyigbe, S., Mock, J.J., Smith, D.R. & Padilla, W.J., "Perfect Metamaterial Absorber," *Phys. Rev. Lett.* 100, 207402 (2008).
- Type: paper (foundational)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: First single-unit-cell electric+magnetic-resonator absorber, 88% measured / 96% simulated at 11.5 GHz. Establishes the critical-coupling = 100% absorption design principle for GWC's composite-chamber sink hypothesis.

### [ref:cheng-cui-2010]
- Citation: Cheng, Q., Cui, T.J., Jiang, W.X. & Cai, B.G., "An Omnidirectional Electromagnetic Absorber Made of Metamaterials," *New J. Phys.* 12, 063006 (2010).
- Type: paper
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Experimental 60-ring metamaterial absorber, 99% omnidirectional at microwave. Direct competitor / reference architecture for GWC photon-consumption goal at GHz.

### [ref:genov-zhang-2009]
- Citation: Genov, D.A., Zhang, S. & Zhang, X., "Mimicking Celestial Mechanics in Metamaterials," *Nat. Phys.* 5, 687 (2009).
- Type: paper
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Schwarzschild-form transformation-optics absorbers, photon-sphere formation. Same family as Narimanov-Kildishev; covers the relativity-analogue framing.

### [ref:krauss-2008]
- Citation: Krauss, T.F., "Why do we need slow light?" *Nat. Photonics* 2, 448 (2008); also Baba, T., "Slow light in photonic crystals," *Nat. Photonics* 2, 465 (2008).
- Type: paper (review pair)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Slow-light in photonic-crystal waveguides, group-velocity engineering. Background for cipher's claim that internal-cavity geometry creates frequency-dependent confinement.

### [ref:purcell-tradeoff-2022]
- Citation: e.g. "On the trade-off between mode volume and quality factor in dielectric nanocavities optimized for Purcell enhancement," *ACS Photonics / arXiv 2211* (2022) and surrounding literature.
- Type: concept-line (multiple papers)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: F_p ∝ Q/V; diffraction-limited V ≳ (λ/2n)³; sub-diffraction needs plasmonic/MIM (Ohmic-loss penalty). Sets the bound GWC's narrowband traps must respect.

### [ref:john-1987]
- Citation: John, S., "Strong Localization of Photons in Certain Disordered Dielectric Superlattices," *Phys. Rev. Lett.* 58, 2486 (1987).
- Type: paper (foundational)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Theoretical foundation of photon Anderson localization. Co-founding paper of photonic-crystal field with Yablonovitch 1987.

### [ref:wiersma-1997]
- Citation: Wiersma, D.S., Bartolini, P., Lagendijk, A. & Righini, R., "Localization of light in a disordered medium," *Nature* 390, 671 (1997).
- Type: paper
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: First experimental claim of 3D photon Anderson localization (later disputed and re-tested). Reference for "wave localization in disordered media" as a GWC alternative absorption channel.

### [ref:schwartz-2007]
- Citation: Schwartz, T., Bartal, G., Fishman, S. & Segev, M., "Transport and Anderson localization in disordered two-dimensional photonic lattices," *Nature* 446, 52 (2007).
- Type: paper
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Clean 2D demonstration with imposed Δn ~ 10⁻⁴ disorder. Shows tiny disorder is enough to localize — relevant to cipher's "frustration-overtone {5,7,9,11,13}" framing as a controlled-disorder Anderson-style absorber.

### [ref:segev-silberberg-2013]
- Citation: Segev, M., Silberberg, Y. & Christodoulides, D.N., "Anderson localization of light," *Nat. Photonics* 7, 197 (2013).
- Type: paper (review)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Modern review of photonic Anderson localization. Maps the field as of 2013.

### [ref:carniglia-mandel-1971]
- Citation: Carniglia, C.K. & Mandel, L., "Quantization of Evanescent Electromagnetic Waves," *Phys. Rev. D* 3, 280 (1971).
- Type: paper (foundational)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Quantized-photon framework for FTIR / evanescent-wave coupling. Cornerstone for the "bicone × bicone is tunneling" reframe.

### [ref:spielmann-1994]
- Citation: Spielmann, Ch., Szipöcs, R., Stingl, A. & Krausz, F., "Tunneling of optical pulses through photonic band gaps," *Phys. Rev. Lett.* 73, 2308 (1994).
- Type: paper
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Optical-pulse tunneling through PBG stack, group-delay measurement triggering the superluminal/Hartman debate. Reference for the photon-tunneling experimental tradition.

### [ref:winful-2006]
- Citation: Winful, H.G., "Tunneling time, the Hartman effect, and superluminality: A proposed resolution of an old paradox," *Phys. Rep.* 436, 1 (2006).
- Type: paper (review)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Resolves Hartman effect: tunneling delay = stored-energy lifetime, not transit time. The constraint GWC must respect when describing inter-cavity transport speeds.

### [ref:nimtz-2008]
- Citation: Nimtz, G., "Tunneling Confronts Special Relativity," *Found. Phys.* 41, 1193 (2011) and earlier microwave-tunneling papers (1990s onward).
- Type: paper (concept-line, multiple)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Microwave evanescent-waveguide tunneling experiments. Demonstrate photon tunneling at GHz behaves classically (Maxwell + phase-time) — same physics scales from optical to microwave to GWC's 27 MHz operating range.

### [ref:gorodetsky-ilchenko-1999]
- Citation: Gorodetsky, M.L. & Ilchenko, V.S., "Optical microsphere resonators: optimal coupling to high-Q whispering-gallery modes," *J. Opt. Soc. Am. B* 16, 147 (1999).
- Type: paper (foundational)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: WGM-fiber critical-coupling theory. Defines the matching condition (Q_int = Q_coupling) that takes a trap into a sink — the design principle GWC needs for the bicone × bicone DC-collapse.

### [ref:smith-boyd-2004]
- Citation: Smith, D.D., Chang, H., Fuller, K.A., Rosenberger, A.T. & Boyd, R.W., "Coupled-resonator-induced transparency," *Phys. Rev. A* 69, 063804 (2004).
- Type: paper (foundational)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Two coupled high-finesse cavities cancel on-resonance absorption (CRIT). The *opposite* of what GWC wants, and a warning that mag_ratio ≈ 1.0003 may be a CRIT regime. Also lists Xu et al. 2006 chip demonstration.

### [ref:deng-haug-yamamoto-2010]
- Citation: Deng, H., Haug, H. & Yamamoto, Y., "Exciton-polariton Bose-Einstein condensation," *Rev. Mod. Phys.* 82, 1489 (2010).
- Type: paper (review)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Microcavity exciton-polariton BEC review. Polaritons trapped via both photonic (cavity) and excitonic (QW) components — a precedent for hybrid trapping geometries that combine GWC's cavity engineering with material-side resonances.

### [ref:coupled-cavity-rabi]
- Citation: Concept line — "vacuum Rabi splitting / normal-mode splitting in coupled photonic cavities" (multiple sources, e.g. Sato, Tanaka, Notomi et al. 2011 *Nat. Photonics* "Strong coupling between distant photonic nanocavities and its dynamic control").
- Type: concept-line
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Two coupled cavities show normal-mode splitting whose magnitude depends on the gap (exponential evanescent overlap). Gap-dependence test would directly confirm the bicone × bicone mode is tunneling-coupled.

### [ref:fractional-tunneling-2013]
- Citation: e.g. "Fractional tunnelling resonance in plasmonic media," *Sci. Rep.* 3, 2423 (2013).
- Type: paper
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Microwave / negative-permittivity demonstration that tunneling resonances persist with 1/m skin-depth dependence on the m-th evanescent mode. Reference for tunneling at the same scale GWC operates.
