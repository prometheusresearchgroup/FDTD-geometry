# 27 — Literature Review: Non-Gate-Logic Compute Paradigms

> Scope: prior art for compute paradigms whose fundamental operation is *not* gate logic (binary, qubit, or otherwise discrete-state). Companion to `12_lit_review_wave_compute_2026-05-14.md` (wave-compute predecessors generally) — that doc surveyed wave-substrate compute as a class; this doc steps back further and asks where in the broader compute-paradigm landscape GWC's *fingerprint compute* primitive sits, and which adjacent paradigms keep their non-binary character all the way through versus collapsing to binary at the readout. Run sibling to L6 (photon tunneling); coordination via BIBLIOGRAPHY.md flock writes only. Time-boxed pull, ~25 papers/lines slugged or recited.

## Trigger

User identified 2026-05-14 (per `[[project_harmonic_compute_paradigm_clean_room]]`) that GWC is **fingerprint compute** — multi-dimensional spectral-spatial signatures as the unit of state, qualitatively distinct from gate-based / binary / qubit compute. Per `[[project_paradigm_advantages_to_formalize]]` Entry 2, the fingerprint paradigm's structural feature is per-cycle information density that is upper-bounded ~100–200× CPU bit-per-cycle bandwidth at the substrate level. Question raised by parent: *What prior art exists for compute paradigms OUTSIDE gate logic?* This is the **paradigm-landscape** literature pass; outcomes feed (a) patent-claim language for the harmonic-compute clean-room positioning and (b) honest novelty assessment for the publication framing.

## Investigation

### Methodology

Per `[[feedback_intellectual_honesty_first]]`, the goal is honest mapping, not advocacy. Honest negatives are intentionally surfaced — if the engineering literature is mostly captured by gate-logic abstractions even when using novel substrates, that *strengthens* GWC's novelty surface rather than weakens the lit-review. Per `[[feedback_verify_summary_stats_against_raw]]`, every quantitative comparison flagged with confidence level. Per `[[feedback_findings_documentation_protocol]]`, every external citation gets a bibliography slug, all internal cross-references use `[[memory-slug]]` or finding-doc basenames.

### Categories surveyed

Twelve paradigm families covered; per-category single-paragraph state-of-the-art with an explicit note on whether the paradigm preserves a non-binary output unit *all the way to the compute result* or collapses to binary/discrete at some layer. Then a synthesis table.

### 1. Reservoir computing (RC)

Already surveyed in depth in `12_lit_review_wave_compute_2026-05-14.md`. Refs: Jaeger 2001 [ref:jaeger-2001-esn], Maass 2002 [ref:maass-2002-lsm], Lukoševičius-Jaeger 2009 [ref:lukosevicius-jaeger-2009], Tanaka 2019 [ref:tanaka-2019-prc], Vandoorne 2014 [ref:vandoorne-2014], del Hougne 2018 [ref:delhougne-lerosey-2018], Frazier-Anlage 2022 [ref:frazier-anlage-2022], Hughes 2019 [ref:hughes-2019], Wright 2022 [ref:wright-2022]. **Non-binary preservation:** the *substrate* is high-dimensional and continuous, but virtually all RC implementations train a **trained linear readout** (often regression onto a binary or scalar target) on top of the reservoir state. The high-dimensional reservoir state vector exists at one layer and is then projected to a scalar / discrete answer at the readout. The exception is RC-as-feature-extractor for downstream high-dimensional pipelines (e.g., physical-RC as a front-end to deep nets), but this is not standard. **GWC seam:** keeping the fingerprint as the output (not collapsing to a learned scalar) is genuinely uncommon in RC literature.

### 2. Neuromorphic / spiking neural network hardware

Mead's 1989 *Analog VLSI and Neural Systems* [ref:mead-1989-analog-vlsi] founded the field — the principle that subthreshold MOSFET operation models neuron dynamics. Modern chips: IBM TrueNorth (Merolla et al. 2014 *Science*) [ref:merolla-2014-truenorth] = 4096 neurosynaptic cores, 1M neurons, event-driven; Intel Loihi (Davies et al. 2018 *IEEE Micro*) [ref:davies-2018-loihi] = 130K neurons with on-chip learning; SpiNNaker (Furber et al. 2014 *Proc IEEE*) [ref:furber-2014-spinnaker] = ARM-cluster spiking-NN simulator; BrainScaleS (Schemmel et al. 2010, 2022 follow-on) [ref:schemmel-2010-brainscales] = analog mixed-signal accelerated neural emulation; BrainChip Akida (commercial 2021–) [ref:brainchip-akida] = event-driven edge inference. **Non-binary preservation:** spike *timing* (continuous) and spike *trains* (rate / pattern) are the substrate-level signal — qualitatively non-binary. BUT the standard programming abstraction is "neural network" which compiles down to a matrix-multiply graph at training time and a thresholded spike-firing rule at inference time. The neural-network layer is functionally gate-equivalent (any feedforward NN can be expressed as a Boolean-circuit approximation; Lin & Tegmark 2017 [ref:lin-tegmark-2017] show why deep nets are no more powerful than circuits in the strict expressive sense). **GWC seam:** neuromorphic preserves analog dynamics at the hardware layer but defaults to NN abstractions at the programming layer; what's NOT in the literature is a non-NN compute paradigm running on neuromorphic substrates. White space.

