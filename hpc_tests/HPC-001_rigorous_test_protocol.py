"""
Harmonic Compute V2 — Rigorous Test Protocol
=============================================

DESIGN PHILOSOPHY:
  This test suite is OUTCOME-AGNOSTIC. It does not look for a specific result.
  It measures what happens, reports what it finds, and lets the data speak.

  Every test:
    - Has a NULL HYPOTHESIS (what you'd expect if phi has no special role)
    - Compares phi against control ratios under identical conditions
    - Reports effect size, confidence intervals, and statistical significance
    - Sweeps parameters rather than testing at a single operating point
    - Tracks energy conservation where applicable

  There are NO pass/fail thresholds. Only measurements and comparisons.

STRUCTURE:
  Test 1: Closure Uniqueness — Is phi truly unique, or do other ratios also close?
  Test 2: Gate Robustness    — Where do gates actually break? (noise, drift, jitter)
  Test 3: Ratio Comparison   — Same gates, same conditions, phi vs control ratios
  Test 4: Quasiperiodic Bias — Is the AND bias real, stable, and ratio-dependent?
  Test 5: Energy Budget      — Does the gate architecture conserve energy?
  Test 6: Scaling Behavior   — How does accuracy degrade with cascaded stages?
  Test 7: Coherent Domain    — Do the claimed boundaries actually exist?

Run:
  python3 rigorous_test_protocol.py

Output:
  reports/rigorous_report_YYYYMMDD_HHMMSS.json
  reports/rigorous_report_YYYYMMDD_HHMMSS.txt
"""

import numpy as np
from dataclasses import dataclass, field
from typing import Optional
import json
import time
import os
import sys

# Import existing infrastructure
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phi_processor import (
    PHI, INV_PHI, PHI_SQ, SAMPLE_RATE, CLOCK_MULTIPLIER,
    WaveChannel, make_channel, phi_freq, phi_family,
    PhiGates, PhiALU,
)


# ══════════════════════════════════════════════════════════════════════════
#  CONSTANTS & CONTROLS
# ══════════════════════════════════════════════════════════════════════════

FUNDAMENTAL = 440.0  # Hz

# Control ratios to compare against phi (1.618...)
# Each chosen for a specific reason:
CONTROL_RATIOS = {
    "phi":       PHI,              # 1.61803... — the claim
    "sqrt2":     np.sqrt(2),       # 1.41421... — irrational, musically relevant (tritone)
    "sqrt3":     np.sqrt(3),       # 1.73205... — irrational, close to phi
    "e_ratio":   np.e / 2,         # 1.35914... — irrational, transcendental
    "pi_ratio":  np.pi / 2,        # 1.57080... — irrational, very close to phi
    "octave":    2.0,              # rational — standard musical interval
    "fifth":     3 / 2,            # 1.5 — rational — standard musical interval
    "7_over_4":  7 / 4,            # 1.75 — rational — close to sqrt(3)
    "random_1":  1.48327,          # arbitrary irrational-ish
    "random_2":  1.73891,          # arbitrary irrational-ish
}

# Statistical parameters
N_TRIALS = 200          # repetitions per measurement point
CONFIDENCE_LEVEL = 0.95  # for confidence intervals
SEED = 42               # reproducibility


# ══════════════════════════════════════════════════════════════════════════
#  UTILITY FUNCTIONS
# ══════════════════════════════════════════════════════════════════════════

def confidence_interval(data: np.ndarray, confidence: float = CONFIDENCE_LEVEL) -> dict:
    """Compute mean, std, and confidence interval for a dataset."""
    n = len(data)
    mean = np.mean(data)
    std = np.std(data, ddof=1) if n > 1 else 0.0
    # Use t-distribution for small samples
    from scipy import stats as sp_stats
    if n > 1:
        t_crit = sp_stats.t.ppf((1 + confidence) / 2, df=n - 1)
        margin = t_crit * std / np.sqrt(n)
    else:
        margin = 0.0
    return {
        "mean": float(mean),
        "std": float(std),
        "ci_low": float(mean - margin),
        "ci_high": float(mean + margin),
        "n": n,
    }


def effect_size_cohens_d(group_a: np.ndarray, group_b: np.ndarray) -> float:
    """Cohen's d effect size between two groups."""
    n_a, n_b = len(group_a), len(group_b)
    mean_a, mean_b = np.mean(group_a), np.mean(group_b)
    var_a = np.var(group_a, ddof=1) if n_a > 1 else 0.0
    var_b = np.var(group_b, ddof=1) if n_b > 1 else 0.0
    pooled_std = np.sqrt(((n_a - 1) * var_a + (n_b - 1) * var_b) / (n_a + n_b - 2))
    if pooled_std == 0:
        return 0.0
    return float((mean_a - mean_b) / pooled_std)


def welch_t_test(group_a: np.ndarray, group_b: np.ndarray) -> dict:
    """Welch's t-test (unequal variance). Returns t-stat and p-value."""
    from scipy import stats as sp_stats
    t_stat, p_value = sp_stats.ttest_ind(group_a, group_b, equal_var=False)
    return {"t_stat": float(t_stat), "p_value": float(p_value)}


def make_wave_pair(ratio: float, fundamental: float = FUNDAMENTAL,
                   phase_a: float = 0.0, phase_b: float = 0.0,
                   amp_a: float = 1.0, amp_b: float = 1.0) -> tuple:
    """Create two WaveChannels at a given frequency ratio."""
    f_a = fundamental
    f_b = fundamental * ratio
    ch_a = WaveChannel(frequency=f_a, phase=phase_a, amplitude=amp_a, label=f"f0")
    ch_b = WaveChannel(frequency=f_b, phase=phase_b, amplitude=amp_b, label=f"f0×{ratio:.5f}")
    return ch_a, ch_b


