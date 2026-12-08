"""
Validate cmt_predictor_v2.predict_pair against the 682-config measured JJ
fingerprint dataset, and produce a per-config v1->v2 delta CSV.

For each config we run BOTH v1 and v2 predictors so the v1->v2 delta is
directly comparable, then aggregate per-topology accuracy and dump:
  - results_cmt_validation_v2/summary.json     (per-topology v1 vs v2)
  - results_cmt_validation_v2/v1_v2_delta.csv  (per-config delta)
  - results_cmt_validation_v2/failure_modes_v2.csv (sorted v2 errors)

Same metrics as v1 validator (centroid frac err, bandwidth frac err,
peak-match top-10 5%/10%, peak-match pool-30 5%) so v1 and v2 are
directly comparable.

NO calibration. Both modules use hardcoded textbook coupling formulas; v2
adds cipher_v12-derived per-shape boundary factors only.
"""

import csv
import json
import math
import os
import pickle
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cmt_predictor import predict_pair as predict_pair_v1
from cmt_predictor_v2 import predict_pair as predict_pair_v2
from cmt_predictor_v2 import cipher_inventory_report


PICKLE = Path('/root/rhetroiluso/prometheus_research_group/'
              'geometric_wave_compute/data/2026_05_14_pull/jj_fingerprints.pkl')
OUT_DIR = Path('/root/tpu_resim_2026_05_09/results_cmt_validation_v2')
OUT_DIR.mkdir(exist_ok=True)


def frac_err(pred, meas):
    if meas <= 0:
        return float('nan')
    return abs(pred - meas) / abs(meas)


def peak_match_score(pred_peaks, meas_peaks, top_n=10, tol=0.05,
                     pred_pool_n=None):
    if not pred_peaks or not meas_peaks:
        return 0.0
    meas_top = [p['freq_hz'] for p in meas_peaks[:top_n]]
    pool = pred_pool_n if pred_pool_n is not None else top_n
    pred_top = [p['freq_hz'] for p in pred_peaks[:pool]]
    if not meas_top:
        return 0.0
    matched = 0
    for fm in meas_top:
        if fm <= 0:
            continue
        for fp in pred_top:
            if fp <= 0:
                continue
            if abs(fp - fm) / fm <= tol:
                matched += 1
                break
    return matched / len(meas_top)


def is_valid_regime(meas_centroid_hz, meas_bw_hz):
    return (meas_centroid_hz > 1e8 and meas_bw_hz > 1e8)


def metrics_for(pred, meas_centroid, meas_bw, meas_peaks):
    c_err = frac_err(pred['predicted_centroid_hz'], meas_centroid)
    bw_err = frac_err(pred['predicted_bandwidth_hz'], meas_bw)
    pk5 = peak_match_score(pred['predicted_top_peaks'], meas_peaks,
                           top_n=10, tol=0.05)
    pk10 = peak_match_score(pred['predicted_top_peaks'], meas_peaks,
                            top_n=10, tol=0.10)
    pk5_pool = peak_match_score(pred['predicted_top_peaks'], meas_peaks,
                                top_n=10, tol=0.05, pred_pool_n=30)
    return {
        'pred_centroid_hz': pred['predicted_centroid_hz'],
        'pred_bw_hz': pred['predicted_bandwidth_hz'],
        'centroid_frac_err': c_err,
        'bw_frac_err': bw_err,
        'peak_match_5pct': pk5,
        'peak_match_10pct': pk10,
        'peak_match_5pct_pool30': pk5_pool,
        'pred_peak_count': pred.get('predicted_peak_count', 0),
        'kappa_hz': pred['kappa_used_hz'],
    }


def stats(lst):
    if not lst:
        return None
    arr = np.array(lst)
    return {
        'n': int(arr.size),
        'mean': float(arr.mean()),
        'median': float(np.median(arr)),
        'p25': float(np.percentile(arr, 25)),
        'p75': float(np.percentile(arr, 75)),
        'p90': float(np.percentile(arr, 90)),
    }


