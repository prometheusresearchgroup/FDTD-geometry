#!/usr/bin/env python3
"""
Phase 0: de-duplicate catalog 619 → 600 distinct entries.

Drops 19 catalog entries whose vertex sets are canonically identical to
another entry. Keeper priority:
  1. Title-Case topology base shapes (e.g. "Octahedron" over "Octa axial=1.0")
  2. Lowest distortion_value (the base) among parametric variants
  3. Lowest id as tiebreaker

Backs up master.json + shape_verts.json before writing.

The 19 drops are SEMANTIC DUPLICATES — same vertex set under different
catalog names (e.g. "Octahedron" ≡ "Octa axial=1.0" ≡ "4-Dipyramid pole=1.0").
No information loss; consolidates the catalog so downstream FDTD doesn't
waste compute on identical geometries.

Per user directive 2026-05-15: "de-dup. No data wasted."
"""

import json
import shutil
from collections import defaultdict
from pathlib import Path

ROOT = Path('/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data')
MASTER_PATH = ROOT / 'master.json'
SV_PATH = ROOT / 'shape_verts.json'
BACKUP_TAG = '2026-05-15_phase0_dedup'


def canonical(verts):
    return tuple(sorted(tuple(round(float(x), 9) for x in v) for v in verts))


def keeper_priority(entry):
    name = entry['name']
    topo = entry['topology']
    dp = entry.get('distortion_param', 'none')
    dv = entry.get('distortion_value', 0) or 0
    title_case = bool(topo) and topo[0].isupper()
    distortion_suffix = any(s in name for s in [
        'axial=', 'pole=', 'aspect=', 'twist=', 'rot=', 'lift=',
        'elongation=', 'morph=', 'ext=', 'pucker=', 'a=', 'angle=',
    ])
    if title_case and not distortion_suffix:
        return (0, entry['id'])
    if dp in ('none', None):
        return (1, entry['id'])
    return (2 + (dv if isinstance(dv, (int, float)) else 0), entry['id'])


def main():
    master = json.loads(MASTER_PATH.read_text())
    sv = json.loads(SV_PATH.read_text())
    print(f"Before: master={len(master)}, shape_verts={len(sv)}")

    shutil.copy(MASTER_PATH, MASTER_PATH.with_suffix(f'.json.bak_{BACKUP_TAG}'))
    shutil.copy(SV_PATH, SV_PATH.with_suffix(f'.json.bak_{BACKUP_TAG}'))
    print(f"Backups: master.json.bak_{BACKUP_TAG}, shape_verts.json.bak_{BACKUP_TAG}")

    bucket = defaultdict(list)
    for e in master:
        k = str(e['id'])
        v = sv.get(k)
        if v:
            bucket[canonical(v)].append(e)

    keep_ids = set()
    drop_ids = set()
    drop_records = []
    for grp in bucket.values():
        if len(grp) == 1:
            keep_ids.add(grp[0]['id'])
            continue
        sorted_grp = sorted(grp, key=keeper_priority)
        keep_ids.add(sorted_grp[0]['id'])
        for e in sorted_grp[1:]:
            drop_ids.add(e['id'])
            drop_records.append({
                'id': e['id'],
                'name': e['name'],
                'topology': e['topology'],
                'distortion_param': e.get('distortion_param'),
                'distortion_value': e.get('distortion_value'),
                'duplicate_of_id': sorted_grp[0]['id'],
                'duplicate_of_name': sorted_grp[0]['name'],
            })

    print(f"Keep: {len(keep_ids)}, Drop: {len(drop_ids)}")
    assert len(keep_ids) + len(drop_ids) == len(master), "Coverage mismatch"

    new_master = [e for e in master if e['id'] not in drop_ids]
    new_sv = {k: v for k, v in sv.items() if int(k) not in drop_ids}
    print(f"After: master={len(new_master)}, shape_verts={len(new_sv)}")

    MASTER_PATH.write_text(json.dumps(new_master, indent=2))
    SV_PATH.write_text(json.dumps(new_sv, indent=2))
    print(f"Wrote {MASTER_PATH}, {SV_PATH}")

    drop_log_path = ROOT / 'dedup_drops_2026-05-15.json'
    drop_log_path.write_text(json.dumps({
        'date': '2026-05-15',
        'before_count': len(master),
        'after_count': len(new_master),
        'drops': sorted(drop_records, key=lambda r: r['id']),
    }, indent=2))
    print(f"Drop log: {drop_log_path}")


if __name__ == '__main__':
    main()