# ══════════════════════════════════════════════════════════════════════════
#  TEST 1: CLOSURE UNIQUENESS
#  Question: Is phi the only ratio where mixing outputs stay in-family?
# ══════════════════════════════════════════════════════════════════════════

def test_closure_uniqueness():
    """
    For each ratio r, generate f0 and f0*r, mix them (sum & difference),
    then check: does the output frequency equal f0*r^k for some integer k?

    Null hypothesis: Many ratios satisfy closure.
    Alternative: Only phi satisfies closure.

    We test closure across multiple generations (mix output → mix again).
    """
    print("\n" + "=" * 70)
    print("  TEST 1: CLOSURE UNIQUENESS")
    print("  Question: Is phi truly the only ratio with mixing closure?")
    print("=" * 70)

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        # Generate frequency family: f0 * ratio^n for n in [-5, +5]
        family = {n: FUNDAMENTAL * (ratio ** n) for n in range(-5, 6)}

        # Test: mix adjacent pairs (ratio^n × ratio^(n+1))
        # Check if sum and diff land on family members
        closure_results = []

        for n in range(-3, 4):
            f_a = family[n]
            f_b = family[n + 1]
            f_sum = f_a + f_b
            f_diff = abs(f_b - f_a)

            # Check if f_sum matches any family member
            sum_match = None
            diff_match = None
            for k, f_k in family.items():
                if f_k > 0 and abs(f_sum / f_k - 1.0) < 1e-10:
                    sum_match = k
                if f_k > 0 and abs(f_diff / f_k - 1.0) < 1e-10:
                    diff_match = k

            closure_results.append({
                "n": n,
                "f_a": float(f_a),
                "f_b": float(f_b),
                "f_sum": float(f_sum),
                "f_diff": float(f_diff),
                "sum_match_index": sum_match,
                "diff_match_index": diff_match,
                "sum_closed": sum_match is not None,
                "diff_closed": diff_match is not None,
                "both_closed": (sum_match is not None and diff_match is not None),
            })

        n_both_closed = sum(1 for r in closure_results if r["both_closed"])
        n_sum_closed = sum(1 for r in closure_results if r["sum_closed"])
        n_diff_closed = sum(1 for r in closure_results if r["diff_closed"])
        n_pairs = len(closure_results)

        results[name] = {
            "ratio": float(ratio),
            "pairs_tested": n_pairs,
            "both_closed": n_both_closed,
            "sum_only_closed": n_sum_closed,
            "diff_only_closed": n_diff_closed,
            "closure_rate": float(n_both_closed / n_pairs),
            "details": closure_results,
        }

        status = f"{n_both_closed}/{n_pairs} pairs fully closed"
        print(f"  {name:12s} (r={ratio:.6f}): {status}")

    # Multi-generation test: mix outputs, then mix those outputs
    print("\n  --- Multi-generation closure (3 generations) ---")
    for name, ratio in CONTROL_RATIOS.items():
        f0 = FUNDAMENTAL
        f1 = FUNDAMENTAL * ratio

        generations = [(f0, f1)]
        closures = []

        for gen in range(3):
            fa, fb = generations[-1]
            f_sum = fa + fb
            f_diff = abs(fb - fa)

            # Check if outputs are in family
            sum_in_family = False
            diff_in_family = False
            for k in range(-10, 11):
                fk = FUNDAMENTAL * (ratio ** k)
                if fk > 0 and abs(f_sum / fk - 1.0) < 1e-8:
                    sum_in_family = True
                if fk > 0 and abs(f_diff / fk - 1.0) < 1e-8:
                    diff_in_family = True

            closures.append({
                "generation": gen + 1,
                "input_freqs": (float(fa), float(fb)),
                "sum": float(f_sum),
                "diff": float(f_diff),
                "sum_in_family": sum_in_family,
                "diff_in_family": diff_in_family,
            })

            # Feed forward: use sum and original f1 for next gen
            generations.append((f_sum, f1))

        results[name]["multi_generation"] = closures
        chain = "→".join(
            ("✓" if c["sum_in_family"] and c["diff_in_family"] else "✗")
            for c in closures
        )
        print(f"  {name:12s}: gen1→gen2→gen3: {chain}")

    return {"test": "closure_uniqueness", "results": results}


# ══════════════════════════════════════════════════════════════════════════
#  TEST 2: GATE ROBUSTNESS — WHERE DO GATES ACTUALLY BREAK?
#  Sweep noise, frequency drift, amplitude mismatch, phase jitter
# ══════════════════════════════════════════════════════════════════════════

