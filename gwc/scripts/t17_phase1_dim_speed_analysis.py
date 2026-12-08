#!/usr/bin/env python3
"""
T-17 Phase 1: empirical test of TLT dim-regime effective propagation speeds
on existing 750-config BOX-2 homo-pair pickle.

Per `tests/test_t17_description.md` pre-registration. Method: extract group
delay between cavity-A and cavity-B raw Ez traces, compute effective speed
v_eff = d_AB / t_group_delay, compare against c per dim regime.

Phase 1 source data is all 3D-regime (octa, bicone, prism_7/11/13). All
should return v_eff ≈ c if methodology is sound AND 3D prediction holds.
This is a methodology validation pass before Phase 2 (1D / 2D / 4D sweep).

Honest-negative aware: if Phase 1 doesn't return c for 3D shapes, the
method has a problem (per F1). If it returns 3D ≈ c, Phase 2 is greenlit.
"""

import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np


C_VACUUM = 2.998e8  # m/s
C_LADDER = {
    '1D': 0.749e8,
    '2D': 1.874e8,
    '3D': 2.998e8,
    '4D': 4.872e8,
    '5D': 7.869e8,
}

ROOT = Path('/root/rhetroiluso/prometheus_research_group/geometric_wave_compute')
DATA_DIR = ROOT / 'data/results_test_jj_box2_producerfix'
OUTPUT_DIR = ROOT / 'data/analyses/t17_phase1_dim_speed'


def cavity_dim_regime(topology):
    """Map shape topology to cipher dim regime per master.json convention."""
    if topology in ('bent_linear', 'linear', 'Linear (Dimer)'):
        return '1D'
    if topology in ('triangle', 'angular_triangle', 'fused_5_6_junction',
                    'trigonal_pyramidal', 'Equilateral Triangle'):
        return '2D'
    if topology in ('16cell', 'tesseract', '24cell', '120cell', '600cell',
                    '5cell'):
        return '4D'
    return '3D'  # default: most polyhedra


def cavity_geometry_meters(meta):
    """Extract cavity radius + center-to-center distance from config meta."""
    # From JJ producer convention: cavity_radius ~ 0.05 m (matches 4D producer);
    # center-to-center distance varies with topology + aperture/near_field gap.
    cavity_radius_m = meta.get('cavity_radius_m', 0.05)
    # Pair-test convention: aperture/near_field/shared_wall topology dictates
    # the gap. From test_jj_fibonacci_stack.py geometry:
    # - aperture: cavities share a face with a hole (gap = 0)
    # - near_field: cavities separated by ~0.1 cavity_radius (sub-wavelength)
    # - shared_wall: cavities share a thin wall (gap = wall_thickness)
    name = meta.get('config_name', '')
    if 'aperture' in name:
        gap_m = 0.005  # ~10% radius, through-aperture
    elif 'near_field' in name:
        gap_m = 0.020  # ~40% radius, near-field coupling
    elif 'shared_wall' in name:
        gap_m = 0.003  # thin wall, ~6% radius
    else:
        gap_m = 0.010
    return cavity_radius_m, gap_m, 2 * cavity_radius_m + gap_m


