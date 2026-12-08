#!/bin/bash
# TPU re-sim launcher — runs Tests A, B, C sequentially on Hetzner.
# Logs to ./logs/, results to ./results_test_*/

set -u
cd "$(dirname "$0")"
mkdir -p logs

echo "=== TPU RE-SIM 2026-05-09 ==="
echo "Tests: A (injection modes), B (mixing vs beating), C (state distinguishability)"
echo "Started: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo ""

START=$(date +%s)

echo "--- Test A: injection modes (icosa, 128^3) ---"
python3 test_a_injection_modes.py 2>&1 | tee logs/test_a.log
echo ""

echo "--- Test B: mixing vs beating (octa, 128^3, 6 runs) ---"
python3 test_b_mixing_vs_beating.py 2>&1 | tee logs/test_b.log
echo ""

echo "--- Test C: state distinguishability (3-cavity chain, 64^3, 30 configs) ---"
python3 test_c_state_distinguishability.py 2>&1 | tee logs/test_c.log
echo ""

END=$(date +%s)
echo "=== ALL TESTS DONE in $((END - START))s ==="
echo "Results: results_test_a/test_a_results.json"
echo "         results_test_b/test_b_results.json"
echo "         results_test_c/test_c_results.json"
