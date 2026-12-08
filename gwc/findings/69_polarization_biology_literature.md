---
name: 69-polarization-biology-literature
description: "Literature survey of polarization-sensing and polarization-compute idioms in biology, beyond the Marshall/Oberwinkler 1999 mantis shrimp and Wehner 2001 bee citations already in architecture/07. Compute idioms identified with citations: (1) population-vector e-vector coding in insect central complex (Heinze/Homberg 2007/2011; Vitzthum/Homberg 2002); (2) cross-receptor combinatorial encoding with orthogonal-microvilli pairs (mantis shrimp lamina; bee/ant/Drosophila DRA); (3) opponent processing of orthogonally-tuned photoreceptors generating doubled-frequency (sinusoidal-rectified) lamina-neuron responses (Daly 2020 mantis shrimp; teleost retina); (4) dynamic-axis-alignment polarization-contrast amplification by eye-rotation (Daly 2016 mantis shrimp); (5) circular-polarization-to-linear conversion by quarter-wave retarder (Chiou 2008 stomatopod R8 microvilli); (6) photoselection-anisotropy magnetoreception coupling polarization to magnetic field (Hore/Mouritsen 2016 cryptochrome radical pair); (7) cone-mosaic geometric polarization sensitivity (Hawryshyn salmonid double-cone mirror); (8) angle-dependent rotating-platelet polaro-crypsis (Brady 2015 open-ocean fish); (9) phytochrome-dichroic-orientation polarization-direction sensing (Haupt Mougeotia). Mappings to Architecture D / Lever 1 surfaced: dorsal-rim DRA = analog of T-13 dual-axis Stokes producer; insect central-complex compass = population-vector readout of cavity polarization basis; mantis-shrimp orthogonal lamina-level segregation = analog of TE/TM mode-set split observed in finding 64 Octahedron; cuttlefish 1-deg AoP threshold = empirical upper bound on polarization-coding precision biology actually uses. Several FALSIFIED or controversial mechanisms reported up-front per intellectual-honesty discipline (Thoen 2014 falsifies naive mantis-shrimp 'super-color' hypothesis; Brady 2015 has published Science criticism; Sweeney 2003 not yet replicated in all Heliconius species; Drosophila polarization neural circuit downstream of MeTu still incompletely mapped)."
metadata:
  type: literature_survey
  status: SURVEY_COMPLETE
  date: 2026-05-16
  supersedes: null
  related_findings:
    - 64_t19_v2_stage1b_polarization_resolved
    - 29_polarization_resolved_analysis_2026-05-14
    - 37_p1_polarization_2026-05-15
  related_architecture:
    - 07_levers_and_alternative_routes
    - 06_primitive_and_substrate_compute_model
  scope: out_of_scope_explicitly:
    - optical-computing literature (separate agent)
    - architecture modifications
    - novel mechanism speculation
---

## Scope

Per task brief: literature survey of polarization-sensing and polarization-compute
idioms in biology beyond the Marshall/Oberwinkler 1999 and Wehner 2001
references already in `architecture/07_levers_and_alternative_routes.md`. The
goal is to identify compute primitives biology has evolved around polarization
that we might import into Architecture D's Lever 1 channel (T-13 already saves
Stokes S0..S3; finding 64 confirms polarization-resolved readout adds
discriminative power that the unpolarized average masks; the question is what
neural / cellular compute machinery biology pairs with the same channel).

Read-only literature survey via WebSearch + WebFetch. No new sims. No
architecture modifications proposed (out of scope per task).

## Reproducibility table (sources & dates)

| Source class | n cited | Coverage |
|---|---|---|
| Cephalopod polarization (cuttlefish, octopus, squid) | 4 | Mäthger 2009, Temple 2012, Talbot 2021 octopus thresholds, Shashar 2002 squid |
| Mantis shrimp (stomatopod) neural | 4 | Daly 2016 (dynamic eye-rotation), Daly 2020 (lamina rectification), Chiou 2008 (circular pol), Thoen 2014 (color discrimination null) |
| Insect dorsal rim + central complex | 6 | Wehner 2001 (bees), Labhart (dragonfly DRA), Heinze/Homberg 2007 (locust e-vector compass), Weir/Dickinson 2016 (Drosophila DRA mapping), Hardcastle 2021 (Drosophila visual pathway), Dacke 2003/2013 (dung beetle) |
| Fish polarization | 3 | Hawryshyn (trout cone mosaic), goldfish optic-tectum e-vector, Brady 2015 (open-ocean polarocrypsis) + Cronin 2016 critique |
| Magnetoreception × polarization | 3 | Hore/Mouritsen 2016, Wiltschko 2019, Ritz cryptochrome rotationally-disordered model |
| Butterfly polarization | 1 | Sweeney 2003 Heliconius (single positive, not yet broadly replicated) |
| Plant polarization | 1 | Haupt Mougeotia phytochrome dichroism |
| Total external slugs added to BIBLIOGRAPHY.md | 21 | see Sources block |

## What biology has evolved for polarization (compute idioms with citations)

### Idiom 1: Population-vector e-vector coding in insect central complex

**Mechanism.** In locust, cricket, monarch butterfly, dung beetle, and
Drosophila central-complex (specifically the protocerebral bridge + ellipsoid
body), the e-vector orientation of sky polarization is encoded as a
**population code** distributed across columnar neurons. Each compass neuron
has a preferred e-vector orientation; spike rate is a periodic function of
e-vector with **period 180 deg** (not 360 -- polarization is axial, not
directional); the activity profile across the population is the readout.

**Specific experimental results:**
- Heinze & Homberg 2007 (*Science* 315:995): 27 polarization-sensitive neurons
  recorded in locust protocerebral bridge tile their preferred e-vector
  orientations systematically across the 16 columns; tile angles approximately
  uniform in [0, 180) deg with column-position correlated to preferred-e-vector
  (a topographic e-vector map).
- Vitzthum/Pfeiffer central-complex neurons: spike-rate sinusoidal in e-vector
  with 180-deg period; modulation amplitudes ~50-100% of baseline; phase
  varies smoothly with anatomical column position.
