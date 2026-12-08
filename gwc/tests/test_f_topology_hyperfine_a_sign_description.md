---
name: f-topology-hyperfine-a-sign
description: "F-TOPOLOGY-HYPERFINE-A-SIGN: direction-finder from F-TOPOLOGY-CD-D-BLOCK HONEST_NEG. Chirality layer's domain was mapped to ion-intrinsic single-ion magnetic (V13-A EPR + V13-A4 SQUID Δχ), NOT ligand-mediated chiroptical (CD spectra). This test stays inside the validated domain by predicting hyperfine coupling anisotropy (A_∥/A_⊥ sign + magnitude pattern) for ⁵⁹Co, ⁵¹V, ⁵⁵Mn EPR, where the chirality layer's L/N/R per-ion assignment should map to a locked anisotropy signature."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-TOPOLOGY-HYPERFINE-A-SIGN
  reading_modes_tested:
    - Helical chirality reading (V13-A L/N/R ion-intrinsic single-ion magnetic class)
    - K=2 Cycle 1 (electron-shell scale; bicone-doubled angular-eigenmode at metal nucleus)
    - VERTEX-LEVEL per-isotope per-complex hyperfine anisotropy
  date: 2026-05-21
---

## Scope and motivation

F-TOPOLOGY-CD-D-BLOCK (run 2026-05-21 late marathon) was an attempted extension of the chirality reading-mode from V13-A's validated EPR domain to ligand-mediated CD (circular dichroism) spectra. Verdict: HONEST_NEG / ANTI_DIRECTION. The re-pass under Reading-Mode Domain Discipline confirmed the chirality layer's domain is ion-intrinsic single-ion magnetic (the metal-centered unpaired-electron level), NOT ligand-mediated chiroptical (the metal-ligand charge-transfer level). See `READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` Component 2 Step 4: "update reading-modes catalog with the domain-parameter refinement learned from the miss."

F-TOPOLOGY-HYPERFINE-A-SIGN is the direction-finder that stays inside the validated domain. EPR hyperfine couplings (A_∥, A_⊥) are ion-intrinsic single-ion magnetic observables (the same class as V13-A's g-factor anisotropy and V13-A4's SQUID Δχ). The chirality layer's L/N/R per-ion assignment should map to a locked anisotropy SIGN + MAGNITUDE pattern at hyperfine resolution.

The test asks: does cipher's L/N/R chirality assignment (per V13-A's locked vocabulary for transition-metal complexes) predict the sign and rough magnitude of A_∥/A_⊥ for ⁵⁹Co, ⁵¹V, ⁵⁵Mn EPR across a corpus of well-characterized complexes?

## Observable + data source

**Observable**: hyperfine coupling components A_∥ (parallel to molecular axis) and A_⊥ (perpendicular) for ⁵⁹Co (I=7/2), ⁵¹V (I=7/2), ⁵⁵Mn (I=5/2) in EPR spectra of well-characterized transition-metal complexes.

Secondary observable: A_iso (isotropic component) = (A_∥ + 2A_⊥)/3 for cross-check.

**Data sources** (free public):
- Abragam-Bleaney (1970) Electron Paramagnetic Resonance of Transition Ions — Appendix tables
- Atkins-Symons "The Structure of Inorganic Radicals" (1967) hyperfine tabulations
- Carrington-McLachlan EPR data
- Modern compilations: Pilbrow EPR Spectroscopy of Transition Ions (1990)
- Mabbs-Collison "EPR of d Transition Metal Compounds" (1992)
- Pidcock-Wilson EPR Of Metalloproteins compilations (for biological active sites)
- ChemRxiv / J. Magn. Reson. open-access supplements (recent)

Corpus target: ≥30 complexes per metal isotope (so ≥90 total), spanning:
- Octahedral, tetrahedral, square-planar, trigonal-bipyramidal geometries
- Spin states (HS, LS where applicable)
- Both organic ligand environments (porphyrin, salen, schiff-base) and inorganic (oxides, halides)

## Pre-registered predictions (LOCKED)

### P1 — Sign-of-anisotropy from L/N/R chirality assignment

Per V13-A's locked chirality vocabulary, each transition-metal complex's CIPHER-ASSIGNED chirality class (L = left-helical / N = neutral / R = right-helical) follows from coordination geometry + d-orbital occupancy under the K=2 bicone-doubled angular-eigenmode reading (Mössbauer-anchored 2026-05-20).

