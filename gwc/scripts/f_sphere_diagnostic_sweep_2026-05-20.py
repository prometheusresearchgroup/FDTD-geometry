"""F-SPHERE diagnostic sweep — three sphere-sizing models, parameter scan, per-element singleton scoring + three-atom visualization.

NOT a pre-registered test. Diagnostic exploration per user 2026-05-20:
"let the data state which model emerges; we can create the two models and
test against bonding valence."

Three sphere-sizing rules:
  Fixed:   R(d) = R0
  ModelA:  R(d) = R0 * exp(+d/D)   (local-coherence-limited; deep = bigger sphere)
  ModelB:  R(d) = R0 * exp(-d/D)   (global-bandwidth-limited; deep = smaller sphere)

Depth d per electron: d = (max_rung_in_element - electron_rung).
  Surface electrons (outermost shell) have d=0.
  Deepest electrons (innermost shell) have d = max_rung_in_element.

Scoring: per-element singleton count (degree-0 in full per-electron overlap graph)
vs expected bonding valence by periodic-table group.
  s/p-block ground-state bonding valence: G1=1, G2=2, G13=3, G14=4,
  G15=3, G16=2, G17=1, G18=0.
  d/f-block excluded from scoring (variable multi-valent chemistry; out of scope).

Edge rule with variable sphere sizes: edge (i,j) if ||p_i - p_j|| <= r_i + r_j.

Output:
  analyses/f_sphere_diagnostic_sweep_2026-05-20/
    sweep_results.csv          (one row per (model, R0, D) config)
    best_configs.json          (best per-model + global)
    score_landscape.png        (heatmap-style chart of scoring by model + params)
    three_atoms_rendering.png  (H/C/Cu under each model's best params)
    run.log
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
from _v13_common import (  # noqa: E402
    K_NACCI_LADDER,
    all_elements_v13,
    canonical_pts,
    LIBRARY,
    apply_library_theme,
    SUBSHELL_COLORS,
)

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "f_sphere_diagnostic_sweep_2026-05-20"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Sweep grid
R0_VALUES = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0]
D_VALUES = [1.0, 2.0, 3.0, 5.0, 8.0]

# Expected bonding valence by group (s/p-block).  d/f excluded from scoring.
EXPECTED_VALENCE_BY_GROUP = {
    1: 1, 2: 2,
    13: 3, 14: 4, 15: 3, 16: 2, 17: 1, 18: 0,
}

# Three demo atoms for rendering — span depth range.
DEMO_ATOMS = [1, 6, 29]  # H, C, Cu


# ---------------------------------------------------------------------------
# Per-electron position + depth extraction
# ---------------------------------------------------------------------------

def extract_positions_with_depth(el):
    """Returns (positions array N x 3, depths array N).

    Depth d = max_rung_in_element - electron_rung.
    Surface electrons have d=0; deepest have d=max_rung.
    """
    rung_indices = []
    points = []
    for sh in el.shells:
        rung_idx = min(sh.K_ladder_position, len(K_NACCI_LADDER) - 1)
        r_rung = float(K_NACCI_LADDER[rung_idx])
        pts = canonical_pts(sh.occupancy, r=r_rung)
        if pts.size:
            points.append(pts)
            rung_indices.extend([rung_idx] * sh.occupancy)
    if not points:
        return np.empty((0, 3)), np.empty(0)
    positions = np.vstack(points)
    rung_arr = np.array(rung_indices)
    max_rung = rung_arr.max()
    depths = max_rung - rung_arr
    return positions, depths


# ---------------------------------------------------------------------------
# Sphere-size models
# ---------------------------------------------------------------------------

def sphere_radii_fixed(depths, R0, D=None):
    return np.full(len(depths), R0, dtype=float)


def sphere_radii_modelA(depths, R0, D):
    return R0 * np.exp(depths / D)


def sphere_radii_modelB(depths, R0, D):
    return R0 * np.exp(-depths / D)


MODELS = {
    "Fixed":  sphere_radii_fixed,
    "ModelA": sphere_radii_modelA,
    "ModelB": sphere_radii_modelB,
}


# ---------------------------------------------------------------------------
# Overlap graph + singletons
# ---------------------------------------------------------------------------

def build_overlap_graph_variable(positions, radii):
    """Edge (i,j) if ||p_i - p_j|| <= r_i + r_j."""
    n = len(positions)
    if n < 2:
        return np.zeros((n, n), dtype=bool)
    diff = positions[:, None, :] - positions[None, :, :]
    dist = np.linalg.norm(diff, axis=-1)
    r_sum = radii[:, None] + radii[None, :]
    adj = (dist <= r_sum) & ~np.eye(n, dtype=bool)
    return adj


def count_singletons(adj):
    if len(adj) == 0:
        return 0
    degrees = adj.sum(axis=1)
    return int((degrees == 0).sum())


# ---------------------------------------------------------------------------
# Sweep
# ---------------------------------------------------------------------------

def sweep_models(elements_data):
    """elements_data: list of dicts with Z, symbol, group, block, positions, depths."""
    rows = []
    # s/p-block elements for scoring
    scoring_elements = [e for e in elements_data if e["group"] in EXPECTED_VALENCE_BY_GROUP]

    for model_name, model_fn in MODELS.items():
        D_grid = D_VALUES if model_name != "Fixed" else [None]
        for R0 in R0_VALUES:
            for D in D_grid:
                # Per-element singleton counts
                singletons_by_z = {}
                for e in elements_data:
                    radii = model_fn(e["depths"], R0, D)
                    adj = build_overlap_graph_variable(e["positions"], radii)
                    singletons_by_z[e["Z"]] = count_singletons(adj)

                # Score on s/p-block
                errors = []
                for e in scoring_elements:
                    expected = EXPECTED_VALENCE_BY_GROUP[e["group"]]
                    actual = singletons_by_z[e["Z"]]
                    errors.append(abs(actual - expected))
                median_err = float(np.median(errors)) if errors else float("nan")
                mean_err = float(np.mean(errors)) if errors else float("nan")
                exact_match = float(sum(1 for er in errors if er == 0) / len(errors))
                rows.append({
                    "model": model_name,
                    "R0": R0,
                    "D": D if D is not None else 0.0,
                    "median_abs_error": median_err,
                    "mean_abs_error": mean_err,
                    "frac_exact_match": exact_match,
                    "n_scored": len(errors),
                })
    return pd.DataFrame(rows), singletons_by_z  # last singletons_by_z is just last config


# ---------------------------------------------------------------------------
# Three-atom rendering
# ---------------------------------------------------------------------------

def render_three_atoms(elements_by_z, best_configs, output_path):
    """3x3 grid: 3 atoms (rows) x 3 models (cols) at each model's best params."""
    fig = plt.figure(figsize=(15, 14), facecolor=LIBRARY["bg"])
    nrows, ncols = 3, 3
    atom_indices = [DEMO_ATOMS[i] for i in range(nrows)]

    for row, Z in enumerate(atom_indices):
        e = elements_by_z[Z]
        for col, (model_name, model_fn) in enumerate(MODELS.items()):
            best = best_configs[model_name]
            R0 = best["R0"]
            D = best["D"] if best["D"] != 0 else None
            radii = model_fn(e["depths"], R0, D)
            adj = build_overlap_graph_variable(e["positions"], radii)
            n_singletons = count_singletons(adj)

            ax = fig.add_subplot(nrows, ncols, row * ncols + col + 1, projection="3d")
            ax.set_facecolor(LIBRARY["bg"])

            # Draw spheres as wireframes
            for i, (p, r) in enumerate(zip(e["positions"], radii)):
                degree = adj[i].sum()
                # color singletons in accent red, otherwise dim blue
                if degree == 0:
                    color = LIBRARY["accent"]
                    alpha = 0.55
                else:
                    color = LIBRARY["blue_light"]
                    alpha = 0.18
                draw_sphere_wireframe(ax, p, r, color=color, alpha=alpha)
                ax.scatter([p[0]], [p[1]], [p[2]], c=color, s=18,
                           edgecolors=LIBRARY["text"], linewidths=0.4)

            # Draw nucleus at origin
            ax.scatter([0], [0], [0], c=LIBRARY["accent"], s=80, marker="*",
                       edgecolors=LIBRARY["text"], linewidths=0.5)

            # Bicone outline (light, for context)
            draw_bicone_outline(ax, max_radius=max(e["positions"].max() * 1.1, 1.0))

            sym = e["symbol"]
            ax.set_title(f"{sym} (Z={Z}) — {model_name}\n"
                         f"R0={R0:.2f} D={best['D']:.1f} singletons={n_singletons}",
                         color=LIBRARY["text"], fontsize=10)
            ax.set_axis_off()
            # Equal aspect
            max_extent = max(e["positions"].max() if len(e["positions"]) else 1.0,
                             radii.max() + e["positions"].max() if len(e["positions"]) else 1.0)
            ax.set_xlim(-max_extent, max_extent)
            ax.set_ylim(-max_extent, max_extent)
            ax.set_zlim(-max_extent, max_extent)
            try:
                ax.set_box_aspect((1, 1, 1))
            except Exception:
                pass

    fig.suptitle("F-SPHERE diagnostic — three atoms × three sphere-sizing models\n"
                 "(red = singleton  /  blue = bonded internally)",
                 color=LIBRARY["text"], fontsize=12, y=0.995)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=LIBRARY["bg"])
    plt.close(fig)


