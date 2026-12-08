"""
Parallel Compute Test — Phi Closure Engineering Utility
=======================================================

QUESTIONS (outcome-agnostic):
  1. When N frequency channels share a medium and mix, how much energy
     lands on known vs unknown frequencies? Measure for all ratios.
  2. Can a receiver correctly demultiplex N simultaneous channels?
     Measure separation accuracy for all ratios.
  3. When two independent computations (gate operations) run simultaneously
     on different channel pairs, does one corrupt the other?
     Measure crosstalk for all ratios.
  4. How does channel capacity scale with N? At what N does each ratio
     family become unusable?
  5. After cascaded mixing through M stages, what fraction of total
     spectral energy remains on identifiable family frequencies?

NO pass/fail thresholds. Measurements only.
"""

import numpy as np
from dataclasses import dataclass
import json
import time
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phi_processor import (
    PHI, SAMPLE_RATE, WaveChannel, PhiGates,
)

FUNDAMENTAL = 440.0
SEED = 42

CONTROL_RATIOS = {
    "phi":       PHI,
    "sqrt2":     np.sqrt(2),
    "sqrt3":     np.sqrt(3),
    "pi_ratio":  np.pi / 2,
    "octave":    2.0,
    "fifth":     3 / 2,
}


def confidence_interval(data, confidence=0.95):
    n = len(data)
    mean = float(np.mean(data))
    std = float(np.std(data, ddof=1)) if n > 1 else 0.0
    if n > 1:
        from scipy import stats as sp
        margin = float(sp.t.ppf((1 + confidence) / 2, df=n - 1) * std / np.sqrt(n))
    else:
        margin = 0.0
    return {"mean": mean, "std": std, "ci_low": mean - margin, "ci_high": mean + margin, "n": n}


def freq_family(ratio, fundamental, n_low, n_high):
    """Generate frequency family: fundamental * ratio^n for n in [n_low, n_high]."""
    return {n: fundamental * (ratio ** n) for n in range(n_low, n_high + 1)}


def spectral_energy_distribution(signal, t, family_freqs, sample_rate, tolerance_hz=2.0):
    """
    Compute FFT of signal. Measure what fraction of total spectral energy
    falls on known family frequencies vs elsewhere.

    Returns: {on_family_frac, off_family_frac, total_power, family_powers, off_family_power}
    """
    n = len(signal)
    fft = np.fft.rfft(signal)
    power = np.abs(fft) ** 2
    freqs = np.fft.rfftfreq(n, d=1.0 / sample_rate)
    total_power = float(np.sum(power))

    if total_power == 0:
        return {"on_family_frac": 0.0, "off_family_frac": 0.0, "total_power": 0.0,
                "family_powers": {}, "off_family_power": 0.0, "n_family_peaks": 0}

    # Mark bins that fall within tolerance of a family frequency
    on_family_mask = np.zeros(len(freqs), dtype=bool)
    family_powers = {}

    for label, f_target in family_freqs.items():
        if f_target <= 0 or f_target > sample_rate / 2:
            continue
        mask = np.abs(freqs - f_target) <= tolerance_hz
        on_family_mask |= mask
        family_powers[str(label)] = float(np.sum(power[mask]))

    on_family_power = float(np.sum(power[on_family_mask]))
    off_family_power = float(np.sum(power[~on_family_mask]))

    return {
        "on_family_frac": on_family_power / total_power,
        "off_family_frac": off_family_power / total_power,
        "total_power": total_power,
        "family_powers": family_powers,
        "off_family_power": off_family_power,
        "n_family_peaks": sum(1 for v in family_powers.values() if v > total_power * 0.001),
    }


# ══════════════════════════════════════════════════════════════════════════
#  TEST 1: SPECTRAL CONTAINMENT UNDER MIXING
#  When N channels mix, what fraction of energy stays on family frequencies?
# ══════════════════════════════════════════════════════════════════════════

