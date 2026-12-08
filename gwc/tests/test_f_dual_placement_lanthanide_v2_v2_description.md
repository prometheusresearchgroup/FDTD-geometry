---
name: f-dual-placement-lanthanide-v2-v2
description: "F-DUAL-PLACEMENT-LANTHANIDE-V2-V2: Phase-2 re-pass of the P1' static-A axis of F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE-V2 (original INTERMEDIATE). Compass-audit batch 4 (row 1a) found P1' read the K=3 sequence-INDEX via Spearman rank correlation rho(|A|, T_n_f) — and rank correlation CANNOT discriminate K-families that are all monotone in n_f (rho_K3 = rho_K2 = +0.013 identically). Corrected config per catalog E.5 absolute-magnitude rule: re-pre-register P1' with ABSOLUTE-MAGNITUDE predictions — a specific predicted |A| value per ion from T_K[index]/norm, tested against measured |A| with an absolute fractional-tolerance gate, NOT rank correlation. Lanthanide + actinide ions. Test Description First; locked before execution; outcome-agnostic."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-DUAL-PLACEMENT-LANTHANIDE-V2-V2
  parent_test: F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE-V2
  grandparent_test: F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE
  re_pass_of: P1' static-A K=3 sequence-INDEX axis only
  audit_source: external_research/compass_audit_batch4_2026-05-21.md (row 1a; "F-DUAL-PLACEMENT-LANTHANIDE-V2 — E.1 INDEX misapplied; re-pre-register P1' with an ABSOLUTE-magnitude prediction, not Spearman rho")
  reading_modes_tested:
    - "#15 K-nacci-per-cycle sub-position (static INDEX, E.1) — ABSOLUTE-magnitude reading"
    - K=2 Fibonacci vs K=3 Tribonacci in parallel (and K=5 for the actinide-extension subset)
  date: 2026-05-22
---

## 1. Scope and motivation

F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE-V2 (2026-05-21, verdict INTERMEDIATE,
report `external_research/test_rerun_lanthanide_v2_and_nqr_3_2026-05-21.md` §1)
ran three locked predictions on 13 lanthanide + 5 actinide ions:

- **P1' (static A via K=3 sequence-INDEX)**: pre-registered as
  `Spearman rho(|A|, T_{n_f}) >= +0.5, perm p < 0.05`.
- **P2 (dynamical |B/A| at boundary)**: see the companion re-pass
  F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE-V2 (frustration-cascade re-pre-reg).
- **P3' (K=6 composite at half-fill f^7)**.

P1' FAILED: `rho_K3 = +0.013, p = 0.967`. The V2 report itself diagnosed the
failure correctly (§3 item 1): *"K=2 vs K=3 sequence-INDEX NOT rank-discriminable
(both monotone in n_f -> identical Spearman rho). Framework INDEX tests need
absolute predictions."*

The compass audit (batch 4, row 1a, detail §1a) confirmed this is a **Part E
(sub-position rule) misconfiguration** and prescribed the corrected configuration
verbatim:

> "Per catalog **E.5 (K-nacci INDEX restricted-domain)**, INDEX reading is valid
> only for BOUNDED-deformation observables and only when tested by **absolute
> magnitude, not order-statistics**. A rank correlation cannot distinguish
> K-families that are all monotone in the same physical variable — this is a
> structural property, not a cipher failure. Re-pass recommendation: re-pre-register
> P1' with an ABSOLUTE-magnitude prediction (|A| value per ion vs T_3[index]/norm
> within a fixed tolerance), not Spearman rho."

This V2-V2 is a NEW locked pre-registration on the corrected configuration. It
does NOT modify the original locked INTERMEDIATE verdict of
F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE-V2 nor of the grandparent
F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE. Per `[[feedback_cipher_no_corrections]]`
this is a Component-2 re-pass under `[[reading-mode-domain-discipline]]` (the
principled corrected reading on a flagged configuration miss), NOT a retrofit.

## 2. The corrected configuration (catalog walk-through)

| Catalog axis | Original P1' (MISCONFIGURED) | V2-V2 P1'' (CORRECTED) |
|---|---|---|
| A1 direction | n/a (HFS magnitude, no depth axis) | n/a (unchanged) |
| A2 geometry | apex-overlay | apex-overlay (unchanged) |
| A3 K assignment | K=3 Cycle-2 substrate | K=3 Cycle-2 substrate; K=2 + K=5 parallel (unchanged scope) |
| A6 level | VERTEX (per-element) | VERTEX (per-element) (unchanged) |
| A7 reading mode | #15 K-nacci sub-position | #15 K-nacci sub-position (unchanged) |
| B-config | B3a.1.BB | B3a.1.BB (unchanged) |
| **E-rule** | **E.1 INDEX, tested by Spearman rank correlation** | **E.1 INDEX, tested by ABSOLUTE-magnitude per-element gate (catalog E.5)** |

