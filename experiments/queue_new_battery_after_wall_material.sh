#!/usr/bin/env bash
# Queue the 2026-05-14 new test battery to fire after the wall-material chain
# (sigma -> FSS -> Plasma) completes. Wall-material chain is itself launched
# by queue_wall_material_tests_after_jj.sh, which fires after JJ phase-1 closes.
#
# Battery contents (priority order, ascending cost):
#   1. test_jj_bicone_resim_symmetric.py          ~30 min   FDTD     bicone artifact closeout (Thread 18)
#   2. test_jj_cycle_prism11_steadystate.py       ~20 min   FDTD     close cycle-attractor long-period loophole (Thread 19)
#   3. test_jj_dir_3_delay_loop.py                ~15 min   FDTD     directional-channel cleanest existence proof
#   4. test_jj_dir_2_knacci_crow.py               ~30 min   FDTD     K-nacci scale-ladder validation (cluster K=3)
#   5. test_jj_dir_1_fmo_ladder.py                ~2.5 h    FDTD     3-cavity dephasing ladder, reverse-flow control
#   6. test_jj_cl_1_fink_mirror.py                ~6 h      FDTD     completion-latch classical existence proof
#
# Plus, in PARALLEL with the FDTD chain (no compute contention):
#   * analyze_jj_completion_latch_existing.py     ~1 h      pure pandas/numpy on existing 682-config pickle
#     Launched first as background nohup; harvests results on its own schedule.
#
# Total FDTD wall-time estimate: ~10 hours. Full battery (incl. parallel analysis) ~10 hours.
# Combined with wall-material chain ahead (~6-9 h): ~16-19 hours of continuous Hetzner work
# = roughly one full day of running hot from JJ phase-1 closing.
#
# Why sequential FDTD: same reasoning as queue_wall_material_tests_after_jj.sh —
# 256³ pair sims oversubscribe RAM and contend for disk I/O if run in parallel.
# 8-worker sequential is the working pattern.
#
# Why CL-3 analysis can run in parallel: pure pandas/numpy on a 22 MB pickle,
# no FDTD, fits in <500 MB RSS, no disk contention with FDTD's per-config NPY writes.
#
# Output:
#   logs/new_battery/<test>.log              per-test stdout
#   results_<test_name>/                     per-test results dirs
#   logs/new_battery/queue_master.log        this script's own log

set -e

cd /root/tpu_resim_2026_05_09
mkdir -p logs/new_battery

MASTER_LOG="logs/new_battery/queue_master.log"
exec > >(tee -a "$MASTER_LOG") 2>&1

echo "============================================================"
echo "NEW TEST BATTERY — 2026-05-14 design"
echo "============================================================"
echo "Started at $(date -u +%FT%TZ)"
echo ""

# --- Wait for the wall-material chain to complete -----------------------
# That chain is launched by queue_wall_material_tests_after_jj.sh. It runs
# sigma -> FSS -> Plasma sequentially, no parallelism. We poll on its
# wrapper PID. If the wrapper is gone but a python wall-material test is
# still running, fall back to that.

WM_WRAPPER_PID=$(pgrep -f "queue_wall_material_tests_after_jj.sh" | sort -n | head -1)

if [ -z "$WM_WRAPPER_PID" ]; then
    # Maybe the wrapper finished, but a leftover wall-material test is still up.
    WM_WRAPPER_PID=$(pgrep -f "test_jj_wall_(sigma|fss|plasma).py" | sort -n | head -1)
fi

if [ -z "$WM_WRAPPER_PID" ]; then
    echo "WARNING: No wall-material chain process detected. Launching new battery immediately."
    echo "(If you intended to wait for wall-material, abort now and re-run with the chain active.)"
    sleep 10
else
    PROC_CMD=$(ps -p "$WM_WRAPPER_PID" -o cmd= 2>/dev/null | head -c 120)
    echo "Waiting on wall-material chain PID $WM_WRAPPER_PID: $PROC_CMD"
    while kill -0 "$WM_WRAPPER_PID" 2>/dev/null; do
        # Surface current wall-material stage from its log.
        CURRENT=$(tail -1 logs/wall_material/queue_master.log 2>/dev/null | head -c 100)
        echo "  $(date -u +%FT%TZ) wall-material chain still running, last log: ${CURRENT:-?}, load: $(uptime | awk -F'load average:' '{print $2}')"
        sleep 300
    done
    echo "Wall-material chain exited at $(date -u +%FT%TZ). Proceeding with new battery."
fi

echo ""
echo "============================================================"
echo "LAUNCHING JJ-CL-3 ANALYSIS IN BACKGROUND (parallel with FDTD chain)"
echo "============================================================"
date -u

