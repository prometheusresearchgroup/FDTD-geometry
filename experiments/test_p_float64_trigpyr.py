"""TEST P — Float64 re-run of trigonal_pyramidal (effective vertex count).

Test K's energy matrix showed trigonal_pyramidal vertices 2 and 3 sitting
at ~101 vs vertices 0 and 1 at ~65000 — a 650× ratio that, combined with
the F-2 noise floor of ~1e-9, suggested those vertices are at numerical
noise floor. Test K2 confirmed via SVD: rank 3/4 with the smallest SV at
0.020 (well below the 1% threshold of max=1.540).

Question: is that noise floor a property of float32 arithmetic in the
FDTD engine, or is it real signal (i.e., the cavity geometry genuinely
puts those vertex positions where modes have nodes)?

If float32: float64 should drop the noise floor by ~10⁹, recovering signal
in vertices 2 and 3. Effective vertex count = 4. Patent 7 linear-scaling
claim survives.

If geometric: float64 won't help; vertices 2 and 3 are at field nodes by
construction. Effective vertex count = 2. Patent 7 needs revision.

Protocol: re-run K2's vertex-spectrum-independence test on trigonal_pyramidal
ONLY, using the float64 engine. Compare singular values, ranks, mean
cosine similarity to K2's float32 result. Bicone is included as a control
(should give similar SVs in float32 and float64).

2 shapes × ~150s solo at 128³ → ~10 min wall under contention.
"""

import json
import math
import os
import sys
import time
import numpy as np
from scipy.spatial import ConvexHull

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tpu_resim_engine_f64 import (
    EMFDTD3D_F64, build_polyhedral_cavity_f64,
    get_vertex_positions, injection_pulsed_ft, C_LIGHT,
)


SHAPE_VERTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "cipher_candidate_verts.json")
CANDIDATES = ["trigonal_pyramidal", "bicone"]  # bicone as control

NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2

DRIVE_DECOH = 0.10
DRIVE_FREQ = 0.75 * F_FUNDAMENTAL

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_p")
os.makedirs(OUT_DIR, exist_ok=True)


def load_shape(shape_name):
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
    sim = EMFDTD3D_F64(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape(shape_name)
    interior, walls, n_int = build_polyhedral_cavity_f64(sim, verts, faces, center, R_CELLS)
    vtx_pos = get_vertex_positions(verts, center, R_CELLS)
    vtx_names = sorted(vtx_pos.keys())
    duty = 1.0 - DRIVE_DECOH

    series = {n: [] for n in vtx_names}
    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_pulsed_ft(t, DRIVE_FREQ, duty=duty)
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
    rms_per_vertex = []
    for name in vtx_names:
        sig = np.array(series[name], dtype=np.float64)
        skip = len(sig) // 2
        sig = sig[skip:]
        rms = float(np.sqrt(np.mean(sig ** 2)))
        rms_per_vertex.append(rms)
        sig = (sig - np.mean(sig)) * np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig)) ** 2
        if len(spec) > n_bins:
            chunk = len(spec) // n_bins
            binned = np.array([spec[i * chunk:(i + 1) * chunk].sum() for i in range(n_bins)])
        else:
            binned = np.pad(spec, (0, max(0, n_bins - len(spec))))[:n_bins]
        spec_matrix.append(binned)

    spec_matrix = np.array(spec_matrix)
    N = len(vtx_names)
    row_norms = np.linalg.norm(spec_matrix, axis=1, keepdims=True) + 1e-30
    spec_norm = spec_matrix / row_norms

    sv = np.linalg.svd(spec_norm, compute_uv=False)
    sv_max = sv.max() if len(sv) > 0 else 1.0
    eff_rank_1 = int(np.sum(sv > 0.01 * sv_max))
    eff_rank_5 = int(np.sum(sv > 0.05 * sv_max))

    cos_sim = spec_norm @ spec_norm.T
    if N > 1:
        off = cos_sim[~np.eye(N, dtype=bool)]
        mean_cos = float(np.mean(np.abs(off)))
    else:
        mean_cos = 0.0

    return {
        "shape": shape_name,
        "n_vertices": N,
        "rms_per_vertex": rms_per_vertex,
        "min_rms": min(rms_per_vertex),
        "max_rms": max(rms_per_vertex),
        "rms_dynamic_range_dB": 20 * math.log10(max(rms_per_vertex) / max(min(rms_per_vertex), 1e-50)),
        "wall_time_s": elapsed,
        "singular_values": sv.tolist(),
        "effective_rank_1pct": eff_rank_1,
        "effective_rank_5pct": eff_rank_5,
        "mean_offdiag_cosine_sim": mean_cos,
    }


