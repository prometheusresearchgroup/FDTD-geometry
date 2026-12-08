#!/usr/bin/env bash
# ============================================================================
# Hetzner sync — push 2026-05-14 session deliverables to the Hetzner box.
# ----------------------------------------------------------------------------
# WHEN TO RUN: after JJ phase-1 closes on Hetzner (~ETA 2026-05-15 ~00:00 UTC).
# WHY: pushing engine + new test scripts mid-JJ-run risks confusing the worker
#      pool. JJ phase-1 is the only thing currently writing files in the same
#      directory. After JJ exits, the wall-material chain (sigma -> FSS ->
#      Plasma) auto-launches via queue_wall_material_tests_after_jj.sh; the
#      new battery launches AFTER that via queue_new_battery_after_wall_material.sh.
#      The new battery script needs the engine extension + 7 test scripts +
#      pickle to be present on Hetzner before it fires.
#
# WHAT THIS SCRIPT DOES:
#   1. Pre-flight: SSH connectivity check
#   2. (Optional) check whether JJ phase-1 is still running on Hetzner
#   3. Push engine extension (tpu_resim_engine_v2.py) — additive, low risk
#   4. Push engine smoke test (tests/test_engine_v2_phase_preserving_probes.py)
#   5. Push 7 new test scripts (bicone re-sim, cycle steady-state, CL-3
#      analysis, Dir-1/2/3, CL-1)
#   6. Push CMT predictor + populator scripts (Layer-2 analytical work)
#   7. Push queue orchestration script (queue_new_battery_after_wall_material.sh)
#   8. Verify on Hetzner: run engine smoke test + syntax check on all scripts
#   9. (Optional, requires --launch flag) launch the new orchestrator
#
# WHAT THIS SCRIPT DOES NOT DO:
#   - Push the JJ fingerprints pickle (Hetzner is the SOURCE of that data;
#     pushing local copy could overwrite newer data)
#   - Modify any existing Hetzner script (per "do not touch wall-material
#     queue script" guidance)
#   - Use --delete on rsync (never remove files from Hetzner)
#
# USAGE:
#   bash sync_to_hetzner_at_jj_closure.sh                  # dry-run by default
#   bash sync_to_hetzner_at_jj_closure.sh --execute        # actually push
#   bash sync_to_hetzner_at_jj_closure.sh --execute --launch  # push and launch new battery
#
# IDEMPOTENT: safe to re-run; rsync only touches changed files.
# ============================================================================

set -e
set -u

# ---------- Configuration -------------------------------------------------
HETZNER_HOST="<BOX1_IP>"
HETZNER_USER="root"
REMOTE_DIR="/root/tpu_resim_2026_05_09"
LOCAL_DIR="/root/tpu_resim_2026_05_09"

# Default to dry-run for safety. Pass --execute to actually push.
DRY_RUN_FLAG="--dry-run"
LAUNCH=0
for arg in "$@"; do
    case "$arg" in
        --execute) DRY_RUN_FLAG="" ;;
        --launch) LAUNCH=1 ;;
        --help|-h)
            grep "^#" "$0" | head -50
            exit 0
            ;;
    esac
done

if [ -n "$DRY_RUN_FLAG" ]; then
    echo "============================================================"
    echo "DRY-RUN MODE — no files will actually be pushed."
    echo "Re-run with --execute to perform the actual sync."
    echo "============================================================"
fi
echo ""
echo "Target: ${HETZNER_USER}@${HETZNER_HOST}:${REMOTE_DIR}"
echo "Source: ${LOCAL_DIR}"
echo ""

# ---------- Step 1: SSH connectivity --------------------------------------
echo "[1/9] Checking SSH connectivity..."
if ! ssh -o ConnectTimeout=10 -o BatchMode=yes \
        "${HETZNER_USER}@${HETZNER_HOST}" "echo OK" 2>/dev/null; then
    echo "ERROR: SSH to ${HETZNER_USER}@${HETZNER_HOST} failed."
    echo "Check: SSH key configured? VPN/firewall?"
    echo "       ssh ${HETZNER_USER}@${HETZNER_HOST} 'echo OK'"
    exit 1
fi
echo "  OK"
echo ""

# ---------- Step 2: JJ status check ---------------------------------------
echo "[2/9] Checking Hetzner JJ phase-1 status..."
JJ_STATUS=$(ssh "${HETZNER_USER}@${HETZNER_HOST}" \
    'pgrep -f "auto_chain_phase1.sh|test_jj_fibonacci_stack.py.*--phase1" | head -1' \
    2>/dev/null || echo "")
if [ -n "$JJ_STATUS" ]; then
    echo "  WARNING: JJ phase-1 still running (PID $JJ_STATUS)."
    echo "  The engine extension is additive (new methods only) so the push is"
    echo "  safe in principle, but better practice is to wait for JJ to close."
    echo "  Continue anyway? [y/N]"
    read -r answer
    [ "$answer" != "y" ] && [ "$answer" != "Y" ] && exit 0
else
    echo "  JJ phase-1 not running. Safe to proceed."
fi
echo ""

# ---------- Step 3: Engine extension --------------------------------------
echo "[3/9] Pushing engine extension..."
rsync -avz $DRY_RUN_FLAG \
    "${LOCAL_DIR}/tpu_resim_engine_v2.py" \
    "${HETZNER_USER}@${HETZNER_HOST}:${REMOTE_DIR}/" 2>&1 | tail -5
echo ""

