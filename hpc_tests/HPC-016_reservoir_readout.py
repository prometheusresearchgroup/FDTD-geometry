"""
HPC-016: Reservoir Readout — All-Node State Vectors Under Containment
=====================================================================

PURPOSE: Collect per-node state vectors for all 8 input patterns under
contained (clamped/absorptive) and uncontained (open) conditions.
Measure whether the network states are distinguishable using multiple
metrics. No readout method is privileged. No outcome is expected.

PHYSICS: Same graph Laplacian wave equation as HPC-015.
  d²u_i/dt² = -c² · (L·u)_i + α·u_i² + F_i(t)

CRITICAL DESIGN RULE:
  OUTCOME-AGNOSTIC. No pass/fail. The data shows what it shows.
  All ratios/topologies/boundaries receive identical treatment.
"""

import numpy as np
import json
import time
import os
from multiprocessing import Pool, cpu_count
from scipy.integrate import solve_ivp
from scipy.sparse.linalg import eigsh
import networkx as nx

N_WORKERS = max(1, cpu_count() - 2)

# ======================================================================
# PARAMETERS
# ======================================================================

FUNDAMENTAL = 440.0
SEED = 42
N_TRIALS = 50  # per input pattern per condition
C_WAVE = 1.0
NL_COUPLING_STD = 0.05
NL_COUPLING_HARSH = 0.15
NOISE_STD = 0.01
NOISE_HARSH = 0.05
ABSORB_GAMMA = 2.0
SIM_PERIODS = 20
DT_FACTOR = 0.01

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

# Boundary order: containment first, open as control
BOUNDARY_TYPES = ["clamped", "absorptive", "open"]

MEDIA = [
    ("standard", NL_COUPLING_STD, NOISE_STD),
    ("harsh", NL_COUPLING_HARSH, NOISE_HARSH),
]


# ======================================================================
# TOPOLOGY BUILDERS (same as HPC-015)
# ======================================================================

def build_topologies():
    topos = {}

    for n in [8]:
        G = nx.path_graph(n)
        boundary = {0, n - 1}
        topos[f"linear_{n}"] = (G, [0], [n - 1], boundary,
                                f"Linear chain, {n} nodes")

    for n in [8]:
        G = nx.cycle_graph(n)
        topos[f"ring_{n}"] = (G, [0], [n // 2], set(),
                              f"Ring, {n} nodes")

    G = nx.grid_2d_graph(3, 3)
    mapping = {(r, c): r * 3 + c for r in range(3) for c in range(3)}
    G = nx.relabel_nodes(G, mapping)
    inputs = [r * 3 for r in range(3)]
    outputs = [r * 3 + 2 for r in range(3)]
    boundary = set()
    for r in range(3):
        for c in range(3):
            if r == 0 or r == 2 or c == 0 or c == 2:
                boundary.add(r * 3 + c)
    topos["square_3x3"] = (G, inputs, outputs, boundary,
                           "Square grid 3x3, 9 nodes")

    G = nx.cubical_graph()
    topos["cube"] = (G, [0], [7], set(range(8)), "Cube, 8v 3-conn")

    G = nx.icosahedral_graph()
    topos["icosahedron"] = (G, [0], [11], set(range(12)),
                            "Icosahedron, 12v 5-conn")

    G = nx.dodecahedral_graph()
    topos["dodecahedron"] = (G, [0], [19], set(range(20)),
                             "Dodecahedron, 20v 3-conn")

    return topos


# ======================================================================
# GRAPH LAPLACIAN
# ======================================================================

def get_laplacian(G):
    return nx.laplacian_matrix(G).toarray().astype(float)


# ======================================================================
# WAVE EQUATION (same physics as HPC-015)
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
                  boundary_nodes, boundary_type, nl_coupling,
                  noise_sigma, rng, absorb_gamma=ABSORB_GAMMA):
    L_dense = L.copy()

    clamped_set = set()
    if boundary_type == "clamped":
        clamped_set = boundary_nodes - set(driven_nodes)

    absorb_set = set()
    if boundary_type == "absorptive":
        absorb_set = boundary_nodes - set(driven_nodes)

    driven_set = set(driven_nodes)

    def rhs(t, y):
        u = y[:n_nodes]
        v = y[n_nodes:]

        accel = -C_WAVE ** 2 * (L_dense @ u)
        accel += nl_coupling * u ** 2

        if noise_sigma > 0:
            accel += rng.normal(0, noise_sigma, n_nodes)

        for nd in absorb_set:
            accel[nd] -= absorb_gamma * v[nd]

        for nd in clamped_set:
            accel[nd] = -100 * u[nd] - 10 * v[nd]

        for nd in driven_set:
            target = driven_signal_func(t, nd)
            accel[nd] = 100 * (target - u[nd]) - 10 * v[nd]

        dudt = v.copy()
        for nd in clamped_set:
            dudt[nd] = v[nd]
        for nd in driven_set:
            dudt[nd] = v[nd]

        dvdt = accel
        return np.concatenate([dudt, dvdt])

    return rhs


