#!/usr/bin/env python3
"""
R-15: phase angle vs spiral angle reconciliation on existing pair pickle.

Tests whether the joint-mode complex phase φ_BA (from BOX-2 phase-preserving
750-config pickle) and the spiral angle Δθ_AB (per R-12 spiral metric on
F_TRUE) are the same object expressed in different coordinates, or
genuinely independent.

READ-ONLY on existing data. No FDTD runs.

Inputs:
  - BOX-2 producer-fix pickle dir: data/results_test_jj_box2_producerfix/
    (or data/2026_05_14_pull/results_test_jj/ if already synced)
  - Per-config files expected:
      meta.json (drive params, shape names, topology)
      baselineA_vert_complex.npy, baselineB_vert_complex.npy (single-cavity)
      vert_spec_A_complex.npy, vert_spec_B_complex.npy (pair, phase-preserving)
      joint_spec_complex.npy (joint mode)
      freqs.npy

Outputs:
  - analyses/r15_phase_vs_spiral_angle/correlation_per_topology.json
  - analyses/r15_phase_vs_spiral_angle/scatter_aperture.png (if matplotlib)
  - analyses/r15_phase_vs_spiral_angle/scatter_near_field.png
  - analyses/r15_phase_vs_spiral_angle/scatter_shared_wall.png
"""

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path('/root/rhetroiluso/prometheus_research_group/geometric_wave_compute')
DATA_DIR_CANDIDATES = [
    ROOT / 'data/results_test_jj_box2_producerfix',
    ROOT / 'data/2026_05_14_pull/results_test_jj',
]
OUTPUT_DIR = ROOT / 'data/analyses/r15_phase_vs_spiral_angle'

# φ from R-14 (cell-layer K=2)
PHI = 1.618033988749895
TAU_K_CELL = PHI


def find_data_dir():
    for d in DATA_DIR_CANDIDATES:
        if d.exists() and any(d.iterdir()):
            return d
    return None


def extract_dominant_peak(spec_complex, freqs):
    """Find the bin index of max |spec|, return (freq, complex_value)."""
    mag = np.abs(spec_complex)
    if mag.ndim == 2:  # (n_probes, n_freq) → sum over probes
        mag = mag.sum(axis=0)
    if mag.ndim == 3:  # (n_probes, n_freq, n_components) → reduce
        mag = mag.sum(axis=(0, 2))
    if len(mag) == 0:
        return None, None
    # Drop DC bin to avoid the bicone collapse artifact per
    # [[feedback_verify_summary_stats_against_raw]]
    if len(mag) > 5:
        mag[0] = 0
    peak_idx = int(np.argmax(mag))
    return float(freqs[peak_idx]), complex(np.atleast_1d(np.asarray(spec_complex).flatten())[peak_idx])


def extract_per_cavity_phase(spec_complex, peak_idx):
    """Return circular-mean phase across probes at the peak bin."""
    arr = np.asarray(spec_complex)
    if arr.ndim == 2:
        col = arr[:, peak_idx]
    elif arr.ndim == 3:
        col = arr[:, peak_idx, :].mean(axis=-1)
    else:
        col = arr.flatten()[peak_idx:peak_idx+1]
    if len(col) == 0:
        return None
    # Circular mean
    return float(np.angle(np.mean(np.exp(1j * np.angle(col)))))


def analyze_config(config_dir):
    """Analyze one pair config dir; return dict or None on error."""
    meta_path = config_dir / 'meta.json'
    if not meta_path.exists():
        return None
    try:
        meta = json.loads(meta_path.read_text())
    except Exception:
        return None
    # Extract topology from config dirname (pattern matches existing producers)
    name = config_dir.name
    topology = None
    for t in ('aperture', 'near_field', 'shared_wall'):
        if t in name:
            topology = t
            break
    if not topology:
        return None

    # Load freqs
    freqs_path = config_dir / 'freqs.npy'
    if not freqs_path.exists():
        return None
    freqs = np.load(freqs_path)

    # Load baselines (per-cavity, no neighbor)
    base_A_path = config_dir / 'baselineA_vert_complex.npy'
    base_B_path = config_dir / 'baselineB_vert_complex.npy'
    if not (base_A_path.exists() and base_B_path.exists()):
        return None
    base_A = np.load(base_A_path)
    base_B = np.load(base_B_path)

    F_TRUE_A, _ = extract_dominant_peak(base_A, freqs)
    F_TRUE_B, _ = extract_dominant_peak(base_B, freqs)
    if F_TRUE_A is None or F_TRUE_B is None or F_TRUE_A <= 0 or F_TRUE_B <= 0:
        return None

    # Spiral angle per R-12
    delta_theta_AB = 2 * math.pi * math.log(F_TRUE_B / F_TRUE_A) / math.log(TAU_K_CELL)
    delta_theta_wrapped = delta_theta_AB % (2 * math.pi)
    if delta_theta_wrapped > math.pi:
        delta_theta_wrapped -= 2 * math.pi

    # Load pair (joint) probes
    pair_A_path = config_dir / 'vert_spec_A_complex.npy'
    pair_B_path = config_dir / 'vert_spec_B_complex.npy'
    if not (pair_A_path.exists() and pair_B_path.exists()):
        return None
    pair_A = np.load(pair_A_path)
    pair_B = np.load(pair_B_path)
    f_joint, _ = extract_dominant_peak(pair_A + pair_B, freqs)
    joint_peak_idx = int(np.argmin(np.abs(freqs - f_joint)))

    phase_A = extract_per_cavity_phase(pair_A, joint_peak_idx)
    phase_B = extract_per_cavity_phase(pair_B, joint_peak_idx)
    if phase_A is None or phase_B is None:
        return None
    phi_BA = phase_B - phase_A
    phi_BA_wrapped = ((phi_BA + math.pi) % (2 * math.pi)) - math.pi

    return {
        'config': name,
        'topology': topology,
        'F_TRUE_A': F_TRUE_A,
        'F_TRUE_B': F_TRUE_B,
        'F_ratio': F_TRUE_B / F_TRUE_A,
        'delta_theta_spiral': delta_theta_wrapped,
        'phi_BA_joint': phi_BA_wrapped,
        'F_joint_peak': f_joint,
    }


