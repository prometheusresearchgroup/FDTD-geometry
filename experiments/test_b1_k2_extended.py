"""TEST B1 — K2 rank test on additional cell-layer candidates (Patent 5 expansion).

K2 + Test T together cover 10 shapes (bicone, octahedron, trig_pyramidal,
square_planar, prism_7/11/13, antiprism_8, dipyramid_12, 120cell). All are
axial-symmetric (single dominant axis). B1 expands to 4 high-symmetry
polyhedra with multiple equivalent axes:

  cuboctahedron      (12 verts, Archimedean, octahedral symmetry)
  icosahedron        (12 verts, Platonic, icosahedral symmetry)
  C60                (60 verts, truncated icosahedron, icosahedral)
  24-cell projection (24 verts, 4D regular polytope projected to 3D)

Stellated octahedron (originally planned) is non-convex and the engine's
build_polyhedral_cavity assumes a convex hull. The stella verts produce
a CUBE under ConvexHull, not the stella. Per test description engine-gap
note, B1 skips stella and reports it as a documented engine gap.

Protocol: F-2 drive (3 sources on a circle at R*0.5, in-phase, pulsed
sine at 1.125 GHz with duty = 1 - 0.10 = 0.90), measure per-vertex
E-field magnitude, FFT, bin to 200 bins, SVD of [N x 200] matrix.

Output: per-shape effective rank at 1% and 5% SV thresholds, top-10 SVs,
mean off-diagonal cosine similarity, peak count, RMS dynamic range,
wall time.

4 shapes x ~150s = ~10 min wall under contention. C60 (60 verts) is
the slowest because the sampling loop is O(N_verts).
"""

import json
import math
import os
import sys
import time
import numpy as np
from scipy.spatial import ConvexHull

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tpu_resim_engine import (
    EMFDTD3D, C_LIGHT, PHI,
    build_polyhedral_cavity, get_vertex_positions,
    injection_pulsed_ft,
)


NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2

DRIVE_DECOH = 0.10
DRIVE_FREQ = 0.75 * F_FUNDAMENTAL  # = 1.125 GHz

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_b1")
os.makedirs(OUT_DIR, exist_ok=True)

SHAPE_VERTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "cipher_candidate_verts.json")

CANDIDATES = ["cuboctahedron", "icosahedron", "C60_truncated_icos", "24cell_3D_proj"]


def get_cuboctahedron():
    """12 verts: midpoints of cube edges. Octahedral symmetry."""
    verts = []
    for x in (-1, 1):
        for y in (-1, 1):
            verts.append([x, y, 0])
            verts.append([x, 0, y])
            verts.append([0, x, y])
    verts = np.array(verts, dtype=float)
    # dedupe (shouldn't be needed but safe)
    seen = set()
    out = []
    for v in verts:
        k = tuple(round(float(x), 6) for x in v)
        if k not in seen:
            seen.add(k)
            out.append(v)
    verts = np.array(out, dtype=float)
    verts /= np.linalg.norm(verts[0])
    return verts


def get_icosahedron_verts():
    """12 verts of canonical icosahedron with golden-ratio coords."""
    verts = np.array([
        [0, 1, PHI], [0, -1, PHI], [0, 1, -PHI], [0, -1, -PHI],
        [1, PHI, 0], [-1, PHI, 0], [1, -PHI, 0], [-1, -PHI, 0],
        [PHI, 0, 1], [-PHI, 0, 1], [PHI, 0, -1], [-PHI, 0, -1],
    ], dtype=float)
    verts /= np.linalg.norm(verts[0])
    return verts


