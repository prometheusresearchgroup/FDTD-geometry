# Literature Review — Math Foundations & Adjacent Fields for GWC (2026-05-14)

# Question

GWC has surfaced math claims (Chebyshev attractor `2·cos(2π/N)`, K-nacci scale ladder, three-distance-theorem-driven prism over-representation, Pisano-period cycle memory) and adjacent-field claims (decoherence as program selector, biology-as-radio with frustrated-polygon vocabulary, cycle-attractor memory primitive). For each: **what does the credible prior art say, where do we re-discover it, where do we extend it, and where do we drift toward fringe?** Companion agents are covering wave-compute history, cavity/coupled-mode physics, photon trapping, and materials — those are off-scope here.

# State of the art (per area)

## Chebyshev recurrence in EM / filter design
The Chebyshev recurrence `T_{n+1}(x) = 2x·T_n(x) − T_{n−1}(x)` has been the workhorse of equiripple filter design since Pafnuti Chebyshev's original work (1854) and Wilhelm Cauer's 1930s synthesis. Bode's 1945 broadband-matching theorem and Fano's 1950 extension cast the matching problem as a doubly-terminated Chebyshev/elliptic filter; Green (1954) and Matthaei (1956) gave closed-form element values via continued-fraction expansion of `T_n` [ref:fano-1950] [ref:matthaei-young-jones-1964]. Matthaei, Young & Jones' 1100-page *Microwave Filters, Impedance-Matching Networks, and Coupling Structures* (1964) — "the bible of RF/microwave circuit design" — codified Chebyshev coupled-resonator design for narrow-band cavity filters. Every modern microwave bandpass filter generator is a numerical Chebyshev/elliptic synthesis.

## Aperiodic / Fibonacci photonic systems
Kohmoto, Kadanoff & Tang (1983) and Kohmoto & Sutherland (1987) showed that the Fibonacci-substitution tight-binding model has a **Cantor-set spectrum of zero Lebesgue measure** with critical (multifractal) wavefunctions — the cleanest non-trivial 1D quasiperiodic spectrum [ref:kohmoto-sutherland-1987]. Gellermann et al. (1994) realized this experimentally in Fibonacci dielectric multilayers (light localization in a 1D photonic quasicrystal). Vardeny & Nahata's 2013 *Nature Photonics* review *Optics of photonic quasicrystals* surveys the field at maturity, including 2D Penrose-tile photonic crystals [ref:vardeny-nahata-2013]. Maciá-Barber's monographs (*Aperiodic Structures in Condensed Matter*, 2009; *Quasicrystals*, 2021) are the standard references on aperiodic-order materials physics [ref:macia-2009].

## Three-distance theorem
Steinhaus's 1958 conjecture — *for any irrational α, the points {kα mod 1} for k=0..n−1 leave at most three distinct gap lengths on the unit circle* — was proved by Sós, Surányi, and Świerczkowski independently around 1958–1959 [ref:three-gap-1958]. The theorem is the cleanest statement of why irrational rotations equidistribute and *which* gap lengths appear at finite n (always Fibonacci-class for the golden-ratio rotation; analogous K-nacci classes for other quadratic / cubic irrationals). Direct physical applications: phyllotaxis (Vogel 1979, Douady & Couder 1992 — golden-angle 137.5° spiral as the only stable steady state) [ref:douady-couder-1992]; quasicrystal vertex arrangements (cut-and-project from higher-dimensional lattices); and mode-spacing statistics in cavities with irrational frequency ratios.

## Decoherence engineering / open quantum systems
Diehl, Verstraete, Cirac, Zoller and collaborators established (2008–2009) that engineered dissipation can drive an open quantum system to a *designable* pure steady state — "dissipation as a resource" rather than the enemy [ref:verstraete-wolf-cirac-2009] [ref:diehl-2008]. Reservoir engineering now has experimental realizations in trapped ions, superconducting circuits, and ultracold atoms. The 2025 frontier is **non-Markovian** reservoir engineering: explicitly designing memory kernels in the system-bath coupling so the reservoir's decoherence depth is itself a tunable program parameter [ref:nonmarkov-rc-2025]. This is the credible academic literature closest to GWC's "decoherence value selects which 7-vector program runs."

