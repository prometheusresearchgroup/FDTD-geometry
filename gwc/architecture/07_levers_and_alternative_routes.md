---
name: levers-and-alternative-routes
description: "Catalog of additional compute-tuning levers beyond decoherence, AND alternative architectural routes (Route A: geometric mixing at icosidodecahedron mixer; Route B: nonlinear χ⁽ᴷ⁾-mediated mixing inside cavities). Structural alignment: K-nacci order K equals nonlinear susceptibility order K — both are K-input-to-1-output maps. Biology uses both polarization (mantis shrimp, bees) and nonlinearity (cochlear amplifier, otoacoustic emissions). Captures levers discussion 2026-05-16."
metadata:
  type: architecture_alternatives_catalog
  status: DESIGN_DRAFT
  date: 2026-05-16
  authors: rhetroiluso + Claude
  parent_doc: 06_primitive_and_substrate_compute_model.md
  parent_conversation: questions.txt discussion turns 12+
---

## Status

DESIGN DRAFT — catalog document. Levers and routes here are NOT v1 architectural commitments. Doc 06 specifies the v1 compute model (decoh-multiplexed at icosidodecahedron mixer, linear regime). This document captures (a) additional levers worth knowing about, and (b) alternative architectural routes that the same K-nacci framework supports but v1 doesn't take.

Read this when designing v2+ or when asked "what other knobs are there?"

## Six additional levers beyond decoherence

Decoherence (Drude loss, plasma-phasing modulated) is the current runtime lever in doc 06. The literature surfaces six additional levers, ordered roughly by adoption cost.

### Lever 1: Polarization (TE/TM mode selection)

**Mechanism**: Photonic crystals support TE-polarized and TM-polarized mode families with distinct spectral structures (Joannopoulos et al. 2008, *Photonic Crystals: Molding the Flow of Light*, MIT Press). Drive polarization (linear / circular / elliptical) selects which family responds.

**Cost to adopt**: Zero. T-13 producer already saves Stokes parameters S0-S3 per probe. Just needs analysis script reading existing data.

**What it gives**: Up to 2× mode capacity per chamber (3 TE modes + 3 TM modes = 6 instead of 3). Circular polarization (S3 ≠ 0) gives cross-polarization coupling — modes hybridize between TE/TM, providing additional structure.

**Biology**: Widespread. Mantis shrimp have 16+ photoreceptor types including 4-6 polarization-sensitive (Marshall & Oberwinkler 1999 *Phil Trans Roy Soc B* 354:1217). Bees use sky-polarization for navigation (Wehner 2001 *J Exp Biol* 204:2589). Octopi see polarization with sharpness rivaling their (poor) color vision.

**Status**: Analysis in flight 2026-05-16 (T-19 v2 Stage 1b polarization rerun on pilot data).

### Lever 1' (catalog, speculative): Vector vortex / OAM drive

**Mechanism**: Drive each cavity with light carrying orbital angular momentum (OAM) at topological charge l matching the cavity's K-band assignment. Implementation: Laguerre-Gaussian-shaped input beams generated via spatial-light-modulator or q-plate (Allen et al. 1992 PRA 45:8185; Niv et al. 2005 Opt Lett 30:2933; Milione et al. 2011 PRL 107:053601; Cardano & Marrucci 2015 Nat Photon 9:776; Bliokh et al. 2015 Nat Photon 9:796).

**Why this might align with K-nacci**: OAM topological charge l is integer-indexed (l = 0, ±1, ±2, ...); K-nacci ladder is integer-indexed (K = 2, 3, 5, 8, 13). Two independent research streams (finding 68 polarization-compute literature survey + finding 70 K-DoF basis candidates survey) converged on OAM as the K-extension drive path. If structural alignment holds, the drive carries the K-label as OAM charge.

**Cost to adopt**: Moderate. OAM mode sorters and spiral phase plates are established silicon photonics primitives; integration with our cavity drive is engineering work. Single SLM-per-substrate may suffice if drive is shared across primitives via splitter.

**What it gives**: K-band-specific drive that matches the substrate's K-band classification, potentially unlocking K=5 and K=8 compute that current scalar drives can't reach. If the alignment holds, the K-band-OAM-charge correspondence becomes an empirically validated structural law.

**Biology**: No direct biology precedent for OAM-encoded vision is established; finding 69 reports no biology system uses OAM as a compute axis.

**Status**: **SPECULATIVE** — needs falsification test. Stage 2.5 sweep designed in finding 70: SAM-OAM hybrid 5-DoF drive vs 5-element polarization sampling (3-DoF Poincare path) on cipher v12 K=5 chambers. If SAM-OAM hybrid shows significantly higher K=5 mode-swap prevalence than 3-DoF-sampled drive, the K-DoF reading is supported. Test NOT pre-registered; awaits user direction.

### Lever 1'' (catalog, concrete): Pancharatnam-Berry geometric-phase elements

**Mechanism**: Geometric phase from polarization-state evolution around a closed path on the Poincaré sphere (Pancharatnam 1956; Berry 1984; Cohen et al. 2019 Nat Rev Phys 1:437). Implementable as passive Pancharatnam-Berry (PB) optical elements: subwavelength dielectric gratings (Niv et al. 2005), liquid-crystal layers, or photonic-crystal-integrated metasurfaces (Yu & Capasso 2014 Nat Mater 13:139). Input polarization controls accumulated geometric phase; rotation of the anisotropic resonator axis spatially rotates the local phase imparted on a structured beam.

**Cost to adopt**: Zero (passive, no electronics). Compatible with current PhC fab — subwavelength dielectric gratings or oriented anisotropic resonators at chamber wall or aperture.

**What it gives**: Runtime polarization-controlled phase axis per chamber WITHOUT B-coils or magneto-optical materials. Functionally a polarization-driven phase shifter without active electronics.

**Biology**: Cryptochrome radical-pair magnetoreception couples geometric-phase-like mechanisms (Hore & Mouritsen 2016 Annu Rev Biophys 45:299) — photoselection anisotropy effectively encodes polarization-state evolution into spin dynamics. Not an exact PB analog but a biology existence proof that geometric-phase-style mechanisms are computationally exploitable.

**Status**: **Candidate to REPLACE Lever 4 (Faraday rotation)** — adds the same polarization-tuning architectural axis at zero engineering cost (passive, no magnetic-bias requirement, no YIG substrate). v2 lever priority elevated; if polarization tuning enters the design, Lever 1'' is the lower-cost path.

### Lever 2: Free-carrier injection (silicon photonics standard)

**Mechanism**: Current-injection in silicon waveguides changes refractive index via free-carrier dispersion (Liu et al. 2004 *Nature* 427:615). Sub-ns switching at GHz bandwidth. Workhorse of modern silicon photonic modulators (Mach-Zehnder, ring resonators).

**Cost to adopt**: Comes with silicon photonics fab. If v1 deploys on silicon photonic chip, this lever is available by default.

**What it gives**: Fast intermediate-timescale lever (~ns) between plasma-phasing decoh (~μs) and per-cycle drive (~30 fs at optical). Adds a layer to the cycle-layering hierarchy.