# CL-3 is a pure-pandas analysis on existing data. Launch in background so
# it runs in parallel with the sequential FDTD chain below. Fits in ~500 MB
# RSS, takes ~5 min actual compute + I/O. Will finish well before the FDTD
# chain does.
PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u analyze_jj_completion_latch_existing.py \
    > logs/new_battery/analyze_jj_completion_latch_existing.log 2>&1 &
ANALYSIS_PID=$!
echo "JJ-CL-3 analysis launched as PID $ANALYSIS_PID, log at logs/new_battery/analyze_jj_completion_latch_existing.log"

echo ""
echo "============================================================"
echo "LAUNCHING FDTD CHAIN (sequential, 8 workers each)"
echo "============================================================"
date -u

# --- 1. Bicone confirmatory re-sim (Thread 18 closeout) -----------------
echo ""
echo "[1/6] Launching Bicone re-sim with symmetric injection (E_z probe)..."
date -u
PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_jj_bicone_resim_symmetric.py \
    --workers 8 \
    > logs/new_battery/test_jj_bicone_resim_symmetric.log 2>&1
echo "[1/6] Bicone re-sim complete at $(date -u +%FT%TZ)"

# --- 2. Test 3a steady-state confirmation (Thread 19 closeout) ----------
echo ""
echo "[2/6] Launching Test 3a steady-state at 40k steps..."
date -u
PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_jj_cycle_prism11_steadystate.py \
    --workers 8 \
    > logs/new_battery/test_jj_cycle_prism11_steadystate.log 2>&1
echo "[2/6] Cycle steady-state complete at $(date -u +%FT%TZ)"

# --- 3. JJ-Dir-3 (delay loop, cheapest directional existence proof) -----
echo ""
echo "[3/6] Launching Test JJ-Dir-3 (microwave delay-loop)..."
date -u
PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_jj_dir_3_delay_loop.py \
    --workers 8 \
    > logs/new_battery/test_jj_dir_3_delay_loop.log 2>&1
echo "[3/6] Dir-3 delay-loop complete at $(date -u +%FT%TZ)"

# --- 4. JJ-Dir-2 (K-nacci CROW chain) ------------------------------------
echo ""
echo "[4/6] Launching Test JJ-Dir-2 (K-nacci CROW chain at cluster K=3)..."
date -u
PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_jj_dir_2_knacci_crow.py \
    --workers 8 \
    > logs/new_battery/test_jj_dir_2_knacci_crow.log 2>&1
echo "[4/6] Dir-2 K-nacci CROW complete at $(date -u +%FT%TZ)"

# --- 5. JJ-Dir-1 (FMO 3-cavity dephasing ladder, with reverse-flow ctrl) -
echo ""
echo "[5/6] Launching Test JJ-Dir-1 (FMO 3-cavity dephasing ladder)..."
date -u
PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_jj_dir_1_fmo_ladder.py \
    --workers 8 \
    > logs/new_battery/test_jj_dir_1_fmo_ladder.log 2>&1
echo "[5/6] Dir-1 FMO ladder complete at $(date -u +%FT%TZ)"

# --- 6. JJ-CL-1 (Fink time-reversal mirror, classical existence proof) --
echo ""
echo "[6/6] Launching Test JJ-CL-1 (Fink time-reversal mirror, all validated shapes)..."
date -u
PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_jj_cl_1_fink_mirror.py \
    --workers 8 \
    > logs/new_battery/test_jj_cl_1_fink_mirror.log 2>&1
echo "[6/6] CL-1 Fink mirror complete at $(date -u +%FT%TZ)"

echo ""
echo "============================================================"
echo "NEW BATTERY FDTD CHAIN COMPLETE"
echo "============================================================"
date -u

# Surface CL-3 analysis status (it should be long done by now).
if kill -0 "$ANALYSIS_PID" 2>/dev/null; then
    echo "JJ-CL-3 analysis still running (PID $ANALYSIS_PID) — unusual; expected to finish in <10 min from launch."
    echo "Tail of its log:"
    tail -20 logs/new_battery/analyze_jj_completion_latch_existing.log
else
    echo "JJ-CL-3 analysis already finished. Verdict tail:"
    tail -10 logs/new_battery/analyze_jj_completion_latch_existing.log
fi

echo ""
echo "ALL RESULTS UNDER /root/tpu_resim_2026_05_09/results_test_jj_*"
echo "Logs under /root/tpu_resim_2026_05_09/logs/new_battery/"
echo "Master log: $MASTER_LOG"
echo ""
echo "Done at $(date -u +%FT%TZ)"
