---
name: f-lanthanide-moments-k3-mu-v2
description: "F-LANTHANIDE-MOMENTS-K3-mu-V2: Phase-2 re-pass of the MU-AXIS ONLY of F-LANTHANIDE-MOMENTS-K3 (original INTERMEDIATE). Compass-audit batch 4 found the original mu sub-claim read K-nacci static INDEX on round(2I) — an observable that FAILS the catalog E.5 bounded-deformation precondition (T_K[2J] grows exponentially while nuclear mu is bounded ~few mu_N). Corrected config: re-read the mu-axis under a BOUNDED reading (K-nacci sub-position SUM, E.2 dynamical), the same E-rule that was CORRECTLY configured for the Q-axis. The Q-axis is NOT re-passed. Test Description First; locked before execution; outcome-agnostic."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-LANTHANIDE-MOMENTS-K3-mu-V2
  parent_test: F-LANTHANIDE-MOMENTS-K3
  re_pass_of: mu-axis (P1) only
  audit_source: external_research/compass_audit_batch4_2026-05-21.md (row 5; "F-LANTHANIDE-MOMENTS-K3 mu-axis E.5 violation")
  reading_modes_tested:
    - K-nacci sub-position SUM (E.2 dynamical) — BOUNDED reading for mu magnitude
    - K=2 Fibonacci vs K=3 Tribonacci in parallel
  date: 2026-05-22
---

## 1. Scope and motivation

F-LANTHANIDE-MOMENTS-K3 (2026-05-21, verdict INTERMEDIATE) ran two axes:
- **mu-axis (P1)**: nuclear ground-state magnetic dipole moment magnitudes.
- **Q-axis (P2)**: nuclear ground-state electric quadrupole moment magnitudes.

The compass audit (batch 4, row 5) found the mu-axis MISCONFIGURED at Part E of the
reading-configurations catalog. The original P1 read mu via the K-nacci **static
INDEX** rule (`T_K[idx=round(2I)]` normalized by a sub-position sum). Per the catalog's
**E.5 K-nacci INDEX restricted-domain** lock and the load-bearing memory
`[[k-nacci-index-restricted-domain-2026-05-21]]`:

> INDEX reading is valid ONLY for BOUNDED-deformation observables. T_K[idx=2J]
> grows EXPONENTIALLY with the index, whereas nuclear/atomic magnetic moments
> are physically BOUNDED (nuclear mu ~ few mu_N by Schmidt-line physics; atomic
> mu_eff ~ 10 mu_B by Hund's-rule physics). This is a fundamental scale mismatch.

The catalog's bound-check protocol (E.5 step 1) requires: compute `T_K[idx_max]`
for the corpus and compare to the observable range; if `T_K[idx_max] >> observable
range`, the INDEX test is doomed at high-index ions. For this corpus the doubled
nuclear spin `round(2I)` runs 1..7; at K=2 `T_2[7]=21` and at K=3 `T_3[7]=44` —
both already an order of magnitude above the measured |mu| range (0.23..4.28 mu_N).
The original 4/15 K=2 hit rate was a structural coincidence at the low-index ions
(audit memory §5: "essentially baseline").

**The Q-axis was CORRECTLY configured** — E.2 dynamical SUB-POSITION SUM (a BOUNDED
reading; `1/sub_position_sum in {1/4, 1/7, 1/13}` is bounded in (0,1]). The audit
explicitly states "The Q-axis needs no re-pass." This V2 re-passes the mu-axis ONLY.

This V2 is a NEW locked pre-registration on a CORRECTED configuration. It does NOT
modify the original locked INTERMEDIATE verdict of F-LANTHANIDE-MOMENTS-K3. Per
`[[feedback_cipher_no_corrections]]`: this is a re-pass under
`[[reading-mode-domain-discipline]]` Component 2 (try the principled corrected
reading on a configuration miss), NOT a retrofit.

## 2. The corrected configuration (catalog walk-through)

| Catalog axis | Original mu-axis (MISCONFIGURED) | V2 mu-axis (CORRECTED) |
|---|---|---|
| A1 direction | inverse (depth-related) | inverse (unchanged; |mu| magnitude) |
| A2 geometry | apex-overlay | apex-overlay (unchanged) |
| A3 K assignment | K=2 / K=3 parallel | K=2 / K=3 parallel (unchanged) |
| A6 level | VERTEX (per-element) | VERTEX (per-element) (unchanged) |
| A7 reading mode | #15 K-nacci sub-position | #15 K-nacci sub-position (unchanged) |
| **E-rule** | **E.1 static INDEX `T_K[round(2I)]`** | **E.2 dynamical SUB-POSITION SUM (BOUNDED)** |
| B-config | B3a.1 (K=3) / B2.1 (K=2) | B3a.1 / B2.1 (unchanged) |

The single corrected axis is **Part E (sub-position rule)**: E.1 INDEX -> E.2 SUM.

### 2.1 Why SUB-POSITION SUM is the bounded reading

The K-nacci sub-position SUM rule (catalog E.2) reads an observable through the
INVERSE of a sub-position sum. The three canonical sub-position sums are fixed
small integers per cycle:
- K=2 Fibonacci: substrate {1,1}=2, ground {1,2}=3, peak {2,3}=5
- K=3 Tribonacci: substrate {1,1,2}=4, ground {1,2,4}=7, peak {2,4,7}=13

The reading unit `1/sub_position_sum` is therefore confined to a fixed finite set
`{1/2, 1/3, 1/5}` (K=2) or `{1/4, 1/7, 1/13}` (K=3) — BOUNDED in (0, 1] and
CONSTANT across the corpus (no exponential index growth). This is exactly the
E.5-permitted domain ("D-state %, Q, beta_2, mirror-pair ratios" — all bounded).
The mu prediction built on `1/sub_position_sum` is therefore bound-check-clean.

### 2.2 The bounded mu reading (LOCKED before data)

Cipher does not predict an absolute mu in mu_N from pure geometry — the mu_N scale
must come from a physics anchor (exactly as the Q-axis used the Bohr-Mottelson
`(3/sqrt(5pi)) Z <r^2>` geometric prefactor and cipher supplied only the
`1/sub_position_sum` deformation factor). The bounded mu reading mirrors that
structure with the standard nuclear-physics magnitude anchor:

```
mu_pred_K(Z, sub) = mu_anchor(Z) x [ S_ref / S_K(sub) ]
```

where:
- `mu_anchor(Z)` = the **Schmidt-line single-particle moment magnitude** for the
  ion's unpaired-nucleon orbital (standard nuclear shell model; the SAME Schmidt
  assignment table already in `f_lanthanide_moments_k3.py`, N3 null). This is a
  physics anchor, NOT cipher.
