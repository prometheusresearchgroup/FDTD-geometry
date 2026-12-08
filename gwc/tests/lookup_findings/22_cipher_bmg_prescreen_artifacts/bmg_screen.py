#!/usr/bin/env python3
"""
Cipher v12 BMG pre-screen for the GWC composite chamber project.

For each composition:
  1. Per-element cipher v12 read (archetype + dimensional band + {2,3,5}
     Frank-Kasper undertone + magic-number proximity).
  2. Composition-aggregate metrics:
       - atomic-radius spread (Inoue empirical GFA criterion)
       - {2,3,5} undertone score (mole-weighted)
       - dimensional spread (count of distinct dim bands)
       - cipher archetype diversity (count of distinct archetypes)
       - eigenvalue-family mix (PE.3 incompatibility)
       - GFA score (combined)

WEIGHTS are hardcoded BEFORE running, per
[[feedback_intellectual_honesty_first]] / [[feedback_cipher_no_corrections]].
No fitting.

Cipher v12 source-of-truth (per [[feedback_cipher_source_of_truth]] —
v6 is discarded; v11 doc + v11 star map code are authoritative;
v12 perspective engine inherits directly from v11 terrain math):
    /root/rhetroiluso/project_prometheus/time_ledger_theory/
        cipher_v12/code/cipher_v12_perspective.py
        cipher_v12/code/cipher_v12_clean.py
"""

import sys
import os
import math
import json
from collections import Counter, defaultdict

# Make the cipher v12 engine importable
CIPHER_DIR = "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code"
sys.path.insert(0, CIPHER_DIR)

from cipher_v12_perspective import (
    fill_cluster_perspective,
    KNOWN,
    KNOWN_ANGLES,
    ALL_ELEMENTS,
)
from cipher_v12_clean import (
    compton_d, ratio_at, angle_rad, topo_factor, measure_bond_angles,
    pitch_angle,
)

# ---------------------------------------------------------------------------
# WEIGHTS — set BEFORE running. Hardcoded. Per [[feedback_intellectual_honesty_first]].
# ---------------------------------------------------------------------------
WEIGHTS = {
    # Atomic-radius spread is Inoue's strongest empirical GFA proxy.
    "radius_spread":          3.0,
    # {2,3,5} undertone (Frank-Kasper / 600-cell template) — predicted by PE.3 / PE.5.
    "fk_undertone":           2.0,
    # Number of distinct dimensional bands (frustration source).
    "dim_spread":             1.5,
    # Number of distinct cipher archetypes (PE.3 — incompatible eigenvalue families).
    "archetype_diversity":    1.5,
    # Eigenvalue-family mixing (PE.3) — explicit count of distinct
    # eigenvalue susceptibility classes (Diamond/A7/HCP/FCC/BCC).
    "eigenvalue_mix":         1.0,
    # Penalty for any one element dominating (Inoue rule of three+ components).
    "concentration_penalty":  -1.0,
    # Bonus for having a metalloid / non-metal "frustration injector"
    # (B, Si, P, C — the empirical metalloid additives).
    "metalloid_bonus":        1.0,
    # Bonus for having a small-atom "void filler" (B, Be) — Inoue radius rule.
    "small_atom_bonus":       0.5,
}

# ---------------------------------------------------------------------------
# Element data — atomic mass, covalent radius (pm, Pyykko 2009),
# crystal archetype, eigenvalue family
# ---------------------------------------------------------------------------
# Build mass lookup from cipher's ALL_ELEMENTS
MASS = {sym: mass for (Z, sym, mass) in ALL_ELEMENTS}
Z_OF = {sym: Z for (Z, sym, mass) in ALL_ELEMENTS}

