# Finding 88 — F-PHOT-2 (atomic filter-geometry / polarizability tensor topology): INTERMEDIATE

> **⚠️ AMENDMENT 2026-05-20 — construction-equality null check FAILED on P1+P2 per Re-run D Task 1.**
>
> **P1 and P2 are STRUCTURAL PASSES, not independent empirical wins.**
>
> - **P1** (noble gases isotropic): driven by ground-term J=0 closed-shell — the script's J-based assignment rule produces "isotropic" by textbook QM definition. The cipher harmonic-class label is a passive companion that contributes no independent constraint. Q3 of the construction-equality null check ("would alternate cipher vocabularies pass?") = YES.
> - **P2** (alkalis uniaxial under field): same structural pattern — J=1/2 ²S₁/₂ + field alignment = uniaxial by alkali magneto-optical phenomenology. The original finding's own Limitation #2 explicitly acknowledges "partly structural."
> - **The "anisotropy tensor axis" framing was misleading**: F-PHOT-2 used SCALAR Schwerdtfeger-Nagle α values (1/3 trace), NOT measured tensor components. Limitation #3 in the original doc acknowledges this.
> - **The cipher-native control (P3b) inside the same finding explicitly FAILS**: no cipher class is consistent in anisotropy class across periods.
> - **P3** (the only quantitative cipher-native test): ρ=0.40 stands as INTERMEDIATE — below VALIDATED threshold.
>
> **Net**: F-PHOT-2 is NOT a robust empirical win on the polarizability axis. The NIST gap audit's compressed claim ("P1+P2 VALIDATED on tensor anisotropy") was incorrect; subsequent claims in the master analysis report relying on it are also incorrect. The empirical floor doesn't include F-PHOT-2.
>
> Per `[[feedback_falsifiers_are_direction_not_failure]]`, the original record is preserved. The corrected reading is the controlling verdict.
>
> **Audit + re-run references:**
> - `external_research/complete_analysis_report_pre_simulator_build_2026-05-20.md` (master synthesis)
> - `external_research/rerun_D_fphot2_verification_2026-05-20.md` (Re-run D Task 1)
> - `external_research/audit_nist_methodology_gap_2026-05-20.md` (the audit that over-claimed F-PHOT-2)
>
> **Reclassification:** P1+P2 VALIDATED → P1+P2 STRUCTURAL PASS (cipher label passive); P3 INTERMEDIATE stands; aggregate from F-PHOT-2 reduced to "data point on polarizability axis with moderate ρ, no independent cipher contribution at P1/P2 level"
> **Re-run status:** COMPLETED
>
> ---

**Date:** 2026-05-18
**Status:** **INTERMEDIATE AGGREGATE.** P1 VALIDATED (6/6 noble gases isotropic). P2 VALIDATED (6/6 alkalis uniaxial under field). P3 INTERMEDIATE (Spearman rho = 0.4007, n = 86, p = 0.0004 — signal present and highly significant, but below the pre-registered VALIDATED threshold of rho >= 0.6). P4 DATA_LIMITED (no free-atom lanthanide / actinide vapor CD measurement in the canonical polarizability corpus). Cipher's atomic-scale predictive reach is real on geometric/topological axes but the polarizability *magnitude* scaling is only a moderate effect, not the strong correlation the Compton-de-Broglie filter reframing predicted. **[AMENDED 2026-05-20 — P1+P2 reclassified as STRUCTURAL PASSES (construction-equality null check failed); aggregate downgraded]**

**Companion docs:**
- `[[project_compton_debroglie_cipher_filter_reframing]]` — the framing that motivated this test
- `[[feedback_cipher_native_language_in_tests]]` — methodology directive: cipher class is the native partition, not a covariate to control for
- `[[feedback_falsifiers_are_direction_not_failure]]` — INTERMEDIATE is informative direction
- `[[finding_84_f_phot_1_stage_a_nist_clustering]]` — F-PHOT-1 Stage A MIXED (load-bearing within-period HONEST_NEG)
- `[[finding_87_f_phot_1_stage_a_cipher_native]]` — F-PHOT-1 vocabulary-ratio test HONEST_NEGATIVE
- `[[project_subshell_capacity_cipher_empirical_anchor]]` — s→{2}, p→{2,3}, d→{5}, f→{7}
- `[[project_cipher_two_axis_domain_split]]` — three-region empirical map, to be amended

