#!/usr/bin/env python3
"""
Generate professional geometric library images and update found_in data.
Task A: Add found_in mapping to geometric_library.json
Task B: Generate one image per geometry as a technical illustration.
"""

import json
import os
import re
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from itertools import combinations
from scipy.spatial import ConvexHull

# ─── Paths ───────────────────────────────────────────────────────────────────
JSON_PATH = "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/geometric_library.json"
OUTPUT_DIR = "/root/rhetroiluso/prometheus_research_group/images/geometric library/"

# ─── FOUND_IN mapping ────────────────────────────────────────────────────────
FOUND_IN = {
    "Linear (Dimer)": {"periodic_table": "H\u2082, O\u2082, N\u2082 (diatomic molecules)", "materials": "all diatomic crystals", "biology": "disulfide bonds", "chemistry": "all double bonds"},
    "Equilateral Triangle": {"periodic_table": "B (boron layers)", "materials": "graphene sublattice", "biology": "trimeric proteins", "chemistry": "BF\u2083, carbonate ion"},
    "Square Planar": {"periodic_table": "Pt, Pd, Au (CN=4 d\u2078)", "materials": "CuO\u2082 planes in cuprate SC", "biology": "porphyrin ring (heme)", "chemistry": "XeF\u2084, [PtCl\u2084]\u00b2\u207b"},
    "Tetrahedron": {"periodic_table": "C, Si, Ge, Sn (CN=4 diamond)", "materials": "diamond, silicon, GaAs", "biology": "amino acid alpha-carbon, CH\u2084", "chemistry": "methane, silane, all sp\u00b3"},
    "Trigonal Bipyramid": {"periodic_table": "P, As (in PCl\u2085)", "materials": "unknown", "biology": "unknown", "chemistry": "PCl\u2085, Fe(CO)\u2085"},
    "Square Pyramid": {"periodic_table": "unknown", "materials": "perovskite B-site", "biology": "unknown", "chemistry": "IF\u2085, BrF\u2085"},
    "Octahedron": {"periodic_table": "Hg, Bi, Po, Sb, Te, Se, As (CN=6)", "materials": "NaCl structure, perovskite", "biology": "unknown", "chemistry": "SF\u2086, [Fe(CN)\u2086]\u2074\u207b"},
    "Trigonal Prism": {"periodic_table": "Mo (MoS\u2082)", "materials": "MoS\u2082, WS\u2082 (TMDs)", "biology": "unknown", "chemistry": "transition metal chalcogenides"},
    "Pentagonal Bipyramid": {"periodic_table": "unknown", "materials": "unknown", "biology": "GroEL subunit (7-fold ring)", "chemistry": "IF\u2087, ZrF\u2087\u00b3\u207b"},
    "Capped Octahedron": {"periodic_table": "unknown", "materials": "some lanthanide complexes", "biology": "unknown", "chemistry": "NbF\u2087\u00b2\u207b"},
    "Cube": {"periodic_table": "Cs, CsCl structure", "materials": "BCC metals (body-centered)", "biology": "ferritin cage (cubic symmetry)", "chemistry": "cubane C\u2088H\u2088"},
    "Square Antiprism": {"periodic_table": "Li, Na, K, Fe, Cr, W (BCC CN=8)", "materials": "BCC metals, tungsten", "biology": "unknown", "chemistry": "TaF\u2088\u00b3\u207b"},
    "Hexagonal Bipyramid": {"periodic_table": "unknown", "materials": "rare", "biology": "unknown", "chemistry": "UO\u2082(NO\u2083)\u2082 type"},
    "Tricapped Trigonal Prism": {"periodic_table": "La, Nd (lanthanide CN=9)", "materials": "lanthanide oxides", "biology": "unknown", "chemistry": "ReH\u2089\u00b2\u207b"},
    "Bicapped Square Antiprism": {"periodic_table": "unknown", "materials": "some actinide complexes", "biology": "unknown", "chemistry": "[U(CH\u2083COO)\u2085]\u207b"},
    "Pentagonal Antiprism": {"periodic_table": "unknown", "materials": "B\u2081\u2082 icosahedra subunit", "biology": "capsid subunits", "chemistry": "ferrocene (eclipsed)"},
    "Icosahedron": {"periodic_table": "B (boron icosahedra)", "materials": "quasicrystals, B\u2081\u2082C\u2083", "biology": "virus capsids (T=1)", "chemistry": "[B\u2081\u2082H\u2081\u2082]\u00b2\u207b"},
    "Cuboctahedron": {"periodic_table": "Cu, Al, Au, Pt (FCC CN=12)", "materials": "FCC metals, HCP metals", "biology": "close-packed protein crystals", "chemistry": "metal nanoparticles"},
    "Heptagonal Prism": {"periodic_table": "unknown", "materials": "unknown", "biology": "GroEL/proteasome (14 subunits = 2\u00d77)", "chemistry": "unknown"},
    "Dodecahedron": {"periodic_table": "unknown", "materials": "clathrate cages", "biology": "virus capsid (T=1 pentagonal faces)", "chemistry": "C\u2082\u2080H\u2082\u2080 (dodecahedrane)"},
    "24-cell (3D projection)": {"periodic_table": "heavy actinides (4D boundary)", "materials": "unknown (4D structure)", "biology": "unknown", "chemistry": "unknown"},
}

