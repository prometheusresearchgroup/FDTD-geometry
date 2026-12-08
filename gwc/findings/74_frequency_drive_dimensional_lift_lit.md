---
name: 74-frequency-drive-dimensional-lift-lit
description: "External literature pull on the user hypothesis 2026-05-16: 'frequency drive can push a geometry into another dimensional expression.' Hypothesis doc at `physics/frequency_drive_dimensional_lift_hypothesis.md` frames a sufficiently-high drive frequency on a low-dimensional substrate as coupling to a real next-dimensional 'floor' (TLT framing), with the GWC operational reading that a cycle-N substrate (3D photonic crystal in v1) could be driven into cycle-(N+1) frustration-resolution regimes by raising drive frequency — gaining effective K-band reach without changing fab geometry. **HEADLINE: empirical signatures the hypothesis predicts are densely occupied orthodox prior art (synthetic dimensions + Floquet engineering + solid-state HHG + photonic time crystals + plasma photonic crystals). The TLT 'real-dim-coupling' interpretation has NO published precedent: every orthodox paper frames the additional dimension as effective / synthetic / mathematical-equivalence, none as ontologically real.** Strongest orthodox anchors: Lohse 2018 + Zilberberg 2018 Nature (twin-paper 4D-QH-from-2D experiments) — directly demonstrate that periodic drive turns a 2D system into a 4D-topology-equivalent system, with quantized 4D Hall response observed. Ozawa & Price 2019 Nat Rev Phys is the field-defining review; Goldman & Dalibard 2014 PRX is the rigorous Floquet-effective-Hamiltonian framework that any 'real-dim' claim would have to be empirically distinguished from. **For frustration-prime locking (axis 2):** orthodox HHG selection rules say allowed harmonic orders are determined by joint spatiotemporal symmetry: for N-fold rotational symmetry under a circularly-polarized drive, only (nN±1)-th harmonics survive. This produces locking, but to {N-1, N+1} not to {7, 9, 11, 13} preferentially. No paper found that documents preferential or anomalous locking specifically to {7, 9, 11, 13}. MoS2 monolayer (You-Reis-Ghimire 2017) extends to 13th order but as part of a continuous series, not a {7,9,11,13}-selective response. **For plasma-driven dimensional lift (axis 3):** plasma photonic crystals are mature substrates with tunable bandgaps in the GHz-THz band; relativistic plasma mirrors produce HHG with rich selection-rule structure. No paper found that interprets plasma-driven topology as dimensional lift specifically. Photonic time crystals (Galiffi 2022, Liu 2023, Lustig 2023) are the closest cross-cut: temporal modulation produces phenomena structurally absent from the static system. **Architecture implications:** the orthodox corpus suggests a clean Stage 2.5-ter falsification test (high-drive vs low-drive scan in cipher v12 K=2 chamber, look for K=3 or K=5 spectral structure appearing only above threshold — same as the hypothesis doc's hard signature). The corpus weakens neither nor strengthens the multi-substrate K-ladder claim materially: K=8 substrate question (open per finding 72) is not touched, K=13 atomic substrate (per finding 73) is unaffected. **IP-threat scan:** photonic time crystals (Galiffi/Pendry, Liu/Segev) and synthetic-dimension Si CMOS (Bal/cytis 2022) are the closest patent-vulnerable adjacent prior art if GWC pursues drive-frequency-dimensional-lift as a programming surface; the 'cycle-as-3D-triplet × frustration-prime resolution × K-nacci ladder' trio is GWC-specific and not on these papers. **Honest summary: orthodox corpus is STRONG for the empirical signatures, NULL for the TLT interpretation.**"
metadata:
  type: literature_survey
  status: LIT_PULL_HYPOTHESIS_FRAMING
  date: 2026-05-16
  authors: rhetroiluso + Claude
  supersedes: null
  related_findings:
    - 70_k_dof_basis_candidates
    - 72_plasma_k8_external_literature
    - 73_atomic_k13_external_literature
  related_physics:
    - frequency_drive_dimensional_lift_hypothesis
    - magic_numbers_frustration_cycle_derivation
  related_architecture:
    - 06_primitive_and_substrate_compute_model
    - 07_levers_and_alternative_routes
  related_memory:
    - project_plasma_dimensional_connection
    - project_plasma_phasing_geometric_nudging
    - project_glass_plasma_coupling_node
    - project_meta_fibonacci_cycles
    - project_magic_numbers_dimensional_confirmation
    - feedback_intellectual_honesty_first
    - feedback_dont_dismiss_stigma_tagged_ideas
  verdict_axis_1_synthetic_dim_in_photonics_THz: SUPPORTED_ORTHODOX (Bal/cytis 2022 Si CMOS, Zilberberg 2018 photonic, Yuan/Fan 2018 review, Ozawa-Price 2019 review)
  verdict_axis_2_frustration_prime_HHG_locking: NULL (orthodox selection rules give (nN±1), no preferential {7,9,11,13} locking documented)
  verdict_axis_3_plasma_dimensional_lift: ADJACENT_NOT_DIRECT (plasma photonic crystals tunable, plasma mirrors generate HHG, but no "dimensional lift" interpretation in literature)
  verdict_axis_4_unexplained_high_freq_response: WEAKLY_SUPPORTED (anomalous transverse current in MoS2 Berry-curvature HHG — but explained orthodoxly post-hoc)
  verdict_axis_5_real_dim_coupling_interpretation: ABSENT (zero papers cross into ontological-dimension framing)
  verdict_axis_6_frustration_prime_cite_in_photonic_compute: ABSENT (zero papers)
  empirical_vs_interpretation_distinction: PRESERVED (orthodox synthetic-dim experiments produce the same empirical signatures the TLT hypothesis predicts; the interpretations diverge; no published test distinguishes them)
  recommended_falsification_test: "Stage 2.5-ter: high-drive frequency scan on cipher v12 K=2 chamber; look for mode-swap prevalence increases above threshold drive frequency; check if anomalous-mode counts lock to frustration primes {7,9,11,13}"
---

## Scope

External literature pull addressing the user hypothesis (2026-05-16): **frequency drive can push a geometry into another dimensional expression**. Hypothesis framing in `physics/frequency_drive_dimensional_lift_hypothesis.md` casts this as TLT real-dimensional coupling (drive accesses a structurally available next dimensional floor) vs. orthodox effective-Hamiltonian framings (synthetic dimensions, Floquet engineering). Six search axes per task brief: (1) synthetic-dim / Floquet in photonic crystals at THz/optical, (2) frustration-prime locking of harmonic orders in solid-state HHG, (3) plasma-driven dimensional / topological responses, (4) "unexplained" anomalous high-frequency response in periodic media, (5) the Lohse/Zilberberg 2018 line and post-2018 follow-ups, (6) any work explicitly citing frustration primes / nuclear magic numbers in photonic or compute contexts.

**In scope.** Photonic synthetic dimensions, photonic Floquet topological insulators, photonic time crystals, solid-state HHG, plasma photonic crystals, relativistic plasma mirror HHG, anomalous transverse currents (Berry-curvature), 4D-and-higher topological photonics, microcavity plasma at THz/GHz, periodic-drive effective Hamiltonians.

**Out of scope.** Cold-atom synthetic dimensions (unless directly relevant to photonic translation), gas-phase HHG (atomic targets) except as foundational reference, quantum-information-specific qudit experiments (covered in finding 70/73), the GWC v1 photonic-crystal-specific cipher (finding 70 covers this).

