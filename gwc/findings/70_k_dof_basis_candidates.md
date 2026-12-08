---
name: 70-k-dof-basis-candidates
description: "Literature survey of candidate physical/mathematical N-DoF photonic bases for the K-nacci ladder's K=5, K=8, K=13 compute channels. Hypothesis under test: K in K-nacci corresponds to the number of degrees of freedom in the compute basis at each ladder level (K=2 → 2-DoF frequency/intensity; K=3 → 3-DoF Stokes polarization, finding 64 supports). For K=5: best candidate is SAM-OAM hybrid Poincare-sphere with frequency (5 DoF natural: 2 SAM + 2 OAM-subspace-on-HOPS + 1 frequency), backed by ~9893-citation Allen 1992 PRA OAM foundation, Milione 2011 HOPS framework, and Nagali ququart experiment (4-DoF measured, 5th = frequency or radial-LG-index extension). Falsification: 4-DoF ququart matches K-pattern only up to K=4 (no Fibonacci K=4); K=5 needs a non-trivially-5-DoF basis. Most rigorous: 4D-SAM-OAM-hyperspace + 1 radial Laguerre-Gauss index, all measured (Larocque 2019 group). For K=8: leading candidates are (a) SU(3) octet (8 Gell-Mann generators — mathematically natural but lacking direct photonic 8-DoF natural manifestation; SU(3) implementations exist via qutrits + unitary processing but these are not 8-DoF bases of photons), (b) HOPS at higher orders (geometric, but degenerate with K=5 extension via OAM index increment, not structurally 8-DoF), (c) octonions (Cayley algebra; mathematically clean but no photonic experimental implementation found). Most empirically grounded K=8 candidate: 8-mode universal multiport interferometer (Reck-Clements; ~64-photon Hilbert space at d=8; Lu et al. 8-level frequency-bin entanglement from SiN microring) — but this is a 'we picked 8 modes' choice, not nature's 8-DoF. For K=13: no clean natural 13-DoF basis found in literature; closest is 13-dim time-bin MUB demonstration (Bessette et al. 2024 d=11 max). Recommendation: NO natural N-DoF basis for K=13; this is the strongest falsifier of the hypothesis. Note that frequency-bin and time-bin scale arbitrarily and so are NOT N-DoF natural bases — they are 'we pick N modes' constructions. The DoF-count-equals-K hypothesis is SUPPORTED for K=2 and K=3 (frequency/intensity, Stokes/polarization), PARTIALLY SUPPORTED for K=5 via SAM-OAM-extended basis (engineerable, but is the 5-DoF count 'natural' or '4-DoF ququart + 1 frequency conjoined'?), WEAKLY SUPPORTED for K=8 (SU(3)-via-Gell-Mann is mathematically clean but no photonic 8-DoF native basis; octonions infeasible per Adams 2020), FALSIFIED for K=13 (no candidate identified in literature). Strong alternative interpretation: K-nacci K may NOT equal DoF count; it may equal recurrence depth (number of prior terms summed). Cipher v12 / Architecture D currently treats it as recurrence depth, not basis-DoF. The DoF-equals-K reading is a fresh hypothesis surfaced by polarization-Stokes alignment for K=3; testing whether it generalizes requires identifying K=5 and K=8 native photonic bases. Falsifying experiment design: T-19-style mode-selection sweep using (a) SAM-OAM hybrid 5-DoF input drive vs (b) random 5-element selection over the same modal alphabet, and compare K=5 mode-swap prevalence."
metadata:
  type: literature_survey
  status: SUPPORTED_PARTIAL
  date: 2026-05-16
  authors: rhetroiluso + Claude
  supersedes: null
  related_findings:
    - 64_t19_v2_stage1b_polarization_resolved
  related_architecture:
    - 00_state_of_architecture
    - 07_levers_and_alternative_routes
  verdict_K2_2DoF_hypothesis: SUPPORTED (frequency + intensity; well-established)
  verdict_K3_3DoF_hypothesis: SUPPORTED (Stokes S1/S2/S3 per finding 64)
  verdict_K5_5DoF_hypothesis: SUPPORTED_PARTIAL (SAM-OAM-frequency hybrid is engineerable; the "5-ness" is composite)
  verdict_K8_8DoF_hypothesis: WEAKLY_SUPPORTED (SU(3) mathematically clean; no native photonic 8-DoF basis identified)
  verdict_K13_13DoF_hypothesis: NOT_SUPPORTED (no candidate identified; max demonstrated qudit d=11 time-bin)
  recommendation: PRIMARY-K=5-test-via-SAM-OAM-hybrid; K=13-most-likely-falsifier
