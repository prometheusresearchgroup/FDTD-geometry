"""
HPC-007: R-bit Architecture — Sequential and Parallel Stacking
===============================================================

MODEL:
  An r-bit is a compute unit:
    INPUT:  Two frequency channels (acoustic waves in a medium)
    PROCESS: Nonlinear medium interaction → zero-crossing comparator
    OUTPUT: Binary value (read by conventional processor)

  The hybrid architecture:
    Acoustic r-bit → comparator → binary processor → (optionally)
    re-encode as acoustic for next r-bit stage

  This test measures computation accuracy when stacking r-bits
  (sequentially or in parallel) and records how accuracy varies
  across frequency ratios as stack depth and parallelism increase.

QUESTIONS:
  1. Single r-bit: baseline accuracy for each ratio (with realistic
     medium: nonlinearity + noise + attenuation)
  2. Sequential stack: r-bit output re-encoded as acoustic input for
     next r-bit. How does accuracy degrade with chain depth for each
     ratio? How does re-encoding strategy (fixed vs. cascaded
     frequencies) affect degradation?
  3. Parallel stack: multiple r-bits sharing a single acoustic medium.
     How does per-r-bit accuracy change as the number of simultaneous
     r-bits increases, for each ratio?
  4. Combined: parallel r-bits feeding into a sequential pipeline.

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


class RBit:
    """
    A single resonant bit (r-bit) compute unit.

    Architecture:
      1. Two input frequency channels carry binary data via phase
         (phase=0 → bit 1, phase=π → bit 0)
      2. Channels propagate through acoustic medium (nonlinearity + noise)
      3. Comparator extracts binary via zero-crossing detection
      4. Gate logic produces output bit

    The medium model applies:
      - Attenuation (energy loss)
      - 2nd-order nonlinearity (intermodulation)
      - Additive gaussian noise
    """

    def __init__(self, f_a, f_b, sample_rate=SAMPLE_RATE,
                 coupling=0.10, noise_sigma=0.15, attenuation=0.90):
        self.f_a = f_a
        self.f_b = f_b
        self.sample_rate = sample_rate
        self.coupling = coupling
        self.noise_sigma = noise_sigma
        self.attenuation = attenuation

        # Time axis: enough for 20 cycles of the lower frequency
        self.n_cycles = 20
        self.duration = self.n_cycles / min(f_a, f_b)
        self.t = np.linspace(0, self.duration,
                             int(self.duration * sample_rate), endpoint=False)

    def encode(self, bit_a, bit_b):
        """Encode two bits as phased acoustic signals."""
        phase_a = 0.0 if bit_a else np.pi
        phase_b = 0.0 if bit_b else np.pi
        sig_a = np.sin(2 * np.pi * self.f_a * self.t + phase_a)
        sig_b = np.sin(2 * np.pi * self.f_b * self.t + phase_b)
        return sig_a, sig_b

    def propagate(self, composite, rng):
        """Simulate acoustic medium propagation."""
        output = composite * self.attenuation
        output = output + self.coupling * (output ** 2)
        output += rng.normal(0, self.noise_sigma, len(output))
        return output

    def decode_channel(self, received, target_freq):
        """Recover a single channel via coherent detection + comparator."""
        ref = np.sin(2 * np.pi * target_freq * self.t)
        mixed = received * ref
        # Lowpass: average over the full window
        avg = np.mean(mixed)
        return 1 if avg > 0 else 0

    def compute_gate(self, bit_a, bit_b, gate, rng):
        """
        Full r-bit pipeline: encode → combine → propagate → decode → gate.
        Returns (output_bit, correct).
        """
        sig_a, sig_b = self.encode(bit_a, bit_b)
        composite = sig_a + sig_b
        received = self.propagate(composite, rng)

        # Recover individual channels
        rec_a = self.decode_channel(received, self.f_a)
        rec_b = self.decode_channel(received, self.f_b)

        # Apply gate
        if gate == "AND":
            output = rec_a & rec_b
            expected = bit_a & bit_b
        elif gate == "OR":
            output = rec_a | rec_b
            expected = bit_a | bit_b
        elif gate == "XOR":
            output = rec_a ^ rec_b
            expected = bit_a ^ bit_b
        elif gate == "NAND":
            output = 1 - (rec_a & rec_b)
            expected = 1 - (bit_a & bit_b)
        else:
            raise ValueError(f"Unknown gate: {gate}")

        return output, expected, (rec_a == bit_a), (rec_b == bit_b)

    def get_mixing_products(self):
        """Return the sum and difference frequencies from mixing."""
        return self.f_a + self.f_b, abs(self.f_b - self.f_a)


# ══════════════════════════════════════════════════════════════════
# TEST 1: SINGLE R-BIT BASELINE
# ══════════════════════════════════════════════════════════════════

def test_single_rbit():
    """
    Measure gate accuracy for a single r-bit across all ratios.
    All 4 input combinations tested, many trials.
    """
    print("\n" + "=" * 70)
    print("  TEST 1: SINGLE R-BIT BASELINE")
    print("=" * 70)

    n_trials = 500
    gates = ["AND", "OR", "XOR", "NAND"]
    input_combos = [(0, 0), (0, 1), (1, 0), (1, 1)]

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        f_a = FUNDAMENTAL
        f_b = FUNDAMENTAL * ratio
        if f_b >= SAMPLE_RATE / 2:
            results[name] = {"status": "exceeded_nyquist"}
            continue

        rbit = RBit(f_a, f_b)
        ratio_results = {}

        for gate in gates:
            rng = np.random.RandomState(SEED)
            correct_count = 0
            total = 0
            ch_a_correct = 0
            ch_b_correct = 0

            for trial in range(n_trials):
                for bit_a, bit_b in input_combos:
                    output, expected, a_ok, b_ok = rbit.compute_gate(
                        bit_a, bit_b, gate, rng)
                    if output == expected:
                        correct_count += 1
                    if a_ok:
                        ch_a_correct += 1
                    if b_ok:
                        ch_b_correct += 1
                    total += 1

            ratio_results[gate] = {
                "accuracy": float(correct_count / total),
                "channel_a_accuracy": float(ch_a_correct / total),
                "channel_b_accuracy": float(ch_b_correct / total),
                "n_trials": total,
            }

        results[name] = {"ratio": float(ratio), "gates": ratio_results}

        print(f"  {name:10s}: "
              + " ".join(f"{g}={ratio_results[g]['accuracy']:.4f}" for g in gates)
              + f"  ch_a={ratio_results['AND']['channel_a_accuracy']:.4f}"
              + f"  ch_b={ratio_results['AND']['channel_b_accuracy']:.4f}")

    return {"test": "single_rbit", "results": results}


# ══════════════════════════════════════════════════════════════════
# TEST 2: SEQUENTIAL STACK
# R-bit output → re-encode as acoustic → next r-bit
# ══════════════════════════════════════════════════════════════════

def test_sequential_stack():
    """
    Chain N r-bits sequentially. Each r-bit:
      1. Takes two bits as input
      2. Computes a gate (XOR for interesting mixing)
      3. Output bit becomes one input for the next r-bit
      4. A fresh reference bit is the other input

    At each stage, the output is re-encoded as an acoustic signal
    at the NEXT pair of family frequencies (leveraging closure for
    phi, or arbitrary frequencies for other ratios).

    Two re-encoding strategies:
      A) FIXED: always use the same two frequencies (f0, f1)
      B) CASCADED: use f_sum from previous stage as one input
         (only works if f_sum is in family — tests closure utility)
    """
    print("\n" + "=" * 70)
    print("  TEST 2: SEQUENTIAL STACK")
    print("=" * 70)

    n_trials = 300
    max_depth = 8

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        # Build frequency ladder
        freq_ladder = [FUNDAMENTAL * (ratio ** k) for k in range(max_depth + 2)]
        usable = [f for f in freq_ladder if f < SAMPLE_RATE / 2]
        max_usable_depth = len(usable) - 1

        if max_usable_depth < 2:
            results[name] = {"status": "insufficient_bandwidth"}
            continue

        # Strategy A: Fixed frequencies
        fixed_results = []
        for depth in range(1, min(max_depth + 1, max_usable_depth + 1)):
            correct = 0
            total = 0

            for trial in range(n_trials):
                # One RNG for generating input data (shared by expected and actual)
                rng_data = np.random.RandomState(SEED + trial * 1000)
                # Separate RNG for medium noise
                rng_noise = np.random.RandomState(SEED + trial * 1000 + 1)

                # Generate all bits upfront
                initial_bit = rng_data.randint(0, 2)
                ref_bits = [rng_data.randint(0, 2) for _ in range(depth)]

                # Expected: pure XOR chain
                expected = initial_bit
                for ref in ref_bits:
                    expected = expected ^ ref

                # Actual: through r-bit chain
                actual = initial_bit
                for stage in range(depth):
                    rbit = RBit(FUNDAMENTAL, FUNDAMENTAL * ratio)
                    output, _, _, _ = rbit.compute_gate(
                        actual, ref_bits[stage], "XOR", rng_noise)
                    actual = output

                if actual == expected:
                    correct += 1
                total += 1

            fixed_results.append({
                "depth": depth,
                "accuracy": float(correct / total),
                "n_trials": total,
            })

        # Strategy B: Cascaded frequencies (use mixing products)
        cascaded_results = []
        for depth in range(1, min(max_depth + 1, max_usable_depth)):
            correct = 0
            total = 0

            for trial in range(n_trials):
                rng_data = np.random.RandomState(SEED + trial * 1000)
                rng_noise = np.random.RandomState(SEED + trial * 1000 + 1)

                initial_bit = rng_data.randint(0, 2)
                ref_bits = [rng_data.randint(0, 2) for _ in range(depth)]

                # Expected
                expected = initial_bit
                for ref in ref_bits:
                    expected = expected ^ ref

                # Actual: each stage uses next frequency pair in the ladder
                actual = initial_bit
                for stage in range(depth):
                    f_lo = freq_ladder[stage] if freq_ladder[stage] < SAMPLE_RATE / 2 else FUNDAMENTAL
                    f_hi = freq_ladder[stage + 1] if freq_ladder[stage + 1] < SAMPLE_RATE / 2 else FUNDAMENTAL * ratio
                    rbit = RBit(f_lo, f_hi)
                    output, _, _, _ = rbit.compute_gate(
                        actual, ref_bits[stage], "XOR", rng_noise)
                    actual = output

                if actual == expected:
                    correct += 1
                total += 1

            cascaded_results.append({
                "depth": depth,
                "accuracy": float(correct / total),
                "n_trials": total,
                "freq_pairs": [(float(freq_ladder[s]), float(freq_ladder[s+1]))
                               for s in range(depth)
                               if s + 1 < len(freq_ladder)],
            })

        results[name] = {
            "ratio": float(ratio),
            "max_usable_depth": max_usable_depth,
            "fixed_freq_strategy": fixed_results,
            "cascaded_freq_strategy": cascaded_results,
        }

        # Print summary
        print(f"\n  {name:10s} (max_depth={max_usable_depth}):")
        print(f"    Fixed:    ", end="")
        for entry in fixed_results:
            print(f"d{entry['depth']}={entry['accuracy']:.3f} ", end="")
        print()
        print(f"    Cascaded: ", end="")
        for entry in cascaded_results:
            print(f"d{entry['depth']}={entry['accuracy']:.3f} ", end="")
        print()

    return {"test": "sequential_stack", "results": results}


# ══════════════════════════════════════════════════════════════════
# TEST 3: PARALLEL STACK
# Multiple r-bits in shared acoustic medium
# ══════════════════════════════════════════════════════════════════

def test_parallel_stack():
    """
    Run N r-bits simultaneously in the same acoustic medium.
    Each r-bit uses a different frequency pair from the family ladder.
    All signals propagate through a single shared nonlinear medium.
    Measure per-r-bit accuracy as N increases.
    """
    print("\n" + "=" * 70)
    print("  TEST 3: PARALLEL STACK")
    print("=" * 70)

    n_trials = 300
    max_parallel = 4  # up to 4 simultaneous r-bits

    # Medium parameters (shared)
    coupling = 0.10
    noise_sigma = 0.15
    attenuation = 0.90

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        freq_ladder = [FUNDAMENTAL * (ratio ** k) for k in range(2 * max_parallel + 2)]
        usable_pairs = []
        for i in range(0, len(freq_ladder) - 1, 2):
            if freq_ladder[i + 1] < SAMPLE_RATE / 2:
                usable_pairs.append((freq_ladder[i], freq_ladder[i + 1]))
        max_par = min(max_parallel, len(usable_pairs))

        if max_par < 1:
            results[name] = {"status": "insufficient_bandwidth"}
            continue

        par_results = {}

        for n_parallel in range(1, max_par + 1):
            rng = np.random.RandomState(SEED)
            pairs = usable_pairs[:n_parallel]

            # Use the lowest frequency to set timing
            min_freq = min(f for pair in pairs for f in pair)
            duration = 20.0 / min_freq
            t = np.linspace(0, duration, int(duration * SAMPLE_RATE), endpoint=False)

            per_rbit_correct = {i: 0 for i in range(n_parallel)}
            total = 0

            for trial in range(n_trials):
                # Random inputs for each r-bit
                inputs = [(rng.randint(0, 2), rng.randint(0, 2))
                          for _ in range(n_parallel)]

                # Encode all r-bits into shared composite
                composite = np.zeros_like(t)
                for i, (f_a, f_b) in enumerate(pairs):
                    bit_a, bit_b = inputs[i]
                    phase_a = 0.0 if bit_a else np.pi
                    phase_b = 0.0 if bit_b else np.pi
                    composite += np.sin(2 * np.pi * f_a * t + phase_a)
                    composite += np.sin(2 * np.pi * f_b * t + phase_b)

                # Propagate through shared medium
                received = composite * attenuation
                received = received + coupling * (received ** 2)
                received += rng.normal(0, noise_sigma, len(received))

                # Decode each r-bit independently
                for i, (f_a, f_b) in enumerate(pairs):
                    bit_a, bit_b = inputs[i]

                    # Coherent detection per channel
                    ref_a = np.sin(2 * np.pi * f_a * t)
                    ref_b = np.sin(2 * np.pi * f_b * t)
                    rec_a = 1 if np.mean(received * ref_a) > 0 else 0
                    rec_b = 1 if np.mean(received * ref_b) > 0 else 0

                    # XOR gate
                    output = rec_a ^ rec_b
                    expected = bit_a ^ bit_b

                    if output == expected:
                        per_rbit_correct[i] += 1

                total += 1

            par_entry = {
                "n_parallel": n_parallel,
                "freq_pairs": [(float(a), float(b)) for a, b in pairs],
                "per_rbit_accuracy": {
                    str(i): float(per_rbit_correct[i] / total)
                    for i in range(n_parallel)
                },
                "avg_accuracy": float(
                    np.mean([per_rbit_correct[i] / total for i in range(n_parallel)])
                ),
                "n_trials": total,
            }
            par_results[str(n_parallel)] = par_entry

        results[name] = {"ratio": float(ratio), "parallel": par_results}

        print(f"  {name:10s}: ", end="")
        for n_str, data in par_results.items():
            print(f"N={n_str}→{data['avg_accuracy']:.4f} ", end="")
        print()

    return {"test": "parallel_stack", "results": results}


# ══════════════════════════════════════════════════════════════════
# TEST 4: COMBINED — Parallel r-bits feeding sequential pipeline
# ══════════════════════════════════════════════════════════════════

def test_combined_architecture():
    """
    Stage 1: 2 parallel r-bits (4 frequency channels, shared medium)
    Stage 2: Outputs of stage 1 feed into a single r-bit
    Measure end-to-end accuracy for each ratio.
    """
    print("\n" + "=" * 70)
    print("  TEST 4: COMBINED PARALLEL → SEQUENTIAL")
    print("=" * 70)

    n_trials = 500
    coupling = 0.10
    noise_sigma = 0.15
    attenuation = 0.90

    results = {}

    for name, ratio in CONTROL_RATIOS.items():
        # Need 4 channels for stage 1 (2 r-bits), 2 for stage 2
        freqs = [FUNDAMENTAL * (ratio ** k) for k in range(6)]
        if any(f >= SAMPLE_RATE / 2 for f in freqs[:4]):
            results[name] = {"status": "insufficient_bandwidth"}
            continue

        rng = np.random.RandomState(SEED)

        # Stage 1 frequencies: r-bit 0 uses (f0, f1), r-bit 1 uses (f2, f3)
        pairs_s1 = [(freqs[0], freqs[1]), (freqs[2], freqs[3])]

        # Stage 2 uses fixed (f0, f1) for re-encoding
        f_s2_a, f_s2_b = freqs[0], freqs[1]

        min_freq = min(freqs[:4])
        duration = 20.0 / min_freq
        t = np.linspace(0, duration, int(duration * SAMPLE_RATE), endpoint=False)

        correct_s1_only = 0  # stage 1 correctness
        correct_full = 0     # full pipeline correctness
        total = 0

        for trial in range(n_trials):
            # 4 random input bits
            a0, b0 = rng.randint(0, 2), rng.randint(0, 2)
            a1, b1 = rng.randint(0, 2), rng.randint(0, 2)

            # --- STAGE 1: Parallel r-bits in shared medium ---
            composite_s1 = np.zeros_like(t)
            for (f_a, f_b), (bit_a, bit_b) in zip(pairs_s1, [(a0, b0), (a1, b1)]):
                pa = 0.0 if bit_a else np.pi
                pb = 0.0 if bit_b else np.pi
                composite_s1 += np.sin(2 * np.pi * f_a * t + pa)
                composite_s1 += np.sin(2 * np.pi * f_b * t + pb)

            received_s1 = composite_s1 * attenuation
            received_s1 = received_s1 + coupling * (received_s1 ** 2)
            received_s1 += rng.normal(0, noise_sigma, len(received_s1))

            # Decode stage 1
            s1_outputs = []
            for f_a, f_b in pairs_s1:
                ref_a = np.sin(2 * np.pi * f_a * t)
                ref_b = np.sin(2 * np.pi * f_b * t)
                rec_a = 1 if np.mean(received_s1 * ref_a) > 0 else 0
                rec_b = 1 if np.mean(received_s1 * ref_b) > 0 else 0
                s1_outputs.append(rec_a ^ rec_b)

            expected_s1 = [a0 ^ b0, a1 ^ b1]
            s1_correct = (s1_outputs == expected_s1)
            if s1_correct:
                correct_s1_only += 1

            # --- STAGE 2: Sequential r-bit from stage 1 outputs ---
            rbit_s2 = RBit(f_s2_a, f_s2_b)
            s2_output, _, _, _ = rbit_s2.compute_gate(
                s1_outputs[0], s1_outputs[1], "XOR", rng)

            expected_full = (a0 ^ b0) ^ (a1 ^ b1)
            if s2_output == expected_full:
                correct_full += 1
            total += 1

        results[name] = {
            "ratio": float(ratio),
            "stage1_accuracy": float(correct_s1_only / total),
            "full_pipeline_accuracy": float(correct_full / total),
            "n_trials": total,
            "stage1_freqs": [(float(a), float(b)) for a, b in pairs_s1],
            "stage2_freqs": (float(f_s2_a), float(f_s2_b)),
            "computation": "XOR(XOR(a0,b0), XOR(a1,b1))",
        }

        r = results[name]
        print(f"  {name:10s}: stage1={r['stage1_accuracy']:.4f} "
              f"full_pipeline={r['full_pipeline_accuracy']:.4f}")

    return {"test": "combined_architecture", "results": results}


# ══════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════

def main():
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║  HPC-007: R-BIT ARCHITECTURE — SEQUENTIAL & PARALLEL STACKING  ║")
    print("║  Outcome-agnostic. Measurements only.                           ║")
    print("╚══════════════════════════════════════════════════════════════════╝")

    start = time.time()
    all_results = []

    all_results.append(test_single_rbit())
    all_results.append(test_sequential_stack())
    all_results.append(test_parallel_stack())
    all_results.append(test_combined_architecture())

    elapsed = time.time() - start

    report_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              '..', 'test_results')
    os.makedirs(report_dir, exist_ok=True)
    timestamp = time.strftime("%Y%m%d_%H%M%S")

    json_path = os.path.join(report_dir, f"HPC-007_rbit_architecture_{timestamp}.json")
    with open(json_path, "w") as f:
        json.dump({
            "title": "HPC-007: R-bit Architecture",
            "design": "OUTCOME-AGNOSTIC. No pass/fail.",
            "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "elapsed_seconds": elapsed,
            "parameters": {
                "fundamental": FUNDAMENTAL,
                "sample_rate": SAMPLE_RATE,
                "seed": SEED,
                "medium": {"coupling": 0.10, "noise_sigma": 0.15, "attenuation": 0.90},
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
