"""
HPC-008: Three-Channel Gate Logic
===================================

QUESTION: Can three simultaneous frequency channels produce consistent,
deterministic gate-like outputs through nonlinear mixing in a shared medium?

The original harmonic compute idea used 6:3:2 ratio (inter-channel ratios of
octave, fifth, twelfth). We test this ratio triple alongside control ratio
triples.

TESTS:
  1. Three-Channel Truth Table Consistency
     - All 8 input combinations (3 channels, ON/OFF)
     - 200 trials per combination, measure output consistency
  2. Gate Completeness
     - From the truth table, how many of the 256 possible 3-input Boolean
       functions are achievable by threshold sweeping across output channels?
     - (3 inputs -> 2^(2^3) = 256 possible single-output Boolean functions)
  3. Cascaded Three-Channel Pipeline
     - Chain 1-8 stages, measure consistency at each depth
  4. Noise Tolerance
     - Sweep noise sigma 0.01 to 1.0 (20 log-spaced points), measure
       consistency vs noise

RATIO TRIPLES:
  harmonic_632:  f, 2f, 3f
  harmonic_432:  f, 4f/3, 2f
  phi_triple:    f, f*phi, f*phi^2
  sqrt2_triple:  f, f*sqrt(2), f*2
  prime_triple:  f, f*1.31, f*1.73
  octave_triple: f, 2f, 4f

OUTCOME-AGNOSTIC. No pass/fail thresholds. No expected outcomes.
The data shows what it shows.
"""

import numpy as np
import json
import time
import os
import itertools

# ======================================================================
# CONSTANTS
# ======================================================================

FUNDAMENTAL = 440.0
SAMPLE_RATE = 44100
SEED = 42
PHI = (1 + np.sqrt(5)) / 2

# Medium parameters for Tests 1-3
DEFAULT_COUPLING = 0.10
DEFAULT_NOISE_SIGMA = 0.05
DEFAULT_ATTENUATION = 0.95

N_TRIALS = 200

# Ratio triples: each entry is (r1, r2, r3) where frequencies are
# FUNDAMENTAL*r1, FUNDAMENTAL*r2, FUNDAMENTAL*r3.
# All triples receive identical treatment.
RATIO_TRIPLES = {
    "harmonic_632":  (1.0, 2.0, 3.0),
    "harmonic_432":  (1.0, 4.0 / 3.0, 2.0),
    "phi_triple":    (1.0, PHI, PHI ** 2),
    "sqrt2_triple":  (1.0, np.sqrt(2), 2.0),
    "prime_triple":  (1.0, 1.31, 1.73),
    "octave_triple": (1.0, 2.0, 4.0),
}

# All 8 input combinations for 3 channels
INPUT_COMBOS = list(itertools.product([0, 1], repeat=3))


# ======================================================================
# HELPERS
# ======================================================================

def get_frequencies(triple_name):
    """Return the three absolute frequencies for a given ratio triple."""
    r1, r2, r3 = RATIO_TRIPLES[triple_name]
    return FUNDAMENTAL * r1, FUNDAMENTAL * r2, FUNDAMENTAL * r3


def compute_window_duration(freqs):
    """Window = 10 cycles of the lowest frequency."""
    f_min = min(freqs)
    return 10.0 / f_min


def generate_time_axis(duration):
    """Create time array for given duration at SAMPLE_RATE."""
    n_samples = int(duration * SAMPLE_RATE)
    return np.linspace(0, duration, n_samples, endpoint=False)


# ======================================================================
# MEDIUM MODEL
# ======================================================================

def apply_medium(signal, rng, coupling=DEFAULT_COUPLING,
                 noise_sigma=DEFAULT_NOISE_SIGMA,
                 attenuation=DEFAULT_ATTENUATION):
    """
    Nonlinear acoustic medium model:
      signal_out = attenuation * (signal + coupling * signal^2) + noise
    """
    output = attenuation * (signal + coupling * signal ** 2)
    output += rng.normal(0, noise_sigma, len(output))
    return output