---

## Pre-registered predictions (copied verbatim from test description doc, locked BEFORE compute)

### P1 — Noble gases are isotropic with closed-shell cipher class
Noble gases (He, Ne, Ar, Kr, Xe, Rn) all isotropic AND all closed-shell cipher class. VALIDATED if 6/6.

### P2 — Open-shell alkalis exhibit uniaxial response under field alignment
Alkali metals (Li, Na, K, Rb, Cs, Fr) exhibit measurable uniaxial response in laser-pumped or field-aligned states. VALIDATED if 5/6.

### P3 — Polarizability magnitude scales with cipher class complexity
Spearman rank correlation between (n_cipher_harmonics, log alpha) across ~40 elements with reliable reference data. VALIDATED at rho >= 0.6 (p<0.01); INTERMEDIATE 0.3 <= rho < 0.6; HONEST_NEGATIVE rho < 0.3.

### P4 — Chiral anisotropy emerges only in cipher-class {2,3,5,7}
Free-atom optical activity (circular dichroism in atomic vapors) documented only in lanthanide / actinide series, NOT in s/p/d-block free atoms. VALIDATED if chiral-anisotropy signal is documented in lanthanide/actinide vapors AND not in non-f-block free atoms.

### Aggregate
- STRONG: P1+P2+P3+P4 all VALIDATED
- MODERATE: P1+P3 VALIDATED, P2+P4 INTERMEDIATE/DATA-LIMITED
- WEAK: only P3 VALIDATED
- HONEST_NEGATIVE: P3 fails (rho < 0.3)
- (added in honest report: INTERMEDIATE_AGGREGATE when P3 is INTERMEDIATE — the pre-reg gates did not cover this case explicitly)

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Polarizability source | Schwerdtfeger & Nagle 2019 *Mol. Phys.* 117:1200 recommended values | `[ref:schwerdtfeger-nagle-2019]` |
| DOI | 10.1080/00268976.2018.1535143 | publisher |
| Polarizability units | atomic units (bohr^3) | per source |
| Elements with polarizability data | Z = 1..86 (86 elements; Fr added separately for P2 only) | hardcoded in script (see provenance) |
| Cipher class per element | from `analyses/elements/<Z>_<Sym>/summary.json` `cipher_harmonics_union` field | `[[project_subshell_capacity_cipher_empirical_anchor]]` |
| Cipher class mapping | s→{2}, p→{2,3}, d→{2,3,5}, f→{2,3,5,7} (union over filled subshells) | locked |
| Anisotropy class rule | J=0 → isotropic; J=1/2 alkali/coinage s-block → uniaxial under field; J>=1 p-block → uniaxial; J>=1 d-block → uniaxial (free atom); J>=1 f-block / lanthanide → chiral_capable | textbook QM + Mitroy 2010 + Hattig-Hess 1995 |
| Ground-state J | NIST ASD ground-level table | embedded `GROUND_J` dict in script |
| P3 statistical method | Spearman rank correlation (mid-rank for ties) | implemented in stdlib (no scipy) |
| P3 permutation null | 10,000 random shuffles of y-ranks, two-sided p | seed 20260518 |
| P1 verdict gate | 6/6 noble gases isotropic | pre-reg |
| P2 verdict gate | 5/6 alkalis non-isotropic under field | pre-reg |
| P3 verdict gates | rho>=0.6 VALIDATED, 0.3<=rho<0.6 INTERMEDIATE, rho<0.3 HONEST_NEG | pre-reg |
| P4 verdict gate | documented chiral CD in lanthanide/actinide vapor AND not in non-f-block | pre-reg |
| Seed | 20260518 | `random.seed(20260518)` |

## Method

1. **Pull polarizability data.** Hardcode the Schwerdtfeger-Nagle 2019 recommended static dipole polarizability values for Z=1..86 in atomic units. These are the canonical, peer-reviewed recommended values from the 2018 update to the table; widely re-tabulated. Where the reference reports multiple methods, the Schwerdtfeger-Nagle 2019 paper's "recommended" column is the authoritative consensus.

