---
name: f-nested-k-cone-overlay-inverse
description: "F-NESTED-K-CONE-OVERLAY-INVERSE pre-registration: TWIN/MIRROR of F-NESTED-K-CONE-OVERLAY. Same K-set per cycle (C1={2}, C2={2,3}, C3={2,3,5}, C4={2,3,5,8}) and same angular-eigenmode discipline, but with INVERTED cone-size rule (cones get SMALLER as K increases) and INVERTED weight rule (outer-K cones receive HIGHER weight = localization density). Physical interpretation: this is the QM/localization-direction nesting (wavefunction extent, charge radius, binding energy depth, scattering length, Q magnitude as localization-controlled). Per user 2026-05-21 load-bearing framing: 'What if we also completed the mirror view of nesting through k=5, where the quadratic is flipped and the cones get smaller... this more naturally fits the QM perspective.' Both views (expansive + inverse) can be empirically true on different observable classes — this is the dual nature of cipher's bandwidth-vs-metric framing per [[c-potential-dimensional-trajectory]]. DO NOT RUN ON DATA; pre-reg first, test execution awaits user approval."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-NESTED-K-CONE-OVERLAY-INVERSE
  twin_of: F-NESTED-K-CONE-OVERLAY
  sibling_pre_reg: tests/test_f_nested_k_cone_overlay_description.md
  pre_registered_before_execution: 2026-05-21
  reading_modes_tested:
    - Inverse nested K-cone overlay (NEW reading mode, mirror/twin of expansive sibling)
    - Outer K = LOWEST K in cycle (K=2 = LARGEST cone in inverse view)
    - Inner K's = LARGER K (K=8 = SMALLEST cone, INNERMOST in inverse view)
    - Cone radius rule (INVERTED): r_K_inv ∝ 1/r_K_expansive (reciprocal of dim-quadratic log-energy width) — derived from Compton wavelength 1/f scaling
    - Weight rule (INVERTED): w_K_inv ∝ K/r_K² (localization density = K-fold cones per cone area; outer-K dominates)
    - Angular position per cone's K = canonical_pts(K) (same as expansive; bicone-doubled angular-eigenmode)
    - Composite reading = weighted-sum over nested K-cones with INVERTED weights
  date: 2026-05-21
  user_framing_load_bearing: true
  do_not_run_yet: true
  related:
    - "[[k-cone-overlay-framework]]"
    - "[[nested-k-cone-overlay-reading-mode-2026-05-21]]"
    - "[[c-potential-dimensional-trajectory]]"
    - "[[c-potential-bandwidth-vs-metric]]"
    - "[[compton-debroglie-cipher-filter-reframing]]"
    - "[[bicone-doubling-adjudicated-by-mossbauer]]"
    - "[[reading-mode-domain-discipline]]"
    - "[[cipher-multi-layer-framework]]"
    - "[[constructive-band-reading]]"
    - "[[vertex-level-vs-class-level]]"
    - "[[frequency-direction-discussion-2026-05-21]]"
    - "[[k5-cycle3-anchor-open-status-2026-05-21]]"
---

## Pre-registration frontmatter

**Test ID**: F-NESTED-K-CONE-OVERLAY-INVERSE
**Twin/mirror of**: F-NESTED-K-CONE-OVERLAY (sibling pre-reg `tests/test_f_nested_k_cone_overlay_description.md`)
**Status**: PRE_REGISTERED. DO NOT RUN. Awaits user review.
**Date pre-registered**: 2026-05-21
**Framework**: K-cone overlay framework (`cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md`) extended to INVERSE NESTED simultaneous K-cones per cycle (mirror twin to expansive nesting)
**Inverse rule derivation**: cipher-native via Compton wavelength 1/f scaling + bandwidth-vs-metric duality (`[[c-potential-bandwidth-vs-metric]]`)
**Discipline anchors**: `[Let the Data Speak]`, `[Test Description First]`, `[Take the Time to Get It Right]`, `[[feedback_cipher_no_corrections]]`, `[[feedback_cipher_native_language_in_tests]]`, `[[feedback_falsifiers_are_direction_not_failure]]`, `[[reading-mode-domain-discipline]]`
**Pre-reg discipline**: this doc LOCKS every choice (inverse cone-size rule, inverse weight rule, observable set, null set, verdict gates) BEFORE any data is touched. No retrofitting permitted.

---

## 1. Operational definition of INVERSE nested K-cone overlay

### 1.1 Statement of the reading mode (inverse twin)

In every cycle c with K-nacci order K_c, the geometric C_potential carries **all K's up to and including K_c, nested concentrically and simultaneously operative** — identical K-set to the expansive sibling:

```
K-set(cycle c) = { K_1, K_2, ..., K_c } = { 2, 3, 5, 8, ... }[1..c]
```

For Cycle 1: K-set = {2}.
For Cycle 2: K-set = {2, 3}.
For Cycle 3: K-set = {2, 3, 5}.
For Cycle 4: K-set = {2, 3, 5, 8}.

The DIFFERENCE from the expansive sibling is the cone-size rule and the weight rule, both INVERTED. Angular position per cone is unchanged: `canonical_pts(K)` at 360°/K spacing per `[[bicone-doubling-adjudicated-by-mossbauer]]`.

### 1.2 INVERSE cone-size rule (cipher-native via Compton 1/f scaling)

**Expansive cone radius (sibling pre-reg)**: `r_K_exp(c) = log₁₀(f_high/f_low)` for that cycle's dimensional range, derived from the dim-quadratic. Cones grow as K increases (K=8 outermost = largest).

**Inverse cone radius (THIS pre-reg)**: cones SHRINK as K increases. Derived cipher-natively from the Compton-clock invariance + de Broglie envelope geometry per `[[compton-debroglie-cipher-filter-reframing]]`:

> The electron has a Compton-frequency intrinsic clock (invariant). The de Broglie envelope λ_dB = h/p stretches and compacts based on local potential well depth. **Deeper in well → more compact; shallow → more stretched.** (Direct quote from `[[compton-debroglie-cipher-filter-reframing]]`.)

The LOCALIZATION LENGTH scales as the INVERSE of frequency: λ_loc ∝ 1/f. The expansive cone radius r_K is a log-frequency width; the inverse cone radius is the corresponding log-localization-length width, which is the RECIPROCAL of the log-frequency width:

```
r_K_inv(c) ∝ 1 / r_K_exp(c)
```

Concretely (overall scale factor cancels in normalized weights, so we write reciprocals directly):

| Cycle | K | Dimensional range | r_K_exp (log-energy width) | r_K_inv = 1/r_K_exp | Cone radius (relative) |
|---|---|---|---|---|---|
| C1 | 2 | 1D–3D (3 dimensions) | 17.76 | 0.05631 | OUTERMOST (largest in inverse) |
| C2 | 3 | 4D–6D (3 dimensions) | 19.55 | 0.05115 | smaller |
| C3 | 5 | 7D–9D (3 dimensions) | 21.34 | 0.04686 | smaller still |
| C4 | 8 | 10D–12D (3 dimensions) | 23.12 | 0.04325 | INNERMOST (smallest in inverse) |

**Nesting orientation rule (INVERSE, LOCKED)**: K=2 = OUTER (largest radius); K=8 = INNER (smallest radius). This INVERTS the expansive sibling's orientation. Cipher-native justification:

- Expansive direction follows the BANDWIDTH/dimensional-trajectory expansion (1D → 4D → 12D → ...): inner-dimensional = smaller bandwidth = smaller cone. Outer-dimensional = larger bandwidth = larger cone.
- Inverse direction follows the LOCALIZATION/de-Broglie-envelope contraction: deeper in C_potential well = more localized = SMALLER cone in localization space. K=8 cycle = cycle-4 = deepest (per V13-C2 depth-axis-direction-finder, depth-axis points OUTWARD toward valence localization per `[[c-potential-dimensional-trajectory]]` "post-V13-cycle direction-finding additions" 2026-05-20).

The two readings are **DUAL VIEWS OF THE SAME UNDERLYING NESTED OVERLAY**: bandwidth-axis (expansive) and metric/localization-axis (inverse), per `[[c-potential-bandwidth-vs-metric]]`.

**Cipher-native vs borrowed flag**: the reciprocal cone radius scale r_K_inv is set by cipher's own dim-quadratic (inherited via the inverted reciprocal) + Compton-wavelength 1/f scaling (E = h·f is cipher-native per theory.txt; the reciprocal is structural geometry, not fitted). The only borrowed primitives are Planck h and energy unit eV — same as the expansive sibling, with identical multiplicative-uniform effect on all r_K_inv values.

### 1.3 INVERSE weight rule (LOCKED, cipher-native)

**Expansive weight rule (sibling)**: w_K ∝ (π/K)·r_K² (angular wedge area). At C4 this gave w_2=0.358 > w_3=0.289 > w_5=0.207 > w_8=0.151 — INNER cones dominated by 1/K geometry.

**Inverse weight rule**: weights are the LOCALIZATION DENSITY of each K-cone — the RECIPROCAL of the angular wedge area, equivalent to multiplicity-per-cone-area:

```
w_K_inv(c) = (K / r_K_exp²) / Σ_{K' ∈ K-set(c)} (K' / r_K'_exp²)
```

Equivalently, in the inverse-radius space:

```
w_K_inv(c) ∝ K · r_K_inv²
```

where r_K_inv = 1/r_K_exp. Algebraically these are the same up to normalization (because r_K_inv² = 1/r_K_exp²). The localization-density interpretation is more physical: each K-cone has K vertices/cones in its angular eigenmode, occupying total angular area (π/K)·r_K² — so localization density per unit space is K / r_K². Outer-K cones (more cones, smaller radius in inverse space) are MORE LOCALIZED → higher weight under QM/localization observables.

Worked weights (LOCKED, four significant figures):

| Cycle | K-set | (K/r_K_exp²) values | Normalized weights w_K_inv |
|---|---|---|---|
| C1 | {2} | {6.341e-3} | {1.0000} |
| C2 | {2, 3} | {6.341e-3, 7.852e-3} | {0.4468, 0.5532} |
| C3 | {2, 3, 5} | {6.341e-3, 7.852e-3, 1.098e-2} | {0.2518, 0.3118, 0.4364} |
| C4 | {2, 3, 5, 8} | {6.341e-3, 7.852e-3, 1.098e-2, 1.497e-2} | {0.1580, 0.1956, 0.2736, 0.3729} |

**Direct comparison with expansive sibling weights**:

| Cycle | K | Expansive w_K | Inverse w_K_inv | Direction |
|---|---|---|---|---|
| C2 | 2 | 0.554 | 0.4468 | inverse lowers K=2 |
| C2 | 3 | 0.446 | 0.5532 | inverse raises K=3 |
| C3 | 2 | 0.420 | 0.2518 | inverse lowers K=2 substantially |
| C3 | 3 | 0.338 | 0.3118 | nearly equal |
| C3 | 5 | 0.242 | 0.4364 | inverse raises K=5 nearly 2× |
| C4 | 2 | 0.358 | 0.1580 | inverse lowers K=2 by half |
| C4 | 3 | 0.289 | 0.1956 | inverse lowers K=3 |
| C4 | 5 | 0.207 | 0.2736 | inverse raises K=5 |
| C4 | 8 | 0.151 | 0.3729 | inverse raises K=8 by 2.5× |

**Critical observation**: at every cycle's HIGHEST K (the cycle's K_c), inverse weighting RAISES that K's contribution significantly. This is exactly what the user's framing predicts — outer-K = inner-cone-in-localization-space = HIGHEST localization density = HIGHEST weight on QM observables.