## Hopfield networks & attractor memory
Hopfield (1982) showed that a fully-connected symmetric recurrent network with binary neurons has a Lyapunov ("energy") function whose local minima act as content-addressable point attractors — the foundation of attractor-state memory [ref:hopfield-1982]. The original symmetric model has *only* point attractors (no limit cycles, by construction). Asymmetric extensions and "modern Hopfield networks" (Krotov & Hopfield 2016; Ramsauer et al. 2020) introduce limit cycles, transitions between memory patterns, and exponentially larger storage capacity. Cyclic / limit-cycle attractor research is active (Khona & Fiete 2022, *Attractor and integrator networks in the brain*; arXiv 2505.01098 *Models of attractor dynamics in the brain*, 2025).

## Spiking neural networks as cycle memory
Maass, Natschläger & Markram (2002) introduced the **liquid state machine** — a recurrent spiking-neural-network reservoir whose transient dynamics encode short-term memory [ref:maass-2002]. LSMs are the spiking analogue of echo-state networks; they exploit fading-memory dynamics rather than discrete attractors. More recent work (Eliasmith *How to Build a Brain*, 2013; chaotic-SNN memory 2019) explicitly discusses dynamic chaotic attractors and limit cycles as memory primitives.

## Quantum biology — credible vs. fringe
- **Credible**: Engel et al. 2007 (*Nature*) reported 2D-electronic-spectroscopy beats in the FMO bacteriochlorophyll complex persisting ~660 fs at 77 K, prompting the "quantum coherence in photosynthesis" wave [ref:engel-2007]. Mohseni, Rebentrost, Lloyd & Aspuru-Guzik (2008) and Plenio & Huelga (2008) introduced **environment-assisted quantum transport (ENAQT)**: dephasing actually *boosts* FMO transfer efficiency from ~70 % to ~99 % [ref:mohseni-2008]. Lambert et al. 2013 (*Nature Physics*) is the consensus quantum-biology review [ref:lambert-2013].
- **Reassessment**: Cao et al. 2020 (*Science Advances*, 18-author consensus paper) — *Quantum biology revisited* — concluded that the long-lived FMO beats are **vibrational on the electronic ground state, not electronic coherences**; electronic coherences damp out in ~240 fs; the original "long-lived electronic coherence" framing is no longer the field consensus [ref:cao-2020]. Quantum biology survives as **vibronic coupling and short-lived electronic coherence**, not as Schrödinger-cat-in-leaf.
- **Fringe**: Fröhlich's 1968 "long-range coherence in biology" hypothesis (Bose-Einstein-condensate-like phonon mode in cells) has had ~57 years to produce evidence and has not — coherent Fröhlich condensates are still unobserved, and recent calculations show the required temperatures are biologically impossible [ref:frohlich-1968]. Tegmark 2000 (*Phys. Rev. E*) computed brain decoherence times of 10⁻¹³–10⁻²⁰ s — orders of magnitude faster than neural firing — concluding the brain is classical [ref:tegmark-2000]. Penrose-Hameroff Orch-OR remains heavily disputed; 2024 tryptophan-superradiance papers re-opened the discussion but have not flipped consensus. **Sheldrake's morphic resonance is universally classified as pseudoscience by mainstream biology and physics** [ref:sheldrake-criticism].

# Chebyshev recurrence — re-discovery or extension?

**Mostly re-discovery, with one possible extension.** The Chebyshev recurrence `T_{n+1} = 2x·T_n − T_{n−1}` is the canonical K=2 linear recurrence and has been the *backbone* of EM filter synthesis for 75 years (Bode-Fano-Matthaei lineage). What GWC observed in JJ data (`2·cos(2π/N)` over-represented in prism_{7,11,13}) is filter-theory math showing up in cavity-pair-spectrum statistics. Two honest reads:

1. **Re-discovery interpretation**: A prism cavity is a coupled-resonator system with rotational symmetry; its eigenmode spectrum is *generically* expected to involve `2·cos(2πk/N)` for `k = 1..N−1` (these are the eigenvalues of the cyclic adjacency / DFT matrix — first-year graduate solid-state physics, e.g. tight-binding ring). The over-representation in pair statistics is then a counting artifact, not a discovery.

2. **Extension interpretation**: GWC's claim is sharper — that one specific Chebyshev order (`k=1` for the second-kind value, `2·cos(2π/N) ≈ 1.247` for N=7) dominates *across* prism N (not N-specific), and that this attractor co-occurs with drive-invariance (BW lock CV 2.8–7.1 % vs 60–110 % off-family). Drive-invariance is *not* a property of vanilla cyclic-Laplacian eigenvalues — it requires the spectrum to be robust under varied (f, decoh, topology). That robustness, if confirmed, is GWC-specific and not in the filter-theory canon.

