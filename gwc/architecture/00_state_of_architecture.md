---
name: state-of-architecture-2026-05-16
description: "Orient-future-sessions overview. Architecture D = 30-node icosidodecahedron-mixer primitive (one compute unit, NOT one computer); substrate = N primitives in parallel; compute is Hilbert-space operator math (eigenvalues as compute vectors); decoherence as runtime mode-selector replaces fab-fixed-per-node design; memory IS architecture (no separate memory subsystem); cycle layering across timescales (substrate cycle → block → epoch → era) parallels spatial hierarchy. State as of 2026-05-16."
metadata:
  type: architecture_overview
  status: ACTIVE
  date: 2026-05-16
  authors: rhetroiluso + Claude
  read_first: true
  companion_docs: 05_24cell_fibonacci_mixer_architecture.md, 06_primitive_and_substrate_compute_model.md
---

## How to read this doc

This document orients you (future session, future contributor, future Claude) to where Architecture D stands as of 2026-05-16. Read this first; then drill into companion docs as needed. Three companion docs:

- **`05_24cell_fibonacci_mixer_architecture.md`** — physical architecture spec (chambers, mixer, tracks, geometric embedding)
- **`06_primitive_and_substrate_compute_model.md`** — compute model (Hilbert math, decoh-multiplexing, no-memory, compiler implications)
- **`tests/test_t19_v2_description.md`** — current pre-registered test that validates the architecture's core decoh-mode-selection claim

Earlier docs `01_cell_layer.md` through `04_device_layer.md` describe the prior K-nacci-ladder architecture; they are not deprecated but are SUPERSEDED for the v1 production path by Architecture D as captured here.

## The architecture in one paragraph

**Architecture D** is a photonic-crystal compute substrate organized around the K-nacci dimensional progression. **One primitive** = 30 small chambers (cluster shells with photonic-crystal interiors) feeding a central 30-vertex icosidodecahedron mixer. The 30 chambers are organized into 10 tracks (5 K-bands × 2 sign-opposing phases) of 3 nodes each; the 10 three-fold rotation axes of the icosidodecahedron carry the 10 tracks naturally. Each chamber supports 3 Fibonacci-derivative resonance modes; **decoherence level selects** which mode is dominant at runtime — replacing per-node fab tuning with runtime mode multiplexing. **The full computer = N primitives in parallel**, with N determined by physical scale and operating frequency band. At optical scale (30 THz, ~20 μm primitive size), ~10⁸ primitives fit in 1 cm³ — biology-density. Compute is **Hilbert-space operator math** (eigenvalues as compute vectors; cavity geometries as operators); programs are operator network specifications, not gate sequences. **Memory is not a separate subsystem**; it lives in cipher v12 selections (fab-time, "weights"), decoh configuration (runtime, "context"), and external orchestration ("history"). The substrate is stateless at the primitive level per compute cycle.

## Locked design decisions

In chronological order of commitment (decisions in **bold** are non-negotiable architecture choices):

