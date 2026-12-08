# 26 — Lit Review: Photon Tunneling as a COMPUTE PRIMITIVE (GWC, GHz / sub-wavelength / classical-EM regime)

**Date:** 2026-05-14
**Sister to:** `14_lit_review_photon_trap_tunnel_2026-05-14.md` (touched tunneling under the absorption/transport lens). This doc owns the COMPUTE-PRIMITIVE lens specifically, per the L6 action item in [[project_paradigm_advantages_to_formalize]] Entry 1.
**Time cap:** 60 min.
**Scope guard:** Only the seam where the *tunneling event itself encodes / processes information*, not the seams where tunneling merely transports / switches a signal whose information lives elsewhere. Per [[feedback_intellectual_honesty_first]], honest negatives are the deliverable if that seam is mostly empty.

---

## Trigger

[[project_paradigm_advantages_to_formalize]] Entry 1 catalogued photon tunneling as an architectural advantage that has been *physically present in every `near_field` topology sim we've ever run* (the bonding/antibonding splittings observed across the 682-config JJ pull are the spectral signature of evanescent / tunneling coupling between cavity modes), but that we have never named or staked claim to as a paradigm element. The specific framing the user raised: photon tunneling is a *quantum-mechanical* mechanism that manifests at the *classical EM* level via Maxwell evanescent fields, propagates at *GHz / room-temperature*, and uses *mature manufacturing*. Most quantum-coherent compute pays a 20-mK cooling bill; we get a quantum-mechanical mechanism for free at room temp.

The question for L6: *is "tunneling as a compute primitive at GHz / sub-wavelength / classical-EM regime" white space, or is there published prior art that already names this seam?* And specifically: distinct from photonic-molecule physics (which describes the bonding/antibonding RESULT), distinct from cavity-coupling-as-transport (mature), distinct from quantum-coherent CNOT-on-waveguide-evanescence (mature, 20-mK regime), and distinct from FTIR-as-switch (mature optical/THz prior art).

---

## Investigation

### Part 1 — Literature where tunneling is the COMPUTE PRIMITIVE in a tight reading

**1.1 Quantum-coherent waveguide CNOT (Bristol Si platform).** O'Brien-group integrated-optics CNOT and follow-ons use evanescent coupling between Si waveguides at sub-µm separation as the *unitary gate operation* on dual-rail-encoded photon qubits [ref:obrien-bristol-cnot]. The tunneling event between waveguides IS the gate. **But:** (a) the encoding is quantum-coherent (single-photon Fock states, dual-rail), (b) the operating wavelength is ~800 nm optical, NOT GHz, (c) sub-µm separation is the diffraction-bounded photonic version, not GHz sub-wavelength gaps; and (d) the architecture imports gate-compute framing wholesale. This is the strongest "tunneling-as-gate" prior art but it is in the gate paradigm, not the fingerprint paradigm GWC occupies, and it is at the wrong scale.

**1.2 FTIR-as-switch / optical transistor.** Goodarzi & Ghanaatshoar 2016 *JOSA B* `[ref:goodarzi-ghanaatshoar-2016]` and 2018 *Sci. Rep.* `[ref:goodarzi-ghanaatshoar-2018]` build photonic-crystal-based all-optical transistors where light *tunnels* through a small air gap via FTIR; a coherent control beam in the low-index gap region modulates the tunneling probability via interference, achieving reported amplification ≈20 in the THz regime. The FTIR event is load-bearing for the gain mechanism. Multiple FTIR optical-switch patents (US6519382, US10466422 et seq.) cover the application of FTIR as a routable switch in cross-connect architectures. **But:** (a) operating regime is THz / optical (not GHz), (b) the "transistor" framing is gate-compute (input → modulated output, single-channel), and (c) the FTIR event is a *switch* whose compute payload (the encoded signal) lives elsewhere; it is not an information-encoding event in itself. The amplification is intensity gain, not a fingerprint generator.

**1.3 "Quantum hyper-computing by means of evanescent photons" (concept-line).** A small thread of theoretical / speculative work proposes evanescent photons as a substrate for accelerated quantum computation via Aharonov-Bohm-type phase windings and meta-material-mediated tunneling structures `[ref:evanescent-quantum-hypercomputing]`. The proposal asserts compute primitives could be built from evanescent-coupled gates with operational time scaling more favourably than free-space photonic gates. **Status: speculative / theoretical, no experimental demonstration; the regime envisaged is metamaterial+optical rather than GHz; the paradigm is still gate-compute.** Useful as a citation that *the question has been asked* in a related form, but it does not occupy the GWC seam.

**1.4 Coupled-cavity Bose-Hubbard / Jaynes-Cummings-Hubbard simulators.** Hartmann-Brandão-Plenio 2006 `[ref:hartmann-brandao-plenio-2006]`, Greentree et al. 2006 `[ref:greentree-2006]`, Hartmann 2008 review `[ref:hartmann-2008-review]` (all already in BIBLIOGRAPHY): photon hopping (i.e., tunneling) between coupled cavities IS the kinetic term of an analog-simulated Bose-Hubbard / JC-Hubbard Hamiltonian; the compute task is *quantum simulation* of strongly-correlated photon physics. The tunneling event IS load-bearing — it is the J-coupling in the simulator — and the "compute" is the simulator's output state. **But:** (a) regime is overwhelmingly optical / superconducting-circuit-mK, (b) the compute target is *physics simulation* of a different system, not general-purpose fingerprint compute; (c) the framing imports many-body Hamiltonian language wholesale.