def draw_sphere_wireframe(ax, center, radius, color, alpha=0.2, n=10):
    u = np.linspace(0, 2 * np.pi, n)
    v = np.linspace(0, np.pi, n)
    x = center[0] + radius * np.outer(np.cos(u), np.sin(v))
    y = center[1] + radius * np.outer(np.sin(u), np.sin(v))
    z = center[2] + radius * np.outer(np.ones_like(u), np.cos(v))
    ax.plot_wireframe(x, y, z, color=color, alpha=alpha, linewidth=0.4)


def draw_bicone_outline(ax, max_radius=10.0):
    # Draw the bicone as two cones tip-to-tip at origin (nucleus at center).
    # For schematic only — light edge lines.
    z_range = np.array([-max_radius, max_radius])
    theta = np.linspace(0, 2 * np.pi, 24)
    for z_apex in [-max_radius, max_radius]:
        # cone from apex at (0,0,z_apex) widening toward z=0 with base radius ~max_radius
        for ang in [0, np.pi / 3, 2 * np.pi / 3, np.pi, 4 * np.pi / 3, 5 * np.pi / 3]:
            r_at_apex = 0
            r_at_base = max_radius
            xs = [r_at_apex * np.cos(ang), r_at_base * np.cos(ang)]
            ys = [r_at_apex * np.sin(ang), r_at_base * np.sin(ang)]
            zs = [z_apex, 0]
            ax.plot(xs, ys, zs, color=LIBRARY["border_light"],
                    alpha=0.35, linewidth=0.5)