# ======================================================================
# SINGLE TRIAL WORKER (multiprocessing)
# ======================================================================

def _run_trial(args):
    """Run one simulation, return per-node features + single-output decode."""
    (L, n_nodes, ratios, input_bits, driven_nodes, output_nodes,
     boundary_nodes_list, boundary_type, nl_coupling, noise_sigma,
     t_end, dt_out, trial_seed) = args

    rng = np.random.RandomState(trial_seed)
    sig_func = make_driven_signal(ratios, input_bits)
    rhs_func = make_wave_rhs(L, n_nodes, driven_nodes, sig_func,
                             set(boundary_nodes_list), boundary_type,
                             nl_coupling, noise_sigma, rng)

    y0 = np.zeros(2 * n_nodes)
    t_eval = np.arange(0, t_end, dt_out)

    sol = solve_ivp(rhs_func, (0, t_end), y0, method='RK45',
                    t_eval=t_eval, rtol=1e-4, atol=1e-6,
                    max_step=dt_out * 2)

    if not sol.success:
        sol = solve_ivp(rhs_func, (0, t_end), y0, method='RK23',
                        t_eval=t_eval, rtol=1e-3, atol=1e-4,
                        max_step=dt_out * 2)

    u = sol.y[:n_nodes, :]  # displacement: (n_nodes, n_times)
    t = sol.t
    n_t = len(t)
    start = n_t // 2  # steady-state: last 50%

    # Feature 1: per-node RMS energy (N-dimensional)
    rms = np.sqrt(np.mean(u[:, start:] ** 2, axis=1))

    # Feature 2: per-node spectral energy at encoding frequencies (3*N-dim)
    u_ss = u[:, start:]
    t_ss = t[start:]
    spectral = np.zeros((n_nodes, len(ratios)))
    for fi, ratio in enumerate(ratios):
        ref = np.sin(2 * np.pi * ratio * t_ss)
        for ni in range(n_nodes):
            spectral[ni, fi] = np.abs(np.mean(u_ss[ni, :] * ref))

    # Single-output decode (HPC-014 style)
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
    }


# ======================================================================
# ANALYSIS FUNCTIONS
# ======================================================================

def compute_lda_accuracy(features, labels):
    """Leave-one-out cross-validation accuracy of LDA.
    Pure numpy implementation — no sklearn dependency."""
    n = len(labels)
    if n < 2:
        return 0.0

    features = np.array(features)
    labels = np.array(labels)
    classes = np.unique(labels)

    if len(classes) < 2:
        return 1.0  # only one class, trivially correct

    correct = 0
    for i in range(n):
        # Leave one out
        train_f = np.delete(features, i, axis=0)
        train_l = np.delete(labels, i)
        test_f = features[i]
        test_l = labels[i]

        # Compute class centroids
        centroids = {}
        for c in classes:
            mask = train_l == c
            if np.sum(mask) > 0:
                centroids[c] = np.mean(train_f[mask], axis=0)

        # Nearest centroid classification
        if not centroids:
            continue
        best_class = min(centroids.keys(),
                         key=lambda c: np.linalg.norm(test_f - centroids[c]))
        if best_class == test_l:
            correct += 1

    return correct / n


def compute_centroid_separation(features, labels):
    """Ratio of mean between-class distance to mean within-class spread."""
    features = np.array(features)
    labels = np.array(labels)
    classes = np.unique(labels)

    if len(classes) < 2:
        return 0.0

    centroids = {}
    within_spread = []
    for c in classes:
        mask = labels == c
        class_features = features[mask]
        centroids[c] = np.mean(class_features, axis=0)
        if len(class_features) > 1:
            dists = np.linalg.norm(class_features - centroids[c], axis=1)
            within_spread.append(np.mean(dists))

    # Between-class distances
    between_dists = []
    class_list = list(centroids.keys())
    for i in range(len(class_list)):
        for j in range(i + 1, len(class_list)):
            d = np.linalg.norm(centroids[class_list[i]] - centroids[class_list[j]])
            between_dists.append(d)

    mean_between = np.mean(between_dists) if between_dists else 0.0
    mean_within = np.mean(within_spread) if within_spread else 1e-10

    return mean_between / (mean_within + 1e-10)


