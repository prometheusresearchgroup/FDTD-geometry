# 31 — Adamatzky-Line Failure-Mode Analysis: Why Reaction-Diffusion Compute Did Not Commercialize, and How GWC's Substrate Breaks Each Failure Mode

**Date:** 2026-05-14
**Sister to:** `27_non_gate_logic_compute_paradigms_2026-05-14.md` (which identified the Adamatzky line as the closest published cousin to GWC fingerprint compute and flagged the 25-year non-commercialization as an honest negative that must be addressed). This doc is the depth pass on the substrate-failure-mode taxonomy promised as A10 in `[[project_session_checklist_2026-05-14]]`.
**Time cap:** 90 min.
**Deliverable purpose:** patent counsel + reviewer-response use; sober, citation-rich, no marketing tone. Per `[[feedback_intellectual_honesty_first]]`, GWC has not deployed a compute application either; the argument is about *substrate viability*, not deployed evidence. Per `[[project_harmonic_compute_paradigm_clean_room]]` the words "threshold / criterion / cutoff" replace "gate" anywhere it isn't being used to refer to literal Adamatzky-line gate-emulation prior art.

---

## Trigger

The L7 lit pass (`27_non_gate_logic_compute_paradigms_2026-05-14.md`) identified Adamatzky's reaction-diffusion / unconventional-computing line as the closest published paradigm cousin to GWC fingerprint compute — both reject the gate-emulation framing, both keep a continuous spatial pattern as the terminal compute output, both stand apart from the RC / neuromorphic / D²NN orthodoxy that collapses to scalar at the readout. The L7 doc named the failure modes (chemistry/slime mold substrate, seconds-to-hours timescale, no operator-controllable knobs) but did not deeply analyze WHY each failed and exactly HOW GWC's substrate breaks them. That is the inoculation language the patent and publication framing both need.

The reviewer reflex this writeup must address: *"Non-gate compute has been tried by Adamatzky for 25 years and didn't commercialize. Why should GWC be different?"* The honest response is not "we're smarter" — it is "we're working on a categorically different substrate whose specific failure modes are different." This doc enumerates Adamatzky's substrate-failure modes and gives the substrate-by-substrate response.

---

## Investigation

### Methodology

Per `[[feedback_intellectual_honesty_first]]`, the goal is honest enumeration, not advocacy. Where the literature does not give an explicit cause-of-end for a research line, that is flagged as inferential / MED confidence. Per `[[feedback_findings_documentation_protocol]]`, every external source slugged. Per `[[feedback_verify_summary_stats_against_raw]]`, quantitative claims about timescales / scales are verified against primary sources where the comparison is load-bearing for the failure-mode call. The key substrate-paradigm choices in the Adamatzky line are surveyed first, then the failure-mode taxonomy is built across the line, then GWC's substrate response is given for each.

### Part 1 — What the Adamatzky line actually attempted

Adamatzky's research line spans roughly 1995–present (he founded the *International Journal of Unconventional Computing* in 2005 and the Unconventional Computing Lab at UWE Bristol). The substrate-paradigm choices fall into five major families.

#### 1.1 Belousov-Zhabotinsky (BZ) reaction-diffusion compute

Substrate: thin layer of acidic bromate-malonate-ferroin solution exhibiting oxidation-reduction wave fronts (chemical wave packets propagating at ~mm/min). Compute primitive: wave-front collisions, annihilation, refraction at boundaries. Demonstrations: Voronoi diagrams (the wave fronts emanating from initial points; intersection lines define cell boundaries) `[ref:adamatzky-2005-rd-computers]`; shortest-path approximation (wavefronts from start and end meet at the Steiner point); image processing on chemically-loaded substrates (Rambidi 1998 *Supramolecular Science* `[ref:rambidi-1999-bz]`); logical operators built from collision geometry (Adamatzky 2004 *Phys. Lett. A* `[ref:adamatzky-2004-bz-collision-gates]`). Light-sensitive variant uses ruthenium-bipyridyl-catalyzed BZ where local illumination inhibits oxidation, providing an *external programmable input channel* (Kuhnert-Agladze-Krinsky 1989 *Nature* `[ref:kuhnert-1989-light-bz]`; Steinbock-Kettunen-Showalter 1995 *J. Phys. Chem.* `[ref:steinbock-1995-light-bz]`). What was demonstrated: pretty proofs of concept for image-processing primitives, geometric-construction primitives (Voronoi / shortest-path), and small Boolean-collision-gate networks. What was NOT demonstrated: programmable general-purpose compute, scaling beyond a few tens of distinct wave-front sources, deployment outside lab benchtop.

Failure mode (preview, full taxonomy in §2): the BZ wave-front timescale is **mm/min**, i.e. 60 s for a 1 cm wave-front to traverse a Voronoi-cell-sized region. A 1000-element Voronoi diagram takes ~hours to settle and is destroyed by stirring / temperature drift / reagent depletion within a few wave periods. The substrate is single-shot and consumes itself.

#### 1.2 *Physarum polycephalum* slime-mold compute

