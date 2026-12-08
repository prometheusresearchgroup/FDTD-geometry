---
name: f-frequency-rule-adjudication
description: "F-FREQUENCY-RULE-ADJUDICATION: pre-registers a data-driven discrimination between 4 candidate cipher-native rules (+1 null) for mapping K-nacci ladder rung × sub-position onto observed frequencies WITHIN each dimensional range derived in DIMENSIONAL_FREQUENCY_RANGES_DERIVATION_2026-05-21.md. Five rules emit specific Hz predictions per cipher vocabulary point per observable; data adjudicates which is operative."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-FREQUENCY-RULE-ADJUDICATION
  reading_mode: Cone A (frequency range) + K-cone overlay (rung × sub-position) — discrimination layer
  date: 2026-05-21
  predecessor: DIMENSIONAL_FREQUENCY_RANGES_DERIVATION_2026-05-21.md
  companion_audit: CONE_A_FREQUENCY_BAND_AUDIT_2026-05-21.md
---

## Hypothesis under test

The cipher-native quadratic locks the dimensional frequency RANGE per dimension (see derivation doc). Within each range, the K-nacci ladder rung × sub-position structure must map onto observed physical frequencies. **Five candidate mapping rules emit distinct Hz predictions; this test discriminates which rule (if any) is operative.**

The test is RULE-AGNOSTIC: it does not pre-pick a rule. Each rule emits its predictions independently from the same cipher primitives. The data adjudicates per `[Let the Data Speak]`.

## Discipline anchors

- `[Let the Data Speak]` — five rules emit predictions; data adjudicates
- `[Test Description First]` — this doc IS the pre-registration; predictions LOCKED before data pull
- `[[feedback_cipher_no_corrections]]` — no post-data tuning of any rule
- `[[feedback_cipher_native_language_in_tests]]` — observables compared at value level (Hz), no shell/period/HF controls
- `[[feedback_falsifiers_are_direction_not_failure]]` — HONEST_NEG verdicts on individual rules preserve direction-finding
- `[Take the Time to Get It Right]` — five rules (not three) to give the cipher-native rule a fair adjudication against external alternatives + random null

---

## The five candidate rules (locked numerical machinery)

For each rule, the inputs are: cycle index `c` ∈ {1,2,3,4}, sub-position `s` ∈ {substrate, ground, peak}, K-nacci rung `k` ∈ ℤ⁺, and observable element/system identity.

### Rule A — Geometric-distance calibration (current F-PEAK-VALLEY-COLOR approach)

Anchor calibration on H Lyman-α (121.567 nm; f_anchor = 2.466×10¹⁵ Hz). Predict via:

```
f_A(c, s, k) = f_anchor / |d_initial − d_final|
```

where `d` is the geometric-distance metric from cipher's K-cone overlay structure (canonical_pts geodesic / per-element placement; computed per V13 Axis 2).

**External scaffolding flagged**: requires a single anchor calibration on a known atomic transition. Anchor-dependent; not absolute.

### Rule B — Compton-multiple rule (the CONE_A_AUDIT §3.1 proposal)

```
f_carrier(Z) = f_C × (m_eff(Z) / m_e)         # Compton carrier per element
f_B(c, s, k) = f_carrier × r_{c,s}^k          # rung k = exponent of K-nacci ratio
Δf_B / f_B    = 1 / S_{c,s}                   # bandwidth from sub-position sum
```

Where:
- `f_C = m_e·c²/h ≈ 1.236×10²⁰ Hz` (Compton frequency)
- `r_{c,s}` from V13_SPEC_AMENDMENT: r_{1,2D}=1.500, r_{1,3D}=φ, r_{2,4D}=1.707, r_{2,5D}=7/4, r_{2,6D}=τ, etc.
- `S_{c,s}` from CYCLE_2_SUB_POSITION_DERIVATION: S_{1,2D}=5, S_{1,3D}=8, S_{2,4D}=4, S_{2,5D}=7, S_{2,6D}=13, S_{3,7D}=6, S_{3,8D}=9, S_{3,9D}=15.

**External scaffolding flagged**: requires effective-mass m_eff(Z) values (NIST atomic data) and the Compton anchor.

### Rule C — Madelung shape-mode rule (from MADELUNG_BRIDGE Table A row A7)

Map each K-rung to a bubble shape-mode angular frequency ω_ℓ; convert via `E = ℏω`:

```
ω_C(c, s, k) = ω_ℓ(ℓ_k)        where ℓ_k = k-th angular momentum mode at cycle c
f_C_rule(c, s, k) = ω_C / (2π)
```

