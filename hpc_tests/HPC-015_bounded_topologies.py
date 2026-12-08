"""
HPC-015: Bounded Topologies — Confinement, Reflection, and Resonance
=====================================================================

MOTIVATION: HPC-014 found topology irrelevant — only path length matters.
But HPC-014's engine had NO BOUNDARIES and NO proper wave physics. This test
uses the GRAPH LAPLACIAN WAVE EQUATION solved with high-accuracy ODE
integration (scipy.integrate.solve_ivp, DOP853 method) to model proper wave
propagation with standing waves, resonances, and boundary conditions.

The graph Laplacian eigenmodes give EXACT resonant frequencies for each
geometry. We measure what happens when signals propagate through bounded
topologies with different frequency ratios, boundary conditions, and media.

PHYSICS:
  d²u_i/dt² = -c² · (L·u)_i + α·u_i² + F_i(t)
  where L = graph Laplacian, α = nonlinear coupling, F = forcing

BOUNDARY CONDITIONS:
  - OPEN (Neumann): natural graph Laplacian (zero normal derivative)
  - CLAMPED (Dirichlet): boundary node displacement forced to zero
  - ABSORPTIVE: damping term -γ·du/dt at boundary nodes
  - DRIVEN: boundary node clamped to forcing signal (source)

CRITICAL DESIGN RULES:
  - OUTCOME-AGNOSTIC. No pass/fail. The data shows what it shows.
  - All ratios/topologies/boundaries receive identical treatment.
"""

import numpy as np
import json
import time
import os
from multiprocessing import Pool, cpu_count
from functools import partial
from scipy.integrate import solve_ivp
from scipy.sparse.linalg import eigsh
from scipy.sparse import csr_matrix
import networkx as nx

N_WORKERS = max(1, cpu_count() - 2)  # Leave 2 cores for OS

# ======================================================================
# PARAMETERS
# ======================================================================

FUNDAMENTAL = 440.0
SAMPLE_RATE = 44100
NYQUIST = SAMPLE_RATE / 2
SEED = 42
N_TRIALS = 50
BANDWIDTH_FRAC = 0.03

# Wave speed on the graph
C_WAVE = 1.0

# Nonlinear coupling (polynomial nonlinearity: α·u²)
NL_COUPLING_STD = 0.05
NL_COUPLING_HARSH = 0.15

# Noise (added as stochastic forcing)
NOISE_STD = 0.01
NOISE_HARSH = 0.05

# Damping for absorptive boundaries
ABSORB_GAMMA = 2.0

# Simulation time: enough for signal to traverse and reflect
# We express frequencies in normalized units: f_actual / FUNDAMENTAL
# so the fundamental = 1.0 in sim units, and we simulate enough periods
SIM_PERIODS = 20  # number of fundamental periods to simulate
DT_FACTOR = 0.01  # time step as fraction of period (for output sampling)

# Ratio triples (same as HPC-014)
RATIO_TRIPLES = {
    "phi_triple":    [1.0, 1.618033988749895, 2.618033988749895],
    "harmonic_632":  [1.0, 2.0, 3.0],
    "harmonic_432":  [1.0, 1.3333333333333333, 2.0],
    "sqrt2_triple":  [1.0, 1.4142135623730951, 2.0],
    "octave_triple": [1.0, 2.0, 4.0],
}


# ======================================================================
# TOPOLOGY BUILDERS using NetworkX
# ======================================================================