def main():
    print(f"TEST P — Float64 vertex-spectrum independence (trig_pyramidal noise floor)")
    print(f"  Shapes: {CANDIDATES}")
    print()

    results = []
    for shape in CANDIDATES:
        print(f"  Running {shape} (float64)...")
        r = run_shape(shape)
        results.append(r)
        print(f"    n_verts={r['n_vertices']}, wall={r['wall_time_s']:.0f}s")
        print(f"    RMS per vertex (sorted): {sorted(r['rms_per_vertex'])}")
        print(f"    RMS dynamic range: {r['rms_dynamic_range_dB']:.1f} dB")
        print(f"    Singular values: {[f'{s:.3f}' for s in r['singular_values']]}")
        print(f"    eff_rank: 1%={r['effective_rank_1pct']}/{r['n_vertices']}  "
              f"5%={r['effective_rank_5pct']}/{r['n_vertices']}")
        print(f"    mean off-diag cos sim: {r['mean_offdiag_cosine_sim']:.3f}")

    # Compare trig_pyramidal float64 vs K2 float32
    trig_p = next((r for r in results if r["shape"] == "trigonal_pyramidal"), None)
    print(f"\n=== TRIGONAL_PYRAMIDAL: float32 vs float64 ===")
    print(f"  K2 (float32) result: SVs=[1.540, 1.234, 0.324, 0.020], rank=3/4 (5%), mean cos=0.45")
    if trig_p:
        sv = trig_p["singular_values"]
        print(f"  P  (float64) result: SVs=[{', '.join(f'{s:.3f}' for s in sv)}], "
              f"rank={trig_p['effective_rank_5pct']}/4 (5%), mean cos={trig_p['mean_offdiag_cosine_sim']:.3f}")
        if trig_p["effective_rank_5pct"] == 4 and min(sv) > 0.05 * max(sv):
            verdict = ("FLOAT32 NOISE FLOOR — float64 recovers all 4 vertices. "
                       "trig_pyramidal effective N=4. Patent 7 linear-scaling survives.")
        elif trig_p["effective_rank_5pct"] >= 3:
            verdict = ("PARTIAL RECOVERY — float64 helps but rank still < 4. "
                       "Some vertex(es) are at geometric mode nodes, not just precision noise.")
        else:
            verdict = ("GEOMETRIC, NOT NUMERICAL — float64 doesn't help. "
                       "trig_pyramidal vertices are at mode nodes by construction. "
                       "Effective N = 2 confirmed. Patent 7 must use effective vertex count.")
        print(f"\n  VERDICT: {verdict}")
    else:
        verdict = "INDETERMINATE (trig_pyramidal not in results)"

    out_path = os.path.join(OUT_DIR, "test_p_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "P", "date": "2026-05-10",
            "config": {
                "engine": "EMFDTD3D_F64",
                "candidates": CANDIDATES,
                "grid": [NX, NY, NZ], "R_cells": R_CELLS, "steps": STEPS,
                "drive_decoh": DRIVE_DECOH, "drive_freq_hz": DRIVE_FREQ,
            },
            "results": results,
            "verdict": verdict,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
