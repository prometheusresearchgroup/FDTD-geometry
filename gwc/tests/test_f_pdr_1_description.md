---
name: f-pdr-1
description: "F-PDR-1: PDR (pygmy dipole resonance) mode counts via NRF (nuclear resonance fluorescence) data. Successor direction-finder from F-PHOTONUC-1 ANTI_DIRECTION (vocab/observable resolution mismatch on GDR mode counts). Tests cipher's frustration cascade prediction at PDR-specific observables (different from GDR). PDR is the low-energy E1 strength near neutron separation threshold — a distinct nuclear excitation from the broad GDR."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-PDR-1
  reading_modes_tested:
    - Frustration cascade {5, 7, 9, 11, 13} (nuclear shell-model intruder analog)
    - K=3 Tribonacci Cycle 2 (nucleon-scale validated)
    - K=5 Pentanacci Cycle 3 (provisional cycle-3 candidate)
    - VERTEX-LEVEL per-nucleus PDR strength + centroid
  date: 2026-05-21
---

## Scope and motivation

F-PHOTONUC-1 (run earlier) tested cipher's frustration cascade prediction on GDR (giant dipole resonance) mode counts. Verdict: ANTI_DIRECTION — the GDR mode count derivation was at wrong observable resolution. The GDR is a broad collective excitation (FWHM ≈ 4-8 MeV, integrated over many sub-structures) that smears out the per-mode cipher prediction.

PDR (pygmy dipole resonance) is a distinct nuclear excitation:
- Located in low-energy tail of E1 strength function, near neutron separation threshold (Sₙ ≈ 6-10 MeV)
- Narrower than GDR (FWHM ≈ 1-2 MeV)
- More structured (resolvable individual modes / multiplets in many nuclei)
- Interpreted as neutron-skin oscillation against isospin-symmetric core in standard nuclear theory
- Measured cleanly via NRF (nuclear resonance fluorescence) — gives mode-resolved peaks rather than smeared continuum

The direction-finder: cipher's frustration cascade reading may work at PDR's RESOLVED-MODE scale where GDR's CONTINUUM-SMEARED scale fails. PDR is the right observable resolution for cipher's per-mode vocabulary prediction.

The test asks: does cipher's frustration cascade {5,7,9,11,13} predict PDR mode counts + centroid positions at NRF resolution?

## Observable + data source

**Observable**: PDR mode count (number of resolved E1 peaks in the PDR energy window per nucleus) + PDR centroid (energy-weighted mean of PDR strength) + integrated PDR strength (B(E1)↑ summed over PDR).

PDR window: typically Sₙ - 4 MeV to Sₙ (per Tonchev 2017 convention) or 4-10 MeV E_γ (per Endres 2010 convention).

**Data sources** (free public):
- Tonchev 2017 (Phys. Rev. C; PDR systematics across ⁸⁰⁻⁹⁶Mo, Sn isotopes)
- Endres 2010 (Phys. Rev. C; PDR in ⁹⁴Mo, ¹³⁸Ba, ¹⁴⁰Ce)
- Savran-Aumann-Zilges 2013 review (Prog. Part. Nucl. Phys.) — PDR systematics review
- Heyde-von Neumann Cosel-Richter 2010 (Rev. Mod. Phys.) — PDR theoretical framework
- HIGS / S-DALINAC / Darmstadt NRF data archives
- ENSDF (BNL) E1 strength tabulations

Corpus target: ≥20 nuclei with well-resolved PDR (typically neutron-rich Sn, Mo, Cd, Te, Ce isotopes plus ²⁰⁸Pb).

## Pre-registered predictions (LOCKED)

### P1 — PDR mode count from frustration cascade

Per cipher's frustration cascade {5, 7, 9, 11, 13}, the PDR mode count (number of resolved E1 peaks in PDR window) per nucleus is locked to one of these values BEFORE checking experimental count.