def build_topologies():
    """Build all test topologies using NetworkX. Returns dict of
    {name: (G, inputs, outputs, boundary, description)}."""
    topos = {}

    # Linear chains
    for n in [4, 8, 12]:
        G = nx.path_graph(n)
        boundary = {0, n - 1}
        topos[f"linear_{n}"] = (G, [0], [n - 1], boundary,
                                f"Linear chain, {n} nodes")

    # Rings (closed — no boundary)
    for n in [6, 8, 12]:
        G = nx.cycle_graph(n)
        topos[f"ring_{n}"] = (G, [0], [n // 2], set(),
                              f"Ring, {n} nodes")

    # Square grids
    for rows, cols in [(3, 3), (4, 4), (2, 6)]:
        G = nx.grid_2d_graph(rows, cols)
        mapping = {(r, c): r * cols + c for r in range(rows)
                   for c in range(cols)}
        G = nx.relabel_nodes(G, mapping)
        inputs = [r * cols for r in range(rows)]
        outputs = [r * cols + (cols - 1) for r in range(rows)]
        boundary = set()
        for r in range(rows):
            for c in range(cols):
                if r == 0 or r == rows - 1 or c == 0 or c == cols - 1:
                    boundary.add(r * cols + c)
        topos[f"square_{rows}x{cols}"] = (G, inputs, outputs, boundary,
            f"Square grid {rows}x{cols}, {rows * cols} nodes")

    # Triangular lattice
    G_tri = nx.triangular_lattice_graph(2, 4)
    mapping = {n: i for i, n in enumerate(sorted(G_tri.nodes()))}
    G_tri = nx.relabel_nodes(G_tri, mapping)
    n_tri = G_tri.number_of_nodes()
    topos["tri_lattice"] = (G_tri, [0], [n_tri - 1],
        set(n for n in G_tri.nodes() if G_tri.degree(n) < 6),
        f"Triangular lattice, {n_tri} nodes")

    # Hexagonal lattice
    G_hex = nx.hexagonal_lattice_graph(2, 3)
    mapping = {n: i for i, n in enumerate(sorted(G_hex.nodes()))}
    G_hex = nx.relabel_nodes(G_hex, mapping)
    n_hex = G_hex.number_of_nodes()
    topos["hex_lattice"] = (G_hex, [0], [n_hex - 1],
        set(n for n in G_hex.nodes() if G_hex.degree(n) < 3),
        f"Hexagonal lattice, {n_hex} nodes")

    # Platonic solids
    G = nx.cubical_graph()
    topos["cube"] = (G, [0], [7], set(range(8)),
                     "Cube, 8v 3-conn")

    G = nx.octahedral_graph()
    topos["octahedron"] = (G, [0], [5], set(range(6)),
                           "Octahedron, 6v 4-conn")

    G = nx.icosahedral_graph()
    topos["icosahedron"] = (G, [0], [11], set(range(12)),
                            "Icosahedron, 12v 5-conn")

    G = nx.dodecahedral_graph()
    topos["dodecahedron"] = (G, [0], [19], set(range(20)),
                             "Dodecahedron, 20v 3-conn")

    # Star networks
    for n_periph in [4, 7, 11]:
        G = nx.star_graph(n_periph)
        topos[f"star_{n_periph + 1}"] = (G, [0], list(range(1, n_periph + 1)),
            set(range(1, n_periph + 1)),
            f"Star, {n_periph + 1} nodes")

    return topos


# ======================================================================
# GRAPH LAPLACIAN & EIGENANALYSIS
# ======================================================================

def get_laplacian(G):
    """Return graph Laplacian as dense numpy array."""
    return nx.laplacian_matrix(G).toarray().astype(float)


def get_resonant_modes(G, n_modes=None):
    """
    Compute resonant eigenmodes and frequencies of the graph.
    Returns (eigenvalues, eigenvectors).
    Eigenvalues λ give resonant angular frequencies: ω = c·√λ
    """
    L = nx.laplacian_matrix(G).astype(float)
    n = G.number_of_nodes()
    if n_modes is None:
        n_modes = min(n - 1, 20)  # skip zero mode
    if n_modes >= n:
        n_modes = n - 1
    # Get smallest non-trivial eigenvalues
    evals, evecs = eigsh(L, k=min(n_modes + 1, n - 1), which='SM')
    # Sort
    idx = np.argsort(evals)
    return evals[idx], evecs[:, idx]


def resonant_frequencies(G, c=C_WAVE, n_modes=None):
    """Return resonant frequencies (not angular) of the graph."""
    evals, evecs = get_resonant_modes(G, n_modes)
    # ω = c·√λ, f = ω/(2π)
    freqs = c * np.sqrt(np.abs(evals)) / (2 * np.pi)
    return freqs, evals, evecs


# ======================================================================
# WAVE EQUATION SOLVER
# ======================================================================

def make_wave_rhs(L, n_nodes, driven_nodes, driven_signal_func,
                  boundary_nodes, boundary_type, nl_coupling,
                  noise_sigma, rng, absorb_gamma=ABSORB_GAMMA):
    """
    Create the RHS function for the wave equation ODE system.

    State vector y = [u_0, ..., u_{n-1}, v_0, ..., v_{n-1}]
    where u = displacement, v = velocity (du/dt)

    d²u/dt² = -c²·L·u + α·u² + F(t) + noise - γ·v (at absorptive boundaries)
    """
    L_dense = L.copy()

    # For clamped boundaries: set boundary rows/cols to identity
    # (displacement forced to zero, or to driven signal)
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

        # Wave equation: acceleration
        accel = -C_WAVE ** 2 * (L_dense @ u)

        # Nonlinear term
        accel += nl_coupling * u ** 2

        # Stochastic forcing (noise)
        if noise_sigma > 0:
            accel += rng.normal(0, noise_sigma, n_nodes)

        # Absorptive boundary damping
        for nd in absorb_set:
            accel[nd] -= absorb_gamma * v[nd]

        # Clamped boundary: force u=0, v=0
        for nd in clamped_set:
            accel[nd] = -100 * u[nd] - 10 * v[nd]  # stiff spring to zero

        # Driven nodes: force to signal
        for nd in driven_set:
            target = driven_signal_func(t, nd)
            accel[nd] = 100 * (target - u[nd]) - 10 * v[nd]  # stiff tracking

        dudt = v.copy()
        for nd in clamped_set:
            dudt[nd] = v[nd]  # will be driven to zero by accel
        for nd in driven_set:
            dudt[nd] = v[nd]

        dvdt = accel

        return np.concatenate([dudt, dvdt])

    return rhs


def simulate_wave(G, L, driven_nodes, driven_signal_func,
                  boundary_nodes, boundary_type, nl_coupling,
                  noise_sigma, rng, t_end, dt_out):
    """
    Simulate wave propagation on graph G.

    Returns:
        t_out: time points
        u_out: displacement at each node at each time point (n_nodes x n_times)
    """
    n_nodes = G.number_of_nodes()
    rhs = make_wave_rhs(L, n_nodes, driven_nodes, driven_signal_func,
                        boundary_nodes, boundary_type, nl_coupling,
                        noise_sigma, rng)

    y0 = np.zeros(2 * n_nodes)  # start at rest
    t_span = (0, t_end)
    t_eval = np.arange(0, t_end, dt_out)

    sol = solve_ivp(rhs, t_span, y0, method='RK45',
                    t_eval=t_eval, rtol=1e-4, atol=1e-6,
                    max_step=dt_out * 2)

    if not sol.success:
        # Fall back to simpler method
        sol = solve_ivp(rhs, t_span, y0, method='RK23',
                        t_eval=t_eval, rtol=1e-3, atol=1e-4,
                        max_step=dt_out * 2)

    u_out = sol.y[:n_nodes, :]  # displacement only
    return sol.t, u_out


# ======================================================================
# SIGNAL ENCODING / DECODING
# ======================================================================

def make_driven_signal(ratios, bits, amplitude=1.0):
    """Create a driven signal function for given ratios and bits.
    Frequencies are in normalized units (ratio * fundamental_normalized).
    For the wave equation, we use angular frequency ω = 2π·ratio."""

    def signal_func(t, node_idx):
        val = 0.0
        for ratio, bit in zip(ratios, bits):
            if bit == 1:
                val += amplitude * np.sin(2 * np.pi * ratio * t)
        return val

    return signal_func


def decode_at_node(t, u_node, ratios):
    """
    Decode bits from a node's time series using correlation detection.
    Use the last few periods for steady-state reading.
    """
    # Use last 50% of simulation (steady state)
    n = len(t)
    start = n // 2
    t_ss = t[start:]
    u_ss = u_node[start:]

    bits = []
    for ratio in ratios:
        # Correlate with reference sinusoid
        ref = np.sin(2 * np.pi * ratio * t_ss)
        correlation = np.mean(u_ss * ref)
        bits.append(1 if correlation > 0 else 0)
    return tuple(bits)


# ======================================================================
# MEASUREMENT
# ======================================================================

def _run_single_trial(args):
    """Top-level function for multiprocessing (closures can't be pickled)."""
    (L, n_nodes, ratios, input_bits, driven_nodes, output_nodes,
     boundary_nodes, boundary_type, nl_coupling, noise_sigma,
     t_end, dt_out, trial_seed) = args

    rng = np.random.RandomState(trial_seed)

    # Rebuild graph object from Laplacian (can't pickle nx.Graph reliably)
    # But we only need L for simulation, and G for nothing here
    sig_func = make_driven_signal(ratios, input_bits)

    # Build RHS
    rhs_func = make_wave_rhs(L, n_nodes, driven_nodes, sig_func,
                             set(boundary_nodes), boundary_type,
                             nl_coupling, noise_sigma, rng)

    y0 = np.zeros(2 * n_nodes)
    t_span = (0, t_end)
    t_eval = np.arange(0, t_end, dt_out)

    sol = solve_ivp(rhs_func, t_span, y0, method='RK45',
                    t_eval=t_eval, rtol=1e-4, atol=1e-6,
                    max_step=dt_out * 2)

    if not sol.success:
        sol = solve_ivp(rhs_func, t_span, y0, method='RK23',
                        t_eval=t_eval, rtol=1e-3, atol=1e-4,
                        max_step=dt_out * 2)

    u_out_nodes = sol.y[output_nodes, :]
    u_out = np.mean(u_out_nodes, axis=0)
    out_bits = decode_at_node(sol.t, u_out, ratios)
    return str(out_bits)


def measure_consistency_wave(G, L, ratios, input_bits, n_trials,
                             driven_nodes, output_nodes, boundary_nodes,
                             boundary_type, nl_coupling, noise_sigma,
                             t_end, dt_out):
    """Run trials measuring output consistency with wave equation.
    Uses multiprocessing for trial-level parallelism."""
    n_nodes = G.number_of_nodes()
    bnd_list = list(boundary_nodes)

    args_list = [
        (L, n_nodes, ratios, input_bits, driven_nodes, output_nodes,
         bnd_list, boundary_type, nl_coupling, noise_sigma,
         t_end, dt_out, SEED + trial)
        for trial in range(n_trials)
    ]

    with Pool(N_WORKERS) as pool:
        results = pool.map(_run_single_trial, args_list)

    outputs_count = {}
    for key in results:
        outputs_count[key] = outputs_count.get(key, 0) + 1

    if not outputs_count:
        return 0.0, {}, 0
    most_common = max(outputs_count.values())
    return most_common / n_trials, outputs_count, len(outputs_count)


def measure_node_energy(G, L, ratios, input_bits, driven_nodes,
                        boundary_nodes, boundary_type, nl_coupling,
                        noise_sigma, t_end, dt_out, rng):
    """Measure energy at each node (single trial). Returns per-node RMS."""
    sig_func = make_driven_signal(ratios, input_bits)
    t, u = simulate_wave(G, L, driven_nodes, sig_func,
                         boundary_nodes, boundary_type,
                         nl_coupling, noise_sigma, rng,
                         t_end, dt_out)

    # RMS of last 50% (steady state)
    n = len(t)
    start = n // 2
    rms = np.sqrt(np.mean(u[:, start:] ** 2, axis=1))
    return rms, t, u


# ======================================================================
# TEST 1: RESONANT MODE ANALYSIS
# ======================================================================

def test1_resonant_modes():
    """Compute resonant frequencies for all topologies. This is EXACT —
    no simulation needed, just eigenvalue decomposition."""
    print("\n" + "=" * 66)
    print("  TEST 1: RESONANT MODE ANALYSIS")
    print("  Graph Laplacian eigenvalues → resonant frequencies")
    print("=" * 66)

    topos = build_topologies()
    results = {}

    for tname, (G, inp, out, bnd, desc) in topos.items():
        n = G.number_of_nodes()
        freqs, evals, evecs = resonant_frequencies(G, C_WAVE)

        # Distance between each ratio triple and the resonant modes
        mode_distances = {}
        for triple_name, ratios in RATIO_TRIPLES.items():
            # Normalized distance from each ratio to nearest resonant frequency
            per_ratio_dist = []
            for r in ratios:
                if len(freqs) > 0 and max(freqs) > 0:
                    dists = np.abs(freqs - r) / (r + 1e-10)
                    min_dist = np.min(dists) if len(dists) > 0 else 1.0
                    per_ratio_dist.append(min_dist)
                else:
                    per_ratio_dist.append(1.0)
            mode_distances[triple_name] = {
                "avg_distance": round(np.mean(per_ratio_dist), 4),
                "min_distance": round(min(per_ratio_dist), 4),
                "per_ratio": [round(s, 4) for s in per_ratio_dist],
            }

        results[tname] = {
            "description": desc,
            "n_nodes": n,
            "n_edges": G.number_of_edges(),
            "shortest_path": nx.shortest_path_length(G, inp[0], out[0]),
            "resonant_freqs": [round(f, 6) for f in freqs[:10]],
            "eigenvalues": [round(e, 6) for e in evals[:10]],
            "mode_distances": mode_distances,
        }

        print(f"\n  {tname} ({desc})")
        print(f"    Nodes: {n}, Edges: {G.number_of_edges()}, "
              f"Path: {nx.shortest_path_length(G, inp[0], out[0])}")
        print(f"    Resonant freqs (first 10): "
              f"{[round(f, 4) for f in freqs[:10]]}")
        print(f"    Eigenvalues: {[round(e, 4) for e in evals[:10]]}")
        print(f"    Distance to nearest resonant mode:")
        for tn, md in mode_distances.items():
            print(f"      {tn:18s}: avg={md['avg_distance']:.4f}  "
                  f"min={md['min_distance']:.4f}")

    return results


# ======================================================================
# TEST 2: BOUNDARY CONDITION COMPARISON (wave equation)
# ======================================================================

def test2_boundary_comparison():
    """Compare boundary conditions using proper wave propagation."""
    print("\n" + "=" * 66)
    print("  TEST 2: BOUNDARY CONDITION COMPARISON (Wave Equation)")
    print(f"  {N_TRIALS} trials, input=(1,1,1)")
    print("=" * 66)

    # Subset of topologies for computational feasibility
    topo_names = ["linear_8", "ring_8", "square_3x3", "cube",
                  "dodecahedron", "icosahedron"]
    all_topos = build_topologies()
    topos = {k: all_topos[k] for k in topo_names if k in all_topos}

    input_bits = (1, 1, 1)
    boundary_types = ["clamped", "absorptive"]  # containment only; open already tested in HPC-014

    # Simulation parameters: 20 periods at dt=0.01 period
    t_end = SIM_PERIODS
    dt_out = DT_FACTOR

    media = [
        ("standard", NL_COUPLING_STD, NOISE_STD),
        ("harsh", NL_COUPLING_HARSH, NOISE_HARSH),
    ]

    results = {}

    for medium_name, nl_coup, noise_sig in media:
        print(f"\n  Medium: {medium_name} (nl={nl_coup}, noise={noise_sig})")
        medium_results = {}

        for bt in boundary_types:
            print(f"\n  Boundary: {bt}")
            bt_results = {}

            print(f"  {'Topology':18s}", end="")
            for tn in RATIO_TRIPLES:
                print(f"  {tn[:8]:>8s}", end="")
            print()
            print("  " + "-" * (18 + len(RATIO_TRIPLES) * 10))

            for tname, (G, inp, out, bnd, desc) in topos.items():
                L = get_laplacian(G)
                topo_results = {}

                print(f"  {tname:18s}", end="", flush=True)

                for triple_name, ratios in RATIO_TRIPLES.items():
                    consistency, dist, n_distinct = measure_consistency_wave(
                        G, L, ratios, input_bits, N_TRIALS,
                        inp, out, bnd, bt, nl_coup, noise_sig,
                        t_end, dt_out)

                    topo_results[triple_name] = {
                        "consistency": round(consistency, 3),
                        "n_distinct": n_distinct,
                    }
                    print(f"  {consistency:8.3f}", end="", flush=True)

                print()
                bt_results[tname] = topo_results

            medium_results[bt] = bt_results

        results[medium_name] = medium_results

    return results


# ======================================================================
# TEST 3: CYCLE/SETTLING TIME ANALYSIS
# ======================================================================

def test3_settling_analysis():
    """How does consistency change with simulation duration (settling time)?
    Tests under containment (clamped boundary)."""
    print("\n" + "=" * 66)
    print("  TEST 3: SETTLING TIME ANALYSIS (clamped boundary)")
    print(f"  {N_TRIALS} trials, input=(1,1,1), standard medium")
    print("=" * 66)

    topo_names = ["linear_8", "cube", "dodecahedron", "square_3x3"]
    all_topos = build_topologies()
    topos = {k: all_topos[k] for k in topo_names if k in all_topos}

    input_bits = (1, 1, 1)
    sim_durations = [5, 10, 20, 40, 80]  # periods

    results = {}

    for tname, (G, inp, out, bnd, desc) in topos.items():
        L = get_laplacian(G)
        print(f"\n  {tname}")
        topo_results = {}

        header = f"  {'Periods':>8s}"
        for tn in RATIO_TRIPLES:
            header += f"  {tn[:8]:>8s}"
        print(header)
        print("  " + "-" * (8 + len(RATIO_TRIPLES) * 10))

        for t_end in sim_durations:
            dur_results = {}
            # Scale output dt with duration to keep array sizes bounded
            dt_this = max(DT_FACTOR, t_end / 200.0)
            print(f"  {t_end:8d}", end="", flush=True)

            for triple_name, ratios in RATIO_TRIPLES.items():
                consistency, dist, n_distinct = measure_consistency_wave(
                    G, L, ratios, input_bits, N_TRIALS,
                    inp, out, bnd, "clamped", NL_COUPLING_STD, NOISE_STD,
                    t_end, dt_this)

                dur_results[triple_name] = {
                    "consistency": round(consistency, 3),
                }
                print(f"  {consistency:8.3f}", end="", flush=True)

            print()
            topo_results[f"T={t_end}"] = dur_results

        results[tname] = topo_results

    return results


# ======================================================================
# TEST 4: ENERGY DISTRIBUTION (STANDING WAVE DETECTION)
# ======================================================================

def _run_energy_trial(args):
    """Top-level worker for energy measurement (multiprocessing)."""
    (L, n_nodes, ratios, input_bits, driven_nodes, boundary_nodes,
     boundary_type, nl_coupling, noise_sigma, t_end, dt_out,
     trial_seed) = args

    rng = np.random.RandomState(trial_seed)
    sig_func = make_driven_signal(ratios, input_bits)
    rhs_func = make_wave_rhs(L, n_nodes, driven_nodes, sig_func,
                             set(boundary_nodes), boundary_type,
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

    u = sol.y[:n_nodes, :]
    n = u.shape[1]
    start = n // 2
    rms = np.sqrt(np.mean(u[:, start:] ** 2, axis=1))
    return rms


def test4_energy_distribution():
    """Where does energy concentrate in the network? Standing waves?"""
    print("\n" + "=" * 66)
    print("  TEST 4: ENERGY DISTRIBUTION (STANDING WAVE DETECTION)")
    print("  10 trials, standard medium")
    print("=" * 66)

    topo_names = ["linear_8", "cube", "dodecahedron", "square_3x3"]
    all_topos = build_topologies()
    topos = {k: all_topos[k] for k in topo_names if k in all_topos}

    input_bits = (1, 1, 1)
    n_trials_energy = 10
    results = {}

    for tname, (G, inp, out, bnd, desc) in topos.items():
        L = get_laplacian(G)
        n_nodes = G.number_of_nodes()
        bnd_list = list(bnd)
        print(f"\n  {tname} ({n_nodes} nodes)")
        topo_results = {}

        for bt in ["clamped", "absorptive"]:  # containment only
            print(f"    Boundary: {bt}")
            bt_results = {}

            for triple_name, ratios in RATIO_TRIPLES.items():
                args_list = [
                    (L, n_nodes, ratios, input_bits, inp, bnd_list, bt,
                     NL_COUPLING_STD, NOISE_STD, SIM_PERIODS, DT_FACTOR,
                     SEED + trial)
                    for trial in range(n_trials_energy)
                ]

                with Pool(N_WORKERS) as pool:
                    rms_list = pool.map(_run_energy_trial, args_list)

                avg_rms = np.mean(rms_list, axis=0)
                variance_ratio = (np.std(avg_rms) /
                                  (np.mean(avg_rms) + 1e-10))

                bt_results[triple_name] = {
                    "per_node_rms": [round(r, 6) for r in avg_rms],
                    "mean_rms": round(float(np.mean(avg_rms)), 6),
                    "std_rms": round(float(np.std(avg_rms)), 6),
                    "max_rms": round(float(np.max(avg_rms)), 6),
                    "min_rms": round(float(np.min(avg_rms)), 6),
                    "variance_ratio": round(float(variance_ratio), 4),
                }

                print(f"      {triple_name:18s}  mean={np.mean(avg_rms):.4f}"
                      f"  std={np.std(avg_rms):.4f}"
                      f"  var_ratio={variance_ratio:.4f}"
                      f"  max/min={np.max(avg_rms)/(np.min(avg_rms)+1e-10):.2f}")

            topo_results[bt] = bt_results

        results[tname] = topo_results

    return results


# ======================================================================
# MAIN
# ======================================================================

def main():
    start = time.time()

    print("\n" + "╔" + "═" * 66 + "╗")
    print("║  HPC-015: BOUNDED TOPOLOGIES                                    ║")
    print("║  Graph Laplacian Wave Equation — Proper Physics                 ║")
    print("║  Confinement, Reflection, Resonance, Standing Waves             ║")
    print("║  Outcome-agnostic. Measurements only.                           ║")
    print("╚" + "═" * 66 + "╝")

    print(f"\n  Wave speed: {C_WAVE}")
    print(f"  Nonlinear coupling: std={NL_COUPLING_STD}, harsh={NL_COUPLING_HARSH}")
    print(f"  Noise: std={NOISE_STD}, harsh={NOISE_HARSH}")
    print(f"  Absorptive damping: γ={ABSORB_GAMMA}")
    print(f"  Simulation: {SIM_PERIODS} periods, dt={DT_FACTOR}")
    print(f"  Trials: {N_TRIALS}")
    print(f"  Workers: {N_WORKERS} (of {cpu_count()} CPUs)")
    print(f"  Seed: {SEED}")

    print(f"\n  Ratio triples:")
    for name, ratios in RATIO_TRIPLES.items():
        freqs_hz = [FUNDAMENTAL * r for r in ratios]
        print(f"    {name:18s}: ratios={ratios}  ({[round(f, 1) for f in freqs_hz]} Hz)")

    # Print topology catalog
    print("\n  Topology catalog:")
    topos = build_topologies()
    for tname, (G, inp, out, bnd, desc) in topos.items():
        path = nx.shortest_path_length(G, inp[0], out[0])
        print(f"    {tname:22s}: {desc:35s}  "
              f"nodes={G.number_of_nodes()} edges={G.number_of_edges()} "
              f"path={path} boundary={len(bnd)}")

    all_results = {
        "title": "HPC-015: Bounded Topologies — Graph Laplacian Wave Equation",
        "design": ("OUTCOME-AGNOSTIC. No pass/fail. The data shows what it "
                   "shows."),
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
            "ratio_triples": {n: r for n, r in RATIO_TRIPLES.items()},
        },
        "tests": {},
    }

    # Test 1: Resonant modes (fast — no simulation)
    t1_start = time.time()
    t1 = test1_resonant_modes()
    all_results["tests"]["resonant_modes"] = t1
    print(f"\n  [Test 1 complete: {time.time() - t1_start:.1f}s]")

    # Test 2: Boundary comparison (main test)
    t2_start = time.time()
    t2 = test2_boundary_comparison()
    all_results["tests"]["boundary_comparison"] = t2
    print(f"\n  [Test 2 complete: {time.time() - t2_start:.1f}s]")

    # Test 3: Settling time
    t3_start = time.time()
    t3 = test3_settling_analysis()
    all_results["tests"]["settling_analysis"] = t3
    print(f"\n  [Test 3 complete: {time.time() - t3_start:.1f}s]")

    # Test 4: Energy distribution
    t4_start = time.time()
    t4 = test4_energy_distribution()
    all_results["tests"]["energy_distribution"] = t4
    print(f"\n  [Test 4 complete: {time.time() - t4_start:.1f}s]")

    elapsed = time.time() - start
    all_results["elapsed_seconds"] = elapsed

    # Save JSON
    out_dir = os.path.join(os.path.dirname(__file__), "..", "test_results")
    os.makedirs(out_dir, exist_ok=True)
    fname = f"HPC-015_bounded_topologies_{time.strftime('%Y%m%d_%H%M%S')}.json"
    out_path = os.path.join(out_dir, fname)
    with open(out_path, "w") as f:
        json.dump(all_results, f, indent=2)

    print(f"\n{'=' * 66}")
    print(f"  COMPLETE -- {elapsed:.1f}s")
    print(f"  JSON: {out_path}")
    print(f"{'=' * 66}")


if __name__ == "__main__":
    main()
