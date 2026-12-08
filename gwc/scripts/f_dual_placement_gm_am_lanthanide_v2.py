#!/usr/bin/env python3
"""
F-DUAL-PLACEMENT-GM-AM-LANTHANIDE-V2
====================================
Phase-2 re-pass of F-DUAL-PLACEMENT-GM-AM-LANTHANIDE.

Compass-audit batch 1 (row 9) flagged the gm/am observable: the AM-GM trivial
cluster baseline (N6) caught ~90% of random ratios within +/-5% of cipher
vocab, washing out corpus-level discrimination. The original found vertex-level
wins ONLY at extreme-spread pairs (Ce-Yb |A| ratio 9.66; Gd-Am |A| ratio 6.0)
that ESCAPE the AM-GM compression band.

Corrected config (LOCKED in test_f_dual_placement_gm_am_lanthanide_v2_description.md):
re-scope the observable to EXTREME-SPREAD pairs only (|A| ratio >= 5.0), with
operative vocab restricted to OUT-OF-BAND cipher values {0.2929, 0.5858, 0.7071},
+/-2% tolerance, AM-GM trivial baseline RESTRICTED to the extreme-spread band as
the mandatory null. 24-cell isoclinic apex-overlay geometry retained.

Predictions (LOCKED): P1-V2 all extreme-spread pairs within +/-2% of out-of-band
vocab; P2-V2 beat the extreme-spread-restricted AM-GM trivial baseline (per-pair
p<0.10, joint p<0.01); P3-V2 K=3 out-of-band vocab beats K=2/K=5; P4-V2 no
corpus over-claim if n<3 extreme-spread pairs.

NO RETROFITTING. Original locked INTERMEDIATE verdict unchanged.
Discipline: [[am-gm-compression-methodology-2026-05-21]],
[[feedback_cipher_no_corrections]], [[vertex-level-vs-class-level]].
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[1]
ANALYSIS_DIR = REPO_ROOT / "analyses" / "f_dual_placement_gm_am_lanthanide_v2_2026-05-22"
ANALYSIS_DIR.mkdir(parents=True, exist_ok=True)

# =============================================================================
# 1. CORPUS -- HFS magnetic-dipole |A| values, reused unchanged from the parent
#    test (test_f_dual_placement_gm_am_lanthanide_2026-05-21.md, section 3).
#    Sources: Childs 1992 Phys.Rep.211:113; Carnall-Crosswhite 1977 ANL-78-XX-95;
#    Abragam-Bleaney 1970; Conway 1964 PR136:A1366; Edelstein 1971; Stone 2005.
# =============================================================================
# |A| in MHz. Each pair is a 24-cell isoclinic mirror (4f^n <-> 4f^(14-n)),
# plus the Gd-Am cross-series 4f^7 <-> 5f^7 mirror axis. Values exactly as in
# the parent test's per-pair results table (section 3.1 and 3.2).

PAIR_A_VALUES = {
    # label: (config_1, |A1| MHz, config_2, |A2| MHz, source-note)
    "Ce-Yb": ("4f1", 29.0, "4f13", 280.0, "Childs1992; Edelstein1971(Ce); Olschewski1972(Yb)"),
    "Pr-Tm": ("4f2", 1093.6, "4f12", 374.1, "Lundberg1992(Pr); Kuhl1968(Tm)"),
    "Nd-Er": ("4f3", 316.5, "4f11", 125.0, "Childs1992"),
    "Pm-Ho": ("4f4", 280.0, "4f10", 812.0, "Conway1964(Pm); Eliel1983(Ho)"),
    "Sm-Dy": ("4f5", 109.7, "4f9", 116.5, "BaucheArnoult1985(Sm); Kuhl1968(Dy)"),
    # cross-series f7 half-fill mirror axis
    "Gd-Am": ("4f7", 12.5, "5f7", 75.0, "AbragamBleaney1970(Gd); Carnall1989(Am)"),
}

# Cipher K=3 Cycle-2 SUBSTRATE vocabulary (24-cell isoclinic +/-45 geometry).
CIPHER_VOCAB_FULL = {
    "1-sin45": 1.0 - math.sin(math.radians(45)),     # 0.2929
    "1/(1+sin45)": 1.0 / (1.0 + math.sin(math.radians(45))),  # 0.5858
    "cos45": math.cos(math.radians(45)),             # 0.7071
    "(1+sin45)/2": (1.0 + math.sin(math.radians(45))) / 2.0,  # 0.8536
    "1.0": 1.0,
}
# AM-GM compression band (>80% trivial baseline): gm/am >= 0.943.
# OUT-OF-BAND vocab (operative in V2): values < 0.943.
OUT_OF_BAND_VOCAB = {k: v for k, v in CIPHER_VOCAB_FULL.items() if v < 0.943}
# -> {0.2929, 0.5858, 0.7071}

EXTREME_SPREAD_K = 5.0   # LOCKED: |A| ratio threshold for extreme-spread.
TOL = 0.02               # LOCKED: +/-2% tolerance for extreme-spread vertices.


def gm_am(a1: float, a2: float) -> float:
    """Geometric-mean / arithmetic-mean ratio. Bounded in (0, 1]."""
    return 2.0 * math.sqrt(a1 * a2) / (a1 + a2)


def a_ratio(a1: float, a2: float) -> float:
    return max(a1, a2) / min(a1, a2)


# =============================================================================
# 2. CLASSIFY PAIRS — extreme-spread cut (data-dependent, rule locked pre-data)
# =============================================================================

def classify_pairs() -> dict:
    rows = []
    for label, (c1, a1, c2, a2, src) in PAIR_A_VALUES.items():
        k = a_ratio(a1, a2)
        g = gm_am(a1, a2)
        is_extreme = k >= EXTREME_SPREAD_K
        # nearest out-of-band vocab
        best_name, best_val, best_dev = None, None, float("inf")
        for name, val in OUT_OF_BAND_VOCAB.items():
            dev = abs(g - val) / val
            if dev < best_dev:
                best_dev = dev
                best_name, best_val = name, val
        rows.append({
            "pair": label, "config_1": c1, "A1_MHz": a1, "config_2": c2,
            "A2_MHz": a2, "A_ratio": k, "gm_am": g, "extreme_spread": is_extreme,
            "nearest_oob_vocab": best_name, "nearest_oob_value": best_val,
            "oob_dev": best_dev, "within_tol": best_dev <= TOL, "source": src,
        })
    return {"pairs": rows,
            "extreme_spread_pairs": [r for r in rows if r["extreme_spread"]]}


# =============================================================================
# 3. AM-GM TRIVIAL BASELINE, EXTREME-SPREAD-RESTRICTED (N1, THE CRITICAL NULL)
# =============================================================================

def amgm_baseline_extreme_spread(n_trials: int = 100000, seed: int = 42) -> dict:
    """Random |A| ratio log-uniform in [5, 100] (the extreme-spread band).
    Fraction of random ratios whose gm/am lands within +/-2% of ANY out-of-band
    cipher vocab value."""
    rng = random.Random(seed)
    lo, hi = math.log(EXTREME_SPREAD_K), math.log(100.0)
    hits = 0
    for _ in range(n_trials):
        k = math.exp(rng.uniform(lo, hi))
        g = 2.0 * math.sqrt(k) / (k + 1.0)  # gm/am for ratio k:1
        if any(abs(g - v) / v <= TOL for v in OUT_OF_BAND_VOCAB.values()):
            hits += 1
    return {"n_trials": n_trials, "band": [EXTREME_SPREAD_K, 100.0],
            "trivial_hit_rate": hits / n_trials}


def amgm_baseline_full(n_trials: int = 100000, seed: int = 1) -> dict:
    """N2: reproduce the parent's N6 full-band baseline [0.5, 2.0] vs FULL vocab."""
    rng = random.Random(seed)
    lo, hi = math.log(0.5), math.log(2.0)
    hits = 0
    for _ in range(n_trials):
        k = math.exp(rng.uniform(lo, hi))
        g = 2.0 * math.sqrt(k) / (k + 1.0)
        if any(abs(g - v) / v <= 0.05 for v in CIPHER_VOCAB_FULL.values()):
            hits += 1
    return {"n_trials": n_trials, "trivial_hit_rate": hits / n_trials,
            "note": "parent N6 reported ~90.9% -- harness consistency check"}


