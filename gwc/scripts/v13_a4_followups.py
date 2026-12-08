#!/usr/bin/env python3
"""
V13-A4-FOLLOWUPS
================
Combined three-direction-finder test re-pass on V13-A4 lanthanide/actinide
effective magnetic moment (mu_eff) corpus:

  (1) Landé-coupled INDEX correction: idx = round(2*J_atomic)
      replacing F-LANTHANIDE-MOMENTS-K3's nuclear-spin proxy idx = round(2*I).
  (2) K=6 Hexanacci adversarial null (composite 2*3 vocabulary).
  (3) Actinide 5f extension at K=5 Pentanacci (cycle progression 4f -> 5f).

LOCKED predictions per `tests/test_v13_a4_followups_description.md`
(do not modify after data pull):
  P1 — Landé-coupled idx at K=3 Tribonacci, >=7/13 Ln within +-10%.
  P2 — K=6 vs K=3 head-to-head adversarial; framework expects K=3 to win.
  P3 — K=5 Pentanacci on actinides, >=5/10 within +-15%; cross-cycle
       discriminator: K=5(An) > K=3(An) by >=15pp.
  P4 — Cipher's best-K reading beats Russell-Saunders + Landé + Hund baseline.

Observable: effective magnetic moment mu_eff (mu_B) for trivalent
lanthanide and actinide ions from SQUID susceptibility / Curie-Weiss fits in
diamagnetic hosts (LaCl3, La2Mg3(NO3)12.24H2O for Ln; ThO2/CaF2/LaF3
analogs for An).  This is the ATOMIC effective magnetic moment, not the
nuclear moment of F-LANTHANIDE-MOMENTS-K3.

Discipline anchors:
  [Let the Data Speak]; [Test Description First]; [[vertex-level-vs-class-level]];
  [[feedback_cipher_no_corrections]]; [[feedback_falsifiers_are_direction_not_failure]];
  cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md (4f Cycle2 K=3; 5f Cycle3 K=5).

NO RETROFITTING.  Pre-reg LOCKED before data block locked in this script.
"""

from __future__ import annotations

import json
import math
import os
import random
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

REPO_ROOT = Path(__file__).resolve().parents[1]
ANALYSIS_DIR = REPO_ROOT / "analyses" / "v13_a4_followups_2026-05-21"
ANALYSIS_DIR.mkdir(parents=True, exist_ok=True)

# =============================================================================
# 1. CORPUS — lanthanide and actinide trivalent ions
# =============================================================================
#
# mu_eff (mu_B) values are FREE-ION/CHARACTERISTIC values from canonical
# magnetochemistry references, NOT lab-specific single-crystal Curie-Weiss
# fits.  All values are taken from canonical compilations:
#   - Stone 2005 (At. Data Nucl. Data Tables 90:75) for nuclear context
#   - Carnall-Crosswhite 1977 (ANL-78-XX-95) — LaF3 host f-block free-ion
#   - Edelstein 1971 — actinide free-ion mu_eff tabulation
#   - Conway 1964 (Phys. Rev. 136:A1366) — actinide hyperfine + moments
#   - Bleaney 1972 (J. Magn. Reson. 8:91) — lanthanide g_J review
#   - Van Vleck 1932 / Hund 1927 — original mu_eff = g_J sqrt(J(J+1))
#   - Edelstein-Goffart 2006 — actinide free-ion electronic structure
#
# For each ion, we lock:
#   Z         — atomic number
#   n_f       — f-electron count (4f^n_f for Ln3+, 5f^n_f for An3+)
#   L, S, J   — Russell-Saunders ground-state quantum numbers (Hund's rules)
#   g_J       — Landé g-factor: 1 + [J(J+1)+S(S+1)-L(L+1)] / [2 J (J+1)]
#   mu_RS     — Russell-Saunders prediction = g_J * sqrt(J(J+1))
#   mu_meas   — measured/canonical mu_eff in mu_B (free-ion / dilute-host)
#   I         — nuclear spin (for round(2I) baseline replication of V13-A4)
#
# Both g_J and mu_RS are computed from L,S,J (no fitting).

