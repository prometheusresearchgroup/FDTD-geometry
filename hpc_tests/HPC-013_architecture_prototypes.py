"""
HPC-013: Architecture Prototypes — Lattice & Exploitation Structures
=====================================================================

MOTIVATION: HPC-008 through HPC-011 established that phi triplet maintains
perfect consistency through cascaded nonlinear stages where all other
configurations degrade. This test measures what happens when those signals
pass through LATTICE structures (2D grids with neighbor coupling) rather
than linear cascades, and tests specific architectural constructions that
could exploit (or fail to exploit) the established properties.

CRITICAL DESIGN RULES:
  - OUTCOME-AGNOSTIC. No pass/fail. The data shows what it shows.
  - All ratios/configurations receive identical treatment.
  - Either outcome is informative.

TESTS:
  1. Linear Chain vs 2D Lattice
     Same signal through (a) linear 8-stage cascade vs (b) 4x2 lattice
     vs (c) 2x4 lattice vs (d) 3x3 lattice with nearest-neighbor coupling.
     Measures consistency after traversal for each ratio triple.

  2. Lattice Size Scaling
     Square lattices from 2x2 to 6x6 (4 to 36 nodes).
     Measures consistency vs lattice size for each ratio triple.
     Does the lattice stabilize, degrade, or oscillate?

  3. Phi Triplet Refresh Stages
     Degraded signal (any ratio) passed through a phi triplet "refresh"
     stage. Measure whether phi triplet stages restore consistency to
     a degraded pipeline, or whether degradation is irreversible.
     Compare: no refresh, phi refresh, octave refresh, sqrt2 refresh.

  4. Lattice Cycling (Recurrence)
     Signal circulated through a small lattice (3x3) for N cycles
     (1-20). Measures consistency vs cycle count. Does recurrence
     stabilize at an equilibrium or degrade continuously?

  5. IMD-as-Signal Architecture
     Deliberately encode data on BOTH primary channels AND predicted
     IMD product frequencies. For closure ratios, IMD products reinforce
     the encoded data. For non-closure ratios, they don't.
     Measures effective channel capacity (bits recovered per bandwidth).
"""

import numpy as np
import json
import time
import sys
import os

# ======================================================================
# PARAMETERS
# ======================================================================

FUNDAMENTAL = 440.0
SAMPLE_RATE = 44100
NYQUIST = SAMPLE_RATE / 2
SEED = 42
BANDWIDTH_FRAC = 0.03
N_TRIALS = 200

# Standard medium
STD_COUPLING = 0.15
STD_NOISE = 0.10
STD_ATTEN = 0.85

# Harsh medium
HARSH_COUPLING = 0.30
HARSH_NOISE = 0.30
HARSH_ATTEN = 0.70

# Lattice coupling (between adjacent nodes)
LATTICE_COUPLING = 0.05  # Neighbor-to-neighbor signal leakage

# Ratio triples (subset — the most informative from prior tests)
# harmonic_432 = 6:4:3 relationship (fourth + fifth + octave)
# All IMD products land on integer harmonics — could behave differently
# in lattice (multi-path) vs linear cascade (single-path).
RATIO_TRIPLES = {
    "phi_triple":      [1.0, 1.618033988749895, 2.618033988749895],
    "harmonic_632":    [1.0, 2.0, 3.0],
    "harmonic_432":    [1.0, 1.3333333333333333, 2.0],
    "sqrt2_triple":    [1.0, 1.4142135623730951, 2.0],
    "octave_triple":   [1.0, 2.0, 4.0],
}

N_SAMPLES = int(SAMPLE_RATE * 0.1)  # 100ms windows


# ======================================================================
# CORE FUNCTIONS
# ======================================================================

def get_freqs(ratios):
    """Convert ratio triple to frequencies."""
    return [FUNDAMENTAL * r for r in ratios]


def encode_three(t, freqs, bits):
    """Encode 3-channel signal. bit=1 -> sine present, bit=0 -> absent."""
    composite = np.zeros_like(t)
    for freq, bit in zip(freqs, bits):
        if bit == 1:
            composite += np.sin(2 * np.pi * freq * t)
    return composite


def apply_medium(signal, rng, coupling, noise_sigma, attenuation):
    """Nonlinear medium: quadratic coupling + noise + attenuation."""
    output = attenuation * (signal + coupling * signal ** 2)
    output += rng.normal(0, noise_sigma, len(output))
    return output


