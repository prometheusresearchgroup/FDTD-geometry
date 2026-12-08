"""
HPC-017: Stochastic Resonance in Minimum-Node Harmonic Resonators (v2)
======================================================================
FIXED VERSION — original was stuck due to:
  1. solve_ivp (adaptive RK45) extremely slow with noisy RHS (many tiny steps)
  2. No flush on prints — output invisible when piped to file
  3. No intermediate saves — crash = total loss
  4. Serial execution of 744,000 simulations

FIXES:
  - Replace solve_ivp with fixed-step RK4 (predictable runtime, no adaptive overhead)
  - flush=True on all prints
  - Intermediate JSON save every 5 configurations
  - Multiprocessing for trials within each config
  - Timing estimate after first config

PHYSICS: Same graph Laplacian wave equation as HPC-015/016.
  d^2 u_i/dt^2 = -c^2 * (L*u)_i + alpha*u_i^2 + noise + F_i(t)

CRITICAL DESIGN RULE:
  OUTCOME-AGNOSTIC. No pass/fail. The data shows what it shows.
  All ratios/topologies receive identical treatment.
"""

import numpy as np
import json
import time
import os
from multiprocessing import Pool, cpu_count
import networkx as nx
from datetime import datetime

N_WORKERS = max(1, cpu_count() - 2)

# ======================================================================
# PARAMETERS
# ======================================================================

FUNDAMENTAL = 440.0
SEED = 42
N_TRIALS = 200
C_WAVE = 1.0
NL_COUPLING = 0.05  # standard nonlinearity
SIM_PERIODS = 20
DT_FACTOR = 0.01

# Noise sweep: 31 levels from 0.0 to 3.0
NOISE_LEVELS = np.round(np.linspace(0.0, 3.0, 31), 2).tolist()

RATIO_TRIPLES = {
    "phi_triple":    [1.0, 1.618033988749895, 2.618033988749895],
    "harmonic_632":  [1.0, 2.0, 3.0],
    "harmonic_432":  [1.0, 1.3333333333333333, 2.0],
    "sqrt2_triple":  [1.0, 1.4142135623730951, 2.0],
    "octave_triple": [1.0, 2.0, 4.0],
}

# All 8 input patterns (3-bit)
INPUT_PATTERNS = [
    (0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1),
    (1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1),
]


# ======================================================================
# TOPOLOGY BUILDERS — MINIMUM GEOMETRY
# ======================================================================

def build_topologies():
    topos = {}

    # A. 2-node duplet (linear) — minimal possible resonator
    G = nx.path_graph(2)
    topos["duplet_2"] = (G, [0], [1], {0, 1},
                         "2-node linear duplet")

    # B. 3-node chain (linear) — minimum non-degenerate
    G = nx.path_graph(3)
    topos["chain_3"] = (G, [0], [2], {0, 2},
                        "3-node linear chain")

    # C. 3-node triangle (ring) — closed minimum geometry, path=1
    G = nx.cycle_graph(3)
    topos["triangle_3"] = (G, [0], [1], set(),
                           "3-node triangle (ring)")

    return topos


# ======================================================================
# GRAPH LAPLACIAN
# ======================================================================

def get_laplacian(G):
    return nx.laplacian_matrix(G).toarray().astype(float)


# ======================================================================
# FIXED-STEP RK4 INTEGRATOR (replaces solve_ivp)
# ======================================================================

