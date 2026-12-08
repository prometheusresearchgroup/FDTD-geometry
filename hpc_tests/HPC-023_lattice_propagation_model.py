#!/usr/bin/env python3
"""
HPC-023: FCC Lattice Propagation Model — Cascaded Transfer Function
====================================================================
Models an FCC lattice of icosahedral acoustic chambers using the
single-chamber transfer function extracted from HPC-022 data.

Instead of full FDTD across all chambers, this propagates the
transfer function through a graph: pole output of each chamber
becomes the equatorial input of its 12 FCC neighbors.

Usage:
  python3 HPC-023_lattice_propagation_model.py                    # Uses HPC-021A data
  python3 HPC-023_lattice_propagation_model.py --sweep-data FILE  # Uses HPC-022 sweep data
  python3 HPC-023_lattice_propagation_model.py --layers 5         # 5-layer deep crystal
"""

import json
import sys
import os
import argparse
import numpy as np
from datetime import datetime
from collections import defaultdict


# ══════════════════════════════════════════════════════════════════════════════
# 1. TRANSFER FUNCTION EXTRACTION
# ══════════════════════════════════════════════════════════════════════════════

def extract_transfer_function_021a(results_path):
    """
    Extract single-chamber transfer function from HPC-021A C01 data.
    Returns a dict mapping input characteristics to output characteristics
    at poles and equatorial vertices.
    """
    with open(results_path) as f:
        results = json.load(f)

    # C01 = open icosahedron, single freq
    c01 = results[0]
    dets = c01['detectors']
    f0 = c01.get('f0', 0.7143)

    tf = {
        'source': 'HPC-021A_C01',
        'f0': f0,
        'poles': {},
        'equatorial': {},
        'center': {},
    }

    # Extract pole transfer function
    for dn, dd in dets.items():
        if 'vertex_00' in dn or 'vertex_01' in dn:
            peaks = dd.get('peak_frequencies', [])
            tf['poles'][dn] = {
                'rms': dd.get('rms_pressure', 0),
                'peak_ratios': [p['freq_ratio'] for p in peaks],
                'peak_magnitudes': [p['magnitude'] for p in peaks],
                'peak_mag_dB': [p['magnitude_dB'] for p in peaks],
                'n_peaks': dd.get('n_spectral_peaks', 0),
                'coherence': dd.get('coherence', 0),
            }
        elif 'vertex' in dn or 'vtx' in dn:
            peaks = dd.get('peak_frequencies', [])
            tf['equatorial'][dn] = {
                'rms': dd.get('rms_pressure', 0),
                'peak_ratios': [p['freq_ratio'] for p in peaks],
                'peak_magnitudes': [p['magnitude'] for p in peaks],
                'n_peaks': dd.get('n_spectral_peaks', 0),
            }

    center = dets.get('center', {})
    if center:
        peaks = center.get('peak_frequencies', [])
        tf['center'] = {
            'rms': center.get('rms_pressure', 0),
            'peak_ratios': [p['freq_ratio'] for p in peaks],
            'peak_magnitudes': [p['magnitude'] for p in peaks],
        }

    return tf


def extract_transfer_function_sweep(sweep_path):
    """
    Extract frequency-dependent transfer function from HPC-022 sweep data.
    Returns a dict mapping input f0 → pole output characteristics.
    This gives us the full transfer curve, not just one operating point.
    """
    with open(sweep_path) as f:
        results = json.load(f)

    tf_sweep = {
        'source': 'HPC-022_sweep',
        'sweep_points': [],
    }

    for r in results:
        config = r.get('config', '?')
        f0 = r.get('f0', 0)
        dets = r.get('detectors', {})
        summary = r.get('summary', {})

        point = {
            'config': config,
            'f0': f0,
            'f0_mult': summary.get('f0_multiplier', 0),
            'pole_rms': [],
            'pole_dominant_ratio': [],
            'pole_peak_count': [],
            'pole_peaks': [],
        }

        for dn, dd in dets.items():
            if 'pole' in dn or 'vertex_00' in dn or 'vertex_01' in dn:
                point['pole_rms'].append(dd.get('rms_pressure', 0))
                peaks = dd.get('peak_frequencies', [])
                if peaks:
                    point['pole_dominant_ratio'].append(peaks[0]['freq_ratio'])
                point['pole_peak_count'].append(dd.get('n_spectral_peaks', 0))
                point['pole_peaks'].append([p['freq_ratio'] for p in peaks])

        tf_sweep['sweep_points'].append(point)

    return tf_sweep