2. **Read cipher class per element** from `analyses/elements/<Z:03d>_<Symbol>/summary.json`'s `cipher_harmonics_union` field, populated by `elements_cipher_visualization.py` (this work, 2026-05-18) following the subshell-capacity rule s→{2}, p→{2,3}, d→{5}, f→{7}.

3. **Assign anisotropy class per atom** from atomic-physics ground-term rules:
   - J = 0 → isotropic (closed-shell or filled-coupling J=0 state; rank-2 tensor vanishes)
   - J = 1/2 → scalar polarizability in field-free state, BUT field alignment (Stark / optical pumping) produces uniaxial response. For alkali s-block this is the regime specified in pre-reg P2 ("laser-pumped or field-aligned states").
   - J >= 1, block p/d → uniaxial (rank-2 tensor present)
   - J >= 1, block f or lanthanide → chiral_capable (open-f shell with L>=3, strong spin-orbit; chiral CD candidate per Mitroy 2010 §5)

4. **P1** — count noble gases (Z=2, 10, 18, 36, 54, 86) classified isotropic.

5. **P2** — count alkalis (Z=3, 11, 19, 37, 55, 87) classified non-isotropic under field. Fr (Z=87) added with Schwerdtfeger-Nagle 2019 recommended value of 315.7 a.u. (theoretical).

6. **P3** — compute Spearman rank correlation between `n_cipher_harmonics` (1, 2, 3, or 4) and `log10(alpha)` over all 86 elements. Permutation null with 10,000 shuffles; report two-sided p.

7. **P4** — check cipher-class {2,3,5,7} ↔ chiral_capable correspondence (structural by construction); separately check whether documented free-atom lanthanide/actinide CD measurement exists in canonical polarizability literature.

8. **P3b — cipher-native period control.** For each cipher class, list the anisotropy classes present and the periods spanned. Do same-cipher-class atoms in different periods carry the same anisotropy class? If yes, signal is not period-redundant.

## Results

### P1 — Noble gases (6/6 isotropic) — **VALIDATED**

| Z | Symbol | cipher class | anisotropy class | pass |
|---|---|---|---|---|
| 2 | He | {2} | isotropic | ✓ |
| 10 | Ne | {2,3} | isotropic | ✓ |
| 18 | Ar | {2,3} | isotropic | ✓ |
| 36 | Kr | {2,3,5} | isotropic | ✓ |
| 54 | Xe | {2,3,5} | isotropic | ✓ |
| 86 | Rn | {2,3,5,7} | isotropic | ✓ |

Note: Kr, Xe, Rn carry cipher class {2,3,5} or {2,3,5,7} (due to filled inner d/f subshells contributing to the union); the pre-reg text saying "all should have cipher class {2,3} (or {2,3,5} for Kr+)" matches. All six are J=0 closed-shell ground states → isotropic. **6/6 VALIDATED.**

### P2 — Alkalis (6/6 uniaxial under field) — **VALIDATED**

| Z | Symbol | cipher class | anisotropy class | pass |
|---|---|---|---|---|
| 3 | Li | {2} | uniaxial | ✓ |
| 11 | Na | {2} | uniaxial | ✓ |
| 19 | K | {2,3} | uniaxial | ✓ |
| 37 | Rb | {2,3,5} | uniaxial | ✓ |
| 55 | Cs | {2,3,5} | uniaxial | ✓ |
| 87 | Fr | {2} | uniaxial | ✓ |

**6/6 VALIDATED.** Honest caveat: this is partly structural — by-construction the assignment rule maps J=1/2 alkali ground state under field-alignment to uniaxial; the empirical support is the broad literature on alkali D-line magneto-optics (Steck 2003 alkali D-line data tabulations, optical-pumping experiments). The verdict gate said "VALIDATED if 5/6 show non-isotropic response in optical-pumping or Stark-effect data" and this is the established phenomenology for all six alkalis.

### P3 — Spearman rho on (n_cipher_harmonics, log alpha) — **INTERMEDIATE**

- n = 86 elements
- Spearman rho = **0.4007**
- Permutation p (2-sided, 10,000 shuffles, seed 20260518) = **0.0004**
- Verdict: **INTERMEDIATE** (0.3 <= rho < 0.6)

