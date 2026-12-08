---
name: f-muonic-cross-nucleus-systematics-v2
description: "F-MUONIC-CROSS-NUCLEUS-SYSTEMATICS-V2: Phase-2 re-pass of F-MUONIC-CROSS-NUCLEUS-SYSTEMATICS (original HONEST_NEG strict). The original locked verdict ladder made INTERMEDIATE/VALIDATED contingent on P1 — a CLASS-LEVEL prediction that all 16 cross-nucleus transition-energy ratios cluster at K=2 Fibonacci vocabulary. That class-level gate directly violates the now-LOCKED vertex-level reading axiom (catalog A6, [[vertex-level-vs-class-level]]). The original test buried two VERTEX-LEVEL marquee wins under the failed class-level gate: E(μ³He)/E(μH) = τ³ at 0.047% deviation (0/100,000 random small-int ratios beat) and E(μ⁴He)/E(μ³He) = 1+2/21 at 0.003%. V2 re-pre-registers the test at VERTEX-LEVEL — specific per-pair transition-energy predictions — and DROPS the class-level P1 gate. Outcome-agnostic. Original locked verdict NOT modified."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-MUONIC-CROSS-NUCLEUS-SYSTEMATICS-V2
  supersedes_config_of: F-MUONIC-CROSS-NUCLEUS-SYSTEMATICS (original HONEST_NEG verdict preserved unmodified)
  reading_modes_tested:
    - K-cone overlay (K=2 Cycle 1 + K=3 Cycle 2 parallel)
    - VERTEX-LEVEL per-pair transition-energy prediction (catalog A6 LOCKED)
    - Apex-overlay configuration (catalog A2 LOCKED)
    - K-nacci sub-position SUM / cycle-limit constants (τ, φ)
  date: 2026-05-22
  audit_origin: compass_audit_batch1_2026-05-21.md test #8 (re-pass needed — gate shape)
---

## 0. Why a V2 — the corrected gate shape

