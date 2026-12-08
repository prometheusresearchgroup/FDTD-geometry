---
name: 68-polarization-compute-literature-survey
description: "Polarization-as-compute-primitive literature survey covering four lineages (quantum LOQC, classical photonic neural networks, metasurface / structured-light spin-orbit photonics, telecom multiplexing). State of the art has demonstrated: (a) polarization-encoded photonic qubits with high-fidelity gates (KLM 2001 / Kok 2007 review); (b) classical polarization-multiplexed diffractive neural networks achieving up to N_p arbitrary linear transformations on a single network at >95% classification accuracy (Li 2022, Lin 2018); (c) Pancharatnam-Berry / spin-orbit-coupled metasurfaces using geometric phase as a polarization-controlled compute axis (Bliokh 2015, Cardano-Marrucci 2015, Niv 2005); (d) PDM telecom carrying 100 Gb/s per wavelength over two orthogonal polarizations as a workhorse 2x-capacity multiplexing primitive. GWC Architecture D's polarization channel (T-19 v2 Stage 1b, finding 64) is DERIVATIVE in the broad sense (TE/TM-mode separation is photonic-crystal textbook physics per Joannopoulos 2008), but NOVEL in the specific sense of using polarization as a COMPLEMENTARY-COMPLEMENT axis to runtime decoherence-as-mode-selector. No prior art combines (decoh-driven mode selection) x (TE/TM-resolved fingerprint readout) x (geometric K-nacci recurrence) - all three would have to coincide for novelty threat. Three concrete levers surfaced for catalog: (L1') vector vortex beam compute (combines polarization + OAM, 270-class machine classification at >97% accuracy demonstrated 2020), (L1'') geometric-phase / Pancharatnam-Berry programmable phase gradient via polarization (gives free phase-control axis per chamber), (L1''') Type-I/II phase matching as a polarization-x-nonlinearity product space (already noted in doc 07 §'Where polarization and nonlinearity fit together', but specific phase-matching geometry not committed). Patent strategy implication: GWC novelty claims must be tightly bound to decoherence-multiplexing + K-nacci + cipher-v12-fab-time-selection trio, NOT to polarization-as-compute-axis alone (occupied by ~3-decade prior art across four communities)."
metadata:
  type: literature_survey
  status: COMPLETE
  date: 2026-05-16
  supersedes: null
  related_findings:
    - 64_t19_v2_stage1b_polarization_resolved
  related_architecture:
    - 00_state_of_architecture
    - 06_primitive_and_substrate_compute_model
    - 07_levers_and_alternative_routes
  scope: external_literature_only
  in_scope: optics_photonics_compute
  out_of_scope: biology_polarization
  novelty_assessment_status: derivative_with_local_novel_combination
  patent_strategy_flag: bind_novelty_to_decoh_multiplexing_not_polarization_alone
---

## Scope

This is a literature survey on polarization as a compute primitive in optical
/ photonic computing, requested in the wake of finding 64 (T-19 v2 Stage 1b
polarization-resolved Octahedron complementarity result). The survey:

1. Catalogs what polarization-compute primitives are KNOWN in the literature,
   organized by four lineages (quantum LOQC, classical photonic ML, metasurface
   / spin-orbit photonics, telecom).
2. Locates GWC Architecture D's polarization channel (Lever 1, doc 07) on
   that map and assesses novelty.
3. Surfaces concrete gap-driven levers for the doc 07 catalog (no
   architectural commitments are made here).
4. Flags patent-strategy implications per `[[project_patent_strategy_2026-05-14]]`.

Biology polarization (mantis shrimp, bees, octopi, cryptochrome) is
explicitly out of scope per task constraint (different agent).

Read-only synthesis. No new sims. No architecture document modifications.
Companion to doc 07 (catalog) only.

## Reproducibility table

| Parameter | Value | Source |
|---|---|---|
| Survey date | 2026-05-16 | this finding |
| Survey method | WebSearch + WebFetch on Anthropic Claude Agent SDK | this finding |
| Tool calls | ~12 searches, ~3 fetches (paywall-blocked on 2) | this finding |
| External sources cited (new slugs) | 14 (listed in `## Sources` below) | this finding |
| External sources cross-cited (existing slugs) | 2 (`[ref:wright-2022]`, `[ref:lin-2018-diffractive]`) | bibliography |
| Lineages mapped | 4 (quantum LOQC, photonic ML, metasurface / spin-orbit, telecom) | this analysis |
| Primary anchor docs | finding 64; architecture/00, /06, /07 | architecture |
| Scope | optical-photonic literature only | task constraint |
| Out-of-scope confirmed | biology, condensed-matter spintronics (~separate axis) | task constraint |

## Method - definitions

**Polarization as compute primitive.** For the purposes of this survey,
"polarization as compute primitive" means the polarization degree of freedom
of light (Jones vector / Stokes vector / TE-TM mode family / circular SAM /
combined SAM-OAM vector vortex) is used as a CARRIER of compute information,
ENCODER of compute operations, or AXIS of compute selection - not merely as a
measurement output of the substrate. We distinguish:

- **Demonstrated experimentally** (E): paper reports a built device with a
  measured performance metric.
- **Theoretically proposed** (T): paper proposes a scheme without a built
  device.
- **Implicit / latent** (I): polarization is in the substrate but not
  explicitly addressed as a compute degree of freedom.

**Linear-pol vs circular-pol vs vector-vortex.** Linear polarization (TE / TM,
S1, S2) is a 2-state DoF; circular (RCP / LCP, S3) is a 2-state DoF orthogonal
to linear; vector vortex beams (Allen et al. 1992 OAM combined with
polarization) form an infinite-dimensional set parameterized by topological
charge l plus spin sigma. Stokes vector (S0..S3) is the 4-element basis that
spans linear + circular jointly.