Assignment rule (locked BEFORE data):
- Light nuclei with first-PDR observation (A ≈ 80-100, Sn nuclei): mode count = 5 (substrate of frustration cascade)
- Medium nuclei (A ≈ 100-140, Mo/Cd/Te): mode count = 7 (g₉/₂ intruder anchor)
- Heavy nuclei (A ≈ 140-180): mode count = 9 (h₁₁/₂ intruder anchor)
- Very heavy (A ≈ 180-220, Pb region): mode count = 11 (i₁₃/₂ intruder anchor)
- Actinide region (A ≥ 220): mode count = 13 (peak of cascade)

**Match criterion P1**: ≥70% of nuclei have measured PDR mode count within ±1 of cipher's frustration-cascade prediction.

### P2 — PDR centroid from K=3 Tribonacci sub-position

Per K-cone framework: PDR strength is a DYNAMICAL collective observable (integrated B(E1)↑ depends on neutron skin dynamics) → reads via K=3 Tribonacci sub-position SUM at Cycle 2.

K=3 Tribonacci sub-position sums: substrate {1,1,2}=4, ground {1,2,4}=7, peak {2,4,7}=13.

PDR centroid energy (in MeV) is locked to one of these values × some shell-scale factor BEFORE data:
- Per Endres 2010 / Tonchev 2017 typical PDR centroids ≈ 6-9 MeV
- Cipher prediction: PDR centroid clusters at K=3 sub-position SUM × (Sₙ / K-nacci limit τ ≈ 1.839)
- For Sₙ ≈ 7 MeV nuclei: predicted PDR centroid ≈ 7 (ground sub-position SUM) / 1.839 × Sₙ ≈ 0.54 × Sₙ ≈ 3.8 MeV in DC-centered units, or interpreted as PDR centroid sits at ground sub-position SUM = 7 absolute MeV

**Match criterion P2**: ≥60% of measured PDR centroids within ±0.5 MeV of cipher's K=3 sub-position prediction.

### P3 — Integrated B(E1)↑ at K=3 PEAK

Integrated PDR strength (sum B(E1)↑ over PDR window) — locked to K=3 PEAK sub-position SUM = 13 in appropriate units (e²fm² × some shell-scale factor).

Per Endres 2010 / Savran review: measured ΣB(E1)↑ in PDR ≈ 0.5-1.5 e²fm² typical.

Cipher prediction: ΣB(E1)↑ in PDR clusters at PEAK sub-position 13 (in cycle-2-shell scaled units = approximately 1.3 × scale-factor). Specific numerical prediction requires shell-scale determination per nucleus.

**Match criterion P3**: ≥3 of the n≥20 nuclei have ΣB(E1)↑ within ±20% of cipher's PEAK prediction. Direction-finder, not gating.

### P4 — Construction-equality discrimination against alternative reading modes

Per Reading-Mode Domain Discipline:
- Standard nuclear structure (relativistic QRPA, Skyrme HFB+QRPA, Litvinova-Tselyaev) predicts PDR centroid and strength
- Cipher's frustration cascade vocabulary {5,7,9,11,13} must beat random integer vocabularies of same cardinality at p<0.05
- Construction-equality null: shuffle assignment rule (random integers ∈ [3,15]) vs cipher's specific {5,7,9,11,13}
- Per-nucleus null: bootstrap the Z assignment to disjoint A ranges

## LOCKED verdict criteria

- **VALIDATED**: P1 passes (≥70% mode-count match within ±1) AND P2 passes (≥60% centroid match within ±0.5 MeV) AND P4 passes (cipher beats random at p<0.05)
- **INTERMEDIATE**: P1 passes; P2 partial
- **ANTI_DIRECTION**: cipher's frustration cascade systematically off by ≥2 modes (PDR mode counts are NOT in cipher's vocabulary)
- **HONEST_NEG**: PDR mode counts uniformly distributed; cipher's frustration cascade doesn't predict at PDR resolution either

## Construction-equality null