# ======================================================================
# SIGNAL ENCODING / DECODING
# ======================================================================

def encode_three_channels(t, freqs, bits):
    """
    Encode three channels into a composite signal.
    bits = (b0, b1, b2) where 1=ON (sine wave at amplitude 1.0),
    0=OFF (amplitude 0.0).
    """
    composite = np.zeros_like(t)
    for freq, bit in zip(freqs, bits):
        if bit == 1:
            composite += np.sin(2 * np.pi * freq * t)
    return composite


def bandpass_fft(signal, t, target_freq, bandwidth_frac=0.03):
    """
    FFT-based bandpass filter: keep frequencies within +/- bandwidth_frac
    of target_freq.
    """
    n = len(signal)
    dt = t[1] - t[0]
    freqs_fft = np.fft.rfftfreq(n, d=dt)
    spectrum = np.fft.rfft(signal)

    f_low = target_freq * (1 - bandwidth_frac)
    f_high = target_freq * (1 + bandwidth_frac)
    mask = (freqs_fft >= f_low) & (freqs_fft <= f_high)
    filtered_spectrum = np.zeros_like(spectrum)
    filtered_spectrum[mask] = spectrum[mask]

    return np.fft.irfft(filtered_spectrum, n=n)


def decode_output_bits(received, t, freqs, bandwidth_frac=0.03):
    """
    Extract output bit for each channel via bandpass filter + sign at
    window center.
    Output bit: 1 if filtered signal > 0 at center sample, else 0.
    """
    center = len(t) // 2
    bits = []
    for freq in freqs:
        filtered = bandpass_fft(received, t, freq, bandwidth_frac)
        bits.append(1 if filtered[center] > 0 else 0)
    return tuple(bits)


def decode_analog_values(received, t, freqs, bandwidth_frac=0.03):
    """
    Like decode_output_bits but returns the raw analog value at window
    center for each channel (used by Test 2 threshold sweep).
    """
    center = len(t) // 2
    values = []
    for freq in freqs:
        filtered = bandpass_fft(received, t, freq, bandwidth_frac)
        values.append(float(filtered[center]))
    return values


# ======================================================================
# TEST 1: THREE-CHANNEL TRUTH TABLE CONSISTENCY
# ======================================================================

def test_truth_table_consistency():
    """
    For each ratio triple and each of the 8 input combinations,
    run 200 trials with different noise seeds. Measure what fraction
    of trials produce the most common output pattern (consistency).
    """
    print("\n" + "=" * 66)
    print("  TEST 1: THREE-CHANNEL TRUTH TABLE CONSISTENCY")
    print("  200 trials per input combination, per ratio triple")
    print("=" * 66)

    results = {}

    for triple_name in RATIO_TRIPLES:
        freqs = get_frequencies(triple_name)

        # Nyquist check
        if max(freqs) >= SAMPLE_RATE / 2:
            results[triple_name] = {"status": "exceeded_nyquist"}
            continue

        duration = compute_window_duration(freqs)
        t = generate_time_axis(duration)

        combo_results = {}

        for combo in INPUT_COMBOS:
            combo_key = "".join(str(b) for b in combo)
            output_counts = {}

            for trial in range(N_TRIALS):
                rng = np.random.RandomState(SEED + trial)
                composite = encode_three_channels(t, freqs, combo)
                received = apply_medium(composite, rng)
                out_bits = decode_output_bits(received, t, freqs)
                out_key = "".join(str(b) for b in out_bits)
                output_counts[out_key] = output_counts.get(out_key, 0) + 1

            most_common_count = max(output_counts.values())
            consistency = most_common_count / N_TRIALS
            most_common_output = max(output_counts, key=output_counts.get)

            combo_results[combo_key] = {
                "input": list(combo),
                "consistency": float(consistency),
                "most_common_output": most_common_output,
                "most_common_count": int(most_common_count),
                "n_trials": N_TRIALS,
                "output_distribution": {k: int(v) for k, v in
                                        sorted(output_counts.items())},
            }

        avg_consistency = float(np.mean(
            [combo_results[k]["consistency"] for k in combo_results]))

        results[triple_name] = {
            "frequencies_hz": [float(f) for f in freqs],
            "ratios": [float(r) for r in RATIO_TRIPLES[triple_name]],
            "combinations": combo_results,
            "avg_consistency": avg_consistency,
        }

    # Print table
    print(f"\n  {'Triple':18s} ", end="")
    for combo in INPUT_COMBOS:
        print(f"{''.join(str(b) for b in combo):>6s}", end="")
    print(f"  {'AVG':>7s}")
    print("  " + "-" * (18 + 8 * 6 + 9))

    for triple_name in RATIO_TRIPLES:
        r = results[triple_name]
        if "status" in r:
            print(f"  {triple_name:18s}  {r['status']}")
            continue
        print(f"  {triple_name:18s} ", end="")
        for combo in INPUT_COMBOS:
            combo_key = "".join(str(b) for b in combo)
            c = r["combinations"][combo_key]["consistency"]
            print(f"{c:6.3f}", end="")
        print(f"  {r['avg_consistency']:7.4f}")

    return {"test": "truth_table_consistency", "results": results}