def main():
    t0 = time.time()
    with open(PICKLE, 'rb') as f:
        data = pickle.load(f)
    print(f'Loaded {len(data)} configs in {time.time()-t0:.1f}s')

    # Print cipher inventory upfront
    inv = cipher_inventory_report()
    print('\nCipher_v12 boundary-factor inventory:')
    for shape, rec in inv.items():
        bf_str = f'{rec["boundary_factor"]:.3f}' if rec['boundary_factor'] is not None else 'NONE (fallback v1)'
        print(f'  {shape:16s}: bf={bf_str}  n_files={rec["n_files_used"]}')

    rows = []
    per_topo_v1 = defaultdict(list)
    per_topo_v2 = defaultdict(list)

    for i, e in enumerate(data):
        topo = e['topology']
        coupling = int(e['coupling_val'])
        decoh_a = float(e.get('decoh_A', 0.1))
        decoh_b = float(e.get('decoh_B', 0.1))

        # Run BOTH predictors
        pred_v1 = predict_pair_v1(
            e.get('singleA_top_peaks', []),
            e.get('singleB_top_peaks', []),
            topology=topo,
            coupling_val=coupling,
            decoh_A=decoh_a,
            decoh_B=decoh_b,
            f_A_hz=float(e['f_A_hz']),
            f_B_hz=float(e['f_B_hz']),
        )
        pred_v2 = predict_pair_v2(
            e.get('singleA_top_peaks', []),
            e.get('singleB_top_peaks', []),
            topology=topo,
            coupling_val=coupling,
            decoh_A=decoh_a,
            decoh_B=decoh_b,
            f_A_hz=float(e['f_A_hz']),
            f_B_hz=float(e['f_B_hz']),
            shape_A=e['shape_A'],
            shape_B=e['shape_B'],
        )

        meas_centroid = float(e.get('joint__centroid_hz', 0.0))
        meas_bw = float(e.get('joint__bandwidth_hz', 0.0))
        meas_peaks = e.get('joint_top_peaks', [])

        m_v1 = metrics_for(pred_v1, meas_centroid, meas_bw, meas_peaks)
        m_v2 = metrics_for(pred_v2, meas_centroid, meas_bw, meas_peaks)

        meas_pcount = e.get('joint__peak_count_above_-30dB', 0)

        rec = {
            'config_id': e['config_id'],
            'topology': topo,
            'shape_A': e['shape_A'],
            'shape_B': e['shape_B'],
            'coupling_val': coupling,
            'f_A_hz': e['f_A_hz'],
            'f_B_hz': e['f_B_hz'],
            'decoh_A': decoh_a,
            'decoh_B': decoh_b,
            'meas_centroid_hz': meas_centroid,
            'meas_bw_hz': meas_bw,
            'meas_peak_count': meas_pcount,
            'magnitude_ratio': e.get('magnitude_ratio'),
            'valid_regime': bool(is_valid_regime(meas_centroid, meas_bw)),
            # v1
            'v1_pred_centroid_hz': m_v1['pred_centroid_hz'],
            'v1_pred_bw_hz': m_v1['pred_bw_hz'],
            'v1_centroid_frac_err': m_v1['centroid_frac_err'],
            'v1_bw_frac_err': m_v1['bw_frac_err'],
            'v1_peak_match_5pct': m_v1['peak_match_5pct'],
            'v1_peak_match_10pct': m_v1['peak_match_10pct'],
            'v1_peak_match_5pct_pool30': m_v1['peak_match_5pct_pool30'],
            'v1_pred_peak_count': m_v1['pred_peak_count'],
            # v2
            'v2_pred_centroid_hz': m_v2['pred_centroid_hz'],
            'v2_pred_bw_hz': m_v2['pred_bw_hz'],
            'v2_centroid_frac_err': m_v2['centroid_frac_err'],
            'v2_bw_frac_err': m_v2['bw_frac_err'],
            'v2_peak_match_5pct': m_v2['peak_match_5pct'],
            'v2_peak_match_10pct': m_v2['peak_match_10pct'],
            'v2_peak_match_5pct_pool30': m_v2['peak_match_5pct_pool30'],
            'v2_pred_peak_count': m_v2['pred_peak_count'],
            'v2_bf_A': pred_v2.get('bf_A'),
            'v2_bf_B': pred_v2.get('bf_B'),
            'v2_weight_source': pred_v2.get('spatial_weight_source'),
            # delta (v2 - v1)
            'delta_centroid_frac_err': (
                (m_v2['centroid_frac_err'] - m_v1['centroid_frac_err'])
                if not (math.isnan(m_v2['centroid_frac_err']) or math.isnan(m_v1['centroid_frac_err']))
                else float('nan')),
            'delta_bw_frac_err': (
                (m_v2['bw_frac_err'] - m_v1['bw_frac_err'])
                if not (math.isnan(m_v2['bw_frac_err']) or math.isnan(m_v1['bw_frac_err']))
                else float('nan')),
            'delta_peak_match_5pct': m_v2['peak_match_5pct'] - m_v1['peak_match_5pct'],
            'delta_peak_match_10pct': m_v2['peak_match_10pct'] - m_v1['peak_match_10pct'],
            'delta_peak_match_5pct_pool30': m_v2['peak_match_5pct_pool30'] - m_v1['peak_match_5pct_pool30'],
        }
        rows.append(rec)
        per_topo_v1[topo].append(rec)
        per_topo_v2[topo].append(rec)

        if (i + 1) % 100 == 0:
            print(f'  processed {i+1}/{len(data)}')

    print(f'Done in {time.time()-t0:.1f}s')

    # Per-topology aggregates (valid regime only)
    summary = {}
    for topo in sorted(per_topo_v1.keys()):
        recs = [r for r in per_topo_v1[topo] if r['valid_regime']]
        n = len(per_topo_v1[topo])
        n_valid = len(recs)

        v1_c = [r['v1_centroid_frac_err'] for r in recs if not math.isnan(r['v1_centroid_frac_err'])]
        v2_c = [r['v2_centroid_frac_err'] for r in recs if not math.isnan(r['v2_centroid_frac_err'])]
        v1_bw = [r['v1_bw_frac_err'] for r in recs if not math.isnan(r['v1_bw_frac_err'])]
        v2_bw = [r['v2_bw_frac_err'] for r in recs if not math.isnan(r['v2_bw_frac_err'])]
        v1_pk5 = [r['v1_peak_match_5pct'] for r in recs]
        v2_pk5 = [r['v2_peak_match_5pct'] for r in recs]
        v1_pk10 = [r['v1_peak_match_10pct'] for r in recs]
        v2_pk10 = [r['v2_peak_match_10pct'] for r in recs]
        v1_pool = [r['v1_peak_match_5pct_pool30'] for r in recs]
        v2_pool = [r['v2_peak_match_5pct_pool30'] for r in recs]

        summary[topo] = {
            'n_configs': n,
            'n_valid_regime': n_valid,
            'n_pathological_dc_lock': n - n_valid,
            'v1': {
                'centroid_frac_err': stats(v1_c),
                'bandwidth_frac_err': stats(v1_bw),
                'peak_match_5pct_top10': stats(v1_pk5),
                'peak_match_10pct_top10': stats(v1_pk10),
                'peak_match_5pct_pool30': stats(v1_pool),
            },
            'v2': {
                'centroid_frac_err': stats(v2_c),
                'bandwidth_frac_err': stats(v2_bw),
                'peak_match_5pct_top10': stats(v2_pk5),
                'peak_match_10pct_top10': stats(v2_pk10),
                'peak_match_5pct_pool30': stats(v2_pool),
            },
            'delta_v2_minus_v1': {
                'centroid_median': (stats(v2_c)['median'] - stats(v1_c)['median']) if v1_c and v2_c else None,
                'bandwidth_median': (stats(v2_bw)['median'] - stats(v1_bw)['median']) if v1_bw and v2_bw else None,
                'peak_match_5pct_mean': (stats(v2_pk5)['mean'] - stats(v1_pk5)['mean']) if v1_pk5 and v2_pk5 else None,
                'peak_match_5pct_pool30_mean': (stats(v2_pool)['mean'] - stats(v1_pool)['mean']) if v1_pool and v2_pool else None,
            },
        }

        # By shape pair
        by_shape = defaultdict(list)
        for r in recs:
            by_shape[(r['shape_A'], r['shape_B'])].append(r)
        d = {}
        for k, ss in by_shape.items():
            v1_pool_s = [r['v1_peak_match_5pct_pool30'] for r in ss]
            v2_pool_s = [r['v2_peak_match_5pct_pool30'] for r in ss]
            v1_c_s = [r['v1_centroid_frac_err'] for r in ss if not math.isnan(r['v1_centroid_frac_err'])]
            v2_c_s = [r['v2_centroid_frac_err'] for r in ss if not math.isnan(r['v2_centroid_frac_err'])]
            d[str(k)] = {
                'n_valid': len(ss),
                'v1_centroid_frac_err_median': float(np.median(v1_c_s)) if v1_c_s else None,
                'v2_centroid_frac_err_median': float(np.median(v2_c_s)) if v2_c_s else None,
                'v1_pool30_mean': float(np.mean(v1_pool_s)) if v1_pool_s else None,
                'v2_pool30_mean': float(np.mean(v2_pool_s)) if v2_pool_s else None,
                'delta_pool30_mean': (float(np.mean(v2_pool_s)) - float(np.mean(v1_pool_s)))
                                     if v1_pool_s and v2_pool_s else None,
            }
        summary[topo]['by_shape_pair'] = d

    # Overall (valid regime)
    rows_valid = [r for r in rows if r['valid_regime']]
    summary['_overall'] = {
        'n_configs': len(rows),
        'n_valid_regime': len(rows_valid),
        'v1': {
            'centroid_frac_err_median': float(np.median([r['v1_centroid_frac_err']
                for r in rows_valid if not math.isnan(r['v1_centroid_frac_err'])])),
            'bandwidth_frac_err_median': float(np.median([r['v1_bw_frac_err']
                for r in rows_valid if not math.isnan(r['v1_bw_frac_err'])])),
            'peak_match_5pct_top10_mean': float(np.mean([r['v1_peak_match_5pct']
                for r in rows_valid])),
            'peak_match_5pct_pool30_mean': float(np.mean([r['v1_peak_match_5pct_pool30']
                for r in rows_valid])),
        },
        'v2': {
            'centroid_frac_err_median': float(np.median([r['v2_centroid_frac_err']
                for r in rows_valid if not math.isnan(r['v2_centroid_frac_err'])])),
            'bandwidth_frac_err_median': float(np.median([r['v2_bw_frac_err']
                for r in rows_valid if not math.isnan(r['v2_bw_frac_err'])])),
            'peak_match_5pct_top10_mean': float(np.mean([r['v2_peak_match_5pct']
                for r in rows_valid])),
            'peak_match_5pct_pool30_mean': float(np.mean([r['v2_peak_match_5pct_pool30']
                for r in rows_valid])),
        },
    }
    o = summary['_overall']
    o['delta_v2_minus_v1'] = {
        'centroid_median': o['v2']['centroid_frac_err_median'] - o['v1']['centroid_frac_err_median'],
        'bandwidth_median': o['v2']['bandwidth_frac_err_median'] - o['v1']['bandwidth_frac_err_median'],
        'peak_match_5pct_mean': o['v2']['peak_match_5pct_top10_mean'] - o['v1']['peak_match_5pct_top10_mean'],
        'peak_match_5pct_pool30_mean': o['v2']['peak_match_5pct_pool30_mean'] - o['v1']['peak_match_5pct_pool30_mean'],
    }

    summary['_meta'] = {
        'pickle': str(PICKLE),
        'n_total': len(data),
        'predictor_module_v2': 'cmt_predictor_v2.py',
        'predictor_module_v1': 'cmt_predictor.py',
        'no_fitting': True,
        'date': '2026-05-14',
        'cipher_inventory': inv,
    }

    summary_path = OUT_DIR / 'summary.json'
    with open(summary_path, 'w') as f:
        json.dump(summary, f, indent=2, default=str)
    print(f'Wrote {summary_path}')

    # v1->v2 delta CSV
    fields = list(rows[0].keys())
    delta_path = OUT_DIR / 'v1_v2_delta.csv'
    with open(delta_path, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print(f'Wrote {delta_path}')

    # v2 failure modes (sorted by v2 centroid err)
    rows_sorted = sorted(rows, key=lambda r: -(r['v2_centroid_frac_err']
                                               if not math.isnan(r['v2_centroid_frac_err']) else 0))
    fm_path = OUT_DIR / 'failure_modes_v2.csv'
    with open(fm_path, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows_sorted:
            w.writerow(r)
    print(f'Wrote {fm_path}')

    # Verdict print
    print()
    print('=== v1 vs v2 VERDICT (valid coupling regime; DC-collapse excluded) ===')
    print(f'{"Topology":12s} | {"valid":>8s} | '
          f'{"v1 centroid":>11s} {"v2 centroid":>11s} {"delta":>7s} | '
          f'{"v1 bw":>7s} {"v2 bw":>7s} {"delta":>7s} | '
          f'{"v1 pool30":>9s} {"v2 pool30":>9s} {"delta":>7s}')
    for topo in sorted([k for k in summary.keys() if not k.startswith('_')]):
        s = summary[topo]
        v1 = s['v1']; v2 = s['v2']; dlt = s['delta_v2_minus_v1']
        print(f'{topo:12s} | {s["n_valid_regime"]}/{s["n_configs"]:3d} | '
              f'{v1["centroid_frac_err"]["median"]:11.3f} '
              f'{v2["centroid_frac_err"]["median"]:11.3f} '
              f'{dlt["centroid_median"]:+7.3f} | '
              f'{v1["bandwidth_frac_err"]["median"]:7.3f} '
              f'{v2["bandwidth_frac_err"]["median"]:7.3f} '
              f'{dlt["bandwidth_median"]:+7.3f} | '
              f'{v1["peak_match_5pct_pool30"]["mean"]:9.3f} '
              f'{v2["peak_match_5pct_pool30"]["mean"]:9.3f} '
              f'{dlt["peak_match_5pct_pool30_mean"]:+7.3f}')

    o = summary['_overall']
    print(f'{"OVERALL":12s} | {o["n_valid_regime"]}/{o["n_configs"]:3d} | '
          f'{o["v1"]["centroid_frac_err_median"]:11.3f} '
          f'{o["v2"]["centroid_frac_err_median"]:11.3f} '
          f'{o["delta_v2_minus_v1"]["centroid_median"]:+7.3f} | '
          f'{o["v1"]["bandwidth_frac_err_median"]:7.3f} '
          f'{o["v2"]["bandwidth_frac_err_median"]:7.3f} '
          f'{o["delta_v2_minus_v1"]["bandwidth_median"]:+7.3f} | '
          f'{o["v1"]["peak_match_5pct_pool30_mean"]:9.3f} '
          f'{o["v2"]["peak_match_5pct_pool30_mean"]:9.3f} '
          f'{o["delta_v2_minus_v1"]["peak_match_5pct_pool30_mean"]:+7.3f}')

    # Per-shape pair breakdown
    print()
    print('=== v1 vs v2 by shape pair (pool30 mean — most informative metric) ===')
    print(f'{"Topology":12s} {"shapes":40s} | {"n":>4s} | {"v1 pool30":>9s} {"v2 pool30":>9s} {"delta":>7s}')
    for topo in sorted([k for k in summary.keys() if not k.startswith('_')]):
        sp = summary[topo].get('by_shape_pair', {})
        for sh, srec in sorted(sp.items()):
            if srec.get('v1_pool30_mean') is None:
                continue
            print(f'{topo:12s} {sh[:40]:40s} | {srec["n_valid"]:>4d} | '
                  f'{srec["v1_pool30_mean"]:9.3f} '
                  f'{srec["v2_pool30_mean"]:9.3f} '
                  f'{srec["delta_pool30_mean"]:+7.3f}')


if __name__ == '__main__':
    main()
