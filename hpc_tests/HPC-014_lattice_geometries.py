"""
HPC-014: Lattice Geometries — Topology-Dependent Signal Propagation
====================================================================

MOTIVATION: HPC-013 showed that rectangular lattices wider than 2 columns
destroy signal for all ratios (~0.15 = random). But only 4-connected
square grids were tested. Different geometric structures have fundamentally
different connectivity, path diversity, and mixing properties. This test
measures signal propagation through diverse topologies to determine whether
the lattice destruction is geometry-dependent.

CRITICAL DESIGN RULES:
  - OUTCOME-AGNOSTIC. No pass/fail. The data shows what it shows.
  - All ratios/topologies receive identical treatment.
  - Either outcome is informative.

TOPOLOGIES TESTED:
  1. Linear chain (2-connected, N nodes)
  2. Ring/cycle (2-connected, closed loop)
  3. Square grid (4-connected, various sizes)
  4. Triangular lattice (6-connected interior nodes)
  5. Hexagonal/honeycomb (3-connected)
  6. Star/hub (1 center + N peripherals)
  7. Cube (3-connected, 8 vertices)
  8. Octahedron (4-connected, 6 vertices)
  9. Icosahedron (5-connected, 12 vertices)
 10. Dodecahedron (3-connected, 20 vertices)

TESTS:
  1. Topology Comparison: All geometries, standard and harsh media,
     5 ratio triples, 200 trials. Measure consistency after propagation.

  2. Coupling Strength Sweep: For the most promising geometries from
     Test 1, sweep neighbor coupling from 0.01 to 0.50. Find optimal
     coupling per geometry.

  3. Path Length Analysis: Measure consistency vs minimum path length
     (input to output) across topologies. Normalize for path length
     to separate topology effect from depth effect.

  4. Connectivity vs Consistency: Plot average node degree against
     consistency to determine if connectivity helps or hurts.
"""

import numpy as np
import json
import time
import os
from collections import deque

# ======================================================================
# PARAMETERS
# ======================================================================

FUNDAMENTAL = 440.0
SAMPLE_RATE = 44100
NYQUIST = SAMPLE_RATE / 2
SEED = 42
BANDWIDTH_FRAC = 0.03
N_TRIALS = 200
N_SAMPLES = int(SAMPLE_RATE * 0.1)  # 100ms

# Media
STD_COUPLING = 0.15
STD_NOISE = 0.10
STD_ATTEN = 0.85

HARSH_COUPLING = 0.30
HARSH_NOISE = 0.30
HARSH_ATTEN = 0.70

# Default neighbor coupling
DEFAULT_NEIGHBOR_COUPLING = 0.05

# Ratio triples
RATIO_TRIPLES = {
    "phi_triple":    [1.0, 1.618033988749895, 2.618033988749895],
    "harmonic_632":  [1.0, 2.0, 3.0],
    "harmonic_432":  [1.0, 1.3333333333333333, 2.0],
    "sqrt2_triple":  [1.0, 1.4142135623730951, 2.0],
    "octave_triple": [1.0, 2.0, 4.0],
}


# ======================================================================
# GRAPH-BASED TOPOLOGY DEFINITIONS
# ======================================================================

def make_linear(n):
    """Linear chain: 0-1-2-...(n-1). Input=0, output=n-1."""
    adj = {i: [] for i in range(n)}
    for i in range(n - 1):
        adj[i].append(i + 1)
        adj[i + 1].append(i)
    return adj, [0], [n - 1]


