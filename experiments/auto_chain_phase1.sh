#!/bin/bash
# Auto-chain Test JJ Phase 1 scopes sequentially.
# Sequence: initial_dense → topology_compare → full_phase1
# Each scope only launches AFTER the previous one completes.
# Idempotent: do_config skips already-done configs, so re-running is safe.

set -u
cd /root/tpu_resim_2026_05_09
LOGFILE="/root/tpu_resim_2026_05_09/logs/test_jj_phase1.log"

wait_for_current_phase1() {
    local matchpat="$1"
    local started="$(date)"
    echo "[${started}] auto_chain: waiting for any process matching ${matchpat} to exit..." | tee -a "${LOGFILE}"
    while pgrep -f "${matchpat}" > /dev/null 2>&1; do
        sleep 60
    done
    echo "[$(date)] auto_chain: no process matching ${matchpat}. Proceeding." | tee -a "${LOGFILE}"
}

run_scope() {
    local scope="$1"
    echo "" | tee -a "${LOGFILE}"
    echo "==========================================" | tee -a "${LOGFILE}"
    echo "[$(date)] auto_chain: launching scope=${scope}" | tee -a "${LOGFILE}"
    echo "==========================================" | tee -a "${LOGFILE}"
    python3 -u /root/tpu_resim_2026_05_09/test_jj_fibonacci_stack.py \
        --phase1 "${scope}" --workers 8 2>&1 | tee -a "${LOGFILE}"
    echo "[$(date)] auto_chain: scope=${scope} COMPLETE." | tee -a "${LOGFILE}"
}

echo "[$(date)] auto_chain: starting." | tee -a "${LOGFILE}"

# 1) wait for current initial_dense run to finish
wait_for_current_phase1 "python3.*test_jj.*--phase1"

# 2) run initial_dense (idempotent — skips any already-done configs)
run_scope "initial_dense"

# 3) run topology_compare (octa+octa at all 3 topologies, same drive grid)
run_scope "topology_compare"

# 4) run full_phase1 (5 same-shape pairs across all 3 topologies)
run_scope "full_phase1"

echo "[$(date)] auto_chain: ALL SCOPES COMPLETE." | tee -a "${LOGFILE}"