### 3. Reaction-diffusion compute (Adamatzky line)

The most paradigm-aligned literature for fingerprint compute. Adamatzky's *Computing in Nonlinear Media and Automata Collectives* (2001) [ref:adamatzky-2001-rd-compute] founded the field; *Reaction-Diffusion Computers* (Adamatzky, De Lacy Costello & Asai 2005) [ref:adamatzky-2005-rd-computers] is the canonical reference. Belousov-Zhabotinsky (BZ) reaction substrates have been used to compute Voronoi diagrams, shortest-path problems, and image processing through wave-front interactions [ref:rambidi-1999-bz]. Slime-mold (*Physarum polycephalum*) compute (Adamatzky 2010 [ref:adamatzky-2010-physarum], Nakagaki 2000 *Nature* [ref:nakagaki-2000-physarum]) shows that biological transport networks compute approximate solutions to Steiner-tree, shortest-path, and Tokyo-rail-network optimization problems through chemotactic flow — the *spatial pattern of the organism* is the answer. **Non-binary preservation:** YES — the spatial wave pattern itself is the output, not a binary readout. The *pattern* IS the answer; reading it requires image segmentation / topological analysis, not a 0/1 decision. **This is the closest published cousin to GWC fingerprint compute.** Critical caveat: the field is small, has not commercialized, and most engineering work remains in proof-of-concept demonstrations. Also: the spatial pattern in BZ / slime mold is at the millimeter–centimeter scale and the timescale is seconds–hours, very different from GWC's GHz cavity dynamics.

### 4. Cellular automata (CA)

Wolfram's *A New Kind of Science* (2002) [ref:wolfram-2002-nks] and earlier *Statistical Mechanics of Cellular Automata* (1983 *Rev Mod Phys*) [ref:wolfram-1983-rmp] established the formal framework; Conway's Game of Life (1970, popularized by Gardner) [ref:gardner-1970-life] is the iconic instance; Toffoli & Margolus *Cellular Automata Machines* (1987) [ref:toffoli-margolus-1987] built dedicated CA hardware. **Non-binary preservation:** CA cells are typically discrete (Boolean or k-state); spatiotemporal *patterns* are the higher-order structure. Universal computation is provable (Rule 110 — Cook 2004 [ref:cook-2004-rule110]) but again, the *cells* are gate-equivalent at the substrate level. The pattern-dynamics of CA are non-binary (gliders, oscillators, configurations) but the underlying state is fully discrete. CA is paradigm-distant from fingerprint compute: it is *discrete-state spatial dynamics* whereas GWC is *continuous-spectral spatial dynamics*. Not a close cousin, but worth citing for the principle that "spatial pattern = compute" is a recognized framework.

### 5. Stochastic computing

Gaines 1969 [ref:gaines-1969-stochastic] introduced the paradigm: numbers are encoded as **probabilities of pulse trains** (e.g., a wire carrying logic-1 with probability p represents the value p). Multiplication becomes AND, addition becomes a multiplexer. Alaghi & Hayes 2013 *ACM TECS* [ref:alaghi-hayes-2013] is the modern survey. Used for low-power edge inference and image processing where exactitude is unnecessary. **Non-binary preservation:** the *encoding* is continuous-valued (probability), but the *substrate* is binary pulse streams — every wire carries 0/1, just the time-average is what's read. Functionally gate-logic at the substrate level, with a non-binary interpretation overlay. NOT paradigm-aligned with fingerprint compute.

### 6. DNA / molecular computing

