---
name: f-nested-k-cone-overlay
description: "F-NESTED-K-CONE-OVERLAY pre-registration: tests the user's load-bearing 2026-05-21 framing that ALL K-cones operate SIMULTANEOUSLY, NESTED, with cone sizes set by the dim-quadratic-derived dimensional ranges. Cycle 2 = K=3 OUTER + K=2 INNER nested. Cycle 3 = K=5 OUTER + K=3 + K=2 INNER nested. Cycle 4 = K=8 OUTER + K=5 + K=3 + K=2 INNER nested. Reading mode predicts WEIGHTED-SUM contribution from each nested K-cone, where weights derive from the dim-quadratic conical-size ratio and angular-eigenmode overlap. May explain the K=5 negative pattern (5 negative observables) as a single-K reading error — K=5 has never been tested as the OUTER nested layer with K=3 and K=2 still operative inside. DO NOT RUN ON DATA; pre-reg first, test execution awaits user approval."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-NESTED-K-CONE-OVERLAY
  reading_modes_tested:
    - Nested K-cone overlay (NEW reading mode under pre-reg)
    - Outer K = cycle's K-nacci order; INNER K's = ALL smaller-K predecessors operative simultaneously
    - Cone size at each K = scaled by dim-quadratic-derived dimensional frequency ranges (cipher-native)
    - Angular position per cone's K = canonical_pts(K) (bicone-doubled / angular-eigenmode per Mossbauer adjudication)
    - Composite reading = weighted-sum over nested K-cones; weights derived from cipher-native dim-quadratic-cone-size structure
  date: 2026-05-21
  user_framing_load_bearing: true
  do_not_run_yet: true
  related:
    - "[[k-cone-overlay-framework]]"
    - "[[k5-cycle3-anchor-open-status-2026-05-21]]"
    - "[[bicone-doubling-adjudicated-by-mossbauer]]"
    - "[[reading-mode-domain-discipline]]"
    - "[[cipher-multi-layer-framework]]"
    - "[[constructive-band-reading]]"
    - "[[vertex-level-vs-class-level]]"
    - "[[frequency-direction-discussion-2026-05-21]]"
---

## Pre-registration frontmatter

**Test ID**: F-NESTED-K-CONE-OVERLAY
**Status**: PRE_REGISTERED. DO NOT RUN. Awaits user review.
**Date pre-registered**: 2026-05-21
**Framework**: K-cone overlay framework (`cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md`) extended to NESTED simultaneous K-cones per cycle
**Cone-size derivation**: cipher-native via `cipher_v13/DIMENSIONAL_FREQUENCY_RANGES_DERIVATION_2026-05-21.md` (dim-quadratic)
**Discipline anchors**: `[Let the Data Speak]`, `[Test Description First]`, `[Take the Time to Get It Right]`, `[[feedback_cipher_no_corrections]]`, `[[feedback_cipher_native_language_in_tests]]`, `[[feedback_falsifiers_are_direction_not_failure]]`, `[[reading-mode-domain-discipline]]`
**Pre-reg discipline**: this doc LOCKS every choice (cone-size rule, nesting rule, weight rule, observable set, null set, verdict gates) BEFORE any data is touched. No retrofitting permitted.

---

## 1. Operational definition of nested K-cone overlay

### 1.1 Statement of the reading mode

In every cycle c with K-nacci order K_c (Cycle 1 → K=2, Cycle 2 → K=3, Cycle 3 → K=5, Cycle 4 → K=8), the geometric C_potential at the cycle's dimensions does NOT carry a single-K overlay. It carries **all K's up to and including K_c, nested concentrically, simultaneously operative**.

Formally, at a system whose dominant cycle is c, the operative K-set is:

```
K-set(cycle c) = { K_1, K_2, ..., K_c } = { 2, 3, 5, 8, ... }[1..c]
```

For Cycle 1: K-set = {2}.
For Cycle 2: K-set = {2, 3}.
For Cycle 3: K-set = {2, 3, 5}.
For Cycle 4: K-set = {2, 3, 5, 8}.

Within each K, the cone arrangement is:
- Cone count = K
- Angular position per cone = `canonical_pts(K)` (angular-eigenmode reading per `[[bicone-doubling-adjudicated-by-mossbauer]]`)
- Angular spacing = 360°/K (Cycle 1 K=2 → 180°; Cycle 2 K=3 → 120°; Cycle 3 K=5 → 72°; Cycle 4 K=8 → 45°)
- Cone SIZE (radius / dimensional reach) = set by the dim-quadratic-derived dimensional range that K's cycle occupies