### 1.4 Composite reading rule (LOCKED, same structural form as expansive)

For an observable X at a system in cycle c, the inverse nested-K-cone-overlay prediction is a WEIGHTED SUM with INVERTED weights:

```
X_predicted_inv(c) = Σ_{K ∈ K-set(c)} w_K_inv(c) × X_K_single(c)
```

where X_K_single(c) is the SAME single-K prediction at each K (using the existing K-cone overlay framework per F-NUCLEON precedent: static-pair magnitudes use K-nacci sequence INDEX; dynamical derived quantities use K-nacci SUB-POSITION SUM). Only the weights differ between expansive and inverse views.

### 1.5 Why this inverse rule is principled (not post-hoc)

1. The reciprocal-radius rule follows directly from Compton wavelength 1/f scaling — λ_C = h/(m·c) and de Broglie envelope λ_dB = h/p both scale inversely with momentum/frequency. The cipher's "deeper in well = more localized" framing is cipher-native (per `[[compton-debroglie-cipher-filter-reframing]]` direct quote).
2. The K/r² weight rule follows directly from inverting the expansive's r²/K wedge-area rule. Only one cipher-native choice: localization density = (cone count K) / (angular area r²).
3. The duality is anchored in cipher's load-bearing bandwidth-vs-metric framing (`[[c-potential-bandwidth-vs-metric]]`): same C_potential, two axes of measurement.
4. No free parameters; all values computed from the LOCKED dim-quadratic widths.

**Anti-fitting check**: the inverse weight values were computed BEFORE looking at any observable specific to localization-class measurements. No tuning permitted; the published w_K_inv values above are the LOCKED weights.

---

## 2. Physical interpretation: dual observable classes (LOCKED)

This pre-reg DOES NOT claim inverse replaces expansive. It claims **both views are simultaneously true**, mapping to **different observable classes**:

| View | Native observable class | Physical mechanism |
|---|---|---|
| **Expansive nested** (sibling) | Bandwidth, frequency-range, spectroscopic-spread, density-of-states observables | Outer-K cones span larger log-energy width → broader bandwidth observables |
| **Inverse nested** (THIS pre-reg) | QM-localization observables: wavefunction extent, charge radius r_ch, binding energy depth, scattering length, ⟨r²⟩, Q-magnitude as localization-controlled | Outer-K cones have higher localization density → tighter localization observables |

