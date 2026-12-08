---
name: 73-atomic-k13-external-literature
description: "External literature survey of atomic-system K=13 compute substrates. Finding 70 reported max-demonstrated qudit dimension d=11 (Bessette 2024 time-bin photonic) and concluded K=13 NOT_SUPPORTED in optical photonics. This survey extends the question to atomic substrates (hyperfine, Zeeman, rare-earth, NV, trapped-ion, donor-spin). HEADLINE: K=13 IS demonstrably achievable. Low et al. 2025 (npj Quantum Information, originally Low 2023 arXiv 2306.03340) demonstrated control and single-shot readout of a 13-level trapped-ion qudit in the 5D_{5/2} metastable manifold of ^137Ba+ with >90% SPAM fidelity (post-selected SPAM error 8.3 ± 0.3%; with error-detection on a 12-level subsystem, post-selected SPAM error drops to 1.0 ± 0.1%). The 5D_{5/2} manifold has 24 stable Zeeman-+-hyperfine sublevels (30 s lifetime); the 13 used are a subset addressed via nonlinear Zeeman shifts to spectrally resolve transitions. Extensibility: same paper reports protocols extend directly to d=25 in the same ion. Additionally, Si:^123Sb (antimony donor in silicon, I=7/2) demonstrates a 16-dimensional electronuclear qudit (Asaad/Yu/Vaartjes et al. 2024 Nature Communications) with >99.8% nuclear-spin gate fidelity, with extensibility schemes to 128-dim (arXiv 2511.06636) — these are NOT photonic substrates but are silicon-fab-compatible. K=13 is therefore NOT a falsifier of Architecture D's K-ladder; the falsifier in finding 70 was substrate-bounded (photonics only) and is overturned once atomic substrates are admitted. Multi-substrate hypothesis (arch/07): K=13 lands cleanly on trapped-ion or donor-spin substrate; integration with silicon photonics is empirically demonstrated (rubidium-vapor evanescent coupling, Yb-171 in YVO4 photonic-crystal resonator). Best K=13 candidate: 137Ba+ 5D_{5/2} (directly demonstrated, μs-to-s coherence, well-characterized). Strongest alternative: Si:^123Sb donor (silicon-photonics-native, 16-dim ≥ 13 needed, electric-field control). For Architecture D, this does NOT motivate immediate v1 changes — K=13 atomic substrate is far-future per user direction — but it removes the architectural-ceiling caution from doc 00 and tightens arch/07's multi-substrate K-ladder hypothesis: K=13 atomic is a structurally achievable target, not a numerical-extrapolation-only placeholder. Honest note: the 13 levels in 137Ba+ are NOT a 'natural 13-DoF basis' in the finding 70 sense — they are a subset of a 24-state Zeeman+hyperfine manifold, addressed by experimental choice. So under Reading C (K=DoF count, finding 70), K=13 remains in the 'pick N out of larger' category, not native-13. But under Reading A (K=recurrence depth, architectural commit), this is sufficient: a 13-level qudit hosts a depth-13 K-nacci recurrence regardless of basis naturalness."
metadata:
  type: literature_survey
  status: SUPPORTED_AT_K13_VIA_ATOMIC
  date: 2026-05-16
  authors: rhetroiluso + Claude
  supersedes: null
  partially_overturns: 70_k_dof_basis_candidates (K=13 verdict)
  related_findings:
    - 70_k_dof_basis_candidates
    - 71_plasma_local_library_search (sibling, in flight)
    - 72_plasma_k8_external_literature (sibling, in flight)
  related_architecture:
    - 00_state_of_architecture
    - 07_levers_and_alternative_routes
  verdict_K13_atomic_achievable: SUPPORTED (137Ba+ d=13 demonstrated 2025; Si:123Sb d=16 demonstrated 2024)
  best_candidate: "137Ba+ trapped-ion 5D_{5/2} manifold (d=13 directly demonstrated; extensible to d=25)"
  alternative_candidate: "Si:^123Sb antimony donor in silicon (d=16 demonstrated; silicon-fab-native)"
  integration_feasibility: ENGINEERABLE (silicon-photonics-atomic hybrid demonstrated for rubidium, Yb-171; trapped-ion-photonic interfaces standard)
  architecture_d_impact: "Doc 00 K=13 architectural-ceiling caution can be relaxed; arch/07 multi-substrate K-ladder hypothesis tightens (K=13 has an identified achievable substrate). v1 architecture (optical/THz) unchanged; far-future per user direction."
---

## Scope

External literature survey to evaluate whether the K=13 K-nacci compute level — flagged NOT_SUPPORTED in finding 70 due to absence of native 13-DoF photonic basis — is achievable in **atomic** substrates with hyperfine, Zeeman, or rare-earth-crystal-field level structure. Per user direction 2026-05-16, the question is informational ("worth checking", "informs the overall structure"); not a commitment-track inquiry.

