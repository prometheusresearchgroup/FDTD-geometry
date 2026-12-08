#!/usr/bin/env python3
"""
Generate wireframe images for ALL 166 Phase 2 geometric configurations.
Same style as Phase 1 (generate_distortion_images.py).
Handles non-convex shapes: stars, stellated, helices, tori.
Index starts at 211 (continuing from Phase 1).
"""

import json
import os
import re
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from itertools import combinations
from scipy.spatial import ConvexHull, Delaunay

DB_PATH = "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/geometric_phase2_database.json"
OUTPUT_DIR = "/root/rhetroiluso/prometheus_research_group/images/geometric library/"

# Topologies that are non-convex and need special edge handling
STAR_TOPOLOGIES = {'pentagrammic_star', 'stellated_octahedron'}
SEQUENTIAL_TOPOLOGIES = set()  # helix/torus get sequential + neighbor logic


def snake_case(name):
    s = name.lower()
    s = re.sub(r'[^a-z0-9]+', '_', s)
    return s.strip('_')


def get_edges_convex(vertices):
    """Convex hull edge detection - same as Phase 1."""
    verts = np.array(vertices)
    n = len(verts)
    if n < 2:
        return []
    if n == 2:
        return [(0, 1)]

    dims_used = [d for d in range(3) if np.std(verts[:, d]) > 1e-6]

    if len(dims_used) <= 2:
        if len(dims_used) < 2:
            return [(i, j) for i in range(n) for j in range(i + 1, n)]
        pts_2d = verts[:, dims_used]
        try:
            hull2d = ConvexHull(pts_2d)
            edges = set()
            for simplex in hull2d.simplices:
                for i in range(len(simplex)):
                    for j in range(i + 1, len(simplex)):
                        edges.add((min(simplex[i], simplex[j]),
                                   max(simplex[i], simplex[j])))
            if n <= 6:
                dists = [(np.linalg.norm(verts[i] - verts[j]), i, j)
                         for i in range(n) for j in range(i + 1, n)]
                dists.sort()
                min_d = dists[0][0]
                for d, i, j in dists:
                    if d < min_d * 1.5:
                        edges.add((min(i, j), max(i, j)))
            return list(edges)
        except:
            pass

    try:
        hull = ConvexHull(verts)
        edges = set()
        for simplex in hull.simplices:
            for i in range(len(simplex)):
                for j in range(i + 1, len(simplex)):
                    edges.add((min(simplex[i], simplex[j]),
                               max(simplex[i], simplex[j])))
        return list(edges)
    except:
        return [(i, j) for i in range(n) for j in range(i + 1, n)]


def get_edges_star(vertices, topology):
    """
    Edge detection for star/stellated shapes.
    Stars: alternating inner/outer vertices connected in sequence,
    plus optional cross-connections for stellated forms.
    """
    verts = np.array(vertices)
    n = len(verts)
    if n < 2:
        return []

    if topology == 'pentagrammic_star':
        # Pentagram: vertices alternate outer/inner around a ring
        # Connect sequential vertices (outer-inner-outer-inner...)
        edges = set()
        for i in range(n):
            edges.add((min(i, (i + 1) % n), max(i, (i + 1) % n)))
        # Also connect every other vertex (the star pattern)
        half = n // 2
        for i in range(half):
            j = (i + 2) % half
            # outer vertices are at even indices
            edges.add((min(i * 2, j * 2), max(i * 2, j * 2)))
        return list(edges)

    elif topology == 'stellated_octahedron':
        # Stella octangula: two interlocking tetrahedra
        # Use Delaunay + distance threshold for internal structure
        edges = set()
        dists = []
        for i in range(n):
            for j in range(i + 1, n):
                d = np.linalg.norm(verts[i] - verts[j])
                dists.append((d, i, j))
        dists.sort()
        # Connect all pairs within a reasonable threshold
        # For stellated octahedron, use ~60% of max distance
        if dists:
            max_d = dists[-1][0]
            threshold = max_d * 0.65
            for d, i, j in dists:
                if d <= threshold:
                    edges.add((min(i, j), max(i, j)))
        # Ensure at least convex hull edges
        hull_edges = get_edges_convex(vertices)
        for e in hull_edges:
            edges.add(e)
        return list(edges)

    # Fallback: all pairs for small, distance threshold for large
    return get_edges_distance(vertices)