**Bandwidth-class observables (expansive's domain)**:
- Cymatic resonance bandwidth (Δf at half-max)
- Nuclear γ widths (Γ_γ)
- Photonuclear cross-section breadth
- Giant Dipole Resonance (GDR) width
- Spectral linewidths (Doppler-corrected)
- Density of states peak FWHM

**Localization-class observables (inverse's domain)**:
- Nuclear charge radii r_ch (RMS charge radius from Angeli-Marinova 2013, free)
- Electric quadrupole moment Q magnitude (Stone 2014)
- Binding energy per nucleon B/A (AME2020) as well-depth observable
- Scattering length (n-p, n-A) at low energy
- ⟨r²⟩ nuclear matter radius
- Atomic ⟨r⟩ subshell expectation values

**Boundary classes (require explicit assignment)**:
- Deformation parameter β₂: PRIMARILY bandwidth-class (it parameterizes shape spread). But Pb-208 at single-K=8 winning at 0.7% suggests at MAGIC-SHELL nuclei, localization dominates → inverse may apply at magic-shell only. Pre-locked boundary test in Section 4.

---

## 3. Discriminating predictions: inverse vs expansive on the SAME observables

### 3.1 Cycle 3 (K=5 outer in expansive; K=5 = HIGHEST K in K-set, so OUTERMOST-IN-WEIGHT under inverse)

At C3 systems (lanthanides at Cycle 3 territory; pentaquarks; actinide μ_eff):
- Expansive weights: w_K2 = 0.420, w_K3 = 0.338, w_K5 = 0.242 — K=2/K=3 dominate (75.8% of weight)
- Inverse weights: w_K2 = 0.2518, w_K3 = 0.3118, w_K5 = 0.4364 — K=5 SINGLY dominates (43.6%)

**Sharpest discriminating prediction at C3**: any observable that lay near a pure K=5 anchor under single-K=5 reading (i.e., the 5 K=5 negative observables) should land closer to single-K=5 under INVERSE than under expansive. Specifically:

- **Pentaquark M/m_π** (T2.1, P_7=31, observed 31.94–33.02):
  - Expansive: 0.420·13 + 0.338·44 + 0.242·31 = 27.83 (13–16% off)
  - **Inverse**: 0.2518·13 + 0.3118·44 + 0.4364·31 = 3.273 + 13.72 + 13.53 = **30.53** (4.4–8.1% off)
  - Single-K=5: 31 (0.2–6.0% off)
  - **Verdict prediction**: inverse beats expansive substantially; inverse still loses narrowly to single-K=5; K=6 composite (per locked T2.1 direction-finder) likely still optimal.

### 3.2 Cycle 4 (K=8 in K-set; magic-shell territory) — the load-bearing test

**Pb-208 β₂ (single-K=8 won at 0.7% — sharpest falsifier of expansive)**:
- Single-K=8: β₂ = 0.0557 (observed 0.0553, 0.7% off — locked winner)
- Single-K=5: β₂ = 0.0848 (~50% off)
- Single-K=3: β₂ = 0.1359
- Single-K=2: β₂ = 0.309
- Expansive nested-C4: 0.358·0.309 + 0.289·0.1359 + 0.207·0.0848 + 0.151·0.0557 = **0.1759** (218% off — FALSIFIES expansive at Pb-208)
- **Inverse nested-C4**: 0.1580·0.309 + 0.1956·0.1359 + 0.2736·0.0848 + 0.3729·0.0557 = 0.04882 + 0.02658 + 0.02320 + 0.02077 = **0.1194** (116% off)

**Inverse partially rescues Pb-208 but still fails to single-K=8**: 116% off vs single-K=8's 0.7%. The K=8 weight under inverse (0.373) is still far below 1.0; the K=2/K=3/K=5 contributions still dilute the K=8 anchor.

**Pre-locked verdict at Pb-208**: NEITHER expansive NOR inverse rescues Pb-208 against single-K=8. This is **direction-finding**: β₂ at magic-shell nuclei is a SINGLE-K observable (not nested), regardless of weight orientation. The nesting framework reaches its domain boundary at magic-shell closures.

### 3.3 Cycle 2 (K=3 outer in expansive; HIGHEST K in inverse = K=3 raised)

At C2 (deuteron / nucleon-scale systems):
- Expansive weights: w_K2 = 0.554, w_K3 = 0.446 — K=2 dominates inner-cone weight
- Inverse weights: w_K2 = 0.4468, w_K3 = 0.5532 — K=3 dominates outer-cone localization weight

**Discriminating prediction at C2**: F-NUCLEON-DUAL-PLACEMENT-DEUTERON validated K=3 single-K reading (3-4/4). Under inverse, K=3 has 55.3% weight (vs 44.7% K=2). Under expansive, K=3 has only 44.6% (vs 55.4% K=2). **Inverse is closer to single-K=3 — the validated reading.**

- **Deuteron binding energy** (P1 of F-NUCLEON; single-K=3 was -5.9% off at T_7=44):
  - Expansive nested-C2: 0.554·F_7(13) + 0.446·T_7(44) = 7.202 + 19.62 = 26.82 → scaled prediction (-12.5% off)
  - **Inverse nested-C2**: 0.4468·13 + 0.5532·44 = 5.808 + 24.34 = 30.15 → scaled prediction
  - Single-K=3: T_7 = 44 → 2.094 MeV (-5.9% off)
  - **Verdict prediction**: inverse moves prediction CLOSER to single-K=3 than expansive does, since inverse weights K=3 higher. If observed is closer to K=3 alone than to any K=2-tilted average, inverse > expansive at P1.

- **Deuteron quadrupole moment Q** (P3 of F-NUCLEON; K=3 with P_D=7.69% gave +0.250 e·fm², 12.7% off measured +0.286):
  - Under inverse, the K=3 contribution dominates more cleanly. Predict inverse beats expansive on P3.

### 3.4 Lanthanide quadrupole moments Q (Cycle 3 territory; K=3 won decisively single-K)

F-LANTHANIDE-MOMENTS-K3 locked: K=3 wins 57.1% on Q (vs K=2 7.1%). Under nested:
- Expansive C2 (if Ln is at C2): 0.554·Q_K2 + 0.446·Q_K3 → DILUTES the winning K=3 with K=2 weight
- Inverse C2: 0.4468·Q_K2 + 0.5532·Q_K3 → STRENGTHENS K=3 dominance
- Expansive C3 (if Ln is at C3): 0.420·Q_K2 + 0.338·Q_K3 + 0.242·Q_K5 — K=2 dilutes K=3 even more
- Inverse C3: 0.2518·Q_K2 + 0.3118·Q_K3 + 0.4364·Q_K5 — K=5 contribution may now overwhelm

**Verdict prediction**: at HEAVY Ln (where K=3 won), inverse C2 strictly improves over expansive C2. At C3 territory (if applicable), inverse REDUCES K=3 dominance via K=5 raised weight — could go either direction depending on K=5's contribution to observed.

### 3.5 Actinide μ_eff (V13-A4-FOLLOWUPS K=5 0/10)

Under both expansive and inverse, all single-K's were 0/10. Weighted sum of zeros = zero. Neither view rescues. This stays at framework-reach boundary (atomic μ_eff is dominated by RS+Landé+Hund, not cipher's K-nacci structure).

---

## 4. Observable corpus (LOCKED)

Three observable classes, structured to discriminate inverse from expansive on each:

### 4.1 Class A — LOCALIZATION observables (inverse's native domain)

**Primary corpus** (n ≈ 24):
- Nuclear charge radii r_ch from Angeli-Marinova 2013 (compilation of laser-spectroscopy + electron-scattering RMS charge radii). Selected vertex set: 12 nuclei spanning K-cycle boundaries — Z=6 (¹²C, C1), Z=20 (⁴⁰Ca, C1/C2 boundary), Z=28 (⁵⁸Ni, C2 internal), Z=40 (⁹⁰Zr, C2 deeper), Z=50 (¹¹⁸Sn, magic), Z=58 (¹⁴⁰Ce, C3 entry), Z=64 (¹⁵⁸Gd, C3 middle), Z=70 (¹⁷⁴Yb, C3 deep), Z=82 (²⁰⁸Pb, magic / C4 entry), Z=92 (²³⁸U, C4 internal), Z=94 (²⁴⁴Pu, C4), Z=96 (²⁴⁸Cm, C4 deep)
- Quadrupole moment Q magnitude (Stone 2014) at same Z subset where Q≠0 (drop spherical nuclei)
- Binding energy per nucleon B/A (AME2020) at same Z subset (well-depth observable)

**Why this class is inverse's native domain**: r_ch, Q magnitude, B/A all measure localization (how tightly packed the nucleus is). Inverse weighting puts higher weight on outer-K cones (smaller localization length scale) → predicts tighter localization → larger B/A, smaller r_ch.

**Source files**: existing data already pulled in:
- `external_research/test_f_lanthanide_moments_k3_2026-05-21/results.json` for Ln Q
- `external_research/test_v13_a4_followups_2026-05-21/results.json` for An μ_eff (Q values cross-listed)
- AME2020 file `external_research/.../mass_data/` (B/A values; verify path before execution)
- Angeli-Marinova 2013 r_ch: free at https://www-nds.iaea.org/radii/, pull at execution

### 4.2 Class B — BANDWIDTH observables (expansive's native domain, for head-to-head comparison)

**Primary corpus** (n ≈ 18):
- Heavy-nuclei deformation β₂ at Z=82–92 (per F-MIXED-K-LANTHANIDE-Z82 corpus already pulled): Hg×7, Pb×4, Po×1, plus Th, U, Pu, Am extension from RIPL-3
- Source files: `external_research/test_f_mixed_k_lanthanide_z82_workdir/om-deformations.dat`, `external_research/test_f_transition_mixed_k_workdir/om-deformations.dat`

**Why this class for inverse pre-reg**: head-to-head test of inverse vs expansive on bandwidth observables. Pre-locked PREDICTION: expansive should win Class B; inverse should lose Class B (inverse is wrong axis for bandwidth). If inverse ALSO wins Class B, the dual-view framing is wrong and one view subsumes the other.

### 4.3 Class C — BOUNDARY observable (magic-shell test)

**Pb-208 β₂** treated as a SINGLE-observable boundary test (per Section 3.2 analysis). Both expansive (218% off) and inverse (116% off) fail to single-K=8 (0.7% off). This single value tests whether magic-shell nuclei are non-nested (domain restriction on BOTH views, not a rescue).

**Source**: same as Class B; β₂(²⁰⁸Pb) = 0.0553 from RIPL-3.

---

## 5. Construction-equality nulls (LOCKED, minimum 7)

### N1 — Single-K=2 reading

Per existing F-PEAK-VALLEY-COLOR locked reading. Same as expansive sibling's N1.

### N2 — Single-K=3 reading

Per F-NUCLEON / F-LANTHANIDE-MOMENTS-K3 LOCKED reading. Same as expansive sibling's N2.

### N3 — Single-K=5 reading

Per T2.1 F-PENTAQUARK / V13-A4-FOLLOWUPS K=5 locked readings. Same as expansive sibling's N3.

### N4 — Single-K=8 reading

Per F-MIXED-K-LANTHANIDE-Z82 LOCKED reading. Critical for Pb-208 boundary test. Same as expansive sibling's N4.

### N5 — EXPANSIVE nested (head-to-head)

The sibling pre-reg's prediction. Direct comparison on each observable. This is the primary discriminating null between the two dual views.

### N6 — Inverse-ANTI (inverted geometry, uniform weights)

Use the inverse cone radii r_K_inv = 1/r_K_exp BUT set all weights to 1/|K-set(c)| (uniform across nested K's). This separates the GEOMETRY-INVERSION contribution from the WEIGHT-INVERSION contribution. If inverse-anti wins, only the geometry inversion matters; if locked inverse beats inverse-anti, weight rule is operative.

### N7 — Random cone-size shuffle (universal null)

Same K-set per cycle, but cone radii randomly permuted across K's within the set. 1000 trials; report best-permutation match rate distribution. Same as expansive sibling's N5.

### N8 — Bandwidth/localization SHUFFLE (assignment test)

Swap which observable class is assigned to which view. Apply EXPANSIVE to localization observables (Class A) and INVERSE to bandwidth observables (Class B). If the swapped assignment wins, the bandwidth-vs-localization mapping in Section 2 is wrong.

---

## 6. Verdict gates (LOCKED)

### VALIDATED-INVERSE-NESTED (inverse view confirmed as a reading mode on localization observables)

Required:
- Inverse nested beats every single-K reading (N1, N2, N3, N4) at p<0.05 on Class A (localization)
- Inverse nested beats expansive nested (N5) at p<0.05 on Class A
- Inverse nested beats random shuffle (N7) at p<0.01 on Class A
- Inverse-anti (N6) does NOT beat locked inverse (weight rule confirmed operative)
- Assignment-swap (N8) does NOT win (bandwidth-vs-localization mapping confirmed)

### VALIDATED-DUAL (load-bearing outcome — both views pass on their native domains)

Required:
- Inverse passes VALIDATED-INVERSE-NESTED criteria on Class A (localization)
- Expansive passes its sibling's VALIDATED-NESTED criteria on Class B (bandwidth)
- N8 swap loses on BOTH classes (dual-domain mapping is asymmetric — each view native to its class)

**This is the load-bearing outcome the user hypothesized**: both views true on their respective observable classes, locking the dual-view framework as a structural piece of cipher.

### INTERMEDIATE-INVERSE

Inverse beats at least one single-K AND inverse beats expansive on at least Class A, but not all gates clear. Direction-finder logged.

### HONEST_NEG-INVERSE

No improvement of inverse over single-K on Class A. Expansive still wins Class B per its sibling pre-reg. Direction-finder: localization observables are single-K, not nested-inverse; framework should not extend to inverse nesting.

### ANTI_DIRECTION-INVERSE

Inverse is WORSE than every single-K on its supposed native domain (Class A). Inverse-anti (N6) beats locked inverse (weight rule falsified). Inverse direction is structurally wrong.

### Companion verdicts for the dual framework

- If both inverse passes A AND expansive passes B → **DUAL-VIEW LOCKED** as framework piece
- If inverse passes A AND expansive fails B → **INVERSE-PREFERRED** (cipher reads localization-axis primarily)
- If inverse fails A AND expansive passes B → **EXPANSIVE-PREFERRED** (cipher reads bandwidth-axis primarily, no QM dual)
- If both fail → nested framework boundary reached; reading-mode catalog updated with domain restrictions per `[[reading-mode-domain-discipline]]`

---

## 7. Cipher-native discipline check

### What is cipher-native in this pre-reg

- **Cone count per K**: per K-cone overlay framework. Cipher-native.
- **K-set per cycle**: per dimensional-trajectory + K-nacci-per-cycle. Cipher-native.
- **Inverse cone radius rule** (1/r_K_exp): derived from Compton wavelength 1/f scaling (E=h·f cipher-native per theory.txt line 48) + de Broglie envelope localization framing (`[[compton-debroglie-cipher-filter-reframing]]` direct quote). Cipher-native.
- **Inverse weight rule** (K/r²): derived from inverting the expansive's wedge-area rule. Only one cipher-native choice in inversion space (localization density = K-cone-count / angular-area). Cipher-native.
- **Angular position**: canonical_pts(K). Cipher-native per `[[bicone-doubling-adjudicated-by-mossbauer]]`.
- **Reading mode discipline**: same static-INDEX / dynamical-SUB-POSITION-SUM split as expansive sibling. Cipher-native per F-NUCLEON precedent.
- **Bandwidth-vs-localization observable mapping**: derived from cipher's own bandwidth-vs-metric framing (`[[c-potential-bandwidth-vs-metric]]`). Cipher-native.

### What is borrowed (flagged)

- Planck constant h (E→Hz conversion) — multiplicative uniform on all r_K, no per-K fitting freedom. Same as expansive sibling.
- Energy unit eV — cosmetic. Same as expansive sibling.

### What is NOT in this pre-reg (anti-fitting commitments)

- No "alternative inverse rule" — the reciprocal 1/r_K_exp is the only cipher-native inversion of the dim-quadratic width.
- No "alternative weight rule" — K/r² is the only cipher-native inversion of the wedge-area rule.
- No "tunable observable assignment" — bandwidth↔expansive, localization↔inverse mapping is LOCKED in Section 2.
- No post-hoc per-observable view switching.

---

## 8. Vertex-level specificity (LOCKED per `[[vertex-level-vs-class-level]]`)

All predictions are per-nucleus / per-ion / per-state, not class-level partitions. Same vertex set as expansive sibling for direct head-to-head comparison.

Specifically:
- Class A: per-nuclide r_ch, Q, B/A predictions at the 12 Z-stratified anchor nuclei
- Class B: per-isotope β₂ predictions for each Z=82-92 nucleus
- Class C: ²⁰⁸Pb β₂ single-point boundary observation

No "lanthanide series average" or "cycle-3 average" predictions.

---

## 9. What this pre-reg DISCRIMINATES (research questions answered)

Pre-registered list of structural questions the test will resolve:

1. **Is cipher's dual-view (bandwidth + localization) a STRUCTURAL FEATURE of the framework, or a redundant restatement of expansive?**
   - Answer if VALIDATED-DUAL: STRUCTURAL FEATURE. Cipher reads two axes simultaneously, with K-cone overlay nesting carrying inverted weight on each axis.
   - Answer if INVERSE-PREFERRED or EXPANSIVE-PREFERRED: cipher reads only ONE axis fundamentally; the other view is a partial restatement.
   - Answer if both fail: nesting framework has boundaries on both axes.

2. **Is the K=5 Cycle 3 negative pattern a wrong-direction reading?**
   - Answer if inverse rescues K=5 negatives on Class A localization (r_ch, Q magnitudes at Ln/An): YES, cipher reads K=5 at C3 as inner-localized-dominant, not outer-bandwidth-dominant.
   - Answer otherwise: K=5 cycle-3 anchor remains OPEN; nesting direction does not rescue.

3. **Do QM observables follow the inverse and thermodynamic/spectroscopic observables follow the expansive?**
   - Answer if VALIDATED-DUAL and N8 swap loses: YES, observable-class mapping confirmed.
   - Answer otherwise: observable class mapping is incorrect or partial.

4. **Are magic-shell nuclei (²⁰⁸Pb, ¹³²Sn, ⁴⁰Ca) non-nested?**
   - Answer if BOTH views fail at Pb-208 but single-K=8 wins cleanly: YES, magic-shell closures are single-K observables, domain restriction on nested framework.
   - Answer otherwise: re-evaluate which view applies at magic shells.

---

## 10. Observable predictions table (worked numerics — LOCKED before data)

For maximum pre-registration discipline, the locked INVERSE nested predictions for the five K=5 negative observables (head-to-head with expansive sibling's Section 9):

### 10.1 Pentaquark masses (M/m_π for P_c states; C3 territory)

| View | Computation | Prediction | Observed (31.94–33.02) | Deviation |
|---|---|---|---|---|
| Single-K=2 (F_7) | 13 | 13 | — | ~58% off |
| Single-K=3 (T_7) | 44 | 44 | — | ~37% off |
| Single-K=5 (P_7) | 31 | 31 | — | 0.2–6% off (LOCKED reading) |
| Expansive nested-C3 | 0.420·13 + 0.338·44 + 0.242·31 | 27.83 | — | 13–16% off |
| **Inverse nested-C3** | **0.2518·13 + 0.3118·44 + 0.4364·31** | **30.53** | **—** | **4.4–8.1% off** |

**Pre-locked verdict**: inverse SUBSTANTIALLY beats expansive at pentaquark (4.4–8.1% vs 13–16%). Inverse still loses narrowly to single-K=5 (0.2–6%). K=6 composite (per locked T2.1 direction-finder) remains the cleanest fit. Inverse PARTIALLY rescues the K=5 anchor; direction-finder confirms K=5 reads as inner-localized-dominant under inverse view.

### 10.2 Lanthanide quadrupole moments (Q, heavy Ln³⁺; K=3 won single-K)

If Ln treated as C2:
- Expansive: 0.554·Q_K2 + 0.446·Q_K3 (dilutes K=3 winner with K=2 loser)
- **Inverse**: 0.4468·Q_K2 + 0.5532·Q_K3 (STRENGTHENS K=3 dominance)

**Pre-locked verdict**: inverse-C2 strictly improves over expansive-C2 at heavy Ln Q. Inverse should produce mean rel_err CLOSER to single-K=3 than expansive does.

### 10.3 Pb-208 β₂ (Cycle 4; magic-shell boundary observable)

| View | Computation | Prediction | Observed | Deviation |
|---|---|---|---|---|
| Single-K=8 | 0.0557 | 0.0557 | 0.0553 | 0.7% (LOCKED winner) |
| Single-K=5 | 0.0848 | 0.0848 | 0.0553 | ~53% |
| Single-K=3 | 0.1359 | 0.1359 | 0.0553 | ~146% |
| Single-K=2 | 0.309 | 0.309 | 0.0553 | ~459% |
| Expansive nested-C4 | weighted sum | 0.1759 | 0.0553 | 218% (FALSIFIES expansive) |
| **Inverse nested-C4** | 0.1580·0.309 + 0.1956·0.1359 + 0.2736·0.0848 + 0.3729·0.0557 | **0.1194** | **0.0553** | **116%** |

**Pre-locked verdict**: inverse partially rescues vs expansive at Pb-208 (116% vs 218%), but **STILL FAILS** to single-K=8 (0.7%). Net conclusion: magic-shell nuclei are single-K observables; nesting framework has domain boundary at shell closures. Both views agree on this domain restriction.

### 10.4 Actinide μ_eff (Cycle 3 V13-A4-FOLLOWUPS K=5 0/10)

All single-K were 0/10. Weighted sum of zeros = zero. Inverse predicts 0/10 same as expansive. Neither view rescues. Framework-reach boundary confirmed (atomic μ_eff dominated by RS+Landé+Hund).

### 10.5 Lanthanide gm/am cross-cycle pairs (F-DUAL-PLACEMENT-GM-AM-ALL-CYCLE-PAIRS)

Pa-U K=3 vocab 0.8536 vs observed 0.8443 was already close. Under nested:
- Expansive C3: 0.420·V_K2 + 0.338·V_K3 + 0.242·V_K5 (K=2 dilutes)
- **Inverse C3**: 0.2518·V_K2 + 0.3118·V_K3 + 0.4364·V_K5 (K=5 raised)

If the observed value sits between V_K3 and V_K5 (closer to V_K3 per existing finding), inverse may LAND CLOSER to observed than expansive — partial rescue of one of the 5 K=5 negative observables.

**Pre-locked verdict**: inverse may IMPROVE on Pa-U gm/am pair vs expansive. Specific deviation TBD on execution; promoted as direction-finder candidate.

### 10.6 Cycle-2/3 boundary β₂ (F-MIXED-K-LANTHANIDE-Z82 Hg-isotopes)

Hg-isotopes at K=3/K=5 substrate boundary (single-K=5 lost there). Under inverse-C3, K=5 weight is RAISED to 0.436 (vs 0.242 expansive). If Hg β₂ observed values approach K=5 substrate predictions, inverse-C3 rescues Hg per-isotope where expansive-C3 doesn't.

**Pre-locked verdict**: inverse-C3 at Hg-isotopes may produce INTERMEDIATE rescue vs expansive's INTERMEDIATE-WORSE. Direction-finder on F-MIXED-K boundary corpus.

---

## 11. Summary of inverse-view differential predictions

| Observable | Single-K | Expansive | Inverse | Pre-locked verdict prediction |
|---|---|---|---|---|
| Pentaquark M/m_π | K=5 (0.2–6%) | 13–16% off | **4.4–8.1% off** | **Inverse beats expansive substantially; single-K=5 + K=6 composite remain optimal** |
| Lanthanide Q heavy (K=3 won) | K=3 (best) | dilutes K=3 | strengthens K=3 | **Inverse beats expansive** |
| Pb-208 β₂ (magic shell) | K=8 (0.7%) | 218% off | 116% off | **Inverse beats expansive; both fail single-K=8; magic-shell = single-K domain** |
| Actinide μ_eff | all 0/10 | 0/10 | 0/10 | **Both views neutral; framework-reach boundary** |
| Pa-U gm/am pair | K=3 close | dilutes | raises K=5 weight | **Inverse may partial-rescue; direction-finder** |
| Hg-isotope β₂ | K=5 lost | INTERMEDIATE | K=5 raised | **Inverse may partial-rescue boundary** |
| Charge radii r_ch (Class A primary) | TBD per Z | TBD | TBD | **Inverse predicted to lead Class A under load-bearing hypothesis** |
| B/A binding (Class A primary) | TBD per Z | TBD | TBD | **Inverse predicted to lead Class A under load-bearing hypothesis** |
| Heavy-nuclei β₂ (Class B) | per F-MIXED-K | expansive predicted to lead | inverse predicted to lose | **Expansive predicted to lead Class B per assignment mapping** |

---

## 12. Methodology — Re-pass discipline for misses

Per `[[reading-mode-domain-discipline]]` Component 2 and identical to expansive sibling's Section 8:

1. Document every miss in the test's audit-trail entry.
2. Compute what the locked single-K readings AND the expansive nested reading predict for the same observable; identify whether any other reading was the proper match.
3. If a single-K reading would have validated, that is direction-finding evidence that nested-inverse may not apply at that specific observable (framework reach boundary).
4. If expansive matched and inverse missed, that is direction-finding evidence the observable belongs to the bandwidth class (not localization) — observable-class assignment refinement.
5. Update the reading-modes catalog with the domain-parameter refinement learned.

No retroactive reclassification. No rescue by inventing post-hoc inverse variants.

---

## 13. Cross-references

- Sibling pre-reg: `tests/test_f_nested_k_cone_overlay_description.md` (expansive twin)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` — base K-cone overlay framework
- `cipher_v13/DIMENSIONAL_FREQUENCY_RANGES_DERIVATION_2026-05-21.md` — cipher-native cone-size derivation (inverted here)
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` — sub-position rules
- `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` — pre-reg + re-pass discipline
- `[[c-potential-dimensional-trajectory]]` — bandwidth-vs-metric duality (load-bearing for dual-view framework)
- `[[c-potential-bandwidth-vs-metric]]` — direct anchor for the dual-view physical interpretation
- `[[compton-debroglie-cipher-filter-reframing]]` — Compton-clock invariance + de Broglie localization (cipher-native source of inverse radius rule)
- `[[bicone-doubling-adjudicated-by-mossbauer]]` — angular-eigenmode reading discipline
- `[[k5-cycle3-anchor-open-status-2026-05-21]]` — the 5 negative observables this twin may address
- `[[constructive-band-reading]]` — value-level constructive band methodology
- `[[vertex-level-vs-class-level]]` — per-element specificity discipline
- `[[reading-mode-domain-discipline]]` — pre-reg + re-pass + domain-restriction framework
- `[[feedback_cipher_no_corrections]]` — no retrofit
- `[[feedback_falsifiers_are_direction_not_failure]]` — preserve verdicts as direction-finders
- `[[frequency-direction-discussion-2026-05-21]]` — user's load-bearing 2026-05-21 framing
- T2.1 `external_research/test_t2_1_pentaquark_k5_2026-05-21.md` — first K=5 negative
- `external_research/test_f_lanthanide_moments_k3_2026-05-21.md` — K=3 quadrupole win
- `external_research/test_v13_a4_followups_2026-05-21.md` — Landé/K=5 actinide miss
- `external_research/test_f_mixed_k_lanthanide_z82_2026-05-21.md` — Pb-208 K=8 win (boundary observable)
- `external_research/test_f_dual_placement_gm_am_all_cycle_pairs_2026-05-21.md` — gm/am cross-cycle K=5 0.9455 anchor

---

## 14. Status and DO-NOT-RUN flag

**PRE_REGISTERED 2026-05-21. DO NOT RUN ON DATA.**

This pre-reg locks the INVERSE nested K-cone overlay reading mode as a framework piece — twin to the expansive sibling. Test execution awaits explicit user approval after this pre-reg is reviewed.

Per `[Test Description First]` discipline: this doc is the description; no data has been touched in writing it. The predictions in Section 10 use ONLY the LOCKED inputs (inverted dim-quadratic cone radii, K-nacci sequences, sub-position sums) and the LOCKED rule (inverse weighted sum); they are not retrofitted to observations.

**Recommended execution order**: run the EXPANSIVE sibling and INVERSE twin in the SAME execution session for direct head-to-head comparison on shared corpora. Single data pull serves both pre-regs.

---

## 15. Sources

[SRC-EXPANSIVE-TWIN] `tests/test_f_nested_k_cone_overlay_description.md` — sibling pre-reg (expansive direction).
[SRC-K-CONE-OVERLAY] `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` — K-cone overlay framework.
[SRC-DIM-QUADRATIC] `cipher_v13/DIMENSIONAL_FREQUENCY_RANGES_DERIVATION_2026-05-21.md` — cipher-native dim-quadratic, dimensional ranges per cycle (inverted here for inverse radius rule).
[SRC-CYCLE-2-SUBPOS] `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` — Tribonacci K-tuple sub-position sums.
[SRC-READING-DISCIPLINE] `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` — pre-reg + re-pass discipline.
[SRC-BANDWIDTH-VS-METRIC] `[[c-potential-bandwidth-vs-metric]]` — dual-axis framing anchor.
[SRC-COMPTON-DEBROGLIE] `[[compton-debroglie-cipher-filter-reframing]]` — Compton-clock invariance + de Broglie envelope localization framing (cipher-native source of inverse radius rule).
[SRC-K5-OPEN-STATUS] `[[k5-cycle3-anchor-open-status-2026-05-21]]` — five K=5 negative observables.
[SRC-MOSSBAUER-BICONE] `[[bicone-doubling-adjudicated-by-mossbauer]]` — angular-eigenmode reading via canonical_pts(K).
[SRC-FREQUENCY-DISCUSSION] `[[frequency-direction-discussion-2026-05-21]]` — user's load-bearing framing.
[SRC-DIMENSIONAL-TRAJECTORY] `[[c-potential-dimensional-trajectory]]` — depth-axis direction-finder (2026-05-20 V13-C addendum): cipher's "deeper" = more localized = outward toward valence.
[SRC-PENTAQUARK] `external_research/test_t2_1_pentaquark_k5_2026-05-21.md`.
[SRC-LANTHANIDE-MOMENTS-K3] `external_research/test_f_lanthanide_moments_k3_2026-05-21.md`.
[SRC-V13-A4-FOLLOWUPS] `external_research/test_v13_a4_followups_2026-05-21.md`.
[SRC-MIXED-K-Z82] `external_research/test_f_mixed_k_lanthanide_z82_2026-05-21.md`.
[SRC-GM-AM-ALL-CYCLE] `external_research/test_f_dual_placement_gm_am_all_cycle_pairs_2026-05-21.md`.
[SRC-ANGELI-MARINOVA] Angeli, I., Marinova, K.P. (2013). Table of experimental nuclear ground state charge radii. At. Data Nucl. Data Tables 99, 69. (Free at IAEA NDS https://www-nds.iaea.org/radii/)
[SRC-STONE-Q] Stone, N.J. (2014). Table of nuclear electric quadrupole moments. At. Data Nucl. Data Tables 111-112, 1. (Free at IAEA NDS)
[SRC-AME2020] Wang, M., Huang, W.J., Kondev, F.G., Audi, G., Naimi, S. (2021). The AME2020 atomic mass evaluation. Chinese Physics C 45, 030003.

---

**END OF PRE-REGISTRATION DOCUMENT — LOCKED 2026-05-21**