# ======================================================================
# TEST 2: GATE COMPLETENESS
# ======================================================================

def test_gate_completeness():
    """
    From the truth table (using many trials to get a stable analog output
    per input combo), check how many of the 256 possible 3-input
    single-output Boolean functions are achievable by:
      - reading any of the 3 output channels
      - sweeping a threshold from -2 to +2 in steps of 0.1

    For 3 inputs there are 2^(2^3) = 256 possible single-output Boolean
    functions. Gate coverage = fraction of 256 achievable.
    """
    print("\n" + "=" * 66)
    print("  TEST 2: GATE COMPLETENESS")
    print("  Sweep thresholds -2.0 to +2.0 (step 0.1), 3 output channels")
    print("  3-input Boolean functions: 2^(2^3) = 256 possible")
    print("=" * 66)

    thresholds = np.arange(-2.0, 2.01, 0.1)
    results = {}

    for triple_name in RATIO_TRIPLES:
        freqs = get_frequencies(triple_name)

        if max(freqs) >= SAMPLE_RATE / 2:
            results[triple_name] = {"status": "exceeded_nyquist"}
            continue

        duration = compute_window_duration(freqs)
        t = generate_time_axis(duration)

        # For each input combo, collect the mean analog output value
        # at window center for each channel (averaged across trials)
        # to get a stable "truth table" of analog outputs.
        analog_outputs = {}  # combo_key -> [ch0_mean, ch1_mean, ch2_mean]

        for combo in INPUT_COMBOS:
            combo_key = "".join(str(b) for b in combo)
            ch_accum = [[] for _ in range(3)]

            for trial in range(N_TRIALS):
                rng = np.random.RandomState(SEED + trial)
                composite = encode_three_channels(t, freqs, combo)
                received = apply_medium(composite, rng)
                analog_vals = decode_analog_values(received, t, freqs)
                for ch_idx in range(3):
                    ch_accum[ch_idx].append(analog_vals[ch_idx])

            analog_outputs[combo_key] = [float(np.mean(vals))
                                         for vals in ch_accum]

        # Sweep thresholds and output channels to find achievable
        # Boolean functions.
        achieved_functions = set()
        function_sources = {}  # func_id -> first (channel, threshold)

        for ch_idx in range(3):
            for thresh in thresholds:
                # Build the 8-entry truth table for this channel + threshold
                truth_table = 0
                for bit_idx, combo in enumerate(INPUT_COMBOS):
                    combo_key = "".join(str(b) for b in combo)
                    analog_val = analog_outputs[combo_key][ch_idx]
                    output_bit = 1 if analog_val > thresh else 0
                    truth_table |= (output_bit << bit_idx)

                func_id = truth_table  # 0..255
                if func_id not in achieved_functions:
                    achieved_functions.add(func_id)
                    function_sources[func_id] = {
                        "channel": ch_idx,
                        "threshold": float(round(thresh, 2)),
                    }

        n_possible = 256  # 2^(2^3) for 3-input single-output Boolean functions
        gate_coverage = len(achieved_functions) / n_possible

        results[triple_name] = {
            "frequencies_hz": [float(f) for f in freqs],
            "n_functions_achieved": len(achieved_functions),
            "n_possible_functions": n_possible,
            "gate_coverage": float(gate_coverage),
            "analog_outputs": {k: v for k, v in analog_outputs.items()},
            "achieved_function_ids": sorted(list(achieved_functions)),
            "function_sources_sample": {str(k): v for k, v in
                                        list(function_sources.items())[:10]},
        }

    # Print table
    print(f"\n  {'Triple':18s} {'Achieved':>10s} {'/ Possible':>12s}"
          f" {'Coverage':>10s}")
    print("  " + "-" * 54)
    for triple_name in RATIO_TRIPLES:
        r = results[triple_name]
        if "status" in r:
            print(f"  {triple_name:18s}  {r['status']}")
            continue
        print(f"  {triple_name:18s} {r['n_functions_achieved']:>10d}"
              f" {'/ ' + str(r['n_possible_functions']):>12s}"
              f" {r['gate_coverage']:>10.4f}")

    return {"test": "gate_completeness", "results": results}