---

## Scope

Literature survey to evaluate the hypothesis that the K in the K-nacci recurrence (K_2=Fibonacci, K_3=Tribonacci, K_5=Pentanacci, K_8=Octonacci, K_13=Tridecanacci) corresponds to the number of degrees of freedom in the photonic compute basis. The hypothesis was articulated in conversation 2026-05-16; partial empirical support exists from finding 64 (polarization-resolved Stokes for K=3).

**In scope.** Photonic / optical literature candidates for natural N-DoF bases at N ∈ {5, 8, 13}. WebSearch-based literature pull; specific experimental measurements where available.

**Out of scope.** Biology polarization (separate agent), optical-compute prior art for polarization-only (separate agent), new GWC architecture commitments (catalog only).

## Reproducibility table

| Parameter | Value | Source |
|---|---|---|
| Survey date | 2026-05-16 | this finding |
| Search tool | WebSearch (Anthropic Claude harness) | this session |
| Number of search queries issued | 18 | this session |
| Context input | architecture/00, architecture/07, findings/64, physics/knacci_rg_flow | listed in metadata.related_* |
| Output finding doc | this file | this finding |
| BIBLIOGRAPHY append | tests/lookup_findings/BIBLIOGRAPHY.md (Journal papers section) | this finding |
| Cited slugs introduced | 6 new slugs (Allen 1992, Milione 2011, Nagali 2010, Reck 1994, Clements 2016, Yuan 2018 frequency synthetic) | this finding |
| Empirical viability criterion | "measured in lab; mode purity / channel capacity / error rate reported" | this finding |
| Natural-vs-ad-hoc criterion | "basis emerges from a physical conservation law (energy, momentum, angular momentum) vs being a chosen index over an unbounded set" | this finding |

## Method - definitions

**Natural N-DoF basis.** A photonic basis whose dimension equals N because of an underlying physical conservation law / symmetry, not because the experimenter chose N elements out of an unbounded set. Example: Stokes (S1, S2, S3) is a natural 3-DoF basis because polarization is irreducibly 3-D once intensity is normalized (Poincare sphere). Counter-example: 8-bin frequency-bin qudit is NOT a natural 8-DoF basis — you could pick 5 or 20 instead; the basis is unbounded.

**Engineerable photonic.** Lab-demonstrated at silicon-photonics / integrated-photonics scale, ideally with reported mode purity and crosstalk numbers.

**Biology supported.** Has a biological-system precedent (vision, neural compute, otoacoustic, etc.). Per project_biology_as_compiler_template, biology-supported candidates are higher priority.

## K=2 (verification only) - 2-DoF natural basis

**Architectural claim.** K=2 → (frequency, intensity) per architectural commit. This is well-established Maxwell-equation / Fourier-optics 2-DoF (amplitude and frequency for a single-mode beam).

**Status.** Trivially supported. No literature search needed beyond confirmation.

## K=3 (anchoring) - 3-DoF Stokes polarization basis

**Architectural claim.** K=3 → Stokes vector (S1, S2, S3) per finding 64.

**Empirical support.** Finding 64 demonstrates K=3 mode-swap prevalence lifts 11% → 44% (4x) under polarization-resolved auto-axis analysis vs Stage 1 unpolarized. Polarization is a physical 3-DoF basis (the Poincare sphere is 2-sphere parameterized by 3 numbers S1, S2, S3 normalized by S0).

**Status.** SUPPORTED for the K-nacci-K-equals-DoF hypothesis. Anchor for the survey.

**Biology support.** Mantis shrimp polarization receptors (Marshall & Oberwinkler 1999 Phil Trans Roy Soc B 354:1217), bee sky-polarization navigation (Wehner 2001 J Exp Biol 204:2589). Both biology compute substrates use 3-D polarization basis.

## K=5 - candidate 5-DoF natural bases

### Candidate K=5.1: SAM + OAM hybrid Poincare sphere (HOPS) + frequency

**Mechanism.** Spin angular momentum (SAM, 2 states circular polarization L/R) combined with orbital angular momentum (OAM, integer-indexed but bounded if topological-charge ±1 / ±2 are taken) on a Higher-Order Poincare Sphere (HOPS; Milione 2011 PRL 107:053601). Adding frequency as the 5th DoF gives a candidate 5-DoF basis.

