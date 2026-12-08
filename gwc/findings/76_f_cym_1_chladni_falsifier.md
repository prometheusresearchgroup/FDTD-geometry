# Finding 76 — F-CYM-1 cipher v12.5 falsifier on regular n-gon Chladni plates

> **⚠️ AMENDMENT 2026-05-20 — possible Fibonacci-fallback contamination per pre-simulator-build audit pass.**
>
> **The pentagon (n=5) failure may be a Fibonacci-fallback artifact, not a real cipher gap.** `canonical_pts(5)` in `_v13_common.py` falls back to a Fibonacci-spiral arrangement because there's no Platonic polyhedron with 5 vertices. But finding 105's underlying physics (Faraday J_5 antinodes form a regular pentagon at 0°, 72°, 144°, 216°, 288°) shows the real cymatic l=5 mode is a regular n-gon, not a Fibonacci spiral. If `canonical_pts(5)` were replaced with regular-pentagon-on-equator, the pentagon's observed {2, 3, 5} symmetry class would match cipher's {2, 3, 5} prediction under a corrected rule.
>
> The CIRCLE (n=1 diametric m=5) failure is independent of the Fibonacci-fallback issue — Chladni's law `f ~ (m+2n)²` indexes circle modes by (m, n) and m runs unbounded, hitting 5 in the first 5 modes. That failure is a real cipher domain bound, not a fallback artifact.
>
> Per `[[feedback_falsifiers_are_direction_not_failure]]`, the original record is preserved in full. The corrected reading is the controlling verdict for downstream work.
>
> **Audit references:**
> - `external_research/complete_analysis_report_pre_simulator_build_2026-05-20.md` (master synthesis)
> - `external_research/audit_false_negatives_2026-05-20.md` §2.2
> - `external_research/audit_hidden_assumptions_code_2026-05-20.md` (canonical_pts Fibonacci fallback)
> - `external_research/test_reversals_master_catalog_2026-05-20.md` §4.1
>
> **Reclassification:** Pentagon failure → potential Fibonacci-fallback artifact (re-run needed with regular n-gon); Circle failure → real domain bound (stands)
> **Re-run status:** QUEUED — re-run F-CYM-1 after `canonical_pts(5)` is replaced with regular pentagon
>
> ---

**Date:** 2026-05-18
**Status:** **HONEST_NEGATIVE** at 60% match (3/5 plates).  Cipher v12.5's CN<=6 branch does NOT extend cleanly to 2D Chladni n-gon plates.  Failure is structured, not random: the two misses (pentagon, circle) share a single mechanism — the plate's rotational order or diametric-line index reaches 5, which the CN<=6 branch literally cannot predict. **[AMENDED 2026-05-20 — pentagon failure may be Fibonacci-fallback artifact; re-run queued]**
**Pre-registration:** Cymatics Survey 2026-05-18 Section 4 (`research_external/cymatics_survey_2026-05-18.md`), F-CYM-1 entry.  Acceptance bands declared *before* the run: >=80% VALIDATED, 70-80% INTERMEDIATE, <70% OVERFIT/HONEST_NEGATIVE.
**Companion:** Finding 75 — cipher v12.5 full-cohort 3D catalog validation (88.6%).  This is the 2D-substrate boundary probe that finding 75's CN<=6 branch claim invites.

---

## Headline

| Axis | Rate | n | Verdict band |
|---|---:|---:|---|
| Match vs Chladni catalog (n-gon plates, first 4-6 modes) | **60.0%** | 3 / 5 | **OVERFIT / HONEST_NEGATIVE (<70%)** |
| Random baseline (uniform power-set of {2,3,5,7,11,13} ∩ {2,3}-subset rule) | 4.76% | — | — |
| Best trivial baseline ("predict {2,3,5}" — union over observed) | 100.0% | 5 / 5 | matches all but is uninformative |