Adleman 1994 *Science* [ref:adleman-1994-dna] solved a 7-node Hamiltonian-path instance via DNA hybridization. Subsequent work (Winfree 1998 thesis [ref:winfree-1998-dna], Rothemund 2006 *Nature* DNA origami [ref:rothemund-2006-origami], Qian-Winfree 2011 *Science* DNA neural net [ref:qian-winfree-2011]) extended the paradigm to molecular logic gates, tile assembly, and pattern recognition. **Non-binary preservation:** the *molecular state space* is high-dimensional (combinatorial sequence space), but standard DNA computing implementations encode problem instances as combinatorial libraries of strands and read out via gel electrophoresis or PCR — the readout collapses to "did this molecule bind / replicate". Gate-equivalent at the readout. The molecular-state-space paradigm could in principle be fingerprint-compute (sequence pattern as fingerprint) but published implementations don't take that path.

### 7. Optical neural networks with diffractive layers

Lin et al. 2018 *Science* [ref:lin-2018-diffractive] introduced **D²NN** (diffractive deep neural networks) — passive 3D-printed diffractive layers perform classification on optical wavefronts at the speed of light. The *diffraction pattern* IS the network forward pass. Mengu et al. 2019 [ref:mengu-2019-d2nn] extended to multiple wavelengths. McMahon group's lineage on physical neural networks (Wright 2022 [ref:wright-2022], already in BIBLIOGRAPHY) generalizes the framework. The Englund group (Hamerly et al. 2019 [ref:hamerly-2019-photoelec], Bernstein 2023 [ref:bernstein-2023-photonic]) extended to photoelectric multiplication. **Non-binary preservation:** the wavefront IS continuous and high-dimensional; the network output is a *spatial intensity distribution* read out by a photodetector array. BUT every published D²NN application targets *classification* — the spatial pattern is post-processed (often with electronic argmax) to yield a discrete class label. Gate-equivalent at the application layer, non-binary at the substrate. **GWC seam:** D²NN preserves the wavefront as the compute primitive but defaults to classification labels at the application layer; a fingerprint-compute paradigm using D²NN-style substrates without classification collapse would be genuinely novel.

### 8. Membrane computing / P-systems

Pǎun 2000 [ref:paun-2000-p-systems] introduced membrane computing — abstract compute model inspired by biological cell-membrane compartmentalization. Objects (multisets) move between membranes by rewriting rules. **Non-binary preservation:** discrete multisets at the substrate level; computation by rewriting and membrane dissolution. Mostly theoretical / simulation; few hardware implementations. Paradigm-distant from fingerprint compute. Cited for completeness; not load-bearing.

### 9. Memristive compute

Chua 1971 [ref:chua-1971-memristor] postulated the memristor; Strukov-Snider-Stewart-Williams 2008 *Nature* [ref:strukov-2008-memristor] reported the first physical realization. Yang, Strukov & Stewart 2013 *Nat Nanotech* [ref:yang-2013-memristive] reviewed memristive devices for compute. The dominant application is **analog matrix-multiply via memristor crossbars** (in-memory compute), as in Hu et al. 2018 [ref:hu-2018-memristor-mvm] and the Mythic AnalogPIM commercial line. **Non-binary preservation:** memristor *conductance* is continuous, MAC operations preserve analog state, but the input/output of the crossbar is digitally quantized at the ADC/DAC boundaries — typically 4–8 bit precision. The compute is "digital weights in continuous slots, analog dot product, digital readout." Functionally analog-MAC, paradigm-aligned with neural-net abstractions. NOT fingerprint compute.

### 10. Quantum reservoir computing

Fujii & Nakajima 2017 *PRApplied* [ref:fujii-nakajima-2017-qrc] proposed quantum reservoir computing — use quantum many-body dynamics as the reservoir, classical readout for the trained layer. Mujal et al. 2021 *Adv. Quantum Technol.* [ref:mujal-2021-qrc-review] is the review. Several physical realizations on NMR, superconducting, and neutral-atom platforms. **Non-binary preservation:** the quantum state space is high-dimensional (exponential in qubit count), but the readout COLLAPSES to projective measurement (binary per qubit). Standard QRC implementations average over many shots to estimate observables; the underlying quantum non-binary character is lost at measurement. Same readout-collapse story as classical RC. Not closer to GWC fingerprint than classical RC is.

### 11. Wave-based logic (Caulfield, Solli, Engheta lineage on logic specifically)

