---
name: f-dual-placement-gm-am-lanthanide-v2
description: "F-DUAL-PLACEMENT-GM-AM-LANTHANIDE-V2: Phase-2 re-pass of F-DUAL-PLACEMENT-GM-AM-LANTHANIDE (original INTERMEDIATE). Compass-audit batch 1 flagged the gm/am observable for re-pass: the AM-GM trivial-cluster baseline (N6) caught ~90% of random ratios within +/-5% of cipher vocab, washing out corpus-level discrimination. The original found vertex-level wins ONLY at extreme-spread positions (Ce-Yb f1<->f13 at 0.5858, Gd-Am f7 mirror at 0.7071) — both with |A| ratio > 5x, OUTSIDE the AM-GM compression band. V2 re-pre-registers explicitly at EXTREME-SPREAD VERTEX-LEVEL pairs only, with the AM-GM trivial baseline as the mandatory null to beat. Apex-overlay 24-cell isoclinic geometry. Outcome-agnostic; no corpus-level claim if signal is only at extreme-spread vertices."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-DUAL-PLACEMENT-GM-AM-LANTHANIDE-V2
  parent_test: F-DUAL-PLACEMENT-GM-AM-LANTHANIDE
  re_pass_of: full test (observable re-scoped to extreme-spread vertices)
  audit_source: external_research/compass_audit_batch1_2026-05-21.md (row 9; "re-register on a non-compressed observable: extreme-spread |A| ratio >5x pairs only")
  reading_modes_tested:
    - Dual-placement at Cycle 2 substrate (24-cell isoclinic +/-45 apex-overlay)
    - K=3 Tribonacci Cycle 2 SUBSTRATE vocabulary
    - gm/am at EXTREME-SPREAD vertex pairs only
  date: 2026-05-22
---

## 1. Scope and motivation

F-DUAL-PLACEMENT-GM-AM-LANTHANIDE (2026-05-21, verdict INTERMEDIATE) tested the
gm/am ratio = `2*sqrt(|A1*A2|)/(|A1|+|A2|)` of lanthanide HFS magnetic-dipole
constants for 24-cell isoclinic mirror pairs against cipher's K=3 Cycle-2
substrate vocabulary.

The compass audit (batch 1, row 9) flagged it for re-pass. The decisive finding,
also locked in `[[am-gm-compression-methodology-2026-05-21]]`:

> The gm/am observable has STRUCTURAL AM-GM compression toward 1. For |A| ratios
> in [0.5, 2.0] (typical consecutive lanthanide ions), gm/am in [0.943, 1.0]. The
> N6 AM-GM trivial-cluster baseline matched cipher vocab at 90.9% of random ratios
> — BEATING cipher's observed 80%. Cipher's vocab values 0.8536 and 1.0 sit INSIDE
> the compression band; matches there are statistically degenerate with artifact.

The original test's own §5.4 isolated where cipher content actually sits: the TWO
vocab values OUTSIDE the compression band (0.5858 = 1/(1+sin45) and 0.7071 =
cos45), hit by the TWO observed pairs with |A| ratio large enough to escape
compression:
- **Ce-Yb** (4f1 <-> 4f13, |A| ratio 9.66): gm/am 0.5832 vs cipher 0.5858, 0.44% off.
- **Gd-Am** (4f7 <-> 5f7 cross-series mirror, |A| ratio 6.0): gm/am 0.6999 vs
  cipher 0.7071, 1.04% off.

Each is individually low-probability under a structural null (4.69% and 5.38%
respectively at log-uniform [0.5, 100]). The other three lanthanide pairs (Pr-Tm,
Nd-Er, Pm-Ho) cluster at gm/am ~ 0.85-0.90 inside the compression band and carry
no discriminating content.

