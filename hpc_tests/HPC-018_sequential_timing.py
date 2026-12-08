"""
HPC-018: Sequential Timing in Graph Topologies
================================================

Tests whether sequential (rotation) drive and graph-timed drive improve
consistency over the standard unison drive that all prior HPC tests used.

Inspired by REG findings: rotation +39.4%, traveling wave +52% over unison.

Physics: Same graph Laplacian wave equation as HPC-015/016.
OUTCOME-AGNOSTIC. All ratios/topologies receive identical treatment.
"""

import numpy as np
import json
import time
import os
import sys
from datetime import datetime
from scipy.integrate import solve_ivp
import networkx as nx

SEED = 42
N_TRIALS = 200
C_WAVE = 1.0
NL_COUPLING = 0.05
NOISE_STD = 0.01
SIM_PERIODS = 20
DT_FACTOR = 0.01

RATIO_TRIPLES = {
    "phi_triple":    [1.0, 1.618033988749895, 2.618033988749895],
    "harmonic_632":  [1.0, 2.0, 3.0],
    "octave_triple": [1.0, 2.0, 4.0],
}

INPUT_PATTERNS = [
    (0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1),
    (1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1),
]


# ======================================================================
# TOPOLOGIES
# ======================================================================

def build_topologies():
    topos = {}

    # linear_8: path=7, stress test
    G = nx.path_graph(8)
    topos["linear_8"] = (G, [0], [7], set(), "Linear chain, 8 nodes")

    # ring_8: path=4, closed
    G = nx.cycle_graph(8)
    topos["ring_8"] = (G, [0], [4], set(), "Ring, 8 nodes")

    # square_3x3: path=2, 2D grid
    G = nx.grid_2d_graph(3, 3)
    mapping = {(r, c): r * 3 + c for r in range(3) for c in range(3)}
    G = nx.relabel_nodes(G, mapping)
    topos["square_3x3"] = (G, [0], [8], set(), "Square grid 3x3")

    return topos


# ======================================================================
# DRIVE MODES
# ======================================================================

def make_unison_signal(ratios, bits, amplitude=1.0):
    """Standard: all frequencies fire simultaneously."""
    def signal_func(t, node_idx=0):
        val = 0.0
        for ratio, bit in zip(ratios, bits):
            if bit == 1:
                val += amplitude * np.sin(2 * np.pi * ratio * t)
        return val
    return signal_func


def make_rotation_signal(ratios, bits, duty=0.3, amplitude=1.0):
    """Rotation: each frequency fires alone in round-robin.

    duty: fraction of each slot that is active (rest = remainder).
    Full cycle = 3 slots (one per channel) + collective rest.
    """
    active_channels = [(r, b) for r, b in zip(ratios, bits) if b == 1]
    if not active_channels:
        return lambda t, node_idx=0: 0.0

    n_active = len(active_channels)
    base_period = 1.0 / min(r for r, _ in active_channels)
    slot_duration = base_period / n_active
    pulse_duration = duty * slot_duration
    rest_period = 0.3 * base_period
    cycle = base_period + rest_period

    def signal_func(t, node_idx=0):
        cycle_pos = t % cycle
        if cycle_pos >= base_period:
            return 0.0  # collective rest

        slot_idx = int(cycle_pos / slot_duration)
        if slot_idx >= n_active:
            return 0.0
        slot_pos = cycle_pos - slot_idx * slot_duration
        if slot_pos >= pulse_duration:
            return 0.0  # rest within slot

        ratio, _ = active_channels[slot_idx]
        return amplitude * np.sin(2 * np.pi * ratio * t)

    return signal_func


def make_graph_timed_signal(ratios, bits, graph_delay, amplitude=1.0):
    """Graph-timed: signal arrives delayed by graph propagation time.

    graph_delay: time delay for this node based on shortest path from input.
    Each frequency component is delayed by this amount.
    """
    def signal_func(t, node_idx=0):
        t_local = t - graph_delay
        if t_local < 0:
            return 0.0
        val = 0.0
        for ratio, bit in zip(ratios, bits):
            if bit == 1:
                val += amplitude * np.sin(2 * np.pi * ratio * t_local)
        return val
    return signal_func


