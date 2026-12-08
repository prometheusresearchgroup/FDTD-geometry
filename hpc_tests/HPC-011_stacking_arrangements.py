"""
HPC-011: Stacking Arrangements -- Duplet/Triplet Cascades
==========================================================

QUESTION: How do different channel configurations (duplets = 2 channels,
triplets = 3 channels) behave when stacked across multiple stages?
Does phi work better as a duplet or triplet?  Does mixing phi stages
with other ratio stages help or hurt?  Does alternating between
configurations maintain stability?

DEFINITIONS:
  A "duplet" uses 2 frequency channels: f and f*ratio
  A "triplet" uses 3 frequency channels: f, f*ratio, f*ratio^2

TESTS:
  1. Duplet vs Triplet Pure Cascades (Baseline)
     For each ratio, cascade 1-10 stages in two modes:
       A) All duplet stages
       B) All triplet stages
     Input = all channels ON.  200 trials per depth.
     Medium: coupling=0.15, noise_sigma=0.10, attenuation=0.85

  2. Mixed Ratio Staging
     Two-stage pipelines where stage 1 and stage 2 use different ratios
     or different channel counts.  10 arrangements, 200 trials each.
     Transition protocol: extract output bits from stage 1, re-encode
     at stage 2 frequencies.  Size mismatches: pad with 0 or truncate.

  3. Alternating Configurations
     Deep cascade (8 stages) with 6 alternating arrangements.
     Measure consistency at each depth (1-8), 200 trials.
     Medium: coupling=0.15, noise_sigma=0.10, attenuation=0.85

  4. Harsh Alternating
     Same arrangements as Test 3 but with harsh parameters:
       coupling=0.30, noise_sigma=0.30, attenuation=0.70

CRITICAL DESIGN RULES:
  - OUTCOME-AGNOSTIC. No pass/fail. The data shows what it shows.
  - All arrangements receive identical treatment.
  - Either outcome is informative.
"""

import numpy as np
import json
import time
import os

# ======================================================================
# CONSTANTS
# ======================================================================

FUNDAMENTAL = 440.0
SAMPLE_RATE = 44100
NYQUIST = SAMPLE_RATE / 2.0
SEED = 42
PHI = (1 + np.sqrt(5)) / 2

N_TRIALS = 200

# Medium parameters (standard)
COUPLING_STD = 0.15
NOISE_SIGMA_STD = 0.10
ATTENUATION_STD = 0.85

# Medium parameters (harsh)
COUPLING_HARSH = 0.30
NOISE_SIGMA_HARSH = 0.30
ATTENUATION_HARSH = 0.70

# Ratios tested
RATIOS = {
    "phi":    PHI,
    "octave": 2.0,
    "fifth":  1.5,
    "sqrt2":  np.sqrt(2),
}

# Bandwidth fraction for FFT bandpass
BANDWIDTH_FRAC = 0.03


# ======================================================================
# STAGE CONFIGURATION
# ======================================================================

class StageConfig:
    """Defines a single stage: its ratio, channel count, and frequencies."""

    def __init__(self, ratio_name, n_channels):
        assert n_channels in (2, 3), "Only duplet (2) or triplet (3) supported"
        self.ratio_name = ratio_name
        self.n_channels = n_channels
        self.ratio = RATIOS[ratio_name]
        # Frequencies: f, f*r, f*r^2 (triplet) or f, f*r (duplet)
        self.frequencies = tuple(
            FUNDAMENTAL * (self.ratio ** i) for i in range(n_channels)
        )

    @property
    def label(self):
        tag = "dup" if self.n_channels == 2 else "trip"
        return f"{self.ratio_name}_{tag}"

    def __repr__(self):
        return self.label


def make_stage(ratio_name, mode):
    """Create a StageConfig. mode = 'dup' or 'trip'."""
    n_ch = 2 if mode == "dup" else 3
    return StageConfig(ratio_name, n_ch)


# ======================================================================
# HELPERS
# ======================================================================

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

def apply_medium(signal, rng, coupling=COUPLING_STD,
                 noise_sigma=NOISE_SIGMA_STD,
                 attenuation=ATTENUATION_STD):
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

