# 12 — Literature Review: Wave-Based Compute Predecessors and State of the Art

> Scope: history of wave-based / analog physical compute relevant to GWC's claims (cavity-as-operator, drive-parameter ISA, hierarchical compute, intrinsic mode-persistence memory, multi-point spectral fingerprint output). Companion agents cover cavity/coupled-mode physics, photon trapping, materials, and math/adjacent — not duplicated here. Time-boxed pull, ~12 papers slugged.

## Question

What has the wave-based / physical analog compute community actually built and shown? Of GWC's specific claims — cavity geometry **is** the operator, drive parameters program **which** operation runs on the same hardware, output is a **multi-point spectral fingerprint**, memory is **intrinsic to mode persistence**, and the architecture is **hierarchical (cell → cluster → region)** — which are settled, which are refuted, which are genuinely novel? Where do we *not* need to test?

## State of the art

### 1. Reservoir computing (RC) foundations

Two independent 1999–2002 papers founded the field. Jaeger's echo-state network [ref:jaeger-2001-esn] (GMD Tech Report 148) showed that a randomly-wired, *fixed* recurrent net plus a trained linear readout can solve nonlinear time-series tasks — only the readout learns. Maass et al. [ref:maass-2002-lsm] proved the same for spiking nets ("liquid state machines") and proved universal approximation for fading-memory operators on time-series. Lukoševičius & Jaeger's 2009 review [ref:lukosevicius-jaeger-2009] is the standard methodology source. Tanaka et al.'s 2019 *Neural Networks* review [ref:tanaka-2019-prc] is the canonical taxonomy of *physical* reservoirs (electronic, photonic, spintronic, mechanical, biological); GWC sits inside that taxonomy as a microwave-cavity reservoir variant.

### 2. Photonic reservoir computing

Larger et al. 2012 [ref:larger-2012] demonstrated optoelectronic delay-loop RC at the speech-recognition benchmark. Brunner et al. 2013 [ref:brunner-2013] hit gigabyte/s data rates with a semiconductor laser plus delayed feedback. Vandoorne et al. 2014 [ref:vandoorne-2014] is the load-bearing precedent: a **passive integrated silicon photonic reservoir** (16-node SOI mesh, no power dissipated in the reservoir) doing arbitrary Boolean ops with memory plus 5-bit header recognition at 12.5 Gbit/s. Architecturally this is what GWC is — a passive interference network whose response *is* the computation — but in 2D photonics with engineered waveguide topology rather than 3D dielectric cavities.

### 3. Neuromorphic photonics / commercial photonic AI

Tait et al. 2017 [ref:tait-2017] (Princeton/Prucnal) demonstrated silicon photonic weight banks and proved isomorphism between microring meshes and continuous neural networks. Shen, Harris, Englund et al. 2017 [ref:shen-2017-nphoton] built a 56-MZI cascaded mesh (Mach-Zehnder interferometers) for fully-optical deep learning — the architecture Lightmatter and Lightelligence later commercialized into AI accelerators. The paradigm is **photonic matrix-multiply** (linear MZI mesh + electronic nonlinearity). It is *not* cavity-as-operator; it is engineered linear unitary transform.

### 4. Analog electronic / in-memory compute

Mythic AnalogPIM and similar (e.g. IBM analog, Rain Neuromorphics) implement vector-matrix multiply in-place on flash memory at 8-bit precision. Limitations are well-documented: matrix size capped by array size, ADC/DAC overhead at the boundary, weight reconfiguration cost destroys the O(N) advantage when networks exceed array size. This is **digital weights, analog dot product** — orthogonal to wave-based compute. GWC's claim of programming via drive parameters (rather than re-burning weights) is genuinely different, but analog-PIM is the competitor for "do MAC efficiently" benchmarks.

### 5. Wave-based metamaterial computing (closest prior art to GWC)