**1.5 Photonic molecules as switches / logic gates.** A robust thread implements photonic-molecule mode hybridization as the substrate for switches and logic gates: Boriskina 2010 `[ref:boriskina-2010]` on the spectral engineering side; Yang et al. 2016 *Sci. Rep.* `[ref:yang-2016-quantum-dot-bimodal]` (quantum-dot bimodal cavity AND/OR gates); reconfigurable-microcavity logic gate work in *Springer* and PhotoniCamics journals. Bonding/antibonding mode redistribution is the switching mechanism. **But:** (a) the FRAMING universally cites Boriskina 2010 photonic-molecule splittings as the result and treats tunneling as the implicit underlying mechanism without naming it as a separate paradigm element; (b) compute target is binary AND/OR/XOR (gate-compute), not fingerprint compute; (c) most realizations are optical/quantum-dot, NOT room-temp GHz on disordered cavities.

**1.6 Chaos-assisted tunneling in microwave cavities.** Dembowski-Hofferbert-Stöckmann 2000 *PRL* `[ref:dembowski-2000-chaos-tunneling]` and Hofferbert et al. 2005 *PRE* `[ref:hofferbert-2005-chaos-tunneling]`: superconducting microwave annular billiard at GHz, classical-EM, demonstrates whispering-gallery-mode tunneling through a chaotic phase-space region. Quasi-doublet splittings ARE measured spectral signatures of the tunneling. **This is the closest GHz/classical-EM/cavity-cavity sibling we found.** But: (a) framing is purely fundamental-physics (chaos theory + tunneling), not compute, (b) no compute primitive is proposed, (c) the mechanism is *intra-cavity* tunneling between regular-region tori, not GWC's *inter-cavity* near-field coupling. The fact that nobody followed this 2000–2005 line to compute is itself a white-space signal.

**1.7 Photonic Aharonov-Bohm cages with synthetic flux.** Longhi 2014 *Opt. Lett.* `[ref:longhi-2014-ab-cage]` and follow-on 2024 *Nano Lett.* on-chip realization `[ref:nano-lett-2024-ab-cage]`: tunneling between photonic resonator sites combined with a synthetic gauge field produces destructive-interference photon localization (Aharonov-Bohm-cage analogue). The tunneling between sites IS the substrate; the synthetic flux IS the programmable knob. **Closest-in-spirit prior art for tunneling-as-programmable-primitive,** but: (a) optical regime, (b) framing is "topological photonics / synthetic gauge fields" not fingerprint compute, (c) compute primitive proposed is *trapping* (cage = localizer), not the broader fingerprint family GWC enumerates.

### Part 2 — Where tunneling is treated as TRANSPORT only (the dominant pattern)

The bulk of the literature treats tunneling at GHz / sub-wavelength as a transport phenomenon:

- **Microwave tunneling experiments (Nimtz, Aichmann)** `[ref:nimtz-2008]`, `[ref:aichmann-nimtz-superluminal]`: 8.7 GHz prism-pair / undersized-waveguide tunneling at 4.7c group delay; the framing is signal transport across a barrier, with the entire debate being about whether information actually transits faster than c. Winful 2006 `[ref:winful-2006]` resolves this as stored-energy lifetime — the held energy IS information held, but no compute framing.
- **Evanescent waveguide directional couplers** (textbook: Pozar `[ref:pozar-microwave]`, Saleh-Teich): the coupler IS evanescent tunneling between modes; the standard framing is "power splitter / multiplexer / frequency separator," not compute.
- **Photonic reservoir computing on coupled microcavities** (Vandoorne 2014 `[ref:vandoorne-2014]`, evanescently coupled GaAs microring networks `[ref:bente-arxiv-2307-10950]`, microsphere-based RC, scalable-RC-on-coherent-photonic-processor `[ref:nakajima-rc-coherent-2021]`, microelectromechanical phonon-cavity RC `[ref:mems-rc-phonon-2026]`): tunneling IS the inter-cavity coupling that creates the high-dimensional reservoir state, but the compute is offloaded entirely to the *trained linear readout*; the reservoir is a black-box dynamical system. Tunneling is not named as the primitive — coupling is, and it is treated as opaque.
- **Bicone-like / split-ring evanescent coupling for directional couplers, filters, FSS** (Munk 2000 `[ref:munk-2000-fss-book]`, Manolatou-Haus-Joannopoulos 1999 `[ref:manolatou-1999]`): same — evanescent tunneling is the mechanism; framing is filter-design / signal routing.
- **Chipless RFID multi-resonator tags** `[ref:chipless-rfid-review-2019]`: the spectral fingerprint readout is the closest precedent for our fingerprint-compute output topology; the resonators are weakly coupled by near-field, but the compute target is *static identity*, not dynamic computation, and the framing never names tunneling as a primitive.

### Part 3 — Tunneling-time / delayed-choice / completion-latch link

The user asked specifically about whether tunneling-mediated coupling has been linked with completion-latch / time-symmetric / delayed-choice compute primitives.

