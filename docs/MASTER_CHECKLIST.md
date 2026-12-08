# Geometric Compute Architecture — Master Checklist
## TPU + CPU using passive cavity primitives

**Created**: 2026-05-09
**Source**: Tests A–F + cipher sweep + paper audit + architecture discussions
**Owner**: Jonathan Shelton (Project Prometheus Research Group LLC)
**Audience**: Father (senior TI engineer) — must be bulletproof for technical scrutiny

---

## Status as of 2026-05-09 (Updated PM)

- Tests A, B, C, C v2, D, E, F all completed
- Cipher sweep summary processed (600+ shape characterization)
- Cipher dimensional analysis complete (48,699 files, 335 shape×dim combos)
- Paper 5 audit complete (4 of 5 quantitative claims unsupported)
- Patents 1–4 filed (provisional); Patents 5–8 not yet drafted
- Local sim data consolidated to `research_data_raw/`
- Test F-2 (FFT-based frequency fingerprint readout) RUNNING

**ARCHITECTURAL PIVOT — 2026-05-09 PM**:
The architecture has pivoted from "ternary cavity processor" to **"frequency fingerprint compute with hierarchical composition."** Drivers:
- On/off ratio is binary thinking applied to a non-binary substrate
- Cavities natively produce multi-dimensional spectral-spatial fingerprints (~100× info density vs binary)
- Decoherence shapes WHERE in frequency space the energy concentrates (not just amplitude)
- Cells compose into meta-shapes that have their OWN fingerprints (hierarchical/onion architecture)
- Substrate is paradigm-agnostic: same hardware supports binary/ternary/continuous/frequency-domain/phase-based/reservoir compute
- "No new physics" — all standard EM theory, just framed differently

**Active blocker**: Test F-2 frequency fingerprint results to lock primitive AND validate fingerprint distinguishability.

---

## Phase 1 — Physics Validation (zero-holes prerequisite)

Bulletproof requires every claim traceable to specific reproducible simulation evidence.

