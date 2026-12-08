# Literature Review — Cavity Coupling, CMT, and Photonic Crystals

**Date:** 2026-05-14
**Scope:** Coupled-mode theory, photonic-crystal cavities, whispering-gallery resonators, microwave/SRF cavity coupling, coupled-cavity QED arrays, drive-invariant phenomena, polygonal-to-cylindrical mode crossover.
**Time cap:** 45 min. Companion agents are covering wave-compute history, photon trapping, materials, and math/adjacent topics — those areas are deliberately out of scope here.
**Honesty stance:** Where GWC has re-discovered textbook physics, the doc says so plainly. Where the finding genuinely extends prior art, the case is made cautiously.

---

## Question

For each major GWC FDTD finding (aperture −41 dB at 28% R, shared-wall radiation cascade, bicone × bicone near_field DC-collapse, prism_7fold drive-invariant 2.8% BW envelope, prism_11fold 2.9% CV with 25-peak spectrum, prism_13fold approach to Bessel/cylinder regime, K-nacci scale ladder), what does the established literature on coupled-mode theory and cavity physics predict, and how does the GWC observation compare?

---

## State of the art (per area)

### A. Coupled-mode theory (CMT) — Haus / Manolatou / Suh-Wang-Fan

The canonical temporal CMT framework was set by Haus's *Waves and Fields in Optoelectronics* (1984) and extended for resonance-channel add/drop filters by Manolatou et al. (IEEE JQE 35, 1322, 1999) [ref:manolatou-1999]. Suh, Wang & Fan (IEEE JQE 40, 1511, 2004) [ref:suh-wang-fan-2004] extended TCMT to multimode lossless cavities with a formal direct-transmission pathway, enabling Fano-resonance description and a general criterion for non-orthogonal modes. Fan, Suh & Joannopoulos (JOSA A 20, 569, 2003) [ref:fan-suh-joannopoulos-2003] derived TCMT for the Fano resonance specifically. The arxiv 2023 review (2312.03539) [ref:tcmt-nonlinear-review-2023] surveys nonlinear extensions.

What CMT predicts for *aperture-coupled* cavities: the coupling rate κ scales with the field overlap integral across the aperture; for sub-wavelength apertures the behavior is governed by Bethe's small-hole theory (see B). For cavities sharing a *wall* with thin coupling features (irises/slots), κ is set by the slot polarizability and can be much larger than aperture coupling; this is the foundation of waveguide-bandpass-filter design (Pozar, Cameron-Mansour-Kudsia microwave filter texts).

### B. Bethe small-aperture coupling

Bethe (Phys. Rev. 66, 163, 1944) [ref:bethe-1944] solved diffraction by a small circular hole in a perfect conductor. The transmitted-power scaling is **(a/λ)⁴** for a hole of radius a — i.e. coupling drops as the fourth power of frequency-normalized aperture size. The diffracted field is reproduced by an in-plane magnetic dipole and a normal electric dipole at the hole. This is the workhorse formula for Bethe-hole couplers (typical −10 to −30 dB designs in microwave practice) [ref:bethe-coupler-20db].

### C. Photonic-crystal cavities

Yablonovitch (PRL 58, 2059, 1987) [ref:yablonovitch-1987] founded the photonic-bandgap field. Joannopoulos's *Photonic Crystals* book is the canonical reference. Johnson, Fan, Mekis & Joannopoulos (APL 78, 3388, 2001) [ref:johnson-fan-2001] introduced the multipole-cancellation mechanism: cavities can reach Q≥10³ even *without* a complete photonic bandgap by zeroing the lowest multipole moment of the far-field radiation. Akahane, Asano, Song & Noda (Nature 425, 944, 2003) [ref:akahane-noda-2003] demonstrated Q ~ 45,000 in an L3 silicon-slab cavity; Song, Noda et al. (Nature Materials 4, 207, 2005) [ref:song-noda-2005] reported a double-heterostructure nanocavity at Q ~ 600,000. Theoretical Q can reach ~10⁷ in tapered nanobeam cavities; measured values cluster around 7.5×10⁵ [ref:nanobeam-cavity-q].