def get_edges_helix(vertices):
    """Sequential chain edges for helices."""
    n = len(vertices)
    if n < 2:
        return []
    edges = set()
    # Sequential chain
    for i in range(n - 1):
        edges.add((i, i + 1))
    return list(edges)


def get_edges_torus(vertices):
    """
    Torus vertices: connect in a ring (sequential + wrap around).
    Also connect nearest neighbors that aren't sequential.
    """
    verts = np.array(vertices)
    n = len(verts)
    if n < 2:
        return []
    edges = set()
    # Ring connection (wrap around)
    for i in range(n):
        edges.add((min(i, (i + 1) % n), max(i, (i + 1) % n)))
    # Also add short-distance cross connections for visual depth
    dists = []
    for i in range(n):
        for j in range(i + 1, n):
            d = np.linalg.norm(verts[i] - verts[j])
            dists.append((d, i, j))
    dists.sort()
    if dists:
        # Add edges shorter than 1.5x the shortest non-sequential edge
        seq_dists = [np.linalg.norm(verts[i] - verts[(i + 1) % n])
                     for i in range(n)]
        mean_seq = np.mean(seq_dists)
        for d, i, j in dists:
            if d <= mean_seq * 1.3:
                edges.add((min(i, j), max(i, j)))
    return list(edges)


def get_edges_prism(vertices):
    """
    Prisms: two parallel N-gon faces connected by vertical edges.
    Detect top/bottom rings by z-coordinate clustering.
    """
    verts = np.array(vertices)
    n = len(verts)
    if n < 4:
        return get_edges_convex(vertices)

    # Try to split into top and bottom by z
    z_vals = verts[:, 2]
    z_median = np.median(z_vals)

    top_idx = [i for i in range(n) if z_vals[i] >= z_median]
    bot_idx = [i for i in range(n) if z_vals[i] < z_median]

    # If split is clean (roughly equal groups), use prism logic
    if len(top_idx) >= 3 and len(bot_idx) >= 3 and abs(len(top_idx) - len(bot_idx)) <= 1:
        edges = set()

        # Sort each ring by angle around z-axis
        def sort_ring(indices):
            pts = [(i, np.arctan2(verts[i, 1], verts[i, 0])) for i in indices]
            pts.sort(key=lambda x: x[1])
            return [p[0] for p in pts]

        top_sorted = sort_ring(top_idx)
        bot_sorted = sort_ring(bot_idx)

        # Top ring
        for k in range(len(top_sorted)):
            i, j = top_sorted[k], top_sorted[(k + 1) % len(top_sorted)]
            edges.add((min(i, j), max(i, j)))
        # Bottom ring
        for k in range(len(bot_sorted)):
            i, j = bot_sorted[k], bot_sorted[(k + 1) % len(bot_sorted)]
            edges.add((min(i, j), max(i, j)))
        # Vertical connections: match by angle proximity
        for ti in top_sorted:
            best_j = None
            best_d = float('inf')
            for bi in bot_sorted:
                d = np.linalg.norm(verts[ti, :2] - verts[bi, :2])
                if d < best_d:
                    best_d = d
                    best_j = bi
            if best_j is not None:
                edges.add((min(ti, best_j), max(ti, best_j)))

        return list(edges)

    # Fallback to convex hull
    return get_edges_convex(vertices)