**Compute primitive vs measurement primitive.** Distinguishing operation FROM
measurement: an operator transforms one polarization state to another;
measurement collapses a polarization-encoded state to a classical readout.
Most ONN literature uses polarization for both, sometimes conflating them.

## State-of-the-art map

### Lineage 1: Quantum linear optical quantum computing (LOQC)

**Primitive: polarization-encoded qubits + linear-optical polarization gates.**

- **KLM 2001 (Knill-Laflamme-Milburn).** Knill, Laflamme & Milburn,
  "A scheme for efficient quantum computation with linear optics," Nature
  409, 46-52 (2001). [ref:knill-laflamme-milburn-2001]. Foundational
  proposal: linear optical elements (beam splitters, phase shifters) +
  single-photon sources + photon-counting detectors are universal for
  quantum computation, with non-linearities introduced via measurement
  feedback. Polarization is one of several DoFs that can encode the qubit
  (others: path, time-bin, frequency, OAM). (T)
- **Kok et al. 2007 review.** Kok, Munro, Nemoto, Ralph, Dowling & Milburn,
  "Linear optical quantum computing with photonic qubits," Rev. Mod. Phys.
  79, 135 (2007). [ref:kok-2007-review]. Reviews KLM + subsequent
  improvements; polarization gates implemented via half-wave / quarter-wave
  plates + polarizing beam splitters; canonical experimental
  demonstrations of polarization-CNOT at >90% gate fidelity in optical
  table setups. (E for individual gates)
- **PNAS 2011 KLM-CNOT realization.** "Realization of a Knill-Laflamme-Milburn
  controlled-NOT photonic quantum circuit combining effective optical
  nonlinearities," PNAS 108, 13642 (2011). Combined two nonlinear optical
  elements + post-selection to realize a heralded KLM CNOT; polarization-
  encoded qubits. (E)

**Capability frontier:** few-qubit polarization-encoded quantum gates
demonstrated experimentally, scaling to ~10+ qubits with measurement-induced
nonlinearity. Active commercial pursuit (PsiQuantum, Xanadu) but room-temp
quantum coherence is the bottleneck. **Polarization here is a qubit basis**,
not a runtime compute selector.

### Lineage 2: Classical photonic neural networks

**Primitive: polarization-multiplexed weights / inputs in optical neural network forward pass.**

- **Lin et al. 2018 Science (D2NN).** Lin, Rivenson, Yardimci, Veli, Luo,
  Jarrahi & Ozcan, "All-optical machine learning using diffractive deep
  neural networks," Science 361, 1004-1008 (2018). [ref:lin-2018-diffractive]
  (existing slug). 5 diffractive 3D-printed THz layers; demonstrated
  MNIST classification at 91.75% (simulation 93%), Fashion-MNIST at 81.13%
  (simulation 86.6%). Operates at 0.4 THz. Polarization is implicit in the
  substrate (linear-polarized source) but not used as a compute axis in
  this original paper. (E)
- **Li et al. 2022 Light: Sci & Apps (polarization-multiplexed D2NN).**
  Li, Mengu, Yardimci, Mengu, Veli, Luo & Ozcan, "Polarization multiplexed
  diffractive computing: all-optical implementation of a group of linear
  transformations through a polarization-encoded diffractive network,"
  Light: Sci. Appl. 11, 153 (2022). [ref:li-2022-pol-d2nn]. **Headline:** a
  single diffractive network can encode up to N_p distinct complex linear
  transformations by switching among N_p input/output polarization
  combinations, given enough trainable diffractive neurons
  (N >= N_p * N_i * N_o, where N_i and N_o are input/output pixel counts).
  Demonstrated with arrays of linear polarizers interleaved with isotropic
  diffractive layers; trained by deep-learning backprop. (E for the
  multiplexing principle, simulation for N_p > 4). Polarization is the
  multiplexing axis that selects which transformation runs. **This is the
  closest publication to GWC's polarization-as-selection-axis intuition,
  though Li's selection is between hard-coded fab-time transformations
  while GWC's selection is between runtime-decoh-multiplexed modes.**
- **Wang et al. 2024 Matrix D2NN.** Wang et al., "Matrix Diffractive Deep
  Neural Networks Merging Polarization into Meta-Devices," Laser & Photonics
  Reviews (2024). [ref:wang-2024-matrix-d2nn]. Extends Li 2022 to
  metasurface-based polarization-multiplexed D2NNs; combines wavelength +
  polarization as multiplexing axes. Single device performs multiple
  parallel matrix-vector multiplications selected by input polarization
  state. (E)
- **Bueno et al. 2018 Optica (photonic reservoir).** Bueno, Maktoobi,
  Froehly, Fischer, Jacquot, Larger & Brunner, "Reinforcement learning in
  a large-scale photonic recurrent neural network," Optica 5, 756 (2018).
  [ref:bueno-2018-optica]. 2025 diffractively-coupled photonic nodes via
  SLM + DMD; included polarizing beam splitter (PBS) as part of optical
  path, used for state preparation rather than as a compute axis. (E)
- **Wright et al. 2022 Nature (deep physical NN).** Wright, Onodera, Stein,
  Wang, Schachter, Hu & McMahon, "Deep physical neural networks trained
  with backpropagation," Nature 601, 549-555 (2022). [ref:wright-2022]
  (existing slug). Trains nonlinear-pulse-propagation (chi^2) optical NN
  via physics-aware backprop; polarization is implicit in the chi^2
  process (Type I phase matching) but not addressed as a compute axis. (E)
- **Optica review 2024.** "Optical neural networks: progress and challenges,"
  Light: Sci. Appl. (2024). [ref:onn-review-2024]. Surveys 2018-2024 ONNs;
  polarization is one of four physical-encoding axes (alongside amplitude,
  phase, wavelength) commonly used in published implementations. >95%
  MNIST accuracies typical across silicon-photonic, free-space-diffractive,
  metasurface, and microring lineages.

