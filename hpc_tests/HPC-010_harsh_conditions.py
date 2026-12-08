"""
HPC-010: Harsh Conditions -- Stress Testing
=============================================

MOTIVATION: HPC-008 and HPC-009 showed that coherent detection is too
robust at standard parameters -- BER=0.000 everywhere, masking
ratio-dependent differences.  This test pushes parameters into a harsh
regime to find where errors appear and whether ratio selection matters
under stress.

CRITICAL DESIGN RULES:
  - OUTCOME-AGNOSTIC. No pass/fail. The data shows what it shows.
  - All ratios receive identical treatment.
  - Either outcome is informative.

TESTS:
  1. Three-Channel Harsh Cascade
     Same architecture as HPC-008 Test 3 but with much harsher medium:
       Regime A: coupling=0.30, noise_sigma=0.30, attenuation=0.70
       Regime B: coupling=0.50, noise_sigma=0.50, attenuation=0.50
     Depth 1-12 stages, 200 trials per depth.
     6 ratio triples from HPC-008.

  2. IMD-Aware Recovery Under Stress
     Same as HPC-009 Test 2 but using deliberately WEAK detection:
       - Simple bandpass + sign at a single sample (not coherent
         integration)
       - Short 50-sample window (~1.1ms)
       - High noise sweep: 0.10, 0.20, 0.30, 0.50, 0.80, 1.00
       - Higher coupling: coupling2=0.20, coupling3=0.10
       - Lower attenuation: 0.80
     4 channels, standard vs IMD-aware, 500 trials.
     6 ratios from HPC-009.

  3. Channel Capacity Stress Test
     Same as HPC-009 Test 4 but under harsh conditions:
       - noise_sigma=0.50, coupling2=0.20, coupling3=0.10, atten=0.80
       - Weak detection (single-sample, 50-sample window)
       - 2 to 6 channels, 500 trials.

  4. Noise Wall Discovery
     For each ratio triple, find the exact noise level where
     consistency drops below 0.9, 0.75, 0.5, and 0.25.
       - 50 log-spaced levels from 0.01 to 5.0
       - Three-channel input (1,1,1)
       - coupling=0.20, attenuation=0.80
       - 200 trials per level.

OUTCOME-AGNOSTIC.  No pass/fail.  The data shows what it shows.
Either outcome is informative.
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

# ---- Ratio triples (from HPC-008) ----
RATIO_TRIPLES = {
    "harmonic_632":  (1.0, 2.0, 3.0),
    "harmonic_432":  (1.0, 4.0 / 3.0, 2.0),
    "phi_triple":    (1.0, PHI, PHI ** 2),
    "sqrt2_triple":  (1.0, np.sqrt(2), 2.0),
    "prime_triple":  (1.0, 1.31, 1.73),
    "octave_triple": (1.0, 2.0, 4.0),
}

# ---- Single ratios (from HPC-009) ----
CONTROL_RATIOS = {
    "phi":       PHI,
    "sqrt2":     np.sqrt(2),
    "sqrt3":     np.sqrt(3),
    "pi_ratio":  np.pi / 2,
    "octave":    2.0,
    "fifth":     3.0 / 2.0,
}

# Family frequency parameters (from HPC-009)
TOLERANCE_HZ = 3.0
FAMILY_N_RANGE = range(-4, 9)
BANDWIDTH_FRAC = 0.03


# ======================================================================
# HELPERS -- shared
# ======================================================================

def get_triple_frequencies(triple_name):
    """Return the three absolute frequencies for a given ratio triple."""
    r1, r2, r3 = RATIO_TRIPLES[triple_name]
    return FUNDAMENTAL * r1, FUNDAMENTAL * r2, FUNDAMENTAL * r3


def get_family_frequencies(ratio):
    """
    For a given ratio r, return family frequencies: FUNDAMENTAL * r^n
    for n in FAMILY_N_RANGE that fall below Nyquist and are positive.
    """
    freqs = []
    for n in FAMILY_N_RANGE:
        f = FUNDAMENTAL * (ratio ** n)
        if 0 < f < NYQUIST:
            freqs.append(f)
    return sorted(freqs)


def is_on_family(freq, family_freqs):
    """Check if freq is within TOLERANCE_HZ of any family frequency."""
    for ff in family_freqs:
        if abs(freq - ff) <= TOLERANCE_HZ:
            return True
    return False


def compute_imd_products_multi(freqs):
    """
    Compute 2nd and 3rd order IMD products for a set of frequencies.
    Returns list of (description, frequency) tuples, filtered to
    positive and below Nyquist.  Excludes the original frequencies.
    """
    freq_set = set(freqs)
    products = []
    n = len(freqs)

    # 2nd order: fi+fj, |fi-fj|, 2*fi
    for i in range(n):
        products.append((f"2*f{i}", 2 * freqs[i]))
        for j in range(n):
            if i != j:
                products.append((f"f{i}+f{j}", freqs[i] + freqs[j]))
                diff = abs(freqs[i] - freqs[j])
                if diff > 0:
                    products.append((f"|f{i}-f{j}|", diff))

    # 3rd order: 2fi+fj, |2fi-fj|, 3fi
    for i in range(n):
        products.append((f"3*f{i}", 3 * freqs[i]))
        for j in range(n):
            if i != j:
                products.append((f"2f{i}+f{j}", 2 * freqs[i] + freqs[j]))
                diff = abs(2 * freqs[i] - freqs[j])
                if diff > 0:
                    products.append((f"|2f{i}-f{j}|", diff))

    # Filter: positive, below Nyquist, not original frequencies
    filtered = []
    seen = set()
    for label, freq in products:
        if 0 < freq < NYQUIST:
            key = round(freq, 4)
            if key not in seen and not any(abs(freq - f) < 0.01
                                           for f in freq_set):
                seen.add(key)
                filtered.append((label, freq))

    return filtered


# ======================================================================
# MEDIUM MODELS
# ======================================================================

def apply_medium_quadratic(signal, rng, coupling, noise_sigma,
                           attenuation):
    """
    Nonlinear medium (quadratic only) for Tests 1 and 4:
      signal_out = atten * (signal + coupling * signal^2) + noise
    """
    output = attenuation * (signal + coupling * signal ** 2)
    output += rng.normal(0, noise_sigma, len(output))
    return output


def apply_medium_cubic(signal, rng, coupling2, coupling3, noise_sigma,
                       attenuation):
    """
    Nonlinear medium (quadratic + cubic) for Tests 2 and 3:
      signal_out = atten * (signal + c2*signal^2 + c3*signal^3) + noise
    """
    output = attenuation * (signal + coupling2 * signal ** 2
                            + coupling3 * signal ** 3)
    output += rng.normal(0, noise_sigma, len(output))
    return output


# ======================================================================
# SIGNAL ENCODING / DECODING -- Three-channel (Tests 1/4)
# ======================================================================

def encode_three_channels(t, freqs, bits):
    """
    Encode three channels into a composite signal.
    bits = (b0, b1, b2) where 1=ON, 0=OFF.
    """
    composite = np.zeros_like(t)
    for freq, bit in zip(freqs, bits):
        if bit == 1:
            composite += np.sin(2 * np.pi * freq * t)
    return composite


def bandpass_fft(signal, target_freq, bandwidth_frac=BANDWIDTH_FRAC,
                 sample_rate=SAMPLE_RATE):
    """
    FFT-based bandpass filter: keep frequencies within +/- bandwidth_frac
    of target_freq.
    """
    n = len(signal)
    freqs_fft = np.fft.rfftfreq(n, d=1.0 / sample_rate)
    spectrum = np.fft.rfft(signal)

    f_low = target_freq * (1 - bandwidth_frac)
    f_high = target_freq * (1 + bandwidth_frac)
    mask = (freqs_fft >= f_low) & (freqs_fft <= f_high)
    filtered_spectrum = np.zeros_like(spectrum)
    filtered_spectrum[mask] = spectrum[mask]

    return np.fft.irfft(filtered_spectrum, n=n)


def decode_output_bits_center(received, t, freqs,
                              bandwidth_frac=BANDWIDTH_FRAC):
    """
    Extract output bit for each channel via bandpass filter + sign at
    window center.  Same as HPC-008 decode.
    """
    center = len(t) // 2
    bits = []
    for freq in freqs:
        filtered = bandpass_fft(received, freq, bandwidth_frac)
        bits.append(1 if filtered[center] > 0 else 0)
    return tuple(bits)


# ======================================================================
# WEAK DETECTION -- deliberately crude (Tests 2/3)
# ======================================================================

def weak_detect_bit(signal, target_freq, n_samples, sample_point,
                    sample_rate=SAMPLE_RATE):
    """
    Weak detection: bandpass filter + sign at a SINGLE sample point.
    This is deliberately crude -- the goal is to create errors so we
    can measure ratio-dependent differences.

    Parameters:
        signal: raw received signal
        target_freq: frequency to extract
        n_samples: length of signal
        sample_point: index of the single sample to read
        sample_rate: sampling rate

    Returns:
        (recovered_bit, raw_value)
    """
    filtered = bandpass_fft(signal[:n_samples], target_freq,
                            BANDWIDTH_FRAC, sample_rate)
    val = filtered[sample_point]
    bit = 1 if val > 0 else 0
    return bit, float(val)


# ======================================================================
# TEST 1: THREE-CHANNEL HARSH CASCADE
# ======================================================================

def test1_harsh_cascade():
    """
    Chain 1 to 12 stages under two harsh regimes.
    Regime A: coupling=0.30, noise_sigma=0.30, attenuation=0.70
    Regime B: coupling=0.50, noise_sigma=0.50, attenuation=0.50
    200 trials per depth, input = (1,1,1).
    Same architecture as HPC-008 Test 3.
    """
    print("\n" + "=" * 66)
    print("  TEST 1: THREE-CHANNEL HARSH CASCADE")
    print("  Depth 1-12, 200 trials, input=(1,1,1)")
    print("  Regime A: coupling=0.30, noise=0.30, atten=0.70")
    print("  Regime B: coupling=0.50, noise=0.50, atten=0.50")
    print("=" * 66)

    n_trials = 200
    max_depth = 12
    test_combo = (1, 1, 1)

    regimes = {
        "A": {"coupling": 0.30, "noise_sigma": 0.30, "attenuation": 0.70},
        "B": {"coupling": 0.50, "noise_sigma": 0.50, "attenuation": 0.50},
    }

    results = {}

    for regime_name, params in regimes.items():
        regime_results = {}

        for triple_name in RATIO_TRIPLES:
            freqs = get_triple_frequencies(triple_name)

            if max(freqs) >= NYQUIST:
                regime_results[triple_name] = {"status": "exceeded_nyquist"}
                continue

            # Window = 10 cycles of the lowest frequency
            f_min = min(freqs)
            duration = 10.0 / f_min
            n_samp = int(duration * SAMPLE_RATE)
            t = np.linspace(0, duration, n_samp, endpoint=False)

            depth_results = {}

            for depth in range(1, max_depth + 1):
                output_counts = {}

                for trial in range(n_trials):
                    rng = np.random.RandomState(SEED + trial)
                    current_bits = test_combo

                    for stage in range(depth):
                        composite = encode_three_channels(
                            t, freqs, current_bits)
                        received = apply_medium_quadratic(
                            composite, rng,
                            coupling=params["coupling"],
                            noise_sigma=params["noise_sigma"],
                            attenuation=params["attenuation"])
                        current_bits = decode_output_bits_center(
                            received, t, freqs)

                    out_key = "".join(str(b) for b in current_bits)
                    output_counts[out_key] = \
                        output_counts.get(out_key, 0) + 1

                most_common_count = max(output_counts.values())
                consistency = most_common_count / n_trials
                most_common_output = max(output_counts,
                                         key=output_counts.get)

                depth_results[str(depth)] = {
                    "depth": depth,
                    "consistency": float(consistency),
                    "most_common_output": most_common_output,
                    "n_distinct_outputs": len(output_counts),
                    "output_distribution": {
                        k: int(v) for k, v in
                        sorted(output_counts.items())},
                    "n_trials": n_trials,
                }

            regime_results[triple_name] = {
                "frequencies_hz": [float(f) for f in freqs],
                "ratios": [float(r) for r in RATIO_TRIPLES[triple_name]],
                "depths": depth_results,
            }

        results[f"regime_{regime_name}"] = {
            "parameters": params,
            "triples": regime_results,
        }

    # Print tables
    for regime_name in ["A", "B"]:
        rkey = f"regime_{regime_name}"
        p = results[rkey]["parameters"]
        print(f"\n  Regime {regime_name}: coupling={p['coupling']}, "
              f"noise={p['noise_sigma']}, atten={p['attenuation']}")
        print(f"  {'Triple':18s}", end="")
        for d in range(1, max_depth + 1):
            print(f" {'d=' + str(d):>6s}", end="")
        print()
        print("  " + "-" * (18 + max_depth * 7))

        for triple_name in RATIO_TRIPLES:
            r = results[rkey]["triples"][triple_name]
            if "status" in r:
                print(f"  {triple_name:18s}  {r['status']}")
                continue
            print(f"  {triple_name:18s}", end="")
            for d in range(1, max_depth + 1):
                c = r["depths"][str(d)]["consistency"]
                print(f" {c:6.3f}", end="")
            print()

    return {"test": "harsh_cascade", "results": results}


# ======================================================================
# TEST 2: IMD-AWARE RECOVERY UNDER STRESS
# ======================================================================

def test2_imd_aware_stress():
    """
    4 channels per ratio, weak detection (single sample point,
    50-sample window), high noise sweep, higher coupling.
    Standard bandpass vs IMD-aware.
    500 trials per condition.
    """
    print("\n" + "=" * 66)
    print("  TEST 2: IMD-AWARE RECOVERY UNDER STRESS")
    print("  4 channels, WEAK detection (50 samples, single point)")
    print("  coupling2=0.20, coupling3=0.10, attenuation=0.80")
    print("  500 trials, noise sweep: 0.10 0.20 0.30 0.50 0.80 1.00")
    print("=" * 66)

    noise_levels = [0.10, 0.20, 0.30, 0.50, 0.80, 1.00]
    n_channels = 4
    n_trials = 500
    n_samples = 50  # ~1.1ms at 44100 Hz -- deliberately short
    sample_point = n_samples // 2  # center
    t = np.arange(n_samples) / SAMPLE_RATE

    stress_c2 = 0.20
    stress_c3 = 0.10
    stress_atten = 0.80

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        ch_freqs = [FUNDAMENTAL * (ratio ** k) for k in range(n_channels)]

        if any(f >= NYQUIST for f in ch_freqs):
            results[name] = {"status": "exceeded_nyquist"}
            continue

        family_freqs = get_family_frequencies(ratio)
        imd_map = compute_imd_products_multi(ch_freqs)

        # Which IMD products land on each channel's frequency?
        ch_imd_interference = {}
        for ch_idx in range(n_channels):
            ch_f = ch_freqs[ch_idx]
            interferers = []
            for label, imd_freq in imd_map:
                if abs(imd_freq - ch_f) <= TOLERANCE_HZ:
                    interferers.append((label, imd_freq))
            ch_imd_interference[ch_idx] = interferers

        noise_results = {}

        for noise_sigma in noise_levels:
            standard_errors = 0
            aware_errors = 0
            total_bits = 0

            for trial in range(n_trials):
                rng = np.random.RandomState(SEED + trial)
                bit_rng = np.random.RandomState(SEED + 10000 + trial)
                bits = bit_rng.randint(0, 2, size=n_channels)
                polarities = 2 * bits - 1  # 0 -> -1, 1 -> +1

                # Create composite signal (short window)
                composite = np.zeros(n_samples)
                for ch_idx in range(n_channels):
                    composite += (polarities[ch_idx]
                                  * np.sin(2 * np.pi
                                           * ch_freqs[ch_idx] * t))

                # Pass through nonlinear medium
                output = apply_medium_cubic(
                    composite, rng,
                    coupling2=stress_c2, coupling3=stress_c3,
                    noise_sigma=noise_sigma, attenuation=stress_atten)

                # Strategy A: Standard weak detection
                for ch_idx in range(n_channels):
                    rec_bit, _ = weak_detect_bit(
                        output, ch_freqs[ch_idx], n_samples,
                        sample_point)
                    # Map polarity: signal was +1 (bit=1) or -1 (bit=0)
                    # weak_detect returns 1 if filtered > 0, else 0
                    if rec_bit != bits[ch_idx]:
                        standard_errors += 1
                    total_bits += 1

                # Strategy B: IMD-aware weak detection
                for ch_idx in range(n_channels):
                    filtered = bandpass_fft(output[:n_samples],
                                           ch_freqs[ch_idx])

                    # Estimate IMD interference at this channel
                    imd_estimate = np.zeros(n_samples)
                    interferers = ch_imd_interference[ch_idx]

                    for label, imd_freq in interferers:
                        for i in range(n_channels):
                            for j in range(n_channels):
                                if i == j == ch_idx:
                                    continue
                                fi, fj = ch_freqs[i], ch_freqs[j]
                                # 2nd order sum: fi + fj
                                if abs(imd_freq - (fi + fj)) \
                                        < TOLERANCE_HZ:
                                    # Estimate source amplitudes via
                                    # weak detection at source channels
                                    fi_filt = bandpass_fft(
                                        output[:n_samples], fi)
                                    fj_filt = bandpass_fft(
                                        output[:n_samples], fj)
                                    ai = fi_filt[sample_point]
                                    aj = fj_filt[sample_point]
                                    amp = stress_c2 * ai * aj * 2.0
                                    imd_estimate += amp * np.sin(
                                        2 * np.pi
                                        * ch_freqs[ch_idx] * t)
                                # 2nd order diff: |fi - fj|
                                elif (abs(imd_freq - abs(fi - fj))
                                      < TOLERANCE_HZ and fi != fj):
                                    fi_filt = bandpass_fft(
                                        output[:n_samples], fi)
                                    fj_filt = bandpass_fft(
                                        output[:n_samples], fj)
                                    ai = fi_filt[sample_point]
                                    aj = fj_filt[sample_point]
                                    amp = stress_c2 * ai * aj * 2.0
                                    imd_estimate += amp * np.sin(
                                        2 * np.pi
                                        * ch_freqs[ch_idx] * t)

                    # Subtract estimated IMD interference
                    corrected = filtered - bandpass_fft(
                        imd_estimate, ch_freqs[ch_idx])
                    val = corrected[sample_point]
                    rec_bit = 1 if val > 0 else 0
                    if rec_bit != bits[ch_idx]:
                        aware_errors += 1

            total_bits_half = total_bits  # total for one strategy
            standard_ber = (standard_errors / total_bits_half
                            if total_bits_half > 0 else 0)
            aware_ber = (aware_errors / total_bits_half
                         if total_bits_half > 0 else 0)

            noise_results[f"{noise_sigma:.2f}"] = {
                "noise_sigma": float(noise_sigma),
                "standard_ber": float(standard_ber),
                "imd_aware_ber": float(aware_ber),
                "standard_errors": int(standard_errors),
                "aware_errors": int(aware_errors),
                "total_bits": int(total_bits_half),
                "ber_improvement": float(standard_ber - aware_ber),
            }

        n_exploitable = sum(
            1 for _, f in imd_map
            if is_on_family(f, family_freqs))

        results[name] = {
            "channel_frequencies_hz": [float(f) for f in ch_freqs],
            "ratio": float(ratio),
            "n_channels": n_channels,
            "n_exploitable_imd": n_exploitable,
            "ch_imd_interferer_counts": {
                str(i): len(ch_imd_interference[i])
                for i in range(n_channels)},
            "detection": {
                "method": "weak_single_sample",
                "window_samples": n_samples,
                "sample_point": sample_point,
            },
            "medium": {
                "coupling2": stress_c2,
                "coupling3": stress_c3,
                "attenuation": stress_atten,
            },
            "noise_sweep": noise_results,
        }

    # Print tables
    print(f"\n  Per-channel IMD interference:")
    for name in CONTROL_RATIOS:
        r = results[name]
        if "status" in r:
            continue
        counts = r["ch_imd_interferer_counts"]
        total = sum(int(v) for v in counts.values())
        print(f"    {name:12s}: {total} interferers  {dict(counts)}")

    print(f"\n  Standard BER (weak detection):")
    print(f"  {'Ratio':12s}", end="")
    for ns in noise_levels:
        print(f"  s={ns:<5.2f}", end="")
    print()
    print("  " + "-" * (12 + len(noise_levels) * 9))

    for name in CONTROL_RATIOS:
        r = results[name]
        if "status" in r:
            print(f"  {name:12s}  {r['status']}")
            continue
        print(f"  {name:12s}", end="")
        for ns in noise_levels:
            key = f"{ns:.2f}"
            print(f"  {r['noise_sweep'][key]['standard_ber']:7.4f}", end="")
        print()

    print(f"\n  IMD-Aware BER (weak detection):")
    print(f"  {'Ratio':12s}", end="")
    for ns in noise_levels:
        print(f"  s={ns:<5.2f}", end="")
    print()
    print("  " + "-" * (12 + len(noise_levels) * 9))

    for name in CONTROL_RATIOS:
        r = results[name]
        if "status" in r:
            print(f"  {name:12s}  {r['status']}")
            continue
        print(f"  {name:12s}", end="")
        for ns in noise_levels:
            key = f"{ns:.2f}"
            print(f"  {r['noise_sweep'][key]['imd_aware_ber']:7.4f}", end="")
        print()

    print(f"\n  BER Improvement (Std - Aware, positive = aware better):")
    print(f"  {'Ratio':12s}", end="")
    for ns in noise_levels:
        print(f"  s={ns:<5.2f}", end="")
    print()
    print("  " + "-" * (12 + len(noise_levels) * 9))

    for name in CONTROL_RATIOS:
        r = results[name]
        if "status" in r:
            continue
        print(f"  {name:12s}", end="")
        for ns in noise_levels:
            key = f"{ns:.2f}"
            print(f" {r['noise_sweep'][key]['ber_improvement']:+8.4f}",
                  end="")
        print()

    return {"test": "imd_aware_stress", "results": results}


# ======================================================================
# TEST 3: CHANNEL CAPACITY STRESS TEST
# ======================================================================

def test3_channel_capacity_stress():
    """
    2 to 6 channels under harsh conditions with weak detection.
    noise_sigma=0.50, coupling2=0.20, coupling3=0.10, atten=0.80.
    500 trials per condition.
    Standard vs IMD-aware BER.
    """
    print("\n" + "=" * 66)
    print("  TEST 3: CHANNEL CAPACITY STRESS TEST")
    print("  2 to 6 channels, WEAK detection (50 samples)")
    print("  coupling2=0.20, coupling3=0.10, atten=0.80, noise=0.50")
    print("  500 trials per condition")
    print("=" * 66)

    channel_counts = list(range(2, 7))
    n_trials = 500
    n_samples = 50
    sample_point = n_samples // 2
    t = np.arange(n_samples) / SAMPLE_RATE

    stress_c2 = 0.20
    stress_c3 = 0.10
    stress_atten = 0.80
    stress_noise = 0.50

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        ch_count_data = {}

        for n_ch in channel_counts:
            ch_freqs = [FUNDAMENTAL * (ratio ** k) for k in range(n_ch)]

            if any(f >= NYQUIST for f in ch_freqs):
                ch_count_data[str(n_ch)] = {"status": "exceeded_nyquist"}
                continue

            family_freqs = get_family_frequencies(ratio)
            imd_map = compute_imd_products_multi(ch_freqs)

            n_on_family = sum(1 for _, f in imd_map
                              if is_on_family(f, family_freqs))
            n_off_family = len(imd_map) - n_on_family

            # Which IMD products land on each channel?
            ch_imd_interference = {}
            for ch_idx in range(n_ch):
                ch_f = ch_freqs[ch_idx]
                interferers = []
                for label, imd_freq in imd_map:
                    if abs(imd_freq - ch_f) <= TOLERANCE_HZ:
                        interferers.append((label, imd_freq))
                ch_imd_interference[ch_idx] = interferers

            standard_errors = 0
            aware_errors = 0
            total_bits = 0

            for trial in range(n_trials):
                rng = np.random.RandomState(SEED + trial)
                bit_rng = np.random.RandomState(SEED + 10000 + trial)
                bits = bit_rng.randint(0, 2, size=n_ch)
                polarities = 2 * bits - 1

                composite = np.zeros(n_samples)
                for ch_idx in range(n_ch):
                    composite += (polarities[ch_idx]
                                  * np.sin(2 * np.pi
                                           * ch_freqs[ch_idx] * t))

                output = apply_medium_cubic(
                    composite, rng,
                    coupling2=stress_c2, coupling3=stress_c3,
                    noise_sigma=stress_noise,
                    attenuation=stress_atten)

                # Strategy A: Standard weak detection
                for ch_idx in range(n_ch):
                    rec_bit, _ = weak_detect_bit(
                        output, ch_freqs[ch_idx], n_samples,
                        sample_point)
                    if rec_bit != bits[ch_idx]:
                        standard_errors += 1
                    total_bits += 1

                # Strategy B: IMD-aware weak detection
                for ch_idx in range(n_ch):
                    filtered = bandpass_fft(output[:n_samples],
                                           ch_freqs[ch_idx])

                    imd_estimate = np.zeros(n_samples)
                    interferers = ch_imd_interference[ch_idx]

                    for label, imd_freq in interferers:
                        for i in range(n_ch):
                            for j in range(n_ch):
                                if i == j == ch_idx:
                                    continue
                                fi, fj = ch_freqs[i], ch_freqs[j]
                                if abs(imd_freq - (fi + fj)) \
                                        < TOLERANCE_HZ:
                                    fi_filt = bandpass_fft(
                                        output[:n_samples], fi)
                                    fj_filt = bandpass_fft(
                                        output[:n_samples], fj)
                                    ai = fi_filt[sample_point]
                                    aj = fj_filt[sample_point]
                                    amp = stress_c2 * ai * aj * 2.0
                                    imd_estimate += amp * np.sin(
                                        2 * np.pi
                                        * ch_freqs[ch_idx] * t)
                                elif (abs(imd_freq - abs(fi - fj))
                                      < TOLERANCE_HZ and fi != fj):
                                    fi_filt = bandpass_fft(
                                        output[:n_samples], fi)
                                    fj_filt = bandpass_fft(
                                        output[:n_samples], fj)
                                    ai = fi_filt[sample_point]
                                    aj = fj_filt[sample_point]
                                    amp = stress_c2 * ai * aj * 2.0
                                    imd_estimate += amp * np.sin(
                                        2 * np.pi
                                        * ch_freqs[ch_idx] * t)

                    corrected = filtered - bandpass_fft(
                        imd_estimate, ch_freqs[ch_idx])
                    val = corrected[sample_point]
                    rec_bit = 1 if val > 0 else 0
                    if rec_bit != bits[ch_idx]:
                        aware_errors += 1

            standard_ber = (standard_errors / total_bits
                            if total_bits > 0 else 0)
            aware_ber = (aware_errors / total_bits
                         if total_bits > 0 else 0)

            ch_count_data[str(n_ch)] = {
                "n_channels": n_ch,
                "channel_frequencies_hz": [float(f) for f in ch_freqs],
                "n_imd_on_family": n_on_family,
                "n_imd_off_family": n_off_family,
                "n_imd_total": len(imd_map),
                "standard_ber": float(standard_ber),
                "imd_aware_ber": float(aware_ber),
                "ber_improvement": float(standard_ber - aware_ber),
                "total_bits_tested": int(total_bits),
            }

        results[name] = {
            "ratio": float(ratio),
            "medium": {
                "coupling2": stress_c2,
                "coupling3": stress_c3,
                "attenuation": stress_atten,
                "noise_sigma": stress_noise,
            },
            "channel_sweep": ch_count_data,
        }

    # Print tables
    print(f"\n  Standard BER by channel count:")
    print(f"  {'Ratio':12s}", end="")
    for nc in channel_counts:
        print(f" {'ch=' + str(nc):>7s}", end="")
    print()
    print("  " + "-" * (12 + len(channel_counts) * 8))

    for name in CONTROL_RATIOS:
        r = results[name]
        print(f"  {name:12s}", end="")
        for nc in channel_counts:
            d = r["channel_sweep"][str(nc)]
            if "status" in d:
                print(f" {'N/A':>7s}", end="")
            else:
                print(f" {d['standard_ber']:7.4f}", end="")
        print()

    print(f"\n  IMD-Aware BER by channel count:")
    print(f"  {'Ratio':12s}", end="")
    for nc in channel_counts:
        print(f" {'ch=' + str(nc):>7s}", end="")
    print()
    print("  " + "-" * (12 + len(channel_counts) * 8))

    for name in CONTROL_RATIOS:
        r = results[name]
        print(f"  {name:12s}", end="")
        for nc in channel_counts:
            d = r["channel_sweep"][str(nc)]
            if "status" in d:
                print(f" {'N/A':>7s}", end="")
            else:
                print(f" {d['imd_aware_ber']:7.4f}", end="")
        print()

    print(f"\n  BER Improvement (positive = aware better):")
    print(f"  {'Ratio':12s}", end="")
    for nc in channel_counts:
        print(f" {'ch=' + str(nc):>7s}", end="")
    print()
    print("  " + "-" * (12 + len(channel_counts) * 8))

    for name in CONTROL_RATIOS:
        r = results[name]
        print(f"  {name:12s}", end="")
        for nc in channel_counts:
            d = r["channel_sweep"][str(nc)]
            if "status" in d:
                print(f" {'N/A':>7s}", end="")
            else:
                print(f" {d['ber_improvement']:+7.4f}", end="")
        print()

    print(f"\n  IMD Products On-Family / Total:")
    print(f"  {'Ratio':12s}", end="")
    for nc in channel_counts:
        print(f" {'ch=' + str(nc):>7s}", end="")
    print()
    print("  " + "-" * (12 + len(channel_counts) * 8))

    for name in CONTROL_RATIOS:
        r = results[name]
        print(f"  {name:12s}", end="")
        for nc in channel_counts:
            d = r["channel_sweep"][str(nc)]
            if "status" in d:
                print(f" {'N/A':>7s}", end="")
            else:
                print(f" {d['n_imd_on_family']:>3d}/"
                      f"{d['n_imd_total']:<3d}", end="")
        print()

    return {"test": "channel_capacity_stress", "results": results}


# ======================================================================
# TEST 4: NOISE WALL DISCOVERY
# ======================================================================

def test4_noise_wall():
    """
    For each ratio triple, find the noise level where consistency
    drops below 0.9, 0.75, 0.5, and 0.25.
    50 log-spaced levels from 0.01 to 5.0.
    Three-channel input (1,1,1), coupling=0.20, attenuation=0.80.
    200 trials per level.
    """
    print("\n" + "=" * 66)
    print("  TEST 4: NOISE WALL DISCOVERY")
    print("  Input=(1,1,1), 50 log-spaced noise levels 0.01..5.0")
    print("  coupling=0.20, attenuation=0.80, 200 trials per level")
    print("  Thresholds: 0.90, 0.75, 0.50, 0.25")
    print("=" * 66)

    n_trials = 200
    noise_levels = np.logspace(np.log10(0.01), np.log10(5.0), 50)
    test_combo = (1, 1, 1)
    wall_coupling = 0.20
    wall_attenuation = 0.80
    thresholds = [0.90, 0.75, 0.50, 0.25]

    results = {}

    for triple_name in RATIO_TRIPLES:
        freqs = get_triple_frequencies(triple_name)

        if max(freqs) >= NYQUIST:
            results[triple_name] = {"status": "exceeded_nyquist"}
            continue

        f_min = min(freqs)
        duration = 10.0 / f_min
        n_samp = int(duration * SAMPLE_RATE)
        t = np.linspace(0, duration, n_samp, endpoint=False)

        noise_data = {}

        for noise_sigma in noise_levels:
            output_counts = {}

            for trial in range(n_trials):
                rng = np.random.RandomState(SEED + trial)
                composite = encode_three_channels(t, freqs, test_combo)
                received = apply_medium_quadratic(
                    composite, rng,
                    coupling=wall_coupling,
                    noise_sigma=float(noise_sigma),
                    attenuation=wall_attenuation)
                out_bits = decode_output_bits_center(received, t, freqs)
                out_key = "".join(str(b) for b in out_bits)
                output_counts[out_key] = \
                    output_counts.get(out_key, 0) + 1

            most_common_count = max(output_counts.values())
            consistency = most_common_count / n_trials

            noise_key = f"{noise_sigma:.6f}"
            noise_data[noise_key] = {
                "noise_sigma": float(noise_sigma),
                "consistency": float(consistency),
                "n_distinct_outputs": len(output_counts),
                "output_distribution": {
                    k: int(v) for k, v in
                    sorted(output_counts.items())},
                "n_trials": n_trials,
            }

        # Find threshold crossings
        sigmas_sorted = sorted(noise_data.keys(),
                               key=lambda k: noise_data[k]["noise_sigma"])
        consistencies = [(noise_data[k]["noise_sigma"],
                          noise_data[k]["consistency"])
                         for k in sigmas_sorted]

        crossings = {}
        for thresh in thresholds:
            crossing_sigma = None
            # Find first sigma where consistency drops below threshold
            for sigma_val, cons_val in consistencies:
                if cons_val < thresh:
                    crossing_sigma = sigma_val
                    break
            crossings[str(thresh)] = {
                "threshold": thresh,
                "crossing_noise_sigma": (float(crossing_sigma)
                                         if crossing_sigma is not None
                                         else None),
                "never_crossed": crossing_sigma is None,
            }

        results[triple_name] = {
            "frequencies_hz": [float(f) for f in freqs],
            "ratios": [float(r) for r in RATIO_TRIPLES[triple_name]],
            "noise_sweep": noise_data,
            "threshold_crossings": crossings,
        }

    # Print threshold crossing table
    print(f"\n  Noise sigma at consistency threshold crossing:")
    print(f"  {'Triple':18s}", end="")
    for th in thresholds:
        print(f" {'<' + str(th):>8s}", end="")
    print()
    print("  " + "-" * (18 + len(thresholds) * 9))

    for triple_name in RATIO_TRIPLES:
        r = results[triple_name]
        if "status" in r:
            print(f"  {triple_name:18s}  {r['status']}")
            continue
        print(f"  {triple_name:18s}", end="")
        for th in thresholds:
            c = r["threshold_crossings"][str(th)]
            if c["never_crossed"]:
                print(f" {'>5.00':>8s}", end="")
            else:
                print(f" {c['crossing_noise_sigma']:8.4f}", end="")
        print()

    # Print consistency at 10 representative noise levels
    display_indices = [0, 5, 10, 15, 20, 25, 30, 35, 40, 49]
    display_sigmas = [noise_levels[i] for i in display_indices]

    print(f"\n  Consistency at representative noise levels:")
    print(f"  {'Triple':18s}", end="")
    for sigma in display_sigmas:
        print(f" {sigma:>7.3f}", end="")
    print()
    print("  " + "-" * (18 + len(display_sigmas) * 8))

    for triple_name in RATIO_TRIPLES:
        r = results[triple_name]
        if "status" in r:
            print(f"  {triple_name:18s}  {r['status']}")
            continue
        print(f"  {triple_name:18s}", end="")
        for sigma in display_sigmas:
            noise_key = f"{sigma:.6f}"
            c = r["noise_sweep"][noise_key]["consistency"]
            print(f" {c:7.3f}", end="")
        print()

    # Full 50-level detail
    print(f"\n  Full noise sweep (50 levels):")
    print(f"  {'Triple':18s}", end="")
    for sigma in noise_levels:
        print(f" {sigma:5.3f}", end="")
    print()
    print("  " + "-" * (18 + len(noise_levels) * 6))

    for triple_name in RATIO_TRIPLES:
        r = results[triple_name]
        if "status" in r:
            print(f"  {triple_name:18s}  {r['status']}")
            continue
        print(f"  {triple_name:18s}", end="")
        for sigma in noise_levels:
            noise_key = f"{sigma:.6f}"
            c = r["noise_sweep"][noise_key]["consistency"]
            print(f" {c:5.3f}", end="")
        print()

    return {"test": "noise_wall", "results": results}


# ======================================================================
# MAIN
# ======================================================================

def main():
    print()
    print("\u2554" + "\u2550" * 66 + "\u2557")
    print("\u2551  HPC-010: HARSH CONDITIONS \u2014 STRESS TESTING"
          + " " * 21 + "\u2551")
    print("\u2551  Outcome-agnostic. Measurements only."
          + " " * 27 + "\u2551")
    print("\u255a" + "\u2550" * 66 + "\u255d")

    print(f"\n  Fundamental: {FUNDAMENTAL} Hz")
    print(f"  Sample rate: {SAMPLE_RATE} Hz")
    print(f"  Nyquist: {NYQUIST} Hz")
    print(f"  Seed: {SEED}")

    print(f"\n  Ratio triples (Tests 1, 4):")
    for name, triple in RATIO_TRIPLES.items():
        freqs = [FUNDAMENTAL * r for r in triple]
        print(f"    {name:18s}: ratios=({triple[0]:.4f}, {triple[1]:.4f}, "
              f"{triple[2]:.4f})  freqs=({freqs[0]:.1f}, {freqs[1]:.1f}, "
              f"{freqs[2]:.1f}) Hz")

    print(f"\n  Single ratios (Tests 2, 3):")
    for name, ratio in CONTROL_RATIOS.items():
        print(f"    {name:12s}: r={ratio:.10f}  "
              f"f1={FUNDAMENTAL:.1f}  f2={FUNDAMENTAL * ratio:.1f}")

    start = time.time()
    all_results = []

    all_results.append(test1_harsh_cascade())
    all_results.append(test2_imd_aware_stress())
    all_results.append(test3_channel_capacity_stress())
    all_results.append(test4_noise_wall())

    elapsed = time.time() - start

    # Save JSON
    report_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              '..', 'test_results')
    os.makedirs(report_dir, exist_ok=True)
    timestamp = time.strftime("%Y%m%d_%H%M%S")

    json_path = os.path.join(
        report_dir,
        f"HPC-010_harsh_conditions_{timestamp}.json")

    with open(json_path, "w") as f:
        json.dump({
            "title": "HPC-010: Harsh Conditions -- Stress Testing",
            "design": "OUTCOME-AGNOSTIC. No pass/fail. The data shows "
                      "what it shows. Either outcome is informative.",
            "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "elapsed_seconds": elapsed,
            "parameters": {
                "fundamental_hz": FUNDAMENTAL,
                "sample_rate_hz": SAMPLE_RATE,
                "nyquist_hz": NYQUIST,
                "seed": SEED,
                "ratio_triples": {
                    name: {
                        "ratios": list(triple),
                        "frequencies_hz": [FUNDAMENTAL * r
                                           for r in triple],
                    }
                    for name, triple in RATIO_TRIPLES.items()
                },
                "control_ratios": {
                    name: float(r)
                    for name, r in CONTROL_RATIOS.items()
                },
                "test1_regimes": {
                    "A": {"coupling": 0.30, "noise_sigma": 0.30,
                          "attenuation": 0.70},
                    "B": {"coupling": 0.50, "noise_sigma": 0.50,
                          "attenuation": 0.50},
                },
                "test2_medium": {
                    "coupling2": 0.20, "coupling3": 0.10,
                    "attenuation": 0.80,
                    "detection": "weak_single_sample_50_samples",
                },
                "test3_medium": {
                    "coupling2": 0.20, "coupling3": 0.10,
                    "attenuation": 0.80, "noise_sigma": 0.50,
                    "detection": "weak_single_sample_50_samples",
                },
                "test4_medium": {
                    "coupling": 0.20, "attenuation": 0.80,
                    "noise_levels": "50 log-spaced 0.01..5.0",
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