# Pyykko single-bond covalent radii (2009), pm
COV_RADIUS = {
    "H": 32, "He": 46,
    "Li": 133, "Be": 102, "B": 85, "C": 75, "N": 71, "O": 63, "F": 64, "Ne": 67,
    "Na": 155, "Mg": 139, "Al": 126, "Si": 116, "P": 111, "S": 103, "Cl": 99, "Ar": 96,
    "K": 196, "Ca": 171, "Sc": 148, "Ti": 136, "V": 134, "Cr": 122, "Mn": 119,
    "Fe": 116, "Co": 111, "Ni": 110, "Cu": 112, "Zn": 118, "Ga": 124, "Ge": 121,
    "As": 121, "Se": 116, "Br": 114, "Kr": 117,
    "Rb": 210, "Sr": 185, "Y": 163, "Zr": 154, "Nb": 147, "Mo": 138, "Tc": 128,
    "Ru": 125, "Rh": 125, "Pd": 120, "Ag": 128, "Cd": 136, "In": 142, "Sn": 140,
    "Sb": 140, "Te": 136, "I": 133, "Xe": 131,
    "Cs": 232, "Ba": 196, "La": 180, "Ce": 163, "Pr": 176, "Nd": 174,
    "Pm": 173, "Sm": 172, "Eu": 168, "Gd": 169, "Tb": 168, "Dy": 167,
    "Ho": 166, "Er": 165, "Tm": 164, "Yb": 170, "Lu": 162,
    "Hf": 152, "Ta": 146, "W": 137, "Re": 131, "Os": 129, "Ir": 122, "Pt": 123,
    "Au": 124, "Hg": 133, "Tl": 144, "Pb": 144, "Bi": 151,
}

# Crystal archetype (KNOWN[]) → (eigenvalue family per
# [[project_eigenvalue_susceptibility]]; n_eigenvalues; dim band per
# [[project_dimensional_geometry_overlay]])
# Mapping rules:
#   "12AB"  / "12ABC" → FCC/HCP family (CN=12) → 6D unfolding
#   "8open" / "complex" / "SC" → BCC family (CN=8 or CN=6 SC) → 4D
#   "4tet"  → Diamond family (CN=4) → 3D native
#   "rhombo" → A7 (rhombohedral, CN=6 puckered) → 5D
#   "ortho" → orthorhombic (mixed) → 5D-6D bridge
#   "6layer" → layered/A7-like → 5D
#   "mol"   → molecular (no metallic crystal archetype) → 2D/molecular
#
# Per [[project_eigenvalue_susceptibility]]: Diamond 1 / FCC 5 / HCP 7 / BCC 9
# is the eigenvalue susceptibility hierarchy. The v12 KNOWN[] archetype table
# distinguishes HCP (12AB, hexagonal close-packed, ABAB) from FCC
# (12ABC, face-centered cubic, ABCABC) — both CN=12 but different stacking
# and different eigenvalue spectra. PE.3 (BMG forms by mixing INCOMPATIBLE
# eigenvalue families) requires HCP and FCC to count as DISTINCT families,
# not lumped under "FCC".
ARCHETYPE_INFO = {
    "12AB":   {"family": "HCP",     "n_eigen": 7, "dim": 6},  # ABAB stacking
    "12ABC":  {"family": "FCC",     "n_eigen": 5, "dim": 6},  # ABCABC stacking
    "8open":  {"family": "BCC",     "n_eigen": 9, "dim": 4},
    "4tet":   {"family": "Diamond", "n_eigen": 1, "dim": 3},
    "rhombo": {"family": "A7",      "n_eigen": 6, "dim": 5},
    "ortho":  {"family": "Ortho",   "n_eigen": 7, "dim": 5},
    "6layer": {"family": "Layered", "n_eigen": 6, "dim": 5},
    "complex":{"family": "Complex", "n_eigen": 8, "dim": 4},
    "SC":     {"family": "SC",      "n_eigen": 6, "dim": 4},
    "mol":    {"family": "Molecular","n_eigen": 0, "dim": 2},
}

# Magic numbers (nuclear shell, [[project_magic_numbers_dimensional_confirmation]])
MAGIC = [2, 8, 20, 28, 50, 82, 126]

