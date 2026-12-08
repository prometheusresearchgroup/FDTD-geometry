"""
HPC-006: Pulsed Coherence and Decoherence Landscape
=====================================================

QUESTIONS:
  1. For a given frequency ratio, how does spectral energy on family
     frequencies decay over time in a nonlinear medium? (Decoherence rate)
  2. If a pulse is re-injected after T timesteps, how much coherence
     is recovered? (Recovery efficiency)
  3. How do decoherence rate and recovery efficiency vary across the
     ratio landscape from 1.01 to 2.0?
  4. Is there a relationship between ratio, optimal pulse interval,
     and sustained coherence level?

DESIGN:
  - Sweep ratio continuously from 1.01 to 2.0 (100 points, non-integer)
  - For each ratio: inject a 2-channel pulse, let it evolve through
    nonlinear medium, measure on-family energy at each timestep
  - Then: test pulsed re-injection at various intervals, measure
    sustained coherence level
  - Phi (1.618) is one point in the sweep, not privileged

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


def freq_family(ratio, fundamental, n_low, n_high):
    return {n: fundamental * (ratio ** n) for n in range(n_low, n_high + 1)}


def on_family_energy(signal, sample_rate, family_freqs, tolerance_hz=3.0):
    n = len(signal)
    fft = np.fft.rfft(signal)
    power = np.abs(fft) ** 2
    freqs = np.fft.rfftfreq(n, d=1.0 / sample_rate)
    total = float(np.sum(power))
    if total == 0:
        return 0.0, 0.0
    on_mask = np.zeros(len(freqs), dtype=bool)
    for f_target in family_freqs.values():
        if 0 < f_target < sample_rate / 2:
            on_mask |= (np.abs(freqs - f_target) <= tolerance_hz)
    on = float(np.sum(power[on_mask]))
    return on / total, total


# ══════════════════════════════════════════════════════════════════
# TEST A: FREE DECOHERENCE — How does on-family energy decay?
# ══════════════════════════════════════════════════════════════════

def test_free_decoherence():
    """
    Inject a pulse. Let it evolve through nonlinear medium step by step.
    Measure on-family energy at each step. No re-injection.
    """
    print("\n" + "=" * 70)
    print("  TEST A: FREE DECOHERENCE LANDSCAPE")
    print("=" * 70)

    rng = np.random.RandomState(SEED)

    # Sweep ratios from 1.01 to 2.0
    ratios = np.linspace(1.01, 2.0, 100)

    # Medium parameters
    coupling = 0.12
    noise_sigma = 0.08
    attenuation = 0.95
    n_steps = 30  # evolution steps

    # Window: enough samples for spectral resolution
    window_duration = 0.1  # seconds
    window_samples = int(window_duration * SAMPLE_RATE)
    t = np.linspace(0, window_duration, window_samples, endpoint=False)

    results = []

    for ratio in ratios:
        family = freq_family(ratio, FUNDAMENTAL, -5, 15)

        f0 = FUNDAMENTAL
        f1 = FUNDAMENTAL * ratio
        if f1 >= SAMPLE_RATE / 2:
            results.append({
                "ratio": float(ratio),
                "status": "exceeded_nyquist",
            })
            continue

        # Initial pulse
        pulse = np.sin(2 * np.pi * f0 * t) + np.sin(2 * np.pi * f1 * t)
        current = pulse.copy()

        rng_local = np.random.RandomState(SEED)  # deterministic per ratio
        decay_curve = []

        for step in range(n_steps):
            on_frac, total_power = on_family_energy(current, SAMPLE_RATE, family)
            decay_curve.append({
                "step": step,
                "on_family": float(on_frac),
                "total_power": float(total_power),
            })

            # Evolve: attenuation + nonlinearity + noise
            current = current * attenuation
            current = current + coupling * (current ** 2)
            current += rng_local.normal(0, noise_sigma, len(current))

        # Characterize decay: find half-life (step where on_family drops below 50%)
        initial_on = decay_curve[0]["on_family"]
        half_life = None
        for entry in decay_curve:
            if entry["on_family"] < initial_on * 0.5:
                half_life = entry["step"]
                break

        # Decay rate: fit exponential? Just measure the average per-step loss
        on_values = [d["on_family"] for d in decay_curve if d["on_family"] > 0.01]
        if len(on_values) >= 2:
            log_ratios = [np.log(on_values[i+1] / on_values[i])
                          for i in range(len(on_values)-1)
                          if on_values[i] > 0 and on_values[i+1] > 0]
            avg_decay_rate = float(np.mean(log_ratios)) if log_ratios else 0.0
        else:
            avg_decay_rate = 0.0

        results.append({
            "ratio": float(ratio),
            "initial_on_family": float(initial_on),
            "half_life_steps": half_life,
            "avg_decay_rate": avg_decay_rate,
            "decay_curve": decay_curve,
            "on_family_at_step_5": decay_curve[5]["on_family"] if len(decay_curve) > 5 else None,
            "on_family_at_step_10": decay_curve[10]["on_family"] if len(decay_curve) > 10 else None,
            "on_family_at_step_20": decay_curve[20]["on_family"] if len(decay_curve) > 20 else None,
        })

    # Print summary at key ratios
    print(f"\n  {'Ratio':>8s} | {'Initial':>8s} | {'Step 5':>8s} | {'Step 10':>8s} | "
          f"{'Step 20':>8s} | {'Half-life':>10s} | {'Decay rate':>10s}")
    print("  " + "-" * 80)
    for entry in results:
        if "status" in entry:
            continue
        r = entry["ratio"]
        # Print every 10th point plus named ratio neighborhoods
        idx = results.index(entry)
        near_phi = abs(r - PHI) < 0.015
        near_sqrt2 = abs(r - np.sqrt(2)) < 0.015
        near_1_5 = abs(r - 1.5) < 0.015
        near_octave = abs(r - 2.0) < 0.015
        if idx % 10 == 0 or near_phi or near_sqrt2 or near_1_5 or near_octave:
            marker = (" (phi)" if near_phi else (" (sqrt2)" if near_sqrt2 else
                     (" (1.5)" if near_1_5 else (" (octave)" if near_octave else ""))))
            hl = str(entry["half_life_steps"]) if entry["half_life_steps"] is not None else ">30"
            s5 = f"{entry['on_family_at_step_5']:.4f}" if entry["on_family_at_step_5"] is not None else "N/A"
            s10 = f"{entry['on_family_at_step_10']:.4f}" if entry["on_family_at_step_10"] is not None else "N/A"
            s20 = f"{entry['on_family_at_step_20']:.4f}" if entry["on_family_at_step_20"] is not None else "N/A"
            print(f"  {r:8.4f} | {entry['initial_on_family']:8.4f} | {s5:>8s} | {s10:>8s} | "
                  f"{s20:>8s} | {hl:>10s} | {entry['avg_decay_rate']:10.4f}{marker}")

    return {"test": "free_decoherence", "results": results}


# ══════════════════════════════════════════════════════════════════
# TEST B: PULSED RE-INJECTION — Sustained coherence
# ══════════════════════════════════════════════════════════════════

def test_pulsed_reinjection():
    """
    Inject a pulse. Let it evolve for T steps. Re-inject. Repeat.
    Measure the average sustained on-family energy over many cycles.
    Sweep both ratio and pulse interval T.
    """
    print("\n" + "=" * 70)
    print("  TEST B: PULSED RE-INJECTION")
    print("=" * 70)

    rng = np.random.RandomState(SEED)

    # Coarser ratio sweep for this heavier test
    ratios = np.linspace(1.01, 2.0, 50)
    pulse_intervals = [1, 2, 3, 5, 8, 10, 15, 20]  # steps between re-injections
    total_steps = 60  # total evolution steps

    coupling = 0.12
    noise_sigma = 0.08
    attenuation = 0.95

    window_duration = 0.1
    window_samples = int(window_duration * SAMPLE_RATE)
    t = np.linspace(0, window_duration, window_samples, endpoint=False)

    results = []

    for ratio in ratios:
        family = freq_family(ratio, FUNDAMENTAL, -5, 15)
        f0 = FUNDAMENTAL
        f1 = FUNDAMENTAL * ratio
        if f1 >= SAMPLE_RATE / 2:
            results.append({"ratio": float(ratio), "status": "exceeded_nyquist"})
            continue

        pulse = np.sin(2 * np.pi * f0 * t) + np.sin(2 * np.pi * f1 * t)
        pulse_rms = np.sqrt(np.mean(pulse ** 2))

        interval_results = {}

        for interval in pulse_intervals:
            rng_local = np.random.RandomState(SEED)
            current = pulse.copy()
            on_family_history = []

            for step in range(total_steps):
                on_frac, _ = on_family_energy(current, SAMPLE_RATE, family)
                on_family_history.append(float(on_frac))

                # Evolve
                current = current * attenuation
                current = current + coupling * (current ** 2)
                current += rng_local.normal(0, noise_sigma, len(current))

                # Re-inject at interval
                if (step + 1) % interval == 0:
                    # Add pulse, normalize to prevent amplitude explosion
                    current = current + pulse
                    current_rms = np.sqrt(np.mean(current ** 2))
                    if current_rms > pulse_rms * 2:
                        current = current * (pulse_rms * 2 / current_rms)

            # Sustained coherence: average on-family over the second half
            # (after initial transient)
            sustained = on_family_history[total_steps // 2:]
            avg_sustained = float(np.mean(sustained))
            min_sustained = float(np.min(sustained))
            std_sustained = float(np.std(sustained))

            interval_results[str(interval)] = {
                "pulse_interval": interval,
                "avg_sustained_coherence": avg_sustained,
                "min_sustained_coherence": min_sustained,
                "std_coherence": std_sustained,
                "full_history": on_family_history,
            }

        # Find optimal interval (highest average sustained coherence)
        best_interval = max(interval_results.values(),
                           key=lambda x: x["avg_sustained_coherence"])

        results.append({
            "ratio": float(ratio),
            "intervals": interval_results,
            "best_interval": best_interval["pulse_interval"],
            "best_sustained_coherence": best_interval["avg_sustained_coherence"],
        })

    # Print summary
    print(f"\n  {'Ratio':>8s} | {'Best Int':>8s} | {'Sustained':>10s} | "
          f"{'Int=2':>8s} | {'Int=5':>8s} | {'Int=10':>8s} | {'Int=20':>8s}")
    print("  " + "-" * 80)
    for entry in results:
        if "status" in entry:
            continue
        r = entry["ratio"]
        idx = results.index(entry)
        near_phi = abs(r - PHI) < 0.025
        near_sqrt2 = abs(r - np.sqrt(2)) < 0.025
        near_1_5 = abs(r - 1.5) < 0.025
        near_octave = abs(r - 2.0) < 0.025
        if idx % 5 == 0 or near_phi or near_sqrt2 or near_1_5 or near_octave:
            marker = (" (phi)" if near_phi else (" (sqrt2)" if near_sqrt2 else
                     (" (1.5)" if near_1_5 else (" (octave)" if near_octave else ""))))
            i2 = entry["intervals"].get("2", {}).get("avg_sustained_coherence", 0)
            i5 = entry["intervals"].get("5", {}).get("avg_sustained_coherence", 0)
            i10 = entry["intervals"].get("10", {}).get("avg_sustained_coherence", 0)
            i20 = entry["intervals"].get("20", {}).get("avg_sustained_coherence", 0)
            print(f"  {r:8.4f} | {entry['best_interval']:8d} | "
                  f"{entry['best_sustained_coherence']:10.4f} | "
                  f"{i2:8.4f} | {i5:8.4f} | {i10:8.4f} | {i20:8.4f}{marker}")

    return {"test": "pulsed_reinjection", "results": results}


# ══════════════════════════════════════════════════════════════════
# TEST C: COHERENCE-PREDICTABILITY MAP
# ══════════════════════════════════════════════════════════════════

def test_coherence_predictability():
    """
    For each ratio, measure two independent quantities:
      1. Coherence: on-family energy after N steps (how much signal survives)
      2. Predictability: spectral correlation between step N and step N+1
         (how structured is the decay)

    Map both across the ratio landscape. Are they correlated?
    Is there a region that maximizes both?
    """
    print("\n" + "=" * 70)
    print("  TEST C: COHERENCE-PREDICTABILITY MAP")
    print("=" * 70)

    rng = np.random.RandomState(SEED)
    ratios = np.linspace(1.01, 2.0, 100)

    coupling = 0.12
    noise_sigma = 0.08
    attenuation = 0.95
    measure_at_step = 5  # measure coherence and predictability after 5 steps

    window_duration = 0.1
    window_samples = int(window_duration * SAMPLE_RATE)
    t = np.linspace(0, window_duration, window_samples, endpoint=False)

    results = []

    for ratio in ratios:
        family = freq_family(ratio, FUNDAMENTAL, -5, 15)
        f0 = FUNDAMENTAL
        f1 = FUNDAMENTAL * ratio
        if f1 >= SAMPLE_RATE / 2:
            results.append({"ratio": float(ratio), "status": "exceeded_nyquist"})
            continue

        pulse = np.sin(2 * np.pi * f0 * t) + np.sin(2 * np.pi * f1 * t)
        current = pulse.copy()
        rng_local = np.random.RandomState(SEED)

        spectra = []
        coherence_values = []

        for step in range(measure_at_step + 2):
            fft = np.fft.rfft(current)
            power = np.abs(fft) ** 2
            total = np.sum(power)
            if total > 0:
                norm_spectrum = power / total
            else:
                norm_spectrum = power.copy()
            spectra.append(norm_spectrum)

            on_frac, _ = on_family_energy(current, SAMPLE_RATE, family)
            coherence_values.append(float(on_frac))

            current = current * attenuation
            current = current + coupling * (current ** 2)
            current += rng_local.normal(0, noise_sigma, len(current))

        # Coherence at measurement step
        coherence = coherence_values[measure_at_step]

        # Predictability: average spectral correlation between consecutive steps
        pred_values = []
        for i in range(len(spectra) - 1):
            a = spectra[i]
            b = spectra[i + 1]
            min_len = min(len(a), len(b))
            a, b = a[:min_len], b[:min_len]
            a_c = a - np.mean(a)
            b_c = b - np.mean(b)
            denom = np.sqrt(np.sum(a_c**2) * np.sum(b_c**2))
            corr = float(np.sum(a_c * b_c) / denom) if denom > 0 else 0.0
            pred_values.append(corr)

        predictability = float(np.mean(pred_values))

        results.append({
            "ratio": float(ratio),
            "coherence_at_step_5": float(coherence),
            "predictability": float(predictability),
            "coherence_x_predictability": float(coherence * predictability),
        })

    # Print map
    print(f"\n  {'Ratio':>8s} | {'Coherence':>10s} | {'Predict':>10s} | {'C x P':>10s}")
    print("  " + "-" * 50)
    for entry in results:
        if "status" in entry:
            continue
        r = entry["ratio"]
        idx = results.index(entry)
        near_phi = abs(r - PHI) < 0.015
        near_sqrt2 = abs(r - np.sqrt(2)) < 0.015
        near_1_5 = abs(r - 1.5) < 0.015
        near_octave = abs(r - 2.0) < 0.015
        if idx % 10 == 0 or near_phi or near_sqrt2 or near_1_5 or near_octave:
            marker = (" (phi)" if near_phi else (" (sqrt2)" if near_sqrt2 else
                     (" (1.5)" if near_1_5 else (" (octave)" if near_octave else ""))))
            print(f"  {r:8.4f} | {entry['coherence_at_step_5']:10.4f} | "
                  f"{entry['predictability']:10.4f} | "
                  f"{entry['coherence_x_predictability']:10.4f}{marker}")

    # Find peaks
    valid = [e for e in results if "status" not in e]
    if valid:
        max_coherence = max(valid, key=lambda x: x["coherence_at_step_5"])
        max_predict = max(valid, key=lambda x: x["predictability"])
        max_product = max(valid, key=lambda x: x["coherence_x_predictability"])
        print(f"\n  Peak coherence:       ratio={max_coherence['ratio']:.4f} "
              f"(C={max_coherence['coherence_at_step_5']:.4f})")
        print(f"  Peak predictability:  ratio={max_predict['ratio']:.4f} "
              f"(P={max_predict['predictability']:.4f})")
        print(f"  Peak C×P:             ratio={max_product['ratio']:.4f} "
              f"(C×P={max_product['coherence_x_predictability']:.4f})")

    return {"test": "coherence_predictability", "results": results}


# ══════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════

def main():
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║  HPC-006: PULSED COHERENCE AND DECOHERENCE LANDSCAPE          ║")
    print("║  Outcome-agnostic. Measurements only.                           ║")
    print("╚══════════════════════════════════════════════════════════════════╝")

    start = time.time()
    all_results = []

    all_results.append(test_free_decoherence())
    all_results.append(test_pulsed_reinjection())
    all_results.append(test_coherence_predictability())

    elapsed = time.time() - start

    report_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              '..', 'test_results')
    os.makedirs(report_dir, exist_ok=True)
    timestamp = time.strftime("%Y%m%d_%H%M%S")

    json_path = os.path.join(report_dir, f"HPC-006_pulsed_coherence_{timestamp}.json")
    with open(json_path, "w") as f:
        json.dump({
            "title": "HPC-006: Pulsed Coherence and Decoherence Landscape",
            "design": "OUTCOME-AGNOSTIC. No pass/fail.",
            "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "elapsed_seconds": elapsed,
            "parameters": {
                "fundamental": FUNDAMENTAL,
                "sample_rate": SAMPLE_RATE,
                "seed": SEED,
                "coupling": 0.12,
                "noise_sigma": 0.08,
                "attenuation": 0.95,
                "ratio_sweep": "1.01 to 2.0, 100 points (Test A,C) / 50 points (Test B)",
            },
            "tests": {r["test"]: r for r in all_results},
        }, f, indent=2, default=str)

    print(f"\n{'=' * 70}")
    print(f"  COMPLETE — {elapsed:.1f}s")
    print(f"  JSON: {json_path}")
    print(f"{'=' * 70}")
    return all_results


if __name__ == "__main__":
    main()