- `S_K(sub)` = the K-nacci sub-position SUM (substrate/ground/peak) for framework K.
- `S_ref` = the cycle-1 K=2 GROUND sum = 3, a FIXED normalization constant chosen
  BEFORE data so that the cipher correction factor is dimensionless and centered
  near 1 (S_ref/S_K(ground) = 3/3 = 1 for K=2 ground, 3/7 for K=3 ground). The
  choice of S_ref = 3 (K=2 ground) is locked here; it is the single free
  normalization and it is fixed pre-data.

The cipher content is the **dimensionless bounded correction `S_ref/S_K(sub)`**
applied to the Schmidt magnitude — it pulls the over-/under-predicting Schmidt
single-particle value toward the collective-corrected measured value via a
sub-position fraction. This is the SAME reading philosophy as the Q-axis (cipher
supplies the bounded sub-position factor; physics supplies the scale anchor).
All three sub-positions are evaluated per element; per-element best sub-position
is identified per F-NUCLEON discipline (as the Q-axis did).

A SECOND, anchor-free bounded reading is also run in parallel and pre-registered
as a discriminator: the **per-pair |mu| RATIO** for the same isoclinic mirror
pairs (Ce-Yb, Pr-Tm, Nd-Er, Pm-Ho, Sm-Dy). A ratio of two measured moments is
BOUNDED and unitless; the cipher prediction is the ratio of K-nacci sub-position
sums `S_K(sub_i)/S_K(sub_j)`. This is the E.2-clean mirror-pair-ratio reading
named in `[[k-nacci-index-restricted-domain-2026-05-21]]` as operative-domain.

## 3. Pre-registered predictions (LOCKED before data pull)

### P1-V2 — bounded mu reading match rate
Across the 15 lanthanide ions with measurable |mu| (n>=13), the K=3 Tribonacci
bounded reading `mu_pred = mu_Schmidt x (3/S_3(sub))` matches measured |mu| within
**+/-25%** (the Q-axis gate; mu is a collective intermediate-coupling observable,
not a sharp INDEX target, so the same tolerance as Q is locked) on
**>= 50%** of ions, best-per-element sub-position.

### P2-V2 — K-discrimination (bounded reading)
K=3 vs K=2 under the bounded SUM reading: K=3 beats K=2 by **>= 20 pp** in
match rate. (Locked at 20pp not 30pp: the bounded reading is expected to be
less discriminating than the Q-axis because the Schmidt anchor dominates the
magnitude; 20pp is the minimum to call a clean direction.)

### P3-V2 — mirror-pair |mu| ratio reading
For the 5 isoclinic mirror pairs, the measured |mu_1|/|mu_2| ratio matches a
K=3 sub-position-sum ratio `S_3(sub_i)/S_3(sub_j)` from the fixed ratio set
{4/7, 4/13, 7/13, 7/4, 13/4, 13/7, 1} within **+/-25%** on **>= 3/5** pairs,
AND beats the K=2 ratio set on >= 3/5 pairs.

### P4-V2 — bound-check verification (the load-bearing methodological gate)
Explicit numerical confirmation that the V2 reading is E.5-clean:
`max over corpus of cipher_reading_unit` must be FINITE and within ~1 order of
magnitude of the observable range. For the bounded SUM reading, the reading unit
`3/S_K(sub)` is in [3/13, 3/2] = [0.23, 1.5] — bounded. P4-V2 PASSES iff this
bound holds (it must, by construction) AND the original INDEX reading is shown
to FAIL the same check (`T_K[idx_max]` >> |mu| range). P4-V2 is the formal
"reads cleanly under a bounded reading" verdict component.