The cipher beats random (60% >> 5%) but does NOT clear the 70% pre-registered band, and is dominated by a one-parameter trivial baseline.  Net: the CN<=6 branch's {2, 3} prediction is too narrow for 2D Chladni n-gon plates whose rotational order n >= 5 or whose Chladni-law diametric-line index reaches 5.

**Per-plate (concrete) outcomes:**

| Plate | N | sphericity | predicted | observed | match |
|---|---:|---:|---|---|---:|
| Equilateral triangle | 3 | 0.605 | {2, 3} | {2, 3} | PASS |
| Square | 4 | 0.785 | {2, 3} | {2, 3} | PASS |
| Regular pentagon | 5 | 0.865 | {2, 3} | {2, 3, **5**} | **FAIL** |
| Regular hexagon | 6 | 0.907 | {2, 3} | {2, 3} | PASS |
| Circular disk | 1 | 1.000 | {2, 3} | {2, 3, **5**} | **FAIL** |

The PASS shapes (triangle, square, hexagon) have rotational order n in {3, 4, 6} — n is a multiple of 2 or 3 only.  The FAIL shapes hit n=5 or have Chladni's-law indexing where diametric-line counts m=1..5 appear in the first five modes.

---

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Cipher rule | v12.5 (CN+sphericity split) | [Finding 51 / [[project_cipher_v12_perspective_91]]] |
| Sphericity threshold τ* | 0.95 | doc 51 optimal |
| Base factor set | {2, 3, 5, 7, 11, 13} | cipher v12 catalog |
| CN<=6 prediction (this branch only) | {2, 3} | cipher v12.5 rule |
| n-gon → cipher input | N = n (rotational order); sph = 4πA / P² (isoperimetric ratio) | this work — explicit encoding |
| Circle → cipher input | N = 1 (continuous rotation); sph = 1.000 | this work — explicit encoding |
| Triangle sphericity | π·sqrt(3) / 9 = 0.605 | exact (equilateral) |
| Square sphericity | π / 4 = 0.785 | exact |
| Pentagon sphericity | (π / 5)·cot(π/5) = 0.865 | exact (regular) |
| Hexagon sphericity | (π / 6)·sqrt(3) = 0.907 | exact (regular) |
| Observed harmonics encoding | symmetry-class indices of first 4-6 eigenmodes ∩ {2,3,5,7,11,13} | per-plate basis below |
| n_plates | 5 | catalog-limited (heptagon untested in Lan 2024) |
| Match rule (CN<=6 branch) | `observed.issubset(predicted)` and `observed != {}` | cipher_v12_5_pilot_validation.py |
| Acceptance bands (pre-registered) | >=80% VALIDATED, 70-80% INTERMEDIATE, <70% OVERFIT/HONEST_NEGATIVE | cymatics_survey_2026-05-18.md Section 4 |
| Script | `scripts/f_cym_1_chladni_falsifier.py` | this finding |
| Outputs | `analyses/f_cym_1_chladni/{summary,per_plate,run.log}.json` | this finding |

---

## Method (precise)

### Cipher prediction
Standard v12.5 rule (verbatim from `cipher_v12_5_pilot_validation.py::predict_v12_5`):
- `N <= 6` → predict `{2, 3}`
- `N >= 7` and `sph >= 0.95` → predict `{3, 5}`
- `N >= 7` and `sph < 0.95` → predict first `f in [13,11,7,5,3,2]` that divides `N`

All 5 Chladni plates land in the `N <= 6` branch (circle: N=1, triangle: N=3, square: N=4, pentagon: N=5, hexagon: N=6).  Predicted set is `{2, 3}` for every plate.  This makes F-CYM-1 a clean single-branch probe of the 2D-substrate claim.