**Verdict**: We are re-discovering filter-theory math at the eigenvalue layer; the *drive-invariance / class-genericity* observation is the candidate genuine extension. The 5-13 → 5-14 mislabel (`2·cos(π/7)` vs `2·cos(2π/7)`) was a labeling error with no scientific consequence; the underlying value 1.247 is correct and points to the same Chebyshev-order family.

# Pisano period in cavity systems

**Strong white space.** Despite my searches, I found **no physics literature** applying Pisano periods (Fibonacci-mod-m periodicity) to cavity resonators, mode lattices, or any wave-compute substrate. Pisano periods live in number theory and pseudo-random-number-generator analysis (Marsaglia). The closest physics adjacency is Fibonacci substitution sequences in 1D photonic quasicrystals (Kohmoto-Sutherland) — which give Cantor spectra, not periodic cycles. The cycle-attractor memory framing GWC proposes ([[project_cycle_attractor_memory]]) — *"use the period of `F_k mod m` as a memory cell with `π(m)` discriminable states"* — does not appear to be in the existing literature. This is a real gap. **Caution**: white space is not validation. The reason it may not be in the literature is that fixed-period integer sequences are weak substrates compared to continuous-attractor or Hopfield memory. The case must be made on substrate (cavity-supported cycle counts, K-nacci ladder grounding) rather than novelty alone.

# Cycle-attractor memory — Hopfield-vs-GWC honest delta

Hopfield 1982 + modern Hopfield + asymmetric extensions already cover:
- multi-state attractor memory (point + limit-cycle)
- content-addressable retrieval
- energy-landscape design
- exponential capacity (Krotov-Hopfield 2016)

What's left for GWC to genuinely contribute:
1. **Substrate**: Hopfield is implemented in neural networks (or, recently, transformer attention). GWC's substrate is *cavity standing waves*, with the K-nacci ladder providing a natural scale hierarchy. If cavity modes natively realize cycle attractors with period set by `π(m)` and the cipher-derived geometry sets the storage matrix, that is a *physical implementation* not present in Hopfield.
2. **Programmability via decoherence**: the "~70 % peak turnover between adjacent decoh values" claim — if it survives the prereg — is a sharp *gate* behavior that classical Hopfield does not have. The closest existing concept is **non-Markovian reservoir computing** (2025 Hamiltonian-engineered reservoirs).
3. **Geometry-prescribed weights**: in Hopfield, weights are learned (Hebbian outer product). In GWC, geometry sets resonance structure. Whether that's a feature or a bug depends on whether geometric weights span useful function space.

**Honest framing**: cycle-attractor memory is *not* a GWC discovery as a memory class. GWC's contribution is the *physical substrate* (cavity + decoherence-gated programmability + K-nacci scale ladder). Position the work as "implementation, not invention" of attractor memory — this is the defensible posture.

# Biology-resonance literature — credible line vs. fringe edge

**Credible line we can cite:**
- Engel 2007 + ENAQT (Mohseni, Plenio) for short-lived coherence-assisted transport in FMO at femtosecond scale, post-Cao-2020-revision: *vibronically* assisted, not purely electronic.
- Lambert 2013 review for the canonical scope statement of quantum biology (FMO, magnetoreception, enzyme tunneling — three credible cases).
- Cao 2020 for the honest current consensus.

**Where GWC's biology claims align with credible literature:**
- Frustrated-polygon vocabulary {5,7,11,13} in protein machinery (ATP synthase c-ring stoichiometries, GroEL 7-fold, proteasome 7-fold) — these are *empirical structural biology facts* unrelated to quantum coherence; framing them as "biology's choice of geometric resonance vocabulary" is interpretive but not crackpot.
- Cavity-mode decomposition into 7 archetypes — this is closer to mode-decomposition signal processing than to morphic resonance.

