---
name: 71-plasma-k8-local-library-search
description: "Local-library audit of the Wiggleworm/Prometheus corpus for any evidence (intentional or accidental) of K=8 native compute basis structure in cold-plasma-in-shaped-cavities work. Hypothesis (2026-05-16): plasma supports mode families (Langmuir, ion-acoustic, Alfvén, Bernstein, hybrid, plasmon-polariton, plasma-photonic-crystal, plasma-mirror) that optical-photonic literature does not catalog as an 8-DoF native basis, and finding 70 explicitly flagged 'no native photonic 8-DoF basis identified'. If a plasma mode family is irreducibly 8-element, it would fill the missing K=8 slot. AUDIT: 16 plasma-related artifacts located across plasma_phasing/ (project_prometheus), tests/test_jj_wall_plasma*, time_ledger_theory/lasers_and_plasma_research.txt, and four plasma-related memory files. THREE accidental 8-count incidents found, all symbolic-not-structural: (1) ECR cylindrical-cavity literature reports 'Eight different plasma distribution patterns observed' — but the 8 is a cavity-mode count for one specific experiment, not an irreducible plasma DoF; (2) test_jj_wall_plasma_description.md text-header 'Eight known device strategies for context' — engineering survey of plasma-containment topologies, table actually lists 10 rows; (3) HEXAGONAL_CASCADE_CONCEPT_2026-04-11.txt independently identifies cascade-capture as 'the 8th circuit type' — but that 8 indexes a circuit taxonomy not a plasma DoF. Plasma wave modes catalogued in lasers_and_plasma_research §5 number SIX primary families (Langmuir, ion-acoustic, three Alfvén variants, electron-cyclotron+Bernstein, upper-hybrid, lower-hybrid) — not 8, and with no conservation-law basis that forces 8. Plasma self-organization patterns (§12) are open-ended (hexagonal, square, spiral, honeycomb, stripe, quincunx, filament...) — no natural 8. Plasma optics §16 catalogs 3-4 coherent phenomena. Plasma topological §17 catalogs flux-tube + reconnection topology — not 8-indexed. FDTD hex-prism cavity ran 10 configs (numbered 1-10), used 12-sector angular analysis. PIC torus runs measured 3 drive configs (B/C/D). VERDICT: NONE — the local library does NOT contain evidence of an 8-DoF native plasma compute basis. The three accidental '8s' identified are explanatory coincidences (cavity-mode count, engineering survey rounding, circuit-taxonomy index), not structural 8-fold DoF signatures. The natural-N-DoF criterion from finding 70 is not satisfied by any plasma artifact in the corpus. PLASMA IS NOT THE MISSING K=8 BASIS in our local evidence base. Honest-negative supplemental observation: plasma artifacts focus on geometric concentration (HCP hexagonal lattices, bicone vertex compression, torus circulation, hex prism cavity modes) — the geometric vocabulary mostly aligns with K=2 (hex/binary), K=3 (vertex/tetrahedral cascade), and the 7th harmonic of plasma frequency at concentration (Ga-{7}-coordination resonance target), NOT with K=8. The {7}-fold prevalence in the plasma corpus is suggestive but it is K=7, not K=8, and K=7 is not in the Fibonacci-K-nacci ladder. Recommendations for follow-up are HOLD-DEFER: K=8-in-plasma is not local-library supported; pursuing it requires fresh literature/experimental work, not corpus mining. Stage 2.5 should remain on the SAM-OAM K=5 test per finding 70 Reading-C falsification path, not pivot to K=8-plasma."
metadata:
  type: literature_survey
  status: NULL_FINDING_HONEST_NEGATIVE
  date: 2026-05-16
  authors: rhetroiluso + Claude (Opus 4.7 1M)
  supersedes: null
  related_findings:
    - 70_k_dof_basis_candidates
  related_architecture:
    - 00_state_of_architecture
    - 07_levers_and_alternative_routes
  scope: LOCAL_LIBRARY_AUDIT_ONLY_no_external_search
  verdict_K8_in_plasma_locally_supported: NONE
  search_corpus: prometheus_research_group/geometric_wave_compute + project_prometheus/plasma_phasing + project_prometheus/time_ledger_theory + 4 memory files
  plasma_artifacts_inventoried: 16
  accidental_8_count_incidents: 3
  structural_8_DoF_evidence_found: 0
  recommendation: HOLD_DEFER_K8_plasma_pursuit; Stage 2.5 SAM-OAM-K=5 test per finding 70 remains primary path
---

## Scope

Local-library audit for K=8 native-compute-basis evidence in cold-plasma-in-shaped-cavities work, motivated by finding 70's explicit gap ("no native photonic 8-DoF basis identified"). Hypothesis 2026-05-16: plasma supports rich mode structures (Langmuir, ion-acoustic, Alfvén, Bernstein, hybrid, plasma-photonic-crystal, plasmon-polariton, plasma-mirror) outside the optical-photonics literature that finding 70 catalogued; if a plasma mode family is irreducibly 8-element, it would fill the K=8 slot in the K-nacci-K-equals-DoF Reading C hypothesis.