**3.1 Steinberg group single-photon tunneling time** `[ref:steinberg-1993-photon-tunneling-time]`, `[ref:steinberg-weak-meas]` (already in BIBLIOGRAPHY for sister 20-doc): two-photon interferometer tunneling-time measurement (1.47±0.21 fs early arrival → 1.7c apparent velocity through a 1.1 µm 1D photonic bandgap). Steinberg explicitly invokes the weak-measurement / pre-and-post-selection (TSVF) framework to interpret tunneling time as a conditional / two-state-vector quantity. **This is the literature thread closest to "tunneling-coupled completion-latch":** the tunneling time of the photon ensemble that *survives* postselection (i.e., that completes the transit) is well-defined and operationally meaningful only when the destination measurement is fixed. The held state during tunneling is an ensemble of branches; the postselection (destination match) is what writes a definite tunneling time. Steinberg himself argues tunneling cannot transmit information in the signaling sense (any structured signal is faster through air) — but the *tunneling-event-as-conditional-on-destination-postselection* picture IS structurally a completion-latch.

**3.2 Delayed-choice variants involving tunneling.** The Wheeler-Jacques delayed-choice family `[ref:wheeler-1978-delayed-choice]`, `[ref:jacques-2007-delayed-choice]` does not specifically use tunneling barriers; the path inside the Mach-Zehnder is free-space propagation. But the delayed-choice quantum eraser `[ref:kim-1999-quantum-eraser]` and delayed-choice entanglement swapping `[ref:ma-2012-entanglement-swap]` use SPDC/BBO arms whose photon coincidences have been analyzed in tunneling-mediated weak-measurement extensions (the Toronto follow-on weak-measurement spin-Hall-effect-in-tunneling work `[ref:zhou-2014-spin-hall-photon-tunneling]`). **The connection exists but is sparse: there is not a sustained literature thread "tunneling-mediated delayed-choice completion-latch" — three or four discrete papers, no review, no consensus framing.** Per [[feedback_dont_dismiss_stigma_tagged_ideas]], the absence of consensus framing is not evidence the connection is absent — it is evidence the seam is unworked.

### Part 4 — Composite-chamber / disordered-amorphous-glass tunneling

The user asked whether tunneling in BMG-bounded / disordered-metallic-glass cavities specifically has been studied.

**4.1 Two-level systems (TLS) in amorphous solids — at low temperatures, as a LOSS mechanism.** Lisenfeld, Müller, Cole et al. `[ref:lisenfeld-2017-tls]`, `[ref:tls-microwave-amorphous]`: amorphous solids host two-level tunneling systems whose density and dipole moments dominate microwave dielectric loss in superconducting qubit substrates at mK temperatures. The tunneling IS observed (universal acoustic / dielectric absorption), and it IS resonantly coupled to GHz fields. **But:** the entire literature treats TLS as a *parasitic loss* to be eliminated for qubit T1/T2 protection. Nobody, to our search, has published "use the BMG TLS continuum as a compute resource at room temperature." **This is unambiguous white space.** The composite chamber's amorphous-network role per [[project_composite_metal_glass_chamber]] (continuum of impedance / tunneling-junction options at every void interface) is structurally analogous to the TLS bath, but the *read-out as compute* framing is unpublished.

**4.2 Anderson localization in disordered photonic lattices.** John 1987, Wiersma 1997, Schwartz 2007, Segev-Silberberg-Christodoulides 2013 (already in BIBLIOGRAPHY for 14-doc): photon localization in disordered media. The localized states ARE multi-tunneling-junction self-organized resonators. Compute uses: marginal — there is some "Anderson reservoir computing" speculation in the photonic-RC review literature `[ref:photonic-rc-review-2025]` but it has not been built or characterized. **Adjacent white space.**

**4.3 Wang 2019 BMG-honeycomb composite** `[ref:metal-frame-bmg-mrl-2019]` (already in BIBLIOGRAPHY): Ti6Al4V honeycomb + Zr-BMG infill, fabrication identical to GWC composite chamber — but mechanical-only characterization, zero GHz / coherent-drive characterization. Per 15-doc: GHz characterization IS the white space. Per this doc's narrower lens: GHz characterization *of the tunneling-junction continuum at every void interface* is the more specific white-space frame.

---

## Finding

**Headline (a): is tunneling-as-compute-primitive at GHz / sub-wavelength / classical-EM regime white space or covered?**

**WHITE SPACE in our specific framing, with three nearby occupied seams that we must distinguish from cleanly.**

The three nearby occupied seams that look most like overlap, and the precise distinctions:
1. **Quantum-coherent waveguide CNOT (Bristol).** Same physical mechanism (evanescent inter-waveguide tunneling = unitary gate). Distinguished from GWC by: (a) regime — sub-µm optical at room-temp-but-quantum-coherent-photon-Fock encoding, vs GWC GHz classical-EM; (b) paradigm — gate-compute on dual-rail qubits, vs GWC fingerprint compute on coupled-cavity hybridization spectra; (c) operating mode — single quantum-coherent gate event, vs continuous classical-field drive producing spectral fingerprint.
2. **FTIR optical transistor (Goodarzi-Ghanaatshoar).** Same physical mechanism (FTIR = inter-region tunneling). Distinguished by: (a) regime — THz/optical, not GHz; (b) tunneling event is a *switch* whose payload information lives elsewhere, not a fingerprint generator; (c) "transistor" framing imports gate-compute language.
3. **Coupled-cavity BHM/JCH simulators (Hartmann-Plenio, Greentree).** Same physical mechanism (photon hopping = tunneling = J-coupling). Distinguished by: (a) regime — optical-microcavity / superconducting-circuit-mK; (b) compute target — quantum simulation of a specific Hamiltonian, not general-purpose fingerprint compute; (c) framing — many-body Hamiltonian language, with operating-point optimization wholly inside that frame.