def get_edges_antiprism(vertices):
    """
    Antiprisms: two parallel N-gon faces rotated, connected by zigzag triangles.
    """
    verts = np.array(vertices)
    n = len(verts)
    if n < 4:
        return get_edges_convex(vertices)

    z_vals = verts[:, 2]
    z_median = np.median(z_vals)
    top_idx = [i for i in range(n) if z_vals[i] >= z_median]
    bot_idx = [i for i in range(n) if z_vals[i] < z_median]

    if len(top_idx) >= 3 and len(bot_idx) >= 3 and abs(len(top_idx) - len(bot_idx)) <= 1:
        edges = set()

        def sort_ring(indices):
            pts = [(i, np.arctan2(verts[i, 1], verts[i, 0])) for i in indices]
            pts.sort(key=lambda x: x[1])
            return [p[0] for p in pts]

        top_sorted = sort_ring(top_idx)
        bot_sorted = sort_ring(bot_idx)

        # Top ring
        for k in range(len(top_sorted)):
            i, j = top_sorted[k], top_sorted[(k + 1) % len(top_sorted)]
            edges.add((min(i, j), max(i, j)))
        # Bottom ring
        for k in range(len(bot_sorted)):
            i, j = bot_sorted[k], bot_sorted[(k + 1) % len(bot_sorted)]
            edges.add((min(i, j), max(i, j)))
        # Zigzag connections between top and bottom
        nt = len(top_sorted)
        nb = len(bot_sorted)
        for k in range(max(nt, nb)):
            ti = top_sorted[k % nt]
            bi = bot_sorted[k % nb]
            edges.add((min(ti, bi), max(ti, bi)))
            # Also connect to next bottom vertex
            bi2 = bot_sorted[(k + 1) % nb]
            edges.add((min(ti, bi2), max(ti, bi2)))

        return list(edges)

    return get_edges_convex(vertices)


def get_edges_dipyramid(vertices):
    """
    Dipyramids: equatorial ring + two apex vertices (top and bottom).
    """
    verts = np.array(vertices)
    n = len(verts)
    if n < 4:
        return get_edges_convex(vertices)

    # Find the two apex vertices (highest and lowest z)
    z_vals = verts[:, 2]
    top_apex = np.argmax(z_vals)
    bot_apex = np.argmin(z_vals)

    if top_apex == bot_apex:
        return get_edges_convex(vertices)

    equatorial = [i for i in range(n) if i != top_apex and i != bot_apex]

    if len(equatorial) < 3:
        return get_edges_convex(vertices)

    edges = set()

    # Sort equatorial ring by angle
    eq_angles = [(i, np.arctan2(verts[i, 1], verts[i, 0])) for i in equatorial]
    eq_angles.sort(key=lambda x: x[1])
    eq_sorted = [p[0] for p in eq_angles]

    # Equatorial ring
    for k in range(len(eq_sorted)):
        i, j = eq_sorted[k], eq_sorted[(k + 1) % len(eq_sorted)]
        edges.add((min(i, j), max(i, j)))

    # Connect each equatorial vertex to both apices
    for i in equatorial:
        edges.add((min(i, top_apex), max(i, top_apex)))
        edges.add((min(i, bot_apex), max(i, bot_apex)))

    return list(edges)


def get_edges_bicone(vertices):
    """
    Bicones: similar to dipyramids - two apex vertices + equatorial ring.
    """
    return get_edges_dipyramid(vertices)


def get_edges_distance(vertices, factor=1.5):
    """Fallback: connect all pairs within factor * min_distance."""
    verts = np.array(vertices)
    n = len(verts)
    if n < 2:
        return []
    dists = []
    for i in range(n):
        for j in range(i + 1, n):
            d = np.linalg.norm(verts[i] - verts[j])
            dists.append((d, i, j))
    dists.sort()
    min_d = dists[0][0] if dists else 1.0
    edges = set()
    for d, i, j in dists:
        if d <= min_d * factor:
            edges.add((min(i, j), max(i, j)))
    return list(edges)


def get_edges_special(vertices):
    """For Archimedean solids and C60 - convex hull works perfectly."""
    return get_edges_convex(vertices)


