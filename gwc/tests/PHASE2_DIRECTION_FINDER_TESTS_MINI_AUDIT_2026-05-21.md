# Phase 2 Direction-Finder Tests — Mini-Audit

**Date:** 2026-05-21
**Scope:** 9 DIRECTION-FINDER tests pre-registered as description docs during the cipher v13 marathon's Phase 2 follow-up. These are LOWER-PRIORITY follow-ups (Phase 1 built the 8 higher-priority recommended tests). This audit verifies each doc meets the locked discipline criteria before execution.

## Audit checklist (per discipline)

For each test, the audit verifies:

1. **Locked predictions BEFORE data pull** — P1, P2, P3, etc. with specific numerical predictions; no post-hoc fitting
2. **Construction-equality null specified** — alternative K values, reading layers, cycle assignments, SM baselines, random vocabs
3. **Verdict gates locked** — VALIDATED / INTERMEDIATE / ANTI_DIRECTION / HONEST_NEG criteria explicit with numerical thresholds
4. **K-cone framework discipline applied** — cycle assignment, K-nacci-per-cycle, static-INDEX vs dynamical-SUB-POSITION-SUM, composite K where applicable
5. **VERTEX-LEVEL specificity** — per-element / per-particle / per-pair predictions, NOT class-level partitions
6. **Data sources cited explicitly** — free public databases / publications named
7. **Framework-development tests flagged** — tests requiring upstream framework work explicitly flagged

## Per-test audit results

### Test 1: F-TOPOLOGY-HYPERFINE-A-SIGN

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1 ≥75% sign match p<0.001; P2 magnitude ratio ±20%; P3 cipher beats alt-modes ≥10pp; P4 per-complex ≥70% |
| Construction-equality null | PASS | 5 nulls: random L/N/R shuffle, alt reading modes (Cone A, bicone, frustration), LFT baseline, per-metal subset, per-geometry subset |
| Verdict gates locked | PASS | VALIDATED requires P1+P2+(P3 or P4); thresholds explicit |
| K-cone discipline | PASS | K=2 Cycle 1 sub-position SUM for dynamical magnitude; ratios {2/3, 3/5, 5/2} as constructive bands |
| VERTEX-LEVEL | PASS | Per-complex predictions; Co(acac)₃, Co(porphyrin), VOSO₄, [Mn(H₂O)₆]²⁺ specific |
| Data sources | PASS | Abragam-Bleaney 1970, Atkins-Symons, Pilbrow 1990, Mabbs-Collison 1992, Pidcock-Wilson |
| Framework-dev flag | N/A | Executable now under existing framework |

**VERDICT: PASS — execution-ready** (stays inside V13-A + V13-A4 validated domain)

### Test 2: F-XANES-2b

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1a ≥80% within ±0.05; P1b ≥65% within ±0.025; P2 cipher beats random p<0.001 and globally-fixed p<0.01; P3 pentagonal-Ln sub-mode ≥70%; P4 K=3 PEAK 1/13 at heavy elements |
| Construction-equality null | PASS | 7 nulls: random same-cardinality, globally-fixed sets, cipher-prime alternatives, LFT baseline, per-edge subset, F-XANES-2 re-test, F-NQR reconciliation |
| Verdict gates locked | PASS | VALIDATED requires P1a+P2+(P3 or P4); thresholds explicit |
| K-cone discipline | PASS | K=2 primary + K=3 sub-mode for heavy elements; constructive-band reading with environment-conditional band table |
| VERTEX-LEVEL | PASS | Per-compound predictions across n≥80; explicit per-symmetry band assignment |
| Data sources | PASS | IXAS, SAMSON, ESRF, Westre 1997, Wong 1984, Kosugi 1984, de Groot 2005 |
| Framework-dev flag | N/A | Executable now |

**VERDICT: PASS — execution-ready** (properly applies constructive-band sharpening to F-XANES-2 INTERMEDIATE)