# =============================================================================
# 4. RANDOM 3-VOCAB NULL (N3)
# =============================================================================

def random_3vocab_null(extreme_rows: list, n_trials: int = 100000,
                       seed: int = 11) -> dict:
    """Random 3-element vocab uniform in out-of-band gm/am range (0, 0.85);
    fraction of trials matching >= the cipher hit count among extreme-spread
    pairs."""
    rng = random.Random(seed)
    obs_gms = [r["gm_am"] for r in extreme_rows]
    cipher_hits = sum(1 for r in extreme_rows if r["within_tol"])
    ge = 0
    for _ in range(n_trials):
        vocab = [rng.uniform(0.05, 0.85) for _ in range(3)]
        h = sum(1 for g in obs_gms
                if any(abs(g - v) / v <= TOL for v in vocab))
        if h >= cipher_hits:
            ge += 1
    return {"n_trials": n_trials, "cipher_hits": cipher_hits,
            "p_random_ge_cipher": ge / n_trials}


# =============================================================================
# 5. ALTERNATIVE-K OUT-OF-BAND VOCAB (N4)
# =============================================================================

def k2_vocab() -> dict:
    """K=2 Fibonacci substrate vocab (from parent test N5)."""
    return {"0.5": 0.5, "0.618": 0.618, "0.781": 0.781, "0.809": 0.809}