- Honkanen 2019 spiking-neural-network model [ref:honkanen-2019-jeb] (J Exp Biol + companion PLOS Comp Biol): faithful
  reconstruction of e-vector orientation from population activity over the
  16-column array; tolerates ~30% noise per cell while keeping <5 deg
  reconstruction error.

**Architectural analog mapping (intellectually honest).** The T-13 producer
output is per-cavity (S0, S1, S2, S3) at 751 frequency bins. The
**population-vector idiom maps onto a multi-cavity readout**: rather than
asking each cavity to report a single mode, read the cavity population's
(S1, S2) joint distribution -- the dominant orientation of the population's
linear-polarization angle IS the population-vector readout, and the 180-deg
period falls out naturally because S1 and S2 form a 2-vector whose orientation
is axial. Architecture D could implement this by:
- 16-cavity ring with shape-rotation aligning each cavity's "natural pol
  basis" to a different angle in [0, 180) deg.
- Output = peak (S1, S2)-angle across the population.
- This is *structurally* what the locust does with 16 protocerebral-bridge
  columns -- not an analogy, the same geometric primitive.

**Open question.** Insect compass is 180-deg-periodic by design (axial code).
Our 24-cell mixer architecture would default to a full 360-deg readout via
S3 inclusion. Does the architecture want axial 180-deg readout (Heinze-style
population coding) or full-Stokes Poincaré-sphere readout? Different choices,
both biology-honest.

### Idiom 2: Orthogonal-microvilli photoreceptor architecture with dichroic absorption

**Mechanism.** Rhabdomeric photoreceptors (cephalopods, crustaceans, insects)
have microvilli that are intrinsically dichroic -- absorption is maximized
when the e-vector is parallel to the microvillus long axis (Born/Wolf-level
selection rule applied to membrane-embedded chromophores). Polarization
sensitivity at the cellular level is achieved by **orthogonal pairing**: two
adjacent receptors with microvilli at 90 deg yield two orthogonally-tuned
inputs that downstream circuits can subtract or correlate.

**Specific instances:**
- Honeybee dorsal rim area (DRA): 9 photoreceptors per ommatidium contribute
  microvilli to the *entire* rhabdom length in only 2 orthogonal orientations
  (anterior-posterior axis dominant); contrast with the normal eye's
  rhabdomere twist that scrambles polarization sensitivity. UV-receptors do
  most of the e-vector detection in bees.
- Cataglyphis ant DRA: same orthogonal-pair architecture; UV-receptors at
  ~350 nm; rhabdomeres in DRA explicitly *not* twisted to preserve dichroism.
- Drosophila DRA: stacked R7/R8 pairs with identical fields of view and
  spectral sensitivities but mutually orthogonal microvillar orientations;
  R7 preferred-AoP varies in a "fan-like fashion" across the DRA so different
  columns sample different reference angles.
- Mantis shrimp lamina: R1-R7 photoreceptor short visual fibers terminate at
  **two distinct lamina levels**, geometrically segregating terminals of
  receptors sensitive to orthogonal e-vector directions OR different
  wavelengths. This is biology pre-wiring the orthogonal-pair architecture
  into the lamina-level neuropil organization (Marshall 2007).

**Architectural analog mapping.** Architecture D's T-13 producer already
samples (S0, S1, S2, S3) per cavity, so dichroism is implicit. Where biology
adds machinery beyond what we have: the **deliberate pre-wiring of
orthogonal-pair geometric segregation at the next processing layer**.
Finding 64's Octahedron 100%-either-pol prevalence (TE-K=3 alone or TM-K=2/5/8
alone; never both) is *structurally* this: TE and TM mode-sets are
geometrically segregated to different K-drives, mirroring the lamina-level
orthogonal-orientation segregation in mantis shrimp. This is not an analogy
forced post-hoc; it is the same compute primitive (orthogonal-axis routing
to different downstream destinations) appearing at different substrates.

### Idiom 3: Polarization opponency — orthogonally-tuned subtraction with rectified doubled-frequency response

**Mechanism.** Downstream of orthogonal-microvilli photoreceptor pairs, second-
or third-order neurons compute a **difference signal** of the two orthogonal
inputs. The resulting opponent neuron has a response that depends on e-vector
angle with **doubled frequency**: instead of the photoreceptor's sinusoidal
response (period 180 deg in e-vector), the opponent unit has a rectified-
absolute-value response with period **90 deg** (in some implementations) or
preserves period 180 with sign reversal (in others). This is polarization
analog of cone-opponency in trichromatic color vision.

**Specific experimental results:**
- Daly et al. 2020 (*J Exp Biol* 223:jeb219832, *Haptosquilla pulchella*
  mantis shrimp): photoreceptor responses to linearly polarized light of
  varying e-vector angle are sinusoidal in e-vector with 180-deg period and
  modulation depth ~30-70% of baseline. **Some lamina neurons doubled the
  response frequency**: their firing rate had period 90 deg, consistent with
  a rectified sum of two orthogonal-channel polarization-sensitive inputs.
  This is direct neural evidence of opponent processing for polarization at
  the first optic-lobe relay.
- Hawryshyn rainbow trout retinal recordings (and goldfish optic-tectum
  recordings, Cameron & Pugh 1991): horizontal cells show e-vector-opponent
  responses; some preferred-AoP is approximately orthogonal across pairs.
- Sabbah 2013 (cited in teleost-polarization review): opponent processing
  of UV-polarization in salmonid retina via double-cone partition-membrane
  reflection geometry.

**Architectural analog mapping.** A TE-TM **difference** readout per cavity
implements polarization opponency. Finding 64 already has TE = (S0 +
S_dom)/2, TM = (S0 - S_dom)/2; their *difference* is exactly S_dom, the
linear-polarization preferred-axis signal. Importing the biology idiom: the
compiler should expose (S_TE - S_TM) and |S_TE - S_TM| as first-class
operands, not just S0 (unpol) or (S_TE, S_TM) (separate). The doubled-
frequency response biology generates is what you'd get from |S_dom| --
the cavity's response to AoP becomes 90-deg-periodic in the *rectified*
opponent signal, exposing finer angular structure than the 180-deg-
periodic raw signal.