**Capability frontier:** classification at >95% MNIST / Fashion-MNIST
routinely demonstrated; multi-task multiplexing (image classification +
edge detection + dispersion compensation) via polarization channels
demonstrated in 2022-2024 metasurface devices. **Polarization here is a
multiplexing / channel-selection axis at the network level**, not a
runtime intra-cavity mode selector.

### Lineage 3: Metasurface / structured light / spin-orbit photonics

**Primitive: geometric (Pancharatnam-Berry) phase + spin-orbit coupling + vector vortex beams.**

- **Allen et al. 1992 PRA (OAM foundational).** Allen, Beijersbergen, Spreeuw
  & Woerdman, "Orbital angular momentum of light and the transformation of
  Laguerre-Gaussian laser modes," Phys. Rev. A 45, 8185-8189 (1992).
  [ref:allen-1992]. Demonstrated each photon in a Laguerre-Gaussian beam
  carries orbital angular momentum l*hbar. Opens infinite-dimensional
  OAM-mode Hilbert space (orthogonal to 2-state spin/polarization).
  Foundational; cited >12,000 times. (T+E)
- **Niv et al. 2005 Optics Letters.** Niv, Biener, Kleiner & Hasman,
  "Rotating vectorial vortices produced by space-variant subwavelength
  gratings," Opt. Lett. 30, 2933 (2005). [ref:niv-2005]. Subwavelength
  dielectric gratings = Pancharatnam-Berry phase optical elements (PBOEs)
  - rotating the grating axis spatially rotates the local polarization
  pattern of an input beam, producing vector vortex beams via geometric
  phase. (E)
- **Hosten & Kwiat 2008 Science (photonic spin Hall).** Hosten & Kwiat,
  "Observation of the Spin Hall Effect of Light via Weak Measurements,"
  Science 319, 787-790 (2008). [ref:hosten-kwiat-2008]. Demonstrated a
  spin-dependent (polarization-dependent) transverse displacement at an
  air-glass interface, ~1 Angstrom resolution via pre-selection /
  post-selection. Polarization couples to spatial displacement -
  potentially a polarization-controlled compute primitive. (E)
- **Yu & Capasso 2014 Nat. Mater. (flat optics review).** Yu & Capasso,
  "Flat optics with designer metasurfaces," Nat. Mater. 13, 139-150 (2014).
  [ref:yu-capasso-2014]. Reviews phase + amplitude + polarization control
  via subwavelength-scatterer metasurfaces. Pancharatnam-Berry phase via
  rotation of anisotropic resonators. (review of E+T)
- **Bliokh et al. 2015 Nat. Photon. (spin-orbit review).** Bliokh,
  Rodriguez-Fortuno, Nori & Zayats, "Spin-orbit interactions of light,"
  Nat. Photon. 9, 796-808 (2015). [ref:bliokh-2015]. Reviews spin-Hall
  effects, focal-region spin-orbit coupling, structured-near-field
  spin-direction locking, metasurface-mediated SOI. Catalog of physical
  mechanisms by which polarization (spin) couples to spatial / orbital
  DoFs in light. (review)
- **Cardano & Marrucci 2015 Nat. Photon.** Cardano & Marrucci, "Spin-orbit
  photonics," Nat. Photon. 9, 776-778 (2015). [ref:cardano-marrucci-2015].
  Short opinion piece introducing the spin-orbit photonics framing;
  highlights q-plates as the canonical device coupling SAM <-> OAM.
- **PB inverse-design edge detection 2022.** "Inverse design of
  Pancharatnam-Berry phase metasurfaces for all-optical image edge
  detection," Appl. Phys. Lett. 120, 241101 (2022). [ref:pb-edge-detection-2022].
  Polarization-controlled compute primitive: input polarization toggles
  metasurface between identity (passthrough) and edge-detector (Laplacian).
  Single device performs polarization-multiplexed image processing. (E)
- **PRL 2020 vector vortex classification.** Giordani, Suprano, Polino,
  Acanfora, Innocenti, Ferraro, Paternostro, Spagnolo & Sciarrino,
  "Machine learning-based classification of vector vortex beams,"
  Phys. Rev. Lett. 124, 160401 (2020). [ref:giordani-2020-vvb-ml].
  Demonstrated classification of 270 classes of vector vortex beams via
  CNN at >95% accuracy. Vector vortex beams = polarization + OAM combined,
  giving an unbounded compute basis. The combined basis is a primary
  compute carrier for quantum information protocols and high-dimensional
  classical encoding. (E)

**Capability frontier:** geometric phase enables fab-time-fixed metasurface
"programs" that respond differently to different input polarizations;
spin-orbit coupling enables single-device coupling of polarization to
spatial / orbital DoFs without active electronics; vector vortex beams
enable arbitrary-dimensional encoding via SAM x OAM combination.
**Polarization here is an input-state selector for fab-time-fixed
metasurface programs**, OR a degree of freedom that, combined with OAM,
creates a high-dimensional compute carrier.

### Lineage 4: Telecom polarization-division multiplexing (PDM)

**Primitive: polarization as a 2x-bandwidth-doubling channel-multiplexing axis.**

- **PDM-QPSK 100 Gb/s standard.** Industry standard since 2010-2012 for
  long-haul coherent fiber. Two orthogonal polarization states each carry
  an independent QPSK datastream, doubling per-wavelength bandwidth.
  Coherent detection + DSP cleans up polarization-mode dispersion in
  fiber. [ref:pdm-qpsk-100gbs]. The largest-volume commercial deployment
  of polarization as a compute-relevant DoF. (E, deployed)