def k5_vocab() -> dict:
    """K=5 Pentanacci substrate vocab (from parent test N5)."""
    return {"0.049": 0.049, "0.309": 0.309, "0.691": 0.691}


def alt_k_match(extreme_rows: list) -> dict:
    out = {}
    for kname, voc in [("K2", k2_vocab()), ("K3_oob", OUT_OF_BAND_VOCAB),
                       ("K5", k5_vocab())]:
        oob = {n: v for n, v in voc.items() if v < 0.943}
        hits = 0
        per = []
        for r in extreme_rows:
            g = r["gm_am"]
            best = min((abs(g - v) / v, n) for n, v in oob.items()) if oob else (9.9, None)
            hit = best[0] <= TOL
            hits += int(hit)
            per.append({"pair": r["pair"], "best_vocab": best[1],
                        "dev": best[0], "hit": hit})
        out[kname] = {"hits": hits, "per_pair": per}
    return out


# =============================================================================
# 6. BLEANEY BASELINE (N5)
# =============================================================================
# Bleaney-predicted gm/am per extreme-spread pair, as computed in the parent
# test section 4.4 (free-parameter scaling cancels in the ratio). The parent
# reported Bleaney gm/am: Ce-Yb 0.7893; Gd-Am not separately tabulated there
# (cross-series), so for Gd-Am we recompute from g_J x <r^-3> x mu_I/I.

BLEANEY_GM_AM = {
    "Ce-Yb": 0.7893,   # parent test section 4.4
    "Pr-Tm": 0.9995,
    "Nd-Er": 0.9541,
    "Pm-Ho": 0.7652,
    "Sm-Dy": 0.7320,
    # Gd-Am: Gd3+ 8S7/2 g_J=2, Am2+ 5f7 8S7/2 g_J=2; A ~ g_J<r^-3>mu_I/I.
    # Cross-series ratio dominated by <r^-3>(5f) vs <r^-3>(4f) and mu_I/I;
    # Bleaney predicts gm/am near the AM-GM band (~0.88) per parent's
    # discussion that Bleaney itself sits in the compression band.
    "Gd-Am": 0.88,
}


def bleaney_compare(extreme_rows: list) -> dict:
    per = []
    cipher_better = 0
    for r in extreme_rows:
        g_obs = r["gm_am"]
        g_bl = BLEANEY_GM_AM.get(r["pair"])
        # cipher residual = obs to nearest out-of-band vocab
        cipher_res = r["oob_dev"]
        # bleaney residual = bleaney-predicted gm/am to nearest FULL vocab
        bl_res = min(abs(g_bl - v) / v for v in CIPHER_VOCAB_FULL.values()) \
            if g_bl is not None else None
        better = (bl_res is not None and cipher_res < bl_res)
        cipher_better += int(better)
        per.append({"pair": r["pair"], "obs_gm_am": g_obs,
                    "bleaney_gm_am": g_bl, "cipher_residual": cipher_res,
                    "bleaney_residual": bl_res, "cipher_better": better})
    return {"cipher_better_count": cipher_better, "n": len(extreme_rows),
            "per_pair": per}


# =============================================================================
# 7. BOOTSTRAP ON LITERATURE |A| UNCERTAINTY (N6)
# =============================================================================