### Test 3: F-AQUA-1b

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1a ≥75% within ±5°; P1b ≥60% within ±2.5°; P2 within ±10pp of F-AQUA-1 replication; P3 bicone N/2 alternative; P4 random null p<0.001 |
| Construction-equality null | PASS | 6 nulls: random uniform angular, alt N values, FW theory baseline, per-frame vs cross-frame, bicone vs non-bicone, cross-video |
| Verdict gates locked | PASS | VALIDATED + VALIDATED-WITH-CAVEAT-REMOVAL + INTERMEDIATE + ANTI_DIRECTION + HONEST_NEG all explicit |
| K-cone discipline | PASS | Cycle 1 K=2 angular-eigenmode canonical_pts; bicone-doubled per Mössbauer-anchored reading available |
| VERTEX-LEVEL | PASS | Per-peak per-frame predictions; no across-frame averaging |
| Data sources | PASS | Cattaneo 2024 supplementary video; Bechhoefer 1995; Edwards-Fauve 1994 |
| Framework-dev flag | N/A | Executable now; requires raw-video digitization (labor-intensive) |

**VERDICT: PASS — execution-ready** (properly applies `[[feedback_verify_summary_stats_against_raw]]` to F-AQUA-1)

### Test 4: F-CYM-1b-EXP

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1a ≥80% within ±3°; P1b ≥65% within ±1.5°; P2 ≥2/3 mode-shape match; P3 ±10pp of F-CYM-1b-SIM; P4 cross-N frustration cascade |
| Construction-equality null | PASS | 6 nulls: random angular, alt N values, plate-vibration theory baseline, per-frequency subset, per-thickness subset, F-CYM-1b-SIM cross-check |
| Verdict gates locked | PASS | VALIDATED + VALIDATED-WITH-CAVEAT-REMOVAL + INTERMEDIATE + ANTI_DIRECTION + HONEST_NEG all explicit |
| K-cone discipline | PASS | Cycle 1 K=2 angular-eigenmode at canonical_pts(7); frustration cascade {5,7,9,11,13} at 7-position |
| VERTEX-LEVEL | PASS | Per-mode per-nodal-line predictions; not "average mode pattern" |
| Data sources | PASS | New physical experiment + Leissa 1969, Schaadt-Tuller 2006, Tang-Wong 2010, Lee-Singer 1994 |
| Framework-dev flag | N/A | Executable but requires physical-experimental infrastructure (plate procurement + lab time) |

**VERDICT: PASS — execution-ready** (with physical-experimental dispatch caveat; not pure-analysis)

### Test 5: F-PDR-1

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1 ≥70% mode-count within ±1; P2 ≥60% centroid within ±0.5 MeV; P3 ≥3 nuclei ±20% on B(E1) strength; P4 cipher beats random p<0.05 |
| Construction-equality null | PASS | 7 nulls: random 5-element integer vocab, alt K values, RQRPA/HFB+QRPA baselines, A-range subset, Z-range subset, F-PHOTONUC-1 reconciliation, random cascade-anchor |
| Verdict gates locked | PASS | VALIDATED requires P1+P2+P4; thresholds explicit |
| K-cone discipline | PASS | Dynamical observable → K=3 sub-position SUM; cycle assignment per A-band locked; frustration cascade {5,7,9,11,13} ↔ magic number intruders |
| VERTEX-LEVEL | PASS | Per-nucleus predictions; not class-averaged across "Sn isotopes" |
| Data sources | PASS | Tonchev 2017, Endres 2010, Savran-Aumann-Zilges 2013, Heyde-von Neumann Cosel-Richter 2010, HIGS/S-DALINAC, ENSDF |
| Framework-dev flag | N/A | Executable now |

