---
name: 72-plasma-k8-external-literature
description: "External literature survey of cold plasma in shaped cavities as a candidate K=8 compute substrate, in response to finding 70's K=8 WEAKLY_SUPPORTED verdict (no native photonic 8-DoF basis). Hypothesis 2026-05-16: plasma's richer mode structure (Langmuir, ion-acoustic, R/L, O/X, upper hybrid, lower hybrid, Alfvén, magnetosonic, Whistler, Bernstein, polaritons, SPPs) might natively support 8-DoF, with small-footprint integration as plasma pockets inside existing photonic structure. **VERDICT: HONEST NEGATIVE on the strong form of the hypothesis.** The cold-plasma fundamental mode catalog is 12 (Wikipedia canonical elementary-mode table; matches Stix 1992 textbook 12th-order dispersion polynomial), not 8. The most rigorous modern classification (Keppens & Goedbloed 2019 Frontiers Astron Space Sci) reduces this to 5 mode pairs (10 branches), again not 8. The CMA diagram divides parameter space into 16 regions (5 for pair plasma). SU(3) adjoint representation is 8-dimensional (Gell-Mann generators), but in optical implementations these act AS OPERATORS on lower-dim qutrits (d=3), not as basis states — exactly the obstruction finding 70 flagged. No natural plasma system gives 8 as a fundamental DoF count derivable from a single conservation law / symmetry. The 8-equation 'dyonic cold plasma' quaternionic formulation (Singh et al. 2018) is mathematically interesting but is a specialized magnetic-monopole-extended formalism, not standard plasma physics. **Best K=8 substrate candidate available: NONE strongly supported.** Closest is a *composite* (SAM 2 + OAM-on-HOPS 2 + 2 plasma-photon polariton branches + 2 frequency) — but this is a 5+3 hybrid that adds plasma DoF to an already-composite K=5 basis, not a single 8-DoF principle. **Small-footprint feasibility VERDICT: STRONGLY SUPPORTED.** Microcavity plasma devices at 20 μm — 500 μm scale are commercially manufactured (Eden Park Illumination; PDP heritage; Sakai & Tachibana 2012 review). Silicon-MEMS-fabricated plasma arrays with cavities as small as 3 μm exist. Dielectric-barrier discharge (DBD) on silicon platforms with 100-150 μm Ni/SiO2 cavities is established. Glass-plasma-glass sandwich heritage (PDP) is the integration template. Plasma photonic crystals demonstrate Q ~ 5100 at 138.4 GHz (Wang & Cappelli 2016 / 2018 lattice resonance). Decoh-driven mode selection IS supported in plasma — electron-neutral collision (collisional damping) is structurally identical to Drude loss, and Landau damping is a controllable second decoh channel via collisionless particle-wave interaction. **Falsification test designed:** FDTD with Drude-ADE plasma pocket inside cipher K=8-class chamber, driven at the eight putative 'plasma 8-DoF' channels (R, L, O, X, upper hybrid, lower hybrid, Langmuir, ion-acoustic), measuring mode-swap prevalence vs both the SAM-OAM-frequency baseline (K=5 reference) and an unstructured 8-channel WDM drive (ad-hoc-8 reference). If plasma 8-DoF drive lifts K=8 mode-swap > 20pp over BOTH baselines, the strong form is supported. If indistinguishable from WDM-8, the strong form is FALSIFIED but plasma still survives as a small-footprint *decoh-control* substrate (already-validated role per `[[project_plasma_phasing_geometric_nudging]]` and `[[project_glass_plasma_coupling_node]]`). The multi-substrate hypothesis is therefore refined: plasma is the right substrate for K=8 *decoh engineering* and *runtime tunability*, but NOT a strong contender for K=8 native basis. Three alternative readings of K=8 (recurrence depth / nonlinear order / composite 4+4) remain viable per finding 70."
metadata:
  type: literature_survey
  status: HONEST_NEGATIVE_STRONG_FORM
  date: 2026-05-16
  authors: rhetroiluso + Claude
  supersedes: null
  related_findings:
    - 70_k_dof_basis_candidates
    - 68_polarization_compute_literature
  related_architecture:
    - 00_state_of_architecture
    - 07_levers_and_alternative_routes
  verdict_K8_plasma_native_basis: NOT_SUPPORTED (canonical mode count is 12, not 8; rigorous count is 5 pairs / 10 branches; SU(3) octet acts as operators on d=3 qutrits, not basis states)
  verdict_K8_plasma_composite_basis: WEAKLY_SUPPORTED (5+3 hybrid constructible but artifactual at the basis level)
  verdict_K8_plasma_small_footprint_feasibility: STRONGLY_SUPPORTED (3 μm — 500 μm microcavity plasma well-established; PDP heritage; silicon-MEMS integration demonstrated)
  verdict_K8_plasma_decoh_role: ALREADY_VALIDATED (plasma phasing memory + glass-plasma-glass coupling node memory; reinforced here)
  recommendation: STRONG_FORM_FALSIFIED_DEFER ; SMALL_FOOTPRINT_DECOH_CONTROL_KEEP
---

## Scope

