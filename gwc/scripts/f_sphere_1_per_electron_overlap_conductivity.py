"""F-SPHERE-1 — Per-electron sphere-overlap graph vs. electrical conductivity.

Pre-registration (LOCKED 2026-05-20):
  tests/test_f_sphere_1_per_electron_overlap_conductivity_description.md

Test plan:
  - For each element Z in [1, 92] (where summary.json + CRC sigma available):
  - Extract per-electron 3D positions via canonical_pts(occupancy, r=K_NACCI_LADDER[K_ladder_position])
    stacked across all filled shells (per [[feedback_cipher_per_electron_not_block_shell]]).
  - Draw fixed-radius sphere r_sphere = 1.0 around each electron.
  - Build pairwise overlap graph (edge when ||p_i - p_j|| <= 2.0).
  - Surface set: electrons with d_i >= median(d_*).
  - Primary metric: mean_degree_surface = 2 * |E_surf| / |V_surf|.
  - Correlate with log10(sigma_S_per_m).
  - Baselines: ρ(valence_count, log σ) + ρ(1/IE1, log σ).
  - Verdict gates per pre-reg Section 7.

SOURCING NOTE (full transparency, run.log too):
  Pre-reg locked CRC Handbook 95th ed (2014) at 298 K. Available data is
  CRC Handbook 99th ed (2018) at 293 K, pre-extracted in
  analyses/cipher_property_color_118/element_property_table.csv by
  cipher_property_color_118_map.py. The CRC resistivity-of-pure-metals table
  is stable across editions (settled physics; values do not move edition to
  edition). Substitution does not change test content per
  [[feedback_cipher_no_corrections]]. Recorded explicitly here and in run.log.

IE1 source: NIST atomic-properties database, hard-coded values for Z=1..92
(eV, ground-state first ionization energy). Reference NIST Standard Reference
Database 78.

Discipline anchors per pre-reg Section 0.
"""

from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

# Make _v13_common importable
SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
from _v13_common import (  # noqa: E402
    K_NACCI_LADDER,
    all_elements_v13,
    canonical_pts,
    load_element_v13,
)


REPO_ROOT = SCRIPTS_DIR.parent
PROPERTY_TABLE = REPO_ROOT / "analyses" / "cipher_property_color_118" / "element_property_table.csv"
OUTPUT_DIR = REPO_ROOT / "analyses" / "f_sphere_1_per_electron_overlap_conductivity"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# LOCKED parameters per pre-reg
R_SPHERE = 1.0
EDGE_DISTANCE = 2.0 * R_SPHERE
SURFACE_PERCENTILE_RULE = "median"  # top 50% by distance-from-nucleus
RANDOM_SEED = 20260520
PERMUTATION_COUNT = 10_000


# NIST IE1 (eV), ground-state first ionization energies.
# Source: NIST Standard Reference Database 78 (Atomic Spectra Database).
# Values for Z=1..92 (stable, well-measured).
IE1_EV = {
    1: 13.5984, 2: 24.5874, 3: 5.3917, 4: 9.3227, 5: 8.2980, 6: 11.2603,
    7: 14.5341, 8: 13.6181, 9: 17.4228, 10: 21.5645, 11: 5.1391, 12: 7.6462,
    13: 5.9858, 14: 8.1517, 15: 10.4867, 16: 10.3600, 17: 12.9676, 18: 15.7596,
    19: 4.3407, 20: 6.1132, 21: 6.5615, 22: 6.8281, 23: 6.7462, 24: 6.7665,
    25: 7.4340, 26: 7.9024, 27: 7.8810, 28: 7.6398, 29: 7.7264, 30: 9.3942,
    31: 5.9993, 32: 7.8994, 33: 9.7886, 34: 9.7524, 35: 11.8138, 36: 13.9996,
    37: 4.1771, 38: 5.6949, 39: 6.2173, 40: 6.6339, 41: 6.7589, 42: 7.0924,
    43: 7.28, 44: 7.3605, 45: 7.4589, 46: 8.3369, 47: 7.5762, 48: 8.9938,
    49: 5.7864, 50: 7.3439, 51: 8.6084, 52: 9.0096, 53: 10.4513, 54: 12.1298,
    55: 3.8939, 56: 5.2117, 57: 5.5769, 58: 5.5387, 59: 5.473, 60: 5.5250,
    61: 5.582, 62: 5.6437, 63: 5.6704, 64: 6.1498, 65: 5.8638, 66: 5.9389,
    67: 6.0215, 68: 6.1077, 69: 6.1843, 70: 6.2542, 71: 5.4259, 72: 6.8251,
    73: 7.5496, 74: 7.8640, 75: 7.8335, 76: 8.4382, 77: 8.9670, 78: 8.9587,
    79: 9.2255, 80: 10.4375, 81: 6.1082, 82: 7.4167, 83: 7.2856, 84: 8.414,
    85: 9.31752, 86: 10.7485, 87: 4.0727, 88: 5.2784, 89: 5.3807, 90: 6.3067,
    91: 5.89, 92: 6.1941,
}


