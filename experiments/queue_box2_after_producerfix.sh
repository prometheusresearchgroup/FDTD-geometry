#!/usr/bin/env bash
# BOX-2 (Hetzner CPX62 at 178.105.112.40) queue orchestrator.
#
# Polls for the JJ phase-1 producer-fix re-run (PID 5963) to complete, then
# fires F9 → F1 → HPC-039 → F2 → F3 sequentially with 16 workers each. This
# is the "fill BOX-2 to capacity" queue per user 2026-05-14 — NO overlap with
# BOX-1's current pipeline (JJ phase-1 → wall-material → 6-test new battery).
#
# Queue contents (priority order):
#   1. F9  test_f9_prism_13_cipher_entry.py          ~30 min   prism_13fold cipher_v12 entry (closes CMT v2 fallback for 56/682 configs)
#   2. F1  test_jj_fibonacci_stack.py --phase1 hetero_pair    ~3 hr    hetero-pair JJ sweep (tests cipher BF differentiation; CMT v2 found combine_with_te11 collapses on HOMO)
#   3. HPC-039 test_hpc_039_seven_fold_phase_preserving.py    ~2 hr    re-run with phase-preserving probes, tightens {7}-fold novelty claim
#   4. F2  test_polyhedral_5d_k5_drive.py            ~6 hr    full 619-shape coverage at K=5 driving (closes Thread 25 partial coverage)
#   5. F3  test_polyhedral_6d_k8_drive.py            ~6 hr    same at K=8 driving (τ ≈ 1.928)
#
# Total queue wallclock: ~17-18 hr at 16 workers, ~€1.55-1.66 incremental.
#
# Why these 5: each leverages the patched producer (vector probes + complex FFT
# + Ez raw trace) AND fills empirical gaps surfaced by 2026-05-14 analyses
# (CMT v2 failure modes A+C, Thread 25 partial coverage, prism_7 lock validation).
# All target the BOX-2-only path; do not duplicate BOX-1's queued work.
#
# Output:
#   logs/box2_queue/<test>.log              per-test stdout
#   logs/box2_queue/queue_master.log        this script's own log
#   results_<test_name>/ or cipher_v12/<subdir>/  per-test results

set -e

cd /root/tpu_resim_2026_05_09
mkdir -p logs/box2_queue

MASTER_LOG="logs/box2_queue/queue_master.log"
exec > >(tee -a "$MASTER_LOG") 2>&1

echo "============================================================"
echo "BOX-2 QUEUE — fires after JJ phase-1 producer-fix re-run"
echo "============================================================"
echo "Started at $(date -u +%FT%TZ)"
echo ""

# --- Wait for the JJ phase-1 producer-fix re-run to complete -----------
# The JJ producer-fix re-run was launched as PID 5963 (per session log
# 2026-05-15). If that PID is gone but a different test_jj_fibonacci
# process is still running, fall back to that.

PRODUCERFIX_PID=$(pgrep -f "test_jj_fibonacci_stack.py --phase1 full_phase1" | sort -n | head -1)

if [ -z "$PRODUCERFIX_PID" ]; then
    echo "WARNING: No JJ phase-1 producer-fix process detected."
    echo "         Either it already completed, or it was never launched."
    echo "         Proceeding immediately. (If this is wrong, abort with Ctrl-C.)"
    sleep 10
else
    PROC_CMD=$(ps -p "$PRODUCERFIX_PID" -o cmd= 2>/dev/null | head -c 120)
    echo "Waiting on JJ phase-1 producer-fix PID $PRODUCERFIX_PID: $PROC_CMD"
    while kill -0 "$PRODUCERFIX_PID" 2>/dev/null; do
        # Surface progress from rolling summary.
        N_DONE=$(wc -l < results_test_jj/rolling_summary.csv 2>/dev/null || echo "?")
        echo "  $(date -u +%FT%TZ) producer-fix still running, $N_DONE/750 configs done, load: $(uptime | awk -F'load average:' '{print $2}')"
        sleep 300
    done
    echo "JJ phase-1 producer-fix exited at $(date -u +%FT%TZ). Proceeding with BOX-2 queue."
fi

echo ""
echo "============================================================"
echo "LAUNCHING BOX-2 QUEUE (sequential, 16 workers each)"
echo "============================================================"
date -u

# --- 1. F9: prism_13fold cipher_v12 entry generator ---------------------
# Closes the CMT v2 fallback for 56/682 configs that currently fall back to
# v1 TE11 because no prism_13fold heatmap exists in cipher_v12. Small
# (~30 min); produces ~7 distortion entries to cipher_v12/fdtd_results_rotational/
echo ""
echo "[1/5] Launching F9 — prism_13fold cipher_v12 entry generator..."
date -u
if [ -f test_f9_prism_13_cipher_entry.py ]; then
    PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_f9_prism_13_cipher_entry.py \
        --workers 16 \
        > logs/box2_queue/test_f9_prism_13_cipher_entry.log 2>&1
    echo "[1/5] F9 prism_13 cipher entry complete at $(date -u +%FT%TZ)"
