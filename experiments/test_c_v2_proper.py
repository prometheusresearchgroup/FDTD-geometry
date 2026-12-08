"""TEST C v2 — Proper distinguishability test on 7-cavity chain.

Fixes from v1:
  - Threshold = noise_std * sqrt(2*dim) * 1.2 (correct for d-dim Gaussian noise)
  - 7-cavity chain matching paper architecture (ICO, OCTA, TETRA alternating)
  - 256x96x96 grid for cavity resolution
  - 3000 steps so signal propagates through full chain
  - 30 configs across f1, f2 input space

Output: results_test_c_v2/test_c_v2_results.json
"""

import json
import math
import os
import sys
import time
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tpu_resim_engine import (
    EMFDTD3D, C_LIGHT,
    get_icosahedron_faces, get_octahedron_faces, get_tetrahedron_faces,
    build_polyhedral_cavity, get_vertex_positions,
    injection_gaussian,
)


NX, NY, NZ = 256, 96, 96
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / 128 * 2     # match earlier dx scale
R_CELLS = 16
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
STEPS = 3000
SAMPLE_EVERY = 4

N_CONFIGS = 30
SNR_DB_LEVELS = [10, 20, 40]
RNG_SEED = 20260509

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_c_v2")
os.makedirs(OUT_DIR, exist_ok=True)


def build_chain_7cavity(sim):
    """ICO -> OCTA -> TETRA -> ICO -> OCTA -> TETRA -> ICO along x-axis."""
    cy, cz = NY // 2, NZ // 2
    spacing = NX // 8
    centers = [(spacing * (i + 1), cy, cz) for i in range(7)]
    geom_seq = [
        get_icosahedron_faces(),
        get_octahedron_faces(),
        get_tetrahedron_faces(),
        get_icosahedron_faces(),
        get_octahedron_faces(),
        get_tetrahedron_faces(),
        get_icosahedron_faces(),
    ]
    geom_names = ["ico", "octa", "tetra", "ico", "octa", "tetra", "ico"]

    all_vtx = {}
    for i, ((verts, faces), c, gname) in enumerate(zip(geom_seq, centers, geom_names)):
        build_polyhedral_cavity(sim, verts, faces, c, R_CELLS)
        vp = get_vertex_positions(verts, c, R_CELLS)
        for name, pos in vp.items():
            all_vtx[f"cav{i}_{gname}_{name}"] = pos

    return centers, all_vtx


def run_config(freq_a, freq_b):
    sim = EMFDTD3D(NX, NY, NZ, DX)
    centers, all_vtx = build_chain_7cavity(sim)

    state_accum = {name: 0.0 for name in all_vtx}
    n_samples = 0

    c0 = centers[0]
    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_gaussian(t, freq_a)
        sb = injection_gaussian(t, freq_b)

        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(c0[0] + R_CELLS * 0.4 * math.cos(angle))
            sy = int(c0[1] + R_CELLS * 0.4 * math.sin(angle))
            sz = c0[2]
            sx = max(1, min(NX-2, sx)); sy = max(1, min(NY-2, sy))
            sim.Ez[sx, sy, sz] += sa
            sim.Ez[sx, sy, sz + 1] += sb

        sim.step()

        if step >= STEPS // 2 and step % SAMPLE_EVERY == 0:
            n_samples += 1
            for name, (vx, vy, vz) in all_vtx.items():
                vx = max(0, min(NX-1, vx)); vy = max(0, min(NY-1, vy)); vz = max(0, min(NZ-1, vz))
                state_accum[name] += sim.field_magnitude_at(vx, vy, vz) ** 2

    state_vec = np.array([math.sqrt(state_accum[n] / max(n_samples, 1))
                          for n in sorted(all_vtx)])
    return state_vec, time.monotonic() - t0


def count_clusters_proper(states, snr_db, rng, n_trials=20):
    """Threshold = noise_std * sqrt(2*dim) * 1.2 — accounts for d-dim noise inflation."""
    states = np.asarray(states)
    dim = states.shape[1]
    signal_rms = np.sqrt(np.mean(states ** 2))
    noise_std = signal_rms / (10 ** (snr_db / 20))
    threshold = noise_std * math.sqrt(2 * dim) * 1.2

    cluster_counts = []
    for _ in range(n_trials):
        noisy = states + rng.normal(0, noise_std, states.shape)
        labels = -np.ones(len(noisy), dtype=int)
        next_label = 0
        for i in range(len(noisy)):
            if labels[i] >= 0:
                continue
            labels[i] = next_label
            for j in range(i+1, len(noisy)):
                if labels[j] < 0 and np.linalg.norm(noisy[i] - noisy[j]) < threshold:
                    labels[j] = next_label
            next_label += 1
        cluster_counts.append(int(labels.max() + 1))
    return float(np.mean(cluster_counts)), float(np.std(cluster_counts)), float(threshold)


def main():
    print(f"TEST C v2 — 7-cavity chain at {NX}x{NY}x{NZ}")
    print(f"  N_configs={N_CONFIGS}, SNR levels={SNR_DB_LEVELS} dB")
    print(f"  R_cells={R_CELLS}, fundamental={F_FUNDAMENTAL/1e9:.3f} GHz")

    rng = np.random.default_rng(RNG_SEED)
    f_min, f_max = 0.5 * F_FUNDAMENTAL, 2.0 * F_FUNDAMENTAL
    configs = [(rng.uniform(f_min, f_max), rng.uniform(f_min, f_max))
               for _ in range(N_CONFIGS)]

    state_vectors, runtimes = [], []
    for i, (fa, fb) in enumerate(configs):
        sv, rt = run_config(fa, fb)
        state_vectors.append(sv)
        runtimes.append(rt)
        if (i + 1) % 5 == 0:
            print(f"  [{i+1}/{N_CONFIGS}] avg run time {np.mean(runtimes):.1f}s  "
                  f"projected total {np.mean(runtimes)*N_CONFIGS/60:.1f} min")

    state_vectors = np.array(state_vectors)
    print(f"\nState vector dim: {state_vectors.shape[1]}")

    snr_results = {}
    for snr in SNR_DB_LEVELS:
        mean_n, std_n, thr = count_clusters_proper(state_vectors, snr, rng)
        snr_results[snr] = {
            "distinguishable_states_mean": mean_n,
            "std": std_n,
            "threshold_used": thr,
        }
        print(f"  SNR={snr} dB: {mean_n:.1f} ± {std_n:.1f} clusters (threshold={thr:.2e})")

    out_path = os.path.join(OUT_DIR, "test_c_v2_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "C_v2", "date": "2026-05-09",
            "config": {
                "NX": NX, "NY": NY, "NZ": NZ,
                "n_cavities": 7, "cavity_sequence": "ico-octa-tetra-ico-octa-tetra-ico",
                "n_configs": N_CONFIGS, "snr_db_levels": SNR_DB_LEVELS,
                "rng_seed": RNG_SEED,
                "state_vector_dim": int(state_vectors.shape[1]),
                "threshold_formula": "noise_std * sqrt(2*dim) * 1.2",
            },
            "input_configs_hz": configs,
            "state_vectors": state_vectors.tolist(),
            "snr_results": snr_results,
        }, f, indent=2)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
