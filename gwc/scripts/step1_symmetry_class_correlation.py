"""Step 1 - Symmetry-group vs polarization-complementarity class correlation.

Tests whether the 4-class polarization-complementarity assignment surfaced by
finding 64 (Stage 1b polarization-resolved analysis of the T-13 pilot) is
predicted by each shape's symmetry group. If symmetry-group is a workable
predictor, the next steps drill in on the eigenmode degeneracy structure
(Step 2) and queue an expanded shape-sweep producer build (Step 3).

Inputs:
  - `analyses/t19_v2_stage1b/by_shape.json` (Stage 1b auto-axis per-shape
    swap-prevalences)
  - `analyses/t19_v2_stage1/prevalence_summary.json` (Stage 1 unpolarized
    per-shape swap-prevalences)
  - Hard-coded symmetry-group table for the 9 pilot shapes (point groups
    derived from canonical shape definitions; no shape-vertex point-group
    computation is performed because the 9 names are all canonical).

Methodology:
  1. Load Stage 1 unpol + Stage 1b auto-axis per-shape swap-prevalences.
  2. Operationalize 4-class assignment by explicit threshold rules:
     - null:          either<=0.125 AND unpol<=0.125
     - inverting:     unpol > either + 0.125 (Stage 1 caught what Stage 1b missed)
     - complementary: either>=0.5 AND both <= max(0.0, either/2 - 0.05)
       (TE and TM swap on different K-drives; differential coverage)
     - symmetric:     either>=0.25 AND both >= either - 0.125 AND
                      |te - tm| <= 0.125 (TE and TM redundant)
     - mixed:         not cleanly fitting any of the above
  3. Map each pilot shape to its symmetry group (point-group string + order +
     proper/improper distinction).
  4. Evaluate three pre-registered workability criteria (A, B, C). Workable
     if at least one passes.
  5. Emit per-shape and aggregate verdicts.

No retunes. Thresholds documented in REPRO table; class assignments inspected
manually against finding 64's published table for sanity (Octahedron must be
complementary, Cuboctahedron symmetric, 16-cell null, Square Antiprism
inverting -- per the task background).

Outputs in `analyses/symmetry_class/`:
  - step1_per_shape.json    per-shape class + group + criterion contributions
  - step1_summary.json      criterion verdicts + overall PASS/FAIL
  - step1_summary.md        human-readable summary
"""

from __future__ import annotations

import argparse
import json
import os
from collections import defaultdict

STAGE1_PREVALENCE_JSON = (
    "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
    "analyses/t19_v2_stage1/prevalence_summary.json"
)
STAGE1B_BY_SHAPE_JSON = (
    "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
    "analyses/t19_v2_stage1b/by_shape.json"
)
OUTPUT_DIR = (
    "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
    "analyses/symmetry_class"
)