def make_ring(n):
    """Ring: 0-1-2-...(n-1)-0. Input=0, output=n//2."""
    adj = {i: [] for i in range(n)}
    for i in range(n):
        adj[i].append((i + 1) % n)
        adj[(i + 1) % n].append(i)
    # Deduplicate
    for k in adj:
        adj[k] = list(set(adj[k]))
    return adj, [0], [n // 2]


def make_square_grid(rows, cols):
    """Square grid (4-connected). Input=left column, output=right column."""
    n = rows * cols
    adj = {i: [] for i in range(n)}
    for r in range(rows):
        for c in range(cols):
            idx = r * cols + c
            if c < cols - 1:
                right = r * cols + (c + 1)
                adj[idx].append(right)
                adj[right].append(idx)
            if r < rows - 1:
                down = (r + 1) * cols + c
                adj[idx].append(down)
                adj[down].append(idx)
    inputs = [r * cols for r in range(rows)]
    outputs = [r * cols + (cols - 1) for r in range(rows)]
    return adj, inputs, outputs


def make_triangular(rows, cols):
    """
    Triangular lattice: square grid + diagonal connections.
    Each interior node has 6 neighbors.
    """
    n = rows * cols
    adj = {i: [] for i in range(n)}
    for r in range(rows):
        for c in range(cols):
            idx = r * cols + c
            # Right
            if c < cols - 1:
                right = r * cols + (c + 1)
                adj[idx].append(right)
                adj[right].append(idx)
            # Down
            if r < rows - 1:
                down = (r + 1) * cols + c
                adj[idx].append(down)
                adj[down].append(idx)
            # Diagonal down-right
            if r < rows - 1 and c < cols - 1:
                diag = (r + 1) * cols + (c + 1)
                adj[idx].append(diag)
                adj[diag].append(idx)
    # Deduplicate
    for k in adj:
        adj[k] = list(set(adj[k]))
    inputs = [r * cols for r in range(rows)]
    outputs = [r * cols + (cols - 1) for r in range(rows)]
    return adj, inputs, outputs


def make_hexagonal(rows, cols):
    """
    Hexagonal/honeycomb lattice: 3-connected.
    Uses offset coordinate system.
    """
    n = rows * cols
    adj = {i: [] for i in range(n)}
    for r in range(rows):
        for c in range(cols):
            idx = r * cols + c
            # Right neighbor
            if c < cols - 1:
                right = r * cols + (c + 1)
                adj[idx].append(right)
                adj[right].append(idx)
            # Vertical neighbors depend on column parity (honeycomb offset)
            if r < rows - 1:
                if c % 2 == 0:
                    # Even column: connect down
                    down = (r + 1) * cols + c
                    adj[idx].append(down)
                    adj[down].append(idx)
                else:
                    # Odd column: connect down
                    down = (r + 1) * cols + c
                    adj[idx].append(down)
                    adj[down].append(idx)
            # Diagonal connections for honeycomb
            if c % 2 == 0:
                # Even col: down-left diagonal
                if r < rows - 1 and c > 0:
                    dl = (r + 1) * cols + (c - 1)
                    if dl not in adj[idx]:
                        adj[idx].append(dl)
                        adj[dl].append(idx)
            else:
                # Odd col: up-right diagonal
                if r > 0 and c < cols - 1:
                    ur = (r - 1) * cols + (c + 1)
                    if ur not in adj[idx]:
                        adj[idx].append(ur)
                        adj[ur].append(idx)
    # Deduplicate
    for k in adj:
        adj[k] = list(set(adj[k]))
    inputs = [r * cols for r in range(rows)]
    outputs = [r * cols + (cols - 1) for r in range(rows)]
    return adj, inputs, outputs


def make_star(n_peripheral):
    """
    Star/hub: node 0 is center, connected to all peripherals.
    Peripherals not connected to each other.
    Input=[0], output=peripherals.
    """
    n = 1 + n_peripheral
    adj = {i: [] for i in range(n)}
    for i in range(1, n):
        adj[0].append(i)
        adj[i].append(0)
    return adj, [0], list(range(1, n))


def make_cube():
    """Cube: 8 vertices, 3-connected. Input=[0], output=[7] (opposite corner)."""
    # Vertices: 0-7, edges of a cube
    edges = [
        (0, 1), (0, 2), (0, 4),
        (1, 3), (1, 5),
        (2, 3), (2, 6),
        (3, 7),
        (4, 5), (4, 6),
        (5, 7),
        (6, 7),
    ]
    adj = {i: [] for i in range(8)}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    return adj, [0], [7]


def make_octahedron():
    """Octahedron: 6 vertices, 4-connected. Input=[0], output=[5] (opposite)."""
    # Top=0, bottom=5, equator=1,2,3,4
    edges = [
        (0, 1), (0, 2), (0, 3), (0, 4),  # top to equator
        (5, 1), (5, 2), (5, 3), (5, 4),  # bottom to equator
        (1, 2), (2, 3), (3, 4), (4, 1),  # equator ring
    ]
    adj = {i: [] for i in range(6)}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    return adj, [0], [5]


def make_icosahedron():
    """Icosahedron: 12 vertices, 5-connected. Input=[0], output=[11]."""
    edges = [
        (0, 1), (0, 2), (0, 3), (0, 4), (0, 5),
        (1, 2), (2, 3), (3, 4), (4, 5), (5, 1),
        (1, 6), (2, 6), (2, 7), (3, 7), (3, 8),
        (4, 8), (4, 9), (5, 9), (5, 10), (1, 10),
        (6, 7), (7, 8), (8, 9), (9, 10), (10, 6),
        (6, 11), (7, 11), (8, 11), (9, 11), (10, 11),
    ]
    adj = {i: [] for i in range(12)}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    return adj, [0], [11]


def make_dodecahedron():
    """Dodecahedron: 20 vertices, 3-connected. Input=[0], output=[19]."""
    edges = [
        (0, 1), (0, 4), (0, 5),
        (1, 2), (1, 6),
        (2, 3), (2, 7),
        (3, 4), (3, 8),
        (4, 9),
        (5, 10), (5, 14),
        (6, 10), (6, 11),
        (7, 11), (7, 12),
        (8, 12), (8, 13),
        (9, 13), (9, 14),
        (10, 15),
        (11, 16),
        (12, 17),
        (13, 18),
        (14, 19),
        (15, 16), (15, 19),
        (16, 17),
        (17, 18),
        (18, 19),
    ]
    adj = {i: [] for i in range(20)}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    return adj, [0], [19]


# ======================================================================
# GRAPH ANALYSIS
# ======================================================================

def shortest_path_length(adj, src_nodes, dst_nodes):
    """BFS shortest path from any src to any dst."""
    visited = set()
    queue = deque()
    for s in src_nodes:
        queue.append((s, 0))
        visited.add(s)
    while queue:
        node, dist = queue.popleft()
        if node in dst_nodes:
            return dist
        for nbr in adj[node]:
            if nbr not in visited:
                visited.add(nbr)
                queue.append((nbr, dist + 1))
    return -1


def graph_stats(adj, inputs, outputs):
    """Compute graph statistics."""
    n_nodes = len(adj)
    degrees = [len(adj[i]) for i in range(n_nodes)]
    avg_degree = np.mean(degrees)
    min_degree = min(degrees)
    max_degree = max(degrees)
    n_edges = sum(degrees) // 2
    path_len = shortest_path_length(adj, inputs, outputs)
    return {
        "n_nodes": n_nodes,
        "n_edges": n_edges,
        "avg_degree": round(avg_degree, 2),
        "min_degree": min_degree,
        "max_degree": max_degree,
        "shortest_path": path_len,
        "n_inputs": len(inputs),
        "n_outputs": len(outputs),
    }


# ======================================================================
# SIGNAL PROCESSING
# ======================================================================

def get_freqs(ratios):
    return [FUNDAMENTAL * r for r in ratios]


def encode_three(t, freqs, bits):
    composite = np.zeros_like(t)
    for freq, bit in zip(freqs, bits):
        if bit == 1:
            composite += np.sin(2 * np.pi * freq * t)
    return composite


def apply_medium(signal, rng, coupling, noise_sigma, attenuation):
    output = attenuation * (signal + coupling * signal ** 2)
    output += rng.normal(0, noise_sigma, len(output))
    return output


def bandpass_fft(signal, target_freq, bandwidth_frac=BANDWIDTH_FRAC):
    n = len(signal)
    freqs_fft = np.fft.rfftfreq(n, d=1.0 / SAMPLE_RATE)
    spectrum = np.fft.rfft(signal)
    f_low = target_freq * (1 - bandwidth_frac)
    f_high = target_freq * (1 + bandwidth_frac)
    mask = (freqs_fft >= f_low) & (freqs_fft <= f_high)
    filtered = np.zeros_like(spectrum)
    filtered[mask] = spectrum[mask]
    return np.fft.irfft(filtered, n=n)


def decode_bits(signal, t, freqs):
    center = len(t) // 2
    bits = []
    for freq in freqs:
        filtered = bandpass_fft(signal, freq)
        bits.append(1 if filtered[center] > 0 else 0)
    return tuple(bits)


# ======================================================================
# GRAPH PROPAGATION ENGINE
# ======================================================================

def propagate_through_graph(adj, inputs, outputs, input_signal, rng,
                            coupling, noise_sigma, attenuation,
                            neighbor_coupling):
    """
    Propagate signal through an arbitrary graph topology.

    Algorithm:
      1. Initialize input nodes with the signal.
      2. Use BFS layers from input nodes.
      3. For each layer, apply nonlinear medium, then mix with neighbors
         from previous layers (weighted by neighbor_coupling).
      4. Output = average of output node signals.
    """
    n = len(input_signal)
    n_nodes = len(adj)

    # BFS layering from inputs
    layer_of = {}
    queue = deque()
    for s in inputs:
        layer_of[s] = 0
        queue.append(s)
    while queue:
        node = queue.popleft()
        for nbr in adj[node]:
            if nbr not in layer_of:
                layer_of[nbr] = layer_of[node] + 1
                queue.append(nbr)

    max_layer = max(layer_of.values()) if layer_of else 0

    # Initialize node signals
    node_signals = {i: np.zeros(n) for i in range(n_nodes)}
    for s in inputs:
        node_signals[s] = input_signal.copy()

    # Process layer by layer
    for layer in range(max_layer + 1):
        nodes_in_layer = [nd for nd, ly in layer_of.items() if ly == layer]

        new_signals = {}
        for nd in nodes_in_layer:
            # Apply nonlinear medium
            processed = apply_medium(node_signals[nd], rng,
                                     coupling, noise_sigma, attenuation)

            # Mix with neighbor signals (from previous layers only)
            prev_neighbors = [nbr for nbr in adj[nd]
                              if layer_of.get(nbr, -1) < layer]
            if prev_neighbors:
                nbr_sum = np.zeros(n)
                for nbr in prev_neighbors:
                    nbr_sum += node_signals[nbr]
                nbr_avg = nbr_sum / len(prev_neighbors)
                mixed = ((1 - neighbor_coupling) * processed
                         + neighbor_coupling * nbr_avg)
            else:
                mixed = processed

            new_signals[nd] = mixed

            # Forward to next-layer neighbors
            for nbr in adj[nd]:
                if layer_of.get(nbr, -1) == layer + 1:
                    # Accumulate input from this node
                    if np.all(node_signals[nbr] == 0):
                        node_signals[nbr] = mixed.copy()
                    else:
                        # Average with existing input from other feeders
                        node_signals[nbr] = (node_signals[nbr] + mixed) / 2

        for nd, sig in new_signals.items():
            node_signals[nd] = sig

    # Output: average of output nodes
    output = np.zeros(n)
    n_out = 0
    for o in outputs:
        if o in node_signals:
            output += node_signals[o]
            n_out += 1
    if n_out > 0:
        output /= n_out

    return output


def measure_consistency(freqs, input_bits, n_trials, adj, inputs, outputs,
                        coupling, noise_sigma, attenuation,
                        neighbor_coupling=DEFAULT_NEIGHBOR_COUPLING):
    """Run trials and measure output consistency."""
    outputs_count = {}
    for trial in range(n_trials):
        rng = np.random.RandomState(SEED + trial)
        t = np.arange(N_SAMPLES) / SAMPLE_RATE
        signal = encode_three(t, freqs, input_bits)

        output = propagate_through_graph(
            adj, inputs, outputs, signal, rng,
            coupling, noise_sigma, attenuation, neighbor_coupling)

        out_bits = decode_bits(output, t, freqs)
        key = str(out_bits)
        outputs_count[key] = outputs_count.get(key, 0) + 1

    if not outputs_count:
        return 0.0, {}, 0
    most_common = max(outputs_count.values())
    return most_common / n_trials, outputs_count, len(outputs_count)


# ======================================================================
# ALL TOPOLOGIES
# ======================================================================

def build_all_topologies():
    """Build all topology definitions with metadata."""
    topos = {}

    # Linear chains
    for n in [4, 8, 12]:
        adj, inp, out = make_linear(n)
        topos[f"linear_{n}"] = (adj, inp, out, f"Linear chain, {n} nodes")

    # Rings
    for n in [6, 8, 12]:
        adj, inp, out = make_ring(n)
        topos[f"ring_{n}"] = (adj, inp, out, f"Ring, {n} nodes")

    # Square grids
    for r, c in [(2, 2), (2, 4), (4, 2), (3, 3), (2, 6), (6, 2)]:
        adj, inp, out = make_square_grid(r, c)
        topos[f"square_{r}x{c}"] = (adj, inp, out,
                                     f"Square grid {r}x{c}, {r*c} nodes")

    # Triangular lattices
    for r, c in [(2, 4), (4, 2), (3, 3)]:
        adj, inp, out = make_triangular(r, c)
        topos[f"tri_{r}x{c}"] = (adj, inp, out,
                                  f"Triangular lattice {r}x{c}, {r*c} nodes")

    # Hexagonal lattices
    for r, c in [(2, 4), (4, 2), (3, 3)]:
        adj, inp, out = make_hexagonal(r, c)
        topos[f"hex_{r}x{c}"] = (adj, inp, out,
                                  f"Hexagonal lattice {r}x{c}, {r*c} nodes")

    # Star
    for n in [4, 7, 11]:
        adj, inp, out = make_star(n)
        topos[f"star_{n+1}"] = (adj, inp, out,
                                f"Star/hub, {n+1} nodes ({n} peripheral)")

    # Platonic solids
    adj, inp, out = make_cube()
    topos["cube"] = (adj, inp, out, "Cube, 8 vertices, 3-connected")

    adj, inp, out = make_octahedron()
    topos["octahedron"] = (adj, inp, out, "Octahedron, 6 vertices, 4-connected")

    adj, inp, out = make_icosahedron()
    topos["icosahedron"] = (adj, inp, out, "Icosahedron, 12 vertices, 5-connected")

    adj, inp, out = make_dodecahedron()
    topos["dodecahedron"] = (adj, inp, out, "Dodecahedron, 20 vertices, 3-connected")

    return topos


# ======================================================================
# TEST 1: TOPOLOGY COMPARISON
# ======================================================================

def test1_topology_comparison():
    """All topologies, all ratio triples, standard + harsh media."""
    print("\n" + "=" * 66)
    print("  TEST 1: TOPOLOGY COMPARISON")
    print(f"  {N_TRIALS} trials, input=(1,1,1)")
    print("=" * 66)

    topos = build_all_topologies()
    input_bits = (1, 1, 1)

    media = [
        ("standard", STD_COUPLING, STD_NOISE, STD_ATTEN),
        ("harsh", HARSH_COUPLING, HARSH_NOISE, HARSH_ATTEN),
    ]

    results = {}

    for medium_name, coup, noise, atten in media:
        medium_results = {}

        # Print header
        print(f"\n  Medium: {medium_name} (coupling={coup}, noise={noise},"
              f" atten={atten})")

        # Get stats for each topology
        topo_stats = {}
        for tname, (adj, inp, out, desc) in topos.items():
            stats = graph_stats(adj, inp, out)
            topo_stats[tname] = stats

        # Print topology info header
        print(f"\n  {'Topology':22s} {'Nodes':>5s} {'Edges':>5s} {'AvgDeg':>6s}"
              f" {'Path':>4s}", end="")
        for tn in RATIO_TRIPLES:
            print(f"  {tn[:8]:>8s}", end="")
        print()
        print("  " + "-" * (22 + 5 + 5 + 6 + 4 + len(RATIO_TRIPLES) * 10))

        for tname, (adj, inp, out, desc) in topos.items():
            stats = topo_stats[tname]
            topo_results = {"description": desc, "stats": stats, "ratios": {}}

            print(f"  {tname:22s} {stats['n_nodes']:5d} {stats['n_edges']:5d}"
                  f" {stats['avg_degree']:6.2f} {stats['shortest_path']:4d}",
                  end="")

            for triple_name, ratios in RATIO_TRIPLES.items():
                freqs = get_freqs(ratios)
                if max(freqs) >= NYQUIST:
                    topo_results["ratios"][triple_name] = {"consistency": -1}
                    print(f"  {'skip':>8s}", end="")
                    continue

                consistency, dist, n_distinct = measure_consistency(
                    freqs, input_bits, N_TRIALS, adj, inp, out,
                    coup, noise, atten)

                topo_results["ratios"][triple_name] = {
                    "consistency": round(consistency, 3),
                    "n_distinct": n_distinct,
                }
                print(f"  {consistency:8.3f}", end="")

            print()
            medium_results[tname] = topo_results

        results[medium_name] = medium_results

    return results


# ======================================================================
# TEST 2: COUPLING STRENGTH SWEEP
# ======================================================================

def test2_coupling_sweep():
    """
    For selected topologies, sweep neighbor coupling from 0.01 to 0.50.
    """
    print("\n" + "=" * 66)
    print("  TEST 2: COUPLING STRENGTH SWEEP")
    print(f"  {N_TRIALS} trials, input=(1,1,1), harsh medium")
    print("=" * 66)

    coupling_values = [0.01, 0.02, 0.05, 0.10, 0.15, 0.20, 0.30, 0.50]

    # Selected topologies (diverse geometry)
    selected = {
        "cube": (*make_cube(), "Cube 8v 3-conn"),
        "octahedron": (*make_octahedron(), "Octahedron 6v 4-conn"),
        "icosahedron": (*make_icosahedron(), "Icosahedron 12v 5-conn"),
        "dodecahedron": (*make_dodecahedron(), "Dodecahedron 20v 3-conn"),
        "hex_4x2": (*make_hexagonal(4, 2), "Hex 4x2"),
        "tri_4x2": (*make_triangular(4, 2), "Tri 4x2"),
        "square_4x2": (*make_square_grid(4, 2), "Square 4x2"),
        "ring_8": (*make_ring(8), "Ring 8"),
        "star_8": (*make_star(7), "Star 8"),
    }

    input_bits = (1, 1, 1)
    results = {}

    for tname, (adj, inp, out, desc) in selected.items():
        print(f"\n  {tname} ({desc})")
        topo_results = {}

        header = f"    {'Coupling':>8s}"
        for tn in RATIO_TRIPLES:
            header += f"  {tn[:8]:>8s}"
        print(header)
        print("    " + "-" * (8 + len(RATIO_TRIPLES) * 10))

        for nc in coupling_values:
            coupling_results = {}
            print(f"    {nc:8.2f}", end="")

            for triple_name, ratios in RATIO_TRIPLES.items():
                freqs = get_freqs(ratios)
                if max(freqs) >= NYQUIST:
                    coupling_results[triple_name] = {"consistency": -1}
                    print(f"  {'skip':>8s}", end="")
                    continue

                consistency, dist, n_distinct = measure_consistency(
                    freqs, input_bits, N_TRIALS, adj, inp, out,
                    HARSH_COUPLING, HARSH_NOISE, HARSH_ATTEN,
                    neighbor_coupling=nc)

                coupling_results[triple_name] = {
                    "consistency": round(consistency, 3),
                }
                print(f"  {consistency:8.3f}", end="")

            print()
            topo_results[f"nc_{nc:.2f}"] = coupling_results

        results[tname] = topo_results

    return results


# ======================================================================
# TEST 3: PATH LENGTH ANALYSIS
# ======================================================================

def test3_path_analysis():
    """
    Measure consistency normalized by path length.
    """
    print("\n" + "=" * 66)
    print("  TEST 3: PATH LENGTH vs CONSISTENCY")
    print(f"  All topologies, harsh medium, {N_TRIALS} trials")
    print("=" * 66)

    topos = build_all_topologies()
    input_bits = (1, 1, 1)
    results = {}

    # Use phi_triple as representative
    ratios = RATIO_TRIPLES["phi_triple"]
    freqs = get_freqs(ratios)

    print(f"\n  Using phi_triple for path length analysis")
    print(f"  {'Topology':22s} {'Nodes':>5s} {'Path':>4s} {'Consist':>8s}"
          f" {'C/path':>7s} {'AvgDeg':>6s}")
    print("  " + "-" * 56)

    for tname, (adj, inp, out, desc) in topos.items():
        stats = graph_stats(adj, inp, out)
        path_len = stats["shortest_path"]

        consistency, dist, n_distinct = measure_consistency(
            freqs, input_bits, N_TRIALS, adj, inp, out,
            HARSH_COUPLING, HARSH_NOISE, HARSH_ATTEN)

        c_per_path = consistency / path_len if path_len > 0 else 0

        results[tname] = {
            "stats": stats,
            "consistency": round(consistency, 3),
            "consistency_per_path": round(c_per_path, 4),
        }

        print(f"  {tname:22s} {stats['n_nodes']:5d} {path_len:4d}"
              f" {consistency:8.3f} {c_per_path:7.4f} {stats['avg_degree']:6.2f}")

    return results


# ======================================================================
# TEST 4: CONNECTIVITY vs CONSISTENCY
# ======================================================================

def test4_connectivity_analysis():
    """
    Measure consistency for all ratios across topologies, analyze
    relationship between average degree and consistency.
    """
    print("\n" + "=" * 66)
    print("  TEST 4: CONNECTIVITY vs CONSISTENCY")
    print(f"  All topologies, all ratios, harsh medium, {N_TRIALS} trials")
    print("=" * 66)

    topos = build_all_topologies()
    input_bits = (1, 1, 1)
    results = {}

    # Group by similar node counts for fair comparison
    print(f"\n  {'Topology':22s} {'AvgDeg':>6s} {'Nodes':>5s}", end="")
    for tn in RATIO_TRIPLES:
        print(f"  {tn[:8]:>8s}", end="")
    print()
    print("  " + "-" * (22 + 6 + 5 + len(RATIO_TRIPLES) * 10))

    for tname, (adj, inp, out, desc) in topos.items():
        stats = graph_stats(adj, inp, out)
        topo_results = {"stats": stats, "ratios": {}}

        print(f"  {tname:22s} {stats['avg_degree']:6.2f} {stats['n_nodes']:5d}",
              end="")

        for triple_name, ratios in RATIO_TRIPLES.items():
            freqs = get_freqs(ratios)
            if max(freqs) >= NYQUIST:
                topo_results["ratios"][triple_name] = {"consistency": -1}
                print(f"  {'skip':>8s}", end="")
                continue

            consistency, dist, n_distinct = measure_consistency(
                freqs, input_bits, N_TRIALS, adj, inp, out,
                HARSH_COUPLING, HARSH_NOISE, HARSH_ATTEN)

            topo_results["ratios"][triple_name] = {
                "consistency": round(consistency, 3),
            }
            print(f"  {consistency:8.3f}", end="")

        print()
        results[tname] = topo_results

    return results


# ======================================================================
# MAIN
# ======================================================================

def main():
    start = time.time()

    print("\n" + "╔" + "═" * 66 + "╗")
    print("║  HPC-014: LATTICE GEOMETRIES                                    ║")
    print("║  Topology-Dependent Signal Propagation                          ║")
    print("║  Outcome-agnostic. Measurements only.                           ║")
    print("╚" + "═" * 66 + "╝")
    print(f"\n  Fundamental: {FUNDAMENTAL} Hz")
    print(f"  Sample rate: {SAMPLE_RATE} Hz")
    print(f"  Seed: {SEED}")
    print(f"  Default neighbor coupling: {DEFAULT_NEIGHBOR_COUPLING}")
    print(f"  Standard medium: coupling={STD_COUPLING}, noise={STD_NOISE},"
          f" atten={STD_ATTEN}")
    print(f"  Harsh medium: coupling={HARSH_COUPLING}, noise={HARSH_NOISE},"
          f" atten={HARSH_ATTEN}")

    # Print topology catalog
    print("\n  Topology catalog:")
    topos = build_all_topologies()
    for tname, (adj, inp, out, desc) in topos.items():
        stats = graph_stats(adj, inp, out)
        print(f"    {tname:22s}: {desc:42s} "
              f"deg={stats['avg_degree']:.1f} path={stats['shortest_path']}")

    print(f"\n  Ratio triples:")
    for name, ratios in RATIO_TRIPLES.items():
        freqs = get_freqs(ratios)
        print(f"    {name:18s}: {[round(f, 1) for f in freqs]} Hz")

    all_results = {
        "title": "HPC-014: Lattice Geometries",
        "design": ("OUTCOME-AGNOSTIC. No pass/fail. The data shows what it "
                   "shows. Either outcome is informative."),
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "parameters": {
            "fundamental_hz": FUNDAMENTAL,
            "sample_rate_hz": SAMPLE_RATE,
            "seed": SEED,
            "default_neighbor_coupling": DEFAULT_NEIGHBOR_COUPLING,
            "standard_medium": {
                "coupling": STD_COUPLING,
                "noise_sigma": STD_NOISE,
                "attenuation": STD_ATTEN,
            },
            "harsh_medium": {
                "coupling": HARSH_COUPLING,
                "noise_sigma": HARSH_NOISE,
                "attenuation": HARSH_ATTEN,
            },
            "n_trials": N_TRIALS,
            "ratio_triples": {n: r for n, r in RATIO_TRIPLES.items()},
        },
        "tests": {},
    }

    # Test 1
    t1 = test1_topology_comparison()
    all_results["tests"]["topology_comparison"] = t1

    # Test 2
    t2 = test2_coupling_sweep()
    all_results["tests"]["coupling_sweep"] = t2

    # Test 3
    t3 = test3_path_analysis()
    all_results["tests"]["path_analysis"] = t3

    # Test 4
    t4 = test4_connectivity_analysis()
    all_results["tests"]["connectivity_analysis"] = t4

    elapsed = time.time() - start
    all_results["elapsed_seconds"] = elapsed

    # Save JSON
    out_dir = os.path.join(os.path.dirname(__file__), "..", "test_results")
    os.makedirs(out_dir, exist_ok=True)
    fname = f"HPC-014_lattice_geometries_{time.strftime('%Y%m%d_%H%M%S')}.json"
    out_path = os.path.join(out_dir, fname)
    with open(out_path, "w") as f:
        json.dump(all_results, f, indent=2)

    print(f"\n{'=' * 66}")
    print(f"  COMPLETE -- {elapsed:.1f}s")
    print(f"  JSON: {out_path}")
    print(f"{'=' * 66}")


if __name__ == "__main__":
    main()
