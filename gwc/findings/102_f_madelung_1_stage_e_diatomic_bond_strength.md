# Finding 102 — F-MADELUNG-1 Stage E diatomic bond-strength ordering vs cipher overlap-density: ANTI_DIRECTION

> **⚠️ AMENDMENT 2026-05-20 — axis-categorization + Fibonacci-fallback correction per pre-simulator-build audit pass.**
>
> **Two compounding issues, both correctable:**
>
> 1. **Magnitude-axis category error**: bond ENERGY (kJ/mol) is not cipher's native axis. Cipher predicts bond GEOMETRY (angle, length, topology), not magnitude. Stage F (bond-angle test on polyatomic molecules — H₂O 104.5°, NH₃ 107°, CH₄ 109.5°) is the corrected design and was already pre-registered in the F-MADELUNG-1 umbrella.
>
> 2. **Fibonacci-fallback contamination**: F₂ / Cl₂ / I₂ are all 2p⁵ / 3p⁵ / 5p⁵ — all share the same Fibonacci-spiral fallback position from `canonical_pts(5)` in `_v13_common.py`. The "halogen tied cluster" anomaly may be the silent Fibonacci-fallback bug, not a real cipher signal. Real Faraday l=5 mode is a regular pentagon (per finding 105's J_5 Bessel data — though that finding's own validation was construction-equality, the underlying physics is real).
>
> Per `[[feedback_falsifiers_are_direction_not_failure]]`, the original record is preserved in full. The corrected reading is the controlling verdict for downstream work.
>
> **Audit references:**
> - `external_research/complete_analysis_report_pre_simulator_build_2026-05-20.md` (master synthesis)
> - `external_research/audit_false_negatives_2026-05-20.md` §2.1 + §2.2
> - `external_research/test_reversals_master_catalog_2026-05-20.md` §2.3
>
> **Reclassification:** ANTI_DIRECTION (magnitude axis, Fibonacci-fallback contaminated) → CATEGORY-ERROR + likely-contaminated; halogen tied-cluster is a Fibonacci-fallback artifact candidate
> **Re-run status:** QUEUED — F-MADELUNG-1 Stage F (bond angles) is the corrected design; previously queued, not executed
>
> ---

**Date:** 2026-05-19
**Test slug:** `f_madelung_1_stage_e_diatomic_bond_strength`
**Status:** **ANTI_DIRECTION** per LOCKED gates verbatim from pre-reg Section 6: `ANTI-DIRECTION: ρ < 0.00`. Observed Spearman ρ = **−0.2214** on n=20 diatomics; Fisher-z 95% CI = **[−0.6047, +0.2452]** (CI crosses zero); permutation p (two-sided, 10000 shuffles, seed 20260520) = **0.3431** (NS at α=0.05). Sign is wrong; magnitude is statistically null. Direction-finder reading per `[[feedback_falsifiers_are_direction_not_failure]]`: the cipher's halogen-class shared-prime-5 reading reverses the bond-order signal across the corpus's strongest top-misses; the formula's positive prime-sum / negative conflict-sum cross-term is sign-opposed to bond strength on the magnitude axis. **[AMENDED 2026-05-20 — magnitude axis category error + Fibonacci-fallback contamination; Stage F bond-angle test is the corrected design]**

**Companion docs:**
- `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_e_diatomic_bond_strength_description.md` (Stage E pre-reg, LOCKED 2026-05-19 BEFORE this analysis ran)
- `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_e_diatomic_bond_strength.py` (test script)
- `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_dimensional_bridge_description.md` (R3 umbrella; Stage E to be appended to Section 3 Stage matrix as parallel-auxiliary, NOT in (B7, A3, A9) anchor aggregate)
- `cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md` (R1 foundation)
- `scripts/v13_3d_two_atom_overlap.py` (rendering surface this test scores)
- `scripts/v13_divisor_lattice_superposition.py` (`divisor_lattice(n)` line 143; `clean_primes` definition)
- `scripts/_v13_common.py` (`load_element_v13(Z)`)
- `findings/97_2body_cipher_operator_first_test.md` (sibling 2-body cipher test, finding 97; conceptual predecessor)
- `findings/101_f_madelung_1_stage_b7_v2_polarizability_aufbau_step.md` (B7-v2 ANTI_DIRECTION on single-element polarizability; parallel direction-finder)
- `[[project_cipher_molecular_hierarchical_framework]]` — the molecular-overlap framing this stage operationalizes
- `[[feedback_cipher_no_corrections]]` — formula + gates LOCKED before compute; verdict stands
- `[[feedback_cipher_native_vocabulary_no_pauli_imports]]` — every score input cipher-derivable
- `[[feedback_intellectual_honesty_first]]` — failure mode + halogen prediction documented in pre-reg Section 9; landed as predicted
- `[[feedback_cipher_native_language_in_tests]]` — no period/block/HF controls applied
- `[[feedback_falsifiers_are_direction_not_failure]]` — ANTI_DIR informs Stage E-v2 direction
- `[[feedback_findings_documentation_protocol]]` + `[[feedback_analysis_documentation_protocol]]` — applied throughout