def encode_channels(t, freqs, bits):
    """
    Encode N channels into a composite signal.
    bits = tuple of length N where:
      1 = ON (sine wave at amplitude 1.0, positive polarity)
      0 = OFF (amplitude 0.0)
    Polarity: +1 for bit=1, -1 for bit=0 is the convention for
    the 'all ON' input.  For this test we use all-ON input
    (all bits = 1), so polarity is always +1.
    """
    composite = np.zeros_like(t)
    for freq, bit in zip(freqs, bits):
        if bit == 1:
            composite += 1.0 * np.sin(2 * np.pi * freq * t)
        # bit == 0 means OFF: no contribution
    return composite


def bandpass_fft(signal, t, target_freq, bandwidth_frac=BANDWIDTH_FRAC):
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


def decode_output_bits(received, t, freqs, bandwidth_frac=BANDWIDTH_FRAC):
    """
    Extract output bit for each channel via bandpass filter + sign at
    center sample.
    Output bit: 1 if filtered signal > 0 at center sample, else 0.
    """
    center = len(t) // 2
    bits = []
    for freq in freqs:
        filtered = bandpass_fft(received, t, freq, bandwidth_frac)
        bits.append(1 if filtered[center] > 0 else 0)
    return tuple(bits)


# ======================================================================
# SINGLE-STAGE EXECUTION
# ======================================================================

def run_single_stage(t, stage_config, input_bits, rng,
                     coupling=COUPLING_STD,
                     noise_sigma=NOISE_SIGMA_STD,
                     attenuation=ATTENUATION_STD):
    """
    Execute one stage:
      1. Encode input_bits at stage_config.frequencies
      2. Pass through nonlinear medium
      3. Decode output bits via bandpass + sign
    Returns tuple of output bits.
    """
    composite = encode_channels(t, stage_config.frequencies, input_bits)
    received = apply_medium(composite, rng, coupling, noise_sigma, attenuation)
    return decode_output_bits(received, t, stage_config.frequencies)


# ======================================================================
# MULTI-STAGE CASCADE
# ======================================================================

def run_cascade(stage_configs, rng, coupling=COUPLING_STD,
                noise_sigma=NOISE_SIGMA_STD,
                attenuation=ATTENUATION_STD):
    """
    Run a sequence of stages.  The first stage receives all-ON input.
    Each subsequent stage receives re-encoded output from the previous
    stage.

    Transition rules:
      - If stage N has more channels than stage N+1: truncate (use first
        N+1 bits).
      - If stage N has fewer channels than stage N+1: pad with 0 (OFF)
        for the extra channels.

    Returns the final output bit tuple.
    """
    # Initial input: all channels ON for the first stage
    first_stage = stage_configs[0]
    current_bits = tuple([1] * first_stage.n_channels)

    for stage_config in stage_configs:
        # Compute time axis for this stage's frequencies
        duration = compute_window_duration(stage_config.frequencies)
        t = generate_time_axis(duration)

        # Adapt bit width: current_bits may differ in length from
        # stage_config.n_channels
        n_need = stage_config.n_channels
        n_have = len(current_bits)

        if n_have >= n_need:
            # Truncate: use first n_need bits
            adapted_bits = current_bits[:n_need]
        else:
            # Pad with 0s
            adapted_bits = current_bits + tuple([0] * (n_need - n_have))

        # Execute the stage
        current_bits = run_single_stage(
            t, stage_config, adapted_bits, rng,
            coupling, noise_sigma, attenuation
        )

    return current_bits


def measure_cascade_consistency(stage_configs, n_trials=N_TRIALS,
                                coupling=COUPLING_STD,
                                noise_sigma=NOISE_SIGMA_STD,
                                attenuation=ATTENUATION_STD):
    """
    Run the cascade n_trials times with different noise seeds.
    Return consistency (fraction producing most common output pattern)
    and detailed results.
    """
    output_counts = {}

    for trial in range(n_trials):
        rng = np.random.RandomState(SEED + trial)
        out_bits = run_cascade(
            stage_configs, rng, coupling, noise_sigma, attenuation
        )
        out_key = "".join(str(b) for b in out_bits)
        output_counts[out_key] = output_counts.get(out_key, 0) + 1

    most_common_count = max(output_counts.values())
    consistency = most_common_count / n_trials
    most_common_output = max(output_counts, key=output_counts.get)

    return {
        "consistency": float(consistency),
        "most_common_output": most_common_output,
        "most_common_count": int(most_common_count),
        "n_distinct_outputs": len(output_counts),
        "n_trials": n_trials,
        "output_distribution": {k: int(v) for k, v in
                                sorted(output_counts.items())},
    }