**V2 re-scopes the observable to EXTREME-SPREAD pairs only** — pairs whose |A|
ratio is large enough that gm/am lands OUTSIDE the AM-GM compression band. This
isolates the genuine vertex-level signal from the structural artifact. Per the
audit recommendation: "retain the config (24-cell isoclinic, K=3 substrate),
change only the observable" — V2 retains the 24-cell isoclinic apex-overlay
geometry and K=3 Cycle-2 substrate vocabulary, and restricts the corpus to
extreme-spread vertices.

This V2 is a NEW locked pre-registration. It does NOT modify the original locked
INTERMEDIATE verdict. Per `[[feedback_cipher_no_corrections]]`: re-pass under
`[[reading-mode-domain-discipline]]` Component 2, NOT a retrofit.

## 2. The corrected configuration

| Catalog axis | Original (FLAGGED) | V2 (CORRECTED) |
|---|---|---|
| A2 geometry | apex-overlay, 24-cell isoclinic +/-45 | unchanged |
| A3 K assignment | K=3 Cycle-2 SUBSTRATE | unchanged |
| A4 composite | K=24 24-cell context | unchanged |
| A6 level | VERTEX (per-pair) | VERTEX (per-pair) — re-emphasized |
| A7 reading mode | dual-placement (#13-adjacent) | unchanged |
| E-rule | E.2 SUM-derived substrate vocab | unchanged |
| **Observable corpus** | **ALL 5 lanthanide isoclinic pairs (3 inside AM-GM band)** | **EXTREME-SPREAD pairs ONLY (|A| ratio > 5x)** |
| **Operative vocab gates** | **full 5-element vocab incl. 0.8536, 1.0 (in band)** | **ONLY the OUT-OF-BAND vocab {0.2929, 0.5858, 0.7071}** |

The corrected configuration restricts BOTH the corpus (extreme-spread pairs only)
AND the operative vocab to the values that lie outside the AM-GM compression band.
This is the audit's "non-compressed observable" recommendation made concrete.

### 2.1 Extreme-spread definition (LOCKED before data)

A pair is **extreme-spread** iff its |A| ratio `max(|A1|,|A2|)/min(|A1|,|A2|) >= 5.0`.
At ratio k=5 the gm/am = `2*sqrt(5)/6 = 0.745`; the AM-GM compression band (the
N6 trivial-cluster region where >80% of random ratios land) is gm/am >= 0.943,
which corresponds to k <= ~1.9. So k >= 5 puts gm/am <= 0.745, decisively outside
the compression band. The k>=5 threshold is locked here, BEFORE data.

The out-of-band cipher vocab values reachable at k>=5 are:
- 0.7071 (cos45) — required k ~ 5.83
- 0.5858 (1/(1+sin45)) — required k ~ 9.55
- 0.2929 (1-sin45) — required k ~ 45.6
The in-band values 0.8536 (k~2.95) and 1.0 (k=1) are EXCLUDED from V2's operative
gate set — V2 only credits matches at {0.2929, 0.5858, 0.7071}.

### 2.2 Extreme-spread pair corpus (LOCKED before data)

The candidate extreme-spread isoclinic mirror pairs, scanned across lanthanide
4fn<->4f(14-n) and cross-series f7 mirror axes:
- **Ce-Yb** (4f1 <-> 4f13): the f1<->f13 extreme of the 24-cell isoclinic structure.
- **Gd-Am** (4f7 <-> 5f7): the f7 half-fill cross-series mirror axis.
- **Pr-Tm** (4f2 <-> 4f12): candidate; included only if measured |A| ratio >= 5.
- Plus any actinide f1<->f13 analog with measured data (Pa4+ 5f1 <-> No 5f13;
  included only if both |A| values exist in the cited sources).

Whether each candidate IS extreme-spread is DATA-DEPENDENT and determined AFTER
the data pull by the locked k>=5 rule — but the candidate list and the rule are
locked NOW. A pair that fails the k>=5 cut is reported and EXCLUDED from the
extreme-spread corpus (it does not silently move into an in-band gate).

## 3. Pre-registered predictions (LOCKED before data pull)

### P1-V2 — extreme-spread vertex matches
Every pair that qualifies as extreme-spread (k>=5) matches one of the OUT-OF-BAND
cipher vocab values {0.2929, 0.5858, 0.7071} within **+/-2%**. (Tightened from the
original +/-5%: extreme-spread pairs escape compression, so a tighter tolerance is
the proper vertex-level test. The original Ce-Yb 0.44% and Gd-Am 1.04% both clear
+/-2%.) P1-V2 passes iff **all** extreme-spread pairs hit within +/-2%.

### P2-V2 — beat the AM-GM trivial baseline (THE MANDATORY NULL)
For each extreme-spread pair, the probability that a RANDOM log-uniform |A| ratio
in the SAME extreme-spread band [5, 100] produces a gm/am within +/-2% of ANY
out-of-band cipher vocab value {0.2929, 0.5858, 0.7071} must be computed (the
AM-GM trivial baseline RESTRICTED to the extreme-spread band). P2-V2 passes iff
the observed per-pair match is individually low-probability (per-pair p < 0.10)
AND the joint probability of all extreme-spread pairs matching is < 0.01.
This is the mandatory AM-GM-trivial-baseline gate per
`[[am-gm-compression-methodology-2026-05-21]]`.

### P3-V2 — K-discrimination at extreme-spread vertices
The K=3 Tribonacci out-of-band vocab {0.2929, 0.5858, 0.7071} must beat the K=2
Fibonacci and K=5 Pentanacci out-of-band vocab subsets at the extreme-spread
pairs (more extreme-spread hits for K=3).

### P4-V2 — no corpus-level over-claim (honesty gate)
V2 explicitly does NOT claim corpus-level validation. P4-V2 is a reporting
discipline check: the verdict text must state plainly whether the signal is
(a) genuine at extreme-spread vertices only, or (b) absent even there. If only
n=1-2 extreme-spread pairs qualify, the verdict CANNOT be VALIDATED regardless of
match quality — a 2-point signal is reported as a vertex-level anchor pair, not a
corpus validation. This is locked to prevent the original's §8.1 "best-case
reading" from being over-read.

## 4. Construction-equality nulls (LOCKED)

- **N1 — AM-GM trivial baseline, extreme-spread-restricted (THE CRITICAL NULL)**:
  100,000 trials; |A| ratio drawn log-uniform from [5, 100] (the extreme-spread
  band); fraction of random ratios whose gm/am lands within +/-2% of any
  out-of-band cipher vocab value. Cipher's extreme-spread pairs must individually
  sit in the low-probability tail. This is the V2 incarnation of the parent's N6.
- **N2 — full-band AM-GM baseline (reproduction)**: re-run the parent's N6 on
  [0.5, 2.0] to confirm the ~90.9% trivial rate reproduces (harness consistency).
- **N3 — random out-of-band 3-vocab**: 100,000 trials; random 3-element vocab
  drawn uniform from the out-of-band gm/am sub-range (0, 0.85); cipher's specific
  {0.2929, 0.5858, 0.7071} must beat random 3-vocabs.
- **N4 — alternative K-cycle out-of-band vocab**: K=2 Fibonacci and K=5 Pentanacci
  out-of-band vocab subsets vs K=3 Tribonacci.
- **N5 — Bleaney g_J x <r^-3> baseline**: Bleaney-predicted gm/am per extreme-spread
  pair; cipher must add content beyond Bleaney at the extreme-spread vertices.
- **N6 — bootstrap on literature |A| uncertainty**: Gaussian sigma per cited |A|
  uncertainty; fraction of bootstrap samples keeping each pair extreme-spread AND
  within +/-2% of cipher vocab (robustness of the anchors).

## 5. LOCKED verdict gates

- **VALIDATED**: P1-V2 + P2-V2 + P3-V2 pass AND >= 3 extreme-spread pairs qualify
  (n>=3 required so the signal is not a 2-point curiosity) AND N1 joint p<0.01.
- **INTERMEDIATE**: P1-V2 + P2-V2 pass but only n=2 extreme-spread pairs qualify
  (genuine vertex-level anchors, but corpus too small for VALIDATED).
- **ANTI_DIRECTION**: extreme-spread pairs do NOT hit out-of-band cipher vocab
  (the original's "genuine signal" does not survive the tightened +/-2% / proper
  restricted null).
- **HONEST_NEG**: extreme-spread pairs match cipher vocab but NOT above the
  extreme-spread-restricted AM-GM baseline (N1) — even the escape-compression
  signal is trivial-baseline-degenerate.

**Verdict-change question (reported explicitly):** does restricting to
extreme-spread vertices with the AM-GM trivial baseline as the mandatory null
change the verdict relative to the original corpus-level INTERMEDIATE? And: does
F-DUAL-PLACEMENT-GM-AM beat the AM-GM trivial baseline at extreme-spread vertices?

## 6. Data sources (cite source + version)

- Stone, N.J. 2005. At. Data Nucl. Data Tables 90: 75-176. (nuclear moments).
- Childs, W.J. 1992. Phys. Rep. 211: 113. (lanthanide free-atom HFS A review).
- Carnall, W.T., Crosswhite, H., Crosswhite, H.M. 1977. ANL-78-XX-95. (LaF3 host).
- Edelstein, N. 1971. (actinide ground-state HFS).
- Conway, J.G. 1964. Phys. Rev. 136: A1366. (actinide HFS A).
- Bleaney, B. 1972. J. Magn. Reson. 8: 91. (Bleaney g_J baseline).
- Abragam, A. & Bleaney, B. 1970. EPR of Transition Ions. (free-ion A,B).
- Freeman, A.J. & Watson, R.E. 1962. Phys. Rev. 127: 2058. (<r^-3>_4f).

The |A| values reuse the LOCKED corpus already in
`test_f_dual_placement_gm_am_lanthanide_2026-05-21.md` §3 (same Stone 2005 /
Childs 1992 / Carnall-Crosswhite 1977 / Edelstein 1971 / Conway 1964 data),
unchanged — only the observable scope (extreme-spread restriction) changes.

## 7. Discipline anchors

- `[Test Description First]`: this brief IS the pre-registration; locked BEFORE
  the V2 script runs; k>=5 extreme-spread rule, +/-2% tolerance, out-of-band
  vocab gate set, and verdict gates all fixed pre-data.
- `[Let the Data Speak]`: outcome-agnostic; ANTI_DIRECTION (anchors do not survive
  the tighter tolerance / proper null) is a fully acceptable result.
- `[Take the Time to Get It Right]`: the AM-GM trivial baseline is designed AS the
  mandatory null per the locked methodology — not an afterthought.
- `[[am-gm-compression-methodology-2026-05-21]]`: the load-bearing constraint —
  ~90% trivial-baseline catch; gates restricted to OUT-OF-BAND vocab; non-trivial
  pair subset (|A| ratio > 5x).
- `[[feedback_cipher_no_corrections]]`: no retrofit; Component-2 re-pass.
- `[[vertex-level-vs-class-level]]`: per-pair VERTEX-LEVEL; no class-level claim.
- `[[reading-mode-domain-discipline]]`: re-pass on a flagged observable.

## 8. Cross-references

- `external_research/test_f_dual_placement_gm_am_lanthanide_2026-05-21.md` — parent (INTERMEDIATE)
- `external_research/compass_audit_batch1_2026-05-21.md` — row 9, AM-GM compression flag
- `cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` — A2 apex-overlay, E AM-GM diagnostic
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` — 24-cell isoclinic +/-45 geometry

## Status

PRE-REGISTERED 2026-05-22. LOCKED before execution of
`scripts/f_dual_placement_gm_am_lanthanide_v2.py`.
