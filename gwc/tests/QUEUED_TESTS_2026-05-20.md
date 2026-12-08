# Queued Tests — 2026-05-20 Post-Audit Pre-Registration Queue

**Date:** 2026-05-20
**Purpose:** Single source of truth for tests pre-registered but not yet executed. Each entry has its own description doc; this is the index.
**Status:** LIVE. Updated as tests promote from queued → executing → completed.

## Cosmological-scale extension (queued, low priority until cipher v13 lands)

### F-COSMOS-1 — galactic spin correlations along cosmic filaments
- **Doc**: `tests/test_f_cosmos_1_galactic_spin_correlations_description.md`
- **What**: cipher's dimensional-trajectory framing predicts galactic spin directions are correlated along cosmic filaments, with a helical-pitch rotation pattern
- **Data**: SDSS DR17, Galaxy Zoo, DESI, Cosmicflows-4, Planck — all free
- **Cost**: ~1-2 weeks focused analysis on a workstation
- **Status**: PRE-REGISTERED, EXECUTION QUEUED until cipher v13 yields a specific helical-pitch prediction at cosmic scale
- **Tier**: LOW (out-of-domain extension; not active priority)

## Highest-leverage hardware test

### F-OAM-1 — m-sweep OAM-photon-atom coupling
- **Doc**: `tests/test_f_oam_1_m_sweep_description.md`
- **What**: m ∈ {1, 2, 3, 5, 7} sweep on Ca⁺ ion trap; predict m=5 peak for s↔d, m=3 peak for s↔p
- **Cost**: ~3-6 months collaborator grad-student time on existing platform
- **Status**: PRE-REGISTERED, awaits collaboration ask
- **Tier**: HIGHEST — single most decisive cipher-framework test

## Cipher-internal hardware tests

### F-CYM-1b — heptagon Chladni plate
- **Origin**: finding 76 follow-up §, queued 2026-05-18
- **What**: extend F-CYM-1 to n=7 plate; tests cipher's CN≥7 branch on 2D substrate
- **Cost**: ~$155 hardware (machined heptagonal aluminum plate + signal generator + voice-coil + flatness camera)
- **Status**: PRE-REGISTERED in finding 76 follow-up #1, never built
- **Tier**: MEDIUM

### F-CYM-7d — exotic AOM crystal corpus
- **Origin**: finding 89 follow-up §3, queued 2026-05-18
- **What**: extend F-CYM-7 C4 (the only non-trivial sub-test) to rare-earth garnets, magnonic AOM crystals, chalcogenide MIR designs
- **Cost**: lit-pull + analysis, no new hardware
- **Status**: PRE-REGISTERED, never executed
- **Tier**: MEDIUM-HIGH — load-bearing for the only non-circular F-CYM-7 sub-test

## Cipher-framework consolidation tests

### F-MADELUNG-1 Stage A3 — noble-gas radius pair-ordering
- **Origin**: F-MADELUNG-1 umbrella pre-reg, Section 3 + 6.2
- **What**: ⟨r⟩ ↔ bubble equilibrium radius R₀ ratio constancy across {He, Ne, Ar, Kr, Xe}
- **Cost**: cheap, no new data
- **Status**: PRE-REGISTERED, never executed
- **Tier**: MEDIUM — needed to close umbrella aggregate (currently 1/3 anchors landed)

### F-MADELUNG-1 Stage A9 — polarizability pair-ordering
- **Origin**: F-MADELUNG-1 umbrella pre-reg, Section 3 + 6.3
- **What**: polarizability α ↔ bubble compressibility χ_a categorical pair-ordering, n ≥ 10 pairs
- **Cost**: cheap, R2 reanalysis
- **Status**: PRE-REGISTERED, never executed
- **Tier**: MEDIUM — companion to A3

### F-MADELUNG-1 Stage G — rotational spectrum prediction
- **Origin**: F-MADELUNG-1 umbrella pre-reg
- **What**: cipher predicts rotational-spectrum lines for selected molecules
- **Cost**: published microwave/IR data + cipher prediction
- **Status**: PRE-REGISTERED, never executed
- **Tier**: LOW-MEDIUM — secondary to Stage F (now VALIDATED)

### F-MADELUNG-1 Stage E2 — polyatomic formation energy
- **Origin**: F-MADELUNG-1 umbrella pre-reg
- **What**: same axis as Stage E (magnitude) but on formation energies
- **Cost**: published data
- **Status**: PRE-REGISTERED, but Stage E AMENDED as category-error; Stage E2 likely same
- **Tier**: LOW — magnitude axis is wrong axis per audit; defer

## Cymatic-substrate tests (cymatic discovery simulator dependencies)