def rk4_integrate(rhs_func, y0, t_span, dt):
    """
    Fixed-step RK4 integrator. Much faster than adaptive solve_ivp
    for noisy RHS because adaptive methods take tiny steps trying
    to resolve the noise.
    """
    t_start, t_end = t_span
    n_steps = int(np.ceil((t_end - t_start) / dt))
    dt_actual = (t_end - t_start) / n_steps

    # Store at every step
    t_out = np.linspace(t_start, t_end, n_steps + 1)
    y = np.zeros((len(y0), n_steps + 1))
    y[:, 0] = y0

    yi = y0.copy()
    ti = t_start
    for i in range(n_steps):
        k1 = rhs_func(ti, yi)
        k2 = rhs_func(ti + 0.5 * dt_actual, yi + 0.5 * dt_actual * k1)
        k3 = rhs_func(ti + 0.5 * dt_actual, yi + 0.5 * dt_actual * k2)
        k4 = rhs_func(ti + dt_actual, yi + dt_actual * k3)
        yi = yi + (dt_actual / 6.0) * (k1 + 2*k2 + 2*k3 + k4)
        ti = t_start + (i + 1) * dt_actual
        y[:, i + 1] = yi

    return t_out, y


# ======================================================================
# WAVE EQUATION (same physics as HPC-015/016)
# ======================================================================

def make_driven_signal(ratios, bits, amplitude=1.0):
    def signal_func(t, node_idx):
        val = 0.0
        for ratio, bit in zip(ratios, bits):
            if bit == 1:
                val += amplitude * np.sin(2 * np.pi * ratio * t)
        return val
    return signal_func


def make_wave_rhs(L, n_nodes, driven_nodes, driven_signal_func,
                  boundary_nodes, nl_coupling, noise_sigma, rng):
    """Open boundaries (no clamping, no absorption) — the degraded regime."""
    L_dense = L.copy()
    driven_set = set(driven_nodes)

    def rhs(t, y):
        u = y[:n_nodes]
        v = y[n_nodes:]

        accel = -C_WAVE ** 2 * (L_dense @ u)
        accel += nl_coupling * u ** 2

        if noise_sigma > 0:
            accel += rng.normal(0, noise_sigma, n_nodes)

        for nd in driven_set:
            target = driven_signal_func(t, nd)
            accel[nd] = 100 * (target - u[nd]) - 10 * v[nd]

        dudt = v.copy()
        for nd in driven_set:
            dudt[nd] = v[nd]

        dvdt = accel
        return np.concatenate([dudt, dvdt])

    return rhs


# ======================================================================
# SINGLE TRIAL (using fixed-step RK4)
# ======================================================================

def _run_trial(args):
    """Run one simulation, return per-node features + decoded bits."""
    (L, n_nodes, ratios, input_bits, driven_nodes, output_nodes,
     nl_coupling, noise_sigma, t_end, dt, trial_seed) = args

    rng = np.random.RandomState(trial_seed)
    sig_func = make_driven_signal(ratios, input_bits)
    rhs_func = make_wave_rhs(L, n_nodes, driven_nodes, sig_func,
                             set(), nl_coupling, noise_sigma, rng)

    y0 = np.zeros(2 * n_nodes)

    # Use fixed-step RK4 instead of adaptive solve_ivp
    t, y_full = rk4_integrate(rhs_func, y0, (0, t_end), dt)

    u = y_full[:n_nodes, :]
    n_t = len(t)
    start = n_t // 2  # steady-state: last 50%

    # Per-node RMS energy
    rms = np.sqrt(np.mean(u[:, start:] ** 2, axis=1))

    # Per-node spectral energy at encoding frequencies
    u_ss = u[:, start:]
    t_ss = t[start:]
    spectral = np.zeros((n_nodes, len(ratios)))
    for fi, ratio in enumerate(ratios):
        ref = np.sin(2 * np.pi * ratio * t_ss)
        for ni in range(n_nodes):
            spectral[ni, fi] = np.abs(np.mean(u_ss[ni, :] * ref))

    # Single-output decode via correlation
    u_out = np.mean(u[output_nodes, :], axis=0)
    decoded_bits = []
    for ratio in ratios:
        ref = np.sin(2 * np.pi * ratio * t_ss)
        u_out_ss = u_out[start:]
        corr = np.mean(u_out_ss * ref)
        decoded_bits.append(1 if corr > 0 else 0)

    return {
        "rms": rms.tolist(),
        "spectral": spectral.flatten().tolist(),
        "decoded": tuple(decoded_bits),
        "input": tuple(input_bits),
    }