The GWC seam — *passive room-temperature GHz cavity-cavity hybridization fingerprint as the compute primitive, with the tunneling event itself encoding the spectral-spatial signature that IS the compute output* — does not appear to have a clean published precedent. The closest sibling at the right scale (GHz, classical-EM, cavity-cavity, room-temp) is chaos-assisted-tunneling in microwave annular billiards (Dembowski 2000 / Hofferbert 2005), which named the spectral-signature physics but did not propose any compute use. Two decades have passed without that line being followed to compute. The fact that the chaotic-cavity reservoir-computing thread (Frazier-Anlage 2022, del Hougne 2018) DID land at GHz/classical-EM but did NOT name tunneling as the primitive — instead opaquing it under "reservoir coupling" — is also a strong white-space signal.

**Headline (b): closest published competitors.**

| Competitor | What they own | What we own | Risk to GWC |
|---|---|---|---|
| Bristol O'Brien Si waveguide CNOT line `[ref:obrien-bristol-cnot]` | Tunneling-as-unitary-gate at sub-µm optical, quantum-coherent, dual-rail | GHz, classical-EM, cavity-cavity, fingerprint | LOW direct overlap (different regime + paradigm) |
| FTIR optical transistor (Goodarzi-Ghanaatshoar) | Tunneling-as-switch-with-amplification at THz | Cavity-cavity hybridization fingerprint at GHz | MODERATE — patent claim language must distinguish from FTIR-switch claim space (US6519382 etc.) explicitly |
| Hartmann-Plenio / Greentree BHM / JCH simulator line | Photon-hopping-as-Hamiltonian-J in many-body simulator | Photon-tunneling-as-fingerprint-feature in general-purpose compute | LOW — different compute target |
| Photonic-molecule logic gates (Boriskina lineage + Yang 2016) | Bonding/antibonding mode redistribution as binary AND/OR | Bonding/antibonding splitting as one feature in a multi-dim fingerprint | LOW direct overlap (gate vs fingerprint paradigm) |
| Chaos-assisted tunneling microwave billiards (Dembowski-Hofferbert) | Quasi-doublet measurement at GHz | Compute use of those splittings | LOW (no compute claim) — but cite as physics precedent |
| Photonic Aharonov-Bohm cage (Longhi 2014, 2024 follow-on) | Tunneling-as-substrate with synthetic-flux programmability | Drive-parameter programmability without synthetic flux | LOW (different programming axis) |
| Photonic / chaotic-cavity reservoir computing (del Hougne 2018, Vandoorne 2014, Frazier-Anlage 2022) | Cavity coupling as reservoir at GHz / optical | Naming of tunneling as the underlying primitive + cipher-archetype dictionary | MODERATE — the reservoir-computing community would say "tunneling is just coupling, why name it" — defense is fingerprint paradigm + cipher-archetype operator framing |

**Headline (c): connection to completion-latch / composite chamber.**

- **Completion-latch:** YES, there IS a literature thread connecting tunneling with completion-latch via Steinberg's two-state-vector / weak-measurement interpretation of tunneling time (`[ref:steinberg-1993-photon-tunneling-time]`, `[ref:steinberg-weak-meas]`). The tunneling-time conditional on postselection IS a completion-latch read. Three or four discrete papers, no review article, no community consensus — sparse but present. Strengthens the [[project_completion_latch_primitive]] case by giving it a tunneling-mediated mechanism story.
- **Composite chamber:** YES, the composite-chamber tunneling-junction continuum is structurally the room-temperature analogue of the TLS bath (`[ref:lisenfeld-2017-tls]`, `[ref:tls-microwave-amorphous]`) studied as a parasitic loss in mK qubit substrates. *Nobody has published a "use the TLS-continuum as a compute resource at room temperature" framing.* The composite chamber per [[project_composite_metal_glass_chamber]] occupies exactly that white space.

**Headline (d): recommended formalization language for the patent-claim slot.**

If the white space is confirmed (per Headline a), the patent-claim language should:

1. **Stake "passive room-temperature GHz cavity-cavity hybridization spectrum as compute output" explicitly** — this is the specific seam without a clean published precedent. Avoid "tunneling" as the standalone term in the claim head (the term is overloaded with the FTIR-switch / waveguide-CNOT prior art); use *"evanescent inter-cavity coupling at sub-wavelength gap producing a hybridization spectrum used as a multi-dimensional compute fingerprint"* or similar. Tunneling is named in the specification body as the underlying mechanism, not in the claim head.
2. **Add a dependent claim on "amorphous metallic glass infill providing a continuum of inter-cavity tunneling-junction impedance options"** — covers the composite chamber's specific contribution and stakes the room-temperature TLS-continuum-as-resource framing.
3. **Avoid explicit "quantum" framing** in the claim head — the operating regime is classical-EM Maxwell / evanescent fields. Reserve "quantum-mechanical mechanism without quantum cooling" for the white-paper marketing language, NOT the patent claim, where it would invite invalidation challenges based on the full quantum-photonic CNOT prior-art set.
4. **Add a dependent claim on "drive-parameter programming on fixed cavity-cavity geometry, with the spectral hybridization fingerprint reading the drive-parameter configuration"** — chains back to the strongest novelty seam from 12-doc (drive-parameter ISA) and stakes the joint claim.
5. **Defensively cite Bristol Si CNOT, FTIR transistor patents, and BHM simulator lineage** in the prosecution history — head off the obvious obviousness rejections.