# Frank-Kasper / Mackay / 600-cell-approximant signature elements
# Source: project_overtone_amplification_signal, geometric-library/data/master.json
# These are elements that show up in 600-cell approximants, Mackay clusters,
# or {2,3,5} icosahedral-SRO BMG cores.
FK_SIGNATURE = {
    # Strong Frank-Kasper / icosahedral participants
    "Zr": 1.0, "Ti": 0.8, "Cu": 0.7, "Pd": 0.9, "Ni": 0.7, "Au": 0.8,
    "Al": 0.6, "Mg": 0.6, "Y": 0.8, "Be": 0.5,
    "Pt": 0.8, "Ag": 0.5, "Hf": 0.6,
    # Metalloid/non-metal frustration sources (favor amorphous via small-atom packing)
    "P": 0.9, "B": 0.8, "Si": 0.7, "C": 0.4,
    # Other transition metals with FK literature
    "Fe": 0.5, "Cr": 0.4, "Co": 0.5, "Mn": 0.4,
    # Soft metals / late additives
    "Sn": 0.3, "Zn": 0.3, "Ga": 0.4, "In": 0.3,
    # Alkaline earth biocompat
    "Ca": 0.5,
}

METALLOIDS = {"B", "Si", "P", "C", "Ge", "As", "Sb", "Te"}
SMALL_ATOMS = {"B", "Be", "C", "Si"}

# ---------------------------------------------------------------------------
# Compositions (from prompt)
# ---------------------------------------------------------------------------
ESTABLISHED = [
    ("Vitreloy-1",        {"Zr":41.2, "Ti":13.8, "Cu":12.5, "Ni":10, "Be":22.5}),
    ("Pd40Ni40P20",       {"Pd":40, "Ni":40, "P":20}),
    ("Cu64Zr36",          {"Cu":64, "Zr":36}),
    ("Fe78Si9B13",        {"Fe":78, "Si":9, "B":13}),
    ("Mg65Cu25Y10",       {"Mg":65, "Cu":25, "Y":10}),
    ("Au55Ag25Cu20",      {"Au":55, "Ag":25, "Cu":20}),
    ("Pt60Cu20P20",       {"Pt":60, "Cu":20, "P":20}),
]

HYPOTHETICAL = [
    ("Cu50Zr40Si10",         {"Cu":50, "Zr":40, "Si":10}),
    ("Cu50Zr40B10",          {"Cu":50, "Zr":40, "B":10}),
    ("Ti50Cu30Ni10Si10",     {"Ti":50, "Cu":30, "Ni":10, "Si":10}),
    ("Cu40Zr40Au20",         {"Cu":40, "Zr":40, "Au":20}),
    ("Pd30Ni30P20Si20",      {"Pd":30, "Ni":30, "P":20, "Si":20}),
    ("Fe60Cr20B10C10",       {"Fe":60, "Cr":20, "B":10, "C":10}),
    ("Ti50Zr25Cu20Be5",      {"Ti":50, "Zr":25, "Cu":20, "Be":5}),
    ("Zn50Mg25Ca15Al10",     {"Zn":50, "Mg":25, "Ca":15, "Al":10}),
    ("Pd40Cu20Ni20P10Si10",  {"Pd":40, "Cu":20, "Ni":20, "P":10, "Si":10}),
    ("Ti60Cu20Ni10Sn10",     {"Ti":60, "Cu":20, "Ni":10, "Sn":10}),
]

ALL_COMPOSITIONS = [(n, c, "established") for (n, c) in ESTABLISHED] + \
                   [(n, c, "hypothetical") for (n, c) in HYPOTHETICAL]


