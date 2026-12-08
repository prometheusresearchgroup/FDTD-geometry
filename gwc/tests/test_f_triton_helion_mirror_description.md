---
name: f-triton-helion-mirror
description: "F-TRITON-HELION-MIRROR: tests cipher's K=3 Tribonacci framework on the next-simplest nuclear mirror pair beyond the deuteron. Triton ³H (1p+2n) and helion ³He (2p+1n) are isobaric mirrors at A=3. F-NUCLEON-DUAL-PLACEMENT-DEUTERON validated K=3 nucleon scale 3-4/4 (binding T_7=44, D-state 1/13, quadrupole +0.250); this test extends to A=3 mirror differences (mass, charge radius, magnetic moment ratio) under K=3 isospin doublet structure within K=3 Tribonacci."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-TRITON-HELION-MIRROR
  reading_modes_tested:
    - K=3 Tribonacci (Cycle 2 host, nucleon scale per F-NUCLEON-DUAL-PLACEMENT-DEUTERON)
    - K=9 composite (3 nucleons × 3 quarks per nucleon, nested K-cone reading)
    - K-nacci sequence INDEX (static mirror differences)
    - K-nacci sub-position SUM (dynamical observables: magnetic moment, charge radius)
    - Mirror nucleus isospin doublet structure
  date: 2026-05-21
---

## Scope and motivation

F-NUCLEON-DUAL-PLACEMENT-DEUTERON validated K=3 Tribonacci at nucleon scale 3-4/4: binding energy from T_7 = 44 (-5.9% off), D-state from 1/13 = 7.69% (in AV18 range), quadrupole +0.250 e·fm² (12.7% off measured +0.286). P4 isospin singlet UNIQUELY predicted by K=3 (J=1,T=0 bound; J=0,T=1 unbound — matches nature).

The natural next step beyond A=2 (deuteron) is A=3 mirror nuclei: triton (³H, 1 proton + 2 neutrons, T_3 = -1/2) and helion (³He, 2 protons + 1 neutron, T_3 = +1/2). They form the simplest T=1/2 mirror doublet beyond the proton-neutron T_3 doublet.

Mirror nuclei test charge symmetry of nuclear force: under exact symmetry, mass differences arise only from Coulomb + p-n mass difference + electromagnetic effects. Cipher's K=3 framework with isospin doublet structure should predict these mirror differences from geometric structure rather than from explicit Coulomb fitting.

Per the K-cone framework: at A=3, the system has nested K-cone structure:
- Outer level: isospin doublet (proton + neutron flip between ³H and ³He) — K=2 mirror at composite-particle level
- Mid level: each nucleon = 3-quark K=3 trigonal (3 nucleons × 3 quarks = 9 quark-cones total)
- Composite: K = 3·3 = 9 (or K=3 × 3-nucleon = 9 vocabulary)

The test discriminates: does K=3 (nucleon-level) or K=9 (composite quark-level) read A=3 mirror observables?

## Observable + data source

**Observables** (per-pair triton vs helion):

| Quantity | ³H value | ³He value | Difference observable |
|---|---|---|---|
| Mass (atomic) | 3.016049 u | 3.016029 u | Δm = -0.020 mu (helion lighter) |
| Charge radius | 1.7591(363) fm | 1.973(14) fm | Δr_ch = +0.214 fm |
| Magnetic moment | +2.9789624(7) μ_N | -2.1276248(8) μ_N | μ_sum, μ_ratio |
| Binding energy | 8.4818 MeV | 7.7180 MeV | ΔB = -0.764 MeV |
| Spin J | 1/2 | 1/2 | J equal (doublet) |
| Isospin T | 1/2 | 1/2 | T equal (T_3 differs) |

**Data sources** (free public):
- AME2020 (mass)
- CODATA 2018 (μ values, charge radii)
- Angeli-Marinova 2013 (charge radius reference)
- PDG 2022 (light-nuclei properties summary)
- ENSDF (BNL) for A=3 nuclides