# ══════════════════════════════════════════════════════════════════════════════
# 2. FCC LATTICE GRAPH
# ══════════════════════════════════════════════════════════════════════════════

def build_fcc_lattice(nx, ny, nz):
    """
    Build an FCC lattice graph with nx × ny × nz unit cells.
    Each unit cell has 4 atoms. Returns nodes and neighbor lists.

    FCC basis vectors (conventional cell):
      Atom 0: (0, 0, 0)
      Atom 1: (0.5, 0.5, 0)
      Atom 2: (0.5, 0, 0.5)
      Atom 3: (0, 0.5, 0.5)

    Each atom has 12 nearest neighbors at distance a/sqrt(2).
    """
    basis = np.array([
        [0.0, 0.0, 0.0],
        [0.5, 0.5, 0.0],
        [0.5, 0.0, 0.5],
        [0.0, 0.5, 0.5],
    ])

    nodes = {}  # (ix, iy, iz, ib) -> node_id
    positions = []
    node_id = 0

    for ix in range(nx):
        for iy in range(ny):
            for iz in range(nz):
                for ib in range(4):
                    pos = np.array([ix, iy, iz]) + basis[ib]
                    nodes[(ix, iy, iz, ib)] = node_id
                    positions.append(pos)
                    node_id += 1

    positions = np.array(positions)
    n_nodes = len(positions)

    # Find 12 nearest neighbors for each node
    neighbors = [[] for _ in range(n_nodes)]
    nn_dist = 1.0 / np.sqrt(2)  # FCC nearest-neighbor distance (in units of a)
    tol = 0.01

    for i in range(n_nodes):
        dists = np.linalg.norm(positions - positions[i], axis=1)
        nn_mask = np.abs(dists - nn_dist) < tol
        nn_mask[i] = False
        neighbors[i] = list(np.where(nn_mask)[0])

    return {
        'n_nodes': n_nodes,
        'positions': positions,
        'neighbors': neighbors,
        'dims': (nx, ny, nz),
    }


def get_layer_nodes(lattice, layer_axis='x', layer_idx=0):
    """Get all node indices in a specific layer (for input/output faces)."""
    positions = lattice['positions']
    if layer_axis == 'x':
        col = 0
    elif layer_axis == 'y':
        col = 1
    else:
        col = 2

    # Find unique layer positions
    layer_vals = np.unique(np.round(positions[:, col], 4))
    if layer_idx < 0:
        layer_idx = len(layer_vals) + layer_idx
    target = layer_vals[min(layer_idx, len(layer_vals) - 1)]

    return list(np.where(np.abs(positions[:, col] - target) < 0.01)[0])


# ══════════════════════════════════════════════════════════════════════════════
# 3. PROPAGATION MODEL
# ══════════════════════════════════════════════════════════════════════════════