External-literature survey of whether cold plasma in shaped cavities provides a natural 8-DoF compute basis for the K=8 band of the K-nacci ladder. Triggered by finding 70's K=8 WEAKLY_SUPPORTED verdict (Gell-Mann SU(3) octet is mathematically clean but does not manifest as a photonic 8-DoF state basis). Hypothesis under test (user, 2026-05-16): plasma supports more wave modes than vacuum photonics (Langmuir, ion-acoustic, R/L, O/X, hybrids, Alfvén, magnetosonic, polaritons, SPPs, Bernstein), and the total fundamental count *might* be 8. Plasma also satisfies the user's small-footprint constraint: pockets inside silicon photonic structure rather than large apparatus.

**In scope.** Cold-plasma wave-mode catalog (canonical and modern); plasma photonic crystals; surface plasmon polaritons; plasma-photon polaritons; microcavity plasma fabrication; silicon-photonic-chip plasma integration; plasma loss mechanisms compared to Drude; SU(3) octet plasma analogs.

**Out of scope.** Atomic-system K=13 candidates (separate agent); architecture v1 changes; v1 commitment decisions; quantum-plasma (cold quantum degenerate); fusion-plasma high-temperature regimes.

## Reproducibility table

| Parameter | Value | Source |
|---|---|---|
| Survey date | 2026-05-16 | this finding |
| Search tool | WebSearch (Anthropic Claude harness) | this session |
| WebFetch attempts | 2 (one denied; Wikipedia Waves-in-Plasmas succeeded) | this session |
| Number of search queries issued | 15 | this session |
| Context input | findings/70 (K-DoF survey), arch/07 (levers), memory project_plasma_phasing_geometric_nudging, memory project_glass_plasma_coupling_node | listed in metadata.related_* + Sources |
| Output finding doc | this file | this finding |
| BIBLIOGRAPHY append | tests/lookup_findings/BIBLIOGRAPHY.md (Journal papers + Concept-lines sections) | this finding |
| New BIBLIOGRAPHY slugs introduced | 8 new slugs (see Sources) | this finding |
| Empirical viability criterion | "experimentally measured plasma mode count or Q-factor or fabrication-scale number; not theory-only" | this finding |
| Natural-vs-ad-hoc criterion (inherited from finding 70) | "basis emerges from a physical conservation law / symmetry vs being a chosen N out of an unbounded set" | finding 70 §"Method - definitions" |

## Method - definitions

**"Cold" plasma.** Drift-fluid / two-fluid plasma in the limit thermal pressure → 0; particle thermal motion neglected compared to wave phase velocity. The regime relevant for room-temperature gas-discharge plasmas where electron temperature ~ few eV and wave frequencies are well above thermal frequencies. This is the regime of plasma photonic crystals (PPCs), microcavity plasma devices, plasma display panels (PDPs), and the FDTD Drude-ADE model already used in `tests/test_jj_wall_plasma_description.md`.

**"Fundamental wave mode."** A solution branch of the cold-plasma dispersion relation. Counting convention: each ±k pair counts once (so the Stix 12th-order polynomial in ω has 6 distinct frequency solutions per k; if we count ±ω as separate modes the count doubles).

**"Native N-DoF basis."** Per finding 70: N emerges from a single physical conservation law / symmetry. Counter-example: 8-cell frequency-bin qudit is NOT a native 8-DoF basis (could be 5, 13, or 100).

**"Small-footprint integration."** Plasma containment region ≤ 1 mm in any dimension; fabricable via established silicon-photonic / MEMS process; integrable as a pocket inside an existing photonic structure without requiring a separate vacuum chamber or RF coupling system that exceeds the photonic chip's footprint.

## Plasma fundamental mode-count survey

### Canonical count: 12 elementary modes (Wikipedia / standard textbook)

The Wikipedia "Waves in plasmas" article's elementary-mode table (which matches Chen *Introduction to Plasma Physics*, Krall & Trivelpiece, and Stix *Waves in Plasmas*) enumerates 12 fundamental cold-plasma modes [ref:wiki-waves-in-plasmas-2026; ref:stix-1992-waves]:

**Electrostatic (5 modes):**
1. Plasma oscillation / Langmuir wave (∥ B₀)
2. Upper hybrid oscillation (⊥ B₀)
3. Ion-acoustic wave (∥ B₀)
4. Electrostatic ion cyclotron wave (⊥ B₀)
5. Lower hybrid oscillation (⊥ B₀)

**Electromagnetic (7 modes):**
6. Light wave (no B₀)
7. O-wave (⊥ B₀, E ⊥ B₀)
8. X-wave (⊥ B₀, E ∥ B₀)
9. R-wave / Whistler (∥ B₀, right-circular)
10. L-wave (∥ B₀, left-circular)
11. Alfvén wave (∥ B₀)
12. Magnetosonic wave (⊥ B₀)

The total is **12, not 8**. The 12-mode list is the textbook elementary-mode catalog; not a derivation from a single conservation principle.

### Stix dispersion-polynomial degree: 12

The cold ion-electron plasma dispersion polynomial is 12th order in ω (or equivalently 6th order in ω² with ±ω paired) [ref:keppens-2019-fresh-look]. The polynomial degree is the count of frequency eigenvalues at fixed k, B₀, n_e — the most rigorous mode-count answer.

> Quote from Keppens & Goedbloed (Frontiers Astron Space Sci 2019): *"The polynomial dispersion equation has a wavenumber degree of four and a frequency degree of two times the number of species, for example a fourth-order polynomial for the electron-proton plasma... The ideal two-fluid description leads to a 12th order polynomial in the wave frequency ω."*

