# F-COLOR-9 — Tolerance sweep to disambiguate density artifact vs structural agreement

**Status**: PRE-REGISTERED (locked 2026-05-20 BEFORE compute)
**Predecessor**: finding 111 (F-COLOR-8 META-STUDY: 4D regime match 100% at 30% tolerance, possibly density-driven)
**Memory anchors**: `[[4d-regime-classification-for-color-and-cymatic]]`, `[[nist-vs-cipher-methodology-gap]]`

## Hypothesis

Finding 111's headline result — 4D regime (lanthanides + actinides) matches cipher at 100% median while 3D matches at 88% — may be a *density artifact* rather than structural agreement.  Heavy elements have many filled shells → many cipher transitions → high probability of NIST line being within 30% of SOME cipher prediction by chance.

F-COLOR-9 tests this by sweeping tolerance from 30% (loose, F-COLOR-8's value) down to 1% (tight, near-exact).  If the lanthanide/actinide 100% match is structural, it should persist at tight tolerance.  If density artifact, it should collapse toward 3D regime as tolerance tightens.

## Locked formula (per pre-reg, no post-hoc tuning)

For each element Z, for each tolerance T ∈ {30%, 15%, 10%, 5%, 2%, 1%}:
- Compute frac_within_T = fraction of NIST lines with nearest cipher prediction within T relative error

## Pre-registered predictions (LOCKED 2026-05-20 BEFORE compute)

### G1 — Regime crossover at tight tolerance
Pre-registered specific prediction:
- At 30% tolerance: 4D ≥ 3D (per F-COLOR-8)
- At 5% tolerance: 4D ≤ 3D (density artifact reveals)
- At 1% tolerance: all regimes converge below 30% match rate
- VALIDATED if 4D regime median DROPS by ≥40 pp from 30% to 5% tolerance
- INTERMEDIATE if drop is 20-40 pp
- ANTI_DIRECTION if drop is <20 pp (would mean 4D match is structural, not density)

### G2 — 3D regime stability under tightening
- 3D regime should also drop with tighter tolerance, but LESS than 4D if density artifact in 4D
- Pre-registered prediction: 3D regime drop from 30% → 5% tolerance is < 4D regime drop
- VALIDATED if 4D_drop − 3D_drop > 15 pp
- INTERMEDIATE if 0 < 4D_drop − 3D_drop ≤ 15 pp
- ANTI_DIRECTION if 4D_drop ≤ 3D_drop (would falsify density hypothesis)

### G3 — Match-rate per element vs cipher prediction count
- Plot frac_within_5pct vs n_cipher_transitions across all elements
- Density hypothesis: positive correlation (more cipher predictions → higher match by chance)
- VALIDATED if Pearson ρ > 0.3
- INTERMEDIATE if 0 < ρ ≤ 0.3
- ANTI_DIRECTION if ρ ≤ 0 (more predictions doesn't help match — falsifies density hypothesis)

### G4 — Heavy relativistic gap persists or collapses
- Mixed regime at 30% tolerance was 55% (finding 111)
- If real relativistic UV-shift, mixed should remain LOW at tight tolerance
- Pre-registered prediction: at 5% tolerance, mixed regime median match < 3D regime median match by at least 10 pp
- VALIDATED if mixed_median(5%) ≤ 3D_median(5%) − 10 pp
- INTERMEDIATE if -10 pp < gap < 0
- ANTI_DIRECTION if mixed_median ≥ 3D_median (would mean mixed regime gap was tolerance-dependent, not relativistic-driven)

## Secondary observations

**S1 — Tolerance × regime heatmap**: matrix of median match rates by (tolerance, regime)

**S2 — Per-element absolute Δ at tight tolerance**: for each element, what's the median absolute distance (nm) between NIST lines and nearest cipher prediction at the 5% threshold?  Documents the spectral-line-matching residual.

**S3 — Density artifact magnitude estimate**: how many cipher predictions land within 5% of an NIST line BY CHANCE, given uniform distribution of cipher transitions across 200-2500 nm range?  Compare to observed match rate.  Excess over chance = structural signal.

**S4 — Elements that hold up at 1% tolerance**: which specific elements have NIST lines within 1% of a cipher prediction?  These are the structurally-confirmed cases.

## Method

1. For each tolerance T ∈ {30%, 15%, 10%, 5%, 2%, 1%}:
   - Reuse F-COLOR-8 framework with `tolerance_threshold` parameter
   - Compute frac_within_T per element
2. Aggregate by regime per tolerance
3. Plot match rate vs tolerance for each regime
4. Compute regime-drop metrics (G1, G2)
5. Compute n_predictions vs match correlation (G3)
6. Test mixed regime gap at tight tolerance (G4)

## Locked parameters

- R_cipher = 91.15 nm (frozen from F-COLOR-6)
- Cipher prediction: F-COLOR-7 unfiltered (no Δℓ filter)
- Tolerance sweep: {30%, 15%, 10%, 5%, 2%, 1%} — FROZEN
- Regime classification: per `scripts/dimensional_regime.py` — FROZEN
- NIST data: same 95 elements as F-COLOR-8
- Date locked: 2026-05-20

## Pre-registration adherence

Predictions G1-G4 + S1-S4 LOCKED before computation.  No post-hoc adjustment of tolerance levels or regime boundaries.  ANTI_DIRECTION verdicts preserved per `[[feedback_falsifiers_are_direction_not_failure]]`.

If F-COLOR-9 validates density hypothesis: the 4D regime match in F-COLOR-8 is artifact, not structural.  Refines `[[4d-regime-classification-for-color-and-cymatic]]`.  Reinforces `[[nist-vs-cipher-methodology-gap]]` — cipher's 4D substrate may not be captured by NIST dipole methodology at all.

If F-COLOR-9 falsifies density hypothesis: cipher's 3D Rydberg formula DOES structurally capture lanthanide/actinide spectra, even though the user predicted otherwise.  Surprising result; refines our cipher v13 priority away from 4D extension toward relativistic correction (per finding 111).