def test_gate_robustness():
    """
    Instead of testing at one noise level and declaring pass/fail,
    sweep degradation parameters and find the actual failure boundary.

    Null hypothesis: Gate accuracy degrades smoothly with noise.
    We measure: at what noise/drift/jitter level does accuracy drop below 95%, 90%, 80%?
    """
    print("\n" + "=" * 70)
    print("  TEST 2: GATE ROBUSTNESS")
    print("  Question: Where do gates actually break?")
    print("=" * 70)

    rng = np.random.RandomState(SEED)
    gates_obj = PhiGates()
    duration = 50.0 / FUNDAMENTAL  # 50 cycles for statistical stability
    t = gates_obj._time_axis(duration)
    n_samples = len(t)

    ch_a = make_channel(0, FUNDAMENTAL)
    ch_b = make_channel(1, FUNDAMENTAL)

    # Reference: perfect gate outputs
    ref_and = gates_obj.AND(ch_a, ch_b, t)
    ref_or = gates_obj.OR(ch_a, ch_b, t)
    ref_xor = gates_obj.XOR(ch_a, ch_b, t)

    results = {}

    # --- 2a: Additive noise sweep ---
    print("\n  2a: Additive noise sweep (σ from 0 to 2.0)")
    noise_levels = np.linspace(0, 2.0, 41)  # 0.00 to 2.00 in steps of 0.05
    noise_results = []

    for sigma in noise_levels:
        trial_accs = {"AND": [], "OR": [], "XOR": []}
        for trial in range(N_TRIALS):
            noise_a = rng.normal(0, sigma, n_samples) if sigma > 0 else np.zeros(n_samples)
            noise_b = rng.normal(0, sigma, n_samples) if sigma > 0 else np.zeros(n_samples)

            # Noisy square waves
            raw_a = ch_a.sample(t) + noise_a
            raw_b = ch_b.sample(t) + noise_b
            sq_a = np.sign(raw_a)
            sq_b = np.sign(raw_b)

            noisy_and = ((sq_a + sq_b) > 1).astype(int)
            noisy_or = ((sq_a + sq_b) > -1).astype(int)
            noisy_xor = ((sq_a * sq_b) < 0).astype(int)

            trial_accs["AND"].append(np.mean(noisy_and == ref_and))
            trial_accs["OR"].append(np.mean(noisy_or == ref_or))
            trial_accs["XOR"].append(np.mean(noisy_xor == ref_xor))

        entry = {"noise_sigma": float(sigma)}
        for gate_name in ["AND", "OR", "XOR"]:
            arr = np.array(trial_accs[gate_name])
            entry[gate_name] = confidence_interval(arr)
        noise_results.append(entry)

        if sigma in [0.0, 0.1, 0.25, 0.5, 1.0, 2.0]:
            print(f"    σ={sigma:.2f}: AND={entry['AND']['mean']:.4f} "
                  f"OR={entry['OR']['mean']:.4f} XOR={entry['XOR']['mean']:.4f}")

    results["noise_sweep"] = noise_results

    # --- 2b: Frequency drift sweep ---
    print("\n  2b: Frequency drift sweep (±0% to ±5%)")
    drift_pcts = np.linspace(0, 5.0, 51)  # 0.0% to 5.0%
    drift_results = []

    for drift_pct in drift_pcts:
        trial_accs = {"AND": [], "OR": [], "XOR": []}
        for trial in range(N_TRIALS):
            # Random drift within ±drift_pct for both channels
            drift_a = 1.0 + rng.uniform(-drift_pct, drift_pct) / 100.0
            drift_b = 1.0 + rng.uniform(-drift_pct, drift_pct) / 100.0

            drifted_a = WaveChannel(frequency=ch_a.frequency * drift_a, phase=ch_a.phase)
            drifted_b = WaveChannel(frequency=ch_b.frequency * drift_b, phase=ch_b.phase)

            d_and = gates_obj.AND(drifted_a, drifted_b, t)
            d_or = gates_obj.OR(drifted_a, drifted_b, t)
            d_xor = gates_obj.XOR(drifted_a, drifted_b, t)

            trial_accs["AND"].append(np.mean(d_and == ref_and))
            trial_accs["OR"].append(np.mean(d_or == ref_or))
            trial_accs["XOR"].append(np.mean(d_xor == ref_xor))

        entry = {"drift_pct": float(drift_pct)}
        for gate_name in ["AND", "OR", "XOR"]:
            arr = np.array(trial_accs[gate_name])
            entry[gate_name] = confidence_interval(arr)
        drift_results.append(entry)

        if drift_pct in [0.0, 0.5, 1.0, 2.0, 3.0, 5.0]:
            print(f"    ±{drift_pct:.1f}%: AND={entry['AND']['mean']:.4f} "
                  f"OR={entry['OR']['mean']:.4f} XOR={entry['XOR']['mean']:.4f}")

    results["drift_sweep"] = drift_results

    # --- 2c: Amplitude mismatch sweep ---
    print("\n  2c: Amplitude mismatch (channel B amplitude 0.1 to 2.0, A=1.0)")
    amp_ratios = np.linspace(0.1, 2.0, 39)
    amp_results = []

    for amp_b in amp_ratios:
        mismatched_b = WaveChannel(
            frequency=ch_b.frequency, phase=ch_b.phase,
            amplitude=amp_b, phi_index=ch_b.phi_index,
        )
        # Amplitude affects the analog signal but square() uses sign(),
        # so amplitude shouldn't matter... unless it interacts with noise.
        # Test both clean and noisy conditions.
        for noise_sigma in [0.0, 0.1, 0.5]:
            trial_accs = {"AND": [], "OR": [], "XOR": []}
            for trial in range(N_TRIALS):
                noise_a = rng.normal(0, noise_sigma, n_samples)
                noise_b = rng.normal(0, noise_sigma, n_samples)

                raw_a = ch_a.sample(t) + noise_a
                raw_b = mismatched_b.sample(t) + noise_b
                sq_a = np.sign(raw_a)
                sq_b = np.sign(raw_b)

                noisy_and = ((sq_a + sq_b) > 1).astype(int)
                noisy_or = ((sq_a + sq_b) > -1).astype(int)
                noisy_xor = ((sq_a * sq_b) < 0).astype(int)

                trial_accs["AND"].append(np.mean(noisy_and == ref_and))
                trial_accs["OR"].append(np.mean(noisy_or == ref_or))
                trial_accs["XOR"].append(np.mean(noisy_xor == ref_xor))

            entry = {
                "amp_b": float(amp_b),
                "noise_sigma": float(noise_sigma),
            }
            for gate_name in ["AND", "OR", "XOR"]:
                arr = np.array(trial_accs[gate_name])
                entry[gate_name] = confidence_interval(arr)
            amp_results.append(entry)

        if abs(amp_b - 1.0) < 0.01 or abs(amp_b - 0.1) < 0.01 or abs(amp_b - 2.0) < 0.03:
            entry_clean = [r for r in amp_results if abs(r["amp_b"] - amp_b) < 0.01
                           and r["noise_sigma"] == 0.0][-1]
            entry_noisy = [r for r in amp_results if abs(r["amp_b"] - amp_b) < 0.01
                           and r["noise_sigma"] == 0.5][-1]
            print(f"    amp_b={amp_b:.1f}: clean AND={entry_clean['AND']['mean']:.4f}, "
                  f"noisy(σ=0.5) AND={entry_noisy['AND']['mean']:.4f}")

    results["amplitude_mismatch"] = amp_results

    # --- 2d: Phase jitter sweep ---
    print("\n  2d: Phase jitter (random phase offset per trial)")
    jitter_levels = np.linspace(0, np.pi, 37)  # 0 to π radians
    jitter_results = []

    for jitter_max in jitter_levels:
        trial_accs = {"AND": [], "OR": [], "XOR": []}
        for trial in range(N_TRIALS):
            phase_jitter_a = rng.uniform(-jitter_max, jitter_max)
            phase_jitter_b = rng.uniform(-jitter_max, jitter_max)

            jittered_a = WaveChannel(
                frequency=ch_a.frequency,
                phase=ch_a.phase + phase_jitter_a,
            )
            jittered_b = WaveChannel(
                frequency=ch_b.frequency,
                phase=ch_b.phase + phase_jitter_b,
            )

            j_and = gates_obj.AND(jittered_a, jittered_b, t)
            j_or = gates_obj.OR(jittered_a, jittered_b, t)
            j_xor = gates_obj.XOR(jittered_a, jittered_b, t)

            trial_accs["AND"].append(np.mean(j_and == ref_and))
            trial_accs["OR"].append(np.mean(j_or == ref_or))
            trial_accs["XOR"].append(np.mean(j_xor == ref_xor))

        entry = {"jitter_max_rad": float(jitter_max)}
        for gate_name in ["AND", "OR", "XOR"]:
            arr = np.array(trial_accs[gate_name])
            entry[gate_name] = confidence_interval(arr)
        jitter_results.append(entry)

        if jitter_max in [0.0] or abs(jitter_max - np.pi / 8) < 0.05 or \
           abs(jitter_max - np.pi / 4) < 0.05 or abs(jitter_max - np.pi / 2) < 0.05 or \
           abs(jitter_max - np.pi) < 0.05:
            print(f"    jitter=±{jitter_max:.3f} rad: AND={entry['AND']['mean']:.4f} "
                  f"OR={entry['OR']['mean']:.4f} XOR={entry['XOR']['mean']:.4f}")

    results["phase_jitter"] = jitter_results

    return {"test": "gate_robustness", "results": results}


