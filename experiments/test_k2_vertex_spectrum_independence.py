"""TEST K2 — Vertex spectrum independence under F-2 drive (replaces K).

Test K drove each vertex directly with a Gaussian pulse, then measured
the energy at all vertices. The result was a near-diagonal matrix
(diagonal ~65000, off-diag ~1e-6 to 1e-9), and SVD trivially gave rank=N.
That's a measurement of "drive geometry isolates to driven vertex" — a
near-tautology — not a measurement of vertex independence under coherent
F-2-style drive. Patent 5/7's "100 distinguishable states" claim needs
the latter.

K2 uses F-2's drive protocol exactly: 3 source points on a circle at
R*0.5, all driven coherently with a duty-cycled sine. Captures per-vertex
time series (length STEPS//SAMPLE_EVERY). FFTs each. Builds an
[N_vertices × spectrum_bins] matrix. Computes:

  - SVD → effective rank (count of singular values > 1% of max)
  - Pairwise vertex-spectrum cosine similarity (off-diagonal magnitude)
  - Singular value distribution (do they decay slowly or sharply?)

Pass criterion for "N independent channels":
  - Effective rank ≥ N/2
  - Mean off-diagonal cosine similarity < 0.7

If a shape has high cross-vertex correlation (ρ ≥ 0.9) and rank ≪ N,
the "vertex count" framing fails and we should claim distinguishability
from the spectrum bins themselves, not from vertex multiplicity.

Shapes: bicone (10), octahedron (6), trig_pyramidal (4), square_planar (4).
1 run per shape × 4 shapes × ~150s = ~10 min wall under contention.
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
    EMFDTD3D, C_LIGHT,
    get_octahedron_faces,
    build_polyhedral_cavity, get_vertex_positions,
    injection_pulsed_ft,
)


SHAPE_VERTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "cipher_candidate_verts.json")
CANDIDATES = ["bicone", "octahedron", "trigonal_pyramidal", "square_planar"]

NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2

DRIVE_DECOH = 0.10
DRIVE_FREQ = 0.75 * F_FUNDAMENTAL

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_k2")
os.makedirs(OUT_DIR, exist_ok=True)


def load_shape(shape_name):
    if shape_name == "octahedron":
        return get_octahedron_faces()
    with open(SHAPE_VERTS_PATH) as f:
        sv = json.load(f)
    verts = np.array(sv[shape_name], dtype=float)
    max_norm = max(np.linalg.norm(v) for v in verts)
    if max_norm > 0:
        verts = verts / max_norm
    try:
        hull = ConvexHull(verts)
        faces = [tuple(s) for s in hull.simplices]
    except Exception:
        verts_p = verts + np.random.normal(0, 1e-6, verts.shape)
        hull = ConvexHull(verts_p)
        faces = [tuple(s) for s in hull.simplices]
    return verts, faces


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
        # F-2 drive protocol: 3 source points on circle at R*0.5, coherent
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(center[0] + R_CELLS * 0.5 * math.cos(angle))
            sy = int(center[1] + R_CELLS * 0.5 * math.sin(angle))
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
    # Build per-vertex spectrum matrix
    n_bins = 200  # fixed bin count for fair comparison across shapes
    spec_matrix = []
    rms_per_vertex = []
    for name in vtx_names:
        sig = np.array(series[name], dtype=np.float64)
        skip = len(sig) // 2
        sig = sig[skip:]
        rms_per_vertex.append(float(np.sqrt(np.mean(sig ** 2))))
        sig = sig - np.mean(sig)
        sig = sig * np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig)) ** 2
        # Bin spectrum into n_bins log-spaced bins for shape-independent comparison
        if len(spec) > n_bins:
            chunk = len(spec) // n_bins
            binned = np.array([spec[i * chunk:(i + 1) * chunk].sum() for i in range(n_bins)])
        else:
            binned = np.pad(spec, (0, max(0, n_bins - len(spec))))[:n_bins]
        spec_matrix.append(binned)

    spec_matrix = np.array(spec_matrix)  # (N_vertices, n_bins)
    N = len(vtx_names)

    # Normalize each row to unit L2 norm (so amplitude variation doesn't dominate similarity)
    row_norms = np.linalg.norm(spec_matrix, axis=1, keepdims=True) + 1e-30
    spec_norm = spec_matrix / row_norms

    # SVD on normalized matrix
    sv = np.linalg.svd(spec_norm, compute_uv=False)
    sv_max = sv.max() if len(sv) > 0 else 1.0
    eff_rank_1pct = int(np.sum(sv > 0.01 * sv_max))
    eff_rank_5pct = int(np.sum(sv > 0.05 * sv_max))
    eff_rank_10pct = int(np.sum(sv > 0.10 * sv_max))

    # Pairwise cosine similarity between vertex spectra
    cos_sim = spec_norm @ spec_norm.T
    if N > 1:
        off = cos_sim[~np.eye(N, dtype=bool)]
        mean_cos = float(np.mean(np.abs(off)))
        max_cos = float(np.max(np.abs(off)))
    else:
        mean_cos = 0.0
        max_cos = 0.0

    return {
        "shape": shape_name,
        "n_vertices": N,
        "vertex_names": vtx_names,
        "rms_per_vertex": rms_per_vertex,
        "wall_time_s": elapsed,
        "singular_values": sv.tolist(),
        "effective_rank_1pct_threshold": eff_rank_1pct,
        "effective_rank_5pct_threshold": eff_rank_5pct,
        "effective_rank_10pct_threshold": eff_rank_10pct,
        "rank_ratio_1pct": eff_rank_1pct / N,
        "rank_ratio_5pct": eff_rank_5pct / N,
        "mean_abs_offdiag_cosine_similarity": mean_cos,
        "max_abs_offdiag_cosine_similarity": max_cos,
        "pairwise_cosine_similarity_matrix": cos_sim.tolist(),
    }


def main():
    print(f"TEST K2 — Vertex spectrum independence under F-2 drive")
    print(f"  Drive: decoh={DRIVE_DECOH}, freq={DRIVE_FREQ/1e9:.2f} GHz, "
          f"3-source-point F-2 protocol")
    print(f"  Shapes: {CANDIDATES}")
    print()

    results = []
    for shape in CANDIDATES:
        print(f"  Running {shape}...")
        r = run_shape(shape)
        results.append(r)
        N = r["n_vertices"]
        sv_str = ", ".join(f"{s:.3f}" for s in r["singular_values"])
        print(f"    n_verts={N}  wall={r['wall_time_s']:.0f}s")
        print(f"    SVs (norm): [{sv_str}]")
        print(f"    eff_rank: 1%={r['effective_rank_1pct_threshold']}/{N}  "
              f"5%={r['effective_rank_5pct_threshold']}/{N}  "
              f"10%={r['effective_rank_10pct_threshold']}/{N}")
        print(f"    pairwise cosine sim: mean|off-diag|={r['mean_abs_offdiag_cosine_similarity']:.3f}  "
              f"max={r['max_abs_offdiag_cosine_similarity']:.3f}")
        print()

    # Verdicts
    print(f"=== VERDICTS ===")
    for r in results:
        N = r["n_vertices"]
        ratio_5 = r["rank_ratio_5pct"]
        mean_cos = r["mean_abs_offdiag_cosine_similarity"]
        if ratio_5 >= 0.75 and mean_cos < 0.5:
            verdict = "INDEPENDENT (rank ≥ 75%, mean cos < 0.5)"
        elif ratio_5 >= 0.5 and mean_cos < 0.7:
            verdict = "PARTIALLY INDEPENDENT (rank ≥ 50%, mean cos < 0.7)"
        elif ratio_5 >= 0.25:
            verdict = "MODESTLY CORRELATED (rank 25–50%)"
        else:
            verdict = "STRONGLY CORRELATED (rank < 25%) — vertex count overstates information"
        print(f"  {r['shape']:<22} N={N:>2}  rank/N (5%)={ratio_5:.2f}  meanCos={mean_cos:.2f}  {verdict}")

    # Patent claim implication
    print(f"\n=== PATENT IMPLICATION ===")
    bicone = next((r for r in results if r["shape"] == "bicone"), None)
    if bicone:
        N = bicone["n_vertices"]
        eff_rank = bicone["effective_rank_5pct_threshold"]
        print(f"  Patent 5 'distinguishable states per cavity per cycle' depends on:")
        print(f"    (a) bicone effective rank under F-2 drive: {eff_rank}/{N} = {100*eff_rank/N:.0f}%")
        print(f"    (b) ~10 peaks per vertex spectrum (F-2 default top_n)")
        print(f"    => states ≈ rank × peaks_per_vertex = {eff_rank * 10}")
        print(f"  vs original claim of ~100 (10 verts × ~10 peaks).")

    out_path = os.path.join(OUT_DIR, "test_k2_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "K2", "date": "2026-05-10",
            "config": {
                "candidates": CANDIDATES,
                "grid": [NX, NY, NZ], "R_cells": R_CELLS, "steps": STEPS,
                "drive_decoh": DRIVE_DECOH, "drive_freq_hz": DRIVE_FREQ,
            },
            "results": results,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