def propagate_single_tf(lattice, transfer_function, input_nodes, n_iterations=None):
    """
    Propagate a single transfer function through the FCC lattice.

    Model:
      - Each node has a 'state': a spectral vector (peak magnitudes at fixed ratios)
      - At each step, each node's pole output is computed from its state
        using the transfer function
      - The pole output is distributed to all 12 neighbors as their new input
      - Each neighbor applies the transfer function to get its new state

    Simplified model (v1):
      - State = scalar RMS energy
      - Transfer function = pole_rms / input_rms (gain factor)
      - Propagation: each node receives sum of neighbor pole outputs,
        applies gain, produces its own pole output
    """
    n_nodes = lattice['n_nodes']
    neighbors = lattice['neighbors']

    # Extract gain from transfer function
    # Pole RMS / mean equatorial RMS = the cavity's amplification/attenuation
    pole_data = list(transfer_function['poles'].values())
    eq_data = list(transfer_function['equatorial'].values())

    if not pole_data or not eq_data:
        print("WARNING: No pole or equatorial data in transfer function")
        return None

    pole_rms_mean = np.mean([p['rms'] for p in pole_data])
    eq_rms_mean = np.mean([e['rms'] for e in eq_data])
    center_rms = transfer_function['center'].get('rms', eq_rms_mean)

    # The cavity gain: what fraction of input energy reaches the poles
    # Input is at equator (like neighbor pole outputs), output is at poles
    # We use the ratio: pole_rms / center_rms as the cavity's focusing gain
    # (center represents the "average" input level)
    if center_rms > 0:
        cavity_gain = pole_rms_mean / center_rms
    else:
        cavity_gain = 1.0

    # Distribution factor: pole output splits across 12 neighbors
    # Each neighbor receives 1/12 of the pole energy (approximation)
    distribution_factor = 1.0 / 12.0

    print(f"  Transfer function parameters:")
    print(f"    Pole RMS (mean): {pole_rms_mean:.4e}")
    print(f"    Equatorial RMS (mean): {eq_rms_mean:.4e}")
    print(f"    Center RMS: {center_rms:.4e}")
    print(f"    Cavity gain (pole/center): {cavity_gain:.4f}")
    print(f"    Distribution factor: {distribution_factor:.4f}")
    print(f"    Net per-neighbor gain: {cavity_gain * distribution_factor:.6f}")

    # Auto-determine iterations if not specified
    if n_iterations is None:
        # Enough for signal to traverse the full lattice
        max_dim = max(lattice['dims'])
        n_iterations = max_dim * 4 + 5

    # Initialize state: input nodes get energy, others start at zero
    state = np.zeros(n_nodes)
    for ni in input_nodes:
        state[ni] = 1.0  # Normalized input energy

    # Track history
    history = [state.copy()]
    layer_energies = []

    print(f"\n  Propagation: {n_iterations} iterations, {n_nodes} nodes")
    print(f"  Input nodes: {len(input_nodes)}")

    for iteration in range(n_iterations):
        new_state = np.zeros(n_nodes)

        for i in range(n_nodes):
            if state[i] > 0:
                # This node has energy — compute pole output
                pole_output = state[i] * cavity_gain

                # Distribute to neighbors
                for j in neighbors[i]:
                    new_state[j] += pole_output * distribution_factor

        # Input nodes continue to receive fresh input
        for ni in input_nodes:
            new_state[ni] += 1.0

        state = new_state
        history.append(state.copy())

        # Track energy per x-layer
        positions = lattice['positions']
        x_layers = np.unique(np.round(positions[:, 0], 4))
        layer_e = {}
        for xl in x_layers:
            mask = np.abs(positions[:, 0] - xl) < 0.01
            layer_e[f'x={xl:.2f}'] = float(np.sum(state[mask]))
        layer_energies.append(layer_e)

    return {
        'final_state': state,
        'history': [h.tolist() for h in history[::max(1, n_iterations//20)]],
        'layer_energies': layer_energies,
        'cavity_gain': cavity_gain,
        'n_iterations': n_iterations,
        'total_energy_final': float(np.sum(state)),
        'max_node_energy': float(np.max(state)),
        'output_layer_energy': layer_energies[-1] if layer_energies else {},
    }


# ══════════════════════════════════════════════════════════════════════════════
# 4. ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════

def analyze_propagation(lattice, propagation_result):
    """Analyze the propagation pattern across the lattice."""
    state = np.array(propagation_result['final_state'])
    positions = lattice['positions']

    # Energy profile along x-axis (propagation direction)
    x_layers = np.unique(np.round(positions[:, 0], 4))
    x_profile = []
    for xl in x_layers:
        mask = np.abs(positions[:, 0] - xl) < 0.01
        layer_nodes = np.where(mask)[0]
        layer_energy = state[layer_nodes]
        x_profile.append({
            'x': float(xl),
            'mean_energy': float(np.mean(layer_energy)),
            'max_energy': float(np.max(layer_energy)),
            'min_energy': float(np.min(layer_energy)),
            'n_nodes': int(len(layer_nodes)),
            'active_nodes': int(np.sum(layer_energy > 0.001 * np.max(state))),
        })

    # Does the output face have energy? (compute penetration)
    output_face = x_profile[-1] if x_profile else None
    input_face = x_profile[0] if x_profile else None

    penetration = 0
    if input_face and output_face and input_face['mean_energy'] > 0:
        penetration = output_face['mean_energy'] / input_face['mean_energy']

    return {
        'x_profile': x_profile,
        'penetration_ratio': penetration,
        'input_face_energy': input_face['mean_energy'] if input_face else 0,
        'output_face_energy': output_face['mean_energy'] if output_face else 0,
        'energy_gradient': 'decaying' if penetration < 0.5 else ('flat' if penetration < 1.5 else 'growing'),
    }


# ══════════════════════════════════════════════════════════════════════════════
# 5. MAIN
# ══════════════════════════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(description='HPC-023: FCC Lattice Propagation Model')
    parser.add_argument('--sweep-data', type=str, default=None,
                        help='Path to HPC-022 sweep results JSON')
    parser.add_argument('--layers', type=int, default=4,
                        help='Number of FCC unit cells in propagation direction (default: 4)')
    parser.add_argument('--width', type=int, default=3,
                        help='Width of FCC crystal in unit cells (default: 3)')

    args = parser.parse_args()

    print("=" * 70)
    print("  HPC-023: FCC LATTICE PROPAGATION MODEL")
    print(f"  Crystal: {args.layers} × {args.width} × {args.width} FCC unit cells")
    print(f"  Date: {datetime.now().isoformat()}")
    print("=" * 70)

    # Load transfer function
    script_dir = os.path.dirname(os.path.abspath(__file__))

    if args.sweep_data:
        print(f"\n  Loading sweep transfer function from: {args.sweep_data}")
        tf_sweep = extract_transfer_function_sweep(args.sweep_data)
        print(f"  Sweep points: {len(tf_sweep['sweep_points'])}")
        # For now, use the sweep data for analysis but fall back to 021A for propagation
        # (sweep gives us frequency dependence; 021A gives us the spatial decomposition)

    # Load 021A data for spatial transfer function
    tf_path_021a = os.path.join(script_dir, 'results_hpc021a',
                                 'hpc021a_sweep_20260325_182813.json')
    if os.path.exists(tf_path_021a):
        print(f"  Loading spatial transfer function from HPC-021A")
        tf = extract_transfer_function_021a(tf_path_021a)
        print(f"  Poles: {len(tf['poles'])}, Equatorial: {len(tf['equatorial'])}")
    else:
        print(f"  WARNING: HPC-021A results not found at {tf_path_021a}")
        print(f"  Looking for any available results...")
        # Try to find results
        for candidate in ['results_hpc021a/hpc021a_sweep_*.json']:
            import glob
            matches = glob.glob(os.path.join(script_dir, candidate))
            if matches:
                tf_path_021a = matches[0]
                tf = extract_transfer_function_021a(tf_path_021a)
                print(f"  Found: {tf_path_021a}")
                break
        else:
            print("  ERROR: No transfer function data available. Run HPC-021A first.")
            sys.exit(1)

    # Build FCC lattice
    print(f"\n  Building FCC lattice: {args.layers} × {args.width} × {args.width}")
    lattice = build_fcc_lattice(args.layers, args.width, args.width)
    print(f"  Total nodes: {lattice['n_nodes']}")
    print(f"  Neighbors per node: {np.mean([len(n) for n in lattice['neighbors']]):.1f}")

    # Get input and output faces
    input_nodes = get_layer_nodes(lattice, 'x', 0)
    output_nodes = get_layer_nodes(lattice, 'x', -1)
    print(f"  Input face (x=0): {len(input_nodes)} nodes")
    print(f"  Output face (x=max): {len(output_nodes)} nodes")

    # Run propagation
    print(f"\n  Running propagation...")
    prop_result = propagate_single_tf(lattice, tf, input_nodes)

    # Analyze
    print(f"\n  Analyzing propagation pattern...")
    analysis = analyze_propagation(lattice, prop_result)

    # Results
    print(f"\n{'=' * 70}")
    print(f"  RESULTS")
    print(f"{'=' * 70}")
    print(f"  Total energy (final): {prop_result['total_energy_final']:.4f}")
    print(f"  Max node energy: {prop_result['max_node_energy']:.4f}")
    print(f"  Penetration ratio (output/input): {analysis['penetration_ratio']:.6f}")
    print(f"  Energy gradient: {analysis['energy_gradient']}")

    print(f"\n  ENERGY PROFILE (x-axis = propagation direction):")
    print(f"  {'Layer':>8} {'Mean E':>12} {'Max E':>12} {'Active':>8}")
    print(f"  {'-'*44}")
    for layer in analysis['x_profile']:
        print(f"  x={layer['x']:>5.2f} {layer['mean_energy']:>12.6f} {layer['max_energy']:>12.6f} {layer['active_nodes']:>5}/{layer['n_nodes']}")

    # Save results
    results_dir = os.path.join(script_dir, 'results_hpc023')
    os.makedirs(results_dir, exist_ok=True)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    results_path = os.path.join(results_dir, f'hpc023_propagation_{timestamp}.json')

    output = {
        'test': 'HPC-023_lattice_propagation',
        'date': datetime.now().isoformat(),
        'crystal_dims': list(lattice['dims']),
        'n_nodes': lattice['n_nodes'],
        'transfer_function_source': tf.get('source', 'unknown'),
        'cavity_gain': prop_result['cavity_gain'],
        'n_iterations': prop_result['n_iterations'],
        'total_energy_final': prop_result['total_energy_final'],
        'penetration_ratio': analysis['penetration_ratio'],
        'energy_gradient': analysis['energy_gradient'],
        'x_profile': analysis['x_profile'],
        'layer_energies_over_time': prop_result['layer_energies'][::max(1, len(prop_result['layer_energies'])//10)],
    }

    with open(results_path, 'w') as f:
        json.dump(output, f, indent=2)
    print(f"\n  Results saved: {results_path}")

    # Key question
    print(f"\n{'=' * 70}")
    print(f"  KEY QUESTION: Does energy reach the output face?")
    if analysis['penetration_ratio'] > 0.01:
        print(f"  YES — penetration ratio {analysis['penetration_ratio']:.4f}")
        print(f"  The lattice of cavities transmits signal across {args.layers} layers.")
        print(f"  This is a functioning phononic crystal computer at the graph level.")
    elif analysis['penetration_ratio'] > 0.0001:
        print(f"  MARGINAL — penetration ratio {analysis['penetration_ratio']:.6f}")
        print(f"  Signal reaches output face but is heavily attenuated.")
        print(f"  May need gain mechanism or fewer layers.")
    else:
        print(f"  NO — penetration ratio {analysis['penetration_ratio']:.8f}")
        print(f"  Signal does not propagate through the crystal.")
        print(f"  The cavity gain is too low for cascaded operation.")
        print(f"  Each chamber attenuates; chaining them kills the signal.")
    print(f"{'=' * 70}")


if __name__ == '__main__':
    main()