def main():
    data_dir = find_data_dir()
    if data_dir is None:
        print("ERROR: No data dir found yet. BOX-2 pickle may not be synced.")
        print("Candidates checked:")
        for c in DATA_DIR_CANDIDATES:
            print(f"  {c} exists={c.exists()}")
        sys.exit(1)

    print(f"Analyzing configs in {data_dir}...")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    rows = []
    config_dirs = sorted(
        [d for d in data_dir.iterdir() if d.is_dir() and not d.name.startswith('_')]
    )
    print(f"Found {len(config_dirs)} candidate dirs")

    n_ok, n_skip = 0, 0
    for cd in config_dirs:
        r = analyze_config(cd)
        if r is None:
            n_skip += 1
            continue
        rows.append(r)
        n_ok += 1

    print(f"Analyzed {n_ok} configs; skipped {n_skip}")

    # Per-topology correlation
    per_topo = {}
    for topo in ('aperture', 'near_field', 'shared_wall'):
        topo_rows = [r for r in rows if r['topology'] == topo]
        if not topo_rows:
            per_topo[topo] = {'n_configs': 0}
            continue
        dt = np.array([r['delta_theta_spiral'] for r in topo_rows])
        pb = np.array([r['phi_BA_joint'] for r in topo_rows])
        # Linear correlation
        if len(dt) > 2:
            r_pearson = float(np.corrcoef(dt, pb)[0, 1])
            r_anti = float(np.corrcoef(dt, -pb)[0, 1])
            r_shifted = float(np.corrcoef(dt,
                ((pb + math.pi) % (2 * math.pi)) - math.pi)[0, 1])
        else:
            r_pearson = r_anti = r_shifted = None
        per_topo[topo] = {
            'n_configs': len(topo_rows),
            'pearson_phi_BA_vs_delta_theta': r_pearson,
            'pearson_phi_BA_vs_neg_delta_theta': r_anti,
            'pearson_phi_BA_vs_delta_theta_plus_pi': r_shifted,
            'mean_phi_BA': float(np.mean(pb)),
            'std_phi_BA': float(np.std(pb)),
            'mean_delta_theta': float(np.mean(dt)),
            'std_delta_theta': float(np.std(dt)),
        }

    summary = {
        'date': '2026-05-15',
        'data_dir': str(data_dir),
        'n_configs_total': n_ok,
        'n_configs_skipped': n_skip,
        'phi_used_for_K2_spiral': PHI,
        'per_topology': per_topo,
        'predictions_pre_registered': {
            'aperture': 'pearson_phi_BA_vs_delta_theta should be positive (single-path identity)',
            'near_field': 'pearson_phi_BA_vs_delta_theta may be negative or shifted by pi (multi-path phi-inversion per HPC-014)',
            'shared_wall': 'similar to near_field with PEC walls; gated on wall-material tests',
        },
    }

    out_path = OUTPUT_DIR / 'correlation_per_topology.json'
    out_path.write_text(json.dumps(summary, indent=2))
    print(f"Wrote {out_path}")

    # Save per-config rows for downstream
    rows_path = OUTPUT_DIR / 'per_config_rows.json'
    rows_path.write_text(json.dumps(rows, indent=2))
    print(f"Wrote {rows_path}  ({len(rows)} rows)")

    # Verdict (honest-negative-aware)
    print("\n=== R-15 verdict ===")
    for topo, stats in per_topo.items():
        if stats['n_configs'] == 0:
            print(f"  {topo}: NO DATA")
            continue
        r = stats.get('pearson_phi_BA_vs_delta_theta')
        if r is None:
            print(f"  {topo}: n={stats['n_configs']} insufficient for correlation")
            continue
        sign = "POSITIVE" if r > 0.3 else "NEGATIVE" if r < -0.3 else "WEAK/NULL"
        print(f"  {topo}: n={stats['n_configs']}  pearson={r:.3f}  ({sign})")
    print("\nIf aperture is POSITIVE and near_field is NEGATIVE / SHIFTED, R-15 confirms")
    print("the topology-class split predicted by HPC-014.")
    print("If ALL are NULL: spiral metric (R-12) may need revision OR the existing")
    print("pickle's drive-asymmetry signal dominates (per Thread 31 findings).")


if __name__ == '__main__':
    main()