This is the line GWC most directly extends — and most directly competes with. Silva, Engheta et al. 2014 *Science* [ref:silva-engheta-2014] showed metamaterial blocks can perform calculus operations (differentiation, integration, convolution) on incident wavefronts: **geometry encodes the operator**. Estakhri, Edwards & Engheta 2019 *Science* [ref:estakhri-engheta-2019] solved integral equations with inverse-designed microwave metastructures. The 2020 Nature Reviews Materials piece by Zangeneh-Nejad et al. [ref:zangeneh-2020-nrm] is the field review. Tirole et al. 2025 [ref:tirole-2025-natcomms] built a *programmable* wave-based analog computing machine — a metastructure that designs metastructures via reconfigurable couplers. The closest single-paper precedent to GWC's chaotic-cavity-with-tunable-drive thesis is del Hougne & Lerosey 2018 *PRX* [ref:delhougne-lerosey-2018]: a chaotic microwave cavity with reconfigurable metasurface walls performs analog computations on Wi-Fi-band signals; the *cavity* does the computation, the *boundary* configures it. Anlage's group 2022 [ref:frazier-anlage-2022] formalized "short-wavelength reverberant wave systems" as physical reservoirs. Hughes et al. 2019 *Sci Adv* [ref:hughes-2019] proved the formal mathematical mapping between wave physics (acoustic and optical) and recurrent neural networks; Wright, McMahon et al. 2022 *Nature* [ref:wright-2022] generalized this to "physical neural networks" trained by physics-aware backpropagation across mechanical, electronic, and optical substrates. The takeaway: the *idea* that a passive wave medium can be a programmable analog computer is settled. The *cavity-array hierarchy with drive-parameter ISA* claim is not.

### 6. RF / microwave analog compute and chipless RFID

Chipless-RFID literature [ref:chipless-rfid-review-2019] shows that resonator arrays with multiple distinct resonant frequencies produce a multi-peak spectral signature readable by a swept-frequency reader, encoding ~32 bits per tag through presence/absence of peaks at predetermined frequencies. This is the closest commercial precedent to GWC's **"output is a multi-point spectral-spatial fingerprint"** claim — but chipless RFID encodes static identity, not dynamic computation; the spectrum is fixed by geometry at fab time, not modulated by drive.

## Claim/technique mapping table

| GWC claim | Prior art | What it showed | Implication for us |
|---|---|---|---|
| Cavity geometry IS the operator | Silva-Engheta 2014; Estakhri-Engheta 2019; del Hougne-Lerosey 2018 | Metamaterial / chaotic-cavity geometry does math (diff, integ, integral eqns) on incident waves | **SETTLES the principle** — we don't need to defend "wave geometry can compute." We need to show our *specific* cavity-archetype dictionary maps to *specific* operations. |
| Passive substrate, no power in reservoir | Vandoorne 2014; del Hougne 2018 | Passive Si-photonic mesh and passive chaotic cavity both compute without power dissipation in the reservoir | **SETTLES the energy story** — the "passive analog beats active digital on energy" argument is established. Don't re-derive. |
| Drive parameters as ISA (same HW, different operation per drive setting) | Tirole 2025 (reconfigurable couplers), del Hougne 2018 (reconfigurable metasurface boundary) | Both reconfigure compute by changing **boundary** or **coupler state**, not drive frequency/phase/mode | **GENUINELY NOVEL angle** — prior art reprograms via *structural* reconfiguration; we reprogram via *drive-parameter sweep on fixed geometry*. This is the patentable seam. Worth careful prior-art search. |
| Multi-point spectral fingerprint as output | Chipless RFID (multi-resonator spectral barcode); spin-wave RC with multiple CPW detectors [ref:papp-2024-magnonic] | Multi-resonator + multi-readout already standard in RFID and physical RC | **SETTLES output topology** — the multi-readout spectral-fingerprint paradigm is established; novelty is in *operation-specific* fingerprints, not in fingerprinting per se. |
| Memory intrinsic to mode persistence | Photonic RC fading-memory / Q-factor literature; Vandoorne 2014; Lugnan 2025 (non-fading) | Memory time = Q × cavity transit time; non-fading memory shown via coupled microring networks | **SETTLES the memory mechanism** — Q-factor = memory time is canonical. We can cite, not re-prove. Hierarchical memory across cell/cluster/region scales is novel framing if we can show timescale separation. |
| Hierarchical compute (cell ≈ register, cluster ≈ working memory, region ≈ cache) | None found at this exact framing | Anlage-group reverberant-cavity work treats single cavity as reservoir; no published cavity-hierarchy compute architecture | **GENUINELY NOVEL** — no precedent for the cell/cluster/region/device stack as a compute hierarchy. Risk: if it doesn't show timescale separation in our data, the framing collapses to "a cavity is a reservoir." |
| Cavity-archetype dictionary (52 families → operations) | Reservoir-computing literature treats reservoir as opaque "black-box" dynamical system | RC explicitly does **not** map specific reservoir geometries to specific operations — readout learns post-hoc | **GENUINELY NOVEL** — this is GWC's most distinctive bet. Reservoir computing community would likely call it "fitting the reservoir to the task," which they consider unnecessary. We must defend why a dictionary is better than a learned readout. |
| Geometric eigenmode → fingerprint spectrum mapping (the cipher overlap) | No direct precedent in compute literature; cipher work is internal | Internal Prometheus cipher v11 work | **GENUINELY NOVEL** — but only because the cipher itself is novel. External compute community has no concept of an Z-derived spectral predictor. |