### 1.1 Single-cavity candidate confirmation
- [x] **Test F** — bicone, trigonal_pyramidal, square_planar, octahedron at 5 decoh × 3 freq DONE
  - Bicone @ R_cells=29: on/off 21.7 (much less than R_cells=10's 248 — convergence concern)
  - Trigonal_pyramidal: 15.7M ratio but 2 vertices at numerical noise floor (artifact?)
  - All shapes peak at decoh=0.5 (decoherence-as-design-parameter validated)
- [ ] **Test F-2** — same candidates + bicone_asymmetric, with FFT readout (frequency fingerprint paradigm) (RUNNING)
  - Validate: each (shape, decoh, freq) produces distinguishable spectral fingerprint
  - Validate: bicone's 3 vertex classes produce 3 distinct fingerprints
  - Validate: information density >> binary (10×+)
  - Verify: bicone_asymmetric's predicted 5D advantage shows in fingerprint richness

### 1.2 Numerical convergence
- [ ] **Test G** — primitive shape at 64³, 96³, 128³, 192³ resolutions
- [ ] Show on/off ratio converges (within ~5%)
- [ ] Document grid-resolution dependence
- [ ] **Why this matters**: any senior FDTD engineer will ask this first

### 1.3 Fabrication tolerance
- [ ] **Test H** — primitive shape with ±2%, ±5%, ±10% dimensional variation
- [ ] Sweep apex angle ±5° (for bicone)
- [ ] Sweep aspect ratio ±10%
- [ ] Verify on/off ratio remains usable (>50× threshold)
- [ ] **Why this matters**: real silicon has ±5% tolerance routinely

### 1.4 Independent reproducibility
- [ ] **Test I** — full clean-run reproduction of Tests A and D from scratch
- [ ] Code review pass: line-by-line read of `tpu_resim_engine.py` and all test scripts
- [ ] LLM-assisted bug hunt (have Claude or GPT-4 review the code)
- [ ] Document any bugs found and fixed

### 1.5 Analytic validation
- [ ] **Test J** — sphere cavity FDTD vs analytic Maxwell solution
- [ ] Verify FDTD engine reproduces known textbook result
- [ ] Document accuracy and where deviations occur

### 1.6 Vertex independence (3-class confirmation)
- [ ] **Test K** — drive single vertex of bicone, measure all other vertices
- [ ] Quantify cross-talk between top apex / bottom apex / equatorial ring
- [ ] **Critical for the N-ary architecture claim**: if classes are correlated, it's not really N-ary

### 1.7 Mode independence under decoherence
- [ ] **Test L** — fix shape and freq, sweep decoherence finely (10 levels: 0.05, 0.15, 0.25...)
- [ ] Show distinct mode patterns at different decoh levels
- [ ] Quantify "function-per-decoh" map: what computation happens at each decoh?
- [ ] **Why this matters**: this is the patent-foundational claim for decoherence-as-runtime

---

## Phase 2 — Architecture Lock (UPDATED FOR FINGERPRINT PARADIGM)

After Phase 1 + F-2 validation, decisions:

### 2.1 Primitive shape selection
- [ ] Lock primary compute primitive (bicone leading, candidates: bicone_asymmetric, trigonal_pyramidal)
- [ ] Lock primary operating point (decoh + freq + dimensional drive)
- [ ] Document the primitive's fingerprint signature

### 2.2 Three-role architecture (data-driven from cipher analysis)
- [ ] **Sorter/compute** role: highest anisotropy shape (bicone @ aniso 20.6 in 4D)
- [ ] **Mixer** role: highest peak-count shape (dipyramid_12fold 1207 peaks, 120cell 1200)
- [ ] **Amplifier/memory** role: highest concentration shape (600cell 645, dodecahedron 454)

### 2.3 Hierarchical composition (the onion architecture)
- [ ] Define cell → cluster → region → device composition rules
- [ ] Identify candidate meta-shapes (e.g., 7 bicones at vertices of meta-icosahedron)
- [ ] Specify aperture coupling between cells within a cluster
- [ ] Specify spatial arrangement of clusters within a region

### 2.4 Fingerprint readout system
- [ ] Per-vertex spectrum analyzer (ADC + FFT pipeline)
- [ ] Spectral peak detection at each readout
- [ ] Fingerprint storage (could itself be in cavity ringing)
- [ ] Compiler interface (target fingerprint patterns as program)

### 2.5 Drive parameter set (replaces ISA)
- [ ] Frequency drive (continuous parameter)
- [ ] Decoherence drive (continuous parameter, ~5 distinct levels useful per Test F)
- [ ] Dimensional drive pattern (4 levels: 3D/4D/5D/6D context)
- [ ] Total programmable parameter space dimensionality
- [ ] Output coupling design: how signal exits at vertex ports (aperture? direct contact?)
- [ ] Inter-cavity coupling: aperture vs waveguide for connecting cavities

---

## Phase 3 — Memory Architecture

A complete computer needs storage. Cavity ringing IS short-term storage; we need to identify what's beyond that.

### 3.1 High-Q shape identification
- [ ] **Test M** — characterize Q-factor of memory candidate shapes
  - sphere (highest theoretical Q)
  - dodecahedron, icosahedron (high cipher concentration)
  - 600-cell, 120-cell projections (4D polytopes)
  - cylindrical resonator (industry standard reference)
- [ ] Rank by Q (storage time) AND by addressability (can we read/write each mode independently?)

### 3.2 Memory hierarchy design
- [ ] Level 0 — register equivalent: cavity ringing in compute primitive itself (Q ≈ 30, ~20 ns at 1.5 GHz)
- [ ] Level 1 — scratchpad: dedicated high-Q cavity bank, refresh-cycled
- [ ] Level 2 — long-term: separate substrate (CMOS DRAM with optical I/O, OR high-Q cavity bank with active refresh)
- [ ] Address scheme: how does compute primitive specify which memory cell to access?
- [ ] Read/write protocol: input signal patterns that encode address + data

### 3.3 Memory-compute interface
- [ ] Aperture coupling between memory cavity and compute cavity
- [ ] Coupling coefficient design (weak coupling = isolation, strong = read/write)
- [ ] Latency budget: how many compute cycles per memory access?

---

## Phase 4 — TPU Architecture (AI inference focus)

The market-priority design. Targets BitNet/ternary LLM inference.

### 4.1 Component-level diagram
- [ ] Input layer: signal injection from binary source (DAC + antenna or aperture)
- [ ] Compute array: N × N grid of bicone primitives, decoherence-controlled
- [ ] Local memory: per-row or per-column high-Q cavity banks for activation storage
- [ ] Output filter banks: size-tuned cavities at each output column for spectral readout
- [ ] Output layer: ADC at filter bank exits, back to digital

### 4.2 Operation mapping
- [ ] Ternary matrix-vector multiply: how does the cavity array implement W·x?
- [ ] Activation function: passive nonlinearity options (mode mixing, threshold detection)
- [ ] Pooling/aggregation: how do multiple cavity outputs combine?
- [ ] Layer-to-layer dataflow: how do activations propagate?

### 4.3 BitNet integration
- [ ] Map BitNet b1.58 model architecture to cavity array layout
- [ ] Identify BitNet operations that DON'T have cavity equivalents (need digital fallback)
- [ ] Estimate end-to-end inference latency for a BitNet 7B model

### 4.4 Performance projections
- [ ] Power: total mW per inference vs Nvidia H100 (700W) for equivalent ternary throughput
- [ ] Latency: time per inference vs comparable GPU/TPU baselines
- [ ] Throughput: inferences/sec at different model sizes
- [ ] Cost-per-inference projection
- [ ] Specific number: pJ per ternary operation vs Nvidia H100's 0.71 nJ/FLOP

---

## Phase 5 — CPU Architecture (general-purpose ternary)

The longer-term, lower-priority design. Demonstrates the architecture is general, not just AI-specific.

### 5.1 ISA definition
- [ ] Trit-level operations: ADD, SUB, MUL, AND, OR, NOT, branch (ternary equivalents)
- [ ] Encoding: which (decoh, freq) combinations encode which opcodes?
- [ ] Word size: ternary equivalent of bit-width (e.g., 27 trits = ~43 bits-equivalent)
- [ ] Register count and naming
- [ ] Memory addressing scheme

### 5.2 Architectural choices
- [ ] Pipeline depth: how many cavity stages from instruction fetch to writeback?
- [ ] Cache hierarchy: L1/L2/L3 in cavity-based memory
- [ ] Branch prediction: probabilistic prediction via decoherence-modulated cavities?
- [ ] Out-of-order execution feasibility

### 5.3 Control plane
- [ ] Decoherence sequencer: hardware that schedules per-cavity decoherence per cycle
- [ ] Clock-equivalent: pulse train timing
- [ ] Interrupt/exception handling

### 5.4 Comparison
- [ ] Performance per watt vs Intel/AMD CPUs of equivalent vintage
- [ ] Performance per area
- [ ] What programs run well, what programs run badly

---

## Phase 6 — Patent Portfolio

### 6.1 Existing patents (filed)
- [ ] Patent 1 (TPU cavity chain, 2026-03-29) — **REVISE CLAIMS** for non-provisional to focus on N-port single cavity, not chain
- [ ] Patent 2 (Bicone PV concentrator, 2026-03-29) — keep as filed
- [ ] Patent 3 (Eigenvalue prediction, 2026-04-02) — keep as filed
- [ ] Patent 4 (Manufacturing method, 2026-04-02) — keep as filed

### 6.2 To file (post-Test F-2 validation)  REVISED FOR FINGERPRINT PARADIGM
- [ ] **Patent 5** — Frequency-fingerprint compute architecture using polyhedral cavities (PRIMARY ARCHITECTURE PATENT)
- [ ] **Patent 6** — Decoherence as runtime parameter for spectral content shaping
- [ ] **Patent 7** — Hierarchical multi-scale cavity composition (onion architecture)
- [ ] **Patent 8** — Universal wave-compute substrate spanning multiple paradigms (binary/ternary/continuous/freq-domain/phase/reservoir)
- [ ] **Patent 9** (optional) — Dimensional drive pattern as programmable parameter

### 6.3 Filing strategy
- [ ] File all provisionals BEFORE sending materials outside immediate trust circle
- [ ] Cost: $65 × N patents (pro se, micro entity)
- [ ] Total budget: $325 for patents 5–9

---

## Phase 7 — Documentation Deliverables

### 7.1 Executive summary (1 page)
- [ ] What is this
- [ ] Why it matters (BitNet ecosystem, power crisis, supply chain independence)
- [ ] What's been done (tests, patents, audit)
- [ ] What's needed (prototype validation, partnership/license)
- [ ] The ask (technical advisor / specific introduction)

### 7.2 Technical white paper (18–25 pages)
- [ ] Problem statement and market context
- [ ] Concept: passive geometric resonance as compute primitive
- [ ] Original Paper 5 architecture and its audit findings
- [ ] Cipher sweep methodology and key candidates
- [ ] Tests A–L: methodology, results, limitations
- [ ] Bicone-3-port architecture with decoherence-as-runtime
- [ ] Memory architecture
- [ ] TPU and CPU architecture sketches
- [ ] Manufacturing path
- [ ] Comparison to existing approaches
- [ ] Open questions and known limitations
- [ ] Pre-mortem: addressed counter-arguments

### 7.3 Patent portfolio summary (1–2 pages)
- [ ] Brief description of each patent (1–9)
- [ ] How they form a moat together
- [ ] Filing dates and non-provisional deadlines

### 7.4 Performance benchmark report (3–5 pages)
- [ ] TPU: vs Nvidia H100, vs Lightmatter Envise, vs Mythic M1076
- [ ] CPU: vs Intel Xeon, vs AMD EPYC, vs ARM Neoverse
- [ ] Power, throughput, area, cost — with specific numbers and citations

### 7.5 Manufacturing path document (3–5 pages)
- [ ] Microwave scale: machined aluminum, 50mm cavities — $26/chain
- [ ] Optical scale: AIM Photonics SiN MPW — $15K per design
- [ ] No advanced node required; supply chain independence vs TSMC/EUV/HBM
- [ ] Yield estimates from fabrication tolerance work (Test H)

### 7.6 Pitch deck (12–15 slides)
- [ ] Story arc: AI infrastructure crisis → opportunity → solution → evidence → path → ask
- [ ] Each slide high-density for technical audience
- [ ] No marketing fluff

---

## Phase 8 — Microwave Bench Validation

The single most credibility-creating deliverable. Physical validation that simulation cannot provide.

### 8.1 Design document
- [ ] Cavity geometry: bicone with apex angle from Test F results
- [ ] Cavity material: machined aluminum or 3D-printed-then-metallized
- [ ] Drive frequency: optimal from Test F
- [ ] Drive duty cycle: optimal decoherence from Test F
- [ ] Vertex probe positions
- [ ] Predicted vs measured comparison table

### 8.2 Build
- [ ] Cavity fabrication ($50–100, machine shop or hobbyist)
- [ ] Signal generator (HackRF or LimeSDR, $150–300)
- [ ] Spectrum analyzer (NanoVNA or used Rigol, $200–500)
- [ ] Antenna probes ($10)
- [ ] Total: $200–500

### 8.3 Measurement protocol
- [ ] Calibration procedure
- [ ] Drive procedure (frequency, decoherence, sweep)
- [ ] Readout procedure (per vertex)
- [ ] Repeatability check (run 3×, compare)

### 8.4 Analysis
- [ ] On/off ratio: measured vs predicted
- [ ] Decoherence dependence: measured vs predicted
- [ ] Vertex-class differentiation: measured vs predicted
- [ ] Document discrepancies and possible causes

---

## Phase 9 — Engagement

### 9.1 Father presentation
- [ ] Send executive summary + white paper FIRST (let him read before meeting)
- [ ] Position: "evaluation request, not pitch"
- [ ] Specific narrow ask: "review and tell me if it's real; if so, help me design the microwave bench"
- [ ] In-person or video meeting after he's read

### 9.2 If father engages positively
- [ ] Microwave bench prototype (with his help or his connections)
- [ ] Iterate on design based on his feedback
- [ ] Identify next-tier contacts he can introduce

### 9.3 If father engages negatively
- [ ] Take feedback seriously; identify what's actually broken
- [ ] Either fix the gaps or pivot to IP firm sale path
- [ ] No emotional damage if work is honest about its limits

### 9.4 Parallel optional paths
- [ ] Microsoft BitNet team contact (one carefully crafted email)
- [ ] DARPA MTO program manager outreach
- [ ] IPValue Management evaluation request
- [ ] Continued ISU MRC collaboration via Liang Dong

---

## TPU vs CPU — Overlap Map

### Shared (single development effort)
- Compute primitive (cavity geometry)
- Memory shapes (high-Q cavities)
- Aperture coupling for wiring
- Fabrication process (silicon, no advanced node)
- Patent foundation (Patents 1, 5, 6, 7)
- Simulation methodology (FDTD)
- Compiler/toolchain infrastructure

### TPU-specific
- Massively parallel array (1000+ identical cavities)
- Data-flow architecture
- Simple control plane (broadcast decoherence)
- Predictable memory access (matrix tiles)
- Ternary NN-specific operations
- Patent 8

### CPU-specific
- Modest parallelism (10–100 cavities)
- Instruction-flow architecture (von Neumann or CGRA)
- Complex control plane (per-cavity decoherence sequencing)
- Arbitrary memory access (cache hierarchy)
- General-purpose ISA
- Patent 9

### Strategic ordering
Build TPU first because:
- Higher market urgency (AI infrastructure crisis)
- Simpler architecture (parallel data-flow)
- Direct alignment with BitNet ecosystem
- Faster path to revenue/license

CPU follows because:
- Longer architecture validation
- Harder market entry (CPU incumbents are entrenched)
- Demonstrates universality of the substrate

---

## Open Questions / Unknown Unknowns

Things we don't yet have answers for. Each needs a thread.

- [ ] How does cavity behavior change at telecom optical wavelengths (230 nm) vs microwave (50 mm)?
- [ ] Does silicon at optical (dielectric, not PEC) preserve the architecture or break it?
- [ ] What's the realistic write-bandwidth into a cavity-based memory?
- [ ] Is decoherence reconfiguration FAST enough for compute use? (Test data implies yes, but unverified at high cycle rates)
- [ ] How does the cavity array behave at high temperatures (data center thermals)?
- [ ] What EM noise environment is required for clean operation?
- [ ] Can the architecture survive process variation across a 300mm wafer?
- [ ] What's the sweet spot for cavity count per chip?

---

## Working Notes

- Test F results will lock or pivot the bicone choice. Everything downstream depends on it.
- Tests G–L are sequential after F; estimate 3–5 days total Hetzner time.
- Patents 5–6 should be drafted IMMEDIATELY once F validates direction.
- Documentation phase begins after Tests F–L complete; estimated 4–5 weeks of focused writing.
- Microwave bench prototype design CAN start in parallel with documentation.
- Father conversation should happen ONLY after full documentation package is bulletproof.

**Total realistic timeline from now to "ready to send to father": 6–8 weeks.**

---

## Phase X — Compiler Strategy (added 2026-05-09 PM)

**Why this is the critical path**: Hardware history shows compiler maturity lags hardware maturity by 3–5 years. Lightmatter has had silicon since 2023; their compiler still isn't production-grade in 2026. **Speed-to-market is gated by compiler-to-market.** Plug-and-play compatibility is what enables adoption.

### X.1 Compiler architecture research (parallel agents, ~24h)
- [ ] MLIR + PyTorch ecosystem investigation
- [ ] AI accelerator compiler stack analysis (Lightmatter, Mythic, Tenstorrent, etc.)
- [ ] Novel-hardware compiler patterns + talent pool research

### X.2 Compiler MVP scope (after research database built)
- [ ] Define IR for frequency-fingerprint compute graph
- [ ] Identify MLIR dialect extension points needed
- [ ] Sketch place-and-route algorithm for hierarchical cavity arrays
- [ ] Estimate budget and timeline (likely $500K/year for 1–2 engineers + AI assistance)

### X.3 Compiler-related patents (Patents 9–12)
- [ ] Patent 9 — Compilation method: NN graph → cavity drive schedule
- [ ] Patent 10 — Place-and-route for hierarchical cavity arrays
- [ ] Patent 11 — Calibration-aware compilation for analog systems
- [ ] Patent 12 — Fingerprint matching for output verification

### X.4 Plug-and-play requirements (for adoption)
- [ ] PyTorch backend: `model.to('cavity:0')` works
- [ ] Performance: ≥50% of theoretical maximum
- [ ] Debugger: diagnostic tools when models fail to compile
- [ ] PCIe + standard form factors
- [ ] Driver layer + runtime + frontend integration

**The compiler track should run IN PARALLEL with hardware track, not after.** If pursued aggressively, MVP achievable in 4–6 months with 1–2 engineers + AI assistance.