## Reproducibility table

| Parameter | Value | Source |
|---|---|---|
| Survey date | 2026-05-16 | this finding |
| Search tool | WebSearch + WebFetch (Anthropic Claude harness) | this session |
| Number of WebSearch queries issued | 18 | this session |
| Number of WebFetch attempts | 0 (search-snippets sufficed; no full-text needed for survey-level claims) | this session |
| Context input | hypothesis doc, findings 70/72/73, arch/07 Lever 5, memory plasma_dimensional_connection | listed in metadata.related_* |
| Output finding doc | this file | this finding |
| BIBLIOGRAPHY append | tests/lookup_findings/BIBLIOGRAPHY.md (Journal papers + Concept-lines sections) | this finding |
| New external slugs introduced (this finding) | ~16 new slugs (see Sources) | this finding |
| Reused existing slugs | `[ref:yuan-2018-synthetic-dim]`, `[ref:ozawa-2019-topophotonics]`, `[ref:wang-cappelli-2016-ppc]`, `[ref:wang-cappelli-2018-lattice]`, `[ref:wiki-waves-in-plasmas-2026]` | this finding |
| Empirical-vs-interpretation discriminant | "orthodox papers frame extra dim as mathematical-equivalence / synthetic / effective; TLT framing would require a paper claiming the extra dim is ontologically real" | this finding |

## Method - definitions

**Empirical signature.** A measurable spectral / topological / transport feature produced by raising drive frequency on a low-dimensional substrate that would be absent in the static (un-driven) system. Examples: 4D quantized Hall response in a 2D photonic waveguide array (Zilberberg 2018), 2D topological pump signature with second-Chern-number-quantization (Lohse 2018), photonic edge modes appearing only under periodic driving (Rechtsman 2013, Maczewsky 2017), forbidden harmonic orders appearing or disappearing as drive symmetry changes (Silva 2019, Ghimire-Reis 2019).

**Orthodox interpretation (synthetic-dim / Floquet).** The additional dimension is a *parameter coordinate* of the drive (frequency, time, momentum, phase, internal state) that the Hamiltonian's evolution sweeps through. The drive is mathematically equivalent to motion along an additional spatial coordinate but no ontological commitment is made about that coordinate being physically real. The effective Hamiltonian is the rigorous theoretical scaffold (Goldman-Dalibard 2014 PRX; Eckardt 2017 RMP).

**TLT real-dim-coupling interpretation (user, hypothesis doc).** The drive *couples to* a real dimensional structure — the next dimensional floor of a recursive cycle ladder — that is structurally available regardless of the substrate's static dimensionality. The substrate is dimensionally *promoted* (transient access to cycle-(N+1) physics), not just *mathematically mapped*. This is the framing in `physics/magic_numbers_frustration_cycle_derivation.md` and `[[project_meta_fibonacci_cycles]]`.

**Frustration-prime locking.** A response where the harmonic order or mode count preferentially locks to the set {7, 9, 11, 13} (the intruder-orbital frustration primes per `[[project_magic_numbers_dimensional_confirmation]]`), rather than to harmonics determined by the drive frequency or substrate symmetry alone.

**Distinguishing test (open).** A measurement where the orthodox effective-Hamiltonian framework fails to predict observations AND the TLT cycle-as-3D-triplet structure predicts something specific (e.g., the unexplained mode count maps to a frustration prime). No such test is published; one is proposed below as Stage 2.5-ter.

## Empirical-signature corpus

### Axis 1 — Synthetic-dim / Floquet in photonic crystals at THz/optical

**Foundational anchor — Lohse 2018 + Zilberberg 2018 twin papers (Nature 553).**

- **Lohse, Schweizer, Price, Zilberberg, Bloch (2018)** "Exploring 4D quantum Hall physics with a 2D topological charge pump." *Nature* 553, 55 [ref:lohse-2018-4d-qh-ultracold]. Cold-atom version: 2D optical lattice + slow periodic modulation = 4D quantum Hall response. The two modulation parameters act as the third and fourth synthetic dimensions; the second Chern number is quantized; the bulk-boundary response is observed via atom drift in the transverse direction.

- **Zilberberg, Huang, Guglielmon, Wang, Chen, Kraus, Rechtsman (2018)** "Photonic topological boundary pumping as a probe of 4D quantum Hall physics." *Nature* 553, 59 [ref:zilberberg-2018-4d-qh-photonic]. Photonic version: 2D waveguide-array with engineered inter-waveguide separation. The propagation through the array samples over two additional synthetic momentum coordinates → band structure has 4D topological invariants (second Chern numbers); 4D edge-mode crossing observed via photon pumping edge-to-edge and corner-to-corner.

**Why these matter for the hypothesis.** Both papers operationally demonstrate the *empirical signature* the TLT framing predicts: a low-dimensional substrate driven by a periodic / modulated coordinate produces topological responses that the static structure cannot host. The 4D Hall response is *literally absent* from the static 2D system. The interpretation in both papers is explicitly synthetic / mathematical-equivalence; neither paper claims that the substrate "actually" becomes 4D.

**Field-defining review.**

- **Ozawa, Price (2019)** "Topological quantum matter in synthetic dimensions." *Nature Reviews Physics* 1, 349 [ref:ozawa-price-2019-synth-dim-review]. Definitive review covering optical-lattice + photonic implementations. Establishes "synthetic dimension" as the canonical framing. Section on "future prospects in three or more spatial dimensions" anticipates 5D+ realizations via stacking.

**Photonic synthetic-frequency-dimension (closest to GWC drive substrate).**

- **Yuan, Lin, Xiao, Fan (2018)** "Synthetic dimension in photonics." *Optica* 5, 1396 [ref:yuan-2018-synthetic-dim] (already in BIBLIOGRAPHY). Frequency, OAM, time-bin as synthetic axes in ring resonators and waveguide arrays.

- **Bal/cytis, Ozawa, Carusotto et al. (2022)** "Synthetic dimension band structures on a Si CMOS photonic platform." *Science Advances* 8, eabk0468 [ref:balcytis-2022-cmos-synthetic-dim]. **Si CMOS realization of synthetic frequency dimension** on integrated ring resonator at 20.4 GHz FSR, 280 GHz spanning bandwidth. **Most GWC-relevant single paper:** silicon-photonics-native, electronic-modulation-driven, band-structure measurement directly demonstrated. Synthetic frequency dimension is literally driven into existence by the modulation; the static structure shows resonant modes at 20 GHz spacing, the driven structure shows the full lattice band structure.

**Photonic Floquet topological insulator anchors.**

- **Rechtsman, Zeuner, Plotnik, Lumer, Podolsky, Dreisow, Nolte, Segev, Szameit (2013)** "Photonic Floquet topological insulators." *Nature* 496, 196 [ref:rechtsman-2013-photonic-floquet-ti]. Honeycomb array of helical waveguides; the helical propagation periodicity acts as a periodic drive that breaks z-reversal symmetry and produces topologically protected edge states. **First photonic realization.**

- **Maczewsky, Zeuner, Nolte, Szameit (2017)** "Observation of photonic anomalous Floquet topological insulators." *Nat. Commun.* 7, 13756 [ref:maczewsky-2017-anomalous-floquet-photonic]. Anomalous Floquet insulator: Chern numbers zero but winding numbers nonzero → edge modes from the periodic drive structure itself, not the static Hamiltonian.

