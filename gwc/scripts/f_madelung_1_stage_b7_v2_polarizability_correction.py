"""F-MADELUNG-1 Stage B7-v2: Polarizability magnitude with R_bicone proxy
refinement: cipher_aufbau_step_in_block (within-period discriminating).

PRE-REGISTERED at:
  prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_dimensional_bridge_description.md
  Section 6 (B7-v2 full pre-reg locked)

Companion to:
  - findings/98_f_madelung_1_stage_b7_polarizability_correction.md (B7 baseline)
  - tests/test_f_madelung_1_stage_b7_polarizability_description.md (B7 original
    pre-reg)
  - scripts/f_madelung_1_stage_b7_polarizability_correction.py (B7 script)
  - scripts/_v13_common.py (cipher_aufbau_step_in_block defined as
    `ElementV13.block_step_index`; reused here per pre-reg direction)

Locked at pre-reg time (umbrella section 6, DO NOT change after data
inspection):
  - R_bicone proxy: cipher_aufbau_step_in_block — ordinal position of the
    element within its active block's Aufbau filling sequence, derived from
    cipher's per-element rendering output (`filled_subshells` in summary.json)
    via `ElementV13.block_step_index` in `_v13_common.py`. Clearly tagged as
    calibration scaffolding for cipher v13's eventual K_ladder_position.
    Per [[feedback_cipher_native_vocabulary_no_pauli_imports]]: block label is
    a Pauli-derived grouping; the within-block step is read from the cipher's
    own filling-order output.
  - Correction formula: corrected_score_v2 = n_cipher_harmonics
    * sqrt(cipher_aufbau_step_in_block) — same sqrt weighting as B7; ONLY the
    proxy changes (per [[feedback_cipher_no_corrections]] no formula shopping;
    only proxy refinement under separate pre-reg).
  - Verdict gates (numerical thresholds identical to B7):
      VALIDATED        rho >= 0.60
      INTERMEDIATE     0.40 < rho < 0.60
      HONEST_NEGATIVE  rho <= 0.40
      ANTI_DIRECTION   rho < rho_baseline (= 0.4007) -- v2 proxy makes the
                       n=86 correlation WORSE than the unperturbed baseline.
                       Note: this gate definition differs from B7 (which used
                       rho < 0.20). The umbrella pre-reg locks ANTI_DIR for
                       v2 against the baseline because B7-v2's primary
                       contribution is "does the new proxy beat the baseline?";
                       a v2 result below baseline is the wrong-direction
                       signature.
  - Permutation seed: 20260520 (NEW seed vs B7's 20260519; per task
    instructions, the two stages must be statistically independent).
  - Permutations: 10000 shuffles; two-sided p.
  - Baseline for comparison: rho_baseline = 0.4007 (F-PHOT-2 P3, finding 88);
    B7 result: rho_B7 = 0.4904 (finding 98).
  - Corpus: 86 elements Z=1..86 from data/atomic_polarizability/_table.csv
    (matches B7 corpus exactly).

Lanthanide within-class diagnostic (load-bearing per task brief):
  B7's lanthanide subset (Z=58..70) collapsed under n_outer to constant value
  (= 6) -> ρ_within = 0.0 degenerate. B7-v2's predicted lift: with
  cipher_aufbau_step_in_block, 12 of 13 lanthanides have distinct step values
  (Eu = Gd = 7 is the only collision, from Gd's 4f^7 5d^1 half-filled
  stability). The within-lanthanide rho is the test of whether the proxy
  refinement carries discriminative content where B7 was blind.

Alkali within-class diagnostic:
  Alkalis Z = {3, 11, 19, 37, 55} all have cipher_aufbau_step_in_block = 1
  (single ns^1 valence electron, first step of each s-block). Under
  corrected_score_v2 = n_cipher_harmonics * sqrt(1) = n_cipher_harmonics, the
  v2 within-alkali rho collapses to the cipher-only baseline within-alkali
  (~0.79 per finding 98). The strong B7 alkali signal (rho_corr_within =
  0.900) came from n_outer's across-period variation, which v2 trades away.
  This is structurally expected and documented in the pre-reg.

Per [[feedback_cipher_no_corrections]]: locked formula + proxy stand; if v2
fails its gates, the verdict is HONEST_NEG; do NOT formula-shop.

Data:
  - data/atomic_polarizability/_table.csv (86 rows, F-PHOT-2 finding 88)
  - analyses/elements/<Z:03d>_<Sym>/summary.json (filled_subshells ->
    cipher_aufbau_step_in_block via _v13_common.ElementV13.block_step_index)
"""
import os
import sys
import csv
import json
import math
import random
from collections import defaultdict
from datetime import datetime