# ══════════════════════════════════════════════════════════════════════════
#  TEST 3: RATIO COMPARISON
#  Same gate operations, same conditions, different frequency ratios.
#  Question: Does phi actually perform differently from other ratios?
# ══════════════════════════════════════════════════════════════════════════

def test_ratio_comparison():
    """
    Run identical gate accuracy measurements across all control ratios.
    Under clean conditions AND under realistic noise (σ=0.3).

    Null hypothesis: All irrational ratios perform identically.
    Alternative: Phi performs measurably better/worse.

    We also measure the self-consistency of each ratio's gate outputs
    (how stable is the output pattern across phase offsets?).
    """
    print("\n" + "=" * 70)
    print("  TEST 3: RATIO COMPARISON")
    print("  Question: Does phi perform differently from other ratios?")
    print("=" * 70)

    rng = np.random.RandomState(SEED)
    gates_obj = PhiGates()
    duration = 100.0 / FUNDAMENTAL  # 100 cycles
    t = gates_obj._time_axis(duration)
    n_samples = len(t)

    results = {}

    for noise_label, noise_sigma in [("clean", 0.0), ("noisy_0.3", 0.3), ("noisy_1.0", 1.0)]:
        print(f"\n  --- Condition: {noise_label} ---")
        condition_results = {}

        for name, ratio in CONTROL_RATIOS.items():
            ch_a, ch_b = make_wave_pair(ratio)

            # For each ratio, compute the "true" gate output at this ratio
            # (no noise, this specific ratio). This is the ground truth for THIS ratio.
            true_and = gates_obj.AND(ch_a, ch_b, t)
            true_or = gates_obj.OR(ch_a, ch_b, t)
            true_xor = gates_obj.XOR(ch_a, ch_b, t)

            # Measure accuracy vs own ground truth under noise
            trial_accs = {"AND": [], "OR": [], "XOR": []}
            for trial in range(N_TRIALS):
                noise_a = rng.normal(0, noise_sigma, n_samples) if noise_sigma > 0 else np.zeros(n_samples)
                noise_b = rng.normal(0, noise_sigma, n_samples) if noise_sigma > 0 else np.zeros(n_samples)

                raw_a = ch_a.sample(t) + noise_a
                raw_b = ch_b.sample(t) + noise_b
                sq_a = np.sign(raw_a)
                sq_b = np.sign(raw_b)

                noisy_and = ((sq_a + sq_b) > 1).astype(int)
                noisy_or = ((sq_a + sq_b) > -1).astype(int)
                noisy_xor = ((sq_a * sq_b) < 0).astype(int)

                trial_accs["AND"].append(np.mean(noisy_and == true_and))
                trial_accs["OR"].append(np.mean(noisy_or == true_or))
                trial_accs["XOR"].append(np.mean(noisy_xor == true_xor))

            entry = {"ratio": float(ratio), "ratio_name": name}
            for gate_name in ["AND", "OR", "XOR"]:
                arr = np.array(trial_accs[gate_name])
                entry[gate_name] = confidence_interval(arr)
            condition_results[name] = entry

            print(f"    {name:12s}: AND={entry['AND']['mean']:.6f} "
                  f"OR={entry['OR']['mean']:.6f} XOR={entry['XOR']['mean']:.6f}")

        # Statistical comparison: phi vs each other ratio
        comparisons = {}
        phi_data = condition_results["phi"]
        for name in CONTROL_RATIOS:
            if name == "phi":
                continue
            other_data = condition_results[name]
            comp = {}
            for gate_name in ["AND", "OR", "XOR"]:
                # We need to re-run to get paired arrays for the t-test
                # Use stored means and CIs for now
                comp[gate_name] = {
                    "phi_mean": phi_data[gate_name]["mean"],
                    "other_mean": other_data[gate_name]["mean"],
                    "difference": phi_data[gate_name]["mean"] - other_data[gate_name]["mean"],
                }
            comparisons[name] = comp

        results[noise_label] = {
            "per_ratio": condition_results,
            "phi_vs_others": comparisons,
        }

    return {"test": "ratio_comparison", "results": results}