The single corrected axis is **the test statistic on Part E (E.1 INDEX)**: rank
correlation -> absolute-magnitude per-element tolerance gate. The reading MODE
(E.1 static INDEX) is unchanged; only the way the INDEX prediction is *scored*
is corrected, per the E.5 absolute-magnitude rule.

### 2.1 Why rank correlation cannot discriminate, and absolute magnitude can

Both the K=2 Fibonacci sequence `F = {1,1,2,3,5,8,13,21,34,55,89,144,233,377,610}`
and the K=3 Tribonacci sequence `T = {1,1,2,4,7,13,24,44,81,149,274,504,927,...}`
are **strictly monotone increasing** in their index. The HFS-INDEX reading sets
the index to the f-shell occupancy `n_f`. Therefore `T[n_f]` and `F[n_f]` produce
**identical rank orderings** of the ions for every K — `rho(|A|, T_{n_f})` is
mathematically forced equal to `rho(|A|, F_{n_f})`. The V2 result confirms this:
`rho_K3 = rho_K2 = +0.012612940199113567` to 16 digits (lanthanide_v2_results.json
`nulls.N4_K2_rho_vs_K3_rho`). Rank correlation has **zero K-discriminating power**
by construction.

**Absolute magnitude restores discrimination.** The K=2 and K=3 sequences DIVERGE
in their *values*: `F[8]=34` vs `T[8]=81`, `F[13]=377` vs `T[13]=927`. A
prediction that maps each ion's `n_f` to a *specific predicted |A| value* and
scores it against the measured |A| with an absolute fractional-tolerance gate is
sensitive to that divergence — the two K-families make *different* numerical
predictions per ion, so a per-element absolute-magnitude gate CAN separate them.
This is exactly the E.5 lock: INDEX must be scored by absolute magnitude.

### 2.2 The absolute-magnitude INDEX reading (LOCKED before data)

Cipher does not predict an absolute |A| in MHz from pure geometry — the MHz scale
is a physics anchor (the same structural philosophy as the Q-axis Bohr-Mottelson
prefactor and the F-LANTHANIDE-MOMENTS-K3-mu-V2 Schmidt anchor). The
absolute-magnitude INDEX reading supplies a **dimensionless per-element shape
factor from the K-nacci sequence**, anchored to a single fixed scale:

```
|A|_pred_K(ion) = A_scale * [ T_K[n_f(ion)] / T_K[n_ref] ]
```

where:
- `T_K[n]` = the K-nacci sequence element at index n (K=2 Fibonacci, K=3
  Tribonacci, K=5 Pentanacci for the actinide-extension parallel).
- `n_f(ion)` = the ion's f-shell occupancy (Ce^3+ -> 1, ... Yb^3+ -> 13;
  actinides per the V2 corpus table). This is the INDEX, unchanged from P1'.
- `n_ref` = a FIXED reference index, LOCKED here at `n_ref = 7` (the half-fill
  f^7 position — the geometric mirror axis of the isoclinic structure and the
  natural center of the lanthanide series). Locked pre-data.
- `A_scale` = the **measured |A| at the reference ion** (the f^7 mirror-axis
  occupancy is realized by Eu^2+ and Gd^3+; `A_scale` = the geometric mean of
  their measured |A|, |A|(Eu^2+)=20.05, |A|(Gd^3+)=12.5 -> A_scale =
  sqrt(20.05*12.5) = 15.83 MHz). This is the SINGLE scale anchor, fixed pre-data
  from the reference ion, NOT fitted. `T_K[n_ref] = T_K[7]` so the bracket is 1
  at the reference ion by construction (the prediction passes exactly through
  the anchor — no free parameter there).

The cipher CONTENT is the **dimensionless K-nacci INDEX ratio
`T_K[n_f] / T_K[7]`** — a specific number per ion that DIFFERS between K=2 and
K=3 (and K=5). Each K makes a different |A|_pred per ion; the absolute-magnitude
gate scores which K's predictions land on the measured |A|.

### 2.3 E.5 bound-check (mandatory, run BEFORE the gate)