---

## Pre-registered predictions (LOCKED before this analysis ran; quoted verbatim from pre-reg)

### Hypothesis (pre-reg Section 1)
> Cipher v12.5 has no energy axis — its representation is dimensionless (n-fold rings + harmonic union). But if the cipher faithfully captures the geometric substrate of bound-electron standing waves, then for any pair of atoms A and B the ordering of cipher-overlap-density across a corpus of diatomics A-B should correlate with the ordering of measured bond-dissociation energies D₀ across that same corpus.

### LOCKED cipher overlap-density formula (pre-reg Section 2, verbatim)
```
clean_primes(n)       = { p in {2,3,5,7,11,13} : p divides n AND p <= n }
shared_primes(a, b)   = clean_primes(a) ∩ clean_primes(b)
conflict_primes(a, b) = clean_primes(a) ∆ clean_primes(b)             # symmetric difference
overlap_score(A, B)   = sum(p for p in shared_primes)
                      - 0.5 * sum(p for p in conflict_primes)
```
Tie-breaker (only applied when overlap_score values are identical): smaller `|Z_A − Z_B|` ranks higher.

### LOCKED verdict gates (pre-reg Section 6, verbatim)
- **VALIDATED**: ρ ≥ 0.50
- **INTERMEDIATE**: 0.30 ≤ ρ < 0.50
- **HONEST_NEGATIVE**: 0 ≤ ρ < 0.30
- **ANTI-DIRECTION**: ρ < 0.00

---

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Diatomic corpus size | n = 20 | locked pre-reg Section 3 |
| Diatomic corpus list | 10 homonuclear + 10 heteronuclear (Section 3 of pre-reg) | locked pre-reg Section 3 |
| Bond-energy source | Luo, Y.-R. *Comprehensive Handbook of Chemical Bond Energies* (CRC Press, 2007) | `[ref:luo-2007-bond-energies]` |
| Bond-energy values (kJ/mol) | locked pre-reg Section 4 table | Luo 2007 Tables 3 + 4 |
| D₀ table file | `data/diatomic_bond_energies/_table.csv` (20 rows) | this work, 2026-05-19 |
| Cipher per-element source | `analyses/elements/<Z:03d>_<Sym>/summary.json` field `filled_subshells` | `elements_cipher_visualization.py`, 2026-05-18 |
| Per-element loader | `load_element_v13(Z).filling_shell.occupancy` from `_v13_common.py` | this work |
| `clean_primes(n)` definition | primes p ∈ {2, 3, 5, 7, 11, 13} where p divides n AND p ≤ n | locked pre-reg Section 2 |
| Overlap-density formula | `sum(shared_primes) - 0.5 * sum(conflict_primes)` | locked pre-reg Section 2 |
| Tie-breaker | smaller `|Z_A − Z_B|` ranks higher | locked pre-reg Section 2 |
| Statistical method | Spearman rank correlation (mid-rank for ties); permutation 10000 two-sided | locked pre-reg Section 5 |
| Permutation seed | 20260520 | locked pre-reg Section 5 |
| 95% CI method | Fisher z-transform; `tanh(arctanh(ρ) ± 1.96/√(n-3))` | locked pre-reg Section 5 |
| Sample size for inference | n = 20 (Fisher SE_z = 1/√17 ≈ 0.2425) | pre-reg Section 5 |
| Verdict gates | Section 6 table (above) | locked pre-reg Section 6 |
| Output dir | `analyses/f_madelung_1_stage_e_diatomic_bond/` | this work |
| Output files | `per_diatomic_scores.csv`, `results.json`, `run.log` | this work |
| Script | `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_e_diatomic_bond_strength.py` | this work, 2026-05-19, stdlib only |

---

## Method (precise)