**VERDICT: PASS — execution-ready** (right observable resolution; PDR is mode-resolved vs GDR's continuum-smeared)

### Test 6: F-DUAL-PLACEMENT-GM-AM-ALL-CYCLE-PAIRS

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1 ≥60% per cycle within ±5% of gm/am; P2a cross-cycle in ≥2/3 cycles; P3 boundary null; P4 cipher beats all baselines per cycle |
| Construction-equality null | PASS | 7 nulls: random vocab [0.1,2.0], random vocab [0,1], non-isoclinic pairs, AM-GM trivial baseline, Bleaney baseline, cross-cycle K-swap, per-property subset |
| Verdict gates locked | PASS | VALIDATED-CROSS-CYCLE + VALIDATED-CYCLE-2-SPECIFIC + INTERMEDIATE + ANTI_DIRECTION + HONEST_NEG all explicit |
| K-cone discipline | PASS | Per-cycle K-nacci limits + sub-position structure; K=2 cycle-1, K=3 cycle-2, K=5 cycle-3 |
| VERTEX-LEVEL | PASS | Per-pair predictions; specific Ce-Yb, Fe-Co, U-Es etc. called out |
| Data sources | PASS | Stone 2005, Abragam-Bleaney 1970, NNDC, Slater 1964, Clementi 1967, Carnall-Crosswhite 1977, Edelstein 1971, Conway 1964 |
| Framework-dev flag | N/A | Executable now |

**VERDICT: PASS — execution-ready** (proper cross-cycle extension of F-DUAL-PLACEMENT-GM-AM-LANTHANIDE)

### Test 7: V13-A4-FOLLOWUPS (combined Landé + K=6 null + actinide extension)

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1 ≥7/13 Ln within ±10% at Landé K=3; P2 K=6 vs K=3 adversarial null head-to-head; P3 ≥5/10 An at K=5 within ±15%; P4 cipher beats RS+Landé+Hund baseline |
| Construction-equality null | PASS | 7 nulls: V13-A4 baseline replication, K=6 vs K=3, K=5 vs K=3 at An, random K, RS+Landé+Hund baseline, per-J subset, cross-cycle K-swap |
| Verdict gates locked | PASS | VALIDATED-LANDE-CORRECTION + VALIDATED-COMPOSITE + VALIDATED-CYCLE-PROGRESSION + INTERMEDIATE + ANTI_DIRECTION + HONEST_NEG all explicit |
| K-cone discipline | PASS | Cycle progression with Z-band → K-per-cycle locked; 4f at Cycle 2 K=3; 5f at Cycle 3 K=5 |
| VERTEX-LEVEL | PASS | Per-ion predictions; Pr³⁺, U³⁺ specific examples; not class-averaged |
| Data sources | PASS | Stone 2005, Carnall-Crosswhite 1977, Edelstein 1971, Conway 1964, Bleaney 1972 |
| Framework-dev flag | N/A | Executable now; combines three direction-finders into single test |

**VERDICT: PASS — execution-ready** (combined test addresses three V13-A4 INTERMEDIATE direction-finders; properly addresses K=6 adversarial null per K-cone framework discipline)

### Test 8: F-CMB-AXIS-DERIVATION

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS (Phase B locked upon Phase A completion) | P1a ±30° loose; P1b ±15° tight; P2 quasar alignment ±15°; P3 cipher beats random p<0.001 |
| Construction-equality null | PASS | 5 nulls: 10000 random axes, alt K-per-cycle, alt K-cone vertex, ΛCDM baseline, per-anomaly subset |
| Verdict gates locked | PASS | VALIDATED + VALIDATED-LOOSE + INTERMEDIATE + ANTI_DIRECTION + HONEST_NEG + NEEDS-UPSTREAM-FRAMEWORK-WORK all explicit |
| K-cone discipline | PASS | Cycle 5+ K=13 cosmic scale (untested anchor; this test would establish OR falsify); galactic-toroid + K-cone overlay consolidation needed |
| VERTEX-LEVEL | PASS | Single (l, b) specific direction prediction; not "general anisotropy expected" |
| Data sources | PASS | Planck 2018, WMAP 9-year, Schwarz-Starkman-Huterer-Copi 2016, Hutsemekers et al. quasar polarization |
| Framework-dev flag | **FLAGGED** | NEEDS-UPSTREAM-FRAMEWORK-WORK explicitly flagged in metadata + status; Phase A (K=13 derivation + projection rule + galactic-toroid consolidation) BLOCKS Phase B execution |

**VERDICT: NEEDS-UPSTREAM-FRAMEWORK-WORK** (pre-registration locks methodology; Phase A framework formalization required before Phase B can run. Pre-registration is COMPLETE; execution is NOT pure-analysis-now-ready.)

### Test 9: F-COSMOLOGICAL-SYMMETRY-TOPOLOGY

| Check | Status | Notes |
|---|---|---|
| Locked predictions | PASS | P1 asymmetry direction within ±30° of cipher prediction; P2 Minkowski signature differs from ΛCDM p<0.05; P3 chirality asymmetry p<0.01; P4 cross-observable consistency ±30° |
| Construction-equality null | PASS | 6 nulls: ΛCDM baseline, 10000 random axes, random smoothing scales, per-observable subset, random chirality null, F-CMB-AXIS-DERIVATION cross-check |
| Verdict gates locked | PASS | VALIDATED-TOPOLOGY-AXIS + VALIDATED-PARTIAL + INTERMEDIATE + ANTI_DIRECTION + HONEST_NEG all explicit |
| K-cone discipline | PASS | Cycle 5+ K=13; topology axis at cosmic scale per `[[project_cipher_two_axis_domain_split]]`; symmetry-class classifier per `[[project_cipher_as_symmetry_class_classifier]]` |
| VERTEX-LEVEL | PASS | Per-region topology classification; not "average cosmic topology"; specific (l, b) directions per observable |
| Data sources | PASS | Planck 2018, Hansen et al. 2004, Hoftuft et al. 2009, SDSS-IV/DESI, Codis et al. 2018, Tempel et al. 2013, Wang-Kang 2017 |
| Framework-dev flag | N/A | Executable NOW under existing framework (does NOT require upstream framework work like F-CMB-AXIS-DERIVATION); companion to F-CMB-AXIS-DERIVATION |

**VERDICT: PASS — execution-ready** (testable now at categorical / topology axis; companion to F-CMB-AXIS-DERIVATION that handles numerical axis derivation)

## Aggregate mini-audit verdict

**8 of 9 TESTS: PASS — execution-ready under locked discipline**
**1 of 9 TESTS: NEEDS-UPSTREAM-FRAMEWORK-WORK (F-CMB-AXIS-DERIVATION; Phase A blocked)**

All 9 pre-registrations are COMPLETE. Execution-readiness varies per test:
- 7 tests pure-analysis executable
- 1 test (F-CYM-1b-EXP) requires physical-experimental dispatch
- 1 test (F-CMB-AXIS-DERIVATION) requires upstream framework work

## Discipline coverage matrix

| Discipline anchor | Tests citing |
|---|---|
| K-cone overlay framework | All 9 |
| Cycle 2 sub-position derivation | 1, 2, 5, 6, 7 |
| Reading-mode domain discipline | All 9 |
| Constructive-band reading | 1, 2, 5, 6 |
| Vertex-level vs class-level | All 9 |
| Feedback cipher no corrections | All 9 |
| Let the data speak | All 9 |
| Test description first | All 9 |
| Verify summary stats against raw | 3, 4 |
| Falsifiers as direction-finders | 5, 6, 9 |
| Two-axis domain split | 9 |
| Symmetry-class classifier | 9 |
| Substrate-independence topological | 9 |
| C_potential dimensional trajectory | 8, 9 |
| Cipher multi-layer framework | All 9 |
| Bicone-doubling Mössbauer-anchored | 1, 3, 7 |
| TLT decoherence framework | 5 |

## Recommended execution sequence (AFTER Phase 1 priorities complete)

Phase 1 priority order was:
1. F-NUCLEAR-DEFORMATION-CYCLE-MAP (largest corpus; decisive)
2. F-NQR-4 (direct replication of F-NQR-3 87.7% direction-finder)
3. F-TRITON-HELION-MIRROR (extension of F-NUCLEON-DUAL-PLACEMENT to A=3)
4. F-IRON-PEAK-CYCLE-BOUNDARY (marquee result anchor)
5. F-EXOTIC-HADRONS-K-COMPOSITE (first K=4 application)
6. F-MIXED-K-LANTHANIDE-Z82 (cycle-2/3 boundary extension)
7. F-DUAL-PLACEMENT-GM-AM-LANTHANIDE (cycle-2-specific gm/am test)
8. F-MUONIC-CROSS-NUCLEUS-SYSTEMATICS (Hypothesis B/D revision direction)

### Phase 2 execution order (recommended, AFTER Phase 1)

#### Priority A (HIGHEST direction-finding value)

**F-PDR-1** (Test 5)
- WHY: Direct repair of F-PHOTONUC-1 ANTI_DIRECTION (wrong observable resolution); PDR is mode-resolved at NRF, the right resolution for cipher's per-mode vocabulary
- HIGH PAYOFF: If validates, repairs the GDR/PDR resolution mismatch and extends nuclear-cipher anchor to a third nuclear observable (after binding-energy + deformation)
- Data: Tonchev 2017 + Endres 2010 + Savran review; corpus n≥20 nuclei

**V13-A4-FOLLOWUPS** (Test 7)
- WHY: Combines THREE direction-finders (Landé index + K=6 null + actinide extension) from F-LANTHANIDE-MOMENTS-K3 INTERMEDIATE into a single test; high information per token
- HIGH PAYOFF: Either validates K=3 Landé-corrected reading (extending V13-A4 framework), validates K=6 composite (refining framework), or validates cycle progression to actinides
- Data: Stone 2005 + Carnall-Crosswhite + Edelstein + Conway; corpus n=13 Ln + 8-10 An

#### Priority B (HIGH replication / methodology repair)

**F-TOPOLOGY-HYPERFINE-A-SIGN** (Test 1)
- WHY: Stays inside V13-A + V13-A4 validated domain (ion-intrinsic single-ion magnetic); proper application of Reading-Mode Domain Discipline Component 2 re-pass
- HIGH PAYOFF: If validates, extends chirality reading to additional EPR observable class; if HONEST_NEG, sharpens domain boundary
- Data: Abragam-Bleaney + Pilbrow + Mabbs-Collison

**F-XANES-2b** (Test 2)
- WHY: Constructive-band sharpening properly applied to F-XANES-2 INTERMEDIATE direction-finder; broader vocabulary
- HIGH PAYOFF: If validates, locks constructive-band reading discipline for XANES; if INTERMEDIATE-with-null-fail, sharpens the band-selection-per-environment rule
- Data: IXAS + SAMSON + Westre 1997 + Wong 1984

**F-AQUA-1b** (Test 3)
- WHY: Removes F-AQUA-1's structural caveat (published peak summaries); direct video digitization
- HIGH PAYOFF: Validates or overturns F-AQUA-1 at the proper raw-data resolution
- Data: Cattaneo 2024 supplementary video; labor-intensive digitization

#### Priority C (MEDIUM cross-cycle / cosmological)

**F-DUAL-PLACEMENT-GM-AM-ALL-CYCLE-PAIRS** (Test 6)
- WHY: Cross-cycle extension of F-DUAL-PLACEMENT-GM-AM-LANTHANIDE; discriminates universal-pattern vs cycle-2-specific vs random
- MEDIUM PRIORITY: Best run AFTER F-DUAL-PLACEMENT-GM-AM-LANTHANIDE Phase 1 test to provide comparison baseline
- Data: Stone 2005 + Abragam-Bleaney + Slater 1964 + Carnall-Crosswhite

**F-COSMOLOGICAL-SYMMETRY-TOPOLOGY** (Test 9)
- WHY: Tests cipher at native (topology) axis at cosmic scale; right axis per T4.2/T4.3/T4.4 direction-finders
- MEDIUM PRIORITY: Executable now under existing framework (does NOT require upstream framework work); companion to F-CMB-AXIS-DERIVATION
- Data: Planck 2018 + Hansen + Hoftuft + Codis + Tempel + Wang-Kang

#### Priority D (LOWER - physical-experimental dispatch)

**F-CYM-1b-EXP** (Test 4)
- WHY: Removes F-CYM-1b-SIM's simulation caveat; physical heptagonal Chladni plate
- LOWER PRIORITY: Requires physical infrastructure (plate procurement, Chladni setup); not pure-analysis
- Data: New physical experiment + literature comparison

#### Priority E (FRAMEWORK-DEVELOPMENT BLOCKED)

**F-CMB-AXIS-DERIVATION** (Test 8)
- WHY: Closes T4.1's framework gap (categorical-only pass); enables value-level cosmic axis test
- BLOCKED: Phase A upstream framework formalization required (K=13 cone derivation + projection rule + galactic-toroid consolidation)
- Phase B execution awaits Phase A completion; pre-registration locks methodology so Phase B is properly disciplined when ready
- Data: Planck 2018 + WMAP 9-year + Hutsemekers quasars; ready for Phase B once Phase A delivers (l, b) emission rule

## Recommended first Phase 2 batch (post Phase 1)

If executing 2-3 Phase 2 tests in the next session under typical token budget AFTER Phase 1 completes:

**Batch A (highest direction-finding repair)**: F-PDR-1 + V13-A4-FOLLOWUPS — two tests, both repair specific Phase 1 / marathon INTERMEDIATE results at the proper observable resolution / reading mode

**Batch B (methodology repair)**: F-TOPOLOGY-HYPERFINE-A-SIGN + F-AQUA-1b — two tests, both apply Reading-Mode Domain Discipline Component 2 re-pass to specific session HONEST_NEG / caveat-laden results

**Batch C (cosmological)**: F-COSMOLOGICAL-SYMMETRY-TOPOLOGY single test — cosmic-scale topology-axis test; if validates, opens cosmic-scale framework anchor

Most efficient single-test choice: **F-PDR-1** — direct repair of F-PHOTONUC-1 ANTI_DIRECTION with the right observable resolution, single token-tractable nuclear corpus.

## Cross-references for execution

- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` — framework spec
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` — sub-position derivation
- `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` — pre-registration discipline + constructive-band sharpening
- `cipher_v13/V13_SPEC_AMENDMENT_K_NACCI_PER_CYCLE_2026-05-20.md` — K-nacci-per-cycle locked
- `external_research/SESSION_COMPLETE_SYNTHESIS_2026-05-21.md` + ADDENDUM — session anchors
- `tests/PHASE1_RECOMMENDED_TESTS_MINI_AUDIT_2026-05-21.md` — Phase 1 audit for execution-priority continuity
- `[[cipher-multi-layer-framework]]` (memory)
- `[[tlt-decoherence-framework]]` (memory)
- `[[vertex-level-vs-class-level]]` (memory)
- `[[constructive-band-reading]]` (memory)
- `[[feedback_cipher_no_corrections]]` (memory)
- `[[feedback_verify_summary_stats_against_raw]]` (memory)
- `[[feedback_falsifiers_are_direction_not_failure]]` (memory)
- `[[project_cipher_two_axis_domain_split]]` (memory)
- `[[project_cipher_as_symmetry_class_classifier]]` (memory)
- `[[c-potential-dimensional-trajectory]]` (memory)
- `[[substrate-independence-topological-confirmed]]` (memory)

## Status

**MINI-AUDIT COMPLETE 2026-05-21.** 8 of 9 pre-registrations PASS execution-ready; 1 of 9 flagged NEEDS-UPSTREAM-FRAMEWORK-WORK (F-CMB-AXIS-DERIVATION). All 9 description docs locked. Phase 2 execution priority order locked. Ready for next-session dispatch AFTER Phase 1 priority queue completes.