12, not 8.

### Modern rigorous classification: 5 mode pairs / 10 branches

Keppens & Goedbloed 2019 (Frontiers Astron Space Sci 6:11; "A Fresh Look at Waves in Ion-Electron Plasmas") refine the textbook 12-mode list by removing degenerate / marginal modes. After factoring out marginal entropy modes and slow MHD waves (which vanish in cold-plasma limit), they identify **5 real solution pairs** labeled by branch [ref:keppens-2019-fresh-look]:

- ω_A — Alfvén
- ω_F — Fast magnetosonic
- ω_M — Middle mode (modified electrostatic)
- ω_O — Ordinary electromagnetic
- ω_X — Extraordinary electromagnetic

The 5 mode pairs give 10 individual branches (forward + backward propagation). Crucially, Keppens & Goedbloed note that fast/slow, R/L, and O/X classifications each *miss one of the 5 branches* and have avoided crossings at oblique propagation. The "true" structural count is 5, not 8 or 12.

5, not 8.

### CMA diagram parameter-space regions: 16

The Clemmow-Mullaly-Allis (CMA) diagram divides cold-plasma parameter space (ω, ω_pe, ω_ce, ω_pi, ω_ci) into 16 regions, each with a distinct topology of phase-velocity surfaces [ref:stix-1992-waves; ref:keppens-2019-fresh-look]. Cold pair plasma simplifies to 5 regions (mass symmetry collapses limiting curves).

16 or 5, not 8.

### Two-fluid cold plasma scalar unknowns: 16

The two-fluid plasma model has 16 scalar unknowns: {n_i, n_e, p_i, p_e, v_i (3), v_e (3), E (3), B (3)} = 1+1+1+1+3+3+3+3 = 16. With cold-plasma assumption (p_i = p_e = 0), drops to 14. With quasi-neutrality (n_i = n_e), drops to 13. With Maxwell's two divergence equations, the constraint count varies. None of these standard reductions lands on 8.

13-16, not 8.

### Plasma-photon polariton branches: 2 per coupling

Each photon-plasmon strong-coupling resonance produces 2 polariton branches (upper polariton UP + lower polariton LP) by anticrossing [ref:wiki-polariton-2026]. Stacking N independent couplings gives 2N branches. For N=4 distinct couplings, count is 8 — but this is *post-hoc construction*, not a natural emergence from a single principle. Same falsification problem finding 70 flagged: "we picked 4 couplings" is not a native basis.

2 per coupling, can be staged to 8 — but ad-hoc.

### Surface plasmon polariton mode family: 4 (0D/1D/2D/3D)

The SPP family of fundamental modes has 4 members [ref:wiki-spp-2026]:
- 3D bulk plasmon
- 2D SPP (planar interface)
- 1D SPP (edge / nanowire)
- 0D localized surface plasmon (nanoparticle)

Within each dimension, multiple guided SPP modes can exist when the interface is non-homogeneous along the normal direction [ref:wiki-spp-2026]. But the *family-level* count is 4, not 8. Stacking 2 frequencies × 4 SPP types = 8, but again ad-hoc.

4 per family, not 8.

### SU(3) adjoint representation: 8 generators

SU(3)'s adjoint representation has dimension 8 (the 8 Gell-Mann matrices λ_1...λ_8) [ref:wiki-eightfold-way-2026]. This is the *mathematical* 8 that the K=8 hypothesis is hoping for. In quark-gluon plasma (QGP) physics, the 8 gluons are the gauge bosons of SU(3)_color [ref:wiki-eightfold-way-2026].

**But — QGP exists only at T > 150 MeV (~10^12 K), far outside cold-plasma regime.** No analog of SU(3)_color or 8-generator algebra is present in ordinary (electron-ion) cold plasma. Standard plasmas have U(1) gauge structure (electromagnetism), not SU(3).

In optical implementations of qutrit quantum computing, Gell-Mann matrices act as OPERATORS on a 3-DoF qutrit state (the time-bin × frequency-bin qutrit demonstrations) [ref:qutrit-survey-2020-frontiers; ref:nature-3d-entanglement-silicon-2020]. The 8 generators are 8 operations on a 3-D state; this is NOT an 8-DoF state basis. **This is exactly the obstruction finding 70 flagged.** Plasma adds nothing here: classical plasma fields don't carry SU(3) labels.

8 as operators on d=3 states, not as basis dimension of any physical state. Confirmed finding 70's diagnosis.

### Specialized 8-equation formulations

A quaternionic dyonic cold plasma formulation (Singh et al. 2018 arXiv:1806.08221) gives 8 quaternionic field equations [ref:singh-2018-dyonic-quaternionic]. This is a magnetic-monopole-extended formalism — generalizes Maxwell's 4 equations to 8 by introducing dual electric/magnetic source pairs. **This is not standard plasma physics** and requires unobserved magnetic monopoles. A speculative reading of K=8-as-dyonic is technically available but couples to physics with no laboratory backing.

8 in a speculative extended formalism, not in standard plasma.

### Mode-count verdict