# ======================================================================
# TEST 3: CASCADED THREE-CHANNEL PIPELINE
# ======================================================================

def test_cascaded_pipeline():
    """
    Chain 1 to 8 stages. Each stage:
      - Takes 3 input bits (from previous stage output, or original input)
      - Encodes as 3 frequency channels
      - Passes through nonlinear medium
      - Decodes via bandpass + sign at center
    Measure consistency at each depth across 200 trials.
    Input: (1, 1, 1) fixed across all trials.
    """
    print("\n" + "=" * 66)
    print("  TEST 3: CASCADED THREE-CHANNEL PIPELINE")
    print("  1 to 8 stages, 200 trials, input=(1,1,1)")
    print("=" * 66)

    max_depth = 8
    test_combo = (1, 1, 1)

    results = {}

    for triple_name in RATIO_TRIPLES:
        freqs = get_frequencies(triple_name)

        if max(freqs) >= SAMPLE_RATE / 2:
            results[triple_name] = {"status": "exceeded_nyquist"}
            continue

        duration = compute_window_duration(freqs)
        t = generate_time_axis(duration)

        depth_results = {}

        for depth in range(1, max_depth + 1):
            output_counts = {}

            for trial in range(N_TRIALS):
                rng = np.random.RandomState(SEED + trial)
                current_bits = test_combo

                for stage in range(depth):
                    composite = encode_three_channels(t, freqs, current_bits)
                    received = apply_medium(composite, rng)
                    current_bits = decode_output_bits(received, t, freqs)

                out_key = "".join(str(b) for b in current_bits)
                output_counts[out_key] = output_counts.get(out_key, 0) + 1

            most_common_count = max(output_counts.values())
            consistency = most_common_count / N_TRIALS
            most_common_output = max(output_counts, key=output_counts.get)

            depth_results[str(depth)] = {
                "depth": depth,
                "consistency": float(consistency),
                "most_common_output": most_common_output,
                "n_distinct_outputs": len(output_counts),
                "output_distribution": {k: int(v) for k, v in
                                        sorted(output_counts.items())},
                "n_trials": N_TRIALS,
            }

        results[triple_name] = {
            "frequencies_hz": [float(f) for f in freqs],
            "input_combo": list(test_combo),
            "depths": depth_results,
        }

    # Print table
    print(f"\n  {'Triple':18s}", end="")
    for d in range(1, max_depth + 1):
        print(f" {'d=' + str(d):>7s}", end="")
    print()
    print("  " + "-" * (18 + max_depth * 8))

    for triple_name in RATIO_TRIPLES:
        r = results[triple_name]
        if "status" in r:
            print(f"  {triple_name:18s}  {r['status']}")
            continue
        print(f"  {triple_name:18s}", end="")
        for d in range(1, max_depth + 1):
            c = r["depths"][str(d)]["consistency"]
            print(f" {c:7.3f}", end="")
        print()

    return {"test": "cascaded_pipeline", "results": results}


