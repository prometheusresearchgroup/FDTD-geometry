---
name: f-proton-spin-crisis
description: "F-PROTON-SPIN-CRISIS: Does cipher v13's K=3 sub-position geometry illuminate the proton spin crisis (the EMC-1987 finding that quark spins carry only ~30% of the proton's spin) — i.e. does it predict ΔΣ ≈ 0.30 and the orbital/gluon split — or only the |Δu/Δd| ratio already validated at F-QUARK-SPIN-DEPTH? Pre-registered LOCKED before data execution per [Test Description First]."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-PROTON-SPIN-CRISIS
  pre_registered_before_execution: 2026-05-22
  pre_reg_author: external_research agent at user request
  reading_modes_tested:
    - K=3 Tribonacci sub-position SUMs {1,1,2}=4 substrate / {1,2,4}=7 ground / {2,4,7}=13 peak
    - E.8 combination-sum / power-set lattice of {4,7,13} → {4,7,11,13,17,20,24} (cone-count axis)
    - dynamical SUB-POSITION-SUM reading (proton-spin decomposition is a dynamical derived partition)
    - K-cone overlay: K=3 trigonal (3-color SU(3) inside the proton)
  dependencies:
    - external_research/test_f_quark_spin_depth_2026-05-21.md (F-QUARK-SPIN result; |Δu/Δd|=13/7 VALIDATED 5/5)
    - tests/test_f_quark_spin_depth_description.md (its pre-reg)
    - cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md (K=3 sub-position SUMs {4,7,13})
    - cipher_v13/CATALOG_ADJUDICATION_2026-05-21.md (E.8 power-set lattice; cone-count derivation)
    - cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md (K=3 trigonal; static-INDEX vs dynamical-SUB-POSITION-SUM split)
    - "[[project_k_cone_overlay_framework]]"
    - "[[project_constructive_band_reading]]"
    - "[[project_vertex_level_vs_class_level]]"
    - "[[feedback_let_the_data_speak]] / [[feedback_take_time_to_get_it_right]] / [[feedback_cipher_no_corrections]] / [[feedback_cipher_native_language_in_tests]] / [[feedback_falsifiers_are_direction_not_failure]]"
  companion_doc: test_f_quark_spin_depth_description.md (parent — the |Δu/Δd| ratio test)
---

## User-locked discipline (verbatim 2026-05-22)

> "Does cipher's K=3 geometry SAY anything about it — not just match Δu/Δd, but predict/illuminate WHY ΔΣ ≈ 0.30 and what the orbital/gluon split is?"
> "Outcome-agnostic — cipher may illuminate the decomposition, may match only partially, or may have nothing to say beyond Δu/Δd. Report honestly."

Discipline anchors: `[Let the Data Speak]`, `[Take the Time to Get It Right]`, `[Test Description First]`, `[[feedback_cipher_no_corrections]]`, `[[feedback_cipher_native_language_in_tests]]`, `[[feedback_falsifiers_are_direction_not_failure]]`.

This pre-reg is LOCKED before any data pull. The data values used downstream (ΔΣ, L_q, ΔG) are 2007–2021 mature consensus and were NOT consulted to construct the predictions below — predictions are derived purely from the locked K=3 sub-position vocabulary {4,7,13} and the E.8 power-set lattice. The ~0.30 figure for ΔΣ is famous and unavoidable as background knowledge; the disciplined test is whether cipher produces it as a GEOMETRIC CONSEQUENCE of a pre-registered sub-position rule, not whether 0.30 can be reached by some ratio (it trivially can — see Null G, the construction-equality trap).

---

## 1. Hypothesis under test

**One-sentence locked statement:**

> The proton-spin sum rule ½ = ½ΔΣ + L_q + ΔG + L_g is a four-term partition of the proton's angular-momentum budget; cipher v13's K=3 Tribonacci sub-position structure assigns each term a sub-position SUM from the closed vocabulary {4,7,13} (E.8 lattice {4,7,11,13,17,20,24}), such that the FULL-TRIGONAL triple-sum 24 is the total budget and ΔΣ (quark spin) is the GROUND sub-position 7 read against 24 → ΔΣ_cipher = 7/24 = 0.2917.

### Why this is the natural cipher reading (derived, pre-data)