**In scope.** Hyperfine sublevels of alkali atoms (Cs, Rb), rare-earth ion energy structure in crystals (Er, Yb, Nd, Dy), NV centers in diamond, trapped ions (Ba, Yb, Sr, Ca), atomic ensemble Dicke states, and donor-spin qudits in silicon. Achievable-mechanism question: can the substrate be coherently prepared, addressed, and read out at d=13?

**Out of scope.** Plasma substrates (sibling agent finding 72). Architectural changes to Architecture D (informational only per user direction). Immediate fab implications.

## Reproducibility table

| Parameter | Value | Source |
|---|---|---|
| Survey date | 2026-05-16 | this finding |
| Search tool | WebSearch + WebFetch (Anthropic Claude harness) | this session |
| Number of WebSearch queries issued | 12 | this session |
| Number of WebFetch attempts | 3 (1 success, 2 gated/redirect) | this session |
| Context input | findings/70, architecture/00, architecture/07 | listed in metadata.related_* |
| Output finding doc | this file | this finding |
| BIBLIOGRAPHY append | tests/lookup_findings/BIBLIOGRAPHY.md (Journal papers section) | this finding |
| New external slugs introduced | 6 (low-2025-13-level-baplus, asaad-2024-16d-sb-donor, ringbauer-2022-d7-qudit, kindem-2020-yb171-yvo4, kang-2024-yb171-ququart, kandala-2025-qudit-fourier-ybtren) | this finding |
| Empirical viability criterion | "demonstrated coherent preparation + addressing + readout at d ≥ 13 in a single information carrier, with reported fidelity numbers" | this finding |

## Method - definitions

**Achievable K=13 substrate.** A physical system in which 13 mutually-distinguishable quantum states are (a) simultaneously stable on a timescale ≥ readout time, (b) coherently addressable by experimentally-routine fields, (c) read out with fidelity > 50% per state (i.e., better than chance for d=13: 1/13 = 7.7%). The 2025 ^137Ba+ benchmark exceeds this by a wide margin (>90% per-state SPAM fidelity).

**Native vs subset.** A *native* 13-level basis is one where 13 emerges from a conservation law / symmetry (e.g., 2F+1 = 13 implies F=6 manifold; native at 13). A *subset* basis is 13 levels chosen from a larger Hilbert space (e.g., 13 out of 24 Zeeman states of 5D_{5/2}). Finding 70 cared about native-13 (Reading C, K=DoF count); this survey cares about achievability at d=13 regardless of naturalness (Reading A, K=recurrence depth, current architecture commit).

**Integration feasibility.** Whether the atomic substrate has been coupled to silicon photonics, photonic crystals, or other GWC-compatible optical platforms in experiment (not just proposal).

## Headline finding — K=13 is demonstrably achievable

The atomic-substrate literature directly contradicts finding 70's "max-demonstrated qudit d=11" verdict. That verdict was substrate-bounded (Bessette et al. 2024 time-bin photonic). In atomic substrates:

- **d=13 trapped ion: demonstrated 2025** (Low et al., npj Quantum Information 11:113, arXiv 2306.03340). ^137Ba+ in 5D_{5/2} metastable manifold. Quoted fidelity: SPAM > 90% (post-selected SPAM error 8.3 ± 0.3% for the full 13-level qudit; error-detection on a 12-level subsystem reduces post-selected SPAM error to 1.0 ± 0.1%). Same paper: protocols extend to d=25 in the same ion species.
- **d=16 silicon donor: demonstrated 2024** (Asaad/Yu/Vaartjes et al., Nature Communications 15:1419, arXiv 2306.07453). Si:^123Sb (antimony donor, I=7/2 nuclear spin, S=1/2 electron spin → electron-nuclear 2×8 = 16-D Hilbert space). Nuclear-spin gate fidelity > 99.8%. Silicon-fab-compatible.
- **Extensibility**: ^137Ba+ to d=25 per Low 2025; Si:^123Sb extensible to 128-D via collective donor schemes per arXiv 2511.06636 (Comparing Schemes for Creating Qudit Graph States from 16- & 128-dimensional Hilbert Space using Donors in Silicon).

The finding 70 K=13 NOT_SUPPORTED verdict stands for photonic substrates (the survey scope it stated). It is **overturned for atomic substrates** by the 2024-2025 experimental literature.

## Atomic system catalog — systems with ≥ 13 accessible levels

### Catalog A: Trapped ions

