#!/usr/bin/env python3
"""
Generate images for ALL 211 distortion family configurations.
Same style as the ideal-form images but organized by family.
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
from scipy.spatial import ConvexHull

DB_PATH = "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/geometric_distortion_database.json"
OUTPUT_DIR = "/root/rhetroiluso/prometheus_research_group/images/geometric library/"


def snake_case(name):
    s = name.lower()
    s = re.sub(r'[^a-z0-9]+', '_', s)
    return s.strip('_')


def get_edges_convex(vertices):
    verts = np.array(vertices)
    n = len(verts)
    if n < 2: return []
    if n == 2: return [(0, 1)]

    dims_used = [d for d in range(3) if np.std(verts[:, d]) > 1e-6]

    if len(dims_used) <= 2:
        if len(dims_used) < 2:
            return [(i, j) for i in range(n) for j in range(i+1, n)]
        pts_2d = verts[:, dims_used]
        try:
            hull2d = ConvexHull(pts_2d)
            edges = set()
            for simplex in hull2d.simplices:
                for i in range(len(simplex)):
                    for j in range(i+1, len(simplex)):
                        edges.add((min(simplex[i], simplex[j]), max(simplex[i], simplex[j])))
            if n <= 6:
                dists = [(np.linalg.norm(verts[i]-verts[j]), i, j) for i in range(n) for j in range(i+1, n)]
                dists.sort()
                min_d = dists[0][0]
                for d, i, j in dists:
                    if d < min_d * 1.5:
                        edges.add((min(i,j), max(i,j)))
            return list(edges)
        except:
            pass

    try:
        hull = ConvexHull(verts)
        edges = set()
        for simplex in hull.simplices:
            for i in range(len(simplex)):
                for j in range(i+1, len(simplex)):
                    edges.add((min(simplex[i], simplex[j]), max(simplex[i], simplex[j])))
        return list(edges)
    except:
        return [(i, j) for i in range(n) for j in range(i+1, n)]


def get_faces_convex(vertices):
    verts = np.array(vertices)
    n = len(verts)
    if n < 3: return []
    dims_used = [d for d in range(3) if np.std(verts[:, d]) > 1e-6]
    if len(dims_used) < 3:
        return []
    try:
        hull = ConvexHull(verts)
        return hull.simplices.tolist()
    except:
        return []


def draw_geometry_3d(ax, vertices, edges, elev, azim, is_mini=False):
    verts = np.array(vertices)
    ax.view_init(elev=elev, azim=azim)

    lw = 0.8 if not is_mini else 0.5
    for i, j in edges:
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
    verts = np.array(vertices)
    ax.view_init(elev=elev, azim=azim)

    if faces:
        tri_verts = [[verts[idx] for idx in face] for face in faces]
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
    edges = get_edges_convex(verts)
    faces = get_faces_convex(verts)

    elev, azim = 25, 30
    symmetry = "{" + ",".join(str(h) for h in harmonics) + "}"
    angles_str = ", ".join(f"{a}°" for a in char_angles[:6])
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

    # Mini shaded
    ax_mini = fig.add_axes([0.74, 0.02, 0.24, 0.28], projection='3d',
                           facecolor='white')
    draw_mini_shaded(ax_mini, verts, faces, elev + 5, azim + 15)

    # Filename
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

    print(f"Generating images for {len(database)} distortion configurations...")
    print(f"Output: {OUTPUT_DIR}")

    success = 0
    fail = 0
    current_family = None

    for idx, entry in enumerate(database):
        family = entry.get("family", "unknown")
        if family != current_family:
            current_family = family
            print(f"\n  {family}:")

        ok = generate_image(entry, idx, OUTPUT_DIR)
        if ok:
            success += 1
            if idx % 10 == 0:
                print(f"    [{idx+1}/{len(database)}] {entry['name'][:40]}")
        else:
            fail += 1
            print(f"    SKIP: {entry['name']}")

    print(f"\n  Generated: {success}")
    print(f"  Skipped:   {fail}")
    print(f"  Total:     {success + fail}")


if __name__ == "__main__":
    main()
