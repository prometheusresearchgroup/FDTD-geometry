#!/usr/bin/env python3
"""
Phase 0: regenerate producer DB (extdb) keyed by master.json id.

Builds a new geometric_master_database_extended.json from the unified
shape_verts.json + master.json. Replaces the legacy 468-entry name-keyed
DB on BOX-1 + BOX-2. After this lands, the F2/F3 producer needs a small
refactor (task #5) to load by id instead of by name.

Output schema (per-entry):
  {
    "id": <int, master.json id>,
    "name": <str>,
    "topology": <str>,
    "N": <int, vertex count>,
    "dimension": <str>,
    "harmonics": [<int>, ...],
    "characteristic_angles": [<num>, ...],
    "eigenvalue_ratios": [<num>, ...],
    "sphericity": <float>,
    "distortion_param": <str>,
    "distortion_value": <num>,
    "family": <str>,
    "vertices": [[x,y,z], ...]
  }
"""

import json
import math
from pathlib import Path

import numpy as np


ROOT = Path('/root/rhetroiluso')
MASTER_PATH = ROOT / 'websites/prometheusresearch.tech/geometric-library/data/master.json'
SV_PATH = ROOT / 'websites/prometheusresearch.tech/geometric-library/data/shape_verts.json'
OUTPUT_PATH = ROOT / 'project_prometheus/research_data_raw/hpc_results/geometric_master_database_extended_v2.json'


def compute_eigvals(verts):
    """Return descending eigenvalue ratios of vertex covariance."""
    pts = np.asarray(verts, dtype=float)
    n = len(pts)
    if n < 2:
        return [1.0, 0.0, 0.0]
    cov = pts.T @ pts / n
    vals = np.sort(np.linalg.eigvalsh(cov))[::-1]
    if vals[0] <= 0:
        return [1.0, 0.0, 0.0]
    return [float(v / vals[0]) for v in vals]


def compute_sphericity(verts):
    pts = np.asarray(verts, dtype=float)
    radii = np.linalg.norm(pts, axis=1)
    if radii.max() < 1e-12:
        return 1.0
    return float(radii.mean() / radii.max())


def main():
    master = json.loads(MASTER_PATH.read_text())
    sv = json.loads(SV_PATH.read_text())

    print(f"master: {len(master)} entries")
    print(f"shape_verts: {len(sv)} entries")

    out_entries = []
    for entry in master:
        key = str(entry['id'])
        verts = sv.get(key)
        if not verts:
            print(f"  SKIP id={entry['id']} (no vertex data)")
            continue
        record = {
            'id': entry['id'],
            'name': entry['name'],
            'topology': entry['topology'],
            'N': len(verts),
            'dimension': entry.get('dimension'),
            'harmonics': entry.get('harmonics', []),
            'characteristic_angles': entry.get('characteristic_angles', []),
            'eigenvalue_ratios': entry.get('eigenvalue_ratios')
                                 or compute_eigvals(verts),
            'sphericity': entry.get('sphericity') or compute_sphericity(verts),
            'distortion_param': entry.get('distortion_param', 'none'),
            'distortion_value': entry.get('distortion_value', 0),
            'family': entry.get('family', ''),
            'vertices': verts,
        }
        out_entries.append(record)

    OUTPUT_PATH.write_text(json.dumps(out_entries, indent=2))
    print(f"Wrote {OUTPUT_PATH} with {len(out_entries)} entries")

    # Sanity stats
    by_topo = {}
    for e in out_entries:
        by_topo[e['topology']] = by_topo.get(e['topology'], 0) + 1
    print(f"\nTopology coverage (top 20):")
    for t, c in sorted(by_topo.items(), key=lambda x: -x[1])[:20]:
        print(f"  {c:4d}  {t}")


if __name__ == '__main__':
    main()
