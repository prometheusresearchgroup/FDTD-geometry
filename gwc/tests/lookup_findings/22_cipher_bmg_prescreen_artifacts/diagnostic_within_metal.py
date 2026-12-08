#!/usr/bin/env python3
"""Diagnostic: does the cipher discriminate among all-metal BMGs at all,
or are they all collapsed into the same FCC+HCP bucket?

This is a HONEST-NEGATIVE check per [[feedback_intellectual_honesty_first]].
We do NOT modify the WEIGHTS to "save" the validation — we report what is."""

import sys
sys.path.insert(0, "/tmp/bmg_prescreen")
sys.path.insert(0, "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code")

from bmg_screen import composition_metrics

# Literature critical cooling rates (K/s) — best-effort, NOT cipher-derived
LIT_RC = {
    "Vitreloy-1":      1.0,        # Peker & Johnson 1993
    "Pd40Ni40P20":     0.167,      # Chen 1974 / Inoue
    "Pt60Cu20P20":     20.0,       # Schroers 2004
    "Cu64Zr36":        250.0,      # Inoue rules; binary Cu-Zr
    "Mg65Cu25Y10":     50.0,       # Inoue 1991
    "Au55Ag25Cu20":    100.0,      # rough estimate
    "Fe78Si9B13":      1e6,        # Metglas — RIBBON, NOT bulk
}

# Restrict to all-metal (no metalloid) compositions to see within-class signal
ALL_METAL_BMGS = [
    ("Vitreloy-1",   {"Zr":41.2, "Ti":13.8, "Cu":12.5, "Ni":10, "Be":22.5}),
    ("Cu64Zr36",     {"Cu":64, "Zr":36}),
    ("Mg65Cu25Y10",  {"Mg":65, "Cu":25, "Y":10}),
    ("Au55Ag25Cu20", {"Au":55, "Ag":25, "Cu":20}),
    ("Cu40Zr40Au20", {"Cu":40, "Zr":40, "Au":20}),
    ("Ti50Zr25Cu20Be5", {"Ti":50, "Zr":25, "Cu":20, "Be":5}),
    ("Zn50Mg25Ca15Al10", {"Zn":50, "Mg":25, "Ca":15, "Al":10}),
]

print("ALL-METAL BMG SUB-RANKING (cipher score vs. literature R_c):")
print(f"{'Composition':<24s} {'Cipher score':>12s}  {'Lit R_c (K/s)':>14s}")
print("-" * 60)
results = []
for name, mp in ALL_METAL_BMGS:
    r = composition_metrics(name, mp)
    rc = LIT_RC.get(name, "?")
    results.append((name, r["gfa_score"], rc))

# Sort by cipher score
results.sort(key=lambda x: -x[1])
for name, score, rc in results:
    rc_str = f"{rc:>14.3f}" if isinstance(rc, (int, float)) else f"{rc:>14s}"
    print(f"{name:<24s} {score:>12.3f}  {rc_str}")

# Spearman correlation (cipher rank vs. lit R_c rank, where lower R_c = better)
import math
known = [(n, s, rc) for n, s, rc in results if isinstance(rc, (int, float))]
n_known = len(known)
if n_known >= 3:
    # Cipher ranks (high score = good = rank 1)
    cipher_ranks = {n: i+1 for i, (n, s, rc) in enumerate(sorted(known, key=lambda x: -x[1]))}
    # Lit ranks (low Rc = good = rank 1)
    lit_ranks = {n: i+1 for i, (n, s, rc) in enumerate(sorted(known, key=lambda x: x[2]))}
    diffs_sq = [(cipher_ranks[n] - lit_ranks[n])**2 for n, _, _ in known]
    rho = 1 - 6 * sum(diffs_sq) / (n_known * (n_known**2 - 1))
    print(f"\nSpearman rank corr (cipher vs lit GFA, all-metal subset N={n_known}): {rho:.3f}")
    print("(rho = +1: perfect agreement, 0: no agreement, -1: anti-correlated)")
    print("\nRank-by-rank comparison:")
    print(f"{'Composition':<24s} {'Cipher rank':>12s} {'Lit rank':>10s}")
    for n, _, _ in known:
        print(f"  {n:<22s} {cipher_ranks[n]:>12d} {lit_ranks[n]:>10d}")