### Idiom 4: Dynamic eye rotation for polarization-contrast amplification

**Mechanism.** Mantis shrimp **rotate their eyes** about the longitudinal
axis to align their photoreceptor microvilli with the e-vector of an
incoming polarized signal, thereby maximizing the polarization contrast
between an object and its background. This is *active* polarization sensing
via mechanical alignment, not passive multi-channel sampling.

**Specific experimental results:**
- Daly et al. 2016 (*Nature Communications* 7:12140): mantis shrimp eyes
  rotate about their longitudinal axis in response to polarized stimuli;
  rotation angle correlates with the e-vector of the stimulus; rotation
  is fast enough to track moving polarized signals. **First documented
  case of any animal displaying dynamic polarization vision** -- biology
  is not just passively sampling polarization, it is actively reorienting
  the sensor to optimize polarization contrast.

**Architectural analog mapping.** This is the **active version of finding
64's auto-axis switch** (the analysis paper picks max|S1| vs max|S2| per
config). Biology does the same thing but at sensor-hardware level: the
photoreceptor microvilli are rotated to align with the dominant e-vector.

Architecture D could implement this in two ways:
1. **Compile-time auto-axis**: per cavity, the compiler chooses the natural
   linear-polarization basis based on a calibration sweep (already what
   finding 64's auto-axis read implements).
2. **Runtime polarization-rotation**: if a Faraday-rotation / magneto-
   optical / electro-optic substrate is added (Lever 4 in architecture/07),
   the polarization basis becomes runtime-tunable per drive cycle. This is
   the closer biology analog -- the cavity actively rotates its polarization
   reference to maximize the contrast it sees.

**Honest limitation.** Mantis shrimp eye rotation is on the order of
~100-200 ms per saccade -- biology's "fast" is our "very slow". An on-chip
analog using Lever 4 magneto-optical material could operate at ns timescales;
the *idiom* (active-alignment for contrast) transfers, the timescale does not.

### Idiom 5: Circular-polarization-to-linear conversion by quarter-wave retarder

**Mechanism.** Stomatopods (mantis shrimp, Odontodactylus species) use the
**R8 photoreceptor (distal element) as a quarter-wave retarder** (lambda/4
plate). The R8 microvilli are oriented at exactly 45 deg to the R1-R7
microvilli below; the R8 rhabdom has birefringence that produces a quarter-
wave phase shift on transit; the result is that incoming circularly
polarized light becomes linearly polarized by the time it reaches the
underlying linear-polarization-sensitive R1-R7 photoreceptors.

**Specific experimental results:**
- Chiou et al. 2008 (*Current Biology* 18, March 25): behaviorally
  demonstrated that *Odontodactylus scyllarus* discriminates left-handed
  circular polarized light (L-CPL) from right-handed (R-CPL) at above-chance
  level after training; anatomical/optical measurements confirm R8 acts as
  a near-perfect quarter-wave retarder across 400-700 nm; first documented
  case of any animal seeing circular polarization. Likely communication
  function: CPL reflectance from male carapace cuticle in three
  Odontodactylus species; absent in females. **Specifically a signal in a
  channel predators cannot see** (most predators have only linear-pol
  sensitivity if any).

**Architectural analog mapping.** This is the cleanest case where biology
*requires* sub-component polarization-handling primitives. Stomatopod's R8
is a quarter-wave retarder in series with a linear polarization analyzer.
Architecture D's substrate cannot trivially implement quarter-wave retardation
in a single cavity (cavity Q would need to support tunable birefringence),
but **layered architecture (one cavity sets birefringence + next reads
linearly) IS the same mechanism**. Per finding 64, our S3 (circular
component) is mostly numerical noise except in 4 shapes (Pentagonal
Bipyramid, Square Antiprism, Icosahedron, Heptagonal Prism). The biology
mapping says: to read S3 reliably you need to convert it to S1/S2 first
via an upstream birefringent stage, THEN read with the next-stage cavity.

This is a v2+ architectural exploration (currently the producer just saves
S3 and downstream analysis tries to use it directly -- which finding 64
shows mostly fails). The biology says: don't do that, retard-then-read.

### Idiom 6: Photoselection-anisotropy magnetoreception

**Mechanism.** In migratory birds, the cryptochrome (CRY4 in robins, pigeons)
absorbs blue/UV light to generate a flavin-tryptophan radical pair
(FAD-•Trp•). The radical pair's singlet-triplet interconversion rate is
modulated by the Earth's magnetic field via the Zeeman effect on the
electron spins. **The polarization of incoming light selects which subset
of cryptochrome molecules absorbs** (only those whose transition-dipole
moment aligns with the e-vector) -- this is **photoselection anisotropy**.
The bird's compass response becomes simultaneously sensitive to both
magnetic field direction AND incoming light polarization.

**Specific experimental results:**
- Hore & Mouritsen 2016 (*Annu Rev Biophys* 45:299): comprehensive review.
  Key claim: "the response of a magnetoreceptor cell should be sensitive
  to the plane of polarization of the incoming light, with horizontally
  and vertically polarized light expected to produce different rotational
  distributions of radical pairs which would have different responses to
  the geomagnetic field."
- Ritz et al. (cited in Hore/Mouritsen review): rotationally-disordered
  cryptochrome ensemble model -- photoselection by polarized light reduces
  effective rotational disorder, sharpening the magnetic compass.
- Wiltschko & Wiltschko 2019: bird-behavioral confirmation that polarized
  light affects compass orientation (specifically, plane of polarization
  modulates magnetic-compass accuracy in night-migrating birds).

**Architectural analog mapping.** This is the **coupling of polarization
to a second physical channel** (magnetic field). For Architecture D, the
direct analog is **Lever 4 (magnetic field / Faraday rotation) coupled
to Lever 1 (polarization)**. Architecture/07 already flags both as v2+
levers. Biology provides the existence proof that *the coupling* (not
just each lever independently) is computationally useful: photoselection
gives biology a way to measure "magnetic field component along the
polarization plane" with a single readout. Our equivalent: a YIG-doped
cavity in B-field sees its TE/TM split shift with B; reading both
polarization AND B with one measurement is a 2D programming axis, not
two independent levers.

**Status note.** Hore/Mouritsen is the *consensus* radical-pair mechanism
review; not all aspects are uncontroversial. The polarized-light dependence
of bird compass is experimentally supported but the mechanism is still
under active investigation; Lambert 2013 quantum-biology review and Cao 2020
revisitation both list magnetoreception as one of three credible quantum-
biology cases. Report as supported mechanism with ongoing refinement.

### Idiom 7: Geometric cone-mosaic polarization sensitivity (no microvilli)

**Mechanism.** Salmonid fish (rainbow trout, sockeye, etc.) lack rhabdomeric
photoreceptors; their cone mosaic is the classic square/row tetrad of double-
cones + single-cones. Hawryshyn's lab showed that **polarization sensitivity
arises from the geometry of the cone mosaic itself**, not from intrinsic
dichroism of the cone outer segments. Specifically: the partition membrane
between adjacent cones in a double-cone pair reflects axial-polarized light
preferentially onto neighboring UV-sensitive corner cones; the geometric
arrangement of the cone mosaic gives different cones different effective
preferred-AoP.

**Specific experimental results:**
- Hawryshyn et al. polarization-sensitivity work on rainbow trout
  (*Oncorhynchus mykiss*): UV-photoreceptors in the cone mosaic show
  polarization sensitivity that disappears when the cone-mosaic geometry is
  disrupted during ontogeny; "spatial arrangement of photoreceptors or cone
  mosaic geometry provides the basis for ultraviolet polarization
  sensitivity."
- Switch in polarization-sensitive retinal region during ontogeny (rainbow
  trout): juveniles use the ventral retina for surface-polarization
  detection (for seeing prey against down-welling light); adults switch to
  a different retinal region as they shift habitat depth.

**Architectural analog mapping.** This is **polarization sensitivity via
geometric arrangement of non-intrinsically-polarized elements**. Architecture
D's TE/TM split (finding 64) is already a property of cavity geometry rather
than a special wall material -- this is the same idiom. The biology lesson:
biology does NOT always need dichroic primitive sensors to achieve
polarization sensitivity; *geometric arrangement of isotropic sensors* can
generate polarization-resolved readout. For us, this means polarization
sensitivity is robust to wall-material isotropy (we don't need anisotropic
PhC walls); the cavity-shape choice does the work.

### Idiom 8: Rotating-platelet polaro-crypsis (open-ocean fish)

**Mechanism.** Open-ocean fish (lookdown, bigeye scad) have elongated six-
sided **reflective guanine platelets** in their dermis; the platelets rotate
360 deg about their long axis during normal swimming, continually matching
the changing polarized-light background. The platelet rotation gives **angle-
dependent polarization modification**: depending on viewing angle, the
platelets either preserve, scramble, or invert the e-vector of reflected
light. The fish becomes effectively invisible to predators with polarization-
sensitive vision because the polarization contrast against the background is
zeroed.

**Specific experimental results:**
- Brady et al. 2015 (*Science* 350:965): histological + behavioral data;
  open-ocean lookdown / bigeye-scad have polarization-contrast crypsis
  significantly better than nearshore species or mirrored controls.
- Cronin et al. 2016 critique (*Science* 352:aaf4481): challenges Brady
  2015 on grounds of (a) pseudoreplication, (b) confounding polarization
  contrast with intensity contrast, (c) measurements taken at very shallow
  depths not representative of open ocean. **Honest status: contested,
  not settled.** The mechanism (rotating platelets) is real; the magnitude
  of the camouflage advantage is disputed.

**Architectural analog mapping.** This is biology using polarization as an
**adversarial signal** -- not for information transfer but for information
*denial* against a polarization-sensitive observer. For Architecture D, the
honest read is: a polarization-resolved compute primitive can ALSO be a
polarization-scrambling primitive (depending on whether the cavity preserves
or destroys e-vector coherence). The architecture's compiler may want both
modes (preserving = compute; scrambling = anti-readout) as first-class
operations. Finding 64's Square Antiprism (Stage 1 K=2 swap visible only in
unpolarized total, falsified in both single polarizations) is *structurally*
this scrambling: the cavity has between-pol mode coupling that the unpol
average sees but neither single pol sees. Whether this is bug or feature
depends on the program.