Substrate: protoplasmic plasmodial slime mold cultivated on agar with food sources at problem-encoding positions. Compute primitive: chemotactic protoplasmic flow self-organizes into approximately-optimal tube networks connecting food sources, after which weakly-used tubes regress and the survivor network is read as the answer. Demonstrations: shortest-path between food sources in a maze (Nakagaki-Yamada-Tóth 2000 *Nature* `[ref:nakagaki-2000-physarum]`); approximate Steiner-tree on multi-source layouts (Tero-Takagi-Saigusa-Ito-Bebber-Fricker-Yumiki-Kobayashi-Nakagaki 2010 *Science* — Tokyo-rail-network reproduction `[ref:tero-2010-tokyo-rail]`); analog spatial reasoning of plane geometric problems (Adamatzky 2010 monograph `[ref:adamatzky-2010-physarum]`); approximating Voronoi diagrams (Shirakawa-Adamatzky 2010 `[ref:shirakawa-adamatzky-2010-physarum-voronoi]`). What was demonstrated: that biological transport networks compute approximate solutions to a few well-known hard problems (Steiner tree, shortest path, Voronoi, transport network design) with quality comparable to heuristic algorithms but with no electronics. What was NOT demonstrated: general programmability, sub-millisecond timescales, deterministic reproducibility, scaling beyond ~tens of nodes.

Failure mode (preview): timescale **hours** (organism reorganization is biological-growth-paced, ~3–10 hours per problem), substrate variability (no two slime molds compute identically), and no programming abstraction beyond food-source layout.

#### 1.3 Light-sensitive BZ (programmable variant)

Substrate: Ru-catalyzed BZ where a projected light pattern modulates local excitability, providing the operator-controllable knob that pure BZ lacks. Demonstrations: image-processing primitives via projected masks (Kuhnert 1986/1989 `[ref:kuhnert-1989-light-bz]`); programmable wave-source placement; spatially-structured logic-gate-collision networks. What was demonstrated: an operator-controllable BZ substrate, addressing one of the core complaints about pure BZ (no input-channel except initial concentration). What was NOT demonstrated: scaling, persistent state across compute cycles, decoupling from substrate physics (every projected pattern still has to settle on chemical-diffusion timescales).

Failure mode (preview): operator now has a knob (light) but the substrate timescale didn't change; readout still requires high-resolution camera + image segmentation + post-processing; refresh rate is still seconds-to-minutes.

#### 1.4 Plant electrical signalling and "plant-based computing"

Substrate: living plants (Mimosa, lettuce seedlings, electrically-instrumented houseplants) where action-potential-like electrical signals propagate through phloem in response to mechanical / chemical / light stimuli. Compute primitive proposed: stimulus → electrical-response patterns interpreted as logical operations or as input to fuzzy classifier. Demonstrations: Adamatzky-Chiolerio-Szaciłowski group's series on lettuce-seedling logic gates `[ref:adamatzky-2014-plant-arrays]`, `[ref:adamatzky-2018-cabbage-logic]`; Volkov-line plant-electrophysiology compute concept `[ref:volkov-2017-plant-electrophysiology]`. What was demonstrated: that plants do exhibit nontrivial electrical responses to stimuli that can be mapped onto Boolean truth-table fragments. What was NOT demonstrated: any compute task a microcontroller couldn't do faster, more reliably, and at room-temperature semiconductor cost.