# ======================================================================
# TEST 4: NOISE TOLERANCE
# ======================================================================

def test_noise_tolerance():
    """
    Fix input = all three ON. Sweep noise sigma from 0.01 to 1.0
    (20 logarithmically spaced points). 200 trials per level.
    Measure consistency at each noise level.
    """
    print("\n" + "=" * 66)
    print("  TEST 4: NOISE TOLERANCE")
    print("  Input=(1,1,1), noise sigma 0.01..1.0 (20 log-spaced), 200 trials")
    print("=" * 66)

    noise_levels = np.logspace(np.log10(0.01), np.log10(1.0), 20)
    test_combo = (1, 1, 1)

    results = {}

    for triple_name in RATIO_TRIPLES:
        freqs = get_frequencies(triple_name)

        if max(freqs) >= SAMPLE_RATE / 2:
            results[triple_name] = {"status": "exceeded_nyquist"}
            continue

        duration = compute_window_duration(freqs)
        t = generate_time_axis(duration)

        noise_results = {}

        for noise_sigma in noise_levels:
            output_counts = {}

            for trial in range(N_TRIALS):
                rng = np.random.RandomState(SEED + trial)
                composite = encode_three_channels(t, freqs, test_combo)
                received = apply_medium(composite, rng,
                                        coupling=DEFAULT_COUPLING,
                                        noise_sigma=float(noise_sigma),
                                        attenuation=DEFAULT_ATTENUATION)
                out_bits = decode_output_bits(received, t, freqs)
                out_key = "".join(str(b) for b in out_bits)
                output_counts[out_key] = output_counts.get(out_key, 0) + 1

            most_common_count = max(output_counts.values())
            consistency = most_common_count / N_TRIALS

            noise_key = f"{noise_sigma:.6f}"
            noise_results[noise_key] = {
                "noise_sigma": float(noise_sigma),
                "consistency": float(consistency),
                "n_distinct_outputs": len(output_counts),
                "output_distribution": {k: int(v) for k, v in
                                        sorted(output_counts.items())},
                "n_trials": N_TRIALS,
            }

        results[triple_name] = {
            "frequencies_hz": [float(f) for f in freqs],
            "input_combo": list(test_combo),
            "noise_levels": noise_results,
        }

    # Print summary table (5 representative levels)
    display_indices = [0, 4, 9, 14, 19]
    display_sigmas = [noise_levels[i] for i in display_indices]

    print(f"\n  {'Triple':18s}", end="")
    for sigma in display_sigmas:
        print(f"  s={sigma:<6.4f}", end="")
    print()
    print("  " + "-" * (18 + len(display_sigmas) * 10))

    for triple_name in RATIO_TRIPLES:
        r = results[triple_name]
        if "status" in r:
            print(f"  {triple_name:18s}  {r['status']}")
            continue
        print(f"  {triple_name:18s}", end="")
        for sigma in display_sigmas:
            noise_key = f"{sigma:.6f}"
            c = r["noise_levels"][noise_key]["consistency"]
            print(f"  {c:8.3f}", end="")
        print()

    # Full detail table
    print(f"\n  Full noise sweep (all 20 levels):")
    print(f"  {'Triple':18s}", end="")
    for sigma in noise_levels:
        print(f" {sigma:6.4f}", end="")
    print()
    print("  " + "-" * (18 + len(noise_levels) * 7))

    for triple_name in RATIO_TRIPLES:
        r = results[triple_name]
        if "status" in r:
            print(f"  {triple_name:18s}  {r['status']}")
            continue
        print(f"  {triple_name:18s}", end="")
        for sigma in noise_levels:
            noise_key = f"{sigma:.6f}"
            c = r["noise_levels"][noise_key]["consistency"]
            print(f" {c:5.3f} ", end="")
        print()

    return {"test": "noise_tolerance", "results": results}