def bandpass_fft(signal, target_freq, bandwidth_frac=BANDWIDTH_FRAC):
    """FFT-based bandpass filter."""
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
    """Decode 3 output bits via bandpass + sign at center."""
    center = len(t) // 2
    bits = []
    for freq in freqs:
        filtered = bandpass_fft(signal, freq)
        bits.append(1 if filtered[center] > 0 else 0)
    return tuple(bits)


def measure_consistency(freqs, input_bits, n_trials, propagate_fn, seed=SEED):
    """
    Run n_trials with given input bits through propagate_fn.
    Return consistency (fraction producing most common output).
    """
    outputs = {}
    for trial in range(n_trials):
        rng = np.random.RandomState(seed + trial)
        t = np.arange(N_SAMPLES) / SAMPLE_RATE
        signal = encode_three(t, freqs, input_bits)
        output = propagate_fn(signal, rng, t)
        out_bits = decode_bits(output, t, freqs)
        key = str(out_bits)
        outputs[key] = outputs.get(key, 0) + 1

    if not outputs:
        return 0.0, {}, 0
    most_common = max(outputs.values())
    return most_common / n_trials, outputs, len(outputs)


# ======================================================================
# LATTICE STRUCTURES
# ======================================================================

class Lattice:
    """
    2D lattice of nonlinear medium nodes with nearest-neighbor coupling.
    Each node applies the nonlinear medium independently, then exchanges
    signal with neighbors proportional to LATTICE_COUPLING.
    """

    def __init__(self, rows, cols, coupling, noise_sigma, attenuation,
                 neighbor_coupling=LATTICE_COUPLING):
        self.rows = rows
        self.cols = cols
        self.coupling = coupling
        self.noise_sigma = noise_sigma
        self.attenuation = attenuation
        self.neighbor_coupling = neighbor_coupling
        self.n_nodes = rows * cols

    def _idx(self, r, c):
        return r * self.cols + c

    def _neighbors(self, r, c):
        """Get indices of nearest neighbors (4-connected)."""
        nbrs = []
        if r > 0: nbrs.append(self._idx(r - 1, c))
        if r < self.rows - 1: nbrs.append(self._idx(r + 1, c))
        if c > 0: nbrs.append(self._idx(r, c - 1))
        if c < self.cols - 1: nbrs.append(self._idx(r, c + 1))
        return nbrs

    def propagate(self, input_signal, rng):
        """
        Propagate signal through lattice.
        Input enters all left-column nodes.
        Output taken from all right-column nodes (averaged).

        Each node:
          1. Applies nonlinear medium to its current signal
          2. Mixes with neighbor signals (weighted by neighbor_coupling)

        Signal flows left-to-right through columns.
        """
        n = len(input_signal)

        # Initialize: left column gets input, rest is zero
        node_signals = [np.zeros(n) for _ in range(self.n_nodes)]
        for r in range(self.rows):
            node_signals[self._idx(r, 0)] = input_signal.copy()

        # Propagate column by column (left to right)
        for c in range(self.cols):
            # Apply medium to each node in this column
            new_signals = [s.copy() for s in node_signals]

            for r in range(self.rows):
                idx = self._idx(r, c)
                # Apply nonlinear medium
                processed = apply_medium(
                    node_signals[idx], rng,
                    self.coupling, self.noise_sigma, self.attenuation)

                # Mix with neighbors (from same column and previous column)
                neighbor_sum = np.zeros(n)
                n_nbrs = 0
                for nbr_idx in self._neighbors(r, c):
                    neighbor_sum += node_signals[nbr_idx]
                    n_nbrs += 1

                if n_nbrs > 0:
                    mixed = ((1 - self.neighbor_coupling) * processed
                             + self.neighbor_coupling * neighbor_sum / n_nbrs)
                else:
                    mixed = processed

                new_signals[idx] = mixed

            # Feed forward: if not last column, copy to next column
            if c < self.cols - 1:
                for r in range(self.rows):
                    src = self._idx(r, c)
                    dst = self._idx(r, c + 1)
                    # Add to next column (accumulate from all rows feeding forward)
                    node_signals[dst] = new_signals[src].copy()

            node_signals = new_signals

        # Output: average of right-column nodes
        output = np.zeros(n)
        for r in range(self.rows):
            output += node_signals[self._idx(r, self.cols - 1)]
        output /= self.rows

        return output