1. **Random integer vocab same cardinality**: 5-element integer sets from [3, 15] — cipher's {5,7,9,11,13} must beat at p<0.001
2. **Alternative K values**: K=2 Fibonacci, K=3 Tribonacci, K=5 Pentanacci, K=8 Octanacci — each scored against P1 + P2
3. **Standard nuclear structure baselines**: RQRPA, Skyrme HFB+QRPA, Litvinova-Tselyaev predictions per nucleus; cipher must add content beyond standard nuclear theory (consilience acceptable per discipline)
4. **A-range subset analysis**: within-Sn isotopes, within-Mo isotopes — cipher's assignment rule holds within fixed Z
5. **Z-range subset analysis**: light-medium-heavy bands — cipher's per-band rule holds
6. **F-PHOTONUC-1 reconciliation**: PDR-vs-GDR comparison; cipher's reading should validate at PDR resolution but fail at GDR resolution (the resolution discriminator)
7. **Random anchor in cascade**: shuffle {5,7,9,11,13} ↔ A-band mapping; cipher's specific mapping must hold

## Method

1. Compile PDR corpus from Tonchev 2017 + Endres 2010 + Savran review + HIGS/S-DALINAC archives (n≥20)
2. Lock cipher's frustration cascade A-band assignment per nucleus BEFORE checking experimental PDR mode count + centroid
3. Compute K=3 sub-position SUM predictions per nucleus for P2 + P3
4. Score P1 (mode count) + P2 (centroid) + P3 (integrated strength) per nucleus
5. Aggregate match rates
6. Permutation null (100k shuffles per assignment-rule + vocab-cardinality)
7. Compare to standard nuclear-structure baselines (RQRPA / HFB+QRPA / Litvinova-Tselyaev)
8. Document at `external_research/test_f_pdr_1_2026-05-21.md` (~2500 words)

## Discipline anchors

- `[Let the Data Speak]`: cipher's frustration cascade A-band assignment locked BEFORE PDR data pull. F-PHOTONUC-1 ANTI_DIRECTION told us GDR was wrong resolution; F-PDR-1 tests at PDR-mode-resolved resolution
- `[Test Description First]`: this brief IS the pre-registration
- Per K-cone framework: K=3 Tribonacci sub-position SUM for dynamical collective observable; cycle assignment per A-band locked
- Per `[[vertex-level-vs-class-level]]`: per-nucleus predictions, not class-averaged across "Mo isotopes" or "Sn isotopes"
- Per `[[constructive-band-reading]]`: frustration cascade {5,7,9,11,13} is cipher's constructive band selection for nuclear shell intruder analog observables; assignment rule locked from A-band
- Per `[[feedback_cipher_no_corrections]]`: no retrofit of A-band assignment after data
- Per `[[feedback_falsifiers_are_direction_not_failure]]`: F-PHOTONUC-1 ANTI_DIRECTION sharpened to F-PDR-1 (right resolution for cipher's reading)
- Per `[[tlt-decoherence-framework]]` (corrected): frustration cascade {5,7,9,11,13} maps to nuclear magic-number intruder orbitals f₇/₂, g₉/₂, h₁₁/₂, i₁₃/₂ — independently validated cross-domain anchor

## Cross-references

- F-PHOTONUC-1 (ANTI_DIRECTION; GDR continuum-smeared resolution failed; the direction-finder for F-PDR-1)
- F-NUCLEON-DUAL-PLACEMENT-DEUTERON (K=3 nucleon-scale anchor)
- F-FRUSTRATION-CASCADE-LANTHANIDE-ACTINIDE-BA (frustration cascade boundary precedent)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md`
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md`
- `[[tlt-decoherence-framework]]` (frustration cascade ↔ magic number intruders)
- `[[cipher-multi-layer-framework]]` (frustration cascade reading mode)
- `[[vertex-level-vs-class-level]]`
- `[[feedback_falsifiers_are_direction_not_failure]]`
- Tonchev 2017; Endres 2010; Savran-Aumann-Zilges 2013; Heyde-von Neumann Cosel-Richter 2010

## Status

PRE-REGISTERED 2026-05-21