# ---------------------------------------------------------------------------
# Per-element cipher read
# ---------------------------------------------------------------------------
def cipher_element_read(sym):
    """Return per-element cipher v12 reading.

    Each scalar is traceable back to the v12 terrain function output
    (compton_d, topo_factor, perspective) — no summary statistic.
    """
    Z = Z_OF[sym]
    mass = MASS[sym]
    archetype = KNOWN.get(Z, "?")
    info = ARCHETYPE_INFO.get(archetype, {"family": "?", "n_eigen": 0, "dim": 0})
    cn = KNOWN_ANGLES.get(archetype, {}).get("cn", 0)

    # Run the v12 perspective placement to confirm we're hitting the
    # correct dim_perspective branch (and to harvest the topo factor).
    if cn >= 2:
        positions, topo, perspective = fill_cluster_perspective(mass, cn)
        cipher_angles, mean_angle = measure_bond_angles(positions)
        unique_angles = sorted(set(round(a, 0) for a in cipher_angles))
    else:
        topo = topo_factor(compton_d(mass))
        perspective = "n/a"
        unique_angles = []
        mean_angle = 0

    d_eff = compton_d(mass)
    pitch = pitch_angle(d_eff)

    # Magic-number proximity (within ±2 of any magic number)
    magic_dist = min(abs(Z - m) for m in MAGIC)
    is_magic_adjacent = magic_dist <= 2

    # Frank-Kasper undertone score
    fk_score = FK_SIGNATURE.get(sym, 0.0)

    return {
        "sym": sym, "Z": Z, "mass": mass,
        "archetype": archetype,
        "family": info["family"],
        "n_eigen": info["n_eigen"],
        "dim_band": info["dim"],
        "cn": cn,
        "perspective": perspective,
        "topo": round(topo, 3),
        "d_eff": round(d_eff, 3),
        "pitch_angle": round(pitch, 2),
        "cipher_angles": unique_angles,
        "fk_undertone": fk_score,
        "magic_dist": magic_dist,
        "magic_adjacent": is_magic_adjacent,
        "is_metalloid": sym in METALLOIDS,
        "is_small_atom": sym in SMALL_ATOMS,
    }