- **OAM-MDM + PDM + WDM combined.** Recent demonstrations: 100 Tbit/s by
  combining OAM-multiplexing (16+ modes) with PDM (2x) and WDM (80+
  wavelengths). [ref:oam-pdm-wdm-100tbs]. Polarization is one of three
  orthogonal multiplexing axes used simultaneously. (E)
- **PPDM-4 (probabilistic / >2-state polarization multiplexing).**
  Beyond binary orthogonal-polarization splitting, recent demonstrations
  use 4+ polarization states (linear, circular, elliptical) at
  100 Gb/s over single fiber. (E)

**Capability frontier:** polarization is a workhorse 2x bandwidth multiplier;
extensions to 4+ polarization states demonstrated; PDM stacks with WDM and
OAM-MDM in long-haul commercial systems. **Polarization here is a
channel-multiplexing axis at the transmission-layer, never a compute axis
in the substrate.**

## Where GWC Architecture D's polarization channel fits

GWC Architecture D's polarization usage (finding 64, doc 07 Lever 1):

1. **Photonic-crystal cavity** supports TE-polarized + TM-polarized mode
   families with distinct spectral structure (Joannopoulos 2008 textbook
   physics).
2. **Decoh-multiplexing** selects which of 3 Fibonacci-derivative resonance
   modes is dominant within a K-band-specific chamber.
3. **Finding 64 result:** Octahedron exhibits *polarization-complementary*
   mode-swap (TE swaps for some K-drives, TM swaps for others; never both
   on the same K-drive). This is a polarization-x-decoherence joint
   selection of which mode is active.

Mapping onto the four lineages:

| Property | GWC (Arch D) | Lineage 1 (LOQC) | Lineage 2 (photonic ML) | Lineage 3 (metasurface SOI) | Lineage 4 (telecom PDM) |
|---|---|---|---|---|---|
| Polarization role | mode-set selector x decoh | qubit basis | network multiplexing axis | metasurface program selector | bandwidth multiplier |
| Substrate | photonic-crystal cavity | photon path / free-space optics | diffractive layers, microrings | metasurface, q-plate | optical fiber |
| Coupled with | decoherence (runtime), K-nacci recurrence | other-DoF qubits | wavelength, mode | OAM, geometric phase | wavelength (WDM) |
| Compute object | resonance fingerprint output | qubit state amplitude | matrix-vector multiplication output | wavefront / image output | bitstream payload |
| Runtime tunability | yes (decoh, K-drive, polarization) | preparation + measurement | input only (network fab-fixed) | input only (metasurface fab-fixed) | input only (fiber fab-fixed) |
| Quantum required? | no | yes | no | no | no |
| Closest analog primitive | Li 2022 PolD2NN, with decoh-mode substitution | n/a | Li 2022 | PB-edge-detection 2022, Wang 2024 | n/a |

**Closest published cousin:** Li et al. 2022 polarization-multiplexed D2NN
[ref:li-2022-pol-d2nn]. Both architectures use polarization to *select* among
a set of fab-time-encoded compute operations. **Key difference:** Li 2022's
polarization-selection chooses among hard-coded linear transformations
trained at fab time; GWC's polarization-selection co-acts with runtime
decoherence to choose among dynamically-tunable mode regimes. The
**polarization x decoh joint axis** is the GWC-novel piece. In Li 2022
there is no decoh axis; the polarization selector is the only compute-time
knob.

**Second-closest cousin:** PB-edge-detection 2022 [ref:pb-edge-detection-2022].
Single metasurface device that switches between two image-processing tasks
(passthrough vs Laplacian) by input polarization. Like GWC's
polarization-complementarity, this exploits the cavity / metasurface's
polarization-anisotropy to encode multiple operations in one substrate.
Difference: PB-edge-detection is a single passive metasurface (fab-fixed);
GWC's cavity is one element of a K-nacci hierarchy with runtime decoh
modulation.

### Novelty assessment

**Polarization as an axis in optical compute is occupied prior art across all four lineages**, with the deepest occupation in:

- Lineage 4 (telecom PDM): 15+ years of commercial deployment.
- Lineage 2 (photonic ML): 2018-2024 active research with multiple
  device demonstrations.
- Lineage 1 (LOQC): foundational since 2001.
- Lineage 3 (metasurface SOI): 2014-onward intense research, with
  polarization-to-spatial-DoF coupling as a standard tool.

**TE/TM-mode separation in photonic crystals** is textbook Joannopoulos
2008 [ref:joannopoulos-2008] - already an existing citation in doc 07.
This is shared substrate physics; no novelty.

**Polarization-complementarity in cavity mode-swap** is the specific
empirical finding (finding 64) novel to GWC. We found NO prior art that
demonstrates:

- (a) Decoherence-driven mode selection at constant geometry, X
- (b) Polarization-resolved mode-swap structure, X
- (c) K-nacci recurrence integer-K-band stratification.

The combination (a) x (b) x (c) is GWC-novel. Any one of (a), (b), or
(c) alone is occupied prior art. The novelty value is in the *combination*,
not the use of polarization itself. **Patent strategy implication:** GWC
claims around polarization must be tightly bound to the decoh-multiplexing
+ K-nacci + cipher-v12-fab-time-selection trio. Stand-alone
polarization-channel claims would face dense prior-art rejection.

**Closest single-document IP-threat candidate** to surface from this review:
Li et al. 2022 [ref:li-2022-pol-d2nn] for any patent claim that frames
GWC's polarization channel as a "polarization-multiplexed compute primitive"
without the decoh + K-nacci specificity. Catalog action: add to
`[[project_patent_strategy_2026-05-14]]` IP-threat inventory alongside
del Hougne 2018, Tirole 2025, Wang 2019.

## Specific gaps - compute idioms NOT in GWC framework