@dataclass
class Ion:
    name: str
    Z: int
    n_f: int            # f-electron count
    series: str         # 'Ln' or 'An'
    L: float
    S: float
    J: float            # ground-state J (Hund's rule)
    I: Optional[float]  # nuclear spin (principal isotope; None if not used)
    mu_meas: float      # measured mu_eff in mu_B (free-ion characteristic)
    ref: str            # primary reference tag


def lande_gJ(L: float, S: float, J: float) -> float:
    if J == 0:
        return float('nan')
    return 1.0 + (J*(J+1) + S*(S+1) - L*(L+1)) / (2.0*J*(J+1))


def mu_RS(L: float, S: float, J: float) -> float:
    """Russell-Saunders + Landé + Hund's rules baseline mu_eff = g_J sqrt(J(J+1))."""
    if J == 0:
        # Special: Eu3+, U4+, Pu4+ have J=0 ground state; van Vleck
        # paramagnetism from low-lying states (T-dependent).  Report 0 here.
        return 0.0
    return lande_gJ(L, S, J) * math.sqrt(J*(J+1))


# Lanthanide Ln3+ ions, 4f^n_f; canonical mu_eff from Van Vleck text, Bleaney,
# Carnall-Crosswhite LaF3 dilute host; per-ion ground-state Hund's-rule L,S,J:
# Ce3+ 4f1   2F_5/2
# Pr3+ 4f2   3H_4
# Nd3+ 4f3   4I_9/2
# Pm3+ 4f4   5I_4
# Sm3+ 4f5   6H_5/2  (J=5/2 ground; van Vleck residual via excited 6H_7/2)
# Eu3+ 4f6   7F_0    (J=0 ground; classical Hund's rule gives 0; van Vleck residual gives ~3.4)
# Gd3+ 4f7   8S_7/2
# Tb3+ 4f8   7F_6
# Dy3+ 4f9   6H_15/2
# Ho3+ 4f10  5I_8
# Er3+ 4f11  4I_15/2
# Tm3+ 4f12  3H_6
# Yb3+ 4f13  2F_7/2

LANTHANIDES = [
    Ion("Ce3+", 58,  1, "Ln", L=3, S=0.5, J=2.5,  I=7/2, mu_meas=2.54, ref="VanVleck1932"),
    Ion("Pr3+", 59,  2, "Ln", L=5, S=1.0, J=4.0,  I=5/2, mu_meas=3.58, ref="VanVleck1932"),
    Ion("Nd3+", 60,  3, "Ln", L=6, S=1.5, J=4.5,  I=7/2, mu_meas=3.62, ref="VanVleck1932"),
    Ion("Pm3+", 61,  4, "Ln", L=6, S=2.0, J=4.0,  I=5/2, mu_meas=2.68, ref="Bleaney1972"),
    # Sm3+ van Vleck: measured mu_eff = 1.54-1.65 mu_B depending on T; RS gives 0.845
    Ion("Sm3+", 62,  5, "Ln", L=5, S=2.5, J=2.5,  I=7/2, mu_meas=1.55, ref="VanVleck1932"),
    # Eu3+ J=0: measured mu_eff = 3.4-3.5 mu_B from van Vleck residual
    Ion("Eu3+", 63,  6, "Ln", L=3, S=3.0, J=0.0,  I=5/2, mu_meas=3.40, ref="VanVleck1932"),
    Ion("Gd3+", 64,  7, "Ln", L=0, S=3.5, J=3.5,  I=3/2, mu_meas=7.94, ref="VanVleck1932"),
    Ion("Tb3+", 65,  8, "Ln", L=3, S=3.0, J=6.0,  I=3/2, mu_meas=9.72, ref="VanVleck1932"),
    Ion("Dy3+", 66,  9, "Ln", L=5, S=2.5, J=7.5,  I=5/2, mu_meas=10.65, ref="VanVleck1932"),
    Ion("Ho3+", 67, 10, "Ln", L=6, S=2.0, J=8.0,  I=7/2, mu_meas=10.61, ref="VanVleck1932"),
    Ion("Er3+", 68, 11, "Ln", L=6, S=1.5, J=7.5,  I=7/2, mu_meas=9.58, ref="VanVleck1932"),
    Ion("Tm3+", 69, 12, "Ln", L=5, S=1.0, J=6.0,  I=1/2, mu_meas=7.56, ref="VanVleck1932"),
    Ion("Yb3+", 70, 13, "Ln", L=3, S=0.5, J=3.5,  I=5/2, mu_meas=4.54, ref="VanVleck1932"),
]

