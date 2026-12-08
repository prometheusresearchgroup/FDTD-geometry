"""
HPC-004: Interference Cancellation Utility
===========================================

QUESTION: When mixing products are predictable (closure) vs
unpredictable (non-closure), does pre-computed interference
subtraction improve signal recovery?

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


def compute_imd_products(freqs, order=2):
    """
    Compute expected intermodulation products for a set of frequencies.
    2nd order: fi+fj, fi-fj, 2*fi for all i,j
    3rd order: 2fi+fj, 2fi-fj, fi+fj+fk, etc.
    Returns list of expected product frequencies.
    """
    products = set()
    for i, fi in enumerate(freqs):
        for j, fj in enumerate(freqs):
            # 2nd order
            products.add(fi + fj)
            products.add(abs(fi - fj))
            if order >= 3:
                for k, fk in enumerate(freqs):
                    products.add(fi + fj + fk)
                    products.add(abs(fi + fj - fk))
                    products.add(abs(fi - fj + fk))
                    products.add(abs(fi - fj - fk))
    # Filter to positive and below Nyquist
    products = {f for f in products if 0 < f < SAMPLE_RATE / 2}
    return sorted(products)


def run_cancellation_test():
    """
    Run N channels through nonlinear medium.
    Attempt interference cancellation using predicted IMD products.
    Measure BER with and without cancellation.
    """
    print("\n" + "=" * 70)
    print("  HPC-004: INTERFERENCE CANCELLATION UTILITY")
    print("=" * 70)

    rng = np.random.RandomState(SEED)
    n_bits = 200
    n_trials = 80

    results = {}

    for n_channels in [2, 3, 4]:
        print(f"\n  --- N={n_channels} channels ---")
        ch_results = {}

        for name, ratio in CONTROL_RATIOS.items():
            freqs = [FUNDAMENTAL * (ratio ** k) for k in range(n_channels)]
            if any(f >= SAMPLE_RATE / 2 for f in freqs):
                ch_results[name] = {"status": "exceeded_nyquist"}
                continue

            cycles_per_bit = 10
            bit_duration = cycles_per_bit / min(freqs)
            total_duration = bit_duration * n_bits
            t = np.linspace(0, total_duration,
                            int(total_duration * SAMPLE_RATE), endpoint=False)
            samples_per_bit = int(bit_duration * SAMPLE_RATE)

            # Compute expected IMD products
            imd_2nd = compute_imd_products(freqs, order=2)
            imd_3rd = compute_imd_products(freqs, order=3)

            for coupling_strength in [0.05, 0.10, 0.20]:
                trial_data = {
                    "no_cancel_ber": {i: [] for i in range(n_channels)},
                    "cancel_2nd_ber": {i: [] for i in range(n_channels)},
                    "cancel_3rd_ber": {i: [] for i in range(n_channels)},
                    "residual_no_cancel": [],
                    "residual_2nd": [],
                    "residual_3rd": [],
                }

                for trial in range(n_trials):
                    # Encode random data on each channel
                    data = {i: rng.randint(0, 2, n_bits) for i in range(n_channels)}

                    # Build composite signal
                    composite = np.zeros_like(t)
                    channel_signals = {}
                    for ch_idx in range(n_channels):
                        ch_sig = np.zeros_like(t)
                        for bit_idx in range(n_bits):
                            start = bit_idx * samples_per_bit
                            end = min(start + samples_per_bit, len(t))
                            phase = 0.0 if data[ch_idx][bit_idx] == 1 else np.pi
                            ch_sig[start:end] = np.sin(
                                2 * np.pi * freqs[ch_idx] * t[start:end] + phase)
                        channel_signals[ch_idx] = ch_sig
                        composite += ch_sig

                    # Apply nonlinear distortion
                    distorted = composite + coupling_strength * (composite ** 2)
                    noise = rng.normal(0, 0.2, len(t))
                    received = distorted + noise

                    # --- No cancellation: decode directly ---
                    for ch_idx in range(n_channels):
                        ref = np.sin(2 * np.pi * freqs[ch_idx] * t)
                        mixed = received * ref
                        recovered = np.zeros(n_bits, dtype=int)
                        for bit_idx in range(n_bits):
                            start = bit_idx * samples_per_bit
                            end = min(start + samples_per_bit, len(t))
                            recovered[bit_idx] = 1 if np.mean(mixed[start:end]) > 0 else 0
                        trial_data["no_cancel_ber"][ch_idx].append(
                            float(np.mean(recovered != data[ch_idx])))

                    # --- 2nd order cancellation ---
                    # Estimate and subtract 2nd-order IMD products
                    cancelled_2nd = received.copy()
                    # The 2nd order distortion is coupling * composite^2
                    # We can estimate composite from received (first approximation)
                    est_composite = received / (1 + coupling_strength)  # rough linearization
                    est_imd = coupling_strength * (est_composite ** 2)
                    cancelled_2nd -= est_imd

                    for ch_idx in range(n_channels):
                        ref = np.sin(2 * np.pi * freqs[ch_idx] * t)
                        mixed = cancelled_2nd * ref
                        recovered = np.zeros(n_bits, dtype=int)
                        for bit_idx in range(n_bits):
                            start = bit_idx * samples_per_bit
                            end = min(start + samples_per_bit, len(t))
                            recovered[bit_idx] = 1 if np.mean(mixed[start:end]) > 0 else 0
                        trial_data["cancel_2nd_ber"][ch_idx].append(
                            float(np.mean(recovered != data[ch_idx])))

                    # --- 3rd order cancellation ---
                    # Subtract both 2nd and 3rd order estimates
                    cancelled_3rd = received.copy()
                    cancelled_3rd -= coupling_strength * (est_composite ** 2)
                    cancelled_3rd -= (coupling_strength ** 2) * (est_composite ** 3)

                    for ch_idx in range(n_channels):
                        ref = np.sin(2 * np.pi * freqs[ch_idx] * t)
                        mixed = cancelled_3rd * ref
                        recovered = np.zeros(n_bits, dtype=int)
                        for bit_idx in range(n_bits):
                            start = bit_idx * samples_per_bit
                            end = min(start + samples_per_bit, len(t))
                            recovered[bit_idx] = 1 if np.mean(mixed[start:end]) > 0 else 0
                        trial_data["cancel_3rd_ber"][ch_idx].append(
                            float(np.mean(recovered != data[ch_idx])))

                    # Residual energy comparison
                    trial_data["residual_no_cancel"].append(
                        float(np.sqrt(np.mean((received - composite) ** 2))))
                    trial_data["residual_2nd"].append(
                        float(np.sqrt(np.mean((cancelled_2nd - composite) ** 2))))
                    trial_data["residual_3rd"].append(
                        float(np.sqrt(np.mean((cancelled_3rd - composite) ** 2))))

                # Aggregate
                entry = {
                    "ratio": float(ratio),
                    "coupling": coupling_strength,
                    "n_imd_2nd": len(imd_2nd),
                    "n_imd_3rd": len(imd_3rd),
                }
                for mode in ["no_cancel", "cancel_2nd", "cancel_3rd"]:
                    key = f"{mode}_ber"
                    per_ch = {}
                    all_bers = []
                    for ch_idx in range(n_channels):
                        ch_bers = np.array(trial_data[key][ch_idx])
                        per_ch[str(ch_idx)] = confidence_interval(ch_bers)
                        all_bers.extend(trial_data[key][ch_idx])
                    entry[f"{mode}_per_channel"] = per_ch
                    entry[f"{mode}_avg"] = confidence_interval(np.array(all_bers))

                for mode in ["residual_no_cancel", "residual_2nd", "residual_3rd"]:
                    entry[mode] = confidence_interval(np.array(trial_data[mode]))

                if name not in ch_results:
                    ch_results[name] = {"ratio": float(ratio), "couplings": {}}
                ch_results[name]["couplings"][str(coupling_strength)] = entry

                print(f"    {name:10s} coup={coupling_strength}: "
                      f"no_cancel={entry['no_cancel_avg']['mean']:.4f} "
                      f"2nd={entry['cancel_2nd_avg']['mean']:.4f} "
                      f"3rd={entry['cancel_3rd_avg']['mean']:.4f} "
                      f"residual_2nd={entry['residual_2nd']['mean']:.4f}")

        results[str(n_channels)] = ch_results

    return {"test": "interference_cancellation", "results": results}


def main():
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║  HPC-004: INTERFERENCE CANCELLATION UTILITY                    ║")
    print("║  Outcome-agnostic. Measurements only.                           ║")
    print("╚══════════════════════════════════════════════════════════════════╝")

    start = time.time()
    result = run_cancellation_test()
    elapsed = time.time() - start

    report_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              '..', 'test_results')
    os.makedirs(report_dir, exist_ok=True)
    timestamp = time.strftime("%Y%m%d_%H%M%S")

    json_path = os.path.join(report_dir, f"HPC-004_cancellation_{timestamp}.json")
    with open(json_path, "w") as f:
        json.dump({
            "title": "HPC-004: Interference Cancellation Utility",
            "design": "OUTCOME-AGNOSTIC. No pass/fail.",
            "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "elapsed_seconds": elapsed,
            **result,
        }, f, indent=2, default=str)

    print(f"\n{'=' * 70}")
    print(f"  COMPLETE — {elapsed:.1f}s")
    print(f"  JSON: {json_path}")
    print(f"{'=' * 70}")
    return result


if __name__ == "__main__":
    main()
