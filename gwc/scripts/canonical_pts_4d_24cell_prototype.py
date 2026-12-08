"""4D cipher placement prototype — 24-cell vertices on S³ + stereographic projection.

Per user 2026-05-20: cipher's internal geometry isn't purely 3D.  For elements
in the 4D regime (likely lanthanides/actinides), the structure opens at the
24-cell — the unique self-dual 4D regular polytope with 24 vertices and no 3D
analog.

Topology (see [[cipher-4d-s3-hopf-topology]]):
  - 4D angular space = S³ (the 3-sphere)
  - S³ has irreducible Hopf-fibration toroidal substructure
  - Stereographic projection S³ → ℝ³ makes 4D structure visualizable
  - Linked toroidal rings (Hopf fibers) become visible in projection

The 24-cell vertices:
  All permutations of (±1, ±1, 0, 0) → 24 distinct 4D points
  Normalized to unit S³ by dividing by √2

Stereographic projection from north pole (0, 0, 0, 1):
  proj(x, y, z, w) = (x, y, z) / (1 − w)

Three rendering modes:
  Mode A — Schlegel diagram (stereographic projection wireframe)
  Mode B — Color-coded by 4D depth (w-coordinate)
  Mode C — Hopf-fiber visualization (each vertex as projected fiber circle)
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
from _v13_common import LIBRARY, apply_library_theme  # noqa: E402

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "canonical_pts_4d_24cell"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# 24-cell vertex generation
# ---------------------------------------------------------------------------

def canonical_pts_4d_24cell() -> np.ndarray:
    """Return the 24 vertices of the 24-cell, normalized to unit S³.

    Vertices are all permutations of (±1, ±1, 0, 0) → 24 points.
    Normalized so each has unit 4D norm.
    Returns: (24, 4) ndarray.
    """
    coords = []
    # The 24 vertices: 6 ways to choose which 2 of 4 positions are nonzero,
    # each with 4 sign combinations
    positions = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    for (i, j) in positions:
        for s1 in [-1, +1]:
            for s2 in [-1, +1]:
                v = [0.0, 0.0, 0.0, 0.0]
                v[i] = float(s1)
                v[j] = float(s2)
                coords.append(v)
    coords = np.array(coords)
    # Normalize to unit S³ (each vertex has norm √2 currently)
    coords = coords / math.sqrt(2.0)
    return coords


def canonical_pts_4d_24cell_edges() -> list[tuple[int, int]]:
    """Return the 96 edges of the 24-cell as index pairs.

    Two vertices are connected if their dot product is 1/2 (cos 60°).
    """
    verts = canonical_pts_4d_24cell()
    edges = []
    for i in range(len(verts)):
        for j in range(i + 1, len(verts)):
            dp = np.dot(verts[i], verts[j])
            # Adjacent vertices have dot product 1/2 (since |v|² = 1)
            if abs(dp - 0.5) < 1e-9:
                edges.append((i, j))
    return edges


# ---------------------------------------------------------------------------
# Stereographic projection S³ → ℝ³
# ---------------------------------------------------------------------------

def stereographic_project(pts_4d: np.ndarray, pole_axis: int = 3,
                           pole_sign: int = +1) -> np.ndarray:
    """Stereographic projection from pole at +unit vector along pole_axis.

    Default: project from (0, 0, 0, +1) (w-axis north pole).
    For a point (x, y, z, w), projection is (x, y, z) / (1 − w).
    Points with w ≈ pole_sign·1 go to infinity (excluded with safety clamp).

    Args:
        pts_4d: (N, 4) array of points on unit S³
        pole_axis: which coordinate axis is the pole (0..3)
        pole_sign: +1 (north) or -1 (south)
    Returns:
        (N, 3) array of stereographic-projected ℝ³ points.
    """
    # Reorder so pole axis is last
    indices = [i for i in range(4) if i != pole_axis] + [pole_axis]
    reordered = pts_4d[:, indices]
    # pole_sign flips the projection direction
    denom = 1 - pole_sign * reordered[:, 3]
    # Safety: clamp denom to avoid div-by-zero
    denom = np.where(np.abs(denom) < 1e-9, np.sign(denom) * 1e-9, denom)
    projected = reordered[:, :3] / denom[:, None]
    return projected


# ---------------------------------------------------------------------------
# Hopf fibration
# ---------------------------------------------------------------------------

def hopf_map(pts_4d: np.ndarray) -> np.ndarray:
    """Hopf map S³ → S². Each S³ point maps to a point on S² in ℝ³.

    h(x, y, z, w) = (2(xz + yw), 2(yz − xw), x² + y² − z² − w²)

    Returns: (N, 3) array of S² points.
    """
    x, y, z, w = pts_4d[:, 0], pts_4d[:, 1], pts_4d[:, 2], pts_4d[:, 3]
    return np.column_stack([
        2 * (x * z + y * w),
        2 * (y * z - x * w),
        x ** 2 + y ** 2 - z ** 2 - w ** 2,
    ])


def hopf_fiber_circle(s2_pt: np.ndarray, n_samples: int = 60) -> np.ndarray:
    """Return the Hopf fiber circle in S³ over a point on S².

    For a target (a, b, c) on S², the fiber is parameterized by angle ψ:
        h⁻¹(a, b, c) = {(x(ψ), y(ψ), z(ψ), w(ψ)) for ψ ∈ [0, 2π)}

    Using the standard parametrization with α = arccos(c) / 2:
        x =  cos(α + ψ/2) cos(β + ψ/2)
        ...

    More direct approach: pick a representative point on the fiber,
    then rotate through angle ψ in the (x,y)-(z,w) coupled rotation.
    """
    a, b, c = s2_pt
    # Find a representative preimage point
    # Standard choice: if c < 1, use
    #   (x, y, z, w) = ((1 + c)/2)^{1/2} * (cos(φ), sin(φ), 0, 0) parametrization
    # plus a rotation through the (z, w) plane.
    # Simpler: use the formula:
    #   For h(x, y, z, w) = (a, b, c) on S²,
    #   one preimage is (X, Y, 0, 0) where X² + Y² = (1 + c) / 2 and
    #   (X + iY) maps to (a + ib) / sqrt(2(1+c)) when c > -1
    if c > 1 - 1e-9:
        # Singular point at north pole of S²: fiber is the trivial S¹ in (x, y) plane
        psi = np.linspace(0, 2 * math.pi, n_samples)
        return np.column_stack([np.cos(psi), np.sin(psi),
                                np.zeros_like(psi), np.zeros_like(psi)])
    if c < -1 + 1e-9:
        # Singular point at south pole: fiber in (z, w) plane
        psi = np.linspace(0, 2 * math.pi, n_samples)
        return np.column_stack([np.zeros_like(psi), np.zeros_like(psi),
                                np.cos(psi), np.sin(psi)])
    # General point: parametrize fiber
    norm_xy = math.sqrt((1 + c) / 2)
    norm_zw = math.sqrt((1 - c) / 2)
    psi = np.linspace(0, 2 * math.pi, n_samples)
    # Choose phase so that fiber passes through standard representative
    phase_xy = math.atan2(b, a) / 2 if (a != 0 or b != 0) else 0
    phase_zw = phase_xy  # right-Hopf convention
    x = norm_xy * np.cos(psi / 2 + phase_xy)
    y = norm_xy * np.sin(psi / 2 + phase_xy)
    z = norm_zw * np.cos(psi / 2 - phase_zw + math.pi / 2)
    w = norm_zw * np.sin(psi / 2 - phase_zw + math.pi / 2)
    return np.column_stack([x, y, z, w])


# ---------------------------------------------------------------------------
# Rendering modes
# ---------------------------------------------------------------------------

def render_schlegel_24cell(output_path):
    """Mode A — Schlegel diagram (stereographic projection wireframe)."""
    apply_library_theme()
    verts_4d = canonical_pts_4d_24cell()
    edges = canonical_pts_4d_24cell_edges()
    verts_3d = stereographic_project(verts_4d, pole_axis=3, pole_sign=+1)

    fig = plt.figure(figsize=(10, 10), facecolor=LIBRARY["bg"])
    ax = fig.add_subplot(111, projection="3d")
    ax.set_facecolor(LIBRARY["bg"])

    # Edges
    for (i, j) in edges:
        xs = [verts_3d[i, 0], verts_3d[j, 0]]
        ys = [verts_3d[i, 1], verts_3d[j, 1]]
        zs = [verts_3d[i, 2], verts_3d[j, 2]]
        ax.plot(xs, ys, zs, color=LIBRARY["gold"], alpha=0.5, linewidth=0.7)

    # Vertices colored by 4D w-coordinate (depth in 4D)
    w_vals = verts_4d[:, 3]
    # Map w to color: negative=blue, zero=white, positive=red
    norm_w = (w_vals - w_vals.min()) / (w_vals.max() - w_vals.min() + 1e-9)
    colors = plt.cm.RdBu_r(norm_w)
    ax.scatter(verts_3d[:, 0], verts_3d[:, 1], verts_3d[:, 2],
               c=colors, s=120, edgecolors=LIBRARY["text"], linewidths=0.8,
               zorder=10)

    ax.set_title("24-cell — Schlegel diagram (stereographic projection from w=+1)\n"
                 "24 vertices, 96 edges  ·  Color = 4D depth (w-coordinate)",
                 color=LIBRARY["text"], fontsize=11)
    ax.set_axis_off()
    # Crop view to interesting region
    rng = 2.5
    ax.set_xlim(-rng, rng); ax.set_ylim(-rng, rng); ax.set_zlim(-rng, rng)
    try: ax.set_box_aspect((1, 1, 1))
    except Exception: pass
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=LIBRARY["bg"])
    plt.close(fig)


def render_24cell_multiview(output_path):
    """Render multiple stereographic projections from different poles."""
    apply_library_theme()
    verts_4d = canonical_pts_4d_24cell()
    edges = canonical_pts_4d_24cell_edges()

    fig = plt.figure(figsize=(20, 6), facecolor=LIBRARY["bg"])
    pole_axes = [0, 1, 2, 3]
    pole_labels = ["x-pole", "y-pole", "z-pole", "w-pole"]

    for idx, (axis, label) in enumerate(zip(pole_axes, pole_labels)):
        ax = fig.add_subplot(1, 4, idx + 1, projection="3d")
        ax.set_facecolor(LIBRARY["bg"])
        verts_3d = stereographic_project(verts_4d, pole_axis=axis, pole_sign=+1)

        # Filter out projection-pole vertex (goes to infinity)
        max_extent = np.abs(verts_3d).max()
        finite_mask = np.abs(verts_3d).max(axis=1) < 5.0 * np.median(
            np.abs(verts_3d).max(axis=1)
        )

        for (i, j) in edges:
            if not (finite_mask[i] and finite_mask[j]):
                continue
            xs = [verts_3d[i, 0], verts_3d[j, 0]]
            ys = [verts_3d[i, 1], verts_3d[j, 1]]
            zs = [verts_3d[i, 2], verts_3d[j, 2]]
            ax.plot(xs, ys, zs, color=LIBRARY["gold"], alpha=0.45,
                    linewidth=0.6)

        pole_coord = verts_4d[:, axis]
        norm_p = (pole_coord - pole_coord.min()) / (pole_coord.max() - pole_coord.min() + 1e-9)
        colors = plt.cm.RdBu_r(norm_p)
        ax.scatter(verts_3d[finite_mask, 0],
                   verts_3d[finite_mask, 1],
                   verts_3d[finite_mask, 2],
                   c=colors[finite_mask], s=80,
                   edgecolors=LIBRARY["text"], linewidths=0.6,
                   zorder=10)

        ax.set_title(f"Projection from {label}",
                     color=LIBRARY["text"], fontsize=10)
        ax.set_axis_off()
        rng = 2.5
        ax.set_xlim(-rng, rng); ax.set_ylim(-rng, rng); ax.set_zlim(-rng, rng)
        try: ax.set_box_aspect((1, 1, 1))
        except Exception: pass

    fig.suptitle("24-cell stereographic projections from each axis pole\n"
                 "(self-dual structure: all 4 projections show same combinatorial topology, "
                 "different geometric layout)",
                 color=LIBRARY["text"], fontsize=12, y=0.99)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=LIBRARY["bg"])
    plt.close(fig)


def render_hopf_fibers(output_path):
    """Render Hopf fibers through 24-cell vertices, projected to 3D."""
    apply_library_theme()
    verts_4d = canonical_pts_4d_24cell()

    fig = plt.figure(figsize=(12, 10), facecolor=LIBRARY["bg"])
    ax = fig.add_subplot(111, projection="3d")
    ax.set_facecolor(LIBRARY["bg"])

    # For each vertex, compute Hopf image on S² and draw the fiber circle
    s2_images = hopf_map(verts_4d)

    # Many 24-cell vertices map to the SAME S² point (Hopf collapses).
    # Find unique S² images.
    unique_s2 = []
    tol = 0.05
    for s2 in s2_images:
        is_new = True
        for u in unique_s2:
            if np.linalg.norm(s2 - u) < tol:
                is_new = False
                break
        if is_new:
            unique_s2.append(s2)

    # Color each unique fiber differently
    cmap = plt.cm.viridis
    n_fibers = len(unique_s2)
    for k, s2_pt in enumerate(unique_s2):
        fiber_4d = hopf_fiber_circle(s2_pt, n_samples=80)
        fiber_3d = stereographic_project(fiber_4d, pole_axis=3, pole_sign=+1)
        # Filter to bounded region
        max_per_pt = np.linalg.norm(fiber_3d, axis=1)
        finite_mask = max_per_pt < 8.0
        if finite_mask.sum() < 5:
            continue
        f = fiber_3d[finite_mask]
        color = cmap(k / max(1, n_fibers - 1))
        ax.plot(f[:, 0], f[:, 1], f[:, 2], color=color, alpha=0.7, linewidth=1.0)

    # Overlay the 24-cell vertices (Schlegel projection) for reference
    verts_3d = stereographic_project(verts_4d, pole_axis=3, pole_sign=+1)
    finite_v = np.linalg.norm(verts_3d, axis=1) < 8.0
    ax.scatter(verts_3d[finite_v, 0], verts_3d[finite_v, 1], verts_3d[finite_v, 2],
               c=LIBRARY["accent"], s=60, edgecolors=LIBRARY["text"],
               linewidths=0.7, zorder=10)

    ax.set_title("24-cell Hopf fibers — toroidal substructure of S³ made visible\n"
                 "Each colored ring is the Hopf fiber S¹ through one 24-cell vertex,\n"
                 "stereographically projected to ℝ³.  Linked rings = Hopf linking.",
                 color=LIBRARY["text"], fontsize=11)
    ax.set_axis_off()
    rng = 3.5
    ax.set_xlim(-rng, rng); ax.set_ylim(-rng, rng); ax.set_zlim(-rng, rng)
    try: ax.set_box_aspect((1, 1, 1))
    except Exception: pass
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=LIBRARY["bg"])
    plt.close(fig)


def render_24cell_w_layers(output_path):
    """Show 24-cell separated by w-coordinate layers.

    12 vertices at w=0 (the 'equator' of S³)
    6 vertices at w = +1/√2 (upper hemisphere of S³)
    6 vertices at w = -1/√2 (lower hemisphere)
    """
    apply_library_theme()
    verts_4d = canonical_pts_4d_24cell()
    edges = canonical_pts_4d_24cell_edges()
    verts_3d = stereographic_project(verts_4d, pole_axis=3, pole_sign=+1)

    fig = plt.figure(figsize=(18, 6), facecolor=LIBRARY["bg"])

    # Layer 1: w = +1/√2 (upper 4D hemisphere)
    ax1 = fig.add_subplot(1, 3, 1, projection="3d")
    ax1.set_facecolor(LIBRARY["bg"])
    upper_mask = verts_4d[:, 3] > 0.3
    ax1.scatter(verts_3d[upper_mask, 0], verts_3d[upper_mask, 1], verts_3d[upper_mask, 2],
                c=LIBRARY["accent"], s=120, edgecolors=LIBRARY["text"],
                linewidths=0.8, zorder=5)
    # Edges among upper-only
    for (i, j) in edges:
        if upper_mask[i] and upper_mask[j]:
            ax1.plot([verts_3d[i,0], verts_3d[j,0]],
                     [verts_3d[i,1], verts_3d[j,1]],
                     [verts_3d[i,2], verts_3d[j,2]],
                     color=LIBRARY["accent"], alpha=0.5, linewidth=0.6)
    ax1.set_title(f"Upper 4D hemisphere (w > 0)\n{upper_mask.sum()} vertices",
                  color=LIBRARY["text"], fontsize=10)
    _setup_ax3d(ax1)

    # Layer 2: w = 0 (equator of S³)
    ax2 = fig.add_subplot(1, 3, 2, projection="3d")
    ax2.set_facecolor(LIBRARY["bg"])
    equator_mask = np.abs(verts_4d[:, 3]) < 0.1
    ax2.scatter(verts_3d[equator_mask, 0], verts_3d[equator_mask, 1], verts_3d[equator_mask, 2],
                c=LIBRARY["gold"], s=120, edgecolors=LIBRARY["text"],
                linewidths=0.8, zorder=5)
    for (i, j) in edges:
        if equator_mask[i] and equator_mask[j]:
            ax2.plot([verts_3d[i,0], verts_3d[j,0]],
                     [verts_3d[i,1], verts_3d[j,1]],
                     [verts_3d[i,2], verts_3d[j,2]],
                     color=LIBRARY["gold"], alpha=0.5, linewidth=0.6)
    ax2.set_title(f"S³ equator (w = 0)\n{equator_mask.sum()} vertices",
                  color=LIBRARY["text"], fontsize=10)
    _setup_ax3d(ax2)

    # Layer 3: w = -1/√2 (lower 4D hemisphere)
    ax3 = fig.add_subplot(1, 3, 3, projection="3d")
    ax3.set_facecolor(LIBRARY["bg"])
    lower_mask = verts_4d[:, 3] < -0.3
    ax3.scatter(verts_3d[lower_mask, 0], verts_3d[lower_mask, 1], verts_3d[lower_mask, 2],
                c=LIBRARY["blue_light"], s=120, edgecolors=LIBRARY["text"],
                linewidths=0.8, zorder=5)
    for (i, j) in edges:
        if lower_mask[i] and lower_mask[j]:
            ax3.plot([verts_3d[i,0], verts_3d[j,0]],
                     [verts_3d[i,1], verts_3d[j,1]],
                     [verts_3d[i,2], verts_3d[j,2]],
                     color=LIBRARY["blue_light"], alpha=0.5, linewidth=0.6)
    ax3.set_title(f"Lower 4D hemisphere (w < 0)\n{lower_mask.sum()} vertices",
                  color=LIBRARY["text"], fontsize=10)
    _setup_ax3d(ax3)

    fig.suptitle("24-cell decomposed by 4D w-coordinate hemisphere\n"
                 "Bicone-halved view: upper (6) + equator (12) + lower (6) = 24 = "
                 "cipher's prediction for the 4D regime",
                 color=LIBRARY["text"], fontsize=12, y=0.98)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=LIBRARY["bg"])
    plt.close(fig)


def _setup_ax3d(ax):
    ax.set_axis_off()
    rng = 2.5
    ax.set_xlim(-rng, rng); ax.set_ylim(-rng, rng); ax.set_zlim(-rng, rng)
    try: ax.set_box_aspect((1, 1, 1))
    except Exception: pass


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("4D 24-cell prototype — stereographic projection + Hopf fibers")
    print(f"Output dir: {OUTPUT_DIR}\n")

    verts_4d = canonical_pts_4d_24cell()
    edges = canonical_pts_4d_24cell_edges()
    print(f"24-cell: {len(verts_4d)} vertices, {len(edges)} edges")
    print(f"All vertices on unit S³ (norm dev max: {abs(np.linalg.norm(verts_4d, axis=1) - 1).max():.2e})")
    print(f"Edges where dot product = 1/2: {len(edges)}")

    # Hemisphere counts
    upper = np.sum(verts_4d[:, 3] > 0.3)
    equator = np.sum(np.abs(verts_4d[:, 3]) < 0.1)
    lower = np.sum(verts_4d[:, 3] < -0.3)
    print(f"Hemisphere distribution (w-axis): upper={upper}, equator={equator}, lower={lower}")
    print(f"  → bicone-halved: {upper} above + {equator} equator + {lower} below = {upper+equator+lower}")

    print("\nRendering Schlegel diagram...")
    render_schlegel_24cell(OUTPUT_DIR / "24cell_schlegel.png")
    print(f"  Wrote: 24cell_schlegel.png")

    print("\nRendering multi-view (projection from each axis pole)...")
    render_24cell_multiview(OUTPUT_DIR / "24cell_multiview.png")
    print(f"  Wrote: 24cell_multiview.png")

    print("\nRendering Hopf fibers...")
    render_hopf_fibers(OUTPUT_DIR / "24cell_hopf_fibers.png")
    print(f"  Wrote: 24cell_hopf_fibers.png")

    print("\nRendering w-coordinate layers...")
    render_24cell_w_layers(OUTPUT_DIR / "24cell_w_layers.png")
    print(f"  Wrote: 24cell_w_layers.png")

    print(f"\nAll outputs in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