# ======================================================================
# TEST 1: DUPLET VS TRIPLET PURE CASCADES (BASELINE)
# ======================================================================

def test_pure_cascades():
    """
    For each ratio, cascade 1-10 stages in two modes:
      A) All duplet stages
      B) All triplet stages
    Input = all channels ON.  200 trials per depth.
    """
    print("\n" + "=" * 70)
    print("  TEST 1: DUPLET VS TRIPLET PURE CASCADES (BASELINE)")
    print("  1-10 stages, 200 trials, input=all ON")
    print("  Medium: coupling=0.15, noise_sigma=0.10, attenuation=0.85")
    print("=" * 70)

    max_depth = 10
    results = {}

    for ratio_name in RATIOS:
        ratio_results = {}

        for mode in ("dup", "trip"):
            stage_template = make_stage(ratio_name, mode)

            # Nyquist check on highest frequency
            if max(stage_template.frequencies) >= NYQUIST:
                ratio_results[mode] = {"status": "exceeded_nyquist"}
                continue

            depth_data = {}
            for depth in range(1, max_depth + 1):
                stage_list = [make_stage(ratio_name, mode)] * depth
                result = measure_cascade_consistency(stage_list)
                depth_data[str(depth)] = result

            ratio_results[mode] = {
                "frequencies_hz": [float(f) for f in stage_template.frequencies],
                "depths": depth_data,
            }

        results[ratio_name] = ratio_results

    # Print table: one sub-table per mode
    for mode, mode_label in [("dup", "DUPLET (2ch)"), ("trip", "TRIPLET (3ch)")]:
        print(f"\n  --- {mode_label} ---")
        print(f"  {'Ratio':10s}", end="")
        for d in range(1, max_depth + 1):
            print(f" {'d=' + str(d):>7s}", end="")
        print()
        print("  " + "-" * (10 + max_depth * 8))

        for ratio_name in RATIOS:
            r = results[ratio_name].get(mode, {})
            if "status" in r:
                print(f"  {ratio_name:10s}  {r['status']}")
                continue
            print(f"  {ratio_name:10s}", end="")
            for d in range(1, max_depth + 1):
                c = r["depths"][str(d)]["consistency"]
                print(f" {c:7.3f}", end="")
            print()

    # Print comparison table: triplet - duplet difference
    print(f"\n  --- TRIPLET minus DUPLET (positive = triplet more consistent) ---")
    print(f"  {'Ratio':10s}", end="")
    for d in range(1, max_depth + 1):
        print(f" {'d=' + str(d):>7s}", end="")
    print()
    print("  " + "-" * (10 + max_depth * 8))

    for ratio_name in RATIOS:
        dup_r = results[ratio_name].get("dup", {})
        trip_r = results[ratio_name].get("trip", {})
        if "status" in dup_r or "status" in trip_r:
            print(f"  {ratio_name:10s}  (skipped)")
            continue
        print(f"  {ratio_name:10s}", end="")
        for d in range(1, max_depth + 1):
            c_dup = dup_r["depths"][str(d)]["consistency"]
            c_trip = trip_r["depths"][str(d)]["consistency"]
            diff = c_trip - c_dup
            print(f" {diff:+7.3f}", end="")
        print()

    return {"test": "pure_cascades", "results": results}


# ======================================================================
# TEST 2: MIXED RATIO STAGING
# ======================================================================

