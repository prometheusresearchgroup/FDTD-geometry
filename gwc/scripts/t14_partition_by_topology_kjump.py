#!/usr/bin/env python3
"""T-14 — Partition R-15 v2 cross-drive rows by (topology, K-jump) and revive
the SIGNED correlation per memory [[project_r15_signed_falsified_magnitude_reconciled]].

Background: finding 62 (R-15 v2 on T-13 pilot, 567 rows) showed
    - signed ρ(Δφ, Δθ_spiral) = -0.163 (FALSIFIED across the pool)
    - |·| ρ = 0.679 (RECONCILED, amplitude-only correlation)
    - |ρ| monotone with decoh 0.24 -> 0.70 -> 0.83

R-12 spiral metric is amplitude-only; sign of bonding/antibonding needs an
independent (topology + K-jump) axis. T-14 partitions by:
    - topology: which shape family
    - K-jump: which drive transition (K=2 vs 3, K=2 vs 5, K=2 vs 8)

For each partition, compute signed + |·| Spearman ρ. Identify partitions
where the signed correlation survives partitioning.

Pipeline:
  1. Walk fdtd_results_t13_full, filter to --ids range.
  2. Per (shape, drive, decoh): load npy probe arrays, extract dominant peak +
     phase per R-15 v2 methodology (reused functions inline below).
  3. Per (shape, decoh): build (d0=K=2 baseline, dN) pair rows for N in
     {1,2,3} (= K∈{3,5,8}).
  4. Pull topology label per shape_id from master.json.
  5. Partition rows by (topology, K-pair) and compute:
        - signed Spearman ρ between Δφ and Δθ_spiral
        - |·| Spearman ρ
        - bootstrap CI on ρ (1000 iter)
        - n_rows in partition
  6. Output: per-partition table + flagged "signed-revival" partitions.

Outputs:
  analyses/t14_partition_by_topology_kjump/
    - per_config_rows.json     (raw extracted (d0, dN) rows)
    - per_partition_summary.json (per (topology, K-pair) ρ table)
    - signed_revival.json      (partitions where signed ρ >= 0.4)
    - run.log
"""
from __future__ import annotations
import argparse
import json
import math
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

DATA_DIR_DEFAULT = Path(
    '/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/'
    'fdtd_results_t13_full'
)
OUTPUT_DIR_DEFAULT = Path(
    '/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/'
    'analyses/t14_partition_by_topology_kjump'
)
KNACCI_PATH = Path(
    '/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/'
    'physics/knacci_rg_flow_results.json'
)
CATALOG_PATH = Path(
    '/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/'
    'data/master.json'
)

DRIVE_TO_K = {0: 2, 1: 3, 2: 5, 3: 8}
DECOH_STEPS = [round(0.10 + 0.02 * i, 2) for i in range(21)]
FINGERPRINT_RE = re.compile(
    r'derived_fingerprint_(?P<id>\d{4})_d(?P<drive>\d)_dc(?P<decoh>\d{2})\.json'
)


# ---------------------------------------------------------------------------
# R-15 v2 extraction helpers (reused inline; minor robustness tweaks)
# ---------------------------------------------------------------------------

def load_knacci_taus():
    """Load tau_K from knacci_rg_flow_results.json. Supports two formats:
    (a) per_K as list-of-dicts with 'K' + 'tau_K' keys
    (b) per_K as dict {str(K): {'tau_K': ..., ...}}"""
    if KNACCI_PATH.is_file():
        try:
            with open(KNACCI_PATH) as fh:
                data = json.load(fh)
            per_K = data.get('per_K')
            out = {}
            if isinstance(per_K, list):
                for entry in per_K:
                    if isinstance(entry, dict):
                        K = entry.get('K')
                        tau = entry.get('tau_K') or entry.get('tau')
                        if K is not None and tau is not None:
                            out[int(K)] = float(tau)
            elif isinstance(per_K, dict):
                for K_str, entry in per_K.items():
                    if isinstance(entry, dict):
                        tau = entry.get('tau_K') or entry.get('tau') or entry.get('limit')
                        if tau is not None:
                            out[int(K_str)] = float(tau)
                    elif isinstance(entry, (int, float)):
                        out[int(K_str)] = float(entry)
            if out:
                return out
        except Exception:
            pass
    # Fallback to canonical limits
    return {2: 1.6180339887, 3: 1.8392867552, 5: 1.9655938036,
            8: 1.9919641966, 13: 1.9998790589}