def get_C60_truncated_icos():
    """60 verts of the canonical truncated icosahedron (C60).

    Coords: even permutations of
        (0,        ±1,         ±3φ)
        (±1,       ±(2+φ),     ±2φ)
        (±φ,       ±2,         ±(2φ+1))
    where φ = (1+√5)/2. Yields 60 verts.
    """
    phi = PHI
    base_groups = [
        (0,       1,        3 * phi),
        (1,       2 + phi,  2 * phi),
        (phi,     2,        2 * phi + 1),
    ]
    verts = []

    def even_perms(a, b, c):
        # Even permutations of (a,b,c) — the 3 cyclic rotations.
        return [(a, b, c), (b, c, a), (c, a, b)]

    for (a, b, c) in base_groups:
        for perm in even_perms(a, b, c):
            for sx in (-1, 1) if perm[0] != 0 else (1,):
                for sy in (-1, 1) if perm[1] != 0 else (1,):
                    for sz in (-1, 1) if perm[2] != 0 else (1,):
                        verts.append([sx * perm[0], sy * perm[1], sz * perm[2]])
    # dedupe
    seen = set()
    unique = []
    for v in verts:
        k = tuple(round(float(x), 6) for x in v)
        if k not in seen:
            seen.add(k)
            unique.append(v)
    verts = np.array(unique, dtype=float)
    verts /= np.linalg.norm(verts[0])
    return verts


def get_24cell_3D_projection():
    """24 verts of the 4D 24-cell, projected to 3D by dropping the 4th axis.

    Canonical 24-cell verts in 4D:
      8 verts: (±1, 0, 0, 0) and permutations
      16 verts: (±½, ±½, ±½, ±½)

    Projection: drop the w axis. This collapses some 4D verts to coincident
    3D points (e.g., (0,0,0,±1) → (0,0,0)). We dedupe after projection;
    typical result is 18–24 distinct 3D points. We keep the unique 3D set
    and proceed; the cavity is the convex hull of these projected verts.
    """
    verts_4d = []
    # 8 axis verts
    for axis in range(4):
        for s in (-1, 1):
            v = [0, 0, 0, 0]
            v[axis] = s
            verts_4d.append(v)
    # 16 corner verts
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                for sw in (-1, 1):
                    verts_4d.append([sx * 0.5, sy * 0.5, sz * 0.5, sw * 0.5])

    # Project: drop w axis
    verts_3d = [v[:3] for v in verts_4d]
    # dedupe (collapses (0,0,0,±1) → (0,0,0) into single point at origin)
    seen = set()
    unique = []
    for v in verts_3d:
        k = tuple(round(float(x), 6) for x in v)
        if k not in seen:
            seen.add(k)
            unique.append(v)
    verts = np.array(unique, dtype=float)
    # normalize to max-radius = 1
    max_norm = max(np.linalg.norm(v) for v in verts)
    if max_norm > 0:
        verts = verts / max_norm
    return verts


def load_shape(shape_name):
    """Load verts and build faces from convex hull."""
    if shape_name == "cuboctahedron":
        verts = get_cuboctahedron()
    elif shape_name == "icosahedron":
        verts = get_icosahedron_verts()
    elif shape_name == "C60_truncated_icos":
        verts = get_C60_truncated_icos()
    elif shape_name == "24cell_3D_proj":
        verts = get_24cell_3D_projection()
    else:
        raise ValueError(f"Unknown shape: {shape_name}")

    try:
        hull = ConvexHull(verts)
        faces = [tuple(s) for s in hull.simplices]
    except Exception:
        verts_p = verts + np.random.normal(0, 1e-6, verts.shape)
        hull = ConvexHull(verts_p)
        faces = [tuple(s) for s in hull.simplices]
    return verts, faces


def find_top_peaks(spec, freqs, top_n=10, noise_floor_db=-30, min_sep_hz=5e7):
    spec = np.asarray(spec)
    if spec.max() <= 0:
        return []
    db = 10 * np.log10(spec / spec.max() + 1e-30)
    is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > noise_floor_db)
    cand = np.where(is_peak)[0] + 1
    cand = sorted(cand, key=lambda i: -spec[i])
    accepted = []
    for c in cand:
        if all(abs(freqs[c] - freqs[a]) > min_sep_hz for a in accepted):
            accepted.append(c)
        if len(accepted) >= top_n:
            break
    return [{"freq_hz": float(freqs[i]), "amp": float(np.sqrt(spec[i]))} for i in accepted]