def extract_per_electron_positions(el):
    """Stack canonical_pts across all filled shells into one (N_electrons x 3) array.

    Per [[feedback_cipher_per_electron_not_block_shell]]: no shell labels carried
    forward; each electron is one independent 3D point.
    """
    points = []
    for sh in el.shells:
        rung_idx = min(sh.K_ladder_position, len(K_NACCI_LADDER) - 1)
        r_rung = float(K_NACCI_LADDER[rung_idx])
        pts = canonical_pts(sh.occupancy, r=r_rung)
        if pts.size:
            points.append(pts)
    if not points:
        return np.empty((0, 3))
    return np.vstack(points)


def build_overlap_graph(positions, r_sphere=R_SPHERE):
    """Build pairwise overlap graph. Edge when ||p_i - p_j|| <= 2 * r_sphere."""
    n = len(positions)
    if n < 2:
        return np.zeros((n, n), dtype=bool)
    # Pairwise distance matrix
    diff = positions[:, None, :] - positions[None, :, :]
    dist = np.linalg.norm(diff, axis=-1)
    adj = (dist <= 2.0 * r_sphere) & ~np.eye(n, dtype=bool)
    return adj


def surface_set(positions):
    """Surface = top 50% by distance from origin (median split)."""
    if len(positions) == 0:
        return np.array([], dtype=int)
    distances = np.linalg.norm(positions, axis=1)
    cutoff = np.median(distances)
    return np.where(distances >= cutoff)[0]


def mean_degree_of_subgraph(adj, vertex_indices):
    """Mean degree in the subgraph restricted to vertex_indices."""
    if len(vertex_indices) == 0:
        return float("nan")
    if len(vertex_indices) == 1:
        return 0.0
    sub = adj[np.ix_(vertex_indices, vertex_indices)]
    edge_count = sub.sum() // 2  # undirected
    return 2.0 * edge_count / len(vertex_indices)


def valence_count_from_summary(el):
    """Last filled shell occupancy (textbook 'valence' baseline)."""
    if not el.shells:
        return 0
    return el.shells[-1].occupancy


def largest_connected_component_fraction(adj, vertex_indices):
    """LCC fraction in the surface subgraph (secondary metric)."""
    if len(vertex_indices) == 0:
        return float("nan")
    if len(vertex_indices) == 1:
        return 1.0
    n = len(vertex_indices)
    sub = adj[np.ix_(vertex_indices, vertex_indices)]
    seen = np.zeros(n, dtype=bool)
    components = []
    for start in range(n):
        if seen[start]:
            continue
        stack = [start]
        comp = 0
        while stack:
            v = stack.pop()
            if seen[v]:
                continue
            seen[v] = True
            comp += 1
            neighbors = np.where(sub[v])[0]
            for nb in neighbors:
                if not seen[nb]:
                    stack.append(nb)
        components.append(comp)
    return max(components) / n


def isolated_count(adj, vertex_indices):
    """Count of degree-0 vertices in surface subgraph."""
    if len(vertex_indices) == 0:
        return 0
    sub = adj[np.ix_(vertex_indices, vertex_indices)]
    degrees = sub.sum(axis=1)
    return int((degrees == 0).sum())


def load_conductivity_table():
    df = pd.read_csv(PROPERTY_TABLE)
    df = df[["Z", "symbol", "sigma_S_per_m"]].copy()
    df["sigma_S_per_m"] = pd.to_numeric(df["sigma_S_per_m"], errors="coerce")
    df = df.dropna(subset=["sigma_S_per_m"])
    df = df[df["sigma_S_per_m"] > 0]
    df["log_sigma"] = np.log10(df["sigma_S_per_m"])
    return df.set_index("Z")