---

## Evidence-quality scorecard for contested pieces

Per [[feedback_verify_summary_stats_against_raw]] and [[feedback_dont_dismiss_stigma_tagged_ideas]], the controversies in this literature are real. Honest scoring:

| Claim | Evidence quality | Notes |
|---|---|---|
| Tunneling time saturates with barrier thickness (Hartman effect) | Solid (well-replicated; Spielmann 1994, Steinberg 1993, Nimtz 1990s onward) | Effect is real; only the *interpretation* contested |
| Tunneling group delay = stored-energy lifetime, NOT transit time (Winful 2006) | Solid (theoretical resolution; widely accepted) | Use as the constraint-side citation when describing GWC inter-cavity transport speeds |
| Superluminal information transfer via tunneling (Nimtz interpretation) | Contested. Information-theoretic analyses (Steinberg, Diener, Winful) reject the signaling claim. Nimtz himself says no causality violation. | Do NOT cite as foundation for any GWC speed claim. Only cite to disclaim |
| Single-photon tunneling time consistent with phase-time, NOT semiclassical-time (Steinberg 1993 PRL 71:708) | Solid (single experimental result, well-cited, follow-on weak-measurement work supports) | Direct GWC-relevant: closest "tunneling event = postselection-conditional information" published result |
| Two-state-vector formalism / weak-value measurement of tunneling | Solid as math; interpretation contested | Per [[feedback_dont_dismiss_stigma_tagged_ideas]]: cite the math, flag the interpretation honestly |
| Photonic-crystal FTIR transistor amplification ≈20 (Goodarzi-Ghanaatshoar 2018) | Solid as simulation (Sci. Rep. paper); experimental verification status unclear from abstract | Treat as simulation result; flag if cited for engineering numbers |
| Chaos-assisted tunneling in microwave annular billiards (Dembowski 2000 PRL 84:867) | Solid (PRL, follow-on PRE 2005) | Direct GWC-relevant: GHz / classical-EM / cavity precedent for tunneling spectral signatures |
| Coupled-cavity BHM / JCH analog simulation (Hartmann-Plenio 2006, Greentree 2006) | Solid as theory; experimental realizations partial | Cite as analog-compute precedent; distinguish from GWC by compute-target |
| TLS-as-loss-mechanism in amorphous solids | Solid (decades of low-temp data; standard model of glasses) | Cite as "TLS continuum exists, has been studied only as parasitic loss" — the white-space frame |
| TLS-as-compute-resource at room temp | NO PUBLISHED EVIDENCE | This is the white-space claim itself; honest negative — confirms the white-space verdict |

---

## Active pursuit (action items)

**A6.1** — Update [[project_paradigm_advantages_to_formalize]] Entry 1 with the Headline (a)/(b)/(c)/(d) outcomes. Confirm white-space verdict; flag the three nearby occupied seams that the patent claim must distinguish from explicitly.

**A6.2** — Patent strategy update per [[project_patent_strategy_2026-05-14]]: add the four claim-language recommendations from Headline (d) to the next revision; add the defensive-citation list (Bristol CNOT, FTIR transistor patents US6519382 et seq., Hartmann-Plenio BHM, Goodarzi 2018) to the prosecution-history file.

**A6.3** — Update [[project_harmonic_compute_paradigm_clean_room]]: add a section on tunneling-as-paradigm-element specifically distinguishing from gate-compute analogues (Bristol CNOT, photonic-molecule AND/OR gates) and naming tunneling-mediated fingerprint hybridization as a fingerprint-compute primitive distinct from any of those.

**A6.4** — Update [[project_completion_latch_primitive]]: add the Steinberg-tunneling-time / TSVF-conditional-tunneling thread (3.1 in this doc) as a published precedent for tunneling-mediated completion-latch reads. Honest scope: small thread, no community consensus, but mechanism story is consistent.

**A6.5** — Update [[project_composite_metal_glass_chamber]]: add the TLS-continuum-as-compute-resource frame as a sister-formulation to the existing "amorphous-network = continuum of impedance options" framing. Flag the TLS-loss-literature (Lisenfeld 2017, et al.) as the white-space confirmation: the bath has been studied only as parasitic loss; nobody has framed it as a compute resource at room temp.

**A6.6** — v4 PAIR notation: add `tunneling_present` (bool) and `evanescent_coupling_strength` (numeric or hybridization_regime label) fields per the original Entry 1 A6 action item; the L6 outcome confirms these fields stake out distinct ground from prior art.

**A6.7** — Add to next session checklist: prepare an Steinberg-style weak-measurement / tunneling-time analysis path as a candidate Test JJ-CL-4 (sister to the three completion-latch tests already queued in [[project_completion_latch_primitive]]) — would test whether GWC bicone × bicone tunneling-mediated fingerprints show postselection-conditional structure.