else
    echo "[1/5] SKIPPED — script test_f9_prism_13_cipher_entry.py not yet present."
fi

# --- 2. F1: hetero-pair JJ sweep ----------------------------------------
# Tests cipher BF differentiation that CMT v2 couldn't validate on HOMO-only
# 682 pickle. ~270 configs at 16 workers ≈ 2.8 hr. Uses the patched producer
# with the new hetero_pair scope (added 2026-05-14).
echo ""
echo "[2/5] Launching F1 — hetero-pair JJ sweep..."
date -u
PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_jj_fibonacci_stack.py \
    --phase1 hetero_pair --workers 16 \
    > logs/box2_queue/test_jj_hetero_pair.log 2>&1
echo "[2/5] F1 hetero-pair sweep complete at $(date -u +%FT%TZ)"

# --- 3. HPC-039: {7}-fold uniqueness re-run with phase-preserving probes -
# Re-runs HPC-039 with the new complex-FFT/Ez-trace data. Tightens the
# {7}-fold envelope-lock novelty claim by confirming with phase data.
echo ""
echo "[3/5] Launching HPC-039 — {7}-fold uniqueness with phase-preserving probes..."
date -u
if [ -f test_hpc_039_seven_fold_phase_preserving.py ]; then
    PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_hpc_039_seven_fold_phase_preserving.py \
        --workers 16 \
        > logs/box2_queue/test_hpc_039.log 2>&1
    echo "[3/5] HPC-039 phase-preserving re-run complete at $(date -u +%FT%TZ)"
else
    echo "[3/5] SKIPPED — script test_hpc_039_seven_fold_phase_preserving.py not yet present."
fi

# --- 4. F2: 5D polyhedral sweep -----------------------------------------
# Full 619-shape coverage at K=5 driving (1.755 ratio). Closes Thread 25
# partial coverage (currently only 102 atom-archetype variants at 5D/6D).
echo ""
echo "[4/5] Launching F2 — 5D polyhedral sweep at K=5 driving..."
date -u
if [ -f test_polyhedral_5d_k5_drive.py ]; then
    PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_polyhedral_5d_k5_drive.py \
        --workers 16 \
        --db /root/rhetroiluso/project_prometheus/research_data_raw/hpc_results/geometric_master_database_extended.json \
        > logs/box2_queue/test_polyhedral_5d_k5_drive.log 2>&1
    echo "[4/5] F2 5D polyhedral sweep complete at $(date -u +%FT%TZ)"
else
    echo "[4/5] SKIPPED — script test_polyhedral_5d_k5_drive.py not yet present."
fi

# --- 5. F3: 6D polyhedral sweep -----------------------------------------
# Same as F2 at K=8 driving (tribonacci constant ≈ 1.8393 — matches
# atom_freq_sweep dim_ratio per finding doc 25). Extended 619-shape db.
echo ""
echo "[5/5] Launching F3 — 6D polyhedral sweep at K=8 driving..."
date -u
if [ -f test_polyhedral_6d_k8_drive.py ]; then
    PYTHONPATH=/root/tpu_resim_2026_05_09 nohup python3 -u test_polyhedral_6d_k8_drive.py \
        --workers 16 \
        --db /root/rhetroiluso/project_prometheus/research_data_raw/hpc_results/geometric_master_database_extended.json \
        > logs/box2_queue/test_polyhedral_6d_k8_drive.log 2>&1
    echo "[5/5] F3 6D polyhedral sweep complete at $(date -u +%FT%TZ)"
else
    echo "[5/5] SKIPPED — script test_polyhedral_6d_k8_drive.py not yet present."
fi

echo ""
echo "============================================================"
echo "BOX-2 QUEUE COMPLETE"
echo "============================================================"
date -u
echo "Total elapsed: see logs/box2_queue/queue_master.log timestamps."
echo ""
echo "Next steps (pull artifacts back to local):"
echo "  rsync -avz root@178.105.112.40:/root/tpu_resim_2026_05_09/results_test_jj/  results_test_jj_box2/"
echo "  rsync -avz root@178.105.112.40:/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_rotational/rot_*_prism_13fold.json  /root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_rotational/"
echo "  rsync -avz root@178.105.112.40:/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_5d/  /root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_5d/"
echo "  rsync -avz root@178.105.112.40:/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_6d/  /root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_6d/"