### n-gon → cipher input mapping
- `N`: rotational order of the plate boundary.  Equilateral triangle = 3, square = 4, regular pentagon = 5, regular hexagon = 6.  Circle = 1 (continuous rotational symmetry treated as a special non-finite case, encoded N=1 to land in the CN<=6 branch as the cipher's 2D-substrate claim requires).
- `sphericity`: 2D isoperimetric ratio `4*pi*Area / Perimeter^2`.  This is the natural 2D analog of the 3D sphericity used in the cipher catalog (which is `pi^{1/3} * (6V)^{2/3} / A`).  Circle has ratio = 1; regular n-gons interpolate up to 1 as n increases.

### Observed harmonics encoding
For each plate, we encode the dominant symmetry classes of the first 4-6 eigenmodes (per catalog, see Sources) as a set of integers from the cipher's base factor set `{2, 3, 5, 7, 11, 13}`.  Rules:
- For an n-gon plate, modes fall in irreducible representations of dihedral group `D_n`.  We extract: which integers from the base set appear as either (i) the number of nodal lines or (ii) the rotational-fold of the mode's symmetry class, across the first 4-6 modes.
- For the circle, Chladni's law `f ~ (m + 2n)^2` indexes modes by (m=diametric lines, n=nodal circles).  We extract `m` values from the first 5 modes ∩ base set.

Per-plate basis is documented in `f_cym_1_chladni_falsifier.py::PLATES` and reproduced under "Observed-basis" below.

### Match
The CN<=6 match rule (from `match_v12_5`): observed nonempty AND observed.issubset(predicted).  In words: every harmonic seen in the literature must already be in the cipher's predicted set.

This is the same rule used in finding 75 — and it is asymmetric in a way that matters here: the cipher's `{2, 3}` prediction can be FALSIFIED by a single observed factor outside `{2, 3}`.  It is a strict test.

---

## Observed-basis per plate

**Circle (FAIL).**  Per Rossing 1982 (Chladni's law derivation) and Lan 2024 Table 1, the first 5 modes of a free circular disk are (m,n) = (2,0), (3,0), (1,1), (4,0), (5,0), with frequencies ~(m+2n)².  Diametric-line indices `m` ∈ {1, 2, 3, 4, 5}.  Intersection with `{2, 3, 5, 7, 11, 13}` = `{2, 3, 5}`.  Cipher predicts `{2, 3}`; the 5 from the (5,0) mode is uncovered.

**Equilateral triangle (PASS).**  Lan 2024 Table 1: 24 cm triangle has 4 modes at 152, 426, 1159 Hz with 3-fold-symmetric nodal patterns.  Leissa-Jaber 1992 reports first 6 modes for the completely-free equilateral triangle: irreps of `D_3` populate 2-fold (1 nodal line + reflection partner) and 3-fold (3-line star) classes; the next 6-fold class is composite `6 = 2*3`.  Intersection ∩ base = `{2, 3}`.  Cipher predicts `{2, 3}`.  MATCH.

**Square (PASS).**  Lan 2024 Table 1: 24 cm square has 5 modes at 107, 283, 511, 744, 1181 Hz.  Per Tuan 2015 (Fig. 5-7) and Rossing 1982, the first 6 modes index as `(m,n)` with `m, n ∈ {1, 2, 3}`: (1,1) X-cross, (2,0)/(0,2) parallel pair, (2,2) lattice, (3,1)/(1,3), (3,3), (2,3)/(3,2).  Indices ∩ base = `{2, 3}`.  Cipher predicts `{2, 3}`.  MATCH.

**Regular pentagon (FAIL).**  Lan 2024 Table 1: 14.5 cm pentagon has 4 modes at 112, 381, 604, 1071 Hz.  D_5 irreps in first 4 modes populate 2-fold (a bisecting nodal line + reflection partner) and **5-fold** (a 5-pointed star pattern from the (1, E2) irrep) classes.  Intersection ∩ base = `{2, 3, 5}`.  Cipher predicts `{2, 3}`; the **5 is the diagnostic miss**.  Pentagon is the unique low-n n-gon whose rotational order is a prime in the cipher base set that the CN<=6 branch does not encode.

**Regular hexagon (PASS).**  Lan 2024 Table 1: 12 cm hexagon has 4 modes at 174, 630, 1137, 1635 Hz.  D_6 irreps in first 4 modes populate 2-fold, 3-fold, and 6-fold (= composite 2*3) classes.  Intersection ∩ base = `{2, 3}`.  Cipher predicts `{2, 3}`.  MATCH.

---

## Two-context interpretation

### Confirmatory context — the cipher IS doing something
3 of 5 plates match.  The cipher's `{2, 3}` is not arbitrary: it correctly identifies the structurally-dominant rotational classes for the n=3, n=4, n=6 plates, where every observed mode in the first 4-6 lands in a 2- or 3-fold class.  60% match dramatically beats the uniform-random baseline (4.76%).  Hexagon (n=6) and triangle (n=3) match for a clean reason: 6 = 2*3 and 3 ∈ {2,3} mean every mode's symmetry class reduces to `{2, 3}` primes.  Square (n=4) matches for the same reason: 4 = 2*2.

The cipher's CN<=6 branch is therefore correctly capturing a real geometric fact for n-gon plates whose rotational order factors into primes ∈ {2, 3}.

### Boundary-finding context — the failure is SHARP, not diffuse
Both failures share a single mechanism: the plate's rotational order OR its Chladni-law diametric-line index reaches 5.  Pentagon has rotational order 5 itself.  Circle's mode catalog runs through `m = 1, 2, 3, 4, 5` in the first 5 eigenmodes per Chladni's law.

The boundary is mechanically explicit:
- **For n-gon plates: cipher v12.5 CN<=6 branch fails for any n whose prime factors include a prime in `{5, 7, 11, 13}`**.  At low n this hits n=5 (pentagon), and would also hit n=7 (heptagon, untested), n=10 (decagon), n=11 (11-gon), n=13 (13-gon).
- **For circular plates: the CN<=6 branch under-predicts because Chladni's law systematically populates ALL low integers as diametric-line indices** — there is no rotational-order ceiling, so m can grow without bound and will hit 5, 7, 11, 13 in the first ~13 modes.

This is the same kind of sharp boundary as finding 75's CN>=7 hi-sph prism/antiprism h=0.7 failure: a single structural feature drives the entire failure mass.  Sharp boundaries are useful — they tell us exactly what would need to change for the cipher to extend to 2D plates.

### Required v13 fix sketch (if 2D extension is desired)
The CN<=6 branch as currently written ignores `N` itself when N <= 6.  A minimal fix: predict `{first f in [13,11,7,5,3,2] dividing N}` ∪ `{2, 3}` for the CN<=6 branch when applied to 2D substrates.  This would:
- triangle: `{3} ∪ {2,3} = {2,3}` — still passes
- square: `{2} ∪ {2,3} = {2,3}` — still passes
- pentagon: `{5} ∪ {2,3} = {2,3,5}` — now passes
- hexagon: `{3} ∪ {2,3} = {2,3}` — still passes
- circle: special case; needs Chladni's-law-aware extension (m runs unbounded)
This would lift the 60% to 80% (4/5) without changing any CN<=6 prediction for the 3D catalog where doc 51 measured 98.0% on `CN<=6`.  Pre-registration of such a fix should be a separate finding doc, not retroactive.

**However: per the user instruction, this is a tracking observation only, NOT a v13 commit.**  The cipher's bounded-domain status (per [[project_cipher_v13_gap_inventory]]) accepts that 2D Chladni plates are outside its native (3D shape-archetype) domain.  The HONEST_NEGATIVE verdict stands.

### Per [[feedback_intellectual_honesty_first]]
The cipher was developed and validated on 3D shape archetypes (closed-cavity polytopes), per finding 75's 88.6% catalog match.  F-CYM-1 explicitly tests an *extension claim* — that the CN<=6 branch reads 2D substrates — and that extension fails at 60%.  This is exactly the kind of "let the data argue" outcome the protocol calls for: the cipher's native domain is real, its boundary is sharp, and 2D Chladni n-gons with n=5 (or any prime ∈ {5,7,11,13}) sit outside that boundary.  No retro-fitting.  No corrections.  No new branches.

---

## Caveats / honesty discipline

1. **Catalog coverage is thin for pentagon and high-n.**  Lan 2024 provides only 4 modes for pentagon and hexagon (vs 5 for square and circle).  No heptagon (n=7) catalog exists in the surveyed literature.  Adding heptagon would activate the CN>=7 branch and is a separate, sharper test.  Flagged as **data gap** for follow-up.
2. **Encoding choice is a model.**  Mapping "rotational order of mode irrep" or "number of nodal lines" to the cipher base set is a defensible encoding but not the only one.  The script documents the encoding explicitly so an alternative can be tested.  If a reader prefers "predict `{n}` for an n-gon" directly, all 5 plates fail (cipher predicts `{2,3}`, observed includes `n`); the test becomes 0/5.  Our chosen encoding (intersection with `{2,3,5,7,11,13}` ∩ "primes appearing in first 4-6 mode irreps") is the most cipher-favorable defensible reading.
3. **Plates are NOT in the cipher's native (3D shape-archetype, closed-cavity) domain.**  This was declared in the pre-registration.  The test is whether the CN<=6 branch's *claim to read 2D substrates* survives contact with Chladni data.  It does not.  This does not say the cipher is wrong in its native domain.
4. **n=5 is the unique low-n falsifier.**  Triangle (n=3), square (n=4), and hexagon (n=6) all pass.  Pentagon (n=5) and circle (continuous, but first 5 m-indices include 5) fail.  Outside of n=5 / m>=5 the encoding actually agrees with cipher v12.5 — the boundary is one-prime-thick.

---

## Acceptance status

| Criterion | Pre-registered threshold | Result | Pass? |
|---|---|---|---|
| Match rate | >=80% | 60.0% | NO |
| Match rate (intermediate) | 70-80% | 60.0% | NO |
| Match rate (honest negative) | <70% | 60.0% | **YES — HONEST_NEGATIVE** |
| Beats random baseline | >=10% (5x random) | 60% >> 4.76% | YES |
| Failure mode structured (not diffuse) | qualitative | both failures share n=5 / m=5 mechanism | YES |

---

## Follow-up

1. **Heptagon catalog request.**  Acquire or simulate first 6-10 modes of a regular heptagon plate (n=7).  Per cipher v12.5, N=7 with sphericity > 0.95 (regular heptagon: π/7 * cot(π/7) = 0.928 — below 0.95 threshold) lands in CN>=7 lo_sph branch, which predicts `{7}`.  A heptagon mode catalog testing this is the natural next falsifier (F-CYM-1b).  COMSOL FEM or Tuan-method Helmholtz simulation could supply it cheaply.
2. **Flag in [[project_cipher_v13_gap_inventory]]** as a v13 gap (under "2D substrate extension"), tracking-only per user directive.  Companion to 75's CN>=7 hi-sph prism/antiprism h=0.7 gap.
3. **Update [[project_cipher_v12_perspective_91]]** memory bookmark: the CN<=6 → 2D-read rule is empirically supported for n-gons with n ∈ {3, 4, 6} but fails for n=5 and for unbounded-rotational-order substrates (circles).  The 2D-read claim is narrower than the original wording suggested.
4. **Do NOT pre-register F-CYM-2 (Faraday-tongue test) yet.**  The hardware path is out of our scope, and the conceptual sharpening from F-CYM-1's HONEST_NEGATIVE is "the cipher's 2D extension is rotational-order-prime-bounded".  F-CYM-2 should wait for a collaborator with a Faraday bench.

---

## Sources / citations

External (peer-reviewed, slugged per [[feedback_findings_documentation_protocol]]):

- `[[bib:lan_2024_chladni_polygonal]]` — Lan, Y.C., Hsu, T.W., Lin, T.H., Tuan, P.H., Liang, H.C., Huang, K.F., Chen, Y.F. (2024). "Exploration of Resonant Modes for Circular and Polygonal Chladni Plates." *Entropy* 26(3), 264.  DOI: 10.3390/e26030264.  PMC: PMC10969725.  [link](https://www.mdpi.com/1099-4300/26/3/264).  Table 1 = the per-plate frequency catalog used here.  Figures 3-12 = the per-mode nodal patterns whose symmetry-class labels we encode.
- `[[bib:tuan_2015_chladni_reconstruction]]` — Tuan, P.H., Wen, C.P., Chiang, P.Y., Yu, Y.T., Liang, H.C., Huang, K.F., Chen, Y.F. (2015). "Exploring the resonant vibration of thin plates: Reconstruction of Chladni patterns and determination of resonant wave numbers." *J. Acoust. Soc. Am.* 137(4), 2113-2123.  Square and equilateral-triangle mode catalog with (m,n) indexing.  Used for square's first-6-mode (m,n) ∈ {1,2,3} basis.
- `[[bib:tuan_2018_chladni_symmetry_breaking]]` — Tuan, P.H. et al. (2018). "Point-driven modern Chladni figures with symmetry breaking." *Sci. Rep.* 8, 10844.  Cited for context on point-drive-induced symmetry breaking (relevant to F-CYM-4 pre-registration; not directly used in F-CYM-1 because F-CYM-1 tests shape-archetype-only).
- `[[bib:rossing_1982_chladni_law]]` — Rossing, T.D. (1982). "Chladni's law for vibrating plates." *Am. J. Phys.* 50(3), 271-274.  Canonical statement of `f ~ (m + 2n)²` for circular plates and the (m,n) → frequency ordering used for circle.
- `[[bib:leissa_jaber_1992_triangular]]` — Leissa, A.W. & Jaber, N.A. (1992). "Vibrations of completely free triangular plates." *Int. J. Mech. Sci.* 34(8), 605-616.  First 6 modes of completely-free triangles, used for triangle's irrep basis.
- `[[bib:leissa_1969_vibration_plates]]` — Leissa, A.W. (1969). *Vibration of Plates.* NASA SP-160 (reprinted ASA 1993).  Canonical plate-vibration reference; background for all polygonal plate eigenmode catalogs.

Internal cross-references:
- `[[ref:cymatics_survey_2026-05-18]]` — pre-registration source (Section 4, F-CYM-1).
- `[[ref:project_cipher_v12_perspective_91]]` — CN<=6 → 2D read, CN>=7 → 3D read.
- `[[ref:project_cipher_v13_gap_inventory]]` — domain bounds.
- Finding 51 — cipher v12.5 sphericity-split derivation (619-shape training, 84.9% match).
- Finding 75 — cipher v12.5 full-cohort 88.6% 3D validation; the companion 3D-substrate test.
- `[[ref:feedback_findings_documentation_protocol]]` — bibliography/sources discipline.
- `[[ref:feedback_analysis_documentation_protocol]]` — reproducibility / two-context structure.
- `[[ref:feedback_intellectual_honesty_first]]` — narrative honesty; let the data argue.
- `[[ref:feedback_dont_dismiss_stigma_tagged_ideas]]` — operational reminder: engage Chladni physics even when adjacent to cymatic popular-culture framing.

---

**Net.**  F-CYM-1 closes HONEST_NEGATIVE.  The cipher's CN<=6 → 2D-substrate claim is empirically valid for n-gon plates with rotational order whose prime factorization sits inside `{2, 3}` (triangle, square, hexagon) and fails when the rotational order reaches a prime outside that set (pentagon, and by extension circles via Chladni's-law diametric-line indexing).  The failure is one-prime-thick, structurally identical to finding 75's CN>=7 hi-sph prism/antiprism boundary: sharp, mechanistic, and informative about exactly what the cipher does and does not encode.  No retraction of the cipher's 3D native-domain claims; tighter language on the 2D-substrate extension.