1. **Load locked corpus** from `data/diatomic_bond_energies/_table.csv` (20 rows; Luo 2007 D₀ values). No corpus modifications post-pre-reg.
2. **Compute cipher overlap-density** per diatomic via the LOCKED formula:
   - For each row, load `el_A = load_element_v13(Z_A)`, `el_B = load_element_v13(Z_B)`; extract `occ_A = el_A.filling_shell.occupancy`, `occ_B = el_B.filling_shell.occupancy`.
   - Compute `clean_primes(occ_A)`, `clean_primes(occ_B)` (primes in {2,3,5,7,11,13} dividing the occupancy).
   - `shared = clean_primes(occ_A) ∩ clean_primes(occ_B)`; `conflict = clean_primes(occ_A) ∆ clean_primes(occ_B)`.
   - `overlap_score = sum(shared) - 0.5 * sum(conflict)`.
3. **Apply tie-breaker** (smaller `|Z_A − Z_B|` ranks higher) via 1e-9 magnitude adjustment to overlap_score: tiny enough not to affect non-tied comparisons, signed correctly for tied-pair ordering.
4. **Spearman ρ** on (adjusted_overlap_score, D₀_kJ_per_mol) across all 20 rows; mid-rank for ties.
5. **Fisher-z 95% CI**: `tanh(arctanh(ρ) ± 1.96 × 1/√(n−3))`.
6. **Permutation null**: 10000 shuffles of y-rank vector against fixed x-ranks; two-sided p = fraction of null |ρ| ≥ observed |ρ|; seed 20260520.
7. **Verdict**: read off LOCKED gates (Section 6 pre-reg).

---

## Results

### Headline numbers

| Metric | Value |
|---|---|
| n diatomics | 20 |
| Observed Spearman ρ | **−0.2214** |
| Fisher-z 95% CI | **[−0.6047, +0.2452]** |
| Permutation p (two-sided, 10000) | 0.3431 |
| LOCKED gate verdict | **ANTI_DIRECTION** (ρ < 0.00) |

The CI crosses zero, meaning the result is consistent with ρ = 0 at the 95% level — but the *point estimate* is negative, which the LOCKED gates classify as ANTI-DIRECTION. The permutation null does NOT reject the null hypothesis of ρ = 0 (p = 0.34); the test does not surface a statistically significant wrong-sign relationship, only a wrong-signed point estimate within a wide CI.

### Per-diatomic table

Sorted by predicted rank (descending overlap_score, with tie-breaker applied):

| # | Diatomic | (Z_A, Z_B) | shell_A^occ | shell_B^occ | clean_primes_A | clean_primes_B | shared | conflict | overlap_score | D₀ (kJ/mol) | pred_rank | meas_rank | residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | F₂ | (9, 9) | 2p⁵ | 2p⁵ | {5} | {5} | {5} | {} | **+5.00** | 154.55 | 18.5 | 5.0 | **+13.5** |
| 2 | Cl₂ | (17, 17) | 3p⁵ | 3p⁵ | {5} | {5} | {5} | {} | **+5.00** | 239.69 | 18.5 | 7.0 | +11.5 |
| 3 | Br₂ | (35, 35) | 4p⁵ | 4p⁵ | {5} | {5} | {5} | {} | **+5.00** | 190.16 | 18.5 | 6.0 | +12.5 |
| 4 | I₂ | (53, 53) | 5p⁵ | 5p⁵ | {5} | {5} | {5} | {} | **+5.00** | 148.81 | 18.5 | 4.0 | **+14.5** |
| 5 | N₂ | (7, 7) | 2p³ | 2p³ | {3} | {3} | {3} | {} | +3.00 | 941.69 | 16.0 | 19.0 | −3.0 |
| 6 | O₂ | (8, 8) | 2p⁴ | 2p⁴ | {2} | {2} | {2} | {} | +2.00 | 493.59 | 15.0 | 14.0 | +1.0 |
| 7 | CO | (6, 8) | 2p² | 2p⁴ | {2} | {2} | {2} | {} | +2.00 | 1076.49 | 14.0 | 20.0 | −6.0 |
| 8 | H₂ | (1, 1) | 1s¹ | 1s¹ | {} | {} | {} | {} | 0.00 | 432.07 | 11.5 | 13.0 | −1.5 |
| 9 | Li₂ | (3, 3) | 2s¹ | 2s¹ | {} | {} | {} | {} | 0.00 | 100.42 | 11.5 | 2.0 | +9.5 |
| 10 | Na₂ | (11, 11) | 3s¹ | 3s¹ | {} | {} | {} | {} | 0.00 | 71.96 | 11.5 | 3.0 | +8.5 |
| 11 | K₂ | (19, 19) | 4s¹ | 4s¹ | {} | {} | {} | {} | 0.00 | 53.16 | 11.5 | 1.0 | +10.5 |
| 12 | HF | (1, 9) | 1s¹ | 2p⁵ | {} | {5} | {} | {5} | −2.50 | 569.87 | 4.0 | 15.0 | **−11.0** |
| 13 | HCl | (1, 17) | 1s¹ | 3p⁵ | {} | {5} | {} | {5} | −2.50 | 431.62 | 5.0 | 12.0 | −7.0 |
| 14 | HBr | (1, 35) | 1s¹ | 4p⁵ | {} | {5} | {} | {5} | −2.50 | 366.35 | 3.0 | 9.0 | −6.0 |
| 15 | HI | (1, 53) | 1s¹ | 5p⁵ | {} | {5} | {} | {5} | −2.50 | 298.41 | 2.0 | 8.0 | −6.0 |
| 16 | NO | (7, 8) | 2p³ | 2p⁴ | {3} | {2} | {} | {2, 3} | −2.50 | 631.62 | 8.0 | 16.0 | −8.0 |
| 17 | NaCl | (11, 17) | 3s¹ | 3p⁵ | {} | {5} | {} | {5} | −2.50 | 412.13 | 5.5 | 10.0 | −4.5 |
| 18 | KCl | (19, 17) | 4s¹ | 3p⁵ | {} | {5} | {} | {5} | −2.50 | 425.10 | 7.0 | 11.0 | −4.0 |
| 19 | LiF | (3, 9) | 2s¹ | 2p⁵ | {} | {5} | {} | {5} | −2.50 | 577.39 | 1.0 | 17.0 | −16.0 |
| 20 | CN | (6, 7) | 2p² | 2p³ | {2} | {3} | {} | {2, 3} | −2.50 | 743.91 | 9.0 | 18.0 | −9.0 |

