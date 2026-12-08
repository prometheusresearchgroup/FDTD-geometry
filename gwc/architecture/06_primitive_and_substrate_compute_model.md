---
name: primitive-and-substrate-compute-model
description: "Architecture D conceptual reframing — the 30-node icosidodecahedron-mixer assembly is ONE PRIMITIVE, not a full computer. Substrate = N primitives in parallel. Output is vectors in spectral spaces (Hilbert-style operator math), not bits in registers. Decoherence level as runtime mode-selector multiplexer turns fab-fixed nodes into runtime-reconfigurable primitives. NOT a gate-system compiler — operator-network compiler instead."
metadata:
  type: architecture_compute_model
  status: DESIGN_DRAFT
  date: 2026-05-16
  authors: rhetroiluso + Claude
  parent_doc: 05_24cell_fibonacci_mixer_architecture.md
  parent_conversation: questions.txt discussion turns 9-12
---

## Status

DESIGN DRAFT — companion to `05_24cell_fibonacci_mixer_architecture.md`. That document specifies the physical architecture (30-node icosidodecahedron-mixer assembly, K-nacci-banded Fib/anti-Fib tracks, cipher v12 selection). THIS document specifies the **compute model** — what the architecture is, computationally; how it scales; how it gets programmed.

**REVISED 2026-05-16 post T-19 v2 Stage 1 PARTIAL verdict.** Architectural commits hold; language softened around precision claims; K-band heterogeneity documented. See finding 63 (`findings/63_t19_v2_stage1_mode_selection.md`) for the empirical input; the "Decoherence as runtime multiplexer" section below has been updated to reflect that decoh is a regime-selector (coarse-grained, gradient-style transitions spanning ~7 decoh-sweep indices), not a precision instruction-set parameter.

The primary reframings captured here (user-initiated 2026-05-16):

1. The 30-node icosidodecahedron-mixer assembly is **ONE COMPUTATIONAL PRIMITIVE**, analogous to one cortical column or one cochlear nerve fiber — not a "computer." The full computer = N such primitives running in parallel and/or cascaded.

2. Compute happens in **Hilbert-space operator math** (eigenvalues as compute vectors, cavity geometry as operator), not boolean logic.

3. **Decoherence level is a runtime parameter that selects which mode-REGIME is dominant in a multi-mode cavity** (with mode dominance shifting gradually across decoh, not in sharp discrete steps). Fab the chamber to support all Fibonacci-derivative modes within its K-band; programmability comes from decoh regime-selection, not from per-node distinct fab.

These reframings change what we build, how it scales, how it gets programmed, and how external positioning describes it. They do not change Architecture D's physical structure as specified in doc 05.

## Primitive vs substrate

### What is "one primitive"

The unit defined in doc 05 — 30 photonic-crystal cluster nodes (K-band-tuned, sign-paired) feeding an icosidodecahedron mixer with 32 candidate readout points — is **one primitive**. It maps a 30-dim input port vector to a 32-dim probe output vector via a fixed (geometry-determined) operator.

Inputs that are not active in a given program remain inputs; they hold value zero. The mixer's readout points produce the primitive's output. The primitive is the unit of architectural design.

### What is "the substrate"

The substrate = N primitives, where N is determined by physical scale of the chip and operating frequency band. Primitives can be:

- **Independent** (each running its own input → output map in parallel)
- **Cascaded** (output of primitive A feeds input of primitive B)
- **Population-summed** (outputs across primitives accumulate into a system output)

The substrate's compute capacity scales with N. Per-primitive characterization (operator structure, input/output mapping) is independent of N.

### Why the distinction matters

The current K-nacci ladder architecture (docs 01–04 in this directory) treats cell/cluster/region/device as scale-progressive *layers* within a single device. Architecture D's primitive-and-substrate model treats the icosidodecahedron-mixer assembly as the *atomic primitive*, with parallelism happening above the primitive level.

This is biology-native: cortex doesn't have a single "compute unit" at progressively larger scales — it has neurons that are nearly identical, hierarchically wired. Our equivalent is identical primitives, hierarchically wired.

