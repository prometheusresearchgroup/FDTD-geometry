#!/bin/bash
# queue_t17_after_pilot.sh
#
# Polls every 60s for the T-13 pilot process to complete (test_t13_comprehensive_sweep
# with log at logs/t13_pilot.log). Once the pilot is gone, launches T-17 Phase 2.
#
# Per gotcha_queue_set_e_kills_wave: NO `set -e`. Single failures must not abort
# the orchestrator. Each launched python step is wrapped in if/then for exit-
# code logging.

cd /root/tpu_resim_2026_05_09 || { echo "cd failed"; exit 1; }
mkdir -p logs

log_master() {
    # Append to the orchestrator's own master log (stdout will be redirected
    # to logs/t17_queue_master.log by the launching nohup).
    echo "[$(date -Iseconds)] $*"
}

PILOT_LOG="logs/t13_pilot.log"
# Match the actual python invocation only — `python.* test_t13_comprehensive_sweep.py`.
# Plain "test_t13_comprehensive_sweep" would also match shell heredocs / SSH
# argvs that mention the script name in non-pilot contexts.
PILOT_PROC_PATTERN="python.*test_t13_comprehensive_sweep\.py"

log_master "queue_t17_after_pilot.sh started"
log_master "Watching for pilot completion (pattern: ${PILOT_PROC_PATTERN})"

# Poll every 60s for pilot to disappear
poll_count=0
while true; do
    # pgrep -f returns nonzero if no match; suppress its stderr
    if pgrep -af "${PILOT_PROC_PATTERN}" >/dev/null 2>&1; then
        # Still running — wait
        poll_count=$((poll_count + 1))
        if [ $((poll_count % 10)) -eq 1 ]; then
            # Every 10 polls (~10 min) log progress
            pilot_pids=$(pgrep -f "${PILOT_PROC_PATTERN}" | tr '\n' ',' | sed 's/,$//')
            log_master "Pilot still running (poll #${poll_count}, pids=${pilot_pids})"
            if [ -f "${PILOT_LOG}" ]; then
                tail_line=$(tail -1 "${PILOT_LOG}" 2>/dev/null)
                log_master "  pilot last line: ${tail_line}"
            fi
        fi
        sleep 60
        continue
    fi
    # No matching process — pilot is gone
    log_master "Pilot process no longer running. Proceeding to T-17 Phase 2 launch."
    break
done

# Brief pause to let any final filesystem writes settle
sleep 5

# Launch T-17 Phase 2
T17_LOG="logs/t17_phase2.log"
log_master "Launching T-17 Phase 2: python3 -u test_t17_phase2_dim_speed.py --workers 16"
log_master "T-17 Phase 2 log: ${T17_LOG}"

if python3 -u test_t17_phase2_dim_speed.py --workers 16 > "${T17_LOG}" 2>&1; then
    log_master "T-17 Phase 2 launched (exit 0)"
else
    rc=$?
    log_master "T-17 Phase 2 exited rc=${rc}"
fi

log_master "queue_t17_after_pilot.sh complete"
