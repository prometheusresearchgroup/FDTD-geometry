#!/usr/bin/env bash
# Wait for JJ to finish, then launch the three wall-material tests in sequence.
#
# Why sequential not parallel: each wall-material test runs at 256³ which is
# 8× the cell count of JJ's 128³. Even on 8 cores, a 256³ pair sim is ~10-15
# min wall. Phase 1 of each test has 10-11 configs → ~2-3 hours per test.
# Running three in parallel at 256³ would oversubscribe RAM (each Drude/lossy
# grid is hundreds of MB per worker × 3 workers per test × 3 tests = ~10 GB
# above JJ's RSS) and contend for disk I/O on the per-config NPY writes.
# Sequential at 8 workers each finishes in ~6-9 hours total.
#
# Order: σ first (cheapest engine path), then FSS (PEC pattern, no Drude
# overhead), then Plasma (Drude ADE has the highest per-cell cost).
#
# Output: nohup logs at /root/tpu_resim_2026_05_09/logs/wall_material/
#         per-test results at results_test_jj_wall_{sigma,fss,plasma}/

set -e

cd /root/tpu_resim_2026_05_09
mkdir -p logs/wall_material

# Find the JJ AUTO-CHAIN master PID. The auto_chain_phase1.sh wrapper restarts
# test_jj_fibonacci_stack.py for each scope (initial_dense → topology_compare
# → full_phase1), so polling on the inner python process would fire after the
# FIRST scope ends, not after all three. Poll the wrapper script itself.
JJ_WRAPPER_PID=$(pgrep -f "auto_chain_phase1.sh" | sort -n | head -1)

if [ -z "$JJ_WRAPPER_PID" ]; then
    # Fallback: maybe the wrapper finished but a leftover python is still running.
    JJ_WRAPPER_PID=$(pgrep -f "test_jj_fibonacci_stack.py --phase1" | sort -n | head -1)
fi

if [ -z "$JJ_WRAPPER_PID" ]; then
    echo "WARNING: Neither auto-chain wrapper nor JJ python process detected. Launching wall-material tests immediately."
else
    PROC_CMD=$(ps -p "$JJ_WRAPPER_PID" -o cmd= 2>/dev/null | head -c 120)
    echo "Waiting on PID $JJ_WRAPPER_PID: $PROC_CMD"
    echo "(Watching for ALL THREE scopes to finish: initial_dense → topology_compare → full_phase1)"
    # Poll every 5 minutes — light touch, doesn't compete for resources.
    while kill -0 "$JJ_WRAPPER_PID" 2>/dev/null; do
        # Try to surface the current scope from the auto-chain log for context.
        CURRENT_SCOPE=$(grep "auto_chain: launching scope=" /root/tpu_resim_2026_05_09/logs/auto_chain.log 2>/dev/null | tail -1 | sed 's/.*scope=//' | head -c 50)
        echo "  $(date -u +%FT%TZ) wrapper still running (PID $JJ_WRAPPER_PID), current_scope=${CURRENT_SCOPE:-unknown}, load: $(uptime | awk -F'load average:' '{print $2}')"
        sleep 300
    done
    echo "Auto-chain wrapper exited at $(date -u +%FT%TZ). All JJ scopes complete."
fi

echo ""
echo "============================================================"
echo "LAUNCHING WALL-MATERIAL TESTS (sequential)"
echo "============================================================"
date -u

# --- 1. Test JJ-Wall-σ ---------------------------------------------------
echo ""
echo "[1/3] Launching Test JJ-Wall-σ..."
date -u
cd /root/tpu_resim_2026_05_09
PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_jj_wall_sigma.py \
    --phase1 --workers 8 \
    > logs/wall_material/test_jj_wall_sigma.log 2>&1
echo "[1/3] σ-test complete at $(date -u +%FT%TZ)"

# --- 2. Test JJ-Wall-FSS -------------------------------------------------
echo ""
echo "[2/3] Launching Test JJ-Wall-FSS..."
date -u
PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_jj_wall_fss.py \
    --phase1 --workers 8 \
    > logs/wall_material/test_jj_wall_fss.log 2>&1
echo "[2/3] FSS-test complete at $(date -u +%FT%TZ)"

# --- 3. Test JJ-Wall-Plasma ----------------------------------------------
echo ""
echo "[3/3] Launching Test JJ-Wall-Plasma..."
date -u
# Plasma runs phase1b (glass-only control) first so etalon-contribution
# field can be populated from a single reference config in phase1.
PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_jj_wall_plasma.py \
    --phase1b --workers 4 \
    > logs/wall_material/test_jj_wall_plasma_phase1b.log 2>&1
echo "[3/3a] Plasma phase1b control done."
PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_jj_wall_plasma.py \
    --phase1 --workers 4 \
    > logs/wall_material/test_jj_wall_plasma_phase1.log 2>&1
echo "[3/3] Plasma-test complete at $(date -u +%FT%TZ)"

echo ""
echo "============================================================"
echo "ALL WALL-MATERIAL TESTS COMPLETE"
echo "============================================================"
date -u
echo "Results in: results_test_jj_wall_{sigma,fss,plasma}/"
echo "Logs in:    logs/wall_material/"