# ======================================================================
# TEST 1: LINEAR CHAIN vs 2D LATTICE
# ======================================================================

def test1_chain_vs_lattice():
    """
    Compare: (a) linear 8-stage cascade, (b) 4x2 lattice, (c) 2x4 lattice,
    (d) 3x3 lattice (9 nodes, closest to 8). Same total nonlinear processing.
    Standard and harsh media.
    """
    print("\n" + "=" * 66)
    print("  TEST 1: LINEAR CHAIN vs 2D LATTICE")
    print("  8 processing stages in different topologies")
    print(f"  Lattice neighbor coupling: {LATTICE_COUPLING}")
    print(f"  {N_TRIALS} trials, input=(1,1,1)")
    print("=" * 66)

    configs = [
        ("linear_8",  None),      # 8-stage cascade
        ("lattice_4x2", (4, 2)),  # 4 rows, 2 cols = 8 nodes
        ("lattice_2x4", (2, 4)),  # 2 rows, 4 cols = 8 nodes
        ("lattice_3x3", (3, 3)),  # 3x3 = 9 nodes (closest square)
    ]

    media = [
        ("standard", STD_COUPLING, STD_NOISE, STD_ATTEN),
        ("harsh", HARSH_COUPLING, HARSH_NOISE, HARSH_ATTEN),
    ]

    input_bits = (1, 1, 1)
    results = {}

    for medium_name, coup, noise, atten in media:
        medium_results = {}

        for triple_name, ratios in RATIO_TRIPLES.items():
            freqs = get_freqs(ratios)
            if max(freqs) >= NYQUIST:
                medium_results[triple_name] = {"status": "exceeded_nyquist"}
                continue

            triple_results = {}

            for config_name, lattice_shape in configs:
                if lattice_shape is None:
                    # Linear cascade
                    def propagate(signal, rng, t, _c=coup, _n=noise, _a=atten):
                        s = signal.copy()
                        for _ in range(8):
                            s = apply_medium(s, rng, _c, _n, _a)
                        return s
                else:
                    rows, cols = lattice_shape
                    lattice = Lattice(rows, cols, coup, noise, atten)

                    def propagate(signal, rng, t, _lat=lattice):
                        return _lat.propagate(signal, rng)

                consistency, dist, n_distinct = measure_consistency(
                    freqs, input_bits, N_TRIALS, propagate)

                triple_results[config_name] = {
                    "consistency": round(consistency, 3),
                    "n_distinct_outputs": n_distinct,
                    "output_distribution": dist,
                }

            medium_results[triple_name] = triple_results

        results[medium_name] = medium_results

        # Print
        print(f"\n  Medium: {medium_name} (coupling={coup}, noise={noise}, atten={atten})")
        print(f"  {'Triple':18s}", end="")
        for cn, _ in configs:
            print(f"  {cn:>12s}", end="")
        print()
        print("  " + "-" * (18 + len(configs) * 14))

        for tn in RATIO_TRIPLES:
            tr = medium_results.get(tn, {})
            if "status" in tr:
                print(f"  {tn:18s}  (skipped)")
                continue
            print(f"  {tn:18s}", end="")
            for cn, _ in configs:
                c = tr.get(cn, {}).get("consistency", -1)
                print(f"  {c:12.3f}", end="")
            print()

    return results


# ======================================================================
# TEST 2: LATTICE SIZE SCALING
# ======================================================================

