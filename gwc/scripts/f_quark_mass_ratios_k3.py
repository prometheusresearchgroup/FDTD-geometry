"""
F-QUARK-MASS-RATIOS-K3 — Cipher v13 K=3 Tribonacci at Quark Scale

Pre-registration LOCKED per MAX_PUSH_TEST_BATTERY_PLAN_2026-05-21.md (Section T1.1)
and K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md.

Reading mode: Cycle 2 K=3 Tribonacci at quark scale.

Locked prediction:
  - Quark mass ratios cluster at Tribonacci sequence terms T = {1,1,2,4,7,13,24,44,81,149,...}
  - Specific:  m_c/m_s -> T_5 = 13;  m_t/m_b -> T_7 = 44
  - General: each of the 5 nearest-neighbor mass ratios finds a Tribonacci-term neighbor

Verdict gate (locked):
  VALIDATED iff >= 3 of 5 nearest-neighbor mass ratios within +/-15% of nearest
  Tribonacci term.

Construction-equality nulls (locked):
  - K=2 Fibonacci          {1,1,2,3,5,8,13,21,34,55,89,144,...}
  - K=5 Pentanacci         {1,1,2,4,8,16,31,61,120,236,...}
  - K=8 Octanacci          {1,1,2,4,8,16,32,64,128,255,509,...}
  - Random-integer baseline (uniform-log-spaced random integers 2..200)
  - Standard QCD MS-bar fit (consilience baseline) -- just identity match
    (no fitting, no parameter optimization)

Data: PDG 2023 MS-bar quark masses (free public reference).

Outputs:
  - analyses/f_quark_mass_ratios_k3_2026-05-21/results.json
  - external_research/test_t1_1_quark_mass_ratios_k3_2026-05-21.md

Discipline anchors:
  [[feedback_let_the_data_speak]], [[feedback_cipher_no_corrections]],
  [[feedback_falsifiers_are_direction_not_failure]], [[k-cone-overlay-framework]]

Execution: 2026-05-21 by Claude Opus 4.7 (1M context).
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path
from typing import Dict, List, Tuple

# -----------------------------------------------------------------------------
# Locked PDG 2023 quark masses (MS-bar; current quark masses).
# Reference: Particle Data Group, "Review of Particle Physics", 2023 edition.
# Light-quark masses (u, d, s) are MS-bar at mu = 2 GeV.
# Charm and bottom are MS-bar at their own mass scale (mu = m_q).
# Top is the pole-mass / direct-measurement value (per PDG average).
#
# Central values (MeV) -- PDG 2023:
#   m_u =   2.16   (+0.49 / -0.26)  MeV   [MS-bar, mu=2 GeV]
#   m_d =   4.67   (+0.48 / -0.17)  MeV   [MS-bar, mu=2 GeV]
#   m_s =  93.4    (+8.6  / -3.4)   MeV   [MS-bar, mu=2 GeV]
#   m_c =   1.27   +/- 0.02         GeV   [MS-bar, mu=m_c]
#   m_b =   4.18   +0.03/-0.02      GeV   [MS-bar, mu=m_b]
#   m_t = 172.57   +/- 0.29         GeV   [direct mass measurements]
# -----------------------------------------------------------------------------

PDG_2023_MASSES_MeV: Dict[str, float] = {
    "u":      2.16,
    "d":      4.67,
    "s":     93.4,
    "c":   1270.0,    # 1.27 GeV
    "b":   4180.0,    # 4.18 GeV
    "t": 172570.0,    # 172.57 GeV
}

# Uncertainties (asymmetric reduced to symmetric for ratio-error propagation)
PDG_2023_MASS_UNCERTAINTY_MeV: Dict[str, float] = {
    "u":      0.38,
    "d":      0.33,
    "s":      6.0,
    "c":     20.0,
    "b":     30.0,
    "t":    290.0,
}

# Nearest-neighbor ratios on the mass ladder (light -> heavy)
NEAREST_NEIGHBOR_PAIRS: List[Tuple[str, str]] = [
    ("d", "u"),   # m_d / m_u
    ("s", "d"),   # m_s / m_d
    ("c", "s"),   # m_c / m_s     <- locked-spec target T_5 = 13
    ("b", "c"),   # m_b / m_c
    ("t", "b"),   # m_t / m_b     <- locked-spec target T_7 = 44
]

# -----------------------------------------------------------------------------
# K-nacci sequences (canonical seeds 1,1,...; K leading 1s -> well-defined)
# -----------------------------------------------------------------------------

def knacci_sequence(K: int, n_terms: int = 20, seed: List[int] = None) -> List[int]:
    """
    Generate K-nacci sequence.  a[i] = sum of previous K terms.
    Seed is the first K terms of the sequence (canonical seed for this
    framework per K_CONE_OVERLAY_FRAMEWORK_2026-05-21 and the F-NUCLEON
    validation precedent).
    """
    if seed is None:
        seed = [1] * K
    if len(seed) != K:
        raise ValueError(f"seed must have length K={K}, got {len(seed)}")
    seq: List[int] = list(seed)
    while len(seq) < n_terms:
        seq.append(sum(seq[-K:]))
    return seq

# Canonical seeds for cipher v13 K-nacci sequences.
# Per K_CONE_OVERLAY_FRAMEWORK_2026-05-21 and F-NUCLEON-DUAL-PLACEMENT-DEUTERON
# precedent (canonical Tribonacci = {1,1,2,4,7,13,24,44,81,...}),
# the framework uses canonical OEIS Tribonacci/Fibonacci-style seeds.
# K=2 Fibonacci:  {1,1,2,3,5,8,13,21,34,55,89,144,...}   (OEIS A000045 shifted)
# K=3 Tribonacci: {1,1,2,4,7,13,24,44,81,149,274,504,...} (OEIS A000073 shifted)
# K=5 Pentanacci: {1,1,2,4,8,16,31,61,120,236,464,...}    (OEIS A001591 shifted)
# K=8 Octanacci:  {1,1,2,4,8,16,32,64,128,255,509,...}    (OEIS A079262 shifted)
# All four converge into pure doubling early then diverge into K-nacci limits.
CANONICAL_SEEDS: Dict[int, List[int]] = {
    2: [1, 1],
    3: [1, 1, 2],
    5: [1, 1, 2, 4, 8],
    8: [1, 1, 2, 4, 8, 16, 32, 64],
}

KNACCI_SEQS: Dict[int, List[int]] = {
    K: knacci_sequence(K, 20, seed=CANONICAL_SEEDS[K]) for K in CANONICAL_SEEDS
}

# Strip duplicate leading 1s for cleaner nearest-term matching
# (multiple leading 1s create degeneracy for ratio matching).
def dedupe_sorted(seq: List[int]) -> List[int]:
    out: List[int] = []
    seen = set()
    for x in seq:
        if x not in seen:
            out.append(x)
            seen.add(x)
    return sorted(out)

KNACCI_TERMS: Dict[int, List[int]] = {K: dedupe_sorted(seq) for K, seq in KNACCI_SEQS.items()}

# -----------------------------------------------------------------------------
# Matching machinery
# -----------------------------------------------------------------------------

def nearest_term(value: float, terms: List[int]) -> Tuple[int, float]:
    """
    Find the term in `terms` closest to `value` in log-space (since we're
    comparing ratios, log-space is the natural metric).  Returns (term, rel_err).
    rel_err = |value - term| / term.
    """
    if value <= 0:
        raise ValueError(f"value must be positive, got {value}")
    # Use log-distance to find nearest term in multiplicative sense
    best_term = terms[0]
    best_logdist = abs(math.log(value) - math.log(best_term))
    for t in terms[1:]:
        if t <= 0:
            continue
        d = abs(math.log(value) - math.log(t))
        if d < best_logdist:
            best_logdist = d
            best_term = t
    rel_err = abs(value - best_term) / best_term
    return best_term, rel_err

def evaluate_K_framework(
    ratios: Dict[str, float],
    K: int,
    terms: List[int],
    tolerance: float = 0.15,
) -> Dict:
    """
    For each ratio, find nearest K-nacci term and compute relative error.
    Count passes (rel_err <= tolerance).
    """
    per_ratio = {}
    passes = 0
    for label, r in ratios.items():
        term, rel_err = nearest_term(r, terms)
        passed = rel_err <= tolerance
        if passed:
            passes += 1
        per_ratio[label] = {
            "ratio_value": r,
            "nearest_term": term,
            "rel_err": rel_err,
            "passes": passed,
        }
    return {
        "K": K,
        "K_nacci_terms_used": terms,
        "tolerance": tolerance,
        "passes": passes,
        "total": len(ratios),
        "per_ratio": per_ratio,
    }

# -----------------------------------------------------------------------------
# Random-integer null baseline
# -----------------------------------------------------------------------------

def random_integer_null(
    ratios: Dict[str, float],
    n_trials: int = 10000,
    int_range: Tuple[int, int] = (2, 200),
    n_integers_per_trial: int = 10,
    tolerance: float = 0.15,
    seed: int = 42,
) -> Dict:
    """
    For each trial, draw n_integers_per_trial random integers in [int_range],
    then score the ratios against them with the same tolerance.
    Returns mean passes, std, P(>=3 passes).
    """
    rng = random.Random(seed)
    pass_counts: List[int] = []
    for _ in range(n_trials):
        ints = sorted({rng.randint(int_range[0], int_range[1]) for _ in range(n_integers_per_trial)})
        passes = 0
        for label, r in ratios.items():
            _, rel_err = nearest_term(r, ints)
            if rel_err <= tolerance:
                passes += 1
        pass_counts.append(passes)
    mean_passes = sum(pass_counts) / len(pass_counts)
    var = sum((p - mean_passes) ** 2 for p in pass_counts) / len(pass_counts)
    std_passes = math.sqrt(var)
    p_at_least_3 = sum(1 for p in pass_counts if p >= 3) / len(pass_counts)
    p_at_least_4 = sum(1 for p in pass_counts if p >= 4) / len(pass_counts)
    p_all_5      = sum(1 for p in pass_counts if p >= 5) / len(pass_counts)
    return {
        "n_trials": n_trials,
        "int_range": int_range,
        "n_integers_per_trial": n_integers_per_trial,
        "tolerance": tolerance,
        "mean_passes": mean_passes,
        "std_passes": std_passes,
        "P_at_least_3_passes": p_at_least_3,
        "P_at_least_4_passes": p_at_least_4,
        "P_all_5_passes":      p_all_5,
    }

# -----------------------------------------------------------------------------
# Locked-spec specific checks
# -----------------------------------------------------------------------------

def locked_spec_specific_checks(ratios: Dict[str, float]) -> Dict:
    """
    Locked sub-predictions from the planning doc:
      m_c / m_s -> T_5 = 13
      m_t / m_b -> T_7 = 44
    These are specific, not nearest-neighbor.
    """
    out = {}
    # K=3 Tribonacci canonical with seed (1,1,2):  T_0=1, T_1=1, T_2=2, T_3=4,
    # T_4=7, T_5=13, T_6=24, T_7=44, T_8=81, T_9=149.
    # Planning doc cites T_5 = 13 and T_7 = 44 explicitly.
    T = KNACCI_SEQS[3]  # [1,1,2,4,7,13,24,44,81,149,...]
    indexed_T = {i: t for i, t in enumerate(T)}
    out["tribonacci_indexed"] = indexed_T

    # m_c / m_s
    r_cs = ratios.get("c/s", None)
    if r_cs is not None:
        out["m_c_over_m_s"] = {
            "ratio_value": r_cs,
            "locked_target": "T_5 = 13",
            "T_5_value": indexed_T[5],
            "rel_err_vs_13": abs(r_cs - 13) / 13,
            "passes_15pct": abs(r_cs - 13) / 13 <= 0.15,
        }
    # m_t / m_b
    r_tb = ratios.get("t/b", None)
    if r_tb is not None:
        out["m_t_over_m_b"] = {
            "ratio_value": r_tb,
            "locked_target": "T_7 = 44",
            "T_7_value": indexed_T[7],
            "rel_err_vs_44": abs(r_tb - 44) / 44,
            "passes_15pct": abs(r_tb - 44) / 44 <= 0.15,
        }
    return out

# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------

def main():
    masses = PDG_2023_MASSES_MeV
    uncs   = PDG_2023_MASS_UNCERTAINTY_MeV

    # Compute 5 nearest-neighbor ratios
    ratios: Dict[str, float] = {}
    ratio_uncertainties: Dict[str, float] = {}
    for heavy, light in NEAREST_NEIGHBOR_PAIRS:
        r = masses[heavy] / masses[light]
        # Propagate uncertainty: sigma_r / r = sqrt((sig_h/h)^2 + (sig_l/l)^2)
        rel_unc = math.sqrt(
            (uncs[heavy] / masses[heavy]) ** 2 + (uncs[light] / masses[light]) ** 2
        )
        sigma_r = r * rel_unc
        label = f"{heavy}/{light}"
        ratios[label] = r
        ratio_uncertainties[label] = sigma_r

    # Evaluate all four K-frameworks
    framework_results: Dict[int, Dict] = {}
    for K, terms in KNACCI_TERMS.items():
        framework_results[K] = evaluate_K_framework(ratios, K, terms, tolerance=0.15)

    # Random-integer null
    rand_null = random_integer_null(ratios, n_trials=10000)

    # Locked-spec specific checks
    locked_specific = locked_spec_specific_checks(ratios)

    # Headline verdict
    K3_passes = framework_results[3]["passes"]
    verdict = "VALIDATED" if K3_passes >= 3 else (
        "INTERMEDIATE" if K3_passes == 2 else (
            "HONEST_NEG"
        )
    )

    # Cross-K winner
    winners = sorted(framework_results.items(), key=lambda kv: -kv[1]["passes"])
    winner_K = winners[0][0]
    winner_passes = winners[0][1]["passes"]

    output = {
        "test_id": "F-QUARK-MASS-RATIOS-K3",
        "date": "2026-05-21",
        "scale": "quark masses (PDG 2023 MSbar)",
        "framework": "Cycle 2 K=3 Tribonacci  PRIMARY; K=2/5/8 nulls",
        "tolerance": 0.15,
        "verdict_gate": ">= 3 of 5 nearest-neighbor ratios within +/-15% of nearest K=3 Tribonacci term",
        "data_source": "PDG 2023 Review of Particle Physics (MSbar quark masses)",
        "masses_MeV": masses,
        "mass_uncertainties_MeV": uncs,
        "nearest_neighbor_ratios": ratios,
        "ratio_uncertainties": ratio_uncertainties,
        "K_nacci_sequences": {str(K): KNACCI_SEQS[K] for K in KNACCI_SEQS},
        "framework_results": {str(K): framework_results[K] for K in framework_results},
        "random_integer_null": rand_null,
        "locked_specific_checks": locked_specific,
        "K3_passes": K3_passes,
        "verdict_K3": verdict,
        "best_framework_K": winner_K,
        "best_framework_passes": winner_passes,
    }

    out_path = Path(
        "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/"
        "analyses/f_quark_mass_ratios_k3_2026-05-21/results.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w") as f:
        json.dump(output, f, indent=2, default=str)

    # Pretty summary to stdout
    print("=" * 72)
    print("F-QUARK-MASS-RATIOS-K3 — Cipher v13 Quark Scale")
    print("=" * 72)
    print(f"\nPDG 2023 MSbar masses (MeV):")
    for q, m in masses.items():
        print(f"  m_{q} = {m:12.3f}")
    print(f"\nNearest-neighbor ratios:")
    for label, r in ratios.items():
        s = ratio_uncertainties[label]
        print(f"  m_{label[0]} / m_{label[2]} = {r:14.4f}  +/- {s:.4f}")
    print(f"\nK=3 Tribonacci sequence: {KNACCI_SEQS[3]}")
    print()
    for K in [2, 3, 5, 8]:
        fr = framework_results[K]
        print(f"K={K}-nacci ({['','','Fibonacci','Tribonacci','','Pentanacci','','','Octanacci'][K]}):")
        for label, info in fr["per_ratio"].items():
            mark = "PASS" if info["passes"] else "FAIL"
            print(f"  m_{label[0]}/m_{label[2]} = {info['ratio_value']:10.4f}  ~  {info['nearest_term']:6d}   "
                  f"rel_err={info['rel_err']:.3f}  [{mark}]")
        print(f"  -> {fr['passes']}/{fr['total']} passes at +/-{fr['tolerance']*100:.0f}%")
        print()
    print(f"Random-integer null (10000 trials, ints 2..200, 10 per trial):")
    print(f"  mean passes = {rand_null['mean_passes']:.3f}  +/- {rand_null['std_passes']:.3f}")
    print(f"  P(>=3 passes) = {rand_null['P_at_least_3_passes']:.4f}")
    print(f"  P(>=4 passes) = {rand_null['P_at_least_4_passes']:.4f}")
    print(f"  P(=5  passes) = {rand_null['P_all_5_passes']:.4f}")
    print()
    print(f"Locked specific checks:")
    if "m_c_over_m_s" in locked_specific:
        s = locked_specific["m_c_over_m_s"]
        mark = "PASS" if s["passes_15pct"] else "FAIL"
        print(f"  m_c/m_s = {s['ratio_value']:.4f}  vs T_5={s['T_5_value']}  "
              f"rel_err={s['rel_err_vs_13']:.3f}  [{mark}]")
    if "m_t_over_m_b" in locked_specific:
        s = locked_specific["m_t_over_m_b"]
        mark = "PASS" if s["passes_15pct"] else "FAIL"
        print(f"  m_t/m_b = {s['ratio_value']:.4f}  vs T_7={s['T_7_value']}  "
              f"rel_err={s['rel_err_vs_44']:.3f}  [{mark}]")
    print()
    print(f"Headline (K=3 Tribonacci, locked framework): {K3_passes}/5 passes  -> {verdict}")
    print(f"Best-fitting K across nulls: K={winner_K} with {winner_passes}/5 passes")
    print()
    print(f"Results saved: {out_path}")

if __name__ == "__main__":
    main()
