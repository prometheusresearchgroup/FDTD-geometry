"""F-PHOT-1 Stage A: cipher-class clustering of NIST atomic emission fingerprints.

Pre-registered test (locked before seeing data):
- For each element with NIST lines, compute a 5-feature fingerprint
- Group by cipher_harmonics_union from summary.json
- Compute F-statistic of between/within cipher-class variance in standardized fingerprint space
- Permute cipher labels 1000x, compare observed F to null
- VALIDATED if observed F >= 95th percentile (p < 0.05)
- INTERMEDIATE if 75-95th
- HONEST_NEGATIVE otherwise
- Repeat WITHIN-PERIOD and WITHIN-BLOCK to control for the two known confounds
"""
import json
import os
import glob
import csv
import math
import random
from collections import defaultdict, Counter

random.seed(20260518)  # frozen seed, pre-registered

ROOT = '/root/rhetroiluso/prometheus_research_group/geometric_wave_compute'
EL_DIR = f'{ROOT}/analyses/elements'
NIST_DIR = f'{ROOT}/data/nist_asd_lines'

IONIZATION_eV = {  # NIST first ionization energies (eV) — needed for IE-ratio feature
    'H': 13.5984, 'He': 24.5874, 'Li': 5.3917, 'Be': 9.3227, 'B': 8.2980, 'C': 11.2603,
    'N': 14.5341, 'O': 13.6181, 'F': 17.4228, 'Ne': 21.5645, 'Na': 5.1391, 'Mg': 7.6462,
    'Al': 5.9858, 'Si': 8.1517, 'P': 10.4867, 'S': 10.3600, 'Cl': 12.9676, 'Ar': 15.7596,
    'K': 4.3407, 'Ca': 6.1132, 'Sc': 6.5615, 'Ti': 6.8281, 'V': 6.7462, 'Cr': 6.7665,
    'Mn': 7.4340, 'Fe': 7.9024, 'Co': 7.8810, 'Ni': 7.6398, 'Cu': 7.7264, 'Zn': 9.3942,
    'Ga': 5.9993, 'Ge': 7.8994, 'As': 9.7886, 'Se': 9.7524, 'Br': 11.8138, 'Kr': 13.9996,
    'Rb': 4.1771, 'Sr': 5.6949, 'Y': 6.2173, 'Zr': 6.6339, 'Nb': 6.7589, 'Mo': 7.0924,
    'Ag': 7.5762, 'Sn': 7.3439, 'Xe': 12.1298, 'Cs': 3.8939, 'Ba': 5.2117, 'Ce': 5.5387,
    'Pr': 5.473, 'Nd': 5.5250, 'Sm': 5.6437, 'Eu': 5.6704, 'Gd': 6.1498, 'Au': 9.2256,
    'Hg': 10.4375,
}

EV_PER_NM = 1239.841984  # eV*nm conversion (hc)

def load_lines(path):
    """Return list of (wl_nm, intensity_float, lower_eV, upper_eV) for one element."""
    rows = []
    with open(path) as f:
        header = f.readline()
        for line in f:
            parts = line.strip().split('\t')
            if len(parts) < 4:
                continue
            wl = parts[0].strip()
            ri = parts[1].strip()
            lo = parts[2].strip()
            up = parts[3].strip()
            try:
                wl_f = float(wl)
            except ValueError:
                continue
            try:
                ri_f = float(ri)
            except ValueError:
                # treat letter-coded intensities (g, a, h, *, NA, etc.) as missing
                ri_f = None
            try:
                lo_f = float(lo) if lo != 'NA' else None
            except ValueError:
                lo_f = None
            try:
                up_f = float(up) if up != 'NA' else None
            except ValueError:
                up_f = None
            rows.append((wl_f, ri_f, lo_f, up_f))
    return rows