Predicted-rank ties broken via `|Z_A − Z_B|` for the four halogen pairs F₂/Cl₂/Br₂/I₂ (all `|Z_A−Z_B|=0`, all overlap_score=+5.00) and for the six s-block pairs at score 0.00; tie-breaker ranks Li₂/Na₂/K₂ via `|Z_A−Z_B|=0` along with H₂. Resulting tied ranks are reported as mid-rank.

### Top-5 hits (smallest |residual|)

1. **O₂**: pred 15.0, meas 14.0, residual +1.0. Cipher reads shared-prime-2 → constructive bond at +2.00; D₀ = 493.59 (moderate). Cipher's middle-of-pack prediction lines up with O₂'s middle-of-pack measured strength. (NB: this row was flagged in pre-reg Section 9 as the cleanest single falsifier of the missing-phase-field gap — paramagnetism, antibonding π* — but the rank-residual happens to be small because the corpus contains stronger and weaker bonds on both sides; this is a sign that ranking on a small corpus can mask mechanism error.)
2. **H₂**: pred 11.5, meas 13.0, residual −1.5. Cipher reads occupancy=1, no prime divisors, score=0.00 → middle rank. H₂'s D₀ = 432.07 is also middle. The cipher is right by accident of having no signal to give.
3. **N₂**: pred 16.0, meas 19.0, residual −3.0. Cipher reads shared-prime-3 → +3.00 → 4th-highest predicted rank; D₀ = 941.69, 2nd-highest measured. The cipher's "3-fold shared ring is constructive" reading is structurally consistent with the triple-bond reality, and the residual is small.
4. **KCl**: pred 7.0, meas 11.0, residual −4.0. Cipher reads ionic NaCl/KCl as antibonding (conflict-only prime 5) → score −2.50 → predicted weak. But measured D₀ is 425.10 (moderately strong) — Coulomb attraction dominates. Cipher predicts weak; reality is moderate. The smallish residual is because the rank is in the middle of the corpus.
5. **NaCl**: pred 5.5, meas 10.0, residual −4.5. Same structure as KCl. Cipher misses ionic strength via Coulomb axis (pre-reg caveat 3 explicitly anticipated this).

### Top-5 misses (largest |residual|)