---

## Documentation links

- [[project_paradigm_advantages_to_formalize]] — Entry 1 the trigger; updates per A6.1
- [[project_harmonic_compute_paradigm_clean_room]] — paradigm memory the tunneling-as-primitive framing graduates into per A6.3
- [[project_patent_strategy_2026-05-14]] — patent claim land per A6.2
- [[project_completion_latch_primitive]] — sister primitive class; tunneling-mediated completion-latch link per A6.4
- [[project_composite_metal_glass_chamber]] — TLS-continuum reframe per A6.5
- [[project_directional_channel_memory_pivot]] — directional channels / near-field tunneling-mediated transport sister
- [[project_bicone_near_field_dc_collapse]] — the JJ-pull observation that initially named the "bicone × bicone is tunneling" reframe
- [[feedback_intellectual_honesty_first]] — honest negatives are deliverable; the TLS-as-compute-resource null IS the load-bearing signal
- [[feedback_dont_dismiss_stigma_tagged_ideas]] — Steinberg / TSVF / Nimtz interpretation handling
- [[feedback_verify_summary_stats_against_raw]] — Hartman / superluminal claims verified against source-paper statements
- `tests/lookup_findings/14_lit_review_photon_trap_tunnel_2026-05-14.md` — sister doc, tunneling-as-transport / absorption lens
- `tests/lookup_findings/12_lit_review_wave_compute_2026-05-14.md` — wave-compute predecessor lit; reservoir computing context
- `tests/lookup_findings/13_lit_review_cavity_coupling_2026-05-14.md` — Bose-Hubbard / JCH / CMT context
- `tests/lookup_findings/19_lit_review_directional_channel_memory_2026-05-14.md` — directional-channel memory primitive
- `tests/lookup_findings/20_lit_review_completion_latch_2026-05-14.md` — completion-latch primitive
- `tests/lookup_findings/LIT_REVIEW_SUMMARY.md` — accumulating multi-pass synthesis (this finding feeds the Pass 2 follow-on tunneling-primitive section)
- `tests/RESEARCH_TRAIL.md` — Thread 26 entry (parallel L6 + L7 tunneling/density-density investigation)

---

## Sources