def compute_effective_dimensionality(features):
    """Effective rank: number of singular values > 1% of largest."""
    features = np.array(features)
    if features.shape[0] < 2:
        return 0
    centered = features - np.mean(features, axis=0)
    s = np.linalg.svd(centered, compute_uv=False)
    if s[0] < 1e-10:
        return 0
    threshold = 0.01 * s[0]
    return int(np.sum(s > threshold))


def compute_per_node_mi_proxy(features, labels):
    """Per-node discriminability: F-ratio (between-var / within-var) per feature.
    Higher = more informative. This is a proxy for mutual information."""
    features = np.array(features)
    labels = np.array(labels)
    classes = np.unique(labels)
    n_features = features.shape[1]

    f_ratios = np.zeros(n_features)
    grand_mean = np.mean(features, axis=0)

    for fi in range(n_features):
        between_var = 0.0
        within_var = 0.0
        for c in classes:
            mask = labels == c
            class_vals = features[mask, fi]
            n_c = len(class_vals)
            if n_c > 0:
                class_mean = np.mean(class_vals)
                between_var += n_c * (class_mean - grand_mean[fi]) ** 2
                within_var += np.sum((class_vals - class_mean) ** 2)

        f_ratios[fi] = between_var / (within_var + 1e-10)

    return f_ratios


# ======================================================================
# MAIN EXPERIMENT
# ======================================================================

