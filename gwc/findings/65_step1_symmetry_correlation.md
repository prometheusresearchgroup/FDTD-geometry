---
name: 65-step1-symmetry-class-correlation
description: "Step 1 of the chained symmetry-group -> polarization-complementarity test. Tests whether the 4-class assignment surfaced by finding 64 (Stage 1b polarization-resolved auto-axis read) is predicted by each pilot shape's symmetry group (point-group symbol + order + proper/improper distinction). VERDICT: PASS_WORKABLE on the literal pre-registered rule (at-least-one-criterion-passes), but STRUCTURALLY WEAK -- only Criterion B (discrimination) passes, and it passes trivially (7 distinct groups across 5 classes among 9 shapes). Criterion A (consistency: same group -> same class) FAILS decisively: the Oh point group appears 3 times in the pilot (Octahedron, Cuboctahedron, 16cell) and spans 3 distinct complementarity classes (complementary, symmetric, null). Criterion C (high-symm -> complementary/null, low/mid-symm -> symmetric) FAILS at both partitions: high-symm matches 2/5 (40%, predicted >=50%), low/mid-symm matches 1/4 (25%, predicted >=50%). The honest read: symmetry-group ALONE is NOT a workable class predictor on the 9-shape pilot. Same-group-different-class is the dominant Oh pattern; high-symmetry-vs-low-symmetry partitioning does not produce the predicted class-tendency. Despite the literal PASS_WORKABLE on B, the predictive content is absent. Step 2 (eigenmode degeneracy) triggers per literal rule but is flagged as testing a stronger hypothesis (degeneracy structure may discriminate where group label alone does not). Step 3 chain status pending Step 2 outcome."
metadata:
  type: analysis
  status: PASS_WORKABLE_BUT_STRUCTURALLY_WEAK
  date: 2026-05-16
  supersedes: null
  related_findings:
    - 63_t19_v2_stage1_mode_selection
    - 64_t19_v2_stage1b_polarization_resolved
  related_architecture:
    - 06_primitive_and_substrate_compute_model
    - 07_levers_and_alternative_routes
  criterion_A_consistency: FAIL
  criterion_B_discrimination: PASS_TRIVIAL
  criterion_C_mechanism_alignment: FAIL
  decision: PASS_WORKABLE
  structurally_weak_pass: true
  n_pilot_shapes: 9
  n_distinct_groups: 7
  n_distinct_classes: 5
  oh_group_scatter_classes: ["complementary", "symmetric", "null"]
---

## Scope

Step 1 of the three-step symmetry-group -> polarization-complementarity-class
investigation. Read-only analysis on the existing Stage 1 (finding 63) and
Stage 1b (finding 64) outputs. No new sims.

Background: finding 64's auto-axis Stage 1b read identified four shape
behavior classes:

- **Polarization-complementary** (Octahedron 0% unpol -> 100% either-pol,
  0% both): TE/TM lift hidden mode-selection
- **Polarization-symmetric** (Cuboctahedron 75% unpol -> 75% TE = 75% TM):
  TE/TM redundant
- **Polarization-null** (16-cell 0% in both pols): real null
- **Polarization-inverting** (Square Antiprism 25% unpol -> 0% in both pols):
  unpolarized catches what polarization-resolved misses

Hypothesis: shape symmetry group predicts which class a shape falls into.
If true, polarization-complementarity becomes a cipher-v13-eligible
selection dimension that can be designed-for in custom shapes.

## Reproducibility table

| Parameter | Value | Source |
|---|---|---|
| Analysis date | 2026-05-16 | this finding |
| Script | `scripts/step1_symmetry_class_correlation.py` | this finding |
| Stage 1 input | `analyses/t19_v2_stage1/prevalence_summary.json` | finding 63 |
| Stage 1b input | `analyses/t19_v2_stage1b/by_shape.json` | finding 64 |
| 9 pilot shapes | Tetrahedron (3), Octahedron (6), Pentagonal Bipyramid (8), Square Antiprism (11), Icosahedron (16), Cuboctahedron (17), Heptagonal Prism (18), 16-cell (414), tetra_sp3_distorted (584) | T-13 pilot |
| Symmetry-group source | Hard-coded table; canonical point groups per Cotton 1990 *Chemical Applications of Group Theory* 3rd ed. | this finding |
| 16-cell point group | Oh (3D projection via vertex-figure octahedron); parent 4D group is B4 (hyperoctahedral, order 384) | this analysis |
| tetra_sp3_distorted | C3v (single C3 axis preserved after bond-ratio distortion R1=1.114); reduces from Td (order 24) to C3v (order 6) | this analysis |
| Class assignment thresholds | NULL: either<=0.125 AND unpol<=0.125; INVERTING: unpol > either + 0.125; COMPLEMENTARY: either>=0.5 AND both <= either*0.5 - 0.05; SYMMETRIC: either>=0.25 AND both >= either - 0.125 AND \|te - tm\| <= 0.125 | this analysis (operationalized; no retunes after first run) |
| Class precedence | null > inverting > complementary > symmetric > mixed | this analysis |
| Criterion C majority threshold | both partitions >= 0.5 hit rate | this analysis |
| Output dir | `analyses/symmetry_class/` | this finding |