# -----------------------------------------------------------------------------
# Symmetry-group table for the 9 pilot shapes
# -----------------------------------------------------------------------------
# Point groups derived from canonical shape definitions (Cotton, *Chemical
# Applications of Group Theory*, 3rd ed. 1990; Joannopoulos et al. 2008
# *Photonic Crystals* for TE/TM mirror-plane context).
#
# Fields:
#   group:           Schoenflies symbol
#   order:           order of the group (number of symmetry operations)
#   proper_rotations: number of proper (rotation only) operations
#   has_horizontal_mirror: True if group contains sigma_h
#   has_vertical_mirror:   True if group contains sigma_v (and/or sigma_d)
#   rank:            qualitative rank ("high", "mid", "low")
#
# Rank rule (per task spec):
#   high: Oh, Td, Ih (the cubic + icosahedral groups)
#   mid:  D_Nh (dihedral with mirror planes; mid because finite Nfold rotation)
#   low:  Cs, Ci, C_Nv (low rotational symmetry, planar mirror only)
PILOT_SYMMETRY_TABLE = {
    "Tetrahedron": {
        "id": 3,
        "group": "Td",
        "order": 24,
        "proper_rotations": 12,
        "has_horizontal_mirror": False,
        "has_vertical_mirror": True,  # 6 sigma_d planes
        "rank": "high",
        "rationale": "Regular tetrahedron with 4 C3 axes + 3 S4 axes + 6 sigma_d; canonical Td.",
    },
    "Octahedron": {
        "id": 6,
        "group": "Oh",
        "order": 48,
        "proper_rotations": 24,
        "has_horizontal_mirror": True,
        "has_vertical_mirror": True,
        "rank": "high",
        "rationale": "Regular octahedron with 3 C4 + 4 C3 + 6 C2 axes + inversion + sigma_h + sigma_d; canonical Oh.",
    },
    "Pentagonal Bipyramid": {
        "id": 8,
        "group": "D5h",
        "order": 20,
        "proper_rotations": 10,
        "has_horizontal_mirror": True,
        "has_vertical_mirror": True,
        "rank": "mid",
        "rationale": "5-fold axis (C5) with 5 perpendicular C2 axes + sigma_h + 5 sigma_v; canonical D5h.",
    },
    "Square Antiprism": {
        "id": 11,
        "group": "D4d",
        "order": 16,
        "proper_rotations": 8,
        "has_horizontal_mirror": False,  # no sigma_h (key distinction from D4h)
        "has_vertical_mirror": True,     # 4 sigma_d planes
        "rank": "mid",
        "rationale": "Square antiprism: C4 + 4 C2' + S8 + 4 sigma_d (no sigma_h); D4d (antiprism family).",
    },
    "Icosahedron": {
        "id": 16,
        "group": "Ih",
        "order": 120,
        "proper_rotations": 60,
        "has_horizontal_mirror": True,
        "has_vertical_mirror": True,
        "rank": "high",
        "rationale": "Regular icosahedron with 6 C5 + 10 C3 + 15 C2 + inversion + 15 sigma; canonical Ih.",
    },
    "Cuboctahedron": {
        "id": 17,
        "group": "Oh",
        "order": 48,
        "proper_rotations": 24,
        "has_horizontal_mirror": True,
        "has_vertical_mirror": True,
        "rank": "high",
        "rationale": "Cuboctahedron shares Oh with Octahedron (rectified octahedron / cube); same point-group symmetry though vertex topology differs.",
    },
    "Heptagonal Prism": {
        "id": 18,
        "group": "D7h",
        "order": 28,
        "proper_rotations": 14,
        "has_horizontal_mirror": True,
        "has_vertical_mirror": True,
        "rank": "mid",
        "rationale": "7-fold prism: C7 + 7 perpendicular C2 + sigma_h + 7 sigma_v; canonical D7h. Crystallographically forbidden (7-fold restriction theorem) but a valid molecular/photonic point group.",
    },
    "16cell": {
        "id": 414,
        "group": "Oh",
        "order": 48,  # as 3D embedding via vertex-figure
        "proper_rotations": 24,
        "has_horizontal_mirror": True,
        "has_vertical_mirror": True,
        "rank": "high",
        "rationale": (
            "16-cell (4D orthoplex / cross-polytope beta_4) projected to 3D "
            "(rot=0 deg) has vertex-figure octahedron and projected point-group "
            "symmetry Oh (the same as the Octahedron and Cuboctahedron in this "
            "pilot). Full 4D symmetry is the hyperoctahedral group B4 of order "
            "384; the producer's 3D cavity is the projected geometry, so Oh "
            "is the operative point group for TE/TM polarization analysis. "
            "Flagging at the analysis level: 4D parent group means additional "
            "'hidden' symmetry that does not appear in the 3D projection "
            "(may matter for 16-cell's persistent-null behavior)."
        ),
        "parent_4d_group": "B4 (hyperoctahedral, order 384)",
    },
    "tetra_sp3_distorted": {
        "id": 584,
        "group": "C3v",
        "order": 6,
        "proper_rotations": 3,
        "has_horizontal_mirror": False,
        "has_vertical_mirror": True,  # 3 sigma_v
        "rank": "low",
        "rationale": "Distorted tetrahedron (bond-ratio R1=1.114); single C3 axis preserved + 3 sigma_v through the distinct bond; the 3 S4 rotoreflections + the 3 other C2 axes of perfect Td are broken by the bond-ratio asymmetry. Reduces from Td (order 24) to C3v (order 6).",
    },
}