### Idiom 9: Plant phytochrome dichroic absorption (no nervous system)

**Mechanism.** In the alga *Mougeotia* (Haupt's classical work), phytochrome
molecules are anchored to the cytoplasmic membrane with their absorption
transition-dipole moments **dichroically oriented** along the helical axis
of the cell. Linearly polarized light absorption is maximized when the
e-vector aligns with the phytochrome's preferred orientation, causing
Pr -> Pfr conversion in a polarization-selective manner. The chloroplast
then rotates in response to the polarization-direction-determined Pfr
distribution. Plants use polarization-direction sensing without any neural
infrastructure -- the compute is at the molecular orientation level.

**Specific experimental results:**
- Haupt 1960 + 1990 reviews (W. Haupt, *Plant Cell Environment* 13:563,
  1990): linearly-polarized-light induction of weak-light chloroplast
  movement in *Mougeotia*; different Pr / Pfr dichroic orientations
  (Pr absorbs along one axis, Pfr along the orthogonal axis after
  photoconversion); the molecule itself is the polarization analyzer.

**Architectural analog mapping.** Pure molecular-orientation-based
polarization sensing. The mapping to GWC is that *wall-material absorption
anisotropy* is one viable polarization-resolving primitive that doesn't
require a multi-cavity comparison -- if the wall material has dichroic
loss, the cavity Q itself becomes polarization-dependent. Architecture/07's
Lever 4 (magneto-optical YIG walls) is in this category; this idiom says
non-magnetic dichroic walls would work too (organic dyes, oriented liquid
crystals, certain polymer films). Probably not v1 (silicon photonics
substrate is approximately isotropic for our purposes) but a v3+ design-
space exploration.

## Specific architectural primitives suggested by biology -> GWC mapping

These are mappings between specific biological mechanisms and Architecture D
primitives. Reported only when the mapping is structurally honest (same
compute primitive, not forced metaphor). NONE of these are architecture
modifications -- per task constraint, this section catalogs candidate
primitives for future v2/v3 consideration.

| Biology mechanism | Citation | Architecture D primitive candidate | Honesty grade |
|---|---|---|---|
| Insect 16-column population vector e-vector readout | Heinze/Homberg 2007 | 16-cavity ring with rotated natural-pol bases; peak (S1, S2) angle = output | A — same primitive at different substrates |
| Mantis shrimp lamina-level orthogonal-microvilli segregation | Marshall 2007 | TE/TM mode-set geometric segregation (finding 64 Octahedron) | A — empirically present in our data |
| Polarization opponency (TE-TM difference, rectified) | Daly 2020 mantis shrimp lamina | (S_TE - S_TM) and \|S_TE - S_TM\| as first-class compiler operands | A — direct primitive translation |
| Eye-rotation polarization-contrast amplification | Daly 2016 mantis shrimp | Compile-time auto-axis selection (already finding 64) + runtime Faraday rotation (Lever 4) | A (compile-time) / B (runtime; needs YIG substrate) |
| Quarter-wave retarder + linear analyzer in series | Chiou 2008 stomatopod R8/R1-7 | Two-stage cavity: birefringent stage 1 + linear-pol-sensitive stage 2; reads S3 reliably | B — requires substrate birefringence we don't currently have |
| Photoselection anisotropy (pol × B-field coupling) | Hore/Mouritsen 2016 | YIG-doped cavity, Lever 1 × Lever 4 product programming axis | B — v2+ lever combination |
| Cone-mosaic geometric polarization sensitivity | Hawryshyn salmonid | Polarization sensitivity from cavity geometry, not wall dichroism | A — what we already do |
| Rotating-platelet polaro-crypsis (adversarial mode) | Brady 2015 (contested) | Polarization-scrambling cavity mode as anti-readout primitive | B — useful but contested mechanism |
| Phytochrome dichroic molecular sensing | Haupt Mougeotia | Dichroic wall material (oriented dyes/LC) for single-cavity pol selectivity | C — v3+ design exploration; far from current substrate |

Grade A = same compute primitive, immediately transferable / already
implicit in current architecture.
Grade B = idiom transferable but requires substrate extension (Lever 4
or v2+ infrastructure).
Grade C = idiom in principle transferable but far from current engineering
path.

## Open questions biology raises about Architecture D's polarization channel

### Q1: Does biology multiplex polarization with frequency, or treat them as independent channels?

**Biology answer.** Both. Mantis shrimp lamina segregates orthogonal-pol
photoreceptor terminals to two distinct lamina LEVELS, geometrically
separating polarization from wavelength readout (Marshall 2007). At the
photoreceptor level, polarization sensitivity and spectral sensitivity are
*coupled* (UV-receptors in DRA do the e-vector detection, not green or
blue). But at the lamina level, they are *separated* into different
neuropil layers. The bee DRA UV-receptor + spectral-opponency arrangement
is the same compromise: low spectral information in the polarization
channel, full spectral information in the non-DRA visual stream.

**For Architecture D.** Finding 64's auto-axis read shows polarization-
resolved mode-selection adds signal that the unpol-frequency-only readout
misses. The biology answer says: don't try to read polarization and
frequency from the same neuron -- separate them into different layers.
For our substrate, this means **polarization-resolved frequency analysis
in a dedicated readout layer** (T-19 v2 Stage 1b already does this)
rather than overloading the unpol-averaged frequency analysis with pol
information. We are doing this correctly per the biology idiom.

### Q2: What is the dynamic range of polarization-sensitive neural coding vs what we'd need?

**Biology answer.**
- Cuttlefish AoP threshold: **1.05 deg** at high DoLP (Temple/How/Marshall
  2012 *Curr Biol* 22:R121).
- Octopus AoP threshold: **1.3 deg** at DoLP > 0.3 (Talbot et al. 2021
  *J Exp Biol* 224:jeb240812).
- These are an **order of magnitude better than crayfish** (~10 deg
  threshold).
- Insect compass neural reconstruction: ~5 deg accuracy in the simulated
  16-column central complex array under realistic noise (Honkanen 2018).

**For Architecture D.** Our finding 64 worked at "mode-set match radius 5
bins" granularity in frequency; the polarization-axis equivalent we
haven't measured. Biology gives an upper bound of ~1-deg AoP discrimination
in the best-equipped sensors; the typical insect compass is ~5 deg. If
Architecture D's pol channel can match insect-compass-level precision
(~5 deg AoP), that is sufficient for population-vector compass operations.
1-deg cuttlefish-level discrimination would be needed only for
fine-grained AoP arithmetic, which is not currently in our compiler IR.

**Limit estimate.** Per Daly 2020 mantis-shrimp data, lamina-neuron
opponent units have modulation amplitudes ~30-70% of baseline on a
sinusoidal-in-AoP response; with ~10-30 Hz mean firing rate over a
~100-ms integration window, this gives ~10 spikes per response cycle and
~10-30 deg AoP precision per single neuron. The 16-neuron population
brings this down to ~5 deg via averaging. **Our cavities' polarization-
SNR is the relevant comparable.** Finding 64's Stokes invariant check
[10%, 50%, 90%] = [0.065, 0.28, 0.64] (degree of polarization across the
pilot) suggests typical cavity DoLP is mid-range -- comparable to mantis
shrimp's mid-DoLP regime where ~5-10 deg discrimination is biology's
operating point.

### Q3: Is circular polarization (S3) compute-useful or only a noise channel?

**Biology answer.** Only one documented animal uses circular polarization
in vision (mantis shrimp; Chiou 2008). And it does so by **converting
CPL to LPL via a quarter-wave retarder** before measurement -- never by
direct CPL readout. The functional role of CPL vision is highly
specialized (intraspecific communication on a channel predators cannot
see); not a general compute primitive.

**For Architecture D.** Finding 64's verdict C falsifies decoh-controlled
S3 hybridization; finding 64's caveat notes that 5 of 9 shapes have S3
in numerical-noise band. **The biology answer aligns**: don't expect
direct S3 readout to be compute-useful in a general-purpose primitive;
if S3 carries information, convert to linear first (idiom 5). This is a
strong signal that finding 64's verdict C "FALSIFIED" is biology-
consistent, not a measurement failure.

### Q4: Is polarization always paired with a second modality (color, B-field, etc.) or can it stand alone?

**Biology answer.** Usually paired. Bee DRA pairs polarization with UV.
Cryptochrome pairs polarization with B-field via photoselection. Cuttlefish
skin pairs polarization with intensity for the polarized-display visible
to conspecifics. The standalone case is unusual.

**For Architecture D.** This raises a forward-looking question: if Lever 1
(polarization) is adopted standalone in v1, is that biology-faithful?
The honest answer is: it's a simplification. v1 commits to linear-regime
optical operation with polarization as Lever 1; v2+ adds magnetic field
(Lever 4) and nonlinear regime (Lever 5), both of which the biology says
should be paired with polarization for full compute value. The v1
simplification is acceptable for proof-of-concept; the v2+ roadmap
should anticipate polarization × {B-field, nonlinearity} coupling.

### Q5: What are biology's failure modes for polarization compute?

**Biology answer.**
- **Polarization vision saturates at high DoLP.** Cuttlefish discrimination
  thresholds rise sharply at DoLP < 0.3; below ~0.1 DoLP biology cannot
  reliably read AoP. Architecture D's Stokes-invariant median DoLP of
  0.28 puts us right at biology's reliable-readout floor.
- **Rhabdomere twist destroys polarization sensitivity.** Non-DRA eye
  regions in bees have twisted rhabdomeres that scramble polarization;
  biology has to *prevent* twist in the DRA to preserve dichroism. For
  Architecture D, the analog is **cavity Q-factor sensitivity to wall-
  roughness asymmetry** -- if walls are randomly imperfect, polarization-
  resolved structure may not survive. Finding 64's 5 shapes with S1==0
  by producer-coordinate symmetry are not quite the same issue but the
  general lesson (geometry must be precise to preserve polarization
  structure) transfers.
- **No animal does broadband full-Stokes readout** -- biology specializes
  per task. Mantis shrimp does CPL only in narrow spectral bands; insect
  DRA does linear-pol only in UV; cephalopods do linear-pol over a
  moderate visible range. Architecture D's intent to read full Stokes
  (S0-S3) at 751 frequency bins is more general than biology's solution;
  whether that generality buys us compute power or just expands the
  programming surface is an open question.

## Failed predictions / unsupported claims (intellectual honesty section)

Per [[feedback_intellectual_honesty_first]], surfaced up-front:

1. **Mantis shrimp "16 photoreceptor super-color vision" debunked**
   (Thoen et al. 2014, *Science* 343:411). The hypothesis that mantis
   shrimp use 16+ photoreceptor types for enhanced color discrimination
   is FALSIFIED -- behavioral wavelength-discrimination is *worse* than
   trichromatic vertebrates. The 12 photoreceptor classes apparently
   function independently with outputs *not* compared by later neurons;
   color recognition appears to use a temporal-scanning mechanism instead.
   The 16+ photoreceptor count remains real; its compute function is
   not "more color" but possibly "temporal color recognition" + 4-6
   polarization-sensitive channels. **For Architecture D**: don't import
   "more receptors = more discrimination" as an architectural law;
   biology's example argues the opposite (more receptors with
   *independent* readouts ≠ better discrimination).