Caulfield & Dolev 2010 *Nat Photon* [ref:caulfield-dolev-2010] reviewed why optical computing has historically failed: every attempt to build optical *logic gates* loses the wave's high-dimensional advantage by forcing it into a binary-decision framework. Solli & Jalali 2015 [ref:solli-jalali-2015] argued the analog-photonic future is in continuous-signal processing, not gate emulation. Engheta-line work (already in BIBLIOGRAPHY: Silva 2014, Estakhri 2019) preserves wave amplitude/phase as the compute primitive — these are the closest to GWC's stance. **Non-binary preservation:** Engheta-line YES (wavefront is the output); Caulfield-Dolev paper is the most explicit rejection of the gate-emulation framing — argues that optical gate-logic is a category error and optics' advantage is *parallel continuous-signal transformation*. Direct ideological precedent for the harmonic-compute clean-room thesis. **Should be cited prominently in patent / publication framing as prior philosophical alignment.**

### 12. Biological "fingerprint" compute substrates

This is the analogy the user explicitly raised. Three biological systems do fingerprint compute as their fundamental mechanism:

- **Olfaction.** Buck & Axel 1991 *Cell* [ref:buck-axel-1991] discovered the ~1000-receptor mammalian olfactory gene family (Nobel Prize 2004). Every odorant activates a *combinatorial subset* of receptors; the *pattern of activation across the receptor array* IS the percept. Malnic, Hudson, Buck 1999 *Cell* [ref:malnic-1999] showed each receptor responds to multiple odorants, each odorant activates multiple receptors — the pattern is the code. **No binary collapse anywhere in olfactory perception** — the brain reads the activation pattern as a high-dimensional vector for similarity matching.
- **Cochlear / auditory.** von Békésy 1960 (Nobel 1961) [ref:vonbekesy-1960] described the basilar-membrane tonotopic map — different positions resonate at different frequencies; the *spatial pattern of hair-cell activation* IS the spectral fingerprint of the input sound. Cited in modern computational neuroscience as the canonical biological spectral analyzer (Lyon 2017 *Human and Machine Hearing* [ref:lyon-2017-hearing] reviews the modern view).
- **Color vision.** Trichromatic compute: three cone types (S/M/L) each integrate incoming light through their absorption spectrum; the **3-dimensional fingerprint of (S, M, L) activation** IS the perceived color. Wandell 1995 *Foundations of Vision* [ref:wandell-1995-vision] is the standard reference.

**Has any engineering work explicitly modeled compute on these substrates?** Limited. Cochlear-inspired silicon designs (Lyon-Mead 1988 silicon cochlea [ref:lyon-mead-1988]) preserved tonotopic structure but were ultimately deployed as front-ends to standard digital pipelines. Olfactory-array sensors ("electronic noses") use the receptor-array principle (Persaud-Dodd 1982 [ref:persaud-dodd-1982]) but the readout is overwhelmingly classification (sensor-array-as-feature-extractor + classifier). No published engineering work treats the receptor / cochlear / cone fingerprint as the **terminal compute output** — it's always a feature for downstream classification / regression. **This is the cleanest white-space pocket identified in the survey.**

## Finding

### Comparison table

Each row: paradigm × (preserves non-binary output? at substrate / at readout / at application) × (closest to GWC fingerprint?) × (known compute application). Confidence level on the "preserves non-binary" judgment is `H/M/L`.

| Paradigm | Substrate non-binary? | Readout non-binary? | Application non-binary? | Distance to GWC fingerprint | Compute apps |
|---|---|---|---|---|---|
| Reservoir computing (Jaeger / Maass) | YES (H) | NO — trained linear readout (H) | NO — scalar/class target (H) | medium (substrate aligned, readout collapses) | time-series, control, classification |
| Photonic RC (Vandoorne) | YES (H) | mostly NO (M) | NO (H) | medium-close (passive wave substrate) | header recognition, Boolean ops |
| Neuromorphic (Loihi/TrueNorth) | YES timing (H) | spikes — discrete in count, continuous in timing (M) | NO — NN class output (H) | far (NN abstraction layer) | edge inference, control |
| Reaction-diffusion (Adamatzky) | YES (H) | YES — pattern is output (H) | YES — pattern interpreted (M) | **closest published cousin** | shortest path, Voronoi, image proc |
| Cellular automata | NO — discrete cells (H) | NO (H) | pattern-level (M) | far (discrete-state) | universal in principle, niche in practice |
| Stochastic computing | NO — binary streams (H) | NO (H) | NO (H) | far (Boolean substrate) | low-precision MAC, image proc |
| DNA computing | NO — discrete states (H) | NO — gel/PCR (H) | NO (H) | far | combinatorial search, niche |
| Diffractive optical NN (D²NN) | YES wavefront (H) | YES intensity map (H) | NO — argmax to class (H) | **close (substrate + readout aligned)** | classification |
| P-systems | NO — discrete multisets (H) | NO (H) | NO (H) | far | theoretical |
| Memristive crossbar | YES conductance (M) | NO — ADC quantization (H) | NO — NN output (H) | far | analog-MAC, in-memory |
| Quantum RC | YES quantum state (H) | NO — projective measurement (H) | NO — averaged scalar (H) | medium (substrate aligned, readout collapses) | quantum-task time series |
| Wave-logic (Caulfield critique) | YES wave (H) | varies | varies | **closest philosophical alignment** | (rejection of gate emulation) |
| Engheta metamaterial compute | YES wavefront (H) | YES transformed wave (H) | sometimes (M) | **closest engineering paradigm cousin** | math operators on wavefronts |
| Biology — olfaction | YES (H) | YES — receptor pattern (H) | YES — pattern is percept (H) | **closest biological substrate** | natural perception |
| Biology — cochlea | YES (H) | YES — tonotopic map (H) | partial — used by downstream cortex (M) | close | natural hearing |
| Biology — color vision | YES — 3D fingerprint (H) | YES (H) | YES — color is fingerprint (H) | close (low-dim version of GWC) | natural vision |
| Engineering imitation of biological fingerprint | YES (H) | YES at sensor (H) | NO — almost always classification (H) | **WHITE SPACE** | electronic nose, silicon cochlea (used as front-ends only) |