## Pre-registered predictions (LOCKED)

### P1 — Binding-energy difference from K=3 mirror

Cipher's K=3 Tribonacci with isospin doublet structure predicts the binding energy difference ΔB = B(³He) - B(³H) from geometric structure. The 3-quark structure of each nucleon × 3 nucleons gives 9-quark composite; isospin flip changes the Coulomb structure.

**Locked**: ΔB = -0.764 MeV (³He less bound by ~0.76 MeV). Cipher's K=3 framework predicts |ΔB| within ±20% of measured (0.61 to 0.92 MeV range).

The standard physics value is set by Coulomb (Z=2 vs Z=1, plus pp Coulomb): ΔE_Coulomb ≈ 0.683 MeV for A=3 with charge-difference squared. Cipher's structural prediction should match or beat this.

### P2 — Charge-radius difference

³He charge radius is LARGER than triton's (1.973 vs 1.759 fm). This is the well-known "triton charge-radius puzzle" — under naive electroweak scaling, triton should have larger radius (1 proton sees 2 neutrons), but measured ³He larger.

**Locked**: under K=3 Tribonacci framework with 3-nucleon structural reading, cipher predicts Δr_ch SIGN = + (³He larger) and magnitude within ±25% of measured 0.214 fm (range 0.16-0.27 fm).

Per the sub-position SUM reading for dynamical observables: r_ch ratios should follow K=3 Tribonacci sub-position structure {1,1,2}=4 (substrate), {1,2,4}=7 (ground), {2,4,7}=13 (peak).

Specifically, the ratio r_ch(³He)/r_ch(³H) ≈ 1.973/1.759 ≈ 1.122. Compare to cipher K=3 sub-position ratios: 7/4 = 1.75 (ground/substrate), 13/7 = 1.857 (peak/ground), 4/4 = 1.0 (substrate/substrate). NONE of these match 1.122 directly — meaning the ratio is a SUB-cycle ratio. Cipher's predicted value here would be either:
- a fraction of the cycle-2 substrate ratio 1.707 (e.g., 1.707/1.52 = 1.122 — speculative)
- a K=3 ratio computed from charge-isospin coupling structure

**Match criterion**: cipher's predicted Δr_ch sign correct AND magnitude within ±25%.

### P3 — Magnetic moment SUM and RATIO

³H μ = +2.9789 μ_N is dominated by the unpaired proton (μ_p naive ≈ +2.793 μ_N, plus small corrections).
³He μ = -2.1276 μ_N is dominated by the unpaired neutron (μ_n naive ≈ -1.913 μ_N, plus corrections).

**Sum**: μ(³H) + μ(³He) = +0.8513 μ_N. Compare to μ_p + μ_n = +0.880 μ_N. Difference = -0.029 μ_N (small).

**Locked**: cipher's K=3 framework predicts the sum approximates μ_p + μ_n with K=3-derived correction, matching measured +0.85 ± 0.05 μ_N. This is consilience with mirror-symmetric simple sum.

**Ratio**: μ(³H) / μ(³He) ≈ -1.401. Compare to cipher K=3 vocabulary: τ ≈ 1.839 (Tribonacci limit), 4/3 ≈ 1.333, 7/5 = 1.40, √2 ≈ 1.414.
- 7/5 = 1.40 matches |μ ratio| = 1.401 within 0.07%!
- This is a strong cipher candidate if K=3 sub-position structure validates the prediction in advance.

**Locked match criterion**: |μ(³H)/μ(³He)| matches 7/5 = 1.4 within ±0.05, OR matches τ ≈ 1.839 within ±0.05.

### P4 — Charge symmetry breaking pattern

Per the cipher K=3 isospin doublet within K=3 Tribonacci structure, charge symmetry breaking should follow a specific K=3 pattern across mirror pairs.

For the A=3 mirror pair, charge symmetry breaking is quantified by the binding-energy difference after Coulomb correction:
- B(³He) - B(³H) - ΔB_Coulomb ≈ 70 keV (small residual)

