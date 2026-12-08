# Phase 1 Recommended Tests — Mini-Audit

**Date:** 2026-05-21
**Scope:** 8 RECOMMENDED tests pre-registered as description docs during the cipher v13 marathon's Phase 1 follow-up. This audit verifies each doc meets the locked discipline criteria before execution.

## Audit checklist (per discipline)

For each test, the audit verifies:

1. **Locked predictions BEFORE data pull** — P1, P2, P3, etc. with specific numerical predictions; no post-hoc fitting
2. **Construction-equality null specified** — alternative K values, reading layers, cycle assignments, SM baselines, random vocabs
3. **Verdict gates locked** — VALIDATED / INTERMEDIATE / ANTI_DIRECTION / HONEST_NEG criteria explicit with numerical thresholds
4. **K-cone framework discipline applied** — cycle assignment, K-nacci-per-cycle, static-INDEX vs dynamical-SUB-POSITION-SUM, composite K where applicable
5. **VERTEX-LEVEL specificity** — per-element / per-particle / per-pair predictions, NOT class-level partitions
6. **Data sources cited explicitly** — free public databases / publications named

## Per-test audit results

### Test 1: F-MIXED-K-LANTHANIDE-Z82

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1 ≥80% bracketing at Z=80-84, permutation p<0.001; P2 ²⁰⁸Pb β₂<0.10; P3 K=8 alternative; P4 R_ch dispersion |
| Construction-equality null | PASS | 5 nulls specified: alt K, alt reading layers, alt cycle assignment, SM baselines, random Z anchor |
| Verdict gates locked | PASS | VALIDATED requires P1+P2+(P3 or P4); explicit p<0.001 threshold |
| K-cone discipline | PASS | Parallel K=3+K=5 + K=3+K=8 frameworks; A2 reading per F-TRANSITION-MIXED-K precedent |
| VERTEX-LEVEL | PASS | Per-nucleus bracketing, ²⁰⁸Pb specific check |
| Data sources | PASS | RIPL-3, Raman 2001, FRDM, Angeli-Marinova 2013, ENSDF |

**VERDICT: PASS — execution-ready**

### Test 2: F-IRON-PEAK-CYCLE-BOUNDARY

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1a peak in Z∈{25,26,27} ±5%; P1b 8.5-9.0 MeV range; P2 ⁶²Ni-⁵⁶Fe<0.05 MeV; P3 FWHM Z=24-30; P4 random anchor p<0.01 |
| Construction-equality null | PASS | 5 nulls: alt K, alt cycle boundary, SEMF baseline, random K-nacci terms, alt reading mode |
| Verdict gates locked | PASS | VALIDATED requires P1a+P2+P3+P4; thresholds explicit |
| K-cone discipline | PASS | Static binding observable → SEQUENCE INDEX reading; K=2 primary + K=3 control |
| VERTEX-LEVEL | PASS | Per-nuclide B/A, not "iron region" average |
| Data sources | PASS | AME2020, NuDat, ENSDF, Audi-Wapstra |

**VERDICT: PASS — execution-ready**

### Test 3: F-NUCLEAR-DEFORMATION-CYCLE-MAP

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1 Spearman ρ≥0.4 p<0.001; P2 four magic-Z minima ±0.03; P3 reproduce boundary bracketing; P4 cross-cycle σ within factor of 2 |
| Construction-equality null | PASS | 7 nulls: FRDM/HFB-D1S baselines, polynomial fit, random K, shuffled magic Z, alt reading mode, permutation null on cycle boundaries |
| Verdict gates locked | PASS | VALIDATED requires P1+P2+P3+P4; threshold explicit |
| K-cone discipline | PASS | Dynamical observable → SUB-POSITION SUM reading; per-cycle K-assignment locked Z-band-by-Z-band |
| VERTEX-LEVEL | PASS | Per-Z predictions across Z=10-120 |
| Data sources | PASS | RIPL-3, Raman 2001, FRDM 2016/2020, HFB-D1S, ENSDF |

**VERDICT: PASS — execution-ready (largest corpus of the 8; ~600-800 nuclei)**