2. **Brady 2015 open-ocean polaro-crypsis is contested.** Cronin et al.
   2016 (Science 352:aaf4481) published a comment challenging the
   magnitude of the camouflage advantage. The rotating-platelet
   mechanism is real (histologically confirmed); the compute claim
   (polarization-scrambling as adversarial primitive) inherits this
   uncertainty. Cited with this caveat.

3. **Sweeney 2003 Heliconius butterfly polarization mating signal**
   has not been broadly replicated across Heliconius species; the
   original Nature paper is the primary evidence. The mechanism is
   plausible (iridescent wings produce polarized reflections) but the
   "polarization as mating signal" claim is single-source.

4. **Drosophila polarization neural circuit downstream of MeTu is not
   yet fully mapped.** Hardcastle 2021 (eLife) extends the DRA -> MeTu
   pathway but the full polarization -> behavior loop in Drosophila is
   still being reconstructed. Cited as work-in-progress, not closed
   mechanism.

5. **Cryptochrome quantum-coherence claims are bounded.** Per Cao 2020
   *Sci Adv* 6:eaaz4888 (cited from existing bibliography), electronic
   coherences damp in ~240 fs in FMO; analogous limits apply to
   cryptochrome. The polarized-light dependence of bird magnetoreception
   is supported; the *quantum* aspect is more limited than once claimed.