def run_experiment():
    start = time.time()

    print("\n" + "=" * 70)
    print("  HPC-016: RESERVOIR READOUT")
    print("  All-Node State Vectors Under Containment")
    print("  Graph Laplacian Wave Equation — Same Physics as HPC-015")
    print("  Outcome-agnostic. All metrics reported. No thresholds.")
    print("=" * 70)

    print(f"\n  Workers: {N_WORKERS} (of {cpu_count()} CPUs)")
    print(f"  Trials per input pattern: {N_TRIALS}")
    print(f"  Input patterns: {len(INPUT_PATTERNS)} (all 3-bit combos)")
    print(f"  Simulation: {SIM_PERIODS} periods, dt={DT_FACTOR}")
    print(f"  Boundary order: {BOUNDARY_TYPES} (containment first)")
    print(f"  Seed: {SEED}")

    all_topos = build_topologies()

    print(f"\n  Topologies:")
    for tname, (G, inp, out, bnd, desc) in all_topos.items():
        path = nx.shortest_path_length(G, inp[0], out[0])
        print(f"    {tname:18s}: {desc:30s} path={path} bnd={len(bnd)}")

    all_results = {
        "title": "HPC-016: Reservoir Readout Under Containment",
        "design": "OUTCOME-AGNOSTIC. All metrics reported. No thresholds.",
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "parameters": {
            "wave_speed": C_WAVE,
            "nl_coupling_std": NL_COUPLING_STD,
            "nl_coupling_harsh": NL_COUPLING_HARSH,
            "noise_std": NOISE_STD,
            "noise_harsh": NOISE_HARSH,
            "absorb_gamma": ABSORB_GAMMA,
            "sim_periods": SIM_PERIODS,
            "dt_factor": DT_FACTOR,
            "n_trials": N_TRIALS,
            "seed": SEED,
            "input_patterns": [list(p) for p in INPUT_PATTERNS],
            "boundary_types": BOUNDARY_TYPES,
            "ratio_triples": {n: r for n, r in RATIO_TRIPLES.items()},
        },
        "conditions": {},
    }

    # Total conditions: 6 topos × 3 boundaries × 5 ratios × 2 media = 180
    # Each condition: 8 inputs × 50 trials = 400 sims
    # Total: 72,000 sims
    total_conditions = (len(all_topos) * len(BOUNDARY_TYPES) *
                        len(RATIO_TRIPLES) * len(MEDIA))
    condition_num = 0

    for medium_name, nl_coup, noise_sig in MEDIA:
        print(f"\n{'=' * 70}")
        print(f"  MEDIUM: {medium_name} (nl={nl_coup}, noise={noise_sig})")
        print(f"{'=' * 70}")

        for bt in BOUNDARY_TYPES:
            print(f"\n  BOUNDARY: {bt}")

            # Header
            print(f"  {'Topology':18s} {'Ratio':14s} "
                  f"{'LDA_rms':>8s} {'LDA_spec':>8s} "
                  f"{'CentSep':>8s} {'EffDim':>7s} "
                  f"{'1-out':>6s}")
            print(f"  {'-' * 75}")

            for tname, (G, inp, out, bnd, desc) in all_topos.items():
                L = get_laplacian(G)
                n_nodes = G.number_of_nodes()
                bnd_list = list(bnd)

                for triple_name, ratios in RATIO_TRIPLES.items():
                    condition_num += 1
                    cond_start = time.time()

                    # Collect trials for all 8 input patterns
                    all_rms_features = []
                    all_spectral_features = []
                    all_labels = []
                    decoded_counts = {}  # for single-output consistency

                    for pat_idx, input_bits in enumerate(INPUT_PATTERNS):
                        args_list = [
                            (L, n_nodes, ratios, input_bits, inp, out,
                             bnd_list, bt, nl_coup, noise_sig,
                             SIM_PERIODS, DT_FACTOR,
                             SEED + pat_idx * 1000 + trial)
                            for trial in range(N_TRIALS)
                        ]

                        with Pool(N_WORKERS) as pool:
                            results = pool.map(_run_trial, args_list)

                        for r in results:
                            all_rms_features.append(r["rms"])
                            all_spectral_features.append(r["spectral"])
                            all_labels.append(pat_idx)

                            key = str(r["decoded"])
                            decoded_counts[key] = decoded_counts.get(key, 0) + 1

                    # Single-output consistency (most common output / total)
                    total_trials = len(all_labels)
                    if decoded_counts:
                        most_common = max(decoded_counts.values())
                        single_output_consistency = most_common / total_trials
                    else:
                        single_output_consistency = 0.0

                    # Analysis on RMS features
                    lda_rms = compute_lda_accuracy(all_rms_features, all_labels)
                    centroid_sep = compute_centroid_separation(
                        all_rms_features, all_labels)
                    eff_dim = compute_effective_dimensionality(all_rms_features)
                    node_f_ratios = compute_per_node_mi_proxy(
                        all_rms_features, all_labels)

                    # Analysis on spectral features
                    lda_spec = compute_lda_accuracy(
                        all_spectral_features, all_labels)

                    cond_elapsed = time.time() - cond_start

                    print(f"  {tname:18s} {triple_name:14s} "
                          f"{lda_rms:8.3f} {lda_spec:8.3f} "
                          f"{centroid_sep:8.3f} {eff_dim:7d} "
                          f"{single_output_consistency:6.3f} "
                          f"  [{cond_elapsed:.0f}s] "
                          f"({condition_num}/{total_conditions})",
                          flush=True)

                    # Store results
                    cond_key = f"{medium_name}__{bt}__{tname}__{triple_name}"
                    all_results["conditions"][cond_key] = {
                        "medium": medium_name,
                        "boundary": bt,
                        "topology": tname,
                        "ratio_triple": triple_name,
                        "n_nodes": n_nodes,
                        "n_trials_per_pattern": N_TRIALS,
                        "n_patterns": len(INPUT_PATTERNS),
                        "metrics": {
                            "lda_accuracy_rms": round(lda_rms, 4),
                            "lda_accuracy_spectral": round(lda_spec, 4),
                            "centroid_separation": round(centroid_sep, 4),
                            "effective_dimensionality": eff_dim,
                            "single_output_consistency": round(
                                single_output_consistency, 4),
                            "per_node_f_ratio": [round(f, 4)
                                                 for f in node_f_ratios],
                            "decoded_distribution": decoded_counts,
                        },
                        "elapsed_seconds": round(cond_elapsed, 1),
                    }

    elapsed = time.time() - start
    all_results["elapsed_seconds"] = elapsed

    # Save JSON
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "..", "test_results")
    os.makedirs(out_dir, exist_ok=True)
    fname = f"HPC-016_reservoir_readout_{time.strftime('%Y%m%d_%H%M%S')}.json"
    out_path = os.path.join(out_dir, fname)
    with open(out_path, "w") as f:
        json.dump(all_results, f, indent=2)

    print(f"\n{'=' * 70}")
    print(f"  COMPLETE -- {elapsed:.1f}s ({elapsed/3600:.1f}h)")
    print(f"  JSON: {out_path}")
    print(f"{'=' * 70}")


if __name__ == "__main__":
    run_experiment()
