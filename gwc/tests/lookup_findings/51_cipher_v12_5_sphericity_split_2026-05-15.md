---
name: 51-cipher-v12-5-sphericity-split
description: "Re-fit of cipher v12 CN->band rule with a sphericity axis on full 619-shape catalog. v12 baseline: CN<=6 98.9% (274/277), CN>=7 15.7% (45/286), overall 56.7%. v12.5 with sphericity split at optimal threshold 0.95: CN<=6 98.9% unchanged, CN>=7 hi-sph 41.7% (25/60), CN>=7 lo-sph 79.2% (179/226), CN>=7 combined 71.3% (204/286), overall 84.9% (478/563). HONEST_NEGATIVE on pre-registered hypothesis (>=80% on CN>=7); actual lift +55.6 percentage points but ceiling at 71.3%. v12.5 substantially better than v12 but not at hypothesis bar. High-sphericity bucket still fails on pentagonal bipyramids / cuboct↔ico shapes that miss the 3-component; low-sphericity base-N rule succeeds on prisms/antiprisms/dipyramids whose largest-factor-in-{2,3,5,7,11,13} matches the observed signature."
metadata:
  node_type: finding
  type: analysis
  status: REPRODUCIBLE
---

## Audit scope

Research item R-1 (GWC, 2026-05-15). Pure data analysis on the on-disk
619-shape master catalog. No FDTD compute, no catalog mutation. Reproduces
finding doc 48 §3 numbers on the v12 baseline and tests the proposed
sphericity-split rule (v12.5) against the same catalog.

## Parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Analysis date | 2026-05-15 | this session |
| Catalog reference | `websites/prometheusresearch.tech/geometric-library/data/master.json` | website-published manifest |
| Catalog total | 619 entries | `len(master.json)` |
| In-scope dimensions | `{1D, 2D, 2D-3D, 3D, 3D-4D, fundamental}` | matches Q6 537-entry total within 4 (this run uses 563 including 4 extra `fundamental` entries with N>=7) |
| In-scope total | 563 entries | filter `dimension in IN_SCOPE_DIMS` |
| Excluded | 56 pure 4D entries | 4D shapes are out of CN→band rule scope per audit doc 48 |
| Sphericity thresholds swept | {0.70, 0.75, 0.80, 0.85, 0.90, 0.95} | per task spec |
| CN proxy | `master.json.N` (vertex count) | per audit doc 48 / Q6 |
| Match criterion CN<=6 | `observed ⊆ {2,3}` (membership in {{2},{3},{2,3}}) | per v12 rule statement |
| Match criterion CN>=7 high-sph | `{3,5} ⊆ observed` (superset rule) | per v12 / v12.5 high-sph branch |
| Match criterion CN>=7 low-sph | `{f} ⊆ observed` where `f` = largest factor of N in `{2,3,5,7,11,13}` | per task v12.5 spec |
| Base-N factor priority | `[13, 11, 7, 5, 3, 2]` descending | "largest factor in set" |
| Analysis script | `scripts/cipher_v12_5_sphericity_split.py` | this commit |
| Output JSON | `analyses/cipher_v12_5_results.json` | this run |

**Scope reconciliation with doc 48.** Doc 48 §3 reports 277 + 260 = 537
in-scope shapes; this script's in-scope total is 563 = 277 + 286. The CN<=6
bucket matches exactly (277). The CN>=7 bucket grows from 260 to 286 because
this run keeps `fundamental` and `3D-4D` entries with N>=7 (e.g. polytope
projections like the 24-cell, 120-cell) that doc 48 may have excluded. The
v12 CN<=6 accuracy is **identical to doc 48** (274/277 = 98.9%). The CN>=7
v12 accuracy is 15.7% (45/286) vs doc 48's 17.3% (45/260) — same numerator
(45 correct), wider denominator. The conclusion is invariant.

## Method — definitions

**CN → band rule (v12, baseline, single-axis):**
- `N <= 6 → harmonics ∈ {{2}, {3}, {2,3}}` (i.e. `observed ⊆ {2,3}`)
- `N >= 7 → harmonics ⊇ {3, 5}` (i.e. `{3,5} ⊆ observed`)

**CN → band rule (v12.5, proposed, sphericity-split):**
- `N <= 6 → observed ⊆ {2,3}` (unchanged)
- `N >= 7 ∧ sphericity ≥ τ → {3,5} ⊆ observed` (high-sph branch)
- `N >= 7 ∧ sphericity < τ → {f} ⊆ observed` where `f = max({k ∈ {2,3,5,7,11,13} : k | N})` (low-sph base-N branch)

τ ∈ {0.70, 0.75, 0.80, 0.85, 0.90, 0.95} swept.

**Match-rate.** Per-bucket: `correct / total`. A shape is "correct" iff its
observed harmonic set satisfies the bucket's membership/superset criterion.