def test_spectral_containment():
    """
    Create N simultaneous channels at family frequencies.
    Apply nonlinear mixing (squaring, cubing — simulating real medium nonlinearity).
    Measure spectral energy on-family vs off-family.
    """
    print("\n" + "=" * 70)
    print("  TEST 1: SPECTRAL CONTAINMENT UNDER MIXING")
    print("=" * 70)

    results = {}
    duration = 0.5  # seconds — gives 1 Hz frequency resolution
    t = np.linspace(0, duration, int(duration * SAMPLE_RATE), endpoint=False)

    for name, ratio in CONTROL_RATIOS.items():
        ratio_results = {}

        for n_channels in [2, 3, 4, 5, 6, 8]:
            # Generate family frequencies (extend range to catch mixing products)
            family = freq_family(ratio, FUNDAMENTAL, -5, 15)

            # Active channels: n=0 through n=n_channels-1
            active_freqs = [FUNDAMENTAL * (ratio ** k) for k in range(n_channels)]

            # Filter to Nyquist
            active_freqs = [f for f in active_freqs if f < SAMPLE_RATE / 2]
            if len(active_freqs) < 2:
                ratio_results[str(n_channels)] = {"status": "exceeded_nyquist"}
                continue

            # Create composite signal (all channels summed, equal amplitude)
            composite = np.zeros_like(t)
            for f in active_freqs:
                composite += np.sin(2 * np.pi * f * t)

            # Linear superposition — measure baseline
            linear_spec = spectral_energy_distribution(composite, t, family, SAMPLE_RATE)

            # Nonlinear mixing: square the composite (simulates 2nd-order nonlinearity)
            squared = composite ** 2
            squared_spec = spectral_energy_distribution(squared, t, family, SAMPLE_RATE)

            # Nonlinear mixing: cube the composite (3rd-order nonlinearity)
            cubed = composite ** 3
            cubed_spec = spectral_energy_distribution(cubed, t, family, SAMPLE_RATE)

            # Soft clipping (tanh — realistic amplifier-like nonlinearity)
            clipped = np.tanh(composite)
            clipped_spec = spectral_energy_distribution(clipped, t, family, SAMPLE_RATE)

            ratio_results[str(n_channels)] = {
                "n_active": len(active_freqs),
                "active_freqs_hz": [float(f) for f in active_freqs],
                "linear": {
                    "on_family": linear_spec["on_family_frac"],
                    "off_family": linear_spec["off_family_frac"],
                    "n_peaks": linear_spec["n_family_peaks"],
                },
                "squared": {
                    "on_family": squared_spec["on_family_frac"],
                    "off_family": squared_spec["off_family_frac"],
                    "n_peaks": squared_spec["n_family_peaks"],
                },
                "cubed": {
                    "on_family": cubed_spec["on_family_frac"],
                    "off_family": cubed_spec["off_family_frac"],
                    "n_peaks": cubed_spec["n_family_peaks"],
                },
                "tanh_clipped": {
                    "on_family": clipped_spec["on_family_frac"],
                    "off_family": clipped_spec["off_family_frac"],
                    "n_peaks": clipped_spec["n_family_peaks"],
                },
            }

        results[name] = {"ratio": float(ratio), "channels": ratio_results}

        # Print summary for this ratio
        for nc_str, data in ratio_results.items():
            if isinstance(data, dict) and "squared" in data:
                print(f"  {name:10s} N={nc_str}: "
                      f"linear={data['linear']['on_family']:.4f} "
                      f"sq={data['squared']['on_family']:.4f} "
                      f"cube={data['cubed']['on_family']:.4f} "
                      f"tanh={data['tanh_clipped']['on_family']:.4f}")

    return {"test": "spectral_containment", "results": results}


# ══════════════════════════════════════════════════════════════════════════
#  TEST 2: CHANNEL DEMULTIPLEXING ACCURACY
#  Can a receiver recover individual channel data from a composite signal?
# ══════════════════════════════════════════════════════════════════════════