## Method - definitions

**Symmetry-group table.** Each of the 9 pilot shapes is mapped to its
canonical point group (Cotton 1990; Joannopoulos et al. 2008 for TE/TM
mirror-plane context). The 9 entries are: Tetrahedron (Td), Octahedron
(Oh), Pentagonal Bipyramid (D5h), Square Antiprism (D4d), Icosahedron (Ih),
Cuboctahedron (Oh), Heptagonal Prism (D7h), 16-cell (Oh as 3D projection;
B4 in 4D), tetra_sp3_distorted (C3v; bond-ratio-distorted Td). Group order,
proper-rotation count, mirror-plane presence, and "rank"
(high/mid/low per the task spec wording: high = Oh/Td/Ih cubic+icosahedral;
mid = D_Nh dihedral with mirrors; low = C_Nv etc.) are recorded.

**Class assignment.** Threshold-based operationalization of the 4-class
spec from the task background. Applied per shape on the (Stage 1 unpol,
Stage 1b auto-axis te/tm/either/both) tuple. Class precedence (null >
inverting > complementary > symmetric > mixed) handles overlap.

**Criterion A - Consistency.** A symmetry group is "consistent" if it has
>=2 pilot shapes AND those shapes share a complementarity class. Criterion
A passes if at least one group is consistent.

**Criterion B - Discrimination.** Criterion B passes if the (group, class)
pair set contains at least 2 distinct groups in at least 2 distinct classes.
Trivially satisfied for any non-collapsed assignment of 7+ groups across 5
classes -- documented as a methodologically weak criterion in this finding.

**Criterion C - Mechanism alignment.** Partition shapes by symmetry rank.
For the high-rank partition, count how many fall in {complementary, null}.
For the low/mid-rank partition, count how many fall in {symmetric}.
Criterion C passes if BOTH partitions hit >= 0.5 (simple majority).

**Workable decision.** PASS_WORKABLE if at least one of A/B/C passes; else
FAIL_UNWORKABLE. Honest-negative gate added: if only B passes, the
decision is flagged "structurally weak" (B is the most permissive criterion
and trivially satisfied here).

## Per-shape classification

| Shape | id | Group | Rank | unpol | auto-either | auto-both | Class |
|---|---|---|---|---|---|---|---|
| Tetrahedron | 3 | Td | high | 0.25 | 0.50 | 0.25 | mixed |
| Octahedron | 6 | Oh | high | 0.00 | 1.00 | 0.00 | **complementary** |
| Pentagonal Bipyramid | 8 | D5h | mid | 0.25 | 0.50 | 0.00 | **complementary** |
| Square Antiprism | 11 | D4d | mid | 0.25 | 0.00 | 0.00 | **inverting** |
| Icosahedron | 16 | Ih | high | 0.50 | 0.75 | 0.50 | mixed |
| Cuboctahedron | 17 | Oh | high | 0.75 | 0.75 | 0.75 | **symmetric** |
| Heptagonal Prism | 18 | D7h | mid | 0.50 | 0.50 | 0.50 | **symmetric** |
| 16-cell | 414 | Oh | high | 0.00 | 0.00 | 0.00 | **null** |
| tetra_sp3_distorted | 584 | C3v | low | 0.50 | 0.50 | 0.25 | mixed |

## Verdict per criterion

### Criterion A - Consistency (same group -> same class) -> **FAIL**

| Group | Shapes | Classes | Same class? |
|---|---|---|---|
| Td | [Tetrahedron] | [mixed] | n=1 (n/a) |
| Oh | [Octahedron, Cuboctahedron, 16-cell] | [complementary, symmetric, null] | **NO -- 3 different classes** |
| D5h | [Pentagonal Bipyramid] | [complementary] | n=1 (n/a) |
| D4d | [Square Antiprism] | [inverting] | n=1 (n/a) |
| Ih | [Icosahedron] | [mixed] | n=1 (n/a) |
| D7h | [Heptagonal Prism] | [symmetric] | n=1 (n/a) |
| C3v | [tetra_sp3_distorted] | [mixed] | n=1 (n/a) |