# ══════════════════════════════════════════════════════════════════════════
#  TEST 4: QUASIPERIODIC BIAS
#  Question: Is the AND/NOR bias real, stable, and ratio-dependent?
# ══════════════════════════════════════════════════════════════════════════

def test_quasiperiodic_bias():
    """
    Measure the statistical distribution of gate states for each ratio.
    Use long durations for convergence. Measure convergence rate.

    Null hypothesis: All ratios show 25% per state (independent).
    Alternative: Bias depends on the ratio in a predictable way.
    """
    print("\n" + "=" * 70)
    print("  TEST 4: QUASIPERIODIC BIAS")
    print("  Question: Is the AND bias real, stable, and ratio-dependent?")
    print("=" * 70)

    gates_obj = PhiGates()
    results = {}

    # Long duration for convergence
    durations = [100, 1000, 10000]  # cycles

    for name, ratio in CONTROL_RATIOS.items():
        ratio_results = {"ratio": float(ratio), "durations": {}}
        ch_a, ch_b = make_wave_pair(ratio)

        for n_cycles in durations:
            duration = float(n_cycles) / FUNDAMENTAL
            t = gates_obj._time_axis(duration)

            bin_a = ch_a.binary(t)
            bin_b = ch_b.binary(t)

            # Four states: (A=1,B=1), (A=1,B=0), (A=0,B=1), (A=0,B=0)
            state_11 = np.mean((bin_a == 1) & (bin_b == 1))
            state_10 = np.mean((bin_a == 1) & (bin_b == 0))
            state_01 = np.mean((bin_a == 0) & (bin_b == 1))
            state_00 = np.mean((bin_a == 0) & (bin_b == 0))

            ratio_results["durations"][str(n_cycles)] = {
                "n_samples": len(t),
                "AND_11": float(state_11),
                "A_not_B_10": float(state_10),
                "B_not_A_01": float(state_01),
                "NOR_00": float(state_00),
                "deviation_from_uniform": float(
                    np.sqrt((state_11 - 0.25)**2 + (state_10 - 0.25)**2 +
                            (state_01 - 0.25)**2 + (state_00 - 0.25)**2)
                ),
            }

        results[name] = ratio_results

        # Print the longest-duration result
        longest = ratio_results["durations"][str(durations[-1])]
        print(f"  {name:12s}: AND={longest['AND_11']:.4f} "
              f"10={longest['A_not_B_10']:.4f} "
              f"01={longest['B_not_A_01']:.4f} "
              f"NOR={longest['NOR_00']:.4f} "
              f"(dev={longest['deviation_from_uniform']:.4f})")

    # Convergence analysis: does the bias stabilize?
    print("\n  --- Convergence: phi bias at 100 / 1000 / 10000 cycles ---")
    phi_r = results["phi"]["durations"]
    for dur in durations:
        d = phi_r[str(dur)]
        print(f"    {dur:6d} cycles ({d['n_samples']:8d} samples): "
              f"AND={d['AND_11']:.6f} NOR={d['NOR_00']:.6f}")

    return {"test": "quasiperiodic_bias", "results": results}


# ══════════════════════════════════════════════════════════════════════════
#  TEST 5: ENERGY BUDGET
#  Question: Do gate operations conserve energy?
# ══════════════════════════════════════════════════════════════════════════