| Date | Decision | Source |
|---|---|---|
| 2026-05-15 | TLT dim-c-ladder is a TEST CASE — Architecture D doesn't depend on it surviving | T-17 Phase 2 verdict (F1+F3) |
| 2026-05-15 | Cipher v12 perspective rule + sphericity-split is the design oracle (80% validated) | Finding 61 |
| 2026-05-15 | Drive-harmonic-comb subtraction is the readout primitive (project-wide) | Finding 58_v2 |
| 2026-05-15 | Classical ENAQT exists in our substrate (63.9% prevalence) — decoh sweet spot is real | Finding 58_v2 |
| 2026-05-16 | **Architecture D supersedes prior K-nacci-ladder architectures for v1 production** | Conversation turn 9 |
| 2026-05-16 | **30-node icosidodecahedron mixer = v1 primitive** | User commit, doc 05 |
| 2026-05-16 | **K-ladder depth = 5 (K∈{2,3,5,8,13})** | User commit |
| 2026-05-16 | **5 K-bands × 2 sign-opposing tracks × 3 nodes/track = 30** | Geometric closure |
| 2026-05-16 | **3 modes per chamber (3 Fibonacci derivatives per K-band)** | User commit |
| 2026-05-16 | **Cipher v12 picks per K-band, NOT per node** (decoh-multiplexing) | User commit |
| 2026-05-16 | **Cross-K-band routing: common-substrate cascade with spectral filtering** (biology-native) | User commit |
| 2026-05-16 | **Decoh sweep range: [0.10, 0.50] × 21 levels** (reuse T-13 range) | User commit |
| 2026-05-16 | **No separate memory subsystem** — memory IS architecture | User commit |
| 2026-05-16 | **α (static-mapping) compute model only** — β and γ from doc 06 OUT OF SCOPE | Consequence of no-memory commit |
| 2026-05-16 | **6 distinct fabricated parts total**: 5 chamber designs (one per K-band) + 1 mixer | Consequence of decoh-multiplexing |
| 2026-05-16 | **Optical/THz scale is the target deployment band** | User commit |
| 2026-05-16 | ~~K=2 and K=8 are active; K=3 and K=5 passthrough~~ — REVISED per polarization analysis | superseded by Stage 1b |
| 2026-05-16 | **K=2, K=3, K=8 are active compute bands; K=5 remains passthrough/reference.** Polarization-resolved either-pol prevalence: K=2 55.6%, K=3 44.4%, K=5 22.2%, K=8 77.8%. | T-19 v2 Stage 1b polarization analysis (finding 64) |
| 2026-05-16 | **Octahedron exhibits polarization-complementarity** — TE swaps modes for some K-drives, TM swaps for others; never both on the same K-drive. Stage 1's 0% was a polarization-averaging artifact. | Finding 64 |
| 2026-05-16 | **Polarization does NOT double mode capacity** — median 4 modes (not 6); TE and TM share ~2 of 3 modes. Polarization is a structure-revealer, not a capacity-multiplier. | Finding 64 |
| 2026-05-16 | **Routes A (geometric mixing) and B (nonlinear χ⁽ᴷ⁾) are non-exclusive — both run simultaneously via spatial partition / K-band specialization / time-multiplex / cascade** | User commit; doc 07 |
| 2026-05-16 | **Patent novelty for polarization-as-compute binds to TRIO (decoherence-driven mode selection × polarization-resolved mode-swap × K-nacci integer-K stratification), NOT to any single component.** Stand-alone polarization claims face Li 2022 `[ref:li-2022-pol-d2nn]` dense prior art. | Finding 68; doc 07 Patent novelty trio subsection; `[[project_patent_strategy_2026-05-14]]` |
| 2026-05-16 | **K=13 architectural-ceiling flag**: no native physical compute-basis support in optical-photonics literature; τ_13 ≈ 1.99975 indistinguishable from limit 2 at 4 digits. Practical compute ceiling MAY be K=8. K=13 NOT removed (Reading A K=recurrence-depth remains definitional); flag only. *Softened 2026-05-16 post finding 73 — see entries below.* | Finding 70; doc 07 K-ladder table |
| 2026-05-16 | **(S_TE − S_TM) and \|S_TE − S_TM\| are native compiler operands** for polarization opponency. Biology computes the difference between orthogonal polarizations as a native operator (Daly 2020 mantis-shrimp lamina). Already available in our Stokes data; just newly surfaced as compiler primitive. | Finding 69; doc 06 Instruction set primitives |
| 2026-05-16 | **DoLP > 0.3 is the substrate-quality floor** for reliable polarization-resolved compute. Biology benchmarks: cuttlefish ~1.0 deg AoP, octopus ~1.3 deg, insect compass ~5 deg. T-13 pilot median DoLP = 0.28 (on-threshold). | Finding 69; doc 06 methodology note |
| 2026-05-16 | **K=8 native substrate is OPEN** — plasma STRONG FORM FALSIFIED (findings 71 local audit NONE + 72 external lit-survey: cold-plasma mode count is 12 canonical / 5 mode pairs rigorous, not 8; no natural plasma classification gives 8 from a single conservation law). Photonics has no native 8-DoF (finding 70). Composite K=8.C = K=5 base + 3 plasma additions available but artifactual at basis level. K=8 substrate identification is now a Stage-3 fab gate alongside cipher v12 absolute-Hz gap. | Findings 71+72; doc 07 multi-substrate revision |
| 2026-05-16 | **K=13 substrate is atomic-silicon (Si:^123Sb donor) or trapped ion (^137Ba+)** — STRUCTURALLY SUPPORTED. Low et al. 2025 npj Quantum Information 11:113 demonstrated d=13 in ^137Ba+ 5D_{5/2} (SPAM > 90%, 30 s lifetime, protocols extend to d=25). Asaad et al. 2024 Nature Commun 15:1419 demonstrated d=16 in Si:^123Sb antimony donor (> 99.8% gate fidelity, silicon-fab-native — integrates with v1 optical chip in same wafer). Architectural-ceiling caution from finding 70 softens from "potential numerical extrapolation only" to "achievable in atomic substrate (Si:Sb donor or ^137Ba+); far-future per user direction". Honest negative: ^137Ba+ d=13 is subset basis (13 of 24 sublevels), not native-13-DoF in Reading-C sense; Reading-A achievability is what matters. | Finding 73; doc 07 multi-substrate revision |
| 2026-05-16 | **Plasma role reconfirmed as decoh-control + small-footprint integration** (NOT K=8 compute substrate). Finding 72 SUPPORTED plasma's value: 4+ tunable loss mechanisms (electron-neutral collisions, Landau damping, cyclotron damping, mode-conversion) vs Drude's 1; commercial-mature microcavity fabrication at 3 μm-500 μm scale (Eden Park UIUC heritage); PDP heritage 200-500 μm glass-walled cells; plasma photonic crystal Q ≥ 5100 at 138.4 GHz. Rolls back earlier-today's plasma-as-K=8-substrate speculation. | Findings 71+72; doc 07 multi-substrate revision |
| 2026-05-16 | **K=7 geometric prevalence in existing plasma work** (Ga-{7}-coordination, ECR 7th harmonic, prism-attractor family {5,7,11,13}, K=8 absent from geometric vocabulary) explained via **frustration-resolution context** per `[[project_magic_numbers_dimensional_confirmation]]`: K-nacci ladder {2,3,5,8,13} names FORMAL recurrence endpoints (Fibonacci numbers indexed by Fibonacci); prime/frustration set {5,7,9,11,13} names OPERATIONAL geometric frustrations being resolved in each 3D dimensional cycle. K=8 is FORMAL endpoint of cycle-2; OPERATIONAL geometric move resolving cycle-2 uses {7}-fold structure. Both ladders Fibonacci-related; different views of same dimensional progression. Architectural implication: K=8 native substrate may not have clean geometric realization until cycle-2 dimensional structure is engineered. | Finding 71 + user clarification 2026-05-16 |