# ---------- Step 4: Engine smoke test -------------------------------------
echo "[4/9] Pushing engine smoke test..."
ssh "${HETZNER_USER}@${HETZNER_HOST}" "mkdir -p ${REMOTE_DIR}/tests" 2>/dev/null || true
rsync -avz $DRY_RUN_FLAG \
    "${LOCAL_DIR}/tests/test_engine_v2_phase_preserving_probes.py" \
    "${HETZNER_USER}@${HETZNER_HOST}:${REMOTE_DIR}/tests/" 2>&1 | tail -5
echo ""

# ---------- Step 5: 7 new test scripts ------------------------------------
echo "[5/9] Pushing 7 new test scripts..."
rsync -avz $DRY_RUN_FLAG \
    "${LOCAL_DIR}/test_jj_bicone_resim_symmetric.py" \
    "${LOCAL_DIR}/test_jj_cycle_prism11_steadystate.py" \
    "${LOCAL_DIR}/analyze_jj_completion_latch_existing.py" \
    "${LOCAL_DIR}/test_jj_dir_3_delay_loop.py" \
    "${LOCAL_DIR}/test_jj_dir_2_knacci_crow.py" \
    "${LOCAL_DIR}/test_jj_dir_1_fmo_ladder.py" \
    "${LOCAL_DIR}/test_jj_cl_1_fink_mirror.py" \
    "${HETZNER_USER}@${HETZNER_HOST}:${REMOTE_DIR}/" 2>&1 | tail -10
echo ""

# ---------- Step 6: CMT predictor + populator -----------------------------
echo "[6/9] Pushing CMT predictor + populator..."
rsync -avz $DRY_RUN_FLAG \
    "${LOCAL_DIR}/cmt_predictor.py" \
    "${LOCAL_DIR}/cmt_predictor_v2.py" \
    "${LOCAL_DIR}/validate_cmt_predictor.py" \
    "${LOCAL_DIR}/validate_cmt_predictor_v2.py" \
    "${LOCAL_DIR}/populate_pair_notation_v4.py" \
    "${HETZNER_USER}@${HETZNER_HOST}:${REMOTE_DIR}/" 2>&1 | tail -5
echo ""

# ---------- Step 7: Queue orchestration script ----------------------------
echo "[7/9] Pushing queue orchestration script..."
rsync -avz $DRY_RUN_FLAG \
    "${LOCAL_DIR}/queue_new_battery_after_wall_material.sh" \
    "${HETZNER_USER}@${HETZNER_HOST}:${REMOTE_DIR}/" 2>&1 | tail -5
ssh "${HETZNER_USER}@${HETZNER_HOST}" \
    "chmod +x ${REMOTE_DIR}/queue_new_battery_after_wall_material.sh" 2>/dev/null || true
echo ""

# ---------- Step 8: Verify on Hetzner -------------------------------------
if [ -z "$DRY_RUN_FLAG" ]; then
    echo "[8/9] Verifying on Hetzner: smoke test + syntax check..."
    ssh "${HETZNER_USER}@${HETZNER_HOST}" "cd ${REMOTE_DIR} && \
        python3 tests/test_engine_v2_phase_preserving_probes.py 2>&1 | tail -10 && \
        echo '--- Syntax check ---' && \
        for f in test_jj_bicone_resim_symmetric.py test_jj_cycle_prism11_steadystate.py \
                 analyze_jj_completion_latch_existing.py test_jj_dir_3_delay_loop.py \
                 test_jj_dir_2_knacci_crow.py test_jj_dir_1_fmo_ladder.py \
                 test_jj_cl_1_fink_mirror.py cmt_predictor.py cmt_predictor_v2.py \
                 populate_pair_notation_v4.py; do \
            python3 -c \"import ast; ast.parse(open('\$f').read())\" 2>&1 && echo \"OK \$f\" || echo \"FAIL \$f\"; \
        done"
else
    echo "[8/9] Skipping verification in dry-run mode."
fi
echo ""

# ---------- Step 9: Optional launch ---------------------------------------
if [ "$LAUNCH" -eq 1 ] && [ -z "$DRY_RUN_FLAG" ]; then
    echo "[9/9] Launching new battery orchestrator..."
    ssh "${HETZNER_USER}@${HETZNER_HOST}" \
        "cd ${REMOTE_DIR} && mkdir -p logs/new_battery && \
         nohup bash queue_new_battery_after_wall_material.sh \
            > logs/new_battery/queue_master_outer.log 2>&1 &"
    echo "  Launched. Check progress with:"
    echo "  ssh ${HETZNER_USER}@${HETZNER_HOST} 'tail -f ${REMOTE_DIR}/logs/new_battery/queue_master_outer.log'"
elif [ "$LAUNCH" -eq 1 ]; then
    echo "[9/9] --launch was specified but in dry-run mode; skipping."
    echo "      Re-run with --execute --launch to actually launch."
else
    echo "[9/9] Not launching orchestrator (no --launch flag)."
    echo "      To launch manually after this script:"
    echo "      ssh ${HETZNER_USER}@${HETZNER_HOST} \\"
    echo "        'cd ${REMOTE_DIR} && nohup bash queue_new_battery_after_wall_material.sh > logs/new_battery/queue_master_outer.log 2>&1 &'"
fi

echo ""
echo "============================================================"
if [ -n "$DRY_RUN_FLAG" ]; then
    echo "DRY-RUN COMPLETE. No files were actually pushed."
    echo "Re-run with --execute (and optionally --launch) to perform the actual sync."
else
    echo "SYNC COMPLETE."
fi
echo "============================================================"