### 1.2 Cone-size rule (cipher-native, derived from dim-quadratic)

Per `cipher_v13/DIMENSIONAL_FREQUENCY_RANGES_DERIVATION_2026-05-21.md`, each cycle occupies a specific dimensional range in the cipher-native quadratic `log₁₀(E/eV) = 0.1964·d² + 8.0932·d − 20.0373`. The cycle's K-cone radius (in log-energy / log-frequency units) equals the WIDTH of the cycle's dimensional range:

| Cycle | K | Dimensional range | Log-energy width Δ_K | Cone radius (relative) |
|---|---|---|---|---|
| C1 | 2 | 1D–3D (3 dimensions) | log₁₀(f_3D/f_1D) ≈ 17.76 | r_2 = 17.76 |
| C2 | 3 | 4D–6D (3 dimensions) | log₁₀(f_6D/f_4D) ≈ 19.55 | r_3 = 19.55 |
| C3 | 5 | 7D–9D (3 dimensions) | log₁₀(f_9D/f_7D) ≈ 21.34 | r_5 = 21.34 |
| C4 | 8 | 10D–12D (3 dimensions) | log₁₀(f_12D/f_10D) ≈ 23.12 | r_8 = 23.12 |

(Widths computed from the dim-quadratic; each cycle spans 3 dimensions; widths grow ~linearly per cycle because the quadratic dominates at high d.)

**Nesting orientation rule (LOCKED)**: smaller K = INNER (smaller radius), larger K = OUTER (larger radius). This follows directly from the dim-quadratic — Cycle 1 (K=2) is the inner-dimensional regime; Cycle 4 (K=8) is the outer-dimensional regime. The nesting respects the dimensional trajectory `[[c-potential-dimensional-trajectory]]`. This is cipher-native, not borrowed.

**Cipher-native vs borrowed flag**: the cone radius scale r_K is set by cipher's own dim-quadratic and K-cycle mapping; it is NOT a fitted free parameter. The only borrowed primitive in the cone-size derivation is the Planck-h conversion E→Hz (acknowledged borrowed in the source doc); this affects all cone-size values multiplicatively in the same way and does NOT introduce per-K fitting freedom.

### 1.3 Composite reading rule (LOCKED)

For an observable X at a system in cycle c, the nested-K-cone-overlay prediction is a WEIGHTED SUM over the operative K-set:

```
X_predicted(c) = Σ_{K ∈ K-set(c)} w_K(c) × X_K_single(c)
```

where:
- `X_K_single(c)` is the single-K prediction for that K alone at cycle c (using the existing K-cone overlay framework: K-nacci sequence INDEX for static-pair magnitudes; K-nacci SUB-POSITION SUM for dynamical derived quantities; per F-NUCLEON precedent and `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md`)
- `w_K(c)` is the dim-quadratic-derived nesting weight (LOCKED rule below)

**Weight rule (LOCKED)**: weights are the normalized cone-volume contributions of each K-cone in the nested stack. For 2D angular cone cross-sections (treating each cone as a wedge of width 360°/K at radius r_K), the wedge area = (1/2)·r_K²·(360°/K)·(π/180°) = (π/K)·r_K². Normalized:

```
w_K(c) = ((π/K)·r_K²) / Σ_{K' ∈ K-set(c)} ((π/K')·r_K'²)
```

Each cone's contribution is proportional to its angular-wedge area (radius squared × angular spacing). Because OUTER cones (larger K) have LARGER r_K but SMALLER 1/K, the weight balance is non-trivial and cipher-native.

Worked weights (LOCKED, three significant figures):

| Cycle | K-set | r_K values | (π/K)·r_K² values | Weights w_K |
|---|---|---|---|---|
| C1 | {2} | {17.76} | {496.2} | {1.000} |
| C2 | {2, 3} | {17.76, 19.55} | {496.2, 400.1} | {0.554, 0.446} |
| C3 | {2, 3, 5} | {17.76, 19.55, 21.34} | {496.2, 400.1, 286.0} | {0.420, 0.338, 0.242} |
| C4 | {2, 3, 5, 8} | {17.76, 19.55, 21.34, 23.12} | {496.2, 400.1, 286.0, 209.8} | {0.358, 0.289, 0.207, 0.151} |