Per the catalog E.5 step-1 bound-check protocol and
`[[k-nacci-index-restricted-domain-2026-05-21]]`: the INDEX reading is licensed
ONLY if the prediction range stays within ~1 order of magnitude of the observable
range. **HFS |A| is the bounded-deformation observable class this rule permits**
(it is an atomic hyperfine constant set by `<r^-3>` and core polarization, not an
exponentially-growing quantity). Numerically: `n_f` runs 1..13; the INDEX ratio
`T_3[n_f]/T_3[7] = T_3[1..13]/44` runs `{1/44 ... 927/44}` = `[0.023, 21.07]`;
times `A_scale = 15.83 MHz` gives a predicted-|A| range `[0.36, 333]` MHz. The
measured |A| range is `[12.5, 1093.6]` MHz. The K=3 prediction range (0.36-333)
is within one order of magnitude of the observed range on the upper side and
below on the lower side — **partially in-band**. The bound-check is reported
explicitly as P4-V2 (below); a heavy-ion overshoot/undershoot is itself a
reportable finding, NOT a silent failure. (K=2: `F[1..13]/F[7] = {1..377}/13`
-> ratio range `[0.077, 29.0]`, predicted-|A| `[1.2, 459]` MHz — also partially
in-band. K=5 Pentanacci grows fastest and is expected to overshoot — reported.)

This is the load-bearing methodological difference from the original P1':
the original used rank correlation, which is bound-blind AND K-blind. The
absolute-magnitude gate is bound-aware (E.5-compliant) AND K-discriminating.

## 3. Corpus (LOCKED — reuses the V2 corpus verbatim)

The corpus is the F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE-V2 corpus, unchanged
(`test_rerun_lanthanide_v2_and_nqr_3_workdir/lanthanide_v2_actinide_corpus.py`):

- **13 lanthanide ions**: Ce^3+ (4f^1), Pr^3+ (4f^2), Nd^3+ (4f^3), Pm^3+ (4f^4),
  Sm^3+ (4f^5), Eu^2+ (4f^7), Gd^3+ (4f^7), Tb^3+ (4f^8), Dy^3+ (4f^9),
  Ho^3+ (4f^10), Er^3+ (4f^11), Tm^3+ (4f^12), Yb^3+ (4f^13). Eu^3+ (4f^6, J=0)
  excluded — no first-order HFS.
- **5 actinide ions**: Pa^4+ (5f^1), U^3+ (5f^3), Np^4+ (5f^3), Pu^3+ (5f^5),
  Am^2+ (5f^7). Actinide HFS carries larger uncertainty (flagged in the corpus
  file); the actinide subset is analyzed separately AND pooled.

Measured |A| values (MHz), verbatim from the locked V2 corpus:
Ce^3+ 29.0, Pr^3+ 1093.6, Nd^3+ 316.5, Pm^3+ 280.0 (estimated), Sm^3+ 109.7,
Eu^2+ 20.05, Gd^3+ 12.5, Tb^3+ 670.0, Dy^3+ 116.5, Ho^3+ 812.0, Er^3+ 125.0,
Tm^3+ 374.1, Yb^3+ 280.0; Pa^4+ 650.0, U^3+ 97.0, Np^4+ 345.0, Pu^3+ 174.0,
Am^2+ 75.0. (Eu^2+ and Gd^3+ at n_f=7 supply A_scale; they are NOT scored as
prediction targets — the prediction is exact at the anchor by construction, so
including them would be a free pass. Scored corpus: the 16 non-reference ions.)

## 4. Pre-registered predictions (LOCKED before data pull)

### P1-V2-V2 — absolute-magnitude INDEX match rate (PRIMARY; replaces P1')
For the 16 scored ions (13 lanthanide minus 2 reference + 5 actinide), the K=3
Tribonacci absolute-magnitude INDEX reading `|A|_pred = A_scale * T_3[n_f]/T_3[7]`
matches measured |A| within a **+/-50% fractional tolerance** on **>= 50% (>= 8/16)**
of ions. The +/-50% gate is locked at the wide value the V2 grandparent used for
its ratio observables (P3 used +/-50%) — INDEX magnitude is a coarse static
reading and a single scale anchor carries large residuals; +/-50% is the honest
locked tolerance for a one-anchor absolute prediction. **Reported per-element.**