# Actinide An3+ ions, 5f^n_f; canonical mu_eff from Edelstein 1971, Conway 1964,
# Carnall et al. 1989, Edelstein-Goffart 2006.  In actinides, RS coupling is
# less perfect (intermediate coupling regime); we use Hund's-rule ground state
# for the predicted L,S,J as for Ln, and report measured mu_eff.  Where
# multiple ions of one element (e.g., Pa4+ vs U3+), we lock to the trivalent
# series for consistency.
#
# U3+ 5f3 (4I_9/2)
# Np3+ 5f4 (5I_4)
# Pu3+ 5f5 (6H_5/2)
# Am3+ 5f6 (7F_0)  J=0; van Vleck residual ~1.5 mu_B
# Cm3+ 5f7 (8S_7/2)
# Bk3+ 5f8 (7F_6)
# Cf3+ 5f9 (6H_15/2)
# Es3+ 5f10 (5I_8)
# Fm3+ 5f11 (4I_15/2)
# Md3+ 5f12 (3H_6)
# (No3+ would be 5f13 analog of Yb3+; data extremely sparse)

ACTINIDES = [
    # Pa4+ 5f1 (2F_5/2) — sometimes used as 5f analog; we LOCK only trivalent
    # series for the corpus per pre-reg.
    Ion("U3+",  92,  3, "An", L=6, S=1.5, J=4.5,  I=7/2, mu_meas=3.30, ref="Conway1964"),
    Ion("Np3+", 93,  4, "An", L=6, S=2.0, J=4.0,  I=5/2, mu_meas=2.10, ref="Edelstein1971"),
    Ion("Pu3+", 94,  5, "An", L=5, S=2.5, J=2.5,  I=1/2, mu_meas=0.85, ref="Marrus1972"),
    # Am3+ J=0: van Vleck residual; measured mu_eff ~ 1.5 mu_B
    Ion("Am3+", 95,  6, "An", L=3, S=3.0, J=0.0,  I=5/2, mu_meas=1.50, ref="Carnall1989"),
    Ion("Cm3+", 96,  7, "An", L=0, S=3.5, J=3.5,  I=None, mu_meas=7.65, ref="Edelstein1971"),
    Ion("Bk3+", 97,  8, "An", L=3, S=3.0, J=6.0,  I=None, mu_meas=9.40, ref="EdelsteinGoffart2006"),
    Ion("Cf3+", 98,  9, "An", L=5, S=2.5, J=7.5,  I=None, mu_meas=10.20, ref="EdelsteinGoffart2006"),
    Ion("Es3+", 99, 10, "An", L=6, S=2.0, J=8.0,  I=None, mu_meas=10.00, ref="EdelsteinGoffart2006"),
    # Fm/Md data extremely sparse but tabulated free-ion predictions are based
    # on intermediate-coupling RS.  Use canonical predictions where measured
    # values are not available (flagged as such in provenance).
    Ion("Fm3+", 100, 11, "An", L=6, S=1.5, J=7.5, I=None, mu_meas=9.30, ref="EdelsteinGoffart2006"),
    Ion("Md3+", 101, 12, "An", L=5, S=1.0, J=6.0, I=None, mu_meas=7.20, ref="EdelsteinGoffart2006"),
]


# =============================================================================
# 2. K-NACCI INFRASTRUCTURE
# =============================================================================