- **Lu, Joannopoulos, Soljačić (2014)** "Topological photonics." *Nat. Photon.* 8, 821 [ref:lu-2014-topological-photonics]. Foundational review for the topological-photonics framing under which all Axis-1 work sits.

- **Lu, Liu, Bo, Wang, Gao, Lu, Jiang, Chan, Chen (2022)** "Topological Chern vectors in three-dimensional photonic crystals." *Nature* 609, 925 [ref:lu-chen-2022-chern-vector]. Magnetically-tunable 3D photonic crystals; Chern-vector magnitudes up to six (higher than any previous scalar Chern). Demonstrates *static* 3D topological invariants — relevant as a counter-anchor: when topology is hosted statically, no drive is needed.

### Axis 2 — High-harmonic generation in solids: selection rules, locking, frustration primes

**Foundational reviews.**

- **Ghimire, Reis (2019)** "High-harmonic generation from solids." *Nat. Phys.* 15, 10 [ref:ghimire-reis-2019-hhg-solids-review]. Authoritative review of solid-state HHG. Mechanisms: interband-recombination (atomic-physics analog) + intraband-Bloch-oscillation (solid-specific). Selection rules tied to crystal symmetry + drive polarization.

- **Schubert, Hohenleutner, Langer, Urbanek, Lange, Huttner, Golde, Meier, Kira, Koch, Huber (2014)** "Sub-cycle control of terahertz high-harmonic generation by dynamical Bloch oscillations." *Nat. Photon.* 8, 119 [ref:schubert-huber-2014-thz-hhg-gase]. GaSe; THz drive, 0.1-675 THz spectral coverage; dynamical Bloch oscillations are the mechanism. **The cleanest example of drive-frequency-controlled spectral response in a solid.**

- **Luu, Garg, Kruchinin, Moulet, Hassan, Goulielmakis (2015)** "Extreme ultraviolet high-harmonic spectroscopy of solids." *Nature* 521, 498 [ref:luu-goulielmakis-2015-hhg-sio2]. SiO2 thin films; coherent EUV radiation to ~40 eV; intraband currents in the conduction band. Demonstrates HHG works in *amorphous* dielectric (silicon-fab-compatible).

**Topological + symmetry-driven selection rules.**

- **Silva, Jiménez-Galán, Amorim, Smirnova, Ivanov (2019)** "Topological strong-field physics on sub-laser-cycle timescale." *Nat. Photon.* 13, 849 [ref:silva-2019-topo-hhg]. Topologically distinct insulators (trivial vs. nontrivial Z2) produce distinct attosecond delays and helicities in HHG. **Direct empirical confirmation that the high-drive regime accesses topological structure that the static linear-response framework doesn't see — but the framework that explains it is band-topology of the static Hamiltonian, not real-dim coupling.**

- **Neufeld, Podolsky, Cohen (2018)** "Floquet group theory and its application to selection rules in harmonic generation." *Nat. Commun.* 9, 5364 [ref:neufeld-2018-floquet-selection-rules]. Dynamical-symmetry analysis: for N-fold rotational symmetry under circularly-polarized drive, only (nN±1)-th harmonics survive. **The orthodox machinery that explains harmonic locking.** Order locked to (nN±1) — NOT to frustration primes {7, 9, 11, 13} preferentially.

- **You, Reis, Ghimire (2017)** "High-harmonic generation from an atomically thin semiconductor." *Nat. Phys.* 13, 262 [ref:you-reis-ghimire-2017-mos2-hhg]. **Monolayer MoS2; harmonics extending to 13th order**. Even orders polarized perpendicular to pump → consistent with anomalous transverse intraband current from Berry curvature. The 13th order appears as the cutoff of a continuous {1..13} ladder, **NOT as a frustration-prime-preferential lock.** Closest paper to the user's "harmonic order matches frustration primes" prediction; it does not match it preferentially.

- **Bao, Kim, et al. (2021)** "Tunable non-integer high-harmonic generation in a topological insulator." *Nature* 593, 385 [ref:bao-2021-non-integer-hhg-topo]. Non-integer harmonics in topological insulator; **expands the orthodox selection-rule machinery beyond integer harmonics**, but still framed as effective response not as dimensional lift.

**Frustration-prime locking question.** Searched broadly for "high harmonic" + "11th"/"13th"/"prime selection" + variants. **No paper found that documents preferential locking of harmonic order to {7, 9, 11, 13}.** The closest hits all turned up either:
- Orthodox (nN±1) selection rules where N is the substrate rotational symmetry (Neufeld 2018, Alon-Averbukh-Moiseyev 1998 [ref:alon-1998-hhg-selection]).
- Cutoff-extending studies that hit 13th, 25th, 50th, etc. as ladder endpoints with no frustration-prime preference.
- Mathematical-music-theory tangents on the 7th/11th/13th *acoustic* harmonics (irrelevant).

This is an honest-negative for Axis 2 of the hypothesis: orthodox HHG does not preferentially lock to frustration primes. **The TLT prediction that frustration-prime locking should appear above some drive threshold has no orthodox precedent.**

### Axis 3 — Plasma-driven dimensional or topological responses

**Plasma photonic crystals (already in BIBLIOGRAPHY from finding 72; reused here).**

- **Wang, Cappelli (2016 / 2018)** Plasma photonic crystal bandgap device at 138.4 GHz with Q ≥ 5100; lattice resonances; tunable bandgap [ref:wang-cappelli-2016-ppc], [ref:wang-cappelli-2018-lattice]. Plasma is a frequency-dependent dielectric (Drude response) → bandgap shifts with plasma density. **Plasma "drive" in this setting is the discharge that sustains the plasma, not an external high-freq drive.**

- **Sakai, Tachibana (2012)** "Plasmas as metamaterials" *Plasma Sources Sci Technol* 21, 013001 [ref:sakai-tachibana-2012-plasma-metamaterials]. Reviews plasma metamaterial behavior across GHz-THz.

**Plasma photonic crystal "kaleidoscope" (closer to drive-frequency tuning).**

- **Zhao, Yang, et al. (2024)** "Plasma photonic crystal kaleidoscope with flexible control of topology and electromagnetism." *Frontiers of Optoelectronics* 17:30 [ref:zhao-2024-plasma-pc-kaleidoscope]. Tunable plasma photonic crystals with multi-freedom control including topological state. **Closest orthodox paper to the "drive-frequency-controlled topology" idea in plasma**, but the drive is the discharge structure, not a high-frequency external field driving the substrate into a higher cycle.

**Relativistic plasma mirror HHG (drive into HHG regime).**

- **Chen, Maksimchuk, Mourou, Umstadter (2016 / 2024)** Bright HHG with controllable polarization from relativistic plasma mirror [ref:chen-2016-plasma-mirror-hhg]. Two-color drive produces complete selection-rule structure controllable by drive polarization. **Plasma mirror is driven into a non-perturbative HHG regime by high-intensity laser; harmonic order is set by drive structure and plasma surface dynamics, not dimensional lift.**

- **Heißler, Kormin, et al. (2026)** "Efficiency-optimized relativistic plasma harmonics for extreme fields" *Nature* [ref:heissler-2026-plasma-harmonics] (recent; abstract-level only). Drive-frequency efficiency tuning of plasma HHG.

**Photonic time crystals — adjacent (axis 3 ∩ axis 1).**