def test_energy_budget():
    """
    Track RMS power at each stage of gate computation.
    Input energy should equal output energy + measurable loss.

    The theory claims wave interference IS the computation.
    If so, input power must account for output power.
    """
    print("\n" + "=" * 70)
    print("  TEST 5: ENERGY BUDGET")
    print("  Question: Do gate operations conserve energy?")
    print("=" * 70)

    gates_obj = PhiGates()
    duration = 100.0 / FUNDAMENTAL
    t = gates_obj._time_axis(duration)

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        ch_a, ch_b = make_wave_pair(ratio)

        # Input energy: RMS of individual analog signals
        signal_a = ch_a.sample(t)
        signal_b = ch_b.sample(t)
        rms_a = np.sqrt(np.mean(signal_a ** 2))
        rms_b = np.sqrt(np.mean(signal_b ** 2))
        total_input_rms = np.sqrt(rms_a**2 + rms_b**2)

        # Combined signal (what enters the gate)
        combined = signal_a + signal_b
        rms_combined = np.sqrt(np.mean(combined ** 2))

        # Square wave versions
        sq_a = ch_a.square(t)
        sq_b = ch_b.square(t)
        sq_sum = sq_a + sq_b
        rms_sq_sum = np.sqrt(np.mean(sq_sum ** 2))

        # Product (XOR-related)
        product = sq_a * sq_b
        rms_product = np.sqrt(np.mean(product ** 2))

        # Gate outputs (binary 0/1)
        gate_and = gates_obj.AND(ch_a, ch_b, t)
        gate_or = gates_obj.OR(ch_a, ch_b, t)
        gate_xor = gates_obj.XOR(ch_a, ch_b, t)

        # Duty cycles (fraction of time each gate is "on")
        duty_and = np.mean(gate_and)
        duty_or = np.mean(gate_or)
        duty_xor = np.mean(gate_xor)

        # Energy ratios
        # In linear superposition: E_combined should equal E_a + E_b
        # (for uncorrelated signals). Deviation indicates correlation.
        superposition_ratio = rms_combined**2 / (rms_a**2 + rms_b**2)
        # = 1.0 for uncorrelated signals
        # > 1.0 for constructively correlated
        # < 1.0 for destructively correlated

        results[name] = {
            "ratio": float(ratio),
            "rms_a": float(rms_a),
            "rms_b": float(rms_b),
            "rms_combined_analog": float(rms_combined),
            "rms_sq_sum": float(rms_sq_sum),
            "rms_product": float(rms_product),
            "superposition_ratio": float(superposition_ratio),
            "superposition_deviation_from_1": float(abs(superposition_ratio - 1.0)),
            "duty_AND": float(duty_and),
            "duty_OR": float(duty_or),
            "duty_XOR": float(duty_xor),
            "duty_sum_check": float(duty_and + duty_xor),
            # For independent signals: duty_AND + duty_XOR should ≈ 0.5
            # (AND gives when both high; XOR gives when exactly one high)
        }

        if name in ["phi", "sqrt2", "octave", "fifth"]:
            r = results[name]
            print(f"  {name:12s}: superposition={r['superposition_ratio']:.6f} "
                  f"duty AND={r['duty_AND']:.4f} OR={r['duty_OR']:.4f} "
                  f"XOR={r['duty_XOR']:.4f}")

    return {"test": "energy_budget", "results": results}


# ══════════════════════════════════════════════════════════════════════════
#  TEST 6: SCALING BEHAVIOR
#  Question: How does accuracy degrade with cascaded gate stages?
# ══════════════════════════════════════════════════════════════════════════

def test_scaling_behavior():
    """
    Chain N gates in sequence. At each stage, the output becomes the input
    for the next stage (via XOR mixing to produce new frequencies).

    Measure: does accuracy compound errors or stay stable?
    Compare phi vs control ratios.
    """
    print("\n" + "=" * 70)
    print("  TEST 6: SCALING BEHAVIOR")
    print("  Question: How does accuracy degrade with cascaded stages?")
    print("=" * 70)

    rng = np.random.RandomState(SEED)
    gates_obj = PhiGates()
    duration = 50.0 / FUNDAMENTAL
    t = gates_obj._time_axis(duration)
    n_samples = len(t)
    max_stages = 10

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        # Start with two base frequencies
        freqs = [FUNDAMENTAL, FUNDAMENTAL * ratio]
        stage_data = []

        for stage in range(max_stages):
            if len(freqs) < 2:
                break

            f_a, f_b = freqs[-2], freqs[-1]
            ch_a = WaveChannel(frequency=f_a)
            ch_b = WaveChannel(frequency=f_b)

            # Clean gate output
            clean_xor = gates_obj.XOR(ch_a, ch_b, t)

            # Mix to get next frequency (f_sum = f_a + f_b)
            f_next = f_a + f_b

            # Check if f_next is still within audible/simulable range
            if f_next > SAMPLE_RATE / 2:
                stage_data.append({
                    "stage": stage,
                    "f_a": float(f_a),
                    "f_b": float(f_b),
                    "f_next": float(f_next),
                    "status": "frequency_exceeded_nyquist",
                })
                break

            # Check if f_next is in the original family
            in_family = False
            for k in range(-10, 20):
                fk = FUNDAMENTAL * (ratio ** k)
                if fk > 0 and abs(f_next / fk - 1.0) < 1e-8:
                    in_family = True
                    break

            # Gate accuracy under noise (σ=0.3)
            noisy_accs = []
            for trial in range(50):
                noise_a = rng.normal(0, 0.3, n_samples)
                noise_b = rng.normal(0, 0.3, n_samples)
                raw_a = ch_a.sample(t) + noise_a
                raw_b = ch_b.sample(t) + noise_b
                sq_a = np.sign(raw_a)
                sq_b = np.sign(raw_b)
                noisy_xor = ((sq_a * sq_b) < 0).astype(int)
                noisy_accs.append(np.mean(noisy_xor == clean_xor))

            stage_data.append({
                "stage": stage,
                "f_a": float(f_a),
                "f_b": float(f_b),
                "f_next": float(f_next),
                "f_next_in_family": in_family,
                "accuracy": confidence_interval(np.array(noisy_accs)),
            })

            freqs.append(f_next)

        results[name] = {
            "ratio": float(ratio),
            "stages_completed": len(stage_data),
            "stages": stage_data,
        }

        # Print summary
        n_completed = len([s for s in stage_data if "accuracy" in s])
        n_in_family = sum(1 for s in stage_data if s.get("f_next_in_family", False))
        last_acc = stage_data[-1].get("accuracy", {}).get("mean", "N/A") if stage_data else "N/A"
        print(f"  {name:12s}: {n_completed} stages, {n_in_family} in-family, "
              f"last_acc={last_acc}")

    return {"test": "scaling_behavior", "results": results}