# ─── Best viewing angles per geometry ─────────────────────────────────────────
BEST_ANGLES = {
    "Linear (Dimer)": (20, 60),
    "Equilateral Triangle": (35, 20),
    "Square Planar": (35, 30),
    "Tetrahedron": (25, 35),
    "Trigonal Bipyramid": (20, 30),
    "Square Pyramid": (25, 35),
    "Octahedron": (20, 35),
    "Trigonal Prism": (25, 30),
    "Pentagonal Bipyramid": (20, 30),
    "Capped Octahedron": (25, 35),
    "Cube": (25, 35),
    "Square Antiprism": (25, 30),
    "Hexagonal Bipyramid": (20, 30),
    "Tricapped Trigonal Prism": (25, 30),
    "Bicapped Square Antiprism": (20, 30),
    "Pentagonal Antiprism": (25, 30),
    "Icosahedron": (20, 30),
    "Cuboctahedron": (20, 30),
    "Heptagonal Prism": (25, 25),
    "Dodecahedron": (20, 30),
    "24-cell (3D projection)": (20, 30),
}


def snake_case(name):
    """Convert geometry name to snake_case for filename."""
    s = name.lower()
    s = re.sub(r'[^a-z0-9]+', '_', s)
    s = s.strip('_')
    return s


def get_edges_convex(vertices):
    """Get edges from convex hull of vertices."""
    verts = np.array(vertices)
    n = len(verts)
    if n < 2:
        return []
    if n == 2:
        return [(0, 1)]

    # Check if all points are coplanar
    if n >= 3:
        # Check if all z=0 (or near-zero variance in one dim)
        dims_used = []
        for d in range(3):
            if np.std(verts[:, d]) > 1e-6:
                dims_used.append(d)

        if len(dims_used) <= 2:
            # 2D case: use 2D convex hull + all vertex pairs that are nearest neighbors
            if len(dims_used) == 0:
                return [(i, j) for i in range(n) for j in range(i+1, n)]
            if len(dims_used) == 1:
                # All on a line
                return [(i, i+1) for i in range(n-1)]

            pts_2d = verts[:, dims_used]
            try:
                hull2d = ConvexHull(pts_2d)
                edges = set()
                for simplex in hull2d.simplices:
                    for i in range(len(simplex)):
                        for j in range(i+1, len(simplex)):
                            edges.add((min(simplex[i], simplex[j]), max(simplex[i], simplex[j])))
                # For small N, just connect all
                if n <= 6:
                    # Add triangulation edges
                    dists = []
                    for i in range(n):
                        for j in range(i+1, n):
                            d = np.linalg.norm(verts[i] - verts[j])
                            dists.append((d, i, j))
                    dists.sort()
                    min_d = dists[0][0]
                    for d, i, j in dists:
                        if d < min_d * 1.5:
                            edges.add((min(i,j), max(i,j)))
                return list(edges)
            except:
                pass

    # 3D convex hull
    try:
        hull = ConvexHull(verts)
        edges = set()
        for simplex in hull.simplices:
            for i in range(len(simplex)):
                for j in range(i+1, len(simplex)):
                    edges.add((min(simplex[i], simplex[j]), max(simplex[i], simplex[j])))
        return list(edges)
    except:
        # Fallback: connect all pairs
        return [(i, j) for i in range(n) for j in range(i+1, n)]