## What stays open (decisions to make before fab)

1. **Specific Fibonacci-derivative values per K-band.** We've committed to 3 derivatives per K-band but haven't specified which Fibonacci indices (F_5, F_6, F_7? Or F_3, F_5, F_8?). Frequency-pinning depends on this.
2. **Absolute GHz/THz range at fab time.** Substrate is frequency-scale invariant; we still pick an actual operating band.
3. **Sensor probe extraction physics.** How does readout happen without disturbing the field? Engineering subproblem.
4. **Compiler DSL.** Doc 06 lists three candidates (tensor-network notation, functional/algebraic, photonic-IC CAD). None committed; deferable until first working prototype.
5. **Operator composition: physical cascade or temporal multiplexing?** Affects substrate interconnect.
6. **Interconnect: fab-fixed or programmable (MEMS/photonic switches)?** Latency-vs-flexibility tradeoff.
7. **Cipher v12 absolute-Hz target gap.** Cipher v12 `master.json` supplies integer harmonic-class labels (sets in {2,3,5,7,11,13}), not absolute Hz target frequencies per shape. Architecture D fab and strict mode-targeting validation both need an absolute-Hz lookup. Three resolution paths (see doc 06 "Open methodology gaps"): extend `cavity_eigenfrequencies.json` to cover all relevant shapes, develop a v13 cipher predictor (class + geometry + scale → Hz), or use empirical per-shape F-discovery as a fab-time oracle. Surfaced by T-19 v2 Stage 1's P4-strict indeterminacy (finding 63); must resolve before Stage 3 (full primitive fab).
8. **OAM as K-extension drive — pending Stage 2.5 falsification test (finding 70).** Two independent literature streams (findings 68 + 70) converged on OAM topological charge l aligning with K-nacci integer-K as the K-extension drive path. Pre-designed Stage 2.5 sweep: SAM-OAM hybrid 5-DoF drive vs 5-element 3-DoF Poincare-path drive on cipher v12 K=5 chambers. If Drive A > Drive B by significant margin (~ 20 percentage points at architecture-relevant decoh), Reading C (K = DoF count) is SUPPORTED for K=5 and Lever 1' (OAM drive) advances from speculative to candidate v2 lever; if Drive A ≈ Drive B, Reading C is FALSIFIED at K=5. **Companion Stage-2.5-bis falsification test for plasma-K=8 designed in finding 72** (Drive A 8-channel plasma-mode-specific vs Drive B SAM-OAM-frequency K=5+3 composite vs Drive C ad-hoc 8-channel WDM null) — shares infrastructure with Stage 2.5; could run concurrently if commissioned. NOT pre-registered; awaits user direction.
9. **K=8 native substrate identification (CRITICAL, gates Stage 3 fab).** Findings 71 (local-library audit) + 72 (external literature) jointly falsified plasma as K=8 native-basis substrate. Finding 70 found no native photonic 8-DoF. Composite K=8.C (K=5 + 3 plasma controls) is constructible but artifactual. Future candidate directions NOT yet surveyed: topological photonics, cavity-QED, exotic photonic modes (Bessel beams, vortex beams beyond OAM, hyperbolic metamaterial dispersion eigenmodes). Decision needed: (a) commission K=8-non-plasma external survey, (b) accept composite K=8.C with known weakness, or (c) truncate K-ladder to depth-4 (K∈{2,3,5,8} composite or K∈{2,3,5,13} skipping K=8). Stage 3 (full primitive fab) is gated by this question alongside the cipher v12 absolute-Hz target gap (item 7 above).

## Spatial hierarchy

Two parallel growth axes for scaling beyond v1:

| Axis | Direction | Mechanism | Status |
|---|---|---|---|
| **Horizontal precision** | More modes per chamber | Cipher v12 selects shells supporting more Fibonacci derivatives; decoh selects between them | v1 = 3 modes; v2+ = more if engineering allows |
| **Vertical hierarchy** | Magic-number shell wrapping | Nest primitives in concentric layers per nuclear shell magic numbers (2, 8, 20, 28, 50, 82, 126) | v1 = single layer (30 nodes); future = wrap with outer shells toward 126-node max |

**Substrate-level parallelism** is independent of either axis: N primitives run in parallel at any frequency band, with N limited by physical fab size.

## Cycle layering — the temporal hierarchy

The architecture has hierarchical timescales that parallel the spatial hierarchy. Compute happens at multiple timescales simultaneously, with state-of-different-kinds living at each level.

### Layers (vertical timescale hierarchy)

| Layer | Timescale at optical | What changes at this layer | What's stored at this layer | Mechanism |
|---|---|---|---|---|
| **Cycle** | ~30 fs (10⁻¹⁴ s) | Field configuration in primitive | Transient (per-cycle) | EM resonance dynamics |
| **Block** | ~10 cycles (~0.3 ps) | Input pattern (orchestration-managed) | Orchestration buffer (external) | External clock + orchestration |
| **Epoch** | ~10⁵ cycles (~3 ns) to ~10⁸ cycles (~3 μs) | Decoh setting per primitive | Plasma phasing node state | Plasma phasing modulation (μs-switchable) |
| **Era** | Indefinite (fab-time) | Cipher v12 selections, mixer geometry, wiring topology | Substrate fabrication itself | Physical fab; permanent |