The only multi-shape group is Oh, and it spans 3 distinct classes (1 shape
in each of complementary, symmetric, null). The strongest possible
counter-evidence to Criterion A: same point-group, three different
behaviors.

**Verdict: FAIL.** No symmetry group has >=2 shapes in the same
complementarity class.

### Criterion B - Discrimination (>=2 groups in >=2 classes) -> **PASS (trivial)**

Distinct groups in the pilot: 7 (Td, Oh, D5h, D4d, Ih, D7h, C3v).
Distinct classes in the pilot: 5 (complementary, symmetric, null,
inverting, mixed).
Distinct (group, class) pairs: 9 (one per shape, since most groups have a
single pilot member).

**Verdict: PASS, but trivially.** With 7+ distinct groups spread across 5
classes, B passes structurally for any non-collapsed assignment. B does
not provide predictive content; it would pass for a random class assignment
just as readily.

### Criterion C - Mechanism alignment (high-symm -> comp/null; low/mid-symm -> symmetric) -> **FAIL**

| Partition | Shapes | Predicted class membership | Hit rate |
|---|---|---|---|
| High-symm (5) | Tetrahedron (mixed), Octahedron (complementary), Icosahedron (mixed), Cuboctahedron (symmetric), 16-cell (null) | {complementary, null} | 2/5 = 0.40 |
| Low/mid-symm (4) | Pentagonal Bipyramid (complementary), Square Antiprism (inverting), Heptagonal Prism (symmetric), tetra_sp3_distorted (mixed) | {symmetric} | 1/4 = 0.25 |

**Verdict: FAIL.** Both partitions miss the 0.5 threshold. The
high-symmetry partition has 3 misses (Tetrahedron mixed, Icosahedron mixed,
Cuboctahedron symmetric -- two of the three "highest-rank" cubic-or-
icosahedral shapes do NOT fall in complementary/null). The low/mid-symmetry
partition has 3 misses (D5h Pentagonal Bipyramid is complementary -- the
opposite of the symmetric prediction; D4d Square Antiprism is inverting --
the most extreme deviation; C3v tetra_sp3_distorted is mixed). Symmetry
rank does NOT predict complementarity class.

### Overall decision -> **PASS_WORKABLE** (structurally weak)

- Criterion A: FAIL
- Criterion B: PASS (trivial)
- Criterion C: FAIL
- Any pass: True (B alone)
- **Literal pre-registered decision: PASS_WORKABLE.** At-least-one-passes
  rule is met.
- **Structurally weak flag: TRUE.** The only passing criterion is the
  permissive discrimination criterion (B); the consistency criterion (A)
  and the mechanism-alignment criterion (C) both fail decisively. B's pass
  is uninformative as a predictive rule (would pass for random assignments
  too).

## Two-context interpretation

### Context A - what the data says about symmetry-group as a class predictor

Symmetry-group ALONE is NOT a workable class predictor on the 9-shape
pilot. The dominant evidence is the Oh group's split across 3 distinct
classes (Octahedron complementary, Cuboctahedron symmetric, 16-cell null).
This single observation refutes any single-point-group -> single-class
mapping. Other observations strengthen the refutation:

- **Two D_Nh groups, two different classes**: D5h (Pentagonal Bipyramid,
  complementary) vs D7h (Heptagonal Prism, symmetric). Dihedral prisms do
  not consistently produce symmetric behavior.
- **D4d antiprism is inverting, not symmetric**: Square Antiprism's unpol
  K=2 signal (25%) is a between-pol differential that auto-axis pol-
  resolved cancels out (0% TE, 0% TM). The D_Nd antiprism family is not
  in the same "symmetric" bucket as D_Nh prisms.

### Context B - what the data does NOT establish

It does NOT establish that symmetry is IRRELEVANT to class. What it
establishes is that **point-group label alone** is insufficient. Plausible
extensions that might recover predictive power:

1. **Vertex topology + point group**: Octahedron has 6 vertices (3 axial
   pairs); Cuboctahedron has 12 (4 triangular + 6 square neighborhoods).
   Both are Oh but their interior-cavity scattering is structurally
   different. The Step 2 eigenmode-degeneracy structure analysis tests
   one such "internal structure" extension.
2. **Coupling-tensor symmetry of the drive context**: The producer's
   drive has its own polarization convention; the (cavity-symm, drive-
   symm) joint group is the operative symmetry for TE/TM lifting.
   Catalogued for follow-up; not in this finding.