def test_mixed_ratio_staging():
    """
    Two-stage pipelines where stage 1 and stage 2 use different ratios
    or channel counts.  10 arrangements, 200 trials each.
    """
    print("\n" + "=" * 70)
    print("  TEST 2: MIXED RATIO STAGING")
    print("  Two-stage pipelines, 200 trials each")
    print("  Medium: coupling=0.15, noise_sigma=0.10, attenuation=0.85")
    print("=" * 70)

    # Define the 10 arrangements
    arrangements = [
        ("phi_trip->octave_trip",   [make_stage("phi", "trip"),    make_stage("octave", "trip")]),
        ("octave_trip->phi_trip",   [make_stage("octave", "trip"), make_stage("phi", "trip")]),
        ("phi_trip->fifth_trip",    [make_stage("phi", "trip"),    make_stage("fifth", "trip")]),
        ("fifth_trip->phi_trip",    [make_stage("fifth", "trip"),  make_stage("phi", "trip")]),
        ("phi_trip->sqrt2_trip",    [make_stage("phi", "trip"),    make_stage("sqrt2", "trip")]),
        ("sqrt2_trip->phi_trip",    [make_stage("sqrt2", "trip"),  make_stage("phi", "trip")]),
        ("phi_dup->octave_dup",     [make_stage("phi", "dup"),     make_stage("octave", "dup")]),
        ("octave_dup->phi_dup",     [make_stage("octave", "dup"),  make_stage("phi", "dup")]),
        ("phi_dup->phi_trip",       [make_stage("phi", "dup"),     make_stage("phi", "trip")]),
        ("phi_trip->phi_dup",       [make_stage("phi", "trip"),    make_stage("phi", "dup")]),
    ]

    results = {}

    for arr_name, stage_list in arrangements:
        # Nyquist check
        all_freqs = []
        for sc in stage_list:
            all_freqs.extend(sc.frequencies)
        if max(all_freqs) >= NYQUIST:
            results[arr_name] = {"status": "exceeded_nyquist"}
            continue

        result = measure_cascade_consistency(stage_list)

        # Record stage details
        stage_details = []
        for sc in stage_list:
            stage_details.append({
                "ratio_name": sc.ratio_name,
                "ratio_value": float(sc.ratio),
                "n_channels": sc.n_channels,
                "frequencies_hz": [float(f) for f in sc.frequencies],
                "label": sc.label,
            })

        results[arr_name] = {
            "stages": stage_details,
            **result,
        }

    # Print table
    print(f"\n  {'Arrangement':30s} {'Consist':>8s} {'MostCommon':>12s}"
          f" {'Distinct':>8s}")
    print("  " + "-" * 62)

    for arr_name, _ in arrangements:
        r = results[arr_name]
        if "status" in r:
            print(f"  {arr_name:30s}  {r['status']}")
            continue
        print(f"  {arr_name:30s} {r['consistency']:8.3f}"
              f" {r['most_common_output']:>12s}"
              f" {r['n_distinct_outputs']:8d}")

    # Print order effect comparison
    print(f"\n  --- ORDER EFFECTS (A->B vs B->A) ---")
    print(f"  {'Pair':40s} {'A->B':>8s} {'B->A':>8s} {'Diff':>8s}")
    print("  " + "-" * 60)

    pairs = [
        ("phi_trip->octave_trip", "octave_trip->phi_trip"),
        ("phi_trip->fifth_trip",  "fifth_trip->phi_trip"),
        ("phi_trip->sqrt2_trip",  "sqrt2_trip->phi_trip"),
        ("phi_dup->octave_dup",   "octave_dup->phi_dup"),
        ("phi_dup->phi_trip",     "phi_trip->phi_dup"),
    ]

    for a_name, b_name in pairs:
        r_a = results.get(a_name, {})
        r_b = results.get(b_name, {})
        if "status" in r_a or "status" in r_b:
            print(f"  {a_name + ' / ' + b_name:40s}  (skipped)")
            continue
        c_a = r_a["consistency"]
        c_b = r_b["consistency"]
        pair_label = f"{a_name} / {b_name}"
        if len(pair_label) > 40:
            pair_label = pair_label[:37] + "..."
        print(f"  {pair_label:40s} {c_a:8.3f} {c_b:8.3f} {c_a - c_b:+8.3f}")

    return {"test": "mixed_ratio_staging", "results": results}


# ======================================================================
# TEST 3 & 4: ALTERNATING CONFIGURATIONS
# ======================================================================