| Species | Manifold | d available | d demonstrated | Coherence | Reference |
|---|---|---|---|---|---|
| ^137Ba+ | 5D_{5/2} (metastable, 30 s lifetime) | 24 stable states | **d=13 (Low 2025)** | μs-to-s; nonlinear-Zeeman spectroscopy | Low et al. 2025 npj QI [ref:low-2025-13-level-baplus] |
| ^137Ba+ | 5D_{5/2} + 6S_{1/2} combined | 24 + 8 = 32 in static B | d=13 demonstrated; d=25 protocol-ready | Same paper | Low et al. 2025 |
| ^40Ca+ | 4D_{5/2} Zeeman | 6 states (J=5/2) | d=7 demonstrated (Ringbauer 2022) | ms-scale | Ringbauer et al. 2022 Nature Phys [ref:ringbauer-2022-d7-qudit] |
| ^171Yb+ | 2S_{1/2} ground + Zeeman | 4 (ground d=2 + Zeeman) | d=4 ququart × 8 ions (multiqudit processor 2024) | s-scale clock transition | Aksenov et al. 2024 [ref:aksenov-2024-yb171-multiqudit] |
| ^138Ba+ | (no nuclear spin) | Only Zeeman | Lower-d only | — | — |

**Best ion for K=13: ^137Ba+ 5D_{5/2}.** Directly demonstrated at d=13. The non-zero nuclear spin (I=3/2) + J=5/2 metastable D-state combines to 24 stable sublevels; nonlinear Zeeman shifts (away from weak-field linear regime) spectrally separate adjacent transitions for individual addressing. 30 s lifetime of 5D_{5/2} >> typical gate time (~µs to ms).

### Catalog B: Alkali atom hyperfine

The user's prompt stated: "F=6 in cesium ground state has 2F+1 = 13 m_F levels." This is **not correct for the ground state**. Cs-133 has nuclear spin I=7/2 and electron spin J=1/2 in the 6S_{1/2} ground state; F_max = I + J = 7/2 + 1/2 = 4, so the ground-state hyperfine manifolds are F=3 (7 sublevels) and F=4 (9 sublevels) — neither is 13.

F=6 in cesium requires J=5/2 (so F_max = 7/2 + 5/2 = 6), which arises in excited D-state manifolds:
- **6D_{5/2} state**: F = 1,2,3,4,5,6. The F=6 manifold has 2F+1 = 13 m_F sublevels. Hyperfine coupling constants measured: A_hfs = -4.60(5) MHz, B_hfs = 0.23(47) MHz [ref:cs-6d52-hfs-measurement].
- **Lifetime**: The 6D state is short-lived (~ns), dominated by spontaneous decay. Coherent 13-level compute in a ns-lifetime manifold is not directly feasible; the level structure exists but the coherence does not.
- 5p7d D_{5/2} (highly-excited): F up to 6 possible; even shorter lifetime.

**Verdict for cesium**: F=6 manifold with 13 sublevels exists in excited D-states, but lifetimes are too short for compute applications. F=4 ground (9-level) is coherently usable but is d=9, not d=13.

**Rb-87 (I=3/2, ground J=1/2)**: F_max = 2 in ground state; 5 sublevels. Insufficient.

**Rb-85 (I=5/2, ground J=1/2)**: F_max = 3 in ground state; 7 sublevels. Insufficient. F=6 would require excited J=7/2 states.

**Cs and Rb verdict**: Ground-state hyperfine alone is insufficient for d=13 in alkali atoms. Excited D-states with F=6 exist but are not coherence-supporting.

### Catalog C: Rare-earth ions in crystals

Rare-earth ions doped in crystalline hosts (Y_2SiO_5, YVO_4, CaWO_4, YLiF_4) are workhorse quantum-information substrates with extremely long coherence times (>1 hr for ^151Eu^3+ in Y_2SiO_5 at low T) due to 4f-electron shielding by outer 5s/5p shells.

| Ion | Host | Level structure | d accessed | Reference |
|---|---|---|---|---|
| ^171Yb^3+ | YVO_4 (photonic crystal) | 4 hyperfine levels in ^2F_{7/2} ground | d=4 demonstrated | Kindem 2020 Nature [ref:kindem-2020-yb171-yvo4] |
| ^167Er^3+ | CaWO_4 | I=7/2 → 8 nuclear sublevels × electron Zeeman; clock transitions | Spectroscopy + spin-Hamiltonian fit (2026) | arXiv 2601.16362 [ref:erbium-cawo4-2026] |
| ^173Yb^3+ | trensal (molecular) | 4f^{13} 6s^2 multiplet; multi-level qudit | Quantum Fourier Transform demonstrated 2025 | Kandala et al. 2025 Nat Commun [ref:kandala-2025-qudit-fourier-ybtren] |
| ^151Eu^3+ | Y_2SiO_5 | I=5/2 → 6 sublevels (non-Kramers) | Quantum memory (longest coherence) | — |
| Various Ln^3+ | Various | Up to (2J+1)(2I+1) total dim before crystal-field projection | Theoretical proposals for d ≥ 13 | Sankaran et al. 2021 PRX Quantum [ref:sankaran-2021-prx-electronuclear] |