The 10⁸× ratio between cycle and plasma-phasing era means decoh is NOT a per-cycle parameter — it's an epoch-level configuration. This matches biology, where neuromodulator levels (the analog of our decoh) change on second-to-minute timescales while spikes happen on millisecond timescales (10³ × ratio).

### Blocks (horizontal grouping within a layer)

Within any one temporal layer, multiple **blocks** can run in parallel — same way primitives run in parallel spatially. A "block" is a logical group of compute steps that share a configuration:

- **Block at the cycle level**: N primitives running in parallel for a fixed number of cycles, all reading the same decoh epoch's settings
- **Block at the block level**: N orchestration sequences running in parallel, each driving different primitive subsets
- **Block at the epoch level**: N decoh-configured-substrate regions running in parallel, each pre-configured for a different compute task
- **Block at the era level**: N independently-fabricated devices running in parallel, each potentially different cipher v12 wiring

So we have:
- **Spatial vertical hierarchy** (primitive → cluster → device → multi-device)
- **Spatial horizontal grouping** (primitives in parallel within a layer)
- **Temporal vertical hierarchy** (cycle → block → epoch → era)
- **Temporal horizontal grouping** (multiple blocks in parallel within a timescale)

The four-corners structure isn't designed — it falls out of biology's compute idiom (which has spatial hierarchy via cortical layers + temporal hierarchy via neuromodulation timescales, both with parallel groupings).

### Why this matters for programs

A program at the application layer specifies:

