#!/bin/bash
# Launch B-suite (B1/B2/B3/B4) in parallel; defer C1 by an initial sleep
# to avoid all 5 starting at the same instant.
#
# Concurrency plan:
#   Test U is already running (user said PID 2686411, 1 core).
#   B1, B2, B3, B4 launch in parallel (~4 cores).
#   C1 (256^3 single-process) starts after a 60-second delay so the
#   B-suite has initialized before C1 grabs memory. C1 is single-core
#   but memory-heavy; the 8-core box has plenty of RAM for all.
#
# All processes get nohup + numpy single-thread pin so BLAS doesn't
# fan out across cores.

cd /root/tpu_resim_2026_05_09

export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1

mkdir -p logs/phase_bc
echo "=== Launching B/C suite at $(date -Is) ===" | tee -a logs/phase_bc/launch.log

declare -a B_TESTS=(
  "test_b1_k2_extended.py"
  "test_b2_drive_mode.py"
  "test_b3_amplitude_linearity.py"
  "test_b4_q_vs_f.py"
)

for t in "${B_TESTS[@]}"; do
  base="${t%.py}"
  log="logs/phase_bc/${base}.log"
  echo "=== ${base} launched $(date -Is) ===" >> "$log"
  nohup python3 -u "$t" >> "$log" 2>&1 &
  pid=$!
  echo "  ${t}  PID=${pid}  log=${log}" | tee -a logs/phase_bc/launch.log
done

echo "B-suite launched. Sleeping 60s then launching C1 (256^3, heavy)..." | tee -a logs/phase_bc/launch.log
sleep 60

log_c="logs/phase_bc/test_c1_256_g2.log"
echo "=== test_c1_256_g2 launched $(date -Is) ===" >> "$log_c"
nohup python3 -u "test_c1_256_g2.py" >> "$log_c" 2>&1 &
pid_c=$!
echo "  test_c1_256_g2.py  PID=${pid_c}  log=${log_c}" | tee -a logs/phase_bc/launch.log
echo "All 5 launched. Monitor with: pgrep -af 'python3 .*test_(b[1-4]|c1)' or tail -f logs/phase_bc/*.log" | tee -a logs/phase_bc/launch.log