# -----------------------------------------------------------------------------
# Class assignment thresholds (operationalize the 4-class background spec)
# -----------------------------------------------------------------------------
# Locked in this analysis; documented in repro table.
NULL_THRESH = 0.125      # 0.5/4 -- one of 4 K-drives swap, rounded to 0.125
INVERTING_DELTA = 0.125  # unpol must exceed either-pol by this much
COMPLEMENTARY_EITHER_MIN = 0.5
COMPLEMENTARY_BOTH_MAX_FACTOR = 0.5  # both <= either * factor - SLACK
COMPLEMENTARY_BOTH_SLACK = 0.05
SYMMETRIC_EITHER_MIN = 0.25
SYMMETRIC_BOTH_SLACK = 0.125   # both >= either - SLACK
SYMMETRIC_TE_TM_DELTA = 0.125  # |te - tm| <= DELTA


def classify_shape(unpol: float, te: float, tm: float, either: float, both: float) -> dict:
    """Operationalize the 4-class complementarity assignment.

    Returns dict with 'class', 'sub_rules_fired', 'notes'.
    """
    rules_fired = []
    notes = []

    # 1. Null: both polarizations and unpol all near-zero
    is_null = either <= NULL_THRESH and unpol <= NULL_THRESH
    if is_null:
        rules_fired.append("null")

    # 2. Inverting: unpol catches more than either-pol (signal lost in pol split)
    is_inverting = unpol > either + INVERTING_DELTA
    if is_inverting:
        rules_fired.append("inverting")

    # 3. Complementary: TE-or-TM swaps high, but both-together swaps low
    #    (TE and TM swap on different K-drives; differential coverage)
    cthresh = max(0.0, either * COMPLEMENTARY_BOTH_MAX_FACTOR - COMPLEMENTARY_BOTH_SLACK)
    is_complementary = (either >= COMPLEMENTARY_EITHER_MIN) and (both <= cthresh)
    if is_complementary:
        rules_fired.append("complementary")

    # 4. Symmetric: TE-prev ~= TM-prev AND both ~= either (no differential)
    is_symmetric = (
        (either >= SYMMETRIC_EITHER_MIN)
        and (both >= either - SYMMETRIC_BOTH_SLACK)
        and (abs(te - tm) <= SYMMETRIC_TE_TM_DELTA)
    )
    if is_symmetric:
        rules_fired.append("symmetric")

    # Class precedence (priority order if multiple fire):
    #   null > inverting > complementary > symmetric > mixed
    # null and inverting are mutually exclusive of the others by construction
    # (low-signal vs anti-correlation).
    if is_null:
        klass = "null"
    elif is_inverting:
        klass = "inverting"
    elif is_complementary and is_symmetric:
        # Should not occur with the threshold settings; flag if it does.
        klass = "mixed"
        notes.append("both complementary and symmetric rules fired -- threshold ambiguity")
    elif is_complementary:
        klass = "complementary"
    elif is_symmetric:
        klass = "symmetric"
    else:
        klass = "mixed"

    return {
        "class": klass,
        "sub_rules_fired": rules_fired,
        "notes": notes,
    }


# -----------------------------------------------------------------------------
# Workability criteria
# -----------------------------------------------------------------------------
def eval_criterion_A_consistency(per_shape: dict) -> dict:
    """A: At least 2 shape pairs share a symmetry group AND fall in the same class.

    Operationalized:
      - Group shapes by symmetry-group string.
      - For each group with >= 2 shapes, count how many fall in the SAME class.
      - Criterion passes if at least one such group has >= 2 shapes in the
        same class.
      - Also report: groups with multiple shapes that scatter across classes
        (Criterion-A counter-evidence).
    """
    group_to_shapes = defaultdict(list)
    group_to_classes = defaultdict(list)
    for shape, entry in per_shape.items():
        g = entry["symmetry"]["group"]
        group_to_shapes[g].append(shape)
        group_to_classes[g].append(entry["complementarity"]["class"])

    consistent_groups = []  # groups with >=2 shapes in same class
    scattered_groups = []   # groups with >=2 shapes scattered across classes

    for g, shapes in group_to_shapes.items():
        if len(shapes) < 2:
            continue
        classes = group_to_classes[g]
        class_set = set(classes)
        # find any class with >= 2 shapes in this group
        from collections import Counter
        cls_count = Counter(classes)
        any_repeated_class = any(cnt >= 2 for cnt in cls_count.values())
        if any_repeated_class:
            consistent_groups.append({
                "group": g,
                "shapes": shapes,
                "classes": classes,
                "repeated_class": [c for c, cnt in cls_count.items() if cnt >= 2],
            })
        if len(class_set) >= 2:
            scattered_groups.append({
                "group": g,
                "shapes": shapes,
                "classes": classes,
                "class_set": sorted(list(class_set)),
            })

    passes = len(consistent_groups) >= 1
    return {
        "passes": passes,
        "consistent_groups": consistent_groups,
        "scattered_groups": scattered_groups,
        "description": "A: same group -> same class. Need >=1 group with >=2 shapes in same class.",
    }