def test_demultiplex_accuracy():
    """
    Encode binary data on N channels (via phase: 0 = bit 1, π = bit 0).
    Sum all channels into one composite signal.
    Attempt to recover each channel's data via bandpass + zero-crossing.
    Measure bit error rate per channel.
    """
    print("\n" + "=" * 70)
    print("  TEST 2: CHANNEL DEMULTIPLEXING ACCURACY")
    print("=" * 70)

    rng = np.random.RandomState(SEED)
    results = {}
    n_bits = 100  # bits per channel per trial
    n_trials = 50

    for name, ratio in CONTROL_RATIOS.items():
        ratio_results = {}

        for n_channels in [2, 3, 4, 6, 8]:
            channel_freqs = [FUNDAMENTAL * (ratio ** k) for k in range(n_channels)]
            channel_freqs = [f for f in channel_freqs if f < SAMPLE_RATE / 2]
            actual_n = len(channel_freqs)
            if actual_n < 2:
                ratio_results[str(n_channels)] = {"status": "exceeded_nyquist"}
                continue

            # Each bit occupies enough cycles for reliable detection
            min_freq = min(channel_freqs)
            cycles_per_bit = 10
            bit_duration = cycles_per_bit / min_freq
            total_duration = bit_duration * n_bits
            t = np.linspace(0, total_duration, int(total_duration * SAMPLE_RATE), endpoint=False)
            samples_per_bit = int(bit_duration * SAMPLE_RATE)

            trial_bers = {i: [] for i in range(actual_n)}

            for trial in range(n_trials):
                # Generate random data for each channel
                data = {i: rng.randint(0, 2, n_bits) for i in range(actual_n)}

                # Encode: each channel is a sinusoid, phase = 0 (bit=1) or π (bit=0)
                composite = np.zeros_like(t)
                for ch_idx in range(actual_n):
                    freq = channel_freqs[ch_idx]
                    for bit_idx in range(n_bits):
                        start = bit_idx * samples_per_bit
                        end = min(start + samples_per_bit, len(t))
                        phase = 0.0 if data[ch_idx][bit_idx] == 1 else np.pi
                        composite[start:end] += np.sin(
                            2 * np.pi * freq * t[start:end] + phase
                        )

                # Add noise (σ = 0.3 per channel, realistic)
                composite += rng.normal(0, 0.3 * actual_n, len(t))

                # Decode each channel via bandpass filtering + zero-crossing
                for ch_idx in range(actual_n):
                    freq = channel_freqs[ch_idx]

                    # Bandpass: multiply by reference and lowpass
                    # (coherent detection / lock-in amplifier approach)
                    ref = np.sin(2 * np.pi * freq * t)
                    mixed = composite * ref

                    # Lowpass: average over each bit window
                    recovered_bits = np.zeros(n_bits, dtype=int)
                    for bit_idx in range(n_bits):
                        start = bit_idx * samples_per_bit
                        end = min(start + samples_per_bit, len(t))
                        avg = np.mean(mixed[start:end])
                        recovered_bits[bit_idx] = 1 if avg > 0 else 0

                    ber = np.mean(recovered_bits != data[ch_idx])
                    trial_bers[ch_idx].append(ber)

            # Aggregate
            channel_stats = {}
            for ch_idx in range(actual_n):
                channel_stats[str(ch_idx)] = confidence_interval(np.array(trial_bers[ch_idx]))
            avg_ber = np.mean([np.mean(trial_bers[i]) for i in range(actual_n)])

            ratio_results[str(n_channels)] = {
                "actual_channels": actual_n,
                "freqs_hz": [float(f) for f in channel_freqs],
                "per_channel_ber": channel_stats,
                "avg_ber": float(avg_ber),
                "bits_per_trial": n_bits,
                "n_trials": n_trials,
            }

        results[name] = {"ratio": float(ratio), "channels": ratio_results}

        # Print
        for nc_str, data in ratio_results.items():
            if isinstance(data, dict) and "avg_ber" in data:
                print(f"  {name:10s} N={nc_str}: avg_BER={data['avg_ber']:.6f} "
                      f"({data['actual_channels']} ch)")

    return {"test": "demultiplex_accuracy", "results": results}


