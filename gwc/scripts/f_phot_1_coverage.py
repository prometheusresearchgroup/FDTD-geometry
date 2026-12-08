"""F-PHOT-1 Stage A coverage diagnostic."""
import json, os, glob
from collections import Counter

ed = '/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/analyses/elements'
pulled_dir = '/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/nist_asd_lines'

pulled = {int(os.path.basename(p)[:3]) for p in glob.glob(pulled_dir + '/*.tsv')}
print(f'pulled: {len(pulled)} elements')
print(f'pulled Zs: {sorted(pulled)}')

by_class_pulled = Counter()
missing_by_class = {}
for d in sorted(os.listdir(ed)):
    s = json.load(open(os.path.join(ed, d, 'summary.json')))
    cls = tuple(sorted(s['cipher_harmonics_union']))
    z = s['Z']
    if z in pulled:
        by_class_pulled[cls] += 1
    else:
        missing_by_class.setdefault(cls, []).append((z, s['symbol'], s['period'], s['block']))

print('\nclass counts in pulled:')
for c, n in sorted(by_class_pulled.items()): print(f'  {c}: {n}')

print('\nfirst 12 missing per class:')
for c, m in sorted(missing_by_class.items()):
    print(f'  {c}: {m[:12]}')