**Empirical viability.** STRONGEST K=5 candidate. Allen 1992 PRA 45:8185 (9893 citations) established OAM as a discrete photonic DoF. Milione 2011 introduced the HOPS framework that combines SAM and OAM in a 4D-parameter geometric representation. Nagali et al. 2010 (cited as "Experimental generation of single-photon hybrid ququarts based on polarization-orbital angular momentum encoding") demonstrated ququart (d=4) preparation and measurement in five MUBs.

**Naturalness of the 5-DoF count.** PARTIAL. The 4-DoF ququart (SAM × OAM=±l for fixed |l|) is natural in the sense that it emerges from spin-orbit-coupling of a structured photon. The 5th DoF (frequency) is independent. So the 5-DoF basis is "4-DoF ququart conjoined with 1-DoF frequency" — not a single physical principle giving 5, but two independent principles factoring as 4+1.

**Alternative 5-DoF readings.**
- 5 radial Laguerre-Gauss indices (Bouchard et al. R-index 2025 arXiv 2508.12973) — but this is "we picked 5", not natural.
- 3-DoF Stokes + 2 OAM-charge states = 5 — natural if OAM is restricted to ±1 (smallest nontrivial); but |l|=2,3,... are also natural so this is ad-hoc-bounded.

**Biology support.** Indirect. No biology system is known to use 5-DoF photon encoding. Mantis shrimp uses 3-D polarization. No biology OAM analog is established.

**Engineerable.** YES. Silicon photonics + q-plates can prepare SAM-OAM hybrid states (Cardano & Marrucci 2015 Nat Photon 9:776 review). Fiber-based 5-D OAM MUB demonstrated by Yin et al. with fidelity 0.796 ± 0.066 over a complete 5-D MUB set (Nature Communications 2023 14:79xx).

### Candidate K=5.2: 5-dimensional time-bin / frequency-bin qudit

**Mechanism.** Photon in superposition of 5 time bins or 5 frequency bins, generated by integrated quantum light source (LiNbO3 microring, SiN microring).

**Empirical viability.** Demonstrated. Bessette et al. 2024 Nature Communications 15:55345 (d-level time-bin QKD up to d=11). Frequency-bin entanglement of d=5 at telecom wavelengths via electro-optic phase modulators.

**Naturalness of the 5-DoF count.** FAIL. Time and frequency bins are unbounded; you could pick 5, 8, 13, or 100. The "5" is not from a physical conservation law. This is "we picked 5", not natural-5.

**Biology support.** None.

**Engineerable.** YES. Industrial-grade silicon photonics; bin-encoding is the workhorse of telecom WDM.

### Candidate K=5.3: 5 Hermite-Gauss / Laguerre-Gauss spatial mode indices

**Mechanism.** Pick 5 mode indices from the infinite HG_{m,n} or LG_{p,l} basis.

**Empirical viability.** Easily demonstrated (programmable SLM, photonic mode sorters). 56 OAM modes + 4 LP modes in photonic crystal fiber design (Sci Direct 2020). Channel capacity in OAM mode-division multiplexing reaches 64 Tbit/s (combining 8 LP/OAM modes, 2 polarizations, 32 wavelengths).

**Naturalness of the 5-DoF count.** FAIL. Same issue — pick 5 out of infinite basis. Not natural.

**Biology support.** None directly.

**Engineerable.** YES.

### Recommendation K=5

**Primary candidate: K=5.1 SAM-OAM-HOPS + frequency hybrid.** The 4-DoF SAM-OAM ququart is natural (spin-orbit coupling of structured photons is a single physical principle giving exactly 4 DoF when OAM is restricted to ±l for one |l|). Frequency as the 5th DoF is independent but trivially adds 1. Total 5-DoF basis is the most "natural" reading of K=5.

**Falsification path.** If our cipher v12 K=5 chambers do NOT preferentially respond to SAM-OAM structured drives (vs unstructured 5-channel WDM), then the SAM-OAM-as-K=5-basis interpretation fails. Stage 2 PhC sim with 5-mode SAM-OAM hybrid drives compared against 5-channel frequency-bin drives would distinguish: mode-swap prevalence under SAM-OAM should exceed mode-swap prevalence under frequency-bin if the SAM-OAM 5-DoF basis is the K=5 native compute substrate.

