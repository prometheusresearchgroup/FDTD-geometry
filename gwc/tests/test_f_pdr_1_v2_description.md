---
name: f-pdr-1-v2
description: "F-PDR-1-V2: Phase-2 re-pass of F-PDR-1 under the cycle-2/3 boundary-anchored configuration. F-PDR-1 (locked HONEST_NEG) treated cipher's {5,7,9,11,13} frustration cascade as a WHOLE-CORPUS value-level predictor of PDR mode counts and failed (5/34). The finding_pdr_1_followup diagnostic found cipher's signal is a BOUNDARY phenomenon: the cascade reads cleanly only AT the cycle-2/3 boundary (Z≥74, 5/7 at ±1, 7/7 at ±2, p<0.01) and fails at value-level mid-mass (0/22 at Z=42-70). V2 pre-registers the cascade as a cycle-2/3 boundary-anchored reading on an INDEPENDENT corpus (Pb-region nuclei NOT in F-PDR-1's 34) + a separate mid-mass control. NEW test, NEW locked pre-reg. Original F-PDR-1 locked verdict (HONEST_NEG) STANDS unmodified."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-PDR-1-V2
  parent_test: F-PDR-1 (locked HONEST_NEG; verdict NOT modified)
  reading_modes_tested:
    - cycle-2/3 boundary structural anchor (catalog C1.3, AT-boundary)
    - frustration cascade {5,7,9,11,13} (catalog A7 mode #12)
  date: 2026-05-21
---

## Scope and motivation

Phase-2 re-pass, NOT re-litigation. F-PDR-1's locked verdict (HONEST_NEG on P1/P3/P4 +
INTERMEDIATE P2 + ANTI_DIRECTION) STANDS. The 2026-05-21 compass audit (batch 1 §5) flagged
F-PDR-1: the frustration cascade was applied as a WHOLE-CORPUS value-level predictor of PDR
mode counts, but PDR mode count is mid-mass-dominated by continuous level-density physics
(Tonchev neutron-skin oscillation), and cipher's discrete cascade sits at the LOW end of the
observed mid-mass range.

The follow-up diagnostic (`finding_pdr_1_followup_diagnostic_2026-05-21.md`) ran 4 paths and
found Path 4 dominant: cipher's cascade is a **cycle-2/3 BOUNDARY phenomenon at Z=74-92**.
On the F-PDR-1 corpus the cascade hit 0/22 at Z=42-70 and 5/7 (±1) / 7/7 (±2) at Z≥74; the
mode-count drop from Z=42-66 (mean 16.52) to Z=74-92 (mean 12.57) was significant at
p=0.0025. This mirrors F-TRANSITION-MIXED-K (cycle-1/2 boundary, Z=26-30) and F-IRON-PEAK
(cycle-1/2 substrate, Z=28).

The diagnostic explicitly warned: locking on F-PDR-1's original 34 nuclei would be post-hoc.
V2 therefore pre-registers on an **INDEPENDENT corpus** — Pb-region and boundary-flank nuclei
NOT in F-PDR-1's 34 — plus a clearly-separated mid-mass control set, BEFORE data access.

## Catalog-derived configuration

| Axis | Setting | Source |
|---|---|---|
| A1 Direction | expansive (mode count is bandwidth-native, count observable) | catalog A1 |
| A2 Geometry | apex-overlay | catalog A2 |
| A3 K-assignment | K=3 Cycle 2 / cycle-2/3 boundary; frustration cascade | catalog A3 |
| A6 Vertex-level | per-nucleus mode count, NOT class-averaged | catalog A6 |
| A7 Reading mode | #12 frustration cascade {5,7,9,11,13} | catalog A7 |
| C-staging | C1.3 cycle boundary identification → AT-boundary anchor | catalog C1.3 |

**The corrected config**: cipher reads the frustration cascade ONLY at the cycle-2/3
boundary (Z=74-92), NOT corpus-wide at value-level. The cascade values operative at the
boundary: {11} for A∈[180,220), {13} for A≥220 — the heavy end of the cascade. The
mid-mass region (Z=40-70) is explicitly OUT of cipher's reading domain for this observable
(level-density-dominated). This is the boundary-anchored reading, locked before data.

## Independent corpus (locked BEFORE data access)

NRF / γ-spectroscopy mode-resolved PDR data for nuclei NOT in F-PDR-1's 34. Boundary set
(Z≥74) targets per the diagnostic's F-PDR-2 proposal; mid-mass control set is clearly
separated.

**Boundary set (Z≥74, cycle-2/3 boundary region):** Pt-194, Pt-196, Hf-178, Hf-180,
Bi-209, Ra-226, Cm-244, Pa-231, plus replicate Pb-region NRF (Pb-207). Target n≥9.