### D. Whispering-gallery-mode (WGM) resonators

Vahala's *Nature* review (424, 839, 2003) [ref:vahala-2003] is the foundational survey. Microtoroid resonators reach Q > 10⁸ (Armani, Kippenberg, Spillane, Vahala 2003; Min et al. 2009 with surface-plasmon WGMs) [ref:armani-kippenberg-2003]. WGM modes are Bessel-function-based in cylindrical/spherical geometry; in polygonal cavities the mode path is itself polygonal but the eigenfunctions remain Bessel-like at high N.

### E. Microwave/SRF cavity arrays

Pozar's *Microwave Engineering* [ref:pozar-microwave] documents aperture, slot, and iris coupling for waveguide-cavity systems. Padamsee (arxiv 1501.07129) [ref:padamsee-srf-2015] surveys SRF cavity-cavity coupling via end-cell irises in particle-accelerator linacs — coupling strength is set by iris geometry and waveguide-matching post location. Cell-to-cell coupling κ in multi-cell SRF cavities is typically 1–3% of the resonant frequency.

### F. Coupled-cavity QED arrays

Hartmann, Brandão, Plenio (Nature Phys. 2, 849, 2006) [ref:hartmann-brandao-plenio-2006] and Greentree, Tahan, Cole, Hollenberg (Nature Phys. 2, 856, 2006) [ref:greentree-2006] independently proposed Bose-Hubbard / Mott-insulator phases of light in arrays of coupled microcavities. Hartmann, Brandão, Plenio (Laser Photon. Rev. 2, 527, 2008) [ref:hartmann-2008-review] reviews the field. Yariv, Xu, Lee & Scherer (Opt. Lett. 24, 711, 1999) [ref:yariv-1999-crow] introduced CROWs — coupled-resonator optical waveguides — with tight-binding-like dispersion: ω(k) = ω₀ + κ·cos(k·d). Ma, Roberts, Houck & Carusotto (Nature 566, 51, 2019) [ref:ma-houck-2019] realized a dissipatively stabilized Mott insulator of microwave photons in a superconducting-circuit lattice.

### G. Photonic molecules — bonding/antibonding mode splitting

Boriskina (MIT chapter 2010) [ref:boriskina-2010] reviews photonic molecules: when two cavities couple evanescently in the near field, the degenerate single-cavity mode splits into bonding (lower-frequency, in-phase) and antibonding (higher-frequency, π out-of-phase) supermodes, frequency-split by 2κ. Strong coupling shows clear anticrossing in the dispersion. The bonding mode concentrates field in the inter-cavity region.

---

## Claim/technique mapping table

