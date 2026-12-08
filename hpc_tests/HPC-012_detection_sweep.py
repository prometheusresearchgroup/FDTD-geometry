"""
HPC-012: Detection Window Sweep — Closing the BER Question
============================================================

MOTIVATION: HPC-010 showed BER is either 0.000 (coherent, 4410 samples) or
~0.500 (weak, 50-sample single point). The intermediate regime where errors
exist but aren't catastrophic has not been found. This test sweeps detection
window size using correlation-based detection (multiply by reference, average)
to find where BER > 0 and whether ratio/IMD-awareness matters.

CRITICAL DESIGN RULES:
  - OUTCOME-AGNOSTIC. No pass/fail. The data shows what it shows.
  - All ratios receive identical treatment.
  - Either outcome is informative.

TESTS:
  1. Detection Window BER Sweep
     Correlation-based detection with window sizes from 50 to 4410 samples.
     4 channels, 6 ratios, multiple noise levels.
     Standard vs IMD-aware recovery at each window size.
     500 trials per condition.

  2. Fine-Grained BER Region
     Once the approximate BER region is identified from Test 1, zoom in
     with finer window spacing and more noise levels.
     Focus on the window range where 0.01 < BER < 0.40.

  3. Per-Channel BER Analysis
     At the identified intermediate detection regime, measure BER per
     channel (not just average) to see if certain channels benefit more
     from IMD-aware recovery than others.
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
N_CHANNELS = 4

# Medium parameters (from HPC-010 Tests 2/3 — harsh but not extreme)
COUPLING2 = 0.20
COUPLING3 = 0.10
ATTENUATION = 0.80

# Detection sweep parameters
WINDOW_SIZES = [50, 100, 150, 200, 300, 500, 750, 1000, 1500, 2000, 3000, 4410]
NOISE_LEVELS = [0.10, 0.20, 0.30, 0.50, 0.80, 1.00]
N_TRIALS = 500

# Ratios (same as HPC-009/010)
CONTROL_RATIOS = {
    "phi":      1.618033988749895,
    "sqrt2":    1.4142135623730951,
    "sqrt3":    1.7320508075688772,
    "pi_ratio": 1.5707963267948966,
    "octave":   2.0,
    "fifth":    1.5,
}

TOLERANCE_HZ = 5.0  # For on-family matching


# ======================================================================
# HELPER FUNCTIONS
# ======================================================================

def get_channel_freqs(ratio, n_channels):
    """Generate n channel frequencies: f0, f0*r, f0*r^2, ..."""
    return [FUNDAMENTAL * (ratio ** k) for k in range(n_channels)]


def get_family_frequencies(ratio, n_harmonics=20):
    """Generate family frequency set: f0 * ratio^k for k=0..n_harmonics."""
    freqs = set()
    for k in range(-n_harmonics, n_harmonics + 1):
        f = FUNDAMENTAL * (ratio ** k)
        if 0 < f < NYQUIST:
            freqs.add(round(f, 4))
    return freqs


def compute_imd_products(freqs):
    """
    Compute 2nd and 3rd order IMD products for a set of frequencies.
    Returns list of (label, freq) tuples.
    """
    n = len(freqs)
    freq_set = set(freqs)
    products = []

    # 2nd order: fi+fj, |fi-fj|
    for i in range(n):
        for j in range(i, n):
            products.append((f"f{i}+f{j}", freqs[i] + freqs[j]))
            if i != j:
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


def is_on_family(freq, family_freqs, tolerance=TOLERANCE_HZ):
    """Check if a frequency is within tolerance of any family frequency."""
    for ff in family_freqs:
        if abs(freq - ff) < tolerance:
            return True
    return False


def apply_medium(signal, rng, noise_sigma):
    """
    Nonlinear medium with quadratic + cubic coupling.
    """
    output = ATTENUATION * (signal + COUPLING2 * signal ** 2
                            + COUPLING3 * signal ** 3)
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
    filtered_spectrum = np.zeros_like(spectrum)
    filtered_spectrum[mask] = spectrum[mask]

    return np.fft.irfft(filtered_spectrum, n=n)


def correlation_detect(signal, ref_freq, n_samples):
    """
    Correlation-based detection: multiply signal by reference sinusoid,
    average over window. Returns correlation value (sign = detected bit).
    Processing gain ~ 10*log10(n_samples/2).
    """
    t = np.arange(n_samples) / SAMPLE_RATE
    ref = np.sin(2 * np.pi * ref_freq * t)
    product = signal[:n_samples] * ref
    return float(np.mean(product))


def encode_channels(t, ch_freqs, bits):
    """
    Encode binary data on frequency channels.
    bit=1 -> +1 amplitude, bit=0 -> -1 amplitude (antipodal).
    """
    composite = np.zeros_like(t)
    for freq, bit in zip(ch_freqs, bits):
        amp = 1.0 if bit == 1 else -1.0
        composite += amp * np.sin(2 * np.pi * freq * t)
    return composite


def find_interferers(ch_freqs, family_freqs):
    """
    For each channel, find IMD products from OTHER channels that land
    on this channel's frequency (within tolerance).
    Returns dict: ch_idx -> list of (label, imd_freq, source_channels)
    """
    n = len(ch_freqs)
    interferers = {}
    imd_products = compute_imd_products(ch_freqs)

    for ch_idx in range(n):
        ch_freq = ch_freqs[ch_idx]
        ch_interferers = []
        for label, imd_freq in imd_products:
            if abs(imd_freq - ch_freq) < TOLERANCE_HZ:
                ch_interferers.append((label, imd_freq))
        interferers[ch_idx] = ch_interferers

    return interferers


# ======================================================================
# TEST 1: DETECTION WINDOW BER SWEEP
# ======================================================================

def test1_window_sweep():
    """
    Sweep detection window size from 50 to 4410 samples.
    At each window size, for each ratio and noise level:
      - Encode random 4-channel binary data
      - Pass through nonlinear medium
      - Detect with correlation-based detection at given window size
      - Compare standard vs IMD-aware recovery
      - Measure BER over 500 trials
    """
    print("\n" + "=" * 66)
    print("  TEST 1: DETECTION WINDOW BER SWEEP")
    print(f"  {N_CHANNELS} channels, correlation detection")
    print(f"  coupling2={COUPLING2}, coupling3={COUPLING3}, atten={ATTENUATION}")
    print(f"  {N_TRIALS} trials per condition")
    print(f"  Windows: {WINDOW_SIZES}")
    print(f"  Noise levels: {NOISE_LEVELS}")
    print("=" * 66)

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        ch_freqs = get_channel_freqs(ratio, N_CHANNELS)

        # Check Nyquist
        if max(ch_freqs) >= NYQUIST:
            print(f"  {name}: channel {max(ch_freqs):.1f} Hz exceeds Nyquist, skipping")
            results[name] = {"status": "exceeded_nyquist"}
            continue

        family_freqs = get_family_frequencies(ratio)
        interferers = find_interferers(ch_freqs, family_freqs)
        n_interferers = {str(k): len(v) for k, v in interferers.items()}

        ratio_results = {
            "ratio": ratio,
            "channel_freqs_hz": ch_freqs,
            "interferers_per_channel": n_interferers,
            "windows": {},
        }

        for win_size in WINDOW_SIZES:
            n_samples = max(win_size, int(SAMPLE_RATE * 0.1))  # At least 0.1s for encoding
            t = np.arange(n_samples) / SAMPLE_RATE

            win_results = {}

            for noise_sigma in NOISE_LEVELS:
                std_errors = 0
                imd_errors = 0
                total_bits = 0
                per_ch_std_errors = [0] * N_CHANNELS
                per_ch_imd_errors = [0] * N_CHANNELS

                for trial in range(N_TRIALS):
                    rng = np.random.RandomState(SEED + trial)
                    tx_bits = [rng.randint(0, 2) for _ in range(N_CHANNELS)]

                    # Encode
                    signal = encode_channels(t, ch_freqs, tx_bits)

                    # Medium
                    received = apply_medium(signal, rng, noise_sigma)

                    # Standard detection: correlation over window
                    std_rx = []
                    for ch_idx, freq in enumerate(ch_freqs):
                        filtered = bandpass_fft(received, freq)
                        corr = correlation_detect(filtered, freq, win_size)
                        bit = 1 if corr > 0 else 0
                        std_rx.append(bit)
                        if bit != tx_bits[ch_idx]:
                            std_errors += 1
                            per_ch_std_errors[ch_idx] += 1

                    # IMD-aware detection: subtract estimated IMD, then detect
                    imd_rx = []
                    for ch_idx, freq in enumerate(ch_freqs):
                        filtered = bandpass_fft(received, freq)

                        if interferers[ch_idx]:
                            # Estimate IMD from detected bits of OTHER channels
                            imd_estimate = np.zeros(n_samples)
                            for label, imd_freq in interferers[ch_idx]:
                                # Simple amplitude estimate from other channels
                                amp_est = COUPLING2 * 0.5  # Conservative estimate
                                imd_estimate += amp_est * np.sin(
                                    2 * np.pi * freq * t[:n_samples])
                            corrected = filtered[:n_samples] - bandpass_fft(
                                imd_estimate, freq)[:n_samples]
                            corr = correlation_detect(corrected, freq, win_size)
                        else:
                            corr = correlation_detect(filtered, freq, win_size)

                        bit = 1 if corr > 0 else 0
                        imd_rx.append(bit)
                        if bit != tx_bits[ch_idx]:
                            imd_errors += 1
                            per_ch_imd_errors[ch_idx] += 1

                    total_bits += N_CHANNELS

                std_ber = std_errors / total_bits if total_bits > 0 else 0
                imd_ber = imd_errors / total_bits if total_bits > 0 else 0
                per_ch_std = [e / N_TRIALS for e in per_ch_std_errors]
                per_ch_imd = [e / N_TRIALS for e in per_ch_imd_errors]

                win_results[f"noise_{noise_sigma:.2f}"] = {
                    "noise_sigma": noise_sigma,
                    "standard_ber": round(std_ber, 4),
                    "imd_aware_ber": round(imd_ber, 4),
                    "improvement": round(std_ber - imd_ber, 4),
                    "per_channel_std_ber": [round(x, 4) for x in per_ch_std],
                    "per_channel_imd_ber": [round(x, 4) for x in per_ch_imd],
                    "total_bits": total_bits,
                }

            ratio_results["windows"][str(win_size)] = win_results

        results[name] = ratio_results

        # Print summary for this ratio
        print(f"\n  {name:12s} (r={ratio:.4f})")
        print(f"    Interferers: {n_interferers}")
        header = "    Window  "
        for ns in NOISE_LEVELS:
            header += f"  s={ns:.2f}   "
        print(header)
        print("    " + "-" * (8 + len(NOISE_LEVELS) * 10))

        for win_size in WINDOW_SIZES:
            if str(win_size) not in ratio_results.get("windows", {}):
                continue
            line = f"    {win_size:5d}   "
            for ns in NOISE_LEVELS:
                key = f"noise_{ns:.2f}"
                wr = ratio_results["windows"][str(win_size)].get(key, {})
                ber = wr.get("standard_ber", -1)
                line += f"  {ber:.4f}  "
            print(line)

    return results


# ======================================================================
# TEST 2: FINE-GRAINED BER REGION
# ======================================================================

def test2_fine_grained(test1_results):
    """
    Based on Test 1 results, identify the window size range where
    0.01 < BER < 0.40 and zoom in with finer spacing.
    """
    print("\n" + "=" * 66)
    print("  TEST 2: FINE-GRAINED BER REGION")
    print("  Zooming into intermediate detection regime")
    print("=" * 66)

    # Find approximate range from test1 where BER is intermediate
    # Use noise=0.30 as reference
    ref_noise = "noise_0.30"
    interesting_windows = []

    for name, rdata in test1_results.items():
        if isinstance(rdata, dict) and "windows" in rdata:
            for ws_str, wdata in rdata["windows"].items():
                if ref_noise in wdata:
                    ber = wdata[ref_noise]["standard_ber"]
                    if 0.01 < ber < 0.40:
                        interesting_windows.append(int(ws_str))

    if not interesting_windows:
        # Fall back: sweep 100-1000 in steps of 50
        fine_windows = list(range(100, 1050, 50))
        fine_noise = [0.20, 0.30, 0.40, 0.50, 0.60, 0.80]
        print("  No intermediate BER found in Test 1. Using default fine sweep.")
    else:
        lo = max(50, min(interesting_windows) - 200)
        hi = min(4410, max(interesting_windows) + 200)
        step = max(25, (hi - lo) // 20)
        fine_windows = list(range(lo, hi + step, step))
        fine_noise = [0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 0.80, 1.00]
        print(f"  Interesting range: {lo}-{hi}, step={step}")

    print(f"  Windows: {fine_windows}")
    print(f"  Noise levels: {fine_noise}")

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        ch_freqs = get_channel_freqs(ratio, N_CHANNELS)
        if max(ch_freqs) >= NYQUIST:
            results[name] = {"status": "exceeded_nyquist"}
            continue

        family_freqs = get_family_frequencies(ratio)
        interferers = find_interferers(ch_freqs, family_freqs)

        ratio_results = {
            "ratio": ratio,
            "channel_freqs_hz": ch_freqs,
            "windows": {},
        }

        for win_size in fine_windows:
            n_samples = max(win_size, int(SAMPLE_RATE * 0.1))
            t = np.arange(n_samples) / SAMPLE_RATE
            win_results = {}

            for noise_sigma in fine_noise:
                std_errors = 0
                imd_errors = 0
                total_bits = 0

                for trial in range(N_TRIALS):
                    rng = np.random.RandomState(SEED + trial)
                    tx_bits = [rng.randint(0, 2) for _ in range(N_CHANNELS)]
                    signal = encode_channels(t, ch_freqs, tx_bits)
                    received = apply_medium(signal, rng, noise_sigma)

                    for ch_idx, freq in enumerate(ch_freqs):
                        filtered = bandpass_fft(received, freq)

                        # Standard
                        corr = correlation_detect(filtered, freq, win_size)
                        std_bit = 1 if corr > 0 else 0
                        if std_bit != tx_bits[ch_idx]:
                            std_errors += 1

                        # IMD-aware
                        if interferers[ch_idx]:
                            imd_estimate = np.zeros(n_samples)
                            for label, imd_freq in interferers[ch_idx]:
                                amp_est = COUPLING2 * 0.5
                                imd_estimate += amp_est * np.sin(
                                    2 * np.pi * freq * t[:n_samples])
                            corrected = filtered[:n_samples] - bandpass_fft(
                                imd_estimate, freq)[:n_samples]
                            corr_imd = correlation_detect(corrected, freq, win_size)
                        else:
                            corr_imd = correlation_detect(filtered, freq, win_size)

                        imd_bit = 1 if corr_imd > 0 else 0
                        if imd_bit != tx_bits[ch_idx]:
                            imd_errors += 1

                    total_bits += N_CHANNELS

                std_ber = std_errors / total_bits if total_bits > 0 else 0
                imd_ber = imd_errors / total_bits if total_bits > 0 else 0

                win_results[f"noise_{noise_sigma:.2f}"] = {
                    "noise_sigma": noise_sigma,
                    "standard_ber": round(std_ber, 4),
                    "imd_aware_ber": round(imd_ber, 4),
                    "improvement": round(std_ber - imd_ber, 4),
                }

            ratio_results["windows"][str(win_size)] = win_results

        results[name] = ratio_results

        # Print summary
        print(f"\n  {name:12s}")
        header = "    Window  "
        for ns in fine_noise:
            header += f"  s={ns:.2f}  "
        print(header)
        print("    " + "-" * (8 + len(fine_noise) * 9))

        for ws in fine_windows:
            ws_str = str(ws)
            if ws_str not in ratio_results.get("windows", {}):
                continue
            line = f"    {ws:5d}   "
            for ns in fine_noise:
                key = f"noise_{ns:.2f}"
                wr = ratio_results["windows"][ws_str].get(key, {})
                ber = wr.get("standard_ber", -1)
                line += f" {ber:.4f}  "
            print(line)

    return results


# ======================================================================
# TEST 3: PER-CHANNEL BER ANALYSIS
# ======================================================================

def test3_per_channel(test1_results):
    """
    At a detection regime where BER is intermediate (from Test 1),
    measure BER per channel to see if IMD-aware recovery helps
    specific channels more than others.
    """
    print("\n" + "=" * 66)
    print("  TEST 3: PER-CHANNEL BER ANALYSIS")
    print("  Measuring per-channel BER at intermediate detection regime")
    print("=" * 66)

    # Pick a representative window and noise from Test 1
    # where BER is in [0.05, 0.30] range
    best_window = None
    best_noise = None
    best_ber_dist = 1.0
    target_ber = 0.15  # Aim for ~15% BER

    for name, rdata in test1_results.items():
        if not isinstance(rdata, dict) or "windows" not in rdata:
            continue
        for ws_str, wdata in rdata["windows"].items():
            for nk, ndata in wdata.items():
                ber = ndata.get("standard_ber", 0)
                dist = abs(ber - target_ber)
                if dist < best_ber_dist and 0.05 < ber < 0.30:
                    best_ber_dist = dist
                    best_window = int(ws_str)
                    best_noise = ndata["noise_sigma"]

    if best_window is None:
        # Fallback: use moderate settings
        best_window = 300
        best_noise = 0.50
        print(f"  No intermediate BER found. Using fallback: window={best_window}, noise={best_noise}")
    else:
        print(f"  Selected regime: window={best_window}, noise={best_noise:.2f}")
        print(f"  (closest to target BER={target_ber})")

    # Also test a few nearby settings
    test_configs = [
        (best_window, best_noise),
        (best_window, best_noise * 0.7),
        (best_window, best_noise * 1.3),
        (max(50, best_window // 2), best_noise),
        (min(4410, best_window * 2), best_noise),
    ]

    results = {"selected_regime": {"window": best_window, "noise": best_noise},
               "configs": []}

    n_trials_detailed = 1000  # More trials for per-channel precision

    for win_size, noise_sigma in test_configs:
        config_results = {
            "window": win_size,
            "noise_sigma": round(noise_sigma, 3),
            "ratios": {},
        }

        for name, ratio in CONTROL_RATIOS.items():
            ch_freqs = get_channel_freqs(ratio, N_CHANNELS)
            if max(ch_freqs) >= NYQUIST:
                config_results["ratios"][name] = {"status": "exceeded_nyquist"}
                continue

            family_freqs = get_family_frequencies(ratio)
            interferers = find_interferers(ch_freqs, family_freqs)
            n_samples = max(win_size, int(SAMPLE_RATE * 0.1))
            t = np.arange(n_samples) / SAMPLE_RATE

            per_ch_std = [0] * N_CHANNELS
            per_ch_imd = [0] * N_CHANNELS

            for trial in range(n_trials_detailed):
                rng = np.random.RandomState(SEED + trial)
                tx_bits = [rng.randint(0, 2) for _ in range(N_CHANNELS)]
                signal = encode_channels(t, ch_freqs, tx_bits)
                received = apply_medium(signal, rng, noise_sigma)

                for ch_idx, freq in enumerate(ch_freqs):
                    filtered = bandpass_fft(received, freq)

                    # Standard
                    corr = correlation_detect(filtered, freq, win_size)
                    if (1 if corr > 0 else 0) != tx_bits[ch_idx]:
                        per_ch_std[ch_idx] += 1

                    # IMD-aware
                    if interferers[ch_idx]:
                        imd_estimate = np.zeros(n_samples)
                        for label, imd_freq in interferers[ch_idx]:
                            amp_est = COUPLING2 * 0.5
                            imd_estimate += amp_est * np.sin(
                                2 * np.pi * freq * t[:n_samples])
                        corrected = filtered[:n_samples] - bandpass_fft(
                            imd_estimate, freq)[:n_samples]
                        corr_imd = correlation_detect(corrected, freq, win_size)
                    else:
                        corr_imd = correlation_detect(filtered, freq, win_size)

                    if (1 if corr_imd > 0 else 0) != tx_bits[ch_idx]:
                        per_ch_imd[ch_idx] += 1

            per_ch_std_ber = [round(e / n_trials_detailed, 4) for e in per_ch_std]
            per_ch_imd_ber = [round(e / n_trials_detailed, 4) for e in per_ch_imd]
            per_ch_improvement = [round(s - i, 4)
                                  for s, i in zip(per_ch_std_ber, per_ch_imd_ber)]

            config_results["ratios"][name] = {
                "ratio": ratio,
                "channel_freqs_hz": [round(f, 1) for f in ch_freqs],
                "interferers_per_ch": {str(k): len(v) for k, v in interferers.items()},
                "per_channel_std_ber": per_ch_std_ber,
                "per_channel_imd_ber": per_ch_imd_ber,
                "per_channel_improvement": per_ch_improvement,
                "avg_std_ber": round(np.mean(per_ch_std_ber), 4),
                "avg_imd_ber": round(np.mean(per_ch_imd_ber), 4),
                "avg_improvement": round(np.mean(per_ch_improvement), 4),
            }

        results["configs"].append(config_results)

        # Print
        print(f"\n  Window={win_size}, Noise={noise_sigma:.3f}")
        print(f"  {'Ratio':12s}  {'Avg Std BER':>10s}  {'Avg IMD BER':>10s}  {'Improvement':>10s}  Per-Ch Std BER")
        print("  " + "-" * 80)
        for name in CONTROL_RATIOS:
            rd = config_results["ratios"].get(name, {})
            if "status" in rd:
                print(f"  {name:12s}  (skipped)")
                continue
            pcs = rd["per_channel_std_ber"]
            pci = rd["per_channel_imd_ber"]
            print(f"  {name:12s}  {rd['avg_std_ber']:10.4f}  {rd['avg_imd_ber']:10.4f}  "
                  f"{rd['avg_improvement']:+10.4f}  {pcs}")

    return results


# ======================================================================
# MAIN
# ======================================================================

def main():
    start = time.time()

    print("\n" + "╔" + "═" * 66 + "╗")
    print("║  HPC-012: DETECTION WINDOW SWEEP                                ║")
    print("║  Outcome-agnostic. Measurements only.                           ║")
    print("╚" + "═" * 66 + "╝")
    print(f"\n  Fundamental: {FUNDAMENTAL} Hz")
    print(f"  Sample rate: {SAMPLE_RATE} Hz")
    print(f"  Nyquist: {NYQUIST} Hz")
    print(f"  Seed: {SEED}")
    print(f"  Channels: {N_CHANNELS}")
    print(f"  Medium: coupling2={COUPLING2}, coupling3={COUPLING3}, atten={ATTENUATION}")

    # Print ratio info
    print("\n  Ratios:")
    for name, ratio in CONTROL_RATIOS.items():
        ch = get_channel_freqs(ratio, N_CHANNELS)
        ch_str = ", ".join(f"{f:.1f}" for f in ch)
        print(f"    {name:12s}: r={ratio:.10f}  channels=({ch_str}) Hz")

    all_results = {
        "title": "HPC-012: Detection Window Sweep",
        "design": "OUTCOME-AGNOSTIC. No pass/fail. The data shows what it shows.",
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "parameters": {
            "fundamental_hz": FUNDAMENTAL,
            "sample_rate_hz": SAMPLE_RATE,
            "seed": SEED,
            "n_channels": N_CHANNELS,
            "medium": {
                "coupling2": COUPLING2,
                "coupling3": COUPLING3,
                "attenuation": ATTENUATION,
            },
            "window_sizes": WINDOW_SIZES,
            "noise_levels": NOISE_LEVELS,
            "n_trials": N_TRIALS,
            "ratios": {n: r for n, r in CONTROL_RATIOS.items()},
        },
        "tests": {},
    }

    # Test 1
    t1 = test1_window_sweep()
    all_results["tests"]["window_sweep"] = t1

    # Test 2
    t2 = test2_fine_grained(t1)
    all_results["tests"]["fine_grained"] = t2

    # Test 3
    t3 = test3_per_channel(t1)
    all_results["tests"]["per_channel"] = t3

    elapsed = time.time() - start
    all_results["elapsed_seconds"] = elapsed

    # Save JSON
    out_dir = os.path.join(os.path.dirname(__file__), "..", "test_results")
    os.makedirs(out_dir, exist_ok=True)
    fname = f"HPC-012_detection_sweep_{time.strftime('%Y%m%d_%H%M%S')}.json"
    out_path = os.path.join(out_dir, fname)
    with open(out_path, "w") as f:
        json.dump(all_results, f, indent=2)

    print(f"\n{'=' * 66}")
    print(f"  COMPLETE -- {elapsed:.1f}s")
    print(f"  JSON: {out_path}")
    print(f"{'=' * 66}")


if __name__ == "__main__":
    main()