def get_edges_for_topology(vertices, topology):
    """Route to the correct edge detection based on topology type."""
    topo = topology.lower()

    if topo in ('pentagrammic_star', 'stellated_octahedron'):
        return get_edges_star(vertices, topo)
    elif topo.startswith('helix'):
        return get_edges_helix(vertices)
    elif topo.startswith('torus'):
        return get_edges_torus(vertices)
    elif topo.startswith('prism'):
        return get_edges_prism(vertices)
    elif topo.startswith('antiprism'):
        return get_edges_antiprism(vertices)
    elif topo.startswith('dipyramid'):
        return get_edges_dipyramid(vertices)
    elif topo in ('bicone', 'bicone_asymmetric'):
        return get_edges_bicone(vertices)
    elif topo in ('fullerene_c60', 'truncated_octahedron', 'truncated_tetrahedron'):
        return get_edges_special(vertices)
    else:
        return get_edges_convex(vertices)


def get_faces_for_topology(vertices, topology):
    """Get faces for the mini shaded inset."""
    verts = np.array(vertices)
    n = len(verts)
    if n < 3:
        return []

    topo = topology.lower()

    # Helices and tori don't have meaningful faces
    if topo.startswith('helix') or topo.startswith('torus'):
        return []

    dims_used = [d for d in range(3) if np.std(verts[:, d]) > 1e-6]
    if len(dims_used) < 3:
        return []

    try:
        hull = ConvexHull(verts)
        return hull.simplices.tolist()
    except:
        return []


def draw_geometry_3d(ax, vertices, edges, elev, azim, is_mini=False):
    """Draw wireframe geometry - identical style to Phase 1."""
    verts = np.array(vertices)
    ax.view_init(elev=elev, azim=azim)

    lw = 0.8 if not is_mini else 0.5
    for i, j in edges:
        if i < len(verts) and j < len(verts):
            xs = [verts[i, 0], verts[j, 0]]
            ys = [verts[i, 1], verts[j, 1]]
            zs = [verts[i, 2], verts[j, 2]]
            ax.plot(xs, ys, zs, color='black', linewidth=lw, zorder=5)

    ms = 3.5 if not is_mini else 2
    ax.scatter(verts[:, 0], verts[:, 1], verts[:, 2],
               marker='s', s=ms**2, c='#999999', zorder=10, depthshade=False)

    ax.set_xlim([-1.3, 1.3])
    ax.set_ylim([-1.3, 1.3])
    ax.set_zlim([-1.3, 1.3])
    ax.set_axis_off()
    ax.set_facecolor('white')


def draw_mini_shaded(ax, vertices, faces, elev, azim):
    """Draw mini shaded inset - identical style to Phase 1."""
    verts = np.array(vertices)
    ax.view_init(elev=elev, azim=azim)

    if faces:
        tri_verts = [[verts[idx] for idx in face] for face in faces
                     if all(idx < len(verts) for idx in face)]
        if tri_verts:
            poly = Poly3DCollection(tri_verts, alpha=0.3, facecolor='#AAAAAA',
                                    edgecolor='#555555', linewidths=0.3)
            ax.add_collection3d(poly)

    ax.scatter(verts[:, 0], verts[:, 1], verts[:, 2],
               marker='s', s=2, c='#999999', zorder=10, depthshade=False)

    ax.set_xlim([-1.3, 1.3])
    ax.set_ylim([-1.3, 1.3])
    ax.set_zlim([-1.3, 1.3])
    ax.set_axis_off()
    ax.set_facecolor('white')