### Test 4: F-TRITON-HELION-MIRROR

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1 ΔB within ±20% measured -0.764 MeV; P2 Δr_ch sign+ magnitude ±25%; P3 μ ratio matches 7/5=1.4 within ±0.05; P4 charge-symmetry residual ≤100 keV |
| Construction-equality null | PASS | 5 nulls: K=2/K=3/K=9 composite/K=5, AV18+3-body baseline, random K, alt reading mode, cycle alternatives |
| Verdict gates locked | PASS | VALIDATED requires ≥3/4; consilience-only = VALIDATED per discipline |
| K-cone discipline | PASS | K=3 primary + K=9 nested composite (3 nucleons × 3 quarks); composite reading per K-cone framework |
| VERTEX-LEVEL | PASS | Triton vs helion specifically, not averaged across A=3 |
| Data sources | PASS | AME2020, CODATA 2018, PDG 2022, Angeli-Marinova 2013, ENSDF |

**VERDICT: PASS — execution-ready (especially strong on the 7/5=1.4 ↔ μ ratio prediction)**

### Test 5: F-EXOTIC-HADRONS-K-COMPOSITE

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1 ≥50% within ±10% K=4; P2 K=4 beats K=3 and K=5 at p<0.05; P3 mass/J/ψ in [1.20, 1.45]; P4 Z_b/Z_c ratio within ±15% measured 2.73 |
| Construction-equality null | PASS | 6 nulls: K=2/K=3/K=4/K=5/K=6, constituent-quark baseline, PDG assignment, random K, alt composite reading, diquark/molecular/hadrocharmonium models |
| Verdict gates locked | PASS | VALIDATED requires P1+P2+(P3 or P4); threshold explicit |
| K-cone discipline | PASS | K=4 = 2² composite vocabulary derived per K-cone framework; tetraquark = 2 q-qbar pairs; QCD-connection rationale stated |
| VERTEX-LEVEL | PASS | Per-particle mass predictions, not class-averaged across "exotic hadrons" |
| Data sources | PASS | PDG 2022 exotic hadrons section, LHCb HEPData, Belle II tabulations, Eichten-Olsen review |

**VERDICT: PASS — execution-ready (most novel K-application; bridges to QCD)**

### Test 6: F-MUONIC-CROSS-NUCLEUS-SYSTEMATICS

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1 ratios cluster at Fibonacci at p<0.001; P2 K=2 wins A=1, K=3 competes A=3; P3 ⁴He suppression vs A=4/A=3 scaling; P4 K=2 deviates ≥5% for Z≥8 |
| Construction-equality null | PASS | 6 nulls: K=2/K=3/K=5/K=8, QED baseline, random ratios, alt reading mode, per-vs-across element, alt cycle assignment |
| Verdict gates locked | PASS | VALIDATED requires P1+P2+(P3 or P4) |
| K-cone discipline | PASS | Dynamical observable → SUB-POSITION SUM; K=2 Fibonacci Cycle 1 primary for light nuclei; K=3 begins at A=3 nested composite |
| VERTEX-LEVEL | PASS | Per-nucleus transition energies; specific checks for ⁴He, ¹⁶O magic-number kinks |
| Data sources | PASS | CREMA (Pohl 2010, Antognini 2013), MUSE, Borie 2012, Krauth-Pohl 2021, PDG |

**VERDICT: PASS — execution-ready (nicely tied to Hypothesis B revision direction)**

### Test 7: F-NQR-4

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1a ≥85% within ±0.10; P1b ≥70% within ±0.05; P2 thirteenths beats thirds/sevenths/elevenths at p<0.05; P3 ≥70% vertex-level pattern match; P4 replicate F-NQR-3's 87.7% within ±5% |
| Construction-equality null | PASS | 5 nulls: alt cipher bands (thirds/sevenths/elevenths), random non-cipher fractions, NQR theory baseline, per-Z subset analysis, F-NQR-1+F-NQR-2 reconciliation |
| Verdict gates locked | PASS | VALIDATED requires P1a+P2+(P3 or P4) |
| K-cone discipline | PASS | K=3 PEAK sub-position 1/13 derivation cited from CYCLE_2_SUB_POSITION_DERIVATION §1; constructive-band reading per environment |
| VERTEX-LEVEL | PASS | Per-compound predictions across n≥30 in 4D+ Z≥27 |
| Data sources | PASS | Lucken 1969, Lehrer CRC, Semin 1975, Springer Materials, ICDD/CCDC |