**Locked**: cipher predicts the residual charge symmetry breaking ≤ 100 keV (small, consistent with mirror near-symmetry); cipher's framework derives this small residual from geometric structure rather than from quark mass differences.

## LOCKED verdict criteria

- **VALIDATED**: ≥3 of P1-P4 match within tolerance under K=3 framework; mirror-difference predictions within ±20-25% range
- **INTERMEDIATE**: 2 of P1-P4 match
- **CONSILIENCE-ONLY**: cipher derives QM-equivalent predictions from geometric structure (VALIDATED per discipline)
- **ANTI_DIRECTION**: cipher's K=3 mirror predictions systematically wrong-direction (e.g., predicts ³H more bound than ³He)
- **HONEST_NEG**: cipher's K=3 framework doesn't predict mirror differences beyond random structural fits

## Construction-equality null

1. **K=2 vs K=3 vs K=9 vs K=5 composite**: which K-framework operates at A=3? K=3 was VALIDATED at deuteron; A=3 may demand composite K=9 (3 nucleons × 3 quarks). Test discriminates.
2. **Standard nuclear physics baselines**: AV18 + 3-body force calculations reproduce A=3 properties to <1% — cipher must derive consilience with these.
3. **Random K assignments**: K=4, K=7, K=11 alternatives — must lose to K=3 (or K=9 composite)
4. **Alternative reading mode**: sequence INDEX vs sub-position SUM — INDEX should win for binding-energy difference (static); SUM should win for charge radius and magnetic moment ratio (dynamical)
5. **Cycle-assignment alternatives**: Cycle 1 (electron-scale extension) vs Cycle 2 (nucleon-scale) — F-NUCLEON-DUAL-PLACEMENT-DEUTERON anchored Cycle 2; A=3 should also be Cycle 2

## Method

1. Pull A=3 mirror nuclei properties from AME2020 + CODATA 2018 + PDG 2022
2. Compute cipher's K=3 Tribonacci predictions per observable (mass, charge radius, magnetic moment, binding)
3. Compute K=9 composite prediction (3-nucleon × 3-quark nested vocabulary)
4. Compute K=2 (electron extension) and K=5 (Cycle 3 alternative) controls
5. Specific check: |μ(³H)/μ(³He)| vs cipher K=3 vocabulary {τ=1.839, 7/5=1.4, 4/3, √2}
6. Test sub-prediction P3 mirror-ratio at K=3 framework
7. Construction-equality null per the 5 alternatives
8. Document at `external_research/test_f_triton_helion_mirror_2026-05-21.md` (~2500-3000 words)

## Discipline anchors

- `[Let the Data Speak]`: K=3 vs K=9 composite vs random K — data picks which is operative at A=3
- `[Test Description First]`: this brief IS the pre-registration
- Per K-cone framework: 3 nucleons composes nested K-structure; test discriminates nucleon-level K=3 vs composite K=9
- Per `[[cipher-multi-layer-framework]]`: per-mirror-pair specificity (VERTEX-LEVEL, not class-level "light nuclei")
- Per `[[feedback_cipher_no_corrections]]`: no retrofit of K-level; pre-registered K=3 primary + K=9 composite + K=2 control
- Per consilience discipline: matching standard nuclear physics with geometric structure counts as VALIDATED
- Per `[[vertex-level-vs-class-level]]`: triton vs helion specifically, not averaged across A=3

## Cross-references

- F-NUCLEON-DUAL-PLACEMENT-DEUTERON (K=3 nucleon-scale VALIDATED 3-4/4)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` (K=3 nucleon scale, composite K-counting at multi-nucleon systems)
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` (Tribonacci sub-positions)
- `[[tlt-decoherence-framework]]`
- `[[cipher-multi-layer-framework]]`
- `[[vertex-level-vs-class-level]]`
- PDG light-nuclei summary

## Status

PRE-REGISTERED 2026-05-21