# ---------------------------------------------------------------------------
# Composition aggregate metrics
# ---------------------------------------------------------------------------
def composition_metrics(name, mole_pct):
    """Compute aggregate metrics for one composition."""
    elem_reads = {sym: cipher_element_read(sym) for sym in mole_pct}
    total = sum(mole_pct.values())
    if abs(total - 100.0) > 0.5:
        # Normalize (allow rounding tolerance)
        mole_pct = {sym: 100.0 * pct / total for sym, pct in mole_pct.items()}

    # 1. Atomic-radius spread (Inoue criterion). Mole-weighted.
    radii = [COV_RADIUS[sym] for sym in mole_pct]
    weights = [mole_pct[sym]/100.0 for sym in mole_pct]
    r_mean = sum(r*w for r, w in zip(radii, weights))
    r_max, r_min = max(radii), min(radii)
    radius_spread = (r_max - r_min) / r_mean

    # 2. {2,3,5} Frank-Kasper undertone — mole-weighted sum
    fk_undertone_score = sum(elem_reads[sym]["fk_undertone"] * mole_pct[sym] / 100.0
                              for sym in mole_pct)

    # 3. Dimensional spread — count of distinct non-zero dim bands
    dim_bands_present = set()
    for sym in mole_pct:
        d = elem_reads[sym]["dim_band"]
        if d > 0:
            dim_bands_present.add(d)
    dim_spread = len(dim_bands_present)

    # 4. Archetype diversity — distinct cipher archetypes (excluding "?")
    archetypes = set()
    for sym in mole_pct:
        a = elem_reads[sym]["archetype"]
        if a not in ("?", "mol") or elem_reads[sym]["family"] != "?":
            archetypes.add(a)
    archetype_diversity = len(archetypes)

    # 5. Eigenvalue-family mix (PE.3) — count of distinct families
    families = set()
    for sym in mole_pct:
        f = elem_reads[sym]["family"]
        if f not in ("?",):
            families.add(f)
    eigenvalue_mix = len(families)

    # 6. Concentration penalty — penalize if largest mole-fraction > 60%
    max_pct = max(mole_pct.values())
    concentration_penalty = max(0.0, (max_pct - 60.0) / 40.0)  # 0 at 60%, 1 at 100%

    # 7. Metalloid bonus
    metalloid_count = sum(1 for sym in mole_pct if elem_reads[sym]["is_metalloid"])
    metalloid_bonus = min(metalloid_count, 2) / 2.0  # cap at 2 metalloids

    # 8. Small-atom bonus
    small_atom_count = sum(1 for sym in mole_pct if elem_reads[sym]["is_small_atom"])
    small_atom_bonus = min(small_atom_count, 1) / 1.0  # at least one small atom

    # 9. Magic-number adjacent fraction (mole-weighted)
    magic_frac = sum(mole_pct[sym]/100.0 for sym in mole_pct
                     if elem_reads[sym]["magic_adjacent"])

    # GFA Score — weighted sum
    gfa_score = (
        WEIGHTS["radius_spread"]         * radius_spread +
        WEIGHTS["fk_undertone"]          * fk_undertone_score +
        WEIGHTS["dim_spread"]            * dim_spread +
        WEIGHTS["archetype_diversity"]   * archetype_diversity +
        WEIGHTS["eigenvalue_mix"]        * eigenvalue_mix +
        WEIGHTS["concentration_penalty"] * concentration_penalty +
        WEIGHTS["metalloid_bonus"]       * metalloid_bonus +
        WEIGHTS["small_atom_bonus"]      * small_atom_bonus
    )

    return {
        "name": name,
        "mole_pct": mole_pct,
        "elem_reads": elem_reads,
        "metrics": {
            "radius_spread": round(radius_spread, 4),
            "fk_undertone_score": round(fk_undertone_score, 4),
            "dim_bands_present": sorted(dim_bands_present),
            "dim_spread": dim_spread,
            "archetypes": sorted(archetypes),
            "archetype_diversity": archetype_diversity,
            "families": sorted(families),
            "eigenvalue_mix": eigenvalue_mix,
            "max_pct": max_pct,
            "concentration_penalty": round(concentration_penalty, 4),
            "metalloid_count": metalloid_count,
            "metalloid_bonus": round(metalloid_bonus, 2),
            "small_atom_count": small_atom_count,
            "small_atom_bonus": round(small_atom_bonus, 2),
            "magic_adjacent_frac": round(magic_frac, 3),
        },
        "gfa_score": round(gfa_score, 3),
    }