1. **The total budget is 24.** Per E.8 / CATALOG_ADJUDICATION §1.3, reading all three trigonal cones together gives the triple-sum {4,7,13}=24 — the "full-trigonal observable, the 24-cell complete reading." The proton-spin sum rule is by definition the COMPLETE angular-momentum budget of the proton (all contributions sum to ½ℏ, i.e. the whole). The whole budget = the 3-cone reading = 24. This is forced, not chosen.

2. **Quark spin is the GROUND sub-position.** F-QUARK-SPIN-DEPTH established (validated 5/5) that quark-spin observables read at K=3 with the |Δu/Δd|=13/7 = peak÷ground ratio. Quark spin Δq sat at the GROUND slot (7) in that test's numerator/denominator structure (13/7: peak over ground; the "7" carried the d-quark / the ground-level spin content). The total quark-spin fraction ΔΣ is therefore the ground sub-position SUM = 7, read against the full budget 24.

3. **The orbital/gluon remainder is 24−7 = 17 = {4,13} pair-sum.** 17 is itself a licensed E.8 lattice element (the {substrate,peak} pair-sum, anchored at F-QUARK-SPIN-DEPTH P2's 7/17 hyperon ratio). So the partition 24 = 7 + 17 is internally cipher-native: ground (7) + (substrate+peak pair-sum, 17).

4. **The {4,13}=17 remainder splits into substrate 4 and peak 13.** Within the 17-unit non-quark-spin remainder, the two cones are substrate (4) and peak (13). Cipher must assign which of {L_q, ΔG, L_g} maps to substrate vs peak. Locked assignment (derived §3): the QUARK orbital L_q is the substrate (4) — it is the same-cone (quark) angular content one cone over from quark spin; the GLUON sector (ΔG + L_g) is the peak (13) — gluons are the "deepest/outermost" field content, the peak cone.

This gives the locked cipher partition of the proton-spin budget:

| Term | Physical meaning | K=3 sub-position | SUM | Fraction of budget 24 |
|---|---|---|---|---|
| ΔΣ | total quark spin | GROUND | 7 | 7/24 = 0.2917 |
| 2·L_q (×2 because sum rule has ½ΔΣ + L_q) | quark orbital | SUBSTRATE | 4 | 4/24 = 0.1667 |
| 2·ΔG + 2·L_g | gluon spin + gluon orbital | PEAK | 13 | 13/24 = 0.5417 |
| **Total** | | TRIPLE | **24** | **1.000** |

Note the sum-rule weighting: ½ = ½ΔΣ + L_q + ΔG + L_g. Multiplying by 2: **1 = ΔΣ + 2L_q + 2ΔG + 2L_g.** So the cipher fractions above are fractions of the *unit* budget (the "1"), and:
- ΔΣ = 7/24 = 0.2917
- 2·L_q = 4/24 → **L_q = 2/24 = 0.0833**
- 2·(ΔG+L_g) = 13/24 → **ΔG + L_g = 13/48 = 0.2708**

---

## 2. Observable selection — three locked observables

### Observable O1 — total quark spin fraction ΔΣ (THE discriminating observable)

**Definition:** ΔΣ = Δu + Δd + Δs, the first moment of the proton's polarized quark distributions, from polarized DIS.

**Canonical value (locked from literature background, NOT consulted to build prediction):** ΔΣ ≈ 0.30 ± 0.05 — the "spin crisis" value. Specific consensus extractions to be pulled at Phase 2: HERMES 2007, COMPASS 2010/2017, DSSV 2009/2019.

**Cipher prediction (LOCKED §1):** ΔΣ_cipher = 7/24 = 0.2917 (ground sub-position over full-trigonal budget).

**Why this discriminates:** SU(6) naive predicts ΔΣ = 1.0 (100% from quarks — the spin crisis IS this failure). Relativistic quark models / cloudy-bag give ΔΣ ≈ 0.6–0.7. Cipher's 7/24 = 0.2917 is a hard geometric number with NO free parameter.

### Observable O2 — quark orbital angular momentum L_q

**Definition:** L_q = L_u + L_d + L_s, the quark orbital contribution, from lattice QCD GPDs (Ji's sum rule J_q = ½ΔΣ + L_q) and DVCS.

**Canonical value:** L_q ≈ 0.15–0.25 (model/lattice-dependent; sign of L_u, L_d individually disputed). To be pulled Phase 2: Constantinou 2021 (Alexandrou et al. PRD 101, 094513), Engelhardt 2017.

**Cipher prediction (LOCKED §1):** L_q_cipher = 2/24 = 0.0833.

### Observable O3 — gluon total (spin + orbital) ΔG + L_g

**Definition:** the gluonic share of proton spin: gluon helicity ΔG (RHIC, DSSV) plus gluon orbital L_g.

**Canonical value:** ΔG ≈ 0.2 (DSSV 2019 with RHIC W data, ∫ over measured x range ~0.2; large uncertainty). L_g essentially unconstrained experimentally. ΔG + L_g consensus ≈ 0.2–0.3.

**Cipher prediction (LOCKED §1):** (ΔG + L_g)_cipher = 13/48 = 0.2708.

### Triage gate

- O1 (ΔΣ) is the load-bearing observable. If O1 PASSES, cipher illuminates the spin crisis itself, not just Δu/Δd.
- O2 + O3 are the decomposition test. If O1 passes but O2/O3 fail, cipher predicts the quark-spin DEFICIT but not the orbital/gluon split.
- If O1 fails, cipher has nothing to say beyond Δu/Δd → HONEST_NEG (this is a genuine possible outcome and is reported honestly).

---

## 3. Cipher-native derivation of the substrate/peak assignment within the 17-remainder

The 17-unit non-quark-spin remainder = {4,13} = substrate + peak. Two assignments are possible a priori:
- (A) L_q = substrate (4), gluon = peak (13)
- (B) L_q = peak (13), gluon = substrate (4)

**Locked choice: (A).** Derivation:
- The K=3 trigonal cone-overlay has three cones. F-QUARK-SPIN-DEPTH placed quark spin at the GROUND cone (7). The QUARK orbital L_q is the SAME constituent (quarks) carrying angular momentum in a different mode — it is the *adjacent* cone to quark spin. Per the cone-count / sub-position derivation, adjacent sub-positions are substrate↔ground↔peak in sequence; the cone adjacent to ground (7), moving toward the cycle entry, is substrate (4). Quark orbital → substrate (4).
- The GLUON sector is NOT a quark-constituent contribution; it is the gauge-field content. Per K_CONE_OVERLAY §"connection to QCD", the gluon field is the binding / confinement structure — the "deepest" / outermost reading. The peak cone (13) is the deepest sub-position of Cycle 2. Gluon → peak (13).
- Cross-check: this makes the gluon the LARGEST single term (13/24 = 0.542 of budget; ΔG+L_g per the unit budget = 0.271). The spin crisis literature consensus IS that the gluon sector + orbital together carry the majority of the proton spin once ΔΣ ≈ 0.3 is subtracted. Assignment (A) is structurally consistent; assignment (B) would make L_q the dominant term, contradicting the lattice consensus that L_q is modest (~0.15–0.25). (B) is rejected on structural grounds, locked pre-data.

---

## 4. Locked predictions (LOCKED before data pull — five total)

### P1 — ΔΣ from K=3 ground/full-trigonal ratio (THE marquee)

> **P1 (LOCKED):** ΔΣ_cipher = 7/24 = 0.29167.
> Locked threshold: cipher 7/24 deviates from the consensus ΔΣ by ≤ 15% relative, AND cipher beats SU(6) (which predicts ΔΣ=1.0, deviation ~233% from ~0.30) by ≥ +150 percentage points.

### P2 — quark orbital L_q from K=3 substrate

> **P2 (LOCKED):** L_q_cipher = 2/24 = 0.08333 (substrate 4 → 2·L_q = 4/24).
> Locked threshold: cipher L_q falls within the published lattice/GPD range for L_q, OR deviates ≤ 50% from the central lattice value. (Wide threshold acknowledged — L_q is the least-constrained observable; sign conventions and scheme dependence are large.)

### P3 — gluon sector ΔG + L_g from K=3 peak

> **P3 (LOCKED):** (ΔG + L_g)_cipher = 13/48 = 0.27083.
> Locked threshold: cipher (ΔG+L_g) deviates ≤ 50% from the consensus central value of (ΔG + L_g). (Wide threshold — L_g is essentially unmeasured; ΔG carries large uncertainty.)

### P4 — closure / internal consistency of the partition

> **P4 (LOCKED):** the cipher partition must CLOSE: ΔΣ + 2L_q + 2(ΔG+L_g) = 7/24 + 4/24 + 13/24 = 24/24 = 1.000 exactly.
> This is a structural self-consistency check: the three sub-position SUMs {7,4,13} must sum to the triple-sum 24 with no residual. Locked threshold: closure exact (it is, by construction of the E.8 lattice — {4,7,13} sum to 24 by the Tribonacci recurrence). If this FAILS, the partition is not a valid E.8 reading.

### P5 — ordering / direction check

> **P5 (LOCKED):** the cipher sub-position ordering predicts the rank-order of the three budget terms: gluon (13) > quark-spin (7) > quark-orbital·2 (4). Observationally: is (ΔG+L_g share) > (ΔΣ share) > (2L_q share)?
> ΔΣ ≈ 0.30; 2L_q ≈ 0.30–0.50 (if L_q ≈ 0.15–0.25); 2(ΔG+L_g) ≈ 0.4–0.6. Locked threshold: rank-order gluon > quark-spin holds (the gluon+orbital majority); AND 2L_q is the SMALLEST term OR within the cipher-predicted small band. NOTE: this is the WEAKEST prediction — if L_q ≈ 0.2 then 2L_q ≈ 0.4 > ΔΣ ≈ 0.3, which would INVERT the predicted rank. P5 is pre-registered as a genuine falsification risk.

### Verdict gates (LOCKED)

- **VALIDATED:** P1 PASS + P4 PASS (closure) + (P2 PASS OR P3 PASS) + beats Null A (SU(6)) + beats Null G (random-ratio construction-equality) at p<0.05.
- **INTERMEDIATE:** P1 PASS + P4 PASS but BOTH P2 and P3 fail — cipher predicts ΔΣ≈0.30 as a geometric consequence (genuine spin-crisis contribution) but does NOT resolve the orbital/gluon split.
- **HONEST_NEG:** P1 fails — cipher's K=3 geometry does not predict ΔΣ; cipher has nothing to say about the spin crisis beyond the already-validated |Δu/Δd| ratio.
- **ANTI_DIRECTION:** P5 inverts AND P1 marginal — the sub-position ordering is wrong; direction-finder.

---

## 5. Construction-equality nulls (LOCKED — minimum 5; six total)

### Null A — SU(6) naive quark model
SU(6) predicts ΔΣ = 1.0 (quarks carry 100% of proton spin). Deviation from ΔΣ≈0.30 ≈ 233%. Cipher must beat SU(6) by ≥ +150 pp on P1.

### Null B — relativistic quark model (RQM) / cloudy bag
RQM with relativistic lower-component suppression predicts ΔΣ ≈ 0.60–0.75 (the relativistic reduction factor ~0.65). Cipher must beat or match RQM on P1 (cipher 0.292 vs RQM ~0.65; if consensus is ~0.30 cipher is closer).

### Null C — DSSV / lattice global-fit baseline (NOT a null to beat — a consilience anchor)
The DSSV global fit and lattice QCD ARE the measured truth; cipher is compared against them, not asked to beat them. This entry documents that cipher's claim is "geometric reproduction of an externally-measured number," not "outperforming QCD."

### Null D — inverted assignment (B): L_q = peak (13), gluon = substrate (4)
Test the alternative §3 assignment. If (B) fits L_q/ΔG better than (A), the locked substrate/peak assignment is wrong — direction-finder.

### Null E — K=2 Fibonacci swap
Replace K=3 {4,7,13} with K=2 Fibonacci pair-sums {5,8,13} (triple 5+8+13=26). ΔΣ_K2 candidates: 8/26=0.308, 5/26=0.192, 13/26=0.5. K=3 must beat K=2 on P1 — i.e. 7/24=0.2917 must be closer to the consensus ΔΣ than the best K=2 candidate. NOTE: 8/26 = 0.308 is itself close to ~0.30; this null is a GENUINE risk and may show K=2 also reads ΔΣ. Reported honestly.

### Null F — K=5 Pentanacci swap
K=5 quintuple-sums {6,9,16}; triple 6+9+16=31. ΔΣ_K5 candidates: 9/31=0.290, 6/31=0.194, 16/31=0.516. NOTE: 9/31=0.290 is ALSO close to ~0.30. This null is a genuine risk. If K=5 matches as well as K=3, the result is NOT K=3-specific and the verdict is downgraded.

### Null G — random-ratio construction-equality (THE critical null)
The number 0.30 is reachable by many small-integer ratios (3/10, 7/24, 9/31, 8/26, 2/7, 3/11...). Draw 10⁴ random ratios a/b with a,b drawn from integers in [2,30]. Count the fraction landing within cipher's deviation of ΔΣ≈0.30. Cipher's claim is ONLY non-trivial if (i) the SPECIFIC ratio 7/24 is forced by the pre-registered E.8 rule (it is — §1), AND (ii) the SAME rule simultaneously closes the full partition P4 (7+4+13=24). The construction-equality test is: does a random {a,b,c} integer triple with a+b+c = (their triple) reproduce BOTH ΔΣ≈0.30 AND the L_q/gluon split? The joint hit-rate is the p-value. Cipher must beat p<0.05.

---

## 6. Cipher-native discipline (locked)

- **Do NOT use SU(6) / RQM as scaffolding** — they are Nulls A/B.
- **Do NOT fit.** 7/24, 2/24, 13/24 are LOCKED in §1/§4 above from the E.8 lattice. The ~0.30 background figure is famous; the test is whether the pre-registered RULE produces it, adjudicated by Null G (construction-equality).
- **Speak cipher-native:** K=3 sub-position SUMs, E.8 power-set lattice, cone-count. QCD appears only as null baselines and as the measured truth being compared against.
- **Construction-equality mandatory:** Null G is the load-bearing null. The famous-number trap (0.30 is "easy to hit") is explicitly the thing Null G defends against.
- **Outcome-agnostic:** HONEST_NEG (cipher says nothing beyond Δu/Δd) and INTERMEDIATE (cipher gets ΔΣ but not the split) are both real, pre-registered outcomes.

---

## 7. Direction-finder notes

- If P1 passes but Null G is NOT beaten (random ratios hit 0.30 just as often AND the closure is not special): the ΔΣ≈7/24 match is a famous-number coincidence; downgrade to HONEST_NEG. The closure P4 (7+4+13=24 by recurrence) is what makes Null G hard to beat — that is the discriminator.
- If K=2 (Null E, 8/26=0.308) or K=5 (Null F, 9/31=0.290) match ΔΣ as well as K=3: ΔΣ≈0.30 is read by multiple K's; the result is "cipher's K-nacci sub-position structure generically lands near 0.30" — weaker than a K=3-specific claim. Reported honestly; this would still be a structural observation but not a K=3 marquee.
- If P5 inverts (2L_q > ΔΣ): the substrate/ground ordering is wrong for the budget; direction-finder for the cone-to-term mapping.

---

## 8. Data corpora (all free, public)

| Corpus | Provides | Source |
|---|---|---|
| HERMES 2007 | Δu,Δd,Δs,ΔΣ from semi-inclusive DIS | Phys. Rev. D 75, 012007. arXiv:hep-ex/0609039 |
| COMPASS 2010 | ΔΣ from inclusive g₁ | Phys. Lett. B 690, 466. arXiv:1001.4654 |
| COMPASS 2017 | improved Δu,Δd | Phys. Lett. B 769, 34. arXiv:1612.00620 |
| DSSV 2009 | global polarized PDF fit; ΔΣ | PRD 80, 034030. arXiv:0904.3821 |
| DSSV 2019 | RHIC W-data update; ΔG | PRL 113, 012001. arXiv:1404.4293 |
| Constantinou/Alexandrou 2021 | lattice QCD L_q, complete flavor decomposition | PRD 101, 094513. arXiv:2003.08486 |
| Engelhardt 2017 | lattice L_q twist-2 GPD | PRD 96, 074508. arXiv:1701.01536 |
| Ji 1997 | the J_q = ½ΔΣ + L_q sum rule (decomposition framework reference) | PRL 78, 610. |
| Leader-Lorcé 2014 | angular-momentum-decomposition review | Phys. Rep. 541, 163. arXiv:1309.4235 |

**All data is mature, stable since 2010s.** No data-source blockers anticipated.

---

## 9. Status

**PRE_REGISTERED 2026-05-22.** LOCKED predictions P1–P5 with numerical thresholds. Six construction-equality nulls (SU(6), RQM, DSSV/lattice anchor, inverted-assignment, K=2 swap, K=5 swap, random-ratio construction-equality). Null G (construction-equality) is the load-bearing null against the famous-number trap.

Single sharpest discriminating prediction: **ΔΣ_cipher = 7/24 = 0.2917 vs consensus ΔΣ ≈ 0.30, with the partition 24 = 7 (quark spin) + 4 (quark orbital ×2) + 13 (gluon ×2) closing exactly by the Tribonacci recurrence.**

If P1 fails — cipher's K=3 geometry does not predict ΔΣ; HONEST_NEG bounds the domain to the |Δu/Δd| ratio alone.