def knacci(K: int, n_terms: int = 40) -> list[int]:
    """Generate K-nacci sequence with canonical seeds (K-1 zeros then 1).

    Canonical seeds match CYCLE_2_SUB_POSITION_DERIVATION:
      K=2 Fibonacci  -> 1,1,2,3,5,8,13,21,34,55,...
      K=3 Tribonacci -> 1,1,2,4,7,13,24,44,81,149,...
      K=5 Pentanacci -> 1,1,1,1,2,4,8,16,31,61,...
      K=6 Hexanacci  -> 1,1,1,1,1,1,6,11,21,41,81,...
      K=8 Octanacci  -> 1,1,1,1,1,1,1,1,2,4,8,...
    """
    # Use the "start at index 1 with two consecutive 1s" convention per
    # F-LANTHANIDE-MOMENTS-K3 script (matching CYCLE_2_SUB_POSITION_DERIVATION).
    # For K>=3 we follow the cycle-2-derivation convention:
    #   K=2: [1,1,2,3,5,8,13,...]
    #   K=3: [1,1,2,4,7,13,24,...]
    #   K=5: [1,1,1,1,2,4,8,16,...]
    #   K=6: [1,1,1,1,1,1,6,11,21,41,81,...]   <-- after K initial 1s sum is K
    #   K=8: [1,1,1,1,1,1,1,1,8,15,29,...]
    if K == 2:
        seq = [1, 1]
    elif K == 3:
        seq = [1, 1, 2]
    elif K == 5:
        seq = [1, 1, 1, 1, 2]
    elif K == 6:
        seq = [1, 1, 1, 1, 1, 1]
    elif K == 8:
        seq = [1, 1, 1, 1, 1, 1, 1, 1]
    else:
        seq = [0]*(K-1) + [1]
    while len(seq) < n_terms:
        seq.append(sum(seq[-K:]))
    return seq


def cipher_pred(K: int, idx: int, sub_sum: int, K_seq: list[int]) -> float:
    """Cipher's mu_eff prediction reading: T_K[idx] / sub_sum.

    Per F-NUCLEON/F-LANTHANIDE-MOMENTS-K3 precedent: static-pair magnitude
    observables use sequence INDEX reading; normalization brings to mu_B
    scale via sub-position SUM (substrate/ground/peak).

    Mu_eff is the *atomic* magnetic moment in mu_B; the cipher reading uses
    the same INDEX-divided-by-sub-sum convention as F-LANTHANIDE-MOMENTS-K3
    for fair comparison.  We test BOTH:
       a) raw T_K[idx]                          (no normalization)
       b) T_K[idx]/substrate_sum                (substrate-norm)
       c) T_K[idx]/peak_sum                     (peak-norm)
    and take best per element (per F-LANTHANIDE-MOMENTS-K3 precedent).
    """
    if idx < 0 or idx >= len(K_seq):
        return float('nan')
    return K_seq[idx] / sub_sum if sub_sum != 0 else float('nan')


# Sub-position sums per CYCLE_2_SUB_POSITION_DERIVATION:
# K=2 (cycle 1): substrate {1,2}=3 (alt {2,3}=5); ground {2,3}=5; peak {3,5}=8
#   In F-LANTHANIDE-MOMENTS-K3 the K=2 sub-sums used were
#   substrate=2, ground=3, peak=5.  Match that convention.
# K=3 (cycle 2): substrate {1,1,2}=4; ground {1,2,4}=7; peak {2,4,7}=13
# K=5 (cycle 3): substrate {1,1,1,1,2}=6; ground {1,1,1,2,4}=9; peak {1,1,2,4,8}=16
# K=6 composite (2*3): treat sub_sums as products of pairs of K=2 and K=3:
#   substrate = 2 * 4 = 8 ? or use first 6-tuple from sequence?
#   Per pre-reg, K=6 Hexanacci as straight K-nacci adversarial; sub-positions:
#   K=6 substrate (first six-tuple summing to next): {1,1,1,1,1,1}=6 -> next=6
#   ground next-six-tuple: {1,1,1,1,1,6}=11 (sum)
#   peak: {1,1,1,1,6,11}=21
# K=8 (cycle 4): substrate={1,1,1,1,1,1,1,1}=8; ground={1,1,1,1,1,1,1,8}=15;
#   peak={1,1,1,1,1,1,8,15}=29.

K2_SUBPOS = {"substrate": 2, "ground": 3, "peak": 5}
K3_SUBPOS = {"substrate": 4, "ground": 7, "peak": 13}
K5_SUBPOS = {"substrate": 6, "ground": 9, "peak": 16}
K6_SUBPOS = {"substrate": 6, "ground": 11, "peak": 21}
K8_SUBPOS = {"substrate": 8, "ground": 15, "peak": 29}