**Mid-mass control set (Z=40-70, OUT of cipher's domain):** new nuclei / references not in
F-PDR-1 — e.g. Zr-94, Mo-95/97, Cd-112/114, Sn-118/122, Xe-124/126, Sm-148, Gd-152,
Er-166/168. Target n≥10.

All values from published mode-resolved NRF tabulations (Tonchev 2017, Savran-Aumann-Zilges
2013 review, ENSDF NRF lines), cited per-nucleus.

## Pre-registered predictions (LOCKED)

### P1 — boundary cascade hit rate (Z≥74)

Cipher cascade {11 for A∈[180,220), 13 for A≥220; for Z=74-79, A<180 → {11} per the
diagnostic's W-184/Os-192 pattern}. Boundary-set PDR mode counts hit within ±2 of the
cipher cascade prediction at rate ≥ 70%.

**P1 (LOCKED): boundary-set ±2 hit rate ≥ 70%.**

### P2 — boundary step

The mean mode count of the mid-mass control set (Z=40-70) exceeds the mean of the
boundary set (Z≥74) by ≥ 3 modes (the cycle-2/3 boundary STEP).

**P2 (LOCKED): mean(mid-mass) − mean(boundary) ≥ 3.0 modes.**

### P3 — mid-mass control fails (domain discipline)

The mid-mass control set fails the cipher cascade at ±1 hit rate ≤ 15% — confirming cipher
does NOT read mid-mass mode counts at value-level (boundary-discipline: the cascade is a
boundary-only reading).

**P3 (LOCKED): mid-mass control ±1 hit rate ≤ 15%.**

### P4 — construction-equality permutation

Random-shuffle permutation: shuffle mode counts across the combined corpus, recompute the
boundary-set ±2 hit rate. Cipher's boundary hit rate beats the shuffled null at p<0.01.

**P4 (LOCKED): boundary ±2 hit rate beats random-shuffle null at p<0.01 (100k trials).**

## LOCKED verdict criteria

- **VALIDATED**: P1 + P2 + P3 + P4 all PASS → cycle-2/3 boundary anchor confirmed on
  independent data.
- **INTERMEDIATE**: P2 + P3 PASS (boundary step + domain discipline hold) but P1 partial
  (boundary value-level hits 50-70%) or P4 partial (p<0.05 not p<0.01).
- **STILL-FAIL / HONEST_NEG**: P1 fails (<50%) — the Z≥74 hit pattern was corpus-specific
  to F-PDR-1's 34 and does not generalize.
- **ANTI_DIRECTION**: P2 reversed (boundary mode count HIGHER than mid-mass).

## Construction-equality nulls

- **N1 — alternative K-nacci cascades at the boundary**: does cipher's {11,13} for A≥180
  beat K=2 Fibonacci / K=5 Pentanacci / K=8 Octanacci heavy-end values?
- **N2 — standard nuclear-structure baseline**: Tonchev/Savran neutron-skin systematics
  at the Pb region.
- **N3 — bracket vs substrate-anchor**: F-TRANSITION-MIXED-K used bracketing, F-IRON-PEAK
  used substrate-anchor; adjudicate which form the cycle-2/3 boundary takes here.
- **N4 — random Z-boundary window**: shuffle WHICH Z-band is the "boundary"; the Z≥74
  band must be preferentially selected.

## Method

1. Compile the independent corpus (boundary + mid-mass control) from published NRF
   tabulations, cited per nucleus. Nuclei NOT in F-PDR-1's 34.
2. Apply the LOCKED boundary cascade {11, 13} before scoring.
3. Score P1 (±2 boundary hit), P2 (step), P3 (mid-mass ±1 hit), P4 (permutation).
4. N1-N4 construction-equality nulls.
5. Document at `external_research/test_f_pdr_1_v2_2026-05-21.md`.

## Discipline anchors

- `[Test Description First]`: this brief IS the V2 pre-registration.
- `[Let the Data Speak]`: outcome-agnostic.
- `[[feedback_cipher_no_corrections]]`: boundary cascade {11,13} is the diagnostic's
  pre-data prediction; not retrofitted.
- INDEPENDENT corpus per the diagnostic's explicit warning against post-hoc locking on
  F-PDR-1's 34 nuclei.
- Original F-PDR-1 locked verdict (HONEST_NEG) NOT modified.

## Cross-references

- `external_research/test_f_pdr_1_2026-05-21.md` (original, locked HONEST_NEG)
- `external_research/finding_pdr_1_followup_diagnostic_2026-05-21.md` (Path 4 cycle-2/3 boundary diagnosis)
- `external_research/compass_audit_batch1_2026-05-21.md` §5
- `external_research/test_f_transition_mixed_k_2026-05-21.md` (cycle-1/2 boundary exemplar)
- `[[cycle-boundary-anchor-pattern-2026-05-21]]`

## Status

PRE-REGISTERED 2026-05-21 (V2 re-pass; independent corpus + boundary cascade {11,13} locked)