## K=8 - candidate 8-DoF natural bases

### Candidate K=8.1: SU(3) octet (8 Gell-Mann generators)

**Mechanism.** SU(3) Lie algebra has 8 generators (Gell-Mann matrices λ_1...λ_8). This is the symmetry group of color in QCD and the "eightfold way" in particle physics (Gell-Mann-Ne'eman 1961).

**Empirical viability.** Mathematically rigorous. NOT directly implemented in photonics as a native 8-DoF basis. SU(3) operations on qutrits (d=3 photons or atoms) are demonstrated, but a qutrit is a 3-D state, not an 8-D state; the 8 generators describe operations on the qutrit, not the basis of states. This is a fundamental category distinction: SU(3) generators are operators, Gell-Mann's eightfold-way octet is a representation of SU(3) acting on baryons / mesons — neither is an 8-DoF photonic basis.

**Naturalness of the 8-DoF count.** AMBIGUOUS. SU(3) is mathematically a clean 8-D algebra. But there is no photonic state that is irreducibly 8-D because of SU(3). Photonic states can be qutrits (d=3), and SU(3) gates can act on them, but qutrit + SU(3) is not the same as an 8-DoF state.

**Biology support.** None.

**Engineerable.** SU(3) gates on photonic qutrits — yes (path/polarization/OAM qutrits). 8-DoF SU(3)-derived basis — no clean implementation.

### Candidate K=8.2: Octonions / Cayley algebra (8-dim non-associative)

**Mechanism.** Cayley 1845 octonions are an 8-dimensional non-associative number system. Mathematically beautiful (related to E_7, E_8 exceptional Lie groups, 24-cell symmetry).

**Empirical viability.** MINIMAL. No fully-octonionic computer has been built. Adams et al. 2020 ("Quaternionic and Octonionic Frameworks for Quantum Computation") establishes that non-associativity yields path-dependent evolution and ambiguous adjoints, making a true octonionic photonic system infeasible. Hybrid quaternionic-octonionic architectures are theoretically possible but unbuilt.

**Naturalness of the 8-DoF count.** STRUCTURAL but not physically realized. Octonions have 8 dimensions by Cayley-Dickson construction (R → C → H → O), each doubling.

**Biology support.** None.

**Engineerable.** NO at present. Effective octonionic operations could in principle be cascaded from quaternionic (4-D) operations, but no photonic platform implements octonion algebra natively.

### Candidate K=8.3: 8-mode universal multiport interferometer

**Mechanism.** Reck 1994 (PRL 73:58) and Clements 2016 (Optica 3:1460) decompositions for universal N×N unitary on N photonic modes. An 8-mode universal interferometer = 28 Mach-Zehnder interferometers + phase shifters.

**Empirical viability.** Demonstrated. Clements 6-mode device used 15 MZIs + 30 thermo-optic phase shifters. 8-mode extensions are straightforward in silicon photonics.

**Naturalness of the 8-DoF count.** FAIL. Same issue as K=5.2/K=5.3 — pick N=8 by experimental choice, not physical necessity.

**Biology support.** None.

**Engineerable.** YES.

### Candidate K=8.4: 8-level frequency-bin qudit

**Mechanism.** d=8 frequency-bin entanglement demonstrated from SiN microring (Imany 2018 et seq.). 64-dim Hilbert space when entangled with another photon.

**Empirical viability.** Demonstrated.

**Naturalness of the 8-DoF count.** FAIL. Same issue.

**Biology support.** None.

**Engineerable.** YES.

### Recommendation K=8

**No clean K=8 native 8-DoF photonic basis found in the literature.** The strongest mathematically-natural candidate is SU(3) octet (K=8.1), but it does not manifest as a photonic 8-DoF state basis — it manifests as the structure of operations on lower-dimensional states. The strongest empirically-realized candidates (8-mode interferometer, 8-bin qudit) are ad-hoc choices of N, not natural 8-DoF.

**Honest read.** The K=8 line of the hypothesis is WEAKLY SUPPORTED. Either:
- The K-nacci K is not literally a DoF count (alternative interpretation, see "Strong alternative" below), OR
- The K=8 photonic basis is a composite of smaller-DoF bases (e.g., 4-DoF ququart × 2-fold something) that we have not yet identified, OR
- The K=8 native basis exists in nature but has not been described in current optical-physics literature.

**Falsification path.** Build an 8-DoF substrate by combining SAM (2) + OAM-on-HOPS (2 charge directions for one |l|) + 2 spatial mode indices (HG_00 vs HG_01) + 2 frequencies. Compare K=8 mode-swap prevalence under this 8-DoF drive vs 8-channel frequency-bin drive. If they're indistinguishable, "8" is not naturally a DoF count for K=8.

## K=13 - candidate 13-DoF natural bases

### Candidate K=13.1: 13-element discrete basis from a physical group

**Mechanism candidates explored.**
- Conjugacy classes of small Lie groups: SU(N) has N²-1 generators; SU(4) has 15, SO(5) has 10. No clean 13.
- Cuboctahedral group: 24 elements, decomposes into 5 irreps; not 13.
- 13 nearest neighbors of HCP lattice (12 + 1 self): natural geometry but not a *basis*.
- 13 face-types in 24-cell / 600-cell projection: no canonical 13.

**Empirical viability.** No natural 13-DoF basis identified in the optics literature. The closest demonstrated qudit dimension is d=11 time-bin (Bessette et al. 2024 d-level QKD).

**Naturalness of the 13-DoF count.** NOT IDENTIFIED.

**Biology support.** None.

**Engineerable.** Time-bin or frequency-bin d=13 is engineerable but unnatural. No physical 13-DoF native basis exists in photonics.

### Candidate K=13.2: Composite 5 + 8 basis

**Mechanism.** Combine the K=5 basis (SAM-OAM-frequency 5-DoF) with the K=8 basis (whatever it is). 5 + 8 = 13. This is mathematically consistent with the Fibonacci property F(K)=F(K-1)+F(K-2) but is suspicious because it embeds 13 as a sum, not a primary basis.

**Empirical viability.** Trivially constructible but not a "single physical principle" basis.

**Naturalness of the 13-DoF count.** STRUCTURAL via Fibonacci sum, but artifactual.

**Biology support.** None.

**Engineerable.** YES, but vacuously.

### Recommendation K=13

**No native 13-DoF photonic basis identified in the literature.** This is the strongest falsifier of the DoF-equals-K hypothesis. Either:
- K=13 will never have a natural basis (the hypothesis fails at K=13), OR
- K=13 lives in a composite space (5 + 8) that is consistent with Fibonacci but artifactual at the basis level, OR
- The architectural commit to a 5-level K-ladder ending at K=13 is the wrong projection — maybe K=8 is the practical ceiling and K=13 is a numerical extrapolation, not a physical compute level.

This third option matches the conversation context: project_meta_fibonacci_cycles and physics/knacci_rg_flow.md predict τ_K → 2 asymptotically; K=13 already gives τ ≈ 1.99975, indistinguishable from 2 at 4 digits. K=21, K=34 give τ ≈ 2 to 15+ digits. So K=13 may be a numerical limit, not a physical one — meaning the architecture's K-ladder is well-defined up to K=8, and K=13 is bookkeeping.

## On the user-suggested research targets

### "Frequency rotation"

**Literature mapping.**
- Spectral phase modulation (chirp): Cundiff & Weiner (Nature Photonics reviews); fractional-Fourier-transform photonics (Cuadrado-Laborde 2017 Optica).
- Bloch oscillations in synthetic frequency dimensions: Bersch et al. 2009 / Yuan-Fan 2018 PRA / Bell 2021 frequency-Bloch in fiber loop.
- Wannier-Stark photonic ladders: Pertsch et al. 1999 PRL; demonstrated in photonic waveguide arrays + frequency lattices.
- Floquet engineering of synthetic frequency dimension: Rechtsman et al. 2013 Nature; widely demonstrated in photonic waveguide arrays.

**Dimensionality.** "Frequency rotation" has multiple legitimate readings. As Bloch oscillation in synthetic frequency dimension: produces a 1D ladder of modes with equidistant eigenvalues, dimensionality bounded only by modulation depth (typically 10-100 modes accessible). As spectral phase modulation / chirp: continuous parameter, not a discrete DoF count. As Floquet band engineering: produces 2D synthetic spaces (frequency × time), with bands of any width.

**Relevance to K-nacci.** Frequency rotation is a well-established compute primitive in photonics; it could implement K-nacci recurrence as a frequency-domain shift operator. But it is not a natural N-DoF basis for any specific K.

### "Structural phasing"

**Literature mapping.**
- Pancharatnam-Berry geometric phase (Pancharatnam 1956, Berry 1984): cyclic polarization-state changes generate a geometric phase. Cohen 2019 Nat Rev Phys review.
- Aharonov-Bohm in photonics: Hafezi 2011 et seq. Demonstrated in ring resonator lattices.
- Topological photonic invariants: Chern number (broken time-reversal), Z2 (time-reversal), higher Chern numbers in higher-dim synthetic spaces (Ozawa & Price 2019 Rev Mod Phys 91:015006).

**Dimensionality.** PB geometric phase adds a 1-DoF coordinate (cyclic phase) to a base polarization state — total 4-DoF (Stokes 3 + PB 1) if PB phase is independent. Topological invariants are integers labeling whole bands, not basis dimensions — Chern number is 1 integer per band.

**Relevance to K-nacci.** "Structural phasing" is the closest literature match for what a user-suggested architectural primitive might be: a geometric/topological phase that adds a discrete DoF to the polarization basis. If this gives 3 (Stokes) + 1 (PB phase) = 4 DoF, then K=4 should exist as a compute level — but K=4 is not in the K-nacci Fibonacci index. This is suggestive: the natural-DoF count for "Stokes + structural phasing" is 4, which the K-nacci ladder skips.

**Honest read.** Both "frequency rotation" and "structural phasing" are real photonic primitives. Neither cleanly furnishes a 5-DoF, 8-DoF, or 13-DoF natural basis. They are compute *operations*, not basis-providing *structures*.

## Strong alternative interpretation - K may not equal DoF

The literature survey surfaces a clean alternative interpretation that the K-nacci K is NOT a DoF count. Three readings consistent with the empirical evidence:

**Reading A: K = recurrence depth (Architecture D current).** K-nacci K is the number of prior terms summed in the recurrence: F(n) = sum_{i=1}^{K} F(n-i). This is what cipher v12 / architecture D treats as fundamental. Under this reading, K=2 (Fibonacci) recurrence works on ANY 2-DoF basis; K=3 works on any 3-DoF basis; etc. The basis DoF is a chosen substrate, not a function of K.

**Reading B: K = compute order in nonlinear susceptibility (architecture/07 Route B).** K-nacci K = chi^(K) order. This is the K-input-to-1-output structural identity from architecture/07 §"Routes A and B". K=2 → chi^2 (SHG, SFG); K=3 → chi^3 (Kerr, FWM); etc. Under this reading, the basis can be 1-DoF (just frequency) and the K is the multiplication order.

**Reading C: K = DoF count (hypothesis under test).** This is the hypothesis surfaced in conversation 2026-05-16. Supported for K=2 and K=3; partially for K=5; weakly for K=8; not supported for K=13.

**Honest read.** Readings A and B are well-established architecturally. Reading C is a newer hypothesis that has a clean fit only for K=2 and K=3, with progressively weaker fits at higher K. The hypothesis may be a coincidence at low K (DoF counts of natural photonic bases happen to be 2 and 3, which are the first two Fibonacci numbers ≥ 2) rather than a structural law.

**Recommendation.** Do NOT commit Architecture D to Reading C. Use it as a *companion* hypothesis that motivates polarization-as-K=3-axis (already in flight per finding 64) and SAM-OAM-as-K=5-axis (testable in Stage 2 if extended). Reading A remains the architectural commit. Reading B is acknowledged as the Route-B alternative.

## Falsifiability - distinguishing K=5 5-DoF vs 5-element-in-3-DoF

The critical falsification question: does the K=5 K-nacci recurrence require a 5-DoF basis, or can it operate within the 3-DoF polarization basis with 5 elements (5 polarization states sampled on the Poincare sphere)?

**Test design.** T-19-style mode-selection sweep using two drive types:
- **Drive A (5-DoF native).** SAM-OAM-frequency hybrid drive: each of 5 input channels uses a distinct (SAM, OAM, frequency) triplet that exhausts a 5-DoF basis with no two channels sharing the same DoF coordinate. Implementation: 5 q-plate-encoded ququart channels at 5 frequencies.
- **Drive B (5-element in 3-DoF).** 5 polarization states sampled along a Poincare-sphere path (e.g., 5 equally-spaced longitudes on the sphere). All 5 elements live in the 3-DoF Stokes basis.

**Measurement.** K=5 mode-swap prevalence under each drive type on representative cipher v12 K=5 chambers.

**Discriminant.** If Drive A > Drive B by a significant margin (say > 20 percentage points at the architecture-relevant decoh range), the K=5 5-DoF hypothesis is SUPPORTED. If Drive A ≈ Drive B, the K-nacci recurrence is basis-agnostic and the 5-DoF reading is FALSIFIED.

**Cost.** ~ moderate. Requires q-plate-encoded ququart drives, which are a routine silicon-photonics primitive but not currently in T-13 producer. Engineering effort ~ 1-2 weeks to add to producer; sim cost ~ same as current Stage 1b on a per-config basis. Could run as Stage 2.5 between PhC Stage 2 and primitive Stage 3.

## Limitations

1. **WebSearch survey, not deep literature review.** 18 queries; biased toward English-language, indexed-in-search papers. Specialist physics literature (older Russian, Japanese photonics) under-surveyed.
2. **No physical mode-purity / channel-capacity numbers extracted per candidate.** A more careful survey would quote specific dB-isolation, BER, mode-purity percentages per candidate. Current summary is qualitative.
3. **"Naturalness" criterion is partly subjective.** "Pick N out of unbounded" is clearly ad-hoc; "irreducible N-DoF" is clearly natural; intermediate cases (4-DoF ququart + 1 frequency for K=5) are judgment calls.
4. **No exhaustive Lie-algebra search for K=13.** SU(N), SO(N), Sp(N), exceptional groups were spot-checked; a systematic search of small-group representations might surface a 13-element irrep.
5. **Hypothesis is fresh (~24 hours old).** Strong alternative readings (A and B) are equally consistent with current evidence.

## What this finding does NOT establish

- Does NOT establish that Architecture D's K-ladder should be reframed as a DoF ladder. Architecture D remains committed to recurrence-depth reading (Reading A).
- Does NOT propose new GWC commitments. Catalog only, per task scope.
- Does NOT exhaustively rule out a natural 13-DoF photonic basis. A specialist Lie-theory survey might find one.
- Does NOT measure cipher v12 K=5/K=8/K=13 chamber response to SAM-OAM drives — that is the falsification test, not yet executed.
- Does NOT supersede finding 64 — Stokes-3-DoF for K=3 stands as anchor; this finding asks whether the pattern extends.

## Honest-negative discipline section

- **K=5 SAM-OAM hybrid is the strongest candidate but the "5" is composite (4+1, not native-5).** Reported as PARTIAL SUPPORT, not full.
- **K=8 has no native 8-DoF photonic basis.** Reported as WEAK SUPPORT (mathematically clean SU(3) does not yield 8-DoF photonic states).
- **K=13 has no native 13-DoF photonic basis found.** Reported as NOT SUPPORTED.
- **Strong alternative readings (recurrence depth, nonlinear order) are not refuted by this survey.** They remain equally or more consistent with the empirical data.
- **Author bias toward the hypothesis.** Survey was conducted with awareness that the hypothesis was fresh and user-favored; honest-negative report includes the K=13 falsifier prominently and the alternative interpretations explicitly.

## Recommendation per K value

| K | Best candidate basis | Empirical viability | Recommendation |
|---|---|---|---|
| 2 | (frequency, intensity) | Trivially supported | Anchor; no test needed |
| 3 | Stokes (S1, S2, S3) polarization | Supported by finding 64 (44.4% K=3 swap prev) | Anchor; auto-axis methodology validated |
| 5 | SAM-OAM hybrid HOPS + frequency (4+1) | Engineerable in silicon photonics; ququart MUBs measured | RUN falsification test (Drive A vs B) in Stage 2.5 |
| 8 | None clean; SU(3) octet structurally but not as photonic basis | No native; 8-mode interferometer is ad-hoc | Do NOT pursue 8-DoF reading; treat K=8 as recurrence-depth |
| 13 | None | Not realized in photonics; max d=11 time-bin demonstrated | FALSIFIES strict-DoF-equals-K reading at K=13; architectural impact: treat K=13 as numerical extrapolation only |

## Memory recommendation (per task spec)

Do NOT save a new memory file. The hypothesis is fresh and the survey found:
- PARTIAL support (K=5, K=8 weakly supported / not supported respectively)
- An explicit falsifier at K=13
- Two strong alternative interpretations (recurrence-depth, nonlinear-order)

Saving "K-nacci K = DoF count" as a project memory before the falsification test would commit the project to a hypothesis with weak empirical support. The honest move is to surface the survey in this finding doc, flag the falsification test (Stage 2.5 SAM-OAM hybrid drive), and let the empirical result decide.

If the SAM-OAM drive test in Stage 2.5 returns a significant lift at K=5, then save `project_k_dof_basis_alignment.md` with the test result.

## Sources

External citations introduced (new BIBLIOGRAPHY slugs queued; see below for slug list):
- Allen, L., Beijersbergen, M.W., Spreeuw, R.J.C., Woerdman, J.P. (1992). "Orbital angular momentum of light and the transformation of Laguerre-Gaussian laser modes." *Phys. Rev. A* 45, 8185-8189. [ref:allen-1992-oam]
- Milione, G., Sztul, H.I., Nolan, D.A., Alfano, R.R. (2011). "Higher-order Poincare sphere, Stokes parameters, and the angular momentum of light." *Phys. Rev. Lett.* 107, 053601. [ref:milione-2011-hops]
- Nagali, E., Sciarrino, F., et al. (2010). "Experimental generation and characterization of single-photon hybrid ququarts based on polarization-orbital angular momentum encoding." *Phys. Rev. A* 81, 052317. [ref:nagali-2010-ququart]
- Reck, M., Zeilinger, A., Bernstein, H.J., Bertani, P. (1994). "Experimental realization of any discrete unitary operator." *Phys. Rev. Lett.* 73, 58. [ref:reck-1994-multiport]
- Clements, W.R., Humphreys, P.C., Metcalf, B.J., Kolthammer, W.S., Walmsley, I.A. (2016). "Optimal design for universal multiport interferometers." *Optica* 3, 1460. [ref:clements-2016-multiport]
- Yuan, L., Lin, Q., Xiao, M., Fan, S. (2018). "Synthetic dimension in photonics." *Optica* 5, 1396. [ref:yuan-2018-synthetic-dim]
- Cardano, F., Marrucci, L. (2015). "Spin-orbit photonics." *Nat. Photon.* 9, 776. [ref:cardano-marrucci-2015-spinorbit]
- Ozawa, T., Price, H.M., et al. (2019). "Topological photonics." *Rev. Mod. Phys.* 91, 015006. [ref:ozawa-2019-topophotonics]
- Cohen, E., Larocque, H., et al. (2019). "Geometric phase from Aharonov-Bohm to Pancharatnam-Berry and beyond." *Nat. Rev. Phys.* 1, 437. [ref:cohen-2019-geophase]
- Baez, J.C. (2002). "The octonions." *Bull. Amer. Math. Soc.* 39, 145. [ref:baez-2002-octonions]
- Bessette, J., et al. (2024). "Quantum key distribution implemented with d-level time-bin entangled photons." *Nature Communications* 15:55345. [ref:bessette-2024-dlevel-qkd]

Internal references:
- `[[64_t19_v2_stage1b_polarization_resolved]]` — Stokes 3-DoF empirical anchor for K=3
- `[[00_state_of_architecture]]` — current architectural commit (K-ladder depth 5; K=2/3/5/8/13)
- `[[07_levers_and_alternative_routes]]` — Route B chi^(K) interpretation (alternative to DoF reading)
- `[[knacci_rg_flow]]` — K-nacci RG-flow math foundations; τ_K → 2 asymptotic

Memory cross-references:
- `[[project_meta_fibonacci_cycles]]` — K-nacci recurrence math
- `[[project_biology_as_compiler_template]]` — biology-compiler-template framing; polarization 3-DoF biological precedent
- `[[project_harmonic_compute_paradigm_clean_room]]` — clean-room constraint; DoF reading vs recurrence-depth reading both pass clean-room test
- `[[feedback_intellectual_honesty_first]]` — drove honest-negative reporting of K=13 falsifier and alternative readings
- `[[feedback_findings_documentation_protocol]]` — finding doc structure
- `[[feedback_analysis_documentation_protocol]]` — analysis doc structure

## Cross-references to memory

- `[[project_cipher_v13_gap_inventory]]` — DoF-equals-K hypothesis is a candidate v13 cipher extension if Stage 2.5 SAM-OAM test supports it
- `[[project_circuit_cipher_qft_path_forward]]` — QFT framing of K-nacci ladder; SU(3) octet candidate touches the QFT layer
- `[[project_gwc_nature_information_paradigm]]` — surveying whether nature uses DoF-count-equals-K as a structural law (preliminary read: NO at K=13; weak at K=8; partial at K=5; clear at K=2/K=3)