### Synthesis answers (parent's questions)

**Q1: Which paradigms preserve a non-binary / non-discrete output unit ALL THE WAY to the compute result?**
- Reaction-diffusion (Adamatzky line) — pattern IS output
- Engheta metamaterial compute — wavefront-out
- D²NN at substrate+readout layer (but not application layer)
- Biological substrates (olfaction / cochlea / color vision)
- Wave-logic philosophical line (Caulfield-Dolev) explicitly argues this is what optics SHOULD do

**Almost all engineering paradigms** that use non-binary substrates (RC, neuromorphic, memristive, D²NN, QRC) collapse to binary or scalar at the readout / application layer. This collapse is the primary form of unconscious gate-logic import. The harmonic-compute clean-room principle [[project_harmonic_compute_paradigm_clean_room]] is functionally a discipline against this collapse.

**Q2: Where does GWC's fingerprint paradigm fit?**
- **Closest published engineering cousin:** reaction-diffusion compute (Adamatzky) — same pattern-IS-output principle, very different substrate (chemistry vs EM cavity), very different timescale (seconds vs nanoseconds).
- **Closest paradigm philosophy:** Caulfield-Dolev 2010 wave-logic critique — explicit rejection of gate-emulation framing; should be cited as prior alignment.
- **Closest engineering substrate:** Engheta-line metamaterial compute (already extensively in BIBLIOGRAPHY) — wavefront-out compute primitives; differentiator remains drive-parameter ISA on fixed geometry.
- **Closest biological cousin:** olfactory combinatorial coding (Buck-Axel) — N-dimensional receptor activation pattern as percept. Direct paradigm twin.

**Q3: Engineering vs biology divide.**
- Biology has been doing fingerprint compute for billions of years across multiple sensory systems. The principle is *settled* in computational neuroscience — pattern-as-percept is the established model.
- Engineering imitations (electronic nose, silicon cochlea) have *preserved the front-end* but defaulted to classifiers at the back-end. The fingerprint is reduced to a feature vector for downstream classification.
- **No published engineering work treats the high-dimensional fingerprint as the terminal compute output** at substrate scale. This is a genuine white-space gap.
- **Implication:** GWC's positioning as fingerprint compute at the substrate level has direct biological precedent for the principle but no direct engineering precedent for the *complete pipeline*. The novelty surface is the engineering pipeline, not the principle.

**Q4: Closest published competitor to "high-dimensional fingerprint as compute primitive at substrate level"?**
- **Closest in spirit:** Adamatzky reaction-diffusion compute (1990s–) and Caulfield-Dolev 2010 critique. Both reject the gate-emulation default. Both are <1% of the total compute-paradigm publication volume.
- **Closest in engineering substrate:** Engheta metamaterial line (2014–) and the magnonic-RC line [ref:papp-2024-magnonic] (2024–) which uses multi-CPW spectral-fingerprint readout on YIG. Magnonic RC is the single closest published instance of "multi-point spectral fingerprint as readout" — but they still train a linear classifier on top.
- **Honest call:** *no published work* combines (i) wave substrate, (ii) GHz operation, (iii) multi-cavity hierarchy, (iv) drive-parameter ISA, (v) fingerprint preserved as terminal output, (vi) explicit rejection of gate-equivalent framing. GWC owns this combination.