def eval_criterion_B_discrimination(per_shape: dict) -> dict:
    """B: At least 2 distinct symmetry groups occupy at least 2 distinct
    complementarity classes.

    Operationalized:
      - Build (group, class) pair set.
      - Count distinct groups and distinct classes.
      - Passes if >=2 groups and >=2 classes appear among the 9 shapes.
    """
    group_class_pairs = set()
    for entry in per_shape.values():
        g = entry["symmetry"]["group"]
        c = entry["complementarity"]["class"]
        group_class_pairs.add((g, c))

    groups = set(g for g, _ in group_class_pairs)
    classes = set(c for _, c in group_class_pairs)

    passes = len(groups) >= 2 and len(classes) >= 2
    note = ""
    if passes and len(group_class_pairs) >= 5:
        note = ("Trivially satisfied: with 7+ distinct groups and 4-5 classes among "
                "9 shapes, B passes structurally for any non-collapsed assignment. "
                "B's pass is methodologically weak.")
    return {
        "passes": passes,
        "n_distinct_groups": len(groups),
        "n_distinct_classes": len(classes),
        "n_distinct_pairs": len(group_class_pairs),
        "groups": sorted(list(groups)),
        "classes": sorted(list(classes)),
        "description": "B: >=2 distinct groups in >=2 distinct classes.",
        "note": note,
    }


def eval_criterion_C_mechanism(per_shape: dict) -> dict:
    """C: High-symmetry groups (Oh, Ih, Td) correlate with complementarity/null;
    low-symmetry groups (Cs, Ci, D_Nh) correlate with symmetric.

    Operationalized:
      - Partition shapes by symmetry rank ("high"=high-symmetry; otherwise
        treated as "low-or-mid").
      - For high-rank: count fraction falling in {complementary, null}.
      - For low-or-mid-rank: count fraction falling in {symmetric}.
      - Passes if BOTH fractions are >= 0.5 (majority match in both
        partitions). This is a conservative read of "correlate" -- the
        task spec doesn't pin a threshold so we require simple majority.
    """
    high_shapes = []
    low_shapes = []  # includes mid per task wording (Cs, Ci, D_Nh are all "low/mid")
    for shape, entry in per_shape.items():
        rank = entry["symmetry"]["rank"]
        klass = entry["complementarity"]["class"]
        if rank == "high":
            high_shapes.append((shape, klass))
        else:
            low_shapes.append((shape, klass))

    high_predicted_classes = {"complementary", "null"}
    low_predicted_class = "symmetric"

    high_hits = sum(1 for _, c in high_shapes if c in high_predicted_classes)
    low_hits = sum(1 for _, c in low_shapes if c == low_predicted_class)

    high_frac = high_hits / len(high_shapes) if high_shapes else 0.0
    low_frac = low_hits / len(low_shapes) if low_shapes else 0.0

    passes_threshold = 0.5
    passes = (high_frac >= passes_threshold) and (low_frac >= passes_threshold)

    return {
        "passes": passes,
        "high_partition": {
            "shapes_and_classes": high_shapes,
            "n_hits": high_hits,
            "n_total": len(high_shapes),
            "fraction": high_frac,
            "predicted_classes": sorted(list(high_predicted_classes)),
        },
        "low_partition": {
            "shapes_and_classes": low_shapes,
            "n_hits": low_hits,
            "n_total": len(low_shapes),
            "fraction": low_frac,
            "predicted_class": low_predicted_class,
        },
        "threshold": passes_threshold,
        "description": "C: high-symm -> complementary or null; low/mid-symm -> symmetric. Need both partitions >=0.5 majority match.",
    }


# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output-dir", default=OUTPUT_DIR)
    parser.add_argument("--stage1-json", default=STAGE1_PREVALENCE_JSON)
    parser.add_argument("--stage1b-json", default=STAGE1B_BY_SHAPE_JSON)
    args = parser.parse_args()

    os.makedirs(args.output_dir, exist_ok=True)

    # --- Load Stage 1 (unpol) per-shape ---
    with open(args.stage1_json) as f:
        stage1 = json.load(f)
    # prevalence_summary.json schema: by_shape dict {shape: {swap_prev, ...}}
    stage1_by_shape = {}
    by_shape_block = stage1.get("by_shape", {})
    for shape, entry in by_shape_block.items():
        prev = entry.get("swap_prev") or entry.get("swap_prevalence") or entry.get("prevalence")
        if prev is None:
            # try nested
            prev = entry.get("n_swap", 0) / max(entry.get("n_pairs", 1), 1)
        stage1_by_shape[shape] = float(prev)

    # --- Load Stage 1b auto-axis per-shape ---
    with open(args.stage1b_json) as f:
        stage1b = json.load(f)
    stage1b_auto = stage1b["auto_axis"]

    # --- Resolve key-naming differences ---
    # Stage 1b uses "16cell"; Stage 1 prevalence_summary uses "16-cell".
    # Build canonical name -> Stage 1b name mapping by exact + dash-strip match.
    def canon(s):
        return s.replace("-", "").replace("_", "").replace(" ", "").lower()

    stage1_canon = {canon(k): k for k in stage1_by_shape}
    stage1b_canon = {canon(k): k for k in stage1b_auto}

    # --- Assemble per-shape records ---
    per_shape = {}
    for shape_table_name, sym in PILOT_SYMMETRY_TABLE.items():
        c = canon(shape_table_name)
        s1_key = stage1_canon.get(c)
        s1b_key = stage1b_canon.get(c)
        if s1_key is None or s1b_key is None:
            print(f"WARN: shape {shape_table_name!r} (canon {c!r}) not found in inputs; "
                  f"stage1_keys={list(stage1_by_shape.keys())}, "
                  f"stage1b_keys={list(stage1b_auto.keys())}")
            continue
        unpol = stage1_by_shape[s1_key]
        s1b = stage1b_auto[s1b_key]
        te = float(s1b["swap_prevalence_te"])
        tm = float(s1b["swap_prevalence_tm"])
        either = float(s1b["swap_prevalence_either"])
        both = float(s1b["swap_prevalence_both"])

        klass = classify_shape(unpol, te, tm, either, both)

        per_shape[shape_table_name] = {
            "id": sym["id"],
            "symmetry": sym,
            "prevalences": {
                "stage1_unpol": unpol,
                "stage1b_auto_te": te,
                "stage1b_auto_tm": tm,
                "stage1b_auto_either": either,
                "stage1b_auto_both": both,
            },
            "complementarity": klass,
        }

    # --- Evaluate workability criteria ---
    crit_A = eval_criterion_A_consistency(per_shape)
    crit_B = eval_criterion_B_discrimination(per_shape)
    crit_C = eval_criterion_C_mechanism(per_shape)

    any_pass = crit_A["passes"] or crit_B["passes"] or crit_C["passes"]
    decision = "PASS_WORKABLE" if any_pass else "FAIL_UNWORKABLE"

    # --- Honest-negative B-trivial-pass commentary ---
    # If only B passes and A and C both fail, the decision is technically PASS
    # but structurally weak; flag for downstream gating.
    structurally_weak_pass = (
        any_pass
        and (not crit_A["passes"])
        and (not crit_C["passes"])
        and crit_B["passes"]
        and crit_B.get("note")
    )

    # --- Build summary ---
    summary = {
        "analysis_date": "2026-05-16",
        "script": "scripts/step1_symmetry_class_correlation.py",
        "stage1_input": args.stage1_json,
        "stage1b_input": args.stage1b_json,
        "n_pilot_shapes": len(per_shape),
        "thresholds": {
            "NULL_THRESH": NULL_THRESH,
            "INVERTING_DELTA": INVERTING_DELTA,
            "COMPLEMENTARY_EITHER_MIN": COMPLEMENTARY_EITHER_MIN,
            "COMPLEMENTARY_BOTH_MAX_FACTOR": COMPLEMENTARY_BOTH_MAX_FACTOR,
            "COMPLEMENTARY_BOTH_SLACK": COMPLEMENTARY_BOTH_SLACK,
            "SYMMETRIC_EITHER_MIN": SYMMETRIC_EITHER_MIN,
            "SYMMETRIC_BOTH_SLACK": SYMMETRIC_BOTH_SLACK,
            "SYMMETRIC_TE_TM_DELTA": SYMMETRIC_TE_TM_DELTA,
            "criterion_C_majority_threshold": 0.5,
        },
        "criterion_A": crit_A,
        "criterion_B": crit_B,
        "criterion_C": crit_C,
        "any_pass": any_pass,
        "decision": decision,
        "structurally_weak_pass": bool(structurally_weak_pass),
        "structurally_weak_note": (
            "Only criterion B (the most permissive) passes; A and C both fail. "
            "B is trivially satisfied here by the diversity of distinct groups "
            "and classes. The literal pre-registered rule says PASS_WORKABLE "
            "(at-least-one-criterion), but the predictive content of B's pass "
            "is structurally weak."
        ) if structurally_weak_pass else "",
        "per_shape_summary": {
            shape: {
                "id": entry["id"],
                "group": entry["symmetry"]["group"],
                "rank": entry["symmetry"]["rank"],
                "class": entry["complementarity"]["class"],
                "unpol": entry["prevalences"]["stage1_unpol"],
                "auto_either": entry["prevalences"]["stage1b_auto_either"],
                "auto_both": entry["prevalences"]["stage1b_auto_both"],
            }
            for shape, entry in per_shape.items()
        },
    }

    # --- Write outputs ---
    with open(os.path.join(args.output_dir, "step1_per_shape.json"), "w") as f:
        json.dump(per_shape, f, indent=2)
    with open(os.path.join(args.output_dir, "step1_summary.json"), "w") as f:
        json.dump(summary, f, indent=2)

    # --- Human-readable summary ---
    lines = []
    lines.append("# Step 1 - Symmetry-Group vs Polarization-Complementarity Class")
    lines.append("")
    lines.append(f"**Decision**: `{decision}`")
    if structurally_weak_pass:
        lines.append("")
        lines.append("**WARNING**: PASS_WORKABLE on B only (the most permissive criterion). "
                     "A and C both FAIL. B's pass is structurally weak (trivially "
                     "satisfied by group-class diversity).")
    lines.append("")
    lines.append("## Per-shape classification")
    lines.append("")
    lines.append("| Shape | id | Group | Rank | unpol | auto-either | auto-both | Class |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for shape, entry in per_shape.items():
        p = entry["prevalences"]
        lines.append(
            f"| {shape} | {entry['id']} | {entry['symmetry']['group']} | "
            f"{entry['symmetry']['rank']} | {p['stage1_unpol']:.2f} | "
            f"{p['stage1b_auto_either']:.2f} | {p['stage1b_auto_both']:.2f} | "
            f"**{entry['complementarity']['class']}** |"
        )
    lines.append("")
    lines.append("## Criterion A - Consistency (same group -> same class)")
    lines.append("")
    lines.append(f"**{'PASS' if crit_A['passes'] else 'FAIL'}**")
    lines.append("")
    if crit_A["consistent_groups"]:
        lines.append("Consistent groups (>=2 shapes, same class):")
        for g in crit_A["consistent_groups"]:
            lines.append(f"  - {g['group']}: {g['shapes']} all in {g['repeated_class']}")
    else:
        lines.append("No symmetry group has >=2 shapes in the same complementarity class.")
    if crit_A["scattered_groups"]:
        lines.append("")
        lines.append("Scattered groups (>=2 shapes, different classes -- counter-evidence):")
        for g in crit_A["scattered_groups"]:
            lines.append(f"  - {g['group']}: shapes={g['shapes']}, classes={g['classes']}")
    lines.append("")
    lines.append("## Criterion B - Discrimination (>=2 groups, >=2 classes)")
    lines.append("")
    lines.append(f"**{'PASS' if crit_B['passes'] else 'FAIL'}**")
    lines.append("")
    lines.append(f"Distinct groups: {crit_B['n_distinct_groups']} ({crit_B['groups']})")
    lines.append(f"Distinct classes: {crit_B['n_distinct_classes']} ({crit_B['classes']})")
    lines.append(f"Distinct (group, class) pairs: {crit_B['n_distinct_pairs']}")
    if crit_B.get("note"):
        lines.append("")
        lines.append(f"NOTE: {crit_B['note']}")
    lines.append("")
    lines.append("## Criterion C - Mechanism alignment (high-symm -> comp/null; low/mid-symm -> symmetric)")
    lines.append("")
    lines.append(f"**{'PASS' if crit_C['passes'] else 'FAIL'}** "
                 f"(threshold: both partitions >= {crit_C['threshold']})")
    lines.append("")
    lines.append(f"High-symmetry partition ({crit_C['high_partition']['n_total']} shapes): "
                 f"hits {crit_C['high_partition']['n_hits']}/{crit_C['high_partition']['n_total']} "
                 f"= {crit_C['high_partition']['fraction']:.2f}")
    for shape, klass in crit_C['high_partition']['shapes_and_classes']:
        in_pred = klass in crit_C['high_partition']['predicted_classes']
        mark = "[YES]" if in_pred else "[NO] "
        lines.append(f"  {mark} {shape}: {klass}")
    lines.append("")
    lines.append(f"Low/mid-symmetry partition ({crit_C['low_partition']['n_total']} shapes): "
                 f"hits {crit_C['low_partition']['n_hits']}/{crit_C['low_partition']['n_total']} "
                 f"= {crit_C['low_partition']['fraction']:.2f}")
    for shape, klass in crit_C['low_partition']['shapes_and_classes']:
        in_pred = klass == crit_C['low_partition']['predicted_class']
        mark = "[YES]" if in_pred else "[NO] "
        lines.append(f"  {mark} {shape}: {klass}")
    lines.append("")
    lines.append("## Overall verdict")
    lines.append("")
    lines.append(f"- Criterion A: {'PASS' if crit_A['passes'] else 'FAIL'}")
    lines.append(f"- Criterion B: {'PASS' if crit_B['passes'] else 'FAIL'}")
    lines.append(f"- Criterion C: {'PASS' if crit_C['passes'] else 'FAIL'}")
    lines.append(f"- Any pass: {any_pass}")
    lines.append(f"- **Decision**: {decision}")
    if structurally_weak_pass:
        lines.append("")
        lines.append("- **Structurally weak pass**: PASS_WORKABLE on B only. The pre-registered "
                     "literal rule says PASS, but A and C both fail decisively; B's pass is "
                     "uninformative as a predictive rule.")

    with open(os.path.join(args.output_dir, "step1_summary.md"), "w") as f:
        f.write("\n".join(lines) + "\n")

    # --- Console output ---
    print("=" * 70)
    print(f"Step 1 decision: {decision}")
    print("=" * 70)
    print(f"  Criterion A (consistency):    {'PASS' if crit_A['passes'] else 'FAIL'}")
    print(f"  Criterion B (discrimination): {'PASS' if crit_B['passes'] else 'FAIL'}")
    print(f"  Criterion C (mechanism):      {'PASS' if crit_C['passes'] else 'FAIL'}")
    if structurally_weak_pass:
        print("  WARNING: Only B passes; B is structurally weak (trivially satisfied).")
    print()
    print("Per-shape:")
    for shape, entry in per_shape.items():
        print(f"  {shape:30s} id={entry['id']:3d}  "
              f"group={entry['symmetry']['group']:14s}  "
              f"rank={entry['symmetry']['rank']:4s}  "
              f"class={entry['complementarity']['class']}")
    print()
    print(f"Outputs written to: {args.output_dir}")


if __name__ == "__main__":
    main()