def build_alternating_arrangements():
    """
    Define the 6 alternating arrangements for Tests 3 and 4.
    Each returns a list of 8 StageConfig objects.
    """
    max_depth = 8

    def interleave(a_fn, b_fn, depth):
        """Alternate a_fn and b_fn for 'depth' stages."""
        return [a_fn() if i % 2 == 0 else b_fn() for i in range(depth)]

    arrangements = {}

    # A) phi_dup, phi_trip, phi_dup, phi_trip, ...
    arrangements["A: phi_dup/phi_trip alt"] = interleave(
        lambda: make_stage("phi", "dup"),
        lambda: make_stage("phi", "trip"),
        max_depth
    )

    # B) phi_trip, octave_trip, phi_trip, octave_trip, ...
    arrangements["B: phi_trip/oct_trip alt"] = interleave(
        lambda: make_stage("phi", "trip"),
        lambda: make_stage("octave", "trip"),
        max_depth
    )

    # C) phi_trip, phi_trip, phi_trip, ... (pure baseline)
    arrangements["C: phi_trip pure"] = [
        make_stage("phi", "trip") for _ in range(max_depth)
    ]

    # D) octave_trip, octave_trip, ... (pure baseline)
    arrangements["D: oct_trip pure"] = [
        make_stage("octave", "trip") for _ in range(max_depth)
    ]

    # E) phi_dup, octave_trip, phi_dup, octave_trip, ...
    arrangements["E: phi_dup/oct_trip alt"] = interleave(
        lambda: make_stage("phi", "dup"),
        lambda: make_stage("octave", "trip"),
        max_depth
    )

    # F) sqrt2_trip, phi_trip, sqrt2_trip, phi_trip, ...
    arrangements["F: sqrt2_trip/phi_trip alt"] = interleave(
        lambda: make_stage("sqrt2", "trip"),
        lambda: make_stage("phi", "trip"),
        max_depth
    )

    return arrangements


def test_alternating(coupling, noise_sigma, attenuation, test_name, test_label):
    """
    Deep cascade (8 stages) with alternating configurations.
    Measure consistency at each depth (1-8), 200 trials.
    """
    max_depth = 8

    print("\n" + "=" * 70)
    print(f"  {test_label}")
    print(f"  1-8 stages, 200 trials, input=all ON")
    print(f"  Medium: coupling={coupling}, noise_sigma={noise_sigma},"
          f" attenuation={attenuation}")
    print("=" * 70)

    arrangements = build_alternating_arrangements()
    results = {}

    for arr_name, full_stage_list in arrangements.items():
        # Nyquist check
        all_freqs = []
        for sc in full_stage_list:
            all_freqs.extend(sc.frequencies)
        if max(all_freqs) >= NYQUIST:
            results[arr_name] = {"status": "exceeded_nyquist"}
            continue

        depth_data = {}
        for depth in range(1, max_depth + 1):
            # Use the first 'depth' stages
            stage_list = full_stage_list[:depth]
            result = measure_cascade_consistency(
                stage_list,
                coupling=coupling,
                noise_sigma=noise_sigma,
                attenuation=attenuation,
            )
            depth_data[str(depth)] = result

        # Record stage sequence
        stage_sequence = [sc.label for sc in full_stage_list]

        results[arr_name] = {
            "stage_sequence": stage_sequence,
            "depths": depth_data,
        }

    # Print table
    print(f"\n  {'Arrangement':30s}", end="")
    for d in range(1, max_depth + 1):
        print(f" {'d=' + str(d):>7s}", end="")
    print()
    print("  " + "-" * (30 + max_depth * 8))

    for arr_name in arrangements:
        r = results[arr_name]
        if "status" in r:
            print(f"  {arr_name:30s}  {r['status']}")
            continue
        print(f"  {arr_name:30s}", end="")
        for d in range(1, max_depth + 1):
            c = r["depths"][str(d)]["consistency"]
            print(f" {c:7.3f}", end="")
        print()

    # Print stage sequences for reference
    print(f"\n  Stage sequences:")
    for arr_name in arrangements:
        r = results[arr_name]
        if "status" in r:
            continue
        seq = r["stage_sequence"]
        print(f"    {arr_name}: {' -> '.join(seq)}")

    return {"test": test_name, "results": results}


def test_alternating_standard():
    """Test 3: Alternating configurations with standard parameters."""
    return test_alternating(
        coupling=COUPLING_STD,
        noise_sigma=NOISE_SIGMA_STD,
        attenuation=ATTENUATION_STD,
        test_name="alternating_standard",
        test_label="TEST 3: ALTERNATING CONFIGURATIONS (STANDARD)",
    )