### Evidence-quality scorecard

| Claim | Evidence | Confidence |
|---|---|---|
| Adamatzky line preserves pattern as output | Direct: 25-year publication record, established field, BZ-substrate Voronoi/shortest-path demonstrations | HIGH |
| RC standard practice trains linear readout | Direct: every founding RC paper (Jaeger, Maass, Vandoorne) uses trained readout; Lukoševičius-Jaeger 2009 review confirms | HIGH |
| Neuromorphic chips ultimately implement NN abstractions | Direct: Loihi, TrueNorth, Akida documentation; Lin-Tegmark argument on NN expressivity | HIGH |
| D²NN collapses to argmax at application layer | Direct: every D²NN paper to date is a classification benchmark | HIGH |
| Caulfield-Dolev 2010 explicitly rejects gate-emulation | Direct: title and abstract are about why optical gate-logic has failed for decades | HIGH |
| Olfaction is fingerprint compute | Direct: established neuroscience consensus (Buck-Axel Nobel 2004); Malnic 1999 receptor-coding paper | HIGH |
| Engineering electronic-nose work uses sensor-array as front-end only, not as terminal compute | Inferential: extensive review literature on e-nose architecture (Persaud-Dodd founding paper + downstream review literature) consistently describes the architecture as feature-extraction + classifier | MED — could be wrong if niche unpublished work has tried; not exhaustively searched |
| Magnonic RC trains linear readout | Direct from `[ref:papp-2024-magnonic]` line | HIGH |
| GWC's exact combination is unprecedented | Inferential: no single paper found combining all 6 features in §Q4; absence of evidence vs evidence of absence | MED — qualitative but consistent across surveyed paradigms |

### Honest negatives

1. **Reaction-diffusion compute has not delivered general-purpose compute platforms.** 25 years of publications, beautiful demonstrations, no commercialization at scale. If GWC's strongest published cousin is in this state, that is a relevant prior. Counter-argument: GWC operates at GHz (vs RD's seconds–hours), has industry-mature substrates (microwave engineering vs wet chemistry), and has a derivable operator dictionary (cipher) vs RD's case-by-case substrate engineering. The reasons RD didn't scale do not obviously transfer. But the comparison should be acknowledged in patent / publication framing — *we are betting on the fingerprint paradigm despite the fact that the closest published cousin has not commercialized*.

2. **The "non-binary all the way through" property is not by itself a compute advantage.** It is a *paradigm choice*. The advantage has to come from somewhere else: high information density (per `[[project_paradigm_advantages_to_formalize]]` Entry 2), task-fit with similarity / pattern operations, energy structure (per `12_lit_review_wave_compute_2026-05-14.md` and Vandoorne 2014). The clean-room principle is a discipline against unconscious binary import; it is not itself the value proposition. Patent / publication framing must keep these straight.

3. **"Fingerprint compute" is a positioning frame, not an established compute-theory term.** The literature uses adjacent terms: "high-dimensional readout" (RC), "spatial pattern compute" (RD), "wavefront-out" (Engheta), "tonotopic / population code" (neuroscience). GWC's *fingerprint* coinage is a useful clean-room term but reviewers will translate it into one of these existing terms. Patent claims should use the GWC-canonical term plus map it to recognized terms where possible to avoid examiner objections.

4. **Caulfield-Dolev 2010 critique cuts both ways.** They argue optical gate emulation has failed. They do NOT argue fingerprint compute will succeed — they argue parallel continuous-signal transforms might be the right framing. We can cite them for ideological alignment but cannot cite them as endorsement of any specific architecture.

## Impact on approach