- **Galiffi, Tirole, Yin, Li, Vezzoli, Huidobro, Silveirinha, Sapienza, Alù, Pendry (2022)** "Photonics of time-varying media." *Advanced Photonics* 4, 014002 [ref:galiffi-pendry-2022-time-varying-review]. Foundational review of temporal-modulation photonics. Photonic time crystals = temporal periodicity → momentum bandgap, exponential growth, topological time-domain physics. **Time-domain analog of synthetic dimensions; the drive's periodicity IS the additional dimension.**

- **Liu, Plum, MacDonald, Zheludev et al. (2023)** "Photonic metamaterial analogue of a continuous time crystal." *Nat. Phys.* 19, 986 [ref:liu-2023-photonic-time-crystal]. Au nanorod / SiN nanowire photonic metamaterial; experimental classical continuous time crystal. **Drive-induced periodic symmetry of the substrate.**

- **Lustig, Sharabi, Segev (2018) + Lustig, Lyubarov, et al. (2025)** "Observation of wave amplification and temporal topological state in a non-synthetic photonic time crystal." *Nat. Commun.* 16 [ref:lustig-2025-non-synthetic-time-crystal]. **Most direct empirical demonstration** that drive-induced temporal modulation produces topological states absent in the static system.

**Verdict for axis 3.** Plasma is well-established as a drive-tunable photonic substrate; plasma photonic crystals at THz exist. Plasma-driven HHG (relativistic mirror) produces rich harmonic structure. **No paper interprets these effects as dimensional lift specifically.** The plasma literature treats plasma as a tunable dielectric / nonlinear medium; the topological-photonics literature treats temporal modulation as a synthetic-time-axis. The fusion (plasma-as-drive-substrate-for-dimensional-lift) is not in the literature.

### Axis 4 — Anomalous / unexplained high-frequency response in periodic media

**Berry-curvature-driven anomalous currents in HHG.**

- **You, Reis, Ghimire (2017)** [ref:you-reis-ghimire-2017-mos2-hhg] (reused). Even-order harmonics in MoS2 polarized perpendicular to pump — anomalous transverse current from Berry curvature. Initially "anomalous" but rapidly orthodoxified via Berry-phase theory.

- **Schubert et al. (2014)** [ref:schubert-huber-2014-thz-hhg-gase] (reused). THz HHG with sub-cycle control via Bloch oscillations. Initially surprising; now standard.

**Anomalous Floquet phenomena.**

- **Maczewsky 2017** [ref:maczewsky-2017-anomalous-floquet-photonic] (reused). "Anomalous Floquet" topology: features absent from any static topological framework, present only in the driven system. **The clearest case where the static-Hamiltonian framework explicitly cannot account for the observed states; the resolution is the *Floquet* effective Hamiltonian, not real-dim coupling.**

**Verdict for axis 4.** Anomalies appear; each one gets reframed inside an extended-but-still-effective-Hamiltonian framework within a few years of publication. **No surviving anomaly that resists orthodox reframing has been identified.** This is informative: the TLT hypothesis would predict a residue of anomalies that *cannot* be reframed orthodoxly; the literature instead shows a track record of successful reframings. (Honest negative for the strong TLT framing.)

### Axis 5 — Post-Lohse/Zilberberg follow-up: any "real-dimensional-coupling" claims?

Surveyed Ozawa, Price, Goldman, Cooper, Dalibard, Carusotto, Yuan, Fan, Bloch as primary movers in synthetic-dim post-2018.

- **Goldman, Dalibard (2014)** "Periodically driven quantum systems: effective Hamiltonians and engineered gauge fields." *Phys. Rev. X* 4, 031027 [ref:goldman-dalibard-2014-effective-h]. **The rigorous theoretical scaffold.** All subsequent work fits inside this framework.

- **Goldman, Juzeliūnas, Öhberg, Spielman (2014)** "Light-induced gauge fields for ultracold atoms." *Rep. Prog. Phys.* 77, 126401 [ref:goldman-2014-light-gauge-fields]. Companion review.

- **De Giovannini, Hübener (2020)** "Floquet analysis of excitations in materials." *J. Phys. Mater.* 3, 012001 [ref:de-giovannini-hubener-2020-floquet-review]. Establishes Floquet as the analysis tool for periodically-driven materials.

- **Ehrhardt, Heinrich, Weimann, Plotnik, Szameit (2023)** "A perspective on synthetic dimensions in photonics." *Laser & Photonics Reviews* 17, 2200518 [ref:ehrhardt-2023-synthetic-dim-perspective]. **Recent perspective explicitly addressing what synthetic dimensions are and are not.** Framed throughout as mathematical equivalence; no ontological claim.

- **Hazzard, Gadway (2023)** "Synthetic dimensions." *Physics Today* (quick study) [ref:hazzard-gadway-2023-physics-today-synth-dim]. Pedagogical framing: "internal states play the role of spatial positions"; explicitly mathematical-equivalence framing.

**Verdict for axis 5.** Across ~10 years of post-Lohse/Zilberberg work, the synthetic-dim community uniformly frames the additional dimension as effective / synthetic / mathematical-equivalence. **No paper found that crosses into 'real dimensional coupling' interpretation.** The TLT framing has zero published precedent in this corpus.

### Axis 6 — Frustration primes / nuclear magic numbers in photonic or compute context

Searched explicitly for citations of {7, 9, 11, 13} as frustration set or nuclear magic numbers in compute / photonic literature. **Zero hits.** The magic-number / frustration-prime structure derived in `physics/magic_numbers_frustration_cycle_derivation.md` is novel-to-novel relative to the photonic-compute corpus. The closest adjacent material:

- Recent finding 70 catalog of K-DoF candidates surveys {K=2,3,5,8,13} which overlaps K-nacci Fibonacci endpoints; no paper found that cross-cuts K-nacci with frustration primes.

This is an honest-negative for axis 6: the cross-domain claim is novel and unpublished.

## Interpretation alignment summary

| Paper cluster | Empirical signature produced | Interpretation framing |
|---|---|---|
| Lohse 2018 / Zilberberg 2018 (4D QH) | 4D-topology response from 2D substrate under modulation | Synthetic-dim mathematical equivalence; not ontological |
| Yuan 2018 / Bal/cytis 2022 (synth-freq-dim) | Band-structure in modulated frequency lattice | Synthetic-dim mathematical equivalence |
| Rechtsman 2013 / Maczewsky 2017 (photonic Floquet TI) | Edge modes absent in static, present in driven | Floquet effective Hamiltonian; topological-index theory |
| Galiffi 2022 / Liu 2023 / Lustig 2025 (photonic time crystals) | Momentum bandgap, amplification from temporal periodicity | Temporal-symmetry-breaking; Bloch-Floquet in time domain |
| Ghimire-Reis 2019 / Schubert 2014 / Luu 2015 (HHG) | High-order harmonics from low-energy drive | Intraband Bloch oscillation + interband recombination; band-structure |
| Silva 2019 / Neufeld 2018 (topo HHG, selection rules) | Topology-dependent attosecond signals; symmetry-locked harmonic orders | Floquet group theory; band topology |
| You-Reis-Ghimire 2017 (MoS2 HHG to 13th order) | Even + odd harmonics, anomalous transverse polarization | Berry-curvature-induced anomalous current |
| Chen 2016 / Heißler 2026 (plasma mirror HHG) | Drive-controllable HHG from relativistic plasma surface | Relativistic oscillating mirror dynamics |
| Wang-Cappelli 2016/2018 (plasma photonic crystal) | Tunable bandgap at THz | Drude plasma dielectric + periodic structure |
| Lu-Joannopoulos-Soljacic 2014 / Lu 2022 (topological photonics) | Static topological invariants in photonic crystals | Band topology; Chern numbers / vectors |
| **TLT hypothesis (this project)** | Same as above + frustration-prime preferential locking + cycle-(N+1) access above threshold | **Real-dimensional coupling; cycle-as-3D-triplet; structurally available next floor** |