### F-PENTA-1 — cipher predicts (2ℓ+1)-fold toroidal eigenmodes
- **Origin**: flagged in findings 105 + 106 follow-up, never written as pre-reg
- **What**: cipher predicts (2ℓ+1)-fold toroidal eigenmodes are the dominant cymatic resonance frequencies on a properly-shaped toroidal Faraday substrate
- **Cost**: SUBSUMED by the cymatic discovery simulator at `tests/test_cymatic_discovery_simulator_description.md`
- **Status**: pre-reg sketch in findings 105/106; will be operationalized when simulator builds
- **Tier**: HIGH — primary cymatic-substrate test

### F-AQUA-1 — cymatic peak coordinate falsifier
- **Origin**: sketched in `external_research/cymatic_water_peak_coordinates_corpus_2026-05-20.md` §5
- **What**: cipher's canonical_pts(n) angular positions match measured angular nodes of n-fold cymatic patterns (Cattaneo bubble modes; Edwards-Fauve quasipatterns)
- **Cost**: digitize published images via WebPlotDigitizer + cipher prediction
- **Status**: PRE-REGISTRATION SKETCH, never finalized
- **Tier**: HIGH — independent observable test on cymatic axis

### F-KNACCI-MOD-1 — K-nacci digital-root → polytope vertex counts
- **Origin**: flagged in finding 106 follow-up, never written as pre-reg
- **What**: K-nacci Pisano periods mod 9 match higher-dimensional polytope/lattice vertex counts (24-cell at K=2, E8 at K=8)
- **Cost**: cheap, pure number theory + lit confirmation
- **Status**: PRE-REGISTRATION SKETCH, never finalized
- **Tier**: MEDIUM — independent of cipher's geometric predictions; could be load-bearing on its own

## Photon-atom interaction (active amplification)

### F-PHOT-1 E5 + E6 — active amplification axis
- **Origin**: F-PHOT-1 paused 2026-05-19 awaiting R2 anchor
- **What**: photon-amplifies-band reading vs passive-filter; cipher predicts active-amplification mechanism per `[[cipher-active-amplification-axis]]`
- **Cost**: SUBSUMED partly by F-OAM-1 (which tests photon-atom coupling on cipher's predicted axis) and partly by the cymatic simulator's photon-shape observable
- **Status**: PAUSED, may be subsumed
- **Tier**: MEDIUM — overlaps with F-OAM-1

## Speculative / fringe tests

### F-NUC-1 — OAM-driven nuclear isomer pumping
- **Origin**: `[[project_oam_cylindrical_directed_beam_fringe]]`
- **What**: structured-light + nuclear isomer interaction; cipher predicts m-fold coupling for nuclear shells (very speculative)
- **Cost**: hardware-heavy, requires nuclear physics collaboration
- **Status**: FRINGE/WHAT-IF, no pre-reg
- **Tier**: LOW — extends cipher beyond validated domain; defer

### F-SUB-1 — substrate independence falsifier
- **Origin**: `[[substrate-independence-topological-confirmed]]`
- **What**: cipher class survives across transmission media (already supported by Micius / Krenn / Bozinovic / Sit data)
- **Status**: PRE-REGISTERED but largely already supported by published data
- **Tier**: LOW — looks confirmed already; may not need execution

## Mössbauer follow-ups (now that the decisive test landed)

### Extended-EFG corpus
- **What**: extend Re-run D's Fe²⁺/Fe³⁺/Eu²⁺/Eu³⁺ analysis to more transition metal + lanthanide oxidation states (Co²⁺, Ni²⁺, Mn²⁺/³⁺, Tb²⁺/³⁺, Gd³⁺, etc.)
- **Why**: confirm the bicone-doubling adjudication generalizes beyond the 4 species tested
- **Cost**: lit pull + analysis, no new hardware
- **Status**: queued post-Re-run D
- **Tier**: HIGH — consolidates the most decisive result we have

## Indexing tiers

- **HIGHEST**: F-OAM-1
- **HIGH**: F-CYM-7d, F-PENTA-1 (via simulator), F-AQUA-1, Extended-EFG corpus
- **MEDIUM-HIGH**: F-CYM-7d
- **MEDIUM**: F-CYM-1b heptagon, F-MADELUNG-1 A3, A9, F-KNACCI-MOD-1
- **LOW-MEDIUM**: F-MADELUNG-1 Stage G, F-PHOT-1 E5/E6 (likely subsumed)
- **LOW**: F-MADELUNG-1 E2, F-NUC-1, F-SUB-1

## Discipline

All pre-registrations per `[Test Description First]`. All verdicts per `[Let the Data Speak]` will be locked before execution. None of these test cipher on wavelength/magnitude axes (per audit lessons).