**In scope.**
- `/root/rhetroiluso/project_prometheus/plasma_phasing/` — full directory
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/test_jj_wall_plasma_description.md` + companion patch script
- `/root/rhetroiluso/project_prometheus/time_ledger_theory/tlt research/research_studies/lasers_and_plasma_research.txt` (3205 lines)
- Memory files: `project_plasma_phasing_geometric_nudging`, `project_glass_plasma_coupling_node`, `project_plasma_dimensional_connection`, `project_cipher_plasma_engineering`
- Recursive grep for "plasma" across `prometheus_research_group/geometric_wave_compute/`

**Out of scope.**
- WebSearch / WebFetch (deliberately excluded per task constraint; external lit-survey runs as parallel agent)
- Other K-band literature surveys (covered by finding 70)
- Architecture modifications (catalog-only per task scope)

## Reproducibility table

| Parameter | Value | Source |
|---|---|---|
| Survey date | 2026-05-16 | this finding |
| Survey type | LOCAL ONLY — no WebSearch/WebFetch | task constraint |
| Plasma artifacts inventoried | 16 (see §Inventory) | this audit |
| File-content reads | 11 files fully read; 5 files grep-scanned | this audit |
| Cited slugs introduced | 0 new external (all references internal) | this finding |
| Empirical criterion (per finding 70) | "Natural N-DoF basis: dimension equals N because of an underlying physical conservation law / symmetry, NOT because experimenter chose N elements from an unbounded set" | finding 70 §Method |
| Reading C definition (per finding 70) | K-nacci K = DoF count of native compute basis at that ladder level | finding 70 §Strong alternative |
| Output finding doc | this file | this finding |

## Method — definitions

**Plasma-related artifact.** Any file in the local corpus that (a) is *about* plasma physics (mechanism, mode, device, cavity, lattice, coherence) at the level of a finding/concept/test/data/script, OR (b) is *adjacent* (plasma-glass sandwich, plasma photonic crystal, plasma optic) and references plasma as a load-bearing physical element. Excludes incidental mentions (e.g., the word "plasma" appearing in a tangentially-cited paper title).

**Natural 8-DoF candidate (per finding 70 criterion).** A plasma mode family where (a) the count of fundamental modes is structurally 8, (b) the 8 emerges from a conservation law or symmetry argument (not "experimenter picked 8 out of unbounded"), and (c) the 8 is irreducible (cannot be factored into smaller-DoF subspaces in a way that makes 8 epiphenomenal). Strong example template: SU(3) octet would qualify on (a)+(b) but was explicitly rejected by finding 70 on the basis-vs-operators distinction. Weak example template: 8-bin frequency qudit fails (a)+(b) per finding 70.

**Accidental 8.** Any occurrence of the count "8" in plasma artifacts where the 8 (a) is a cavity-mode-count for a specific experimental geometry that could equally produce 6 or 10 modes in a different geometry, (b) is an engineering rounding of a survey list, OR (c) is an index in a circuit/component taxonomy unrelated to plasma DoF.

## Inventory — plasma-related artifacts in local library

### A. project_prometheus/plasma_phasing/ (active research direction, 2026-04-09 onward)

| # | Path | Type | Content summary |
|---|---|---|---|
| A1 | `idea_for_exploration.txt` | concept-seed | Plasma as super-resonator; cold-plasma frequency-targeting; photons as magnetic-spin accelerator; DNA 4-letter parallel to 24-cell; plasma-through-defined-geometry for material creation |
| A2 | `GEOMETRY_SHAPES_PLASMA_PROVEN_2026-04-11.txt` | lit-review | ECR cavity ("Eight different plasma distribution patterns observed"); double-cone ignition; conical Z-pinch; levitated dipole; pulsed > continuous; hex+pyramidal vertices for concentration. **Contains the most-prominent accidental-8 in the corpus** (the ECR cavity 8) |
| A3 | `HEXAGONAL_PRISM_DEVICE_2026-04-11.txt` | device-concept | Hex prism cavity for plasma; cites the ECR "8 patterns" as motivation; pulsed-laser drive; engineering parameters |
| A4 | `HEXAGONAL_COUPLED_OSCILLATOR_2026-04-11.txt` | mechanism-concept | Hex lattice as coupled-oscillator network; each cell = bicone resonant filter; shared-wall coupling; layered cascade |
| A5 | `HEXAGONAL_CASCADE_CONCEPT_2026-04-11.txt` | mechanism-concept | Pyramid cascades + hexagon captures + HCP lattice. **Explicit 8-reference**: "This is the 8th circuit type" (CASCADE CAPTURE = torus + bicone + hex lattice combination beyond a 7-type prior taxonomy). Plasma device gets indexed-as-8 in a circuit-component taxonomy unrelated to plasma DoF |
| A6 | `DUAL_TORUS_CONCEPT_2026-04-11.txt` | device-concept | Counter-rotating plasma streams; beat frequency + shear compression + Kelvin-Helmholtz; speed-ratio test matrix at v_1/v_2 = 1.0, 1.618, 1.707, 2.0 |
| A7 | `EXISTING_EXPERIMENTAL_EVIDENCE_2026-04-11.txt` | lit-review | Hex self-organization (Thomas 1994, Chu&Lin 1994); DBD hex/honeycomb/square/spiral/quincunx patterns; pulsing > CW; harmonic cascade to 25th order; counter-stream KH structure; PLX 1000× compression |
| A8 | `FREQUENCY_TARGET_ANALYSIS_2026-04-11.txt` | analysis | TLT dimensional energy boundaries; PIC plasma at 36 THz with 7th harmonic at 254 THz; 70/30 duty cycle at f|t balance; Ga-{7}-coordination resonance target |
| A9 | `GENERATOR_GEOMETRY_ANALYSIS_2026-04-11.txt` | analysis | Torus + bicone PIC configuration; circuit decomposition CIRCULATE → OSCILLATE → CAPTURE; outer-wall density concentration finding |
| A10 | `smilei_dual_torus_config.py` | sim-script | Smilei PIC config for counter-rotating tori |
| A11 | `fdtd_hex_prism.py` + `fdtd_hex_results/` | sim-script + data | FDTD hex prism cavity with 1-6 injection points + center; 10 configurations (numbered 1-10); 12-sector angular analysis. Top-line outputs in `summary.json` |
| A12 | `pic_results/` (config_B, C, D + ANALYSIS_COMPLETE_2026-04-11.txt + COMPARISON_BCD_2026-04-11.txt + DEEP_ANALYSIS_2026-04-11.txt) | PIC data | Three torus+bicone configurations; 34,300-34,500 He-3 events per 400 ns; centrifugal 54-81× outer-wall concentration; geometry-dominant fusion outcome |
| A13 | `pic_results/config_A` | PIC data | Single-stream baseline |
| A14 | `biology/` subdirectory | biology lit + analyses | Water/DNA/24-cell exploration (cross-pollination from plasma device thinking, not directly plasma-DoF) |

### B. prometheus_research_group/geometric_wave_compute/ (active GWC test program)

| # | Path | Type | Content summary |
|---|---|---|---|
| B1 | `tests/test_jj_wall_plasma_description.md` | pre-registered test | Glass-plasma-glass sandwich as shared-wall cluster-coupling node. Drude FDTD; 11-point ω_p sweep; P1-P7 predictions; Phase-1/1b/2/3 + audit. **Contains accidental-8**: "Eight known device strategies for context" header above a 10-row table |
| B2 | `data/2026_05_13_pull/patches/test_jj_wall_plasma.py` | test-patch script | Implementation of B1 against tpu_resim_engine_v2; not yet executed |

### C. project_prometheus/time_ledger_theory/

| # | Path | Type | Content summary |
|---|---|---|---|
| C1 | `tlt research/research_studies/lasers_and_plasma_research.txt` (3205 lines) | comprehensive lit-survey | 17 sections covering plasma physics fundamentals, laser-plasma interactions, plasma waves §5 (Langmuir, ion-acoustic, three Alfvén variants, electron-cyclotron, Bernstein, upper-hybrid, lower-hybrid), fusion, CAP, astrophysical, self-organization §12, coherence/photonic-crystal/plasma-mirror §16, geometric/topological §17 |
| C2 | `tlt research/theory_mapping/lasers_and_plasma_map.txt` | theory-map | Theoretical mapping of C1 content to TLT/dimensional framework |

### D. Memory files (live as of 2026-05-12 onward)

| # | Path | Type | Content summary |
|---|---|---|---|
| D1 | `memory/project_plasma_phasing_geometric_nudging.md` | memory | Plasma phasing direction; FDTD rotational+pulsed+mismatch heat maps; 425-config sweeps; physical experiment design |
| D2 | `memory/project_glass_plasma_coupling_node.md` | memory | PDP-heritage glass-plasma-glass sandwich for cluster-coupling; Drude model; switchable wall topology |
| D3 | `memory/project_plasma_dimensional_connection.md` | memory | Plasma as dual-geometry empirical database; frustrated polygon resonance modes; φ power scaling per dim |
| D4 | `memory/project_cipher_plasma_engineering.md` | memory | Plasma recondensation for custom materials; cipher {2,3} geometry-selection rules; laser + noble gas + shaped containment |

**Total: 16 plasma-related artifacts** (15 in primary corpus; C2 is a theory map that secondary-references C1).

## Per-artifact mode-count summary

### Artifacts with explicit mode/structure counts

| Artifact | Modes/structures documented | Count | Could this be K=8 native? |
|---|---|---|---|
| **A2 GEOMETRY_SHAPES_PLASMA_PROVEN** | ECR cylindrical-cavity literature: "Eight different plasma distribution patterns observed" + double-cone ignition (1 geometry) + conical Z-pinch (cone-angle parametric) + levitated dipole (1 topology) | **8 (for ECR)**, varies elsewhere | **NO — accidental.** The "8 patterns" are cavity-mode-count observed in one ECR experiment (cylindrical cavity, frequency-swept). Different cavity geometry would give different mode count. Not an irreducible plasma DoF; the count is a function of cavity boundary + drive frequency, not a conservation law. Fails finding 70 naturalness criterion (a)+(b) |
| **A5 HEXAGONAL_CASCADE_CONCEPT** | Circuit types in the local circuit-language taxonomy: container, cascade, capture, oscillate, route, store, pulse, **CASCADE_CAPTURE = the 8th** | **8 (as taxonomy index)** | **NO — accidental.** The "8th circuit type" is the index of cascade-capture in a taxonomy of 7+1 GWC circuit primitives. The plasma device gets indexed-as-8 because it's the 8th circuit type catalogued, not because plasma has 8 DoF. The taxonomy could equally be 6 or 10 entries with the same plasma device sitting in the additional slot |
| **A7 EXISTING_EXPERIMENTAL_EVIDENCE** | DBD self-organized patterns: random, hex, honeycomb, disorder, square, spiral, rotating wheel, ... | **open-ended (≥7 documented, no natural cap)** | **NO.** Pattern catalog is unbounded; new patterns reported each year. Fails finding 70 naturalness criterion (b) — no conservation law fixes the count |
| **A11 fdtd_hex_prism.py** | 10 configurations run (1_center_only through 10_three_alternate_pulsed); 12-sector angular analysis (60° / 12 = 30° sectors); 6 hex face midpoints used as injection points (matches hexagonal {6}-fold symmetry, not 8) | **10 configs / 12 sectors / 6 faces** | **NO.** Configs are experimenter choice. Sector count 12 = 2× the natural 6-fold hex symmetry. Hex face count 6 (= K=? — not on K-nacci ladder; closest is K=8 octave). No 8-anything emerges |
| **A12 pic_results/config_B,C,D** | 3 drive-mode comparisons; standing-wave Bz/Ex/Ey; ParticleBinning 200-bin radial profile; 64 circumferential collision cells | 3 configs / 200 bins / 64 cells | **NO.** No 8 anywhere |
| **B1 test_jj_wall_plasma_description.md** | Drude ω_p sweep: 11 points (0.25, 0.50, 0.75, 1.0, 1.125, 1.25, 1.5, 2.0, 3.0, 5.0, 10.0 GHz). γ sweep: 5 points. ω_mod: 3 points. Phases 1-3 + audit. Text header "Eight known device strategies" above 10-row table | **11 / 5 / 3 / 10 in table** | **NO — text-header accidental 8.** The "Eight" is rounded engineering survey language above a table of 10 rows (PDP, plasma metasurface, VO2, microplasma, SWP, DBD, ICP, CCP, 2DEG, photoionized neutral). 10 strategies, not 8 |
| **C1 lasers_and_plasma_research §5** | Langmuir, ion-acoustic, 3× Alfvén variants (shear/compressional/kinetic), electron cyclotron, electron Bernstein, upper hybrid, lower hybrid | **6 primary families (or 8-10 with sub-variants, no natural cap)** | **NO.** Counted as ~6 primary plasma-wave families; with Alfvén sub-variants split out → 8-10. The exact count is taxonomy-choice-dependent: parametric (decay, coalescence, modulational) wave-wave interactions push the count higher; restricting to electrostatic-only drops it lower. No structural reason for "exactly 8". Fails naturalness criterion (a)+(b)+(c) |
| **C1 §12 self-organization patterns** | Dusty crystal (2D hex, 3D bcc/fcc), Coulomb balls, strings, helices, filaments, striations (standing+moving), DBD (hex/square/ring/quincunx), SOC | open-ended | **NO.** Same as A7 |
| **C1 §16 coherent phenomena** | SBS, SRS, plasma gratings, plasma photonic crystals, plasma mirrors | **3-5** | **NO.** Small count, no 8 |
| **C1 §17 geometric/topological** | Flux tubes, magnetic islands (X-point/O-point), plasmoids, reconnection (Sweet-Parker, Petschek, plasmoid-instability) | structural variety | **NO.** Topology classification doesn't map to 8 DoF |

### Artifacts without explicit structure counts

A1, A3, A4, A6, A8, A9, A10, A13, A14, B2, C2, D1, D2, D3, D4 are concept/sim-script/memory artifacts where mode counts are either (a) not documented because the artifact is a concept-seed or design doc, (b) downstream of A2/A7/B1/C1 which are the primary count sources, or (c) about geometric/coupling architecture rather than mode enumeration. None contain independent 8-count signatures.

## K=8 candidate evidence — comprehensive review

Per finding 70 §K=8, the survey criteria for a natural 8-DoF native basis are:
1. **Count.** Modes / structures literally number 8 in the plasma family.
2. **Naturalness.** The 8 emerges from a conservation law or physical symmetry, not experimenter choice.
3. **Irreducibility.** Cannot be factored into smaller-DoF subspaces in a way that makes 8 epiphenomenal.
4. **Empirical viability.** Measured or measurable.

### Candidate 71.1: ECR cylindrical-cavity 8 plasma distribution patterns (A2)

**Mechanism.** Microwave ECR drive at varying frequency creates standing-wave modes in a cylindrical cavity; the spatial evolution of electron density coincides with the standing-wave nodes/antinodes. Literature quoted in A2 cites "eight different plasma distribution patterns observed" by selectively coupling resonant modes in cylindrical cavity.

**Count check.** YES — literal 8 reported.

**Naturalness check.** **FAIL.** The "8" is the number of cavity TE/TM modes observed in one specific cylindrical-cavity ECR setup at the frequencies sampled. A taller cylinder, a different diameter, a different drive-frequency range, or a hex/spherical/cubical cavity would yield a different mode count. The 8 is geometry+drive dependent, not a plasma conservation law. (For comparison: by analogy, you could say "I observed 8 organ-pipe resonances" — the 8 is a pipe-geometry feature, not a property of sound.)

**Irreducibility check.** **FAIL.** Cavity modes factor as (TE/TM × axial × azimuthal × radial) — for a cylindrical cavity, this is the standard mode-index quadruple. The 8 modes are 8 elements selected from an infinite mode catalogue.

**Empirical viability.** Measured (per A2 quote).

**Verdict.** NOT a K=8 native basis. This is the strongest 8-numerical-coincidence in the corpus and was the most-suggestive lead, but fails on (b)+(c).

### Candidate 71.2: Cascade-capture as "8th circuit type" (A5)

**Mechanism.** GWC circuit-language taxonomy enumerates 7 primitives (route, store, oscillate, contain, conduct, pulse, capture from the same-file source documents); cascade-capture = torus + bicone + hex-lattice = the 8th combined circuit type.

**Count check.** YES — literal 8 (taxonomy index).

**Naturalness check.** **FAIL.** The 8 is the index in a circuit-component taxonomy. The taxonomy itself is constructed by the user / authors. The 8 has no structural relationship to plasma DoF; it merely indicates "cascade-capture sits 8th in our list".

**Irreducibility check.** **FAIL.** The 8 is reducible to 7 prior primitives + 1 new compound primitive.

**Empirical viability.** N/A (taxonomy index, not a measurable).

**Verdict.** NOT a K=8 native basis. Accidental indexing.

### Candidate 71.3: "Eight known device strategies" in test_jj_wall_plasma (B1)

**Mechanism.** Engineering survey of plasma-containment device topologies for the glass-plasma-glass cluster-coupling wall: PDP, plasma metasurface, VO2, microplasma, SWP, DBD, ICP, CCP, 2DEG, photoionized neutral.

**Count check.** TEXT header reads "Eight known device strategies for context (PDP is row 1)" — but the table immediately following contains **10 rows**. The "Eight" is rounded survey language, not a literal count.

**Naturalness check.** **FAIL.** Engineering survey item count is curatorial choice, not a conservation law.

**Irreducibility check.** **FAIL.** Each strategy is an independent containment topology; they don't form an 8-irrep structure.

**Empirical viability.** Yes (devices exist; B1 cites Boeuf 2003, Eden & Park 2005, Sakai & Tachibana 2012, etc.).

**Verdict.** NOT a K=8 native basis. Text-header rounding error.

### Plasma wave families (C1 §5) — comprehensive count check

The most natural place a "fundamental 8" could live is the plasma wave family catalogue. C1 §5 lists:
1. Langmuir (electron plasma waves; longitudinal electrostatic)
2. Ion-acoustic (longitudinal electrostatic, low-frequency)
3. Alfvén shear/torsional
4. Alfvén compressional/fast-magnetosonic
5. Alfvén kinetic
6. Electron cyclotron (R-mode parallel; ECRH-relevant)
7. Electron Bernstein
8. Upper hybrid
9. Lower hybrid

This is **9 entries** if Alfvén variants are split (or **6** if Alfvén is one family). The split is taxonomy-choice. No conservation law forces "exactly 8". The corpus does NOT identify a natural-8 plasma-wave decomposition.

Add wave-wave interactions (parametric decay, coalescence, modulational instability) and the count grows higher. Add plasma-photon polariton interactions, magnetoacoustic modes, lower-frequency drift modes (curvature, gradient, etc.) and the count is essentially open-ended.

**Verdict.** Plasma waves are not natively 8-DoF. They are a rich but open-ended mode catalogue, with sub-divisions and combinations determined by which parameter regimes are considered. Fails finding 70 naturalness criterion across the board.

### Glass-plasma-glass Drude sandwich (B1 + D2)

**Mechanism.** Three-layer wall: glass (200 μm, ε_r 4.5) + plasma (1 mm, Drude) + glass. Single-DoF tunable parameter ω_p, scalar.

**Count check.** **FAIL.** The wall has 1 primary tunable DoF (ω_p) + 1 loss DoF (γ) + Fabry-Perot etalon structure (multiple frequencies, not 8). Not 8-DoF.

**Verdict.** NOT a K=8 native basis. Single-DoF switchable wall.

### Plasma photonic crystal (C1 §16.3)

**Mechanism.** Multi-dimensional periodic plasma density modulations forming bandgap structures.

**Count check.** **FAIL.** Photonic crystals have bandgap structure indexed by (band number, k-vector, polarization) — not natively 8.

**Verdict.** NOT a K=8 native basis.

### Plasma mode-coupling product spaces

**Mechanism.** Composite plasma states could in principle be (polarization 3-DoF) × (something 8/3-DoF or so) to form 8-DoF, but no such factorization is documented in the corpus.

**Verdict.** NOT IDENTIFIED.

## Cross-reference against finding 70 K=8 candidate list

Finding 70 evaluated four K=8 candidates and rejected all:
- **K=8.1 SU(3) octet** — 8 Gell-Mann generators, but generators-not-states (rejected)
- **K=8.2 Octonions** — non-associative, infeasible (rejected per Baez 2002 + Adams 2020)
- **K=8.3 8-mode universal multiport interferometer** — Reck/Clements, but "we picked 8 modes" ad-hoc (rejected)
- **K=8.4 8-level frequency-bin qudit** — Imany 2018, but "we picked 8 bins" ad-hoc (rejected)

**Does this audit add a fifth candidate?** **NO.** No plasma mode family in the local corpus satisfies finding 70's naturalness criterion. The three accidental-8 incidents (ECR cavity modes, circuit-taxonomy index, engineering survey rounding) are not native 8-DoF bases; they are explanatory coincidences.

**The K=8 row in finding 70 remains: WEAKLY_SUPPORTED with no native photonic basis identified.** The local-library audit does not move the needle; the gap stands.

## Honest-negative observations

### O1. The plasma corpus is dominated by K=2/K=3/K=7 geometric vocabulary, NOT K=8

The plasma artifacts repeatedly invoke:
- **Hexagonal {6}-fold symmetry** (HCP lattice, DBD hex pattern, hex prism cavity, Coulomb crystal — A3-A7, C1 §12.3). {6} = 2×3 = K=2 × K=3 product space (in K-nacci-as-DoF reading)
- **Tetrahedral / pyramidal vertices** (bicone, HCP vertex, cascade compression — A3-A5, A8-A9). Tetrahedral = K=3 (3-DoF Stokes-analog) per finding 70's polarization framework
- **Torus / circular topology** (A6, A9, A12). Ring topology = K=2 (binary cycle)
- **{7}-fold target** at the plasma 7th harmonic for Ga-coordination resonance (A8). Notably **K=7 is NOT in the Fibonacci-K-nacci ladder** (which is K=2/3/5/8/13). The {7}-prevalence in plasma is a separate phenomenon from K=8

The corpus does NOT exhibit a natural 8-fold geometric/mode/symmetry vocabulary. The most-recurrent counts are 6 (hex), 7 (Ga-coord, ECR cavity), and 12 (sector analysis, dodecahedron-adjacent). None of these is structurally K=8.

### O2. The 7 vs 8 distinction is load-bearing

K=7 is geometrically prominent in plasma work (Ga-{7}-coordination, ECR 7th harmonic, possibly 7-circuit-primitive taxonomy that A5's 8th-circuit-type sits above). K=8 is barely present except in the three accidental incidents flagged above. If the K-nacci-K-equals-DoF reading is correct, the plasma corpus's natural compute basis appears to align with K=7 — which is NOT a K-nacci index. This is consistent with finding 70 reading C's weakness at K=8: there may be a real "8" gap in the K-nacci ladder, and plasma does not fill it.

### O3. The closest plasma "8" to a real DoF claim is finding 58_v2 K=8 stratum behavior in FDTD pilot data

Finding 58_v2 (T-18A v2) classified ENAQT sweet-spot prevalence by drive-K and reported K=8 fraction = 33.3% (3 of 9 curves), the WEAKEST stratum. Finding 58_v2's interpretation: "K=8 stratum + Tetrahedron K=2 have their smoothed peak at decoh ≤ 0.14 ... the K=8 drive sits at ~2× the cavity fundamental (a node of the fundamental mode), so the drive→cavity coupling is weak across the board". This is FDTD-cavity-driven data (not plasma per se), and the K=8 weakness is an artifact of drive-cavity mismatch, not of an 8-DoF basis being inactive.

Finding 63 (T-19 v2 Stage 1 mode-selection) reports the OPPOSITE K-band ordering: K=2 and K=8 lead (55.6% each), K=3 and K=5 lag (11.1% each). The interpretation: "Drive at K=2 leaves the cavity ringing at its natural modes with minimal drive imprint; K=8 (drive at 2.994 GHz, essentially AT the Octahedron fundamental of 3.044 GHz) saturates the fundamental mode and decoherence opens room for sub-dominant modes". Again, this is FDTD cavity dynamics, not plasma DoF.

**Neither finding 58_v2 nor finding 63 supports a plasma-K=8 native basis claim.** They describe FDTD cavity-drive interactions where K=8 is the drive-band index (drive frequency = 2.994 GHz, the τ_8 multiple of cavity fundamental), not a plasma DoF claim.

### O4. The {7,9,11,13} prism prism family (memory thread) is the strongest "near-K=8" empirical signal in the broader corpus, and it falsifies K-as-DoF reading at K=8

The prism family memory entries (`project_prism_chebyshev_attractor`, `project_prism_11fold_near_field_modulator`, `project_prism_13fold_bessel_regime`) document over-representation of 2·cos(2π/N) for N ∈ {5,7,11,13}. **K=8 (octagonal) is conspicuously ABSENT from the prism-attractor family.** The geometries that "ring" in the corpus are {5,7,11,13}, and the plasma {7}-Ga-target sits in this family. K=8 (octave/octagonal) is empirically NOT prevalent in either the prism corpus or the plasma corpus.

This is suggestive of the alternative-reading-A (recurrence-depth) interpretation of K-nacci: the K=8 channel is real as a recurrence-depth label but is NOT a DoF count, and is also NOT obviously prevalent as a geometric attractor in plasma work.

## Verdict

### **VERDICT: NONE.**

The local-library audit identified **0 structural 8-DoF native plasma compute bases** and **3 accidental 8-count incidents** (ECR cavity mode count; circuit-taxonomy index; engineering survey rounding). The plasma artifacts in the corpus do NOT support the hypothesis that plasma natively implements an 8-DoF compute basis.

Per finding 70's naturalness criterion ("basis dimension equals N because of an underlying physical conservation law / symmetry, NOT because experimenter chose N elements from an unbounded set"), no plasma mode family in our local evidence base passes:
- Plasma wave families count ~6-9 with no natural cap (taxonomy-choice-dependent)
- Plasma self-organization patterns are open-ended
- Plasma photonic phenomena are 3-5 mechanisms
- Plasma cavity modes are infinite-but-truncated (cavity-and-drive choice)
- Plasma containment device topologies are an engineering catalogue

The K=8 row in finding 70 remains WEAKLY_SUPPORTED, unchanged by this audit. The local library does not fill the K=8 gap.

### Negative finding is informative — surfaces what is and isn't in the corpus

This is a useful null. It establishes:
1. The plasma corpus is geometrically rich (hex/bicone/torus/HCP/{7}/Ga-coord) but the 8-fold vocabulary is absent
2. The corpus's K-prevalence is K=2 / K=3 / K=7 (the latter NOT in K-nacci) — NOT K=8
3. The handful of K=8 references in plasma work are coincidental indexing
4. There is no "missed K=8" hidden in the local corpus waiting to be re-classified

This argues against pivoting Stage 2.5 to a K=8-plasma falsification test. The primary K=5-SAM-OAM test per finding 70 remains the right falsification path; K=8 work would need fresh external literature or experimental design, not corpus-mining.

## Recommendations for follow-up work

### R1. HOLD — do NOT initiate K=8-in-plasma simulation/fab without external lit-survey first

The local library does NOT support the K=8-in-plasma hypothesis. A new K=8-plasma research thread would need to start from external literature (parallel-agent territory, not local-corpus territory). If the parallel external-search agent surfaces a candidate plasma 8-DoF basis (e.g., 8 plasmon-polariton sub-bands in a specific plasmonic-photonic-crystal architecture, or an 8-band magnetohydrodynamic decomposition not in C1 §5), the LOCAL audit can be re-run on that specific basis. Until then, K=8-in-plasma is unsupported.

### R2. DEFER — Stage 2.5 SAM-OAM K=5 test remains the primary path per finding 70

Finding 70's recommended falsification test is SAM-OAM hybrid 5-DoF drive vs 5-element 3-DoF Poincaré-sampling drive on cipher v12 K=5 chambers. This audit does NOT change that recommendation. Pivoting to K=8-plasma would be a less-grounded path than the queued K=5 test.

### R3. POSSIBLE follow-up — formalize the {5,7,11,13} prism attractor's relationship to K-nacci

The prism family memory thread (Chebyshev attractor, near-field modulator, Bessel regime) catalogues geometric attractors at {5,7,11,13} — none of which is K=8. This may be the real empirical signal in the corpus. A separate finding (not this one) could examine whether the prism family corresponds to a different K-axis (Bessel/cylinder asymptote per the 13-fold thread) than K-nacci. Out of scope for this audit.

### R4. POSSIBLE follow-up — re-derive `lasers_and_plasma_research.txt` §5 against C1 §17 (geometric/topological) for an irrep decomposition

A specialist Lie-theory pass on plasma waves (which §5 doesn't perform) could examine whether plasma waves form an irreducible representation of some symmetry group at a chosen plasma+magnetic-field regime. This would be an external lit-survey task, not a local audit. Listed only for completeness.

### R5. INVENTORY-MAINTENANCE — link plasma memory files to architecture/00 K-ladder table

`project_plasma_phasing_geometric_nudging` and `project_glass_plasma_coupling_node` are not currently cross-referenced from architecture/00's K-ladder table; they should be. This is a documentation maintenance task surfaced by this audit, not a scientific finding.

## Limitations

1. **Local-only constraint.** No external literature checked. A native plasma 8-DoF basis could exist in the external photonics/plasma literature outside our corpus; the parallel external-search agent covers that territory.
2. **Naturalness criterion is partly subjective** (per finding 70 §Limitations). "Open-ended mode catalogue" judgment for plasma waves §5 may be over-rejection; a defender of K=8-as-plasma could argue that "exactly 8" is the natural count if specific Alfvén variants are merged in a particular way. Audit deliberately uses the strict naturalness criterion to avoid false positives.
3. **No reading of the raw .npz files** in `fdtd_hex_results/` beyond what's in `summary.json`. The 10 configurations' detailed field maps (energy, xy_mip, xz_mip, xy_center, xz_center) could in principle contain higher-order modal structure not summarized in the top-line concentration/contrast numbers. Not opened; would require post-processing to examine. Highly unlikely to surface a hidden K=8 (the engine's natural angular discretization is 12-sector, not 8-sector).
4. **No reading of PIC raw_data.** A12 contains config_B/C/D raw simulation outputs (Bz, Ex, Ey, density fields) at 11 snapshots × 3 configs. These were analyzed in `ANALYSIS_COMPLETE`, `COMPARISON_BCD`, `DEEP_ANALYSIS` text docs which I read. No 8-count signature surfaced in those analyses; raw-data re-analysis would require extensive PIC post-processing and is outside this audit's scope.
5. **Memory files dated 33-50 days old** for D1/D3/D4 (per system-reminders during reads). Content reflects 2026-03-26 / 2026-04-09 / 2026-04-12 understanding. Recent plasma work may not be reflected in memories.
6. **C2 (theory map) not read in detail.** Likely secondary-references C1; unlikely to contain a primary structural-8 claim not in C1.

## What this finding does NOT establish

- Does NOT establish that plasma cannot support a K=8 basis. Negative finding is "we did not find evidence in the local corpus"; external literature could surface a candidate.
- Does NOT propose architecture changes. Catalog-only per task scope.
- Does NOT modify any plasma artifact. Read-only audit.
- Does NOT supersede finding 70. This finding extends finding 70 by ruling out the local plasma corpus as a K=8 candidate source.
- Does NOT close the K=8 question. The K=8 row in finding 70 remains WEAKLY_SUPPORTED; this audit adds a small negative data point.
- Does NOT recommend dropping K=8 from architecture. Reading A (K=recurrence-depth) remains well-defined at K=8 per the existing architecture commit (per doc 00 Locked Decisions 2026-05-16).

## Honest-negative discipline section (per `[[feedback_intellectual_honesty_first]]`)

- **The hypothesis was user-favored.** "K=8 might live in plasma" was a fresh, attractive idea. The audit deliberately searched for confirmatory evidence and surfaced three accidental-8s as candidates — each evaluated and rejected on the finding 70 naturalness criterion. No corner-cutting toward a positive verdict.
- **The strongest near-positive (ECR 8 cavity patterns) was directly addressed and rejected for the right reasons** (cavity-geometry dependent, not plasma-DoF dependent).
- **The verdict is NEGATIVE** — informative null, not "we'll keep looking until we find what we want".
- **The user-articulated hypothesis ("optical literature wouldn't catalog plasma DoF") is partly right in spirit** — plasma DOES have rich mode structure outside optical-photonic literature — but that mode structure does not natively quantize to 8 in any way that survives the naturalness criterion.
- **The audit surfaces a genuine surprise** (O2: K=7 is empirically prominent in plasma work, but K=7 is not in the K-nacci ladder) which is a more interesting structural observation than a forced K=8 fit would be.

## Sources

Internal local-library references (no external citations introduced per task scope):

- `[[70_k_dof_basis_candidates]]` — primary parent finding; defines naturalness criterion + K=8 candidate list
- `[[58_v2_t18a_raw_spectra]]` — K=8 stratum behavior in T-13 FDTD pilot (cavity-coupling artifact, not plasma DoF)
- `[[63_t19_v2_stage1_mode_selection]]` — K=2 and K=8 lead mode-swap prevalence (drive-cavity coupling regime, not plasma DoF)
- `architecture/00_state_of_architecture.md` — K-ladder commit (K=2/3/5/8/13); K=13 architectural-ceiling flag
- `architecture/07_levers_and_alternative_routes.md` — Route B chi^(K) alternative interpretation
- `physics/knacci_rg_flow.md` — τ_K asymptotic; τ_8 = 1.99603117973542
- `physics/cortical_cascade_map.md` — K=8 = "device layer" mapping
- `physics/knacci_physical_interpretation.md` — K=8 → eigenvalue ≈ 1.99196; "Device: K=8, growth τ_8"
- `physics/seven_expressions_basis.md` + `physics/fibonacci_bands.md` — K=8 = octonacci mixing on region modes

Local plasma artifacts (all 16 catalogued in §Inventory above; selected primary references):

- `project_prometheus/plasma_phasing/GEOMETRY_SHAPES_PLASMA_PROVEN_2026-04-11.txt` — ECR cavity 8-pattern source
- `project_prometheus/plasma_phasing/HEXAGONAL_CASCADE_CONCEPT_2026-04-11.txt` — "8th circuit type" source
- `project_prometheus/plasma_phasing/HEXAGONAL_PRISM_DEVICE_2026-04-11.txt` + `HEXAGONAL_COUPLED_OSCILLATOR_2026-04-11.txt` + `FREQUENCY_TARGET_ANALYSIS_2026-04-11.txt` + `GENERATOR_GEOMETRY_ANALYSIS_2026-04-11.txt` + `EXISTING_EXPERIMENTAL_EVIDENCE_2026-04-11.txt` + `DUAL_TORUS_CONCEPT_2026-04-11.txt` + `idea_for_exploration.txt` — concept/mechanism docs
- `project_prometheus/plasma_phasing/fdtd_hex_prism.py` + `fdtd_hex_results/summary.json` — FDTD hex-prism simulation
- `project_prometheus/plasma_phasing/pic_results/{ANALYSIS_COMPLETE,COMPARISON_BCD,DEEP_ANALYSIS}_2026-04-11.txt` — PIC torus+bicone analyses
- `project_prometheus/plasma_phasing/smilei_dual_torus_config.py` — counter-rotating tori config
- `prometheus_research_group/geometric_wave_compute/tests/test_jj_wall_plasma_description.md` — "Eight known device strategies" source
- `prometheus_research_group/geometric_wave_compute/data/2026_05_13_pull/patches/test_jj_wall_plasma.py` — JJ wall plasma test patch
- `project_prometheus/time_ledger_theory/tlt research/research_studies/lasers_and_plasma_research.txt` — 17-section plasma lit-survey (§5 plasma waves, §12 self-organization, §16 coherent phenomena, §17 geometric/topological)

Memory cross-references:

- `[[project_plasma_phasing_geometric_nudging]]` — active plasma-phasing research thread
- `[[project_glass_plasma_coupling_node]]` — PDP-heritage glass-plasma-glass sandwich
- `[[project_plasma_dimensional_connection]]` — plasma as dimensional-framework empirical database
- `[[project_cipher_plasma_engineering]]` — plasma recondensation for custom materials
- `[[project_prism_chebyshev_attractor]]` — {5,7,11,13} prism attractor family (relevant to O4: K=7 prevalence vs K=8 absence)
- `[[project_prism_11fold_near_field_modulator]]` + `[[project_prism_13fold_bessel_regime]]` — prism-family continuation
- `[[feedback_intellectual_honesty_first]]` — drove honest-negative reporting
- `[[feedback_findings_documentation_protocol]]` — finding doc structure
- `[[feedback_analysis_documentation_protocol]]` — analysis doc structure

## Memory recommendation

**Do NOT save a new memory file.** This is an honest-negative null finding. Saving "plasma does not natively implement K=8" as a project memory before the parallel external-search agent reports would be premature — external literature could still surface a candidate. The finding doc itself is the durable record. If the external-search agent returns NONE as well, a consolidated `gotcha_k8_plasma_not_native_in_local_or_external.md` memory could be saved at that time; until then, the finding sits as the authoritative local-audit record.

Companion-finding cross-reference is appropriate: when finding 70's Reading C is revisited (after Stage 2.5 SAM-OAM test or external K=8 lit-survey), this finding should be cited as the local-audit baseline confirming K=8 is not hidden in our existing plasma work.