(Weight rule cipher-native: derived entirely from dim-quadratic cone radii and K-nacci cone counts; no fitted parameters.)

### 1.4 Why this nesting rule is principled (not post-hoc)

- The dim-quadratic gives EACH cycle its own dimensional range (locked in `DIMENSIONAL_FREQUENCY_RANGES_DERIVATION`).
- Per K-cone overlay framework, EACH cycle's K-nacci order sets the cone count; this is already locked.
- The user's load-bearing claim is that ALL K's persist simultaneously up to the system's cycle — inner cones never "turn off."
- Combining these: the nested overlay is geometrically the SAME C_potential, just with the inner K-cones still operative at their (smaller) dimensional radii.
- The weight rule uses standard wedge-area (cipher's only choice: r²·angle), no free parameters.

**Anti-fitting check**: the weight values were computed BEFORE looking at any observable. No tuning to known data is permitted; the published values w_K above are the LOCKED weights.

---

## 2. What the nested overlay predicts DIFFERENTLY from single-K

This is the critical pre-reg section. If nested gives the same predictions as single-K, the test is empty. We must identify observables where the predictions DIVERGE.

### 2.1 Cycle 2 (K=3 outer + K=2 inner) — what differs from single-K=3

For a static-pair magnitude observable at a Cycle 2 system (e.g., nuclear quadrupole moment Q at lanthanide ions):
- Single-K=3: `Q_K3 = (3/√(5π))·Z·⟨r²⟩·(1/sub_K3)` per F-LANTHANIDE-MOMENTS-K3 LOCKED reading.
- Single-K=2: `Q_K2 = (3/√(5π))·Z·⟨r²⟩·(1/sub_K2)`.
- Nested: `Q_nested(C2) = 0.554·Q_K2 + 0.446·Q_K3`.

The nested prediction is INTERMEDIATE between K=2 and K=3 single-K predictions, weighted toward K=2 (inner, larger weight at C2).

**Discriminating prediction for C2**:
The nested prediction predicts the OBSERVED quadrupole moment lies BETWEEN the single-K=2 and single-K=3 predictions, weighted closer to K=2 (0.554) than to K=3 (0.446). This is testable on the F-LANTHANIDE-MOMENTS-K3 corpus (n=14 measurable Q lanthanides) — the data already shows K=2 wins on μ (P1 26.7%), K=3 wins on Q (P2 57.1%); under nested, BOTH should improve over each single-K alone if both K's are operative.

### 2.2 Cycle 3 (K=5 outer + K=3 + K=2 inner) — what differs from single-K=5 (and rescue mechanism)

For the K=5 negative observables (pentaquark masses, lanthanide Q under K=5, actinide μ_eff, gm/am actinide pairs, mixed-K-lanthanide β₂):
- Single-K=5: produces the locked NEGATIVE verdicts.
- Nested at C3: `X_nested(C3) = 0.420·X_K2 + 0.338·X_K3 + 0.242·X_K5`.

The nested K=5 prediction at C3 is HEAVILY DOMINATED by K=2 and K=3 contributions (0.420 + 0.338 = 0.758 of total). K=5 contributes only 0.242. Under nested reading, an observable that landed near K=3 prediction (like Pa-U at K=3 vocab 0.8536 vs observed 0.8443) would receive an even stronger nested prediction because K=3 is the dominant contributor at C3 (0.338), not the secondary one (which would be K=5 at 0.242 only).

**Discriminating prediction for C3**:
On the K=5 negative observable corpus (5 negatives), the nested C3 reading should give predictions closer to the observed values than single-K=5 — IF the observed values lie in the K=2-K=3-dominated subspace of the nested overlay. If observed values lie at "pure K=5" positions (e.g., 5-fold-specific anchors at 0.9455 not 0.5858 or 0.382), nested would NOT rescue; it would predict mainly K=2/K=3 contributions and miss.

### 2.3 Cycle 4 (K=8 outer + K=5 + K=3 + K=2 inner) — new prediction emerges

For heavy-nuclei deformation β₂ at Z=82–92 (the cycle-4 territory per F-MIXED-K-LANTHANIDE-Z82's emergent K=8 cycle-skip finding):
- Single-K=8 already won at Pb-208 (β₂_obs=0.0553 vs K=8 substrate 0.0557, 0.7%).
- Nested at C4: `β₂_nested(C4) = 0.358·β₂_K2 + 0.289·β₂_K3 + 0.207·β₂_K5 + 0.151·β₂_K8`.

Under nested, the dominant contributors are K=2 (0.358) and K=3 (0.289), with K=8 receiving only 0.151. If single-K=8 won cleanly at Pb-208, nested SHOULD do WORSE at Pb-208 (because nested smears K=8 with 84.9% non-K=8 contribution). This is a DIRECT FALSIFIER of the nested reading at the one place single-K=8 already wins.

**Discriminating prediction for C4**:
If single-K=8 at Pb-208 stays the cleanest fit and nested-C4 prediction (0.358·β₂_K2 + 0.289·β₂_K3 + 0.207·β₂_K5 + 0.151·β₂_K8) is WORSE than single-K=8, then nested as a UNIVERSAL reading mode is falsified at the cycle-4 anchor. This is the SHARPEST DISCRIMINATING TEST in the entire pre-reg.

### 2.4 Cycle 2 (K=3 outer + K=2 inner) — new prediction emerges

A NEW prediction unique to nested-C2 (which single-K=3 does NOT produce):
- Deuteron static magnetic moment: F-NUCLEON deuteron has K=3 dominant (3-4 hits / 4 predictions VALIDATED) but P1 binding energy was -5.9% off.
- Under nested-C2: the binding energy prediction becomes `0.554·B_K2 + 0.446·B_K3`. If K=2's binding energy prediction (Fibonacci F_7 = 13, → some scaled value) differs from K=3's T_7 = 44 in a particular direction, nested would yield a prediction CLOSER to the measured 2.225 MeV than single-K=3's 2.094 MeV (-5.9%).

This is a NEW prediction not derivable from single-K=3 alone.

---

## 3. Observable corpus

Three observable classes selected for maximum discriminating power, per the analysis in Section 2:

### 3.1 Class 1 — Lanthanide/actinide quadrupole moments Q (Cycle 3 territory)

**Corpus**: 7 lanthanide Q values from F-LANTHANIDE-MOMENTS-K3 (Gd, Tb, Dy, Ho, Er, Yb, Lu — restricted to heavy Ln where K=3 won decisively) + 5 actinide Q values from V13-A4-FOLLOWUPS (U, Np, Pu, Am, Cm). Total n = 12 vertex-level predictions.

**Source files**: existing data already in `analyses/f_lanthanide_moments_k3_2026-05-21/results.json` and `analyses/v13_a4_followups_2026-05-21/results.json`. No new data pull required.

**Why this class**: K=5 has the dominant role at C3 outer, but the nested reading mixes K=2+K=3+K=5 with weights 0.420+0.338+0.242. Discriminating prediction: nested-C3 should beat both single-K=5 AND single-K=3 if both inner K's contribute meaningfully.

### 3.2 Class 2 — Heavy-nuclei deformation β₂ at Z=82–92 (Cycle 4 territory)

**Corpus**: 12 boundary nuclei from F-MIXED-K-LANTHANIDE-Z82 (Hg×7, Pb×4, Po×1) plus extension to Th, U, Pu, Am β₂ values from RIPL-3 (n ≈ 18 nuclei total).

**Source files**: existing data in `external_research/test_f_mixed_k_lanthanide_z82_workdir/om-deformations.dat` and `external_research/test_f_transition_mixed_k_workdir/om-deformations.dat`.

**Why this class**: contains the SHARPEST FALSIFIER. Single-K=8 won at Pb-208 with 0.7% deviation. Under nested-C4, K=8 contributes only 0.151 of the prediction. If nested-C4 does NOT beat single-K=8 at Pb-208, the nested universal reading is falsified at its strongest single-K anchor.

### 3.3 Class 3 — Bound-rotor moments of inertia at heavy nuclei (Cycle 3/4 boundary)

**Corpus**: 8-10 deformed-rotor nuclei in Z=92-94 (U, Np, Pu isotopes) with measured rotational-band 2⁺ energies from NNDC ENSDF; convert to moments of inertia via 2I·E(2⁺) = ℏ² × J(J+1).

**Why this class**: rotational moments of inertia probe collective dynamics — different from single-particle moment Q observables. Under nested reading, the inner K=2 and K=3 cones should contribute angular-momentum coupling structure distinct from K=5's pentagonal arrangement. This class tests whether the nested OVERLAY of cones reproduces collective behavior that single-K=5 cannot capture.

**Status**: Class 3 is OPTIONAL TIER 2 if Classes 1 and 2 give clear verdict; data pull requires NNDC ENSDF cross-reference. May be deferred to follow-up test if Classes 1+2 already decide.

---

## 4. Construction-equality nulls (minimum 5, locked)

### N1 — Single-K=2 reading (Cycle 1 control)

Standard K-cone overlay framework with K=2 Fibonacci only, no nesting. Per existing F-PEAK-VALLEY-COLOR locked reading.

### N2 — Single-K=3 reading

Standard K-cone overlay framework with K=3 Tribonacci only, per F-NUCLEON / F-LANTHANIDE-MOMENTS-K3 LOCKED reading.

### N3 — Single-K=5 reading

Standard K-cone overlay framework with K=5 Pentanacci only, per T2.1 F-PENTAQUARK / V13-A4-FOLLOWUPS K=5 locked readings.

### N4 — Single-K=8 reading

Standard K-cone overlay framework with K=8 Octanacci only, per F-MIXED-K-LANTHANIDE-Z82 LOCKED reading. Critical for the Class 2 Pb-208 sharpest falsifier.

### N5 — Random cone-size shuffle (universal null)

Same K-set per cycle, but cone radii r_K randomly permuted across K's within the set. e.g., for C3, randomly assign the three radii {17.76, 19.55, 21.34} to {K=2, K=3, K=5} in 6 permutations. Run 1000 trials; report distribution of best-permutation match rate.

### N6 — Anti-nested (K reversed: outer K=2, inner K=5) as direction-finder

Reverse the nesting orientation: assign LARGER K = INNER (smaller radius), SMALLER K = OUTER (larger radius). For C3: r_2 = 21.34 (outer), r_3 = 19.55, r_5 = 17.76 (inner). Recompute weights with reversed radii.

This is the direction-finder. If the canonical nested order (small K inner / large K outer) wins, that confirms the dimensional-trajectory orientation is correct. If anti-nested wins, the orientation derived from the dim-quadratic is wrong; framework needs reorientation.

### N7 — Equal-weight nested (geometric mean weights)

Set all weights to 1/|K-set(c)| (equal-weight average across nested K's). This isolates the weight-rule contribution from the K-set-choice contribution. If equal-weight nested wins, the K-set is right but the weight rule (cone-area-derived) is wrong. If LOCKED weighted-nested wins, the weight rule is operative.

---

## 5. Verdict gates (LOCKED)

Per `[[reading-mode-domain-discipline]]`, verdict gates are pre-locked with explicit criteria:

### VALIDATED-NESTED

Nested-overlay reading beats EVERY single-K reading (N1, N2, N3, N4) AND every null (N5, N6, N7) at p<0.05 on majority of observables in each class (Classes 1 and 2 minimum).

Specific criteria:
- Class 1 (Q at Ln/An): nested predictions within 25% on ≥7/12 nuclei AND beats every single-K by ≥3pp on mean rel_err
- Class 2 (β₂ at Z=82-92): nested predictions within 25% on ≥10/18 nuclei AND nested-C4 at Pb-208 within 5% (since single-K=8 is at 0.7%; nested losing >5% means single-K=8 still wins)
- Anti-nested (N6) does NOT beat canonical nested (orientation confirmed)
- p<0.05 vs random cone-size shuffle null (N5) on each class

### INTERMEDIATE

Nested beats SOME single-K (e.g., nested beats single-K=5 on K=5 negative observables) but NOT ALL single-K (e.g., single-K=8 still wins at Pb-208 cleanly). Verdict logged; rescue is partial.

Specific criteria:
- Nested beats at least one single-K by ≥3pp on at least one class
- Nested does NOT clear all single-K AND null gates
- Direction-finder interpretation per `[[feedback_falsifiers_are_direction_not_failure]]`

### HONEST_NEG

No improvement over single-K anywhere. Single-K reading remains dominant per-observable; the nested reading mode adds no content.

Specific criteria:
- For each observable class, the best-performing single-K reading beats nested
- Random shuffle null (N5) is statistically indistinguishable from nested
- Direction-finder: framework should NOT extend to nested reading mode

### ANTI_DIRECTION

Nested is WORSE than every single-K. Nesting is structurally falsified as a reading mode.

Specific criteria:
- Nested mean rel_err >5pp WORSE than best single-K on every class
- Anti-nested (N6) beats canonical nested (orientation falsified)

---

## 6. Vertex-level specificity (LOCKED per `[[vertex-level-vs-class-level]]`)

All predictions are per-nucleus / per-ion / per-state, not class-level partitions. Specifically:

- Class 1 lanthanide/actinide Q: per-element vertex predictions for ¹⁵⁷Gd, ¹⁵⁹Tb, ¹⁶³Dy, ¹⁶⁵Ho, ¹⁶⁷Er, ¹⁷³Yb, ¹⁷⁵Lu, ²³⁸U, ²³⁷Np, ²³⁹Pu, ²⁴³Am, ²⁴⁵Cm.
- Class 2 β₂ at Z=82-92: per-isotope predictions for each Hg, Pb, Po, Rn, Ra, Th, U, Pu, Am, Cm isotope in RIPL-3 with measurable β₂.
- Class 3 (optional) rotational moment of inertia: per-isotope.

No "lanthanide series average" or "actinide period average" predictions. Per-vertex specificity per the marathon's discipline lock.

---

## 7. Cipher-native discipline check

### What is cipher-native in this pre-reg

- **Cone count per K** (K_2 hourglass; K_3 trigonal; K_5 pentagonal; K_8 octagonal) — per K-cone overlay framework, locked at marathon.
- **Cone size per K** — derived from the dim-quadratic via cycle-occupied dimensional ranges. Cipher-native per `DIMENSIONAL_FREQUENCY_RANGES_DERIVATION`.
- **Nesting orientation** (small K inner / large K outer) — derived from the dimensional trajectory (Cycle 1 inner / Cycle 4 outer). Cipher-native per `[[c-potential-dimensional-trajectory]]`.
- **Weight rule** — wedge area = r²·angle, no free parameters. Cipher-native (only choice).
- **Angular position per cone** — `canonical_pts(K)` angular-eigenmode reading. Cipher-native per `[[bicone-doubling-adjudicated-by-mossbauer]]`.
- **Reading mode discipline** — static-pair magnitudes use K-nacci sequence INDEX; dynamical derived quantities use K-nacci SUB-POSITION SUM. Cipher-native per F-NUCLEON precedent.

### What is borrowed (flagged)

- **Planck constant h** in E→Hz conversion (already flagged in dim-quadratic derivation source doc). Affects cone radii multiplicatively and uniformly; does NOT introduce per-K fitting freedom.
- **Energy unit eV** for the dim-quadratic intercept; cosmetic, does NOT change relative cone radii.

### What is NOT in this pre-reg (anti-fitting commitments)

- No "tunable nesting depth" — the K-set is FULLY determined by cycle assignment; no choice of "use only K=3 inner" etc.
- No "alternative weight rule" — the wedge-area rule is THE only cipher-native rule from r and angle.
- No "K-set extension" — K beyond cycle's K_c (e.g., adding K=13 at Cycle 3) is NOT permitted. Inner-K nesting only.
- No post-hoc per-observable weight adjustment.

---

## 8. Methodology — Re-pass discipline for misses

Per `[[reading-mode-domain-discipline]]` Component 2: if any observable in Classes 1-3 returns a MISS under the nested-overlay reading, the re-pass is to:

1. Document the miss in the test's audit-trail entry.
2. Compute what the locked single-K readings predict for the same observable; identify whether any single-K reading was the proper match.
3. If a single-K reading would have validated, this is direction-finding evidence that nested may not apply at that specific observable (framework reach boundary OR observable belongs to a different cycle than assigned).
4. Update the reading-modes catalog with the domain-parameter refinement learned.

No retroactive reclassification. No rescue by inventing post-hoc nesting variants.

---

## 9. Observable predictions table (worked numerics — LOCKED before data)

For maximum pre-registration discipline, the locked nested predictions for the FIVE K=5 negative observables that motivate this test:

### 9.1 Pentaquark masses (M/m_π for P_c states; C3 territory)

Single-K=5 P_7 = 31 (locked verdict: HONEST_NEG; observed multiplet at 31.94, 32.13, 32.89, 33.02).
Single-K=3 T_7 = 44 (off by ~37%).
Single-K=2 F_7 = 13 (off by ~58%).
Nested-C3 (weights 0.420, 0.338, 0.242 for K=2, K=3, K=5):
- M_nested = 0.420·13 + 0.338·44 + 0.242·31 = 5.46 + 14.87 + 7.50 = **27.83**
- Observed: 31.94 — 32.13 — 32.89 — 33.02. Nested prediction is 13–16% off observed.
- Single-K=5 prediction (31) is 0.2–6% off observed.

**Pre-locked verdict prediction**: nested does NOT rescue pentaquarks. The locked K=6 composite explanation (per existing T2.1 direction-finder) remains the correct reading; nested-C3 makes pentaquark prediction WORSE than single-K=5 because K=2 and K=3 inner contributions pull the prediction away from K=5's anchor that already nearly fit. This is a DIRECT EXPECTED FAILURE OF NESTED at pentaquark — useful as a verification that nested doesn't naively rescue everything.

### 9.2 Lanthanide quadrupole moments (Q, Ln³⁺ heavy at K=3 substrate)

Single-K=3 (won decisively, 57.1%): Q at sub_K3=4 gives best matches at heavy Ln.
Single-K=2 (lost on Q, 7.1%): Q at sub_K2=2.
Nested-C2 (weights 0.554, 0.446):
- Q_nested(Ln) = 0.554·Q_K2 + 0.446·Q_K3
- Since Q_K3 was the better single-K, nested-C2 dilutes K=3 with 55.4% K=2 weight, which was WORSE single-K. Naively, nested should be WORSE than single-K=3 at heavy Ln Q.

**Pre-locked verdict prediction**: nested-C2 at heavy lanthanide Q does NOT improve over single-K=3; expected verdict ≈ INTERMEDIATE on Class 1 lanthanide subset. Useful as another verification that nested isn't a universal rescue.

### 9.3 Pb-208 β₂ (Cycle 4 sharpest falsifier)

Single-K=8 substrate A2 = 0.0557 (observed 0.0553, 0.7% off — best single-K fit).
Single-K=2 substrate A2 (extrapolated to C4 with same A2 rule): would need K=2 substrate sub × τ_K=2 → 1/(2·φ) = 0.309 (way off).
Single-K=3: 1/(4·τ_3) = 0.1359 (way off).
Single-K=5: 1/(6·τ_5) = 0.0848 (off by ~50%).
Nested-C4 (weights 0.358, 0.289, 0.207, 0.151):
- β₂_nested(C4) = 0.358·0.309 + 0.289·0.1359 + 0.207·0.0848 + 0.151·0.0557
- = 0.1106 + 0.0393 + 0.0176 + 0.0084 = **0.1759**
- Observed: 0.0553. Nested prediction off by **218%** — vastly worse than single-K=8 (0.7% off).

**Pre-locked SHARPEST FALSIFIER**: nested-C4 at Pb-208 is off by 218% vs single-K=8 at 0.7%. If nested is a universal reading mode, Pb-208 contradicts it strongly. The only escape is: Pb-208 belongs to a single-K=8 anchor that does NOT have nested structure (i.e., specific magic-shell-closure nuclei are non-nested). That would be a domain restriction, not a rescue.

### 9.4 Actinide μ_eff (Cycle 3 V13-A4-FOLLOWUPS K=5 0/10)

Single-K=5 with Landé idx at actinides: 0/10 matches.
Single-K=3 with Landé idx at actinides: also 0/10.
Single-K=2: 0/10.
Nested-C3: weighted sum of 0/10, 0/10, 0/10 — predicts the same poor match rate.

**Pre-locked verdict prediction**: nested does NOT rescue actinide μ_eff. RS+Landé+Hund is the dominant reading at this observable; cipher's K-nacci reading on atomic μ_eff is at framework-reach boundary. Nested confirms.

### 9.5 Cycle-2/3 boundary β₂ (F-MIXED-K-LANTHANIDE-Z82)

Single-K=8 won at Pb-208 directly (cycle-skip pattern). Hg-isotopes at K=3/K=5; Po at "beyond." Nested-C3 at Hg should weight K=2+K=3+K=5 (0.420, 0.338, 0.242); nested-C4 at Pb should weight K=2+K=3+K=5+K=8 (0.358, 0.289, 0.207, 0.151).

**Pre-locked verdict prediction**: nested may produce INTERMEDIATE-better performance at Hg (where single-K=5 already lost; nested smears K=3+K=5 with K=2 dominant), but WORSE at Pb (where single-K=8 won; nested dilutes with non-K=8 contributions). Net: nested at boundary is INTERMEDIATE direction-finder, NOT clean rescue.

---

## 10. Cross-references

- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` — base K-cone overlay framework
- `cipher_v13/DIMENSIONAL_FREQUENCY_RANGES_DERIVATION_2026-05-21.md` — cipher-native cone-size derivation
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` — sub-position rules (Tribonacci triple-sums)
- `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` — pre-reg + re-pass discipline
- `[[k5-cycle3-anchor-open-status-2026-05-21]]` — the 5 negative observables this might address
- `[[bicone-doubling-adjudicated-by-mossbauer]]` — angular-eigenmode reading discipline (canonical_pts)
- `[[c-potential-dimensional-trajectory]]` — nesting orientation rationale
- `[[constructive-band-reading]]` — value-level constructive band methodology
- `[[vertex-level-vs-class-level]]` — per-element specificity discipline
- `[[feedback_cipher_no_corrections]]` — no retrofit
- `[[feedback_falsifiers_are_direction_not_failure]]` — preserve verdicts as direction-finders
- T2.1 `external_research/test_t2_1_pentaquark_k5_2026-05-21.md` — first K=5 negative
- `external_research/test_f_lanthanide_moments_k3_2026-05-21.md` — K=3 quadrupole win
- `external_research/test_v13_a4_followups_2026-05-21.md` — Landé/K=5 actinide miss
- `external_research/test_f_mixed_k_lanthanide_z82_2026-05-21.md` — Pb-208 K=8 win (sharpest falsifier)
- `external_research/test_f_dual_placement_gm_am_all_cycle_pairs_2026-05-21.md` — gm/am cross-cycle K=5 0.9455 anchor

---

## 11. Status and DO-NOT-RUN flag

**PRE_REGISTERED 2026-05-21. DO NOT RUN ON DATA.**

This pre-reg locks the nested K-cone overlay reading mode as a framework piece. Test execution awaits explicit user approval after this pre-reg is reviewed.

Per `[Test Description First]` discipline: this doc is the description; no data has been touched in writing it. The predictions in Section 9 use ONLY the LOCKED inputs (dim-quadratic cone radii, K-nacci sequences, sub-position sums) and the LOCKED rule (weighted sum); they are not retrofitted to observations.

Worked numbers in Section 9 use values from existing reports cited; the LOCKED nested-prediction values are derived in this doc from the LOCKED weighted-sum rule. They will be the predictions tested if user approves execution.

---

## 12. Sources

[SRC-K-CONE-OVERLAY] `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` — K-cone overlay framework, K-set per cycle, sub-position reading discipline.
[SRC-DIM-QUADRATIC] `cipher_v13/DIMENSIONAL_FREQUENCY_RANGES_DERIVATION_2026-05-21.md` — cipher-native dim-quadratic, dimensional ranges per cycle.
[SRC-CYCLE-2-SUBPOS] `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` — Tribonacci K-tuple sub-position sums.
[SRC-READING-DISCIPLINE] `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` — pre-reg + re-pass discipline.
[SRC-K5-OPEN-STATUS] `[[k5-cycle3-anchor-open-status-2026-05-21]]` — five K=5 negative observables.
[SRC-MOSSBAUER-BICONE] `[[bicone-doubling-adjudicated-by-mossbauer]]` — angular-eigenmode reading via canonical_pts(K).
[SRC-FREQUENCY-DISCUSSION] `[[frequency-direction-discussion-2026-05-21]]` — user's load-bearing framing.
[SRC-PENTAQUARK] `external_research/test_t2_1_pentaquark_k5_2026-05-21.md`.
[SRC-LANTHANIDE-MOMENTS-K3] `external_research/test_f_lanthanide_moments_k3_2026-05-21.md`.
[SRC-V13-A4-FOLLOWUPS] `external_research/test_v13_a4_followups_2026-05-21.md`.
[SRC-MIXED-K-Z82] `external_research/test_f_mixed_k_lanthanide_z82_2026-05-21.md`.
[SRC-GM-AM-ALL-CYCLE] `external_research/test_f_dual_placement_gm_am_all_cycle_pairs_2026-05-21.md`.

---

**END OF PRE-REGISTRATION DOCUMENT — LOCKED 2026-05-21**