# ======================================================================
# WAVE EQUATION
# ======================================================================

def make_wave_rhs(L, n_nodes, driven_nodes, signal_funcs,
                  nl_coupling, noise_sigma, rng):
    """Open boundary wave equation with per-node signal functions."""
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
            if nd in signal_funcs:
                target = signal_funcs[nd](t, nd)
            else:
                target = 0.0
            accel[nd] = 100 * (target - u[nd]) - 10 * v[nd]

        dudt = v.copy()
        for nd in driven_set:
            dudt[nd] = v[nd]

        return np.concatenate([dudt, accel])

    return rhs


# ======================================================================
# SINGLE TRIAL
# ======================================================================

def run_trial(L, n_nodes, ratios, input_bits, driven_nodes, output_nodes,
              signal_funcs, nl_coupling, noise_sigma, t_end, dt_out, seed):
    rng = np.random.RandomState(seed)
    rhs = make_wave_rhs(L, n_nodes, driven_nodes, signal_funcs,
                        nl_coupling, noise_sigma, rng)

    y0 = np.zeros(2 * n_nodes)
    t_eval = np.arange(0, t_end, dt_out)

    sol = solve_ivp(rhs, (0, t_end), y0, method='RK45',
                    t_eval=t_eval, rtol=1e-4, atol=1e-6,
                    max_step=dt_out * 2)

    if not sol.success:
        sol = solve_ivp(rhs, (0, t_end), y0, method='RK23',
                        t_eval=t_eval, rtol=1e-3, atol=1e-4,
                        max_step=dt_out * 2)

    u = sol.y[:n_nodes, :]
    t = sol.t
    start = len(t) // 2

    # Decode from output nodes
    u_out = np.mean(u[output_nodes, :], axis=0)
    t_ss = t[start:]
    decoded = []
    for ratio in ratios:
        ref = np.sin(2 * np.pi * ratio * t_ss)
        corr = np.mean(u_out[start:] * ref)
        decoded.append(1 if corr > 0 else 0)

    return tuple(decoded), tuple(input_bits)


# ======================================================================
# CONSISTENCY METRIC
# ======================================================================

def compute_consistency(trial_results):
    from collections import Counter, defaultdict
    pattern_decodings = defaultdict(list)
    for decoded, input_bits in trial_results:
        pattern_decodings[input_bits].append(decoded)

    scores = []
    for inp, decodings in pattern_decodings.items():
        counts = Counter(decodings)
        most_common = counts.most_common(1)[0][1]
        scores.append(most_common / len(decodings))

    return np.mean(scores) if scores else 0.0


# ======================================================================
# MAIN
# ======================================================================