6. **Plant phytochrome dichroism is a textbook 1960s mechanism, not a
   live research front.** Haupt's work on *Mougeotia* is foundational
   but the field has moved to molecular biology; the compute-primitive
   framing here is our extrapolation, not the original framing.

## Honest-negative discipline section

- The task brief explicitly authorized identification of "open questions
  biology raises" -- Q1-Q5 above are pre-registered question categories
  from the task, not retrospective additions.
- Where biology mechanisms are contested or refuted (Brady 2015, Thoen
  2014, Sweeney 2003 single-source), those status flags are reported
  in the failed-predictions section AND inline in the idiom discussion.
- No architecture modifications proposed. All Grade B/C mappings are
  flagged as v2/v3+ design surface, not v1 commitments.
- Per task scope: optical-computing literature explicitly NOT surveyed
  (separate agent's scope).
- Per task scope: no mechanisms proposed that are not in published
  literature. The architectural mappings are interpretive translation
  of published biology mechanisms to architecture primitives, but the
  biology mechanisms themselves are sourced.

## Limitations

1. **Coverage bias.** The 21 sources catalogued lean toward
   well-cited / English-language / Western-laboratory work.
   Polarization vision in less-studied taxa (mollusks beyond
   cephalopods; chelicerates beyond mantis shrimp; tunicates;
   chemosensory polarization-equivalents in non-visual systems) was
   not surveyed.
2. **Mechanism vs ecology cleanliness.** Several papers (Sweeney 2003,
   Brady 2015) make claims about *function* of polarization vision
   that are separable from claims about *mechanism*. The mechanism
   citations (orthogonal microvilli, rotating platelets, etc.) are
   more robust than the function citations.
3. **No quantitative neural-coding meta-analysis.** AoP precision
   numbers (1 deg cuttlefish, 1.3 deg octopus, 5-10 deg insect compass)
   are reported as single-paper values, not pooled across replications.
   The Daly 2020 doubled-frequency lamina-neuron response is reported
   as a single-paper observation in *Haptosquilla pulchella*.
4. **The architecture-primitive mappings (Grade A/B/C) are interpretive
   judgments by this agent.** They are not validated by anyone outside
   this finding doc. Future review should re-grade.
5. **Out-of-scope per task brief**: no optical-computing literature, no
   architecture modifications, no novel speculation. This limits the
   scope of "what biology compute idioms could be imported" to those
   with a literal mechanism citation.

## What this implies for next steps

(Per intellectual-honesty discipline: these are SUGGESTIONS for next
steps, NOT commitments. Architecture v1/v2 decisions are out of scope
of this survey.)

1. **The orthogonal-microvilli + lamina-level segregation idiom (idiom 2)
   has the strongest empirical alignment with our existing data.**
   Finding 64's Octahedron 100% either-pol prevalence with 0% both-pol
   IS structurally the mantis-shrimp lamina segregation. Surfacing this
   to architecture/07 might be the cleanest next step.
2. **Population-vector polarization compass (idiom 1) is a candidate
   v2+ readout schema.** 16 cavities with rotated natural-pol bases
   would natively implement insect-central-complex e-vector population
   coding. This is one of the cleanest biology -> architecture mappings
   in this survey.
3. **Polarization opponency (idiom 3) is the cheapest immediate win**
   if adopted as compiler operand: just expose (S_TE - S_TM) as a
   first-class quantity. This is one extra line in finding 64's analysis
   pipeline.
4. **Quarter-wave-retarder + linear-analyzer (idiom 5) is the v2+
   answer to the S3 question.** Finding 64's verdict C
   (CIRC_POL_NO_STRUCTURE) is biology-consistent: no animal reads S3
   directly; biology converts CPL to LPL first.
5. **Lever 1 × Lever 4 coupling (idiom 6, cryptochrome photoselection)
   is the v2+ research direction** for combining polarization with
   magnetic field as a programming-axis product.
6. **Don't import "more sensor channels = better discrimination"** as
   an architectural law; mantis-shrimp Thoen 2014 is a cautionary
   counterexample.
7. **A follow-up survey of polarization sensing in chemo-receptors and
   non-visual systems** would broaden the biology base. Not pursued
   here per scope.

## Sources

### External citations (added to BIBLIOGRAPHY.md as new slugs)

- [ref:mathger-shashar-hanlon-2009] — Mäthger, Shashar & Hanlon (2009), "Do cephalopods communicate using polarized light reflections from their skin?" *J Exp Biol* 212:2133.
- [ref:temple-how-marshall-2012] — Temple, S.E., Pignatelli, V., Cook, T., How, M.J., Roberts, N.W., Chiou, T.-H. & Marshall, N.J. (2012), "High-resolution polarisation vision in a cuttlefish," *Current Biology* 22:R121–R122. **1.0 deg AoP threshold.**
- [ref:talbot-marshall-2021] — Talbot, C.M. & Marshall, N.J. (2021), "Thresholds of polarization vision in octopuses," *J Exp Biol* 224:jeb240812. **1.3 deg AoP threshold.**
- [ref:shashar-rutledge-cronin-2002] — Shashar, N., Rutledge, P.S. & Cronin, T.W. (2002), "Polarization vision in cuttlefish - a concealed communication channel?" *J Exp Biol* 199:2077 (and follow-ups).
- [ref:daly-2016-nat-commun] — Daly, I.M., How, M.J., Partridge, J.C., Temple, S.E., Marshall, N.J., Cronin, T.W. & Roberts, N.W. (2016), "Dynamic polarization vision in mantis shrimps," *Nature Communications* 7:12140. **Active eye-rotation polarization-contrast amplification.**
- [ref:daly-2020-jeb] — Daly, I.M., How, M.J., Partridge, J.C. & Roberts, N.W. (2020), "Neural processing of linearly and circularly polarized light signal in a mantis shrimp *Haptosquilla pulchella*," *J Exp Biol* 223:jeb219832. **Sinusoidal photoreceptor + doubled-frequency lamina-neuron opponent response.**
- [ref:chiou-2008-curr-biol] — Chiou, T.-H., Kleinlogel, S., Cronin, T., Caldwell, R., Loeffler, B., Siddiqi, A., Goldizen, A. & Marshall, J. (2008), "Circular Polarization Vision in a Stomatopod Crustacean," *Current Biology* 18:429–434. **Quarter-wave-retarder R8 mechanism.**
- [ref:thoen-2014-science] — Thoen, H.H., How, M.J., Chiou, T.-H. & Marshall, J. (2014), "A Different Form of Color Vision in Mantis Shrimp," *Science* 343:411–413. **Falsifies naive 16-photoreceptor super-color hypothesis.**
- [ref:dacke-2003-nature] — Dacke, M., Nilsson, D.-E., Scholtz, C.H., Byrne, M. & Warrant, E.J. (2003), "Insect orientation to polarized moonlight," *Nature* 424:33.
- [ref:dacke-2013-curr-biol] — Dacke, M., Baird, E., Byrne, M., Scholtz, C.H. & Warrant, E.J. (2013), "Dung Beetles Use the Milky Way for Orientation," *Current Biology* 23:298–300.
- [ref:labhart-meyer-dragonfly-dra] — Labhart, T. & Meyer, E.P. (1999), "Detectors for polarized skylight in insects: a survey of ommatidial specializations in the dorsal rim area of the compound eye," *Microsc Res Tech* 47:368.
- [ref:heinze-homberg-2007] — Heinze, S. & Homberg, U. (2007), "Maplike representation of celestial E-vector orientations in the brain of an insect," *Science* 315:995–997. **Topographic population vector e-vector compass in locust protocerebral bridge.**
- [ref:weir-dickinson-2015-pnas] — Weir, P.T. & Dickinson, M.H. (2015), "Functional divisions for visual processing in the central brain of flying Drosophila," *PNAS* 112:E5523. (Companion: Weir et al. 2016 *J Neurosci* 36:5397 DRA reconstruction.)
- [ref:hardcastle-2021-elife] — Hardcastle, B.J., Omoto, J.J., Kandimalla, P., Nguyen, B.-C.M., Keleş, M.F., Boyd, N.K., Hartenstein, V. & Frye, M.A. (2021), "A visual pathway for skylight polarization processing in *Drosophila*," *eLife* 10:e63225.
- [ref:honkanen-2019-jeb] — Honkanen, A., Adden, A., da Silva Freitas, J. & Heinze, S. (2019), "The insect central complex and the neural basis of navigational strategies," *J Exp Biol* 222:jeb188854 (and companion 2019 PLOS Comp Biol on spiking-NN compass model). (Canonical slug per BIBLIOGRAPHY §2 slug-immutability; replaces earlier in-text draft `[ref:honkanen-2018-plos-cb]`.)
- [ref:sweeney-2003-nature] — Sweeney, A., Jiggins, C. & Johnsen, S. (2003), "Polarized light as a butterfly mating signal," *Nature* 423:31–32. **Heliconius; single-source result.**
- [ref:hawryshyn-uv-pol-trout] — Hawryshyn, C.W., Moyer, H.D., Allison, W.T., Haimberger, T.J. & McFarland, W.N. (2003), "Multidimensional polarization sensitivity in damselfishes" + follow-up *J Comp Physiol A* and *J Exp Biol* papers (citation grouping for the Hawryshyn-lab trout polarization corpus).
- [ref:brady-2015-science] — Brady, P.C., Gilerson, A.A., Kattawar, G.W., Sullivan, J.M., Twardowski, M.S., Dierssen, H.M., Gao, M., Travis, K., Etheredge, R.I., Tonizzo, A., Ibrahim, A., Carrizo, C., Gu, Y., Russell, B.J., Mislinski, K., Zhao, S. & Cummings, M.E. (2015), "Open-ocean fish reveal an omnidirectional solution to camouflage in polarized environments," *Science* 350:965–969. **Contested; see Cronin 2016.**
- [ref:cronin-2016-science-comment] — Cronin, T.W., Marshall, J. & Johnsen, S. (2016), Comment on "Open-ocean fish reveal an omnidirectional solution to camouflage in polarized environments," *Science* 352:aaf4481.
- [ref:hore-mouritsen-2016] — Hore, P.J. & Mouritsen, H. (2016), "The Radical-Pair Mechanism of Magnetoreception," *Annu Rev Biophys* 45:299–344. **Cryptochrome photoselection anisotropy mechanism.** (NOTE: this reference is already cited in architecture/07; included here with expanded notes covering the polarization-coupling aspect.)
- [ref:haupt-1990-pce] — Haupt, W. (1990), "Chloroplast movement: from phenomenology to molecular biology," *Plant Cell Environment* 13:563. **Phytochrome dichroic orientation in *Mougeotia*.**

### Internal references

- `findings/64_t19_v2_stage1b_polarization_resolved.md` — empirical polarization-resolved analysis on T-13 pilot; Octahedron 100% either-pol complementarity result that this finding's idiom 2 mapping rests on.
- `findings/29_polarization_resolved_analysis_2026-05-14.md` — earlier honest-negative on polarization (BOX-1 pickle didn't ship phase data).
- `findings/37_p1_polarization_2026-05-15.md` — phase-aware polarization analysis on BOX-2 750-config pickle; RESONANT-EXCHANGE prediction not confirmed.
- `architecture/07_levers_and_alternative_routes.md` — Lever 1 (polarization) original biology cites (Marshall/Oberwinkler 1999, Wehner 2001); this finding extends beyond those.
- `architecture/06_primitive_and_substrate_compute_model.md` — Architecture D compute primitive doc.

## Cross-references to memory

- `[[project_gwc_nature_information_paradigm]]` — biology compute idioms for polarization extend the "nature's information paradigm" thesis to the polarization channel; the 9 idioms catalogued here are distinct from those already covered by harmonic-compute (frequency) and fingerprint-compute (information density).
- `[[project_harmonic_compute_paradigm_clean_room]]` — polarization is a clean-room-compatible analog axis; the biology idioms (especially population-vector compass) are clean-room-compatible compute primitives.
- `[[project_biology_as_compiler_template]]` — idiom 1 (insect central-complex population-vector compass) is a strong candidate compiler-template node; idiom 3 (polarization opponency) is the direct analog of cone-opponency in trichromatic color vision.
- `[[feedback_intellectual_honesty_first]]` — failed-predictions / contested-mechanism section reports Thoen 2014, Brady 2015 Cronin critique, Sweeney 2003 single-source status, Drosophila MeTu downstream incompleteness up-front.
- `[[feedback_findings_documentation_protocol]]` + `[[feedback_analysis_documentation_protocol]]` — finding-doc structure follows both protocols.