def test2_lattice_scaling():
    """
    Square lattices from 2x2 to 6x6. Measures consistency vs size.
    """
    print("\n" + "=" * 66)
    print("  TEST 2: LATTICE SIZE SCALING")
    print("  Square lattices 2x2 to 6x6, standard and harsh media")
    print(f"  {N_TRIALS} trials, input=(1,1,1)")
    print("=" * 66)

    lattice_sizes = [(2, 2), (3, 3), (4, 4), (5, 5), (6, 6)]
    input_bits = (1, 1, 1)

    media = [
        ("standard", STD_COUPLING, STD_NOISE, STD_ATTEN),
        ("harsh", HARSH_COUPLING, HARSH_NOISE, HARSH_ATTEN),
    ]

    results = {}

    for medium_name, coup, noise, atten in media:
        medium_results = {}

        for triple_name, ratios in RATIO_TRIPLES.items():
            freqs = get_freqs(ratios)
            if max(freqs) >= NYQUIST:
                medium_results[triple_name] = {"status": "exceeded_nyquist"}
                continue

            triple_results = {}

            for rows, cols in lattice_sizes:
                lattice = Lattice(rows, cols, coup, noise, atten)

                def propagate(signal, rng, t, _lat=lattice):
                    return _lat.propagate(signal, rng)

                consistency, dist, n_distinct = measure_consistency(
                    freqs, input_bits, N_TRIALS, propagate)

                triple_results[f"{rows}x{cols}"] = {
                    "rows": rows,
                    "cols": cols,
                    "n_nodes": rows * cols,
                    "consistency": round(consistency, 3),
                    "n_distinct_outputs": n_distinct,
                }

            medium_results[triple_name] = triple_results

        results[medium_name] = medium_results

        # Print
        print(f"\n  Medium: {medium_name}")
        print(f"  {'Triple':18s}", end="")
        for r, c in lattice_sizes:
            print(f"  {r}x{c}({r*c:2d})", end="")
        print()
        print("  " + "-" * (18 + len(lattice_sizes) * 9))

        for tn in RATIO_TRIPLES:
            tr = medium_results.get(tn, {})
            if "status" in tr:
                print(f"  {tn:18s}  (skipped)")
                continue
            print(f"  {tn:18s}", end="")
            for r, c in lattice_sizes:
                k = f"{r}x{c}"
                cons = tr.get(k, {}).get("consistency", -1)
                print(f"  {cons:.3f}  ", end="")
            print()

    return results


# ======================================================================
# TEST 3: PHI TRIPLET REFRESH STAGES
# ======================================================================

def test3_refresh_stages():
    """
    Pipeline: encode with ratio X → 4 degrading stages → refresh stage
    with ratio Y → 4 more degrading stages → decode.

    Measure consistency. Compare refresh ratios: phi, octave, sqrt2, none.
    Degrading stages use the encoding ratio (X).
    """
    print("\n" + "=" * 66)
    print("  TEST 3: REFRESH STAGE INSERTION")
    print("  4 stages → refresh → 4 stages, harsh medium")
    print(f"  {N_TRIALS} trials, input=(1,1,1)")
    print("=" * 66)

    input_bits = (1, 1, 1)
    refresh_ratios = {
        "none": None,
        "phi_refresh": [1.0, 1.618033988749895, 2.618033988749895],
        "octave_refresh": [1.0, 2.0, 4.0],
        "sqrt2_refresh": [1.0, 1.4142135623730951, 2.0],
    }

    results = {}

    for encode_name, encode_ratios in RATIO_TRIPLES.items():
        encode_freqs = get_freqs(encode_ratios)
        if max(encode_freqs) >= NYQUIST:
            results[encode_name] = {"status": "exceeded_nyquist"}
            continue

        encode_results = {}

        for refresh_name, refresh_ratios_val in refresh_ratios.items():
            if refresh_ratios_val is not None:
                refresh_freqs = get_freqs(refresh_ratios_val)
                if max(refresh_freqs) >= NYQUIST:
                    encode_results[refresh_name] = {"status": "exceeded_nyquist"}
                    continue
            else:
                refresh_freqs = None

            def propagate(signal, rng, t,
                          _ef=encode_freqs, _rf=refresh_freqs):
                s = signal.copy()
                # 4 harsh stages
                for _ in range(4):
                    s = apply_medium(s, rng, HARSH_COUPLING, HARSH_NOISE,
                                     HARSH_ATTEN)

                # Refresh stage (if any)
                if _rf is not None:
                    # Re-encode: detect current bits, re-encode on refresh freqs,
                    # pass through medium, then re-encode back on original freqs
                    current_bits = decode_bits(s, t, _ef)
                    s_refresh = encode_three(t, _rf, current_bits)
                    s_refresh = apply_medium(s_refresh, rng, HARSH_COUPLING,
                                             HARSH_NOISE, HARSH_ATTEN)
                    # Re-encode back to original frequencies
                    refreshed_bits = decode_bits(s_refresh, t, _rf)
                    s = encode_three(t, _ef, refreshed_bits)

                # 4 more harsh stages
                for _ in range(4):
                    s = apply_medium(s, rng, HARSH_COUPLING, HARSH_NOISE,
                                     HARSH_ATTEN)
                return s

            consistency, dist, n_distinct = measure_consistency(
                encode_freqs, input_bits, N_TRIALS, propagate)

            encode_results[refresh_name] = {
                "consistency": round(consistency, 3),
                "n_distinct_outputs": n_distinct,
                "output_distribution": dist,
            }

        results[encode_name] = encode_results

        # Print
        print(f"\n  Encoding: {encode_name}")
        print(f"    {'Refresh':18s}  {'Consistency':>12s}  {'Distinct':>8s}")
        print("    " + "-" * 42)
        for rn in refresh_ratios:
            rd = encode_results.get(rn, {})
            if "status" in rd:
                print(f"    {rn:18s}  (skipped)")
                continue
            print(f"    {rn:18s}  {rd['consistency']:12.3f}  {rd['n_distinct_outputs']:8d}")

    return results


