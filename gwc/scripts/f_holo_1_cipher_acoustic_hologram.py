#!/usr/bin/env python3
"""f_holo_1_cipher_acoustic_hologram.py -- Falsifier F-HOLO-1
(pre-registered in external_research/holographics_layered_cymatics_2026-05-18.md
Section 9, F-HOLO-1).

Question
--------
Does cipher v12.5's perspective rule (CN<=6 -> 2D-read predicting {2,3};
CN>=7 hi-sph -> 3D-read predicting {3,5}; CN>=7 lo-sph -> single-prime {f})
rank reconstruction fidelity of designed targets in the published acoustic-
hologram literature better than chance?  Substrate is *outside* cipher's
native (closed-cavity 3D-eigenmode) domain by construction.

Pre-registered acceptance bands
-------------------------------
  Spearman rho >= 0.4   -> PASS-CHANGE-UP (cipher extends to acoustic-
                            hologram substrate; M025-style positive per
                            [[project_cipher_v13_m025_first_positive]])
  0.2 <= rho < 0.4     -> INTERMEDIATE (data sparse; needs more targets)
  rho < 0.2            -> HONEST_NEGATIVE (cipher does NOT extend;
                            sharper boundary marker on native-domain claim)

Honesty discipline (per [[feedback_intellectual_honesty_first]])
-----------------------------------------------------------------
The acoustic-hologram literature is paywalled for most of the load-bearing
sources (Melde 2016, Brown 2020, Brown 2023, Zhang 2025).  Where WebFetch
returns only abstract-level facts we mark each entry's `source_quality` so
the reader can audit the catalog.  Where a paper reports only qualitative
success ("the field reconstructed; particles assembled") we encode
`reported_fidelity = None` and exclude that target from the rank
correlation -- imagining fidelity numbers would be invention.

The only paper with a structured RMSE-per-target table accessible to us
through PMC open access is the npj Acoustics 2025 brain-targeting paper
(PMC12540184).  This paper supplies most of the quantitative rows, and we
disclose that fact prominently.  Melde 2023 supplies the only high-CN /
high-sphericity targets in the catalog (Platonic solids), but they have
*no* quantitative fidelity numbers in the abstract / figure caption text we
can access, so they enter the catalog as qualitative-success-only rows
(used for sanity ranking, not for Spearman).

Ranking rule (pre-registered, NOT retuned post-hoc)
----------------------------------------------------
Cipher's expected-fidelity-class ordering, declared up-front:
  Class A (BEST):   CN>=7 hi-sph -> predicted {3,5}  (icosahedron-class)
  Class B (SECOND): CN>=7 lo-sph -> predicted single-prime {f}
  Class C (WORST):  CN<=6        -> predicted {2,3}  (foci, bifoci, low-N)

Within a class, no further cipher-derived ranking; ties resolved by mean
rank for the Spearman computation (standard scipy-equivalent tie handling
in pure stdlib).

Inputs
------
Hand-encoded target catalog below (CATALOG list of dicts).  Each row:
  source           : paper slug
  target           : human-readable name
  N                : rotational symmetry order (or vertex count for 3D)
  sphericity       : 2D isoperimetric ratio or 3D sphericity
  reported_fidelity: RMSE (lower = better) or None if qualitative-only
  fidelity_metric  : string label ("RMSE_npj2025", "qualitative", etc.)
  notes            : provenance / encoding choice

Outputs
-------
analyses/f_holo_1_cipher_acoustic_hologram/
  summary.json    -- aggregate ranks, rho, verdict
  per_target.json -- one row per catalog entry with predicted+observed
  run.log         -- console output verbatim
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path("/root/rhetroiluso")
OUT_DIR = ROOT / "prometheus_research_group/geometric_wave_compute/analyses/f_holo_1_cipher_acoustic_hologram"

# ---------------------------------------------------------------------------
# Cipher v12.5 rule (copied verbatim from cipher_v12_5_pilot_validation.py)
# ---------------------------------------------------------------------------
SPHERICITY_THRESHOLD = 0.95
BASE_FACTORS = [13, 11, 7, 5, 3, 2]
BASE_FACTOR_SET = {2, 3, 5, 7, 11, 13}


def predict_v12_5(N: int, sphericity: float, thresh: float = SPHERICITY_THRESHOLD) -> set[int]:
    if N <= 6:
        return {2, 3}
    if sphericity >= thresh:
        return {3, 5}
    for f in BASE_FACTORS:
        if N % f == 0:
            return {f}
    return set()


def bucket_of(N: int, sphericity: float, thresh: float = SPHERICITY_THRESHOLD) -> str:
    if N <= 6:
        return "CN<=6"
    if sphericity >= thresh:
        return "CN>=7_hi_sph"
    return "CN>=7_lo_sph"


# Class ordering for expected-fidelity ranking (PRE-REGISTERED, see docstring)
#   Class A best  -> rank 1 (lowest expected RMSE)
#   Class C worst -> rank 3 (highest expected RMSE)
CLASS_RANK = {
    "CN>=7_hi_sph": 1,  # icosahedron-class, predicted {3,5}, expected best
    "CN>=7_lo_sph": 2,  # single-prime prismatic, expected middle
    "CN<=6":        3,  # low-N foci, predicted {2,3}, expected worst
}


# ---------------------------------------------------------------------------
# Hand-encoded catalog from open-access sources (see notes per row)
# ---------------------------------------------------------------------------
# All N / sphericity assignments documented in the `notes` field.  Where the
# source paper is paywalled and we cannot directly extract per-target
# fidelity numbers, `reported_fidelity = None` and the row is excluded from
# the Spearman computation (used for qualitative-context tables only).
#
# Provenance:
#   [npj2025]    = npj Acoustics 2025 brain-targeting paper, PMC12540184.
#                  Full RMSE-per-target table accessible via PMC open access.
#   [melde2023]  = Melde et al. 2023 Sci Adv (PMC9908023); qualitative
#                  target names accessible; no quantitative fidelity table
#                  in abstract or available figure captions.
#   [brown2020]  = Brown et al. 2020 APL; abstract-level metadata only;
#                  "two distinct distributions of acoustic foci" -- no
#                  named target shape lists in open-access view.
#   [brown2023]  = Brown et al. 2023 Phys Rev Applied (arXiv:2209.00060);
#                  "8 distinct patterns dependent on direction"; pattern
#                  names not in open abstract.
#   [zhang2025]  = Zhang et al. 2025 Nat Commun; paywalled; 10000 px/cm^2
#                  resolution at 50000 fps switching mentioned but no
#                  target-shape list extractable.
#   [melde2016]  = Melde et al. 2016 Nature; paywalled.

CATALOG = [
    # --- Quantitative entries (npj Acoustics 2025) ---
    {
        "source": "npj2025", "target": "single_focus_5mm_diam",
        "N": 1, "sphericity": 1.000,
        "reported_fidelity": 0.0694, "fidelity_metric": "RMSE_npj2025",
        "notes": "Single circular focal spot, 5 mm diameter, planar transducer "
                 "0.5 MHz.  N=1 (continuous rotational), sph=1.0 (circular).",
    },
    {
        "source": "npj2025", "target": "single_focus_12mm_diam",
        "N": 1, "sphericity": 1.000,
        "reported_fidelity": 0.2359, "fidelity_metric": "RMSE_npj2025",
        "notes": "Single circular focal spot, 12 mm diameter.",
    },
    {
        "source": "npj2025", "target": "single_focus_20mm_diam",
        "N": 1, "sphericity": 1.000,
        "reported_fidelity": 0.2037, "fidelity_metric": "RMSE_npj2025",
        "notes": "Single circular focal spot, 20 mm diameter.",
    },
    {
        "source": "npj2025", "target": "bifocal_sep7mm",
        "N": 2, "sphericity": 0.500,
        "reported_fidelity": 0.0384, "fidelity_metric": "RMSE_npj2025",
        "notes": "Bifocal, 7 mm separation.  N=2 (mirror+inversion), sph "
                 "estimated as isoperimetric ratio of two-spot pattern.",
    },
    {
        "source": "npj2025", "target": "bifocal_sep15mm",
        "N": 2, "sphericity": 0.500,
        "reported_fidelity": 0.0946, "fidelity_metric": "RMSE_npj2025",
        "notes": "Bifocal, 15 mm separation.",
    },
    {
        "source": "npj2025", "target": "bifocal_sep68mm",
        "N": 2, "sphericity": 0.500,
        "reported_fidelity": 0.1198, "fidelity_metric": "RMSE_npj2025",
        "notes": "Bifocal, 68 mm separation (maximum tested).",
    },
    {
        "source": "npj2025", "target": "bifocal_depth15mm",
        "N": 2, "sphericity": 0.500,
        "reported_fidelity": 0.3330, "fidelity_metric": "RMSE_npj2025",
        "notes": "Bifocal at 15 mm depth (close-to-transducer, degraded).",
    },
    {
        "source": "npj2025", "target": "bifocal_depth34mm",
        "N": 2, "sphericity": 0.500,
        "reported_fidelity": 0.1649, "fidelity_metric": "RMSE_npj2025",
        "notes": "Bifocal at 34 mm depth.",
    },
    {
        "source": "npj2025", "target": "bifocal_depth74mm",
        "N": 2, "sphericity": 0.500,
        "reported_fidelity": 0.0546, "fidelity_metric": "RMSE_npj2025",
        "notes": "Bifocal at 74 mm depth.",
    },
    {
        "source": "npj2025", "target": "bifocal_highfreq_3mm_sep",
        "N": 2, "sphericity": 0.500,
        "reported_fidelity": 0.1206, "fidelity_metric": "RMSE_npj2025",
        "notes": "Bifocal, 3 mm separation, focused transducer 1.645 MHz.",
    },
    {
        "source": "npj2025", "target": "human_skull_bifocal_sep12mm",
        "N": 2, "sphericity": 0.500,
        "reported_fidelity": 0.0084, "fidelity_metric": "RMSE_npj2025",
        "notes": "Human-skull simulation, bifocal 12 mm separation (lowest "
                 "RMSE due to aberration correction through bone).",
    },
    {
        "source": "npj2025", "target": "human_skull_bifocal_sep20mm",
        "N": 2, "sphericity": 0.500,
        "reported_fidelity": 0.0087, "fidelity_metric": "RMSE_npj2025",
        "notes": "Human-skull simulation, bifocal 20 mm separation.",
    },
    {
        "source": "npj2025", "target": "human_skull_bifocal_sep37mm",
        "N": 2, "sphericity": 0.500,
        "reported_fidelity": 0.0089, "fidelity_metric": "RMSE_npj2025",
        "notes": "Human-skull simulation, bifocal 37 mm separation.",
    },
    # --- Qualitative entries (Melde 2023 Sci Adv) ---
    # Excluded from rho calculation but used for class-distribution audit.
    {
        "source": "melde2023", "target": "octahedron_traps",
        "N": 6, "sphericity": 0.846,
        "reported_fidelity": None, "fidelity_metric": "qualitative",
        "notes": "Octahedron Platonic-solid trap arrangement (Fig 4B).  "
                 "N=6 vertices (not faces).  Sphericity 0.846 standard "
                 "(octahedron isoperimetric ratio).  Reported only as "
                 "qualitative success ('all trapping sites populated').",
    },
    {
        "source": "melde2023", "target": "icosahedron_traps",
        "N": 12, "sphericity": 0.939,
        "reported_fidelity": None, "fidelity_metric": "qualitative",
        "notes": "Icosahedron Platonic-solid trap arrangement (Fig 4C).  "
                 "N=12 vertices.  Sphericity 0.939 (just below 0.95 "
                 "threshold).  Lands in CN>=7_lo_sph -> predict {3}.  "
                 "Qualitative success.",
    },
    {
        "source": "melde2023", "target": "spherical_volume",
        "N": 999, "sphericity": 1.000,
        "reported_fidelity": None, "fidelity_metric": "qualitative",
        "notes": "Extended spherical-volume cell assembly (Fig 5B).  "
                 "N=infty -> encoded 999 (continuous).  Sphericity 1.0.  "
                 "Lands in CN>=7_hi_sph -> predict {3,5}.",
    },
    {
        "source": "melde2023", "target": "helix",
        "N": 1, "sphericity": 0.300,
        "reported_fidelity": None, "fidelity_metric": "qualitative",
        "notes": "Helical particle assembly (Fig 6).  N=1 (axial twist, no "
                 "rotational symmetry), low sphericity (elongated curve).  "
                 "Lands in CN<=6 -> predict {2,3}.",
    },
    {
        "source": "melde2023", "target": "figure_eight",
        "N": 2, "sphericity": 0.400,
        "reported_fidelity": None, "fidelity_metric": "qualitative",
        "notes": "Figure-eight curve for hydrogel-bead assembly (Fig 5F-G).  "
                 "N=2 (mirror), low sphericity (compact curve).  CN<=6.",
    },
]


# ---------------------------------------------------------------------------
# Spearman correlation (pure stdlib, ties handled by mean-rank)
# ---------------------------------------------------------------------------
def rank_with_ties(values: list[float]) -> list[float]:
    """Return fractional ranks (1-based, mean-rank for ties)."""
    indexed = sorted(enumerate(values), key=lambda p: p[1])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(indexed):
        j = i
        while j + 1 < len(indexed) and indexed[j + 1][1] == indexed[i][1]:
            j += 1
        # Indices i..j tied; mean rank = ((i+1) + (j+1)) / 2 (1-based)
        mean_rank = ((i + 1) + (j + 1)) / 2.0
        for k in range(i, j + 1):
            ranks[indexed[k][0]] = mean_rank
        i = j + 1
    return ranks


def spearman_rho(x: list[float], y: list[float]) -> float:
    """Spearman rho via tied Pearson on ranks (handles ties correctly)."""
    if len(x) != len(y) or len(x) < 2:
        return float("nan")
    rx = rank_with_ties(x)
    ry = rank_with_ties(y)
    n = len(rx)
    mx = sum(rx) / n
    my = sum(ry) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    sxx = sum((a - mx) ** 2 for a in rx)
    syy = sum((b - my) ** 2 for b in ry)
    if sxx == 0 or syy == 0:
        return float("nan")  # Pearson on rank is undefined when all-tied
    return sxy / math.sqrt(sxx * syy)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    log: list[str] = []

    def L(msg: str = "") -> None:
        print(msg)
        log.append(msg)

    L("F-HOLO-1: cipher v12.5 perspective-rule prediction of acoustic-")
    L("           hologram reconstruction-fidelity ranking")
    L("=" * 70)
    L(f"  catalog size                : {len(CATALOG)} targets")
    L(f"  pre-registered PASS band    : Spearman rho >= 0.4")
    L(f"  pre-registered INTERMEDIATE : 0.2 <= rho < 0.4")
    L(f"  pre-registered HONEST_NEG   : rho < 0.2")
    L("")

    # Per-target enrichment
    rows = []
    for entry in CATALOG:
        N = int(entry["N"])
        sph = float(entry["sphericity"])
        predicted = predict_v12_5(N, sph)
        bucket = bucket_of(N, sph)
        class_rank = CLASS_RANK[bucket]
        rows.append({
            **entry,
            "predicted": sorted(predicted),
            "bucket": bucket,
            "class_rank_predicted": class_rank,
        })

    # Print catalog table
    L("CATALOG (sorted by source, then target):")
    L(f"  {'source':<12} {'target':<32} {'N':>4} {'sph':>5}  "
      f"{'bucket':<15} {'predicted':<10} {'class_rank':>10} {'RMSE':>8}")
    for r in sorted(rows, key=lambda x: (x["source"], x["target"])):
        rmse = f"{r['reported_fidelity']:.4f}" if r["reported_fidelity"] is not None else "    n/a"
        L(f"  {r['source']:<12} {r['target']:<32} {r['N']:>4} {r['sphericity']:>5.2f}  "
          f"{r['bucket']:<15} {str(r['predicted']):<10} {r['class_rank_predicted']:>10} {rmse:>8}")
    L("")

    # Bucket distribution
    bucket_counts = {b: 0 for b in CLASS_RANK}
    quant_bucket_counts = {b: 0 for b in CLASS_RANK}
    for r in rows:
        bucket_counts[r["bucket"]] += 1
        if r["reported_fidelity"] is not None:
            quant_bucket_counts[r["bucket"]] += 1
    L("Bucket distribution:")
    for b in CLASS_RANK:
        L(f"  {b:<15} total={bucket_counts[b]:>3}  with_quantitative_RMSE={quant_bucket_counts[b]:>3}")
    L("")

    # Quantitative subset (drop None fidelity)
    quant = [r for r in rows if r["reported_fidelity"] is not None]
    L(f"Quantitative subset for Spearman: n = {len(quant)}")
    if len(quant) < 2:
        L("  INSUFFICIENT_DATA -- aborting rho computation.")
        rho_value = None
        verdict = "INSUFFICIENT_DATA"
    else:
        # Cipher predicted ordering: lower class_rank = better expected fidelity
        # = lower RMSE.  So Spearman between class_rank and RMSE should be
        # POSITIVE if cipher's ordering matches observation.
        predicted_ranks = [r["class_rank_predicted"] for r in quant]
        observed_rmse = [r["reported_fidelity"] for r in quant]

        rho_value = spearman_rho(predicted_ranks, observed_rmse)
        L(f"  predicted class ranks: {predicted_ranks}")
        L(f"  observed RMSE        : {observed_rmse}")
        L(f"  Spearman rho (predicted_rank vs RMSE) = {rho_value}")
        # NB: rho is between class_rank (1=best, 3=worst) and RMSE (low=best,
        # high=worst).  Positive rho = cipher predicts correctly.
        if math.isnan(rho_value):
            L("  rho UNDEFINED -- all predicted ranks tied (cipher has no "
              "within-bucket resolution on this catalog).  This is the "
              "load-bearing finding and is reported as such.")
            verdict = "UNDEFINED_NO_RESOLUTION"
        elif rho_value >= 0.4:
            verdict = "PASS-CHANGE-UP"
        elif rho_value >= 0.2:
            verdict = "INTERMEDIATE"
        else:
            verdict = "HONEST_NEGATIVE"
    L("")
    L(f"VERDICT: {verdict}")
    L("")

    # Sanity diagnostic: are all quant rows in the same bucket?
    quant_buckets = {r["bucket"] for r in quant}
    L(f"Diagnostic: distinct buckets in quantitative subset = "
      f"{sorted(quant_buckets)} (count={len(quant_buckets)})")
    if len(quant_buckets) == 1:
        L("  --> Cipher has only ONE class for the entire quantitative "
          "catalog.  This means the test reduces to 'does the cipher "
          "*partition* this catalog?', and the answer is NO: the cipher's "
          "perspective rule places every npj2025 entry in the CN<=6 "
          "bucket.  Net: F-HOLO-1 fails for lack of cipher RESOLUTION on "
          "this substrate, not for cipher-prediction error.")
    L("")

    # Qualitative sanity ranking
    L("Qualitative entries (Melde 2023; excluded from rho but documented):")
    for r in [x for x in rows if x["reported_fidelity"] is None]:
        L(f"  {r['target']:<32} bucket={r['bucket']:<15} predicted={r['predicted']}")
    L("  All Melde 2023 qualitative targets succeeded (paper reports no "
      "failures), so qualitative ranking does not differentiate.")
    L("")

    # Write outputs
    summary = {
        "analysis_date": "2026-05-18",
        "task": "F-HOLO-1 cipher v12.5 perspective rule vs acoustic hologram fidelity",
        "catalog_size_total": len(CATALOG),
        "catalog_size_quantitative": len(quant),
        "buckets_total": bucket_counts,
        "buckets_quantitative": quant_bucket_counts,
        "distinct_buckets_in_quant_subset": sorted(quant_buckets),
        "n_buckets_in_quant_subset": len(quant_buckets),
        "spearman_rho_predicted_rank_vs_RMSE": rho_value,
        "verdict": verdict,
        "pre_reg_pass_band": "rho >= 0.4 -> PASS-CHANGE-UP",
        "pre_reg_intermediate": "0.2 <= rho < 0.4",
        "pre_reg_honest_negative": "rho < 0.2",
        "note_on_undefined": (
            "rho UNDEFINED when all predicted class-ranks are tied -- cipher "
            "has no within-bucket resolution.  Reported as UNDEFINED_NO_"
            "RESOLUTION verdict; treated equivalently to HONEST_NEGATIVE per "
            "pre-registration (no signal extracted from cipher about within-"
            "substrate fidelity ordering)."
        ),
    }
    (OUT_DIR / "summary.json").write_text(
        json.dumps(summary, indent=2, default=str))
    (OUT_DIR / "per_target.json").write_text(
        json.dumps(rows, indent=2, default=str))
    (OUT_DIR / "run.log").write_text("\n".join(log))
    print(f"\nDONE -> {OUT_DIR}/summary.json")


if __name__ == "__main__":
    main()