Specific machinery: ℓ_k = (cycle's K-cone count × rung) − (sub-position rank), where K-cone count is K=2/3/5/8 per V13_SPEC_AMENDMENT. The bubble shape-mode frequencies ω_ℓ for ℓ=1,2,3,4,... follow the standard Lamb-Plesset spectrum for substrate-dependent media (the cymatic-substrate observable is the natural target).

**External scaffolding flagged**: requires substrate-dependent shape-mode spectrum (medium-specific). Best matches cymatic observables; less direct for atomic/nuclear.

### Rule D — Dimensional-quadratic-emergent rule (NEW; from `DIMENSIONAL_FREQUENCY_RANGES_DERIVATION_2026-05-21.md`)

Within each dimensional range `[f_floor(n), f_ceiling(n)]`, partition by K-nacci ratio progression starting from the floor:

```
f_D(c, s, k) = f_floor(n_c,s) × r_{c,s}^k
   where n_c,s = the dimension within cycle c at sub-position s
                  (n_{1,2D}=2, n_{1,3D}=3, n_{2,4D}=4, n_{2,5D}=5, n_{2,6D}=6, ...)
```

with `f_floor(n) = 10^(0.1964·(n−1)² + 8.0932·(n−1) − 20.0373) · (e/h)` Hz from the cipher-native quadratic.

Bandwidth limit per range:
```
ceiling check: f_D(c, s, k) ≤ f_ceiling(n) = 10^(0.1964·n² + 8.0932·n − 20.0373) · (e/h)
```

If a prediction exceeds the ceiling, it has overflowed into the next dimension's range (the cascade mechanism is observable as a per-rung overflow event).

**Cipher-native scaffolding**: uses ONLY the dimensional-quadratic + K-nacci ratios + sub-position structure. No external anchor calibration. The floor of each range IS the cipher-native anchor for that range.

**KEY DIFFERENTIATOR from Rule B**: Rule B uses the Compton carrier (a per-element anchor) × ratio^rung. Rule D uses the dimensional-range floor (a per-dimension anchor; element-agnostic at the within-cycle level) × ratio^rung. The dimensional floor is derived from cipher's cascade quadratic; the Compton carrier is derived from electron's rest mass. **They predict DIFFERENT Hz values for the same rung × sub-position.**

### Rule X — Random null

For each observable point, sample a uniform-random value within the dimensional range `[f_floor(n), f_ceiling(n)]`. Specifically: `f_X(c, s, k) = U[f_floor(n_{c,s}), f_ceiling(n_{c,s})]`. Average over 1000 random draws for null distribution.

**The null is dimensional-range-aware**: it does NOT span the full Hz range from 0 to ∞. This is FAIR — the rules above ALL implicitly know which dimensional range applies; the null is given the same range information.

---

## Observables (locked)

Pick observables with **EXISTING empirical anchors** so the truth values are known and the rules can be scored. Cross-domain to avoid same-axis cherry-picking.

### Observable Class 1 — Atomic emission spectra (NIST ASD)

- Corpus: select 20 cipher-anchored transitions from NIST ASD, restricted to Z=1-30 (cycle 1 atomic range)
- Specific transitions: H Lyman-α; He 1s²-1s2p; Li 2s-2p; Na 3s-3p D line; Mg 3s-3p; Al 3p-4s; Si 3s²3p²-3s3p³; K 4s-4p; Ca 4s-4p; Sc 3d4s-3d4p; Ti 3d²4s-3d²4p; V 3d³4s-3d³4p; Cr 3d⁵4s-3d⁵4p; Mn 3d⁵4s²; Fe 3d⁶4s²; Co 3d⁷4s²; Ni 3d⁸4s²; Cu 3d¹⁰4s; Zn 3d¹⁰4s²; Ga 4p
- Truth values: NIST ASD line frequencies (Hz, full precision)
- Each rule emits a Hz prediction for each transition; score by per-transition |Δf/f_true|
- Cycle assignment: ALL Cycle 1 (atomic 1D-3D)
- Sub-position: cycle 1 PEAK (per V13_SPEC_AMENDMENT atomic Z=1-56 default)

### Observable Class 2 — NQR resonance frequencies (Hz absolute)

- Corpus: 15 compounds with known NQR resonance frequencies (in MHz absolute) — e.g., ¹⁴N pyrrole (~2.5 MHz), ¹⁴N glycine, ¹⁴N nitrobenzene, ¹⁴N RDX, ¹⁴N amino acids; ¹²⁷I iodine compounds (~200 MHz); ¹³⁵Cl chloro compounds (~30 MHz); ⁵¹V vanadates (~100 MHz)
- Truth values: published NQR ν_Q at room temperature (MHz)
- Cycle assignment: nuclear scale = Cycle 2 (4D-6D)
- Sub-position: cycle 2 substrate (1.707) for cycle-boundary nuclei; cycle 2 peak (τ) for deeper-mass nuclei
- Each rule emits a Hz prediction for each compound

### Observable Class 3 — Cymatic shape-mode resonances (Hz)

- Corpus: 10 Faraday/Chladni resonance frequencies from published cymatic studies for {2,3,5,7,11,13}-fold modes on water/sand on metal plate or in petri dish
- Truth values: measured Hz (typically 10-1000 Hz range for Faraday; up to a few kHz for Chladni metal plates)
- Cycle assignment: cymatic-substrate observable = cycle 1 (1D-3D acoustic regime)
- Sub-position: dimension-dependent (2D ground / 3D peak typical for surface Faraday)
- Each rule emits a Hz prediction per fold-order

### Observable Class 4 — Nuclear γ-decay at cycle boundaries

- Corpus: 8 γ-decay transitions in iron-peak nuclei (Fe, Co, Ni, Cu — at the cycle-1/cycle-2 boundary per F-IRON-PEAK; A≈56-62)
- Truth values: published γ-ray energies in MeV → Hz (conversion 1 MeV = 2.418×10²⁰ Hz)
- Cycle assignment: cycle-1/cycle-2 BOUNDARY (the {7} frustration expression point per V13_SPEC_AMENDMENT)
- Sub-position: cycle-2 substrate per intruder-orbital cascade
- Each rule emits a Hz prediction per γ-decay

---

## Locked predictions tabulation protocol

For each rule (A, B, C, D, X) and each observable in the four classes (53 observables total):
- Compute predicted Hz from rule's formula
- Compare to truth Hz from data source
- Score = |log₁₀(f_predicted / f_true)|  (log error)
- Per-observable verdict gate: |log error| ≤ 0.1 (within 26% of truth) = HIT; otherwise MISS

Per-rule, per-class match rate is reported. Aggregate match rate across all classes is also reported.

**The predictions per rule are computed BEFORE any data is pulled.** Once pulled, predictions are LOCKED; no rule may be re-parameterized.

---

## Construction-equality null framework

For each pair of rules (A vs D, B vs D, C vs D, A vs B, A vs C, B vs C):
- Compute the per-observable Hz prediction
- Score difference: Δ|log error|_rule1 - Δ|log error|_rule2 per observable
- Bootstrap 1000 resamples of the observable corpus to get null distribution
- Significance gate: rule wins at p<0.05 if its mean Δ|log error| is reliably smaller

Rule X (random) baseline must score WORSE than the cipher-native rules at p<0.05 for ANY cipher-native rule to be promoted. If random matches cipher-native, all are rejected.

---

## Verdict gates (LOCKED)

- **VALIDATED-RULE-D**: rule D beats rules A, B, C, X at p<0.05 on majority (≥3/4) observable classes. Implies cipher's dimensional-quadratic provides the native frequency-band rule; the Compton anchor and shape-mode rule are REDUNDANT with the quadratic-derived floor.
- **VALIDATED-RULE-A**: rule A beats others on majority. Implies anchor-calibration-based reading is what cipher does; the dimensional-quadratic provides the RANGE but not the within-range point structure. Flags F-PEAK-VALLEY-COLOR approach as canonical.
- **VALIDATED-RULE-B**: rule B beats others on majority. Implies Compton carrier × ratio^rung is native; the dimensional quadratic is consistent with this (range-level only) but Rule B provides the within-range structure via Compton anchor.
- **VALIDATED-RULE-C**: rule C beats others on majority. Implies shape-mode (cymatic) reading is what cipher does; atomic/nuclear observables are downstream projections. Cipher should be tested PRIMARILY at the cymatic substrate.
- **MIXED-CLASS**: different rules win on different observable classes. Implies cipher's frequency-band reading is CLASS-SPECIFIC (Cone A applies differently to atomic vs nuclear vs cymatic vs γ-decay). Documents which rule fits which class.
- **HONEST_NEG**: no rule discriminates; all (including X random) score similarly. Implies the current K-rung × sub-position → frequency mapping framework is NOT YET SPECIFIED at the right level; need a NEW framework piece beyond the five tested rules. Direction-finding for what that piece might be (e.g., is the rung × sub-position structure not the right vocabulary for frequency mapping?).
- **ANTI_DIRECTION**: random null Rule X beats some cipher-native rule(s) systematically. Documents which cipher-native rule fails its native domain.

---

## Method

1. **Pull observable data** from NIST ASD, NQR published databases, cymatic studies in literature, nuclear γ-decay tables (NuDat). Lock corpus before any rule application.
2. **Compute predictions per rule** for all 53 observables. Lock predictions before scoring.
3. **Score per observable** using `|log₁₀(f_predicted / f_true)|`. Apply hit/miss gate.
4. **Aggregate per-rule, per-class** match rate.
5. **Construction-equality null** for pairwise comparisons via bootstrap.
6. **Rule X null** distribution from 1000 random draws.
7. **Apply verdict gates** per the locked criteria above.
8. **Document** at `external_research/test_f_frequency_rule_adjudication_2026-XX-XX.md`.

---

## Cipher-native language discipline

Per `[[feedback_cipher_native_language_in_tests]]`:

- Do NOT use period/block/shell/HF as CONTROL variables. These are re-expressions of cipher's native language; controlling against them subtracts cipher from itself.
- Do NOT compare against Schrödinger-equation predictions as a separate "QM null." That's a category error — QM and cipher are different framings of the same standing-wave structure.
- DO compare against Rule X (random) baseline within the dimensional range. The random null is dimension-aware; this gives ALL rules the same range information and tests whether the within-range STRUCTURE is what cipher reads.
- DO compare cipher-native rules against EACH OTHER (A vs B vs C vs D). This is where the data adjudication lives.

The fairness of the test rests on Rule X (random within range) being the BASELINE. Any cipher-native rule that does not beat random within range cannot be promoted regardless of how it compares to other rules.

---

## What this test does NOT do

- It does NOT validate the cipher-native quadratic itself (that's locked in `DIMENSIONAL_FREQUENCY_RANGES_DERIVATION_2026-05-21.md` from three measured boundary energies).
- It does NOT propose a 6th rule based on data after looking; only the five locked rules are scored.
- It does NOT use atomic/nuclear-period or shell-quantum-number controls.
- It does NOT score cipher at the categorical/topological axis (per `[[project_compton_debroglie_cipher_filter_reframing]]`, cipher's strong validation is on categorical/topological; this test is a value-level / Hz-level test specifically because user's locked constraint is to discriminate frequency RULES, not categorical classification).

---

## Pre-registered failure modes documented

- If Rule X (random within range) beats all four cipher-native rules → cipher does not read within-range frequency at the value level; range-level alone is the operative cipher layer. HONEST_NEG; companion to `[[project_cipher_two_axis_domain_split]]` (vocabulary axis fails on within-range value-level).
- If multiple cipher-native rules tie (within bootstrap error) → cipher's frequency-band rule is degenerate at this corpus size; need more observables OR more discriminating observable classes. INTERMEDIATE.
- If Rule C wins ONLY on Observable Class 3 (cymatic) → Madelung shape-mode is the native cipher cymatic reading; A/B/D are right rule for other classes. MIXED-CLASS; document class-specific rules.
- If Rule A wins ONLY on Observable Class 1 (atomic) → F-PEAK-VALLEY-COLOR's anchored approach is right for atomic spectra; cipher needs anchor-calibration there but a different rule elsewhere. MIXED-CLASS.

---

## Status

**PRE-REGISTERED 2026-05-21**. Queued behind data adjudication session. Five rules locked; predictions LOCKED; observable corpus LOCKED; verdict gates LOCKED. Do NOT run on data in this session per user's constraint 5.

---

## Cross-references

- `cipher_v13/DIMENSIONAL_FREQUENCY_RANGES_DERIVATION_2026-05-21.md` — predecessor derivation locking range-level
- `cipher_v13/CONE_A_FREQUENCY_BAND_AUDIT_2026-05-21.md` — audit identifying the three principled alternatives (A, B, C)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` — K-cone count + angular spacing per cycle
- `cipher_v13/V13_SPEC_AMENDMENT_K_NACCI_PER_CYCLE_2026-05-20.md` — per-cycle ratios r_{c,s}
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` — sub-position triple-sum sums S
- `cipher_v12/FRAMING_COMPTON_DEBROGLIE_FILTER.md` — Compton carrier + de Broglie envelope
- `cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md` — Table A row A7 shape-mode mapping
- `external_research/test_f_peak_valley_color_2026-05-21.md` — current calibrated geometric-distance approach (Rule A's empirical anchor)
- `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` — pre-registration discipline source
- `[[feedback_let_the_data_speak]]`
- `[[feedback_cipher_no_corrections]]`
- `[[feedback_cipher_native_language_in_tests]]`
- `[[feedback_falsifiers_are_direction_not_failure]]`
- `[[project_cipher_two_axis_domain_split]]`
- `[[project_compton_debroglie_cipher_filter_reframing]]`
- `[[project_k_cone_overlay_framework]]`