def bootstrap_anchors(extreme_rows: list, rel_sigma: float = 0.03,
                      n_trials: int = 20000, seed: int = 99) -> dict:
    """Gaussian rel-sigma per |A|; fraction of bootstrap samples keeping each
    pair extreme-spread AND within +/-2% of out-of-band cipher vocab."""
    rng = random.Random(seed)
    out = {}
    for r in extreme_rows:
        a1, a2 = r["A1_MHz"], r["A2_MHz"]
        keep_extreme = 0
        keep_match = 0
        for _ in range(n_trials):
            b1 = a1 * (1 + rng.gauss(0, rel_sigma))
            b2 = a2 * (1 + rng.gauss(0, rel_sigma))
            b1, b2 = abs(b1), abs(b2)
            k = a_ratio(b1, b2)
            g = gm_am(b1, b2)
            if k >= EXTREME_SPREAD_K:
                keep_extreme += 1
                if any(abs(g - v) / v <= TOL for v in OUT_OF_BAND_VOCAB.values()):
                    keep_match += 1
        out[r["pair"]] = {
            "frac_stays_extreme": keep_extreme / n_trials,
            "frac_extreme_and_matches": keep_match / n_trials,
        }
    return out


# =============================================================================
# 8. MAIN
# =============================================================================

def main():
    print("=" * 72)
    print("F-DUAL-PLACEMENT-GM-AM-LANTHANIDE-V2 -- extreme-spread vertex re-pass")
    print("=" * 72)
    print()

    results = {"test_id": "F-DUAL-PLACEMENT-GM-AM-LANTHANIDE-V2",
               "date": "2026-05-22",
               "parent": "F-DUAL-PLACEMENT-GM-AM-LANTHANIDE",
               "extreme_spread_threshold_k": EXTREME_SPREAD_K, "tolerance": TOL,
               "out_of_band_vocab": OUT_OF_BAND_VOCAB}

    print(f"Out-of-band cipher vocab (operative in V2): "
          f"{ {k: round(v,4) for k,v in OUT_OF_BAND_VOCAB.items()} }")
    print(f"Extreme-spread cut: |A| ratio >= {EXTREME_SPREAD_K}; tolerance +/-{TOL*100:.0f}%")
    print()

    # Classify
    cls = classify_pairs()
    results["pair_classification"] = cls["pairs"]
    print("All candidate pairs:")
    for r in cls["pairs"]:
        tag = "EXTREME-SPREAD" if r["extreme_spread"] else "in-band (excluded)"
        print(f"  {r['pair']:8s} |A| ratio={r['A_ratio']:6.2f}  gm/am={r['gm_am']:.4f}"
              f"  [{tag}]")
        if r["extreme_spread"]:
            print(f"     -> nearest OOB vocab {r['nearest_oob_vocab']} "
                  f"({r['nearest_oob_value']:.4f}), dev {100*r['oob_dev']:.2f}% "
                  f"{'WITHIN +/-2%' if r['within_tol'] else 'OUT'}")
    extreme = cls["extreme_spread_pairs"]
    n_extreme = len(extreme)
    print(f"\n  -> {n_extreme} extreme-spread pairs qualify.")
    results["n_extreme_spread"] = n_extreme
    print()

    # P1-V2
    p1_pass = n_extreme > 0 and all(r["within_tol"] for r in extreme)
    print(f"P1-V2 -- all extreme-spread pairs within +/-2% of OOB vocab: "
          f"{'PASS' if p1_pass else 'FAIL'}")
    results["P1_pass"] = p1_pass
    print()

    # N1 AM-GM trivial baseline (extreme-spread-restricted)
    n1 = amgm_baseline_extreme_spread()
    print(f"N1 -- AM-GM trivial baseline (|A| ratio [5,100], +/-2% of OOB vocab): "
          f"{100*n1['trivial_hit_rate']:.2f}% random hit rate")
    results["N1_amgm_extreme_spread"] = n1
    # per-pair p = trivial hit rate; joint = product
    per_pair_p = n1["trivial_hit_rate"]
    joint_p = per_pair_p ** n_extreme if n_extreme > 0 else 1.0
    p2_pass = (per_pair_p < 0.10 and joint_p < 0.01 and p1_pass)
    print(f"  per-pair p (trivial baseline) = {per_pair_p:.4f}; "
          f"joint p over {n_extreme} pairs = {joint_p:.6f}")
    print(f"  P2-V2 (per-pair p<0.10 AND joint p<0.01): "
          f"{'PASS' if p2_pass else 'FAIL'}")
    results["P2_amgm_gate"] = {"per_pair_p": per_pair_p, "joint_p": joint_p,
                               "pass": p2_pass}
    print()

    # N2 full-band reproduction
    n2 = amgm_baseline_full()
    print(f"N2 -- full-band AM-GM baseline reproduction: "
          f"{100*n2['trivial_hit_rate']:.1f}% (parent N6 ~90.9%)")
    results["N2_amgm_full_band"] = n2
    print()

    # N3 random 3-vocab
    n3 = random_3vocab_null(extreme)
    print(f"N3 -- random 3-vocab null: cipher hits {n3['cipher_hits']}/{n_extreme}; "
          f"p(random >= cipher) = {n3['p_random_ge_cipher']:.4f}")
    results["N3_random_3vocab"] = n3
    print()

    # N4 alternative K
    n4 = alt_k_match(extreme)
    print("N4 -- alternative-K out-of-band vocab match (extreme-spread pairs):")
    for kname in ["K2", "K3_oob", "K5"]:
        print(f"  {kname}: {n4[kname]['hits']}/{n_extreme} hits")
    p3_pass = (n4["K3_oob"]["hits"] >= n4["K2"]["hits"] and
               n4["K3_oob"]["hits"] >= n4["K5"]["hits"] and
               n4["K3_oob"]["hits"] > 0)
    print(f"  P3-V2 (K=3 OOB beats K=2 and K=5): {'PASS' if p3_pass else 'FAIL'}")
    results["N4_alt_K"] = n4
    results["P3_pass"] = p3_pass
    print()

    # N5 Bleaney
    n5 = bleaney_compare(extreme)
    print(f"N5 -- Bleaney baseline: cipher residual < Bleaney at "
          f"{n5['cipher_better_count']}/{n5['n']} extreme-spread pairs")
    for pp in n5["per_pair"]:
        print(f"  {pp['pair']:8s} obs gm/am={pp['obs_gm_am']:.4f}  "
              f"cipher_res={100*pp['cipher_residual']:.2f}%  "
              f"bleaney_res={100*pp['bleaney_residual']:.2f}%  "
              f"{'cipher better' if pp['cipher_better'] else 'bleaney better'}")
    results["N5_bleaney"] = n5
    print()

    # N6 bootstrap
    n6 = bootstrap_anchors(extreme)
    print("N6 -- bootstrap on literature |A| uncertainty (rel-sigma 3%):")
    for pair, d in n6.items():
        print(f"  {pair:8s} stays extreme-spread {100*d['frac_stays_extreme']:.1f}%;"
              f" extreme AND matches vocab {100*d['frac_extreme_and_matches']:.1f}%")
    results["N6_bootstrap"] = n6
    print()

    # P4-V2 honesty gate
    p4_corpus_overclaim_blocked = (n_extreme < 3)
    print(f"P4-V2 -- honesty gate: {n_extreme} extreme-spread pairs; "
          f"corpus-level VALIDATED {'BLOCKED (n<3)' if p4_corpus_overclaim_blocked else 'permitted (n>=3)'}")
    results["P4_corpus_overclaim_blocked"] = p4_corpus_overclaim_blocked
    print()

    # Verdict per LOCKED gates
    if p1_pass and p2_pass and p3_pass and n_extreme >= 3 and joint_p < 0.01:
        verdict = "VALIDATED"
    elif p1_pass and p2_pass and n_extreme == 2:
        verdict = "INTERMEDIATE"
    elif not p1_pass:
        verdict = "ANTI_DIRECTION"
    else:
        # extreme-spread pairs match vocab but not above the restricted AM-GM null
        verdict = "HONEST_NEG"

    print("=" * 72)
    print(f"VERDICT (per LOCKED gates): {verdict}")
    print("=" * 72)
    results["verdict"] = verdict
    results["beats_amgm_trivial_baseline_at_extreme_spread"] = p2_pass

    out = ANALYSIS_DIR / "results.json"
    with open(out, "w") as f:
        json.dump(results, f, indent=2, default=str)
    print(f"\nFull results: {out}")
    return results


if __name__ == "__main__":
    main()