def test_alternating_harsh():
    """Test 4: Alternating configurations with harsh parameters."""
    return test_alternating(
        coupling=COUPLING_HARSH,
        noise_sigma=NOISE_SIGMA_HARSH,
        attenuation=ATTENUATION_HARSH,
        test_name="alternating_harsh",
        test_label="TEST 4: HARSH ALTERNATING",
    )


# ======================================================================
# MAIN
# ======================================================================

def main():
    print()
    print("\u2554" + "\u2550" * 66 + "\u2557")
    print("\u2551  HPC-011: STACKING ARRANGEMENTS \u2014 DUPLET/TRIPLET CASCADES"
          + " " * 5 + "\u2551")
    print("\u2551  Outcome-agnostic. Measurements only."
          + " " * 27 + "\u2551")
    print("\u255a" + "\u2550" * 66 + "\u255d")

    print(f"\n  Fundamental: {FUNDAMENTAL} Hz")
    print(f"  Sample rate: {SAMPLE_RATE} Hz")
    print(f"  Seed: {SEED}")
    print(f"  Trials per measurement: {N_TRIALS}")
    print(f"  Standard medium: coupling={COUPLING_STD},"
          f" noise_sigma={NOISE_SIGMA_STD},"
          f" attenuation={ATTENUATION_STD}")
    print(f"  Harsh medium:    coupling={COUPLING_HARSH},"
          f" noise_sigma={NOISE_SIGMA_HARSH},"
          f" attenuation={ATTENUATION_HARSH}")

    print(f"\n  Ratios:")
    for name, ratio in RATIOS.items():
        dup_freqs = [FUNDAMENTAL * ratio ** i for i in range(2)]
        trip_freqs = [FUNDAMENTAL * ratio ** i for i in range(3)]
        print(f"    {name:8s}: r={ratio:.6f}"
              f"  duplet=({dup_freqs[0]:.1f}, {dup_freqs[1]:.1f})"
              f"  triplet=({trip_freqs[0]:.1f}, {trip_freqs[1]:.1f},"
              f" {trip_freqs[2]:.1f})")

    start = time.time()
    all_results = []

    all_results.append(test_pure_cascades())
    all_results.append(test_mixed_ratio_staging())
    all_results.append(test_alternating_standard())
    all_results.append(test_alternating_harsh())

    elapsed = time.time() - start

    # Save JSON
    report_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              '..', 'test_results')
    os.makedirs(report_dir, exist_ok=True)
    timestamp = time.strftime("%Y%m%d_%H%M%S")

    json_path = os.path.join(
        report_dir,
        f"HPC-011_stacking_arrangements_{timestamp}.json")

    with open(json_path, "w") as f:
        json.dump({
            "title": "HPC-011: Stacking Arrangements -- Duplet/Triplet Cascades",
            "design": "OUTCOME-AGNOSTIC. No pass/fail. Measurements only.",
            "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "elapsed_seconds": elapsed,
            "parameters": {
                "fundamental_hz": FUNDAMENTAL,
                "sample_rate_hz": SAMPLE_RATE,
                "seed": SEED,
                "n_trials": N_TRIALS,
                "bandwidth_frac": BANDWIDTH_FRAC,
                "medium_standard": {
                    "coupling": COUPLING_STD,
                    "noise_sigma": NOISE_SIGMA_STD,
                    "attenuation": ATTENUATION_STD,
                },
                "medium_harsh": {
                    "coupling": COUPLING_HARSH,
                    "noise_sigma": NOISE_SIGMA_HARSH,
                    "attenuation": ATTENUATION_HARSH,
                },
                "ratios": {
                    name: {
                        "value": float(ratio),
                        "duplet_freqs_hz": [
                            float(FUNDAMENTAL * ratio ** i) for i in range(2)
                        ],
                        "triplet_freqs_hz": [
                            float(FUNDAMENTAL * ratio ** i) for i in range(3)
                        ],
                    }
                    for name, ratio in RATIOS.items()
                },
            },
            "tests": {r["test"]: r for r in all_results},
        }, f, indent=2, default=str)

    print(f"\n{'=' * 70}")
    print(f"  COMPLETE -- {elapsed:.1f}s")
    print(f"  JSON: {json_path}")
    print(f"{'=' * 70}")

    return all_results


if __name__ == "__main__":
    main()