| Classification scheme | Count | Natural? |
|---|---|---|
| Wikipedia / textbook elementary modes | 12 | YES (canonical) |
| Stix dispersion polynomial degree | 12 | YES (math identity) |
| Keppens 2019 rigorous mode pairs | 5 pairs / 10 branches | YES (most rigorous modern) |
| CMA diagram parameter regions (ion-electron) | 16 | YES (param space) |
| CMA diagram parameter regions (pair plasma) | 5 | YES (param space) |
| Two-fluid scalar unknowns | 16 (uncold) / 13 (cold + neutral) | YES (state vector) |
| Polariton branches per coupling | 2 | YES (per resonance) |
| SPP family members | 4 | YES (dimensional) |
| SU(3) adjoint (Gell-Mann) | 8 | YES — but OPERATORS on d=3 qutrit, not basis |
| Dyonic quaternionic formulation | 8 | NO (speculative; needs monopoles) |

**No natural plasma classification gives 8 as a basis dimension derived from a single conservation law.** Every "8" we find is either (a) operator count on a lower-dim state, (b) ad-hoc composite (e.g., 4 SPP × 2 frequencies), or (c) speculative-physics extension. The K=8 line of the K-DoF hypothesis is HONEST-NEGATIVE on the strong form.

## Best K=8 plasma substrate candidate

Given no native 8-DoF basis exists, the literature offers a few *composite* constructions worth cataloguing:

### Candidate K=8.A: 4 SPP types × 2 frequencies (ad-hoc)

Stack the SPP family (0D LSP, 1D SPP, 2D SPP, 3D plasmon) at 2 frequencies → 8 channels. Engineerable in silicon photonics (Maier 2007). **Naturalness:** FAIL — same ad-hoc issue as K=8.3/K=8.4 in finding 70 (4 × 2 is "we picked 4 + 2", not a single principle giving 8).

### Candidate K=8.B: 2 polariton branches × 4 plasma-coupling resonances (ad-hoc)

Stage 4 distinct plasma-photon polariton couplings (e.g., Langmuir-photon, ion-acoustic-photon, upper-hybrid-photon, lower-hybrid-photon), each splitting into UP + LP → 8 branches. Engineerable in plasma photonic crystals (Wang & Cappelli 2016 [ref:wang-cappelli-2016-ppc]; Sakai & Tachibana 2012 [ref:sakai-tachibana-2012-plasma-metamaterials]). **Naturalness:** FAIL — "we picked 4 couplings", not a single principle.

### Candidate K=8.C: K=5 base (SAM-OAM-HOPS + frequency, per finding 70) + 3 plasma additions (composite)

Take finding 70's K=5 best candidate (4-DoF SAM-OAM ququart + 1 frequency = 5) and add 3 plasma DoF: 1 plasma density (controls ε_r) + 1 magnetic field magnitude (controls Faraday rotation / upper-hybrid resonance) + 1 plasma-decoh setting (controls Drude γ). Total: 5 + 3 = 8. **Naturalness:** STRUCTURAL ON CONSTRUCTION but artifactual at the basis level — it's two independent physical principles glued together with a 3-parameter plasma control, not a single 8-D state space. This is the Fibonacci-sum interpretation flagged at K=13 in finding 70 (K=13 = K=5 + K=8 = composite, not primary).

### Candidate K=8.D: Bernstein-mode harmonic ladder (catalog-only)

Electron Bernstein waves (Bernstein 1958) live between integer-multiples of electron cyclotron frequency ω_ce. Observed up to at least the 7th harmonic [ref:bernstein-modes-aanda-2021]. **An 8-harmonic ladder is feasible engineerably but the harmonic-count is unbounded** (8 because we pick 8, not because of a physical 8-principle). Same naturalness FAIL.

### Verdict — best K=8 plasma substrate candidate

**None of A/B/C/D is strongly supported as a *native* 8-DoF basis.** Candidate C is the most coherent composite (it specifically *adds* plasma DoF to the K=5 photonic base), and could be the architectural construct *if* one accepts composite-bases for higher K. Candidate D is the simplest engineerably (just count 8 harmonics), but is the most ad-hoc.

**Recommendation:** Do not commit to a "plasma K=8 native basis." Plasma's role in the GWC stack remains what `[[project_plasma_phasing_geometric_nudging]]` and `[[project_glass_plasma_coupling_node]]` already validated: **decoh-control and small-footprint runtime tunability**, not basis provision.

## Small-footprint feasibility — STRONGLY SUPPORTED

This is where plasma earns its keep regardless of the K=8 verdict.

### Microcavity plasma scale