# ══════════════════════════════════════════════════════════════════════════
#  TEST 3: PARALLEL COMPUTATION CROSSTALK
#  Two independent gate operations on different channel pairs.
#  Does one corrupt the other?
# ══════════════════════════════════════════════════════════════════════════

def test_parallel_crosstalk():
    """
    Run gate A (AND on channels 0,1) and gate B (XOR on channels 2,3)
    simultaneously through a shared medium with nonlinear coupling.
    Compare each gate's output to its isolated (single-pair) reference.
    """
    print("\n" + "=" * 70)
    print("  TEST 3: PARALLEL COMPUTATION CROSSTALK")
    print("=" * 70)

    rng = np.random.RandomState(SEED)
    gates_obj = PhiGates()
    duration = 100.0 / FUNDAMENTAL
    t = gates_obj._time_axis(duration)
    n_samples = len(t)
    n_trials = 100

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        freqs = [FUNDAMENTAL * (ratio ** k) for k in range(4)]
        if any(f >= SAMPLE_RATE / 2 for f in freqs):
            results[name] = {"status": "exceeded_nyquist"}
            continue

        ch0 = WaveChannel(frequency=freqs[0], label="ch0")
        ch1 = WaveChannel(frequency=freqs[1], label="ch1")
        ch2 = WaveChannel(frequency=freqs[2], label="ch2")
        ch3 = WaveChannel(frequency=freqs[3], label="ch3")

        # Isolated references
        ref_and_01 = gates_obj.AND(ch0, ch1, t)
        ref_xor_23 = gates_obj.XOR(ch2, ch3, t)

        # Parallel: all 4 channels in shared medium
        trial_data = {"and_acc": [], "xor_acc": []}

        for trial in range(n_trials):
            # Combine all 4 signals
            sig0 = ch0.sample(t)
            sig1 = ch1.sample(t)
            sig2 = ch2.sample(t)
            sig3 = ch3.sample(t)

            composite = sig0 + sig1 + sig2 + sig3

            # Add nonlinear coupling (medium distortion)
            coupling_strength = 0.1
            nonlinear = composite + coupling_strength * (composite ** 2)

            # Add noise
            noise = rng.normal(0, 0.2, n_samples)
            noisy = nonlinear + noise

            # Recover individual channels via bandpass (multiply by reference, lowpass)
            # For gate computation, we need the sign of each channel
            def recover_sign(signal, freq, t_arr):
                """Coherent detection: multiply by reference, sign of local average."""
                ref = np.sin(2 * np.pi * freq * t_arr)
                mixed = signal * ref
                # Running average over ~2 cycles of this frequency
                window = max(1, int(2 * SAMPLE_RATE / freq))
                kernel = np.ones(window) / window
                smoothed = np.convolve(mixed, kernel, mode='same')
                return np.sign(smoothed)

            rec0 = recover_sign(noisy, freqs[0], t)
            rec1 = recover_sign(noisy, freqs[1], t)
            rec2 = recover_sign(noisy, freqs[2], t)
            rec3 = recover_sign(noisy, freqs[3], t)

            # Compute gates on recovered signals
            par_and = ((rec0 + rec1) > 1).astype(int)
            par_xor = ((rec2 * rec3) < 0).astype(int)

            trial_data["and_acc"].append(float(np.mean(par_and == ref_and_01)))
            trial_data["xor_acc"].append(float(np.mean(par_xor == ref_xor_23)))

        results[name] = {
            "ratio": float(ratio),
            "freqs_hz": [float(f) for f in freqs],
            "and_01_accuracy": confidence_interval(np.array(trial_data["and_acc"])),
            "xor_23_accuracy": confidence_interval(np.array(trial_data["xor_acc"])),
            "coupling_strength": coupling_strength,
            "noise_sigma": 0.2,
        }

        r = results[name]
        print(f"  {name:10s}: AND(0,1)={r['and_01_accuracy']['mean']:.6f} "
              f"XOR(2,3)={r['xor_23_accuracy']['mean']:.6f} "
              f"freqs={[int(f) for f in freqs]}")

    return {"test": "parallel_crosstalk", "results": results}