def run_shape(shape_name):
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape(shape_name)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    vtx_pos = get_vertex_positions(verts, center, R_CELLS)
    vtx_names = sorted(vtx_pos.keys())
    duty = 1.0 - DRIVE_DECOH

    series = {n: [] for n in vtx_names}
    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_pulsed_ft(t, DRIVE_FREQ, duty=duty)
        # F-2 drive protocol: 3 source points on circle at R*0.5, in-phase
        for k in range(3):
            ang = 2 * math.pi * k / 3
            sx = int(center[0] + R_CELLS * 0.5 * math.cos(ang))
            sy = int(center[1] + R_CELLS * 0.5 * math.sin(ang))
            sz = center[2]
            sx = max(1, min(NX - 2, sx)); sy = max(1, min(NY - 2, sy))
            sim.Ez[sx, sy, sz] += sa
        sim.step()
        if step % SAMPLE_EVERY == 0:
            for name in vtx_names:
                vx, vy, vz = vtx_pos[name]
                vx = max(0, min(NX - 1, vx)); vy = max(0, min(NY - 1, vy)); vz = max(0, min(NZ - 1, vz))
                series[name].append(sim.field_magnitude_at(vx, vy, vz))
    elapsed = time.monotonic() - t0

    sample_dt = sim.dt * SAMPLE_EVERY
    n_bins = 200
    spec_matrix = []
    rms_per = []
    all_peak_freqs = []
    for name in vtx_names:
        sig = np.array(series[name], dtype=np.float64)
        skip = len(sig) // 2
        sig = sig[skip:]
        if len(sig) < 4:
            spec_matrix.append(np.zeros(n_bins))
            rms_per.append(0.0)
            continue
        rms_per.append(float(np.sqrt(np.mean(sig ** 2))))
        sig = (sig - np.mean(sig)) * np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig)) ** 2
        freqs = np.fft.rfftfreq(len(sig), d=sample_dt)
        peaks = find_top_peaks(spec, freqs, top_n=10)
        all_peak_freqs.extend(p["freq_hz"] for p in peaks)
        if len(spec) > n_bins:
            chunk = len(spec) // n_bins
            binned = np.array([spec[i * chunk:(i + 1) * chunk].sum() for i in range(n_bins)])
        else:
            binned = np.pad(spec, (0, max(0, n_bins - len(spec))))[:n_bins]
        spec_matrix.append(binned)

    spec_matrix = np.array(spec_matrix)
    N = len(vtx_names)
    n_unique = len(set(round(f / 1e8) for f in all_peak_freqs))

    row_norms = np.linalg.norm(spec_matrix, axis=1, keepdims=True) + 1e-30
    spec_norm = spec_matrix / row_norms
    sv = np.linalg.svd(spec_norm, compute_uv=False)
    sv_max = sv.max() if len(sv) > 0 else 1.0
    eff_rank_1 = int(np.sum(sv > 0.01 * sv_max))
    eff_rank_5 = int(np.sum(sv > 0.05 * sv_max))
    eff_rank_10 = int(np.sum(sv > 0.10 * sv_max))

    cos_sim = spec_norm @ spec_norm.T
    if N > 1:
        off = cos_sim[~np.eye(N, dtype=bool)]
        mean_cos = float(np.mean(np.abs(off)))
        max_cos = float(np.max(np.abs(off)))
    else:
        mean_cos = 0.0
        max_cos = 0.0

    rms_dyn_db = (20 * math.log10(max(rms_per) / max(min(rms_per), 1e-30))
                  if rms_per and min(rms_per) > 0 else float("inf"))

    return {
        "shape": shape_name,
        "n_vertices": N,
        "interior_cells": n_int,
        "wall_time_s": elapsed,
        "singular_values": sv.tolist(),
        "singular_values_top10": sv.tolist()[:10],
        "effective_rank_1pct": eff_rank_1,
        "effective_rank_5pct": eff_rank_5,
        "effective_rank_10pct": eff_rank_10,
        "rank_ratio_5pct": eff_rank_5 / N,
        "mean_abs_offdiag_cosine_sim": mean_cos,
        "max_abs_offdiag_cosine_sim": max_cos,
        "n_unique_peaks_100mhz_bins": n_unique,
        "rms_per_vertex_sorted": sorted(rms_per),
        "rms_dynamic_range_dB": rms_dyn_db,
    }