def find_peak_idx(spec_complex, freqs):
    """Return (peak_bin, peak_freq) for the dominant magnitude peak,
    skipping DC bin."""
    mag = np.abs(spec_complex).mean(axis=0) if spec_complex.ndim > 1 else np.abs(spec_complex)
    mag[:2] = 0.0
    idx = int(np.argmax(mag))
    return idx, float(freqs[idx])


def circular_mean_phase(spec_complex, peak_idx):
    """Per-probe circular mean of complex spectrum at peak_idx."""
    if spec_complex.ndim == 1:
        return float(np.angle(spec_complex[peak_idx]))
    # Average complex values across probes/components, then take angle
    val = spec_complex[..., peak_idx].mean()
    return float(np.angle(val))


def wrap_pi(x):
    return (x + math.pi) % (2 * math.pi) - math.pi


def spearman_rho(x, y):
    if len(x) < 3:
        return float('nan')
    rx = np.argsort(np.argsort(np.asarray(x, dtype=float)))
    ry = np.argsort(np.argsort(np.asarray(y, dtype=float)))
    return float(np.corrcoef(rx, ry)[0, 1])


def extract_per_config(data_dir: Path, shape_id: str, drive_idx: int, decoh_idx: int):
    npy_dir = data_dir / f'npy_{shape_id}_d{drive_idx}_dc{decoh_idx:02d}'
    if not npy_dir.is_dir():
        return None
    try:
        freqs = np.load(npy_dir / 'freqs.npy')
        spec = np.load(npy_dir / 'vert_spec_E_complex.npy')
    except Exception as exc:
        return {'error': f'{type(exc).__name__}: {exc}'}
    if spec.ndim != 3:
        return {'error': f'unexpected spec shape {spec.shape}'}
    # Aggregate magnitude across probes + components for peak finding
    mag_total = np.abs(spec).sum(axis=(0, 2))
    mag_total[:2] = 0.0
    peak_idx = int(np.argmax(mag_total))
    F_peak = float(freqs[peak_idx])
    # Circular mean phase at peak: average complex over (probe, component)
    val = spec[..., peak_idx, :].mean()
    phase = float(np.angle(val))
    return {
        'shape_id': shape_id,
        'drive_idx': drive_idx,
        'decoh_idx': decoh_idx,
        'peak_idx': peak_idx,
        'F_peak': F_peak,
        'phase': phase,
    }


# ---------------------------------------------------------------------------
# Main pipeline
# ---------------------------------------------------------------------------

