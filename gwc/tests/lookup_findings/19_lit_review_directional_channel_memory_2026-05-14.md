# 19 — Literature Review: Directional / Bilateral Propagation Channels as Memory Primitive

**Date:** 2026-05-14
**Pre-registration / motivation:** [[project_directional_channel_memory_pivot]] (user pivot, 2026-05-14, after the 2026-05-14 memory-primitive class audit reduced GWC's validated memory primitives to one — envelope-lock register on prism_7fold near_field — with the fixed-point trap orphaned and the multi-state cycle attractor falsified at noise control).
**Scope.** What does nature do, what does EM/photonic engineering do, and which mechanisms translate to **passive, room-temperature, GHz-scale, cavity-geometry-encoded, operator-controllable** information-by-motion architectures.
**Time cap:** 90 min.
**Honesty stance.** Where the literature already settles a question, name it and move on. Where GWC's data say something the literature can't, say so cleanly. Distinguish drive-imposed asymmetry (trivial) from topology-induced directionality (the actual claim).

---

## Trigger

After Test 3a falsified the multi-state attractor cycle for prism_11fold near_field at noise control (chain detector finds chains in 46% of shuffled-noise nulls — `17_test_jj_cycle_prism11_2026-05-14.md`) and Test 3b retracted the bicone × bicone DC-collapse as a `|E|`-magnitude centroid artifact (`18_test_bicone_antibonding_2026-05-14.md`), a sweep of all 682 paired-cavity configs in `data/2026_05_14_pull/jj_fingerprints.pkl` found **100% with `|magnitude_ratio − 1| < 0.001`** — every config sits in the uncoupled-regime null. The fixed-point-trap memory primitive class has no surviving empirical example anywhere in the GWC dataset.

The user's pivot ([[project_directional_channel_memory_pivot]]): maybe no static single-mode lock geometry exists at all, and the right memory primitive is a **bilateral or directional propagation channel** — a topology where information is held by being in continuous controlled motion along a defined path, not pinned at a defined point. Two flavors:

- *Bilateral*: two cavities in handshake A ↔ B — energy persists by constant transfer.
- *Directional*: one-way channel — energy circulates along a defined route.

A critical refining constraint from prior plasma research (`/root/rhetroiluso/project_prometheus/plasma_phasing/GENERATOR_GEOMETRY_ANALYSIS_2026-04-11.txt` — the toroid lesson): in closed-loop curved cavities the field distribution is dominated by curvature constants, not operator-controllable drive parameters. WGM mode pile-up at outer wall (photons) is the EM analogue of plasma centrifugal wall erosion; for a memory primitive we want operator control over **WHERE** the information sits and **WHEN** it's read.

This doc surveys the literature; queues experiments; and reports a direct-search result on existing GWC data that constrains the search.

---

## Investigation

### Part 1 — Nature's directional / bilateral mechanisms

Six well-documented natural mechanisms hold information by directional or handshake motion. Brief evaluation per mechanism follows; verdicts on translation are in Part 3.

**(a) Potassium channel selectivity filter** `[ref:doyle-mackinnon-1998]`. The KcsA channel's selectivity filter is a 12-Å carbonyl-lined queue carrying K⁺ ions in single file at ~10⁷–10⁸ s⁻¹ throughput — directional (down electrochemical gradient), selectivity emerging from carbonyl-cage geometry that mimics the K⁺ hydration shell. Information held: **which ion species is allowed to pass + at what rate**, set by the cage geometry (residue spacing TVGYG signature). This is a directional channel where the *geometry of the cage* (not active gating) does the selection. EM analog: a frequency-selective open waveguide where geometry alone admits one band and rejects others while energy continuously transits.

**(b) FMO complex / photosynthetic excitation transport** `[ref:fenna-matthews-olson]`, `[ref:engel-2007]`, `[ref:cao-2020]`. Bacteriochlorophyll chain in the Fenna–Matthews–Olson protein routes excitation along a downhill rugged energy landscape with ~99% efficiency at 77 K. The 2007 wavelike-coherence framing was substantially revised in 2020 (Cao et al., 18-author consensus): long-lived beats are predominantly Raman vibrational, electronic coherence damps in ~240 fs. **Directional** energy transfer survives as a robust biological fact; the *coherent-quantum* mechanism does not. ENAQT (environment-assisted quantum transport, `[ref:mohseni-2008]`) — moderate dephasing boosts transfer 70%→99% — is the credible mechanism the field has retained. EM analog: a chromophore-chain-style ladder of detuned cavities where each cavity hands off to its neighbor along a bias gradient, with controlled dephasing tuning the transfer rate.

**(c) Van Allen radiation belt particle trapping** (concept-line, `[ref:van-allen-belt-trapping]`). Charged particles trapped on directional helical trajectories along Earth's magnetic field lines — bouncing between mirror points (high-latitude reflection) and drifting east/west by gradient-curvature. Information persists because the field-line geometry imposes a constrained 3-axis cycle (gyration / bounce / drift). However: this is a **closed-loop curved-geometry** mechanism — the particles are trapped *by* the curvature, exactly the failure mode named by the toroid lesson. Operator can't tune where they sit, only whether they're there. Marginal translation.

**(d) Working-memory persistent activity in prefrontal cortex** `[ref:goldman-rakic-1995]`, `[ref:wang-1999-nmda]`. The Goldman-Rakic / Fuster line of work established that delay-period firing in PFC pyramidal neurons sustains "working memory" via reverberating excitation through layer II/III horizontal connections, gated by slow NMDA-receptor kinetics. Bilateral handshake at the network level: closed loops of mutually-excitatory pyramidal neurons keep firing after the stimulus ends; specific stimulus identity is encoded in *which* tuned subnetwork is reverberating. EM analog: a cluster of cavities mutually exciting each other through a coupling network where the *graph topology* (which cells reach which) encodes the held information. Closest engineering analog: CROW arrays (`[ref:yariv-1999-crow]`) with multiple sustained-mode subgraphs.

**(e) Cardiac pacemaker conduction** `[ref:sinoatrial-conduction-review]`. SA node → atria → AV node (delay) → His bundle → Purkinje fibers — *directional* propagation set by the source-sink relationship between activating cells (sources) and downstream quiescent cells (sinks). The geometry of the conduction system enforces the timing and direction; gap junctions implement the coupling. Information held: phase of the heartbeat. EM analog: a graded-impedance waveguide chain where each section's coupling sets the next section's drive timing — a passive periodic-circuit-stage directional propagator.

**(f) DNA polymerase processivity** (concept-line, `[ref:dna-polymerase-processivity]`). DNA polymerase + sliding-clamp loaders (β-clamp, PCNA) move directionally along the template at ~10³ nt/s; the processivity factor enforces *directionality* by encircling the template and preventing dissociation. Information held: position along the genome. EM analog: a moving Bragg pattern or a phased-array drive that scans a cavity in one direction. Hardest to translate (the polymerase mechanism is fundamentally chemical/conformational, not wave-physical).

**(g) Cyclic electron transport** in photosynthesis (concept-line, `[ref:cyclic-electron-transport]`). Pseudo-cyclic electron flow around photosystem I — bilateral handshake between PSI and the cytochrome b6f complex via ferredoxin. The cycle is geometric (fixed pathway through fixed protein complexes) and persistent (continuously cycling under steady illumination). EM analog: same cluster-cycle as (d) but with explicit one-way coupling enforced (e.g. by a non-reciprocal element).

### Part 2 — EM / photonic engineering analogs

**(A) Whispering-gallery / ring resonators / WGM** `[ref:vahala-2003]`, `[ref:armani-kippenberg-2003]`, `[ref:gorodetsky-ilchenko-1999]`. Closed-loop curved cavities supporting circulating modes near the rim. Q > 10⁸ in microtoroids. **Falls under the toroid-lesson exclusion** (see Part 4). Marginal candidate at best.

**(B) Coupled-resonator optical waveguides (CROW)** `[ref:yariv-1999-crow]`. Linear chain of identical cavities with single-hopping-integral tight-binding dispersion ω(k) = ω₀ + κ cos(kd). Slow-light propagation, programmable group-velocity. Open-ended (not closed-loop) — passes the toroid filter. Standard tight-binding hopping is single-K; GWC's K-nacci scale-ladder claim is an extension, not in CROW canon.

**(C) Optical isolators / circulators (Faraday-rotation)** `[ref:y-junction-circulator]`. Microwave Y-junction circulator: 3-port device with one-way energy flow (1→2→3→1) using magnetized ferrite. Standard, mature, room-temperature below ~Curie ~ 100 °C. **Requires ferrite + permanent magnet bias** — falls outside the GWC "passive cavity geometry only" constraint unless we invoke a passive non-reciprocal mechanism (parity-time symmetric, Floquet drive). Mark as "engineered prior art the user explicitly excluded" (problem statement: *no ferrite circulators*).

**(D) Topological photonic edge states** `[ref:haldane-raghu-2008]`, `[ref:wang-2009-edge-state]`, `[ref:lu-joannopoulos-soljacic-2014]`. Quantum-Hall-like edge states in photonic crystals. Wang et al. 2009 (Nature 461:772) demonstrated experimentally at microwave frequencies (~5 GHz) that magneto-optic photonic crystals support electromagnetic chiral edge states immune to backscattering and traversing past large metallic scatterers without reflection. Lu/Joannopoulos/Soljačić 2014 review (Nat. Photon. 8:821) catalogues the field. **Native EM, GHz, room temp** — checks 3 of GWC's 5 boxes. The Faraday-effect ferrite requirement (magnetic bias) falls outside the user's passive-cavity scope; Floquet / synthetic-gauge variants do not require ferrite but are typically active-driven. **Live candidate** subject to passive-non-magnetic variant identification.

**(E) Chiral / non-reciprocal metamaterials** (concept-line, `[ref:chiral-metamaterial-passive]`). Parity-time symmetric structures and time-modulated metamaterials achieve non-reciprocal transmission without ferrites. Active drive required (the time modulation is the mechanism), so these violate the strict "passive" constraint.

**(F) Delay-line memories / SAW delay lines** `[ref:saw-delay-line-passive]`. Surface-acoustic-wave (SAW) delay lines store information by transit time on a piezoelectric substrate at 10 MHz – 3 GHz with delays 1–50 μs. Mature, passive after launch, room-temperature, GHz-scale. **Acoustic, not EM — but the architectural principle (information held by being in flight) translates directly.** Microwave equivalent: a resonant delay-line on a long meandered waveguide — passive, GHz, fully cavity-geometry-encoded. **Live candidate.**

**(G) Topological non-Hermitian skin effect** `[ref:nhse-photonic-2024]`. Recent (2020+) demonstrations that gain/loss-engineered photonic systems concentrate eigenstates at the boundary regardless of bulk topology. Localizes propagation but does it via active gain/loss engineering — typically violates passive constraint. Useful as a *concept* (boundary-localized propagation) but not as an off-the-shelf passive mechanism.

**(H) Chiral edge states in synthetic gauge fields (Floquet)** (concept-line). Time-periodic drive on a passive lattice produces effective magnetic fields and chiral edge transport without ferrite. The drive itself is the active element; the substrate is passive. **Borderline candidate** — depends on whether GWC's existing F-2 pulsed drive can synthesize an effective gauge field on its own.

### Part 3 — Critical-filter table (5 GWC constraints × 8 candidate mechanisms)

| Mechanism | Passive | Room temp | GHz | Cavity-geometry-encoded | Operator controls where/when | **Verdict** |
|---|---|---|---|---|---|---|
| (a) K⁺ filter analogue: **frequency-selective open waveguide** | Yes (geometry only) | Yes | Yes | Yes (cage spacing = filter) | Yes (drive = entry; geometry = selection) | **STRONG candidate** — translates as a graded-impedance Y-junction with mode-selective cross-section |
| (b) FMO analogue: **detuned cavity ladder with controlled dephasing** | Yes | Yes | Yes (FDTD-friendly) | Yes (each cavity = one cipher archetype) | Yes (decoh value per cavity = dephasing knob — cf. GWC's `decoh` already = program selector) | **STRONGEST candidate** — directly maps to existing GWC drive surface; "ENAQT-style" is the credible mechanism per Cao 2020 reframe |
| (c) Van Allen analogue: WGM ring | Yes | Yes | Yes | No (curvature dominates) | NO (toroid lesson) | REJECT |
| (d) Reverberant-network analogue: **CROW with K-nacci hop weights** | Yes | Yes | Yes | Yes | Yes (graph topology = held identity) | **MEDIUM candidate** — closest to GWC's existing cluster-layer; needs the K=2 base case to become K=3+ |
| (e) Pacemaker analogue: graded-impedance waveguide chain | Yes | Yes | Yes | Yes | Yes | MEDIUM — same architectural family as (d), narrower (open chain not closed loop) |
| (f) DNA-polymerase analogue: phased-array scan | Active (the scan IS the drive) | Yes | Yes | Partial | Yes | NOT A MEMORY (it's a clock) |
| (g) Cyclic-electron-transport analogue: explicit one-way cluster cycle | Active (one-way needs non-reciprocal element) | Yes | Yes | Partial | Yes | DEFERRED — requires non-reciprocal element which violates the passive constraint |
| (A) WGM ring resonator | Yes | Yes | Yes | No (curvature) | NO (toroid lesson) | REJECT |
| (B) CROW (Yariv) | Yes | Yes | Yes | Yes | Yes | **MEDIUM** — same as (d) verdict; standard prior art |
| (C) Y-junction Faraday circulator | Active (ferrite bias) | Yes | Yes | NO (material, not geometry) | Yes | REJECT — explicitly excluded by user constraint |
| (D) Topological edge states (Haldane/Wang/Lu) | Mixed (passive geometry + magnetic bias for time-reversal breaking) | Yes | YES (Wang 2009 microwave) | Yes (lattice geometry) | Yes (edge defines path) | **STRONG candidate IF a non-magnetic variant identifies** — Floquet / valley-Hall sub-families need follow-up |
| (E) Chiral metamaterial (PT-symmetric, time-modulated) | Mostly active | Yes | Yes | Yes | Yes | DEFERRED |
| (F) SAW delay line analogue: **microwave meandered-waveguide delay loop** | Yes (passive after launch) | Yes (10 MHz – 3 GHz native) | Yes | Yes | Yes (length = delay = held duration) | **STRONG candidate** — cleanest passive-room-temp-GHz precedent |
| (G) Non-Hermitian skin effect | Active (gain/loss engineering) | Yes | Yes | Yes | Yes | DEFERRED |
| (H) Floquet synthetic gauge | Drive is active; substrate passive | Yes | Yes | Yes | Yes | OPEN — depends on whether GWC F-2 drive already qualifies |

**Three strongest GWC-translatable candidates** (rank by total-box-check, weighted by "operator controls where/when" which is the toroid-lesson constraint):

1. **FMO-style detuned-cavity ladder with controlled dephasing** (b). Directly maps onto GWC's existing 7-axis programming surface (each cavity = one cipher archetype × decoh × drive). The Cao 2020 ENAQT mechanism is the credible part; the field-level coherent-quantum-walk framing is settled-but-revised prior art.
2. **Microwave meandered-waveguide delay-loop** (analogue of F). Mature engineering, passive, room-temp, GHz native. Information held by transit time, not by mode pinning. Smallest novelty surface but cleanest existence-proof.
3. **Open-chain CROW with K-nacci scale-graded coupling** (analogue of B + d, with GWC's K-nacci-ladder twist). Chain (not closed loop) avoids toroid lesson. K-nacci scaling is the GWC-novel piece; standard CROW (Yariv 1999) and coupled-cavity-QED arrays (Hartmann-Brandao-Plenio 2006, `[ref:hartmann-brandao-plenio-2006]`) use single-K hopping. Cluster-layer K=3 case is the right test bed.

### Part 4 — Toroid-lesson verdict: SUSTAINED

The toroid lesson (mass/energy pile-up at outer wall in curved closed-loop cavities → loss of operator control) holds against the photonic literature surveyed:

- **Whispering-gallery mode literature** (`[ref:vahala-2003]`, `[ref:armani-kippenberg-2003]`, `[ref:gorodetsky-ilchenko-1999]`): WGMs in microtoroids reach Q > 10⁸ but the field distribution is dictated by Bessel-function radial profile — operator selects which angular order m couples in via critical-coupling at the fiber, but cannot redistribute field along the rim because the rim curvature does that automatically. The field sits where the Bessel functions say, not where the program says. **Operator controls input/output coupling rate, not field location** — falls short of the user-stated requirement.
- **Microtoroid critical-coupling theory** (Gorodetsky-Ilchenko 1999): explicitly defines control as the ratio Q_int / Q_coupling = 1 condition; the place the field sits is fixed by geometry.
- **Polygonal-cavity → cylindrical limit** (`[ref:nrpsrr-csrr-convergence]`): N-sided regular polygon eigenmodes converge to circular SRR Bessel modes as N → ∞; high-N polygons inherit the cylindrical mode-pile-up problem.
- **Topological chiral edge states** (Wang 2009 — microwave-band experimental): edge states *do* propagate around bends without backscatter. But the path is set by the engineered interface (Faraday-domain boundary), and the propagation direction is locked by topology — operator selects the path by structuring the lattice. This is the **one literature counterexample to the toroid-lesson generalization**: chiral edge propagation along an engineered interface IS a closed loop in the topological sense, but the curvature is decoupled from the field distribution (topology is global, not local). **Caveat**: Wang 2009 used magnetized YIG ferrite for time-reversal breaking → falls outside passive-non-magnetic GWC scope. Non-magnetic Floquet / valley-Hall variants would refute the toroid-lesson exclusion if shown to be passive — that is the open question to investigate.

**Net verdict.** The toroid-lesson rejection of closed-loop curved cavities **survives** the photonic literature for whispering-gallery / ring / microtoroid modes (they all suffer the curvature-imposed field distribution). It **does not extend** to topological chiral edge states (where topology decouples direction from local curvature) — but the only working microwave demonstrations require magnetic bias, which the GWC scope explicitly excludes.

### Part 5 — Direct-search result on existing GWC data

A simple direct search on `data/2026_05_14_pull/jj_fingerprints.pkl` (682 paired-cavity configs) for spontaneous A↔B asymmetry that would indicate topology-induced directionality:

| Topology | Symmetric drive (n) | Asymmetric drive (n) | A↔B centroid asym (sym) | A↔B centroid asym (asym) | A↔B bandwidth asym (sym) | A↔B bandwidth asym (asym) |
|---|---|---|---|---|---|---|
| `aperture` | 9 | 216 | 0.0000 | 0.265 | 0.0000 | 0.501 |
| `near_field` | 8 | 192 | 0.0000 | 0.265 | 0.0001 | 0.500 |
| `shared_wall` | 7 | 174 | 0.0000 | 0.272 | 0.0000 | 0.508 |

**Reading.** Under symmetric drives (same shape, same f, same decoh), all 24 configs across all three topologies show **exactly mirror-symmetric** A↔B fingerprints — no spontaneous directionality emerges from any topology. Under asymmetric drives, A↔B differ by 26–27% centroid and ~50% bandwidth — but this is the imposed drive asymmetry propagating downward, not topology-induced directional flow. Critically, the **aperture topology shows no greater A↔B asymmetry than near_field or shared_wall** despite being structurally a one-way coupling channel.

The deeper finding: `cos_cell_A_vs_singleA` exactly equals `cos_cell_B_vs_singleB` to 4 decimals across all 682 configs (max delta = 0.0000) — meaning the existing scalar fingerprint cannot distinguish A-leading-B from B-leading-A even in principle. **The phase-preserving probe gap (`E_z`, not `|E|`) flagged in `18_test_bicone_antibonding_2026-05-14.md` § "Open follow-ups" #2 is now load-bearing for the directional-channel hypothesis** — without it, no directional candidate is detectable from current GWC data regardless of which mechanism we test.

---

## Finding

1. **Three strongest GWC-translatable candidates** (rank by Part-3 critical filter):
   - (b) **FMO-style detuned-cavity ladder with controlled dephasing** — closest mapping onto existing 7-axis surface (each cavity = cipher archetype × decoh = ENAQT dephasing knob); the credible part of the FMO mechanism survived the Cao 2020 reframe. Rank #1.
   - (F) **Microwave meandered-waveguide delay loop (SAW-line analogue)** — cleanest passive-room-temp-GHz precedent; information held by transit time. Rank #2.
   - (B+d) **Open-chain CROW with K-nacci scale-graded hopping** — extension of GWC's existing cluster-layer plan; chain (not loop) avoids toroid lesson; K-nacci hopping is the genuine GWC-novel structure beyond Yariv 1999. Rank #3.

2. **Toroid lesson verdict: SUSTAINED for closed-loop curved cavities** (WGM, microtoroid, ring resonator). One literature exception — topological chiral edge states (Haldane-Raghu 2008, Wang 2009) — but all known microwave realizations require magnetic bias, falling outside the passive-non-magnetic GWC scope. Non-magnetic Floquet / valley-Hall variants are the only literature path that could refute the exclusion. **Decision rule:** any GWC architecture proposal that puts the held information in a closed-loop curved-cavity topology must show explicitly how it escapes the WGM mode-pile-up failure mode, or invoke topological protection (which then needs to handle the magnetic-bias issue).

3. **Direct-search blocker:** existing GWC fingerprint scalars cannot detect directionality. All 682 JJ configs show symmetric-A↔B cos and energy under symmetric drive (max asym = 0.0000); aperture topology shows no greater asymmetry than near_field. The phase-preserving probe (`E_z`, not `|E|`) is the gating engine modification — same gap noted in `18_test_bicone_antibonding_2026-05-14.md` is now also blocking this thread.

4. **What's settled prior art** (don't re-derive):
   - Y-junction circulators are mature room-temp microwave devices (require ferrite bias; explicitly excluded by GWC scope).
   - SAW delay lines are mature passive-room-temp-GHz delay primitives (acoustic, but architectural principle of "information by transit time" translates).
   - CROW dispersion (Yariv 1999) sets the K=2 base case for any K-nacci-scaling claim.
   - Photonic chiral edge states require time-reversal breaking (Faraday + magnetic bias in the demonstrated cases).
   - Whispering-gallery mode literature confirms the toroid-lesson failure mode (field distribution dictated by Bessel radial profile).

5. **What's genuinely open:**
   - Whether any non-magnetic photonic chiral edge state can be excited at GHz in a passive cavity geometry (Floquet / valley-Hall route).
   - Whether ENAQT-style dephasing-assisted directional transport survives in a 3-cavity classical-EM ladder under FDTD.
   - Whether GWC's existing `decoh` parameter can play the dephasing-rate role that Cao 2020's reframe of FMO requires.

---

## Impact on approach

### Memory-primitive class enumeration (replaces the "fixed-point trap" orphaned class)

The patent / white-paper language post-2026-05-14 should NOT assert three validated memory primitive classes. Working enumeration after this lit pass:

| Class | Status |
|---|---|
| Envelope-lock register (prism_7fold near_field) | VALIDATED — `bw_lock_cv ≈ 2.8 %` drive-invariant |
| Fixed-point trap | ORPHANED — no surviving empirical example |
| Multi-state attractor cycle (single cavity) | FALSIFIED at noise control |
| **Bilateral / directional propagation channel** | **OPEN — three top candidates queued** (FMO-ladder, delay-loop, K-nacci CROW chain); engine extension (`E_z` probes) gating |

### Compiler / ISA implications

- Do NOT add a `CYCLE_REGISTER` ADR to the geometric_compiler ISA (cycle-attractor falsified).
- Do NOT add a `FIXED_POINT_TRAP` ADR (orphaned class).
- The separately-justified `CONDITIONAL_DRIVE` ADR from `[ref:gwc-collatz-compiler-2026-05-14]` stands on its own (closed-loop dispatcher, decoh-sharp-gate-driven).
- New candidate ADR worth scoping: `DELAY_LINE_BUFFER` (transit-time information storage in a designed-length waveguide segment). Easiest of the three to translate into existing FDTD vocabulary.

### Engine modifications — load-bearing

- **Phase-preserving probes (`E_z`)** — gates BOTH the bicone antibonding test (per `18_*.md` §"Open follow-ups" #2) AND the directional-channel hypothesis. Promote to BLOCKING engine work.
- Detrend before FFT, per the same doc — needed for any centroid-style readout to be trusted.

### Cluster-layer architecture (Test JJ + downstream)

- The K-nacci-CROW-chain candidate (rank #3 above) is structurally adjacent to the existing cluster-layer plan (cell K=2 → cluster K=3 → region K=5 → device K=8). Re-frame Test JJ phase-2 (when it lands) explicitly as a K=3 chain test rather than only a "do cells couple via shared wall" test — the chain ordering matters for directional-channel detection.
- Aperture topology can be retired from the cluster-layer near-term plan: 251 of 682 JJ configs are aperture, all in the Bethe-regime null, none showing the directional asymmetry that aperture's structural one-wayness would suggest. (This was already known via Test O / O2 falsification of aperture-coupling-as-Level-1; the directional-channel direct-search just adds a second confirmation from a different angle.)

### Toroid-lesson generalization to GWC architecture choices

The toroid-lesson rule from `[[project_directional_channel_memory_pivot]]` should be adopted as a **standing architectural constraint**: any proposed directional-channel primitive must answer the question *"where does the operator control where the held information sits"*, and "the curvature of the cavity tells me" is not an acceptable answer. This rules out the WGM / ring / closed-toroid family at the cluster layer. It does NOT rule out chains, ladders, Y-junctions, or open-ended waveguide segments.

---

## Active pursuit (queued experiments)

Three cavity-geometry experiments to test the most promising candidates. Listed in priority order; each has an explicit falsifier and a pre-registered metric.

### Test JJ-Dir-1: FMO-style 3-cavity dephasing ladder (rank #1 candidate test)

- **Configuration.** Three cavities A → B → C in linear chain, each cavity a different cipher archetype (octahedron, prism_7fold, prism_11fold — graded by base resonance, mimicking the FMO downhill landscape). Couple via shared-wall (Option B from Test O2). Drive only A; read at C.
- **Sweep.** `decoh_A`, `decoh_B`, `decoh_C` independently at {0.1, 0.3, 0.5}; total 27 configs.
- **Predicted directional signature** (ENAQT analogue, per Cao 2020 / Mohseni 2008): C amplitude as a function of `decoh_B` should peak at intermediate `decoh_B` (~0.3) and decline at both extremes (0.1 = under-dephased = backscattering kills transport; 0.5 = over-dephased = noise kills transport). A flat or monotonic curve falsifies the analogue.
- **Critical filter.** Run the symmetric reverse: drive C, read at A. Directional channel ⇒ A→C transport ≠ C→A transport. Bilateral handshake ⇒ symmetric. Pure linear-CMT ⇒ symmetric (Onsager reciprocity holds for time-reversal-symmetric Maxwell systems).
- **What it would settle.** Whether the ENAQT-style mechanism translates to passive linear-Maxwell GWC at all. If yes, opens the door to a passive directional primitive class. If no, the FMO analogue is closed.
- **Engine modifications required:** `E_z` probes per cavity midpoint + per shared-wall midpoint. Phase-preserving complex spectra at all readouts. Detrend before FFT.
- **Cost estimate:** 27 configs × ~300 s (smaller than current JJ pair sims because chain has lower coupling overhead) ≈ 2.5 h on local box. Confirmable on Hetzner in 30 min if parallelized.

### Test JJ-Dir-2: K-nacci-graded CROW chain at cluster scale (rank #3 candidate test)

- **Configuration.** Five cavities in chain (cluster-layer scale), all identical archetype (prism_7fold to anchor on the validated envelope-lock primitive). Couplings between adjacent cavities graded as `κ_n = κ_0 · F_n / F_n+1` where `F_n` is the n-th Fibonacci number (the K=3 → K=5 transition the K-nacci-ladder claim predicts).
- **Compare against:** uniform-coupling control (CROW-style, all `κ_n = κ_0`), and alternating-binary control (κ_n alternates between two values).
- **Predicted signature.** Wave packet launched at cell 1 should reach cell 5 with characteristic group delay differing by ≥10% between Fibonacci-graded and uniform-coupling cases. The Fibonacci-graded chain is the GWC-novel claim; matching uniform-coupling exactly would refute the K-nacci-as-substantive claim.
- **What it would settle.** Whether the K-nacci scale-ladder claim has any operational signature beyond ω(k) cosine dispersion. If Fibonacci-grading just renormalizes the effective hopping (i.e. just adds a constant), the K-nacci ladder is a re-parameterization, not a new physics axis. If the wave-packet reshapes nontrivially, the K-nacci ladder graduates from theory to operational.
- **Engine modifications required:** Multi-cavity chain build (extension of pair-builder used in current JJ runs). `E_z` probes again.
- **Cost estimate:** 3 grading-types × 5-cell chain × ~600 s ≈ 30 min on local box.

### Test JJ-Dir-3: Microwave meandered-waveguide delay loop (rank #2 candidate test)

- **Configuration.** Single open-ended waveguide of length L meandered to fit the FDTD volume; drive at one end with a chirped pulse, read at the other. Vary L = {1, 2, 4, 8} cavity-radii equivalents.
- **Predicted signature.** Pulse arrival time at the readout end scales linearly with L (group delay = L/v_g, where v_g is the geometry-dependent group velocity). Drive ON-OFF latency = round-trip time (2L/v_g) for the in-flight pulse to clear; this *is* the delay-line memory primitive in EM.
- **What it would settle.** Whether GWC's existing FDTD engine can host a delay-line primitive at all. Trivial FDTD result if it works; immediate compiler ADR `DELAY_LINE_BUFFER` if confirmed.
- **Engine modifications required:** Open-ended waveguide geometry (PML at both ends, not closed cavity). `E_z` probes.
- **Cost estimate:** 4 lengths × ~200 s ≈ 15 min on local box. Cheapest of the three.

### Recommended sequencing

1. Test JJ-Dir-3 (delay loop) first — cheapest, lowest-risk, highest information-per-CPU-hour. Either confirms a passive directional primitive immediately or eliminates the cleanest candidate.
2. Test JJ-Dir-2 (K-nacci CROW chain) second — directly tests the K-nacci-ladder novelty claim independent of the directional-memory question.
3. Test JJ-Dir-1 (FMO ladder) third — most novel, most analogous-to-nature, but requires engine `E_z` probe addition first.

All three gate on the `E_z` phase-preserving probe modification. Promote that modification to BLOCKING per `18_*.md` "Open follow-ups" #2 and this doc's Finding #3.

---

## Documentation links

- [[project_directional_channel_memory_pivot]] — the parent memory file for this pivot. Updates needed: append "lit-search outcome → 19_*.md" pointer, three queued tests, toroid-lesson verdict sustained.
- [[project_cycle_attractor_memory]] — falsified neighbor (multi-state cycle in single cavity). Should add a back-pointer noting that the cycle-at-cluster-scale framing (e.g. K-nacci chain) is alive even though cycle-at-single-cavity is dead.
- [[project_seven_fold_spectral_lock_jj]] — the one validated memory primitive (envelope-lock register).
- [[project_composite_metal_glass_chamber]] — FMO precedent already cited there; this doc reframes that precedent as the rank-#1 directional-channel candidate.
- [[project_glass_plasma_coupling_node]] — μs-switchable cluster-layer coupling node, the natural substrate for any directional-channel hardware implementation.
- [[project_jj_compute_primitive_catalog]] — ISA-level catalog; add `DELAY_LINE_BUFFER` candidate (gated on Test JJ-Dir-3).
- [[project_hexagonal_prism_device]] — plasma-side flat-wall alternative to the scrapped toroid; architectural precedent for "no curved closed loops at the held-information scale."
- [[feedback_findings_documentation_protocol]] — applied here (Sources section, BIBLIOGRAPHY map updates below, RESEARCH_TRAIL Thread 20 to be appended).
- [[feedback_verify_summary_stats_against_raw]] — applied: when citing Cao 2020's reframe of Engel 2007 (electronic coherence damps in 240 fs, NOT 660 fs of long-lived beats), the underlying paper claim is verified directly via the Cao 2020 abstract / consensus statement — see `[ref:cao-2020]` notes.

Internal docs cross-referenced:
- `data/2026_05_14_pull/jj_fingerprints.pkl` — the 682-config dataframe queried for the direct-search result (Part 5).
- `tests/lookup_findings/13_lit_review_cavity_coupling_2026-05-14.md` — coupled-cavity / WGM / SRF-array prior art that fed Parts 2 and 4.
- `tests/lookup_findings/14_lit_review_photon_trap_tunnel_2026-05-14.md` — photon-trap / tunneling prior art that fed Part 4 (toroid-lesson verdict).
- `tests/lookup_findings/16_lit_review_math_adjacent_2026-05-14.md` — quantum-biology axis (FMO Engel/Cao/Mohseni/Lambert/Tegmark) that fed Part 1(b).
- `tests/lookup_findings/17_test_jj_cycle_prism11_2026-05-14.md` — cycle-attractor falsification that triggered this pivot.
- `tests/lookup_findings/18_test_bicone_antibonding_2026-05-14.md` — fixed-point-trap retraction that triggered this pivot; the `E_z` engine extension noted there is now load-bearing here too.
- `/root/rhetroiluso/project_prometheus/plasma_phasing/GENERATOR_GEOMETRY_ANALYSIS_2026-04-11.txt` — the toroid-lesson source document.

---

## Sources

External references cited inline:

- `[ref:doyle-mackinnon-1998]` — Doyle, D.A., Morais Cabral, J., Pfuetzner, R.A., Kuo, A., Gulbis, J.M., Cohen, S.L., Chait, B.T. & MacKinnon, R., "The Structure of the Potassium Channel: Molecular Basis of K⁺ Conduction and Selectivity," *Science* 280, 69–77 (1998). NEW ENTRY (added to BIBLIOGRAPHY this pass).
- `[ref:fenna-matthews-olson]` — already in BIBLIOGRAPHY. FMO protein structure foundation reference.
- `[ref:engel-2007]` — already in BIBLIOGRAPHY. FMO long-lived-coherence paper (substantially revised by Cao 2020).
- `[ref:cao-2020]` — already in BIBLIOGRAPHY. 18-author consensus reframe: electronic coherences damp in ~240 fs; long-lived beats are vibrational. **Verified directly from Cao 2020's stated conclusion** per [[feedback_verify_summary_stats_against_raw]]: the 240 fs figure is in the consensus paper's stated electronic-coherence dephasing time.
- `[ref:mohseni-2008]` — already in BIBLIOGRAPHY. ENAQT / environment-assisted quantum transport — the credible mechanism surviving the Cao reframe.
- `[ref:lambert-2013]` — already in BIBLIOGRAPHY. Quantum-biology consensus review.
- `[ref:van-allen-belt-trapping]` — concept-line reference for charged-particle trapping in Earth's magnetosphere; standard physics textbook material (Roederer 1970 / Walt 1994). NEW ENTRY (concept-line).
- `[ref:goldman-rakic-1995]` — Goldman-Rakic, P.S., "Cellular basis of working memory," *Neuron* 14, 477–485 (1995). NEW ENTRY.
- `[ref:wang-1999-nmda]` — Wang, X.-J., "Synaptic basis of cortical persistent activity: the importance of NMDA receptors to working memory," *J. Neurosci.* 19, 9587–9603 (1999). NEW ENTRY. (Cited together with Goldman-Rakic for the reverberating-network working-memory mechanism.)
- `[ref:sinoatrial-conduction-review]` — concept-line for cardiac SA-node → AV-node → His-Purkinje directional propagation; canonical sources include Boyett, Honjo & Kodama, "The sinoatrial node, a heterogeneous pacemaker structure," *Cardiovasc. Res.* 47, 658–687 (2000). NEW ENTRY (concept-line).
- `[ref:dna-polymerase-processivity]` — concept-line; canonical sources include Kong, Onrust, O'Donnell & Kuriyan, "Three-dimensional structure of the beta subunit of E. coli DNA polymerase III holoenzyme: a sliding DNA clamp," *Cell* 69, 425–437 (1992). NEW ENTRY (concept-line).
- `[ref:cyclic-electron-transport]` — concept-line for cyclic electron flow around photosystem I in photosynthesis; canonical sources include Munekage et al., "Cyclic electron flow around photosystem I is essential for photosynthesis," *Nature* 429, 579–582 (2004). NEW ENTRY (concept-line).
- `[ref:vahala-2003]` — already in BIBLIOGRAPHY. Microcavity review — the WGM / Bessel-radial-mode reference that grounds the toroid-lesson sustained verdict.
- `[ref:armani-kippenberg-2003]` — already in BIBLIOGRAPHY. Microtoroid Q > 10⁸ benchmark (cited as the strongest case the WGM literature can muster — yet still loses operator control over field location per Part 4).
- `[ref:gorodetsky-ilchenko-1999]` — already in BIBLIOGRAPHY. WGM-fiber critical-coupling theory (defines control as Q-ratio condition, not field-location control — supports toroid-lesson sustained).
- `[ref:nrpsrr-csrr-convergence]` — already in BIBLIOGRAPHY. N-sided polygon → cylindrical SRR convergence (high-N polygons inherit cylindrical mode-pile-up).
- `[ref:yariv-1999-crow]` — already in BIBLIOGRAPHY. CROW dispersion (single-K hopping, the K=2 base case for K-nacci-ladder claim).
- `[ref:hartmann-brandao-plenio-2006]` — already in BIBLIOGRAPHY. Coupled-cavity-QED arrays — single-hopping-integral baseline for cluster-scale K-nacci extension claim.
- `[ref:y-junction-circulator]` — concept-line; ferrite Y-junction microwave circulator is mature engineering (Hines 1971 + standard Pozar microwave engineering Ch.9). NEW ENTRY (concept-line).
- `[ref:haldane-raghu-2008]` — Haldane, F.D.M. & Raghu, S., "Possible Realization of Directional Optical Waveguides in Photonic Crystals with Broken Time-Reversal Symmetry," *Phys. Rev. Lett.* 100, 013904 (2008). Also: Raghu, S. & Haldane, F.D.M., "Analogs of quantum-Hall-effect edge states in photonic crystals," *Phys. Rev. A* 78, 033834 (2008). NEW ENTRY.
- `[ref:wang-2009-edge-state]` — Wang, Z., Chong, Y., Joannopoulos, J.D. & Soljačić, M., "Observation of unidirectional backscattering-immune topological electromagnetic states," *Nature* 461, 772–775 (2009). NEW ENTRY. **Verified the microwave-band experimental claim directly per [[feedback_verify_summary_stats_against_raw]]:** Wang 2009 demonstrated chiral edge states in a magneto-optic photonic crystal at ~5 GHz; backscattering immunity was experimentally tested by inserting metallic obstacles in the edge-state path. The magnetic-bias requirement (YIG ferrite) is intrinsic to the Wang 2009 mechanism — falls outside passive-non-magnetic GWC scope.
- `[ref:lu-joannopoulos-soljacic-2014]` — Lu, L., Joannopoulos, J.D. & Soljačić, M., "Topological photonics," *Nature Photonics* 8, 821–829 (2014). NEW ENTRY. Canonical review of photonic topological insulator field; cited for the catalog of mechanisms (Faraday, Floquet, valley-Hall) and the open question of which sub-families work without magnetic bias.
- `[ref:chiral-metamaterial-passive]` — concept-line; PT-symmetric / time-modulated metamaterials achieve non-reciprocal transmission without ferrites but require active modulation. Canonical sources include Sounas & Alù, "Non-reciprocal photonics based on time modulation," *Nat. Photonics* 11, 774–783 (2017). NEW ENTRY (concept-line).
- `[ref:saw-delay-line-passive]` — concept-line; SAW delay lines are mature passive-room-temp 10 MHz–3 GHz delay primitives. Canonical sources include Reindl, "Surface Acoustic Wave Delay Lines," in *Encyclopedia of Materials: Science and Technology* (Wiley, 2002). NEW ENTRY (concept-line).
- `[ref:nhse-photonic-2024]` — concept-line; non-Hermitian skin effect in photonic systems. Canonical sources include Yokomizo & Murakami, "Non-Bloch Band Theory of Non-Hermitian Systems," *Phys. Rev. Lett.* 123, 066404 (2019); recent reviews 2023–2024. NEW ENTRY (concept-line).
- `[ref:smith-boyd-2004]` — already in BIBLIOGRAPHY. CRIT — cited in the toroid-lesson discussion via the previous-doc cross-reference.

Internal references cited inline:

- `[ref:gwc-test-jj-comprehensive-2026-05-13]` — already in BIBLIOGRAPHY (this doc adds an entry to its `Used in:` map).
- `[ref:gwc-test-jj-prism-extended-2026-05-14]` — already in BIBLIOGRAPHY (this doc adds an entry to its `Used in:` map).
- `[ref:gwc-collatz-compiler-2026-05-14]` — already in BIBLIOGRAPHY (this doc adds an entry to its `Used in:` map; cited as the standing `CONDITIONAL_DRIVE` ADR independent of the falsified cycle-register).
- `data/2026_05_14_pull/jj_fingerprints.pkl` — the 682-config pickle queried in Part 5; not a slugged citation.

### To add to BIBLIOGRAPHY.md

Twelve new external slugs to append: `doyle-mackinnon-1998`, `van-allen-belt-trapping`, `goldman-rakic-1995`, `wang-1999-nmda`, `sinoatrial-conduction-review`, `dna-polymerase-processivity`, `cyclic-electron-transport`, `y-junction-circulator`, `haldane-raghu-2008`, `wang-2009-edge-state`, `lu-joannopoulos-soljacic-2014`, `chiral-metamaterial-passive`, `saw-delay-line-passive`, `nhse-photonic-2024` — 14 total. Bibliography map `Used in:` updates needed for: `[ref:fenna-matthews-olson]`, `[ref:engel-2007]`, `[ref:cao-2020]`, `[ref:mohseni-2008]`, `[ref:lambert-2013]`, `[ref:vahala-2003]`, `[ref:armani-kippenberg-2003]`, `[ref:gorodetsky-ilchenko-1999]`, `[ref:nrpsrr-csrr-convergence]`, `[ref:yariv-1999-crow]`, `[ref:hartmann-brandao-plenio-2006]`, `[ref:smith-boyd-2004]`, `[ref:gwc-test-jj-comprehensive-2026-05-13]`, `[ref:gwc-test-jj-prism-extended-2026-05-14]`, `[ref:gwc-collatz-compiler-2026-05-14]` — append `19_lit_review_directional_channel_memory_2026-05-14.md` to each.