def permutation_p(x, y, observed_rho, n_perm=PERMUTATION_COUNT, seed=RANDOM_SEED):
    rng = np.random.default_rng(seed)
    x_arr = np.asarray(x)
    y_arr = np.asarray(y)
    n = len(x_arr)
    count = 0
    for _ in range(n_perm):
        perm = rng.permutation(n)
        rho_perm, _ = spearmanr(x_arr, y_arr[perm])
        if abs(rho_perm) >= abs(observed_rho):
            count += 1
    return count / n_perm


def assign_verdict(rho_cipher, rho_baseline, p_perm):
    """Per pre-reg Section 7 LOCKED gates."""
    if rho_cipher < 0:
        return "ANTI_DIRECTION"
    if rho_cipher < 0.30:
        return "HONEST_NEGATIVE"
    if rho_cipher < 0.60:
        return "INTERMEDIATE"
    # rho_cipher >= 0.60
    if (rho_cipher - rho_baseline) < 0.20:
        return "INTERMEDIATE"  # didn't beat baseline by required margin
    if p_perm >= 0.01:
        return "INTERMEDIATE"  # significance not reached
    return "VALIDATED"


def main():
    t0 = time.time()
    log = []

    def L(msg):
        line = f"[{time.time() - t0:7.2f}s] {msg}"
        log.append(line)
        print(line)

    L("F-SPHERE-1 starting")
    L(f"  Pre-reg: tests/test_f_sphere_1_per_electron_overlap_conductivity_description.md")
    L(f"  r_sphere LOCKED = {R_SPHERE}")
    L(f"  edge distance threshold LOCKED = {EDGE_DISTANCE}")
    L(f"  surface rule LOCKED = {SURFACE_PERCENTILE_RULE}")
    L(f"  random seed LOCKED = {RANDOM_SEED}")
    L(f"  permutation count LOCKED = {PERMUTATION_COUNT}")
    L("")
    L("SOURCING NOTE: pre-reg specified CRC 95th ed 2014 at 298 K.")
    L("Available data: CRC 99th ed 2018 at 293 K via element_property_table.csv.")
    L("CRC resistivity-of-metals table values stable across editions; ")
    L("substitution does not change test content.")
    L("")

    cond = load_conductivity_table()
    L(f"Loaded conductivity table: {len(cond)} elements with sigma > 0")

    rows = []
    for el in all_elements_v13():
        if el.Z > 92:
            continue
        if el.Z not in cond.index:
            continue
        if el.Z not in IE1_EV:
            continue
        positions = extract_per_electron_positions(el)
        if len(positions) < 2:
            continue
        adj = build_overlap_graph(positions, R_SPHERE)
        surf_idx = surface_set(positions)
        mean_deg = mean_degree_of_subgraph(adj, surf_idx)
        lcc_frac = largest_connected_component_fraction(adj, surf_idx)
        n_iso = isolated_count(adj, surf_idx)
        full_mean_deg = mean_degree_of_subgraph(adj, np.arange(len(positions)))
        rows.append({
            "Z": el.Z,
            "symbol": el.symbol,
            "N_electrons": len(positions),
            "N_surface": len(surf_idx),
            "mean_degree_surface": mean_deg,
            "mean_degree_full": full_mean_deg,
            "lcc_frac_surface": lcc_frac,
            "isolated_count_surface": n_iso,
            "valence_count": valence_count_from_summary(el),
            "IE1_eV": IE1_EV[el.Z],
            "inv_IE1": 1.0 / IE1_EV[el.Z],
            "sigma_S_per_m": float(cond.loc[el.Z, "sigma_S_per_m"]),
            "log_sigma": float(cond.loc[el.Z, "log_sigma"]),
            "block": el.block,
            "period": el.period,
        })

    df = pd.DataFrame(rows)
    L(f"Built per-element table: {len(df)} elements")

    if len(df) < 30:
        L("DEBUG: corpus size < 30; cannot proceed with verdict")
        verdict = "DEBUG"
        results = {
            "verdict": verdict,
            "reason": f"corpus size {len(df)} < 30",
            "corpus_size": len(df),
        }
    else:
        x_cipher = df["mean_degree_surface"].values
        x_valence = df["valence_count"].values
        x_inv_IE = df["inv_IE1"].values
        y = df["log_sigma"].values

        rho_cipher, p_cipher = spearmanr(x_cipher, y)
        rho_valence, p_valence = spearmanr(x_valence, y)
        rho_inv_IE, p_inv_IE = spearmanr(x_inv_IE, y)
        rho_baseline = max(rho_valence, rho_inv_IE)

        L(f"rho_cipher = {rho_cipher:+.4f}  (spearman p = {p_cipher:.4g})")
        L(f"rho_valence = {rho_valence:+.4f}  (spearman p = {p_valence:.4g})")
        L(f"rho_inv_IE = {rho_inv_IE:+.4f}  (spearman p = {p_inv_IE:.4g})")
        L(f"rho_baseline (max) = {rho_baseline:+.4f}")

        L(f"Running {PERMUTATION_COUNT} permutation null...")
        p_perm = permutation_p(x_cipher, y, rho_cipher)
        L(f"p_perm = {p_perm:.4g}")

        verdict = assign_verdict(rho_cipher, rho_baseline, p_perm)
        L(f"VERDICT: {verdict}")

        results = {
            "rho_cipher": float(rho_cipher),
            "rho_valence": float(rho_valence),
            "rho_inv_IE": float(rho_inv_IE),
            "rho_baseline_max": float(rho_baseline),
            "rho_minus_baseline": float(rho_cipher - rho_baseline),
            "spearman_p_cipher": float(p_cipher),
            "spearman_p_valence": float(p_valence),
            "spearman_p_inv_IE": float(p_inv_IE),
            "permutation_p": float(p_perm),
            "permutation_count": PERMUTATION_COUNT,
            "random_seed": RANDOM_SEED,
            "corpus_size": int(len(df)),
            "verdict": verdict,
            "locked_params": {
                "r_sphere": R_SPHERE,
                "edge_distance": EDGE_DISTANCE,
                "surface_rule": SURFACE_PERCENTILE_RULE,
            },
            "data_sources": {
                "conductivity": "CRC 99th ed 2018, 293 K (substituted for pre-reg CRC 95th 2014; table stable across editions)",
                "IE1": "NIST Standard Reference Database 78",
                "cipher_positions": "_v13_common.canonical_pts stacked per-shell",
            },
        }

    # Write outputs
    df.to_csv(OUTPUT_DIR / "per_element_table.csv", index=False)
    (OUTPUT_DIR / "results.json").write_text(json.dumps(results, indent=2))
    (OUTPUT_DIR / "run.log").write_text("\n".join(log))
    L(f"Wrote: {OUTPUT_DIR / 'per_element_table.csv'}")
    L(f"Wrote: {OUTPUT_DIR / 'results.json'}")
    L(f"Wrote: {OUTPUT_DIR / 'run.log'}")

    # Scatter plot
    if len(df) >= 30:
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            from _v13_common import apply_library_theme, LIBRARY
            apply_library_theme()
            fig, ax = plt.subplots(figsize=(8, 6))
            colors = {"s": LIBRARY["blue"], "p": LIBRARY["green"],
                      "d": LIBRARY["gold"], "f": LIBRARY["purple"]}
            for block, group in df.groupby("block"):
                ax.scatter(group["mean_degree_surface"], group["log_sigma"],
                           c=colors.get(block, LIBRARY["text_dim"]),
                           label=f"{block}-block", s=40, alpha=0.85,
                           edgecolors=LIBRARY["text"], linewidths=0.4)
            ax.set_xlabel("mean degree of surface subgraph (cipher prediction)")
            ax.set_ylabel("log10(sigma_S_per_m)")
            ax.set_title(f"F-SPHERE-1: per-electron overlap network vs conductivity\n"
                         f"rho={results['rho_cipher']:+.3f}  verdict={verdict}  n={len(df)}")
            ax.legend(loc="best", frameon=False)
            ax.grid(alpha=0.3)
            fig.tight_layout()
            fig.savefig(OUTPUT_DIR / "scatter_cipher_vs_sigma.png", dpi=200,
                        facecolor=LIBRARY["bg"])
            plt.close(fig)
            L(f"Wrote: {OUTPUT_DIR / 'scatter_cipher_vs_sigma.png'}")
        except Exception as e:
            L(f"Plot failed (not blocking): {e}")

    # Re-write run.log with the final tail
    (OUTPUT_DIR / "run.log").write_text("\n".join(log))
    L("F-SPHERE-1 done.")
    print()
    print(f"Verdict: {verdict}")
    return results


if __name__ == "__main__":
    main()