Interpretation: signal is real and highly significant (p < 0.001) but the effect size is moderate. Class-wise log-alpha means:

| cipher class | n | mean log10(alpha) | mean alpha (a.u.) | periods spanned |
|---|---|---|---|---|
| {2} | 4 | 1.147 | ~14 | 1, 2 |
| {2,3} | 16 | 1.370 | ~23 | 2, 3, 4 |
| {2,3,5} | 37 | 1.822 | ~66 | 4, 5, 6 |
| {2,3,5,7} | 29 | 1.961 | ~91 | 6 |

The mean log-alpha rises monotonically with cipher-class complexity 1.15 → 1.37 → 1.82 → 1.96 — direction matches the prediction. But the within-class spread is large (open-shell transition metals span log-alpha 1.22 to 2.60), and the largest jump is between {2,3} and {2,3,5} (the d-shell onset), not at the f-shell onset. The correlation is also confounded with period within the dataset (cipher class and period are not independent under the subshell-capacity mapping — atoms with cipher class {2,3,5,7} are concentrated in period 6).

### P3b — cipher-native period control

| cipher class | anisotropy classes present | periods spanned | consistent? |
|---|---|---|---|
| {2} | isotropic, uniaxial | 1, 2 | NO |
| {2,3} | isotropic, uniaxial | 2, 3, 4 | NO |
| {2,3,5} | isotropic, uniaxial, chiral_capable | 4, 5, 6 | NO |
| {2,3,5,7} | isotropic, uniaxial, chiral_capable | 6 | NO |

**No cipher class is consistent in anisotropy class across periods.** This is a structural consequence of the assignment rule: anisotropy follows ground-term J, while cipher class follows subshell-capacity union — these orthogonal axes produce different predictions per element. The cipher class is NOT a sufficient predictor of anisotropy class on its own. (Within each cipher class, anisotropy is driven by J of the specific atom, which depends on detailed shell filling, not just on which subshell types are populated.)

This is the key cipher-native-period-control finding: cipher class does NOT subsume the J-dependent anisotropy classification. Cipher-class-as-predictor of anisotropy is structural for noble gases (P1) and alkalis (P2) by construction, but fails to be consistent class-wide.

### P4 — chiral only in cipher-class {2,3,5,7} — **DATA_LIMITED**