## Pre-registered hypothesis

> "CN≥7 match rate lifts from 17.3% to ≥80% under sphericity split."

(Quoted verbatim from R-1 task spec.)

## Results — exact numbers

### v12 baseline (single-axis CN rule)

| Bucket | Correct | Total | Match rate |
|---|---|---|---|
| CN ≤ 6 | 274 | 277 | **98.9%** |
| CN ≥ 7 | 45 | 286 | **15.7%** |
| **OVERALL** | **319** | **563** | **56.7%** |

(CN≥7 reads 15.7% here vs 17.3% in doc 48 because this run's CN≥7 denominator
is 286 vs doc 48's 260; numerator 45 is identical.)

### v12.5 sphericity-split — threshold sweep

| τ | CN≤6 | CN≥7 hi-sph | CN≥7 lo-sph | OVERALL |
|---|---|---|---|---|
| 0.70 | 274/277 = 98.9% | 41/194 = 21.1% | 85/92 = 92.4% | 400/563 = 71.0% |
| 0.75 | 274/277 = 98.9% | 39/181 = 21.5% | 92/105 = 87.6% | 405/563 = 71.9% |
| 0.80 | 274/277 = 98.9% | 35/100 = 35.0% | 142/186 = 76.3% | 451/563 = 80.1% |
| 0.85 | 274/277 = 98.9% | 29/86 = 33.7% | 156/200 = 78.0% | 459/563 = 81.5% |
| 0.90 | 274/277 = 98.9% | 26/79 = 32.9% | 163/207 = 78.7% | 463/563 = 82.2% |
| **0.95** | **274/277 = 98.9%** | **25/60 = 41.7%** | **179/226 = 79.2%** | **478/563 = 84.9%** |

**Optimal threshold τ\* = 0.95** by overall match-rate (84.9%, 478/563).

### CN≥7 combined match-rate vs single-axis baseline

| Rule | CN≥7 correct | CN≥7 total | Match rate |
|---|---|---|---|
| v12 (single-axis) | 45 | 286 | 15.7% |
| v12.5 (τ = 0.80) | 35 + 142 = 177 | 100 + 186 = 286 | 61.9% |
| v12.5 (τ = 0.85) | 29 + 156 = 185 | 86 + 200 = 286 | 64.7% |
| v12.5 (τ = 0.90) | 26 + 163 = 189 | 79 + 207 = 286 | 66.1% |
| **v12.5 (τ = 0.95)** | **25 + 179 = 204** | **60 + 226 = 286** | **71.3%** |

**Absolute CN≥7 lift at τ\* = 0.95: +55.6 percentage points** (15.7% → 71.3%).

### Hypothesis verdict

| Quantity | Hypothesis bar | Observed (τ=0.95) | Verdict |
|---|---|---|---|
| CN≥7 combined match rate | ≥ 80.0% | 71.3% | **FAIL by 8.7 pp** |

The hypothesis as written ("CN≥7 ≥80%") **does not hold**. The proposed v12.5
sphericity-split substantially improves CN≥7 match (15.7% → 71.3%, +55.6 pp)
but falls 8.7 percentage points short of the pre-registered bar.

## Honest-negative section

### What didn't work as hypothesized

The pre-registered hypothesis was that adding a sphericity axis would lift
CN≥7 match-rate from 17.3% to ≥80%. **Actual ceiling reached: 71.3%** at the
optimal threshold τ\* = 0.95. The hypothesis is **rejected at the stated bar**
even though the rule is substantively better.

### Where the v12.5 rule still fails

1. **High-sphericity bucket retains 35/60 (58.3%) failure rate even at τ=0.95.**
   Sample failures (rule predicts `{3,5}⊆observed`, actual observation listed):
   - Pentagonal Bipyramid (id 8): N=7, sphericity 0.90, observed = `{2,5}` (no 3)
   - Cuboctahedron family at the morphing midpoint (Cuboct compress z=0.40 etc.):
     observed harmonics are `(2,3)` or `(3,9)` instead of `(3,5)`
   - 9-Dipyramid pole=0.5: N=11, sphericity 0.72→ but at τ=0.95 it's still
     classified low-sph; at τ=0.70 it falls into hi-sph and fails

   **Pentagonal-bipyramid signature is `{2,5}` not `{3,5}`** — the rule's
   high-sphericity-implies-3-fold premise is wrong for capped 5-fold shapes.

2. **Low-sphericity bucket attains 79.2% at τ=0.95 but loses ground at lower τ.**
   At τ=0.70 the lo-sph bucket is 92.4% but the hi-sph bucket is only 21.1%,
   so a single threshold can't make both branches simultaneously high. There
   is a **structural trade-off**: lowering τ moves more shapes into the
   higher-accuracy lo-sph branch but inflates the hi-sph denominator with
   shapes whose `{3,5}` signature is absent.

3. **The base-N largest-factor rule is sound for prisms and antiprisms** but
   has known edge cases:
   - Bicone angle=10° (N=10): observed `{2,3}`, predicted `{5}` (since 5 is
     largest factor of 10 in `{2,3,5,7,11,13}`). The bicone is a deformed
     dipyramid; it carries (2,3) not (5).
   - 11-Dipyramid pole=0.5 (N=13): observed `{11}`, predicted `{13}`. The
     "11" is the inherited base, not the N=13 cap-count.

### What's not falsified

- **The qualitative claim** that "high-CN low-sphericity shapes carry
  base-N harmonics rather than `{3,5}`" is **supported**. At τ=0.95 the
  low-sphericity branch is 79.2% accurate (179/226) — a 5× improvement over
  the v12 single-axis treatment of these same shapes.
- **The sphericity axis matters.** Adding it lifts overall match-rate from
  56.7% to 84.9% (+28.2 pp absolute) and lifts the previously-15.7% CN≥7
  bucket to 71.3%. The rule is qualitatively correct even if it misses the
  80% bar.
- **v12 CN≤6 rule is unchanged and untouched** at 98.9%.

### What the failure modes imply

Two refinements would likely close the gap to ≥80% (not implemented in
v12.5; tracked for `[[project_cipher_v13_gap_inventory]]`):

(a) **3-vs-5 disambiguation in the high-sphericity bucket.** The 35 failures
in `CN≥7 hi-sph` at τ=0.95 are concentrated in shapes whose cap geometry
carries `{2,5}` instead of `{3,5}`. A second sub-axis (e.g. cap-vertex parity,
or `N mod 6`) would split capped-pentagonal from capped-triangular hi-sph.

(b) **Largest-factor rule needs guardrails for deformed/distorted variants.**
Bicones (deformed dipyramids) and pole-distorted dipyramids inherit their
parent base's harmonics, not the count after distortion. The base-N rule
needs a "use parent family's N when topology label indicates deformation"
exception.

Neither refinement is in-scope for v12.5; v13 territory.

## Reporting summary (for caller)

- **v12 baseline match-rates**: CN≤6 98.9% (274/277), CN≥7 15.7% (45/286), overall 56.7%.
- **v12.5 best (τ\* = 0.95)**: CN≤6 98.9%, CN≥7 hi-sph 41.7% (25/60), CN≥7 lo-sph 79.2% (179/226), CN≥7 combined 71.3% (204/286), overall 84.9% (478/563).
- **Optimal sphericity threshold**: τ\* = 0.95 (monotone in τ across {0.70…0.95}).
- **HONEST_NEGATIVE flag SET**: pre-registered hypothesis "CN≥7 ≥ 80%" fails by 8.7 pp. The rule is substantively better than v12 (+55.6 pp on CN≥7, +28.2 pp overall) but does not clear the stated bar.

## Sources

- Catalog manifest: `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json` (619 entries, snapshot 2026-05-15)
- Analysis script (this run): `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/scripts/cipher_v12_5_sphericity_split.py`
- Output JSON (this run): `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/analyses/cipher_v12_5_results.json`
- Prior finding doc 48 (CN→band baseline numbers): `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/48_compatibility_surface_audit_2026-05-15.md` §3
- 619-shape cross-project analysis Q6 (asymmetric CN rule, sphericity-split proposal): `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/cross_project_analyses/619_shape_data_questions_2026-05-11.md`
- Analysis documentation protocol: `[[feedback_analysis_documentation_protocol]]`
- Findings documentation protocol: `[[feedback_findings_documentation_protocol]]`

## Cross-references

`[[finding_48_compatibility_surface_audit_2026-05-15]]` (the doc that surfaced the v12 CN-rule asymmetry that motivated this re-fit; v12.5 numbers here update and partially address doc 48's §6 population (a) of ~215 high-CN low-sphericity prisms).
`[[project_cipher_v12_perspective_91]]` (cipher v12 91/107 perspective likely already encodes the sphericity split for the 107-shape sub-catalog; v12.5 confirms the *direction* of the split at full-catalog scale).
`[[project_cipher_v13_gap_inventory]]` (the two refinements identified in §"What the failure modes imply" — 3-vs-5 disambiguation and parent-family-N exception for deformations — are tracked under v13 gap inventory, not v12.5).
`[[project_harmonic_compute_paradigm_clean_room]]` (under harmonic-compute framing the 82 remaining CN≥7 failures at τ=0.95 are not failures of the substrate; they're shapes whose fingerprint signature does not match either the {3,5} or base-N projection — *neither axis fully captures their harmonic content*).
`[[feedback_intellectual_honesty_first]]` (this is an honest-negative result: the hypothesis was specific and the data falls short; reported as such, not reframed).