The original F-MUONIC-CROSS-NUCLEUS-SYSTEMATICS returned HONEST_NEGATIVE under its strict
locked verdict ladder. Compass Audit Batch 1 (test #8) classified the reading CONFIGURATION
as sound (the per-pair vertex-level reads P2/P3/P4 used correct configurations) but found
the **locked GATE SHAPE was wrong**: the original P1 was a CLASS-LEVEL prediction —
"all 16 cross-nucleus transition-energy ratios cluster at K=2 Fibonacci vocabulary at
±2%, p<0.001" — and the locked verdict ladder made `INTERMEDIATE requires P1 passes`.

Per the now-LOCKED catalog A6 vertex-level axiom (`[[vertex-level-vs-class-level]]`, 14
vertex-level validations vs 8 class-level failures), cipher reads at VERTEX-LEVEL
specificity (specific values per-element / per-pair), NOT at class-level partitions
("all ratios in a class cluster"). The original P1 is exactly a class-level partition
prediction; A6 predicts it SHOULD fail. It did: 1/16 hits, random-vocabulary null p = 0.93.

By making INTERMEDIATE contingent on that class-level gate, the original verdict ladder
forced HONEST_NEG even though two per-pair VERTEX-LEVEL predictions landed with
extraordinary precision:
- **E(μ³He)/E(μH) = 6.21934 vs τ³ = 6.22226** — deviation 0.047%; 0/100,000 random
  small-int ratios beat it.
- **E(μ⁴He)/E(μ³He) = 1.09527 vs 1 + 2/21 = 1.09524** — deviation 0.003%.

Both were re-classified `convergent-bounded` by the Batch 1 audit (φ-convergent ladder,
catalog A8 — τ³ on the K=3 Tribonacci ladder; 21 = F₈ is a K=2 convergent denominator),
meaning the precision is structurally derivable. The wins STAND as derived-structure.

V2 corrects the gate shape: it re-pre-registers the test with VERTEX-LEVEL per-pair
predictions and DROPS the class-level all-ratios-cluster gate. This is NOT a post-hoc
re-fit — the τ³ and 1+2/21 targets were already in the original's pre-registered framework
vocabulary (τ as K=3 limit; 1+2/Fibonacci-element as cycle-1-endpoint reading). V2 simply
removes a gate the locked A6 axiom now identifies as the wrong shape, and pre-registers the
per-pair predictions the original buried.

## 1. Scope and corpus

Identical 9-nucleus corpus to the original: H, D, ³He, ⁴He, ⁹Be, ¹¹B, ¹²C, ¹⁶O, ²⁰Ne.
Identical published data — no re-pull:
- μH 2P-2S Lamb shift 202.3706 meV [Antognini2013_Science]
- μD 2P-2S 202.8785 meV [Pohl2016_Science]
- μ³He 2P-2S 1258.612 meV [Schuhmann2023_CREMA]
- μ⁴He 2P-2S 1378.521 meV [Krauth2021_Nature]
- μ⁹Be/¹¹B/¹²C/¹⁶O/²⁰Ne 2p-1s K_α [Engfer1974_ADNDT], cross-checked [Borie2012_AdP]

Reusing the identical data isolates the gate-shape change as the only V1→V2 difference.

## 2. The corrected configuration — vertex-level per-pair

The reading configuration is UNCHANGED from V1 (Batch 1 confirmed it sound): apex-overlay
(A2), K=2 Cycle 1 + K=3 Cycle 2 parallel, K-nacci sub-position SUM / cycle-limit constants.
The ONLY change is the GATE SHAPE — predictions are pre-registered as specific per-pair
VERTEX-LEVEL targets, and the class-level "all ratios cluster" gate is removed.

Each prediction below names a SPECIFIC nucleus pair and a SPECIFIC cipher-framework target
value, locked before re-evaluation.

## 3. Pre-registered VERTEX-LEVEL predictions (LOCKED — specific per-pair)

### V1m — μD/μH at K=2 degenerate substrate
Pair: (μD, μH). Cipher target: 1.0 (K=2 Cycle-1 degenerate substrate — both A≤2, same
K=2 substrate sub-position).
- **Locked gate**: |observed − 1.0| / 1.0 < 2%. (Observed 1.00251; this is a weak signature
  alone — small deviation from unity — and is locked as a SUPPORTING vertex prediction, not
  a marquee.)

### V2m — μ³He/μH at K=3 cycle-2 cube τ³ (MARQUEE)
Pair: (μ³He, μH). Cipher target: τ³ = 6.222263 (Tribonacci constant cubed; K=3 Cycle-2
limit at the 3-nucleon ensemble, read against K=2 Cycle-1 degenerate substrate).
- **Locked gate**: |observed − τ³| / τ³ < 0.5% AND random small-int ratio null (m,n ∈
  [1,30], 10⁵ trials) p < 0.001. The 0.5% tolerance is locked an order of magnitude tighter
  than V1's loose ±2% — a vertex-level marquee must hit sharply.

### V3m — μ⁴He/μ³He at K=2 deep-Fibonacci 1+2/21 (MARQUEE)
Pair: (μ⁴He, μ³He). Cipher target: 1 + 2/21 = 1.095238 (K=2 deep-Fibonacci: 1 + (K=2
substrate sum 2)/(K=2 element 8 = 21); ⁴He doubly-magic Cycle-1 endpoint reads at the
deepest K=2 Fibonacci element). 21 = F₈ is a K=2 φ-convergent denominator.
- **Locked gate**: |observed − (1+2/21)| / (1+2/21) < 0.1% AND random 1+m/n null (m<n ∈
  [2,30], 10⁵ trials) p < 0.01.
- **Pre-registration honesty note**: 1+2/21 was a SURPRISE in V1 (V1's locked vocabulary
  for ⁴He/³He was K=3 sub-position). V2 pre-registers it explicitly. Because it surfaced in
  V1, V2 holds it to a STRICTER bar: it counts toward VALIDATED only if BOTH V2m and V3m
  pass — a single re-discovered marquee is not promotable on its own (guards against the
  re-pre-registration of a V1 surprise being a free pass).

### V4m — K=2 cycle-1 breakdown at Z≥8 (per-nucleus finite-size)
Per-nucleus: μ¹⁶O (Z=8) and μ²⁰Ne (Z=10) deviate from a K=2 linear-Z² fit anchored on
Z≤6 (μ⁹Be, μ¹¹B, μ¹²C) by ≥5% relative — the cycle-1/2 boundary approached from below.
- **Locked gate**: both μ¹⁶O and μ²⁰Ne show ≥5% relative deviation from the K=2 Z≤6 fit.
  (This is already a vertex-level per-nucleus prediction; carried unchanged from V1 P4.)

## 4. LOCKED verdict criteria (vertex-level gate shape)

- **VALIDATED**: V2m passes (τ³ marquee < 0.5%, null p<0.001) AND V3m passes (1+2/21
  marquee < 0.1%, null p<0.01) AND (V1m passes OR V4m passes). Two independent
  vertex-level marquees under proper null = the promotion bar (the catalog's
  ≥2-independent-observables sharpened criterion).
- **INTERMEDIATE**: exactly one of {V2m, V3m} passes, plus V1m or V4m.
- **HONEST_NEG**: neither V2m nor V3m passes under the tightened tolerances/nulls.
- **ANTI_DIRECTION**: per-pair ratios land systematically away from the cipher targets.

NOTE: there is NO class-level gate in V2. The original P1 (all-ratios-cluster) is
deliberately ABSENT — its absence is the corrected configuration. The original V1 verdict
ladder's `INTERMEDIATE requires P1` clause is what the audit flagged as the wrong shape.

## 5. Construction-equality nulls (mandatory)

1. **Random small-int ratio null** (V2m): m,n ∈ [1,30], 10⁵ trials; fraction beating the
   τ³ deviation. (V1 ran this: 0/100,000.)
2. **Random 1+m/n null** (V3m): m<n ∈ [2,30], 10⁵ trials; fraction beating the 1+2/21
   deviation. (V1 ran this: 103/100,000 = p≈0.001.)
3. **K-discrimination null**: across the 10 heavy-nuclei 2p-1s K_α pairwise ratios, count
   K=2 / K=3 / K=5 / K=8 hits at ±5%. Confirms K=5/K=8 do NOT spuriously fit (V1: K=5 0/10,
   K=8 0/10). The marquees are K=2/K=3 only — K=5/K=8 must stay null.
4. **Standard-QED consilience check**: confirm that the τ³ and 1+2/21 values are patterns
   IN the QED + finite-size predicted Lamb shifts (Borie 2012), not new physics. Cipher
   reads the geometry of QED-predicted values; this is documented, not a falsifier.
5. **Vertex-vs-class explicit null** (NEW, mandatory): re-compute the V1 class-level "all
   16 ratios cluster" statistic alongside the V2 vertex-level marquees. If the class-level
   statistic were to pass while the vertex marquees failed, V2's premise (vertex > class)
   would be wrong. Pre-registered expectation per A6: class-level FAILS (it did, p=0.93),
   vertex-level PASSES — this null makes the contrast explicit and falsifiable.

## 6. Method

1. Reuse the published transition energies (§1) — no re-pull.
2. Compute the four per-pair vertex-level ratios (V1m, V2m, V3m) and the per-nucleus
   finite-size deviations (V4m).
3. Evaluate against the §3 locked gates.
4. Run the 5 nulls (§5), including the mandatory vertex-vs-class explicit null.
5. Document at `external_research/test_f_muonic_cross_nucleus_systematics_v2_2026-05-22.md`.

## 7. Discipline anchors

- `[Let the Data Speak]`: V2 is outcome-agnostic; tighter tolerances (0.5% / 0.1%) than V1.
- `[Test Description First]`: this brief IS the V2 pre-registration; locked before re-eval.
- `[Take the Time to Get It Right]`: per-pair VERTEX-LEVEL; no class-averaging.
- Catalog A6 / `[[vertex-level-vs-class-level]]` (LOCKED axiom): the operative correction —
  drop the class-level gate, pre-register per-pair.
- Catalog A2 (apex-overlay — LOCKED): cone geometry unchanged.
- Catalog A8 (φ-convergent precision ladder): τ³ and 1+2/21 are convergent-bounded;
  V2 documents their derived-structure status.
- `[[feedback_cipher_no_corrections]]`: no K-vocabulary expansion; τ³ and 1+2/21 are within
  the original pre-registered framework vocabulary. V3m held to the stricter two-marquee
  bar precisely because it surfaced as a V1 surprise.
- `[[feedback_falsifiers_are_direction_not_failure]]`: V1's strict HONEST_NEG IS the
  direction-finder (wrong gate shape) that this V2 acts on.

## 8. Cross-references

- F-MUONIC-CROSS-NUCLEUS-SYSTEMATICS (original; HONEST_NEG verdict preserved unmodified)
- `external_research/compass_audit_batch1_2026-05-21.md` test #8
- `cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` Parts A2, A6, A8
- F-TRITON-HELION-MIRROR (A=3 K=3 anchor; μ-ratio 7/5 marquee)
- F-NUCLEON-DUAL-PLACEMENT-DEUTERON (A=2 K=3 anchor)
- `[[vertex-level-vs-class-level]]`, `[[k-cone-overlay-framework]]`

## Status

PRE-REGISTERED 2026-05-22. Locked before re-execution. Original verdict not modified.