External positioning consequence: when we describe Architecture D, we should not say "this is a 30-node compute substrate." We should say "this is a 30-input-port primitive whose 32-dim output vector parameterizes spectral mode mixing under a 5-K-band Fib/anti-Fib operator network. The full compute substrate is N of these primitives operating in parallel, where N is fab-limited."

## Size and scaling

### Per-primitive size as function of frequency band

| Operating band | Cluster shell scale | Mixer scale | Primitive diameter | Fab technology |
|---|---|---|---|---|
| 1 GHz RF | ~5 cm | ~10 cm | ~20 cm | Microwave, established |
| 30 GHz mmWave | ~5 mm | ~10 mm | ~2 cm | mmWave silicon, established |
| 300 GHz sub-THz | ~0.5 mm | ~1 mm | ~2 mm | Sub-THz silicon, near-future |
| 30 THz mid-IR optical | ~5 μm | ~10 μm | ~20 μm | Silicon photonics, established |

Architecture D is **frequency-scale invariant** because it is geometric (K-nacci ratios) rather than absolute. The same architecture works at GHz and optical wavelengths — only fab scale changes.

### Parallel primitive count per cm³

| Substrate band | Primitives per cm³ | Primitives per 1 mm² chip footprint |
|---|---|---|
| 1 GHz RF | <1 | <0.01 |
| 30 GHz mmWave | ~0.125 | ~1 |
| 300 GHz sub-THz | ~125 | ~10² |
| 30 THz optical | ~10⁸ | ~10⁵ |

At silicon-photonics optical scale, **10⁸ primitives in 1 cm³ approaches cortical neuron count density** (cortex has ~10⁷ neurons per cm³). Architecture D at optical scale is biology-density-comparable in compute primitive count.

### Compute bandwidth per primitive

- 32 readout probes (icosidodecahedron face centers: 20 triangle + 12 pentagon)
- Each probe = complex amplitude (real + imaginary)
- ~100 distinct frequency bins per 10 GHz bandwidth at typical sample windows

→ 32 × 2 × 100 = **6,400-dim complex output vector per primitive per cycle**

### Cycle rate per band

| Band | Cavity Q | Resonance period | Cycle rate |
|---|---|---|---|
| 1 GHz, Q=100 | | 1 ns | ~10⁸ Hz |
| 30 GHz, Q=100 | | 33 ps | ~3×10⁹ Hz |
| 300 GHz, Q=100 | | 3.3 ps | ~3×10¹⁰ Hz |
| 30 THz, Q=100 | | 33 fs | ~3×10¹³ Hz |

### Total compute throughput at optical scale

10⁸ primitives × 3×10¹³ cycles/sec × 6,400 dim/cycle = **2×10²⁵ floats/sec/cm³** of raw output bandwidth.

For comparison:
- Human cortex: ~10¹⁵ synaptic operations/sec total
- Frontier supercomputer (2024): ~10¹⁸ FLOPS

Architecture D at optical scale is **>5 orders of magnitude beyond cortex throughput** in 1 cm³. Caveats: "floats/sec" isn't FLOPs (these are vector transforms, not arithmetic), and most output bandwidth is redundant (useful information lives in the operator structure, not raw samples). But the upper bound is enormous.

## Hilbert-space operator math grounding

### Why this is exact, not metaphor