The orthodox column is dense and consistent: every empirical signature listed has at least one established theoretical framework that explains it without invoking real-dimensional coupling. The TLT row predicts *additional* signatures (frustration-prime locking, threshold behavior with K-nacci interpretation) that have **no orthodox precedent in the surveyed literature.**

## What the literature does NOT cover

Per task brief, explicit gaps:

1. **TLT / real-dim-coupling interpretation.** **Zero papers.** All orthodox work frames the extra dimension as synthetic / effective / mathematical-equivalence. The Ehrhardt 2023 perspective and Hazzard-Gadway 2023 Physics Today piece are explicit on this. The TLT interpretation is the user's research bet, not a published position.

2. **Frustration-prime locking of harmonic orders ({7, 9, 11, 13}-preferential).** **Zero papers found that document preferential locking to this specific prime set.** Orthodox HHG selection rules produce (nN±1) for N-fold rotational symmetry under circular drive — different set, different mechanism. MoS2 reaches 13th order (You-Reis-Ghimire 2017) but as a continuous ladder endpoint, not a {7,9,11,13}-selective response.

3. **Cycle-as-3D-triplet structure in photonic compute substrates.** **Zero papers.** The Fibonacci-cycle and frustration-cycle framework is internal to the GWC / TLT corpus (per `[[project_meta_fibonacci_cycles]]`, `[[project_magic_numbers_dimensional_confirmation]]`, `physics/magic_numbers_frustration_cycle_derivation.md`). No external paper engages with this structure.

4. **Plasma-as-dimensional-lift substrate role.** **Zero papers.** Plasma is well-established as a tunable photonic substrate (Wang-Cappelli, Sakai-Tachibana) and as an HHG source (relativistic plasma mirrors), but no paper interprets plasma-driven response as dimensional lift specifically. The plasma photonic crystal literature treats plasma as a frequency-dependent dielectric, not as a drive-substrate that promotes geometry to higher dimensional class.

5. **Drive-threshold for cycle-crossing.** **Zero papers.** No paper documents a sharp drive-frequency threshold above which response modes appear that the static eigenmode count cannot host. The closest cousin is the threshold for non-perturbative HHG (Keldysh parameter ~1), but that is a tunneling-vs-multiphoton boundary, not a dimensional one.

6. **Frustration primes cited explicitly in photonic / compute context.** **Zero papers.** Cross-domain novel.

These six gaps are the honest-negative inventory for this lit pull. Per `[[feedback_intellectual_honesty_first]]`, this is the load-bearing finding: the empirical signatures the hypothesis predicts have rich orthodox precedent; the TLT interpretation specifically has none.

## GWC implications

### Stage 2.5 / Stage 3 falsification test design

The orthodox corpus is *sufficient* to design a clean falsification test for the hypothesis. Per the hypothesis doc's hard signature: response modes appear above a drive-frequency threshold that are forbidden by static eigenmode count.

**Proposed Stage 2.5-ter: drive-frequency scan on cipher v12 K=2 chamber for emergent K=3 / K=5 spectral structure.**

- **Substrate.** Cipher v12 K=2 chambers (representative selection ~3-6 chambers, choice driven by sphericity per finding 61).
- **Drive A — low-drive baseline.** Drive frequency at the chamber's first eigenpeak (per cipher v12 cavity_eigenfrequencies catalog).
- **Drive B — mid-drive.** Drive frequency at 2× first eigenpeak.
- **Drive C — high-drive ("dimensional-lift threshold candidate").** Drive frequency at 4× or 8× first eigenpeak.
- **Drive D — very-high-drive.** Drive frequency at 13× first eigenpeak (frustration-prime test for axis 2).
- **Measurement.** Mode-swap prevalence per condition, using auto-axis methodology from finding 64. Secondary metric: harmonic-order spectrum of response field, looking for {7,9,11,13}-preferential locking.

**Discriminants.**

- **Orthodox-only outcome.** Drive C shows ~ Drive B (no abrupt threshold). Drive D shows no preferential locking; harmonic spectrum follows (nN±1) selection rule per Neufeld 2018. **Verdict: TLT hypothesis EMPIRICALLY INDISTINGUISHABLE FROM ORTHODOX; both predict same observations.** Hypothesis stays as interpretation-only, not architecturally load-bearing.

- **TLT signature outcome.** Drive C shows abrupt mode-count jump (K=3 or K=5 structure appears). Drive D shows preferential {7,9,11,13} locking exceeding orthodox (nN±1) prediction. **Verdict: TLT hypothesis EMPIRICALLY SUPPORTED.** Would be the first published case of this; major IP / publication implications.

- **Counter outcome.** Drive C and D show *less* response than Drive A/B (e.g., off-resonance suppression). **Verdict: hypothesis FALSIFIED at this substrate; reroute search to plasma-substrate Stage 2.5-bis.**

**Cost.** Sim infrastructure already in place (Stage 2 PhC simulations on BOX-1 cover Drive A/B). Adding Drive C/D is ~2 additional simulation runs per chamber. ~1-2 days of additional compute. Test design integrates with the existing Stage 2.5 SAM-OAM K=5 test (finding 70) and Stage 2.5-bis plasma test (finding 72).

### Constraint on v1 K=2/K=8 narrowing on BOX-1

The orthodox corpus does NOT directly constrain v1 K=2/K=8 narrowing. The Stage 2 PhC simulations on BOX-1 are at fundamental drive frequency (30 THz target per arch/00); the hypothesis predicts effects appear *above* threshold (not at fundamental). **The hypothesis is therefore not tested by current Stage 2 runs and does not invalidate them.** A subsequent high-drive sweep would be needed.

### Multi-substrate K-ladder claim

The orthodox corpus does not materially change the multi-substrate K-ladder claim:

- **K=2/K=3/K=5 photonic (v1 substrate).** Unchanged.
- **K=8 substrate OPEN.** Finding 72 falsified plasma-as-native-K=8-basis; this finding adds: if frequency-drive-dimensional-lift is real, K=8 might be *accessed via drive* from a K=5 substrate. Speculative; no orthodox precedent for cycle-crossing of this kind.
- **K=13 atomic substrate.** Per finding 73, unchanged.

**Net effect on multi-substrate hypothesis: nil to slightly strengthening.** If drive-dimensional-lift turns out to be real (Stage 2.5-ter outcome TBD), the multi-substrate ladder could collapse into single-substrate-multi-drive — which would be a *paradigm simplification*, not a multi-substrate strengthening. Either way, the v1 architecture is unaffected.

### Patent / IP considerations

Photonic time crystals (Galiffi/Pendry) and synthetic-dimension Si CMOS (Bal/cytis 2022) are the closest patent-vulnerable prior art if GWC's compute paradigm explicitly claims "drive-frequency programs effective dimension." Per `[[project_patent_strategy_2026-05-14]]`:

- **Bal/cytis 2022 Si CMOS synthetic dimension** is the strongest IP-threat single paper for any GWC patent claiming silicon-photonic-frequency-modulation programming.
- **Galiffi/Pendry 2022** is the foundational time-varying-media review; any patent claiming temporal-drive-based programming will be evaluated against this prior art.
- **Lustig 2025 non-synthetic photonic time crystal** is the most recent experimental anchor for temporal topological states.

