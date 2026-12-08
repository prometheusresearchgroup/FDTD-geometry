"""
HPC-005: Self-Routing Computation and Degradation Structure
============================================================

QUESTIONS:
  A) Does energy propagate up the frequency ladder through medium
     interactions alone (self-routing)?
  B) What is the structure of spectral degradation at each relay stage?
     Does it maintain the ratio's frequency structure (self-similar)?
  C) Is the system's behavior scale-invariant under phi scaling?

ALSO VERIFIES: Does phi^n self-similarity hold mathematically?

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


def get_spectrum(signal, sample_rate):
    """Return (frequencies, power_spectrum) for a signal."""
    n = len(signal)
    fft = np.fft.rfft(signal)
    power = np.abs(fft) ** 2
    freqs = np.fft.rfftfreq(n, d=1.0 / sample_rate)
    return freqs, power


def energy_at_freq(freqs, power, target_freq, tolerance_hz=3.0):
    """Measure total power within tolerance of a target frequency."""
    mask = np.abs(freqs - target_freq) <= tolerance_hz
    return float(np.sum(power[mask]))


def spectral_shape(freqs, power, normalize=True):
    """Return normalized power spectrum for shape comparison."""
    total = np.sum(power)
    if total == 0 or not normalize:
        return power.copy()
    return power / total


def spectral_correlation(shape_a, shape_b):
    """Pearson correlation between two spectral shapes."""
    if len(shape_a) != len(shape_b):
        min_len = min(len(shape_a), len(shape_b))
        shape_a = shape_a[:min_len]
        shape_b = shape_b[:min_len]
    a_centered = shape_a - np.mean(shape_a)
    b_centered = shape_b - np.mean(shape_b)
    denom = np.sqrt(np.sum(a_centered**2) * np.sum(b_centered**2))
    if denom == 0:
        return 0.0
    return float(np.sum(a_centered * b_centered) / denom)


# ══════════════════════════════════════════════════════════════════
# PRELIMINARY: Verify self-similarity of phi^n under scaling
# ══════════════════════════════════════════════════════════════════

def verify_self_similarity():
    """
    Mathematical verification: does multiplying all phi-family
    frequencies by phi^k simply shift indices?

    phi^n * phi^k = phi^(n+k)  — trivially true for geometric sequences.

    But the question is about MIXING PRODUCTS:
    If f_a = f0*phi^n, f_b = f0*phi^(n+1), then:
      f_sum = f0*phi^(n+2)  (closure)
    After scaling by phi: f_a' = f0*phi^(n+1), f_b' = f0*phi^(n+2)
      f_sum' = f0*phi^(n+3) = f_sum * phi  ✓

    Does this hold for NON-ADJACENT mixing products too?
    And does it hold for higher-order products?
    """
    print("\n" + "=" * 70)
    print("  PRELIMINARY: Self-Similarity Verification")
    print("=" * 70)

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        checks = []

        # Test: do mixing products at shifted indices match
        # scaled mixing products at original indices?
        for n in range(-3, 5):
            for m in range(n, n + 4):  # test adjacent and non-adjacent
                f_a = FUNDAMENTAL * (ratio ** n)
                f_b = FUNDAMENTAL * (ratio ** m)
                f_sum = f_a + f_b
                f_diff = abs(f_b - f_a)

                # Shift by 1 index (multiply by ratio)
                f_a_shifted = f_a * ratio
                f_b_shifted = f_b * ratio
                f_sum_shifted = f_a_shifted + f_b_shifted
                f_diff_shifted = abs(f_b_shifted - f_a_shifted)

                # Does shifting inputs by ratio also shift outputs by ratio?
                sum_scales = abs(f_sum_shifted / (f_sum * ratio) - 1.0) < 1e-10 if f_sum > 0 else False
                diff_scales = abs(f_diff_shifted / (f_diff * ratio) - 1.0) < 1e-10 if f_diff > 0 else False

                checks.append({
                    "n": n, "m": m, "gap": m - n,
                    "sum_scales": bool(sum_scales),
                    "diff_scales": bool(diff_scales),
                })

        # This should be TRUE for ALL ratios (it's a property of geometric
        # sequences, not specific to phi). Let's verify.
        all_sum_scale = all(c["sum_scales"] for c in checks)
        all_diff_scale = all(c["diff_scales"] for c in checks if c["gap"] > 0)

        results[name] = {
            "ratio": float(ratio),
            "sum_scaling_holds": all_sum_scale,
            "diff_scaling_holds": all_diff_scale,
            "n_checks": len(checks),
        }

        print(f"  {name:10s}: sum_scales={all_sum_scale} diff_scales={all_diff_scale}")

    # Now test what IS unique to phi: scaling preserves FAMILY MEMBERSHIP
    print("\n  --- Scaling preserves family membership (phi-specific?) ---")
    for name, ratio in CONTROL_RATIOS.items():
        preserved = 0
        total = 0
        for n in range(-3, 5):
            for m in range(n, n + 3):
                f_a = FUNDAMENTAL * (ratio ** n)
                f_b = FUNDAMENTAL * (ratio ** m)
                f_sum = f_a + f_b

                # Is f_sum in the family?
                in_family = False
                for k in range(-10, 20):
                    fk = FUNDAMENTAL * (ratio ** k)
                    if fk > 0 and abs(f_sum / fk - 1.0) < 1e-10:
                        in_family = True
                        break
                total += 1
                if in_family:
                    preserved += 1

        results[name]["family_preservation_rate"] = float(preserved / total) if total > 0 else 0.0
        print(f"  {name:10s}: {preserved}/{total} mixing products stay in family "
              f"({preserved/total:.0%})")

    return {"test": "self_similarity_verification", "results": results}


# ══════════════════════════════════════════════════════════════════
# PART A: Self-Routing — Does energy propagate up the ladder?
# ══════════════════════════════════════════════════════════════════

def test_self_routing():
    """
    Start with energy on channels n and n+1.
    Pass through nonlinear medium.
    Measure energy appearing on channel n+2, n+3, etc.
    """
    print("\n" + "=" * 70)
    print("  PART A: SELF-ROUTING")
    print("=" * 70)

    duration = 0.5  # seconds
    t = np.linspace(0, duration, int(duration * SAMPLE_RATE), endpoint=False)

    coupling_strengths = [0.05, 0.10, 0.20, 0.50]
    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        ratio_results = {}

        for coupling in coupling_strengths:
            # Seed channels: n=0 and n=1
            f0 = FUNDAMENTAL
            f1 = FUNDAMENTAL * ratio
            signal = np.sin(2 * np.pi * f0 * t) + np.sin(2 * np.pi * f1 * t)

            # Apply nonlinear medium
            output = signal + coupling * (signal ** 2) + (coupling ** 2) * (signal ** 3)

            # Measure energy on each family channel
            freqs_fft, power = get_spectrum(output, SAMPLE_RATE)
            total_power = float(np.sum(power))

            channel_energy = {}
            for k in range(-3, 10):
                f_k = FUNDAMENTAL * (ratio ** k)
                if 0 < f_k < SAMPLE_RATE / 2:
                    e = energy_at_freq(freqs_fft, power, f_k)
                    channel_energy[str(k)] = {
                        "freq_hz": float(f_k),
                        "energy": float(e),
                        "fraction": float(e / total_power) if total_power > 0 else 0.0,
                    }

            # How far up the ladder did energy propagate?
            propagation = []
            for k in range(2, 10):
                f_k = FUNDAMENTAL * (ratio ** k)
                if 0 < f_k < SAMPLE_RATE / 2:
                    e = energy_at_freq(freqs_fft, power, f_k)
                    if e / total_power > 0.001:  # above 0.1% of total
                        propagation.append(k)

            ratio_results[str(coupling)] = {
                "channel_energy": channel_energy,
                "propagation_indices": propagation,
                "max_propagation": max(propagation) if propagation else 1,
            }

        results[name] = {"ratio": float(ratio), "couplings": ratio_results}

        # Print summary
        for coup in coupling_strengths:
            data = ratio_results[str(coup)]
            max_p = data["max_propagation"]
            # Show energy on first few target channels
            ch2 = data["channel_energy"].get("2", {}).get("fraction", 0)
            ch3 = data["channel_energy"].get("3", {}).get("fraction", 0)
            ch4 = data["channel_energy"].get("4", {}).get("fraction", 0)
            print(f"  {name:10s} coup={coup}: ch2={ch2:.4f} ch3={ch3:.4f} "
                  f"ch4={ch4:.4f} max_reach={max_p}")

    return {"test": "self_routing", "results": results}


# ══════════════════════════════════════════════════════════════════
# PART B: Degradation Structure
# ══════════════════════════════════════════════════════════════════

def test_degradation_structure():
    """
    Pass signal through multiple relay stages. At each stage, capture
    the full spectrum. Measure whether the degradation pattern
    (off-family energy distribution) is self-similar across stages.
    """
    print("\n" + "=" * 70)
    print("  PART B: DEGRADATION STRUCTURE")
    print("=" * 70)

    duration = 0.5
    t = np.linspace(0, duration, int(duration * SAMPLE_RATE), endpoint=False)
    max_stages = 15
    coupling = 0.15
    noise_sigma = 0.1
    attenuation = 0.92

    rng = np.random.RandomState(SEED)
    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        f0 = FUNDAMENTAL
        f1 = FUNDAMENTAL * ratio
        if f1 >= SAMPLE_RATE / 2:
            results[name] = {"status": "exceeded_nyquist"}
            continue

        signal = np.sin(2 * np.pi * f0 * t) + np.sin(2 * np.pi * f1 * t)

        stage_spectra = []  # normalized spectral shapes at each stage
        stage_data = []
        current = signal.copy()

        for stage in range(max_stages + 1):
            freqs_fft, power = get_spectrum(current, SAMPLE_RATE)
            shape = spectral_shape(freqs_fft, power, normalize=True)
            stage_spectra.append(shape)

            # On-family energy
            family = {k: FUNDAMENTAL * (ratio ** k) for k in range(-5, 15)}
            total_power = float(np.sum(power))
            on_family = 0.0
            for f_target in family.values():
                if 0 < f_target < SAMPLE_RATE / 2:
                    on_family += energy_at_freq(freqs_fft, power, f_target)
            on_frac = on_family / total_power if total_power > 0 else 0.0

            # Off-family energy distribution: how concentrated is it?
            off_mask = np.ones(len(freqs_fft), dtype=bool)
            for f_target in family.values():
                if 0 < f_target < SAMPLE_RATE / 2:
                    off_mask &= (np.abs(freqs_fft - f_target) > 3.0)
            off_power = power[off_mask]
            # Concentration: entropy of off-family distribution (lower = more concentrated)
            if np.sum(off_power) > 0:
                off_norm = off_power / np.sum(off_power)
                off_norm = off_norm[off_norm > 0]
                off_entropy = float(-np.sum(off_norm * np.log(off_norm)))
                max_entropy = float(np.log(len(off_norm))) if len(off_norm) > 0 else 1.0
                normalized_entropy = off_entropy / max_entropy if max_entropy > 0 else 0.0
            else:
                off_entropy = 0.0
                normalized_entropy = 0.0

            # Self-similarity: correlate this stage's shape with previous stages
            correlations = {}
            for prev in range(max(0, stage - 5), stage):
                corr = spectral_correlation(stage_spectra[stage], stage_spectra[prev])
                correlations[f"stage_{prev}"] = corr

            # Adjacent-stage correlation
            if stage > 0:
                adj_corr = spectral_correlation(stage_spectra[stage], stage_spectra[stage - 1])
            else:
                adj_corr = 1.0

            stage_data.append({
                "stage": stage,
                "on_family_frac": float(on_frac),
                "off_family_entropy": float(normalized_entropy),
                "adjacent_stage_correlation": float(adj_corr),
                "stage_correlations": correlations,
            })

            # Apply relay: attenuation + nonlinearity + noise
            current = current * attenuation
            current = current + coupling * (current ** 2)
            current += rng.normal(0, noise_sigma, len(current))

        results[name] = {
            "ratio": float(ratio),
            "stages": stage_data,
        }

        # Print summary
        for entry in stage_data:
            s = entry["stage"]
            if s in [0, 1, 2, 5, 10, 15]:
                print(f"  {name:10s} stage={s:2d}: on_family={entry['on_family_frac']:.4f} "
                      f"off_entropy={entry['off_family_entropy']:.4f} "
                      f"adj_corr={entry['adjacent_stage_correlation']:.4f}")

    return {"test": "degradation_structure", "results": results}


# ══════════════════════════════════════════════════════════════════
# PART C: Scale Invariance
# ══════════════════════════════════════════════════════════════════

def test_scale_invariance():
    """
    Run the full relay pipeline at two different fundamentals:
    f0 = 440 Hz and f0' = 440 * ratio Hz (shifted by one index).
    Compare the degradation patterns. Are they identical after shift?
    """
    print("\n" + "=" * 70)
    print("  PART C: SCALE INVARIANCE")
    print("=" * 70)

    duration = 0.5
    max_stages = 10
    coupling = 0.15
    noise_sigma = 0.1
    attenuation = 0.92

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        fundamentals = [FUNDAMENTAL, FUNDAMENTAL * ratio]
        fund_results = {}

        for fund in fundamentals:
            f0 = fund
            f1 = fund * ratio
            if f1 >= SAMPLE_RATE / 2:
                fund_results[str(fund)] = {"status": "exceeded_nyquist"}
                continue

            rng = np.random.RandomState(SEED)  # reset for fair comparison
            t = np.linspace(0, duration, int(duration * SAMPLE_RATE), endpoint=False)
            signal = np.sin(2 * np.pi * f0 * t) + np.sin(2 * np.pi * f1 * t)
            current = signal.copy()

            stage_on_family = []
            for stage in range(max_stages + 1):
                freqs_fft, power = get_spectrum(current, SAMPLE_RATE)
                family = {k: fund * (ratio ** k) for k in range(-5, 15)}
                total = float(np.sum(power))
                on = 0.0
                for f_target in family.values():
                    if 0 < f_target < SAMPLE_RATE / 2:
                        on += energy_at_freq(freqs_fft, power, f_target)
                stage_on_family.append(float(on / total) if total > 0 else 0.0)

                current = current * attenuation
                current = current + coupling * (current ** 2)
                current += rng.normal(0, noise_sigma, len(current))

            fund_results[f"{fund:.1f}"] = {
                "fundamental": float(fund),
                "on_family_per_stage": stage_on_family,
            }

        # Compare the two fundamentals
        keys = list(fund_results.keys())
        if len(keys) == 2 and "status" not in fund_results[keys[0]] and "status" not in fund_results[keys[1]]:
            seq_a = np.array(fund_results[keys[0]]["on_family_per_stage"])
            seq_b = np.array(fund_results[keys[1]]["on_family_per_stage"])
            # Correlation of on-family trajectories
            corr = float(np.corrcoef(seq_a, seq_b)[0, 1])
            max_diff = float(np.max(np.abs(seq_a - seq_b)))
            mean_diff = float(np.mean(np.abs(seq_a - seq_b)))
        else:
            corr = None
            max_diff = None
            mean_diff = None

        results[name] = {
            "ratio": float(ratio),
            "fundamentals": fund_results,
            "trajectory_correlation": corr,
            "max_difference": max_diff,
            "mean_difference": mean_diff,
        }

        corr_str = f"{corr:.6f}" if corr is not None else "N/A"
        diff_str = f"{mean_diff:.6f}" if mean_diff is not None else "N/A"
        print(f"  {name:10s}: trajectory_corr={corr_str} mean_diff={diff_str}")

    return {"test": "scale_invariance", "results": results}


# ══════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════

def main():
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║  HPC-005: SELF-ROUTING AND DEGRADATION STRUCTURE               ║")
    print("║  Outcome-agnostic. Measurements only.                           ║")
    print("╚══════════════════════════════════════════════════════════════════╝")

    start = time.time()
    all_results = []

    all_results.append(verify_self_similarity())
    all_results.append(test_self_routing())
    all_results.append(test_degradation_structure())
    all_results.append(test_scale_invariance())

    elapsed = time.time() - start

    report_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              '..', 'test_results')
    os.makedirs(report_dir, exist_ok=True)
    timestamp = time.strftime("%Y%m%d_%H%M%S")

    json_path = os.path.join(report_dir, f"HPC-005_self_routing_{timestamp}.json")
    with open(json_path, "w") as f:
        json.dump({
            "title": "HPC-005: Self-Routing and Degradation Structure",
            "design": "OUTCOME-AGNOSTIC. No pass/fail.",
            "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "elapsed_seconds": elapsed,
            "tests": {r["test"]: r for r in all_results},
        }, f, indent=2, default=str)

    print(f"\n{'=' * 70}")
    print(f"  COMPLETE — {elapsed:.1f}s")
    print(f"  JSON: {json_path}")
    print(f"{'=' * 70}")
    return all_results


if __name__ == "__main__":
    main()