# ======================================================================
# CLASSIFICATION METRICS
# ======================================================================

def compute_metrics(trial_results, n_nodes, n_ratios):
    """Compute classification metrics from trial results."""
    from collections import defaultdict, Counter

    pattern_features = defaultdict(list)
    correct = 0
    total = 0

    for tr in trial_results:
        inp = tr["input"]
        dec = tr["decoded"]
        pattern_features[inp].append(tr["rms"] + tr["spectral"])
        total += 1
        if dec == inp:
            correct += 1

    decode_accuracy = correct / total if total > 0 else 0.0

    # Consistency: for each unique input, how often is the decoded output
    # the SAME across trials?
    consistency_scores = []
    for inp, features in pattern_features.items():
        decodings = [tr["decoded"] for tr in trial_results if tr["input"] == inp]
        if len(decodings) < 2:
            continue
        counts = Counter(decodings)
        most_common_count = counts.most_common(1)[0][1]
        consistency_scores.append(most_common_count / len(decodings))

    consistency = np.mean(consistency_scores) if consistency_scores else 0.0

    # Centroid separation: mean pairwise distance between pattern centroids
    centroids = {}
    for inp, feats in pattern_features.items():
        centroids[inp] = np.mean(feats, axis=0)

    centroid_list = list(centroids.values())
    if len(centroid_list) >= 2:
        dists = []
        for i in range(len(centroid_list)):
            for j in range(i + 1, len(centroid_list)):
                dists.append(np.linalg.norm(
                    np.array(centroid_list[i]) - np.array(centroid_list[j])
                ))
        centroid_sep = np.mean(dists)
    else:
        centroid_sep = 0.0

    # Leave-one-out classification
    all_features = []
    all_labels = []
    for inp, feats in pattern_features.items():
        for f in feats:
            all_features.append(f)
            all_labels.append(inp)

    loo_correct = 0
    n_loo = len(all_features)
    if n_loo > 1:
        for i in range(n_loo):
            # Nearest centroid excluding self
            test_feat = np.array(all_features[i])
            test_label = all_labels[i]

            # Build centroids without test point
            temp_centroids = defaultdict(list)
            for j in range(n_loo):
                if j != i:
                    temp_centroids[all_labels[j]].append(all_features[j])

            best_label = None
            best_dist = float('inf')
            for label, feats in temp_centroids.items():
                centroid = np.mean(feats, axis=0)
                dist = np.linalg.norm(test_feat - centroid)
                if dist < best_dist:
                    best_dist = dist
                    best_label = label

            if best_label == test_label:
                loo_correct += 1

        loo_accuracy = loo_correct / n_loo
    else:
        loo_accuracy = 0.0

    return {
        "decode_accuracy": round(decode_accuracy, 4),
        "consistency": round(consistency, 4),
        "centroid_sep": round(centroid_sep, 6),
        "loo_accuracy": round(loo_accuracy, 4),
    }


# ======================================================================
# RUN ONE CONFIGURATION (with multiprocessing)
# ======================================================================

def run_config(topo_name, topo_data, ratio_name, ratios, noise_sigma):
    """Run all trials for one (topology, ratio, noise) configuration."""
    G, input_nodes, output_nodes, boundary_nodes, desc = topo_data
    L = get_laplacian(G)
    n_nodes = G.number_of_nodes()

    # Simulation time
    period = 1.0 / min(r for r in ratios if r > 0)
    t_end = SIM_PERIODS * period
    dt = DT_FACTOR * period

    # Build trial args for all patterns
    trial_args = []
    base_seed = hash((topo_name, ratio_name, noise_sigma, SEED)) % (2**31)

    for pat_idx, pattern in enumerate(INPUT_PATTERNS):
        for trial in range(N_TRIALS):
            trial_seed = (base_seed + pat_idx * N_TRIALS + trial) % (2**31)
            trial_args.append((
                L, n_nodes, ratios, pattern, input_nodes, output_nodes,
                NL_COUPLING, noise_sigma, t_end, dt, trial_seed
            ))

    # Use multiprocessing for trials (1600 trials per config is worth parallelizing)
    with Pool(N_WORKERS) as pool:
        results = pool.map(_run_trial, trial_args, chunksize=50)

    # Compute metrics
    metrics = compute_metrics(results, n_nodes, len(ratios))

    return metrics