Failure mode (preview): substrate variability extreme (each plant's responses are unique, age-dependent, season-dependent), timescale slow (seconds-to-minutes), the framing is closer to *biosensor* than *computer*, and the engineering value proposition was never clear.

#### 1.5 Liquid-marble / ionic-liquid / fungal-mycelium and other recent substrates

Adamatzky's UWE lab in the 2015–2024 period explored a long tail of additional substrates: liquid marbles (rolled-up powder-coated water droplets) `[ref:adamatzky-2014-liquid-marble]`, fungal mycelium networks `[ref:adamatzky-2018-fungi]`, kombucha mats `[ref:adamatzky-2021-kombucha]`, and conductive-polymer / ionic-liquid systems `[ref:adamatzky-2017-advances-uc]`. Compute primitives proposed: spike-train logic in fungi, capacitive-discharge logic in liquid marbles, ionic-current threshold operations. Demonstrations: low-level stimulus-response characterizations, occasional small-circuit demonstrations. What was NOT demonstrated: any of these have escaped the proof-of-concept stage; most papers report substrate behavior characterization rather than compute applications.

Failure mode (preview): the long-tail substrate exploration is itself diagnostic — the line did not converge on a substrate that scales, so the community kept trying new ones. This is honest exploratory science, but it is not a path to commercialization.

### Part 2 — Substrate-failure-mode taxonomy

Across the five substrate families above, six categorically distinct failure modes recur. Each is named, defined, and pinned to its strongest evidence in the Adamatzky line. Per `[[feedback_intellectual_honesty_first]]`, where I could not find an explicit cause-of-end statement in the literature for a particular line, the failure mode is tagged inferential / MED confidence.

**FM-1: Slow timescale (seconds to hours, not nanoseconds).** Every Adamatzky substrate operates at biological / chemical-diffusion timescales: BZ wave fronts propagate at mm/min `[ref:adamatzky-2005-rd-computers]`; *Physarum* reorganizes over hours `[ref:nakagaki-2000-physarum]`, `[ref:tero-2010-tokyo-rail]`; plant electrical signals are second-scale `[ref:volkov-2017-plant-electrophysiology]`; fungal spike trains are minute-scale `[ref:adamatzky-2018-fungi]`. The substrate-physics-imposed timescale is 9–12 orders of magnitude slower than electronic compute. **Direct consequence:** even for tasks where the Adamatzky substrate gives the *correct* answer, a 1980s 8-bit microcontroller solves the same problem in microseconds — the Adamatzky compute is structurally non-competitive on any latency-sensitive deployment. Confidence: HIGH.

**FM-2: Low operator controllability (no clean input/output knobs).** Pure BZ has no programmable input except initial concentration profile; the experimenter sets the substrate composition once and watches it run. Light-sensitive BZ adds one knob (illumination pattern) but the substrate is otherwise unmodifiable. *Physarum* has food-source placement as the only input channel. Plants and fungi accept stimulus inputs but the input → output mapping is not under operator control — it is under the substrate's biology. **Direct consequence:** there is no instruction-set architecture (ISA), no programming language, and no compilation path. Each new compute task is a bespoke substrate-engineering project. Confidence: HIGH.

**FM-3: Substrate variability and non-reproducibility.** No two BZ batches behave identically (concentration drift, oxygen exposure, temperature sensitivity all matter); no two *Physarum* cultures organize the same network on the same maze (Adamatzky 2010 explicitly reports run-to-run variation as the dominant noise source `[ref:adamatzky-2010-physarum]`); plant and fungal substrates are individuated organisms. **Direct consequence:** there is no deterministic compute primitive. Every result is reported as ensemble statistics over many trials, and the "answer" is a probability distribution rather than a value. For commercial compute, this rules out the substrate from any deterministic application. Confidence: HIGH.

**FM-4: No programming paradigm / no operator dictionary.** The line has no equivalent of Boolean algebra → gate decomposition → logic synthesis → place-and-route. Each new problem has been a bespoke experimental design: "what initial pattern of food sources approximates this Steiner tree?" "What concentration of bromate makes the BZ wave fronts collide at the right angle?" Adamatzky's *Reaction-Diffusion Computers* `[ref:adamatzky-2005-rd-computers]` and *Advances in Unconventional Computing* `[ref:adamatzky-2017-advances-uc]` both present results problem-by-problem rather than as a general programming methodology. There is no compiler, no library of reusable primitives indexed against operator effects, and no abstraction level above the substrate-physics layer. **Direct consequence:** every compute application is a research project, not an engineering deployment. Confidence: HIGH.

**FM-5: Readout fragility / measurement disturbs state.** BZ wave-front readout requires optical imaging that perturbs nothing, but the wave fronts themselves persist only seconds and then the substrate's chemistry advances to a new state — the readout is a snapshot of a transient, with no operator control over WHEN to read. *Physarum* readout requires waiting for the network to settle and then photographing it; touching the dish disturbs it; the network keeps reorganizing if left running. Plant electrophysiology readout requires invasive electrodes. **Direct consequence:** there is no clean separation between substrate state and substrate evolution; readout is observation-of-transient, not query-of-stable-state. Confidence: MED-HIGH (well-supported for BZ and *Physarum*; less explicit in the literature for fungi / kombucha but plausibly present).

**FM-6: Scaling impossibility (no path from demo to thousands of cells).** Every published Adamatzky-line demonstration is at scale ≤ ~100 active sites (food sources, Boolean gate elements, wave-front emitters). There is no published demonstration at 10⁴ or 10⁶ active sites. The substrate-physics constraints prevent it: BZ requires reagent replenishment as the substrate consumes itself; *Physarum* runs out of plasmodium when spread too thin; plants don't tile densely. The line never produced an engineering scaling roadmap analogous to Moore's law for semiconductors or to the cluster-region-device hierarchy GWC has begun to articulate. **Direct consequence:** even if all other failure modes were solved, the substrate would not scale to compete with even a 1990s microprocessor on element count. Confidence: HIGH.

**FM-7: Fabrication / reproducibility for mass production.** Adamatzky substrates are wet chemistry, living biology, or hand-cultivated networks. None map onto wafer-scale lithographic or batch-fabrication processes. There is no "BZ foundry," no "*Physarum* fab." Spinning up a second instance of an Adamatzky compute device requires re-running the biology / chemistry from scratch under controlled conditions — and even then, FM-3 (substrate variability) ensures the second instance is not identical to the first. Confidence: HIGH.

(The user-suggested taxonomy in the task brief overlaps significantly: timescale ≈ FM-1, operator controllability ≈ FM-2, substrate variability ≈ FM-3, programming paradigm ≈ FM-4, readout fragility ≈ FM-5, scaling impossibility ≈ FM-6. FM-7 is added as a distinct seventh because fabrication-for-mass-production is structurally different from element-count scaling — even a small perfectly-scaling Adamatzky device cannot be cloned into thousands of units.)

### Part 3 — How GWC's substrate breaks each failure mode

For each failure mode the GWC substrate response is given, with confidence calibrated honestly per `[[feedback_intellectual_honesty_first]]` and `[[project_gwc_state_of_project_2026-05-14]]`. GWC is at year 0 of cavity-scale validation; the argument here is about *substrate viability*, not deployed evidence.

#### FM-1 → GWC response: GHz photonic timescale

GWC operates at GHz cavity-resonance timescales; FDTD simulation work to date (`[ref:gwc-test-jj-comprehensive-2026-05-13]`, `[ref:gwc-test-jj-prism-extended-2026-05-14]`) characterizes single-cavity and joint-cavity dynamics in the 1–20 GHz range, with cavity-fill / decay times in the nanosecond regime. **Substrate timescale is 10⁹–10¹² × faster than the Adamatzky-line baseline** (BZ at mm/min ≈ 10⁻¹ Hz; *Physarum* at hours ≈ 10⁻⁴ Hz; GWC at GHz ≈ 10⁹ Hz). The substrate physics — Maxwell-equation propagation in dielectric / metallic / amorphous media — does not impose biological or chemical-diffusion latency. Confidence: HIGH (validated by FDTD; substrate physics is mature microwave engineering).

#### FM-2 → GWC response: drive-parameter ISA on fixed cavity geometry

GWC's central architectural commitment per `[[project_patent_strategy_2026-05-14]]` Novelty Claim #1 is **drive-parameter programming on FIXED cavity geometry** — the cavities are lithographically fabricated and immutable; the operator-controllable knob is the drive-parameter configuration (frequency, amplitude, phase, polarization, multi-port phase relations). This is a clean instruction-set architecture with bounded parameters and reproducible substrate response. Per `[[project_circuit_cipher_qft_path_forward]]` the cipher-archetype-to-cavity-operation dictionary (Novelty Claim #2) IS the operator dictionary: each cipher archetype maps to a class of cavity operation, indexed by drive parameters. **Adamatzky has no analogue.** Confidence: HIGH for the architectural claim (drive-parameter ISA exists in v4 notation already); MED for "fully populated dictionary across the operator landscape" (cipher v12 covers a substantial fraction of the design space, but cipher v13 work per `[[project_cipher_v13_gap_inventory]]` is queued specifically because gaps remain).

#### FM-3 → GWC response: lithographically-fabricated cavities are deterministic

Lithographic fabrication (electron-beam, photolithography, micromachining) routinely achieves nanometer-scale geometric reproducibility for microwave components — orders of magnitude better than required for GWC cavity-resonance precision. Two cavities fabricated from the same mask file will resonate within fabrication tolerance, which for GHz-scale cavities is well below the linewidth. The substrate is therefore deterministic: same mask + same drive parameters produce the same fingerprint, modulo dielectric-loss thermal noise (which is bounded and characterizable). **Adamatzky's substrate-variability problem does not apply** — the substrate is defined by a CAD file, not by biological growth. Confidence: HIGH (microwave fabrication is industry-mature; GWC inherits the reproducibility property from the substrate, not from any GWC-specific innovation).

Caveat for the composite-chamber variant (`[[project_composite_metal_glass_chamber]]`): bulk-metallic-glass infill is amorphous and has microstructural variability across batches. Per `[[project_bmg_fab_pursue_candidates]]` this is a known engineering risk; the BMG-as-impedance-continuum role per `[[project_paradigm_advantages_to_formalize]]` may actually exploit the variability rather than fight it (each cavity gets a unique-but-bounded TLS spectrum), but this needs cluster-layer validation before being asserted.

#### FM-4 → GWC response: cipher-archetype-to-cavity-operation dictionary + K-nacci scale ladder

The cipher framework provides exactly the operator dictionary Adamatzky never built: cavity-shape archetype → cavity operation class → drive-parameter configuration → fingerprint output. The K-nacci scale ladder (cell K=2 → cluster K=3 → region K=5 → device K=8, per `[[project_patent_strategy_2026-05-14]]` Novelty Claim #3) provides the multi-scale composition framework that any compiler will need. Per `[[project_biology_as_compiler_template]]` the planned compiler architecture takes biological hierarchical compute (V1→V2→V4→IT) as the structural template rather than gate-compiler conventions, which is consistent with the harmonic-compute clean-room principle. **Confidence: HIGH that the dictionary architecture exists; LOW that the compiler is built.** This is honest negative territory: GWC has the framework but not the compiler. Adamatzky had neither.

#### FM-5 → GWC response: phase-preserving E_z probes vs measurement-collapses-state

GWC readout is via field probes (`E_z` phase-preserving probes, the engine extension flagged across threads 18, 19, 20 in `[[project_layer2_cmt_methodology]]` and `[[project_directional_channel_memory_pivot]]`) sampled at GHz rates, returning instantaneous field values with no perturbation to the substrate's electromagnetic state. The probe is a non-disturbing measurement in the classical-EM sense — Maxwell-equation evolution proceeds whether or not a probe is present, and probes can be designed to couple weakly enough that backaction is below substrate noise. The fingerprint is read while the substrate is in steady-state (or in a known transient) under continuous drive, not as a snapshot of a self-consuming reaction. **Adamatzky's readout-fragility problem does not apply.** Confidence: HIGH for classical-EM (textbook microwave probe engineering); MED-HIGH for the GWC-specific phase-preserving-probe extension because it is queued engine work, not yet validated against the full multi-cavity sim load.

Caveat: "non-disturbing" is relative — every real probe has a finite Q-loading effect on the cavity. The engineering claim is that this is bounded and characterizable, not that it is zero. Per `[[feedback_intellectual_honesty_first]]` this is the honest framing.

#### FM-6 → GWC response: K-nacci scale ladder cell→cluster→region→device

The K-nacci hierarchy explicitly addresses the scaling failure mode. Per `[[project_patent_strategy_2026-05-14]]` Novelty Claim #6 the framework articulates a path from single cavity (K=2 nearest-neighbor coupling) to cluster (K=3 next-nearest) to region (K=5 small-world) to device (K=8 large-scale integration), with timescale separation between layers. The substrate (microwave cavities in lithographic / fabrication-mature dielectric stacks) physically supports the scaling: 10⁴–10⁶ resonant cavities on a wafer is well within GHz photonic-crystal-array fabrication capability per `[[project_seven_fold_spectral_lock_jj]]`-adjacent literature (Akahane-Noda 2003 photonic-crystal cavity arrays `[ref:akahane-noda-2003]`; Notomi-line silicon-photonic-circuit work; coupled-resonator-optical-waveguide lineage from Yariv 1999 `[ref:yariv-1999-crow]`).

**Confidence calibration (honest):** the substrate PHYSICALLY supports the scaling — this is not in question. The cluster-layer DEMONSTRATION has not yet happened; per `[[project_gwc_state_of_project_2026-05-14]]` cluster-layer validation is the single biggest open gate. So the K-nacci scaling claim is **HIGH confidence at the substrate-viability layer, MED confidence at the demonstrated-validation layer**. The honest comparison: Adamatzky's substrate physically PRECLUDES scaling (BZ consumes itself, *Physarum* runs out of plasmodium, plants don't tile); GWC's substrate physically PERMITS scaling and the open question is engineering-execution rather than substrate-physics. That distinction is the inoculation.

#### FM-7 → GWC response: lithographic / batch fabrication

GWC cavities are fabricable by every standard wafer-scale process: photolithography, electron-beam lithography, deep-reactive-ion etching, electroplating for plated-through structures, micromachining for the larger cavity-array variants per `[[project_composite_metal_glass_chamber]]`. The composite-chamber variant adds a melt-infill step (Wang 2019 MRL `[ref:metal-frame-bmg-mrl-2019]` is the prior-art fabrication architecture, mechanical-only characterization). **Adamatzky's mass-production-impossibility does not apply** — the GWC substrate sits inside the existing microwave / photonic-engineering manufacturing ecosystem. Confidence: HIGH for the conventional cavity variant; MED for the composite-chamber variant (Wang 2019 is the existence proof for the fabrication; GHz-coherent-drive characterization is the open question per `[[project_composite_metal_glass_chamber]]`).

### Part 4 — Things GWC does NOT yet have

Per the explicit instruction in the task brief and per `[[feedback_intellectual_honesty_first]]`:

1. **GWC has not demonstrated a deployed compute application.** Adamatzky's line tried for 25 years and got to lab-scale demos. GWC is at year 0 of cavity-scale validation. The current DEMONSTRATED state per `[[project_gwc_state_of_project_2026-05-14]]`: single-cavity dynamics characterized, joint-cavity dynamics characterized at 682 configs, cluster-layer validation pending, region-layer not yet attempted, device-layer aspirational. No compute application has been deployed.

2. **The argument is about substrate viability, not deployed evidence.** The claim this doc supports is: GWC's substrate is not subject to the specific failure modes that grounded the Adamatzky line. This is a statement about what is and is not POSSIBLE on the substrate. It is not a claim that GWC will succeed where Adamatzky failed; it is a claim that GWC's failure modes (whatever they turn out to be) are categorically different from Adamatzky's.

3. **Some GWC failure modes may turn out to be analogous in structure if not in mechanism.** For example: if cluster-layer hybridization between cavities turns out to be too noisy for reliable fingerprint readout under the drive-parameter ISA, that would be an analogue of Adamatzky's FM-3 (substrate variability) at the cluster scale. We do not know yet. Per `[[feedback_intellectual_honesty_first]]` the honest position is to enumerate the substrate-viability arguments now and let the experimental validation refine the claim.

4. **The Adamatzky-line non-commercialization is real.** 25 years, beautiful demos, no commercial scale. We do not minimize it; we explain why GWC's substrate is in a different category. If GWC reaches year 25 without commercial deployment, this doc will need to be re-read with chastened eyes — and we will have to explain what went wrong.

---

## Finding

### Failure-mode comparison table (centerpiece)

| # | Failure mode | Adamatzky substrate manifestation | GWC substrate response | GWC confidence |
|---|---|---|---|---|
| FM-1 | Slow timescale | BZ wave fronts mm/min; *Physarum* hours; plants seconds; fungi minutes (10⁻⁴–10⁻¹ Hz substrate-imposed limits) | GHz cavity resonance, ns cavity fill/decay; substrate physics is Maxwell-equation propagation, no biological/diffusion latency | **HIGH** (substrate physics is mature microwave engineering; FDTD-validated 1–20 GHz) |
| FM-2 | Low operator controllability | Light-sensitive BZ adds one input knob; *Physarum* has food-source placement only; no ISA, no compilation path | Drive-parameter ISA on fixed cavity geometry (Novelty Claim #1); cipher-archetype-to-cavity-operation dictionary (Novelty Claim #2); v4 notation populated for 682 JJ configs | **HIGH** for the architectural claim; **MED** for full operator-landscape coverage (cipher v13 gaps queued) |
| FM-3 | Substrate variability | No two BZ batches identical; no two *Physarum* cultures identical; biological organisms are individuated | Lithographic fabrication is nanometer-reproducible; same mask + same drive = same fingerprint within fabrication tolerance | **HIGH** for conventional-cavity variant; composite-chamber variant has BMG microstructural variability that may be exploitable, needs cluster validation |
| FM-4 | No programming paradigm | Each problem is bespoke substrate engineering; no compiler, no library, no abstraction above substrate physics | Cipher dictionary + K-nacci scale ladder + planned compiler per `[[project_biology_as_compiler_template]]` | **HIGH** that framework exists; **LOW** that compiler is built — honest negative |
| FM-5 | Readout fragility | BZ wave fronts are transients with no operator-chosen read-time; *Physarum* readout requires waiting + photographing settled state; plant readout invasive | Phase-preserving E_z probes sampled at GHz rates on steady-state or known-transient substrate; classical-EM non-disturbing measurement | **HIGH** for classical-EM in principle; **MED-HIGH** for GWC-specific E_z probe extension (queued engine work, not yet at full sim load) |
| FM-6 | Scaling impossibility | Every demo ≤ ~100 active sites; substrate physics PRECLUDES scaling (BZ consumes itself, *Physarum* runs out of plasmodium, plants don't tile densely); no scaling roadmap | K-nacci hierarchy cell→cluster→region→device (Novelty Claim #3); substrate physically PERMITS 10⁴–10⁶ resonant cavities on a wafer (photonic-crystal-array precedent) | **HIGH** at substrate-viability layer; **MED** at demonstrated-validation layer (cluster validation is the open gate) |
| FM-7 | Fabrication for mass production | Wet chemistry / living biology / hand-cultivated networks; no foundry path; cloning a device requires re-running biology under controlled conditions, still subject to FM-3 | Lithography / e-beam / DRIE / micromachining — sits inside existing microwave & photonic manufacturing ecosystem; Wang 2019 MRL is the composite-chamber-variant fabrication precedent | **HIGH** for conventional-cavity variant; **MED** for composite-chamber variant (Wang 2019 mechanical-only; GHz characterization is open) |

### Headline (a): the Adamatzky-line failure modes are substrate-specific, not paradigm-specific

The 25-year Adamatzky-line non-commercialization is well-documented at the substrate level. Each failure mode (FM-1 through FM-7) traces to a property of chemistry / biology / wet-substrate physics, NOT to a property of the *non-gate compute paradigm itself*. The pattern-as-output principle, the explicit rejection of binary collapse, the commitment to spatial-pattern compute primitives — these are paradigm choices that are inherited by GWC fingerprint compute, and they are NOT what failed for Adamatzky. What failed was the substrate.

This distinction is the load-bearing one for the inoculation claim. A reviewer who reaches for "non-gate compute has been tried and didn't deliver" is conflating paradigm with substrate. The honest reply is: "The Adamatzky line is a *substrate-failure* lineage, not a *paradigm-failure* lineage. GWC inherits the paradigm but operates on a categorically different substrate."

### Headline (b): GWC's substrate breaks every failure mode at the substrate-viability layer

For each FM, GWC's substrate physics either does not support the failure mode (FM-1, FM-3, FM-5, FM-7) or provides architectural mechanisms the Adamatzky line did not articulate (FM-2, FM-4, FM-6). Confidence is HIGH at the substrate-viability layer for FM-1, FM-2, FM-3, FM-5, FM-7; MED-to-HIGH for FM-6 (substrate permits scaling, but cluster-layer demonstration is the open gate); HIGH-framework but LOW-built for FM-4 (the compiler is planned, not implemented).

This is NOT a claim that GWC will commercialize. It is a claim that the specific reasons Adamatzky's line did not commercialize do not transfer to GWC. GWC may still fail commercially, but if it does, it will be for substrate-failure modes specific to GWC, not for the Adamatzky-line failure modes.

### Headline (c): the inoculation language for patent / publication

Three tightly-scoped statements that should appear in publication framing and in patent prosecution-history defensive citations:

1. **"GWC fingerprint compute inherits the pattern-as-output paradigm from the Adamatzky reaction-diffusion compute lineage `[ref:adamatzky-2001-rd-compute]`, `[ref:adamatzky-2005-rd-computers]`, while operating on a categorically different substrate (room-temperature GHz photonic cavities vs wet chemistry / biology)."** This claims paradigm precedent honestly without claiming substrate analogy.

2. **"The Adamatzky-line failure modes that prevented commercial deployment — slow timescale, low operator controllability, substrate variability, no programming paradigm, readout fragility, scaling impossibility, fabrication-for-mass-production impossibility — are substrate-specific properties of chemistry / biology / wet substrates, not paradigm-specific properties of non-gate compute. GWC's lithographically-fabricated GHz cavity substrate is not subject to these failure modes."** This is the inoculation core.

3. **"GWC has not yet demonstrated a deployed compute application; the argument here is about substrate viability, not about deployed evidence. The honest comparison is: the Adamatzky line tried for 25 years and reached lab-scale proof-of-concept; GWC is at year 0 of cavity-scale validation, with cluster-layer demonstration as the next open gate per `[[project_gwc_state_of_project_2026-05-14]]`."** This is the honest-negative carry-forward per `[[feedback_intellectual_honesty_first]]`.

### Evidence-quality scorecard

| Claim | Evidence | Confidence |
|---|---|---|
| Adamatzky-line FM-1 (timescale) | Direct: BZ propagation rates in `[ref:adamatzky-2005-rd-computers]`; *Physarum* reorganization times in `[ref:nakagaki-2000-physarum]`, `[ref:tero-2010-tokyo-rail]`; plant electrophysiology in `[ref:volkov-2017-plant-electrophysiology]` | HIGH |
| Adamatzky-line FM-2 (controllability) | Direct: every Adamatzky monograph organizes results problem-by-problem rather than presenting an ISA; `[ref:adamatzky-2017-advances-uc]` is a 1100-page survey with no compiler chapter | HIGH |
| Adamatzky-line FM-3 (variability) | Direct: Adamatzky 2010 explicitly reports run-to-run variation as dominant noise source `[ref:adamatzky-2010-physarum]`; BZ batch variability is well-documented | HIGH |
| Adamatzky-line FM-4 (no programming paradigm) | Inferential from absence: 25 years of publications, no compiler / IDE / programming-language paper. Standard-of-evidence note: absence of evidence is not evidence of absence, but the absence is well-attested across the survey literature | HIGH |
| Adamatzky-line FM-5 (readout fragility) | Direct for BZ + *Physarum*; MED-HIGH for fungi / kombucha (less explicit in literature) | MED-HIGH |
| Adamatzky-line FM-6 (scaling) | Direct: every published demo ≤ ~100 active sites; no published scaling roadmap | HIGH |
| Adamatzky-line FM-7 (fabrication) | Direct: substrate is wet chemistry / biology, not lithography-compatible by construction | HIGH |
| GWC-substrate timescale (GHz) | Direct from FDTD work `[ref:gwc-test-jj-comprehensive-2026-05-13]`, `[ref:gwc-test-jj-prism-extended-2026-05-14]` | HIGH |
| GWC-substrate operator controllability | Direct from drive-parameter ISA in v4 notation; cipher-archetype dictionary populated for 682 configs | HIGH for architecture; MED for full coverage |
| GWC-substrate determinism (lithography) | Inferential from microwave-engineering practice; not yet GWC-specifically demonstrated at cluster scale | HIGH for substrate physics; MED for GWC cluster |
| GWC compiler exists | NO — flagged honestly; compiler architecture per `[[project_biology_as_compiler_template]]` is design, not implementation | LOW |
| GWC E_z phase-preserving probes are non-disturbing | Inferential from classical-EM probe theory; queued engine work for GWC-specific implementation | MED-HIGH |
| GWC scales to 10⁴–10⁶ cavities | Inferential from photonic-crystal-array literature `[ref:akahane-noda-2003]`, `[ref:yariv-1999-crow]`; not yet GWC-specifically demonstrated | MED at demonstrated layer; HIGH at substrate-physics layer |
| GWC fabrication is lithography-compatible | Direct: substrate is microwave cavities, conventional fab; composite-chamber variant has Wang 2019 MRL precedent | HIGH for conventional; MED for composite |

### Honest negatives carried forward

1. **The "substrate breaks every Adamatzky failure mode" claim is about substrate viability, not about delivered compute applications.** GWC has not yet shipped a compute application. If we never do, this entire argument will read as substrate-physics optimism that did not pay off. That is a real possibility.

2. **The K-nacci scale-ladder scaling claim (FM-6 response) is the single highest-stakes claim in the comparison table.** Per `[[project_gwc_state_of_project_2026-05-14]]` cluster-layer validation is the open gate. If cluster-layer hybridization turns out to be too noisy for reliable fingerprint readout, the FM-6 response weakens substantially. The substrate physics permits scaling; that does not guarantee the engineering will succeed.

3. **The compiler claim (FM-4 response) is honest negative territory.** GWC has the dictionary framework but does not yet have a compiler. Adamatzky did not have either. So the comparison is "we have framework, they had nothing" which is true but not as strong as "we have a working compiler."

4. **Some Adamatzky failure modes may have subtle causes the literature does not explicitly state.** Why did the *Physarum* line stop attracting new researchers around 2015? Why did the BZ-collision-gate line not produce follow-on engineering programs? The literature does not always say WHY a project ended; this writeup may be missing failure modes that would surface if the Adamatzky-line researchers themselves were interviewed about reasons-for-end.

5. **The substrate-vs-paradigm distinction may be partially defensive.** A skeptical reader might argue: "If the paradigm is decoupled from the substrate as you claim, then any new substrate that fails to deliver compute is also a substrate failure, not a paradigm failure — your inoculation argument is unfalsifiable." The response: GWC's substrate-viability claims are individually testable (timescale, controllability, determinism, scaling, fabrication are all measurable); failure on any one of them would indicate a substrate problem specific to GWC that needs to be addressed. The argument is not "the paradigm cannot fail" — it is "the paradigm did not fail for Adamatzky-line-specific reasons, and GWC's substrate must be evaluated on its own terms."

6. **Magnonic RC `[ref:papp-2024-magnonic]` is the single closest published "fingerprint readout in microwave regime" engineering work** that does NOT collapse at the front-end — it preserves multi-CPW spectral fingerprint as readout, but still trains a linear classifier on top. The Adamatzky comparison is the most paradigm-aligned cousin; magnonic RC is the most regime-aligned cousin. Both should be cited in publication framing for completeness.

---

## Impact on approach

1. **Patent-claim language addition (drafted for `[[project_patent_strategy_2026-05-14]]` item 11):** an Adamatzky-inoculation paragraph for the publication framing and patent prosecution-history defensive citations. Distinct from the Caulfield-Dolev citation (item 8) and the substrate-failure-mode-citation (item 9 in existing memory) — this is the depth elaboration, with the failure-mode comparison table referenceable.

2. **Publication framing (recommendation):** in any GWC overview paper, include the failure-mode comparison table as an appendix or supplementary section. The reviewer-reflex inoculation works best when the reviewer can be pointed to a specific table that enumerates the failure modes and the substrate-by-substrate response. Saves prose space in the main text and gives counsel a referenceable artifact.

3. **Internal discipline (no change required):** the substrate-vs-paradigm distinction is already implicit in `[[project_harmonic_compute_paradigm_clean_room]]` and `[[project_circuit_cipher_qft_path_forward]]`. This doc just makes it explicit and citation-anchored against the Adamatzky line.

4. **Cluster-layer validation remains the single biggest open gate.** The strongest claim in the comparison table (FM-6: scaling) depends on cluster-layer demonstration. Per `[[project_gwc_state_of_project_2026-05-14]]` this is the work that needs to happen. The Adamatzky inoculation language stands now; its strength compounds with cluster validation.

5. **What this DOESN'T change:** cipher accuracy claims unchanged; energy/passive-substrate claims unchanged; the white-space identifications from `12_lit_review_wave_compute_2026-05-14.md` and `26_photon_tunneling_as_compute_primitive_2026-05-14.md` and `27_non_gate_logic_compute_paradigms_2026-05-14.md` unchanged.

---

## Active pursuit

- **A10 (this doc) — DONE.** Lands as `31_adamatzky_failure_mode_analysis_2026-05-14.md` with the failure-mode comparison table as the centerpiece.
- **Patent-strategy memory update — DONE in parallel.** Item 11 added to `[[project_patent_strategy_2026-05-14]]` with the Adamatzky-inoculation language.
- **A11 (electronic-nose / silicon-cochlea deeper search) — still queued.** Sister to A10; addresses the white-space confidence for the engineering-front-end-only finding from L7. Would tighten or refine the inoculation if it surfaces a counter-example.
- **A12 (terminology decision) — still queued.** "Fingerprint compute" vs reviewer translations; pre-decide for cross-doc consistency.
- **L7.1 (compiler architecture mapping biology → GWC) — still queued.** Per `[[project_biology_as_compiler_template]]`. The FM-4 response (cipher dictionary + K-nacci) acknowledges the compiler is planned not built; L7.1 is where it gets built.

---

## Documentation links

- `[[project_session_checklist_2026-05-14]]` — defines this task as A10
- `[[project_harmonic_compute_paradigm_clean_room]]` — paradigm-vs-substrate distinction; threshold/criterion/cutoff vocabulary
- `[[project_patent_strategy_2026-05-14]]` — receives item 11 (Adamatzky inoculation language)
- `[[project_gwc_state_of_project_2026-05-14]]` — honest project-state baseline; cluster-layer gate is the load-bearing open question
- `[[project_circuit_cipher_qft_path_forward]]` — cipher / QFT / TLT path framing
- `[[project_biology_as_compiler_template]]` — planned compiler architecture; relevant to FM-4 honest-negative response
- `[[project_paradigm_advantages_to_formalize]]` — fingerprint information density (Entry 2) and photon tunneling (Entry 1)
- `[[project_layer2_cmt_methodology]]` — CMT v1/v2 validation thread
- `[[project_directional_channel_memory_pivot]]` — E_z phase-preserving probe extension is shared with FM-5 response
- `[[project_completion_latch_primitive]]` — sister memory primitive class
- `[[project_composite_metal_glass_chamber]]` — composite-chamber variant where BMG microstructural variability surfaces in FM-3 caveat
- `[[project_bmg_fab_pursue_candidates]]` — composite-chamber fab pursuit
- `[[project_cipher_v13_gap_inventory]]` — cipher-v13 gaps that bound the FM-2 confidence
- `[[feedback_intellectual_honesty_first]]` — honest-negatives discipline
- `[[feedback_findings_documentation_protocol]]` — bibliography discipline
- `[[feedback_verify_summary_stats_against_raw]]` — quantitative-claim discipline
- `27_non_gate_logic_compute_paradigms_2026-05-14.md` — parent finding doc
- `26_photon_tunneling_as_compute_primitive_2026-05-14.md` — sibling lit pass
- `12_lit_review_wave_compute_2026-05-14.md` — wave-compute predecessors

---

## Sources

Internal:
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/27_non_gate_logic_compute_paradigms_2026-05-14.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/26_photon_tunneling_as_compute_primitive_2026-05-14.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/12_lit_review_wave_compute_2026-05-14.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/BIBLIOGRAPHY.md`
- `/root/.claude/projects/-root/memory/project_session_checklist_2026-05-14.md`
- `/root/.claude/projects/-root/memory/project_harmonic_compute_paradigm_clean_room.md`
- `/root/.claude/projects/-root/memory/project_patent_strategy_2026-05-14.md`
- `/root/.claude/projects/-root/memory/project_gwc_state_of_project_2026-05-14.md`
- `/root/.claude/projects/-root/memory/feedback_intellectual_honesty_first.md`

External (already in BIBLIOGRAPHY.md, no add): `[ref:adamatzky-2001-rd-compute]`, `[ref:adamatzky-2005-rd-computers]`, `[ref:adamatzky-2010-physarum]`, `[ref:nakagaki-2000-physarum]`, `[ref:rambidi-1999-bz]`, `[ref:akahane-noda-2003]`, `[ref:yariv-1999-crow]`, `[ref:metal-frame-bmg-mrl-2019]`, `[ref:papp-2024-magnonic]`, `[ref:gwc-test-jj-comprehensive-2026-05-13]`, `[ref:gwc-test-jj-prism-extended-2026-05-14]`.

External (NEW slugs added to BIBLIOGRAPHY.md by this doc): `[ref:adamatzky-2017-advances-uc]`, `[ref:adamatzky-2004-bz-collision-gates]`, `[ref:tero-2010-tokyo-rail]`, `[ref:kuhnert-1989-light-bz]`, `[ref:steinbock-1995-light-bz]`, `[ref:shirakawa-adamatzky-2010-physarum-voronoi]`, `[ref:adamatzky-2014-plant-arrays]`, `[ref:adamatzky-2018-cabbage-logic]`, `[ref:volkov-2017-plant-electrophysiology]`, `[ref:adamatzky-2014-liquid-marble]`, `[ref:adamatzky-2018-fungi]`, `[ref:adamatzky-2021-kombucha]`.