# ══════════════════════════════════════════════════════════════════════════
#  TEST 4: CHANNEL CAPACITY SCALING
#  At what N does each ratio become unusable?
# ══════════════════════════════════════════════════════════════════════════

def test_channel_capacity():
    """
    Sweep N from 2 to max (limited by Nyquist).
    At each N, measure: spectral containment after nonlinear mixing,
    demux accuracy, and inter-channel interference.
    """
    print("\n" + "=" * 70)
    print("  TEST 4: CHANNEL CAPACITY SCALING")
    print("=" * 70)

    rng = np.random.RandomState(SEED)
    results = {}
    duration = 0.25  # seconds
    t = np.linspace(0, duration, int(duration * SAMPLE_RATE), endpoint=False)

    for name, ratio in CONTROL_RATIOS.items():
        scaling_data = []
        max_n = 20

        for n_ch in range(2, max_n + 1):
            freqs = [FUNDAMENTAL * (ratio ** k) for k in range(n_ch)]
            usable = [f for f in freqs if f < SAMPLE_RATE / 2]
            if len(usable) < n_ch:
                scaling_data.append({
                    "n_requested": n_ch,
                    "n_usable": len(usable),
                    "status": "nyquist_limited",
                })
                break

            # Minimum frequency separation (Hz)
            sorted_f = sorted(usable)
            min_sep = min(sorted_f[i+1] - sorted_f[i] for i in range(len(sorted_f)-1))

            # Create composite
            composite = sum(np.sin(2 * np.pi * f * t) for f in usable)

            # Nonlinear mixing
            family = freq_family(ratio, FUNDAMENTAL, -5, 25)
            squared = composite ** 2
            spec = spectral_energy_distribution(squared, t, family, SAMPLE_RATE, tolerance_hz=3.0)

            # Simple demux test: can we detect each channel's presence?
            fft = np.fft.rfft(composite)
            fft_freqs = np.fft.rfftfreq(len(composite), 1.0 / SAMPLE_RATE)
            fft_power = np.abs(fft) ** 2

            detected = 0
            for f in usable:
                idx = np.argmin(np.abs(fft_freqs - f))
                # Is this frequency a local maximum?
                window = 5
                lo = max(0, idx - window)
                hi = min(len(fft_power), idx + window + 1)
                if fft_power[idx] == np.max(fft_power[lo:hi]) and fft_power[idx] > 0:
                    detected += 1

            scaling_data.append({
                "n_channels": n_ch,
                "freqs_hz": [float(f) for f in usable],
                "min_separation_hz": float(min_sep),
                "spectral_containment_sq": spec["on_family_frac"],
                "detection_rate": float(detected / n_ch),
                "n_detected": detected,
            })

        results[name] = {"ratio": float(ratio), "scaling": scaling_data}

        # Print key points
        for entry in scaling_data:
            n = entry.get("n_channels", entry.get("n_requested", "?"))
            if isinstance(n, int) and n in [2, 4, 6, 8, 10, 15, 20]:
                if "spectral_containment_sq" in entry:
                    print(f"  {name:10s} N={n:2d}: "
                          f"contain={entry['spectral_containment_sq']:.4f} "
                          f"detect={entry['detection_rate']:.4f} "
                          f"min_sep={entry['min_separation_hz']:.1f}Hz")
                else:
                    print(f"  {name:10s} N={n:2d}: {entry.get('status', 'unknown')}")

    return {"test": "channel_capacity", "results": results}