random.seed(20260520)

ROOT = '/root/rhetroiluso/prometheus_research_group/geometric_wave_compute'
EL_DIR = f'{ROOT}/analyses/elements'
DATA_CSV = f'{ROOT}/data/atomic_polarizability/_table.csv'
OUT_DIR = f'{ROOT}/analyses/f_madelung_1_stage_b7_v2'
os.makedirs(OUT_DIR, exist_ok=True)

# Reuse cipher_aufbau_step_in_block definition (per pre-reg direction)
sys.path.insert(0, f'{ROOT}/scripts')
from _v13_common import load_element_v13  # noqa: E402

# ----------------------------------------------------------------------
# Logging
# ----------------------------------------------------------------------
log_lines = []
def log(msg):
    line = f'[{datetime.utcnow().isoformat()}Z] {msg}'
    log_lines.append(line)
    print(line)

log('F-MADELUNG-1 Stage B7-v2 polarizability correction (aufbau-step proxy) — start')
log('seed=20260520')
log(f'data csv: {DATA_CSV}')
log(f'elements dir: {EL_DIR}')
log(f'out dir: {OUT_DIR}')

# ----------------------------------------------------------------------
# Symbol map (must match B7 + analyses/elements/<Z:03d>_<Sym>/ naming)
# ----------------------------------------------------------------------
SYMS = ['H','He','Li','Be','B','C','N','O','F','Ne','Na','Mg','Al','Si','P','S','Cl','Ar',
        'K','Ca','Sc','Ti','V','Cr','Mn','Fe','Co','Ni','Cu','Zn','Ga','Ge','As','Se','Br','Kr',
        'Rb','Sr','Y','Zr','Nb','Mo','Tc','Ru','Rh','Pd','Ag','Cd','In','Sn','Sb','Te','I','Xe',
        'Cs','Ba','La','Ce','Pr','Nd','Pm','Sm','Eu','Gd','Tb','Dy','Ho','Er','Tm','Yb','Lu',
        'Hf','Ta','W','Re','Os','Ir','Pt','Au','Hg','Tl','Pb','Bi','Po','At','Rn']

def symbol_for(Z):
    return SYMS[Z-1]

# ----------------------------------------------------------------------
# cipher_aufbau_step_in_block (R_bicone PROXY v2 — cipher-native filling
# sequence + Pauli-derived block grouping; clearly tagged per pre-reg)
# ----------------------------------------------------------------------
def cipher_aufbau_step_in_block_for(Z):
    """Return cipher_aufbau_step_in_block per pre-reg umbrella section 5.

    Operational definition: ordinal position of the element within its active
    block's Aufbau filling sequence, computed from cipher's per-element
    rendering (summary.json filled_subshells) via _v13_common.ElementV13
    .block_step_index.

    For elements where the filling_shell occupancy already encodes the step
    (s-block: 1s..ns; p-block: np^1..6; d-block: nd^1..10; f-block: 4f^1..14
    for lanthanides, 5f^1..14 for actinides), this returns occupancy.

    Special cases:
      - La (Z=57): block label = 'f' but 4f shell has occupancy 0; cipher
        rendering returns the last block-matched shell (5d) -> step = 1.
        (La is NOT in the lanthanide subset Z=58..70 per pre-reg.)
    """
    el = load_element_v13(Z)
    if el is None:
        raise RuntimeError(f'no v13 rendering for Z={Z}')
    return el.block_step_index