**GWC novelty if frequency-drive-dimensional-lift becomes load-bearing:** the *combination* of (a) decoherence-multiplexed mode selection × (b) K-nacci-quantized drive frequency ladder × (c) cipher-v12-cavity-eigenstructure dependence. Each component alone faces dense prior art; the trio is GWC-specific. **Add to patent novelty trio (currently per finding 68: decoh × polarization × K-nacci × cipher-v12-fab; per this finding: extend to include K-nacci-quantized DRIVE ladder as a fifth bound axis if frequency-drive-dim-lift is pursued architecturally.)**

## Two-context interpretation

Per `[[feedback_intellectual_honesty_first]]` and `[[feedback_analysis_documentation_protocol]]`, distinguish orthodox vs. TLT readings of the same empirical signatures.

**Orthodox reading (synthetic-dim + Floquet).** The drive is a *parameter coordinate*; the effective Hamiltonian gains structure under periodic driving; the additional "dimensions" are mathematical-equivalence labels for what the drive sweeps through. No ontological commitment. The Lohse-Zilberberg 4D-QH experiments are interpreted strictly this way. Floquet engineering is the rigorous machinery; Goldman-Dalibard 2014 is the canonical scaffold.

**TLT reading (real-dim-coupling, hypothesis doc).** The drive *couples to* a structurally-available next dimensional floor; the cycle-as-3D-triplet recursion makes the higher cycle accessible *because it is there*, not because the drive synthesizes a fake-dimension parameter axis. The K-nacci ladder {2,3,5,8,13} indexes recurrence depths; the frustration primes {7,9,11,13} resolve geometric obstructions per cycle (`[[project_magic_numbers_dimensional_confirmation]]`). Drive frequency above threshold makes the higher cycle dynamically accessible.

**Empirically equivalent for already-published experiments.** The orthodox reading predicts everything observed in Lohse 2018, Zilberberg 2018, Bal/cytis 2022, Rechtsman 2013, Maczewsky 2017, etc. The TLT reading predicts the same observations. **The published corpus does not distinguish them.**

**Empirically distinguishing tests (not yet performed).**

1. **Frustration-prime locking above threshold.** Orthodox predicts (nN±1) for N-fold symmetric drive. TLT predicts preferential {7,9,11,13} locking — different set. **Stage 2.5-ter Drive D tests this.**
2. **Sharp threshold for cycle-crossing.** Orthodox effective-Hamiltonian theory predicts smooth crossover (the effective coupling parameter scales continuously with drive amplitude / frequency). TLT cycle-as-3D-triplet predicts a *threshold* at the cycle-(N+1) boundary. **Stage 2.5-ter Drive C tests this.**
3. **Substrate-independence at fixed drive.** Orthodox: synthetic dimension depends on substrate's coupling to drive. TLT: cycle structure is dimensional, substrate-independent above threshold; same drive should produce similar cycle-crossing across very different substrate geometries. **Falsifiable via running Stage 2.5-ter on multiple cipher-v12 archetypes and comparing.**

**Pre-registered test.** Stage 2.5-ter as specified above. Verdict criteria pre-registered; outcomes binding regardless of which interpretation they support. Author-bias caution: TLT framing originates with user; honest discipline applies.

## Honest-negative discipline

Per `[[feedback_intellectual_honesty_first]]`, surface what this finding does NOT establish:

1. **Empirical signatures are densely occupied prior art.** The hypothesis's predicted observations are not novel; they are well-documented across synthetic-dim, Floquet, HHG, photonic time crystal, and plasma photonic crystal literatures. Recording this as primary finding.

2. **TLT real-dim-coupling interpretation has zero published precedent.** No paper found that crosses into ontological-dimension framing. The interpretation is the user's research bet; the lit pull cannot validate or invalidate it without a distinguishing test.

3. **Frustration-prime locking ({7,9,11,13}-preferential) is NOT documented orthodoxly.** Orthodox HHG selection rules produce (nN±1), a different set. This is an honest-negative for axis 2 of the hypothesis as currently framed — but is also a *clean falsification target* (Stage 2.5-ter Drive D).

4. **No drive-frequency threshold for "dimensional crossing" documented.** The non-perturbative HHG threshold (Keldysh ~1) is the closest cousin and is interpreted as a tunneling regime, not dimensional. Honest-negative for the hard signature of the hypothesis.

5. **The 4D-QH experiments (Lohse/Zilberberg) are NOT counterexamples to the hypothesis.** They show empirical signatures consistent with both orthodox and TLT readings. Neither corroborates nor refutes; they are signature-establishment, not interpretation-distinguishing.

6. **Anomalous Floquet phenomena get reframed orthodoxly within a few years.** The track record is against the TLT prediction that "residue anomalies will resist reframing"; orthodox theory has so far covered every signature. This is a *prior-probability* hit against the strong TLT interpretation, though not a falsification.

7. **No paper found that explicitly argues against synthetic-dim mathematical-equivalence framing.** Searched for critique / debate; nothing surfaced. The community framing is uniform.

8. **Plasma-as-dimensional-lift substrate is novel-to-novel.** No paper combines plasma drive + dimensional lift interpretation. The plasma corpus treats plasma as a dielectric + HHG source, not as a dimensional-lift substrate.

9. **Cycle-as-3D-triplet structure is novel-to-novel.** Internal to GWC/TLT corpus; not in external literature.

10. **Author-bias caution.** The user's framing (TLT, real-dim-coupling, frustration-prime locking) is specifically articulated as a research bet (`hypothesis doc`'s honest-status section already states "TLT interpretation is novel and not in literature"). The lit pull confirms this assessment; no reframe required.

## What this finding does NOT establish

- Does NOT establish that the TLT real-dim-coupling interpretation is wrong. The empirical-signature corpus is consistent with both readings; only a distinguishing test (Stage 2.5-ter Drives C+D) can speak to interpretation.
- Does NOT establish that frequency-drive-dimensional-lift is or is not real. The lit pull is interpretation-neutral on this question.
- Does NOT recommend an architectural commitment to drive-frequency-programmed K-ladder access. The hypothesis remains unvalidated; the architecture commits stand.
- Does NOT supersede any prior finding. Findings 70/72/73 remain in force. K=8 substrate question stays OPEN (finding 72); K=13 atomic substrate stays SUPPORTED (finding 73); K-DoF-basis verdicts (finding 70) stand.
- Does NOT propose architecture/07 lever revisions independently of test outcomes. The Stage 2.5-ter test is *pre-registered*, not committed; awaits user direction.
- Does NOT alter v1 architecture (optical/THz, 30-node icosidodecahedron, K-ladder {2,3,5,8,13}).
- Does NOT cover cold-atom synthetic-dim experiments in depth (out of scope per Method); the photonic-substrate-relevant subset is surveyed.
- Does NOT survey patent-claim landscape for "frequency-modulated dimensional programming" beyond IP-threat flags above; full patent landscape pull is a separate task.

## Sources

External citations introduced (new BIBLIOGRAPHY slugs queued; see maintenance-log entry):