# ======================================================================
# TEST 4: LATTICE CYCLING (RECURRENCE)
# ======================================================================

def test4_lattice_cycling():
    """
    Signal circulated through a 3x3 lattice for 1-20 cycles.
    After each cycle, output is fed back as input.
    Measures consistency vs cycle count.
    """
    print("\n" + "=" * 66)
    print("  TEST 4: LATTICE CYCLING (RECURRENCE)")
    print("  3x3 lattice, 1-20 cycles, standard and harsh media")
    print(f"  {N_TRIALS} trials, input=(1,1,1)")
    print("=" * 66)

    max_cycles = 20
    input_bits = (1, 1, 1)

    media = [
        ("standard", STD_COUPLING, STD_NOISE, STD_ATTEN),
        ("harsh", HARSH_COUPLING, HARSH_NOISE, HARSH_ATTEN),
    ]

    results = {}

    for medium_name, coup, noise, atten in media:
        medium_results = {}

        for triple_name, ratios in RATIO_TRIPLES.items():
            freqs = get_freqs(ratios)
            if max(freqs) >= NYQUIST:
                medium_results[triple_name] = {"status": "exceeded_nyquist"}
                continue

            cycle_results = {}

            for n_cycles in range(1, max_cycles + 1):
                lattice = Lattice(3, 3, coup, noise, atten)

                def propagate(signal, rng, t, _lat=lattice, _nc=n_cycles):
                    s = signal.copy()
                    for _ in range(_nc):
                        s = _lat.propagate(s, rng)
                    return s

                consistency, dist, n_distinct = measure_consistency(
                    freqs, input_bits, N_TRIALS, propagate)

                cycle_results[str(n_cycles)] = {
                    "cycles": n_cycles,
                    "consistency": round(consistency, 3),
                    "n_distinct_outputs": n_distinct,
                }

            medium_results[triple_name] = cycle_results

        results[medium_name] = medium_results

        # Print
        print(f"\n  Medium: {medium_name}")
        cycles_show = [1, 2, 3, 4, 5, 8, 10, 15, 20]
        print(f"  {'Triple':18s}", end="")
        for nc in cycles_show:
            print(f"  c={nc:<3d}", end="")
        print()
        print("  " + "-" * (18 + len(cycles_show) * 7))

        for tn in RATIO_TRIPLES:
            tr = medium_results.get(tn, {})
            if "status" in tr:
                print(f"  {tn:18s}  (skipped)")
                continue
            print(f"  {tn:18s}", end="")
            for nc in cycles_show:
                cons = tr.get(str(nc), {}).get("consistency", -1)
                print(f"  {cons:.3f}", end="")
            print()

    return results


# ======================================================================
# TEST 5: IMD-AS-SIGNAL ARCHITECTURE
# ======================================================================