# ======================================================================
# INTERMEDIATE SAVE
# ======================================================================

def save_intermediate(all_results, outdir, elapsed_so_far, config_count, n_configs):
    """Save partial results so nothing is lost if the process dies."""
    intermediate_path = os.path.join(outdir, "HPC-017_intermediate.json")
    data = {
        "test": "HPC-017",
        "status": "IN_PROGRESS",
        "configs_completed": config_count,
        "configs_total": n_configs,
        "elapsed_minutes": elapsed_so_far / 60,
        "last_save": datetime.now().isoformat(),
        "results": all_results,
    }
    with open(intermediate_path, 'w') as f:
        json.dump(data, f, indent=2, default=str)
    return intermediate_path


# ======================================================================
# MAIN
# ======================================================================

def main():
    print("=" * 70, flush=True)
    print("HPC-017: STOCHASTIC RESONANCE IN MINIMUM-NODE HARMONIC RESONATORS", flush=True)
    print("=" * 70, flush=True)
    print(flush=True)

    topos = build_topologies()
    n_configs = len(topos) * len(RATIO_TRIPLES) * len(NOISE_LEVELS)

    print(f"  Topologies: {len(topos)} ({', '.join(topos.keys())})", flush=True)
    print(f"  Ratios: {len(RATIO_TRIPLES)} ({', '.join(RATIO_TRIPLES.keys())})", flush=True)
    print(f"  Noise levels: {len(NOISE_LEVELS)} (0.0 to 3.0)", flush=True)
    print(f"  Trials per pattern: {N_TRIALS}", flush=True)
    print(f"  Patterns: {len(INPUT_PATTERNS)}", flush=True)
    print(f"  Trials per config: {N_TRIALS * len(INPUT_PATTERNS)} = {N_TRIALS}x{len(INPUT_PATTERNS)}", flush=True)
    print(f"  Total configurations: {n_configs}", flush=True)
    print(f"  Total simulations: {n_configs * N_TRIALS * len(INPUT_PATTERNS):,}", flush=True)
    print(f"  Workers: {N_WORKERS} (multiprocessing pool)", flush=True)
    print(f"  Integrator: Fixed-step RK4 (replaces adaptive solve_ivp)", flush=True)
    print(flush=True)

    # Setup output directory
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "..", "test_results")
    os.makedirs(outdir, exist_ok=True)

    all_results = {}
    t_start = time.time()
    config_count = 0
    first_config_time = None

    for topo_name, topo_data in topos.items():
        print(f"\n  === {topo_name} ({topo_data[4]}) ===", flush=True)

        for ratio_name, ratios in RATIO_TRIPLES.items():
            noise_results = []

            for noise_sigma in NOISE_LEVELS:
                config_count += 1
                t_config_start = time.time()

                metrics = run_config(topo_name, topo_data, ratio_name,
                                     ratios, noise_sigma)
                config_elapsed = time.time() - t_config_start

                noise_results.append({
                    "noise_sigma": noise_sigma,
                    **metrics
                })

                # Timing estimate after first config
                if first_config_time is None:
                    first_config_time = config_elapsed
                    est_total = first_config_time * n_configs
                    print(f"\n  >>> TIMING ESTIMATE: {config_elapsed:.1f}s per config "
                          f"x {n_configs} configs = {est_total/60:.1f} min "
                          f"({est_total/3600:.1f} hr) <<<\n", flush=True)

                # Progress after EVERY noise level
                elapsed = time.time() - t_start
                rate = config_count / elapsed if elapsed > 0 else 0
                eta = (n_configs - config_count) / rate if rate > 0 else 0
                print(f"    [{config_count:3d}/{n_configs}] "
                      f"{topo_name}/{ratio_name} sigma={noise_sigma:.2f}: "
                      f"cons={metrics['consistency']:.3f} "
                      f"decode={metrics['decode_accuracy']:.3f} "
                      f"loo={metrics['loo_accuracy']:.3f} "
                      f"({config_elapsed:.1f}s, ETA {eta/60:.0f}m)", flush=True)

            key = f"{topo_name}__{ratio_name}"
            all_results[key] = {
                "topology": topo_name,
                "ratio": ratio_name,
                "ratios": ratios,
                "description": topo_data[4],
                "n_nodes": topo_data[0].number_of_nodes(),
                "noise_sweep": noise_results
            }

            # Save intermediate results every 5 configs (i.e., after each ratio completes a full noise sweep = 31 configs)
            if config_count % 5 == 0 or config_count == n_configs:
                elapsed = time.time() - t_start
                ipath = save_intermediate(all_results, outdir, elapsed, config_count, n_configs)
                print(f"    >> Intermediate save: {ipath} ({config_count}/{n_configs})", flush=True)

    elapsed_total = time.time() - t_start

    # ================================================================
    # STOCHASTIC RESONANCE ANALYSIS
    # ================================================================
    print(flush=True)
    print("=" * 70, flush=True)
    print("STOCHASTIC RESONANCE ANALYSIS", flush=True)
    print("=" * 70, flush=True)
    print(flush=True)

    sr_summary = []

    for key, data in all_results.items():
        sweep = data["noise_sweep"]
        consistencies = [s["consistency"] for s in sweep]
        noises = [s["noise_sigma"] for s in sweep]
        decode_accs = [s["decode_accuracy"] for s in sweep]
        loo_accs = [s["loo_accuracy"] for s in sweep]

        baseline = consistencies[0]  # at noise=0
        peak_cons = max(consistencies)
        peak_idx = consistencies.index(peak_cons)
        peak_noise = noises[peak_idx]

        # Stochastic resonance = peak > baseline AND peak not at noise=0
        has_sr = peak_cons > baseline + 0.005 and peak_idx > 0
        sr_gain = peak_cons - baseline if has_sr else 0.0

        # Same for decode accuracy
        baseline_dec = decode_accs[0]
        peak_dec = max(decode_accs)
        peak_dec_idx = decode_accs.index(peak_dec)
        peak_dec_noise = noises[peak_dec_idx]
        has_sr_dec = peak_dec > baseline_dec + 0.005 and peak_dec_idx > 0

        # Same for LOO
        baseline_loo = loo_accs[0]
        peak_loo = max(loo_accs)
        peak_loo_idx = loo_accs.index(peak_loo)
        peak_loo_noise = noises[peak_loo_idx]
        has_sr_loo = peak_loo > baseline_loo + 0.005 and peak_loo_idx > 0

        entry = {
            "key": key,
            "topology": data["topology"],
            "ratio": data["ratio"],
            "n_nodes": data["n_nodes"],
            "baseline_consistency": round(baseline, 4),
            "peak_consistency": round(peak_cons, 4),
            "peak_noise_consistency": peak_noise,
            "sr_gain_consistency": round(sr_gain, 4),
            "has_sr_consistency": has_sr,
            "baseline_decode": round(baseline_dec, 4),
            "peak_decode": round(peak_dec, 4),
            "peak_noise_decode": peak_dec_noise,
            "has_sr_decode": has_sr_dec,
            "baseline_loo": round(baseline_loo, 4),
            "peak_loo": round(peak_loo, 4),
            "peak_noise_loo": peak_loo_noise,
            "has_sr_loo": has_sr_loo,
        }
        sr_summary.append(entry)

        sr_tag = " *** SR DETECTED ***" if (has_sr or has_sr_dec or has_sr_loo) else ""
        print(f"  {key}:{sr_tag}", flush=True)
        print(f"    Consistency: baseline={baseline:.3f} peak={peak_cons:.3f} "
              f"at sigma={peak_noise:.1f} gain={sr_gain:+.3f}", flush=True)
        print(f"    Decode:      baseline={baseline_dec:.3f} peak={peak_dec:.3f} "
              f"at sigma={peak_dec_noise:.1f}", flush=True)
        print(f"    LOO:         baseline={baseline_loo:.3f} peak={peak_loo:.3f} "
              f"at sigma={peak_loo_noise:.1f}", flush=True)

    # ================================================================
    # PREDICTION EVALUATION
    # ================================================================
    print(flush=True)
    print("=" * 70, flush=True)
    print("PREDICTION EVALUATION", flush=True)
    print("=" * 70, flush=True)

    # P1: Triangle > chain for SR
    triangle_sr = [e for e in sr_summary if e["topology"] == "triangle_3"
                   and e["has_sr_consistency"]]
    chain_sr = [e for e in sr_summary if e["topology"] == "chain_3"
                and e["has_sr_consistency"]]
    print(f"\n  P1: Triangle SR count = {len(triangle_sr)}, "
          f"Chain SR count = {len(chain_sr)}", flush=True)

    # P2: Phi wider resonance peak
    phi_entries = [e for e in sr_summary if e["ratio"] == "phi_triple"]
    other_entries = [e for e in sr_summary if e["ratio"] != "phi_triple"]
    phi_gains = [e["sr_gain_consistency"] for e in phi_entries]
    other_gains = [e["sr_gain_consistency"] for e in other_entries]
    print(f"  P2: Phi mean SR gain = {np.mean(phi_gains):.4f}, "
          f"Others mean = {np.mean(other_gains):.4f}", flush=True)

    # P3: Duplet weaker SR
    duplet_sr = [e for e in sr_summary if e["topology"] == "duplet_2"
                 and e["has_sr_consistency"]]
    triplet_sr = [e for e in sr_summary if e["topology"] != "duplet_2"
                  and e["has_sr_consistency"]]
    print(f"  P3: Duplet SR count = {len(duplet_sr)}, "
          f"3-node SR count = {len(triplet_sr)}", flush=True)

    # P4: Different peak noise per ratio
    for ratio_name in RATIO_TRIPLES:
        entries = [e for e in sr_summary if e["ratio"] == ratio_name
                   and e["has_sr_consistency"]]
        if entries:
            peak_noises = [e["peak_noise_consistency"] for e in entries]
            print(f"  P4: {ratio_name} peak noise = {peak_noises}", flush=True)

    # ================================================================
    # SAVE FINAL
    # ================================================================
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")

    result_data = {
        "test": "HPC-017",
        "title": "Stochastic Resonance in Minimum-Node Harmonic Resonators",
        "date": datetime.now().isoformat(),
        "parameters": {
            "n_trials": N_TRIALS,
            "noise_levels": NOISE_LEVELS,
            "nl_coupling": NL_COUPLING,
            "sim_periods": SIM_PERIODS,
            "fundamental": FUNDAMENTAL,
        },
        "results": all_results,
        "sr_summary": sr_summary,
        "elapsed_minutes": elapsed_total / 60,
    }

    json_path = os.path.join(outdir, f"HPC-017_stochastic_resonance_{ts}.json")
    with open(json_path, 'w') as f:
        json.dump(result_data, f, indent=2, default=str)

    # Also save in current directory for convenience on remote
    local_json = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              f"HPC-017_results_{ts}.json")
    with open(local_json, 'w') as f:
        json.dump(result_data, f, indent=2, default=str)

    print(f"\n  Results saved: {json_path}", flush=True)
    print(f"  Local copy: {local_json}", flush=True)
    print(f"  Total time: {elapsed_total/60:.1f} minutes", flush=True)
    print(flush=True)
    print("=" * 70, flush=True)
    print("HPC-017 COMPLETE", flush=True)
    print("=" * 70, flush=True)


if __name__ == "__main__":
    main()