**Biology**: No direct analog (biology doesn't switch carrier density). Closest: ion-channel kinetics shift membrane impedance on ms timescales.

**Status**: Available if silicon photonics is the v1 fab path. Not yet exploited in current architecture.

### Lever 3: Optomechanical coupling (phonons as secondary substrate)

**Mechanism**: Photonic cavities coupled to mechanical resonators; phonon modes (kHz-MHz) interact with photon modes (THz) (Kippenberg & Vahala 2008 *Science* 321:1172). Coupling strength controllable via geometric design.

**Cost to adopt**: High. Requires separate fab step for mechanical resonators + coupling structure.

**What it gives**: Phonons as a slower compute axis. Phonon coherence times are ~ms (vs picosecond photon coherence) — 10⁹× longer state retention without engineering a memory subsystem. Could serve as "memory-adjacent" if state retention ever becomes useful.

**Biology**: Cochlear basilar membrane is a mechanical-resonator-coupled-to-neural-encoding system. Frequency-tuned mechanical resonance picked up by hair cells.

**Status**: v2+ extension. Not v1 priority per no-memory commit.

### Lever 4: Magnetic field / Faraday rotation

**Mechanism**: Magnetic field rotates polarization of light through magneto-optical material (Inoue et al. 2006 *Rep Prog Phys* 69:457). Earth-field-scale fields detectable in well-designed photonic crystal structures.

**Cost to adopt**: Moderate. Add B-field coil to substrate; magneto-optical material (yttrium iron garnet — YIG, or bismuth-doped iron garnet — Bi:YIG) in some regions.

**What it gives**: Runtime polarization tuning. Lever 1 (polarization) becomes a continuous variable controlled by B-field magnitude and direction.

**Biology**: Cryptochrome radical-pair mechanism for magnetoreception in migratory birds (Hore & Mouritsen 2016 *Annu Rev Biophys* 45:299). Operates at Earth-field strength.

**Status**: v2+ extension. Adds engineering surface but biology-precedent supports it.

### Lever 5: Nonlinear regime threshold (drive amplitude as regime switch)

**Mechanism**: At drive amplitudes above the nonlinear threshold, χ² and χ³ susceptibilities of the substrate material generate new frequencies (Boyd 2008 *Nonlinear Optics* 3rd ed.). Sub-threshold: linear, modes independent. Super-threshold: four-wave mixing (FWM), sum-frequency generation (SFG), self-phase modulation (SPM), soliton formation. Threshold in silicon photonic ring resonators is ~mW — accessible.

**Cost to adopt**: Zero (just turn up drive amplitude). Engineering challenge is keeping cavity Q stable across the linear/nonlinear transition; this is solved in modern silicon photonics.

**What it gives**: Frequency-arithmetic primitives. f_A + f_B → f_sum, f_A − f_B → f_diff, 2f_A → 2f_A natively in the substrate. This is REAL arithmetic on frequencies, performed by the field's own nonlinear response.

**Biology**: Cochlear amplifier is famously nonlinear (Hudspeth 2008 *Nat Rev Neurosci* 9:530). Otoacoustic emissions (OAEs) are sounds the cochlea EMITS at sum/difference frequencies of input tones (Kemp 1978 *J Acoust Soc Am* 64:1386). Distortion-product OAEs at frequencies like 2f1−f2 are diagnostic clinical signals. Cochlear nonlinearity is what gives biology 120 dB dynamic range at low SNR — purely linear would have ~40 dB.

**Status**: v2+ exploration. Connected to Route B (see below).

### Lever 6: Reservoir engineering (designed dissipation spectrum)

**Mechanism**: Engineer the substrate's coupling to its dissipation bath to stabilize specific states (Verstraete et al. 2009 *Nature Physics* 5:633). Higher-level decoh control: instead of one scalar decoh value per cavity, design the per-frequency SHAPE of the dissipation spectrum.

**Cost to adopt**: Research-stage. Requires custom dissipation design per primitive class.

**What it gives**: Decoh becomes a function, not a scalar. Per-frequency loss profile shapes which modes survive. Implicitly happening in cavity walls + apertures already; reservoir engineering would let us *design* the loss spectrum intentionally.

**Biology**: No direct analog at the engineered-substrate level. Biology's dissipation comes from molecular friction (channel kinetics, ion-water interactions) and isn't designed but evolved.

**Status**: Research-only. Theoretically interesting; v3+ if at all.

### Lever 5' (catalog, refines Lever 5): Polarization × nonlinearity sub-lever

**Mechanism**: In nonlinear optics, the polarization configuration of input photons determines which χ^(K) processes are accessible (Boyd 2008 *Nonlinear Optics* 3rd ed.). **Type I phase matching**: input polarizations parallel. **Type II phase matching**: input polarizations orthogonal. Different phase-matching geometries produce different output frequencies and select different nonlinear product channels.

**Cost to adopt**: Zero additional engineering beyond Lever 5 itself; just don't fix the input polarization. Per finding 68, this is already partially noted in this doc's "Where polarization and nonlinearity fit together" section; Lever 5' elevates the sub-axis to explicit catalog status.

**What it gives**: Combined with Lever 1's TE/TM selection, Type I vs Type II gives **4 distinct nonlinear-product configurations per chamber** as a programming sub-axis controlled by input polarization.

**Biology**: Cochlear nonlinear distortion-product OAEs (Kemp 1978) do not isolate polarization-x-nonlinearity sub-channels; the acoustic substrate is scalar. Biology precedent is absent for this specific lever.

**Status**: Deferred-but-tracked sub-lever. Becomes explicit when Lever 5 itself is committed (v2+).

## Lever comparison table

| Lever | Timescale | Maturity | Cost to adopt | v1 priority | v1 architectural impact |
|---|---|---|---|---|---|
| Polarization | Per-cycle | Free (data exists) | Zero | **YES** | 2× mode capacity |
| Free-carrier injection | Sub-ns | Silicon-photonics standard | Comes with fab | If silicon | Fast intermediate-timescale lever |
| Optomechanical | μs-ms | Established (lab-scale) | Separate fab step | No | v2+ extension |
| Magnetic field | μs (B-coil) | Specialized | Add B-coil + YIG | No | v2+ extension |
| Nonlinear regime | Per-cycle | Established | Drive amplitude control | Defer | Route B alternative |
| Reservoir engineering | Static (designed) | Research-stage | Custom design | No | v3+ if at all |

## Routes A and B — coexisting K-nacci compute architectures (REVISED 2026-05-16)

Both routes use the same K-nacci framework but implement the recurrence at different levels. **User commit 2026-05-16: routes are non-exclusive. Both can run simultaneously on the same substrate via spatial partitioning, K-band specialization, time-multiplexing, or cascading.** No reason to pick one when both are possible.

Earlier framing of "pick one" was an oversimplification. Below: each route described independently, followed by how they coexist.

### Route A — Geometric mixing at the icosidodecahedron mixer (CURRENT v1)

K-nacci recurrence is computed by linear superposition at the icosidodecahedron mixer's vertex topology. Each cavity stays in the linear regime; the mixer's geometric structure does the K-input → 1-output summing.

- Cavity = single-mode resonator (or multi-mode via decoh selection)
- Mixer = K-input addition implemented by geometric vertex assignment
- Compute = field configurations at mixer face-center probes

This is what doc 05 + doc 06 specify. Linear, well-characterized, conservative.

### Route B — Nonlinear χ⁽ᴷ⁾-mediated mixing inside cavities (ALTERNATIVE)

K-nacci recurrence is computed by K-th-order nonlinear susceptibility within each cavity. χ⁽ᴷ⁾ takes K input photons and produces 1 output photon by energy conservation — exactly the K-input-1-output structure of the K-nacci recurrence sum.

- Cavity = nonlinear medium implementing χ⁽ᴷ⁾ for its K-band
- No mixer needed; each cavity is self-contained K-nacci compute
- Compute = output frequencies generated by nonlinear mixing inside the cavity

### The structural alignment that motivates Route B

**The K in K-nacci IS the nonlinear order K in χ⁽ᴷ⁾.** Both are "K inputs combine to produce 1 output":

| K | K-nacci recurrence | Nonlinear order | Process examples |
|---|---|---|---|
| 2 | F(n) = F(n−1) + F(n−2) | χ² | Pockels, second-harmonic generation (SHG), sum-frequency generation (SFG) |
| 3 | T(n) = T(n−1) + T(n−2) + T(n−3) | χ³ | Kerr, four-wave mixing (FWM), third-harmonic generation (THG) |
| 5 | P(n) = sum of 5 prior terms | χ⁵ | Direct χ⁵ (rare) or cascaded χ³ + χ² combinations |
| 8 | O(n) = sum of 8 prior terms | χ⁸ | Cascaded nonlinearities; effective χ⁸ |
| 13 | (13-term sum) | χ¹³ | Very high-order; only via extensive cascading |

This is not a metaphor. K-nacci's K and nonlinear optics' K are the same K. The recurrence and the susceptibility are isomorphic at the K-input-to-1-output structural level.

### Engineering accessibility per K (Route B)

| K | Material requirements | Accessibility | Notes |
|---|---|---|---|
| 2 (χ²) | Non-centrosymmetric crystal (LiNbO₃, KDP, GaAs) — NOT pure silicon (silicon is centrosymmetric → χ² = 0 in bulk) | Moderate | Strained silicon recovers χ²; III-V semiconductor integration |
| 3 (χ³) | All materials, including silicon | Easy | Silicon Kerr coefficient n₂ ≈ 4.5×10⁻¹⁸ m²/W; threshold ~mW |
| 5 (χ⁵) | Custom material or cascaded χ³ | Moderate | Cascaded processes give effective χ⁵ |
| 8 (χ⁸) | Cascaded nonlinearities | Hard | Multi-stage; alignment-sensitive |
| 13 (χ¹³) | Extensive cascading | Very hard | Practical limit; might require alternative scheme. **K=13 viability flag (per finding 70)**: NO native physical compute-basis support found in optical-photonics literature; τ_13 ≈ 1.99975 indistinguishable from the asymptotic limit 2 at 4 digits (K-nacci RG-flow). Practical compute ceiling MAY be K=8, not K=13. K=13 is NOT removed from the architecture — Reading A definition (K = recurrence depth per `[[project_meta_fibonacci_cycles]]`) remains well-defined at K=13. Flagging is sufficient; treat K=13 as a numerical extrapolation candidate rather than a guaranteed physical compute level. |

This engineering accessibility hierarchy means Route B is easiest at K=3 (silicon's native χ³) and progressively harder at higher K. Route A doesn't have this asymmetry — geometric mixing works equally well at all K.

#### K=13 viability flag — extended note (added 2026-05-16 per finding 70; partially overturned by finding 73)

Finding 70 (K-DoF basis literature survey) examined whether each K-band has a natural N-DoF photonic basis (Reading C: K = DoF count). Verdicts (photonic-substrate-bounded):
- **K=2** (2-DoF freq+intensity): SUPPORTED (trivial)
- **K=3** (3-DoF Stokes): SUPPORTED (finding 64 anchor)
- **K=5** (5-DoF SAM-OAM-HOPS+frequency): SUPPORTED_PARTIAL (composite 4+1, not native-5)
- **K=8** (8-DoF SU(3) octet): WEAKLY_SUPPORTED in photonic (Gell-Mann generators are operators on lower-dim states, not an 8-DoF photonic basis; octonions infeasible per Baez 2002 + Adams 2020 non-associativity). **Plasma K=8-native-basis STRONG FORM FALSIFIED** per findings 71+72 (cold-plasma mode count is 12 canonical / 5 mode pairs rigorous, not 8). K=8 native substrate is now OPEN — see Multi-substrate K-ladder hypothesis section below.
- **K=13** (13-DoF native basis): NOT_SUPPORTED in **photonic substrate** (max demonstrated qudit dimension d=11 photonic per Bessette 2024 time-bin). **PARTIALLY OVERTURNED at K=13 by finding 73 in atomic substrates:** Low et al. 2025 npj Quantum Information 11:113 `[ref:low-2025-13-level-baplus]` directly demonstrated d=13 in ^137Ba+ 5D_{5/2} trapped ion; Asaad et al. 2024 *Nat Commun* 15:1419 `[ref:asaad-2024-16d-sb-donor]` demonstrated d=16 in Si:^123Sb antimony donor (silicon-fab-native). K=13 is achievable in atomic substrate (Reading A), though not as native-13-DoF in Reading C (^137Ba+ d=13 is subset basis of 24-state manifold).

Reading C is companion-only; Architecture D's K-ladder remains committed to Reading A (K = recurrence depth). The K=13 viability flag **softens 2026-05-16 post finding 73** from "architectural-ceiling caution, no substrate identified" to "achievable in atomic substrate (Si:Sb donor or ^137Ba+ ion); far-future per user direction." Stage 2.5 falsification test (SAM-OAM 5-DoF drive vs 5-element 3-DoF drive on cipher v12 K=5 chambers) would still resolve Reading C at K=5.

### Route A vs B comparison

| Property | Route A (geometric mixing) | Route B (nonlinear mixing) |
|---|---|---|
| Where K-nacci computed | At mixer geometry (linear superposition) | Inside cavity (χ⁽ᴷ⁾ field-level mixing) |
| Need a mixer? | Yes (icosidodecahedron) | No — cavity is self-contained |
| Drive amplitude | Linear regime (sub-threshold) | Nonlinear regime (super-threshold) |
| Material constraint | None (any cavity material) | Specific to nonlinear order accessibility |
| Scaling to higher K | Mixer vertex count grows | Cascading complexity grows |
| Architecture complexity | Mixer + N cavities | N cavities only (collapsed mixer) |
| Empirical validation | Stage 1 partial (33.3% mode-swap prevalence) | Untested; would need nonlinear amplitude sweep |
| v1 status | COMMITTED | Alternative; v2+ exploration |

### Combined operation — four ways A and B coexist

Routes don't compete; they compose. There are four orthogonal modes of combination, all simultaneously available:

**1. Time-multiplexed within a single cavity** (drive amplitude as route selector)

Same cavity operates linearly at sub-threshold (Route A regime) and nonlinearly at super-threshold (Route B regime). Drive amplitude becomes a third programming axis alongside input pattern and decoh setting. A program can switch routes mid-computation by changing drive amplitude.

This is exactly what the cochlea does: linear frequency-place mapping at low sound levels (Route A), distortion-product generation at high sound levels (Route B). Same substrate, drive-intensity-controlled regime.

**2. Spatially partitioned across cavities** (some run A, some run B)

In a single substrate (N primitives in parallel), some primitives operate in Route A (linear, feeding into mixer) while others operate in Route B (nonlinear, self-contained). The two populations can run independently or feed each other's outputs.

This is biology: most of the basilar membrane operates linearly; specific high-amplitude regions go nonlinear; both regions coexist in the same cochlea.

**3. K-band specialized** (each K uses the easier route for its K)

| K | Natural route | Reason |
|---|---|---|
| K=2 | Route A | χ² is weak/absent in pure silicon (centrosymmetric); geometric mixing easier |
| K=3 | Route B | χ³ is silicon's native strong nonlinearity; cavity-level mixing trivial |
| K=5 | Route A | χ⁵ requires cascading; mixer geometry handles it linearly |
| K=8 | Route A | χ⁸ very hard to engineer; mixer scales gracefully |
| K=13 | Route A | χ¹³ impractical directly; mixer scales |

Letting each K-band use whichever route is cheaper for its order eliminates the engineering asymmetry. K=3 takes Route B trivially; K=2/5/8/13 take Route A via mixer. Doc 05's icosidodecahedron mixer remains the K=2/5/8/13 path; K=3 primitives become *self-contained* without using the mixer at all.

**4. Cascaded — A and B feed each other**

Output of Route A mixer can feed Route B nonlinear cavities (sum-frequency mixer output becomes a coherent input that drives χ³ further mixing). Output of Route B cavities can feed Route A mixer (cavity-level mixing produces output that the mixer geometrically sums with other primitive outputs).

This is biological too: cortical layers feed each other in cascades; primary sensory cortex (often linear) feeds secondary cortex (often nonlinear, integrative).

### Why this is biology-faithful

Cochlea isn't "Route A OR Route B." It's both, simultaneously, at all input amplitudes. Distortion products (Route B compute) coexist with frequency-place mapping (Route A compute) across the basilar membrane. The two compute paradigms collaborate rather than compete.

DPOAEs prove this: when the cochlea is doing its primary job (mapping sound to neural firing), it's ALSO emitting sum/difference frequencies. The same vibrational substrate is computing two recurrences at once.

### Disadvantages of combining (honest accounting)

1. **Engineering surface increase**: each primitive has two operating modes to characterize. Stage 2's 2a/2b/2c variants × low-amplitude vs high-amplitude expands to 6 variants per shape. Not a deal-breaker but a real cost.
2. **Cross-talk risk**: nonlinear cavities can leak distortion products into linear paths. Managed by spatial isolation, spectral filtering, or directional couplers. Engineerable.
3. **Power budget**: Route B requires higher drive power per primitive. At chip-scale with 10⁸ primitives, total power is concerning if all run Route B; mixed A/B mitigates by keeping most primitives in low-power Route A.
4. **Programming complexity**: which primitive runs which route is now a compile-time decision per primitive. Adds parameter to the operator-network specification. But this is just one more knob the compiler picks.

None of these are blocking. Combined operation is strictly more powerful than either route alone; the costs are engineering surface, not architectural conflict.

### What the substrate looks like with combined operation

A single optical-scale primitive (~20 μm at 30 THz):

- 30 chambers, some Route A (linear, feeding mixer) and some Route B (nonlinear, self-contained)
- K-band assignment determines default route (K=3 → B, others → A by default)
- Drive amplitude per chamber sets actual route (overrides default for time-multiplexing)
- Mixer geometry (icosidodecahedron) collects Route A chamber outputs AND Route B output frequencies
- Output vector is union of mixer probes and Route B cavity probes

Architectural commitments don't change at the primitive level. What changes is the *internal* state of each chamber: some operate sub-threshold, some super-threshold, dynamically per program.

## Where polarization and nonlinearity fit together

**Polarization + Linear regime + Route A**: Lever 1 doubles mode capacity by separating TE/TM. v1 candidate, currently being tested.

**Polarization + Nonlinear regime**: Polarization selects which nonlinear process activates (Boyd 2008). Type I phase matching (parallel polarizations) gives different nonlinear products than Type II (orthogonal). The polarization × nonlinearity product is a 2D programming space, not just two independent levers.

**Nonlinear regime + Route B**: Allows native frequency arithmetic. Combined with polarization control, gives a substrate with programmable nonlinear processes.

These interactions are real but increase complexity. v1 commits to linear-only; v2 might add nonlinear-regime exploration after polarization-doubled-mode-capacity is validated.

## Multi-substrate K-ladder hypothesis (REVISED 2026-05-16 post findings 71+72+73)

User commit 2026-05-16: Architecture D may span multiple physical substrates, with different K-bands implemented in different physical platforms. The K-DoF agent finding 70 reported "no native photonic 8-DoF basis identified" — but this was a literature survey of OPTICAL photonics specifically. Other substrates (atomic, possibly cavity-QED / topological-photonic) may natively support K-bands that vacuum-optical cannot.

This is **not** a fallback for K=13 falsification; it's a structural framing that the K-nacci ladder is a substrate-spanning ladder, with each K-band naturally hosted in whichever physical platform supports its DoF count cleanly. Cipher v12's dimensional regimes already implicitly suggested this (different shape classes for different regimes); we're now naming it explicitly.

**Revision 2026-05-16 (this section):** findings 71 (plasma local library audit, NONE) + 72 (plasma external literature, STRONG FORM FALSIFIED) jointly falsified the plasma-as-K=8-native-substrate hypothesis. Finding 73 (atomic K=13 external literature) substantiated the atomic-K=13 hypothesis. Substrate assignment table + plasma role + K=8-as-open-question subsection updated below to reflect these verdicts. The earlier "Why plasma is attractive for K=8 specifically" framing has been rolled back; plasma returns to its original role as decoh-control + small-footprint integration substrate.

### Substrate assignment per K-band (revised 2026-05-16 post findings 71+72+73)

| K-band | Native substrate | Status post findings 71+72+73 |
|---|---|---|
| K=2 (Fibonacci, 2-DoF) | **Optical photonics** (frequency, intensity) | Supported trivially; finding 70 |
| K=3 (Tribonacci, 3-DoF) | **Optical photonics** (Stokes vector S1, S2, S3) | Supported empirically; finding 64 polarization analysis (44.4% K=3 mode-swap prevalence under polarization-resolved analysis); finding 70 |
| K=5 (Pentanacci, 5-DoF) | **Optical photonics** (SAM-OAM hybrid HOPS + frequency, 5-DoF composite) | Partially supported, finding 70; Stage 2.5 falsification test designed (Lever 1' OAM drive); not yet committed |
| K=8 (Octonacci, 8-DoF) | **OPEN — no native substrate identified** | **NOT plasma** (findings 71 + 72 STRONG FORM FALSIFIED: canonical plasma mode count is 12; rigorous count is 5 mode pairs / 10 branches; no natural plasma classification gives 8 from a single conservation law). **NOT photonic** (finding 70 K=8 WEAKLY_SUPPORTED; SU(3) octet acts as operators on d=3 qutrit, not basis; octonions infeasible per Baez 2002). **Composite K=8.C = K=5 base + 3 plasma additions** available but artifactual at the basis level. Future direction: topological photonics, cavity-QED, exotic photonic modes (deferred — not surveyed). |
| K=13 (Tridecanacci, 13-DoF) | **Atomic-silicon (Si:^123Sb donor) OR trapped ion (^137Ba+)** | **STRUCTURALLY SUPPORTED.** Low et al. 2025 npj Quantum Information 11:113 `[ref:low-2025-13-level-baplus]` directly demonstrated d=13 single-atom qudit in ^137Ba+ 5D_{5/2} metastable manifold (SPAM > 90% per state, 30 s lifetime, protocols extend to d=25). Asaad/Yu/Vaartjes et al. 2024 Nat Commun 15:1419 `[ref:asaad-2024-16d-sb-donor]` demonstrated d=16 electron-nuclear qudit in Si:^123Sb antimony donor (> 99.8% nuclear-spin gate fidelity, **silicon-fab-native**). Honest negative: ^137Ba+ d=13 is a subset basis (13 of 24 stable Zeeman+hyperfine sublevels addressed via nonlinear Zeeman shifts), not native-13-DoF in Reading-C sense; Reading-A (K=recurrence depth) achievability is what matters and is demonstrated. Finding 73. |

### K=8 native substrate is the empirical open question (added 2026-05-16 per findings 71+72)

Findings 71 (local-library audit) and 72 (external literature survey) jointly falsified the plasma-K=8-native-basis hypothesis on the natural-N-DoF criterion (per finding 70: basis dimension N must emerge from a single physical conservation law / symmetry, not from experimenter choice of N elements from an unbounded set).

**Composite K=8.C fallback (per finding 72):** K=5 photonic base (SAM-OAM hybrid HOPS + frequency, 4+1 = 5 DoF per finding 70) plus 3 plasma control parameters (plasma density controlling ε_r, magnetic field magnitude controlling Faraday rotation / upper-hybrid resonance, plasma-decoh setting controlling Drude γ). Total 5 + 3 = 8 DoF. **Structurally constructible but artifactual at the basis level** — two independent physical principles glued together with a 3-parameter plasma control, not a single 8-D state space. Same Fibonacci-sum interpretation flagged at K=13 in finding 70 (K=13 = K=5 + K=8 composite, not primary).

**K=8 native substrate identification is now a Stage 3 fab gate** alongside the cipher v12 absolute-Hz target gap (per doc 06 §"Open methodology gaps"). Both must resolve before full primitive fab.

**Future research direction (NOT currently surveyed):**
- Topological photonics — Ozawa & Price 2019 *Rev Mod Phys* 91:015006 `[ref:ozawa-2019-topophotonics]` is on the bibliography but the photonic-Floquet / synthetic-dimension / non-Hermitian-topological subliteratures were not specifically queried for 8-DoF native bases
- Cavity-QED — coupled-cavity arrays in the strong-coupling regime
- Exotic photonic modes — Bessel beams, vortex beams beyond OAM, hyperbolic metamaterial dispersion eigenmodes

These are flagged as candidate K=8 substrate directions but require separate literature surveys not yet commissioned.

### Frustration-resolution context — why the local plasma corpus shows K=7 prevalence, not K=8 (added 2026-05-16 per finding 71 + user clarification)

Finding 71 surfaced a structural side-observation: the plasma artifacts in the Wiggleworm/Prometheus corpus exhibit prevalent K=7 geometric vocabulary (Ga-{7}-coordination resonance target, ECR 7th-harmonic, prism-attractor family {5,7,11,13}, Wang-Cappelli plasma-photonic-crystal {11}-fold structures), while K=8 is conspicuously ABSENT from the geometric vocabulary except as accidental indexing (cavity-mode count, taxonomy index, engineering survey rounding). This is gracefully resolved by recognizing two complementary ladders:

| Ladder | Indices | Meaning | Source |
|---|---|---|---|
| **K-nacci** | {2, 3, 5, 8, 13} | Formal recurrence endpoints — Fibonacci numbers indexed by Fibonacci | Architecture commit; `[[project_meta_fibonacci_cycles]]` |
| **Prime/frustration** | {5, 7, 9, 11, 13} | Operational geometric frustrations being resolved in each 3D dimensional cycle | `[[project_magic_numbers_dimensional_confirmation]]` |

Per `[[project_magic_numbers_dimensional_confirmation]]`:
- **Cycle 1 (dim 1-3)** produces nuclear magic numbers 2 / 8 / 20 from K-nacci (3D harmonic-oscillator shells, (N+1)(N+2))
- **Cycle 2+ (dim 4-6)** produces magic numbers 28 / 50 / 82 / 126 from the {7, 9, 11, 13} intruder orbitals — Fibonacci-frustrated harmonics that can't express in their home dimension and leak into the one below

So K=8 is the FORMAL endpoint of cycle-2 (Fibonacci position 6 in {1, 1, 2, 3, 5, 8, 13, ...}), but the OPERATIONAL geometric move resolving cycle-2 frustration is {7}-fold structure (the frustration being resolved between cycles 1 and 2). Both ladders are Fibonacci-related; they're two different views of the same dimensional progression — K-nacci names where the recurrence lands, prime/frustration names what geometric obstruction must be resolved to get there.

**Architectural implication:** K=8 native substrate may not have clean geometric realization until cycle-2 dimensional structure is engineered. At intermediate cycles, the prime/frustration ladder may be the *operational* vocabulary, while K-nacci remains the formal architectural anchor. This is consistent with finding 71's observation that the plasma corpus rings at K=7 (operational, cycle-2 frustration) without exhibiting any natural K=8 vocabulary (formal, awaits cycle-2 dimensional engineering).

This does NOT remove K=8 from the K-ladder; it clarifies why the K=8 native-substrate question is empirically harder than the K=2/3/5 (cycle-1 photonic) or K=13 (cycle-3 atomic) substrate questions.

### Plasma's role reconfirmed: decoh-control + small-footprint integration (NOT K=8 native compute substrate)

Findings 71+72 **falsified** the K=8-native-plasma hypothesis but **strongly reinforced** plasma's value in the GWC stack in its original architecturally-committed roles per `[[project_plasma_phasing_geometric_nudging]]` and `[[project_glass_plasma_coupling_node]]`:

1. **Decoh-control / runtime tunability** — finding 72 surveyed plasma loss mechanisms and found **4+ tunable decoh channels** (electron-neutral collisions ≈ Drude γ tunable via gas pressure + gas species; Landau damping tunable via electron-temperature and wave phase velocity; cyclotron damping tunable via magnetic field; mode-conversion damping at upper/lower hybrid resonances). Compared to Drude's single γ scalar, plasma offers a much richer decoh palette including **mode-specific damping** (Landau damps electrostatic modes only; cyclotron damps EM modes only). This is exactly what the GWC compute model wants: γ_K per K-band rather than γ_global.

2. **Small-footprint integration** — finding 72 catalogued commercial-mature microcavity-plasma fabrication: Eden Park Illumination (UIUC 1995 onward) 3 μm-500 μm cavity sizes, silicon-MEMS replica-molded, atmospheric-pressure operation, > 24 hours continuous lifetime. Eden 2003 *J. Phys. D.* 36:2869 `[ref:eden-2003-microplasma-jphysd]` silicon-MEMS microplasma arrays. Boeuf 2003 PDP review `[ref:boeuf-2003-pdp-review]` — 200-500 μm glass-walled cells, production-validated at 30M-panel scale through the 2000s, dielectric tan δ ≈ 10⁻⁴ at GHz (containment invisible to RF). Wang-Cappelli plasma photonic crystal `[ref:wang-cappelli-2016-ppc]` `[ref:wang-cappelli-2018-lattice]` — Q ≥ 5100 measured at 138.4 GHz with bandgap tunable via discharge current density. Plasma is integrable as 3-500 μm pockets inside silicon photonic structure via established silicon-MEMS / DBD / PDP-heritage processes.

3. **Glass-plasma-glass coupling node** — `[[project_glass_plasma_coupling_node]]` PDP-heritage architecture as μs-switchable coupling node — RECONFIRMED as architecturally valuable.

4. **Frequency-drive dimensional-lift drive substrate** (HYPOTHESIS, under investigation as of 2026-05-16) — see `physics/frequency_drive_dimensional_lift_hypothesis.md`. User-originated framing tied to TLT (Time Ledger Theory): a sufficiently high drive frequency on a low-dimensional substrate may *couple to* dynamics the static geometry cannot host, accessing the next 3D-cycle frustration-resolution floor. The orthodox literature names this phenomenology "synthetic dimensions" / "Floquet engineering" (Lohse 2018 4D quantum Hall in 2D optical lattice, Zilberberg 2018 photonic implementation, Ozawa & Price 2019 review); the TLT-specific reading — that the drive accesses a real dimensional structure — is novel. Plasma's natural frequency ladder (electron plasma frequency → ion plasma frequency → cyclotron frequencies under field) is tunable in the 10s GHz–THz band, precisely where this hypothesis would predict cycle-crossing thresholds for the v1 30 THz photonic substrate. The plasma layer is therefore *also* the natural test bed for whether frequency-drive dimensional lift is real. **This is HYPOTHESIS, not commit:** if validated, it adds a fourth plasma role; if falsified, the three roles above stand unchanged. Research finding 74 (in flight) does the lit pull.

The plasma layer remains in Architecture D's roadmap. It just plays the three roles originally assigned (decoh runtime modulator + small-footprint pocket integration + coupling node), not the K=8 native-basis role that was speculatively added earlier this session. The fourth dimensional-lift role is under investigation and not committed.

### Si:Sb-donor + silicon-photonics integration story (added 2026-05-16 per finding 73)

The strongest multi-substrate integration narrative emerges from finding 73's Si:^123Sb antimony-donor result:

**All on silicon.** Optical K=2 / K=3 / K=5 chambers (silicon photonics, v1 substrate) + atomic K=13 region (Si:^123Sb donor doped into same silicon wafer, addressed via electric + magnetic fields per Asaad 2024). Single chip, dual substrate role, single fab process (silicon nanoelectronic + silicon photonic, both established).

This is **substantially cleaner than trapped-ion integration** (which requires UHV trap + laser delivery + chip-trap technology, all engineering-heavy) or **rare-earth integration** (which requires sub-K cryogenic operation + photonic-crystal-resonator coupling, demonstrated only at d=4 to date).

**Cryogenic constraint.** Si:^123Sb donor d=16 demonstration requires sub-K operation (single-electron-transistor readout, microwave addressing). Silicon-photonic cryo operation is established (e.g., superconducting-nanowire single-photon detectors are routinely cryo-integrated on silicon photonic chips), but room-temperature optical compute + sub-K atomic compute in the same chip requires thermal architecture (cooling links, thermal isolation between regions). Engineering-heavy but not blocked by physics.

**Patent-strategy implication (per `[[project_patent_strategy_2026-05-14]]` revision 2026-05-16, Thread 42):** Asaad 2024 16-D Si:Sb donor is prior art at the multi-substrate-silicon-integration level. Any future GWC patent claim spanning silicon-photonics + Si:Sb-donor compute must bind to GWC's specific compute paradigm (decoh-multiplexed mode-regime + K-nacci stratification + drive-parameter ISA) to remain novel. The trio-binding requirement (per finding 68) extends to a fourth axis if multi-substrate becomes a patent claim.

### What this commits us to (and doesn't)

**Commits**:
- The plasma work `[[project_plasma_phasing_geometric_nudging]]` and `[[project_glass_plasma_coupling_node]]` remains in its **original architectural role** (decoh-control + small-footprint integration); the K=8-compute-substrate reframing earlier today has been **rolled back per findings 71+72**.
- The K=13 atomic substrate is **structurally supported** via Si:^123Sb donor (Asaad 2024) or ^137Ba+ trapped ion (Low 2025); the multi-substrate K-ladder hypothesis tightens at the K=13 line from "informational" to "structurally supported".
- The K=8 native-substrate question is now an explicit Stage-3 fab gate; v2/v3 design cannot land until K=8 substrate is identified (or composite K=8.C is accepted with its known weakness).
- The frustration-resolution context per `[[project_magic_numbers_dimensional_confirmation]]` is now load-bearing for interpreting why the K=8 substrate question is harder than K=2/3/5 (cycle-1 photonic) or K=13 (cycle-3 atomic) questions.

**Does NOT commit**:
- Architecture D v1 (30-node icosidodecahedron, optical-only) stays unchanged. Multi-substrate is the v2+ extension path. K=13 atomic is far-future per user direction.
- We don't have a K=8 native substrate. The architecture flags this honestly rather than papering over it.
- No new memory files; patent-strategy memory updated per Thread 42 consolidation.

### Composition with v1 architecture

If atomic-K=13 substrate is realized (v2+), the architecture's primitive structure (30-node icosidodecahedron, 5 K-bands × 2 signs × 3 nodes/track = 30 nodes) doesn't change. Instead:

- The 6 nodes of the K=13 band (3 Fib + 3 anti-Fib) become **atomic-silicon (Si:Sb donor) regions** or **trapped-ion regions** rather than optical chambers
- They sit alongside the 18 optical K=2/K=3/K=5 chambers + 6 OPEN K=8 chambers (substrate TBD)
- Same mixer (icosidodecahedron), same vertex assignment, same decoh-multiplexed mode-regime selection — different substrate per chamber
- Drive signals must couple to the right substrate (optical light to optical chambers; microwave or electric to donor regions; potentially photon-microwave transducers at the boundary)
- Cooling architecture must isolate sub-K atomic regions from room-T optical regions

This is biology-consistent. Cortex spans multiple substrates internally — electrical (action potentials), chemical (neurotransmitters, neuromodulators), structural (synaptic plasticity), photonic (rare reports of biophoton signaling). Each substrate hosts different compute roles. Architecture D's multi-substrate is the engineered analog.

### Open empirical questions

1. **What substrate hosts a native K=8 8-DoF basis?** Findings 71+72 falsified plasma; finding 70 falsified vacuum-optical. Topological photonics, cavity-QED, and exotic photonic modes are flagged as candidate directions but not yet surveyed. Critical open question; gates Stage 3 fab.
2. **Can the composite K=8.C (K=5 + 3-plasma-controls) be made architecturally usable** despite its artifactual nature? The falsification test in finding 72 includes K=8.C as a comparison condition; running that test would tell us if the composite has compute value even without native-8 status.
3. **Is the Si:Sb-donor + silicon-photonics integration thermal architecture realistic?** Cryogenic-sub-K atomic + room-T optical in same chip is engineering-heavy; what's the heat-leak budget?
4. **Does the prime/frustration ladder {5,7,9,11,13} have a separate architectural realization?** Finding 71's K=7 prevalence observation is consistent with cycle-2 dimensional engineering being the right framing; if so, K=8 native substrate may require cycle-2 dimensional structure, not just a mode-rich substrate.
5. **Frequency-drive dimensional lift (HYPOTHESIS, 2026-05-16)** — does sufficiently-high-frequency drive on a cycle-N substrate access cycle-(N+1) frustration-resolution regimes? If yes, the K=8 substrate question is reframed: a cycle-1 photonic substrate driven into cycle-2 regime might host K=8 dynamics without a native 8-DoF basis. See `physics/frequency_drive_dimensional_lift_hypothesis.md`. **Finding 74 lit pull LANDED 2026-05-16:**
   - **Orthodox empirical-signature corpus STRONG.** Lohse 2018 (Nature 553:55) + Zilberberg 2018 (Nature 553:59) + Balčytis 2022 (Sci. Adv. 8:eabk0468, Si CMOS at 20 GHz) directly demonstrate that periodic drive on lower-dim substrate produces higher-dim topology empirical signatures. Galiffi-Pendry 2022, Maczewsky 2017, Liu/Lustig 2023-2025 add adjacent signatures. Rigorous theoretical machinery (Goldman-Dalibard 2014) is in place.
   - **TLT real-dim-coupling interpretation has ZERO published precedent.** The post-Lohse/Zilberberg community uniformly frames the extra dim as effective/synthetic/mathematical-equivalence (Ehrhardt 2023, Hazzard-Gadway 2023, Ozawa-Price 2019). The TLT reading is novel and a white-space pocket.
   - **Stage 2.5-ter pre-registered + QUEUED on BOX-1 (refined 2026-05-16 evening).** 5-drive grid disentangling two distinct prediction axes:
     - **K-Fibonacci formal ladder** {2,3,5,8,13,21,34} — recurrence depth in K-nacci
     - **Frustration-prime operational ladder** {7,9,11,13} — 2j of cycle intruder orbital (f_{7/2}, g_{9/2}, h_{11/2}, i_{13/2})
     
     These don't align except at cycle 5 (K=34 / prime 13). Grid: A=1× (baseline) | **B=4× (non-K, non-prime control — load-bearing falsifier-of-cycle-locking)** | **C=7× (frustration prime, cycle-2 operational)** | **D=8× (K-Fibonacci, cycle-2 formal)** | E=13× (K=13 / prime 13 coincidence, cycle-3). 105 configs (3 shapes × 5 drives × 7 decoh) ~4-7 min wall on BOX-1's 8 vCPU.
     - **Primary readout:** peak rank in harmonic spectrum.
     - **Secondary readout:** **recurrence-structure analysis** — consecutive-peak-ratio in band [0.5·f_drive, 1.5·f_drive] compared to tabulated τ_K (τ_7≈1.984, τ_8≈1.992, τ_13≈1.9998), with K-specific peak-count thresholds (5/6/10 for K=7/8/13). Distinguishes ordinary χ^(K) nonlinear up-conversion (single harmonic peak) from cycle-promotion (full K-nacci recurrence-structure signature). Applied uniformly across all drives including non-K controls per intellectual-honesty discipline.
     - **7 pre-registered verdicts (V0-V6):** orthodox-only / cycle-locking-falsified; frustration-prime axis primary; K-Fibonacci axis primary; both axes load-bearing; TLT empirically supported (combined cycle-2 + cycle-3); counter-suppression; indeterminate.
     - **Mesh status (honest-noted):** C 3.6-8.3 cells/λ DEGRADED, D 3.1-7.3 DEGRADED, E 1.9-4.5 SEVERELY DEGRADED — peak-rank + recurrence-structure readouts only; magnitude readout deferred to mesh-refined re-run on positive verdict. Pre-flight Nyquist skip-and-log defensive.
     - **Queue chain on BOX-1:** jj_wall_sigma → Stage 2 → Stage 2.5-ter → T-13 full ids 0-299. Daemon PID 2780140 polling; reads producer from disk at fire time, auto-picks-up refined version. ETA Stage 2.5-ter results: <24h.
   - **Paradigm-simplification implication.** If Stage 2.5-ter is TLT-supporting, multi-substrate K-ladder collapses into **single-substrate-multi-drive** (same silicon, different drive frequencies, different cycle bands). Major v2 architectural simplification. If orthodox-only, multi-substrate claim unchanged. v1 architecture untouched either way.
   - **Three new IP threats.** Balčytis 2022 (Si CMOS synthetic dim, 20 GHz) is the strongest single-paper threat to any silicon-photonic-frequency-modulation-programming claim — same wafer process, same drive structure. Galiffi/Pendry 2022 (time-varying media review) is foundational prior art for temporal-drive programming. Lustig 2025 (non-synthetic photonic time crystal) is recent experimental anchor. Patent quartet expansion recommended: add K-nacci-quantized drive ladder as fourth bound axis if drive-frequency-dim-lift earns architectural status.

### Status

**REVISED 2026-05-16 post findings 71+72+73** per Thread 42 consolidation. Plasma role reconfirmed as decoh-control + small-footprint integration (NOT K=8 compute substrate). K=13 atomic substrate structurally supported (Si:Sb donor or ^137Ba+). K=8 native substrate is the critical open question; gates Stage 3 fab.

## Patent novelty trio (added 2026-05-16 per finding 68)

GWC's defensible novelty for polarization-as-compute lives in the TRIO:

1. **Decoherence-driven mode selection** at constant geometry (ENAQT sweet spot per finding 58_v2)
2. **Polarization-resolved mode-swap structure** (finding 64 Octahedron complementarity)
3. **K-nacci integer-K stratification** (K-band specialization per arch/05 and doc 00 Locked Decisions)

**Each component alone is occupied prior art** (per finding 68 lineage map):
- TE/TM-mode separation is photonic-crystal textbook physics (Joannopoulos et al. 2008 *Photonic Crystals: Molding the Flow of Light*, MIT Press).
- Polarization-as-multiplexing-axis is occupied by Li et al. 2022 *Light: Sci. Appl.* 11:153 — polarization-multiplexed diffractive computing encoding up to N_p hard-coded linear transformations in one network selected by input polarization combination (`[ref:li-2022-pol-d2nn]`). Closest published cousin to GWC's polarization-selection axis.
- Telecom polarization-division multiplexing (PDM) commercially deployed 15+ years; classical photonic neural network polarization multiplexing actively researched 2018-2024; LOQC polarization-encoded qubits foundational since KLM 2001; metasurface spin-orbit photonics standard since Yu-Capasso 2014.

**The combination (a × b × c) is GWC-novel.** Any future polarization-related patent claim must bind tightly to ALL THREE components. Stand-alone polarization-channel claims, polarization-multiplexing claims without decoh, or decoh-multiplexing claims without K-nacci stratification face dense prior-art rejection.

Application to patent strategy: Li 2022 added to `[[project_patent_strategy_2026-05-14]]` IP-threat inventory alongside del Hougne 2018, Tirole 2025, Wang 2019. Patents 3+4 (per `[[project_patents_filed]]`, ready but not filed) must be re-validated against the trio-binding requirement before filing.

## Biology's mode-mixing analog

Cochlear amplifier (Hudspeth 2008) is the canonical biological example of nonlinear-substrate compute. Otoacoustic emissions (OAEs) demonstrate it directly:
- Drive cochlea with two tones at f₁, f₂
- Cochlea emits sound at 2f₁ − f₂ (distortion-product OAE, DPOAE)
- This is χ³ four-wave-mixing at the basilar membrane mechanical level
- Used clinically for hearing assessment (Probst et al. 1991 *J Acoust Soc Am* 89:2027)

DPOAEs prove that biology's compute substrate (basilar membrane + outer hair cells) operates in the nonlinear regime by default. This is direct evidence that Route B is biology's actual mode. Route A's purely linear operation is the engineering simplification, not biology's choice.

For mantis shrimp + polarization: invertebrate compound eyes use polarization-sensitive photoreceptors arranged in arrays (Marshall & Oberwinkler 1999). Each receptor responds to a specific polarization direction; population vector across receptors decodes polarization angle. This is Lever 1 in biological implementation.

For bees: Wehner 2001 showed sky-light polarization patterns are mapped to navigation behavior. Position of sun (through cloud cover) is decoded from polarization of zenithal sky. Receptor array does the computation; no central processing of polarization happens separately.

## What this catalog doesn't commit us to

This document is **catalog, not commitment**. Levers and routes are surfaced for awareness, not adopted.

Current v1 commitments (per docs 05/06/00):
- Route A (geometric mixing at icosidodecahedron mixer)
- Linear regime
- Decoherence as primary runtime lever (Lever 0)
- Optical/THz target band

Probable v1 additions (under test):
- Polarization (Lever 1) — analysis in flight 2026-05-16

Active research (CURRENT STATUS):
- **Multi-substrate K-ladder hypothesis** (REVISED 2026-05-16 post findings 71+72+73) — K=2/3/5 photonic (v1 substrate, current commit); **K=8 native substrate OPEN** (plasma falsified per findings 71+72; photonics has no native 8-DoF per finding 70; composite K=8.C available but weak; future direction: topological photonics, cavity-QED, exotic photonic modes — not yet surveyed); **K=13 atomic substrate STRUCTURALLY SUPPORTED** (Si:^123Sb donor d=16 per Asaad 2024, silicon-fab-native; ^137Ba+ trapped ion d=13 per Low 2025, directly demonstrated). Plasma's role RECONFIRMED as decoh-control + small-footprint integration (per `[[project_plasma_phasing_geometric_nudging]]` + `[[project_glass_plasma_coupling_node]]`); NOT K=8 native-basis substrate. K=8 substrate identification is now an explicit Stage-3 fab gate.

Possible v2 additions (deferred):
- Free-carrier injection (Lever 2) if silicon-photonics fab path
- **Pancharatnam-Berry geometric-phase elements (Lever 1'')** — passive polarization-controlled phase axis; candidate to replace Lever 4 (Faraday rotation) at zero engineering cost (added 2026-05-16 per finding 68)
- Nonlinear regime exploration (Lever 5) + Polarization × nonlinearity sub-axis (Lever 5') — small sim after Stage 2 returns
- Optomechanical / magnetic field / reservoir engineering — long-term research

Speculative additions (catalog-only, no commitment):
- **Vector vortex / OAM drive (Lever 1')** — pending Stage 2.5 falsification test (SAM-OAM 5-DoF drive vs 5-element 3-DoF drive on cipher v12 K=5 chambers) per findings 68 + 70 cross-stream convergence

## Open questions surfaced by this catalog

1. **Polarization rerun verdict** — does TE/TM split recover K=3/K=5 passthrough? (Analysis in flight.)
2. **Nonlinear amplitude threshold for our cavities** — at what drive amplitude does Route B become active? (Small sim, can run on representative configs.)
3. **Route A vs Route B for v1** — current commit is Route A; would polarization-doubled Route A beat naive Route B? (Empirical question for v2.)
4. **Cascading χ³ for higher-K compute** — can K=5, K=8, K=13 be computed via cascaded χ³ rather than direct χ⁵/χ⁸/χ¹³? (Engineering question, deferable.)
5. **Polarization × nonlinearity interaction** — Type I vs Type II phase matching as programming axes? (v2+ research direction.)

## Sources

- Joannopoulos et al. 2008, *Photonic Crystals: Molding the Flow of Light* — TE/TM mode families in PhC
- Marshall & Oberwinkler 1999 *Phil Trans Roy Soc B* 354:1217 — mantis shrimp polarization vision
- Wehner 2001 *J Exp Biol* 204:2589 — bee polarization navigation
- Liu et al. 2004 *Nature* 427:615 — silicon free-carrier injection modulation
- Kippenberg & Vahala 2008 *Science* 321:1172 — optomechanical coupling
- Inoue et al. 2006 *Rep Prog Phys* 69:457 — magneto-optical photonic crystals
- Hore & Mouritsen 2016 *Annu Rev Biophys* 45:299 — cryptochrome magnetoreception
- Boyd 2008 *Nonlinear Optics* 3rd ed. — nonlinear susceptibilities
- Hudspeth 2008 *Nat Rev Neurosci* 9:530 — cochlear amplifier nonlinearity
- Kemp 1978 *J Acoust Soc Am* 64:1386 — otoacoustic emissions
- Probst et al. 1991 *J Acoust Soc Am* 89:2027 — DPOAE clinical diagnostics
- Verstraete et al. 2009 *Nat Physics* 5:633 — reservoir engineering

### Added 2026-05-16 (per findings 68, 69, 70)

Polarization-compute literature (Lever 1', 1'', 5', Patent novelty trio):
- Allen et al. 1992 *Phys Rev A* 45:8185 — OAM foundational [ref:allen-1992]
- Niv et al. 2005 *Opt Lett* 30:2933 — vector vortex beams via PB subwavelength gratings [ref:niv-2005]
- Milione et al. 2011 *Phys Rev Lett* 107:053601 — Higher-Order Poincare Sphere [ref:milione-2011-hops]
- Yu & Capasso 2014 *Nat Mater* 13:139 — flat optics with designer metasurfaces [ref:yu-capasso-2014]
- Bliokh et al. 2015 *Nat Photon* 9:796 — spin-orbit interactions of light review [ref:bliokh-2015]
- Cardano & Marrucci 2015 *Nat Photon* 9:776 — spin-orbit photonics [ref:cardano-marrucci-2015]
- Cohen et al. 2019 *Nat Rev Phys* 1:437 — geometric phase from Aharonov-Bohm to Pancharatnam-Berry [ref:cohen-2019-geophase]
- Pancharatnam 1956 — geometric phase foundational
- Berry 1984 — geometric phase quantum-mechanical formulation
- Li et al. 2022 *Light: Sci. Appl.* 11:153 — polarization-multiplexed D2NN [ref:li-2022-pol-d2nn] **IP-RISK FLAGGED**
- Boyd 2008 *Nonlinear Optics* 3rd ed. — Type I/II phase matching (Lever 5')

K-DoF basis literature (K=13 viability flag):
- Baez 2002 *Bull Amer Math Soc* 39:145 — octonions [ref:baez-2002-octonions]
- Bessette et al. 2024 *Nat Commun* 15:55345 — d-level time-bin QKD (max d=11) [ref:bessette-2024-dlevel-qkd]
- Reck et al. 1994 *Phys Rev Lett* 73:58 — universal multiport interferometer [ref:reck-1994-multiport]
- Clements et al. 2016 *Optica* 3:1460 — optimal multiport interferometer design [ref:clements-2016-multiport]
- Ozawa & Price 2019 *Rev Mod Phys* 91:015006 — topological photonics [ref:ozawa-2019-topophotonics]

### Added 2026-05-16 (per findings 71, 72, 73 — multi-substrate K-ladder revision)

Plasma K=8 external-literature (finding 72) — strong form falsified, small-footprint reinforced:
- Stix 1992 *Waves in Plasmas* (AIP) — canonical 12th-order plasma dispersion polynomial [ref:stix-1992-waves]
- Keppens & Goedbloed 2019 *Frontiers Astron. Space Sci.* 6:11 — rigorous 5 mode pairs / 10 branches classification [ref:keppens-2019-fresh-look]
- Sakai & Tachibana 2012 *Plasma Sources Sci. Technol.* 21:013001 — plasmas as metamaterials review [ref:sakai-tachibana-2012-plasma-metamaterials]
- Wang & Cappelli 2016 *Appl Phys Lett* 108:161101 — plasma photonic crystal bandgap device [ref:wang-cappelli-2016-ppc]
- Wang & Cappelli 2018 — PPC lattice resonance Q ≥ 5100 at 138.4 GHz [ref:wang-cappelli-2018-lattice]
- Boeuf 2003 *J Phys D: Appl Phys* 36:R53 — plasma display panel physics review (PDP heritage 30M-panel production validation) [ref:boeuf-2003-pdp-review]
- Eden & Park 2005 *Plasma Phys Control Fusion* 47:B83 — microcavity plasma devices and arrays [ref:eden-park-microcavity-uiuc]
- Kim, Park, Eden 2022 *Plasma Process Polym* 19:e2200075 — commercialization of microcavity plasma [ref:kim-2022-microcavity-commercial]
- Eden et al. 2003 *J Phys D: Appl Phys* 36:2869 — silicon-MEMS microplasma arrays [ref:eden-2003-microplasma-jphysd]
- Bernstein 1958 *Phys Rev* 109:10 / Malaspina et al. 2021 *Astron Astrophys* 650:A97 — Bernstein wave harmonics [ref:bernstein-modes-aanda-2021]
- Singh & Negi 2018 — dyonic quaternionic plasma 8-equation formulation (speculative; requires unobserved monopoles) [ref:singh-2018-dyonic-quaternionic]
- Wikipedia: Waves in plasmas / Polariton / Surface plasmon polariton / Eightfold way / Landau damping (accessed 2026-05-16) [ref:wiki-waves-in-plasmas-2026] [ref:wiki-polariton-2026] [ref:wiki-spp-2026] [ref:wiki-eightfold-way-2026] [ref:wiki-landau-damping-2026]
- Frontiers Phys 2020 qutrit/Gell-Mann survey [ref:qutrit-survey-2020-frontiers]; Vergyris et al. 2020 *npj Quantum Inf* 6:10 silicon-chip 3D entanglement [ref:nature-3d-entanglement-silicon-2020]; CERN Yellow Reports Landau damping [ref:herr-landau-damping]; MSU microhollow-cathode silicon-MEMS [ref:microplasma-msu]

Atomic K=13 external literature (finding 73) — structurally supported:
- Low et al. 2025 *npj Quantum Information* 11:113 (originally arXiv 2306.03340) — direct d=13 demonstration in ^137Ba+ 5D_{5/2} [ref:low-2025-13-level-baplus]
- Asaad/Yu/Vaartjes et al. 2024 *Nat Commun* 15:1419 (originally arXiv 2306.07453) — d=16 Si:^123Sb antimony donor electronuclear qudit [ref:asaad-2024-16d-sb-donor]
- Ringbauer et al. 2022 *Nat Phys* 18:1053 — universal qudit quantum processor (d=7 trapped ion) [ref:ringbauer-2022-d7-qudit]
- Kindem et al. 2020 *Nature* 580:201 — ^171Yb^3+ in YVO_4 nanophotonic cavity [ref:kindem-2020-yb171-yvo4]
- Hrmo et al. 2023 *Nat Commun* 14:2242 — native qudit entanglement [ref:hrmo-2023-native-qudit-ent]
- Aksenov et al. 2024 — ^171Yb+ multiqudit processor [ref:aksenov-2024-yb171-multiqudit]
- Kandala et al. 2025 — QFT on ^173Yb(trensal) molecular qudit [ref:kandala-2025-qudit-fourier-ybtren]
- Sankaran et al. 2021 *PRX Quantum* 2:010312 — universal QC via rare-earth electronuclear wavefunctions [ref:sankaran-2021-prx-electronuclear]
- Steck Cs D-line data [ref:steck-cs-dline-data]; Cs 6D_{5/2} hyperfine [ref:cs-6d52-hfs-measurement]; ^167Er^3+ in CaWO_4 [ref:erbium-cawo4-2026]

Biology polarization (cross-cited for Lever 1'' biology context):
- Hore & Mouritsen 2016 *Annu Rev Biophys* 45:299 — cryptochrome radical-pair mechanism (already cited above; expanded in finding 69)

## Cross-references to memory

- `[[project_gwc_nature_information_paradigm]]` — foundational paradigm
- `[[project_harmonic_compute_paradigm_clean_room]]` — analog-purity constraint
- `[[project_biology_as_compiler_template]]` — biology compiler patterns
- `[[project_drive_comb_subtraction_t18a_reversal]]` — drive-comb-subtraction enables polarization-resolved peak detection
- `[[project_meta_fibonacci_cycles]]` — K-nacci recurrence math (where K = nonlinear order is derived)
- `[[project_completion_latch_primitive]]` — adjacent memory primitive discussion
- `[[project_glass_plasma_coupling_node]]` — plasma phasing as Lever 0 runtime decoh; reconfirmed 2026-05-16 as decoh-control + small-footprint integration role
- `[[project_plasma_phasing_geometric_nudging]]` — plasma as runtime decoh substrate; reconfirmed 2026-05-16 (NOT K=8 native compute substrate per findings 71+72)
- `[[project_magic_numbers_dimensional_confirmation]]` — frustration-resolution context (K-nacci formal endpoints {2,3,5,8,13} vs prime/frustration operational vocabulary {5,7,9,11,13}); cycle-1/cycle-2 dimensional engineering distinction added 2026-05-16
- `[[project_prism_chebyshev_attractor]]` — prism family {5,7,11,13} over-represents 2·cos(2π/N); cited in finding 71 K=7 prevalence observation
- `[[project_patent_strategy_2026-05-14]]` — IP threats catalogued; updated 2026-05-16 with Low 2025 + Asaad 2024 atomic-K=13 prior art
