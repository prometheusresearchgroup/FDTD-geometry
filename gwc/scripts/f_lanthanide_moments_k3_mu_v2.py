#!/usr/bin/env python3
"""
F-LANTHANIDE-MOMENTS-K3-mu-V2
=============================
Phase-2 re-pass of the MU-AXIS ONLY of F-LANTHANIDE-MOMENTS-K3.

Compass-audit batch 4 (row 5) found the original mu-axis MISCONFIGURED at
catalog Part E: it read K-nacci static INDEX (T_K[round(2I)]) on nuclear
magnetic moments, an observable that FAILS the E.5 bounded-deformation
precondition (T_K[idx] grows exponentially; nuclear mu is bounded ~few mu_N).

Corrected config (LOCKED in test_f_lanthanide_moments_k3_mu_v2_description.md):
re-read mu under the BOUNDED K-nacci sub-position SUM reading (E.2 dynamical) —
the SAME E-rule that was CORRECTLY configured for the Q-axis.

  mu_pred_K(Z, sub) = mu_Schmidt(Z) x [ S_ref / S_K(sub) ]
  with S_ref = 3 (K=2 ground sum), S_K(sub) the K-nacci sub-position SUM.

Plus a second anchor-free bounded reading: per-pair |mu| RATIO vs K-nacci
sub-position-sum ratios (mirror-pair-ratio reading, E.5 operative-domain).

Predictions (LOCKED):
  P1-V2  bounded mu reading >= 50% within +/-25%, best-per-element sub-position
  P2-V2  K=3 beats K=2 by >= 20pp under the bounded SUM reading
  P3-V2  mirror-pair |mu| ratios match K=3 sub-position-sum ratios >= 3/5
  P4-V2  bound-check: cipher V2 reading-unit FINITE & near observable range;
         original INDEX reading FAILS the same check

Nulls (LOCKED): N1 bare Schmidt; N2 random sub-position; N3 alt-K; N4 random
bounded factor; N5 INDEX reproduction + bound-check fail.

NO RETROFITTING. Original locked INTERMEDIATE verdict unchanged.
Discipline: [[k-nacci-index-restricted-domain-2026-05-21]],
[[feedback_cipher_no_corrections]], [[reading-mode-domain-discipline]].
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[1]
ANALYSIS_DIR = REPO_ROOT / "analyses" / "f_lanthanide_moments_k3_mu_v2_2026-05-22"
ANALYSIS_DIR.mkdir(parents=True, exist_ok=True)

# =============================================================================
# 1. CORPUS — reused unchanged from f_lanthanide_moments_k3.py (Stone 2005/2014)
# =============================================================================

LANTHANIDE_NUCLEAR_MOMENTS = {
    57: {"name": "139La", "Z": 57, "A": 139, "I": 7.0/2.0, "mu": 2.7830455},
    58: {"name": "141Ce", "Z": 58, "A": 141, "I": 7.0/2.0, "mu": 0.96},
    59: {"name": "141Pr", "Z": 59, "A": 141, "I": 5.0/2.0, "mu": 4.2754},
    60: {"name": "143Nd", "Z": 60, "A": 143, "I": 7.0/2.0, "mu": -1.065},
    61: {"name": "147Pm", "Z": 61, "A": 147, "I": 7.0/2.0, "mu": 2.58},
    62: {"name": "147Sm", "Z": 62, "A": 147, "I": 7.0/2.0, "mu": -0.8148},
    63: {"name": "153Eu", "Z": 63, "A": 153, "I": 5.0/2.0, "mu": 1.5331},
    64: {"name": "157Gd", "Z": 64, "A": 157, "I": 3.0/2.0, "mu": -0.3398},
    65: {"name": "159Tb", "Z": 65, "A": 159, "I": 3.0/2.0, "mu": 2.014},
    66: {"name": "163Dy", "Z": 66, "A": 163, "I": 5.0/2.0, "mu": 0.6726},
    67: {"name": "165Ho", "Z": 67, "A": 165, "I": 7.0/2.0, "mu": 4.173},
    68: {"name": "167Er", "Z": 68, "A": 167, "I": 7.0/2.0, "mu": -0.5639},
    69: {"name": "169Tm", "Z": 69, "A": 169, "I": 1.0/2.0, "mu": -0.2310},
    70: {"name": "173Yb", "Z": 70, "A": 173, "I": 5.0/2.0, "mu": -0.6776},
    71: {"name": "175Lu", "Z": 71, "A": 175, "I": 7.0/2.0, "mu": 2.2323},
}

# Schmidt-line single-particle |mu| ANCHOR (standard nuclear shell model).
# Same orbital-assignment table as f_lanthanide_moments_k3.py N3 null.
# This is a PHYSICS anchor, NOT cipher.
SCHMIDT_J_ASSIGN = {  # A -> (j, nucleon-type)
    139: (7.0/2.0, 'p'),   # 139La proton g7/2
    141: (5.0/2.0, 'p'),   # 141Pr proton d5/2  (Pr is the Z=59 corpus entry at A=141)
    143: (7.0/2.0, 'n'),   # 143Nd neutron
    147: (7.0/2.0, 'p'),   # 147Pm proton (Z=61 odd)  [147Sm uses neutron branch below]
    153: (5.0/2.0, 'p'),   # 153Eu proton d5/2
    157: (3.0/2.0, 'n'),   # 157Gd neutron
    159: (3.0/2.0, 'p'),   # 159Tb proton d3/2
    163: (5.0/2.0, 'n'),   # 163Dy neutron
    165: (7.0/2.0, 'p'),   # 165Ho proton
    167: (7.0/2.0, 'n'),   # 167Er neutron
    169: (1.0/2.0, 'p'),   # 169Tm proton s1/2
    173: (5.0/2.0, 'n'),   # 173Yb neutron
    175: (7.0/2.0, 'p'),   # 175Lu proton g7/2
}
# 141Ce (Z=58) and 147Sm (Z=62) both share A with an odd-Z element; assign by
# nucleon type from element parity (Ce even-Z odd-N -> neutron; Sm even-Z odd-N).
SCHMIDT_BY_Z = {
    57: (7.0/2.0, 'p'), 58: (7.0/2.0, 'n'), 59: (5.0/2.0, 'p'),
    60: (7.0/2.0, 'n'), 61: (7.0/2.0, 'p'), 62: (7.0/2.0, 'n'),
    63: (5.0/2.0, 'p'), 64: (3.0/2.0, 'n'), 65: (3.0/2.0, 'p'),
    66: (5.0/2.0, 'n'), 67: (7.0/2.0, 'p'), 68: (7.0/2.0, 'n'),
    69: (1.0/2.0, 'p'), 70: (5.0/2.0, 'n'), 71: (7.0/2.0, 'p'),
}

G_L_P, G_S_P = 1.0, 5.586
G_L_N, G_S_N = 0.0, -3.826


def schmidt_mu(Z: int) -> float:
    """Schmidt-line single-particle |mu| (mu_N). j = l + 1/2 branch (standard
    for these lanthanide intruder orbitals). PHYSICS anchor, not cipher."""
    j, ptype = SCHMIDT_BY_Z[Z]
    g_l = G_L_P if ptype == 'p' else G_L_N
    g_s = G_S_P if ptype == 'p' else G_S_N
    # Schmidt+ (j = l + 1/2): mu = (j - 1/2) g_l + g_s/2
    mu = (j - 0.5) * g_l + 0.5 * g_s
    return abs(mu)


# =============================================================================
# 2. K-NACCI SUB-POSITION SUMS (bounded reading units)
# =============================================================================

def k_nacci_sub_position_sums(K: int) -> dict:
    """Per CYCLE_2_SUB_POSITION_DERIVATION. Sub-position SUMs are fixed small
    integers -> the reading unit 1/S is BOUNDED (E.5-clean)."""
    if K == 2:
        seq = [1, 1, 2, 3, 5, 8, 13, 21, 34]
    elif K == 3:
        seq = [1, 1, 2, 4, 7, 13, 24, 44, 81, 149]
    elif K == 5:
        seq = [1, 1, 1, 1, 2, 4, 8, 16, 31, 61]
    elif K == 8:
        seq = [1, 1, 1, 1, 1, 1, 1, 1, 2, 4, 8, 16]
    else:
        seq = [1] * K
        while len(seq) < 12:
            seq.append(sum(seq[-K:]))
    return {
        "substrate": sum(seq[0:K]),
        "ground": sum(seq[1:K+1]),
        "peak": sum(seq[2:K+2]),
    }


S_REF = 3  # LOCKED pre-data: cycle-1 K=2 GROUND sum, the fixed normalization.

K_LIST = [2, 3, 5, 8]
SUBS = ["substrate", "ground", "peak"]


# =============================================================================
# 3. CIPHER BOUNDED-SUM mu READING
# =============================================================================

def cipher_mu_bounded(Z: int, K: int) -> dict:
    """Bounded mu reading: mu_pred = mu_Schmidt x (S_ref / S_K(sub)).
    Reading unit S_ref/S_K(sub) is in [3/13, 3/2] = [0.23, 1.5] -- BOUNDED."""
    mu_anchor = schmidt_mu(Z)
    sums = k_nacci_sub_position_sums(K)
    preds = {}
    for sub in SUBS:
        factor = S_REF / sums[sub]
        preds[sub] = {"factor": factor, "mu_pred": mu_anchor * factor}
    return {"Z": Z, "K": K, "mu_anchor": mu_anchor, "sums": sums, "preds": preds}


def evaluate_bounded_mu(K: int, gate: float = 0.25) -> dict:
    """Match rate of the bounded SUM reading, best-per-element sub-position."""
    per_element = []
    matches_best = 0
    for Z in sorted(LANTHANIDE_NUCLEAR_MOMENTS):
        mu_meas = abs(LANTHANIDE_NUCLEAR_MOMENTS[Z]["mu"])
        c = cipher_mu_bounded(Z, K)
        best_err = float("inf")
        best_sub = None
        sub_errs = {}
        for sub in SUBS:
            mu_p = c["preds"][sub]["mu_pred"]
            err = abs(mu_p - mu_meas) / mu_meas if mu_meas else float("inf")
            sub_errs[sub] = err
            if err < best_err:
                best_err = err
                best_sub = sub
        if best_err <= gate:
            matches_best += 1
        per_element.append({
            "Z": Z, "name": LANTHANIDE_NUCLEAR_MOMENTS[Z]["name"],
            "mu_measured_abs": mu_meas, "mu_anchor_schmidt": c["mu_anchor"],
            "sub_errs": sub_errs, "best_sub": best_sub, "best_rel_err": best_err,
            "best_mu_pred": c["preds"][best_sub]["mu_pred"],
            "within_gate": best_err <= gate,
        })
    n = len(per_element)
    return {"K": K, "gate": gate, "n": n, "matches_best": matches_best,
            "match_rate": matches_best / n, "per_element": per_element}


# =============================================================================
# 4. MIRROR-PAIR |mu| RATIO READING (anchor-free bounded reading)
# =============================================================================

# Isoclinic mirror pairs (4f^n <-> 4f^(14-n)), same as parent dual-placement test.
MIRROR_PAIRS = [
    ("Ce-Yb", 58, 70), ("Pr-Tm", 59, 69), ("Nd-Er", 60, 68),
    ("Pm-Ho", 61, 67), ("Sm-Dy", 62, 66),
]


def k_nacci_ratio_set(K: int) -> dict:
    """Pairwise ratios of the three sub-position SUMs -- bounded ratio vocab."""
    s = k_nacci_sub_position_sums(K)
    vals = {"substrate": s["substrate"], "ground": s["ground"], "peak": s["peak"]}
    ratios = {}
    for a in SUBS:
        for b in SUBS:
            ratios[f"{a}/{b}"] = vals[a] / vals[b]
    return ratios


def evaluate_mirror_pair_ratio(K: int, gate: float = 0.25) -> dict:
    """Measured |mu_1|/|mu_2| vs K-nacci sub-position-sum ratio set."""
    rset = k_nacci_ratio_set(K)
    per_pair = []
    matches = 0
    for label, Za, Zb in MIRROR_PAIRS:
        mu_a = abs(LANTHANIDE_NUCLEAR_MOMENTS[Za]["mu"])
        mu_b = abs(LANTHANIDE_NUCLEAR_MOMENTS[Zb]["mu"])
        obs_ratio = max(mu_a, mu_b) / min(mu_a, mu_b)  # >= 1 canonical orientation
        best_err = float("inf")
        best_key = None
        for key, rv in rset.items():
            rv_c = rv if rv >= 1.0 else 1.0 / rv  # canonical >=1
            err = abs(rv_c - obs_ratio) / obs_ratio
            if err < best_err:
                best_err = err
                best_key = key
        if best_err <= gate:
            matches += 1
        per_pair.append({"pair": label, "obs_ratio": obs_ratio,
                         "best_ratio_key": best_key, "best_rel_err": best_err,
                         "within_gate": best_err <= gate})
    return {"K": K, "gate": gate, "n": len(MIRROR_PAIRS), "matches": matches,
            "match_rate": matches / len(MIRROR_PAIRS), "per_pair": per_pair}


# =============================================================================
# 5. NULLS
# =============================================================================

def null_bare_schmidt(gate: float = 0.25) -> dict:
    """N1: bare Schmidt (cipher correction factor = 1)."""
    matches = 0
    per = []
    for Z in sorted(LANTHANIDE_NUCLEAR_MOMENTS):
        mu_meas = abs(LANTHANIDE_NUCLEAR_MOMENTS[Z]["mu"])
        mu_s = schmidt_mu(Z)
        err = abs(mu_s - mu_meas) / mu_meas if mu_meas else float("inf")
        if err <= gate:
            matches += 1
        per.append({"Z": Z, "mu_schmidt": mu_s, "mu_meas": mu_meas, "rel_err": err})
    n = len(per)
    return {"n": n, "matches": matches, "match_rate": matches / n, "per_element": per}


def null_random_subposition(K: int, gate: float = 0.25,
                            n_trials: int = 10000, seed: int = 42) -> dict:
    """N2: random per-element sub-position assignment."""
    rng = random.Random(seed)
    rates = []
    for _ in range(n_trials):
        m = 0
        for Z in sorted(LANTHANIDE_NUCLEAR_MOMENTS):
            mu_meas = abs(LANTHANIDE_NUCLEAR_MOMENTS[Z]["mu"])
            c = cipher_mu_bounded(Z, K)
            sub = rng.choice(SUBS)
            mu_p = c["preds"][sub]["mu_pred"]
            if abs(mu_p - mu_meas) / mu_meas <= gate:
                m += 1
        rates.append(m / len(LANTHANIDE_NUCLEAR_MOMENTS))
    return {"K": K, "n_trials": n_trials, "mean": float(np.mean(rates)),
            "std": float(np.std(rates)), "p95": float(np.percentile(rates, 95))}


def null_random_factor(gate: float = 0.25, n_trials: int = 10000,
                       seed: int = 7) -> dict:
    """N4: random bounded correction factor log-uniform in [0.23, 1.5]
    (the cipher reading-unit range). The bounded-observable analog of the
    AM-GM trivial baseline -- does a bounded RANDOM multiplier do as well?"""
    rng = random.Random(seed)
    lo, hi = math.log(0.23), math.log(1.5)
    rates = []
    for _ in range(n_trials):
        m = 0
        for Z in sorted(LANTHANIDE_NUCLEAR_MOMENTS):
            mu_meas = abs(LANTHANIDE_NUCLEAR_MOMENTS[Z]["mu"])
            mu_s = schmidt_mu(Z)
            # best of 3 random factors (mirrors best-of-3-subposition selection)
            best_err = min(
                abs(mu_s * math.exp(rng.uniform(lo, hi)) - mu_meas) / mu_meas
                for _ in range(3))
            if best_err <= gate:
                m += 1
        rates.append(m / len(LANTHANIDE_NUCLEAR_MOMENTS))
    return {"n_trials": n_trials, "mean": float(np.mean(rates)),
            "std": float(np.std(rates)), "p95": float(np.percentile(rates, 95))}


def null_index_reproduction(gate: float = 0.15) -> dict:
    """N5: reproduce the original E.1 INDEX reading + run the E.5 bound-check.

    Original reading: mu_pred = T_K[round(2I)] / sub_sum (substrate or peak).
    """
    def k_seq(K, length=30):
        seed = {2: [1, 1], 3: [1, 1, 2], 5: [1, 1, 1, 1, 2],
                8: [1]*8}.get(K, [1]*K)
        s = list(seed)
        while len(s) < length:
            s.append(sum(s[-K:]))
        return s

    out = {}
    bound_check = {}
    for K in [2, 3]:
        seq = k_seq(K)
        sums = k_nacci_sub_position_sums(K)
        matches = 0
        idx_max = 0
        for Z in sorted(LANTHANIDE_NUCLEAR_MOMENTS):
            d = LANTHANIDE_NUCLEAR_MOMENTS[Z]
            mu_meas = abs(d["mu"])
            idx = int(round(2 * d["I"]))
            idx_max = max(idx_max, idx)
            T = seq[idx] if idx < len(seq) else seq[-1]
            best_err = min(
                abs(T / sums["substrate"] - mu_meas) / mu_meas,
                abs(T / sums["peak"] - mu_meas) / mu_meas)
            if best_err <= gate:
                matches += 1
        n = len(LANTHANIDE_NUCLEAR_MOMENTS)
        out[K] = {"matches": matches, "n": n, "match_rate": matches / n}
        # E.5 bound-check: T_K[idx_max] vs observable range
        T_idx_max = seq[idx_max] if idx_max < len(seq) else seq[-1]
        bound_check[K] = {
            "idx_max": idx_max, "T_K_idx_max": T_idx_max,
            "observable_range_max": max(abs(d["mu"]) for d in
                                        LANTHANIDE_NUCLEAR_MOMENTS.values()),
            "ratio_reading_to_observable": T_idx_max /
                max(abs(d["mu"]) for d in LANTHANIDE_NUCLEAR_MOMENTS.values()),
        }
    return {"index_match": out, "bound_check": bound_check}


# =============================================================================
# 6. MAIN
# =============================================================================

def main():
    print("=" * 72)
    print("F-LANTHANIDE-MOMENTS-K3-mu-V2 -- bounded SUM re-pass of the mu-axis")
    print("=" * 72)
    print()

    results = {"test_id": "F-LANTHANIDE-MOMENTS-K3-mu-V2", "date": "2026-05-22",
               "parent": "F-LANTHANIDE-MOMENTS-K3", "re_pass": "mu-axis only",
               "S_ref": S_REF}

    # Reading-unit bound table
    print("Bounded reading units S_ref/S_K(sub) (E.5 bound-check):")
    ru = {}
    for K in K_LIST:
        s = k_nacci_sub_position_sums(K)
        ru[K] = {sub: S_REF / s[sub] for sub in SUBS}
        print(f"  K={K}: " + ", ".join(f"{sub}={ru[K][sub]:.3f}" for sub in SUBS))
    all_units = [v for d in ru.values() for v in d.values()]
    print(f"  -> reading-unit range [{min(all_units):.3f}, {max(all_units):.3f}] "
          f"-- FINITE & BOUNDED")
    results["reading_units"] = ru
    results["reading_unit_range"] = [min(all_units), max(all_units)]
    print()

    # P1-V2 bounded mu match rate
    print("P1-V2 -- bounded mu reading (gate +/-25%, target >=50%):")
    p1 = {}
    for K in K_LIST:
        e = evaluate_bounded_mu(K, gate=0.25)
        p1[K] = e
        print(f"  K={K}: {e['matches_best']}/{e['n']} = {100*e['match_rate']:.1f}%")
    results["P1_bounded_mu"] = p1
    print()

    # P2-V2 K-discrimination
    k3_rate = p1[3]["match_rate"]
    k2_rate = p1[2]["match_rate"]
    delta = k3_rate - k2_rate
    p2_pass = delta >= 0.20
    print(f"P2-V2 -- K-discrimination: K=3 {100*k3_rate:.1f}% vs K=2 "
          f"{100*k2_rate:.1f}% -> delta {100*delta:+.1f}pp "
          f"{'PASS' if p2_pass else 'FAIL'} (>=20pp)")
    results["P2_discrimination"] = {"K3_rate": k3_rate, "K2_rate": k2_rate,
                                    "delta": delta, "pass": p2_pass}
    print()

    # P3-V2 mirror-pair ratio
    print("P3-V2 -- mirror-pair |mu| ratio reading (gate +/-25%, target >=3/5):")
    p3 = {}
    for K in [2, 3]:
        e = evaluate_mirror_pair_ratio(K, gate=0.25)
        p3[K] = e
        print(f"  K={K}: {e['matches']}/{e['n']} pairs")
        for pp in e["per_pair"]:
            print(f"     {pp['pair']:8s} obs_ratio={pp['obs_ratio']:.3f}  "
                  f"best={pp['best_ratio_key']:20s} err={100*pp['best_rel_err']:.1f}%"
                  f" {'OK' if pp['within_gate'] else ''}")
    p3_pass = (p3[3]["matches"] >= 3 and p3[3]["matches"] >= p3[2]["matches"])
    results["P3_mirror_pair_ratio"] = p3
    results["P3_pass"] = p3_pass
    print(f"  P3-V2: K=3 {p3[3]['matches']}/5, K=2 {p3[2]['matches']}/5 "
          f"-> {'PASS' if p3_pass else 'FAIL'}")
    print()

    # P4-V2 bound-check
    print("P4-V2 -- bound-check verification:")
    n5 = null_index_reproduction(gate=0.15)
    results["N5_index_reproduction"] = n5
    print(f"  V2 bounded reading-unit range: [{min(all_units):.3f}, "
          f"{max(all_units):.3f}] -- within ~1 order of |mu| range -> BOUNDED OK")
    for K in [2, 3]:
        bc = n5["bound_check"][K]
        print(f"  ORIGINAL INDEX K={K}: T_K[idx_max={bc['idx_max']}]="
              f"{bc['T_K_idx_max']}  vs |mu|_max={bc['observable_range_max']:.2f}"
              f"  -> reading/observable ratio {bc['ratio_reading_to_observable']:.1f}x"
              f" -- {'UNBOUNDED (E.5 FAIL)' if bc['ratio_reading_to_observable'] > 3 else 'ok'}")
    p4_pass = (max(all_units) < 10 and
               all(n5["bound_check"][K]["ratio_reading_to_observable"] > 3
                   for K in [2, 3]))
    results["P4_bound_check_pass"] = p4_pass
    print(f"  P4-V2: V2 reading bounded AND original INDEX fails bound-check "
          f"-> {'PASS' if p4_pass else 'FAIL'}")
    print()

    # Nulls
    print("Construction-equality nulls:")
    n1 = null_bare_schmidt(gate=0.25)
    print(f"  N1 bare Schmidt: {n1['matches']}/{n1['n']} = "
          f"{100*n1['match_rate']:.1f}%")
    n2 = {K: null_random_subposition(K, gate=0.25) for K in [2, 3]}
    for K in [2, 3]:
        print(f"  N2 random sub-position K={K}: mean {100*n2[K]['mean']:.1f}% "
              f"p95 {100*n2[K]['p95']:.1f}%")
    n4 = null_random_factor(gate=0.25)
    print(f"  N4 random bounded factor: mean {100*n4['mean']:.1f}% "
          f"p95 {100*n4['p95']:.1f}%")
    n3 = {K: evaluate_bounded_mu(K, gate=0.25)["match_rate"] for K in [5, 8]}
    print(f"  N3 alt-K bounded SUM: K=5 {100*n3[5]:.1f}%  K=8 {100*n3[8]:.1f}%")
    print(f"  N5 INDEX reproduction: K=2 {100*n5['index_match'][2]['match_rate']:.1f}%"
          f"  K=3 {100*n5['index_match'][3]['match_rate']:.1f}%"
          f"  (parent reported ~26.7% / ~13.3%)")
    results["nulls"] = {"N1_bare_schmidt": n1, "N2_random_subposition": n2,
                        "N3_alt_K": n3, "N4_random_factor": n4}
    print()

    # P1-V2 verdict
    p1_pass = p1[3]["match_rate"] >= 0.50
    beats_schmidt = p1[3]["match_rate"] > n1["match_rate"]
    beats_random_factor = p1[3]["match_rate"] > n4["p95"]
    print(f"  P1-V2 (K=3 >=50%): {'PASS' if p1_pass else 'FAIL'} "
          f"({100*p1[3]['match_rate']:.1f}%)")
    print(f"  N1 clearance (K=3 beats bare Schmidt): {beats_schmidt} "
          f"({100*p1[3]['match_rate']:.1f}% vs {100*n1['match_rate']:.1f}%)")
    print(f"  N4 clearance (K=3 beats random bounded factor p95): "
          f"{beats_random_factor} ({100*p1[3]['match_rate']:.1f}% vs "
          f"{100*n4['p95']:.1f}%)")
    print()

    # Verdict
    if (p1_pass and p2_pass and p3_pass and beats_schmidt and beats_random_factor):
        verdict = "VALIDATED"
    elif not beats_schmidt:
        verdict = "HONEST_NEG"
    elif delta <= -0.20:
        verdict = "ANTI_DIRECTION"
    elif p1_pass or p3_pass:
        verdict = "INTERMEDIATE"
    else:
        verdict = "HONEST_NEG"

    print("=" * 72)
    print(f"VERDICT (per LOCKED gates): {verdict}")
    print("=" * 72)
    results["verdict"] = verdict
    results["P1_pass"] = p1_pass
    results["beats_bare_schmidt"] = beats_schmidt
    results["beats_random_factor"] = beats_random_factor

    out = ANALYSIS_DIR / "results.json"
    with open(out, "w") as f:
        json.dump(results, f, indent=2, default=str)
    print(f"\nFull results: {out}")
    return results


if __name__ == "__main__":
    main()