**VERDICT: PASS — execution-ready (properly addresses the F-NQR-3 unregistered direction-finder via fresh pre-registration)**

### Test 8: F-DUAL-PLACEMENT-GM-AM-LANTHANIDE

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1 ≥3/5 within ±5% (replicating Ce-Yb 0.583↔0.5858); P2 isoclinic > non-isoclinic discrimination p<0.05; P3 cipher beats random p<0.01; P4 cipher adds beyond Bleaney |
| Construction-equality null | PASS | 6 nulls: random vocabs [0.1,2.0] and [0,1], non-isoclinic random pairs, Bleaney baseline, alt K vocabs, AM-GM trivial cluster baseline |
| Verdict gates locked | PASS | VALIDATED requires P1+P2+P3+P4 |
| K-cone discipline | PASS | K=3 Tribonacci Cycle 2 SUBSTRATE vocabulary derived from 24-cell isoclinic ±45° geometry; r=1.707 anchor |
| VERTEX-LEVEL | PASS | Per-pair predictions; Ce-Yb specifically called out; isoclinic mirror structure tested |
| Data sources | PASS | Stone 2005, NIST ASD, Carnall-Crosswhite 1977, Edelstein 1971, Conway 1964 |

**VERDICT: PASS — execution-ready (AM-GM compression caveat properly addressed via non-isoclinic null)**

## Aggregate mini-audit verdict

**ALL 8 TESTS: PASS — execution-ready under the locked discipline.**

## Discipline coverage matrix

| Discipline anchor | Tests citing |
|---|---|
| K-cone overlay framework | All 8 |
| Cycle 2 sub-position derivation | 4, 6, 7, 8 |
| Reading-mode domain discipline | All 8 |
| Constructive-band reading | 7, 8 |
| Vertex-level vs class-level | All 8 |
| Feedback cipher no corrections | All 8 |
| Let the data speak | All 8 |
| Test description first | All 8 |
| Consilience discipline | 4, 5 |
| TLT decoherence framework | 1, 3, 6 |
| Cipher multi-layer framework | All 8 |

## Top recommendations for first execution next session

Per the K-cone framework discipline + cross-domain validation power, the recommended execution order is:

### Priority 1 (HIGHEST — execute first)

**F-NUCLEAR-DEFORMATION-CYCLE-MAP** (Test 3)
- WHY: Largest corpus (~600-800 nuclei across Z=10-120) gives strongest statistical power
- HIGH PAYOFF: Tests the entire K-cone framework systematics in one observable
- IF VALIDATES: cipher's K-cone framework has empirical anchor across the full periodic table
- IF DOES NOT VALIDATE: identifies WHICH cycle assignments are wrong (direction-finder for refinement)
- Data freely available; computation tractable in single session

### Priority 2 (HIGH — strong empirical anchors)

**F-NQR-4** (Test 7)
- WHY: Direct replication test of F-NQR-3's 87.7% direction-finder under proper pre-registration
- HIGH PAYOFF: Locks K=3 PEAK 1/13 vocabulary as constructive-band reading for 4D+ NQR
- Cross-validates F-NUCLEON-DUAL-PLACEMENT-DEUTERON's D-state = 1/13 = 7.69% precedent
- Corpus achievable from existing NQR tabulations + F-NQR-3 workdir

**F-TRITON-HELION-MIRROR** (Test 4)
- WHY: Direct extension of F-NUCLEON-DUAL-PLACEMENT-DEUTERON to next-simplest nuclear system
- HIGH PAYOFF: If K=3 framework reads A=3 mirror differences, validates nucleon-scale K=3 across A
- The μ(³H)/|μ(³He)| = 1.401 ↔ cipher 7/5 = 1.4 (0.07% off) is a striking pre-registered anchor
- Data immediately available from CODATA + PDG