**Sankaran et al. 2021 (PRX Quantum 2:010312)**: theoretical proposal for universal quantum computing using electronuclear wavefunctions of rare-earth ions. Identifies that combined electronic + nuclear Hilbert spaces in rare-earth ions can exceed d=13 (specifically (2J+1)(2I+1) products for higher-J states reach into the 20s and 30s). Specifies addressing protocols. Has NOT been demonstrated at d ≥ 13 experimentally as of 2025.

**Rare-earth-on-photonic-crystal-resonator coupling**: Kindem et al. 2020 (Nature 580:201) demonstrated optical quantum nondemolition measurement of a single ^171Yb^3+ ion qubit in a nanophotonic resonator. Single-ion addressing in a photonic-crystal resonator is engineering-validated; scaling to d=13 in the same architecture is open but no fundamental barrier.

**Verdict for rare-earth**: Theoretical d=13+ achievable; coherence times excellent (the longest in solid-state); silicon-photonic integration demonstrated at lower d. Experimental d=13 in a rare-earth ion is **proposed but not yet demonstrated** as of 2026-05-16 survey.

### Catalog D: NV centers in diamond

| Manifold | d available | d demonstrated | Notes |
|---|---|---|---|
| NV^- electron spin (S=1) | 3 | d=3 (qutrit, well-characterized) | Triplet ground state ^3A_2 |
| NV^- electron + ^14N nuclear (I=1) | 3 × 3 = 9 | d ≤ 6 in practice (selective addressing) | Standard NV-^14N register |
| NV^- + ^13C nuclear bath | Up to 10+ ^13C spins addressable | Multi-qubit, not native qudit | Each ^13C is a qubit, ensemble forms a quantum register |
| Combined NV-^14N-^13C | Variable | Up to ~12 individual nuclear qubits demonstrated in single NV registers | Bradley et al. 2019 PRX 9:031045 |

**Verdict for NV**: NV center natural level structure (S=1 electron × I=1 ^14N = 9-D) does not reach d=13. The ^13C ensemble extension is multi-qubit not multi-level. NV is not the best K=13 substrate.

### Catalog E: Donor spins in silicon

| Donor | Spin structure | d available | d demonstrated | Reference |
|---|---|---|---|---|
| ^31P (phosphorus, I=1/2, S=1/2) | 2 × 2 = 4 | d=4 (electron-nuclear ququart) | Pla 2013 etc. |
| ^123Sb (antimony, I=7/2, S=1/2) | 2 × 8 = **16** | **d=16 demonstrated (Asaad/Yu/Vaartjes 2024)** | [ref:asaad-2024-16d-sb-donor] |
| ^209Bi (bismuth, I=9/2, S=1/2) | 2 × 10 = 20 | Proposed; not yet d=20-demonstrated | — |

**Si:^123Sb is the strongest non-photonic K=13 silicon-compatible candidate.** 16-D Hilbert space (electron-nuclear combined). Gate fidelity >99.8% on nuclear spin. Native to silicon nanoelectronic fabrication. arXiv 2511.06636 proposes scaling to 128-D via collective donor graph states.

For a K=13 use case, 13 of the 16 sublevels would be selected — a "subset basis" in the finding-70 sense, but architecturally sufficient under Reading A (K=recurrence depth).

### Catalog F: Atomic ensemble Dicke states

Dicke states are symmetric collective states of N two-level atoms; the symmetric subspace has N+1 levels. For N ≥ 12 atoms, the symmetric subspace is dimension ≥ 13. Qudit Dicke state preparation has been formulated as a deterministic quantum circuit (Raveh & Nepomechie 2023 arXiv 2301.04989, Raveh-Nepomechie 2024 q-analog extension arXiv 2308.08392). These are *theoretically* accessible at any d; experimental preparation at d=13 in atomic ensembles is not directly demonstrated as a standalone benchmark in this survey (the work is primarily theoretical / quantum-circuit-level).

**Verdict for Dicke states**: Theoretically a clean d=13 candidate (N=12 atoms suffices); experimentally underdeveloped as a compute platform. Not the leading candidate.

## Best candidate K=13 substrate

**Primary recommendation: ^137Ba+ trapped ion in the 5D_{5/2} metastable manifold.**

Justifications:
1. **Directly demonstrated at d=13** (Low et al. 2025, the only experimental d=13 single-atom-qudit demonstration found in this survey).
2. **High fidelity**: > 90% SPAM at d=13, 99% on d=12 error-detected subsystem.
3. **Long coherence**: 5D_{5/2} lifetime 30 s, far exceeding gate time (~µs-ms).
4. **Extensibility**: same paper specifies protocols extend to d=25 in the same ion species. Pathway to d ≤ 25 is engineering, not new physics.
5. **Universal quantum computation primitives partially available**: entangling gates demonstrated at lower d in same group's lineage (Ringbauer 2022, Hrmo 2023 native qudit entanglement). Generalization to d=13 is in progress (Hrmo 2026 efficient algorithm implementation).