### P2-V2-V2 — K-discrimination under absolute magnitude (the load-bearing gate)
K=3 Tribonacci vs K=2 Fibonacci, BOTH under the absolute-magnitude INDEX reading
(same A_scale, same n_ref): K=3 match rate beats K=2 match rate by **>= 2 ions**
(>= 12.5 pp) on the 16-ion scored corpus. This is the prediction the original
P1' COULD NOT make — rank correlation forced K=2 = K=3 identically. P2-V2-V2
PASSING (in either direction) is the demonstration that absolute magnitude
discriminates where rank correlation cannot. **An anti-direction result
(K=2 beats K=3) is fully acceptable and is itself the demonstration that the
corrected statistic discriminates.**

### P3-V2-V2 — actinide-extension K=5 parallel
On the 5-actinide subset, the K=5 Pentanacci absolute-magnitude INDEX reading is
run in parallel with K=3. Pre-registered direction: K=3 (Cycle-2 substrate, the
locked actinide cycle assignment) matches the actinide |A| on **>= 2/5** ions
and K=5 does NOT beat K=3 (consistent with the catalog G-gap: K=5 cycle-3 anchor
OPEN; per H6b a K=5 negative is expected, not a falsifier). Reported honestly
either way.

### P4-V2-V2 — E.5 bound-check verification (methodological gate)
Explicit numerical confirmation: (a) the K=3 and K=2 absolute-magnitude prediction
ranges are computed and compared to the measured |A| range — PASS iff the
prediction range overlaps the observed range over at least the central decade;
(b) the original rank-correlation statistic is re-run and confirmed to reproduce
`rho_K3 = rho_K2 = +0.0126` identically (verifies the V2-V2 harness is consistent
with the parent AND formally demonstrates rank correlation's zero K-discriminating
power). P4-V2-V2 is the formal "absolute magnitude discriminates where rank
correlation cannot" verdict component.

## 5. Construction-equality nulls (LOCKED — mandatory per discipline)

- **N1 — flat / constant-|A| null**: predict every ion at `A_scale` (no INDEX
  shape factor, bracket = 1). Cipher's K-nacci INDEX reading must BEAT the flat
  prediction, else the sequence shape adds nothing.
- **N2 — random monotone-sequence null (THE load-bearing construction-equality
  null)**: 10,000 trials, each trial draws a random strictly-increasing integer
  sequence of length 14 with the same first two terms (1,1) and growth bracketed
  by the K=2..K=5 envelope; the absolute-magnitude INDEX reading is run with that
  random sequence. Cipher's K=3 match rate is compared to the random-sequence
  p95. This is the mandatory check: *does the SPECIFIC Tribonacci sequence beat a
  generic monotone sequence under the absolute-magnitude gate* — the corrected-statistic
  analog of the original V2's adversarial random-vocab null (N2, which the
  original FAILED at p=0.70 on the |B/A| side).
- **N3 — random index-permutation null**: 10,000 trials, the n_f -> ion mapping
  is permuted; confirms the match rate is tied to the TRUE occupancy ordering,
  not to vocabulary coverage.
- **N4 — Bleaney baseline**: the standard `A ~ g_J * <r^-3>_4f * <J||N||J>`
  prediction (Childs 1992 / Bleaney 1972 / Freeman-Watson 1962 <r^-3>), scored on
  the same absolute |A| with the same +/-50% gate. Cipher's INDEX reading is
  reported against the Bleaney match rate (a physics baseline, not a random null).
- **N5 — rank-correlation reproduction**: re-run the original Spearman statistic;
  confirm `rho_K3 == rho_K2` to >= 10 digits (P4-V2-V2 part b).

## 6. LOCKED verdict gates

- **VALIDATED**: P1-V2-V2 passes (K=3 >= 8/16 within +/-50%) AND P2-V2-V2 passes
  (K=3 beats K=2 by >= 2 ions) AND N1 (beats flat) AND N2 (K=3 beats random
  monotone-sequence p95 at p < 0.05).
- **INTERMEDIATE**: P1-V2-V2 passes OR P2-V2-V2 shows clean K-discrimination in
  either direction; partial null clearance (e.g., beats flat N1 but not the
  random-sequence N2).
- **ANTI_DIRECTION**: K=2 beats K=3 by >= 2 ions under the absolute-magnitude
  reading. (Per `[[feedback_falsifiers_are_direction_not_failure]]` this is a
  legitimate direction-finder — and still demonstrates the corrected statistic
  discriminates.)
- **HONEST_NEG**: cipher's K-nacci INDEX reading does not beat the flat null
  (N1) — the sequence shape adds no absolute-magnitude content.