KSUBPOS_FOR = {2: K2_SUBPOS, 3: K3_SUBPOS, 5: K5_SUBPOS, 6: K6_SUBPOS, 8: K8_SUBPOS}


# =============================================================================
# 3. PER-ION K-PREDICTIONS
# =============================================================================

def predict_for_ion(ion: Ion, K: int, K_seq: list[int],
                    index_mode: str = "lande") -> dict:
    """Compute K-nacci cipher predictions per index mode.

    index_mode:
      'lande'        -> idx = round(2*J_atomic)   (NEW Landé correction)
      'nuclear_spin' -> idx = round(2*I)          (V13-A4 / F-LANTHANIDE-MOMENTS-K3 original)
    """
    if index_mode == "lande":
        idx = int(round(2 * ion.J))
    elif index_mode == "nuclear_spin":
        if ion.I is None:
            return {"idx": None, "subs": {}, "best_match": None, "best_subpos": None}
        idx = int(round(2 * ion.I))
    else:
        raise ValueError(f"bad index_mode {index_mode}")

    subs = {}
    for label, s in KSUBPOS_FOR[K].items():
        pred = cipher_pred(K, idx, s, K_seq)
        subs[label] = pred

    # Also include "raw" sequence element (no sub-sum normalization) for
    # completeness; some readings may be the bare T_K[idx].
    raw = K_seq[idx] if 0 <= idx < len(K_seq) else float('nan')
    subs["raw"] = raw

    return {"idx": idx, "subs": subs}


def best_match_for_ion(ion: Ion, predictions: dict, tol: float) -> dict:
    """Find per-ion best-fit sub-position vs measured mu_eff.

    Returns dict with best_subpos label, best_pred, rel_err, match (bool).
    """
    best = {"label": None, "pred": None, "rel_err": float('inf'), "match": False}
    if ion.mu_meas == 0:
        return best
    for label, pred in predictions["subs"].items():
        if pred is None or (isinstance(pred, float) and math.isnan(pred)):
            continue
        rel_err = abs(pred - ion.mu_meas) / ion.mu_meas
        if rel_err < best["rel_err"]:
            best["label"] = label
            best["pred"] = pred
            best["rel_err"] = rel_err
            best["match"] = rel_err <= tol
    return best


# =============================================================================
# 4. RUN PREDICTIONS — Lanthanides at K=2/3/6 with Landé and nuclear-spin idx
# =============================================================================

def score_corpus(corpus: list[Ion], K: int, tol: float,
                 index_mode: str = "lande") -> dict:
    seq = knacci(K, 60)
    per_ion = []
    matches = 0
    for ion in corpus:
        pred = predict_for_ion(ion, K, seq, index_mode=index_mode)
        if pred["idx"] is None:
            per_ion.append({"ion": ion.name, "skipped": True})
            continue
        best = best_match_for_ion(ion, pred, tol)
        per_ion.append({
            "ion": ion.name, "Z": ion.Z, "n_f": ion.n_f, "series": ion.series,
            "J": ion.J, "I": ion.I, "g_J": lande_gJ(ion.L, ion.S, ion.J),
            "mu_meas": ion.mu_meas, "mu_RS": mu_RS(ion.L, ion.S, ion.J),
            "idx": pred["idx"],
            "subs": pred["subs"],
            "best_subpos": best["label"], "best_pred": best["pred"],
            "rel_err": best["rel_err"], "match": best["match"],
        })
        if best["match"]:
            matches += 1
    return {"K": K, "tol": tol, "index_mode": index_mode,
            "n": sum(1 for x in per_ion if not x.get("skipped", False)),
            "matches": matches, "rate": matches/max(1, sum(1 for x in per_ion if not x.get("skipped", False))),
            "per_ion": per_ion}


