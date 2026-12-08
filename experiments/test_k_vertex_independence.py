"""TEST K — Vertex independence / cross-talk (the N-ary architecture gate).

The "fingerprint distinguishability" claims and the "100 distinguishable
states per cavity" patent claim depend on vertices being independent
readout channels. If vertices are highly correlated (degenerate modes
excite multiple vertices in lockstep), then N vertices ≠ N independent
channels and the architecture's information-density claim fails.

Protocol: drive ONE vertex at a time with a Gaussian pulse, record the
E-field response at ALL vertices over time. This builds an N×N response
matrix per (shape, frequency). The effective rank of this matrix
(count of singular values above 1% of max) is the true independent-channel
count.

Pass criterion: effective rank ≥ 0.5 × N for the "sorter" / "memory" /
"mixer" geometries we claim. Below that threshold, vertices are too
correlated to function as independent readouts.

Test the three load-bearing geometries: bicone (10 verts), octahedron
(6 verts), trigonal_pyramidal (4 verts). Also includes square_planar (4)
and bicone_asymmetric (10) for completeness.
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
)


SHAPE_VERTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "cipher_candidate_verts.json")

CANDIDATES = ["bicone", "octahedron", "trigonal_pyramidal", "square_planar", "bicone_asymmetric"]

NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 4000

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_k")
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


def gaussian_pulse(t, freq=F_FUNDAMENTAL, t_peak=None, t_width=None):
    if t_width is None:
        t_width = 5.0 / freq
    if t_peak is None:
        t_peak = 4 * t_width
    envelope = math.exp(-0.5 * ((t - t_peak) / t_width) ** 2)
    return envelope * math.sin(2 * math.pi * freq * t)


def run_single_drive(shape_name, drive_vertex_idx):
    """Drive one vertex with Gaussian pulse, measure all vertices' time series."""
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape(shape_name)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    vtx_pos = get_vertex_positions(verts, center, R_CELLS)
    vtx_names = sorted(vtx_pos.keys())

    # Drive at the chosen vertex's position
    drive_name = vtx_names[drive_vertex_idx]
    dx, dy, dz = vtx_pos[drive_name]
    dx = max(1, min(NX - 2, dx)); dy = max(1, min(NY - 2, dy)); dz = max(1, min(NZ - 2, dz))

    series = {n: np.zeros(STEPS, dtype=np.float64) for n in vtx_names}

    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = gaussian_pulse(t)
        sim.Ez[dx, dy, dz] += sa
        sim.step()
        for name in vtx_names:
            vx, vy, vz = vtx_pos[name]
            vx = max(0, min(NX - 1, vx)); vy = max(0, min(NY - 1, vy)); vz = max(0, min(NZ - 1, vz))
            series[name][step] = sim.field_magnitude_at(vx, vy, vz)

    elapsed = time.monotonic() - t0

    # Energy per vertex (post-transient)
    skip = STEPS // 2
    energies = {n: float(np.sum(series[n][skip:] ** 2)) for n in vtx_names}

    # Spectrum per vertex
    spectra = {}
    for name in vtx_names:
        sig = series[name][skip:]
        sig = sig - np.mean(sig)
        sig = sig * np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig)) ** 2
        # Compress to 50 frequency bins for matrix analysis
        bin_size = max(1, len(spec) // 50)
        binned = np.array([spec[i:i + bin_size].sum() for i in range(0, len(spec), bin_size)])
        spectra[name] = binned[:50]

    return {
        "drive_vertex_idx": drive_vertex_idx,
        "drive_vertex_name": drive_name,
        "wall_time_s": elapsed,
        "vertex_names": vtx_names,
        "energy_per_vertex": energies,
        "spectrum_per_vertex_50bins": {n: spectra[n].tolist() for n in vtx_names},
    }


def analyze_independence(per_drive_results):
    """Build the response matrix and compute effective rank.

    Two flavors:
      A) Energy matrix M[i,j] = energy at vertex j when driving vertex i (N×N)
      B) Concatenated spectrum matrix M[i, j*50:j*50+50] = binned spectrum
         at vertex j when driving vertex i (N × 50N)
    Effective rank = count of singular values > 1% of max.
    """
    vtx_names = per_drive_results[0]["vertex_names"]
    N = len(vtx_names)

    # A) Energy matrix
    energy_mat = np.zeros((N, N))
    for r in per_drive_results:
        i = r["drive_vertex_idx"]
        for j, name in enumerate(vtx_names):
            energy_mat[i, j] = r["energy_per_vertex"][name]

    # B) Spectrum matrix
    spec_mat = np.zeros((N, 50 * N))
    for r in per_drive_results:
        i = r["drive_vertex_idx"]
        for j, name in enumerate(vtx_names):
            sp = np.array(r["spectrum_per_vertex_50bins"][name])
            spec_mat[i, j * 50:j * 50 + 50] = sp[:50] if len(sp) >= 50 else \
                np.pad(sp, (0, 50 - len(sp)))

    # Normalize rows to unit norm before SVD (so amplitude differences don't dominate rank)
    e_norm = energy_mat / (np.linalg.norm(energy_mat, axis=1, keepdims=True) + 1e-30)
    s_norm = spec_mat / (np.linalg.norm(spec_mat, axis=1, keepdims=True) + 1e-30)

    # SVD-derived effective rank
    sv_e = np.linalg.svd(e_norm, compute_uv=False)
    sv_s = np.linalg.svd(s_norm, compute_uv=False)
    eff_rank_e = int(np.sum(sv_e > 0.01 * sv_e.max()))
    eff_rank_s = int(np.sum(sv_s > 0.01 * sv_s.max()))

    # Correlation between vertex response patterns (column vectors of energy_mat)
    if N > 1:
        cols = energy_mat
        norms = np.linalg.norm(cols, axis=0) + 1e-30
        corr = (cols.T @ cols) / np.outer(norms, norms)
        # Average off-diagonal correlation (closer to 0 = more independent)
        off = corr[~np.eye(N, dtype=bool)]
        mean_corr = float(np.mean(np.abs(off)))
    else:
        mean_corr = 0.0
        corr = np.array([[1.0]])

    return {
        "n_vertices": N,
        "energy_matrix_singular_values": sv_e.tolist(),
        "spectrum_matrix_singular_values": sv_s.tolist(),
        "effective_rank_energy": eff_rank_e,
        "effective_rank_spectrum": eff_rank_s,
        "rank_ratio_energy": eff_rank_e / N,
        "rank_ratio_spectrum": eff_rank_s / N,
        "mean_abs_offdiag_correlation_energy": mean_corr,
        "energy_matrix": energy_mat.tolist(),
        "correlation_matrix_energy": corr.tolist(),
    }


def main():
    print(f"TEST K — Vertex independence / cross-talk")
    print(f"  Candidates: {CANDIDATES}")
    print(f"  Grid: {NX}^3, R_cells={R_CELLS}")
    print()

    all_results = {}
    for shape in CANDIDATES:
        verts, faces = load_shape(shape)
        n_verts = len(verts)
        print(f"  === {shape} ({n_verts} vertices) ===")
        per_drive = []
        for vi in range(n_verts):
            r = run_single_drive(shape, vi)
            per_drive.append(r)
            print(f"    drive vtx {vi:02d}: wall={r['wall_time_s']:.0f}s")
        analysis = analyze_independence(per_drive)
        all_results[shape] = {
            "per_drive": per_drive,
            "analysis": analysis,
        }
        print(f"    eff_rank (energy)   = {analysis['effective_rank_energy']}/{n_verts}  "
              f"({100*analysis['rank_ratio_energy']:.0f}%)")
        print(f"    eff_rank (spectrum) = {analysis['effective_rank_spectrum']}/{n_verts}  "
              f"({100*analysis['rank_ratio_spectrum']:.0f}%)")
        print(f"    mean |off-diag corr| = {analysis['mean_abs_offdiag_correlation_energy']:.3f}")

    # Verdicts
    print(f"\n=== VERDICTS ===")
    for shape, data in all_results.items():
        a = data["analysis"]
        N = a["n_vertices"]
        if a["rank_ratio_spectrum"] >= 0.5:
            verdict = "INDEPENDENT (≥50% of vertices yield independent channels)"
        elif a["rank_ratio_spectrum"] >= 0.25:
            verdict = "PARTIALLY DEGENERATE (25–50%)"
        else:
            verdict = "STRONGLY DEGENERATE (<25%)"
        print(f"  {shape:<22} N={N:>2}  rank/N={a['rank_ratio_spectrum']:.2f}  {verdict}")

    out_path = os.path.join(OUT_DIR, "test_k_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "K", "date": "2026-05-10",
            "config": {
                "candidates": CANDIDATES,
                "grid": [NX, NY, NZ], "R_cells": R_CELLS, "steps": STEPS,
                "drive_freq_hz": F_FUNDAMENTAL,
            },
            "results": all_results,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