| GWC finding | Closest prior-art result | What prior art predicts | Verdict |
|-------------|--------------------------|--------------------------|---------|
| Aperture −41 dB at 28% R (Test O/O2) | Bethe (a/λ)⁴ scaling [ref:bethe-1944] | Sub-wavelength aperture transmission is fourth-power-suppressed; −40 dB regime is *expected* for small holes | **Re-discovery of Bethe's law.** The 28%-R aperture is sub-wavelength relative to the operating mode; −41 dB is exactly the Bethe regime. The GWC hypothesis that aperture coupling could form Level-1 meta-cavities was implicitly assuming we'd be in the *strong*-coupling regime, but we're in Bethe's weak-coupling regime by aperture-size construction. |
| Shared-wall radiation cascade (Option B, untested) | Iris-coupled SRF cells [ref:padamsee-srf-2015]; Manolatou direct-coupled photonic cavities [ref:manolatou-1999] | Shared-wall slot coupling is typically 1–10% of f₀, i.e. 30–60 dB stronger than equivalent Bethe-hole coupling. CMT predicts strong supermode splitting (bonding/antibonding ~ 2κ). | **Consistent with prior art.** SRF practice strongly suggests shared-wall coupling will work where aperture failed. GWC's intuition is correct but un-novel — this is bread-and-butter microwave-filter physics. |
| Bicone × bicone near_field 27 MHz DC-lock | Bonding-mode supermode of photonic-molecule [ref:boriskina-2010]; bonding-mode field concentrates in inter-cavity region | Two near-field-coupled identical cavities form bonding (low-f) + antibonding (high-f) supermodes. Strong coupling can drag the bonding mode arbitrarily low. | **Likely re-discovery of bonding-mode collapse**, with a twist. The 27 MHz centroid is consistent with strong-coupling bonding-mode regime where κ ≈ ω₀ (the limit beyond CMT validity). However, prior art does *not* describe a "single-peak collapse" from a multi-peak drive — it predicts a doublet (bonding + antibonding). The single-peak nature is the genuine puzzle; the low-frequency lock itself is not. |
| prism_7fold near_field BW std/mean = 2.8% (drive-invariant envelope) | None directly. Closest: Yablonovitch photonic-bandgap mode-localization [ref:yablonovitch-1987]; photonic-quasicrystal localized modes (Q ~ 20k) | PBG and quasicrystal cavities support frequency-pinned localized modes, but envelope-width invariance under *drive parameter* is not a textbook result. CMT predicts Q is a property of cavity + load, not drive amplitude or shape. | **Plausible extension of prior art.** Drive-invariance of the spectral *envelope* (not just the mode frequencies) is a stronger statement than CMT linearity. If real and not an FDTD artifact, this would be a contribution. Caveat: needs to be tested against a CMT prediction — for a linear lossless cavity, every line should be drive-shape-invariant by superposition; the question is whether GWC's measure (BW std/mean across drive parameters) is just re-confirming linearity at exotic resolution. |
| prism_11fold near_field 2.9% CV with 25-peak high-density spectrum | High-order WGM spectra in cylindrical cavities; nonlinear-CMT multi-mode cavities [ref:tcmt-nonlinear-review-2023] | Polygonal cavities support more modes than cylinders at the same area because of corner-induced symmetry breaking. Mode density scales roughly with N×(area)/(λ²) for N-fold. | **Mostly consistent.** 25 peaks at high N is in the expected mode-density range. The tightness of CV (2.9%) at high mode density is novel — typically more modes means broader envelope, not tighter. |
| prism_13fold first-order Chebyshev suppressed (0.70% vs octa 1.41%) | N→∞ polygon-to-cylinder convergence [ref:nrpsrr-csrr-convergence] | Regular N-gon cavity eigenfrequencies converge to circular-cylinder Bessel-mode frequencies as N→∞. Convergence is fast: 0.1% errors at N ~ 150. | **Consistent and predicted.** The 13-fold Chebyshev suppression IS the polygon→cylinder asymptotic. {7,11,13} are smoothly approaching the Bessel limit. The "anomaly" is the *path* (rotational-symmetry rationals 2cos(2π/N) governing the Chebyshev coefficient), which is a correct CMT prediction for polygonal symmetry, not new physics. |
| K-nacci scale ladder (cell K=2, cluster K=3, region K=5, device K=8) | CROW dispersion [ref:yariv-1999-crow]; coupled-cavity-QED Bose-Hubbard arrays [ref:hartmann-2008-review] | Tight-binding ω(k) = ω₀ + κ·cos(k·d) — single hopping integral per array. No "K-nacci" scaling structure in the standard literature. | **Genuinely novel framing if real, but unfalsified.** Standard coupled-cavity-array theory uses one hopping rate; GWC's claim is that the *order* of the recurrence increases with scale. This is not contradicted by prior art (the K=2 case = standard tight-binding), but it is also not predicted. Needs a falsifiable test. |

---

## Where GWC findings are consistent with established physics (sanity check)

