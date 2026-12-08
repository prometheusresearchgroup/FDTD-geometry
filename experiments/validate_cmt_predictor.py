"""
Validate cmt_predictor.predict_pair against the 682-config measured JJ
fingerprint dataset.

For each config:
  1. Extract singleA + singleB peak lists, topology, coupling_val, decoh
  2. Call predict_pair -> predicted joint spectrum
  3. Compare against measured joint_top_peaks + joint__centroid_hz +
     joint__bandwidth_hz
  4. Aggregate per-topology accuracy:
        centroid frac error
        bandwidth frac error
        peak-match score (top-N predicted peaks match top-N measured within
        +/- 5% relative tolerance)

NO calibration. Hardcoded textbook coupling formulas.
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

# Make module importable
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cmt_predictor import predict_pair


PICKLE = Path('/root/rhetroiluso/prometheus_research_group/'
              'geometric_wave_compute/data/2026_05_14_pull/jj_fingerprints.pkl')
OUT_DIR = Path('/root/tpu_resim_2026_05_09/results_cmt_validation')
OUT_DIR.mkdir(exist_ok=True)


def frac_err(pred, meas):
    if meas <= 0:
        return float('nan')
    return abs(pred - meas) / abs(meas)


def peak_match_score(pred_peaks, meas_peaks, top_n=10, tol=0.05,
                     pred_pool_n=None):
    """Fraction of measured top-N peaks captured by predicted top-N within
    +/- tol relative tolerance.

    pred_pool_n: if set, search across the predicted top-pred_pool_n
    instead of just top-N (looser; tests whether the right peak is in our
    predicted list at all).

    Both peak lists assumed pre-sorted by amplitude descending.
    """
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


def main():
    t0 = time.time()
    with open(PICKLE, 'rb') as f:
        data = pickle.load(f)
    print(f'Loaded {len(data)} configs in {time.time()-t0:.1f}s')

    # Per-topology accumulators
    per_topo = defaultdict(list)
    rows = []

    for i, e in enumerate(data):
        topo = e['topology']
        coupling = int(e['coupling_val'])
        decoh_a = float(e.get('decoh_A', 0.1))
        decoh_b = float(e.get('decoh_B', 0.1))

        pred = predict_pair(
            e.get('singleA_top_peaks', []),
            e.get('singleB_top_peaks', []),
            topology=topo,
            coupling_val=coupling,
            decoh_A=decoh_a,
            decoh_B=decoh_b,
            f_A_hz=float(e['f_A_hz']),
            f_B_hz=float(e['f_B_hz']),
        )

        meas_centroid = float(e.get('joint__centroid_hz', 0.0))
        meas_bw = float(e.get('joint__bandwidth_hz', 0.0))
        meas_peaks = e.get('joint_top_peaks', [])

        c_err = frac_err(pred['predicted_centroid_hz'], meas_centroid)
        bw_err = frac_err(pred['predicted_bandwidth_hz'], meas_bw)
        pk_match = peak_match_score(pred['predicted_top_peaks'], meas_peaks,
                                    top_n=10, tol=0.05)
        pk_match_loose = peak_match_score(pred['predicted_top_peaks'], meas_peaks,
                                          top_n=10, tol=0.10)
        # "is the right peak in our top-30?" — full pool match
        pk_match_pool = peak_match_score(pred['predicted_top_peaks'], meas_peaks,
                                         top_n=10, tol=0.05, pred_pool_n=30)

        meas_pcount = e.get('joint__peak_count_above_-30dB', 0)
        pred_pcount = pred.get('predicted_peak_count', 0)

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
            'pred_centroid_hz': pred['predicted_centroid_hz'],
            'centroid_frac_err': c_err,
            'meas_bw_hz': meas_bw,
            'pred_bw_hz': pred['predicted_bandwidth_hz'],
            'bw_frac_err': bw_err,
            'peak_match_5pct': pk_match,
            'peak_match_10pct': pk_match_loose,
            'peak_match_5pct_pool30': pk_match_pool,
            'meas_peak_count': meas_pcount,
            'pred_peak_count': pred_pcount,
            'kappa_hz': pred['kappa_used_hz'],
            'magnitude_ratio': e.get('magnitude_ratio'),
            'n_modes_in_A': pred['n_modes_in'][0],
            'n_modes_in_B': pred['n_modes_in'][1],
        }
        rows.append(rec)
        per_topo[topo].append(rec)

        if (i + 1) % 100 == 0:
            print(f'  processed {i+1}/{len(data)}')

    print(f'Done in {time.time()-t0:.1f}s')

    # Aggregate stats
    # Define "valid coupling regime" filter: skip configs where the joint
    # spectrum is essentially degenerate (DC-collapse / uncoupled-null
    # artifact per CANONICAL_STATE). A valid joint spectrum has both
    # centroid and bandwidth above 100 MHz.
    def is_valid_regime(r):
        return (r['meas_centroid_hz'] > 1e8 and r['meas_bw_hz'] > 1e8)

    summary = {}
    for topo in sorted(per_topo.keys()):
        recs = per_topo[topo]
        recs_valid = [r for r in recs if is_valid_regime(r)]
        recs_pathological = [r for r in recs if not is_valid_regime(r)]
        n = len(recs)
        n_valid = len(recs_valid)
        c_errs = [r['centroid_frac_err'] for r in recs_valid
                  if not math.isnan(r['centroid_frac_err'])]
        bw_errs = [r['bw_frac_err'] for r in recs_valid
                   if not math.isnan(r['bw_frac_err'])]
        pk5 = [r['peak_match_5pct'] for r in recs_valid]
        pk10 = [r['peak_match_10pct'] for r in recs_valid]
        pk5_pool = [r['peak_match_5pct_pool30'] for r in recs_valid]

        # Median/mean/p90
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

        summary[topo] = {
            'n_configs': n,
            'n_valid_regime': n_valid,
            'n_pathological_dc_lock': n - n_valid,
            'centroid_frac_err': stats(c_errs),
            'bandwidth_frac_err': stats(bw_errs),
            'peak_match_5pct_top10': stats(pk5),
            'peak_match_10pct_top10': stats(pk10),
            'peak_match_5pct_pool30': stats(pk5_pool),
            'kappa_median_hz': float(np.median([r['kappa_hz'] for r in recs])),
        }

        # By coupling val + shape (valid regime only, to avoid DC-lock pollution)
        for keyfn, name in [
            (lambda r: r['coupling_val'], 'by_coupling_val'),
            (lambda r: (r['shape_A'], r['shape_B']), 'by_shape_pair'),
        ]:
            sub_all = defaultdict(list)
            sub_valid = defaultdict(list)
            for r in recs:
                sub_all[keyfn(r)].append(r)
                if is_valid_regime(r):
                    sub_valid[keyfn(r)].append(r)
            d = {}
            for k, ss_all in sub_all.items():
                ss = sub_valid.get(k, [])
                if not ss:
                    d[str(k)] = {
                        'n_all': len(ss_all),
                        'n_valid': 0,
                        'note': 'all DC-locked',
                    }
                    continue
                d[str(k)] = {
                    'n_all': len(ss_all),
                    'n_valid': len(ss),
                    'centroid_frac_err_median': float(np.median(
                        [r['centroid_frac_err'] for r in ss
                         if not math.isnan(r['centroid_frac_err'])])
                        ) if ss else None,
                    'bw_frac_err_median': float(np.median(
                        [r['bw_frac_err'] for r in ss
                         if not math.isnan(r['bw_frac_err'])])
                        ) if ss else None,
                    'peak_match_5pct_median': float(np.median(
                        [r['peak_match_5pct'] for r in ss])) if ss else None,
                    'peak_match_5pct_pool30_median': float(np.median(
                        [r['peak_match_5pct_pool30'] for r in ss])) if ss else None,
                }
            summary[topo][name] = d

    # Whole-dataset accuracy verdict (valid regime only)
    rows_valid = [r for r in rows if is_valid_regime(r)]
    all_c = [r['centroid_frac_err'] for r in rows_valid
             if not math.isnan(r['centroid_frac_err'])]
    all_bw = [r['bw_frac_err'] for r in rows_valid
              if not math.isnan(r['bw_frac_err'])]
    all_pk5 = [r['peak_match_5pct'] for r in rows_valid]
    all_pk10 = [r['peak_match_10pct'] for r in rows_valid]
    all_pk5_pool = [r['peak_match_5pct_pool30'] for r in rows_valid]
    summary['_overall'] = {
        'n_configs': len(rows),
        'n_valid_regime': len(rows_valid),
        'n_pathological_dc_lock': len(rows) - len(rows_valid),
        'centroid_frac_err_median': float(np.median(all_c)) if all_c else None,
        'bandwidth_frac_err_median': float(np.median(all_bw)) if all_bw else None,
        'peak_match_5pct_top10_mean': float(np.mean(all_pk5)) if all_pk5 else None,
        'peak_match_5pct_top10_median': float(np.median(all_pk5)) if all_pk5 else None,
        'peak_match_10pct_top10_mean': float(np.mean(all_pk10)) if all_pk10 else None,
        'peak_match_10pct_top10_median': float(np.median(all_pk10)) if all_pk10 else None,
        'peak_match_5pct_pool30_mean': float(np.mean(all_pk5_pool)) if all_pk5_pool else None,
        'peak_match_5pct_pool30_median': float(np.median(all_pk5_pool)) if all_pk5_pool else None,
    }

    summary['_meta'] = {
        'pickle': str(PICKLE),
        'n_total': len(data),
        'predictor_module': 'cmt_predictor.py',
        'no_fitting': True,
        'date': '2026-05-14',
    }

    summary_path = OUT_DIR / 'summary.json'
    with open(summary_path, 'w') as f:
        json.dump(summary, f, indent=2, default=str)
    print(f'Wrote {summary_path}')

    # Per-config CSV (failures sorted)
    rows_sorted = sorted(rows, key=lambda r: -(r['centroid_frac_err'] if not math.isnan(r['centroid_frac_err']) else 0))
    fields = list(rows_sorted[0].keys())
    csv_path = OUT_DIR / 'failure_modes.csv'
    with open(csv_path, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows_sorted:
            w.writerow(r)
    print(f'Wrote {csv_path}')

    # Print quick verdict
    print()
    print('=== VERDICT (valid coupling regime; DC-collapse cases excluded) ===')
    for topo in sorted(per_topo.keys()):
        s = summary[topo]
        c = s['centroid_frac_err']
        bw = s['bandwidth_frac_err']
        p5 = s['peak_match_5pct_top10']
        p10 = s['peak_match_10pct_top10']
        valid = f'{s["n_valid_regime"]}/{s["n_configs"]}'
        if c is None:
            print(f'{topo:12s} (valid={valid}) | NO VALID CONFIGS (all DC-locked)')
            continue
        p5p = s.get('peak_match_5pct_pool30')
        print(f'{topo:12s} (valid={valid}) | '
              f'centroid_med={c["median"]:.3f} bw_med={bw["median"]:.3f} | '
              f'pkmatch5%={p5["mean"]:.2f} pkmatch10%={p10["mean"]:.2f} pool30={p5p["mean"]:.2f} | '
              f'kappa~{s["kappa_median_hz"]:.2e} Hz')
    o = summary['_overall']
    cm = o["centroid_frac_err_median"]
    bm = o["bandwidth_frac_err_median"]
    p5m = o["peak_match_5pct_top10_mean"]
    p10m = o["peak_match_10pct_top10_mean"]
    print(f'{"OVERALL":12s} (valid={o["n_valid_regime"]}/{o["n_configs"]}) | '
          f'centroid_med={cm if cm is None else f"{cm:.3f}"} '
          f'bw_med={bm if bm is None else f"{bm:.3f}"} | '
          f'pkmatch5%={p5m if p5m is None else f"{p5m:.2f}"} '
          f'pkmatch10%={p10m if p10m is None else f"{p10m:.2f}"}')


if __name__ == '__main__':
    main()