# ══════════════════════════════════════════════════════════════════════════
#  TEST 5: CASCADED MIXING — SPECTRAL ENERGY TRACKING
#  After M stages of mixing, what fraction of energy is identifiable?
# ══════════════════════════════════════════════════════════════════════════

def test_cascaded_spectral_tracking():
    """
    Start with 2 channels. Mix (multiply). Take the output, mix with
    the original. Repeat M times. At each stage, measure what fraction
    of spectral energy is on known family frequencies.
    """
    print("\n" + "=" * 70)
    print("  TEST 5: CASCADED MIXING — SPECTRAL ENERGY TRACKING")
    print("=" * 70)

    results = {}
    duration = 0.5
    t = np.linspace(0, duration, int(duration * SAMPLE_RATE), endpoint=False)
    max_stages = 8

    for name, ratio in CONTROL_RATIOS.items():
        family = freq_family(ratio, FUNDAMENTAL, -10, 30)
        f0 = FUNDAMENTAL
        f1 = FUNDAMENTAL * ratio

        sig_a = np.sin(2 * np.pi * f0 * t)
        sig_b = np.sin(2 * np.pi * f1 * t)

        stage_data = []

        # Stage 0: just the two original signals
        composite = sig_a + sig_b
        spec = spectral_energy_distribution(composite, t, family, SAMPLE_RATE)
        stage_data.append({
            "stage": 0,
            "on_family": spec["on_family_frac"],
            "off_family": spec["off_family_frac"],
            "n_peaks": spec["n_family_peaks"],
        })

        current = composite
        for stage in range(1, max_stages + 1):
            # Mix current with original channel A (frequency multiplication)
            mixed = current * sig_a
            # Normalize to prevent amplitude explosion
            rms = np.sqrt(np.mean(mixed ** 2))
            if rms > 0:
                mixed = mixed / rms

            spec = spectral_energy_distribution(mixed, t, family, SAMPLE_RATE)
            stage_data.append({
                "stage": stage,
                "on_family": spec["on_family_frac"],
                "off_family": spec["off_family_frac"],
                "n_peaks": spec["n_family_peaks"],
            })

            current = mixed + sig_b  # add back channel B for next stage

        results[name] = {"ratio": float(ratio), "stages": stage_data}

        # Print
        for s in stage_data:
            if s["stage"] in [0, 1, 2, 4, 8]:
                print(f"  {name:10s} stage={s['stage']}: "
                      f"on_family={s['on_family']:.4f} "
                      f"peaks={s['n_peaks']}")

    return {"test": "cascaded_spectral_tracking", "results": results}


# ══════════════════════════════════════════════════════════════════════════
#  TEST 6: FREQUENCY SEPARATION QUALITY
#  How well-separated are family frequencies? Measure minimum spacing
#  and spectral overlap as a function of N and ratio.
# ══════════════════════════════════════════════════════════════════════════