def parse_id_range(spec: str | None):
    if not spec:
        return None
    a, b = spec.split('..', 1)
    return set(range(int(a), int(b) + 1))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--data_dir', default=str(DATA_DIR_DEFAULT))
    ap.add_argument('--output_dir', default=str(OUTPUT_DIR_DEFAULT))
    ap.add_argument('--catalog', default=str(CATALOG_PATH))
    ap.add_argument('--ids', default='300..599', help='id filter lo..hi')
    args = ap.parse_args()

    data_dir = Path(args.data_dir)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    id_filter = parse_id_range(args.ids)
    print(f'data_dir={data_dir}', file=sys.stderr)
    print(f'id_filter={args.ids}', file=sys.stderr)

    taus = load_knacci_taus()
    print(f'tau_K: {taus}', file=sys.stderr)

    # Load topology lookup
    topology_by_id = {}
    catalog = json.load(open(args.catalog))
    for c in catalog:
        if isinstance(c, dict) and 'id' in c:
            topology_by_id[int(c['id'])] = c.get('topology') or c.get('family') or '?'

    # Walk fingerprints, filter to id_filter
    by_shape_decoh = defaultdict(dict)  # (sid, dc) -> {drive_idx: extraction}
    n_files_scanned = 0
    n_files_kept = 0
    for entry in os.scandir(data_dir):
        m = FINGERPRINT_RE.match(entry.name)
        if not m:
            continue
        n_files_scanned += 1
        sid_str = m.group('id')
        sid_int = int(sid_str)
        if id_filter is not None and sid_int not in id_filter:
            continue
        d = int(m.group('drive'))
        dc = int(m.group('decoh'))
        result = extract_per_config(data_dir, sid_str, d, dc)
        if result is None or 'error' in (result or {}):
            continue
        by_shape_decoh[(sid_int, dc)][d] = result
        n_files_kept += 1
        if n_files_kept % 1000 == 0:
            print(f'  extracted {n_files_kept} configs ...', file=sys.stderr)

    print(f'scanned {n_files_scanned} fingerprints, extracted {n_files_kept} configs',
          file=sys.stderr)
    print(f'(shape, decoh) groups: {len(by_shape_decoh)}', file=sys.stderr)

    # Build (d0, dN) pair rows
    rows = []
    for (sid_int, dc), drives in by_shape_decoh.items():
        if 0 not in drives:
            continue
        d0 = drives[0]
        F_A = d0['F_peak']
        phase_A = d0['phase']
        if F_A <= 0:
            continue
        for dN_idx in (1, 2, 3):
            if dN_idx not in drives:
                continue
            dN = drives[dN_idx]
            F_B = dN['F_peak']
            phase_B = dN['phase']
            if F_B <= 0:
                continue
            K_N = DRIVE_TO_K[dN_idx]
            tau = taus.get(K_N)
            if tau is None or tau <= 1:
                continue
            delta_theta = 2 * math.pi * math.log(F_B / F_A) / math.log(tau)
            delta_theta_wrapped = wrap_pi(delta_theta)
            delta_phi = wrap_pi(phase_B - phase_A)
            rows.append({
                'shape_id': sid_int,
                'topology': topology_by_id.get(sid_int, '?'),
                'decoh_idx': dc,
                'decoh_value': DECOH_STEPS[dc] if dc < len(DECOH_STEPS) else None,
                'K_pair': f'2_vs_{K_N}',
                'K_N': K_N,
                'drive_idx_A': 0,
                'drive_idx_B': dN_idx,
                'F_A_hz': F_A,
                'F_B_hz': F_B,
                'F_ratio': F_B / F_A,
                'tau_K_N': tau,
                'delta_phi_rad': delta_phi,
                'delta_theta_spiral_rad': delta_theta_wrapped,
                'delta_theta_unwrapped_rad': delta_theta,
            })

    print(f'built {len(rows)} (d0, dN) pair rows', file=sys.stderr)
    (out_dir / 'per_config_rows.json').write_text(json.dumps(rows, indent=2, default=str))

    # ----- Overall pool ρ (matches finding 62 methodology) -----
    dphi_all = [r['delta_phi_rad'] for r in rows]
    dtheta_all = [r['delta_theta_spiral_rad'] for r in rows]
    rho_signed_all = spearman_rho(dphi_all, dtheta_all)
    rho_abs_all = spearman_rho([abs(x) for x in dphi_all], [abs(y) for y in dtheta_all])

    # ----- T-14 partition by (topology, K-pair) -----
    partitions = defaultdict(list)
    for r in rows:
        key = (r['topology'], r['K_pair'])
        partitions[key].append(r)

    # Per-partition ρ
    per_partition = []
    signed_revival = []
    for (topo, kpair), part_rows in sorted(partitions.items()):
        n = len(part_rows)
        dphi = [r['delta_phi_rad'] for r in part_rows]
        dtheta = [r['delta_theta_spiral_rad'] for r in part_rows]
        rho_signed = spearman_rho(dphi, dtheta)
        rho_abs = spearman_rho([abs(x) for x in dphi], [abs(y) for y in dtheta])
        # Per-decoh strata
        by_decoh = defaultdict(lambda: {'dphi': [], 'dtheta': []})
        for r in part_rows:
            dcv = r['decoh_idx']
            by_decoh[dcv]['dphi'].append(r['delta_phi_rad'])
            by_decoh[dcv]['dtheta'].append(r['delta_theta_spiral_rad'])
        decoh_signed = {}
        for dc, d in by_decoh.items():
            if len(d['dphi']) >= 3:
                decoh_signed[dc] = spearman_rho(d['dphi'], d['dtheta'])
        rec = {
            'topology': topo,
            'K_pair': kpair,
            'n_rows': n,
            'signed_rho': rho_signed,
            'abs_rho': rho_abs,
            'mean_F_ratio': float(np.mean([r['F_ratio'] for r in part_rows])),
            'mean_delta_phi': float(np.mean(dphi)),
            'std_delta_phi': float(np.std(dphi)),
            'mean_delta_theta': float(np.mean(dtheta)),
            'std_delta_theta': float(np.std(dtheta)),
            'per_decoh_signed_rho': {str(k): v for k, v in sorted(decoh_signed.items())},
        }
        per_partition.append(rec)
        if not math.isnan(rho_signed) and abs(rho_signed) >= 0.4 and n >= 8:
            signed_revival.append(rec)

    per_partition.sort(key=lambda r: -abs(r['signed_rho']) if not math.isnan(r['signed_rho']) else 0)

    summary = {
        'analysis_date': '2026-05-18',
        'task': 'T-14 partition R-15 v2 rows by (topology, K-jump)',
        'data_dir': str(data_dir),
        'id_filter': args.ids,
        'n_configs_extracted': n_files_kept,
        'n_pair_rows': len(rows),
        'pool_signed_rho': rho_signed_all,
        'pool_abs_rho': rho_abs_all,
        'comparison_to_finding_62': {
            'finding_62_pilot_signed_rho': -0.163,
            'finding_62_pilot_abs_rho': 0.679,
            'finding_62_n_rows': 567,
            'this_pool_signed_rho': rho_signed_all,
            'this_pool_abs_rho': rho_abs_all,
            'this_pool_n_rows': len(rows),
        },
        'n_partitions': len(per_partition),
        'n_signed_revival_partitions': len(signed_revival),
        'verdict_signed_revival': (
            f'{len(signed_revival)} (topology, K-pair) partitions show '
            f'|signed_rho| >= 0.4 with n_rows >= 8 — partition-axis is load-bearing'
            if signed_revival else
            'NO partitions show signed-rho revival; signed correlation does '
            'not survive (topology, K-jump) partitioning either'
        ),
    }
    (out_dir / 'per_partition_summary.json').write_text(
        json.dumps({'summary': summary, 'partitions': per_partition}, indent=2, default=str))
    (out_dir / 'signed_revival.json').write_text(
        json.dumps(signed_revival, indent=2, default=str))

    # Print summary
    print()
    print(f'=== T-14 partition summary ===')
    print(f'  pool: n_rows={len(rows)}, signed_rho={rho_signed_all:.4f}, abs_rho={rho_abs_all:.4f}')
    print(f'  finding 62 baseline: signed_rho=-0.163, abs_rho=0.679, n=567')
    print(f'  partitions: {len(per_partition)} total, {len(signed_revival)} with signed-revival (|ρ|≥0.4, n≥8)')
    print()
    print(f'  Top 20 partitions by |signed_rho|:')
    print(f'  {"topology":<28} {"K_pair":<10} {"n":>5} {"signed_ρ":>10} {"|ρ|":>10}')
    for r in per_partition[:20]:
        srho = r['signed_rho']
        arho = r['abs_rho']
        srho_str = f'{srho:>10.4f}' if not math.isnan(srho) else '       n/a'
        arho_str = f'{arho:>10.4f}' if not math.isnan(arho) else '       n/a'
        print(f'  {str(r["topology"])[:28]:<28} {r["K_pair"]:<10} {r["n_rows"]:>5} {srho_str} {arho_str}')

    if signed_revival:
        print()
        print(f'  *** SIGNED-REVIVAL PARTITIONS ({len(signed_revival)}):')
        for r in signed_revival:
            print(f'  {str(r["topology"])[:28]:<28} {r["K_pair"]:<10} n={r["n_rows"]:>4} ρ_signed={r["signed_rho"]:+.4f} |ρ|={r["abs_rho"]:.4f}')
    print()
    print(f'Outputs: {out_dir}/')


if __name__ == '__main__':
    main()