def get_faces_convex(vertices):
    """Get triangular faces from convex hull."""
    verts = np.array(vertices)
    n = len(verts)
    if n < 3:
        return []

    # Check dimensionality
    dims_used = []
    for d in range(3):
        if np.std(verts[:, d]) > 1e-6:
            dims_used.append(d)

    if len(dims_used) <= 2:
        # 2D: return single polygon face
        if len(dims_used) < 2:
            return []
        pts_2d = verts[:, dims_used]
        try:
            hull = ConvexHull(pts_2d)
            return [hull.vertices.tolist()]
        except:
            return []

    try:
        hull = ConvexHull(verts)
        return hull.simplices.tolist()
    except:
        return []


def draw_geometry_3d(ax, vertices, edges, elev, azim, is_mini=False):
    """Draw a 3D wireframe geometry on an axes."""
    verts = np.array(vertices)

    ax.view_init(elev=elev, azim=azim)

    # Draw edges
    lw = 0.8 if not is_mini else 0.5
    for i, j in edges:
        xs = [verts[i, 0], verts[j, 0]]
        ys = [verts[i, 1], verts[j, 1]]
        zs = [verts[i, 2], verts[j, 2]]
        ax.plot(xs, ys, zs, color='black', linewidth=lw, zorder=5)

    # Draw vertex squares — small, medium grey
    ms = 3.5 if not is_mini else 2
    ax.scatter(verts[:, 0], verts[:, 1], verts[:, 2],
               marker='s', s=ms**2, c='#999999', zorder=10, depthshade=False)

    # Clean up axes
    ax.set_xlim([-1.3, 1.3])
    ax.set_ylim([-1.3, 1.3])
    ax.set_zlim([-1.3, 1.3])
    ax.set_axis_off()
    ax.set_facecolor('white')
    # Equal aspect
    ax.set_box_aspect([1, 1, 1])


def draw_mini_shaded(ax, vertices, faces, elev, azim):
    """Draw mini shaded version of the geometry."""
    verts = np.array(vertices)

    ax.view_init(elev=elev, azim=azim)

    # Draw shaded faces
    if len(faces) > 0 and len(verts) >= 3:
        # Check dimensionality for face rendering
        dims_used = sum(1 for d in range(3) if np.std(verts[:, d]) > 1e-6)

        if dims_used <= 2:
            # 2D shape: draw as filled polygon
            if len(faces) == 1:
                face_verts = verts[faces[0]]
                poly = Poly3DCollection([face_verts], alpha=0.3,
                                        facecolor='#CCCCCC', edgecolor='black', linewidth=0.4)
                ax.add_collection3d(poly)
        else:
            # 3D shape: draw triangulated faces
            face_polys = []
            for face in faces:
                face_polys.append(verts[face])
            poly = Poly3DCollection(face_polys, alpha=0.25,
                                    facecolor='#CCCCCC', edgecolor='#666666', linewidth=0.3)
            ax.add_collection3d(poly)

    # Draw edges on top
    edges = get_edges_convex(vertices)
    for i, j in edges:
        xs = [verts[i, 0], verts[j, 0]]
        ys = [verts[i, 1], verts[j, 1]]
        zs = [verts[i, 2], verts[j, 2]]
        ax.plot(xs, ys, zs, color='#444444', linewidth=0.4, zorder=5)

    # Vertex dots (small)
    ax.scatter(verts[:, 0], verts[:, 1], verts[:, 2],
               marker='s', s=4, c='black', zorder=10, depthshade=False)

    ax.set_xlim([-1.3, 1.3])
    ax.set_ylim([-1.3, 1.3])
    ax.set_zlim([-1.3, 1.3])
    ax.set_axis_off()
    ax.set_facecolor('white')
    ax.set_box_aspect([1, 1, 1])