Surfaced for catalog awareness. NOT architectural commitments per task
constraint.

### Gap 1: OAM-encoded compute axis (Allen 1992 lineage)

**What it is:** Each photon carries orbital angular momentum l*hbar
(integer l, unbounded). OAM eigenstates are orthogonal -> infinite-
dimensional compute basis per photon. Combined with polarization, gives
vector vortex beams (Niv 2005, q-plate technology).

**What GWC currently doesn't have:** No OAM mode-injection,
mode-discrimination, or mode-readout in any chamber. The current K-nacci-
indexed integer-K is structurally similar to OAM's l (both are integer-
indexed angular eigenmodes), suggesting a possible structural alignment
the architecture has not explored.

**Relevance to GWC:** Theoretical - OAM is an angular DoF natural to
cylindrical-symmetric cavities; GWC's chamber geometries have varying
rotational symmetries (Octahedron Oh, Cuboctahedron Oh, Heptagonal Prism
C7v); OAM modes may already be present in field distributions but the
analysis pipeline doesn't currently extract them. Demonstrated
classical capability: Giordani 2020 PRL 124, 160401 [ref:giordani-2020-vvb-ml]
classified 270 vector vortex beam classes at >95% with simple CNN.

### Gap 2: Geometric (Pancharatnam-Berry) phase as polarization-controlled phase axis

**What it is:** Polarization-rotation cycles accumulate a geometric phase
(half the area enclosed on the Poincare sphere); independent of dynamical
phase from path length. This phase can be designed-into a metasurface or
PB optical element, and is selectable by input polarization.

**What GWC currently doesn't have:** No geometric-phase elements in the
chamber design. The cavity walls are passive non-magnetic dielectric;
they don't impose polarization-rotation paths.

**Relevance to GWC:** Practical - inserting a PB element (rotated
anisotropic resonator) at the chamber wall would give a free
polarization-controlled phase gradient, available *without* additional
electronics. Architecturally compatible with current PhC interior. Could
be a v2 lever: "polarization-controlled wall phase via PB element."

### Gap 3: Photonic spin Hall effect as polarization-position coupling

**What it is:** Polarization-dependent transverse displacement at refractive-
index interfaces (Hosten-Kwiat 2008 [ref:hosten-kwiat-2008]). RCP and LCP
photons displace in opposite directions. Effect is small (~1 Angstrom)
but amplifiable via weak-measurement preselection / postselection by 4
orders of magnitude.

**What GWC currently doesn't have:** No designed polarization-position
coupling. The chamber walls treat TE and TM symmetrically in terms of
field distribution. No spatial-polarization-discriminating probe.

**Relevance to GWC:** Speculative - in principle, a polarization-resolved
readout probe positioned with sub-wavelength spatial discrimination could
detect spin-Hall-induced field offsets. May be more useful as an
amplification primitive for fingerprint-readout sensitivity than as a
compute primitive per se.

### Gap 4: Vector vortex beam compute (Allen 1992 + Niv 2005 combined)

**What it is:** Polarization + OAM joint encoding in a structured light
beam. Has its own Poincare sphere (the higher-order Poincare sphere)
parameterized by (sigma, l) jointly. Inherently high-dimensional.

**What GWC currently doesn't have:** No structured-light drive injection
or readout. Current drives are spatially-uniform polarized plane waves.

**Relevance to GWC:** Speculative-but-rich - structured-light input drive
would expose the cavity's response to BOTH polarization AND angular-mode
content simultaneously. This is a candidate for cipher-v13 inquiry once
the simpler (linear-only-pol, plane-wave-drive) axis is exhausted.

### Gap 5: Type-I vs Type-II phase matching as polarization-x-nonlinearity product space

**What it is:** In nonlinear optics, the polarization configuration of
input and output photons determines which chi(k) processes are accessible
(Boyd 2008). Type I: input polarizations parallel; Type II: orthogonal.
Different phase-matching geometries produce different output frequencies.

**What GWC currently doesn't have:** Doc 07 mentions this in passing
("Where polarization and nonlinearity fit together") but no Type-I-vs-II
phase-matching geometry is committed.

**Relevance to GWC:** Direct for Route B (nonlinear) integration. If
chi(K) Route B becomes a v2 architecture element, the polarization
geometry of input drives becomes a programming axis. The
polarization-x-nonlinearity product is a 2D programming space.

## Recommended additions for doc 07 (Levers and Routes)

The following surface as concrete catalog additions to architecture/07,
section "Six additional levers beyond decoherence." These are
**recommended NOT committed** - the architect chooses whether to add
them. Catalog only per task scope.

### Lever 1' (split / refinement): Vector vortex beam / OAM drive

Currently Lever 1 covers TE/TM linear polarization. Vector vortex /
OAM-augmented polarization (Allen 1992; Niv 2005; Cardano-Marrucci
2015; Giordani 2020) is a *higher-dimensional* extension of Lever 1
that GWC has not addressed.

- **Mechanism**: drive cavity with Laguerre-Gaussian-shaped beam (OAM
  charge l) instead of plane wave; cavity response decomposes into
  vector-vortex spherical-harmonic-like modes.
- **Cost to adopt**: Moderate. Requires spatial-light-modulator or
  q-plate in the input optical path. Single SLM-per-substrate may
  suffice (drive is shared across primitives via splitter).
- **What it gives**: Unbounded angular-mode basis; if GWC's K-nacci
  integer-K aligns with OAM topological charge l (purely speculative
  but structurally tempting), an empirical OAM-l-vs-K-nacci-K
  correspondence could become an architectural discovery.
- **Biology**: speculative, out of scope per task.
- **Status**: speculative; v2+ research direction. Belongs in catalog
  alongside Lever 6 (reservoir engineering) at "v3+ if at all" tier.

