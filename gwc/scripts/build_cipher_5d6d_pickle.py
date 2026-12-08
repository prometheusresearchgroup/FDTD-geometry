"""Build consolidated 5D/6D fingerprint pickle from internal_patterns_allsteps.json
and atom_id_mapping.json.

Output mirrors JJ pickle layout: list[dict] with one row per (website_id, dim, step) record.

Layout per record:
    website_id: int          (master.json id, 0..618)
    atom_idx: int|None       (atom-sweep idx 0..150, or None if non-atom)
    shape_stem: str          (e.g. 'bent_linear', 'angular_triangle')
    shape_name: str          (master.json name, if available)
    family: str              (master.json family)
    dim: str                 ('3D'|'4D'|'5D'|'6D')
    dim_ratio: float         (Fibonacci drive ratio; lifted from raw freq_sweep file)
    step: int                (0..20)
    t: float
    decoherence: float
    pulse_fraction: float
    grid: int                (128)
    # cipher fingerprint scalars
    concentration: float
    anisotropy: float
    peak_count: int
    hotspot_count: int
    cold_channel_count: int
    center_val: float
    # spectral / spatial profile features
    h_peaks, h_voids, v_peaks, v_voids, z_peaks, z_voids: list[[idx,mag]]
    radial_rings: list[16] floats
    rotation: dict (n_fold, dominance, residual)
    # convenience scalars derived for cipher cross-domain use
    peak_count_top: int      (sum of len(h_peaks)+len(v_peaks)+len(z_peaks))
    void_count_top: int      (sum of len(h_voids)+len(v_voids)+len(z_voids))

Provenance for the dim_ratio value (per `freq_NNNN_<shape>_<DIM>D_<step>.json`):
    3D=1.618, 4D=1.707, 5D=1.755, 6D=1.8393  (Fibonacci/k-nacci limits)

This pickle is the canonical entry-point for cross-domain extensions.
"""
import json, pickle, os, re, collections
from pathlib import Path

PATTERNS_FP = Path('/root/rhetroiluso/project_prometheus/research_data_raw/simulator_atomic/atom_sweep_2026_04_28/internal_patterns_allsteps.json')
ATOM_ID_MAP = Path('/root/rhetroiluso/project_prometheus/research_data_raw/simulator_atomic/atom_sweep_2026_04_28/atom_id_mapping.json')
MASTER_JSON = Path('/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json')
ATOM_SWEEP = Path('/root/rhetroiluso/project_prometheus/research_data_raw/simulator_atomic/atom_sweep_2026_04_28/atom_freq_sweep')

OUT_PKL = Path('/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/cipher_5d6d_fingerprints.pkl')
OUT_README_NEXT_TO = OUT_PKL.parent / 'cipher_5d6d_fingerprints_README.md'

# Map atom_idx -> website_id
atom_map = json.load(open(ATOM_ID_MAP))      # {"0": 468, ...}
website_to_atom = {int(v): int(k) for k, v in atom_map.items()}
atom_to_website = {int(k): int(v) for k, v in atom_map.items()}

# Master.json for shape names + family
master = json.load(open(MASTER_JSON))
master_by_id = {e['id']: e for e in master}

# Patterns dataset
patterns_top = json.load(open(PATTERNS_FP))
patterns = patterns_top['patterns']
print(f'Loaded patterns for {len(patterns)} website_ids')

# Verify dim_ratio per dim by inspecting one raw file per dim
DIM_RATIO = {}
sample_files = {
    '3D': 'freq_0000_bent_linear_3D_00.json',
    '4D': 'freq_0000_bent_linear_4D_00.json',
    '5D': 'freq_0000_bent_linear_5D_00.json',
    '6D': 'freq_0000_bent_linear_6D_00.json',
}
for dim, fn in sample_files.items():
    fp = ATOM_SWEEP / fn
    if fp.exists():
        d = json.load(open(fp))
        DIM_RATIO[dim] = d.get('dim_ratio')
print('Dim ratios:', DIM_RATIO)

# Walk patterns -> rows
records = []
n_5d, n_6d = 0, 0
for wid_str, dim_dict in patterns.items():
    wid = int(wid_str)
    atom_idx = website_to_atom.get(wid)
    master_entry = master_by_id.get(wid, {})
    shape_name = master_entry.get('name', '?')
    family = master_entry.get('family', '?')

    for dim, step_dict in dim_dict.items():
        if not isinstance(step_dict, dict):
            continue
        for step_str, pat in step_dict.items():
            if not isinstance(pat, dict):
                continue
            rec = {
                'website_id': wid,
                'atom_idx': atom_idx,
                'shape_name': shape_name,
                'family': family,
                'dim': dim,
                'dim_ratio': DIM_RATIO.get(dim),
                'step': int(step_str),
                't': pat.get('t'),
                'decoherence': pat.get('decoherence'),
                'pulse_fraction': pat.get('pulse_fraction'),
                'grid': pat.get('N'),
                'concentration': pat.get('concentration'),
                'anisotropy': pat.get('anisotropy'),
                'peak_count': pat.get('peak_count'),
                'hotspot_count': pat.get('hotspot_count'),
                'cold_channel_count': pat.get('cold_channel_count'),
                'center_val': pat.get('center_val'),
                'h_peaks': pat.get('h_peaks', []),
                'h_voids': pat.get('h_voids', []),
                'v_peaks': pat.get('v_peaks', []),
                'v_voids': pat.get('v_voids', []),
                'z_peaks': pat.get('z_peaks', []),
                'z_voids': pat.get('z_voids', []),
                'radial_rings': pat.get('radial_rings', []),
                'rotation': pat.get('rotation', {}),
            }
            # Derived convenience scalars
            rec['peak_count_top'] = (len(rec['h_peaks']) + len(rec['v_peaks'])
                                     + len(rec['z_peaks']))
            rec['void_count_top'] = (len(rec['h_voids']) + len(rec['v_voids'])
                                     + len(rec['z_voids']))
            records.append(rec)
            if dim == '5D': n_5d += 1
            if dim == '6D': n_6d += 1