# ----------------------------------------------------------------------
# Spearman + permutation (reused from B7 script structure; mid-rank for ties;
# permutation seed 20260520 per pre-reg; algorithm verbatim from B7)
# ----------------------------------------------------------------------
def spearman_rho(xs, ys):
    n = len(xs)
    if n == 0:
        return 0.0
    def ranks(vals):
        idx = sorted(range(n), key=lambda i: vals[i])
        r = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and vals[idx[j+1]] == vals[idx[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1.0
            for k in range(i, j+1):
                r[idx[k]] = avg
            i = j + 1
        return r
    rx, ry = ranks(xs), ranks(ys)
    mx, my = sum(rx)/n, sum(ry)/n
    num = sum((rx[i]-mx) * (ry[i]-my) for i in range(n))
    den = math.sqrt(sum((rx[i]-mx)**2 for i in range(n)) * sum((ry[i]-my)**2 for i in range(n)))
    return num / den if den > 0 else 0.0


def spearman_perm_p(rho_obs, xs, ys, n_perm=10000, seed=20260520):
    """Permutation null on (xs, ys) -> rho. Two-sided p.

    Per pre-reg: shuffle y-ranks against x-ranks; reuse exact same data points.
    Implementation: build ranks of xs and ys once, then permute the y-rank
    order. Algorithm verbatim from B7 (only seed differs).
    """
    n = len(xs)
    def ranks(vals):
        idx = sorted(range(n), key=lambda i: vals[i])
        r = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and vals[idx[j+1]] == vals[idx[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1.0
            for k in range(i, j+1):
                r[idx[k]] = avg
            i = j + 1
        return r
    rx = ranks(xs)
    ry = ranks(ys)
    mx = sum(rx) / n
    my = sum(ry) / n
    sx = sum((rx[i]-mx)**2 for i in range(n))
    sy_const = sum((ry[i]-my)**2 for i in range(n))  # invariant under permutation
    den = math.sqrt(sx * sy_const) if sx > 0 and sy_const > 0 else 0.0
    if den == 0:
        return 1.0
    null = []
    rng = random.Random(seed)
    for _ in range(n_perm):
        shuf = ry[:]
        rng.shuffle(shuf)
        num = sum((rx[i]-mx) * (shuf[i]-my) for i in range(n))
        null.append(num / den)
    abs_obs = abs(rho_obs)
    cnt = sum(1 for r in null if abs(r) >= abs_obs)
    return cnt / n_perm


# ----------------------------------------------------------------------
# Load F-PHOT-2 P3 data (same 86-element corpus as B7)
# ----------------------------------------------------------------------
log('loading F-PHOT-2 P3 data table')
rows = []
with open(DATA_CSV) as f:
    rdr = csv.DictReader(f)
    for r in rdr:
        rows.append({
            'Z': int(r['Z']),
            'symbol': r['symbol'],
            'period': int(r['period']),
            'block': r['block'],
            'cipher_class_str': r['cipher_class_str'],
            'n_cipher_harmonics': int(r['n_cipher_harmonics']),
            'alpha_au': float(r['alpha_au']),
            'log_alpha': float(r['log_alpha']),
            'ground_J': float(r['ground_J']),
            'anisotropy_class': r['anisotropy_class'],
        })
log(f'loaded {len(rows)} elements')
assert len(rows) == 86, f'expected 86 rows, got {len(rows)}'

# ----------------------------------------------------------------------
# Attach cipher_aufbau_step_in_block (R_bicone PROXY v2)
# ----------------------------------------------------------------------
log('attaching cipher_aufbau_step_in_block (R_bicone proxy v2)')
for r in rows:
    r['cipher_aufbau_step_in_block'] = cipher_aufbau_step_in_block_for(r['Z'])

step_values = [r['cipher_aufbau_step_in_block'] for r in rows]
log(f'cipher_aufbau_step_in_block range: [{min(step_values)}, {max(step_values)}]')

# Sanity check on lanthanide non-degeneracy (the load-bearing pre-reg promise)
lan_steps = sorted(set(r['cipher_aufbau_step_in_block'] for r in rows if 58 <= r['Z'] <= 70))
log(f'lanthanide unique step values: {lan_steps}')

# ----------------------------------------------------------------------
# Compute corrected_score_v2 per pre-registered formula
# ----------------------------------------------------------------------
log('computing corrected_score_v2 = n_cipher_harmonics * sqrt(cipher_aufbau_step_in_block)')
for r in rows:
    r['corrected_score_v2'] = r['n_cipher_harmonics'] * math.sqrt(r['cipher_aufbau_step_in_block'])

# ----------------------------------------------------------------------
# Main statistic: Spearman rho between corrected_score_v2 and log_alpha
# (n=86, verdict-bearing)
# ----------------------------------------------------------------------
xs_corr = [r['corrected_score_v2'] for r in rows]
ys = [r['log_alpha'] for r in rows]
rho_corr_v2 = spearman_rho(xs_corr, ys)
log(f'rho_corrected_v2 = {rho_corr_v2:.6f}')

p_corr_v2 = spearman_perm_p(rho_corr_v2, xs_corr, ys, n_perm=10000, seed=20260520)
log(f'permutation p (two-sided, 10000 shuffles, seed 20260520) = {p_corr_v2:.6f}')

# Baseline sanity (cipher-only, must match F-PHOT-2 P3 = 0.4007)
xs_baseline = [r['n_cipher_harmonics'] for r in rows]
rho_baseline = spearman_rho(xs_baseline, ys)
log(f'rho_baseline (cipher-only, sanity check vs finding 88 = 0.4007) = {rho_baseline:.6f}')

# Scale-only Spearman (cipher_aufbau_step_in_block alone vs log_alpha)
xs_scale = [r['cipher_aufbau_step_in_block'] for r in rows]
rho_scale_only = spearman_rho(xs_scale, ys)
log(f'rho_scale_only (cipher_aufbau_step_in_block alone) = {rho_scale_only:.6f}')

# Reference: B7's rho_corrected (finding 98) for direct comparison
RHO_B7 = 0.4904  # finding 98 main number
RHO_PHOT2_P3 = 0.4007  # finding 88 baseline

# ----------------------------------------------------------------------
# Verdict per pre-registered gates (locked, identical numerical thresholds
# to B7; ANTI_DIR gate is "below baseline" for v2 per umbrella section 6)
# ----------------------------------------------------------------------
if rho_corr_v2 >= 0.60:
    verdict = 'VALIDATED'
elif rho_corr_v2 > 0.40:
    verdict = 'INTERMEDIATE'
elif rho_corr_v2 < RHO_PHOT2_P3:
    verdict = 'ANTI_DIRECTION'
else:
    verdict = 'HONEST_NEGATIVE'

log(f'VERDICT: {verdict}')

# ----------------------------------------------------------------------
# Within-lanthanide subset (Z=58..70) — LOAD-BEARING DIAGNOSTIC
# ----------------------------------------------------------------------
lan_rows = [r for r in rows if 58 <= r['Z'] <= 70]
lan_corr = [r['corrected_score_v2'] for r in lan_rows]
lan_logs = [r['log_alpha'] for r in lan_rows]
lan_baseline = [r['n_cipher_harmonics'] for r in lan_rows]
lan_steps_only = [r['cipher_aufbau_step_in_block'] for r in lan_rows]
lan_rho_corrected_v2 = spearman_rho(lan_corr, lan_logs)
lan_rho_baseline = spearman_rho(lan_baseline, lan_logs)
lan_rho_step_only = spearman_rho(lan_steps_only, lan_logs)

lan_summary = {
    'n_lanthanides': len(lan_rows),
    'Z_range': [58, 70],
    'unique_step_values': sorted(set(lan_steps_only)),
    'rho_baseline_within_lanthanides': lan_rho_baseline,
    'rho_corrected_v2_within_lanthanides': lan_rho_corrected_v2,
    'rho_step_only_within_lanthanides': lan_rho_step_only,
    'B7_rho_corrected_within_lanthanides': 0.0,  # finding 98 (degenerate)
    'note': ('B7 was degenerate within lanthanides (n_outer constant = 6, '
             'ρ_corr_within = 0.000). B7-v2 substitutes '
             'cipher_aufbau_step_in_block; the within-lanthanide rho is the '
             'load-bearing diagnostic of whether the proxy refinement carries '
             'discriminative content where B7 was blind.'),
    'detail': [
        {'Z': r['Z'], 'symbol': r['symbol'],
         'cipher_aufbau_step': r['cipher_aufbau_step_in_block'],
         'n_cipher_harmonics': r['n_cipher_harmonics'],
         'corrected_score_v2': r['corrected_score_v2'],
         'alpha_au': r['alpha_au'], 'log_alpha': r['log_alpha']}
        for r in sorted(lan_rows, key=lambda x: x['Z'])
    ],
}

# ----------------------------------------------------------------------
# Within-alkali subset (Z = 3, 11, 19, 37, 55) — DIAGNOSTIC
# Expected to COLLAPSE to baseline within-alkali (all alkalis have step = 1).
# ----------------------------------------------------------------------
alk_Z = [3, 11, 19, 37, 55]
alk_rows = [r for r in rows if r['Z'] in alk_Z]
alk_corr = [r['corrected_score_v2'] for r in alk_rows]
alk_logs = [r['log_alpha'] for r in alk_rows]
alk_baseline = [r['n_cipher_harmonics'] for r in alk_rows]
alk_rho_corrected_v2 = spearman_rho(alk_corr, alk_logs)
alk_rho_baseline = spearman_rho(alk_baseline, alk_logs)

alk_summary = {
    'n_alkalis': len(alk_rows),
    'Z': alk_Z,
    'rho_baseline_within_alkalis': alk_rho_baseline,
    'rho_corrected_v2_within_alkalis': alk_rho_corrected_v2,
    'B7_rho_corrected_within_alkalis': 0.9000,  # finding 98
    'note': ('All alkalis Z={3,11,19,37,55} have cipher_aufbau_step_in_block '
             '= 1 (single ns^1 valence). corrected_score_v2 collapses to '
             'n_cipher_harmonics * sqrt(1) = n_cipher_harmonics, so '
             'within-alkali rho_v2 = baseline within-alkali rho. The strong '
             'B7 alkali signal (rho_corr_within = 0.900) came from n_outer '
             'across-period variation, which v2 trades away in favor of '
             'within-period (within-block) discrimination.'),
    'detail': [
        {'Z': r['Z'], 'symbol': r['symbol'],
         'cipher_aufbau_step': r['cipher_aufbau_step_in_block'],
         'n_cipher_harmonics': r['n_cipher_harmonics'],
         'corrected_score_v2': r['corrected_score_v2'],
         'alpha_au': r['alpha_au'], 'log_alpha': r['log_alpha']}
        for r in sorted(alk_rows, key=lambda x: x['Z'])
    ],
}

# ----------------------------------------------------------------------
# Within-d-block subset (Z=21..30, 39..48, 72..80) — DIAGNOSTIC
# d-block has within-block step variation (1..10) and is where v2 should
# add discrimination over n_outer (which lumped d-block by period).
# ----------------------------------------------------------------------
d_Z = list(range(21, 31)) + list(range(39, 49)) + list(range(72, 81))
d_rows = [r for r in rows if r['Z'] in d_Z]
d_corr = [r['corrected_score_v2'] for r in d_rows]
d_logs = [r['log_alpha'] for r in d_rows]
d_baseline = [r['n_cipher_harmonics'] for r in d_rows]
d_rho_corrected_v2 = spearman_rho(d_corr, d_logs)
d_rho_baseline = spearman_rho(d_baseline, d_logs)

d_summary = {
    'n_d_block': len(d_rows),
    'Z_groups': {'3d': list(range(21, 31)), '4d': list(range(39, 49)), '5d': list(range(72, 81))},
    'rho_baseline_within_d_block': d_rho_baseline,
    'rho_corrected_v2_within_d_block': d_rho_corrected_v2,
    'note': ('d-block has within-block step variation 1..10 across each '
             'period (3d, 4d, 5d). v2 within-d-block rho tests whether the '
             'proxy captures the across-d-row trend (early-d high alpha; '
             'late-d compressed).'),
    'detail': [
        {'Z': r['Z'], 'symbol': r['symbol'],
         'cipher_aufbau_step': r['cipher_aufbau_step_in_block'],
         'n_cipher_harmonics': r['n_cipher_harmonics'],
         'corrected_score_v2': r['corrected_score_v2'],
         'alpha_au': r['alpha_au'], 'log_alpha': r['log_alpha']}
        for r in sorted(d_rows, key=lambda x: x['Z'])
    ],
}

# ----------------------------------------------------------------------
# Descriptive class breakdown (NOT verdict-bearing)
# ----------------------------------------------------------------------
by_cipher = defaultdict(list)
for r in rows:
    by_cipher[r['cipher_class_str']].append(r)

class_breakdown = []
for ck in sorted(by_cipher.keys(), key=lambda k: (len(k), k)):
    recs = by_cipher[ck]
    cscores = [r['corrected_score_v2'] for r in recs]
    logs = [r['log_alpha'] for r in recs]
    steps_in_class = [r['cipher_aufbau_step_in_block'] for r in recs]
    within_rho = spearman_rho(cscores, logs) if len(set(cscores)) > 1 and len(recs) >= 3 else None
    class_breakdown.append({
        'cipher_class': ck,
        'n': len(recs),
        'mean_corrected_score_v2': sum(cscores) / len(cscores),
        'min_corrected_score_v2': min(cscores),
        'max_corrected_score_v2': max(cscores),
        'mean_log_alpha': sum(logs) / len(logs),
        'min_log_alpha': min(logs),
        'max_log_alpha': max(logs),
        'mean_cipher_aufbau_step_in_block': sum(steps_in_class) / len(steps_in_class),
        'within_class_spearman_corrected_v2_vs_logalpha': within_rho,
    })

# ----------------------------------------------------------------------
# Within-period sub-tests (descriptive)
# ----------------------------------------------------------------------
within_period = {}
for period in [2, 3, 4, 5, 6]:
    pr = [r for r in rows if r['period'] == period]
    if len(pr) < 5:
        continue
    xs_b = [r['n_cipher_harmonics'] for r in pr]
    xs_c = [r['corrected_score_v2'] for r in pr]
    ys_p = [r['log_alpha'] for r in pr]
    within_period[period] = {
        'n': len(pr),
        'rho_baseline': spearman_rho(xs_b, ys_p),
        'rho_corrected_v2': spearman_rho(xs_c, ys_p),
        'step_range_in_period': [min(r['cipher_aufbau_step_in_block'] for r in pr),
                                 max(r['cipher_aufbau_step_in_block'] for r in pr)],
    }

# ----------------------------------------------------------------------
# Block breakdown (descriptive; v2 should resolve within-block better than B7)
# ----------------------------------------------------------------------
within_block = {}
for blk in ['s', 'p', 'd', 'f']:
    br = [r for r in rows if r['block'] == blk]
    if len(br) < 3:
        continue
    xs_b = [r['n_cipher_harmonics'] for r in br]
    xs_c = [r['corrected_score_v2'] for r in br]
    ys_b = [r['log_alpha'] for r in br]
    within_block[blk] = {
        'n': len(br),
        'rho_baseline': spearman_rho(xs_b, ys_b),
        'rho_corrected_v2': spearman_rho(xs_c, ys_b),
    }

# ----------------------------------------------------------------------
# Write outputs
# ----------------------------------------------------------------------
per_element = [{
    'Z': r['Z'], 'symbol': r['symbol'], 'period': r['period'], 'block': r['block'],
    'cipher_class_str': r['cipher_class_str'],
    'n_cipher_harmonics': r['n_cipher_harmonics'],
    'cipher_aufbau_step_in_block': r['cipher_aufbau_step_in_block'],
    'corrected_score_v2': r['corrected_score_v2'],
    'alpha_au': r['alpha_au'],
    'log_alpha': r['log_alpha'],
} for r in rows]

with open(f'{OUT_DIR}/per_element_corrected.json', 'w') as f:
    json.dump(per_element, f, indent=2)
log(f'wrote {OUT_DIR}/per_element_corrected.json')

summary = {
    'test': 'F-MADELUNG-1 Stage B7-v2 polarizability correction (aufbau-step proxy)',
    'pre_registered_at': 'prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_dimensional_bridge_description.md (Section 6)',
    'date': '2026-05-19',
    'seed': 20260520,
    'n_elements': len(rows),
    'data_source': ('F-PHOT-2 P3 corpus: Schwerdtfeger & Nagle 2019 Mol. Phys. 117:1200, '
                    'DOI 10.1080/00268976.2018.1535143; values in atomic units. '
                    '86 elements Z=1..86. Identical corpus to B7 (finding 98).'),
    'R_bicone_proxy_v2': {
        'name': 'cipher_aufbau_step_in_block',
        'definition': ('Ordinal position of the element within its active block\'s '
                       'Aufbau filling sequence, derived from cipher\'s per-element '
                       'rendering output (filled_subshells in summary.json) via '
                       'ElementV13.block_step_index in _v13_common.py.'),
        'operational': ('block_step_index = min(filling_shell.occupancy, '
                        'filling_shell.capacity); filling_shell is 4f for Z=58..71, '
                        '5f for Z=89..103, else the outermost block-matching shell.'),
        'tag': ('CIPHER-AUFBAU PROXY pending cipher v13 K_ladder_position '
                'implementation. The Aufbau filling SEQUENCE is read from cipher\'s '
                'own per-element rendering; the BLOCK label is Pauli-derived '
                'grouping. Clearly tagged.'),
        'discipline_ref': '[[feedback_cipher_native_vocabulary_no_pauli_imports]]',
        'range_in_dataset': [min(step_values), max(step_values)],
        'lanthanide_unique_values_Z58_70': lan_steps,
    },
    'correction_formula_v2': {
        'expression': 'corrected_score_v2 = n_cipher_harmonics * sqrt(cipher_aufbau_step_in_block)',
        'physical_justification': ('Identical sqrt-weighting argument to B7 (gain-curve '
                                   'width ∝ √R for spherical-cavity standing-wave; '
                                   'band-integrated polarizability response ∝ √width); '
                                   'the substitution is proxy-level only.'),
        'pre_reg_lock_ref': '[[feedback_cipher_no_corrections]]',
    },
    'verdict_gates_locked': {
        'VALIDATED': 'rho >= 0.60',
        'INTERMEDIATE': '0.40 < rho < 0.60',
        'HONEST_NEGATIVE': 'rho_baseline (= 0.4007) <= rho <= 0.40',
        'ANTI_DIRECTION': 'rho < rho_baseline (= 0.4007)',
        'baseline_rho_from_finding_88': RHO_PHOT2_P3,
        'B7_rho_from_finding_98': RHO_B7,
    },
    'results': {
        'rho_corrected_v2': rho_corr_v2,
        'permutation_p_two_sided': p_corr_v2,
        'rho_baseline_cipher_only_recomputed': rho_baseline,
        'rho_scale_only_aufbau_step': rho_scale_only,
        'delta_rho_v2_minus_baseline': rho_corr_v2 - rho_baseline,
        'delta_rho_v2_minus_B7': rho_corr_v2 - RHO_B7,
    },
    'verdict': verdict,
    'class_breakdown_descriptive': class_breakdown,
    'lanthanide_subset_loadbearing': lan_summary,
    'alkali_subset_descriptive': alk_summary,
    'd_block_subset_descriptive': d_summary,
    'within_period_descriptive': within_period,
    'within_block_descriptive': within_block,
    'discipline_notes': {
        'no_formula_shopping': ('Pre-registered ONE formula (sqrt weighting) + ONE '
                                'proxy (cipher_aufbau_step_in_block). If failed, '
                                'verdict stands; alternative proxies are limitation '
                                '/ follow-up only, requiring a separate pre-reg.'),
        'proxy_clearly_tagged': ('cipher_aufbau_step_in_block is R_bicone proxy v2 '
                                 'pending cipher v13 K_ladder_position implementation. '
                                 'The filling SEQUENCE is cipher-derivable; the BLOCK '
                                 'GROUPING is Pauli-labelled. Per '
                                 '[[feedback_cipher_native_vocabulary_no_pauli_imports]].'),
        'descriptive_subsets_not_verdict_bearing': ('Class breakdown, lanthanide, alkali, '
                                                    'd-block, within-period, within-block '
                                                    'are descriptive only; the verdict is '
                                                    'the n=86 rho.'),
        'stages_statistically_independent': ('B7 seed = 20260519; B7-v2 seed = 20260520. '
                                             'Per task instructions, the two stages\' '
                                             'permutation nulls are independent.'),
    },
}
with open(f'{OUT_DIR}/summary.json', 'w') as f:
    json.dump(summary, f, indent=2)
log(f'wrote {OUT_DIR}/summary.json')

# Write run log
with open(f'{OUT_DIR}/run.log', 'w') as f:
    f.write('\n'.join(log_lines) + '\n')
print(f'wrote {OUT_DIR}/run.log')

# ----------------------------------------------------------------------
# Console summary
# ----------------------------------------------------------------------
print()
print('=' * 72)
print(f'F-MADELUNG-1 Stage B7-v2 verdict: {verdict}')
print('=' * 72)
print(f'  rho_corrected_v2 = {rho_corr_v2:.4f}  (p_perm = {p_corr_v2:.4g}, n=86, seed=20260520)')
print(f'  rho_B7           = {RHO_B7:.4f}  (finding 98, n_outer proxy)')
print(f'  rho_baseline     = {rho_baseline:.4f}  (cipher-only, finding 88 = 0.4007)')
print(f'  rho_scale_only   = {rho_scale_only:.4f}  (cipher_aufbau_step alone — descriptive)')
print(f'  delta vs baseline: {rho_corr_v2 - rho_baseline:+.4f}')
print(f'  delta vs B7     : {rho_corr_v2 - RHO_B7:+.4f}')
print()
print(f"Lanthanide subset (Z=58..70, n={lan_summary['n_lanthanides']}) — LOAD-BEARING:")
print(f"  unique step values: {lan_summary['unique_step_values']}")
print(f"  rho_baseline_within   = {lan_summary['rho_baseline_within_lanthanides']:+.4f}")
print(f"  rho_step_only_within  = {lan_summary['rho_step_only_within_lanthanides']:+.4f}")
print(f"  rho_corrected_v2_within = {lan_summary['rho_corrected_v2_within_lanthanides']:+.4f}")
print(f"  B7 rho_corrected_within = 0.0000 (degenerate; finding 98)")
print()
print(f"Alkali subset (Z=3,11,19,37,55, n={alk_summary['n_alkalis']}):")
print(f"  rho_baseline_within    = {alk_summary['rho_baseline_within_alkalis']:+.4f}")
print(f"  rho_corrected_v2_within = {alk_summary['rho_corrected_v2_within_alkalis']:+.4f}")
print(f"  B7 rho_corrected_within = 0.9000 (n_outer-driven; finding 98)")
print()
print(f"d-block subset (3d+4d+5d, n={d_summary['n_d_block']}):")
print(f"  rho_baseline_within    = {d_summary['rho_baseline_within_d_block']:+.4f}")
print(f"  rho_corrected_v2_within = {d_summary['rho_corrected_v2_within_d_block']:+.4f}")
print()
print('Class breakdown (descriptive):')
for cb in class_breakdown:
    wr = cb['within_class_spearman_corrected_v2_vs_logalpha']
    wr_s = f'{wr:+.3f}' if wr is not None else 'n/a'
    print(f"  {cb['cipher_class']:>13}  n={cb['n']:>2}  "
          f"mean_corr={cb['mean_corrected_score_v2']:.2f}  "
          f"mean_log_a={cb['mean_log_alpha']:.2f}  "
          f"within_rho={wr_s}")
print()
print('Within-period (descriptive):')
for period, wp in sorted(within_period.items()):
    print(f"  period {period}: n={wp['n']:>2}  rho_base={wp['rho_baseline']:+.3f}  "
          f"rho_corr_v2={wp['rho_corrected_v2']:+.3f}  step_range={wp['step_range_in_period']}")
print()
print('Within-block (descriptive):')
for blk, wb in sorted(within_block.items()):
    print(f"  block {blk}: n={wb['n']:>2}  rho_base={wb['rho_baseline']:+.3f}  "
          f"rho_corr_v2={wb['rho_corrected_v2']:+.3f}")