def main():
    print(f"TEST B1 — K2 rank test on cuboctahedron, icosahedron, C60, 24-cell")
    print(f"  Drive: decoh={DRIVE_DECOH}, freq={DRIVE_FREQ/1e9:.3f} GHz, F-2 3-source unison")
    print(f"  Grid: {NX}^3  R_cells={R_CELLS}  steps={STEPS}")
    print(f"  Skipping stellated octahedron — engine gap (non-convex cavity unsupported)")
    print()

    results = []
    for shape in CANDIDATES:
        print(f"  Running {shape}...")
        try:
            r = run_shape(shape)
        except Exception as e:
            print(f"    FAILED: {type(e).__name__}: {e}")
            results.append({"shape": shape, "error": str(e), "error_type": type(e).__name__})
            continue
        results.append(r)
        N = r["n_vertices"]
        sv_top = ", ".join(f"{s:.3f}" for s in r["singular_values_top10"][:5])
        print(f"    N={N}  wall={r['wall_time_s']:.0f}s  interior_cells={r['interior_cells']}")
        print(f"    SVs (top 5): [{sv_top}]")
        print(f"    eff_rank: 1%={r['effective_rank_1pct']}/{N}  "
              f"5%={r['effective_rank_5pct']}/{N}  "
              f"10%={r['effective_rank_10pct']}/{N}")
        print(f"    rank_ratio_5%={r['rank_ratio_5pct']:.2f}  "
              f"meanCos={r['mean_abs_offdiag_cosine_sim']:.3f}  "
              f"maxCos={r['max_abs_offdiag_cosine_sim']:.3f}")
        print(f"    n_unique_peaks={r['n_unique_peaks_100mhz_bins']}  "
              f"RMS_dyn_range={r['rms_dynamic_range_dB']:.1f} dB")
        print()

    # Verdicts
    print(f"=== VERDICTS ===")
    for r in results:
        if "error" in r:
            print(f"  {r['shape']:<24} ERROR: {r['error_type']}")
            continue
        N = r["n_vertices"]
        ratio_5 = r["rank_ratio_5pct"]
        mean_cos = r["mean_abs_offdiag_cosine_sim"]
        if ratio_5 >= 0.75 and mean_cos < 0.5:
            verdict = "INDEPENDENT (rank >= 75%, mean cos < 0.5)"
        elif ratio_5 >= 0.5 and mean_cos < 0.7:
            verdict = "PARTIAL (rank >= 50%, mean cos < 0.7)"
        elif ratio_5 >= 0.25:
            verdict = "MODESTLY CORRELATED (rank 25-50%)"
        else:
            verdict = "STRONGLY CORRELATED (rank < 25%)"
        print(f"  {r['shape']:<24} N={N:>3}  rank/N(5%)={ratio_5:.2f}  meanCos={mean_cos:.2f}  {verdict}")

    out_path = os.path.join(OUT_DIR, "test_b1_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "B1", "date": "2026-05-11",
            "config": {
                "candidates": CANDIDATES,
                "skipped": ["stellated_octahedron — non-convex, engine gap"],
                "grid": [NX, NY, NZ], "R_cells": R_CELLS, "steps": STEPS,
                "drive_decoh": DRIVE_DECOH, "drive_freq_hz": DRIVE_FREQ,
                "drive_mode": "unison",
            },
            "results": results,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