## Where GWC is genuinely novel (the white space)

1. **Drive-parameter programming on a fixed geometry.** Prior wave-compute work reconfigures via metasurface or coupler state changes (i.e., changes the geometry to change the operation). GWC claims the same hardware runs different operations under different drive (frequency, phase, mode, decoherence). This is the strongest novelty seam and is patent-worthy.
2. **Geometry-archetype → operation dictionary.** RC orthodoxy says "any sufficiently rich nonlinear medium works; train the readout." We claim specific archetypes (52 families in `master.json`) map to specific compute primitives. Either we are right and this is the breakthrough, or we are wrong and a learned readout makes our dictionary irrelevant. Empirically falsifiable.
3. **Hierarchical cavity stack as compute hierarchy.** No published wave-compute paper treats cavity → cluster → region as a register-file-style hierarchy with timescale-separated memory. Likely defensible if we can show distinct correlation times at each scale.

## Where we should worry (overlapping IP / competing claims)

- **del Hougne / Lerosey / Davy line** [ref:delhougne-lerosey-2018] and follow-ups — closest prior art; chaotic cavity + reconfigurable boundary; same general "passive cavity does compute" thesis. Differentiator: they reconfigure *boundary*, we reconfigure *drive*. Patent claims should foreground that distinction explicitly.
- **Engheta group metamaterial computing** [ref:silva-engheta-2014, ref:estakhri-engheta-2019] — owns the "metamaterial-geometry-as-operator" IP space at the principle level. Our claims at that altitude (geometry computes) overlap heavily; we need to stay below them at the specific-archetype-dictionary level.
- **Lightmatter / Lightelligence / Luminous Computing** — own commercial photonic-AI accelerator IP for MZI-mesh matrix-multiply. Different architecture (engineered linear unitary, not passive cavity), so direct overlap is small, but they own the "photonic compute beats CMOS on energy" narrative in industry.
- **Tirole 2025 programmable metastructure** [ref:tirole-2025-natcomms] — newest competitor; programmable analog wave computer. Read full paper to confirm whether their programmability includes drive-parameter axes or only structural axes.

## Where we don't need to test (others have settled it)

- **Passive wave media compute without power dissipation in the medium.** Vandoorne 2014, del Hougne 2018, Estakhri-Engheta 2019 all settle this. Do not benchmark "GWC uses less energy than CPU" as if it were a contribution — cite.
- **Q-factor sets memory time.** Canonical in photonic RC. Cite, do not re-derive.
- **A passive nonlinear medium plus a trained readout can do universal time-series approximation (fading-memory operators).** Maass 2002, Lukoševičius-Jaeger 2009, Tanaka 2019. Universality is settled. Do not re-prove universality; demonstrate *specific* primitives.
- **Multi-readout spatial sampling of a single reservoir produces high-dimensional state vectors.** Standard in physical RC since 2002. Cite.
- **Cavity geometry can implement specific math operations (differentiation, integration, convolution, integral-equation solving).** Engheta line settles this for engineered metamaterials. The *direct* operator-dictionary question for our 52-family library is novel; the *principle* is not.

**Strongest "we don't need to test" finding:** Vandoorne 2014's passive Si-photonic reservoir already proves a passive interference network can do Boolean logic with memory at >10 Gbit/s with zero power dissipation in the reservoir. We should not benchmark against CPUs to prove the energy point — that argument is won. Instead, benchmark against *other physical reservoirs* (Vandoorne 2014, del Hougne 2018, Frazier-Anlage 2022) on tasks where our *drive-parameter ISA* and *archetype dictionary* should give us per-task advantages they cannot get from undifferentiated reservoir geometry.

## Sources