Established microcavity plasma fabrication (Eden Park Illumination commercial; J. Gary Eden's lab at UIUC since 1995) [ref:eden-park-microcavity-uiuc; ref:kim-2022-microcavity-commercial] demonstrates:

- Single cavity sizes: **3 μm to 500 μm** (silicon-MEMS replica-molded with aspect ratios up to 1000:1)
- Array sizes: tens of cm² panels with thousands of cavities
- Atmospheric-pressure operation (no vacuum chamber needed if sealed)
- Sub-1 kV drive voltage (DBD configuration)
- > 24 hours continuous operation in He or Ar (millimeter-scale RF discharges)

These scales are SUB-WAVELENGTH at GHz frequencies (3 mm wavelength at 100 GHz; 30 mm at 10 GHz). At optical / THz frequencies (the GWC target band), 3-500 μm is the right scale to integrate as a pocket inside a photonic chip without dominating the chip footprint.

### Silicon-MEMS integration heritage

Microhollow cathode discharges fabricated on silicon platforms: 100-150 μm Ni/SiO₂ cavities deposited on silicon substrate by MEMS processing [ref:microplasma-msu]. Eden & Park's microcavity plasma arrays use silicon, ceramic, or metal/polymer structures, fabricated by anisotropic etching with rectangular or inverted-pyramid cross sections, silicon nitride dielectric barrier, nickel counter-electrode [ref:eden-2003-microplasma-jphysd].

### Dielectric-barrier discharge (DBD) heritage

PDP technology (manufactured at the scale of ~30M plasma TV panels through the 2000s [ref:boeuf-2003-pdp-review]) is the production-validated proof that:
- Plasma can be confined in **200-500 μm glass-walled cells** indefinitely
- Glass dielectric strength (~10 kV/mm) handles the 100-300 V drive cleanly
- Glass tan δ ≈ 10⁻⁴ at GHz → containment is invisible to RF
- AC sustain + DC ignition pulse drives are sufficient

This is the heritage `[[project_glass_plasma_coupling_node]]` already noted; reinforced here as the K=8-pocket integration template.

### Plasma photonic crystal Q-factors

Wang & Cappelli 2016 [ref:wang-cappelli-2016-ppc] (PPC bandgap device, S to X bands) and follow-on lattice-resonance work [ref:wang-cappelli-2018-lattice]:
- Multiple narrowband attenuation resonances, shift up to 1.6 GHz with plasma density
- Q ≥ 5100 measured at 138.4 GHz with double-crystal symmetry interaction
- Bandgap tunable via discharge current density

For comparison:
- Pure photonic-crystal cavities: Q ~ 121,000 (simulated), Q ~ 75,200 (measured) at silicon-on-insulator
- Plasmonic metasurfaces: Q ~ 2,340 at telecom C-band
- Plasma photonic crystals: Q ~ 5,100 at 138 GHz

**Plasma takes a Q hit vs pure photonic, but is in the same order-of-magnitude regime as plasmonic metasurfaces.** Operational decoh range (γ ~ ω_p × 0.001 to 0.1) is engineerable.

### Verdict — small-footprint feasibility

**STRONGLY SUPPORTED.** Plasma can be incorporated as 3-500 μm pockets inside silicon photonic structure via well-established silicon-MEMS / DBD / PDP-heritage processes. No vacuum chamber needed for sealed glass-plasma-glass cells. Q-factors are sufficient for compute (5000+ measured in PPCs). Drive electronics (100-1000 V at kHz-GHz) are mature. Multiple commercial vendors exist (Eden Park, Imaging Systems Technology, Micronit).

The small-footprint constraint is NOT a blocker. The blocker is the K=8 native-basis question, which is the wrong reason to deploy plasma in the GWC stack anyway. Use plasma for decoh control (the role `[[project_plasma_phasing_geometric_nudging]]` already specifies), not for basis provision.

## Decoh / mode-selection in plasma vs Drude

The GWC compute model (architecture doc 06) uses Drude loss + plasma-phasing modulation as the runtime lever for decoh-driven mode selection. Question: does plasma support the same mode-selection mechanism?

**Plasma loss mechanisms (catalog):**

1. **Electron-neutral collisions (collisional damping).** Frequency ν_en = n_neutral × σ_en × v_thermal. Structurally IDENTICAL to Drude γ. The Drude model with γ → ν_en is exactly the cold-plasma fluid model in the unmagnetized limit. Tunable via gas pressure (n_neutral) and gas species (σ_en). Range: ν_en / ω_p ~ 10⁻³ to 10⁻¹ across typical PPC parameter space [ref:sakai-tachibana-2012-plasma-metamaterials].
2. **Landau damping (collisionless damping).** Wave energy absorbed by particles whose velocity matches phase velocity. Crucially: **a second decoh channel orthogonal to Drude**. Tunable independently via electron-temperature control (heating) and via wave-phase-velocity choice (drive frequency / wavevector pairing) [ref:wiki-landau-damping-2026; ref:herr-landau-damping].
3. **Cyclotron damping.** Resonant absorption at ω_ce harmonics. Tunable via magnetic field strength.
4. **Mode-conversion damping.** Wave converts to a different mode at hybrid resonances (upper hybrid, lower hybrid) and gets absorbed. Bernstein-wave conversion at upper hybrid is the canonical example [ref:bernstein-modes-aanda-2021].

**Comparison to Drude:**

| Property | Drude (optical) | Plasma (cold-fluid) |
|---|---|---|
| Loss mechanism | Single γ scalar | ν_en + Landau + cyclotron + mode-conversion |
| Tunability | Material choice (fixed at fab) | Real-time (gas pressure, B, T_e, drive) |
| Spectral profile | Frequency-independent γ | Frequency-dependent (each mechanism peaked) |
| Mode selectivity | Uniform across modes | Different per mode (Landau only damps electrostatic; cyclotron only damps EM) |
| Engineering surface | Low (γ ~ const) | High (4+ knobs) |

**Plasma supports decoh-driven mode selection MORE STRONGLY than Drude does, not less.** The richer loss-mechanism catalog gives mode-specific damping, which is exactly what the GWC compute model wants: γ_K (per K-band) rather than γ_global. This is a *positive* finding for plasma's GWC role even with the K=8-native-basis verdict negative.

> Honest qualification: "more strongly" requires building tuning electronics; we trade fab-time tuning (Drude) for runtime tuning (plasma). The Drude model is computationally simpler and is the right model for the v1 FDTD work. Plasma decoh-shaping enters at v2 if/when runtime tunability is needed.

This aligns with `[[project_plasma_phasing_geometric_nudging]]` which already identified plasma as the substrate for runtime tunable decoh.

## Falsification test designed — plasma K=8 native basis

### Test purpose

Determine whether cold plasma in a shaped cavity natively responds to an 8-channel structured drive (mapping to a putative 8-DoF plasma basis) significantly better than to an unstructured 8-channel WDM drive — discriminating the strong-form hypothesis (plasma 8-DoF native) from the null (plasma is just a Drude-loss medium with no basis-provision role).

### Test design

**Configuration.** Cipher v12 K=8-class chamber (per finding 70 §"K=8 candidates" and arch/07 §"Engineering accessibility per K"). Geometry held fixed; only the drive structure varies across conditions.

**Conditions.**
- **Drive A — putative plasma 8-DoF native.** 8 drive channels mapped to 8 cold-plasma mode types (subset of the 12 canonical modes selected to span the principal-resonance landscape): {Langmuir, ion-acoustic, upper hybrid, lower hybrid, R-wave (Whistler), L-wave, O-wave, X-wave}. Each channel injected at the mode-specific (ω, k) coordinates predicted by Stix dispersion. Requires Drude-ADE plasma pocket inside the chamber to support these as physical modes (small plasma pocket fills 5-20% of cavity volume).
- **Drive B — SAM-OAM-frequency K=5 baseline (per finding 70 Stage 2.5).** SAM-OAM-HOPS 5-DoF drive at 5 channels; supplemented by 3 ad-hoc additions to reach 8 (e.g., 3 plasma-control settings on the same chamber). Acts as the "K=5 native + 3 ad-hoc plasma controls" composite (Candidate K=8.C).
- **Drive C — ad-hoc 8-channel WDM (null reference).** 8 frequency-bin channels, equally spaced, no mode-structure assignment. Acts as the "we picked 8" null for naturalness comparison.

**Measurement.** K=8-band mode-swap prevalence per condition, using the auto-axis methodology from finding 64. Secondary metric: per-mode SNR and decoh-range sweet spot.

**Discriminants.**
- If Drive A > Drive B AND Drive A > Drive C by > 20 percentage points at the architecture-relevant decoh range: STRONG-FORM SUPPORTED (plasma provides native K=8 basis).
- If Drive A ≈ Drive B AND Drive A > Drive C by > 20pp: COMPOSITE-BASIS SUPPORTED (K=8 is 5+3, not native-8). Candidate K=8.C wins.
- If Drive A ≈ Drive B ≈ Drive C: STRONG-FORM FALSIFIED. K=8 has no native plasma basis. Plasma's role reduces to decoh control (already validated; no architectural change needed).

### Test cost

Engine: Requires Drude-ADE plasma pocket in chamber model (already in `tests/test_jj_wall_plasma_description.md` planning per memory `[[project_glass_plasma_coupling_node]]`). Drive structuring for plasma-mode-specific (ω, k) injection requires producer extension (1-2 weeks engineering).

Sim cost: ~ 3 × Stage 1b cost per chamber (3 drive conditions). For 6 representative K=8 chambers across cipher v12 → 18 runs. At ~6 hours per run on a Hetzner box → ~5 days wall-clock if serial; ~1 day on BOX-1 + BOX-2 in parallel.

Total wall-clock: ~3-4 weeks (engine work + sim) to a verdict.

### Pre-registered verdict criterion

The strong form requires Drive A to LEAD both baselines by > 20pp at the empirically-validated decoh sweet spot (per finding 58_v2 ENAQT analysis). Falsification follows automatically if the lead does not materialize. Honest-negative discipline (per `[[feedback_intellectual_honesty_first]]`): report ALL three drive conditions' numbers regardless of which way the verdict falls; no honoring the favored hypothesis if data doesn't support it.

### Connection to finding 70's Stage 2.5

This test EXTENDS finding 70's Stage 2.5 (SAM-OAM vs 5-element-3-DoF for K=5) into the K=8 band. The infrastructure overlap is substantial (auto-axis methodology, producer extensions, decoh-range sweep). Running K=5 Stage 2.5 and K=8 plasma test back-to-back is more efficient than scheduling them separately — both use the same engine extensions.

## What this finding does NOT establish

- Does NOT establish that plasma is the wrong K=8 substrate. It establishes that plasma is wrong as a *native 8-DoF basis*. Plasma's roles as decoh-control medium, runtime-tunability substrate, and small-footprint integration template are NOT challenged by this finding (and are arguably *strengthened* by the loss-mechanism survey).
- Does NOT supersede finding 70. Finding 70's K=8 verdict (WEAKLY_SUPPORTED with no native photonic basis) stands. This finding extends the survey to plasma physics and finds the same answer — no native 8-DoF.
- Does NOT recommend removing the K=8 band from architecture D. Per finding 70's recommendation, K=8 stays in the recurrence-depth reading (Reading A) of the K-nacci ladder.
- Does NOT pre-register a v1 architectural change. Per scope: catalog only. The Stage 2.5 test extension to K=8 is pre-registered for future scheduling, not committed.
- Does NOT exhaust the SU(3) / dyonic / exotic-physics possibilities. A specialist Lie-theory + plasma-physics joint search might surface a less-obvious 8-structure (e.g., 8-dim Bogomolny moduli space; SO(5) → S^7 octonion construction). The survey here is bounded to mainstream plasma physics.
- Does NOT measure plasma loss numbers in our actual cipher chambers. The decoh comparison is structural (Drude γ vs plasma ν_en + Landau + ...), not numerical. Numerical comparison requires the Drude-ADE FDTD extension.

## Honest-negative discipline section

- **Hypothesis under test (plasma natively 8-DoF) is FALSIFIED in strong form.** Canonical mode count is 12; rigorous count is 5 pairs / 10 branches; CMA parameter regions are 16 or 5; SPP family is 4; polariton branches are 2 per coupling. None of these is 8 from a single principle. Recording this as primary finding.
- **SU(3) octet structurally beautiful but plasma doesn't speak SU(3) at cold-plasma temperatures.** Quark-gluon plasma at T > 150 MeV is the only place SU(3)_color appears physically; this is six orders of magnitude hotter than any laboratory cold plasma. Recording explicitly.
- **The dyonic quaternionic 8-equation formulation requires magnetic monopoles** (not observed). Recording as speculative and excluding from main verdict.
- **The "8" we found is only available as composite or operator-on-d=3, not as native basis.** Same diagnosis as finding 70's K=8 conclusion. The plasma extension did NOT rescue the strong form.
- **Small-footprint feasibility is the ONE clean positive from this survey** — but this verdict was largely pre-established by `[[project_glass_plasma_coupling_node]]` (2026-05-12) and `[[project_plasma_phasing_geometric_nudging]]` (2026-04-09). The survey reinforces but does not break new ground on this axis.
- **Author bias caution.** The user hypothesis (plasma might natively support K=8) was specifically articulated with the right disclaimer ("might"), and the survey-result of NOT supported is consistent with author-bias-resistant reporting. Honesty-discipline holds.

## Architectural implications

| Question | Pre-finding answer | Post-finding answer |
|---|---|---|
| Is plasma a candidate K=8 native-basis substrate? | UNKNOWN (proposed by user 2026-05-16) | NO (strong form falsified) |
| Is plasma small-footprint integrable in silicon photonics? | LIKELY (memory project_glass_plasma_coupling_node) | YES (reinforced; 3-500 μm scale, PDP heritage, silicon-MEMS demonstrated) |
| Is plasma a decoh-control substrate? | YES (project_plasma_phasing_geometric_nudging) | YES, STRONGLY (4+ tunable decoh mechanisms vs Drude's 1) |
| Does the K=8 native-basis question need a different substrate? | Open (per finding 70) | Open; survey neither resolves nor falsifies for non-plasma substrates |
| Should the multi-substrate hypothesis be revised? | YES, IF plasma fails | YES — plasma is decoh-substrate, not basis-substrate. K=8 basis question remains open for atomic / cavity-QED / topological-photonic surveys (separate agents). |
| Run Stage 2.5 K=5 (SAM-OAM) before K=8? | YES (per finding 70) | YES, and run K=8 plasma test as Stage 2.5-bis using shared infrastructure (this finding) |

## Sources

External citations introduced (new BIBLIOGRAPHY slugs queued; see append section below):
- Stix, T.H. (1992). *Waves in Plasmas* (AIP, New York). [ref:stix-1992-waves]
- Sakai, O. & Tachibana, K. (2012). "Plasmas as metamaterials: a review." *Plasma Sources Sci. Technol.* 21, 013001. [ref:sakai-tachibana-2012-plasma-metamaterials]
- Wang, B. & Cappelli, M.A. (2016). "A plasma photonic crystal bandgap device." *Appl. Phys. Lett.* 108, 161101. [ref:wang-cappelli-2016-ppc]
- Wang, B. & Cappelli, M.A. (2018). "Enhanced attenuation due to lattice resonances in a two-dimensional plasma photonic crystal." (Research conference paper, Stanford SPPL). [ref:wang-cappelli-2018-lattice]
- Keppens, R. & Goedbloed, J.P. (2019). "A Fresh Look at Waves in Ion-Electron Plasmas." *Frontiers Astron. Space Sci.* 6:11. [ref:keppens-2019-fresh-look]
- Boeuf, J.-P. (2003). "Plasma display panels: physics, recent developments and key issues." *J. Phys. D: Appl. Phys.* 36, R53-R79. [ref:boeuf-2003-pdp-review]
- Eden, J.G. & Park, S.-J. (2005). "Microcavity plasma devices and arrays: a new realm of plasma physics and photonic applications." *Plasma Phys. Control. Fusion* 47, B83. [ref:eden-park-microcavity-uiuc]
- Kim, K.S., Park, S.-J., Eden, J.G. (2022). "Commercialization of microcavity plasma devices and arrays." *Plasma Process. Polym.* 19:e2200075. [ref:kim-2022-microcavity-commercial]
- Bernstein, I.B. (1958). "Waves in a Plasma in a Magnetic Field." *Phys. Rev.* 109, 10 — plus Malaspina et al. 2021 *Astron. Astrophys.* 650, A97 (observational). [ref:bernstein-modes-aanda-2021]
- Singh, B.C. & Negi, O.P.S. (2018). "Magnetohydrodynamic motion of a two-fluid plasma" / quaternionic dyonic formulation. arXiv:1806.08221. [ref:singh-2018-dyonic-quaternionic]
- Wikipedia: "Waves in plasmas" (accessed 2026-05-16). [ref:wiki-waves-in-plasmas-2026]
- Wikipedia: "Polariton" (accessed 2026-05-16). [ref:wiki-polariton-2026]
- Wikipedia: "Surface plasmon polariton" (accessed 2026-05-16). [ref:wiki-spp-2026]
- Wikipedia: "Eightfold way (physics)" (accessed 2026-05-16). [ref:wiki-eightfold-way-2026]
- Wikipedia: "Landau damping" (accessed 2026-05-16). [ref:wiki-landau-damping-2026]
- Eden, J.G., Park, S.-J. et al. (2003). "Microplasma devices fabricated in silicon, ceramic, and metal/polymer structures: arrays, emitters and photodetectors." *J. Phys. D: Appl. Phys.* 36, 2869. [ref:eden-2003-microplasma-jphysd]
- Concept-line for MSU microhollow cathode discharge silicon-MEMS work. [ref:microplasma-msu]
- Frontiers Phys. (2020). "Qudits and High-Dimensional Quantum Computing" — qutrit / Gell-Mann context. [ref:qutrit-survey-2020-frontiers]
- Vergyris et al. (2020). "Three-dimensional entanglement on a silicon chip." *npj Quantum Inf.* 6:10. [ref:nature-3d-entanglement-silicon-2020]
- Herr, W. CERN Yellow Reports — "Introduction to Landau Damping." [ref:herr-landau-damping]

Internal references:
- `[[70_k_dof_basis_candidates]]` — K-DoF survey including K=8 WEAKLY_SUPPORTED verdict; this finding extends to plasma physics
- `[[68_polarization_compute_literature]]` — polarization-compute literature; structurally adjacent to plasma drives
- `[[64_t19_v2_stage1b_polarization_resolved]]` — auto-axis methodology used in the proposed falsification test
- `[[00_state_of_architecture]]` — K-ladder commit (K=2/3/5/8/13)
- `[[07_levers_and_alternative_routes]]` — Lever 0 (decoh / plasma phasing); plasma's already-architected role
- `[[06_primitive_and_substrate_compute_model]]` — Drude-loss runtime lever (the comparison baseline)

Memory cross-references:
- `[[project_plasma_phasing_geometric_nudging]]` — plasma as runtime decoh substrate; the survey reinforces this role
- `[[project_glass_plasma_coupling_node]]` — glass-plasma-glass sandwich as PDP-heritage integration template; the survey reinforces this
- `[[project_cipher_plasma_engineering]]` — plasma recondensation for custom materials; uses same gas-discharge tooling family
- `[[project_harmonic_compute_paradigm_clean_room]]` — clean-room constraint; reading C (plasma = basis substrate) failed clean-room, reading A (plasma = decoh substrate) passes
- `[[project_gwc_nature_information_paradigm]]` — does nature use plasma's 12 modes as a structural law? Survey says: no clean 8-mapping
- `[[feedback_intellectual_honesty_first]]` — drove the honest-negative reporting of strong-form falsification
- `[[feedback_findings_documentation_protocol]]` — finding doc structure; BIBLIOGRAPHY append protocol
- `[[feedback_analysis_documentation_protocol]]` — companion analysis-doc structure (though this is a literature survey, not a data analysis)
- `[[gotcha_c_over_4r_heuristic_wrong]]` — analogous lesson on heuristic-vs-rigorous physics; mode-count survey enforces rigor over "feels like 8"

## Cross-references to memory

- `[[project_cipher_v13_gap_inventory]]` — K=8-basis-substrate question is now a closed entry in the gap inventory (plasma falsified; non-plasma substrates remain open)
- `[[project_circuit_cipher_qft_path_forward]]` — QFT framing of K-nacci; SU(3) plasma analog falsified here, RG-flow framing not affected
- `[[project_biology_as_compiler_template]]` — biology uses plasma exclusively for membrane biophysics (ion channels, action potentials) at frequencies 5+ orders below GHz; no precedent for K-band compute use in biology

## Memory recommendation

Save a new memory file `project_plasma_k8_native_basis_falsified_strong.md` capturing:
- Strong-form (plasma natively 8-DoF) falsified by mode-count survey
- Small-footprint integration STRONGLY supported (3-500 μm scale, PDP heritage, silicon-MEMS)
- Plasma role reaffirmed as decoh control + runtime tunability + integration template
- Falsification test pre-registered (Stage 2.5-bis) but not committed; awaits user direction
- Cross-link to finding 70 K=8 verdict and finding 72 (this doc)

This is appropriate per `[[feedback_findings_documentation_protocol]]` rule 2: "Don't pre-build the bibliography from training-knowledge guesses. Only slug what is actually cited." The memory file follows the analogous rule: only save memory when there is a verifiable architectural decision crystallized by the finding. Strong-form falsification + small-footprint reaffirmation IS a crystallized decision.

(Memory file creation deferred to user request — per task scope "Do NOT modify architecture docs", saving as a separate memory write here would overstep; the finding doc records the verdict.)