1. **Aperture coupling weakness.** The −41 dB measurement is exactly Bethe-regime behavior. Our framework's empirical falsification of aperture-coupling-as-Level-1-mechanism corresponds to discovering, at high resolution, what microwave engineers have known since 1944.
2. **Shared-wall coupling expected to be strong.** SRF and microwave-filter practice strongly suggest Option B will work. We are not on the verge of a contradiction here — we are about to test something that has worked in industry for decades.
3. **Polygon → cylinder Bessel asymptotic.** The prism_13fold suppression IS the predicted convergence. The Chebyshev coefficient `2cos(2π/N)` is the polygonal-symmetry correction factor; nothing in prior art is violated.
4. **Bonding-mode low-frequency drag.** Two near-field-coupled identical cavities producing a low-frequency mode is bonding-supermode physics, well-documented in photonic molecules and cavity QED.
5. **Mode density scales with N.** prism_11fold's 25-peak spectrum is in the expected range for a polygonal cavity with high rotational symmetry.

## Where GWC findings are genuinely novel (the contribution)

1. **Drive-invariant spectral envelope at {7}-fold.** The 2.8% BW std/mean across drive parameters is not a documented prior result. Linear-CMT predicts mode-frequency invariance under drive, but envelope *width* depends on coupling-to-loss ratio, which is a structural property and should be drive-invariant — *if the cavity is linear*. The {7}-fold cavity passing this test at 2.8% suggests a structural narrow-band attractor, not just linearity. **Falsifiable claim:** an octahedron should also be drive-invariant if linear. The fact that it isn't (75.6% BW variance per the comprehensive test) suggests {7} has a narrowing mechanism the octahedron lacks.
2. **K-nacci scale ladder.** No prior coupled-cavity-array work uses recurrence order as a scale parameter. If empirically validated this would be a new structural axis for coupled-cavity-array design.
3. **Single-peak DC collapse from a multi-peak drive in a coupled-cavity pair.** Photonic-molecule literature predicts doublets, not singlets. If the bicone × bicone near_field readout is genuinely single-peak (and not a readout-aperture artifact), this is anomalous w.r.t. standard photonic-molecule theory and worth deeper investigation.
4. **Topology-independent {N}-fold lock at N ∈ {7, 11}.** prism-extended JJ data shows the lock survives across topologies, which is a stronger structural claim than Yablonovitch-style band-gap localization.

## Where we may have re-discovered known results

- **Aperture −41 dB.** This is Bethe (a/λ)⁴ scaling. Should be flagged in our internal documentation as a re-confirmation, not a discovery. (See Test O write-up.)
- **Shared-wall expected to be strong.** Standard waveguide-filter physics. Frame Option B testing as confirmation, not exploration.
- **prism_13fold polygon-to-Bessel crossover.** Predicted by NRPSRR convergence work and general N-gon-eigenfrequency theory. Our Chebyshev framing is novel terminology, but the mathematics is the polygon-to-cylinder asymptotic.
- **Bonding-mode supermode in coupled cavities.** Photonic-molecule literature has covered this in detail since the 2000s. Our 27 MHz finding is partly a re-discovery; the *single-peak* aspect (vs predicted doublet) is the genuine open question.

## Where established physics says we should have done something differently (warnings)

1. **The aperture sweep should have started small.** Bethe's law would have told us −40 dB regime is expected for sub-wavelength apertures. We could have skipped Test O entirely had we cited Bethe in pre-registration. **Action:** for future coupling tests, compute Bethe-coupling estimate first, then test only in the regime where significant κ is plausible.
2. **CMT predicts a doublet for two coupled cavities, not a singlet.** The bicone × bicone single-peak result needs a CMT consistency check. If we're seeing a singlet where prior art predicts a doublet, either (a) the antibonding mode is below readout sensitivity, (b) the readout aperture geometrically misses the antibonding mode's spatial signature, or (c) we are observing a genuinely non-CMT regime. Each option implies a different follow-up test.
3. **The K-nacci ladder needs a falsifiable test.** Tight-binding theory predicts a single hopping integral; we are claiming the recurrence *order* changes with scale. This needs an explicit prediction (e.g., "at the cluster scale, the dispersion has three frequencies satisfying the tribonacci recurrence") that can be measured against prior CROW dispersion work.
4. **Drive-invariance claim needs a CMT-linearity sanity check.** For any linear lossless cavity, drive-shape invariance of the mode structure follows trivially from superposition. Our 2.8% BW envelope claim only matters if the *envelope width* is invariant under nonlinear/dissipative perturbation. Need a CMT-baseline calc to know what invariance level a generic linear cavity would show.