Internal:
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/` — project context (CANONICAL_STATE, primitives, master.json)
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/07_circuit_language_layer1_chebyshev_review_2026-05-14.md` — circuit language v3 background
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/BIBLIOGRAPHY.md` — citation map

External: see "## To add to BIBLIOGRAPHY.md" below.

## To add to BIBLIOGRAPHY.md

### [ref:jaeger-2001-esn]
- Citation: Jaeger, H., "The 'echo state' approach to analysing and training recurrent neural networks," GMD Report 148, German National Research Center for Information Technology (2001).
- Type: tech report (foundational)
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Founding ESN paper. Random fixed recurrent net + trained linear readout. The reservoir-computing paradigm starts here.

### [ref:maass-2002-lsm]
- Citation: Maass, W., Natschläger, T. & Markram, H., "Real-time computing without stable states: A new framework for neural computation based on perturbations," *Neural Computation* 14, 2531–2560 (2002).
- Type: paper (foundational)
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Liquid state machine. Universal approximation for fading-memory operators on continuous-time signals.

### [ref:lukosevicius-jaeger-2009]
- Citation: Lukoševičius, M. & Jaeger, H., "Reservoir computing approaches to recurrent neural network training," *Computer Science Review* 3, 127–149 (2009).
- Type: paper (review)
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Standard methodology review for RC. Reservoir generation, readout training, ESP property.

### [ref:tanaka-2019-prc]
- Citation: Tanaka, G., Yamane, T., Héroux, J.B. et al., "Recent advances in physical reservoir computing: A review," *Neural Networks* 115, 100–123 (2019).
- Type: paper (review)
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Canonical taxonomy of physical reservoirs (electronic, photonic, spintronic, mechanical, biological). GWC fits the "microwave cavity" branch.

### [ref:vandoorne-2014]
- Citation: Vandoorne, K. et al., "Experimental demonstration of reservoir computing on a silicon photonics chip," *Nature Communications* 5, 3541 (2014).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: First passive integrated photonic reservoir. 16-node SOI mesh, no power in reservoir, Boolean logic with memory + 5-bit header recognition at 12.5 Gbit/s. Closest 2D analog to GWC's passive-cavity approach.

### [ref:brunner-2013]
- Citation: Brunner, D., Soriano, M.C., Mirasso, C.R. & Fischer, I., "Parallel photonic information processing at gigabyte per second data rates using transient states," *Nature Communications* 4, 1364 (2013).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Semiconductor laser with delayed feedback as RC; speech recognition + chaotic time-series prediction at >1 Gbyte/s.

### [ref:larger-2012]
- Citation: Larger, L. et al., "Photonic information processing beyond Turing: an optoelectronic implementation of reservoir computing," *Optics Express* 20, 3241–3249 (2012).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: First optoelectronic delay-loop RC implementation; benchmark for speech-digit recognition.

### [ref:tait-2017]
- Citation: Tait, A.N., Ferreira de Lima, T., Zhou, E., Wu, A.X., Nahmias, M.A., Shastri, B.J. & Prucnal, P.R., "Neuromorphic photonic networks using silicon photonic weight banks," *Scientific Reports* 7, 7430 (2017).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Microring weight banks; isomorphism between Si-photonic circuit and continuous neural network. Princeton/Prucnal-group neuromorphic-photonics line.

### [ref:shen-2017-nphoton]
- Citation: Shen, Y., Harris, N.C., Skirlo, S., Prabhu, M., Baehr-Jones, T., Hochberg, M., Sun, X., Zhao, S., Larochelle, H., Englund, D. & Soljačić, M., "Deep learning with coherent nanophotonic circuits," *Nature Photonics* 11, 441–446 (2017).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: 56-MZI cascaded mesh for fully-optical deep learning. Architectural precursor to Lightmatter / Lightelligence commercial photonic AI accelerators.

### [ref:silva-engheta-2014]
- Citation: Silva, A., Monticone, F., Castaldi, G., Galdi, V., Alù, A. & Engheta, N., "Performing mathematical operations with metamaterials," *Science* 343, 160–163 (2014).
- Type: paper (foundational)
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Founding paper for "metamaterial geometry encodes operator." Spatial differentiation, integration, convolution via subwavelength metascreens or layered slabs. Prior art for GWC's geometry-as-operator claim at the principle level.

### [ref:estakhri-engheta-2019]
- Citation: Estakhri, N.M., Edwards, B. & Engheta, N., "Inverse-designed metastructures that solve equations," *Science* 363, 1333–1338 (2019).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Microwave-frequency inverse-designed metastructure solves Fredholm integral equation experimentally. Direct extension of Silva-Engheta-2014 from theoretical to experimental and from operators to equation-solving.

### [ref:zangeneh-2020-nrm]
- Citation: Zangeneh-Nejad, F., Sounas, D.L., Alù, A. & Fleury, R., "Analogue computing with metamaterials," *Nature Reviews Materials* 6, 207–225 (2020).
- Type: paper (review)
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Standard review of metamaterial analog computing field. Cite for "wave-based metamaterial compute is a recognized field" framing.

### [ref:delhougne-lerosey-2018]
- Citation: del Hougne, P. & Lerosey, G., "Leveraging chaos for wave-based analog computation: Demonstration with indoor wireless communication signals," *Phys. Rev. X* 8, 041037 (2018).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: **Closest single-paper prior art to GWC.** Chaotic microwave cavity (room-scale) with reconfigurable metasurface walls performs analog compute on Wi-Fi-band signals. The cavity *is* the computer; the metasurface *programs* it. Differentiator for GWC: we program via drive parameters on fixed geometry, not by reconfiguring the boundary. **Patent claims must foreground this seam.**

### [ref:tirole-2025-natcomms]
- Citation: Tirole, R., et al., "Programmable wave-based analog computing machine: a metastructure that designs metastructures," *Nature Communications* 16, 56019 (2025); arXiv:2301.02850.
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external / not-fully-read
- Notes: Newest programmable-metastructure analog computing platform; phase shifter + amplifier modules at 45 MHz, applicable up to GHz/THz. **Action item: full read to confirm whether their "programmability" includes drive-parameter axes (would shrink GWC's patent seam) or only structural-coupling axes (preserves it).**

### [ref:hughes-2019]
- Citation: Hughes, T.W., Williamson, I.A.D., Minkov, M. & Fan, S., "Wave physics as an analog recurrent neural network," *Science Advances* 5, eaay6946 (2019).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Formal mathematical mapping between wave physics (acoustic and optical) and RNN dynamics. Inverse-designed inhomogeneous medium classifies vowels from raw audio. Theoretical underpinning for "wave system = recurrent neural network."

### [ref:wright-2022]
- Citation: Wright, L.G., Onodera, T., Stein, M.M., Wang, T., Schachter, D.T., Hu, Z. & McMahon, P.L., "Deep physical neural networks trained with backpropagation," *Nature* 601, 549–555 (2022).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Physics-aware training (in situ + in silico backprop) on three substrates: driven metal plate, nonlinear electronic oscillator, ultrafast SHG. Image classification at 87/93/97% test accuracy. Generalizes wave-as-NN beyond optics. If GWC needs to train, this is the methodology to cite.

### [ref:frazier-anlage-2022]
- Citation: Frazier, B.W., Antonsen, T.M., Anlage, S.M. & Ott, E., "Short-wavelength reverberant wave systems for physical realization of reservoir computing," arXiv:2204.07036 (2022).
- Type: paper / preprint
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Anlage-group formalization of chaotic cavity as physical reservoir. Treats high-mode-density reverberant cavity as RC substrate. Direct sibling of GWC architecture; differs in that they treat the cavity as opaque RC reservoir while GWC claims geometry-archetype-specific operations.

### [ref:papp-2024-magnonic]
- Citation: Papp, Á. et al. (2024–2025 magnonic / spin-wave RC literature including hybrid magnonic reservoir computing, arXiv:2405.09542 and follow-ons).
- Type: concept-line (multiple papers)
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Spin-wave / magnonic reservoir computing line — uses YIG single-crystal substrate with multiple coplanar-waveguide detectors as a multi-readout spectral fingerprint reservoir. Closest precedent for GWC's multi-point spectral fingerprint output topology. Cite as cross-substrate confirmation that the paradigm works.

### [ref:chipless-rfid-review-2019]
- Citation: Forouzandeh, M. & Karmakar, N. (and related chipless-RFID review literature, *Sensors* and similar venues, 2019–2021).
- Type: concept-line (review literature)
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Multi-resonator spectral-signature encoding (~32 bits) read by swept-frequency reader. Closest commercial precedent for GWC's multi-peak spectral fingerprint output, but encodes static identity not dynamic compute. Conceptual prior art for "read out a fingerprint, not a digit."

---

**Summary for caller:**
- (a) **15 papers slugged** (12 single-paper, 3 concept-line); 12 distinct foundational/load-bearing citations.
- (b) **Novelty assessment:** GWC's *cavity-as-operator* and *passive-substrate-compute* claims are settled prior art (Engheta line + Vandoorne 2014 + del Hougne 2018) — we should cite, not defend. The genuinely-novel seam is **drive-parameter programming on fixed geometry** (vs. boundary reconfiguration) plus the **archetype-to-operation dictionary** (vs. opaque-reservoir-with-trained-readout). The cavity-hierarchy framing is also novel-by-omission but needs empirical timescale-separation evidence to survive.
- (c) **Strongest "we don't need to test":** Vandoorne 2014 *Nat Commun* — passive integrated Si-photonic reservoir already does Boolean logic + pattern recognition at >10 Gbit/s with zero power in the reservoir. We should **stop benchmarking GWC against CPUs to prove the energy story** — that argument is won by the field. Benchmark against other physical reservoirs (Vandoorne, del Hougne, Frazier-Anlage) on tasks where drive-parameter ISA and archetype dictionary should beat undifferentiated reservoir geometry.