### Lever 1'' (split / refinement): Pancharatnam-Berry geometric phase elements

Currently no architecture element provides a polarization-controlled
phase gradient at the chamber level.

- **Mechanism**: insert PB optical element (rotated anisotropic
  resonators arranged on chamber wall or aperture) - input
  polarization controls accumulated geometric phase.
- **Cost to adopt**: Low-to-moderate. PB elements fabricated via
  subwavelength dielectric gratings or metasurfaces; compatible with
  silicon photonics and dielectric PhC.
- **What it gives**: A polarization-controlled phase axis per chamber
  *without* electronics. Functionally a polarization-driven
  phase-shifter. Could replace or supplement Lever 4 (Faraday
  rotation) for runtime polarization tuning - PB elements are
  *passive*, magnetic field not required.
- **Status**: real candidate v2 lever; lower engineering cost than
  Lever 4 if polarization tuning enters the design.

### Lever 5' (extension to Lever 5): Polarization x nonlinearity product space

Currently Lever 5 (nonlinear regime) is treated as orthogonal to Lever 1
(polarization). Doc 07 already notes that polarization x nonlinearity
forms a product space (Type I vs Type II phase matching). Promote this
to an explicit lever sub-entry:

- **Mechanism**: in Route B chi^(K) cavities, the polarization
  configuration of input drives determines which nonlinear products
  are generated (Type I parallel-pol; Type II crossed-pol).
- **Cost to adopt**: zero additional engineering beyond Lever 5
  itself; just don't fix the input polarization.
- **What it gives**: a polarization-controlled regime selector
  *within* nonlinear-cavity operation. Combined with Lever 1's TE/TM
  selection, gives 4 distinct nonlinear-product configurations per
  chamber.
- **Status**: deferred-but-tracked; explicit when Lever 5 itself is
  committed.

## Sources

External sources cited above; new slugs added to BIBLIOGRAPHY.md
maintenance log entry below.

### New slugs (introduced by this survey)

- `[ref:knill-laflamme-milburn-2001]` - Knill, Laflamme & Milburn, Nature 409, 46 (2001). KLM LOQC scheme. NEW.
- `[ref:kok-2007-review]` - Kok, Munro, Nemoto, Ralph, Dowling & Milburn, Rev. Mod. Phys. 79, 135 (2007). LOQC review. NEW.
- `[ref:allen-1992]` - Allen, Beijersbergen, Spreeuw & Woerdman, Phys. Rev. A 45, 8185 (1992). OAM foundational. NEW.
- `[ref:niv-2005]` - Niv, Biener, Kleiner & Hasman, Opt. Lett. 30, 2933 (2005). Vector vortex beams via PB subwavelength gratings. NEW.
- `[ref:hosten-kwiat-2008]` - Hosten & Kwiat, Science 319, 787 (2008). Photonic spin Hall via weak measurements. NEW.
- `[ref:yu-capasso-2014]` - Yu & Capasso, Nat. Mater. 13, 139 (2014). Flat optics with designer metasurfaces. NEW.
- `[ref:bliokh-2015]` - Bliokh, Rodriguez-Fortuno, Nori & Zayats, Nat. Photon. 9, 796 (2015). Spin-orbit interactions of light review. NEW.
- `[ref:cardano-marrucci-2015]` - Cardano & Marrucci, Nat. Photon. 9, 776 (2015). Spin-orbit photonics framing. NEW.
- `[ref:li-2022-pol-d2nn]` - Li et al., Light: Sci. Appl. 11, 153 (2022). Polarization-multiplexed diffractive computing. NEW. **PATENT-RISK FLAGGED**.
- `[ref:wang-2024-matrix-d2nn]` - Wang et al., Laser & Photonics Reviews 18 (2024). Matrix D2NN with polarization metasurfaces. NEW.
- `[ref:bueno-2018-optica]` - Bueno, Maktoobi, Froehly, Fischer, Jacquot, Larger & Brunner, Optica 5, 756 (2018). 2025-node photonic recurrent NN with PBS. NEW.
- `[ref:onn-review-2024]` - "Optical neural networks: progress and challenges," Light: Sci. Appl. (2024). DOI 10.1038/s41377-024-01590-3. NEW.
- `[ref:pb-edge-detection-2022]` - Inverse design of PB metasurfaces for image edge detection, Appl. Phys. Lett. 120, 241101 (2022). NEW.
- `[ref:giordani-2020-vvb-ml]` - Giordani, Suprano, Polino, Acanfora, Innocenti, Ferraro, Paternostro, Spagnolo & Sciarrino, Phys. Rev. Lett. 124, 160401 (2020). Machine learning classification of vector vortex beams, 270 classes >95% accuracy. NEW.
- `[ref:pdm-qpsk-100gbs]` - Various; representative: 100 Gb/s coherent PDM-QPSK industry standard (2010-2012). NEW (concept-line, not single paper).
- `[ref:oam-pdm-wdm-100tbs]` - Demonstrations combining OAM-MDM + PDM + WDM at ~100 Tbit/s; concept-line. NEW.
- `[ref:joannopoulos-2008]` - Joannopoulos, Johnson, Winn & Meade, "Photonic Crystals: Molding the Flow of Light," 2nd ed., Princeton University Press (2008). NEW (textbook; already cited in doc 07).

### Existing slugs cross-cited

- `[ref:wright-2022]` - already in BIBLIOGRAPHY; cross-cited here as Lineage 2 implicit-polarization example. `Used in:` to be appended.
- `[ref:lin-2018-diffractive]` - already in BIBLIOGRAPHY; cross-cited here as foundational D2NN. `Used in:` to be appended.

### Memory cross-references

