#!/bin/bash
# Launch TEST U — Fibonacci-pair drive sweep.
cd /root/tpu_resim_2026_05_09
mkdir -p logs/phase1 results_test_u
LOG=logs/phase1/test_u.log
echo "=== TEST U launched $(date -Is) ===" >> "$LOG"
nohup python3 -u test_u_fibonacci_drive_sweep.py >> "$LOG" 2>&1 &
PID=$!
echo "PID=$PID"
echo "PID=$PID started $(date -Is)" >> "$LOG"