### Priority 3 (MEDIUM — exploratory but high-payoff)

**F-IRON-PEAK-CYCLE-BOUNDARY** (Test 2)
- WHY: Connects cipher's K-cone framework to one of nuclear physics' most famous landmarks
- HIGH PAYOFF: If cycle-1/2 boundary at Z≈28 predicts iron peak position, gives cipher a marquee result
- Replicates F-TRANSITION-MIXED-K precedent on a different observable (B/A)
- Data immediately available from AME2020

**F-EXOTIC-HADRONS-K-COMPOSITE** (Test 5)
- WHY: First cipher test at K=4 composite scale; bridges to QCD exotica
- HIGH PAYOFF: Novel K-application; if validates, extends cipher framework beyond standard hadrons
- Lower priority because exotic hadron data more uncertain than nuclear data
- Data freely from PDG + LHCb HEPData

### Priority 4 (MEDIUM-LOW — boundary-extending)

**F-MIXED-K-LANTHANIDE-Z82** (Test 1)
- WHY: Direct extension of F-TRANSITION-MIXED-K's emergent bracketing to next cycle boundary
- Useful but somewhat redundant with F-NUCLEAR-DEFORMATION-CYCLE-MAP at the Z≈82 region
- Could be subsumed into Test 3's broader analysis

**F-DUAL-PLACEMENT-GM-AM-LANTHANIDE** (Test 8)
- WHY: Properly pre-registers a direction-finder; addresses AM-GM compression caveat
- LOWER PRIORITY: smaller corpus (n=5 lanthanide pairs); F-FRUSTRATION-CASCADE-LANTHANIDE-ACTINIDE-BA already queued as cleaner-signal companion
- Best paired with the frustration-cascade test for joint actinide-extended data pull

**F-MUONIC-CROSS-NUCLEUS-SYSTEMATICS** (Test 6)
- WHY: Direct test of Hypothesis B/D revision direction
- MEDIUM-LOW priority because muonic cross-nucleus data quality varies (CREMA has clean μH, μD, μ³He, μ⁴He; heavier muonic data less precise)
- Best executed alongside Test 4 (triton-helion) since both involve light-nuclei nuclear-scale K-cone framework

## Recommended first-session batch

If executing 2-3 tests in the next session under typical token budget:

**Batch A (most decisive)**: Test 3 (F-NUCLEAR-DEFORMATION-CYCLE-MAP) — single test, full periodic-table systematics, maximum information per token

**Batch B (most replicable)**: Test 7 (F-NQR-4) + Test 4 (F-TRITON-HELION-MIRROR) — direct replication of existing direction-finders, smaller data corpus per test

**Batch C (most novel)**: Test 5 (F-EXOTIC-HADRONS-K-COMPOSITE) — first K=4 test, opens new framework reach

Most efficient single-test choice: **Test 3 (F-NUCLEAR-DEFORMATION-CYCLE-MAP)** — covers Tests 1, 2 implicitly via cross-cycle systematics + tests P1-P4 in one analysis.

## Cross-references for execution

- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` — framework spec
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` — sub-position derivation
- `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` — pre-registration discipline
- `cipher_v13/V13_SPEC_AMENDMENT_K_NACCI_PER_CYCLE_2026-05-20.md` — K-nacci-per-cycle locked
- `external_research/SESSION_COMPLETE_SYNTHESIS_2026-05-21.md` + ADDENDUM — session anchors
- `[[cipher-multi-layer-framework]]` (memory)
- `[[tlt-decoherence-framework]]` (memory)
- `[[vertex-level-vs-class-level]]` (memory)
- `[[constructive-band-reading]]` (memory)
- `[[feedback_cipher_no_corrections]]` (memory)

## Status

**MINI-AUDIT COMPLETE 2026-05-21.** All 8 pre-registrations PASS the locked discipline checks. Execution priority order locked. Ready for next-session dispatch.