## 4. Construction-equality nulls (LOCKED)

- **N1 — Schmidt-line alone**: the un-corrected Schmidt single-particle |mu|
  match rate (cipher correction factor = 1). Cipher's SUM-corrected reading must
  BEAT bare Schmidt, else the sub-position factor adds nothing.
- **N2 — random sub-position assignment**: 10,000 trials, per-element sub-position
  drawn uniformly from {substrate, ground, peak}; bootstraps the null match-rate
  distribution. Cipher's best-per-element rate is compared to the random p95.
  (This is the construction-equality null for the "best-per-element" selection.)
- **N3 — alternative K (K=5, K=8) bounded SUM**: parallel-K alternatives.
- **N4 — random correction factor**: 10,000 trials, correction factor drawn
  log-uniform from [0.23, 1.5] (the cipher reading-unit range); confirms the
  cipher SPECIFIC fractions {3/4,3/7,3/13,...} beat random factors in the same
  bounded band. THIS is the mandatory "does the bounded reading carry content or
  is it just a bounded random multiplier" check — the bounded-observable analog
  of the AM-GM trivial baseline.
- **N5 — INDEX reading reproduction**: re-run the original E.1 INDEX reading and
  confirm it reproduces the original ~26.7% K=2 / ~13.3% K=3 (verifies the V2
  harness is consistent with the parent test) AND fails the P4-V2 bound check.

## 5. LOCKED verdict gates

- **VALIDATED**: P1-V2 + P2-V2 + P3-V2 pass AND N1 (beats bare Schmidt) AND N4
  (beats random bounded factor at p<0.05).
- **INTERMEDIATE**: P1-V2 or P3-V2 passes; partial null clearance.
- **ANTI_DIRECTION**: K=2 beats K=3 under the bounded reading by >= 20pp.
- **HONEST_NEG**: bounded reading does not beat bare Schmidt (N1) — cipher's
  sub-position factor adds no content even in the corrected (bounded) domain.

**Verdict-change question (reported explicitly):** does the corrected E.2 bounded
config change the mu-axis verdict relative to the original E.1 INDEX mu-axis
(which was a P1 FAIL, best K=2 26.7% vs 70% gate, K=3 BELOW random null)?
And: does the mu-axis read CLEANLY under a bounded reading (P4-V2)?

## 6. Data sources (cite source + version)

- Stone, N.J. 2005. "Table of Nuclear Magnetic Dipole and Electric Quadrupole
  Moments." At. Data Nucl. Data Tables 90: 75-176. (nuclear ground-state |mu|)
- Stone 2014 IAEA-NDS-INDC(NDS)-0658 (cross-reference for |mu|).
- Childs, W.J. 1992. Phys. Rep. 211: 113. (lanthanide HFS companion data).
- NIST Atomic Spectra Database (atomic-scale consistency).
- Schmidt single-particle baseline: standard nuclear shell-model orbital
  assignment per Bohr-Mottelson Nuclear Structure Vol.1.

All |mu| values reuse the LOCKED corpus already in `f_lanthanide_moments_k3.py`
(Stone 2005/2014), unchanged — only the reading configuration changes.

## 7. Discipline anchors

- `[Test Description First]`: this brief IS the pre-registration; locked BEFORE
  the V2 script runs.
- `[Let the Data Speak]`: outcome-agnostic; HONEST_NEG (bounded reading adds
  nothing beyond Schmidt) is a fully acceptable result and is reported plainly.
- `[Take the Time to Get It Right]`: the corrected config is derived from the
  catalog E.5 lock, not chosen to rescue a verdict.
- `[[k-nacci-index-restricted-domain-2026-05-21]]`: the load-bearing constraint —
  INDEX restricted to bounded-deformation observables; mu is OUT of INDEX domain;
  SUM is the bounded reading.
- `[[feedback_cipher_no_corrections]]`: no retrofit; this is a Component-2 re-pass
  on a flagged configuration miss.
- `[[reading-mode-domain-discipline]]`: re-pass on a config miss with the
  principled corrected reading.
- `[[am-gm-compression-methodology-2026-05-21]]`: companion observable-domain
  check; N4 here is the bounded-observable analog of the AM-GM trivial baseline.

## 8. Cross-references

- `external_research/test_f_lanthanide_moments_k3_2026-05-21.md` — parent (original INTERMEDIATE)
- `external_research/compass_audit_batch4_2026-05-21.md` — row 5, mu-axis E.5 flag
- `cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` — E.5, E.2
- `scripts/f_lanthanide_moments_k3.py` — parent script (corpus + Schmidt table reused)

## Status

PRE-REGISTERED 2026-05-22. LOCKED before execution of `scripts/f_lanthanide_moments_k3_mu_v2.py`.