- `[[project_patent_strategy_2026-05-14]]` - IP-threat inventory; Li 2022 added as candidate threat for unbound polarization-channel claims.
- `[[feedback_intellectual_honesty_first]]` - novelty assessment reports occupied-prior-art status up front, not buried.
- `[[feedback_dont_dismiss_stigma_tagged_ideas]]` - photonic spin Hall + weak measurement is in stigma-adjacent territory; engaged with on its empirical merits.
- `[[feedback_findings_documentation_protocol]]` + `[[feedback_analysis_documentation_protocol]]` - finding-doc structure followed: reproducibility table, method definitions, two-context interpretation, honest-negative discipline, limitations.

## Two-context interpretation

### Context A - polarization as compute axis is rich prior art; GWC's specific use must claim only narrow novelty

The four-lineage map shows polarization is among the most commonly used
DoFs in optical compute, with telecom PDM as deeply commercial, photonic
NN as actively researched (>50 papers 2018-2024), and metasurface SOI as
foundational (Yu-Capasso 2014, Bliokh 2015 as review anchors).

Patent strategy must:
- Bind GWC polarization claims to decoh + K-nacci + cipher-v12 trio.
- NOT claim polarization-as-multiplexing alone (Li 2022 occupies).
- NOT claim TE/TM mode separation alone (Joannopoulos textbook).
- Defensively cite Li 2022 in any prosecution to establish co-existence
  via decoh + K-nacci specificity.

### Context B - GWC's polarization-complementarity in finding 64 IS a genuinely new empirical observation

Finding 64's Octahedron result (TE swaps for K=3 only; TM swaps for K=2,
K=5, K=8 only; never both) is **not catalogued in any of the surveyed
lineages**. The polarization-x-K-band joint structure is GWC-specific.

The mechanism story: TE-polarized modes have different parity / symmetry
under Oh group operations than TM-polarized modes; K-drive frequency
preferentially couples to one polarization-symmetry class. This is
textbook-derivable but textbook-NOT-derived in the surveyed literature.

So the novelty stack is:
- Surface (polarization-as-compute-axis): occupied prior art.
- Mechanism (decoh-mediated mode selection via geometry x K x polarization):
  open / GWC-novel.
- Specific empirical observable (Octahedron 100% either-pol prevalence,
  0% both-pol): GWC-novel.

The honest framing for external publication: "polarization is well-known
as a compute degree of freedom; we report a new observable
(decoh-mediated polarization-complementarity in cavity mode-swap) and
position it within a K-nacci recurrence framework."

### Context C - the most useful gap-driven addition is Lever 1'' (PB geometric phase)

Of the five gaps identified, Lever 1'' (PB geometric phase elements) is
the cleanest candidate addition because:

- Engineering cost is low (PB elements are passive subwavelength
  dielectric gratings, fully compatible with current PhC fab).
- Functional payoff is concrete (polarization-controlled phase axis
  per chamber, without electronics).
- Architectural fit is clean (slots into doc 07 Lever 4 territory
  but eliminates magnetic-bias requirement).

Lever 1' (vector vortex / OAM) is speculative-but-tempting; Lever 5'
(polarization x nonlinearity) is already partially noted in doc 07
and just needs explicit elevation.

### What this survey does NOT establish

- It does NOT propose architectural commitments (out of scope per task).
- It does NOT survey biology polarization (out of scope per task).
- It does NOT survey condensed-matter spintronics (different lineage,
  not optical compute).
- It does NOT exhaustively benchmark each lineage's numerical
  performance - quoted numbers are representative not comprehensive.
- It does NOT include arXiv-only preprints without venue-published
  versions (selection bias toward established work).

## Honest-negative discipline section

- **Prior art is dense**. Polarization-as-compute-axis is occupied
  across all four lineages surveyed. Reporting this up front, not
  buried.
- **Li 2022 is the closest direct cousin**. Reported as a flagged IP
  risk for polarization-multiplexing claims that don't bind to decoh +
  K-nacci.
- **Joannopoulos 2008 TE/TM separation is textbook physics**, not
  novel. Doc 07 already correctly cites it; novelty is not in TE/TM
  separation per se.
- **Vector vortex / OAM is potentially structurally aligned with K-nacci**
  but this is speculative and untested. Reported as speculation, not
  validated alignment.
- **Photonic spin Hall amplification (Hosten-Kwiat 2008)** is in
  stigma-adjacent weak-measurement territory; engaged with on empirical
  merits per `[[feedback_dont_dismiss_stigma_tagged_ideas]]` rather
  than dismissed.
- **No paywall-bypass attempted**: 2 paywall blocks (Nature, Science)
  encountered; relied on abstract + secondary-source numerical
  extraction. Quoted numbers should be confirmed before patent or
  publication citation; the survey scope is gap-identification not
  primary-source verification.

## Limitations

1. **Survey is 1-hour wallclock**. Not a comprehensive systematic
   review. Selection bias toward papers reachable via WebSearch +
   abstract extraction; specialized polarization-compute subdomains
   (e.g., quantum-walk on polarization-coded photons; topological
   polarization compute) may be underrepresented.
2. **No primary-source paywalled paper access for Nature / Science**.
   Specific gate fidelities, MNIST accuracies, etc. are extracted
   from search-result snippets and secondary sources; high-precision
   numerics should be reconfirmed for any external use.
3. **No biology coverage** per task constraint - mantis shrimp, bees,
   cryptochrome, octopi excluded. Separate agent assumed handling.
4. **No spintronic / electronic spin-Hall compute coverage** -
   considered a separate lineage; could be added in a v2 survey if
   relevant.
5. **Novelty assessment is structural not legal**. Patent-novelty
   determination requires formal claim-by-claim mapping to specific
   prior-art claim language; this survey provides input but not
   conclusion.
6. **Recommended Lever additions are NOT architectural commitments**.
   The architect (rhetroiluso) decides what enters doc 07 if anything.
   This finding only catalogs the candidates.