# ======================================================================
# MAIN
# ======================================================================

def main():
    print()
    print("\u2554" + "\u2550" * 66 + "\u2557")
    print("\u2551  HPC-008: THREE-CHANNEL GATE LOGIC"
          + " " * 31 + "\u2551")
    print("\u2551  Outcome-agnostic. Measurements only."
          + " " * 27 + "\u2551")
    print("\u255a" + "\u2550" * 66 + "\u255d")

    print(f"\n  Fundamental: {FUNDAMENTAL} Hz")
    print(f"  Sample rate: {SAMPLE_RATE} Hz")
    print(f"  Seed: {SEED}")
    print(f"  Trials per measurement: {N_TRIALS}")
    print(f"  Medium: coupling={DEFAULT_COUPLING}, "
          f"noise_sigma={DEFAULT_NOISE_SIGMA}, "
          f"attenuation={DEFAULT_ATTENUATION}")
    print(f"\n  Ratio triples:")
    for name, triple in RATIO_TRIPLES.items():
        freqs = [FUNDAMENTAL * r for r in triple]
        print(f"    {name:18s}: ratios=({triple[0]:.4f}, {triple[1]:.4f}, "
              f"{triple[2]:.4f})  freqs=({freqs[0]:.1f}, {freqs[1]:.1f}, "
              f"{freqs[2]:.1f}) Hz")

    start = time.time()
    all_results = []

    all_results.append(test_truth_table_consistency())
    all_results.append(test_gate_completeness())
    all_results.append(test_cascaded_pipeline())
    all_results.append(test_noise_tolerance())

    elapsed = time.time() - start

    # Save JSON
    report_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              '..', 'test_results')
    os.makedirs(report_dir, exist_ok=True)
    timestamp = time.strftime("%Y%m%d_%H%M%S")

    json_path = os.path.join(
        report_dir,
        f"HPC-008_three_channel_gate_logic_{timestamp}.json")

    with open(json_path, "w") as f:
        json.dump({
            "title": "HPC-008: Three-Channel Gate Logic",
            "design": "OUTCOME-AGNOSTIC. No pass/fail. Measurements only.",
            "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "elapsed_seconds": elapsed,
            "parameters": {
                "fundamental_hz": FUNDAMENTAL,
                "sample_rate_hz": SAMPLE_RATE,
                "seed": SEED,
                "n_trials": N_TRIALS,
                "medium": {
                    "coupling": DEFAULT_COUPLING,
                    "noise_sigma": DEFAULT_NOISE_SIGMA,
                    "attenuation": DEFAULT_ATTENUATION,
                },
                "ratio_triples": {
                    name: {
                        "ratios": list(triple),
                        "frequencies_hz": [FUNDAMENTAL * r for r in triple],
                    }
                    for name, triple in RATIO_TRIPLES.items()
                },
            },
            "tests": {r["test"]: r for r in all_results},
        }, f, indent=2, default=str)

    print(f"\n{'=' * 66}")
    print(f"  COMPLETE -- {elapsed:.1f}s")
    print(f"  JSON: {json_path}")
    print(f"{'=' * 66}")

    return all_results


if __name__ == "__main__":
    main()
