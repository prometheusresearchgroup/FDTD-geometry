#!/usr/bin/env bash
# BOX-2 WAVE-2 orchestrator — fires after WAVE-1 closes.
#
# WAVE-1 (the existing queue per queue_box2_after_producerfix.sh):
#   producer-fix re-run → F9 → F1 → HPC-039 → F2 → F3
#
# WAVE-2 (this script): the Lorentz-extension-unblocked composite-chamber tests:
#   1. BC-Trap-Composite (3-arm: vacuum/monolithic/Lorentz-BMG)         ~30 min
#   2. Photon-harvest    (3-arm: vacuum/monolithic/Lorentz-Pd-Ni-P)     ~30 min
#   3. JJ-CL-2 absorber-asymmetry (4 configs × 2 directions = 8 sims)   ~80 min
#
# Total wave-2 wallclock: ~2.5 hours at single-FDTD-thread-per-arm; ~€0.23
# at €0.092/hr CPX62 pricing.
#
# Polling sequence: poll for queue_box2_after_producerfix.sh (PID 6779) to
# exit, then fire the 3 wave-2 tests sequentially. Each test is its own
# Python process; logs go to logs/box2_wave2/.
#
# Output:
#   results_bc_trap_composite/{vacuum,monolithic,bmg}/
#   results_photon_harvest/{vacuum,monolithic,bmg}/
#   results_jj_cl_2/{C1_*, C2_*, C3_*, C4_*}/

set -e

cd /root/tpu_resim_2026_05_09
mkdir -p logs/box2_wave2

MASTER_LOG="logs/box2_wave2/queue_master.log"
exec > >(tee -a "$MASTER_LOG") 2>&1

echo "============================================================"
echo "BOX-2 WAVE-2 — fires after WAVE-1 (queue_box2_after_producerfix) closes"
echo "============================================================"
echo "Started at $(date -u +%FT%TZ)"
echo ""

# --- Wait for WAVE-1 orchestrator to exit ---
WAVE1_PID=$(pgrep -f "queue_box2_after_producerfix.sh" | sort -n | head -1)

if [ -z "$WAVE1_PID" ]; then
    echo "WARNING: No WAVE-1 orchestrator process detected."
    echo "         Either it already completed, or it was never launched."
    echo "         Proceeding immediately. (Ctrl-C to abort.)"
    sleep 10
else
    PROC_CMD=$(ps -p "$WAVE1_PID" -o cmd= 2>/dev/null | head -c 120)
    echo "Waiting on WAVE-1 PID $WAVE1_PID: $PROC_CMD"
    while kill -0 "$WAVE1_PID" 2>/dev/null; do
        # Surface progress from wave-1 master log if available.
        if [ -f logs/box2_queue/queue_master.log ]; then
            CURRENT=$(tail -1 logs/box2_queue/queue_master.log 2>/dev/null | head -c 100)
            echo "  $(date -u +%FT%TZ) WAVE-1 still running, last log: ${CURRENT:-?}, "\
                 "load: $(uptime | awk -F'load average:' '{print $2}')"
        else
            echo "  $(date -u +%FT%TZ) WAVE-1 still running (no master log yet)"
        fi
        sleep 300
    done
    echo "WAVE-1 exited at $(date -u +%FT%TZ). Proceeding with WAVE-2."
fi

echo ""
echo "============================================================"
echo "LAUNCHING WAVE-2 (sequential, single-thread FDTD per script)"
echo "============================================================"
date -u

# --- 1. BC-Trap-Composite 3-arm comparison -----------------------------
echo ""
echo "[1/3] Launching BC-Trap-Composite 3-arm (vacuum/monolithic/bmg)..."
date -u
if [ -f test_bc_trap_composite.py ]; then
    PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_bc_trap_composite.py \
        > logs/box2_wave2/test_bc_trap_composite.log 2>&1
    echo "[1/3] BC-Trap-Composite complete at $(date -u +%FT%TZ)"
else
    echo "[1/3] SKIPPED — test_bc_trap_composite.py not present."
fi

# --- 2. Photon-harvest 3-arm comparison --------------------------------
echo ""
echo "[2/3] Launching Photon-harvest 3-arm ({7}-prism Ti + Pd-Ni-P @ 29%)..."
date -u
if [ -f test_photon_harvest_composite.py ]; then
    PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_photon_harvest_composite.py \
        > logs/box2_wave2/test_photon_harvest_composite.log 2>&1
    echo "[2/3] Photon-harvest complete at $(date -u +%FT%TZ)"
else
    echo "[2/3] SKIPPED — test_photon_harvest_composite.py not present."
fi

# --- 3. JJ-CL-2 absorber-asymmetry (4 configs × 2 directions) ----------
echo ""
echo "[3/3] Launching JJ-CL-2 absorber-asymmetry (4 configs × 2 directions = 8 sims)..."
date -u
if [ -f test_jj_cl_2_absorber_asymmetry.py ]; then
    PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_jj_cl_2_absorber_asymmetry.py \
        > logs/box2_wave2/test_jj_cl_2_absorber_asymmetry.log 2>&1
    echo "[3/3] JJ-CL-2 complete at $(date -u +%FT%TZ)"
else
    echo "[3/3] SKIPPED — test_jj_cl_2_absorber_asymmetry.py not present."
fi

echo ""
echo "============================================================"
echo "WAVE-2 COMPLETE"
echo "============================================================"
date -u

echo ""
echo "Pull artifacts back to local:"
echo "  rsync -avz root@178.105.112.40:/root/tpu_resim_2026_05_09/results_bc_trap_composite/  results_bc_trap_composite_box2/"
echo "  rsync -avz root@178.105.112.40:/root/tpu_resim_2026_05_09/results_photon_harvest/      results_photon_harvest_box2/"
echo "  rsync -avz root@178.105.112.40:/root/tpu_resim_2026_05_09/results_jj_cl_2/             results_jj_cl_2_box2/"
echo ""
echo "Analysis plans: tests/PRE_PLANNED_ANALYSES.md §T-B2-7 (BC-Trap), §T-B2-8 (harvest), §T-B2-9 (JJ-CL-2)"