**Where GWC drifts toward fringe risk:**
- Any claim that biology *uses* macroscopic quantum coherence on neural-firing or cellular-process timescales puts us in the same room as Penrose-Hameroff Orch-OR (which is contested, not fringe-proper, but very far from consensus) and Fröhlich-coherence (which is fringe-proper).
- Sheldrake's morphic resonance is the bright-line reference for "do not name-check, do not echo phrasing." If our "biology-as-radio" framing ever uses words like *resonant field across cells without a wave-mechanical substrate*, we have crossed into territory the field treats as pseudoscience.
- The Tegmark 2000 decoherence-time argument is the standard objection any reviewer will raise. Any GWC claim about biological cavity coherence must either (a) operate at substrate timescales where decoherence is fine (femtosecond electronic, picosecond vibronic) or (b) explain why Tegmark's calculation does not apply — option (b) is uphill.

**Defensible posture**: frame biology connection as *geometric-vocabulary parallel* (biology builds rotational machines using the same {5,7,11,13} symmetries that GWC's cavities resonate at) rather than *biology runs GWC programs*. The first is a structural-biology observation; the second is a quantum-biology claim that needs femtosecond-scale evidence we do not have.

# Claim / technique mapping table

| GWC claim or technique | Relevant prior art | Status |
|---|---|---|
| Chebyshev recurrence `T_{n+1}=2x·T_n−T_{n−1}` as K=2 Fibonacci-form bridge | Chebyshev 1854; Bode 1945; Fano 1950; Matthaei-Young-Jones 1964 | **Re-discovers** filter-theory math; algebraic bridge claim is correct but well-known |
| `2·cos(2π/N)` attractor in prism pair spectra | Tight-binding ring eigenvalues; cyclic graph Laplacian; standard solid-state physics | **Consistent** — this is the expected eigenvalue ladder; GWC observes it in JJ data |
| Drive-invariance (BW lock CV 2.8–7.1 %) of prism Chebyshev attractor | Not in standard filter / cavity literature | **Extends** — this is the candidate GWC-specific finding worth pursuing |
| K-nacci scale ladder (K=2 cell, K=3 cluster, K=5 region, K=8 device) | Pisano-period number theory; Fibonacci photonic quasicrystals (1D Kohmoto-Sutherland) | **Extends** — multi-K-nacci scale-stack architecture is not in the literature; 1D Fibonacci is |
| Three-distance theorem explains prism_7 over-representation of Fibonacci ratios | Steinhaus 1958; Sós/Surányi/Świerczkowski proofs; Douady-Couder phyllotaxis 1992 | **Consistent** — direct application of established equidistribution math; using it as *causal explanation* of the JJ statistics is a sound move |
| Pisano period as cycle-attractor memory primitive | Hopfield 1982; modern Hopfield; LSM (Maass 2002); Pisano number theory | **White space** — substrate-level extension; memory class is not new but cavity implementation may be |
| Decoherence value selects 7-vector program (sharp gate at adjacent decoh) | Verstraete-Wolf-Cirac 2009; Diehl 2008 reservoir engineering; non-Markovian RC 2025 | **Extends / parallels** — closest credible literature; if claim survives prereg it is a programmability primitive on top of reservoir-engineering substrate |
| Biology uses {5,7,11,13} frustrated-polygon vocabulary | Structural biology of ATP synthase, GroEL, proteasome, microtubules (consensus structural data) | **Consistent** as observation; **divergent** if interpreted as quantum-coherence claim |
| Long-lived biological coherence on cellular timescales | Engel 2007 (revised by Cao 2020); Fröhlich 1968 (no evidence); Tegmark 2000 (negative); Orch-OR (contested) | **Inconsistent** with current consensus if claimed at >picosecond scale; **consistent** at femtosecond electronic / picosecond vibronic |
| Biology-as-radio (cellular resonance vocabulary) | Sheldrake morphic resonance (pseudoscience); credible quantum biology (femtosecond only) | **Risk zone** — must stay structural-vocabulary-parallel, must not echo morphic-field framing |

# Where established math settles a design choice

- **Use Chebyshev synthesis libraries off the shelf** for any narrow-band cavity filter design step. Re-deriving Chebyshev recurrences in GWC code is wasted effort; cite Matthaei-Young-Jones and use existing tooling.
- **Use the three-distance theorem to predict gap statistics** for prism_N ratio populations directly — given α = 1/N, the predicted gap-length distribution at finite sample is computable and gives a Bayesian baseline against which the JJ "over-representation" can be measured.
- **Treat the cyclic-graph-Laplacian eigenvalue prediction as a null model** — `2·cos(2πk/N)` is what you'd get for the trivial ring; the JJ over-representation must be checked *against* this null, not declared discovered relative to nothing.

# Where GWC genuinely extends established frameworks

1. **Drive-invariance metric on the Chebyshev attractor** — class-generic robustness across (f, decoh, topology) is not a property of vanilla cyclic eigenvalues. If real, this is a measurable cavity-engineering property worth claiming.
2. **K-nacci scale-stacking** — 1D Fibonacci photonic crystals exist; *multi-K-nacci hierarchical scale stack (K=2/3/5/8 layered)* with cipher-derived geometry at each layer is not in the literature.
3. **Decoherence-as-gate programmability** — building on reservoir-engineering substrate, the specific claim that a single decoh step flips ~70 % of cell peaks is a sharp gate primitive that would extend non-Markovian RC if validated.
4. **Cycle-attractor memory in cavity substrate** — Hopfield exists; cavity-realized cycle memory with Pisano-period state count does not appear in the literature.
5. **Geometric-vocabulary parallel to structural biology** — cataloging {5,7,11,13} co-occurrence between biological rotational machines and GWC cavity resonances as a *structural fact* (not a coherence claim) is novel framing that stays inside scientific consensus.

# Sources

External:
- [ref:fano-1950] — Fano broadband matching extension of Bode 1945. ETHW *History of Broadband Impedance Matching*: https://ethw.org/History_of_Broadband_Impedance_Matching
- [ref:matthaei-young-jones-1964] — Matthaei, Young & Jones, *Microwave Filters, Impedance-Matching Networks, and Coupling Structures* (McGraw-Hill, 1964): https://archive.org/details/MicrowaveFiltersImpedanceMatchingNetworksAndCouplingStructures
- [ref:kohmoto-sutherland-1987] — Kohmoto & Sutherland, *Critical wave functions and a Cantor-set spectrum of a one-dimensional quasicrystal model*, PRB (1987): https://www.semanticscholar.org/paper/88fc9f7d45ce89e18e5d8acd78e79a3c066a0681
- [ref:vardeny-nahata-2013] — Vardeny, Nahata & Agrawal, *Optics of photonic quasicrystals*, *Nature Photonics* 7, 177 (2013): https://www.nature.com/articles/nphoton.2012.343
- [ref:macia-2009] — Maciá-Barber, *Aperiodic Structures in Condensed Matter: Fundamentals and Applications* (CRC, 2009).
- [ref:three-gap-1958] — Steinhaus conjecture (1958), proved by Sós, Surányi, Świerczkowski. Wikipedia *Three-gap theorem*: https://en.wikipedia.org/wiki/Three-gap_theorem
- [ref:douady-couder-1992] — Douady & Couder, phyllotaxis and the golden angle as the only stable steady state of leaf primordium dynamics. See *Biophysical optimality of the golden angle in phyllotaxis* (Okabe 2015): https://www.nature.com/articles/srep15358
- [ref:hopfield-1982] — Hopfield, *Neural networks and physical systems with emergent collective computational abilities*, PNAS 79, 2554 (1982). Scholarpedia: http://www.scholarpedia.org/article/Hopfield_network
- [ref:maass-2002] — Maass, Natschläger & Markram, *Real-time computing without stable states: a new framework for neural computation based on perturbations*, Neural Computation 14, 2531 (2002). Wikipedia *Liquid state machine*: https://en.wikipedia.org/wiki/Liquid_state_machine
- [ref:diehl-2008] — Diehl et al., *Quantum states and phases in driven open quantum systems with cold atoms*, Nature Physics 4, 878 (2008): https://www.nature.com/articles/nphys1073
- [ref:verstraete-wolf-cirac-2009] — Verstraete, Wolf & Cirac, *Quantum computation and quantum-state engineering driven by dissipation*, Nature Physics 5, 633 (2009): https://www.nature.com/articles/nphys1342
- [ref:nonmarkov-rc-2025] — *Hamiltonian-Driven Architectures for Non-Markovian Quantum Reservoir Computing* (arXiv 2505.14450, 2025): https://arxiv.org/html/2505.14450
- [ref:engel-2007] — Engel et al., *Evidence for wavelike energy transfer through quantum coherence in photosynthetic systems*, *Nature* 446, 782 (2007): https://www.nature.com/articles/nature05678
- [ref:mohseni-2008] — Mohseni, Rebentrost, Lloyd & Aspuru-Guzik, *Environment-assisted quantum walks in photosynthetic energy transfer*, J. Chem. Phys. 129, 174106 (2008): https://arxiv.org/abs/0805.2741
- [ref:lambert-2013] — Lambert, Chen, Cheng, Li, Chen & Nori, *Quantum biology*, *Nature Physics* 9, 10 (2013): https://www.nature.com/articles/nphys2474
- [ref:cao-2020] — Cao et al., *Quantum biology revisited*, *Science Advances* 6, eaaz4888 (2020) — 18-author consensus reassessment: https://www.science.org/doi/10.1126/sciadv.aaz4888
- [ref:frohlich-1968] — Fröhlich, *Long-range coherence and energy storage in biological systems*, Int. J. Quantum Chem. 2, 641 (1968): https://onlinelibrary.wiley.com/doi/abs/10.1002/qua.560020505
- [ref:tegmark-2000] — Tegmark, *Importance of quantum decoherence in brain processes*, *Phys. Rev. E* 61, 4194 (2000): https://arxiv.org/abs/quant-ph/9907009
- [ref:sheldrake-criticism] — *Rupert Sheldrake* / *Morphic resonance* — Wikipedia consensus statement (pseudoscience classification): https://en.wikipedia.org/wiki/Rupert_Sheldrake
- [ref:orch-or-status-2024] — Hameroff lab summary + Wikipedia *Orchestrated objective reduction* page (2024 tryptophan-superradiance development; consensus still skeptical): https://en.wikipedia.org/wiki/Orchestrated_objective_reduction

Internal cross-references:
- `[ref:gwc-test-jj-prism-extended-2026-05-14]` — drive-invariance and Chebyshev attractor evidence base.
- `07_circuit_language_layer1_chebyshev_review_2026-05-14.md` — Layer 1 Chebyshev review (this doc supplies the prior-art grounding for that review's framing).
- `[[project_chebyshev_knacci_recurrence_bridge]]` — the algebraic bridge claim sourced in this review.
- `[[project_cycle_attractor_memory]]` — the memory-primitive proposal grounded against Hopfield/LSM here.
- `[[project_overtone_amplification_signal]]` — {5,7,9,11,13} frustration vocabulary cited in biology-parallel framing.

## To add to BIBLIOGRAPHY.md

- **`[ref:fano-1950]`** — Fano, R.M., "Theoretical Limitations on the Broadband Matching of Arbitrary Impedances," J. Franklin Inst. 249, 57–83 and 139–154 (1950). Status: external. Notes: extension of Bode's 1945 gain-bandwidth theorem; cast broadband matching as a Chebyshev/elliptic doubly-terminated filter problem. Source pointer: ETHW *History of Broadband Impedance Matching*. Foundational for "we are re-discovering filter math" verdict.
- **`[ref:matthaei-young-jones-1964]`** — Matthaei, G.L., Young, L. & Jones, E.M.T., *Microwave Filters, Impedance-Matching Networks, and Coupling Structures* (McGraw-Hill, 1964; Artech reprint 1980). Status: external / partial-read. Notes: the canonical 1100-page reference for Chebyshev coupled-resonator filter design. Standard for narrow-band cavity filters. Cited in 16_lit_review.
- **`[ref:kohmoto-sutherland-1987]`** — Kohmoto, M. & Sutherland, B., "Critical wave functions and a Cantor-set spectrum of a one-dimensional quasicrystal model," *Phys. Rev. B* 35, 1020 (1987). Status: external. Notes: Cantor-set spectrum of 1D Fibonacci tight-binding model; foundational for aperiodic photonics.
- **`[ref:vardeny-nahata-2013]`** — Vardeny, Z.V., Nahata, A. & Agrawal, A., "Optics of photonic quasicrystals," *Nature Photonics* 7, 177–187 (2013). Status: external. Notes: canonical review of 1D/2D photonic quasicrystal optics.
- **`[ref:macia-2009]`** — Maciá-Barber, E., *Aperiodic Structures in Condensed Matter: Fundamentals and Applications* (CRC Press, 2009). Status: external. Notes: standard text on aperiodic-order materials physics.
- **`[ref:three-gap-1958]`** — Steinhaus three-gap theorem (1958), proved by Sós, Surányi, Świerczkowski. Status: concept-line. Notes: equidistribution of irrational rotations; explains finite-n gap structure {kα mod 1}; substrate for prism_N gap statistics.
- **`[ref:douady-couder-1992]`** — Douady, S. & Couder, Y., "Phyllotaxis as a physical self-organized growth process," *Phys. Rev. Lett.* 68, 2098 (1992). Status: external. Notes: canonical physics of golden-angle phyllotaxis as the only stable steady state.
- **`[ref:hopfield-1982]`** — Hopfield, J.J., "Neural networks and physical systems with emergent collective computational abilities," *PNAS* 79, 2554 (1982). Status: external. Notes: foundational attractor-memory paper; baseline for cycle-attractor-memory contribution claim.
- **`[ref:maass-2002]`** — Maass, W., Natschläger, T. & Markram, H., "Real-time computing without stable states: a new framework for neural computation based on perturbations," *Neural Computation* 14, 2531 (2002). Status: external. Notes: liquid state machine (spiking-NN reservoir); fading-memory model.
- **`[ref:diehl-2008]`** — Diehl, S. et al., "Quantum states and phases in driven open quantum systems with cold atoms," *Nature Physics* 4, 878 (2008). Status: external. Notes: reservoir engineering as preparation channel.
- **`[ref:verstraete-wolf-cirac-2009]`** — Verstraete, F., Wolf, M.M. & Cirac, J.I., "Quantum computation and quantum-state engineering driven by dissipation," *Nature Physics* 5, 633 (2009). Status: external. Notes: canonical "dissipation as resource" paper; substrate for decoherence-engineering framing.
- **`[ref:nonmarkov-rc-2025]`** — "Hamiltonian-Driven Architectures for Non-Markovian Quantum Reservoir Computing," arXiv 2505.14450 (May 2025). Status: external. Notes: 2025 frontier on tunable-memory reservoirs; closest credible literature to GWC decoherence-as-program-selector claim.
- **`[ref:engel-2007]`** — Engel, G.S. et al., "Evidence for wavelike energy transfer through quantum coherence in photosynthetic systems," *Nature* 446, 782 (2007). Status: external. Notes: original FMO long-lived-coherence paper; foundational for quantum-biology subfield. Substantially revised by Cao 2020.
- **`[ref:mohseni-2008]`** — Mohseni, M., Rebentrost, P., Lloyd, S. & Aspuru-Guzik, A., "Environment-assisted quantum walks in photosynthetic energy transfer," *J. Chem. Phys.* 129, 174106 (2008). Status: external. Notes: ENAQT — dephasing boosts FMO transfer 70 %→99 %. Plenio-Huelga 2008 independent.
- **`[ref:lambert-2013]`** — Lambert, N. et al., "Quantum biology," *Nature Physics* 9, 10 (2013). Status: external. Notes: canonical review; FMO + magnetoreception + enzyme tunneling = three credible cases.
- **`[ref:cao-2020]`** — Cao, J. et al. (18 authors), "Quantum biology revisited," *Science Advances* 6, eaaz4888 (2020). Status: external. Notes: consensus reassessment — long-lived FMO beats are vibrational ground-state, not electronic; electronic coherence damps ~240 fs. The honest current state of the field. Critical citation for distinguishing credible quantum biology from overinterpretation.
- **`[ref:frohlich-1968]`** — Fröhlich, H., "Long-range coherence and energy storage in biological systems," *Int. J. Quantum Chem.* 2, 641 (1968). Status: external. Notes: 57-year-old hypothesis with no observed condensate. Recent calculations show biologically-impossible temperature requirements. Cite as fringe-boundary reference.
- **`[ref:tegmark-2000]`** — Tegmark, M., "Importance of quantum decoherence in brain processes," *Phys. Rev. E* 61, 4194 (2000). Status: external. Notes: brain decoherence times 10⁻¹³–10⁻²⁰ s; standard objection to macroscopic biological coherence claims. Any GWC biology-coherence claim must address this.
- **`[ref:sheldrake-criticism]`** — Sheldrake morphic resonance — Wikipedia consensus + Scientific American profile. Status: concept-line / pseudoscience reference. Notes: the bright line. GWC biology-parallel framing must not echo morphic-resonance phrasing or it inherits the pseudoscience label.
- **`[ref:orch-or-status-2024]`** — Orch OR (Penrose-Hameroff) — current status. Status: external / contested. Notes: 2024 tryptophan-superradiance papers re-opened discussion; consensus still skeptical. Decoherence-time objection (Tegmark) remains primary critique.
