"""TEST C — Distinguishable state count under realistic measurement noise.

Tests whether the "95 readout states from 7 cavities" claim survives
measurement noise. Generates many input configurations, runs each through
a 3-cavity reference chain, measures vertex readouts, then sweeps SNR
levels to count distinguishable output clusters.

Reduced from 7-cavity to 3-cavity (icosa-octa-tetra) at 64^3 for tractable
runtime — sufficient to validate methodology and infer scaling. A full
7-cavity 128^3 version can be queued separately.

Output: results_test_c/test_c_results.json
- state vectors per input config
- distinguishable state count at SNR = 10, 20, 40 dB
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


N = 64
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / N * 2
R_CELLS = int(CAVITY_RADIUS_M / DX)
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
STEPS = 800
SAMPLE_EVERY = 4

N_CONFIGS = 30
SNR_DB_LEVELS = [10, 20, 40]
RNG_SEED = 20260509

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_c")
os.makedirs(OUT_DIR, exist_ok=True)


def build_chain_3cavity(sim):
    """Place 3 cavities — icosa, octa, tetra — along the x-axis."""
    span = N // 4
    cy, cz = N // 2, N // 2
    centers = [(span, cy, cz), (2 * span, cy, cz), (3 * span, cy, cz)]
    geoms = [get_icosahedron_faces(), get_octahedron_faces(), get_tetrahedron_faces()]
    cavity_R = max(6, R_CELLS // 2)
    all_vtx = {}
    for i, ((verts, faces), c) in enumerate(zip(geoms, centers)):
        build_polyhedral_cavity(sim, verts, faces, c, cavity_R)
        vp = get_vertex_positions(verts, c, cavity_R)
        for name, pos in vp.items():
            all_vtx[f"cav{i}_{name}"] = pos
    return centers, all_vtx, cavity_R


def run_config(freq_a, freq_b):
    sim = EMFDTD3D(N, N, N, DX)
    centers, all_vtx, cavity_R = build_chain_3cavity(sim)

    state_accum = {name: 0.0 for name in all_vtx}
    n_samples = 0
    t0 = time.monotonic()

    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_gaussian(t, freq_a)
        sb = injection_gaussian(t, freq_b)

        c0 = centers[0]
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(c0[0] + cavity_R * 0.4 * math.cos(angle))
            sy = int(c0[1] + cavity_R * 0.4 * math.sin(angle))
            sz = c0[2]
            sx = max(1, min(N-2, sx)); sy = max(1, min(N-2, sy))
            sim.Ez[sx, sy, sz] += sa
            sim.Ez[sx, sy, sz + 1] += sb

        sim.step()

        if step >= STEPS // 2 and step % SAMPLE_EVERY == 0:
            n_samples += 1
            for name, (vx, vy, vz) in all_vtx.items():
                vx = max(0, min(N-1, vx)); vy = max(0, min(N-1, vy)); vz = max(0, min(N-1, vz))
                state_accum[name] += sim.field_magnitude_at(vx, vy, vz) ** 2

    state_vec = np.array([math.sqrt(state_accum[n] / max(n_samples, 1)) for n in sorted(all_vtx)])
    return state_vec, time.monotonic() - t0


def count_clusters(states, snr_db, rng, n_trials=8):
    """States is (n_configs, dim). Add Gaussian noise, then count clusters
    using single-link with threshold = noise_std * 3."""
    states = np.asarray(states)
    signal_rms = np.sqrt(np.mean(states ** 2))
    noise_std = signal_rms / (10 ** (snr_db / 20))
    threshold = 3 * noise_std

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
    return float(np.mean(cluster_counts)), float(np.std(cluster_counts))


def main():
    print(f"TEST C — State distinguishability, 3-cavity chain, {N}^3 grid")
    print(f"  N_configs={N_CONFIGS}, SNR levels={SNR_DB_LEVELS} dB")

    rng = np.random.default_rng(RNG_SEED)
    f_min, f_max = 0.5 * F_FUNDAMENTAL, 2.0 * F_FUNDAMENTAL
    configs = []
    for _ in range(N_CONFIGS):
        fa = rng.uniform(f_min, f_max)
        fb = rng.uniform(f_min, f_max)
        configs.append((fa, fb))

    state_vectors = []
    runtimes = []
    for i, (fa, fb) in enumerate(configs):
        sv, rt = run_config(fa, fb)
        state_vectors.append(sv)
        runtimes.append(rt)
        if (i + 1) % 5 == 0:
            print(f"  [{i+1}/{N_CONFIGS}] avg run time {np.mean(runtimes):.1f}s")

    state_vectors = np.array(state_vectors)

    snr_results = {}
    for snr in SNR_DB_LEVELS:
        mean_n, std_n = count_clusters(state_vectors, snr, rng)
        snr_results[snr] = {"distinguishable_states_mean": mean_n, "std": std_n}
        print(f"  SNR={snr} dB: {mean_n:.1f} ± {std_n:.1f} distinguishable states")

    state_dim = int(state_vectors.shape[1])
    print(f"\n  state vector dim: {state_dim} (vertices across 3 cavities)")
    print(f"  total configs tried: {N_CONFIGS}")

    out_path = os.path.join(OUT_DIR, "test_c_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "C", "date": "2026-05-09",
            "config": {
                "N": N, "n_cavities": 3, "n_configs": N_CONFIGS,
                "snr_db_levels": SNR_DB_LEVELS, "rng_seed": RNG_SEED,
                "state_vector_dim": state_dim,
            },
            "input_configs_hz": configs,
            "state_vectors": state_vectors.tolist(),
            "snr_results": snr_results,
        }, f, indent=2)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