def test5_imd_as_signal():
    """
    Encode data on both primary channels AND predicted IMD product
    frequencies. For closure ratios, the medium's nonlinear mixing
    reinforces these frequencies. For non-closure ratios, mixing
    products scatter elsewhere.

    Measure: how many total bits can be recovered (primary + IMD channels)
    through cascaded stages.
    """
    print("\n" + "=" * 66)
    print("  TEST 5: IMD-AS-SIGNAL ARCHITECTURE")
    print("  Data on primary + IMD product frequencies")
    print(f"  Standard and harsh media, {N_TRIALS} trials")
    print("=" * 66)

    media = [
        ("standard", STD_COUPLING, STD_NOISE, STD_ATTEN),
        ("harsh", HARSH_COUPLING, HARSH_NOISE, HARSH_ATTEN),
    ]

    results = {}

    for medium_name, coup, noise, atten in media:
        medium_results = {}

        for triple_name, ratios in RATIO_TRIPLES.items():
            primary_freqs = get_freqs(ratios)
            if max(primary_freqs) >= NYQUIST:
                medium_results[triple_name] = {"status": "exceeded_nyquist"}
                continue

            # Find 2nd-order IMD products that are on-family
            imd_freqs = []
            family = set()
            for k in range(-10, 11):
                f = FUNDAMENTAL * (ratios[1] ** k) if len(ratios) > 1 else FUNDAMENTAL
                if 0 < f < NYQUIST:
                    family.add(round(f, 2))

            # 2nd order products: fi+fj, |fi-fj|
            for i in range(len(primary_freqs)):
                for j in range(i, len(primary_freqs)):
                    sum_f = primary_freqs[i] + primary_freqs[j]
                    diff_f = abs(primary_freqs[i] - primary_freqs[j])

                    for candidate in [sum_f, diff_f]:
                        if (0 < candidate < NYQUIST
                                and candidate not in primary_freqs
                                and any(abs(candidate - ff) < 5.0 for ff in family)):
                            # This IMD product is on-family — usable
                            if not any(abs(candidate - ef) < 5.0
                                       for ef in imd_freqs + primary_freqs):
                                imd_freqs.append(round(candidate, 2))

            all_freqs = primary_freqs + imd_freqs[:3]  # Cap at 3 extra channels
            n_primary = len(primary_freqs)
            n_imd = len(all_freqs) - n_primary
            n_total = len(all_freqs)

            # Test through cascaded stages
            depths = [1, 2, 4, 6, 8]
            depth_results = {}

            for depth in depths:
                primary_correct = 0
                imd_correct = 0
                primary_total = 0
                imd_total = 0

                for trial in range(N_TRIALS):
                    rng = np.random.RandomState(SEED + trial)
                    t = np.arange(N_SAMPLES) / SAMPLE_RATE

                    # Encode all channels
                    tx_bits = [rng.randint(0, 2) for _ in range(n_total)]
                    composite = np.zeros_like(t)
                    for freq, bit in zip(all_freqs, tx_bits):
                        if bit == 1:
                            composite += np.sin(2 * np.pi * freq * t)

                    # Cascade
                    signal = composite.copy()
                    for _ in range(depth):
                        signal = apply_medium(signal, rng, coup, noise, atten)

                    # Decode all channels
                    center = len(t) // 2
                    for ch_idx, freq in enumerate(all_freqs):
                        filtered = bandpass_fft(signal, freq)
                        rx_bit = 1 if filtered[center] > 0 else 0
                        if ch_idx < n_primary:
                            primary_total += 1
                            if rx_bit == tx_bits[ch_idx]:
                                primary_correct += 1
                        else:
                            imd_total += 1
                            if rx_bit == tx_bits[ch_idx]:
                                imd_correct += 1

                primary_acc = primary_correct / primary_total if primary_total > 0 else 0
                imd_acc = imd_correct / imd_total if imd_total > 0 else 0
                total_acc = ((primary_correct + imd_correct) /
                             (primary_total + imd_total)
                             if (primary_total + imd_total) > 0 else 0)

                depth_results[str(depth)] = {
                    "depth": depth,
                    "n_primary_channels": n_primary,
                    "n_imd_channels": n_imd,
                    "n_total_channels": n_total,
                    "primary_accuracy": round(primary_acc, 4),
                    "imd_channel_accuracy": round(imd_acc, 4),
                    "total_accuracy": round(total_acc, 4),
                    "effective_bits": round(total_acc * n_total, 2),
                }

            medium_results[triple_name] = {
                "primary_freqs_hz": [round(f, 1) for f in primary_freqs],
                "imd_freqs_hz": [round(f, 1) for f in imd_freqs[:3]],
                "n_primary": n_primary,
                "n_imd": n_imd,
                "depths": depth_results,
            }

        results[medium_name] = medium_results

        # Print
        print(f"\n  Medium: {medium_name}")
        for tn in RATIO_TRIPLES:
            tr = medium_results.get(tn, {})
            if "status" in tr:
                continue
            print(f"\n  {tn}: {tr['n_primary']} primary + {tr['n_imd']} IMD channels")
            print(f"    Primary: {tr['primary_freqs_hz']} Hz")
            print(f"    IMD:     {tr['imd_freqs_hz']} Hz")
            print(f"    {'Depth':>6s}  {'Primary Acc':>11s}  {'IMD Acc':>9s}  {'Total Acc':>9s}  {'Eff Bits':>8s}")
            print("    " + "-" * 50)
            for d_str in sorted(tr["depths"].keys(), key=int):
                dd = tr["depths"][d_str]
                print(f"    {dd['depth']:6d}  {dd['primary_accuracy']:11.4f}  "
                      f"{dd['imd_channel_accuracy']:9.4f}  "
                      f"{dd['total_accuracy']:9.4f}  "
                      f"{dd['effective_bits']:8.2f}")

    return results