1. **Era choice** (which fabricated device — picks the substrate's "personality")
2. **Epoch sequence** (decoh setting changes across time, each defining a compute regime)
3. **Block schedule** (within each epoch, which primitives run which inputs in which order, possibly in parallel)
4. **Cycle-level inputs** (per-cycle input vectors to active primitives)

This is a hierarchical instruction set. Different from gate compute (single timescale, register-based) and different from neural network compute (single forward pass per inference). Closer to brain-like compute where multiple timescales operate concurrently.

### Implications for compiler

The compiler optimizes across all four temporal layers:

- **Era-level optimization**: fab-time cipher v12 selection determines what compute is even possible
- **Epoch-level scheduling**: which decoh configurations to use when, given task structure
- **Block-level parallelism**: how to spread workload across primitives within an epoch
- **Cycle-level pipelining**: how to feed inputs to primitives without idle cycles

This is closer to tensor-network compiler or scientific-computing parallel-scheduler than to LLVM/GCC. Existing prior art in:
- Tensor compilers (TVM, MLIR's tensor dialects)
- HPC schedulers (SLURM, Dask) for block-level parallelism
- Photonic IC EDA tools for era-level

## Compute model (one-paragraph summary)

The substrate is a stateless operator at the per-cycle, per-primitive level. Each primitive maps a 30-dim input vector to a 32-dim output vector via a fixed (decoh-modulated) operator determined by its geometry. Output = full 32-dim complex vector, no thresholding. Compute = composition of operators across primitives (cascaded, possibly in parallel). State, when applications need it, is managed external to the substrate (transformer-LLM-style orchestration). No internal memory subsystem; "memory" lives in cipher v12 selections (era-level), decoh configuration (epoch-level), and external orchestration (block-level / cycle-level inputs).

## Per-frequency-band scaling reference

| Band | Primitive size | Primitives per 1 cm³ | Cycle rate | Primitives × cycles per cm³ |
|---|---|---|---|---|
| 1 GHz RF | 20 cm | <1 | 10⁸ Hz | <10⁸ |
| 30 GHz mmWave | 2 cm | ~0.125 | 3×10⁹ Hz | ~4×10⁸ |
| 300 GHz sub-THz | 2 mm | ~125 | 3×10¹⁰ Hz | ~4×10¹² |
| 30 THz mid-IR optical | 20 μm | ~10⁸ | 3×10¹³ Hz | ~3×10²¹ |

Target band per 2026-05-16 commit: **30 THz mid-IR optical** (silicon photonics, established fab; cortex-density at chip scale).

## Session 2026-05-16 snapshot for continuity

If this session disconnects and a new Claude picks up, the state is:

**What's decided this session** (all reflected in Locked Decisions above + companion docs 05/06/07):
- Architecture D supersedes prior K-nacci-ladder docs (01-04) for v1 production
- 30-node icosidodecahedron primitive, 5 K-bands × 2 signs × 3 nodes/track, depth-5 K-ladder
- Cipher v12 picks per K-band (5 chamber designs); decoh-multiplexed mode-regime selection (coarse-grained, partial-validated)
- No separate memory subsystem; α static-mapping compute model only
- K=2, K=3, K=8 are active compute bands; K=5 remains passthrough/reference (per Stage 1b polarization-resolved data, finding 64)
- Routes A (geometric mixing) and B (nonlinear χ⁽ᴷ⁾) coexist via spatial partition / K-band specialization / time-multiplex / cascade
- Cycle layering: cycle → block → epoch → era (~30 fs → ~ps → ~μs → fab-time at optical)
- Optical/THz target band

**Consolidation 2026-05-16 (Thread 38)** — findings 68/69/70 catalog-level additions landed:
- Patent novelty for polarization-as-compute binds to TRIO (decoh × pol-mode-swap × K-nacci); Li 2022 fourth IP-threat entry; Patents 3+4 re-validation required (finding 68)
- K=13 architectural-ceiling flag (no native physical compute-basis support; treat as numerical extrapolation candidate); K=13 NOT removed (finding 70)
- (S_TE − S_TM) and |S_TE − S_TM| native compiler operands for polarization opponency (finding 69)
- DoLP > 0.3 substrate-quality floor; channel-count-vs-structural-organization caution (finding 69)
- Doc 07: Lever 1' (OAM, speculative), Lever 1'' (Pancharatnam-Berry, concrete v2 candidate), Lever 5' (Type I/II × polarization sub-axis)
- Stage 2.5 SAM-OAM falsification test queued (Reading C K=DoF count at K=5); NOT pre-registered

**End-of-session 2026-05-16 evening (Threads 43 + 44)** — frequency-drive dimensional-lift framing + Stage 2.5-ter pre-registration landed:
- **TLT-framed hypothesis** `physics/frequency_drive_dimensional_lift_hypothesis.md` — frequency drive on a cycle-N substrate may promote dynamics to cycle-(N+1); HYPOTHESIS status, not commit. Orthodox parallels named (Lohse 2018, Zilberberg 2018, Floquet, synthetic-dim photonics).
- **Magic-numbers cycle-derivation reference** `physics/magic_numbers_frustration_cycle_derivation.md` — clean per-cycle audit; each 3D cycle resolves exactly one frustration prime via intruder orbital (f_{7/2} → cycle 2, g_{9/2} → cycle 3, h_{11/2} → cycle 4, i_{13/2} → cycle 5); all 7 magic numbers reproduced exactly.
- **Finding 74 lit pull** — empirical signatures densely orthodox-occupied; TLT interpretation has zero published precedent (white-space pocket).
- **Stage 2.5-ter QUEUED** — 5-drive grid (1×/4×/7×/8×/13×) separating K-Fibonacci formal {2,3,5,8,13,21,34} from frustration-prime operational {7,9,11,13} ladders; recurrence-structure secondary analysis via τ_K peak-spacing; 7 pre-registered verdicts; daemon PID 2780140 armed on BOX-1.
- **TLT framerate-mismatch reading** (user clarification) — Lazar's flight observables (drain, frozen flame, lift, unusual flight) emerge as APPEARANCE from cycle-floor + framerate mismatch between drive-promoted craft substrate and surrounding 3D environment; no exotic physics beyond framework commits (cycle structure + nested-framerate + c-ladder); captured in fringe folder `lazar_element_115_what_if_notes.md` + memory `[[project_lazar_antigravity_as_framerate_mismatch]]`.
- **Patent strategy memory** — quartet → quintet expansion for drive-frequency claims (decoh × pol-mode-swap × K-nacci-band × multi-substrate × K-nacci-quantized-drive-ladder-with-frustration-prime-locking); 3 new IP threats (Balčytis 2022 Si CMOS strongest; Galiffi-Pendry 2022 review; Lustig 2025).
- **Element 115 / Mc cipher-geometry mapping** — Z=115 sits at first-proton-past-i_{13/2}-closure (cycle-5 frustration-resolution position); double coincidence of first-past-closure on both nuclear and electronic layers (7p_{1/2} closed, single 7p_{3/2} electron); cipher predicts 3D regime (BCC/HCP CN=8/12); Compton frequency calculation ~6.5×10²⁵ Hz, K-nacci sub-harmonics still gamma — phonon/plasmon bands are the testable ones. Documented in `fringe_project_whatif/lazar_element_115_what_if_notes.md` as WHAT-IF speculation.

**Consolidation 2026-05-16 (Thread 42)** — findings 71/72/73 multi-substrate K-ladder revision landed:
- **Plasma-as-K=8-native-substrate FALSIFIED** (findings 71 NONE + 72 STRONG FORM FALSIFIED); plasma role reconfirmed as decoh-control + small-footprint integration per `[[project_plasma_phasing_geometric_nudging]]` + `[[project_glass_plasma_coupling_node]]` original framing
- **K=8 native substrate is now CRITICAL OPEN QUESTION** gating Stage 3 fab (alongside cipher v12 absolute-Hz gap); future direction: topological photonics, cavity-QED, exotic photonic modes (not yet surveyed)
- **K=13 atomic substrate STRUCTURALLY SUPPORTED** (finding 73): ^137Ba+ d=13 (Low 2025) and Si:^123Sb donor d=16 (Asaad 2024, silicon-fab-native); K=13 architectural-ceiling caution softens from "potential numerical extrapolation only" to "achievable in atomic substrate; far-future per user direction"
- **Doc 07 Multi-substrate K-ladder section materially revised**: substrate assignment table updated, K=8-as-open-question subsection added, frustration-resolution context subsection added (K-nacci formal endpoints vs prime/frustration operational vocabulary per `[[project_magic_numbers_dimensional_confirmation]]`), Si:Sb-donor + silicon-photonics integration story added
- **Patent strategy memory updated** with Low 2025 + Asaad 2024 as IP-threat entries; trio-binding requirement extends to fourth axis if multi-substrate becomes patent claim
- **v1 architecture (optical/THz, 30-node icosidodecahedron, K∈{2,3,5,8,13}) UNCHANGED** — K=8 stays with substrate OPEN flag; K=13 stays with atomic-substrate path; multi-substrate is v2+ extension per user direction

**What's in flight at session pause**:
- T-13 full sweep BOX-2 (50h ETA, untouchable; produces full validation set for cipher v12 + future analyses)
- T-19 v2 Stage 2 PhC sim queued on BOX-1 (daemon PID 2775977 polling 10-min; auto-fires when jj_wall_sigma exits ~10-12h)
- Polarization analysis: **COMPLETE 2026-05-16, finding 64.** MIXED VERDICT — A falsified (no mode doubling), B supported (K=3 lifted 11%→44%), C falsified (no cross-pol coupling structure), D supported (Octahedron polarization-complementarity reverses Stage 1).

**Polarization findings: action items**:
- Stage 2 scope may want expansion to include K=3 (was previously narrowed to K=2/K=8 only based on Stage 1's pre-polarization passthrough finding); polarization-resolved data shows K=3 is active. Decision needed before Stage 2 auto-fires (~10-12h window).
- Auto-axis methodology (use S2 when S1 ≡ 0 by symmetry) is now a project-wide primitive alongside drive-harmonic-comb-subtraction. Document in finding 64; reuse in future polarization-aware analyses.

**What to do when Stage 2 returns** (~12-14h):
- Finding doc lands at `findings/65_t19_v2_stage2_phc.md` (agent-determined name)
- Decision gate: does PhC interior maintain/enhance/destroy mode-selection vs simple cavity? Decides whether Stage 3 (full primitive build) is gated.

**Outstanding methodology gaps to resolve before Stage 3**:
- Cipher v12 absolute-Hz target gap (item 7 in "What stays open" above)
- F5 mask-radius vs separation arithmetic (flagged in finding 63 as structurally unsatisfiable; needs spec correction)

**Architectural questions open for next session**:
- Adoption of polarization (Lever 1) into v1 architecture
- Whether to add nonlinear amplitude sweep as Stage 2-extension to test Route B emergence
- Compiler DSL choice (deferred; not blocking)
- Operator composition: physical cascade vs temporal multiplexing
- Interconnect: fab-fixed vs programmable

## Currently in flight (as of 2026-05-16 EOD)

| Item | State | Where |
|---|---|---|
| T-13 full sweep (300 shapes × 4 drives × 21 decoh) | RUNNING ~120/25200 | BOX-2 (178.105.112.40), ETA ~50h |
| T-13 full ids 0-299 | QUEUED, waiting for BOX-1 capacity | BOX-1 (<BOX1_IP>), behind jj_wall_sigma ~12h ETA |
| T-18B noise-drive sim | PRODUCER BUILT, NOT LAUNCHED | BOX-1, awaiting capacity |
| T-19 v2 Stage 1 (analysis on T-13 pilot) | **COMPLETE — PARTIAL verdict (P1 PASS, P4-strict INDETERMINATE, P5 FAIL)** | Finding 63 (`findings/63_t19_v2_stage1_mode_selection.md`) |
| T-19 v2 Stage 2 (PhC sim) | **IN FLIGHT — narrowed scope to K=2 and K=8** (passthrough K=3/K=5 deferred per finding 63 K-band stratification) | Future |
| T-19 v2 Stage 3 (full primitive) | CONDITIONAL on Stage 2 PASS + cipher v12 absolute-Hz gap resolution | Future |
| jj_wall_sigma --phase1 | RUNNING ~12h remaining | BOX-1 (pre-existing, not ours) |
| **Finding 74 — frequency-drive dimensional lift lit pull** | **LANDED 2026-05-16** — orthodox corpus STRONG (Lohse 2018, Zilberberg 2018, Balčytis 2022 Si CMOS, Galiffi-Pendry 2022); TLT real-dim-coupling interpretation has ZERO published precedent (white-space pocket); 3 new IP threats flagged | `findings/74_frequency_drive_dimensional_lift_lit.md` |
| **Stage 2.5-ter producer (refined 5-drive grid + recurrence-structure analysis)** | **BUILT + QUEUED on BOX-1 daemon PID 2780140 (2026-05-16 evening)** — 5-drive grid A=1×/B=4×(non-K control)/C=7×(frustration prime)/D=8×(K-Fibonacci)/E=13×(coincidence); 7 pre-registered verdicts; recurrence-structure secondary readout via τ_K peak-spacing match. ETA results <24h after jj_wall_sigma exit | `scripts/test_t19_v2_stage2_5_ter_drive_freq_scan.py`, `tests/test_t19_v2_stage2_5_ter_description.md` |
| **`physics/magic_numbers_frustration_cycle_derivation.md`** | **WRITTEN 2026-05-16** — clean per-cycle audit; one frustration prime per 3D cycle; HO + intruder orbital math verified end-to-end | New reference doc |
| **`physics/frequency_drive_dimensional_lift_hypothesis.md`** | **WRITTEN 2026-05-16** — TLT-framed hypothesis: drive frequency promotes substrate dimensionality; plasma as natural test bed; predicted experimental signatures | New hypothesis doc |

## Today's findings (2026-05-16 session)

| Finding | Verdict | Doc |
|---|---|---|
| T-17 Phase 2 dim-c-ladder | F1 (method bug) + F3 (pattern inverted) | 57 |
| R-15 cross-drive phase reconciliation | HONEST_NEGATIVE_partial (magnitude reconciled at high decoh, sign falsified) | 62 |
| T-18A v1 ENAQT (summary-stat features) | FALSIFIED (8.3%) | 58 |
| **T-18A v2 ENAQT (raw spectra)** | **SUPPORTED (63.9%) — v1 verdict REVERSED** | 58_v2 |
| R-13 v1 K-nacci compat (summary stats) | FALSIFIED (ρ=−0.76 wrong direction) | 59 |
| R-13 v2 K-nacci compat (raw spectra) | PARTIAL (ρ=+0.27, 0.03 below threshold) | 59_v2 |
| T-10 v1 NMF | FALSIFIER positive on summary features | 60 |
| T-10 v2 NMF (raw features) | PARTIAL (activity gate reversed) | 60_v2 |
| Cipher v12.5 pilot validation | VALIDATED (80%, within training accuracy) | 61 |
| **T-19 v2 Stage 1 mode-selection** | **PARTIAL (P1 PASS 33.3%; P4-strict INDETERMINATE methodology gap; P5 FAIL gradual blur; K=2/K=8 active vs K=3/K=5 passthrough)** | 63 |
| **Polarization-compute literature (optical/photonic)** | **NOVELTY-DENSE PRIOR ART; trio binding required (decoh × pol-mode-swap × K-nacci); Li 2022 closest IP threat; Lever 1''/1'/5' surfaced as catalog additions** | 68 |
| **Polarization biology literature (companion to 68)** | **9 biology idioms catalogued; (S_TE−S_TM) opponency = cheapest immediate compiler win; DoLP > 0.3 substrate-quality floor; channel-count-vs-structural-organization caution (Thoen 2014 falsification)** | 69 |
| **K-DoF basis literature (K=5/K=8/K=13)** | **MIXED — K=2/K=3 SUPPORTED; K=5 SUPPORTED_PARTIAL; K=8 WEAKLY_SUPPORTED; K=13 NOT_SUPPORTED. Reading A (K=recurrence-depth) remains architecture commit; K=13 architectural-ceiling flag added** | 70 |
| **Plasma K=8 local library audit** | **NONE — 0 structural 8-DoF native plasma compute bases in local corpus; 3 accidental-8 incidents (ECR cavity modes, circuit-taxonomy index, engineering survey rounding) all fail naturalness criterion. K=7 prevalence in plasma corpus (Ga-{7}-coord, prism-attractor {5,7,11,13}, ECR 7th harmonic) surfaced as side-observation; K=8 conspicuously absent.** | 71 |
| **Plasma K=8 external literature** | **STRONG FORM FALSIFIED — cold-plasma mode count is 12 canonical / 5 mode pairs rigorous, not 8; SU(3) octet acts as operators on d=3 qutrit not basis; dyonic 8-equation formulation requires unobserved monopoles. Best K=8 plasma candidates are all ad-hoc composites. Small-footprint integration STRONGLY SUPPORTED (3-500 μm microcavity fab, PDP heritage, Q ≥ 5100 plasma photonic crystals). Plasma role reconfirmed as decoh-control, NOT K=8 native compute substrate.** | 72 |
| **Atomic K=13 external literature** | **SUPPORTED at d=13 in atomic substrates — partially overturns finding 70 K=13 verdict. ^137Ba+ 5D_{5/2} d=13 directly demonstrated (Low 2025); Si:^123Sb donor d=16 demonstrated (Asaad 2024, silicon-fab-native). Honest negative retained: subset basis (not native-13 in Reading-C sense), but Reading-A achievability is what matters and is demonstrated.** | 73 |
| **Finding 74 — frequency-drive dimensional lift literature** | **LANDED — orthodox empirical-signature corpus STRONG (Lohse 2018 + Zilberberg 2018 + Balčytis 2022 + Galiffi-Pendry 2022 + Maczewsky 2017 + Liu/Lustig 2023-2025); TLT real-dim-coupling interpretation has ZERO published precedent; Stage 2.5-ter QUEUED with refined 5-drive grid (1×/4×/7×/8×/13×) separating K-Fibonacci formal axis from frustration-prime operational axis, plus recurrence-structure secondary readout via τ_K peak-spacing; 7 pre-registered verdicts; paradigm-simplification implication: if positive, multi-substrate K-ladder could collapse into single-substrate-multi-drive paradigm; 3 IP threats (Balčytis 2022 Si CMOS strongest; Galiffi-Pendry 2022 time-varying media; Lustig 2025 non-synthetic time crystal)** | 74 |

**Architectural impact**: T-18A v2 reversal is the load-bearing finding. Classical ENAQT in our substrate is empirically supported, which means the decoh-multiplexing reframe has a physical basis (mode selection via decoh isn't speculation; it's a manifestation of the ENAQT sweet spot the substrate already demonstrates).

## Where to read next, by topic

- **What does Architecture D look like physically?** → doc 05
- **How does it compute?** → doc 06
- **What's the validation test?** → tests/test_t19_v2_description.md
- **What empirical evidence supports the model?** → finding 58_v2 (ENAQT) + 61 (cipher v12)
- **What's been pre-registered vs already validated?** → tests/RESEARCH_TRAIL.md
- **What did we drop along the way?** → finding docs 57, 58 (v1), 59 (v1), 60 (v1), 62 — honest negatives and supersession
- **How does this relate to broader project framing?** → memory `[[project_gwc_nature_information_paradigm]]`

## Open architecture questions (post-T-19-Stage-1)

After T-19 v2 Stage 1 (analysis on T-13 data) returns, four questions become answerable:

1. **Does decoh select modes in simple cavities?** If yes, decoh-multiplexing reframe holds; if no, fall back to per-node cipher selection.
2. **Which K-bands show strongest mode selection?** Stratify by K-band, by shape, by sweep position.
3. **What's the right Fibonacci-derivative spacing within a K-band?** Empirical determination from observed mode separations.
4. **Does the magic-number hierarchical growth direction still make sense?** Depends on whether single-primitive validation succeeds. **Refined 2026-05-16:** per `physics/magic_numbers_frustration_cycle_derivation.md`, each 3D cycle hosts one frustration-prime resolution via an intruder orbital. v1 K-ladder spans cycles 1–3 (primes 7 & 9 resolved); cycles 4–5 (primes 11 & 13, K=21 & K=34) out of v1 scope.
5. **Does frequency drive promote substrate dimensionality?** Per `physics/frequency_drive_dimensional_lift_hypothesis.md` (HYPOTHESIS 2026-05-16). If yes, K=8 substrate question is reframed (cycle-1 substrate driven into cycle-2 regime accesses K=8 dynamics without native 8-DoF basis). Finding 74 lit pull LANDED — orthodox empirical-signature corpus strong; TLT real-dim-coupling interpretation is novel/white-space. **Stage 2.5-ter QUEUED on BOX-1** with refined 5-drive grid: A=1× / B=4× (non-K, non-prime control — load-bearing falsifier) / C=7× (frustration prime cycle-2 operational) / D=8× (K-Fibonacci cycle-2 formal) / E=13× (cycle-3 coincidence). Two distinct prediction axes tested separately: K-Fibonacci formal {2,3,5,8,13,21,34} vs frustration-prime operational {7,9,11,13}. Recurrence-structure secondary readout via τ_K peak-spacing match (τ_7≈1.984, τ_8≈1.992, τ_13≈1.9998) distinguishes χ^(K) up-conversion from genuine cycle-promotion. 7 pre-registered verdicts (V0-V6). Daemon PID 2780140 reads producer from disk at fire time. ETA results <24h. **Paradigm-simplification implication: positive result would collapse multi-substrate K-ladder into single-substrate-multi-drive paradigm.** 3 IP threats logged (Balčytis 2022, Galiffi-Pendry 2022, Lustig 2025).

These are the questions that gate v2 architectural decisions.

## Out of scope (explicitly NOT in v1)

The following were considered and explicitly excluded to keep v1 focused:

- **State storage / memory primitives** (per no-memory commit; memory IS architecture)
- **Recurrent feedback loops** (per α-only commit)
- **Top-down feedback / Layer 4 from earlier Architecture B refinement** (subsumed into no-memory commit)
- **Quantum coherence as a load-bearing primitive** (per `[[project_circuit_cipher_qft_path_forward]]` — math import OK; coherence not required)
- **Heterogeneous PhC lattice per node** (decoh-multiplexing made this unnecessary)
- **Bilateral mirror chambers** (subsumed into icosidodecahedron antipodal-axis-pair structure)

These can return in v2 or v3 if empirical results suggest they're necessary; not committing to them in v1 keeps the architecture testable.

## Cross-references to project-wide concepts

- `[[project_gwc_nature_information_paradigm]]` — foundational thesis
- `[[project_harmonic_compute_paradigm_clean_room]]` — analog-purity constraint
- `[[project_biology_as_compiler_template]]` — biology compiler template
- `[[project_drive_comb_subtraction_t18a_reversal]]` — drive-harmonic-comb readout primitive
- `[[project_meta_fibonacci_cycles]]` — K-nacci recurrence math
- `[[project_magic_numbers_dimensional_confirmation]]` — magic-number layering math; K-nacci formal endpoints {2,3,5,8,13} vs prime/frustration operational vocabulary {5,7,9,11,13}; cycle-1/cycle-2 dimensional engineering distinction load-bearing for K=8 substrate framing (added 2026-05-16 per Thread 42)
- `[[project_glass_plasma_coupling_node]]` — plasma phasing for runtime decoh modulation; reconfirmed 2026-05-16 (NOT K=8 native compute substrate)
- `[[project_plasma_phasing_geometric_nudging]]` — plasma as runtime decoh substrate; reconfirmed 2026-05-16
- `[[project_patent_strategy_2026-05-14]]` — IP threats; updated 2026-05-16 with Low 2025 + Asaad 2024 atomic-K=13 prior art
- `[[gotcha_c_over_4r_heuristic_wrong]]` — F_TRUE table source for shape resonances
- `[[feedback_verify_summary_stats_against_raw]]` — methodology lesson that drove drive-comb-subtraction discovery