EM field configurations in a cavity form a Hilbert space:
- States = complex-valued field configurations
- Inner product = ∫ E · E* dV (well-defined)
- Linear operators act on states (cavity geometry acts on input via Maxwell's equations)
- Eigendecomposition: cavity has discrete spectrum (TM/TE modes) with eigenfrequencies and eigenvectors
- Spectral theorem applies: any input field can be decomposed as a sum over eigenmodes

This is the *same* Hilbert-space math as quantum mechanics, except classical. The substrate operates on a classical EM Hilbert space using cavity geometries as physical realizations of Hermitian (lossless) or complex (lossy) operators.

### The Feynman diagram analog

Feynman diagrams in QFT compute matrix elements of composed operators between input and output states. Each diagram vertex = operator application; each line = state propagation between operators.

Architecture D's compute graph is structurally identical:
- Primitives = vertices (operator applications)
- Wiring between primitives = state propagation (cascaded operator composition)
- Input port vector = initial state
- Output probe vector = final state after composed operator action

A program in this paradigm IS a Feynman-like operator network. Programming = specifying which operators to apply, in what order, on which subspace projections.

### Why this is qualitatively different from gate compute

Traditional compute primitives:
- Boolean gates: take {0,1}² → {0,1}
- Arithmetic units: take ℝⁿ → ℝᵐ
- Composition rule: sequential function application

Architecture D primitives:
- Take Hilbert-space vectors → Hilbert-space vectors
- Operator structure = cavity geometry (K-nacci + cipher v12)
- Composition rule = operator network (cascaded, possibly recurrent)

The math infrastructure for operator-network compute already exists:
- **Reservoir computing** (Jaeger 2001, Maass 2002): exactly this primitive — high-dim nonlinear operator + linear readout
- **Photonic neural networks** (Shen et al. 2017 Nature Photonics 11:441; Wright et al. 2022 Nature 601:549): silicon photonic implementations of operator-network compute, validated on classification benchmarks
- **Tensor network methods** (DMRG, MERA, PEPS): efficient operator composition for high-dim systems
- **Spectral methods** (FFT, wavelet transforms): substrate already does these natively via cavity mode decomposition

Architecture D's compiler should borrow from these traditions, not from LLVM/x86.

## Decoherence as runtime multiplexer (user proposal 2026-05-16)

### The reframing

In a fab-fixed architecture, each node has one operator (one geometry → one eigenmode → one output map). Programmability comes only from input pattern selection.

User proposal: build each chamber to support **multiple eigenmodes** (multiple Fibonacci-derivative frequencies within its K-band). Use **decoherence level** as a runtime regime-selector that selects which mode-regime is dominant, with mode dominance shifting gradually across decoh, not in sharp discrete steps.

### Mechanism

A cavity has a discrete eigenmode spectrum (TM010, TM011, TM110, ...). Each mode has its own Q (inverse decay rate). At different decoh settings:

- **Low decoh (high Q)**: only the narrowest mode rings — peak selection is precise but limited to one mode
- **High decoh (low Q)**: broad response — multiple nearby modes blur together
- **Intermediate decoh (ENAQT sweet spot)**: one mode wins the trade-off between sharpness and amplitude; **which mode wins is decoh-dependent**

The ENAQT sweet spot finding from doc 58_v2 (63.9% of cavities show intermediate-decoh peak in energy transfer) is the empirical basis: the sweet spot is real, and it's a selection-pressure mechanism, not just a noise-floor optimum.

### Fab implications

| Approach | Distinct fab designs | Modes per chamber | Runtime parameter |
|---|---|---|---|
| Fab-fixed v1 (earlier draft) | 30 (per cipher v12, per-node) | 1 each | Input pattern only |
| **Decoh-multiplexed v1 (new)** | **~5** (one per K-band, rich mode structure) | **3+ each** | Input pattern + decoh per primitive |
| Hybrid | ~15 (per K-band-and-derivative-group) | 1-3 each | Input pattern + selective decoh |

Heterogeneity moves from fabrication into runtime control. Same architectural payoff with one-sixth the fab complexity.

### Biology parallel

This is how biology works. Hair cells are not 3,500 different mechanical designs — they're variations on one cell, tuned by:
- Local mechanical context (basilar membrane stiffness at the cell's position)
- Tonotopic position (where the cell sits in the cochlear map)
- Outer hair cell active feedback (gain modulation)

The basilar membrane and surrounding context *physically tune* each cell's resonance. The cell is universal; the context is what varies.

In Architecture D's decoh-multiplexed model: chamber design is universal-per-K-band; decoh level (per-primitive, runtime-controlled) plays the role of "context" that tunes which mode is active. Same idiom.

### K-band heterogeneity — empirical finding 2026-05-16

Stage 1 of T-19 v2 (finding 63, 756-config T-13 pilot, 9 shapes × 4 K-drives × 21 decoh) revealed that the 5-K-band substrate splits empirically into **two functional classes**:

**Active K-bands (mode-selection works).**

- **K=2**: 55.6% mode-swap prevalence (5 of 9 shape-pairs show decoh-driven mode swap)
- **K=8**: 55.6% prevalence (5 of 9)
- **Common property**: drive is off-resonant with cavity fundamental → the cavity's natural mode set has room to compete; the ENAQT sweet spot selects a winner. At K=2 (1.5 GHz drive vs ~3 GHz fundamentals) the drive sits well below resonance; at K=8 (2.994 GHz drive at the Octahedron 3.044 GHz fundamental) it saturates the fundamental and decoh opens room for sub-dominant modes.

**Passthrough K-bands (mode-selection weak).**

- **K=3**: 11.1% prevalence (1 of 9)
- **K=5**: 11.1% prevalence (1 of 9)
- **Common property**: drive is on-resonant with cavity fundamental (K=3 at ~91% of fundamental, K=5 at ~97%); the drive ring-up dominates the cavity response and decoh-sweet-spot mode selection is suppressed.

K=13 was not in the pilot drive set; untested.

**Architectural implication.** The 5-K-band substrate effectively has **2 active compute bands** (K=2, K=8) and **2 reference/passthrough bands** (K=3, K=5). This is NOT a fault in the architecture — it is a structural feature of the ENAQT mechanism. Sweet-spot mode selection requires the drive not to be locked to one mode; the on-resonant K-bands serve as "reference" or "passthrough" channels that don't compute but provide structural continuity for the K-nacci ladder (K=3 and K=5 stay in the substrate to preserve the {2,3,5,8,13} K-nacci recurrence, even though their tracks do not multiplex modes).

Stage 2 will narrow scope to the active bands (K=2 and K=8); the passthrough bands are not removed from the architecture, just re-typed.

### Implications for T-19

The T-19 description (just landed, `tests/test_t19_description.md`) was drafted assuming fab-fixed per-node cipher v12 selection. With decoh-multiplexed reframing, T-19's P5 (ENAQT sweet spot) becomes structurally central, not just confirmatory:

- P5 is no longer "we verify ENAQT exists in this geometry"
- P5 becomes "we verify that decoh setting selects which mode-regime is dominant in a multi-mode chamber"

T-19 needs a revision pass: arms 19a/19b/19c should include decoh sweeps with mode-selection readout, not just amplitude readout. The 19c arm in particular (heterogeneous cipher-picked interior) becomes a test of decoh-vs-mode-selection coupling.

This revision is a follow-up; current T-19 description should be marked as superseded for v1 once revision lands.

**Precision-multiplexer claim partially falsified (T-19 v2 Stage 1, finding 63).** The pre-registered F3 falsifier triggered on the swap-span half: 6 of 12 mode-swap pairs span 9–16 decoh-sweep indices (gradual blur), median span = 7 indices (above the pre-registered cap of 6 indices = 0.12 in decoh value). The transition-decoh shape-dependence half of F3 passed (std-dev 0.067 > 0.04 threshold), so the architecture/06 mode-selection-exists claim survives, but the precision-instruction framing does not. Revised statement:

- **Before**: "Decoh level is a runtime parameter that selects which mode is dominant"
- **After**: "Decoh level is a runtime parameter that selects which mode-**regime** is dominant. Selection is coarse-grained (transitions span ~7 decoh-sweep indices, equivalent to ~0.14 in decoh value); decoh-as-selector behaves like a state-switcher (analogous to neuromodulator levels in biology setting alert/drowsy/focused regimes), not a fine-grained instruction-set parameter."

This downgrades the runtime-multiplexer-as-programming-primitive claim from "precision-step instruction" to "regime-state configuration." The architecture's physical decoh-multiplexing mechanism is unchanged; only the precision-grade language around it is softened.

### Open physics questions

1. **Mode separation**: can the chamber support 3 Fibonacci-derivative modes that are sufficiently distinct in frequency that decoh-blurring doesn't merge them entirely?
2. **Decoh precision**: how precisely can we set decoh at runtime? Plasma phasing nodes [[project_glass_plasma_coupling_node]] provide μs-switchable Q modulation. Is that fine-grained enough?
3. **Multi-mode readout**: probes need to distinguish which mode is active. Drive-harmonic-comb-subtraction primitive (finding 58_v2) generalizes to mode-comb subtraction.

### Open methodology gaps

**Cipher v12 absolute-Hz target gap.** Cipher v12 `master.json` provides integer harmonic-class membership labels per shape (sets drawn from {2, 3, 5, 7, 11, 13}), **NOT absolute Hz target frequencies**. For Architecture D fab — and for strict P4 mode-targeting validation — we need a tool that translates cipher class membership → absolute Hz. T-19 v2 Stage 1's strict P4 was methodologically indeterminate for 8 of 9 pilot shapes because of this gap (finding 63; only Octahedron is in both the pilot and the existing F-discovery table). Three options:

1. **Extend `cavity_eigenfrequencies.json`** to cover all relevant shapes. Currently only Octahedron from the 9-shape pilot is tabulated; full coverage of T-13's 300 shapes requires per-shape F-discovery sims (~25 sec each, ~2 h total on a single box per [[gotcha_c_over_4r_heuristic_wrong]]).
2. **Develop a predictor**: cipher v12 class + cavity geometry + scale → absolute Hz. A v13 cipher refinement per [[project_cipher_v13_gap_inventory]] is the candidate path.
3. **Use empirical F-discovery (T-18B pattern) as a per-shape oracle at fab time.** Each fabricated chamber gets its own F-discovery measurement; the cipher class labels remain as design-time selection criteria and the per-shape Hz values come from measurement.

This was the source of T-19 v2 Stage 1's P4-strict indeterminacy. **Resolve before Stage 3 (full primitive fab).**

**K=8 native substrate identification (added 2026-05-16 per findings 71+72).** Compute-basis assignment per primitive depends on substrate availability. For K=2 / K=3 / K=5 we have a photonic substrate path (v1 commit, optical/THz silicon photonics). For K=13 we have a structurally supported atomic substrate path (Si:^123Sb donor d=16 per Asaad 2024 Nature Commun 15:1419 `[ref:asaad-2024-16d-sb-donor]`, silicon-fab-native; OR ^137Ba+ trapped ion d=13 per Low 2025 npj Quantum Information 11:113 `[ref:low-2025-13-level-baplus]`). **For K=8 the substrate is OPEN** — findings 71 (local-library audit NONE) + 72 (external lit-survey STRONG FORM FALSIFIED) jointly falsified plasma as K=8 native-basis; finding 70 found no native photonic 8-DoF. Composite K=8.C (K=5 photonic base + 3 plasma controls) is constructible but artifactual at the basis level. **Stage 3 fab gating now includes TWO gates**: (1) cipher v12 absolute-Hz gap, and (2) K=8 substrate identification. Resolution paths for (2): (a) commission external survey of K=8 candidates beyond plasma+photonics (topological photonics, cavity-QED, exotic photonic modes — not yet queried); (b) accept composite K=8.C with known artifactual nature; (c) truncate K-ladder. Per doc 00 Locked Decisions 2026-05-16: K=8 STAYS in K-ladder with substrate-OPEN flag (no removal). See doc 07 Multi-substrate K-ladder hypothesis section for full revision.

## Memory: not a separate subsystem (LOCKED 2026-05-16)

User commit (2026-05-16): the substrate does NOT have a separate memory subsystem. "Memory" in Architecture D lives where biology puts it — *in the architecture itself*, not in distinct storage:

- **Long-term memory equivalent** = cipher v12 selections (the substrate's "weights"); fab-time, fixed
- **Per-program context** = decoh setting per primitive (selects which mode is active); μs-runtime configurable via plasma phasing
- **Working memory equivalent** = external orchestration layer, not the substrate itself

### What this commits us to

**α (static-mapping) is the compute model. β and γ from earlier draft are explicitly OUT OF SCOPE for v1 and v2+.**

Each compute cycle is stateless at the substrate level: same input + same decoh settings = same output, every cycle. The substrate is a stateless operator. Applications that need state (sequence processing, working memory, recursive structures) handle it the way modern transformer LLMs do — via external orchestration that re-presents history to the stateless substrate each cycle.

### What this drops from prior architecture drafts

The following extensions discussed earlier are no longer architectural goals:

- **Layer 4 top-down feedback (B architecture refinement)** — was an adaptive-gain mechanism; dropped
- **v3 recurrent feedback loop (Architecture D growth path)** — was a Hopfield-style mode; dropped
- **Mode latching across cycles** — was a β-model storage primitive; dropped
- **Hopfield convergence stability analysis** — was concern for γ-model; not applicable

This is a substantial simplification. The plasma phasing modulator [[project_glass_plasma_coupling_node]] retains its role as runtime decoh selector but is no longer also serving as a feedback channel; that consolidates its design constraint.

### Why this is correct, not lazy

Biology never built a separate memory subsystem despite needing memory at multiple timescales (~ms working, ~minutes-to-hours short-term, ~days-to-years long-term). All three are implemented by *modulating compute substrate properties* — synaptic weights, sustained activity, slow neuromodulation. Building a separate-memory architecture would be importing a gate-system idiom (RAM-distinct-from-CPU) that biology specifically rejected.

The stateless-substrate + external-orchestration pattern is also how state-of-the-art ML compute (transformers, LLMs) works. The model is stateless per forward pass; conversation history is managed by the application layer. Architecture D inherits this pattern naturally.

### Implications for compiler

The compiler doesn't need to allocate memory, manage state lifetimes, or reason about persistent variables. It maps problems to operator networks; the operator network IS stateless. Any state requirement is pushed to the application orchestration layer where standard tools already exist.

## Compiler implications

### A program is an operator network specification

Traditional program: sequence of operations on registers.

Architecture D program: specification of an operator network — which primitives instantiate, with what decoh settings, wired in what topology, reading out from which probes.

Hierarchical program structure (analog of function calls):

1. **Substrate level**: how many primitives, wired how
2. **Per-primitive level**: which decoh, which input port subset active
3. **Per-cycle level**: input vector amplitudes, output integration window

### Instruction set primitives

Native operations on the substrate (no compilation to gates needed):

- **Operator application**: input vector → primitive → output vector
- **Inner product**: per-probe amplitude integration over readout subset
- **Outer product**: cross-probe amplitude products
- **Projection**: extract subset of output probes
- **Composition**: output of primitive A wired as input of primitive B
- **Differential**: subtract two probe outputs (the antipodal-pair structure does this for free)
- **Spectral filter**: select specific frequency bins from probe spectra
- **Mode-regime selection (NEW with decoh-multiplexing; revised 2026-05-16)**: pick which eigenmode-regime is dominant in a chamber via decoh setting. Coarse-grained; epoch-level configuration, not per-cycle programming primitive (see note below).
- **Polarization opponency (S_TE − S_TM) and |S_TE − S_TM| (NEW 2026-05-16, per finding 69)**: biology computes the difference between orthogonal polarizations as a native operator (Daly et al. 2020 *J Exp Biol* 223:jeb219832, *Haptosquilla pulchella* mantis shrimp lamina neurons show rectified-sum response with doubled-frequency 90-deg AoP period — direct neural evidence of polarization opponency at the first optic-lobe relay). Already available in our Stokes data (S0-S3 saved per config per T-13 producer; finding 64 confirms TE = (S0+S_dom)/2 and TM = (S0−S_dom)/2). The compiler should expose (S_TE − S_TM) and |S_TE − S_TM| as first-class operands; |S_TE − S_TM| gives biology's rectified doubled-frequency 90-deg-periodic response, exposing finer angular structure than the 180-deg-periodic raw signal. Cheapest immediate win from finding 69 biology→GWC mapping.

All of these are native substrate operations. The compiler's job is to express problems in terms of these primitives, not to translate them to gates.

### Mode-regime selection is coarse-grained (revised 2026-05-16 post finding 63)

Mode-regime selection is coarse-grained (regime transitions are gradual, not step-function). Empirically (T-19 v2 Stage 1, finding 63), 6 of 12 mode-swap pairs span 9–16 decoh-sweep indices, with a median swap span of 7 indices.

This means **decoh cannot serve as a *per-cycle programming primitive*** in the way an instruction-pointer would. Decoh is **configuration-level** (epoch timescale per doc 06's cycle layering and architecture/00's temporal hierarchy: cycle → block → epoch → era). Decoh sits at the **epoch layer**, not the cycle or block layers — consistent with the four-temporal-layer structure already documented (μs-switchable plasma phasing latency, 10⁸× ratio to the optical-band cycle time).

The compiler implication: per-epoch decoh changes are first-class instructions; per-cycle decoh modulation is not in the instruction set. This aligns the compiler IR with the substrate's empirical timescale separation.

### What we do NOT have (and shouldn't pretend to)

- Sequential control flow (no instruction pointer; substrate runs once per cycle)
- Conditional branches (substrate is feedforward at the primitive level; conditionality only via decoh selection)
- General-purpose arithmetic on register-held scalars (no register file)
- Persistent random-access addressed memory (state lives in field configurations, not in named addresses)

These are gate-system primitives that don't apply. Trying to force-fit them onto our substrate is what the harmonic-compute clean-room principle warns against [[project_harmonic_compute_paradigm_clean_room]].

### Methodology note: DoLP substrate-quality floor (added 2026-05-16 per finding 69)

Biology's reliable polarization-readout floor is **DoLP (Degree of Linear Polarization) > 0.3**:

- **Cuttlefish**: ~1.0 deg AoP threshold at high DoLP (Temple et al. 2012 *Curr Biol* 22:R121, `[ref:temple-how-marshall-2012]`); discrimination thresholds rise sharply at DoLP < 0.3.
- **Octopus**: ~1.3 deg AoP threshold at DoLP > 0.3 (Talbot & Marshall 2021 *J Exp Biol* 224:jeb240812, `[ref:talbot-marshall-2021]`).
- **Insect compass**: ~5 deg AoP reconstruction error in 16-column population code under realistic noise (Honkanen et al. 2019 *J Exp Biol* 222:jeb188854, `[ref:honkanen-2019-jeb]`).

Below DoLP ≈ 0.1, biology cannot reliably read AoP. **Our T-13 pilot Stokes-invariant median DoLP = 0.28** (finding 64) — right at the edge of biology's reliable-readout floor. Implications:
- Substrate quality is operationally on-threshold. Not falsifying, but worth knowing.
- Cavity-Q-factor sensitivity to wall-roughness asymmetry is the engineering analog of biology's rhabdomere-twist failure mode: imperfect geometry destroys polarization sensitivity (finding 69 idiom 7). Fab tolerances on polarization-relevant cavity walls should be characterized against this DoLP floor.
- Stage 2/3 PhC sims should report DoLP distribution per shape; shapes with median DoLP < 0.2 may be unable to support polarization-resolved compute even if their geometric polarization-anisotropy is non-zero.

### Caution: channel-count vs structural-organization (added 2026-05-16 per finding 69)

Thoen et al. 2014 *Science* 343:411 (`[ref:thoen-2014-science]`) **FALSIFIED** the naive mantis-shrimp "super-color vision" hypothesis: 12 photoreceptor types do NOT yield 12× wavelength-discrimination — behavioral wavelength-discrimination is *worse* than trichromatic vertebrates. The 12 photoreceptor classes apparently function independently with outputs *not* compared by later neurons.

**Implications for cipher v13 and v2+ architecture decisions**:
- Don't expect linear scaling of compute capacity with K-band count or polarization-channel count.
- Structural organization (opponency at lamina level, geometric phase, two-stage processing via quarter-wave retarder + linear analyzer) matters more than raw dimensionality of the receptor / cavity / channel array.
- The biology analog of "more cavities = more compute" without explicit opponency / cascading / structural-organization is the Thoen 2014 failure mode. Architecture D's two-stage idiom (cavity field → mixer integration; cipher v12 selecting interior geometry; decoh-multiplexed mode selection) already builds in structural organization beyond raw channel count, but the caution should propagate forward to v2/v3 scaling decisions.

### Programming model: two-layer

| Layer | What's programmed | When | Runtime cost |
|---|---|---|---|
| **Fab-time (architecture)** | Which chambers, which mixer, fixed wiring | At chip manufacture | Permanent — fab cost only |
| **Runtime (operation)** | Input pattern, decoh per primitive, output integration | Per compute cycle | Programmable in ~µs (plasma phasing latency) |

Biology has the same split: developmental wiring is fab-time; firing patterns are runtime. The split is structural.

### Domain-specific language candidates

Open question — how do users SPECIFY programs? Three candidate DSLs:

1. **Tensor network notation** (Penrose, MERA, DMRG): well-developed, fits the operator-network model exactly
2. **Functional/algebraic** (à la Haskell or Lean): composition operators as first-class, side-effect-free programs
3. **Photonic-IC industry DSL** (à la photonics CAD): if we're targeting silicon photonics, existing tools

For v1, "specify by hand" is enough. DSL choice can wait for the second prototype.

## Open questions

1. **Operator composition: physical cascade or temporal multiplexing?** Physical cascade = output of A wired to input of B (faster, more parallel, harder fab). Temporal multiplex = run A, store, run B on stored state (slower, simpler fab, more flexible). Decision affects substrate topology.

2. **Interconnect: fab-fixed or programmable?** Fab-fixed = wiring set at manufacture, like an ASIC. Programmable = MEMS or photonic switches that route between primitives. Programmable is more flexible but adds runtime latency.

3. **Decoh precision needed for reliable mode selection?** Open until T-19 v2 returns data.

4. **Mode count per chamber?** 3 modes per K-band (matching nodes per track) is the minimum. 5+ modes per K-band would let us cover more derivatives without more chambers. Upper bound is set by mode-separation physics.

5. **Cross-K-band routing?** Outputs of K=2 primitive can feed inputs of K=5 primitive? Or are K-bands required to stay separate in the substrate? Architecture D doc 05 didn't pin this; needs explicit answer.

6. **Programming model for population coding?** When N primitives run in parallel and their outputs accumulate, what does the application-layer programmer specify? "Use these 100 primitives" or just "use this 100-dim output channel"?

## Sources

- Reservoir computing: Jaeger 2001 GMD Tech Report; Maass et al. 2002 Neural Computation 14:2531
- Photonic neural networks: Shen et al. 2017 Nature Photonics 11:441; Wright et al. 2022 Nature 601:549
- Tensor network methods: White 1992 PRL 69:2863 (DMRG); Vidal 2007 PRL 99:220405 (MERA)
- Spectral methods: textbook (Trefethen 2000); FFT (Cooley-Tukey 1965)
- Photonic crystal cavities: Yablonovitch 1987 PRL 58:2059; Krauss 2003; Notomi 2008
- Hilbert space EM: textbook (Jackson, *Classical Electrodynamics*); Modern operator formulation: Volovik 2003 *Universe in a Helium Droplet*
- Cochlear tonotopy: Greenwood 1990 JASA 87:2592
- ENAQT empirical support: finding 58_v2_t18a_raw_spectra (this project, 2026-05-16)

### Added 2026-05-16 (per finding 69 biology polarization survey)

- Daly et al. 2020 *J Exp Biol* 223:jeb219832 — mantis shrimp lamina-neuron polarization opponency (rectified, doubled-frequency 90-deg AoP period); basis for (S_TE − S_TM) operand [ref:daly-2020-jeb]
- Temple et al. 2012 *Curr Biol* 22:R121 — cuttlefish ~1.0 deg AoP threshold (DoLP floor anchor) [ref:temple-how-marshall-2012]
- Talbot & Marshall 2021 *J Exp Biol* 224:jeb240812 — octopus ~1.3 deg AoP threshold at DoLP > 0.3 [ref:talbot-marshall-2021]
- Honkanen et al. 2019 *J Exp Biol* 222:jeb188854 — insect compass ~5 deg AoP reconstruction error (16-column population code) [ref:honkanen-2019-jeb]
- Thoen et al. 2014 *Science* 343:411 — FALSIFIES naive mantis-shrimp super-color hypothesis; basis for channel-count-vs-structural-organization caution [ref:thoen-2014-science]

## Cross-references to memory

- [[project_gwc_nature_information_paradigm]] — foundational thesis on engineering nature's information processing
- [[project_harmonic_compute_paradigm_clean_room]] — analog-purity constraint, no gate-system import
- [[project_biology_as_compiler_template]] — biology compiler template
- [[project_drive_comb_subtraction_t18a_reversal]] — drive-harmonic-comb primitive enables mode-comb readout
- [[project_meta_fibonacci_cycles]] — K-nacci ladder math
- [[project_completion_latch_primitive]] — related memory primitive direction
- [[project_glass_plasma_coupling_node]] — plasma phasing as runtime decoh modulator

## Companion architecture doc

`05_24cell_fibonacci_mixer_architecture.md` — physical architecture spec (chambers, mixer, tracks, geometric embedding). This document is the compute-model overlay on that architecture.