def measure_group_delay(ez_trace_A, ez_trace_B, dt_s, peak_freq_hz):
    """Compute group delay between two time traces at peak frequency.

    Method: cross-correlation of A and B; peak of |R_AB(τ)| gives time-of-
    coincidence. For coupled cavities, this approximates the transit time
    of energy from A to B.

    Returns t_delay in seconds (positive = B lags A, negative = A lags B).
    """
    A = np.asarray(ez_trace_A).flatten()
    B = np.asarray(ez_trace_B).flatten()
    n = min(len(A), len(B))
    A = A[:n] - A[:n].mean()
    B = B[:n] - B[:n].mean()
    # Cross-correlation
    corr = np.correlate(B, A, mode='full')  # length 2n-1
    lags = np.arange(-n + 1, n)
    # Find peak in the central region (drop wraparound artifact at edges)
    central_lags = lags[abs(lags) < n // 4]
    central_corr = corr[abs(lags) < n // 4]
    peak_idx = np.argmax(np.abs(central_corr))
    peak_lag = central_lags[peak_idx]
    return peak_lag * dt_s


def analyze_config(cfg_dir):
    name = cfg_dir.name
    # Parse shape pair + topology
    parts = name.split('__')
    if len(parts) < 2:
        return None
    shape_pair = parts[0]
    if '+' in shape_pair:
        topo_A, topo_B = shape_pair.split('+')
    else:
        topo_A = topo_B = shape_pair
    topology_meta = parts[1] if len(parts) > 1 else ''

    # Load Ez traces
    trace_A = cfg_dir / 'vert_field_A_ez_trace.npy'
    trace_B = cfg_dir / 'vert_field_B_ez_trace.npy'
    meta_path = cfg_dir / 'meta.json'
    if not (trace_A.exists() and trace_B.exists() and meta_path.exists()):
        return None
    try:
        A = np.load(trace_A)
        B = np.load(trace_B)
        meta = json.loads(meta_path.read_text())
    except Exception:
        return None

    # Pick probe 0 for both (lowest noise; vertex 0 is consistent across)
    if A.ndim > 1:
        A = A[0]
    if B.ndim > 1:
        B = B[0]

    # dt: actual sample period from producer meta
    dt_s = meta.get('dt_sample') or meta.get('dt_s')
    if dt_s is None:
        f_drive = meta.get('f_A_hz') or meta.get('f_drive_Hz', 1.5e9)
        dt_s = 1.0 / (16 * f_drive) * 2
    dt_s = float(dt_s)

    # Peak freq estimate from spectrum (load freqs if present)
    freqs_path = cfg_dir / 'freqs.npy'
    if freqs_path.exists():
        freqs = np.load(freqs_path)
        spec_A_path = cfg_dir / 'vert_spec_A.npy'
        if spec_A_path.exists():
            spec_A = np.load(spec_A_path)
            if spec_A.ndim > 1:
                spec_A = spec_A.sum(axis=0)
            spec_A[0] = 0  # drop DC
            peak_idx = int(np.argmax(np.abs(spec_A)))
            peak_freq = float(freqs[peak_idx])
        else:
            peak_freq = meta.get('f_A_hz') or meta.get('f_drive_Hz', 1.5e9)
    else:
        peak_freq = meta.get('f_A_hz') or meta.get('f_drive_Hz', 1.5e9)

    # Measure delay
    try:
        t_delay = measure_group_delay(A, B, dt_s, peak_freq)
    except Exception:
        return None

    # Geometry
    cavity_r, gap_m, d_AB = cavity_geometry_meters({**meta, 'config_name': name})

    # Filter: |t_delay| should be > 1 sample period (resolvable) and < 0.5x
    # sim wall time (10000 samples × dt_s upper bound)
    if abs(t_delay) < dt_s or abs(t_delay) > 5000 * dt_s:
        return None

    v_eff = d_AB / abs(t_delay)
    dim_regime = cavity_dim_regime(topo_A)  # homo-pair so A==B

    return {
        'config': name,
        'shape': topo_A,
        'dim_regime': dim_regime,
        't_delay_s': t_delay,
        'd_AB_m': d_AB,
        'v_eff_m_s': v_eff,
        'v_eff_over_c': v_eff / C_VACUUM,
        'c_predicted_for_regime': C_LADDER.get(dim_regime, C_VACUUM),
        'ratio_to_predicted': v_eff / C_LADDER.get(dim_regime, C_VACUUM),
        'peak_freq_hz': peak_freq,
        'dt_s': dt_s,
    }


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    cfgs = sorted([d for d in DATA_DIR.iterdir() if d.is_dir() and not d.name.startswith('_')])
    print(f"Analyzing {len(cfgs)} configs in {DATA_DIR}")

    rows = []
    skipped = 0
    for cd in cfgs:
        r = analyze_config(cd)
        if r is None:
            skipped += 1
            continue
        rows.append(r)

    print(f"Got {len(rows)} valid rows; skipped {skipped}")

    # Aggregate per dim regime + per shape
    by_regime = defaultdict(list)
    by_shape = defaultdict(list)
    for r in rows:
        by_regime[r['dim_regime']].append(r['v_eff_over_c'])
        by_shape[r['shape']].append(r['v_eff_over_c'])

    summary = {
        'date': '2026-05-15',
        'n_rows_total': len(rows),
        'n_skipped': skipped,
        'c_vacuum_m_s': C_VACUUM,
        'c_ladder_predicted': C_LADDER,
        'per_regime': {},
        'per_shape': {},
        'tlt_prediction_test': {},
    }
    for regime, vals in by_regime.items():
        vals = np.asarray(vals)
        summary['per_regime'][regime] = {
            'n': len(vals),
            'median_v_eff_over_c': float(np.median(vals)),
            'mean_v_eff_over_c': float(np.mean(vals)),
            'std_v_eff_over_c': float(np.std(vals)),
            'predicted_c_over_c': C_LADDER[regime] / C_VACUUM,
        }
    for shape, vals in by_shape.items():
        vals = np.asarray(vals)
        summary['per_shape'][shape] = {
            'n': len(vals),
            'median_v_eff_over_c': float(np.median(vals)),
            'std_v_eff_over_c': float(np.std(vals)),
        }

    # TLT prediction test verdict
    for regime, stats in summary['per_regime'].items():
        ratio = stats['median_v_eff_over_c'] / stats['predicted_c_over_c']
        if 0.85 <= ratio <= 1.15:
            verdict = "CONFIRMED (within ±15%)"
        elif 0.5 <= ratio <= 2.0:
            verdict = "PARTIAL (within ±100%)"
        else:
            verdict = "FALSIFIED (>±100%)"
        summary['tlt_prediction_test'][regime] = {
            'median_observed_over_c': stats['median_v_eff_over_c'],
            'predicted_over_c': stats['predicted_c_over_c'],
            'ratio_obs_over_pred': ratio,
            'verdict': verdict,
            'n': stats['n'],
        }

    out_path = OUTPUT_DIR / 'phase1_results.json'
    out_path.write_text(json.dumps({'summary': summary, 'rows': rows}, indent=2))
    print(f"Wrote {out_path}")

    print("\n=== T-17 Phase 1 Verdict ===")
    for regime in sorted(summary['tlt_prediction_test']):
        t = summary['tlt_prediction_test'][regime]
        print(f"  {regime}: observed v_eff/c = {t['median_observed_over_c']:.3f} "
              f"vs predicted {t['predicted_over_c']:.3f} "
              f"(ratio {t['ratio_obs_over_pred']:.3f})  {t['verdict']}  [n={t['n']}]")

    print("\nNOTE: Phase 1 source data is all 3D-regime (octa, bicone, prism_*).")
    print("If 3D verdict is CONFIRMED, methodology is validated → Phase 2 greenlit.")
    print("If 3D verdict is anything else, debug methodology before Phase 2.")


if __name__ == '__main__':
    main()