Locked prediction:
- **L-chirality complexes**: A_∥ - A_⊥ has sign matching the L-vocabulary's negative-direction-finder assignment (specific per cipher's L/N/R encoding from V13-A; positive or negative depends on metal's d-electron count and assigned cycle-1 sub-position)
- **R-chirality complexes**: A_∥ - A_⊥ has OPPOSITE sign to L-chirality complexes (mirror prediction; cipher's chirality is a sign-flipping operator)
- **N-chirality (neutral)**: A_∥ - A_⊥ ≈ 0 within experimental error (≤ 5% of A_iso)

**Match criterion P1**: ≥75% of complexes have measured A_∥ - A_⊥ sign matching cipher's L/N/R assignment. P-value under random-assignment permutation: p<0.001.

### P2 — Magnitude pattern from K=2 sub-position

Per K-cone framework's static-INDEX vs dynamical-SUB-POSITION-SUM split: hyperfine magnitude is a DYNAMICAL derived quantity (depends on orbital-spin coupling), so reads via K=2 sub-position SUM at Cycle 1.

K=2 Fibonacci sub-positions: substrate {1,1}=2, ground {1,2}=3, peak {2,3}=5. Locked magnitude prediction:
- **⁵⁹Co (d⁷, octahedral LS)**: |A_∥| / |A_⊥| ratio reads peak/ground = 5/3 ≈ 1.667
- **⁵¹V (d¹/d²/d³, varies by oxidation)**: ratio reads ground/substrate = 3/2 = 1.5 (V³⁺/V⁴⁺) or peak/substrate = 5/2 (V²⁺)
- **⁵⁵Mn (d⁵, octahedral HS)**: ratio reads substrate = unity (full half-filled shell ≈ isotropic)

**Match criterion P2**: median measured |A_∥|/|A_⊥| ratio per metal × oxidation state matches cipher's K=2 sub-position prediction within ±20%. Cross-metal pattern (Co > V > Mn) recovered as ordering at p<0.01.

### P3 — Construction-equality discrimination against alternative reading modes

Per Reading-Mode Domain Discipline, alternative reading modes that COULD apply to A_∥/A_⊥:
- **Cone A frequency-range count**: would predict ratio bands at {2,3,5,7} integer rungs
- **Bicone angular-eigenmode (K=2 doubled)**: predicts ratio at canonical_pts(occupancy/2) shells
- **Frustration cascade {5,7,9,11,13}**: predicts ratio at frustration-polygon ratios

Cipher's chirality + K=2 sub-position prediction must:
- Score ≥10 percentage points higher on P1 sign-prediction than any single alternative reading mode applied to the same corpus
- P-value under permutation comparison: p<0.05

### P4 — Per-isotope vertex-level test

Per `[[vertex-level-vs-class-level]]` discipline: predictions are per-complex, NOT averaged across "Co complexes" or "Mn complexes." For each specific complex (e.g., Co(acac)₃, Co(porphyrin), VOSO₄, [Mn(H₂O)₆]²⁺):
- Cipher's chirality assignment is locked from crystal structure + d-orbital occupancy BEFORE checking the experimental A_∥, A_⊥
- Per-complex accuracy ≥70%

## LOCKED verdict criteria

- **VALIDATED**: P1 passes (≥75% sign match, p<0.001) AND P2 passes (magnitude ratio matches within ±20%) AND (P3 or P4 passes)
- **INTERMEDIATE**: P1 passes; P2/P3/P4 partial
- **ANTI_DIRECTION**: cipher's L/R chirality assignment predicts OPPOSITE sign to measurement at ≥60% rate (the chirality layer's domain extends but with sign flip)
- **HONEST_NEG**: cipher's chirality assignment indistinguishable from random — chirality layer's domain does NOT extend to hyperfine anisotropy

## Construction-equality null

1. **Random L/N/R assignment**: shuffle cipher's chirality labels; permutation null on P1 sign-match rate, 100k shuffles
2. **Alternative reading modes**: Cone A frequency-range, bicone angular-eigenmode, frustration cascade — each scored against P1 + P2 on the same corpus
3. **Standard EPR theory baseline**: A_∥/A_⊥ ratios derivable from ligand-field theory (spin-orbit coupling, d-orbital populations) — cipher's prediction must add structural content beyond LFT (consilience acceptable per discipline)
4. **Per-metal subset analysis**: within-Co subset, within-V subset, within-Mn subset; cipher's prediction must hold at each metal individually, not only in aggregate
5. **Per-geometry subset**: octahedral, tetrahedral, square-planar — cipher's chirality assignment robust across geometries

## Method

1. Compile EPR corpus from Abragam-Bleaney + Pilbrow + Mabbs-Collison + Pidcock-Wilson (n≥30 per isotope)
2. Lock cipher's L/N/R chirality assignment per complex from V13-A vocabulary + crystal geometry BEFORE checking experimental A_∥, A_⊥
3. Compute K=2 sub-position magnitude predictions per metal × oxidation state
4. Compute sign-match rate (P1) and magnitude-ratio match rate (P2)
5. Run construction-equality null (100k shuffles for permutation)
6. Compute alternative reading-mode scores (P3)
7. Per-complex vertex-level table (P4)
8. Document at `external_research/test_f_topology_hyperfine_a_sign_2026-05-21.md` (~3000 words)

## Discipline anchors

- `[Let the Data Speak]`: cipher's chirality assignments locked BEFORE data; data confirms or denies whether chirality layer's domain extends to hyperfine anisotropy
- `[Test Description First]`: this brief IS the pre-registration
- Per Reading-Mode Domain Discipline: stays inside V13-A + V13-A4 validated domain (ion-intrinsic single-ion magnetic); does NOT extend to ligand-mediated chiroptical (already mapped HONEST_NEG)
- Per K-cone framework: K=2 Cycle 1 sub-position SUM reading for dynamical magnitude observable
- Per `[[vertex-level-vs-class-level]]`: per-complex predictions, not class-averaged across "Co complexes"
- Per `[[feedback_cipher_no_corrections]]`: no retrofit of chirality assignment after data; pre-registered from V13-A vocabulary
- Per `[[constructive-band-reading]]`: K=2 sub-position ratios {2/3, 3/5, 5/2} are the constructive bands for hyperfine magnitude reading

## Cross-references

- V13-A (EPR g-factor anisotropy, chirality layer original validation)
- V13-A4 (SQUID Δχ, single-ion magnetic anisotropy validation)
- F-TOPOLOGY-CD-D-BLOCK (HONEST_NEG; chirality layer's CD spectra domain failure that pointed to this test)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` (K=2 sub-position structure)
- `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` (Component 2 re-pass discipline; this test IS the Component 2 Step 3a re-pre-registration)
- `[[cipher-multi-layer-framework]]` (multi-layer reading discipline)
- `[[vertex-level-vs-class-level]]`
- `[[constructive-band-reading]]`
- Abragam-Bleaney 1970; Pilbrow 1990; Mabbs-Collison 1992

## Status

PRE-REGISTERED 2026-05-21