def format_angles(angles):
    """Format characteristic angles for display."""
    return ", ".join(f"{a}\u00b0" for a in angles)


def format_eigenvalues(ratios):
    """Format eigenvalue ratios for display."""
    return ", ".join(f"{r}" for r in ratios)


def format_found_in(found_in_dict):
    """Format found_in for display, skipping 'unknown'."""
    lines = []
    labels = {
        "periodic_table": "Periodic table",
        "materials": "Materials",
        "biology": "Biology",
        "chemistry": "Chemistry"
    }
    for key in ["periodic_table", "materials", "biology", "chemistry"]:
        val = found_in_dict.get(key, "unknown")
        if val != "unknown":
            lines.append(f"{labels[key]}: {val}")
    return lines


def generate_image(geom, output_path):
    """Generate a single geometry image."""
    name = geom["name"]
    N = geom["N"]
    symmetry = geom["symmetry"]
    dimension = geom["dimension"]
    char_angles = geom["characteristic_angles"]
    eig_ratios = geom["eigenvalue_ratios"]
    sphericity = geom["sphericity"]
    vertices = geom["vertices"]
    found_in = geom.get("found_in", {})

    # Filter out degenerate vertices (0,0,0) for 24-cell
    valid_verts = [v for v in vertices if not (abs(v[0]) < 1e-9 and abs(v[1]) < 1e-9 and abs(v[2]) < 1e-9)]
    if len(valid_verts) < 2:
        valid_verts = vertices  # fallback

    edges = get_edges_convex(valid_verts)
    faces = get_faces_convex(valid_verts)

    elev, azim = BEST_ANGLES.get(name, (25, 30))

    # Create figure: 1200x900 at 300 DPI -> 4x3 inches
    fig = plt.figure(figsize=(4, 3), dpi=300, facecolor='white')

    # LEFT 70%: Main geometry (larger)
    ax_main = fig.add_axes([0.0, 0.02, 0.68, 0.96], projection='3d',
                           facecolor='white')
    draw_geometry_3d(ax_main, valid_verts, edges, elev, azim)

    # RIGHT 30%: Text info panel
    # We'll use fig.text for precise placement

    text_color = '#333333'
    right_x = 0.70

    # Title (bold)
    fig.text(right_x, 0.93, name, fontsize=8, fontweight='bold',
             color=text_color, fontfamily='serif', va='top')

    # Metadata lines
    y_pos = 0.87
    line_h = 0.042
    font_sz = 5.5
    small_sz = 5.0

    fig.text(right_x, y_pos, f"N = {N} vertices  |  {symmetry}",
             fontsize=font_sz, color=text_color, fontfamily='serif', va='top')
    y_pos -= line_h

    fig.text(right_x, y_pos, f"Dimension: {dimension}",
             fontsize=font_sz, color=text_color, fontfamily='serif', va='top')
    y_pos -= line_h

    angles_str = format_angles(char_angles)
    if len(char_angles) > 10:
        # Too many angles to display in full — show count + range
        fig.text(right_x, y_pos,
                 f"Angles: {len(char_angles)} distinct ({char_angles[0]}\u00b0\u2013{char_angles[-1]}\u00b0)",
                 fontsize=font_sz, color=text_color, fontfamily='serif', va='top')
        y_pos -= line_h
    elif len(angles_str) > 42:
        # Split into two lines
        parts = angles_str.split(", ")
        line1_parts = []
        line2_parts = []
        cur_len = 0
        for p in parts:
            if cur_len + len(p) < 35:
                line1_parts.append(p)
                cur_len += len(p) + 2
            else:
                line2_parts.append(p)
        fig.text(right_x, y_pos, f"Angles: {', '.join(line1_parts)},",
                 fontsize=font_sz, color=text_color, fontfamily='serif', va='top')
        y_pos -= line_h * 0.7
        fig.text(right_x + 0.035, y_pos, f"{', '.join(line2_parts)}",
                 fontsize=small_sz, color=text_color, fontfamily='serif', va='top')
        y_pos -= line_h
    else:
        fig.text(right_x, y_pos, f"Angles: {angles_str}",
                 fontsize=font_sz, color=text_color, fontfamily='serif', va='top')
        y_pos -= line_h

    fig.text(right_x, y_pos, f"Eigenvalue ratios: [{format_eigenvalues(eig_ratios)}]",
             fontsize=font_sz, color=text_color, fontfamily='serif', va='top')
    y_pos -= line_h

    fig.text(right_x, y_pos, f"Sphericity: {sphericity:.4f}",
             fontsize=font_sz, color=text_color, fontfamily='serif', va='top')
    y_pos -= line_h * 1.2

    # Found in section
    if isinstance(found_in, dict) and found_in:
        fi_lines = format_found_in(found_in)
        if fi_lines:
            fig.text(right_x, y_pos, "Found in:", fontsize=font_sz,
                     fontweight='bold', color=text_color, fontfamily='serif', va='top')
            y_pos -= line_h * 0.8
            for line in fi_lines:
                # Truncate long lines
                if len(line) > 35:
                    line = line[:32] + "..."
                fig.text(right_x + 0.01, y_pos, line,
                         fontsize=small_sz, color='#555555', fontfamily='serif', va='top')
                y_pos -= line_h * 0.7

    # BOTTOM RIGHT: Mini shaded version
    mini_bottom = 0.02
    mini_left = 0.74
    mini_w = 0.24
    mini_h = 0.28

    # Only draw mini if we have enough room
    if y_pos > (mini_bottom + mini_h + 0.02):
        ax_mini = fig.add_axes([mini_left, mini_bottom, mini_w, mini_h],
                               projection='3d', facecolor='white')
        draw_mini_shaded(ax_mini, valid_verts, faces, elev + 5, azim + 15)
    else:
        # Place it lower, overlapping slightly
        ax_mini = fig.add_axes([mini_left, 0.01, mini_w, mini_h],
                               projection='3d', facecolor='white')
        draw_mini_shaded(ax_mini, valid_verts, faces, elev + 5, azim + 15)

    plt.savefig(output_path, dpi=300, facecolor='white', bbox_inches='tight',
                pad_inches=0.05)
    plt.close(fig)