def test_frequency_separation():
    """
    For each ratio, measure the minimum frequency separation between
    adjacent channels, the ratio of min_sep to channel bandwidth,
    and how this scales with N.
    """
    print("\n" + "=" * 70)
    print("  TEST 6: FREQUENCY SEPARATION QUALITY")
    print("=" * 70)

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        sep_data = []

        for n_ch in range(2, 16):
            freqs = sorted([FUNDAMENTAL * (ratio ** k) for k in range(n_ch)])
            usable = [f for f in freqs if f < SAMPLE_RATE / 2]
            if len(usable) < 2:
                break

            separations = [usable[i+1] - usable[i] for i in range(len(usable)-1)]
            min_sep = min(separations)
            max_sep = max(separations)
            mean_sep = np.mean(separations)

            # Relative separation: min_sep / geometric_mean_freq
            geo_mean = np.exp(np.mean(np.log(usable)))
            relative_min_sep = min_sep / geo_mean

            # For a ratio family, the minimum separation should be between
            # the lowest two frequencies. Measure if this is consistent.
            min_sep_pair_idx = np.argmin(separations)

            sep_data.append({
                "n_channels": len(usable),
                "min_sep_hz": float(min_sep),
                "max_sep_hz": float(max_sep),
                "mean_sep_hz": float(mean_sep),
                "relative_min_sep": float(relative_min_sep),
                "min_sep_pair": int(min_sep_pair_idx),
                "freq_range_hz": [float(usable[0]), float(usable[-1])],
                "spread_ratio": float(usable[-1] / usable[0]),
            })

        results[name] = {"ratio": float(ratio), "separation": sep_data}

        # Print
        for entry in sep_data:
            n = entry["n_channels"]
            if n in [2, 4, 8, 12, 15]:
                print(f"  {name:10s} N={n:2d}: "
                      f"min_sep={entry['min_sep_hz']:8.1f}Hz "
                      f"rel_sep={entry['relative_min_sep']:.4f} "
                      f"spread={entry['spread_ratio']:.1f}x")

    return {"test": "frequency_separation", "results": results}


# ══════════════════════════════════════════════════════════════════════════
#  REPORT
# ══════════════════════════════════════════════════════════════════════════

def generate_report(all_results, elapsed):
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    report_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports")
    os.makedirs(report_dir, exist_ok=True)

    report = {
        "title": "Harmonic Compute V2 — Parallel Compute Engineering Test",
        "design": "OUTCOME-AGNOSTIC. No pass/fail. Measurements only.",
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "elapsed_seconds": elapsed,
        "parameters": {
            "fundamental_hz": FUNDAMENTAL,
            "sample_rate": SAMPLE_RATE,
            "seed": SEED,
            "control_ratios": {k: float(v) for k, v in CONTROL_RATIOS.items()},
        },
        "tests": {r["test"]: r for r in all_results},
    }

    json_path = os.path.join(report_dir, f"parallel_compute_{timestamp}.json")
    with open(json_path, "w") as f:
        json.dump(report, f, indent=2, default=str)

    txt_path = os.path.join(report_dir, f"parallel_compute_{timestamp}.txt")
    with open(txt_path, "w") as f:
        f.write("=" * 70 + "\n")
        f.write("  PARALLEL COMPUTE ENGINEERING TEST\n")
        f.write("  Outcome-agnostic. Measurements only.\n")
        f.write("=" * 70 + "\n\n")
        f.write(f"  Generated: {report['generated_at']}\n")
        f.write(f"  Duration:  {elapsed:.1f}s\n\n")

        for test_result in all_results:
            f.write(f"\n  {test_result['test']}\n")
            f.write("  " + "-" * 50 + "\n")
            f.write(f"  (See JSON for full data)\n")

    return json_path, txt_path


# ══════════════════════════════════════════════════════════════════════════
#  MAIN
# ══════════════════════════════════════════════════════════════════════════

def main():
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║  PARALLEL COMPUTE ENGINEERING TEST                              ║")
    print("║  Outcome-agnostic. Measurements only.                           ║")
    print("╚══════════════════════════════════════════════════════════════════╝")

    start = time.time()
    all_results = []

    all_results.append(test_spectral_containment())
    all_results.append(test_demultiplex_accuracy())
    all_results.append(test_parallel_crosstalk())
    all_results.append(test_channel_capacity())
    all_results.append(test_cascaded_spectral_tracking())
    all_results.append(test_frequency_separation())

    elapsed = time.time() - start
    json_path, txt_path = generate_report(all_results, elapsed)

    print(f"\n{'=' * 70}")
    print(f"  COMPLETE — {elapsed:.1f}s")
    print(f"  JSON: {json_path}")
    print(f"  Text: {txt_path}")
    print(f"{'=' * 70}")

    return all_results


if __name__ == "__main__":
    main()