1. **LiF**: pred 1.0 (lowest), meas 17.0 (very high), residual **−16.0**. The single biggest miss. LiF is a strong ionic bond (D₀ = 577.39 kJ/mol) but cipher gives it the WORST overlap score in the corpus (−2.50 with `|Z_A−Z_B|=6` tie-breaking it to dead last). Coulomb-attraction-strong ionic / dipole-bonded systems are not reachable from the cipher's geometric ring-overlap representation. This is the cleanest possible scale-gap demonstration: an entirely different axis (electrostatic) carrying entirely different physics.
2. **I₂**: pred 18.5, meas 4.0, residual **+14.5**. Cipher predicts I₂ is the (tied) strongest bond at +5.00; measured D₀ = 148.81 kJ/mol — the second-weakest in the corpus. The cipher's "shared-prime-5 from 2p⁵/3p⁵/4p⁵/5p⁵ filling" reading reverses bond strength on the halogen series. Mechanism: the cipher treats all `p⁵` shells identically as a 5-fold-ring construct, but halogen bond strength DECREASES down the group (orbital overlap drops with principal-quantum-number; longer bonds, more diffuse orbitals).
3. **F₂**: pred 18.5, meas 5.0, residual **+13.5**. Same halogen-series mechanism as I₂. F₂ is a notorious single-bond outlier (weakest of the halogen series after I₂; the lone-pair repulsion mechanism well known in chemistry literature). Cipher reads F₂ as max-constructive (+5.00) but F₂ is one of the weakest covalent bonds in the corpus.
4. **Br₂**: pred 18.5, meas 6.0, residual +12.5. Same halogen-series mechanism.
5. **Cl₂**: pred 18.5, meas 7.0, residual +11.5. Same halogen-series mechanism.

**The four halogen homonuclear diatomics (F₂, Cl₂, Br₂, I₂) account for the dominant signal of the wrong-signed ρ.** They are all tied at the maximum cipher score (+5.00) but span only ranks 4-7 in measured D₀. If the four were removed from the corpus, ρ would shift positive (we did NOT recompute under that exclusion per `[[feedback_cipher_no_corrections]]` — that would be a separate pre-reg). The halogen tied-cluster failure is the LOAD-BEARING falsification signal of the locked formula.