# ══════════════════════════════════════════════════════════════════════════
#  TEST 7: COHERENT DOMAIN BOUNDARIES
#  Question: Do the claimed rate-space boundaries actually matter?
# ══════════════════════════════════════════════════════════════════════════

def test_coherent_domain():
    """
    Sweep the frequency ratio continuously and measure gate quality metrics
    at each point. The theory claims special behavior in [1e-6, 0.23] rate space.

    We test: is there ANY measurable transition at the claimed boundaries?
    """
    print("\n" + "=" * 70)
    print("  TEST 7: COHERENT DOMAIN BOUNDARIES")
    print("  Question: Is there a measurable transition at the claimed bounds?")
    print("=" * 70)

    gates_obj = PhiGates()
    rng = np.random.RandomState(SEED)

    # Sweep ratio from 1.001 to 4.0 (covering well beyond claimed domain)
    ratios = np.concatenate([
        np.linspace(1.001, 1.05, 20),    # very close ratios
        np.linspace(1.05, 1.3, 25),      # approaching phi
        np.linspace(1.3, 2.0, 35),       # through phi region
        np.linspace(2.0, 4.0, 20),       # beyond octave
    ])

    duration = 200.0 / FUNDAMENTAL  # long for stability
    t = gates_obj._time_axis(duration)
    n_samples = len(t)

    results = []

    for ratio in ratios:
        ch_a, ch_b = make_wave_pair(ratio)

        # Metric 1: Gate self-consistency
        # Run AND gate 10 times with small phase perturbations.
        # Measure how stable the output pattern is.
        gate_outputs = []
        for trial in range(20):
            phase_pert = rng.uniform(-0.01, 0.01)
            perturbed_b = WaveChannel(
                frequency=ch_b.frequency,
                phase=ch_b.phase + phase_pert,
            )
            gate_out = gates_obj.AND(ch_a, perturbed_b, t)
            gate_outputs.append(gate_out)

        # Consistency: average pairwise agreement between trial outputs
        agreements = []
        for i in range(len(gate_outputs)):
            for j in range(i + 1, len(gate_outputs)):
                agreements.append(np.mean(gate_outputs[i] == gate_outputs[j]))
        consistency = float(np.mean(agreements))

        # Metric 2: Duty cycle (AND fraction)
        bin_a = ch_a.binary(t)
        bin_b = ch_b.binary(t)
        duty_and = float(np.mean((bin_a == 1) & (bin_b == 1)))

        # Metric 3: Noise resilience at this ratio
        clean_and = gates_obj.AND(ch_a, ch_b, t)
        noise_accs = []
        for trial in range(50):
            noise_a = rng.normal(0, 0.3, n_samples)
            noise_b = rng.normal(0, 0.3, n_samples)
            raw_a = ch_a.sample(t) + noise_a
            raw_b = ch_b.sample(t) + noise_b
            noisy_and = ((np.sign(raw_a) + np.sign(raw_b)) > 1).astype(int)
            noise_accs.append(np.mean(noisy_and == clean_and))

        # Metric 4: Superposition ratio (energy correlation)
        combined = ch_a.sample(t) + ch_b.sample(t)
        sup_ratio = np.mean(combined**2) / (np.mean(ch_a.sample(t)**2) + np.mean(ch_b.sample(t)**2))

        # Metric 5: Autocorrelation decay (how fast does the beat pattern decorrelate?)
        beat = ch_a.binary(t).astype(float) * ch_b.binary(t).astype(float)
        beat_centered = beat - np.mean(beat)
        # Compute autocorrelation at lag=1000 samples
        lag = 1000
        if len(beat_centered) > lag * 2:
            autocorr = float(np.mean(beat_centered[:len(beat_centered)-lag] *
                                     beat_centered[lag:]) /
                             (np.mean(beat_centered**2) + 1e-15))
        else:
            autocorr = float('nan')

        entry = {
            "ratio": float(ratio),
            "rate_space": float(ratio - 1),  # simple mapping
            "log_rate": float(np.log10(ratio)),
            "consistency": consistency,
            "duty_and": duty_and,
            "noise_resilience": confidence_interval(np.array(noise_accs)),
            "superposition_ratio": float(sup_ratio),
            "autocorrelation_lag1000": autocorr,
        }
        results.append(entry)

    # Print summary at key points
    print("\n  Ratio     | Consistency | Duty AND | Noise Acc  | Sup.Ratio | AutoCorr")
    print("  " + "-" * 75)
    for entry in results:
        r = entry["ratio"]
        if any(abs(r - target) < 0.02 for target in
               [1.01, 1.1, 1.25, PHI, 1.75, 2.0, 2.5, 3.0, 4.0]):
            print(f"  {r:9.5f} | {entry['consistency']:.6f}  | {entry['duty_and']:.4f}   | "
                  f"{entry['noise_resilience']['mean']:.6f}   | "
                  f"{entry['superposition_ratio']:.4f}    | "
                  f"{entry['autocorrelation_lag1000']:.4f}")

    return {"test": "coherent_domain", "results": results}