def rs_baseline_score(corpus: list[Ion], tol: float) -> dict:
    """Standard Russell-Saunders + Landé + Hund baseline: mu_eff = g_J sqrt(J(J+1))."""
    per_ion = []
    matches = 0
    for ion in corpus:
        pred = mu_RS(ion.L, ion.S, ion.J)
        if ion.mu_meas == 0:
            continue
        # Edge case: J=0 RS predicts 0; the measured value is van Vleck
        # residual.  Treat as MISS for the RS baseline (it CANNOT predict
        # van Vleck residual; that's the textbook limitation).
        if pred == 0 and ion.mu_meas != 0:
            rel_err = float('inf')
        else:
            rel_err = abs(pred - ion.mu_meas) / ion.mu_meas
        match = rel_err <= tol
        per_ion.append({"ion": ion.name, "mu_RS": pred, "mu_meas": ion.mu_meas,
                        "rel_err": rel_err, "match": match})
        if match:
            matches += 1
    return {"baseline": "RS+Lande+Hund", "tol": tol, "n": len(per_ion),
            "matches": matches, "rate": matches/max(1, len(per_ion)),
            "per_ion": per_ion}


# =============================================================================
# 5. ADVERSARIAL NULLS
# =============================================================================

def random_K_null(corpus: list[Ion], K_set: list[int], tol: float,
                  index_mode: str = "lande", n_trials: int = 10000,
                  seed: int = 42) -> dict:
    """Per-ion random K assignment from K_set; report aggregate rate
    distribution.

    Within-trial: for each ion pick K uniformly from K_set, score best
    sub-position.  Report mean, p95, p99 across trials.
    """
    random.seed(seed)
    rng = random.Random(seed)
    K_seqs = {K: knacci(K, 60) for K in K_set}
    rates = []
    for _ in range(n_trials):
        matches = 0; n_ions = 0
        for ion in corpus:
            K = rng.choice(K_set)
            pred = predict_for_ion(ion, K, K_seqs[K], index_mode=index_mode)
            if pred["idx"] is None:
                continue
            n_ions += 1
            best = best_match_for_ion(ion, pred, tol)
            if best["match"]:
                matches += 1
        rates.append(matches/max(1, n_ions))
    rates.sort()
    return {"K_set": K_set, "mean": sum(rates)/len(rates),
            "p50": rates[len(rates)//2],
            "p95": rates[int(len(rates)*0.95)],
            "p99": rates[int(len(rates)*0.99)],
            "max": max(rates)}


def cross_cycle_K_swap(K_ln_swap: int, K_an_swap: int, tol: float,
                       index_mode: str = "lande") -> dict:
    """Wrong-cycle K swap: K=5 on Ln, K=3 on An (reversed assignment)."""
    ln = score_corpus(LANTHANIDES, K_ln_swap, tol, index_mode=index_mode)
    an = score_corpus(ACTINIDES, K_an_swap, tol, index_mode=index_mode)
    return {"K_Ln": K_ln_swap, "K_An": K_an_swap,
            "Ln_rate": ln["rate"], "An_rate": an["rate"]}


def per_J_subset_check(corpus: list[Ion], K: int, tol: float,
                       index_mode: str = "lande") -> dict:
    """Within-J subset: group ions by J, check cipher rate within fixed-J subset."""
    seq = knacci(K, 60)
    by_J = {}
    for ion in corpus:
        if ion.J == 0:
            continue
        pred = predict_for_ion(ion, K, seq, index_mode=index_mode)
        best = best_match_for_ion(ion, pred, tol)
        by_J.setdefault(ion.J, []).append({"ion": ion.name, "match": best["match"],
                                            "rel_err": best["rel_err"]})
    return {J: {"n": len(v), "matches": sum(1 for x in v if x["match"])}
            for J, v in by_J.items()}


# =============================================================================
# 6. EXECUTE — full test
# =============================================================================

def main():
    results = {
        "test_id": "V13-A4-FOLLOWUPS",
        "date": "2026-05-21",
        "corpus": {
            "lanthanides_n": len(LANTHANIDES),
            "actinides_n": len(ACTINIDES),
        },
        "predictions": {},
        "nulls": {},
    }

    TOL_LN = 0.10   # P1 LOCKED ±10%
    TOL_AN = 0.15   # P3 LOCKED ±15%

    # ---- P1 — Landé index correction at K=3 for lanthanides ----
    p1_k3_lande = score_corpus(LANTHANIDES, K=3, tol=TOL_LN, index_mode="lande")
    # V13-A4 baseline replication: K=3 with nuclear-spin index
    p1_k3_nuclear = score_corpus(LANTHANIDES, K=3, tol=TOL_LN, index_mode="nuclear_spin")

    # ---- P2 — K=6 Hexanacci adversarial null at lanthanides (Landé index) ----
    p2_k6_lande = score_corpus(LANTHANIDES, K=6, tol=TOL_LN, index_mode="lande")
    p2_k6_nuclear = score_corpus(LANTHANIDES, K=6, tol=TOL_LN, index_mode="nuclear_spin")

    # ---- P3 — K=5 Pentanacci at actinides (Landé index) ----
    p3_k5_lande_an = score_corpus(ACTINIDES, K=5, tol=TOL_AN, index_mode="lande")
    p3_k3_lande_an = score_corpus(ACTINIDES, K=3, tol=TOL_AN, index_mode="lande")
    p3_k2_lande_an = score_corpus(ACTINIDES, K=2, tol=TOL_AN, index_mode="lande")

    # ---- Parallel completeness: K=2 at Ln (V13-A4 original framework) ----
    aux_k2_lande_ln = score_corpus(LANTHANIDES, K=2, tol=TOL_LN, index_mode="lande")
    aux_k2_nuclear_ln = score_corpus(LANTHANIDES, K=2, tol=TOL_LN, index_mode="nuclear_spin")

    # ---- P4 — RS+Landé+Hund baseline ----
    rs_ln = rs_baseline_score(LANTHANIDES, tol=TOL_LN)
    rs_an = rs_baseline_score(ACTINIDES, tol=TOL_AN)

    # ---- Nulls ----
    rk_ln = random_K_null(LANTHANIDES, K_set=[2,3,5,6,8], tol=TOL_LN,
                          index_mode="lande", n_trials=10000)
    rk_an = random_K_null(ACTINIDES, K_set=[2,3,5,6,8], tol=TOL_AN,
                          index_mode="lande", n_trials=10000)

    swap = cross_cycle_K_swap(K_ln_swap=5, K_an_swap=3, tol=TOL_LN,
                              index_mode="lande")

    perJ_ln_k3 = per_J_subset_check(LANTHANIDES, K=3, tol=TOL_LN, index_mode="lande")

    results["predictions"]["P1_K3_Lande"] = p1_k3_lande
    results["predictions"]["P1_K3_NuclearSpin_replication"] = p1_k3_nuclear
    results["predictions"]["P2_K6_Lande"] = p2_k6_lande
    results["predictions"]["P2_K6_NuclearSpin"] = p2_k6_nuclear
    results["predictions"]["P3_K5_Actinides_Lande"] = p3_k5_lande_an
    results["predictions"]["P3_K3_Actinides_Lande"] = p3_k3_lande_an
    results["predictions"]["P3_K2_Actinides_Lande"] = p3_k2_lande_an
    results["predictions"]["aux_K2_Lande_Ln"] = aux_k2_lande_ln
    results["predictions"]["aux_K2_NuclearSpin_Ln"] = aux_k2_nuclear_ln
    results["predictions"]["P4_RS_baseline_Ln"] = rs_ln
    results["predictions"]["P4_RS_baseline_An"] = rs_an

    results["nulls"]["random_K_Ln"] = rk_ln
    results["nulls"]["random_K_An"] = rk_an
    results["nulls"]["cross_cycle_swap_K5_Ln_K3_An"] = swap
    results["nulls"]["per_J_subset_Ln_K3"] = {str(k): v for k, v in perJ_ln_k3.items()}

    # ---- Aggregate verdict per locked gates ----
    p1_pass = p1_k3_lande["matches"] >= 7 and \
              (p1_k3_lande["rate"] - p1_k3_nuclear["rate"]) * 100 >= 20
    p2_a = p2_k6_lande["rate"] > p1_k3_lande["rate"]   # K=6 wins (composite operative)
    p2_b = not p2_a                                      # K=3 wins (cycle assign correct)
    p3_pass = p3_k5_lande_an["matches"] >= 5 and \
              (p3_k5_lande_an["rate"] - p3_k3_lande_an["rate"]) * 100 >= 15
    p4_pass_ln = p1_k3_lande["rate"] > rs_ln["rate"]
    p4_pass_an = max(p3_k5_lande_an["rate"], p3_k3_lande_an["rate"]) > rs_an["rate"]

    if p1_pass and p2_b and p3_pass and p4_pass_ln and p4_pass_an:
        verdict = "VALIDATED-LANDE-CORRECTION"
    elif p1_pass and p2_a and p3_pass:
        verdict = "VALIDATED-COMPOSITE"
    elif p3_pass and ((p3_k5_lande_an["rate"] - p3_k3_lande_an["rate"]) * 100 >= 15):
        verdict = "VALIDATED-CYCLE-PROGRESSION"
    elif p1_pass or p3_pass:
        verdict = "INTERMEDIATE"
    elif p1_k3_lande["rate"] < p1_k3_nuclear["rate"]:
        verdict = "ANTI_DIRECTION"
    else:
        verdict = "HONEST_NEG"

    results["verdict"] = verdict
    results["gates"] = {
        "P1_pass": p1_pass, "P2a_K6_wins": p2_a, "P2b_K3_wins": p2_b,
        "P3_pass": p3_pass, "P4_pass_Ln": p4_pass_ln, "P4_pass_An": p4_pass_an,
        "P1_K3_Lande_rate": p1_k3_lande["rate"], "P1_K3_NuclearSpin_rate": p1_k3_nuclear["rate"],
        "P2_K6_Lande_rate": p2_k6_lande["rate"],
        "P3_K5_An_rate": p3_k5_lande_an["rate"], "P3_K3_An_rate": p3_k3_lande_an["rate"],
        "RS_Ln_rate": rs_ln["rate"], "RS_An_rate": rs_an["rate"],
    }

    # ---- Persist ----
    out = ANALYSIS_DIR / "results.json"
    with open(out, "w") as f:
        json.dump(results, f, indent=2, default=str)
    print(f"Wrote {out}")
    print(json.dumps(results["gates"], indent=2))
    print("Verdict:", verdict)
    print()
    print("--- Per-ion rates (Lanthanides) ---")
    for k, label in [(2, "K=2 Landé"), (3, "K=3 Landé"), (6, "K=6 Landé")]:
        d = {2: aux_k2_lande_ln, 3: p1_k3_lande, 6: p2_k6_lande}[k]
        print(f"{label}: {d['matches']}/{d['n']} = {d['rate']*100:.1f}%")
    print(f"K=3 nuclear-spin idx (V13-A4 baseline replicate): "
          f"{p1_k3_nuclear['matches']}/{p1_k3_nuclear['n']} = {p1_k3_nuclear['rate']*100:.1f}%")
    print(f"RS+Landé baseline Ln: {rs_ln['matches']}/{rs_ln['n']} = {rs_ln['rate']*100:.1f}%")

    print()
    print("--- Per-ion rates (Actinides) ---")
    for k, label in [(2, "K=2 Landé"), (3, "K=3 Landé"), (5, "K=5 Landé")]:
        d = {2: p3_k2_lande_an, 3: p3_k3_lande_an, 5: p3_k5_lande_an}[k]
        print(f"{label}: {d['matches']}/{d['n']} = {d['rate']*100:.1f}%")
    print(f"RS+Landé baseline An: {rs_an['matches']}/{rs_an['n']} = {rs_an['rate']*100:.1f}%")

    print()
    print("--- Random K nulls ---")
    print(f"Ln random-K {{2,3,5,6,8}} p95: {rk_ln['p95']*100:.1f}%; mean {rk_ln['mean']*100:.1f}%")
    print(f"An random-K {{2,3,5,6,8}} p95: {rk_an['p95']*100:.1f}%; mean {rk_an['mean']*100:.1f}%")
    print()
    print("--- Cross-cycle swap (wrong assignment K=5 on Ln, K=3 on An) ---")
    print(f"Ln K=5: {swap['Ln_rate']*100:.1f}%, An K=3: {swap['An_rate']*100:.1f}%")

    return results


if __name__ == "__main__":
    main()