def main():
    # ─── TASK A: Update JSON with found_in ────────────────────────────────────
    with open(JSON_PATH, 'r') as f:
        library = json.load(f)

    updated_count = 0
    for geom in library:
        name = geom["name"]
        if name in FOUND_IN:
            geom["found_in"] = FOUND_IN[name]
            updated_count += 1
        else:
            print(f"  WARNING: No found_in mapping for '{name}'")

    with open(JSON_PATH, 'w') as f:
        json.dump(library, f, indent=2, ensure_ascii=False)

    print(f"TASK A: Updated {updated_count}/{len(library)} geometries with found_in data.")

    # ─── TASK B: Generate images ──────────────────────────────────────────────
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    img_count = 0

    for geom in library:
        name = geom["name"]
        N = geom["N"]
        fname = f"{N:02d}_{snake_case(name)}.png"
        output_path = os.path.join(OUTPUT_DIR, fname)

        print(f"  Generating: {fname} ...", end=" ", flush=True)
        try:
            generate_image(geom, output_path)
            img_count += 1
            print("OK")
        except Exception as e:
            print(f"FAILED: {e}")
            import traceback
            traceback.print_exc()

    print(f"\nTASK B: Generated {img_count}/{len(library)} images in {OUTPUT_DIR}")
    return img_count


if __name__ == "__main__":
    total = main()
    print(f"\nDone. {total} images generated.")