---

## Sources

### External (slugged)
- [ref:manolatou-1999] — coupled-mode add/drop filter foundation
- [ref:suh-wang-fan-2004] — multimode TCMT
- [ref:fan-suh-joannopoulos-2003] — Fano resonance TCMT
- [ref:tcmt-nonlinear-review-2023] — nonlinear TCMT review (arxiv 2312.03539)
- [ref:bethe-1944] — small-hole diffraction theory
- [ref:bethe-coupler-20db] — Bethe-hole coupler design example
- [ref:yablonovitch-1987] — photonic bandgap (already in BIB)
- [ref:johnson-fan-2001] — multipole cancellation high-Q mechanism
- [ref:akahane-noda-2003] — Q ~ 45k L3 cavity
- [ref:song-noda-2005] — Q ~ 600k double-heterostructure nanocavity
- [ref:nanobeam-cavity-q] — nanobeam Q ~ 7.5×10⁵
- [ref:vahala-2003] — *Optical microcavities* Nature review
- [ref:armani-kippenberg-2003] — microtoroid Q > 10⁸
- [ref:pozar-microwave] — microwave-engineering textbook
- [ref:padamsee-srf-2015] — SRF cavity coupling design
- [ref:hartmann-brandao-plenio-2006] — strongly interacting polaritons in cavity arrays
- [ref:greentree-2006] — quantum phase transitions of light
- [ref:hartmann-2008-review] — coupled-cavity-array many-body review
- [ref:yariv-1999-crow] — coupled-resonator optical waveguide
- [ref:ma-houck-2019] — dissipatively stabilized photonic Mott insulator
- [ref:boriskina-2010] — photonic molecules and spectral engineering
- [ref:nrpsrr-csrr-convergence] — N-sided polygon split-ring → circular convergence

### Internal
- `tests/test_jj_comprehensive_2026-05-13.md` (bicone DC collapse, prism_7fold lock) [ref:gwc-test-jj-comprehensive-2026-05-13]
- `tests/test_jj_prism_extended_2026-05-14.md` (prism_11/13 Chebyshev) [ref:gwc-test-jj-prism-extended-2026-05-14]
- Test O / O2 aperture sweep results (referenced verbally in user task; if a write-up doc exists, slug it)
- Memory: [[project_internal_geometry_discovery]], [[project_hpc039_heptagonal_resonance]], [[project_bicone_near_field_dc_collapse]], [[project_seven_fold_spectral_lock_jj]]

---

## To add to BIBLIOGRAPHY.md