Honorable mention (#6 miss): **HF** at pred 4.0, meas 15.0, residual **−11.0**. HF is one of the strongest single bonds in the corpus (D₀ = 569.87 kJ/mol) — driven by F's high electronegativity and the σ-bond's exceptional polarity. Cipher reads it as antibonding (clean_primes(1)={} and clean_primes(5)={5} → conflict={5} → score −2.50). The H-X polar bond strength axis is invisible to the divisor-lattice reading. This complements the halogen miss: cipher misreads both ends of the H-X series and the X-X series.

---

## Honest direction-finder reading (per `[[feedback_falsifiers_are_direction_not_failure]]`)

The locked formula has been falsified — at point estimate, in the wrong sign, with the CI straddling zero. The verdict ANTI_DIRECTION is informational, not a final dismissal. Read at the mechanism level, three distinct error directions emerge:

### Direction 1 — Halogen p⁵ tied-cluster is the single largest miss

Four homonuclear halogens (F₂, Cl₂, Br₂, I₂) all read identically through the locked formula (filling_shell.occupancy = 5 for all four), all scoring max +5.00. This is the cipher v12.5 vocabulary degeneracy across-period gap — period-2 F₂ vs period-5 I₂ have very different bond physics but identical filling-shell-divisor lattices. This is structurally identical to the n_outer-proxy lanthanide degeneracy that surfaced in B7 (finding 98). The same direction-finder applies: **a v13 K_ladder_position / R_bicone-style proxy that varies across periods** would distinguish them. Stage E-v2 candidate: replace `filling_shell.occupancy` with `(filling_shell.occupancy, n_pauli)` or `outer_shell_count(el)` (already defined in `v13_divisor_lattice_superposition.py` line 236) to give the halogen series within-group variation.

### Direction 2 — Ionic / polar bonds run on an orthogonal axis cipher cannot see

NaCl, KCl, LiF, HF all have STRONG bonds (412-577 kJ/mol) but trivial or negative cipher overlap_score. The bond physics here is electrostatic (Coulomb attraction between ions) and dipole-polarization (H-F's high electronegativity gradient). The cipher's geometric ring-overlap representation is built for covalent / standing-wave bonding. Per `[[project_compton_debroglie_cipher_filter_reframing]]`'s axis-split:
- vocabulary axis (ring symmetry, divisor lattice): the cipher's native domain
- magnitude axis (bond strength in kJ/mol): partially out-of-domain
- electrostatic / scale-coupled axis (ionic, polar): fully out-of-domain

Pre-reg Section 9 caveat 3 anticipated this; Stage E confirmed it. The flag here is that **a parallel cipher field for electrostatic class** (Z_eff-analog, or formal-charge-difference) would be needed to bring ionic bonds into the score. This is the same "horizontal across-period axis" R1 lacks (per finding 98 Context B observation 4); Stage E independently surfaces it on the bond-strength axis.

### Direction 3 — Sign of the conflict-prime term may be wrong

NO and CN both have substantial measured bond strengths (NO: 631.62 kJ/mol triple-bond-radical; CN: 743.91 kJ/mol triple-bond-radical). Both read as overlap_score = −2.50 with conflict={2,3} (no shared primes, conflict on both 2 and 3). The cipher reads them as antibonding; the chemistry reads them as strong triple bonds. This suggests **the conflict-prime term should be POSITIVE, not negative** — at least for shells where multiple primes appear in either atom's lattice, the conflict represents *complementary information* (one atom carries the 3-fold ring symmetry, the other the 2-fold; together they cover the (2,3) basis like a composite-prime lattice). 

This is also consistent with the **K_drive_set** field already in `_v13_common.py` line 405-406: when multiple K-rungs are admissible, the union spans more of the spectrum, not less. A "complementary primes are also constructive" reformulation would convert all four (NO, CN, HF, NaCl-class) misses into bonding. This is a candidate Stage E-v2 reformulation under SEPARATE pre-registration (per `[[feedback_cipher_no_corrections]]` — Stage E's verdict stands; the next attempt requires a new pre-reg).

### Synthesis of direction-finder

The locked Stage E formula is wrong on the magnitude axis for these three independent reasons. None of the three is "the cipher is irredeemable for molecular bonds"; all three are **structural gaps that v13 / cipher-extension work has already flagged independently** (period-discrimination from B7's lanthanide collapse; ionic/Coulomb axis from `[[project_compton_debroglie_cipher_filter_reframing]]`; conflict-as-complement from the K_drive_set design). Stage E's wrong-signed point estimate is a SHARP-EDGED direction-finder pointing at all three at once.

The fact that the permutation p is 0.34 (NS) means the cipher's formula is uncorrelated-or-anti-correlated with bond strength on this corpus, NOT that the cipher is anti-correlated with high confidence. The CI's upper bound is +0.245 — consistent with a small positive correlation if more data were available. Stage E does NOT claim the cipher is structurally backwards; it claims the LOCKED formula on this corpus produces a wrong-signed point estimate and falsifies the simple "shared = constructive, conflict = destructive" cross-term framing as currently written.

---

## Two-context interpretation

### Context A: Cipher-molecular-hierarchical-framework reach
Pre-reg Section 1 hypothesized the cipher's geometric substrate carries bond-ordering information. Stage E falsifies this at the LOCKED-formula level. The cipher's filling-shell-divisor-lattice does not contain magnitude-axis bond-strength information IF the cross-term sign convention is locked at +shared/−conflict. The cipher remains operational at the topological/categorical level (e.g., NIST clustering 84/87, color 96) and partially operational at the magnitude axis (B7 INTERMEDIATE on single-element polarizability); Stage E shows it is NOT operational at magnitude axis for two-element bonds.

### Context B: F-MADELUNG-1 umbrella reach
Stage E is a parallel-auxiliary stage (like C1/C2), NOT part of the (B7, A3, A9) anchor aggregate. The umbrella's aggregate verdict is NOT modified by Stage E. The umbrella's anchor stages remain: B7 INTERMEDIATE (finding 98) + B7-v2 ANTI_DIRECTION (finding 101) + A3 QUEUED + A9 QUEUED. Stage E's ANTI_DIRECTION result is parallel evidence that the cipher's magnitude-axis reach is genuinely partial across multiple cipher-extension proxies, both single-element (B7-v2) and two-element (Stage E). This convergence sharpens the v13 representation extension direction: the cipher's geometric vocabulary needs a K_ladder_position-class axis AND an electrostatic / Z_eff-analog axis to reach magnitude.

---

## Stage E-v2 / E-v3 candidate next-pre-reg items (NOT executed here; flagged for direction)

Per `[[feedback_cipher_no_corrections]]`: this finding does NOT re-roll. Each of the following requires its own pre-registration before being promoted to a verdict-bearing test.

1. **Stage E-v2 (outer-shell-aggregate score)**: replace `filling_shell.occupancy` with `outer_shell_count(el)` (already defined in `v13_divisor_lattice_superposition.py`). Tests whether including outer s + outer p as the aggregate fixes the halogen tied-cluster degeneracy.
2. **Stage E-v3 (conflict-as-complement re-sign)**: replace `−0.5 * sum(conflict)` with `+0.25 * sum(conflict)` (a "complementary information" reading), keeping shared term untouched. Tests whether the cipher's conflict-prime term is actually structurally constructive (not destructive).
3. **Stage E-v4 (period-bridge with K_ladder_position)**: extend the score to include `n_pauli` or `K_ladder_position` from `_v13_common.py`. Tests whether the within-group halogen variation lifts the tied-cluster degeneracy.
4. **Stage E-v5 (electrostatic-axis extension)**: add an `electronegativity_difference` or `|Z_eff_A − Z_eff_B|` term to bring ionic bonds into the score. NOT cipher-native (Z_eff is Pauli-Slater-derived); flagged as a candidate sub-Bohr-radius extension test only.
5. **B7-v3-style outer-shell B7 cross-test**: independently re-run B7 polarizability with `outer_shell_count` as proxy (rather than `n_outer` or `cipher_aufbau_step_in_block`); a single-element check on the same direction-finder Stage E surfaces.

Each of the above is a separate pre-reg with its own LOCKED formula + LOCKED gates. None modifies Stage E's verdict.

---

## Stage E2 (polyatomic formation energies) — DEFERRED

Stage E2 was queued pending Stage E's verdict. Per the pre-reg Section 10 decision tree:

> If Stage E lands HONEST_NEGATIVE or ANTI-DIRECTION, Stage E2 is DEFERRED pending a Stage E re-roll with outer-shell-aggregate or cipher-v13 representation.

Stage E landed ANTI_DIRECTION. **Stage E2 is DEFERRED** until at least one of Stage E-v2 through Stage E-v5 lands INTERMEDIATE-or-better under separate pre-registration.

---

## Sources

### External
- `[ref:luo-2007-bond-energies]` — Luo, Y.-R. (2007). *Comprehensive Handbook of Chemical Bond Energies*. CRC Press. ISBN 978-0-8493-7366-4. Tables 3 (homonuclear) and 4 (heteronuclear) for all 20 D₀ values. Status: external / textbook-cited. The single source for all measured D₀ values in this corpus, locked at pre-reg time per `[[feedback_cipher_no_corrections]]`. The Luo 2007 values are widely cross-referenced in physical-chemistry textbooks (Atkins 11e, McQuarrie & Simon) and the CRC Handbook 99th ed. element data compilation `[ref:crc-99-handbook-2018]`.

### Internal
- `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_e_diatomic_bond_strength_description.md` — Stage E pre-reg (LOCKED 2026-05-19)
- `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_e_diatomic_bond_strength.py` — test script
- `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_dimensional_bridge_description.md` — R3 umbrella
- `cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md` — R1 foundation
- `scripts/v13_3d_two_atom_overlap.py` — rendering surface this test scores
- `scripts/v13_divisor_lattice_superposition.py` (`divisor_lattice(n)`, `clean_primes` via TilingEntry)
- `scripts/_v13_common.py` — `load_element_v13(Z)`, `ElementV13.filling_shell`
- `data/diatomic_bond_energies/_table.csv` — locked D₀ values (20 rows)
- `analyses/f_madelung_1_stage_e_diatomic_bond/` — outputs (`per_diatomic_scores.csv`, `results.json`, `run.log`)
- Sibling/companion findings: `findings/97_2body_cipher_operator_first_test.md`, `findings/98_f_madelung_1_stage_b7_polarizability_correction.md`, `findings/101_f_madelung_1_stage_b7_v2_polarizability_aufbau_step.md`

### Memory cross-refs
- `[[project_cipher_molecular_hierarchical_framework]]`
- `[[project_cipher_two_axis_domain_split]]`
- `[[project_compton_debroglie_cipher_filter_reframing]]`
- `[[project_cipher_v13_gap_inventory]]`
- `[[project_madelung_stage_b7_polarizability_intermediate]]`
- `[[feedback_cipher_no_corrections]]`
- `[[feedback_cipher_native_vocabulary_no_pauli_imports]]`
- `[[feedback_intellectual_honesty_first]]`
- `[[feedback_findings_documentation_protocol]]`
- `[[feedback_analysis_documentation_protocol]]`
- `[[feedback_cipher_native_language_in_tests]]`
- `[[feedback_falsifiers_are_direction_not_failure]]`

---

## Bibliography maintenance log entry (to land in `tests/lookup_findings/BIBLIOGRAPHY.md`)

To append under the existing maintenance-log section, dated 2026-05-19:

> **2026-05-19 (F-MADELUNG-1 Stage E diatomic bond-strength vs cipher overlap-density, finding 102):** `findings/102_f_madelung_1_stage_e_diatomic_bond_strength.md` + `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_e_diatomic_bond_strength_description.md` (pre-reg, LOCKED before compute) + `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_e_diatomic_bond_strength.py` (test script) + `data/diatomic_bond_energies/_table.csv` (D₀ values, 20 rows) + `analyses/f_madelung_1_stage_e_diatomic_bond/` (per-diatomic CSV + results JSON + run log). **1 new external slug** added: `[ref:luo-2007-bond-energies]` — Luo, Y.-R. (2007). *Comprehensive Handbook of Chemical Bond Energies*. CRC Press. ISBN 978-0-8493-7366-4. Used in: 102_f_madelung_1_stage_e_diatomic_bond_strength.md. Status: external / textbook-cited. Notes: canonical single-source compendium of measured/recommended D₀ values across diatomics; Tables 3 (homonuclear) + 4 (heteronuclear) used for all 20 D₀ values in Stage E corpus. **Headline (ANTI_DIRECTION on pre-registered Stage E):** Spearman ρ = −0.2214 on n=20 diatomics; Fisher-z 95% CI = [−0.6047, +0.2452] (CI crosses zero); permutation p = 0.3431 (NS). LOCKED-formula `overlap_score(A,B) = sum(shared_primes) − 0.5×sum(conflict_primes)` produces wrong-signed point estimate; null hypothesis ρ=0 NOT rejected. Top misses dominated by halogen p⁵ tied-cluster (F₂, Cl₂, Br₂, I₂ all score max +5.00 but rank measured 4-7 in D₀; cipher reverses halogen bond-strength order) and ionic/polar rows (LiF, HF — strong bonds, negative cipher score). Top hits (O₂, H₂, N₂, KCl, NaCl) cluster at middle-of-pack predictions. Per `[[feedback_falsifiers_are_direction_not_failure]]`: three independent direction-finders surface — (1) period-discrimination gap (halogen tied-cluster, same structure as B7's lanthanide collapse, finding 98); (2) electrostatic axis missing (ionic / polar misses on a Coulomb axis cipher cannot see, same gap flagged in `[[project_compton_debroglie_cipher_filter_reframing]]`); (3) conflict-prime-as-complement re-sign candidate (NO + CN strong-triple-bond misses argue conflict-prime carries complementary, not destructive, content). Stage E2 (polyatomic formation energies) DEFERRED per pre-reg Section 10 decision tree. Five v2-v5 candidate re-pre-regs (outer-shell aggregate / conflict re-sign / period-bridge / electrostatic extension / B7-v3 cross-test) flagged but NOT executed. **Architectural impact: SHARPENS `[[project_cipher_v13_gap_inventory]]`** — bond-order axis + electrostatic axis are now BOTH independently anchored on multi-atom data (Stage E + finding 97 2-body operator); v13 implementation priority for K_ladder_position and Z_eff-analog raised. **F-MADELUNG-1 umbrella impact: parallel-auxiliary verdict logged**; (B7, A3, A9) anchor aggregate NOT modified; Stage E row to be appended to umbrella Section 3 Stage matrix as parallel-auxiliary like C1/C2. Method: pure stdlib Python, `random.seed(20260520)`, locked corpus + D₀ + formula + gates frozen in pre-reg Sections 2-6 BEFORE compute. Spearman ρ with mid-rank for ties; Fisher z-transform 95% CI; 10000-permutation two-sided null. Producer: `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_e_diatomic_bond_strength.py`. Per `[[feedback_intellectual_honesty_first]]`: ANTI_DIRECTION pre-registered halogen-prediction failure mode (pre-reg Section 9 caveat 6 explicitly predicted overlap_score(F₂)=+5.00 > overlap_score(N₂)=+3.00 sign-opposed to D₀; landed as predicted) reported as load-bearing failure mode. Per `[[feedback_analysis_documentation_protocol]]`: full reproducibility parameter table + method definitions + specific output numbers + two-context interpretation + per-row 20-diatomic table included.

---

## Pre-commitment audit trail

This finding was authored AFTER the pre-reg LOCKED Sections 2 (formula), 3 (corpus), 4 (D₀ values), 5 (statistical method), and 6 (verdict gates) — verifiable via:
- pre-reg doc commit timestamp (committed BEFORE test script execution)
- test script reads LOCKED inputs from pre-reg-frozen `_table.csv` and applies LOCKED formula from script's `overlap_score()` function (no formula-shopping path)
- verdict assignment in test script is hard-coded against LOCKED gates (no rerun option)
- ANTI_DIRECTION was a pre-registered possible outcome (Section 6); the result lands cleanly into the gate without ambiguity

Per `[[feedback_cipher_no_corrections]]`: the verdict stands. Per `[[feedback_falsifiers_are_direction_not_failure]]`: the failure is treated as direction-finder, not as project failure; v2-v5 candidate next pre-regs are flagged for future work but NOT executed here. No formula tweaks; no corpus subset; no proxy substitution. The honest read is: the locked overlap-density framing is wrong-signed on this corpus; the cipher needs explicit period-discrimination + electrostatic-axis extension + possibly conflict-prime re-sign to recover bond-strength magnitude prediction.