def fingerprint(rows, IE_eV):
    """5-feature fingerprint of an element's emission spectrum.

    F1: log10(num strong lines in visible 400-700 nm) — bounded
    F2: log10(num strong lines in near-UV 200-400 nm) — bounded
    F3: median spacing between adjacent line wavelengths (nm)
    F4: multiplet density — fraction of lines within +-0.5 nm of another line
    F5: ratio of strongest-line photon energy (eV) to IE (dimensionless)
    """
    visible = [r for r in rows if 400.0 <= r[0] <= 700.0]
    nuv = [r for r in rows if 200.0 <= r[0] < 400.0]
    F1 = math.log10(1 + len(visible))
    F2 = math.log10(1 + len(nuv))
    # F3: median Delta-wavelength using all lines in 200-800
    wls = sorted(r[0] for r in rows if 200.0 <= r[0] <= 800.0)
    if len(wls) >= 2:
        spac = [wls[i+1] - wls[i] for i in range(len(wls)-1)]
        spac.sort()
        F3 = spac[len(spac)//2]
    else:
        F3 = 0.0
    # F4: multiplet density (fraction of lines with a neighbor within 0.5 nm)
    if len(wls) >= 2:
        hit = 0
        for i, w in enumerate(wls):
            for j in (i-1, i+1):
                if 0 <= j < len(wls) and abs(wls[j] - w) <= 0.5:
                    hit += 1
                    break
        F4 = hit / len(wls)
    else:
        F4 = 0.0
    # F5: strongest-line photon energy / IE
    rated = [r for r in rows if r[1] is not None and 200.0 <= r[0] <= 800.0]
    if rated and IE_eV:
        strongest = max(rated, key=lambda r: r[1])
        F5 = (EV_PER_NM / strongest[0]) / IE_eV
    else:
        F5 = 0.0
    return [F1, F2, F3, F4, F5], len(rows), len(visible), len(nuv)


def main():
    elements = {}
    for d in sorted(os.listdir(EL_DIR)):
        s = json.load(open(os.path.join(EL_DIR, d, 'summary.json')))
        elements[s['Z']] = s

    pulled_files = sorted(glob.glob(f'{NIST_DIR}/*.tsv'))
    fingerprints = []
    for p in pulled_files:
        z = int(os.path.basename(p)[:3])
        el = elements[z]
        rows = load_lines(p)
        ie = IONIZATION_eV.get(el['symbol'], 0.0)
        fp, n_total, n_vis, n_nuv = fingerprint(rows, ie)
        cls = tuple(sorted(el['cipher_harmonics_union']))
        fingerprints.append({
            'Z': z,
            'symbol': el['symbol'],
            'period': el['period'],
            'block': el['block'],
            'cipher_class': cls,
            'cipher_class_str': '_'.join(map(str, cls)),
            'distance_to_magic': el['distance_to_magic'],
            'F1_log_nvis': fp[0],
            'F2_log_nuv': fp[1],
            'F3_median_spacing_nm': fp[2],
            'F4_multiplet_density': fp[3],
            'F5_strongest_per_IE': fp[4],
            'n_lines_total': n_total,
            'n_lines_visible': n_vis,
            'n_lines_nuv': n_nuv,
            'IE_eV': ie,
        })

    # Write fingerprints csv
    out_csv = f'{NIST_DIR}/_fingerprints.csv'
    with open(out_csv, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(fingerprints[0].keys()))
        w.writeheader()
        for r in fingerprints:
            row = dict(r)
            row['cipher_class'] = str(row['cipher_class'])
            w.writerow(row)
    print(f'wrote {out_csv} with {len(fingerprints)} rows')

    # ===== ANALYSIS =====
    feat_keys = ['F1_log_nvis', 'F2_log_nuv', 'F3_median_spacing_nm',
                 'F4_multiplet_density', 'F5_strongest_per_IE']
    # standardize each feature (z-score across all elements)
    feats = {k: [r[k] for r in fingerprints] for k in feat_keys}
    def mean(xs): return sum(xs) / len(xs)
    def std(xs, m=None):
        m = mean(xs) if m is None else m
        return math.sqrt(sum((x-m)**2 for x in xs) / max(1, len(xs)-1))
    means = {k: mean(feats[k]) for k in feat_keys}
    stds = {k: std(feats[k], means[k]) for k in feat_keys}

    def vec(row):
        return [(row[k] - means[k]) / (stds[k] if stds[k] > 0 else 1.0) for k in feat_keys]

    Z_vec = {r['Z']: vec(r) for r in fingerprints}
    cls_of = {r['Z']: r['cipher_class'] for r in fingerprints}
    per_of = {r['Z']: r['period'] for r in fingerprints}
    blk_of = {r['Z']: r['block'] for r in fingerprints}

    def f_stat(labels):
        """Multivariate F-statistic: trace(between)/trace(within) for partition by labels."""
        groups = defaultdict(list)
        for z, v in Z_vec.items():
            groups[labels[z]].append(v)
        # overall centroid
        all_vec = list(Z_vec.values())
        K = len(all_vec[0])
        centroid = [mean([v[k] for v in all_vec]) for k in range(K)]
        between = 0.0
        within = 0.0
        for lbl, vs in groups.items():
            if len(vs) < 2:
                continue
            g_centroid = [mean([v[k] for v in vs]) for k in range(K)]
            between += len(vs) * sum((g_centroid[k] - centroid[k])**2 for k in range(K))
            for v in vs:
                within += sum((v[k] - g_centroid[k])**2 for k in range(K))
        if within == 0:
            return float('inf')
        return between / within

    def perm_test(labels, n_perm=1000):
        observed = f_stat(labels)
        zs = list(labels.keys())
        label_vals = [labels[z] for z in zs]
        null = []
        for _ in range(n_perm):
            shuffled = label_vals[:]
            random.shuffle(shuffled)
            null.append(f_stat(dict(zip(zs, shuffled))))
        null_sorted = sorted(null)
        # p-value: fraction of nulls >= observed
        count_ge = sum(1 for x in null if x >= observed)
        p = count_ge / n_perm
        # percentile of observed in null distribution
        rank = sum(1 for x in null if x < observed)
        pct = 100.0 * rank / n_perm
        return {
            'observed_F': observed,
            'p_value': p,
            'percentile': pct,
            'null_median': null_sorted[n_perm // 2],
            'null_95': null_sorted[int(n_perm * 0.95)],
            'null_99': null_sorted[int(n_perm * 0.99)],
        }

    print('\n=== TEST 1: cipher-class clustering (primary pre-registered test) ===')
    r1 = perm_test(cls_of)
    for k, v in r1.items(): print(f'  {k}: {v}')

    print('\n=== TEST 2: period clustering (sanity / confound bound) ===')
    r2 = perm_test(per_of)
    for k, v in r2.items(): print(f'  {k}: {v}')

    print('\n=== TEST 3: block clustering (sanity / confound bound) ===')
    r3 = perm_test(blk_of)
    for k, v in r3.items(): print(f'  {k}: {v}')

    # ===== Within-period: does cipher cluster within a period? =====
    print('\n=== TEST 4: cipher clustering WITHIN PERIOD (controls period confound) ===')
    by_period = defaultdict(dict)
    for z, p in per_of.items():
        by_period[p][z] = cls_of[z]
    within_period_F = 0.0
    within_period_count = 0
    for p, lbls in by_period.items():
        if len(set(lbls.values())) < 2 or len(lbls) < 4:
            continue
        # need to compute F-stat on this subset using the global Z_vec
        old_globals = {}
        groups = defaultdict(list)
        for z, lbl in lbls.items():
            groups[lbl].append(Z_vec[z])
        all_vec = [Z_vec[z] for z in lbls]
        K = len(all_vec[0])
        centroid = [mean([v[k] for v in all_vec]) for k in range(K)]
        between = 0.0
        within = 0.0
        for lbl, vs in groups.items():
            if len(vs) < 2:
                continue
            g = [mean([v[k] for v in vs]) for k in range(K)]
            between += len(vs) * sum((g[k] - centroid[k])**2 for k in range(K))
            for v in vs:
                within += sum((v[k] - g[k])**2 for k in range(K))
        if within > 0:
            f = between / within
            within_period_F += f
            within_period_count += 1
            print(f'  period {p}: cipher classes {set(lbls.values())}, F={f:.4f}, n={len(lbls)}')

    # permute cipher within period
    null_wp = []
    cls_by_period = {p: [cls_of[z] for z in zs] for p, zs in by_period.items()}
    period_zs = {p: list(zs.keys()) for p, zs in by_period.items()}
    for _ in range(1000):
        shuf_cls = {}
        for p, zs in period_zs.items():
            shuffled = cls_by_period[p][:]
            random.shuffle(shuffled)
            for z, c in zip(zs, shuffled):
                shuf_cls[z] = c
        F_sum = 0.0
        for p, zs in period_zs.items():
            if len(zs) < 4 or len(set(shuf_cls[z] for z in zs)) < 2:
                continue
            groups = defaultdict(list)
            for z in zs: groups[shuf_cls[z]].append(Z_vec[z])
            all_vec = [Z_vec[z] for z in zs]
            K = len(all_vec[0])
            centroid = [mean([v[k] for v in all_vec]) for k in range(K)]
            between = 0.0; within = 0.0
            for lbl, vs in groups.items():
                if len(vs) < 2: continue
                g = [mean([v[k] for v in vs]) for k in range(K)]
                between += len(vs) * sum((g[k] - centroid[k])**2 for k in range(K))
                for v in vs:
                    within += sum((v[k] - g[k])**2 for k in range(K))
            if within > 0:
                F_sum += between / within
        null_wp.append(F_sum)
    null_wp_sorted = sorted(null_wp)
    p_wp = sum(1 for x in null_wp if x >= within_period_F) / 1000.0
    pct_wp = 100.0 * sum(1 for x in null_wp if x < within_period_F) / 1000.0
    print(f'  Within-period summed F: {within_period_F:.4f}')
    print(f'  null median: {null_wp_sorted[500]:.4f}; null 95th: {null_wp_sorted[950]:.4f}')
    print(f'  p-value within-period: {p_wp:.4f}; percentile: {pct_wp:.1f}%')

    # ===== Within-block: cipher cluster within block? =====
    print('\n=== TEST 5: cipher clustering WITHIN BLOCK (controls block confound) ===')
    by_block = defaultdict(dict)
    for z, b in blk_of.items():
        by_block[b][z] = cls_of[z]
    within_block_F = 0.0
    for b, lbls in by_block.items():
        if len(set(lbls.values())) < 2 or len(lbls) < 4:
            print(f'  block {b}: skipped (n={len(lbls)}, n_classes={len(set(lbls.values()))})')
            continue
        groups = defaultdict(list)
        for z, lbl in lbls.items():
            groups[lbl].append(Z_vec[z])
        all_vec = [Z_vec[z] for z in lbls]
        K = len(all_vec[0])
        centroid = [mean([v[k] for v in all_vec]) for k in range(K)]
        between = 0.0; within = 0.0
        for lbl, vs in groups.items():
            if len(vs) < 2: continue
            g = [mean([v[k] for v in vs]) for k in range(K)]
            between += len(vs) * sum((g[k] - centroid[k])**2 for k in range(K))
            for v in vs:
                within += sum((v[k] - g[k])**2 for k in range(K))
        if within > 0:
            f = between / within
            within_block_F += f
            print(f'  block {b}: cipher classes {set(lbls.values())}, F={f:.4f}, n={len(lbls)}')
    null_wb = []
    cls_by_block = {b: [cls_of[z] for z in zs] for b, zs in by_block.items()}
    block_zs = {b: list(zs.keys()) for b, zs in by_block.items()}
    for _ in range(1000):
        shuf_cls = {}
        for b, zs in block_zs.items():
            shuffled = cls_by_block[b][:]
            random.shuffle(shuffled)
            for z, c in zip(zs, shuffled):
                shuf_cls[z] = c
        F_sum = 0.0
        for b, zs in block_zs.items():
            if len(zs) < 4 or len(set(shuf_cls[z] for z in zs)) < 2:
                continue
            groups = defaultdict(list)
            for z in zs: groups[shuf_cls[z]].append(Z_vec[z])
            all_vec = [Z_vec[z] for z in zs]
            K = len(all_vec[0])
            centroid = [mean([v[k] for v in all_vec]) for k in range(K)]
            between = 0.0; within = 0.0
            for lbl, vs in groups.items():
                if len(vs) < 2: continue
                g = [mean([v[k] for v in vs]) for k in range(K)]
                between += len(vs) * sum((g[k] - centroid[k])**2 for k in range(K))
                for v in vs:
                    within += sum((v[k] - g[k])**2 for k in range(K))
            if within > 0:
                F_sum += between / within
        null_wb.append(F_sum)
    null_wb_sorted = sorted(null_wb)
    p_wb = sum(1 for x in null_wb if x >= within_block_F) / 1000.0
    pct_wb = 100.0 * sum(1 for x in null_wb if x < within_block_F) / 1000.0
    print(f'  Within-block summed F: {within_block_F:.4f}')
    print(f'  null median: {null_wb_sorted[500]:.4f}; null 95th: {null_wb_sorted[950]:.4f}')
    print(f'  p-value within-block: {p_wb:.4f}; percentile: {pct_wb:.1f}%')

    # ===== Final verdict =====
    def verdict(pct):
        if pct >= 95.0: return 'VALIDATED'
        if pct >= 75.0: return 'INTERMEDIATE'
        return 'HONEST_NEGATIVE'

    print('\n=== F-PHOT-1 STAGE A VERDICT ===')
    print(f'  Cipher-class primary test:   {verdict(r1["percentile"])} (pct={r1["percentile"]:.1f}, F={r1["observed_F"]:.4f}, p={r1["p_value"]:.4f})')
    print(f'  Period clustering reference: F={r2["observed_F"]:.4f}, pct={r2["percentile"]:.1f}')
    print(f'  Block clustering reference:  F={r3["observed_F"]:.4f}, pct={r3["percentile"]:.1f}')
    print(f'  Within-period cipher test:   {verdict(pct_wp)} (pct={pct_wp:.1f}, p={p_wp:.4f})')
    print(f'  Within-block cipher test:    {verdict(pct_wb)} (pct={pct_wb:.1f}, p={p_wb:.4f})')

    # ===== Per-class summaries =====
    print('\n=== Per-class fingerprint means ===')
    cls_rows = defaultdict(list)
    for r in fingerprints:
        cls_rows[r['cipher_class_str']].append(r)
    for cls, rows in sorted(cls_rows.items()):
        print(f'  class {cls} (n={len(rows)}):')
        for k in feat_keys:
            vals = [r[k] for r in rows]
            print(f'    {k}: mean={mean(vals):.4f}, std={std(vals):.4f}')

    # write a results JSON for the finding doc
    results = {
        'n_elements': len(fingerprints),
        'features': feat_keys,
        'test_1_cipher_primary': r1,
        'test_2_period_ref': r2,
        'test_3_block_ref': r3,
        'test_4_within_period': {
            'observed_F_sum': within_period_F,
            'null_median': null_wp_sorted[500],
            'null_95': null_wp_sorted[950],
            'p_value': p_wp,
            'percentile': pct_wp,
        },
        'test_5_within_block': {
            'observed_F_sum': within_block_F,
            'null_median': null_wb_sorted[500],
            'null_95': null_wb_sorted[950],
            'p_value': p_wb,
            'percentile': pct_wb,
        },
        'verdict_primary': verdict(r1['percentile']),
        'verdict_within_period': verdict(pct_wp),
        'verdict_within_block': verdict(pct_wb),
    }
    with open(f'{NIST_DIR}/_results.json', 'w') as f:
        json.dump(results, f, indent=2, default=str)
    print(f'\nwrote results to {NIST_DIR}/_results.json')


if __name__ == '__main__':
    main()