- Lohse, M., Schweizer, C., Price, H.M., Zilberberg, O., Bloch, I. (2018). "Exploring 4D quantum Hall physics with a 2D topological charge pump." *Nature* 553, 55. [ref:lohse-2018-4d-qh-ultracold]
- Zilberberg, O., Huang, S., Guglielmon, J., Wang, M., Chen, K.P., Kraus, Y.E., Rechtsman, M.C. (2018). "Photonic topological boundary pumping as a probe of 4D quantum Hall physics." *Nature* 553, 59. [ref:zilberberg-2018-4d-qh-photonic]
- Ozawa, T., Price, H.M. (2019). "Topological quantum matter in synthetic dimensions." *Nat. Rev. Phys.* 1, 349. [ref:ozawa-price-2019-synth-dim-review]
- Bal/cytis, A., Ozawa, T., Bandres, M.A., et al. (2022). "Synthetic dimension band structures on a Si CMOS photonic platform." *Sci. Adv.* 8, eabk0468. [ref:balcytis-2022-cmos-synthetic-dim]
- Rechtsman, M.C., Zeuner, J.M., Plotnik, Y., Lumer, Y., Podolsky, D., Dreisow, F., Nolte, S., Segev, M., Szameit, A. (2013). "Photonic Floquet topological insulators." *Nature* 496, 196. [ref:rechtsman-2013-photonic-floquet-ti]
- Maczewsky, L.J., Zeuner, J.M., Nolte, S., Szameit, A. (2017). "Observation of photonic anomalous Floquet topological insulators." *Nat. Commun.* 7, 13756. [ref:maczewsky-2017-anomalous-floquet-photonic]
- Lu, L., Joannopoulos, J.D., Soljačić, M. (2014). "Topological photonics." *Nat. Photon.* 8, 821. [ref:lu-2014-topological-photonics]
- Lu, J., Liu, J., Bo, F., Wang, M., Gao, X., Lu, Y., Jiang, X., Chan, C.T., Chen, X. (2022). "Topological Chern vectors in three-dimensional photonic crystals." *Nature* 609, 925. [ref:lu-chen-2022-chern-vector]
- Ghimire, S., Reis, D.A. (2019). "High-harmonic generation from solids." *Nat. Phys.* 15, 10. [ref:ghimire-reis-2019-hhg-solids-review]
- Schubert, O., Hohenleutner, M., Langer, F., Urbanek, B., Lange, C., Huttner, U., Golde, D., Meier, T., Kira, M., Koch, S.W., Huber, R. (2014). "Sub-cycle control of terahertz high-harmonic generation by dynamical Bloch oscillations." *Nat. Photon.* 8, 119. [ref:schubert-huber-2014-thz-hhg-gase]
- Luu, T.T., Garg, M., Kruchinin, S.Yu., Moulet, A., Hassan, M.Th., Goulielmakis, E. (2015). "Extreme ultraviolet high-harmonic spectroscopy of solids." *Nature* 521, 498. [ref:luu-goulielmakis-2015-hhg-sio2]
- Silva, R.E.F., Jiménez-Galán, Á., Amorim, B., Smirnova, O., Ivanov, M. (2019). "Topological strong-field physics on sub-laser-cycle timescale." *Nat. Photon.* 13, 849. [ref:silva-2019-topo-hhg]
- Neufeld, O., Podolsky, D., Cohen, O. (2018). "Floquet group theory and its application to selection rules in harmonic generation." *Nat. Commun.* 9, 5364. [ref:neufeld-2018-floquet-selection-rules]
- You, Y.S., Reis, D.A., Ghimire, S. (2017). "High-harmonic generation from an atomically thin semiconductor." *Nat. Phys.* 13, 262. [ref:you-reis-ghimire-2017-mos2-hhg]
- Bao, C., Tang, P., Sun, D., Zhou, S. (2021). "Tunable non-integer high-harmonic generation in a topological insulator." *Nature* 593, 385. [ref:bao-2021-non-integer-hhg-topo]
- Alon, O.E., Averbukh, V., Moiseyev, N. (1998). "Selection rules for the high harmonic generation spectra." *Phys. Rev. Lett.* 80, 3743. [ref:alon-1998-hhg-selection]
- Galiffi, E., Tirole, R., Yin, S., Li, H., Vezzoli, S., Huidobro, P.A., Silveirinha, M.G., Sapienza, R., Alù, A., Pendry, J.B. (2022). "Photonics of time-varying media." *Adv. Photonics* 4, 014002. [ref:galiffi-pendry-2022-time-varying-review]
- Liu, T., Ou, J.-Y., MacDonald, K.F., Zheludev, N.I. (2023). "Photonic metamaterial analogue of a continuous time crystal." *Nat. Phys.* 19, 986. [ref:liu-2023-photonic-time-crystal]
- Lustig, E., Sharabi, Y., Segev, M. and later collaborators (2025). "Observation of wave amplification and temporal topological state in a non-synthetic photonic time crystal." *Nat. Commun.* (2025 vintage). [ref:lustig-2025-non-synthetic-time-crystal]
- Chen, S., et al. (2016). "Bright high-order harmonic generation with controllable polarization from a relativistic plasma mirror." *Nat. Commun.* 7, 12515. [ref:chen-2016-plasma-mirror-hhg]
- Heißler, P., Kormin, D., et al. (2026). "Efficiency-optimized relativistic plasma harmonics for extreme fields." *Nature* (2026 vintage). [ref:heissler-2026-plasma-harmonics]
- Zhao, J., Yang, B., et al. (2024). "Plasma photonic crystal kaleidoscope with flexible control of topology and electromagnetism." *Frontiers of Optoelectronics* 17, 30. [ref:zhao-2024-plasma-pc-kaleidoscope]
- Goldman, N., Dalibard, J. (2014). "Periodically driven quantum systems: effective Hamiltonians and engineered gauge fields." *Phys. Rev. X* 4, 031027. [ref:goldman-dalibard-2014-effective-h]
- Goldman, N., Juzeliūnas, G., Öhberg, P., Spielman, I.B. (2014). "Light-induced gauge fields for ultracold atoms." *Rep. Prog. Phys.* 77, 126401. [ref:goldman-2014-light-gauge-fields]
- De Giovannini, U., Hübener, H. (2020). "Floquet analysis of excitations in materials." *J. Phys. Mater.* 3, 012001. [ref:de-giovannini-hubener-2020-floquet-review]
- Ehrhardt, M., Heinrich, M., Weimann, S., Plotnik, Y., Szameit, A. (2023). "A perspective on synthetic dimensions in photonics." *Laser & Photonics Reviews* 17, 2200518. [ref:ehrhardt-2023-synthetic-dim-perspective]
- Hazzard, K.R.A., Gadway, B. (2023). "Synthetic dimensions." *Physics Today* (quick study). [ref:hazzard-gadway-2023-physics-today-synth-dim]
- Else, D.V., Monroe, C., Nayak, C., Yao, N.Y. (2020). "Discrete time crystals." *Annu. Rev. Condens. Matter Phys.* 11, 467. [ref:else-2020-discrete-time-crystals]
- Zaletel, M.P., Lukin, M., Monroe, C., Nayak, C., Wilczek, F., Yao, N.Y. (2023). "Colloquium: Quantum and classical discrete time crystals." *Rev. Mod. Phys.* 95, 031001. [ref:zaletel-2023-time-crystals-colloquium]