# ---------------------------------------------------------------------------
# Run the screen
# ---------------------------------------------------------------------------
def main():
    print("=" * 100)
    print("  CIPHER v12 BMG PRE-SCREEN — GWC composite chamber")
    print(f"  Engine: {CIPHER_DIR}/cipher_v12_perspective.py")
    print(f"  WEIGHTS (locked): {WEIGHTS}")
    print("=" * 100)

    results = []
    for (name, mole_pct, kind) in ALL_COMPOSITIONS:
        r = composition_metrics(name, mole_pct)
        r["kind"] = kind
        results.append(r)

    # Rank by GFA score
    results.sort(key=lambda x: -x["gfa_score"])

    print("\n  RANKED RESULTS (high score = predicted-favorable amorphous formation):\n")
    print(f"  {'Rank':>4s} {'Score':>7s}  {'Type':>11s}  {'Composition':<24s} "
          f"{'rΔ/r̄':>6s} {'FK':>5s} {'D#':>3s} {'A#':>3s} {'F#':>3s} {'M':>3s} {'sm':>3s}")
    print(f"  {'-'*4} {'-'*7}  {'-'*11}  {'-'*24} {'-'*6} {'-'*5} {'-'*3} {'-'*3} {'-'*3} {'-'*3} {'-'*3}")
    for i, r in enumerate(results, 1):
        m = r["metrics"]
        print(f"  {i:>4d} {r['gfa_score']:>7.3f}  {r['kind']:>11s}  {r['name']:<24s} "
              f"{m['radius_spread']:>6.3f} {m['fk_undertone_score']:>5.2f} "
              f"{m['dim_spread']:>3d} {m['archetype_diversity']:>3d} {m['eigenvalue_mix']:>3d} "
              f"{m['metalloid_count']:>3d} {m['small_atom_count']:>3d}")

    # Per-composition detail
    print("\n" + "=" * 100)
    print("  PER-COMPOSITION DETAIL (cipher reads traceable to element-Z)")
    print("=" * 100)
    for r in results:
        print(f"\n  ## {r['name']}  [{r['kind']}]  GFA score = {r['gfa_score']}")
        print(f"     Mole pct: {r['mole_pct']}")
        print(f"     Metrics:  {r['metrics']}")
        print(f"     Per-element cipher read:")
        for sym, e in r["elem_reads"].items():
            mp = r['mole_pct'][sym]
            print(f"       {sym:>3s} (Z={e['Z']:>3d}, {mp:>5.1f}%): "
                  f"arch={e['archetype']:>7s} fam={e['family']:>9s} dim={e['dim_band']}D "
                  f"CN={e['cn']:>2d} persp={e['perspective']:>3s} "
                  f"FK={e['fk_undertone']:.1f} "
                  f"magicΔ={e['magic_dist']} "
                  f"angles={e['cipher_angles']}")

    # Validation check
    print("\n" + "=" * 100)
    print("  VALIDATION CHECK")
    print("=" * 100)
    est_indices = [i for i, r in enumerate(results, 1) if r["kind"] == "established"]
    est_scores = [r["gfa_score"] for r in results if r["kind"] == "established"]
    hyp_scores = [r["gfa_score"] for r in results if r["kind"] == "hypothetical"]
    n_total = len(results)
    upper_half = n_total // 2
    est_in_upper = sum(1 for i in est_indices if i <= upper_half)
    print(f"  Total compositions: {n_total}, upper-half cutoff: rank {upper_half}")
    print(f"  Established BMGs in upper half: {est_in_upper}/{len(est_indices)}")
    print(f"  Established score range: {min(est_scores):.3f} – {max(est_scores):.3f}")
    print(f"  Hypothetical score range: {min(hyp_scores):.3f} – {max(hyp_scores):.3f}")

    # Specifically flag Vitreloy-1 (the gold-standard BMG)
    for i, r in enumerate(results, 1):
        if r["name"] == "Vitreloy-1":
            print(f"  Vitreloy-1 rank: {i}/{n_total} (score {r['gfa_score']})")
            break

    # Hypothetical compositions above the lowest established
    min_est_score = min(est_scores)
    standout_hyps = [r for r in results
                     if r["kind"] == "hypothetical" and r["gfa_score"] > min_est_score]
    print(f"\n  Hypothetical compositions scoring ABOVE lowest established "
          f"({min_est_score:.3f}):")
    for r in standout_hyps:
        rk = next(i for i, x in enumerate(results, 1) if x["name"] == r["name"])
        print(f"    rank {rk:>2d}: {r['name']:<24s} score {r['gfa_score']:.3f}")

    # Save full result for the finding doc
    out_path = "/tmp/bmg_prescreen/bmg_screen_results.json"
    with open(out_path, "w") as f:
        json.dump({
            "weights": WEIGHTS,
            "results": results,
            "validation": {
                "n_total": n_total,
                "established_in_upper_half": est_in_upper,
                "established_count": len(est_indices),
                "established_score_range": [min(est_scores), max(est_scores)],
                "hypothetical_score_range": [min(hyp_scores), max(hyp_scores)],
            }
        }, f, indent=2, default=str)
    print(f"\n  Saved: {out_path}")


if __name__ == "__main__":
    main()
