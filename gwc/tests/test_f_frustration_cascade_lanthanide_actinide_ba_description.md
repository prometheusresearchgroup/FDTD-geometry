---
name: f-frustration-cascade-lanthanide-actinide-ba
description: "F-FRUSTRATION-CASCADE-LANTHANIDE-ACTINIDE-BA: tests whether cycle-boundary frustration {5,7,9,11,13} extends to lanthanide + actinide hyperfine |B/A| ratios. Per F-DUAL-PLACEMENT P2 finding (Sm L=5 |B/A|=1.24 vs √2; Tb 2S+1=7 |B/A|=2.137 vs 2.0; boundary mean dev 0.10 vs non-boundary 0.80, 8× tighter; permutation null underpowered at n=2). Extends sample to actinides for proper power on cycle-boundary observation."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-FRUSTRATION-CASCADE-LANTHANIDE-ACTINIDE-BA
  reading_mode: Frustration cascade (cycle-boundary sub-mode), candidate 3rd cross-observable
  date: 2026-05-21
---

## Scope and motivation

Tonight's F-DUAL-PLACEMENT result on lanthanide HFS A pair ratios was INTERMEDIATE (P2 underpowered at n=2 lanthanide boundary elements). The cleaner signal: |B/A| ratios at cycle-boundary frustration positions {L=5 (Sm³⁺), 2S+1=7 (Tb³⁺)} clustered at cipher 4D vocabulary {√2, 2} at boundary mean deviation 0.10 vs non-boundary 0.80 (8× tighter).

The frustration cascade reading mode is already PROMOTED at 2 sub-modes (nuclear shell intruders {7,9,11,13} + quasicrystal cycle-1→2 boundary {5}). This test would establish a candidate 3rd cross-observable: lanthanide+actinide HFS |B/A| at cycle-boundary positions.

## Observable

**Magnetic dipole HFS A parameter and electric quadrupole HFS B parameter** for lanthanide (Z=58-70) AND actinide (Z=90-103) ions in published optical / EPR spectroscopy.

Data sources:
- NIST ASD lanthanide + actinide atomic spectra HFS
- Carnall-Crosswhite 1977 (LaF₃ host)
- Conway 1964 (actinide ions)
- Edelstein 1971 (actinide ground state HFS)
- Recent measurements from Mainz, GSI, Argonne actinide chemistry programs

## Pre-registered prediction (LOCKED before data pull)

**Per-element specificity**: each ion at a cycle-boundary frustration position {L = 5, 7, 9, 11, 13 or 2S+1 = 5, 7, 9, 11, 13} should show |B/A| clustering at cipher 4D vocabulary values: {√2 ≈ 1.414, 2.0, √7 ≈ 2.646, τ ≈ 1.839, φ² ≈ 2.618}.

**Specific locked targets** (per ion, by which frustration position applies):
- L=5 ions (Sm³⁺, Pu³⁺): |B/A| → √2 = 1.414
- L=7 / 2S+1=7 ions (Tb³⁺, Cm³⁺): |B/A| → 2.0
- L=9 / 2S+1=9 ions: |B/A| → √7 = 2.646 (if any sample exists)
- 4f⁷ / 5f⁷ half-fill ions (Gd³⁺, Cm³⁺): |B/A| undefined (J=0 type) or near zero

**Non-boundary control**: ions at non-boundary positions (L=2,3,4,6,8 for example) should NOT cluster at these values.

## LOCKED verdict criteria

- **VALIDATED**: ≥3 of ≥5 boundary ions match cipher vocabulary within ±15%; non-boundary ions show systematically WIDER deviation (>3× boundary); permutation null p<0.05
- **INTERMEDIATE**: ≥2 of ≥5 match
- **ANTI_DIRECTION**: boundary ions cluster AWAY from cipher vocabulary
- **HONEST_NEG**: no boundary specificity

## Construction-equality null

- Random per-element vocabulary assignments (sampling cipher-cardinality sets)
- Class-level averaging (all lanthanides + actinides treated uniformly)
- Standard Bleaney g_J formula prediction (point-nucleus approximation)
- Alternative cycle-boundary identification (e.g., 2J+1, J, n-ℓ-1 as alternatives to L and 2S+1)

## Method

1. Pull lanthanide HFS A and B from Carnall-Crosswhite + NIST ASD
2. Pull actinide HFS A and B from Edelstein + Conway + recent literature  
3. Identify cycle-boundary positions per ion (L value, 2S+1 value, J value)
4. Apply cipher's locked vocabulary prediction
5. Construction-equality null per the four alternative formulations
6. Document at `external_research/test_f_frustration_cascade_lanthanide_actinide_ba_2026-05-21.md` (~2500-3000 words)

## Discipline anchors

- `[Let the Data Speak]`: gates LOCKED before data pull
- `[Test Description First]`: this is the pre-registration
- Per multi-layer framework: this is candidate 3rd cross-observable for frustration cascade
- Per constructive-band sharpening: WHICH cipher vocabulary values are operative depends on ion's frustration position

## Status

**PRE-REGISTERED 2026-05-21**. Queued for next session execution. The frustration cascade reading mode could promote from 2-observable to 3-observable confirmation if VALIDATED. Sample power requires actinide inclusion (lanthanides alone give n=2 boundary, underpowered).

## Cross-references

- F-DUAL-PLACEMENT P2 finding (Sm L=5 + Tb 2S+1=7 boundary observation)
- `[[cipher-multi-layer-framework]]` — frustration cascade reading mode
- `cipher_v13/V13_SPEC_AMENDMENT_K_NACCI_PER_CYCLE_2026-05-20.md`
- `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` (with constructive-band sharpening)
- F-QUASI-1 (quasicrystal {5} validation)
- Nuclear shell intruder cascade {7,9,11,13} (Mayer-Jensen 1949 + cipher convergence)