Reused existing BIBLIOGRAPHY slugs:
- `[ref:yuan-2018-synthetic-dim]` (Yuan, Lin, Xiao, Fan 2018 Optica 5:1396, already in BIBLIOGRAPHY from finding 70)
- `[ref:ozawa-2019-topophotonics]` (Ozawa, Price et al. 2019 RMP 91:015006, already in BIBLIOGRAPHY from finding 70)
- `[ref:wang-cappelli-2016-ppc]` (already from finding 72)
- `[ref:wang-cappelli-2018-lattice]` (already from finding 72)
- `[ref:sakai-tachibana-2012-plasma-metamaterials]` (already from finding 72)
- `[ref:wiki-waves-in-plasmas-2026]` (already from finding 72)

Internal references:
- `[[physics/frequency_drive_dimensional_lift_hypothesis]]` — the hypothesis doc this finding addresses
- `[[physics/magic_numbers_frustration_cycle_derivation]]` — the cycle-as-3D-triplet and frustration-prime framework
- `[[70_k_dof_basis_candidates]]` — K-DoF survey; K=8 native-basis open; K=13 atomic-bound
- `[[72_plasma_k8_external_literature]]` — plasma external survey; relevant for axis 3
- `[[73_atomic_k13_external_literature]]` — atomic K=13 substrate; structurally adjacent
- `[[64_t19_v2_stage1b_polarization_resolved]]` — auto-axis methodology used in proposed Stage 2.5-ter
- `[[architecture/06_primitive_and_substrate_compute_model]]` — Drude-loss runtime lever; the K=2 narrowing baseline
- `[[architecture/07_levers_and_alternative_routes]]` — Lever 5 (nonlinear / drive amplitude); Stage 2.5 / 2.5-bis / 2.5-ter test family

Memory cross-references:
- `[[project_plasma_dimensional_connection]]` — earlier observation that dual geometry maps to plasma confinement; structurally adjacent
- `[[project_plasma_phasing_geometric_nudging]]` — plasma as decoh-control substrate; reinforced
- `[[project_glass_plasma_coupling_node]]` — glass-plasma-glass sandwich integration template
- `[[project_meta_fibonacci_cycles]]` — K-nacci formal recurrence framework
- `[[project_magic_numbers_dimensional_confirmation]]` — frustration-prime cycle derivation; the framework this hypothesis would extend
- `[[project_harmonic_compute_paradigm_clean_room]]` — caveat re. importing orthodox framings; TLT framing must be clean-room
- `[[project_gwc_nature_information_paradigm]]` — does nature use drive-dim-lift as a structural law? Lit pull: not in published corpus
- `[[feedback_intellectual_honesty_first]]` — drove honest-negative discipline section
- `[[feedback_dont_dismiss_stigma_tagged_ideas]]` — drove engaging the TLT framing honestly (rather than reflexively reframing to orthodox)
- `[[feedback_findings_documentation_protocol]]` — finding doc structure
- `[[feedback_analysis_documentation_protocol]]` — two-context interpretation requirement
- `[[project_circuit_cipher_qft_path_forward]]` — QFT framing of K-nacci; orthodox Floquet engineering is structurally adjacent
- `[[project_patent_strategy_2026-05-14]]` — IP-threat flags above contribute to inventory

## Limitations

1. **WebSearch + WebFetch survey, not deep literature review.** 18 queries; no full-PDF reads (snippets sufficed for survey-level claims). A specialist deep-dive (specifically searching for fringe / overlooked interpretations of synthetic-dim experiments) might surface a paper that bridges to TLT-style framing; the standard-corpus search did not.

2. **Cold-atom synthetic-dim literature surveyed only insofar as it intersects photonic-substrate work.** Cold-atom work (Mancini, Stuhl, Bloch lab, etc.) is the largest published synthetic-dim corpus and may have isolated papers with non-standard interpretations; out of scope here.

3. **Plasma-driven HHG literature surveyed only at survey-level.** Relativistic plasma mirror HHG is a large subfield; specific 2024-2026 work on plasma-mirror selection rules may surface additional rich examples. Recommend follow-up survey if Stage 2.5-ter plasma comparator is committed.

4. **No author / lab-level deep dive.** A targeted survey of e.g. Cooper / Ozawa / Yuan / Price / Goldman recent papers might find a forthcoming "real-dim-coupling" perspective that the standard-corpus search missed. Recommend periodic re-survey (annual) until Stage 2.5-ter outcome lands.

5. **Author-bias caution applied honestly.** Survey deliberately sought confirmatory evidence for TLT reading; finding zero published precedent is informative, not "keep looking until found." Per `[[feedback_intellectual_honesty_first]]`.

6. **Photonic time crystal work is fast-moving (2022-2026).** Specifically, Galiffi/Pendry, Lustig/Segev, Liu/Zheludev are publishing rapidly. The non-synthetic photonic time crystal (Lustig 2025) is the most recent; further developments may appear in 2026-2027 that bear on Axis 3 / Axis 4 verdicts.

7. **Survey is timestamp-bounded 2026-05-16.** Lohse-Zilberberg twin papers are 8 years old; corpus has matured around them. Re-survey recommended if architectural commit considered.

## Memory recommendation

Do NOT create a new memory file. The finding is HYPOTHESIS-FRAMING; the relevant project memories already cover the framing:

- `[[project_plasma_dimensional_connection]]` — the earliest connection between dual geometry and plasma at dimensional level
- `[[project_meta_fibonacci_cycles]]` — K-nacci structural foundation
- `[[project_magic_numbers_dimensional_confirmation]]` — frustration-prime cycle derivation; the framework this hypothesis would extend
- `[[project_harmonic_compute_paradigm_clean_room]]` — clean-room constraint; relevant if TLT framing earns architectural status

If Stage 2.5-ter is run and produces a TLT-supporting outcome (frustration-prime locking observed, or sharp threshold for cycle-crossing observed), a memory file `project_frequency_drive_dim_lift_supported.md` should be created. If Stage 2.5-ter is run and produces orthodox-only outcomes, a memory file `gotcha_frequency_drive_dim_lift_orthodox_only.md` should be created. Until Stage 2.5-ter outcome lands, the hypothesis doc + this finding + RESEARCH_TRAIL Thread 43 are the durable record.

## Recommendation per axis (synthesis)

| Axis | Verdict | Recommendation |
|---|---|---|
| 1. Synth-dim / Floquet in photonic crystals at THz/optical | Empirical signatures STRONGLY supported orthodoxly | Use orthodox corpus as scaffold; design Stage 2.5-ter to distinguish |
| 2. Frustration-prime HHG locking ({7,9,11,13}) | NULL in published literature | Make Stage 2.5-ter Drive D explicit test for this; if found, novel; if not, axis 2 of hypothesis falsified |
| 3. Plasma-driven dimensional/topological response | Adjacent prior art (plasma photonic crystals, plasma mirror HHG); no "dimensional lift" interpretation published | Plasma stays as decoh-substrate per finding 72; add as drive-substrate-candidate ONLY if Stage 2.5-ter on PhC shows positive signal |
| 4. "Unexplained" anomalous high-frequency response | Anomalies appear but reframe orthodoxly within years | Track Lustig 2025 / Maczewsky lineage for any unreframable residue |
| 5. Real-dim-coupling interpretation in synth-dim community | ABSENT — zero published precedent | TLT framing is GWC-specific; document honestly; do not overstate |
| 6. Frustration primes in photonic/compute context | ABSENT — novel-to-novel | GWC/TLT corpus is the only place this cross-cut exists; preserve as differentiator |

**Net.** The orthodox corpus is strong, dense, and uniformly synthetic-dim-framed. The TLT interpretation is a research bet, not a published position. The hypothesis is testable; Stage 2.5-ter is the proposed test; no immediate v1 architectural change.