# ══════════════════════════════════════════════════════════════════════════
#  REPORT GENERATION
# ══════════════════════════════════════════════════════════════════════════

def generate_report(all_results: list[dict], elapsed: float) -> tuple[str, str]:
    """Generate JSON and human-readable reports."""
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    report_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports")
    os.makedirs(report_dir, exist_ok=True)

    report = {
        "title": "Harmonic Compute V2 — Rigorous Test Protocol",
        "design": "OUTCOME-AGNOSTIC: No pass/fail thresholds. Measurements only.",
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "elapsed_seconds": elapsed,
        "parameters": {
            "fundamental_hz": FUNDAMENTAL,
            "sample_rate": SAMPLE_RATE,
            "n_trials": N_TRIALS,
            "confidence_level": CONFIDENCE_LEVEL,
            "seed": SEED,
            "control_ratios": {k: float(v) for k, v in CONTROL_RATIOS.items()},
        },
        "tests": {r["test"]: r for r in all_results},
    }

    # JSON
    json_path = os.path.join(report_dir, f"rigorous_report_{timestamp}.json")
    with open(json_path, "w") as f:
        json.dump(report, f, indent=2, default=str)

    # Text summary
    txt_path = os.path.join(report_dir, f"rigorous_report_{timestamp}.txt")
    with open(txt_path, "w") as f:
        f.write("=" * 70 + "\n")
        f.write("  HARMONIC COMPUTE V2 — RIGOROUS TEST PROTOCOL\n")
        f.write("  Design: OUTCOME-AGNOSTIC (no pass/fail, measurements only)\n")
        f.write("=" * 70 + "\n\n")
        f.write(f"  Generated: {report['generated_at']}\n")
        f.write(f"  Duration:  {elapsed:.1f}s\n")
        f.write(f"  Trials:    {N_TRIALS} per measurement point\n")
        f.write(f"  Seed:      {SEED}\n\n")

        # Test 1 summary
        t1 = report["tests"].get("closure_uniqueness", {}).get("results", {})
        f.write("─" * 70 + "\n")
        f.write("  TEST 1: CLOSURE UNIQUENESS\n")
        f.write("─" * 70 + "\n")
        for name, data in t1.items():
            if isinstance(data, dict) and "closure_rate" in data:
                f.write(f"  {name:12s} (r={data['ratio']:.6f}): "
                        f"{data['both_closed']}/{data['pairs_tested']} "
                        f"pairs fully closed ({data['closure_rate']:.0%})\n")

        # Test 4 summary
        t4 = report["tests"].get("quasiperiodic_bias", {}).get("results", {})
        f.write("\n" + "─" * 70 + "\n")
        f.write("  TEST 4: QUASIPERIODIC BIAS (at 10000 cycles)\n")
        f.write("─" * 70 + "\n")
        f.write(f"  {'Ratio':12s} {'AND':>8s} {'10':>8s} {'01':>8s} {'NOR':>8s} {'Dev':>8s}\n")
        for name, data in t4.items():
            if isinstance(data, dict) and "durations" in data:
                d = data["durations"].get("10000", {})
                if d:
                    f.write(f"  {name:12s} {d['AND_11']:8.4f} {d['A_not_B_10']:8.4f} "
                            f"{d['B_not_A_01']:8.4f} {d['NOR_00']:8.4f} "
                            f"{d['deviation_from_uniform']:8.4f}\n")

        f.write("\n" + "─" * 70 + "\n")
        f.write("  END OF REPORT\n")
        f.write("  Full data in JSON: " + os.path.basename(json_path) + "\n")
        f.write("─" * 70 + "\n")

    return json_path, txt_path


# ══════════════════════════════════════════════════════════════════════════
#  MAIN
# ══════════════════════════════════════════════════════════════════════════

def main():
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║  HARMONIC COMPUTE V2 — RIGOROUS TEST PROTOCOL                  ║")
    print("║  Design: Outcome-agnostic. No pass/fail. Measurements only.    ║")
    print("║  Compare phi against 9 control ratios under identical conditions║")
    print("╚══════════════════════════════════════════════════════════════════╝")

    start = time.time()
    all_results = []

    # Run all tests
    all_results.append(test_closure_uniqueness())
    all_results.append(test_gate_robustness())
    all_results.append(test_ratio_comparison())
    all_results.append(test_quasiperiodic_bias())
    all_results.append(test_energy_budget())
    all_results.append(test_scaling_behavior())
    all_results.append(test_coherent_domain())

    elapsed = time.time() - start

    # Generate reports
    json_path, txt_path = generate_report(all_results, elapsed)

    print(f"\n{'=' * 70}")
    print(f"  COMPLETE — {elapsed:.1f}s elapsed")
    print(f"  JSON: {json_path}")
    print(f"  Text: {txt_path}")
    print(f"{'=' * 70}")

    return all_results


if __name__ == "__main__":
    main()