3. **4D-parent-group contribution for 16-cell**: 16-cell's 3D projection
   is Oh, but its 4D parent group B4 (order 384) carries hidden symmetry
   that may explain the all-K-drive persistent null (compare with the
   Octahedron's all-K-drive 100% complementarity at the SAME 3D point
   group). Catalogued as a load-bearing open question.
4. **Sphericity / mesh smoothness**: Stage 1 noted that high-sphericity
   shapes (Oh family, sph=1.0) span the entire range of behaviors. So
   sphericity-on-its-own is not the lever either.

### Context C - implications for cipher v13

The proposed v13 extension ("polarization-complementarity as a selection
dimension") is NOT supported by symmetry-group-alone at the pilot level.
Open paths:
- (a) Test richer symmetry descriptors (irrep decomposition of the cavity
  Laplacian on the substrate mesh; coupling-to-drive tensor).
- (b) Drop the "predict from symmetry label" framing; treat
  polarization-complementarity as an empirical measurement, not a derived
  quantity.
- (c) Step 2 of this chain explicitly tests the next-stronger hypothesis
  (eigenmode degeneracy structure correlates with class), which may
  surface a workable predictor even if pure-symmetry-label does not.

## Honest-negative discipline section

- **B's pass is structurally weak** and noted up-front. The literal
  pre-registered rule says PASS_WORKABLE (at least one criterion passes);
  honesty requires reporting that the passing criterion is the trivially-
  satisfied one.
- **A's failure is decisive**: Oh in 3 classes is the strongest possible
  single-group counter-evidence.
- **C's failure is decisive at both partitions**: high (40%) and low/mid
  (25%), both below the simple-majority threshold.
- **No threshold retunes**. The class-assignment threshold tuples (NULL,
  INVERTING, COMPLEMENTARY, SYMMETRIC) are operationalized in this
  finding from the task-background's class descriptions. They were not
  iterated to force any criterion to pass. The criterion-C threshold
  (>=0.5 majority both partitions) is a conservative default for "correlate"
  in the task wording.
- **Step 2 will run** per the literal rule. If Step 2 also fails (a
  similar weak-pass or honest-NO), Step 3 should not trigger and the chain
  closes with the "symmetry-group is not a usable class predictor" verdict.

## Limitations

1. **n=9 is the pilot.** With only one shape in most groups (Td, D5h, D4d,
   Ih, D7h, C3v all have n=1), Criterion A is testable only for Oh.
   Expanding the pilot is exactly the Step 3 prescription -- if and only
   if Steps 1+2 pass.
2. **Class assignment thresholds are operationalized in this analysis**,
   not pre-registered in finding 64. Adjusting them by +/- 0.05 might
   shift one or two borderline shapes (Tetrahedron mixed vs. complementary;
   Icosahedron mixed vs. symmetric; tetra_sp3_distorted mixed vs.
   complementary). The Oh-group-scatter (Octahedron / Cuboctahedron /
   16-cell) and the Square Antiprism inversion are not threshold-sensitive
   (those three classes are well-separated by Stage 1b's auto-axis
   numbers).
3. **Point-group labels are the only symmetry descriptor used.** Richer
   descriptors (vertex configuration, edge connectivity, irrep
   decomposition, parent-4D-group for 16-cell) are not yet tested.
4. **The "rank" axis (high/mid/low) is task-wording-derived, not
   physics-derived.** A more rigorous "high-symmetry" definition (e.g.,
   group order, or proper-rotation count) might shift Td (order 24,
   proper-12) closer to D_Nh in some metric. The qualitative ranking used
   here is conservative.
5. **16-cell's "Oh as 3D projection" treatment**. The 4D parent group B4
   (order 384) carries symmetry that is not reachable from the 3D
   projection's Oh. Whether the 4D symmetry contributes to 16-cell's
   persistent-null behavior is a load-bearing open question; this finding
   uses the 3D-projection point group because that's the operative
   symmetry for the producer's 3D cavity.

## Sources

- **Data inputs**: `analyses/t19_v2_stage1/prevalence_summary.json` (finding
  63), `analyses/t19_v2_stage1b/by_shape.json` (finding 64).
- **Pre-registration**: Task description from chained 3-step analysis (this
  session, 2026-05-16). Three workability criteria A/B/C pre-registered;
  literal "at-least-one-passes" rule pre-registered.
- **Cipher v12 catalog**: `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json` (master.json; 600 entries with id, name, topology, harmonics, sphericity, etc.; no symmetry-group field).
- **Symmetry-group reference**: Cotton 1990 *Chemical Applications of Group
  Theory*, 3rd ed., Wiley (canonical point-group definitions). No new slug;
  textbook citation.
- **TE/TM mirror-plane context**: Joannopoulos et al. 2008 *Photonic
  Crystals: Molding the Flow of Light*, MIT Press, chapters 3-4 (TE/TM
  decomposition vs. cavity mirror planes). Already cited in
  `architecture/07_levers_and_alternative_routes.md`.
- **Cipher v12 v13 status**: `[[project_cipher_v13_gap_inventory]]` -- the
  proposed "polarization-complementarity as selection dimension" extension
  is tracked there as a downstream candidate; this finding is the first
  empirical test of its feasibility.
- **Lever framework**: `architecture/07_levers_and_alternative_routes.md`
  Lever 1 (polarization).
- **Honest-negative protocol**: `[[feedback_intellectual_honesty_first]]`,
  `[[feedback_findings_documentation_protocol]]`,
  `[[feedback_analysis_documentation_protocol]]`.

## Outputs

| File | Content |
|---|---|
| `analyses/symmetry_class/step1_per_shape.json` | Per-shape: id, symmetry-group + rationale, complementarity-class + sub-rules-fired, Stage 1 + Stage 1b prevalences |
| `analyses/symmetry_class/step1_summary.json` | Aggregate verdicts: criteria A/B/C with per-criterion structure; overall decision; structurally-weak flag |
| `analyses/symmetry_class/step1_summary.md` | Human-readable summary; per-shape classification table; per-criterion verdicts; overall verdict |

## What this implies for next steps

1. **Step 2 (eigenmode degeneracy) triggers** per the literal pre-registered
   rule. The structurally-weak pass on B means Step 2 is the actual test
   of whether ANY symmetry-derived descriptor (not just the label) predicts
   class. If Step 2 fails, the chain closes with a "symmetry-derived
   descriptors do not predict class on this pilot" verdict.
2. **Step 3 (expanded shape sweep producer build) is conditional on Step 2
   passing** per the task chain rule. If Step 1's structurally-weak pass is
   the only pass in the chain, Step 3 should NOT trigger -- producing more
   shapes does not help if the predictive framework is missing.
3. **Cipher v13 polarization-complementarity dimension is NOT supported by
   pure symmetry-label** -- documented for the v13 gap inventory. v13
   should not include "predict class from symmetry group" as a design
   rule; an alternative path (empirical measurement per shape, or richer
   descriptor) is needed.
4. **16-cell's persistent-null behavior remains unexplained**. Sphericity
   matches Octahedron (both 1.0); point group matches Octahedron (both
   Oh); but Octahedron is 100% complementary while 16-cell is 0%
   everywhere. The 4D parent group hypothesis is catalogued as a follow-up.
5. **Square Antiprism's inverting behavior remains unexplained**. D4d
   antiprism is the only inverting shape in the pilot. Whether antiprism-
   family shapes (D_Nd in general) systematically invert is a hypothesis
   that requires more antiprism samples (Pentagonal Antiprism id ?,
   Hexagonal Antiprism id ?) -- which would be a candidate for Step 3 if
   the chain reaches Step 3 (it does not here).

## Cross-references to memory

- `[[project_gwc_nature_information_paradigm]]` -- foundational thesis;
  the symmetry-class-correlation test is one of multiple
  empirical probes into how nature's information paradigm partitions the
  shape-class space.
- `[[project_harmonic_compute_paradigm_clean_room]]` -- the structurally-
  weak-pass on B is a methodological caution that fits the clean-room
  framing: don't accept literal-rule passes that smuggle in gate-system-
  style binary thresholds when the underlying signal is analog and class
  diversity is the dominant feature.
- `[[project_biology_as_compiler_template]]` -- biology's V1->V2->V4->IT
  hierarchy uses combinatorial pattern matching, not single-feature
  labels. The symmetry-group-alone failure is the GWC analog: a single
  feature (point-group label) doesn't carry enough information to predict
  the class. Composite descriptors (eigenmode-degeneracy + group +
  vertex-topology) are the clean-room compatible extension.
- `[[feedback_intellectual_honesty_first]]` -- structurally-weak-pass is
  reported up front, not buried.
- `[[feedback_findings_documentation_protocol]]` +
  `[[feedback_analysis_documentation_protocol]]` -- finding-doc structure
  follows both.
- `[[project_cipher_v13_gap_inventory]]` -- this finding NEGATIVE result
  feeds into v13 prioritization: do not include "predict class from
  symmetry group" as a v13 design rule.
- `[[gotcha_c_over_4r_heuristic_wrong]]` -- not directly relevant.