**Strong alternative: Si:^123Sb antimony donor.**

Justifications:
1. **Silicon-fab-native** — directly compatible with silicon photonics and silicon nanoelectronics. Integration into Architecture D's silicon-photonic v1 substrate is dramatically simpler than trapped-ion integration.
2. **d=16 demonstrated** (Asaad/Yu/Vaartjes 2024), exceeds d=13 needed.
3. **Sub-K temperatures required** — cryogenic operation is a constraint but not a blocker (silicon-photonic cryo operation is established).
4. **Less mature than trapped-ion compute** — qudit primitives (multi-level entangling gates) are still under development.

**Not recommended as primary** despite long coherence: rare-earth ions in crystals. Excellent coherence (hours), silicon-photonic-crystal-resonator coupling demonstrated at d=4 (Kindem 2020), but d=13 demonstration not yet in the literature.

## Achievable mechanism assessment (per user question 7)

For ^137Ba+ 5D_{5/2}:

| Compute primitive | Status | Reference |
|---|---|---|
| Coherent state preparation (d=13) | DEMONSTRATED | Low 2025 |
| Mode-resolved readout | DEMONSTRATED (single-shot, > 90% per-state) | Low 2025 |
| State engineering / arbitrary single-qudit unitary | DEMONSTRATED (universal gate set at d ≤ 7 in Ringbauer 2022; extending to d=13 in progress) | Ringbauer 2022; Hrmo 2026 |
| Multi-qudit entangling gates | DEMONSTRATED at d ≤ 7 (Hrmo 2023 Nat Commun "Native qudit entanglement"); extending to d=13 not yet published | Hrmo 2023 [ref:hrmo-2023-native-qudit-ent] |
| GWC-analog: mode selection via decoherence | NOT DIRECTLY DEMONSTRATED. Trapped-ion compute does not use decoh-mode-selection paradigm; it uses coherent gate-based compute. | — |
| GWC-analog: K-nacci recurrence operator | NOT DIRECTLY DEMONSTRATED. Would require encoding the K=13 K-nacci sum F(n) = sum_{i=1}^{13} F(n-i) as a unitary operation on the d=13 qudit. Mathematically straightforward (it's a linear map on the d=13 state space); experimentally untested. | — |

**Honest read**: The atomic substrate provides the *Hilbert space* for K=13 compute (achievable). The *compute paradigm* used in atomic-qudit experiments (gate-based, coherent unitary) is not GWC's paradigm (decoh-multiplexed mode selection, fingerprint-output harmonic compute). Mapping K-nacci recurrence onto atomic-qudit operations is mathematically defined but architecturally distinct from how Architecture D treats K=2/3/5/8 in optical chambers. This is a substrate compatibility question, not a feasibility one.

## Integration feasibility (per user question 8)

Three integration pathways evaluated:

### Pathway 1: Trapped ions + silicon photonics
- Ion-photon interfaces are mature (single-photon emission from trapped ions, photonic-bus quantum networking). Recent reviews: Stephenson et al. 2020, Mehta et al. 2020.
- Trap integration with silicon photonic waveguides demonstrated (Mehta 2020 Nature 586:533 "Integrated optical multi-ion quantum logic" — silicon photonic gratings deliver addressing light to ^88Sr+ ions in surface trap).
- ^137Ba+ specifically: less integration work published than ^171Yb+, ^40Ca+, ^88Sr+, but no fundamental barrier.
- **Verdict**: ENGINEERABLE. Existing chip-trap-photonic platforms support multi-ion addressing; extending to ^137Ba+ d=13 qudit compute is engineering.

### Pathway 2: Donor spins + silicon photonics
- Donor-photon interfaces are an active research area (Tyryshkin 2012 phosphorus donor coupling to microwave resonators; Bienfait 2016 phosphorus-microwave-photon coupling). Optical-photon interfaces for Sb donors are less mature.
- Silicon photonics fab is the most established photonic-integration platform; antimony donors are silicon-native.
- **Verdict**: PROMISING but optical-photon coupling to Sb donors is open research. Microwave-photon coupling is more mature.

### Pathway 3: Rare-earth ions + silicon photonics
- Most mature integration pathway among atomic substrates. ^171Yb^3+ in YVO_4 photonic crystal resonator (Kindem 2020). ^167Er^3+ in silicon-photonic-waveguide-coupled crystals (Singh 2020 Nature 580:60 erbium-doped silicon waveguide).
- **Verdict**: BEST INTEGRATION PATHWAY among atomic substrates. But d=13 in rare-earth not yet experimentally demonstrated.

**Multi-substrate Architecture D integration** (per arch/07 §"Multi-substrate K-ladder"): K=2/3/5 → optical chambers, K=8 → plasma pockets (finding 71/72 in flight), K=13 → atomic substrate. The K=13 atomic substrate could be co-located with optical and plasma substrates as a separate region of the chip:
- **Trapped-ion K=13 region**: requires UHV trap + laser delivery; not chip-integrated in conventional sense, but chip-trap technology supports co-fab.
- **Donor-spin K=13 region**: cryogenic operation + microwave addressing; chip-integrated cleanly.
- **Rare-earth K=13 region**: low-T operation + optical addressing; chip-integrated cleanly via photonic-crystal-resonator coupling (Kindem 2020 pathway).

**Realistic far-future scenario**: cryogenic chip-scale system with optical (room-T) → photonic-cooling-link → cryogenic Sb-donor or rare-earth region for K=13. Multi-substrate integration is engineering-heavy but not blocked by physics.

## Honest-negative discipline

Per `[[feedback_intellectual_honesty_first]]`, surface what this finding does NOT establish.

1. **Native 13-DoF basis still not found.** The 137Ba+ d=13 qudit uses 13 of 24 stable sublevels by experimenter choice; it is a *subset basis*, not a basis whose dimension is 13 by conservation law. Finding 70's verdict on Reading C (K=DoF count) at K=13 is NOT overturned for atomic substrates either. What IS overturned is the achievability question (Reading A, K=recurrence depth).

2. **GWC-compute-paradigm transfer is open.** The atomic-qudit experiments use gate-based coherent compute, not decoh-multiplexed mode-selection compute. Mapping Architecture D's K-nacci ladder onto an atomic substrate requires either (a) re-derivation of compute primitives in the atomic paradigm or (b) accepting that K=13 atomic compute uses a different paradigm than K=2/3/5/8 optical compute. Both are intellectually consistent but the choice is non-trivial.

3. **No K-nacci-specific atomic literature.** No paper found in this survey discusses K=13 compute in the Fibonacci/Pentanacci/Tridecanacci recurrence sense. The atomic-qudit work targets universal quantum computation (arbitrary unitaries), not specifically Fibonacci-class recurrences. The K-nacci structural link is GWC-internal; the experiments are not "K-nacci experiments."

4. **Coherence times depend on operating conditions.** ^137Ba+ 5D_{5/2} 30 s lifetime is at very low temperature in UHV trap. Si:^123Sb sub-K cryogenic. Rare-earth-in-crystal 1 hr at sub-K. These conditions are not compatible with room-temperature silicon photonics. Multi-substrate co-location requires a thermal architecture, not just a spatial one.

5. **F=6 in cesium ground state is incorrect** (user prompt). Cesium ground 6S_{1/2} has F=3 or F=4 max, not F=6. F=6 exists in cesium excited 6D_{5/2} but with ns lifetime, unusable for coherent compute. The 13-level achievability comes from trapped-ion D-state Zeeman manifolds (^137Ba+, ^137Cs+ which is not stable, etc.), donor spins, and theoretically rare-earth electronuclear products — not from alkali ground-state hyperfine.

6. **Time-bin and frequency-bin photonic remain bounded.** Bessette 2024 d=11 time-bin in photonics (finding 70) is the photonic ceiling at this time. d=13 in photonics has not been demonstrated. This survey moves the K=13 question to atomic substrates; the photonic part of the question is unchanged.

7. **Architecture D v1 is not changed.** Per user direction, this is informational. No fab changes, no doc 00 commit changes, no immediate v2 path updates. The architectural-ceiling caution in doc 00 (K=13 line, added 2026-05-16 per finding 70) can be relaxed to "achievable in atomic substrate" rather than "potential numerical extrapolation only," but this is a wording change, not an architectural commitment.

## What this means for Architecture D (per user question 6)

### If K=13 is achievable (this survey's verdict — YES):

- **Multi-substrate K-ladder hypothesis strengthens.** Arch/07's framing of K=13 → atomic substrate as a hypothesis ("informational — finding 73 in flight; achievable mechanism question per user 2026-05-16") becomes empirically grounded. K=13 atomic is a real substrate option, not aspirational.
- **K-ladder depth=5 (K∈{2,3,5,8,13}) commit stands.** No truncation to K=8 needed. The depth-5 K-ladder is achievable across multi-substrate integration.
- **Architecture-ceiling flag in doc 00 (K=13 line) can soften.** Current wording: "Practical compute ceiling MAY be K=8. K=13 NOT removed (Reading A K=recurrence-depth remains definitional); flag only." Updated wording: "K=13 native photonic basis NOT_SUPPORTED (finding 70); K=13 atomic-substrate compute SUPPORTED at d=13 (finding 73 — 137Ba+ Low 2025, Si:123Sb Asaad 2024). Multi-substrate integration is the path."
- **v1 architecture (optical/THz, 30-node icosidodecahedron) unchanged.** K=13 atomic substrate is far-future per user direction. v1 has K=13 as one of five K-band tracks; whether those K=13 chambers are physically optical, plasma, atomic, or placeholder is a v2+ decision.

### If K=13 had been not-achievable (counterfactual):

- The K-ladder depth-5 commit would face truncation pressure to K=8.
- arch/07's multi-substrate hypothesis would weaken (no K=13 substrate to put K=13 on).
- Reading C (K=DoF count) interpretation would gain weight as the K=13 architectural-ceiling justification.

The actual finding is the first case. The far-future hypothesis (K=13 atomic) becomes structurally supported.

## Sources

External citations introduced (new BIBLIOGRAPHY slugs queued; see below):

- Low, P., et al. (2025). "Control and readout of a 13-level trapped ion qudit." *npj Quantum Information* 11:113 (May 2025). Originally Low et al. (2023) arXiv 2306.03340. [ref:low-2025-13-level-baplus]
- Asaad, S., Yu, M.J., Vaartjes, T., et al. (2024). "Navigating the 16-dimensional Hilbert space of a high-spin donor qudit with electric and magnetic fields." *Nature Communications* 15:1419 (February 2024). Originally arXiv 2306.07453. [ref:asaad-2024-16d-sb-donor]
- Ringbauer, M., Meth, M., Postler, L., Stricker, R., Blatt, R., Schindler, P., Monz, T. (2022). "A universal qudit quantum processor with trapped ions." *Nature Physics* 18:1053. arXiv 2109.06903. [ref:ringbauer-2022-d7-qudit]
- Kindem, J.M., et al. (2020). "Control and single-shot readout of an ion embedded in a nanophotonic cavity." *Nature* 580:201. [ref:kindem-2020-yb171-yvo4]
- Hrmo, P., et al. (2023). "Native qudit entanglement in a trapped ion quantum processor." *Nature Communications* 14:2242. arXiv 2206.04104. [ref:hrmo-2023-native-qudit-ent]
- Kandala et al. (2025). "Implementing the Quantum Fourier Transform on a molecular qudit with full refocusing and state tomography." *Nature Communications* (in press 2026). arXiv 2512.15611. [ref:kandala-2025-qudit-fourier-ybtren]
- Aksenov, M.A., et al. (2024). "Towards a Multiqudit Quantum Processor Based on a 171Yb+ Ion String: Realizing Basic Quantum Algorithms." *Quantum Reports* 7:19. arXiv 2402.03121. [ref:aksenov-2024-yb171-multiqudit]
- Sankaran, T., et al. (2021). "Universal Quantum Computing Using Electronuclear Wavefunctions of Rare-Earth Ions." *PRX Quantum* 2:010312. [ref:sankaran-2021-prx-electronuclear]
- Steck, D.A. "Cesium D Line Data" (rev. 1.6). https://steck.us/alkalidata — for Cs ground-state hyperfine reference. [ref:steck-cs-dline-data]
- Cs 6D_{5/2} hyperfine measurement: Hyperfine Splitting and Constants of Cesium 5p67d 2D_{5/2}, *Applied Sciences* 10:8178 (2020). [ref:cs-6d52-hfs-measurement]
- arXiv 2601.16362 (2026) "Nuclear quadrupole interaction and zero first-order Zeeman transitions of 167Er3+ in CaWO4." [ref:erbium-cawo4-2026]

Internal references:
- `[[70_k_dof_basis_candidates]]` — finding partially overturned at K=13 (atomic substrate restores achievability)
- `[[architecture/00_state_of_architecture]]` — locked decision 2026-05-16 "K=13 architectural-ceiling flag" can be relaxed in light of this finding
- `[[architecture/07_levers_and_alternative_routes]]` — multi-substrate K-ladder hypothesis section (K=13 atomic line) tightens from "informational" to "structurally supported"
- `[[71_plasma_local_library_search]]` (in flight, sibling) — K=8 plasma question
- `[[72_plasma_k8_external_literature]]` (in flight, sibling) — K=8 plasma external literature

Memory cross-references:
- `[[project_meta_fibonacci_cycles]]` — K-nacci structural framework (K=13 is depth-13 recurrence regardless of substrate)
- `[[project_gwc_nature_information_paradigm]]` — multi-substrate framing as foundational research thesis; this finding is a data point that the K-ladder is physically realizable across multiple substrates
- `[[project_circuit_cipher_qft_path_forward]]` — QFT framing of K-nacci recurrence; QFT on a molecular qudit demonstrated 2025 (Kandala et al. ^173Yb(trensal)) — adjacent to this work
- `[[feedback_intellectual_honesty_first]]` — drove honest-negative section above (native-13-basis still not found; only achievability of d=13)
- `[[feedback_findings_documentation_protocol]]` — finding doc structure
- `[[feedback_dont_dismiss_stigma_tagged_ideas]]` — atomic substrate K=13 had been flagged "far future"; honest engagement with the 2024-2025 experimental literature shows it's closer than the architecture's caution implied

## Limitations

1. **WebSearch + WebFetch survey, not deep literature review.** 12 queries; nature.com paywall encountered on key papers (used arXiv preprint summaries + abstract content where full PDF not accessible). Specialist atomic-physics literature (PRL, PRA, PRX Quantum) accessed via search-result summaries only in some cases.

2. **No coherence time numbers extracted per candidate beyond order-of-magnitude.** A more careful survey would quote specific T_2*, T_2, T_1 numbers per candidate. Current summary uses lifetime numbers from secondary search results.

3. **No direct comparison of compute paradigms.** Atomic-qudit work uses gate-based compute; GWC uses decoh-multiplexed mode-selection. The compatibility question is acknowledged but not deeply analyzed.

4. **F=6 cesium hyperfine claim in user prompt corrected.** This was a minor factual issue in the prompt framing; surfaced as an honest-negative item but did not affect the substantive finding (137Ba+ d=13 is independent of any Cs claim).

5. **Far-future scope respected.** Per user direction, no immediate v2/v3 commitments derived. The finding documents achievability and integration feasibility; architecture changes are deferred to whenever the multi-substrate K-ladder becomes a fab priority.

6. **Survey is timestamp-bounded 2026-05-16.** d=13 demonstration in atomic substrates is recent (Low 2025); more demonstrations are likely in 2026-2027 as the field accelerates.

## What this finding does NOT establish

- Does NOT establish that Architecture D v1 should include atomic substrates. v1 is optical/THz only, unchanged.
- Does NOT establish that K=13 is the K-ladder's natural ceiling — K=21 and beyond are not surveyed here; arch/07 K-ladder depth=5 commit is the architecture choice, not a constraint imposed by this finding.
- Does NOT establish that the 13 levels in ^137Ba+ form a "K=13-natural" basis in the finding-70 (Reading C) sense. They form a *subset* basis sufficient for Reading A (recurrence depth).
- Does NOT propose specific atomic-substrate primitive designs. That is v3+ engineering work conditional on the multi-substrate path being pursued.
- Does NOT supersede finding 70 broadly — finding 70's photonic-substrate verdicts (K=2 SUPPORTED, K=3 SUPPORTED, K=5 SUPPORTED_PARTIAL, K=8 WEAKLY_SUPPORTED, K=13 NOT_SUPPORTED) stand for photonic substrates. This finding extends the K=13 verdict to atomic substrates, where it becomes SUPPORTED.
- Does NOT recommend Reading C (K=DoF count) commitment. Reading A (K=recurrence depth) remains the architecture's committed reading per finding 70 honest-read.

## Memory recommendation

Do NOT create a new memory file. The finding is informational per user direction. The relevant project memories already cover the framing:
- `[[project_gwc_nature_information_paradigm]]` — multi-substrate research thesis
- `[[project_meta_fibonacci_cycles]]` — K-nacci structural foundation
- `[[project_harmonic_compute_paradigm_clean_room]]` — caveat re. importing gate-system frameworks into GWC

If multi-substrate K=13 atomic ever becomes a fab priority, a memory file `project_k13_atomic_substrate.md` should be created with the relevant Low 2025 / Asaad 2024 references and the integration pathway commitment. Not now.

## Recommendation per K value (extended from finding 70 table)

| K | Best candidate basis (finding 70, photonic) | Best candidate substrate (this finding, atomic) | Empirical viability at K | Recommendation |
|---|---|---|---|---|
| 2 | (frequency, intensity) — photonic | Photonic (optical) — current v1 | Trivially supported | Anchor; no test needed |
| 3 | Stokes polarization — photonic | Photonic (optical) — current v1 | Supported (finding 64) | Anchor; auto-axis methodology validated |
| 5 | SAM-OAM hybrid HOPS + frequency — photonic | Photonic (optical) — current v1 | SUPPORTED_PARTIAL (finding 70) | Stage 2.5 falsification test designed |
| 8 | None clean in photonics | Plasma (sibling findings 71/72 in flight) | Open empirical question | Findings 71/72 verdict |
| 13 | None in photonics (max d=11 photonic) | **Atomic — ^137Ba+ trapped ion (d=13 demonstrated Low 2025) or Si:^123Sb donor (d=16 demonstrated Asaad 2024)** | **SUPPORTED at d=13 in atomic substrates** | Multi-substrate hypothesis tightens; v1 unchanged; far-future architectural pathway clarified |
