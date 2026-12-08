"""
HPC-003: Deep Pipeline Recoverability
======================================

QUESTION: How many stages can each ratio sustain before the output
channel becomes unrecoverable?

OUTCOME-AGNOSTIC. No pass/fail. Measurements only.
"""

import numpy as np
import json
import time
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', '..', 'fringe_ideas', 'harmonic_compute', 'v2_poc'))
from phi_processor import PHI, SAMPLE_RATE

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
    return {"mean": mean, "std": std, "ci_low": mean - margin,
            "ci_high": mean + margin, "n": n}


def freq_family(ratio, fundamental, n_low, n_high):
    return {n: fundamental * (ratio ** n) for n in range(n_low, n_high + 1)}


def spectral_energy_on_family(signal, sample_rate, family_freqs, tolerance_hz=3.0):
    n = len(signal)
    fft = np.fft.rfft(signal)
    power = np.abs(fft) ** 2
    freqs = np.fft.rfftfreq(n, d=1.0 / sample_rate)
    total = float(np.sum(power))
    if total == 0:
        return 0.0
    on_mask = np.zeros(len(freqs), dtype=bool)
    for f_target in family_freqs.values():
        if 0 < f_target < sample_rate / 2:
            on_mask |= (np.abs(freqs - f_target) <= tolerance_hz)
    return float(np.sum(power[on_mask]) / total)


def run_pipeline_test():
    """
    Encode binary data, pass through N relay stages with nonlinear
    coupling + noise + attenuation. Measure BER and spectral containment
    at each stage.
    """
    print("\n" + "=" * 70)
    print("  HPC-003: DEEP PIPELINE RECOVERABILITY")
    print("=" * 70)

    rng = np.random.RandomState(SEED)
    max_stages = 40
    n_bits = 200
    n_trials = 50

    # Test across multiple noise/coupling conditions
    conditions = [
        {"noise_sigma": 0.1, "coupling": 0.05, "attenuation": 0.95, "label": "mild"},
        {"noise_sigma": 0.2, "coupling": 0.10, "attenuation": 0.90, "label": "moderate"},
        {"noise_sigma": 0.3, "coupling": 0.15, "attenuation": 0.85, "label": "harsh"},
    ]

    all_results = {}

    for cond in conditions:
        print(f"\n  --- Condition: {cond['label']} "
              f"(noise={cond['noise_sigma']}, coupling={cond['coupling']}, "
              f"atten={cond['attenuation']}) ---")

        cond_results = {}

        for name, ratio in CONTROL_RATIOS.items():
            f0 = FUNDAMENTAL
            f1 = FUNDAMENTAL * ratio
            if f1 >= SAMPLE_RATE / 2:
                cond_results[name] = {"status": "exceeded_nyquist"}
                continue

            family = freq_family(ratio, FUNDAMENTAL, -10, 20)

            cycles_per_bit = 10
            bit_duration = cycles_per_bit / f0
            total_duration = bit_duration * n_bits
            t = np.linspace(0, total_duration,
                            int(total_duration * SAMPLE_RATE), endpoint=False)
            samples_per_bit = int(bit_duration * SAMPLE_RATE)

            stage_data = []

            for stage in range(max_stages + 1):
                trial_bers = []
                trial_containment = []

                for trial in range(n_trials):
                    # Encode: channel 0 carries data, channel 1 is reference
                    data = rng.randint(0, 2, n_bits)
                    signal = np.zeros_like(t)
                    for bit_idx in range(n_bits):
                        start = bit_idx * samples_per_bit
                        end = min(start + samples_per_bit, len(t))
                        phase = 0.0 if data[bit_idx] == 1 else np.pi
                        signal[start:end] += np.sin(
                            2 * np.pi * f0 * t[start:end] + phase)
                        signal[start:end] += np.sin(
                            2 * np.pi * f1 * t[start:end])

                    # Apply N relay stages
                    current = signal.copy()
                    for s in range(stage):
                        # Attenuation
                        current *= cond["attenuation"]
                        # Nonlinear coupling
                        current = current + cond["coupling"] * (current ** 2)
                        # Additive noise
                        current += rng.normal(0, cond["noise_sigma"], len(current))

                    # Recover data via coherent detection
                    ref = np.sin(2 * np.pi * f0 * t)
                    mixed = current * ref
                    recovered = np.zeros(n_bits, dtype=int)
                    for bit_idx in range(n_bits):
                        start = bit_idx * samples_per_bit
                        end = min(start + samples_per_bit, len(t))
                        recovered[bit_idx] = 1 if np.mean(mixed[start:end]) > 0 else 0

                    ber = float(np.mean(recovered != data))
                    trial_bers.append(ber)

                    # Spectral containment (measure on last trial only for speed)
                    if trial == 0:
                        containment = spectral_energy_on_family(
                            current, SAMPLE_RATE, family)
                        trial_containment.append(containment)

                stage_entry = {
                    "stage": stage,
                    "ber": confidence_interval(np.array(trial_bers)),
                    "spectral_containment": float(trial_containment[0]) if trial_containment else None,
                }
                stage_data.append(stage_entry)

                # Early exit if BER is at random chance (0.5)
                if np.mean(trial_bers) > 0.48:
                    # Fill remaining stages as unrecoverable
                    for remaining in range(stage + 1, max_stages + 1):
                        stage_data.append({
                            "stage": remaining,
                            "ber": {"mean": 0.5, "std": 0.0, "ci_low": 0.5,
                                    "ci_high": 0.5, "n": 0},
                            "spectral_containment": None,
                            "status": "unrecoverable",
                        })
                    break

            cond_results[name] = {
                "ratio": float(ratio),
                "stages": stage_data,
            }

            # Print key stages
            for entry in stage_data:
                s = entry["stage"]
                if s in [0, 1, 2, 5, 10, 15, 20, 30, 40]:
                    ber_val = entry["ber"]["mean"]
                    cont = entry.get("spectral_containment", "N/A")
                    cont_str = f"{cont:.4f}" if isinstance(cont, float) else "N/A"
                    status = entry.get("status", "")
                    print(f"    {name:10s} stage={s:2d}: BER={ber_val:.4f} "
                          f"contain={cont_str} {status}")
                    if status == "unrecoverable":
                        break

        all_results[cond["label"]] = cond_results

    return {"test": "deep_pipeline", "results": all_results}


def main():
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║  HPC-003: DEEP PIPELINE RECOVERABILITY                         ║")
    print("║  Outcome-agnostic. Measurements only.                           ║")
    print("╚══════════════════════════════════════════════════════════════════╝")

    start = time.time()
    result = run_pipeline_test()
    elapsed = time.time() - start

    report_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              '..', 'test_results')
    os.makedirs(report_dir, exist_ok=True)
    timestamp = time.strftime("%Y%m%d_%H%M%S")

    json_path = os.path.join(report_dir, f"HPC-003_deep_pipeline_{timestamp}.json")
    with open(json_path, "w") as f:
        json.dump({
            "title": "HPC-003: Deep Pipeline Recoverability",
            "design": "OUTCOME-AGNOSTIC. No pass/fail.",
            "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "elapsed_seconds": elapsed,
            "parameters": {
                "fundamental": FUNDAMENTAL, "sample_rate": SAMPLE_RATE,
                "seed": SEED, "max_stages": 40, "n_bits": 200, "n_trials": 50,
            },
            **result,
        }, f, indent=2, default=str)

    print(f"\n{'=' * 70}")
    print(f"  COMPLETE — {elapsed:.1f}s")
    print(f"  JSON: {json_path}")
    print(f"{'=' * 70}")
    return result


if __name__ == "__main__":
    main()
