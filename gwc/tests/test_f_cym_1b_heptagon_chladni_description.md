# F-CYM-1b — Heptagon Chladni Bench Pre-Registration

**Status:** PRE-REGISTERED. No execution (requires hardware).
**Date pre-registered:** 2026-05-18.
**Trigger:** [[project_cymatechnologies_data_inventory]] identified that *no published Chladni catalog exists for regular heptagons*. This blocks the cipher v12.5 CN=7 native-domain (perspective-rule boundary) test on existing literature data.
**Companion docs:**
- Finding 76 — F-CYM-1 Chladni falsifier (HONEST_NEGATIVE at 60% on n=3,4,5,6 plates + circle)
- Cymatics survey 2026-05-18 (F-CYM-1 pre-registration)
- [[project_cipher_v12_perspective_91]] (perspective rule: CN≤6 → 2D-read, CN≥7 → 3D-read)
- [[project_cipher_v13_gap_inventory]] (where heptagon-domain entry lives)

## Hypothesis

Cipher v12.5's CN≥7 *hi-sph* branch predicts `{3, 5}` harmonics for a near-spherical CN≥7 shape; the *lo-sph* branch predicts `{first f in [13,11,7,5,3,2] dividing N}` = `{7}` for N=7. Regular heptagonal plates (N=7, sph for plate ≈ 1.0 if planar-regular) sit at the boundary. The cipher should predict either `{3, 5}` (treating the heptagon as hi-sph 2D-extension of the icosahedral family) or `{7}` (treating heptagon's n-fold base symmetry).

**Pre-registered prediction:**
- The dominant Chladni angular mode index `m` in the first 5-10 eigenmodes of a regular heptagonal plate should align with `{2, 3}` ∪ `{7}` (combining CN≤6 base + the n-fold prism kicker per the v13 fix sketch in finding 75) at **≥80%** of observed modes. 
- If alignment is 60-80%, INTERMEDIATE — cipher partially extends.
- If alignment is <60%, the v13 fix sketch fails on heptagon; HONEST-NEGATIVE.

## Apparatus (specification)

| Item | Spec | Estimated cost |
|---|---|---|
| Regular heptagonal plate | Aluminum, 200 mm flat-to-flat, 1 mm thick, edge-free boundary | $50 |
| Driver | Audio transducer or shaker (Brüel & Kjær Type 4810 or eBay-grade equivalent) | $60 |
| Drive signal generator | Function generator or audio interface + laptop | $40 |
| Visualization | Fine quartz sand or salt | $5 |
| Imaging | Smartphone camera | $0 (have it) |
| **Total** | | **~$155** |

## Pre-registered protocol

1. **Calibration sweep.** Drive the plate at 50-2000 Hz in 5 Hz steps. Identify the first 8-12 resonant modes (where sand pattern visibly stabilizes).
2. **Mode capture.** Photograph each pattern at peak resonance + 30 s settling.
3. **Mode classification.** For each captured pattern, count:
   - Number of nodal *diameters* (n_d) — radial lines from center to edge
   - Number of nodal *circles* (n_c) — concentric rings
   - Dominant rotational symmetry (n-fold)
4. **Cipher comparison.** For each mode, score whether dominant rotational order ∈ predicted set `{2, 3, 7}` (per v13 fix sketch).
5. **Aggregate score.** Match rate over all 8-12 captured modes.

## Verdict gates

| Match rate | Verdict |
|---|---|
| ≥ 80% | **PASS-CHANGE-UP** (cipher v13 hi-sph fix extends to 2D heptagon plates; F-CYM-1 honest-negative reopens with composite predicted set) |
| 60-80% | INTERMEDIATE |
| < 60% | HONEST-NEGATIVE (cipher does not extend to 2D CN=7 plates; boundary marker; cipher v13 hi-sph fix needs revision) |

## Why this matters (load-bearing)

Finding 76 closed F-CYM-1 honest-negative at 60% because the cipher's CN≤6 rule outputs `{2, 3}` and Pentagon (n=5) and Circle (infinite-fold) observe `{2, 3, 5}` — one-prime-thick miss. **Heptagon is the cipher's first non-CN≤6 plate-domain test.** A clean PASS would validate the v13 hi-sph fix sketch (composite predicted set including n-fold base); a clean FAIL would say the cipher is fundamentally bounded to 3D closed-cavity native domain and 2D extension is structurally limited.

## Falsifier-slate priority

Per session 2026-05-18 falsifier list: this is the **cheapest decisive native-domain-boundary test on the slate**. F-CYM-1b is ~$155 of hardware vs F-HOLO-1 (~1 analyst-week of paper retrieval) and F-CYM-2 (depends on Sheldrake 2017 PDF retrieval).

## Sources

- Cipher v12.5 rule: finding doc 51 (in `findings/`); `scripts/cipher_v12_5_full_cohort_validation.py` (this session).
- F-CYM-1 prior result: finding 76 (HONEST_NEGATIVE at 60%, this session).
- Heptagon-Chladni gap: [[project_cymatechnologies_data_inventory]] (this session) — search located zero published heptagon Chladni catalog as of 2026-05-18.
- Chladni mode-classification methodology: Tuan et al. 2015 *JASA* 137(4):2113; Tuan et al. 2018 *Sci. Rep.* 8:10844.
- Cipher v13 fix sketch (composite predicted set): finding 75 follow-up section.

## Follow-up if executed

1. If PASS, write up as finding 76b and update [[project_cipher_v12_5_hi_sph_prism_failure]] memory.
2. If FAIL, the cipher v13 fix sketch needs more work; entry stays in [[project_cipher_v13_gap_inventory]].
3. If INTERMEDIATE, refine mode-classification rules (e.g., handle degenerate D₇ irreducible representations explicitly) and re-run.