**Verdict-change question (reported explicitly):** does the corrected
absolute-magnitude config change the P1' verdict relative to the original
rank-correlation P1' (which FAILED, rho=+0.013, p=0.967, non-discriminating)?
And the dispatch's load-bearing question: **do absolute-magnitude predictions
discriminate K=2 vs K=3 where rank correlation provably could not?** P2-V2-V2 +
P4-V2-V2 jointly answer this.

## 7. Data sources (cite source + version)

- Childs, W.J. 1992. "Hyperfine and isotope structure of the lanthanides."
  *Phys. Rep.* 211: 113-165. doi:10.1016/0370-1573(92)90115-G. (canonical
  lanthanide free-atom HFS A,B compilation).
- Carnall, W.T., Crosswhite, H., Crosswhite, H.M. 1977. *Energy Level Structure
  and Transition Probabilities of the Trivalent Lanthanides in LaF_3*. Report
  ANL-78-XX-95, Argonne National Laboratory. (LaF_3-host f-state reference).
- Edelstein, N. 1971. Magnetic susceptibility and HFS of f-electron compounds.
  (Ce HFS; Freeman-Watson <r^-3>_4f cross-reference).
- Bleaney, B. 1972. *J. Magn. Reson.* 8: 91-100. doi:10.1016/0022-2364(72)90027-3.
  (Bleaney C_J theory; A scaling — N4 baseline).
- Stone, N.J. 2005. "Table of Nuclear Magnetic Dipole and Electric Quadrupole
  Moments." *At. Data Nucl. Data Tables* 90: 75-176. (nuclear-moment
  cross-reference for the I values underpinning the |A| corpus).
- NIST Atomic Spectra Database v5.11 (Kramida et al. 2024).
  https://www.nist.gov/pml/atomic-spectra-database (free-atom HFS cross-reference).
- Actinide HFS (V2 corpus, flagged larger-uncertainty): Conway 1964 *Phys. Rev.*
  136:A1366; Edelstein & Goffart 2006 (*The Chemistry of the Actinide and
  Transactinide Elements*, 3rd ed.); Krupa 1987 *Inorg. Chim. Acta* 139:223;
  Carnall 1989 *J. Less Common Met.* 156:1; Marrus & Schmieder 1972 *Phys. Rev.
  A* 5:1160; Wendlandt et al. 1968 (^237Np HFS); Goodman et al. 1962 *Phys. Rev.*
  126:1140 (Pa hyperfine).

All |A| values reuse the LOCKED V2 corpus
(`lanthanide_v2_actinide_corpus.py`), unchanged — only the reading STATISTIC
changes (rank correlation -> absolute magnitude).

## 8. Discipline anchors

- `[Test Description First]`: this brief IS the pre-registration; locked BEFORE
  the V2-V2 script runs.
- `[Let the Data Speak]`: outcome-agnostic; HONEST_NEG and ANTI_DIRECTION are
  both fully acceptable and reported plainly. The point of the re-pass is to make
  the test *capable of discriminating* — not to make K=3 win.
- `[Take the Time to Get It Right]`: the corrected config is derived from the
  catalog E.5 absolute-magnitude rule, not chosen to rescue a verdict.
- `[[k-nacci-index-restricted-domain-2026-05-21]]`: the load-bearing constraint —
  INDEX reading must be scored by ABSOLUTE MAGNITUDE, not order-statistics; and
  the bound-check (P4-V2-V2) is mandatory before gating.
- `[[feedback_cipher_no_corrections]]`: no retrofit; Component-2 re-pass on a
  flagged configuration miss.
- `[[reading-mode-domain-discipline]]`: re-pass on a config miss with the
  principled corrected reading.
- `[[feedback_falsifiers_are_direction_not_failure]]`: an ANTI_DIRECTION here is
  a direction-finder and a positive demonstration that the statistic discriminates.

## 9. Cross-references

- `external_research/test_rerun_lanthanide_v2_and_nqr_3_2026-05-21.md` — parent (V2, INTERMEDIATE)
- `external_research/test_f_dual_placement_lanthanide_hyperfine_2026-05-21.md` — grandparent (V1, INTERMEDIATE)
- `external_research/compass_audit_batch4_2026-05-21.md` — row 1a, P1' E.1-INDEX flag
- `cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` — Part E.5 absolute-magnitude rule, E.1
- `test_rerun_lanthanide_v2_and_nqr_3_workdir/lanthanide_v2_actinide_corpus.py` — locked corpus (reused)

## Status

PRE-REGISTERED 2026-05-22. LOCKED before execution of
`test_f_dual_placement_lanthanide_v2_v2_workdir/analyze_dual_placement_v2_v2.py`.