# ======================================================================
# MAIN
# ======================================================================

def main():
    start = time.time()

    print("\n" + "╔" + "═" * 66 + "╗")
    print("║  HPC-013: ARCHITECTURE PROTOTYPES                               ║")
    print("║  Lattice & Exploitation Structures                              ║")
    print("║  Outcome-agnostic. Measurements only.                           ║")
    print("╚" + "═" * 66 + "╝")
    print(f"\n  Fundamental: {FUNDAMENTAL} Hz")
    print(f"  Sample rate: {SAMPLE_RATE} Hz")
    print(f"  Seed: {SEED}")
    print(f"  Standard medium: coupling={STD_COUPLING}, noise={STD_NOISE}, "
          f"atten={STD_ATTEN}")
    print(f"  Harsh medium: coupling={HARSH_COUPLING}, noise={HARSH_NOISE}, "
          f"atten={HARSH_ATTEN}")
    print(f"  Lattice coupling: {LATTICE_COUPLING}")

    print("\n  Ratio triples:")
    for name, ratios in RATIO_TRIPLES.items():
        freqs = get_freqs(ratios)
        print(f"    {name:18s}: ratios={ratios}  freqs={[round(f,1) for f in freqs]} Hz")

    all_results = {
        "title": "HPC-013: Architecture Prototypes",
        "design": ("OUTCOME-AGNOSTIC. No pass/fail. The data shows what it "
                   "shows. Either outcome is informative."),
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "parameters": {
            "fundamental_hz": FUNDAMENTAL,
            "sample_rate_hz": SAMPLE_RATE,
            "seed": SEED,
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
            "lattice_coupling": LATTICE_COUPLING,
            "n_trials": N_TRIALS,
            "ratio_triples": {n: r for n, r in RATIO_TRIPLES.items()},
        },
        "tests": {},
    }

    # Test 1
    t1 = test1_chain_vs_lattice()
    all_results["tests"]["chain_vs_lattice"] = t1

    # Test 2
    t2 = test2_lattice_scaling()
    all_results["tests"]["lattice_scaling"] = t2

    # Test 3
    t3 = test3_refresh_stages()
    all_results["tests"]["refresh_stages"] = t3

    # Test 4
    t4 = test4_lattice_cycling()
    all_results["tests"]["lattice_cycling"] = t4

    # Test 5
    t5 = test5_imd_as_signal()
    all_results["tests"]["imd_as_signal"] = t5

    elapsed = time.time() - start
    all_results["elapsed_seconds"] = elapsed

    # Save JSON
    out_dir = os.path.join(os.path.dirname(__file__), "..", "test_results")
    os.makedirs(out_dir, exist_ok=True)
    fname = f"HPC-013_architecture_prototypes_{time.strftime('%Y%m%d_%H%M%S')}.json"
    out_path = os.path.join(out_dir, fname)
    with open(out_path, "w") as f:
        json.dump(all_results, f, indent=2)

    print(f"\n{'=' * 66}")
    print(f"  COMPLETE -- {elapsed:.1f}s")
    print(f"  JSON: {out_path}")
    print(f"{'=' * 66}")


if __name__ == "__main__":
    main()