print(f'Total records: {len(records)}')
print(f'  5D records: {n_5d}')
print(f'  6D records: {n_6d}')

# Coverage breakdown
dim_counts = collections.Counter(r['dim'] for r in records)
print(f'  By dim: {dict(dim_counts)}')

# Distinct (website_id, dim) coverage
wid_dim = collections.defaultdict(set)
for r in records:
    wid_dim[r['dim']].add(r['website_id'])
for dim in sorted(wid_dim.keys()):
    print(f'  Distinct website_ids @ {dim}: {len(wid_dim[dim])}')

# Save pickle
OUT_PKL.parent.mkdir(parents=True, exist_ok=True)
with open(OUT_PKL, 'wb') as f:
    pickle.dump(records, f, protocol=pickle.HIGHEST_PROTOCOL)
print(f'\nSaved: {OUT_PKL}')
print(f'Size: {OUT_PKL.stat().st_size/1e6:.2f} MB')

# Loader README snippet
loader_snippet = '''# cipher_5d6d_fingerprints.pkl — loader & schema

Source: derived from `research_data_raw/simulator_atomic/atom_sweep_2026_04_28/internal_patterns_allsteps.json`
plus `atom_id_mapping.json` plus `geometric-library/data/master.json`.

## Quick load
```python
import pickle
records = pickle.load(open('cipher_5d6d_fingerprints.pkl', 'rb'))
# records is list[dict], one row per (website_id, dim, step) tuple
import pandas as pd
df = pd.DataFrame(records)
print(df.groupby('dim').size())
print(df.query("dim == '5D'").groupby('shape_name').size())
```

## Schema (per row)
- `website_id` int — master.json id (0..618)
- `atom_idx` int|None — atom-sweep idx (0..150, ids 468..618 map back to this); None for non-atom shapes
- `shape_name` str — master.json name
- `family` str — master.json family
- `dim` str — '3D' | '4D' | '5D' | '6D' (the dimensional context = drive Fibonacci/k-nacci ratio)
- `dim_ratio` float — 3D=1.618 (φ), 4D=1.707, 5D=1.755, 6D=1.8393
- `step` int — 0..20 sweep step (decoherence + pulse_fraction varies)
- `t`, `decoherence`, `pulse_fraction`, `grid` — drive context
- `concentration`, `anisotropy`, `peak_count`, `hotspot_count`, `cold_channel_count`, `center_val` — scalar fingerprints
- `h_peaks/h_voids/v_peaks/v_voids/z_peaks/z_voids` — list of [idx, mag] along axis
- `radial_rings` — list[16] normalized radial profile
- `rotation` — dict {n_fold, dominance, residual}
- `peak_count_top`, `void_count_top` — derived convenience sums

## Coverage
3D: 11781 fingerprints (561 website_ids × ~21 steps)
4D: 11781 fingerprints (same)
5D: 2142 fingerprints (102 website_ids × 21 steps; atom-sweep subset only)
6D: 2126 fingerprints (102 website_ids × ~21 steps; atom-sweep subset only)

## What 5D/6D covers (the gap reality)
- 5D/6D coverage is RESTRICTED to the 5 atom-archetype shapes (bent_linear, angular_triangle,
  fused_5_6_junction, partial tetra_sp3_distorted) at 102 distortion-index variants.
- 5D missing 49 of the 151 atom shapes, including ALL 20 trigonal_pyramidal idx + 29 of 30 tetra_sp3.
- 6D same 49 missing + 1 partial (tetra_sp3 idx=101 has only 5/21 steps).
- The 619-shape cipher_v12 polyhedron library has NO 5D/6D coverage. Only the atom_sweep subset.

This is the "additional run on all 600+ shapes" the user flagged 2026-05-14, with the honest
caveat that the 5D/6D extension was completed only for the 102 atom-shape variants (~17% of 619).
'''
with open(OUT_README_NEXT_TO, 'w') as f:
    f.write(loader_snippet)
print(f'\nWrote README: {OUT_README_NEXT_TO}')
