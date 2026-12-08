#!/usr/bin/env python3
"""Global Spearman: cipher score vs literature critical cooling rate
across ALL 7 established BMGs (with metalloid + without)."""

import sys
sys.path.insert(0, "/tmp/bmg_prescreen")
sys.path.insert(0, "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code")

from bmg_screen import composition_metrics, ESTABLISHED

# Literature R_c (K/s) for established BMGs.
# Lower = easier to vitrify = higher GFA.
# Sources noted; values are best-estimates from BMG literature
LIT_RC = {
    "Vitreloy-1":      1.0,        # Peker & Johnson 1993 [ref:johnson-1999]
    "Pd40Ni40P20":     0.167,      # Chen 1974 / [ref:inoue-acta-2000]
    "Pt60Cu20P20":     20.0,       # Schroers 2004 [ref:schroers-thermoplastic-bmg]
    "Cu64Zr36":        250.0,      # Inoue rules / binary Cu-Zr [ref:inoue-acta-2000]
    "Mg65Cu25Y10":     50.0,       # Inoue 1991 [ref:inoue-acta-2000]
    "Au55Ag25Cu20":    100.0,      # rough estimate (decorative-grade)
    "Fe78Si9B13":      1e6,        # Metglas — ribbon, NOT bulk; included for honesty
}

print("ALL ESTABLISHED BMGs vs literature R_c (lower R_c = easier glass formation):\n")
print(f"{'Composition':<24s} {'Cipher score':>12s}  {'Lit R_c (K/s)':>14s}")
print("-" * 60)

results = []
for name, mp in ESTABLISHED:
    r = composition_metrics(name, mp)
    rc = LIT_RC.get(name, "?")
    results.append((name, r["gfa_score"], rc))

results.sort(key=lambda x: -x[1])
for name, score, rc in results:
    rc_str = f"{rc:>14.3f}" if isinstance(rc, (int, float)) else f"{rc:>14s}"
    print(f"{name:<24s} {score:>12.3f}  {rc_str}")

# Spearman
known = [(n, s, rc) for n, s, rc in results if isinstance(rc, (int, float))]
n_known = len(known)
cipher_ranks = {n: i+1 for i, (n, s, rc) in enumerate(sorted(known, key=lambda x: -x[1]))}
lit_ranks = {n: i+1 for i, (n, s, rc) in enumerate(sorted(known, key=lambda x: x[2]))}
diffs_sq = [(cipher_ranks[n] - lit_ranks[n])**2 for n, _, _ in known]
rho = 1 - 6 * sum(diffs_sq) / (n_known * (n_known**2 - 1))
print(f"\nSpearman rank corr (cipher vs lit GFA, all 7 established): {rho:.3f}")

print("\nRank-by-rank:")
print(f"  {'Composition':<22s} {'Cipher rank':>12s} {'Lit rank':>10s}  {'Δ':>4s}")
for n, _, rc in results:
    if isinstance(rc, (int, float)):
        print(f"  {n:<22s} {cipher_ranks[n]:>12d} {lit_ranks[n]:>10d}  {cipher_ranks[n] - lit_ranks[n]:>+4d}")

# Without Fe78Si9B13 (which is ribbon, not bulk)
print("\n--- Excluding Fe78Si9B13 (ribbon-only, not true BMG) ---")
known2 = [(n, s, rc) for n, s, rc in known if n != "Fe78Si9B13"]
n2 = len(known2)
cipher_ranks2 = {n: i+1 for i, (n, s, rc) in enumerate(sorted(known2, key=lambda x: -x[1]))}
lit_ranks2 = {n: i+1 for i, (n, s, rc) in enumerate(sorted(known2, key=lambda x: x[2]))}
diffs_sq2 = [(cipher_ranks2[n] - lit_ranks2[n])**2 for n, _, _ in known2]
rho2 = 1 - 6 * sum(diffs_sq2) / (n2 * (n2**2 - 1))
print(f"Spearman (N={n2}): {rho2:.3f}")
for n, _, _ in known2:
    print(f"  {n:<22s} {cipher_ranks2[n]:>12d} {lit_ranks2[n]:>10d}  {cipher_ranks2[n] - lit_ranks2[n]:>+4d}")