def generate_image(entry, idx, output_dir):
    """Generate a single wireframe image for a Phase 2 entry."""
    name = entry["name"]
    topology = entry["topology"]
    N = entry["N"]
    dimension = entry["dimension"]
    harmonics = entry.get("harmonics", [])
    param_name = entry.get("distortion_param", "none")
    param_val = entry.get("distortion_value", 0)
    char_angles = entry.get("characteristic_angles", [])
    ev_ratios = entry.get("eigenvalue_ratios", [0, 0])
    spher = entry.get("sphericity", 0)
    vertices = entry.get("vertices", [])

    if not vertices or len(vertices) < 2:
        return False

    verts = [np.array(v) for v in vertices]
    edges = get_edges_for_topology(verts, topology)
    faces = get_faces_for_topology(verts, topology)

    elev, azim = 25, 30
    symmetry = "{" + ",".join(str(h) for h in harmonics) + "}"
    angles_str = ", ".join(f"{a}\u00b0" for a in char_angles[:6])
    if len(char_angles) > 6:
        angles_str += "..."

    fig = plt.figure(figsize=(4, 3), dpi=300, facecolor='white')

    # LEFT 70%: Main geometry
    ax_main = fig.add_axes([0.0, 0.02, 0.68, 0.96], projection='3d',
                           facecolor='white')
    draw_geometry_3d(ax_main, verts, edges, elev, azim)

    # RIGHT 30%: Text panel
    text_color = '#333333'
    right_x = 0.70
    font_sz = 5.5
    small_sz = 5.0
    line_h = 0.042

    # Title
    title = f"{topology.replace('_', ' ').title()}"
    fig.text(right_x, 0.93, title, fontsize=7, fontweight='bold',
             color=text_color, fontfamily='serif', va='top')

    y_pos = 0.87
    fig.text(right_x, y_pos, f"N = {N}  |  {symmetry}",
             fontsize=font_sz, color=text_color, fontfamily='serif', va='top')
    y_pos -= line_h

    fig.text(right_x, y_pos, f"Dim: {dimension}",
             fontsize=font_sz, color=text_color, fontfamily='serif', va='top')
    y_pos -= line_h

    fig.text(right_x, y_pos, f"{param_name}: {param_val}",
             fontsize=font_sz, color='#666666', fontfamily='serif', va='top')
    y_pos -= line_h

    fig.text(right_x, y_pos, f"Angles: {angles_str}",
             fontsize=small_sz, color=text_color, fontfamily='serif', va='top')
    y_pos -= line_h

    fig.text(right_x, y_pos, f"EV: [{ev_ratios[0]:.3f}, {ev_ratios[1]:.3f}]",
             fontsize=small_sz, color=text_color, fontfamily='serif', va='top')
    y_pos -= line_h

    fig.text(right_x, y_pos, f"Sphericity: {spher:.4f}",
             fontsize=small_sz, color=text_color, fontfamily='serif', va='top')
    y_pos -= line_h * 1.5

    # Mini shaded inset (bottom right)
    ax_mini = fig.add_axes([0.74, 0.02, 0.24, 0.28], projection='3d',
                           facecolor='white')
    draw_mini_shaded(ax_mini, verts, faces, elev + 5, azim + 15)

    # Filename: N_{topology}_{idx:03d}.png, idx starts at 211
    fname = f"{N:02d}_{snake_case(topology)}_{idx:03d}.png"
    outpath = os.path.join(output_dir, fname)
    plt.savefig(outpath, dpi=300, facecolor='white', bbox_inches='tight',
                pad_inches=0.05)
    plt.close(fig)
    return True


def main():
    with open(DB_PATH) as f:
        database = json.load(f)

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print(f"Phase 2: Generating images for {len(database)} configurations...")
    print(f"Output: {OUTPUT_DIR}")
    print(f"Index offset: starting at 211")

    success = 0
    fail = 0
    current_family = None
    idx_offset = 211  # Continue from Phase 1

    for i, entry in enumerate(database):
        idx = idx_offset + i
        family = entry.get("family", "unknown")
        if family != current_family:
            current_family = family
            print(f"\n  {family}:")

        try:
            ok = generate_image(entry, idx, OUTPUT_DIR)
            if ok:
                success += 1
                if i % 10 == 0:
                    print(f"    [{i + 1}/{len(database)}] {entry['name'][:50]}")
            else:
                fail += 1
                print(f"    SKIP (no vertices): {entry['name']}")
        except Exception as e:
            fail += 1
            print(f"    FAIL: {entry['name']} -> {e}")

    print(f"\n{'=' * 50}")
    print(f"  Generated: {success}")
    print(f"  Failed:    {fail}")
    print(f"  Total:     {success + fail}")
    print(f"  Index range: {idx_offset} - {idx_offset + len(database) - 1}")


if __name__ == "__main__":
    main()
