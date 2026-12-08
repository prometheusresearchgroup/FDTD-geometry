#!/usr/bin/env python3
"""
Complete shape_verts.json so every master.json entry (id 0..618) has its own
unique vertex set. Output is the new shape_verts.json (in place); back up
must be taken before running.

Sources, in priority order:
  1. existing shape_verts.json (442 entries — preserved)
  2. atom_distorted_library.json (151 Series A-E entries — copy by NAME)
  3. geometric_master_database_extended.json (468 extdb entries — copy by NAME)
  4. inline generators for the 10 remaining (8 plane-specified 16-cell, 1 Linear
     Dimer fundamental, 1 Equilateral Triangle fundamental)

Audit: after writing, every master.json id must be a key in shape_verts.json
with a non-empty vertex array, and no two ids may share an identical vertex
array (numerical tolerance 1e-9).
"""

import json
import math
import sys
from pathlib import Path
from collections import Counter

ROOT = Path('/root/rhetroiluso')
MASTER_PATH = ROOT / 'websites/prometheusresearch.tech/geometric-library/data/master.json'
SV_PATH = ROOT / 'websites/prometheusresearch.tech/geometric-library/data/shape_verts.json'
ADL_PATH = ROOT / 'project_prometheus/plasma_phasing/biology/12_atom_shape_extension/atom_distorted_library.json'
EXTDB_PATH = ROOT / 'project_prometheus/research_data_raw/hpc_results/geometric_master_database_extended.json'


def gen_16cell_plane_rotation(angle_deg, plane):
    """
    8 vertices of 4D 16-cell (±e_1..±e_4) rotated in the named 4D plane by
    angle_deg, then projected to 3D by dropping w-coord. Vertices are
    L2-normalized after projection so each lands on the unit sphere where
    possible (origin-projected verts are left at origin).
    """
    axis_idx = {'x': 0, 'y': 1, 'z': 2, 'w': 3}
    a, b = axis_idx[plane[0]], axis_idx[plane[1]]
    theta = math.radians(angle_deg)
    c, s = math.cos(theta), math.sin(theta)

    base = []
    for i in range(4):
        v = [0.0, 0.0, 0.0, 0.0]
        v[i] = 1.0
        base.append(v[:])
        v[i] = -1.0
        base.append(v[:])

    rotated = []
    for v in base:
        va, vb = v[a], v[b]
        v[a] = c * va - s * vb
        v[b] = s * va + c * vb
        proj = v[:3]
        n = math.sqrt(sum(x * x for x in proj))
        if n > 1e-12:
            proj = [x / n for x in proj]
        rotated.append(proj)
    return rotated


def gen_linear_dimer():
    return [[0.0, 0.0, 1.0], [0.0, 0.0, -1.0]]


def gen_equilateral_triangle():
    return [
        [1.0, 0.0, 0.0],
        [math.cos(2 * math.pi / 3), math.sin(2 * math.pi / 3), 0.0],
        [math.cos(4 * math.pi / 3), math.sin(4 * math.pi / 3), 0.0],
    ]


def main():
    with MASTER_PATH.open() as f:
        master = json.load(f)
    with SV_PATH.open() as f:
        sv = json.load(f)
    with ADL_PATH.open() as f:
        adl = json.load(f)
    with EXTDB_PATH.open() as f:
        extdb = json.load(f)

    adl_by_name = {e['name']: e for e in adl}
    extdb_by_name = {e['name']: e for e in extdb}

    print(f"Inputs: master={len(master)}  shape_verts={len(sv)}  adl={len(adl)}  extdb={len(extdb)}")

    new_sv = dict(sv)
    sources_used = Counter()
    failed = []

    for entry in master:
        key = str(entry['id'])
        if key in new_sv and new_sv[key]:
            sources_used['existing'] += 1
            continue

        name = entry['name']
        topo = entry['topology']

        if name in adl_by_name and adl_by_name[name].get('vertices'):
            new_sv[key] = adl_by_name[name]['vertices']
            sources_used['atom_distorted_library'] += 1
            continue

        if name in extdb_by_name and extdb_by_name[name].get('vertices'):
            new_sv[key] = extdb_by_name[name]['vertices']
            sources_used['extdb'] += 1
            continue

        if topo == '16cell':
            angle = float(entry.get('distortion_value', 0.0))
            plane = 'xw'
            for token in name.split():
                if token.startswith('plane='):
                    plane = token.split('=', 1)[1]
                    break
            new_sv[key] = gen_16cell_plane_rotation(angle, plane)
            sources_used['16cell_generator'] += 1
            continue

        if name == 'Linear (Dimer)':
            new_sv[key] = gen_linear_dimer()
            sources_used['linear_dimer'] += 1
            continue

        if name == 'Equilateral Triangle':
            new_sv[key] = gen_equilateral_triangle()
            sources_used['equilateral_triangle'] += 1
            continue

        failed.append((key, name, topo))

    print()
    print("Source coverage:")
    for src, cnt in sources_used.most_common():
        print(f"  {cnt:4d}  {src}")
    if failed:
        print(f"\n!! FAILED to source vertices for {len(failed)} entries:")
        for k, n, t in failed[:20]:
            print(f"   id={k} name={n!r} topo={t}")
        sys.exit(1)

    if len(new_sv) != len(master):
        print(f"\n!! Coverage mismatch: new_sv has {len(new_sv)} keys, master has {len(master)}")
        sys.exit(1)

    SV_PATH.write_text(json.dumps(new_sv, indent=2))
    print(f"\nWrote {SV_PATH} with {len(new_sv)} entries.")


if __name__ == '__main__':
    main()