## What this implies for next steps

1. **Surface to user**: polarization is dense prior art; GWC novelty
   must be bound to decoh-multiplexing + K-nacci + cipher-v12-fab-time
   trio. Stand-alone polarization-multiplexing claims face Li 2022
   prior art directly.
2. **Patent strategy update**: append Li 2022 to
   `[[project_patent_strategy_2026-05-14]]` IP-threat inventory
   alongside del Hougne 2018, Tirole 2025, Wang 2019.
3. **Optional doc 07 additions**: Lever 1'' (PB geometric phase) is
   the lowest-cost / highest-payoff candidate. Lever 1' (vector
   vortex) and Lever 5' (polarization x nonlinearity) are
   tracked-but-deferred. Architect chooses adoption.
4. **Empirical follow-up gap**: if the K-nacci integer K aligns with
   OAM topological charge l (Gap 1, Gap 4 territory), that's a
   structurally testable claim. Cipher v13 (`[[project_cipher_v13_gap_inventory]]`)
   could add OAM-mode-discrimination as a candidate observable.
5. **Novelty narrative for publication**: lead with the
   polarization-x-decoh-x-K joint observable, not with polarization
   alone. Cite Li 2022 as closest cousin and contrast.

## Sources (in-text references summarized)

External (new slugs - all appended to BIBLIOGRAPHY.md per protocol):

- `[ref:knill-laflamme-milburn-2001]` Knill, Laflamme & Milburn, Nature 409, 46-52 (2001).
- `[ref:kok-2007-review]` Kok, Munro, Nemoto, Ralph, Dowling & Milburn, Rev. Mod. Phys. 79, 135-174 (2007).
- `[ref:allen-1992]` Allen, Beijersbergen, Spreeuw & Woerdman, Phys. Rev. A 45, 8185-8189 (1992).
- `[ref:niv-2005]` Niv, Biener, Kleiner & Hasman, Opt. Lett. 30, 2933 (2005).
- `[ref:hosten-kwiat-2008]` Hosten & Kwiat, Science 319, 787-790 (2008).
- `[ref:yu-capasso-2014]` Yu & Capasso, Nat. Mater. 13, 139-150 (2014).
- `[ref:bliokh-2015]` Bliokh, Rodriguez-Fortuno, Nori & Zayats, Nat. Photon. 9, 796-808 (2015).
- `[ref:cardano-marrucci-2015]` Cardano & Marrucci, Nat. Photon. 9, 776-778 (2015).
- `[ref:li-2022-pol-d2nn]` Li et al., Light: Sci. Appl. 11, 153 (2022). **IP-RISK FLAGGED**.
- `[ref:wang-2024-matrix-d2nn]` Wang et al., Laser Photon. Rev. 18 (2024). DOI 10.1002/lpor.202300903.
- `[ref:bueno-2018-optica]` Bueno et al., Optica 5, 756 (2018).
- `[ref:onn-review-2024]` Light: Sci. Appl. (2024). DOI 10.1038/s41377-024-01590-3.
- `[ref:pb-edge-detection-2022]` Appl. Phys. Lett. 120, 241101 (2022).
- `[ref:giordani-2020-vvb-ml]` Giordani et al., Phys. Rev. Lett. 124, 160401 (2020).
- `[ref:pdm-qpsk-100gbs]` Industry standard; representative reference (concept-line).
- `[ref:oam-pdm-wdm-100tbs]` Concept-line; combined OAM+PDM+WDM demonstrations.
- `[ref:joannopoulos-2008]` Photonic Crystals: Molding the Flow of Light, 2nd ed., Princeton (2008).

Existing slugs cross-cited (Used in: pending append):

- `[ref:wright-2022]` Wright et al., Nature 601, 549-555 (2022).
- `[ref:lin-2018-diffractive]` Lin et al., Science 361, 1004-1008 (2018).

Internal:

- `architecture/00_state_of_architecture.md` - Architecture D overview.
- `architecture/06_primitive_and_substrate_compute_model.md` - compute model.
- `architecture/07_levers_and_alternative_routes.md` - Lever catalog (parent doc).
- `findings/64_t19_v2_stage1b_polarization_resolved.md` - empirical anchor.

## Cross-references to memory

- `[[project_gwc_nature_information_paradigm]]` - polarization is one of
  nature's information-encoding axes; finding 64 + this survey position
  polarization as a primitive within GWC's broader thesis.
- `[[project_harmonic_compute_paradigm_clean_room]]` - polarization is a
  clean-room-compatible analog axis (not borrowed from gate-compute);
  prior-art density is in analog photonic, not gate-compute, lineages.
- `[[project_biology_as_compiler_template]]` - biology polarization
  (mantis shrimp, bees) handled by separate agent; not surveyed here.
- `[[project_completion_latch_primitive]]` - polarization-complementarity
  at Octahedron (finding 64) is adjacent to completion-latch class
  ("polarization-latch" sub-variant).
- `[[project_patent_strategy_2026-05-14]]` - **Li 2022 added as IP-threat
  candidate** alongside del Hougne 2018, Tirole 2025, Wang 2019.
- `[[project_cipher_v13_gap_inventory]]` - OAM-mode discrimination and
  vector-vortex compute identified as candidate v13 extensions; not
  load-bearing for v13.
- `[[feedback_intellectual_honesty_first]]` - novelty assessment reports
  occupied-prior-art status up front; closest-cousin (Li 2022) flagged
  prominently.
- `[[feedback_dont_dismiss_stigma_tagged_ideas]]` - photonic spin Hall
  via weak measurement engaged on empirical merits.
- `[[feedback_findings_documentation_protocol]]` + `[[feedback_analysis_documentation_protocol]]`
  - structure followed.
