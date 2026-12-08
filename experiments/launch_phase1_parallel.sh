#!/bin/bash
# Launch Phase 1 sims in parallel on Hetzner (8 cores).
# Each test script gets its own log file. nohup so ssh-detach is safe.

cd /root/tpu_resim_2026_05_09

# Pin numpy threads to 1 per process so 7 parallel processes don't fight over BLAS threads
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1

mkdir -p logs/phase1

# Order: smallest/fastest first. The 192^3 in G and the 75-run sweep in N are the long pole.
declare -a TESTS=(
  "test_j_sphere_analytic_validation.py"
  "test_k_vertex_independence.py"
  "test_l_fine_duty_sweep.py"
  "test_m_source_vs_cavity_dip.py"
  "test_g_convergence_study.py"
  "test_h_fabrication_tolerance.py"
  "test_n_statistical_replication.py"
)

echo "Launching ${#TESTS[@]} tests in parallel at $(date)"
for t in "${TESTS[@]}"; do
  base="${t%.py}"
  log="logs/phase1/${base}.log"
  nohup python3 -u "$t" > "$log" 2>&1 &
  pid=$!
  echo "  $t  PID=$pid  log=$log"
done

echo "All launched. Wait with: pgrep -af 'python3 .*test_' or tail -f logs/phase1/*.log"