def main():
    print("=" * 70)
    print("HPC-018: SEQUENTIAL TIMING IN GRAPH TOPOLOGIES")
    print("=" * 70)
    print()

    topos = build_topologies()
    drive_modes = ["unison", "rotation_0.1", "rotation_0.3", "rotation_0.5",
                   "graph_timed"]

    n_configs = len(topos) * len(RATIO_TRIPLES) * len(drive_modes)
    print(f"  Topologies: {len(topos)}")
    print(f"  Ratios: {len(RATIO_TRIPLES)}")
    print(f"  Drive modes: {len(drive_modes)} (unison + 3 rotation duties + graph-timed)")
    print(f"  Total configs: {n_configs}")
    print(f"  Trials per config: {N_TRIALS}")
    print()

    t_start = time.time()
    all_results = {}
    config_count = 0

    for topo_name, (G, input_nodes, output_nodes, boundary, desc) in topos.items():
        L = nx.laplacian_matrix(G).toarray().astype(float)
        n_nodes = G.number_of_nodes()
        shortest_paths = dict(nx.shortest_path_length(G, source=input_nodes[0]))

        print(f"\n  === {topo_name} ({desc}) ===")

        for ratio_name, ratios in RATIO_TRIPLES.items():
            period = 1.0 / min(r for r in ratios if r > 0)
            t_end = SIM_PERIODS * period
            dt_out = DT_FACTOR * period

            for drive_mode in drive_modes:
                config_count += 1
                trial_results = []

                base_seed = hash((topo_name, ratio_name, drive_mode, SEED)) % (2**31)

                for pat_idx, pattern in enumerate(INPUT_PATTERNS):
                    for trial in range(N_TRIALS):
                        trial_seed = (base_seed + pat_idx * N_TRIALS + trial) % (2**31)

                        # Build signal functions based on drive mode
                        signal_funcs = {}
                        for nd in input_nodes:
                            if drive_mode == "unison":
                                signal_funcs[nd] = make_unison_signal(ratios, pattern)
                            elif drive_mode.startswith("rotation"):
                                duty = float(drive_mode.split("_")[1])
                                signal_funcs[nd] = make_rotation_signal(ratios, pattern, duty=duty)
                            elif drive_mode == "graph_timed":
                                # Delay = shortest path distance × period/n_nodes
                                delay = shortest_paths.get(nd, 0) * period / n_nodes
                                signal_funcs[nd] = make_graph_timed_signal(ratios, pattern, delay)

                        decoded, inp = run_trial(
                            L, n_nodes, ratios, pattern, input_nodes, output_nodes,
                            signal_funcs, NL_COUPLING, NOISE_STD, t_end, dt_out,
                            trial_seed
                        )
                        trial_results.append((decoded, inp))

                consistency = compute_consistency(trial_results)
                correct = sum(1 for d, i in trial_results if d == i)
                accuracy = correct / len(trial_results)

                key = f"{topo_name}__{ratio_name}__{drive_mode}"
                all_results[key] = {
                    "topology": topo_name,
                    "ratio": ratio_name,
                    "drive_mode": drive_mode,
                    "consistency": round(consistency, 4),
                    "accuracy": round(accuracy, 4),
                }

                elapsed = time.time() - t_start
                rate = config_count / elapsed if elapsed > 0 else 0
                eta = (n_configs - config_count) / rate if rate > 0 else 0

                print(f"    {ratio_name:15s} {drive_mode:15s} "
                      f"cons={consistency:.3f} acc={accuracy:.3f} "
                      f"[{config_count}/{n_configs} ETA {eta/60:.0f}m]")

    elapsed_total = time.time() - t_start

    # ── ANALYSIS ──
    print()
    print("=" * 70)
    print("ANALYSIS: DOES SEQUENTIAL TIMING BEAT UNISON?")
    print("=" * 70)

    for topo_name in build_topologies():
        print(f"\n  {topo_name}:")
        for ratio_name in RATIO_TRIPLES:
            unison_key = f"{topo_name}__{ratio_name}__unison"
            unison_cons = all_results.get(unison_key, {}).get("consistency", 0)

            best_mode = "unison"
            best_cons = unison_cons
            for drive_mode in drive_modes:
                key = f"{topo_name}__{ratio_name}__{drive_mode}"
                cons = all_results.get(key, {}).get("consistency", 0)
                if cons > best_cons:
                    best_cons = cons
                    best_mode = drive_mode

            improvement = (best_cons / unison_cons - 1) * 100 if unison_cons > 0 else 0
            marker = " *** BEATS UNISON ***" if best_mode != "unison" else ""
            print(f"    {ratio_name:15s} unison={unison_cons:.3f} "
                  f"best={best_mode}({best_cons:.3f}) "
                  f"{improvement:+.1f}%{marker}")

    # Save
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "..", "test_results")
    os.makedirs(outdir, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    outpath = os.path.join(outdir, f"HPC-018_sequential_timing_{ts}.json")
    with open(outpath, 'w') as f:
        json.dump({
            "test": "HPC-018",
            "date": datetime.now().isoformat(),
            "results": all_results,
            "elapsed_minutes": elapsed_total / 60,
        }, f, indent=2)

    print(f"\n  Results saved: {outpath}")
    print(f"  Total time: {elapsed_total/60:.1f} minutes")
    print("=" * 70)


if __name__ == "__main__":
    main()