# ---------------------------------------------------------------------------
# Score landscape chart
# ---------------------------------------------------------------------------

def render_score_landscape(df, output_path):
    apply_library_theme()
    fig, axes = plt.subplots(1, 3, figsize=(15, 5), facecolor=LIBRARY["bg"])

    for ax, model in zip(axes, ["Fixed", "ModelA", "ModelB"]):
        sub = df[df["model"] == model]
        if model == "Fixed":
            # 1D: median_err vs R0
            ax.plot(sub["R0"], sub["median_abs_error"], color=LIBRARY["accent"],
                    marker="o", linewidth=1.2, label="median |error|")
            ax.plot(sub["R0"], sub["mean_abs_error"], color=LIBRARY["blue_light"],
                    marker="s", linewidth=0.9, label="mean |error|")
            ax.plot(sub["R0"], 1 - sub["frac_exact_match"], color=LIBRARY["gold"],
                    marker="^", linewidth=0.9, label="1 − frac_exact_match")
            ax.set_xlabel("R0 (cipher units)")
            ax.set_ylabel("error  (lower=better)")
            ax.legend(loc="best", frameon=False, fontsize=8)
        else:
            # 2D heatmap: median_err over R0 × D
            pivot = sub.pivot(index="D", columns="R0", values="median_abs_error")
            im = ax.imshow(pivot.values, aspect="auto", origin="lower",
                           cmap="viridis_r")
            ax.set_xticks(range(len(pivot.columns)))
            ax.set_xticklabels([f"{v:.1f}" for v in pivot.columns])
            ax.set_yticks(range(len(pivot.index)))
            ax.set_yticklabels([f"{v:.0f}" for v in pivot.index])
            ax.set_xlabel("R0")
            ax.set_ylabel("D")
            fig.colorbar(im, ax=ax, label="median |error|", shrink=0.85)
        ax.set_title(f"{model}", color=LIBRARY["text"])

    fig.suptitle("F-SPHERE diagnostic — score landscape (s/p-block valence match)",
                 color=LIBRARY["text"], fontsize=12)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=LIBRARY["bg"])
    plt.close(fig)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    t0 = time.time()
    log = []

    def L(msg):
        line = f"[{time.time() - t0:7.2f}s] {msg}"
        log.append(line)
        print(line)

    L("F-SPHERE diagnostic sweep starting")
    L(f"  Models: {list(MODELS.keys())}")
    L(f"  R0 grid: {R0_VALUES}")
    L(f"  D grid: {D_VALUES} (Fixed model uses no D)")
    L(f"  Depth: per-electron d = (element_max_rung - electron_rung)")
    L(f"  Edge rule: ||p_i - p_j|| <= r_i + r_j (per-electron radii)")
    L(f"  Scoring: s/p-block elements only, expected valence by group")
    L("")

    # Group memberships (s/p-block only).  Use periodictable-like assignment.
    # For each Z 1-86 main-group elements; we'll get group from summary.json.
    elements_data = []
    elements_by_z = {}
    for el in all_elements_v13():
        if el.Z > 92:
            continue
        positions, depths = extract_positions_with_depth(el)
        if len(positions) < 1:
            continue
        # Get group from summary.json
        summary_path = el.folder / "summary.json"
        group = None
        try:
            data = json.loads(summary_path.read_text())
            group = data.get("group")
        except Exception:
            pass
        e = {
            "Z": el.Z,
            "symbol": el.symbol,
            "block": el.block,
            "group": group,
            "positions": positions,
            "depths": depths,
            "max_depth": int(depths.max()) if len(depths) else 0,
        }
        elements_data.append(e)
        elements_by_z[el.Z] = e

    L(f"Loaded {len(elements_data)} elements")
    spblock_n = sum(1 for e in elements_data if e["group"] in EXPECTED_VALENCE_BY_GROUP)
    L(f"  s/p-block scoring corpus: {spblock_n}")
    L(f"  Depth range across corpus: 0..{max(e['max_depth'] for e in elements_data)}")

    # Sweep
    L("Running parameter sweep...")
    df, _ = sweep_models(elements_data)
    df = df.sort_values("median_abs_error")
    df.to_csv(OUTPUT_DIR / "sweep_results.csv", index=False)
    L(f"  Sweep: {len(df)} configurations evaluated")
    L(f"  Best overall: model={df.iloc[0]['model']}  R0={df.iloc[0]['R0']:.2f}  "
      f"D={df.iloc[0]['D']:.1f}  median_err={df.iloc[0]['median_abs_error']:.3f}  "
      f"frac_exact={df.iloc[0]['frac_exact_match']:.2%}")

    # Best per model
    best_configs = {}
    for model in MODELS:
        sub = df[df["model"] == model].sort_values("median_abs_error")
        b = sub.iloc[0]
        best_configs[model] = {
            "R0": float(b["R0"]),
            "D": float(b["D"]),
            "median_abs_error": float(b["median_abs_error"]),
            "mean_abs_error": float(b["mean_abs_error"]),
            "frac_exact_match": float(b["frac_exact_match"]),
        }
        L(f"  Best {model}: R0={b['R0']:.2f}  D={b['D']:.1f}  "
          f"median_err={b['median_abs_error']:.3f}  "
          f"frac_exact={b['frac_exact_match']:.2%}")

    (OUTPUT_DIR / "best_configs.json").write_text(
        json.dumps(best_configs, indent=2)
    )

    # Score landscape chart
    L("Rendering score landscape...")
    render_score_landscape(df, OUTPUT_DIR / "score_landscape.png")
    L(f"  Wrote: score_landscape.png")

    # Three-atom rendering
    L(f"Rendering three atoms: {DEMO_ATOMS}")
    render_three_atoms(elements_by_z, best_configs, OUTPUT_DIR / "three_atoms_rendering.png")
    L(f"  Wrote: three_atoms_rendering.png")

    # Per-element predicted singletons at best Fixed and best of each model
    L("Computing per-element singletons at each model's best params...")
    per_element_rows = []
    for e in elements_data:
        row = {
            "Z": e["Z"],
            "symbol": e["symbol"],
            "group": e["group"],
            "block": e["block"],
            "n_electrons": len(e["positions"]),
            "max_depth": e["max_depth"],
            "expected_valence": EXPECTED_VALENCE_BY_GROUP.get(e["group"]),
        }
        for model_name, model_fn in MODELS.items():
            best = best_configs[model_name]
            R0 = best["R0"]
            D = best["D"] if best["D"] != 0 else None
            radii = model_fn(e["depths"], R0, D)
            adj = build_overlap_graph_variable(e["positions"], radii)
            row[f"singletons_{model_name}"] = count_singletons(adj)
        per_element_rows.append(row)
    pdf = pd.DataFrame(per_element_rows)
    pdf.to_csv(OUTPUT_DIR / "per_element_singletons_best.csv", index=False)
    L(f"  Wrote: per_element_singletons_best.csv")

    (OUTPUT_DIR / "run.log").write_text("\n".join(log))
    L("Done.")


if __name__ == "__main__":
    main()