```
### [ref:manolatou-1999]
- Citation: Manolatou, C., Khan, M.J., Fan, S., Villeneuve, P.R., Haus, H.A. & Joannopoulos, J.D., "Coupling of Modes Analysis of Resonance Channel Add-Drop Filters," IEEE J. Quantum Electron. 35, 1322 (1999).
- Type: paper (foundational CMT)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external / partial-read (Stanford PDF available)
- Notes: Canonical CMT treatment of resonance add-drop filters with two degenerate modes.

### [ref:suh-wang-fan-2004]
- Citation: Suh, W., Wang, Z. & Fan, S., "Temporal Coupled-Mode Theory and the Presence of Non-Orthogonal Modes in Lossless Multimode Cavities," IEEE J. Quantum Electron. 40, 1511 (2004).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Multi-mode TCMT extension; criterion for non-orthogonal modes; Fano-capable formalism.

### [ref:fan-suh-joannopoulos-2003]
- Citation: Fan, S., Suh, W. & Joannopoulos, J.D., "Temporal Coupled-Mode Theory for the Fano Resonance in Optical Resonators," J. Opt. Soc. Am. A 20, 569 (2003).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Fano-resonance TCMT formulation. Relevant to GWC interference between direct and resonant pathways.

### [ref:tcmt-nonlinear-review-2023]
- Citation: "Temporal coupled-mode theory in nonlinear resonant photonics: From basic principles to contemporary systems with 2D materials, dispersion, loss, and gain," arxiv 2312.03539 (2023).
- Type: paper (review)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Modern TCMT review including nonlinear and dissipative extensions.

### [ref:bethe-1944]
- Citation: Bethe, H.A., "Theory of Diffraction by Small Holes," Phys. Rev. 66, 163 (1944).
- Type: paper (foundational)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external / partial-read
- Notes: (a/λ)⁴ transmission scaling for sub-wavelength apertures. Predicts the −40 dB regime our Test O and O2 measured. Aperture treated as in-plane magnetic dipole + normal electric dipole.

### [ref:bethe-coupler-20db]
- Citation: "Design of 20 dB Bethe-hole Waveguide Coupler," IEICE / Academia.edu engineering reference.
- Type: paper / engineering reference
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Concrete example of Bethe-hole coupler design hitting −20 dB; confirms our −41 dB is in the deep-Bethe regime.

### [ref:johnson-fan-2001]
- Citation: Johnson, S.G., Fan, S., Mekis, A. & Joannopoulos, J.D., "Multipole-cancellation mechanism for high-Q cavities in the absence of a complete photonic band gap," Appl. Phys. Lett. 78, 3388 (2001).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: High-Q without full bandgap via multipole cancellation. Q ≥ 10³ design recipe.

### [ref:akahane-noda-2003]
- Citation: Akahane, Y., Asano, T., Song, B.-S. & Noda, S., "High-Q photonic nanocavity in a two-dimensional photonic crystal," Nature 425, 944 (2003).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Q ~ 45k L3 cavity benchmark.

### [ref:song-noda-2005]
- Citation: Song, B.-S., Noda, S., Asano, T. & Akahane, Y., "Ultra-high-Q photonic double-heterostructure nanocavity," Nature Materials 4, 207 (2005).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Q ~ 600k double-heterostructure photonic-crystal slab cavity. State-of-art for monolithic photonic-crystal Q at the time.

### [ref:nanobeam-cavity-q]
- Citation: 1D photonic-crystal nanobeam cavities (Quan, Loncar et al.) — measured Q ~ 7.5×10⁵, theoretical Q ~ 1.4×10⁷.
- Type: concept-line / patent (US8798414B2 is one specific design)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Tapered five-hole 1D photonic-crystal mirror nanobeam. Q-engineering frontier.

### [ref:vahala-2003]
- Citation: Vahala, K.J., "Optical microcavities," Nature 424, 839 (2003).
- Type: paper (review)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external / partial-read (MIT QS3 PDF available)
- Notes: Foundational microcavity review. Microtoroid Q > 10⁸.

### [ref:armani-kippenberg-2003]
- Citation: Armani, D.K., Kippenberg, T.J., Spillane, S.M. & Vahala, K.J., "Ultra-high-Q toroid microcavity on a chip," Nature 421, 925 (2003).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Microtoroid demonstration Q > 10⁸. Benchmark for WGM-Q achievable on-chip.

### [ref:pozar-microwave]
- Citation: Pozar, D.M., *Microwave Engineering*, 4th ed., Wiley.
- Type: textbook
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external / partial-read (PDF available archive.org)
- Notes: Standard reference on aperture, slot, and iris coupling for waveguide-cavity systems.

### [ref:padamsee-srf-2015]
- Citation: Padamsee, H., "Design Topics for Superconducting RF Cavities and Ancillaries," arxiv 1501.07129 (2015).
- Type: paper (review)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: SRF cavity-cavity coupling via end-cell irises. Cell-cell κ typically 1–3% of f₀. Background for GWC's Option B shared-wall test.

### [ref:hartmann-brandao-plenio-2006]
- Citation: Hartmann, M.J., Brandão, F.G.S.L. & Plenio, M.B., "Strongly Interacting Polaritons in Coupled Arrays of Cavities," Nature Phys. 2, 849 (2006).
- Type: paper (foundational)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Bose-Hubbard / Mott-insulator phases of light in cavity arrays. Foundational for our K-nacci scale ladder framing comparison.

### [ref:greentree-2006]
- Citation: Greentree, A.D., Tahan, C., Cole, J.H. & Hollenberg, L.C.L., "Quantum Phase Transitions of Light," Nature Phys. 2, 856 (2006).
- Type: paper (foundational)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Photon-blockade-mediated Mott transitions in coupled cavity arrays. Independent companion to Hartmann-Brandão-Plenio.

### [ref:hartmann-2008-review]
- Citation: Hartmann, M.J., Brandão, F.G.S.L. & Plenio, M.B., "Quantum many-body phenomena in coupled cavity arrays," Laser Photon. Rev. 2, 527 (2008).
- Type: paper (review)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: 2008 review of coupled-cavity-array many-body physics. Standard reference; tight-binding hopping is the universal model.

### [ref:yariv-1999-crow]
- Citation: Yariv, A., Xu, Y., Lee, R.K. & Scherer, A., "Coupled-resonator optical waveguide: a proposal and analysis," Opt. Lett. 24, 711 (1999).
- Type: paper (foundational)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Tight-binding ω(k) = ω₀ + κ·cos(k·d). Background for GWC K-nacci scale-ladder claim. Standard CROW theory uses *one* hopping integral; K-nacci proposes recurrence-order increase with scale.

### [ref:ma-houck-2019]
- Citation: Ma, R., Saxberg, B., Owens, C., Leung, N., Lu, Y., Simon, J. & Schuster, D.I., "A dissipatively stabilized Mott insulator of photons," Nature 566, 51 (2019).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Experimental realization of photonic Mott insulator via dissipation. Closest experimental analog to coupled-cavity-array many-body physics.

### [ref:boriskina-2010]
- Citation: Boriskina, S.V., "Photonic Molecules and Spectral Engineering," in *Photonic Microresonator Research and Applications*, Springer (2010); MIT DSpace 1721.1/88589.
- Type: book chapter (review)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external / partial-read (DSpace PDF available)
- Notes: Photonic-molecule mode splitting (bonding/antibonding supermode). Foundational for explaining bicone × bicone DC-lock as bonding-supermode-collapse candidate.

### [ref:nrpsrr-csrr-convergence]
- Citation: "Mathematical Modeling, Equivalent Circuit Analysis and Genetic Algorithm Optimization of an N-sided Regular Polygon Split Ring Resonator (NRPSRR)," ScienceDirect/Procedia Engineering (2012).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: N-sided polygon split-ring eigenfrequency converges to circular SRR as N→∞. Direct background for prism_13fold approach to Bessel/cylinder regime.
```

---

## Maintenance log entry (to append)

```
- 2026-05-14 (cavity-coupling lit review): `13_lit_review_cavity_coupling_2026-05-14.md` landed. Added ~21 new external slugs (Manolatou, Suh-Wang-Fan, Fan-Suh-Joannopoulos, TCMT nonlinear review, Bethe 1944, Bethe coupler reference, Johnson-Fan multipole, Akahane-Noda L3, Song-Noda double-hetero, nanobeam Q, Vahala 2003 microcavity review, Armani-Kippenberg microtoroid, Pozar textbook, Padamsee SRF, Hartmann-Brandão-Plenio 2006, Greentree 2006, Hartmann 2008 review, Yariv CROW 1999, Ma-Houck 2019 photonic Mott, Boriskina photonic molecules, NRPSRR-CSRR convergence). Reused [ref:yablonovitch-1987]. `Used in:` updates applied for [ref:gwc-test-jj-comprehensive-2026-05-13] and [ref:gwc-test-jj-prism-extended-2026-05-14].
```