1. **Patent claim language — concrete additions:**
   - Claim explicit non-binary preservation across substrate AND readout AND application layers — this combination is *empirically unprecedented* in the surveyed literature and sits outside the standard RC / neuromorphic / D²NN claim space.
   - Claim drive-parameter ISA on fixed geometry preserves the fingerprint paradigm without resorting to learned readouts. (Reservoir computing prior art trains readouts; we don't.)
   - Claim biological-substrate parallels (olfaction / cochlea / color vision) as paradigm precedent, NOT as biophysical claim. Per `[[feedback_intellectual_honesty_first]]`, do not assert GWC IS biology; assert paradigm shares the structural feature of "pattern as terminal output."
   - Cite Caulfield-Dolev 2010 as prior philosophical alignment to disarm "optical compute has been tried and failed" examiner objections.

2. **Publication framing — concrete additions:**
   - Open with the paradigm map (this doc's table) — establish that fingerprint compute is a real compute-paradigm class, not a niche claim.
   - Position GWC as the engineering instantiation of a biologically-precedented paradigm class, with reaction-diffusion compute and Engheta metamaterial compute as the closest published cousins.
   - Acknowledge the Adamatzky-line non-commercialization honestly, and explain why GWC's substrate/timescale/operator-dictionary combination breaks the failure modes that grounded RD.
   - Use the Caulfield-Dolev critique to position GWC NOT as "another wave-logic attempt" but as a deliberate design AGAINST wave-logic gate emulation.

3. **Notation / paradigm-memory updates:**
   - Add a `paradigm_lineage` or `closest_published_cousin` field to the v4+ notation framework (per `[[project_harmonic_compute_paradigm_clean_room]]` discipline) to keep the prior-art map visible at the artifact level.
   - Add the comparison table (above) to `[[project_harmonic_compute_paradigm_clean_room]]` as Section §6 "Paradigm landscape" or equivalent.
   - Promote `fingerprint_compute_terminal_output` as an explicit named property in the paradigm memory (not currently named there).

4. **What this DOESN'T change:**
   - Cluster-layer validation gate (per `[[project_gwc_state_of_project_2026-05-14]]`) is unchanged — paradigm-landscape positioning is publication / patent work, not architectural validation.
   - Cipher accuracy claims unchanged.
   - Energy / passive-substrate claims unchanged (those are settled per `12_lit_review_wave_compute_2026-05-14.md`).

## Active pursuit

- A8: **add Section §6 "Paradigm landscape"** to `[[project_harmonic_compute_paradigm_clean_room]]` with the comparison table from this doc.
- A9: **patent-claim language draft** — convert this doc's §Impact items 1.1–1.4 into specific claim language in `[[project_patent_strategy_2026-05-14]]`.
- A10: **Adamatzky-line failure-mode analysis** — separate one-page analysis of why reaction-diffusion compute did not commercialize (substrate, timescale, operator-dictionary, readout). Use to inoculate publication framing against the obvious "RD failed, you will too" reviewer objection.
- A11: **electronic-nose / silicon-cochlea deeper search** — the surveyed engineering imitations of biological fingerprint compute might have niche / unpublished work that does NOT collapse to classification. Confidence on the white-space claim is MED, not HIGH; deeper search would upgrade or downgrade.
- A12: **terminology decision** — pick whether GWC publishes as "fingerprint compute" (clean-room term) or maps to one of the recognized terms ("spatial pattern compute," "wavefront-out compute," "high-dimensional readout"). Defer to publication-time editorial choice; flag the trade-off.

## Documentation links

- `[[project_harmonic_compute_paradigm_clean_room]]` — the design principle this doc supports
- `[[project_gwc_state_of_project_2026-05-14]]` — the current honest project state
- `[[project_paradigm_advantages_to_formalize]]` — Entry 2 fingerprint information density
- `[[project_patent_strategy_2026-05-14]]` — the IP framing this doc feeds
- `12_lit_review_wave_compute_2026-05-14.md` — wave-compute lit pass (this doc's parent)
- `13_lit_review_cavity_coupling_2026-05-14.md` — coupled-cavity physics
- `16_lit_review_math_adjacent_2026-05-14.md` — math foundations including filter-theory and quantum-biology lineage
- `19_lit_review_directional_channel_memory_2026-05-14.md` and `20_lit_review_completion_latch_2026-05-14.md` — sibling primitive-class lit passes
- `[[feedback_findings_documentation_protocol]]` — bibliography discipline
- `[[feedback_intellectual_honesty_first]]` — honest-negatives discipline
- `[[feedback_verify_summary_stats_against_raw]]` — quantitative-claim discipline

## Sources

Internal:
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/12_lit_review_wave_compute_2026-05-14.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/16_lit_review_math_adjacent_2026-05-14.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/BIBLIOGRAPHY.md`
- `/root/.claude/projects/-root/memory/project_harmonic_compute_paradigm_clean_room.md`
- `/root/.claude/projects/-root/memory/project_gwc_state_of_project_2026-05-14.md`
- `/root/.claude/projects/-root/memory/project_paradigm_advantages_to_formalize.md`

External (to add to BIBLIOGRAPHY.md): see below. Reused-from-existing-BIBLIOGRAPHY (no add): `[ref:jaeger-2001-esn]`, `[ref:maass-2002-lsm]`, `[ref:lukosevicius-jaeger-2009]`, `[ref:tanaka-2019-prc]`, `[ref:vandoorne-2014]`, `[ref:delhougne-lerosey-2018]`, `[ref:frazier-anlage-2022]`, `[ref:hughes-2019]`, `[ref:wright-2022]`, `[ref:silva-engheta-2014]`, `[ref:estakhri-engheta-2019]`, `[ref:zangeneh-2020-nrm]`, `[ref:tirole-2025-natcomms]`, `[ref:hopfield-1982]`, `[ref:diehl-2008]`, `[ref:verstraete-wolf-cirac-2009]`, `[ref:papp-2024-magnonic]`, `[ref:chipless-rfid-review-2019]`.

## To add to BIBLIOGRAPHY.md

(See bibliography append batch — 22 new external slugs covering neuromorphic, reaction-diffusion, cellular automata, stochastic computing, DNA computing, diffractive optical NN, membrane computing, memristive, quantum RC, wave-logic critique, biological fingerprint substrates, and the Lin-Tegmark NN-expressivity reference.)

---

**Summary for caller (sub-600 words):**

**(a) Closest 2–3 paradigms to GWC fingerprint compute.**

1. **Reaction-diffusion compute (Adamatzky line, 2001–)** — the closest published cousin in *paradigm shape*. Pattern-as-output, not gate-equivalent, explicitly outside binary framing. Different substrate (chemistry, slime mold) and timescale (seconds–hours vs GWC's nanoseconds). Honest caveat: 25 years, no commercial scale.
2. **Engheta-line metamaterial compute (Silva 2014, Estakhri 2019, Tirole 2025)** — closest *engineering* cousin. Wavefront-out, geometry-encodes-operator. GWC differentiators remain drive-parameter ISA and archetype dictionary, both already established novelty seams from `12_lit_review_wave_compute_2026-05-14.md`.
3. **Caulfield-Dolev 2010 wave-logic critique** — closest *philosophical* alignment. Explicitly rejects optical gate-emulation as a category error; argues continuous-signal transforms are the right framing. Direct prior alignment for the harmonic-compute clean-room thesis.

**(b) Genuine white-space areas (no clean prior-art match).**

- *Fingerprint preserved as terminal compute output through a complete engineering pipeline.* RC, neuromorphic, D²NN, memristive, QRC all collapse to scalar/discrete at readout or application. GWC's commitment to keep the fingerprint terminal is structurally unprecedented in engineering literature.
- *Drive-parameter ISA on fixed geometry combined with multi-point spectral-spatial fingerprint output* — no single published paper combines (wave substrate + GHz + multi-cavity hierarchy + drive ISA + fingerprint terminal + non-NN abstraction).
- *Engineering imitation of biological fingerprint substrates that does NOT collapse to classification* — electronic noses and silicon cochleas exist but treat the fingerprint as a feature vector for classifiers. White space at MED confidence (deeper search needed).

**(c) The biology-vs-engineering divide on this paradigm.**

Biology has done fingerprint compute for billions of years — olfaction (Buck-Axel 1991, Nobel 2004), cochlear tonotopy (von Békésy 1960, Nobel 1961), trichromatic color vision. Pattern-as-percept is settled neuroscience. *Engineering* has imitated the front-ends (silicon cochlea, e-nose) but always added a classifier at the back. *No published engineering work* treats the high-dimensional fingerprint as the terminal output. This asymmetry is the cleanest white-space pocket identified — biological precedent for the *principle*, no engineering precedent for the *complete pipeline*.

**(d) Implications for patent claim language and publication framing.**

- **Patent.** Claim explicit non-binary preservation across substrate + readout + application as a combined property; this combination is empirically unprecedented in the surveyed literature. Cite Caulfield-Dolev as prior philosophical alignment to inoculate against "optical compute has been tried and failed" examiner objections.
- **Publication.** Open with the paradigm map (table in §Finding) — establish fingerprint compute as a paradigm class. Position GWC as the engineering instantiation of a biologically-precedented but engineering-unfilled niche. Honestly acknowledge Adamatzky-line non-commercialization and explain why GWC's substrate/timescale/operator-dictionary breaks those failure modes (substrate is mature microwave engineering, timescale is GHz, dictionary is derivable).
- **Terminology decision deferred:** "fingerprint compute" is the clean-room term; reviewers will translate to one of "spatial pattern compute" / "wavefront-out compute" / "high-dimensional readout." Map both at publication time.
- **Honest negative carried forward:** non-binary preservation is a paradigm choice, not a value proposition by itself. Patent / publication must keep paradigm framing separate from energy-density / information-density / task-fit advantages.

22 new external slugs queued for BIBLIOGRAPHY.md.