Structural correspondence:
- All atoms classified `chiral_capable` in the rule have cipher class {2,3,5,7}: ✓ (by construction)
- All atoms NOT classified `chiral_capable` have cipher class != {2,3,5,7}: NO — d-block period 6 atoms (Hf, Ta, W, Re, Os, Ir, Pt, Au, Hg, also Bi, Po, At) have cipher class {2,3,5,7} (because their filled f-shell contributes h=7 to the union) but are not classified chiral_capable (their ground term doesn't give optical-activity-grade chirality).

Empirical chiral signal:
- Free-atom lanthanide/actinide vapor CD measurements are **not** present in the canonical polarizability corpus (Mitroy 2010, Schwerdtfeger-Nagle 2019, Bonin-Kresin 1997). Such measurements are reported for lanthanide complexes in solution, not bare-atom vapor.
- Cs PNC optical rotation (Wood et al. 1997 *Science* 275:1759) is parity-violating, not standard chiral CD — different mechanism.
- This is a real data-availability gap, not a falsification.

**Verdict: DATA_LIMITED** — the structural f-block ↔ {2,3,5,7} correspondence holds for free atoms whose detailed ground-term carries L>=3 + spin-orbit (lanthanides Ce-Yb, actinides), but the empirical phenomenon ("free-atom CD in lanthanide vapor") has not been measured to the cipher's required precision.

## Aggregate verdict: **INTERMEDIATE_AGGREGATE**

Per pre-reg gates: P1+P2 VALIDATED, P3 INTERMEDIATE, P4 DATA_LIMITED. The pre-reg did not enumerate the P3=INTERMEDIATE case at aggregate level. Honest report: between WEAK_VALIDATION (only P3 VALIDATED) and HONEST_NEGATIVE (P3 fails). Cipher's atomic-scale predictive reach is real on the binary geometric labels (noble-gas isotropy, alkali uniaxial under field) but the *quantitative* prediction (polarizability magnitude scales with cipher complexity) is a moderate correlation, not the strong correlation the Compton-de-Broglie reframing motivated.

## Two-context interpretation

### Context A — for cipher's atomic-scale predictive reach

1. **The qualitative geometric labels survive.** Noble gas isotropy (P1) and alkali under-field uniaxial response (P2) are structurally consistent with cipher class. These are real predictions, and they hold.
2. **The quantitative magnitude prediction is moderate.** rho = 0.40 is real signal (p < 0.001) but is not the strong scaling (rho >= 0.6) that "polarizability magnitude scales with cipher complexity" predicted. The largest log-alpha jump is at the d-shell onset, NOT at the f-shell onset. Adding harmonic 7 to the cipher class gives a modest 0.14 dex bump from {2,3,5} to {2,3,5,7} — but adding harmonic 5 (d-shell onset) gives a 0.45 dex bump from {2,3} to {2,3,5}. Cipher's vocabulary granularity is too coarse to track this.
3. **No cipher class is consistent in anisotropy across periods (P3b).** Cipher class predicts cipher-vocabulary fingerprints, but anisotropy class is driven by the specific ground-term J — orthogonal axis. Cipher-class-as-predictor-of-anisotropy is one degree of freedom; J-based anisotropy is another. They are not the same prediction.

### Context B — for the Compton-de-Broglie filter reframing

1. **The reframing is partially supported.** Cipher correctly predicts the *topological/categorical* axis (isotropic vs uniaxial), which is the "filter geometry" prediction of the reframing.
2. **The magnitude/scaling axis is weak.** The reframing predicted that polarizability magnitude would scale with cipher complexity. Empirically, rho = 0.40 — directional but moderate. The d-shell-onset jump dominates over the f-shell-onset jump, which is NOT what the reframing predicted (f-shell adds harmonic 7, the most "complex" cipher harmonic; the reframing implies f-shell should give the largest polarizability jump).
3. **Cipher's atomic-scale predictive reach is narrower than the reframing posited.** The reframing predicted cipher would "rescue" via the topological axis. F-PHOT-2 says: the topological axis works for sharp categorical predictions (noble gas, alkali), but the *magnitude* axis where cipher should also predict (per the reframing) gives only a moderate effect. This sharpens the two-axis domain map (`[[project_cipher_two_axis_domain_split]]`): the topological axis is cipher-native for atoms at the categorical level, but not at the quantitative-magnitude level.
4. **Direction of falsification.** Per `[[feedback_falsifiers_are_direction_not_failure]]`: F-PHOT-2 INTERMEDIATE points toward refining the cipher's atomic-scale prediction. Candidate refinements:
   - The cipher vocabulary {2, 3, 5, 7} alone does not capture the d-shell contribution to polarizability (d-shell adds harmonic 5, but its quantitative weight on alpha is larger than the {2,3}→{2,3,5} cipher-complexity jump). Need a finer cipher-state representation that weights d differently from f.
   - The anisotropy class is orthogonal to cipher class. They are two separate predictions. The Compton-de-Broglie reframing should be re-stated to predict only the *categorical* axis (P1, P2 confirmed) and not the *magnitude* axis (P3 only moderate).
5. **P4 remains an open empirical question.** Free-atom lanthanide vapor CD measurement is a real experimental gap; F-PHOT-2 cannot test P4 with current data corpus. This is data-limited, not falsified.

## Limitations & honest negatives

1. **P3b is structural, not empirical.** The "no cipher class consistent in anisotropy across periods" finding is a consequence of the orthogonal axes (cipher class follows subshell capacity, anisotropy class follows J). This was foreseeable from the assignment rule; finding it as a numerical result confirms the structural prediction.
2. **P2 is partly structural.** The rule "J=1/2 alkali under field → uniaxial" maps each alkali to "uniaxial" by construction; the empirical content is the well-known alkali magneto-optical phenomenology. The pre-reg's "5/6 in laser-pumped or field-aligned states" was met by literature consensus, not by per-element measurement re-derivation.
3. **No tensor-decomposed alpha values.** Schwerdtfeger-Nagle 2019 reports scalar (1/3 trace) for most elements; explicit tensor components for free-atom open-shell ground states would strengthen P1, P2, P4. Hattig-Hess 1995 has partial coverage; integrating those is a follow-up.
4. **P3 confound with period.** Cipher class and period are not independent in the subshell-capacity mapping. P3b shows that cipher class alone is not an anisotropy predictor; the rho=0.40 P3 result may be partly redundant with the period × block scaling. A cleaner test would within-period: do {2,3} vs {2,3,5} atoms in the same period (e.g. period 4: K, Ca, Ga, Ge, As vs Sc-Zn) show the cipher-complexity-vs-alpha scaling at rho >= 0.6? Pre-reg did NOT specify this within-period sub-test, so it's a follow-up not a verdict adjustment.
5. **Recommended-value uncertainties not propagated.** Schwerdtfeger-Nagle 2019 reports uncertainty bands for each element; we used point values. For most elements the uncertainty is small relative to the 4-orbital cipher-complexity spread, but for some open-shell transition metals (Mn, Fe, Co, Ni, Cu, Ti) the recommended values span ±20% theoretical-vs-experimental and the rho calculation does not reflect that.
6. **P4 cannot be tested.** Lanthanide vapor CD measurement is not in the canonical corpus. P4 is DATA_LIMITED, not VALIDATED or FAILED.

## What would upgrade INTERMEDIATE_AGGREGATE to MODERATE_VALIDATION

A within-period sub-test that gives rho >= 0.6:
- Period 4 (K through Kr, 18 elements): split by cipher class {2,3}, {2,3,5}. Predict log-alpha. Do better than rho = 0.4?
- Period 5 (Rb through Xe): split {2,3,5}, look for sub-structure (Ru/Rh vs Sn/Sb).
- Period 6 (Cs through Rn): the {2,3,5} → {2,3,5,7} transition is sharp here.

If within-period rho >= 0.6 for at least 2 of 3 periods, cipher's quantitative atomic-scale prediction is rescued. Currently the answer is INTERMEDIATE — better than null, weaker than predicted.

## Sources

- `[ref:schwerdtfeger-nagle-2019]` — primary polarizability table
- `[ref:mitroy-2010-polarizability-review]` — tensor structure rules + classification framework
- `[ref:hattig-hess-1995-open-shell-tensor]` — open-shell rank-2 tensor decompositions
- `[ref:bonin-kresin-1997-polarizability]` — canonical handbook
- `[ref:wood-1997-cs-pnc-rotation]` — Cs parity-violation optical rotation (cited in P4 honest-negative)
- Per-element cipher coordinates: `analyses/elements/<Z:03d>_<Symbol>/summary.json` (this work, 2026-05-18)
- Ground-state J table: NIST ASD ground-level data, embedded in `scripts/f_phot_2_atomic_polarizability.py`'s `GROUND_J` dict
- Reproducibility script: `scripts/f_phot_2_atomic_polarizability.py` (pure stdlib, seed 20260518)
- Data: `data/atomic_polarizability/_table.csv`, `data/atomic_polarizability/_results.json`

## Cross-refs and downstream actions

- Companion to `[[finding_84_f_phot_1_stage_a_nist_clustering]]` and `[[finding_87_f_phot_1_stage_a_cipher_native]]`: the audit trail of cipher-on-atoms tests. F-PHOT-1 Stage A vocabulary-axis HONEST_NEG, F-PHOT-2 geometric-axis INTERMEDIATE — neither is a strong cipher rescue at the atomic level.
- Amends `[[project_cipher_two_axis_domain_split]]`: the topological-axis-on-atoms region is partially native (categorical labels VALIDATED, magnitude scaling INTERMEDIATE).
- The Compton-de-Broglie reframing (`[[project_compton_debroglie_cipher_filter_reframing]]`) is now empirically pinned: predicts categorical anisotropy correctly (P1, P2 VALIDATED), under-predicts the quantitative magnitude axis (P3 INTERMEDIATE). The reframing remains as a partial-success methodology direction, not a strong validation.
- Within-period P3 sub-test (not pre-registered, follow-up only) — a natural next stage.
- F-PHOT-3 candidate: full tensor-decomposition test on the open-shell atoms in Hattig-Hess 1995 plus newer Mitroy 2010 review data. P1/P2/P4 would be re-tested at the actual tensor level rather than via ground-term inference.