Internal:
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/14_lit_review_photon_trap_tunnel_2026-05-14.md` (sister doc; tunneling-as-transport coverage)
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/12_lit_review_wave_compute_2026-05-14.md` (wave-compute predecessors)
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/13_lit_review_cavity_coupling_2026-05-14.md` (cavity coupling / BHM / JCH)
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/20_lit_review_completion_latch_2026-05-14.md` (completion-latch sister)
- `/root/.claude/projects/-root/memory/project_paradigm_advantages_to_formalize.md` (trigger; Entry 1)
- `/root/.claude/projects/-root/memory/project_harmonic_compute_paradigm_clean_room.md` (clean-room design principle)
- `/root/.claude/projects/-root/memory/project_completion_latch_primitive.md` (sister primitive class)
- `/root/.claude/projects/-root/memory/project_composite_metal_glass_chamber.md` (composite chamber)
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/BIBLIOGRAPHY.md` (citation map)

External: see "## To add to BIBLIOGRAPHY.md" below (new slugs only — pre-existing slugs cited in the body are appended to BIBLIOGRAPHY's `Used in:` lines via the maintenance entry).

---

## To add to BIBLIOGRAPHY.md

(Append to "Journal papers" section unless noted. Use flock for concurrent-write safety per L7 coordination.)

### [ref:obrien-bristol-cnot]
- Citation: Politi, A., Cryan, M.J., Rarity, J.G., Yu, S. & O'Brien, J.L., "Silica-on-Silicon Waveguide Quantum Circuits," *Science* 320, 646 (2008); plus follow-ons including Crespi et al. for integrated CNOT.
- Type: paper (foundational)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Bristol O'Brien-group integrated photonic CNOT on silica-on-silicon. Evanescent inter-waveguide coupling at sub-µm separation as the unitary gate. Closest "tunneling-as-gate" prior art; distinguished from GWC by regime (sub-µm optical, quantum-coherent dual-rail) and paradigm (gate-compute, not fingerprint).

### [ref:goodarzi-ghanaatshoar-2016]
- Citation: Goodarzi, A. & Ghanaatshoar, M., "Controlling light by light: photonic crystal-based coherent all-optical transistor," *J. Opt. Soc. Am. B* 33, 1594 (2016).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Earlier paper to the 2018 Sci. Rep. piece. PC-based coherent all-optical transistor where light tunneling through air gap is the gain mechanism.

### [ref:goodarzi-ghanaatshoar-2018]
- Citation: Goodarzi, A. & Ghanaatshoar, M., "Coherent all-optical transistor based on frustrated total internal reflection," *Sci. Rep.* 8, 5069 (2018).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: All-optical transistor; FTIR is the load-bearing mechanism for amplification ≈20 in THz regime; coherent control beam in low-index gap modulates tunneling probability via interference. Distinguished from GWC by regime (THz/optical) and paradigm (gate-compute switch).

### [ref:evanescent-quantum-hypercomputing]
- Citation: Concept-line; e.g. Mancini, S. et al., "Quantum hyper-computing by means of evanescent photons" / "Accelerated Quantum Computation by means of Evanescent Photons and its Prospects for Optical Quantum Hypercomputers and Artificial Intelligence" (2019). Available via ResearchGate; not in flagship venue.
- Type: paper (concept-line, speculative)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external (abstract-level only; full text behind paywall)
- Notes: Theoretical proposal that evanescent-photon dynamics combined with metamaterial tunneling structures could accelerate quantum computation. Speculative, no experimental demonstration. Useful only as evidence "the question has been asked" in adjacent form.

### [ref:yang-2016-quantum-dot-bimodal]
- Citation: Yang, J. et al., "Low-photon-number optical switch and AND/OR logic gates based on quantum dot-bimodal cavity coupling system," *Sci. Rep.* 6, 19001 (2016).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Photonic-molecule-style AND/OR gate built from QD-bimodal coupling. Bonding/antibonding mode redistribution is switching mechanism. Cites Boriskina-style splittings; does not name tunneling as separate primitive.

### [ref:dembowski-2000-chaos-tunneling]
- Citation: Dembowski, C., Gräf, H.-D., Heine, A., Hofferbert, R., Rehfeld, H. & Richter, A., "First Experimental Evidence for Chaos-Assisted Tunneling in a Microwave Annular Billiard," *Phys. Rev. Lett.* 84, 867 (2000).
- Type: paper (foundational)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Superconducting microwave annular billiard at GHz, classical-EM, demonstrates whispering-gallery-mode chaos-assisted tunneling via quasi-doublet splittings. Closest-scale (GHz, classical-EM, cavity) sibling to GWC tunneling-mediated hybridization; framed as fundamental physics, not compute. The fact that two decades have passed without a compute follow-on is itself a white-space signal.

### [ref:hofferbert-2005-chaos-tunneling]
- Citation: Hofferbert, R., Alt, H., Dembowski, C., Gräf, H.-D., Harney, H.L., Heine, A., Rehfeld, H. & Richter, A., "Experimental investigations of chaos-assisted tunneling in a microwave annular billiard," *Phys. Rev. E* 71, 046201 (2005).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Extended PRE follow-on to Dembowski 2000. Same regime; same framing (no compute claim).

### [ref:longhi-2014-ab-cage]
- Citation: Longhi, S., "Aharonov-Bohm photonic cages in waveguide and coupled resonator lattices by synthetic magnetic fields," *Opt. Lett.* 39, 5892 (2014).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Photonic AB-cage trapping via destructive interference of tunneling between resonator sites combined with synthetic gauge field. Closest-in-spirit "tunneling as programmable primitive" prior art; optical regime, topological-photonics framing. Compute primitive proposed is trapping/localizer.

### [ref:nano-lett-2024-ab-cage]
- Citation: "On-Chip Photonic Localization in Aharonov-Bohm Cages Composed of Microring Lattices," *Nano Lett.* (2024). ACS pubs DOI 10.1021/acs.nanolett.3c05095.
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: 2024 on-chip realization of Longhi 2014 AB-cage proposal using indirectly coupled microring lattices with auxiliary rings introducing π-flux. Confirms AB-cage tunneling-mediated localization is experimentally accessible; framing remains topological-photonics, not GWC compute paradigm.

### [ref:aichmann-nimtz-superluminal]
- Citation: Aichmann, H. & Nimtz, G., "The Superluminal Tunneling Story," arXiv:1304.3155 (2013); also Aichmann-Nimtz 1994 HP-laboratory experiments.
- Type: paper (concept-line, controversial)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: 8.7 GHz prism-pair / undersized-waveguide tunneling at 4.7c group delay; transmission of Mozart's 40th Symphony FM-encoded through 11.4 cm barrier waveguide. Honest framing: signal *recognition* preserved; information-theoretic causality preserved (Nimtz's own statement, not just critics'). Cited only to disclaim — do NOT use as foundation for any GWC speed claim.

### [ref:steinberg-1993-photon-tunneling-time]
- Citation: Steinberg, A.M., Kwiat, P.G. & Chiao, R.Y., "Measurement of the single-photon tunneling time," *Phys. Rev. Lett.* 71, 708 (1993).
- Type: paper (foundational)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Two-photon interferometer measurement of tunneling time across 1.1-µm 1D photonic-bandgap barrier; peak arrives 1.47±0.21 fs early → 1.7c apparent velocity. Result consistent with phase-time / group delay, NOT with semiclassical time. Direct GWC-relevant: closest "tunneling-event-as-postselection-conditional-information" published result; the postselection IS what writes a definite tunneling time, structurally a completion-latch read.

### [ref:zhou-2014-spin-hall-photon-tunneling]
- Citation: Zhou, X. et al., "Observation of Spin Hall Effect in Photon Tunneling via Weak Measurements," *Sci. Rep.* 4, 7388 (2014).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Combines weak-measurement / pre-and-post-selection technique with photon tunneling. Observes spin Hall effect in tunneling regime. Direct evidence that tunneling events admit TSVF / weak-value treatment; reinforces the completion-latch link per Headline (c).

### [ref:lisenfeld-2017-tls]
- Citation: Lisenfeld, J., Bilmes, A., Matityahu, S., Zanker, S., Marthaler, M., Schechter, M., Schön, G., Shnirman, A., Weiss, G. & Ustinov, A.V., "Decoherence spectroscopy with individual two-level tunneling defects," *Sci. Rep.* 6, 23786 (2016); plus 2017 follow-on review of TLS in superconducting circuits.
- Type: paper (concept-line)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Individual TLS defects probed in superconducting qubit substrates; characterizes tunneling defects in amorphous solids as the dominant low-temp dielectric-loss mechanism at GHz. Cited only as the "TLS = parasitic loss" framing; the white-space confirmation is that nobody has flipped this framing to "TLS continuum as compute resource at room temperature."

### [ref:tls-microwave-amorphous]
- Citation: Concept-line; e.g. "Universal Dielectric Loss in Glass from Simultaneous Bias and Microwave Fields," *Phys. Rev. Lett.* 110, 157002 (2013); plus Phillips 1972 / Anderson-Halperin-Varma 1972 standard tunneling model.
- Type: concept-line (multiple)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Standard tunneling model of glasses (Anderson-Halperin-Varma 1972, Phillips 1972) and modern qubit-substrate dielectric-loss measurements. The reference framework for amorphous-solid TLS; in all of this work the framing is loss/parasitic, not compute resource.

### [ref:bente-arxiv-2307-10950]
- Citation: e.g. arXiv:2307.10950, "Direct coupling of nonlinear integrated cavities for all-optical reservoir computing" (2023); also arXiv:2405.06102 follow-on for fibre data recovery.
- Type: paper (concept-line)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Evanescently coupled GaAs microring networks for reservoir computing at GHz. Tunneling IS the inter-cavity coupling that creates reservoir state; framing is reservoir-computing black-box dynamical system. Tunneling not named as primitive.

### [ref:nakajima-rc-coherent-2021]
- Citation: Nakajima, M. et al., "Scalable reservoir computing on coherent linear photonic processor," *Commun. Phys.* 4, 20 (2021).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Coherent linear photonic processor for reservoir computing; coupling mechanism includes evanescent inter-element. Framing same as Vandoorne 2014 / Bente lineage.

### [ref:mems-rc-phonon-2026]
- Citation: e.g. "Implementation of reservoir computing using coupled microelectromechanical drum resonators via sideband-pumped phonon-cavity dynamics," *Microsystems & Nanoengineering* (2026).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Phonon-cavity (acoustic analogue) reservoir computing. Confirms the reservoir-computing community has not invoked tunneling-as-primitive even at this near-mechanical adjacent regime.

### [ref:photonic-rc-review-2025]
- Citation: "Photonic reservoir computing: a thematic review," *J. Phys. Photonics* (2025); IOPscience 10.1088/2515-7647/ae2e67.
- Type: paper (review)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Modern thematic review of photonic reservoir computing. Confirms that across the field, evanescent / tunneling coupling is treated as opaque "coupling," not named as a separate compute primitive.

### [ref:ftir-switch-patents]
- Citation: Concept-line, US patents on FTIR-as-optical-switch — e.g. US6519382B1 (Ricoh, "Frustrated total internal reflection switch using waveguides," 2003); US10466422B1 ("FTIR/TIR optical switch using a moving waveguide," 2019); IEEE 1996 conference paper "Frustrated total internal reflection an alternative for optical cross-connect architectures" (DOI 10.1109/ECOC.1996.739516).
- Type: patent / concept-line
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Long-running patent thread on FTIR-as-switch in optical cross-connect / moving-waveguide architectures. The closest commercial-IP-space prior art for tunneling-as-switch; GWC patent claims must distinguish from this space explicitly.

### [ref:chipless-rfid-review-2019]
- Citation: Concept-line; chipless RFID review papers ~2019 onward (e.g. Tedjini et al., Karmakar et al.). Slug already exists (cited in 12-doc) — append `26_photon_tunneling_as_compute_primitive_2026-05-14.md` to its `Used in:` line. NEW USE noted here.
- Type: paper / concept-line (existing slug)
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Chipless-RFID multi-resonator tags as the closest precedent for spectral-fingerprint output topology; weak near-field coupling between resonators, but compute target is static identity not dynamic computation.

(Pre-existing slugs additionally cited in this doc — append `26_photon_tunneling_as_compute_primitive_2026-05-14.md` to their `Used in:` lines: `[ref:carniglia-mandel-1971]`, `[ref:nimtz-2008]`, `[ref:winful-2006]`, `[ref:spielmann-1994]`, `[ref:gorodetsky-ilchenko-1999]`, `[ref:smith-boyd-2004]`, `[ref:coupled-cavity-rabi]`, `[ref:fractional-tunneling-2013]`, `[ref:boriskina-2010]`, `[ref:hartmann-brandao-plenio-2006]`, `[ref:greentree-2006]`, `[ref:hartmann-2008-review]`, `[ref:munk-2000-fss-book]`, `[ref:manolatou-1999]`, `[ref:pozar-microwave]`, `[ref:vandoorne-2014]`, `[ref:wheeler-1978-delayed-choice]`, `[ref:jacques-2007-delayed-choice]`, `[ref:kim-1999-quantum-eraser]`, `[ref:ma-2012-entanglement-swap]`, `[ref:steinberg-weak-meas]`, `[ref:metal-frame-bmg-mrl-2019]`, `[ref:john-1987]`, `[ref:wiersma-1997]`, `[ref:schwartz-2007]`, `[ref:segev-silberberg-2013]`.)
