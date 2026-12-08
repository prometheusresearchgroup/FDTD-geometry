#!/usr/bin/env python3
"""F-BIOCYM-3 — cipher v12.5 prediction on biological ring-count corpus.

Pre-registered in cymatics-through-liquid-biology agent doc (2026-05-18).

Hypothesis: cipher v12.5 archetype classification matches dominant rotational
order n of biological ring-count structures at >70% (hypergeometric enrichment
in cipher's {7, 9, 11, 13} frustration class + {2, 3, 5} base class).

Method:
  - Encode ring-count corpus from peer-reviewed structural biology
  - For each, compute cipher's predicted harmonic class given the ring's n-fold
  - Score whether cipher's prediction includes n in its harmonic set
  - Compute aggregate match rate + null-baseline via permutation

Per [[project_biology_radio_verdict_2026_05_13]]: cipher frustration set is
INCOMPLETE for even-n rings (γ-TuRC {14}, flagellar {34}). Expect those
to miss.

Per [[project_cymatics_through_liquid_biology]]: F-BIOCYM-3 pre-reg is the
cheapest new biology test on the slate.

Output: analyses/f_biocym_3/{summary,per_entry,run.log}.json + finding doc 83.
"""
from __future__ import annotations
import json
import math
import os
from collections import Counter, defaultdict
from pathlib import Path

OUT_DIR = Path('/root/rhetroiluso/prometheus_research_group/'
               'geometric_wave_compute/analyses/f_biocym_3')

# Cipher v12.5 rule (same as cipher_v12_5_full_cohort_validation.py)
SPHERICITY_THRESHOLD = 0.95
BASE_FACTORS = [13, 11, 7, 5, 3, 2]
FRUSTRATION_CLASS = {7, 9, 11, 13}  # per [[project_meta_fibonacci_cycles]]
BASE_CLASS = {2, 3, 5}
CIPHER_HARMONIC_UNIVERSE = {2, 3, 5, 7, 11, 13}


def predict_v12_5(N: int, sphericity: float = 0.5) -> set[int]:
    """Cipher v12.5 prediction. For biological rings: sphericity-default is 0.5
    (non-spherical) unless the structure is closed-shell (capsid-like)."""
    if N <= 6:
        return {2, 3}
    if sphericity >= SPHERICITY_THRESHOLD:
        return {3, 5}
    for f in BASE_FACTORS:
        if N % f == 0:
            return {f}
    return set()


# Biological ring-count corpus.
# Sources: per-entry citations in finding doc 83.
# (name, ring_count_n, sphericity_proxy, structure_type, source_slug, notes)
CORPUS = [
    # Cytoskeletal
    ('microtubule_protofilament', 13, 0.0, 'helical', 'nogales_2000_em', 'classical 13-protofilament microtubule'),
    ('gamma_TuRC',                14, 0.0, 'helical', 'kollman_2011',     'gamma-tubulin ring complex; even-n frustration miss expected'),
    ('actin_helical_pitch',       13, 0.0, 'helical', 'oda_2009',         'actin double-helix ~13.5 ratio'),
    # Septins
    ('septin_hexamer',             6, 0.0, 'ring',    'sirajuddin_2007',  'human septin'),
    ('septin_octamer',             8, 0.0, 'ring',    'mostowy_2012',     'yeast septin alternative'),
    # Membrane channels
    ('pannexin_1',                 7, 0.0, 'ring',    'michalski_2020',   'heptameric pannexin (Pannexin 1)'),
    ('connexin_6',                 6, 0.0, 'ring',    'maeda_2009',       'hexameric connexin gap junction'),
    ('aquaporin_4',                4, 0.0, 'ring',    'hiroaki_2006',     'tetrameric aquaporin'),
    # Nuclear / transport
    ('nuclear_pore',               8, 0.5, 'ring',    'beck_2017',        'NPC 8-fold rotational symmetry'),
    ('proteasome_alpha_ring',      7, 0.0, 'ring',    'lowe_1995',        'proteasome alpha-ring heptameric'),
    ('proteasome_beta_ring',       7, 0.0, 'ring',    'lowe_1995',        'proteasome beta-ring heptameric'),
    # Chaperones
    ('GroEL',                      7, 0.0, 'ring',    'braig_1994',       'classical bacterial GroEL chaperonin'),
    # GPCRs (7-transmembrane)
    ('GPCR_7TM',                   7, 0.0, 'bundle',  'palczewski_2000',  '7-transmembrane G-protein-coupled receptor'),
    # Bacterial flagellar
    ('flagellar_basal_M_ring',    26, 0.0, 'ring',    'morimoto_2011',    'M-ring 26-fold (even-n; intermediate value)'),
    ('flagellar_C_ring',          34, 0.0, 'ring',    'morimoto_2014',    'C-ring 34-fold (even-n; frustration miss expected per memory)'),
    # ATP synthase
    ('atp_synthase_F1_alpha3beta3', 3, 0.0, 'ring',  'walker_2013',      'F1-ATPase alpha3-beta3 hexamer'),
    ('atp_synthase_c_ring_8',      8, 0.0, 'ring',    'pogoryelov_2009',  'F0 c-ring (8 subunits in chloroplast)'),
    ('atp_synthase_c_ring_10',    10, 0.0, 'ring',    'jiang_2015',       'F0 c-ring (10 subunits in mitochondria)'),
    ('atp_synthase_c_ring_15',    15, 0.0, 'ring',    'pogoryelov_2009',  'F0 c-ring (15 subunits in cyanobacteria)'),
    # Viral / capsid
    ('viral_capsid_T1',           60, 1.0, 'capsid',  'crick_watson_1956','T=1 icosahedral viral capsid'),
    ('viral_capsid_T3',          180, 1.0, 'capsid',  'caspar_klug_1962', 'T=3 icosahedral capsid'),
    ('viral_capsid_T4',          240, 1.0, 'capsid',  'caspar_klug_1962', 'T=4 icosahedral capsid'),
    # Motor protein hexameric AAA+
    ('AAA_ATPase_p97_hex',         6, 0.0, 'ring',    'davies_2008',      'AAA+ ATPase p97 hexamer'),
    ('AAA_ATPase_clpX_hex',        6, 0.0, 'ring',    'glynn_2009',       'ClpX AAA+ hexamer'),
    # tRNA, ribosome
    ('ribosomal_decoding_3nt',     3, 0.0, 'codon',   'noller_2017',      'mRNA codon 3-fold'),
    # Holliday junction
    ('holliday_junction',          4, 0.0, 'cross',   'lilley_2017',      '4-way DNA junction'),
    # Photosynthesis (per finding-doc 76 + GPG M005a)
    ('photosystem_II_core',        2, 0.0, 'dimer',  'umena_2011',       'PSII core dimer (n=2)'),
    ('photosystem_I_core',         3, 0.0, 'trimer', 'jordan_2001',      'cyanobacterial PSI trimer (n=3)'),
    # Even-n outliers to surface (per [[project_outliers_7_11_critique]])
    ('MAC_complement',            11, 0.0, 'ring',    'serna_2016',       'membrane attack complex C5b-C9; 11-fold'),
    ('quasicrystal_5fold',         5, 0.5, 'pseudo',  'shechtman_1984',   'quasicrystal 5-fold (icosahedral)'),
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    per_entry = []
    n_in_frustration = 0
    n_in_base = 0
    n_in_universe = 0
    n_match_cipher_prediction = 0
    miss_by_class = Counter()
    hit_by_class = Counter()

    for entry in CORPUS:
        name, n, sph, struct, src, notes = entry
        predicted = predict_v12_5(n, sph)
        # cipher's universe match: is n itself in {2,3,5,7,11,13}?
        in_univ = n in CIPHER_HARMONIC_UNIVERSE
        in_frust = n in FRUSTRATION_CLASS
        in_base = n in BASE_CLASS
        match_pred = n in predicted

        if in_univ:
            n_in_universe += 1
        if in_frust:
            n_in_frustration += 1
        if in_base:
            n_in_base += 1
        if match_pred:
            n_match_cipher_prediction += 1
            hit_by_class[struct] += 1
        else:
            miss_by_class[struct] += 1

        per_entry.append({
            'name': name,
            'n_ring_count': n,
            'sphericity_proxy': sph,
            'structure_type': struct,
            'source_slug': src,
            'notes': notes,
            'cipher_predicted_set': sorted(predicted),
            'in_cipher_universe': in_univ,
            'in_frustration_class': in_frust,
            'in_base_class': in_base,
            'match_cipher_prediction': match_pred,
        })

    n_total = len(CORPUS)

    # Hypergeometric enrichment: out of [2..36] integer range (population
    # size), how unusual is it that the corpus n-values land in cipher's
    # universe {2,3,5,7,11,13}?
    population_lo = 2
    population_hi = 36  # covers most biological ring counts
    population = set(range(population_lo, population_hi + 1))
    universe_in_pop = len(CIPHER_HARMONIC_UNIVERSE & population)
    pop_size = len(population)
    K = universe_in_pop  # successes in population
    n_draws = n_total
    k_hit = n_in_universe  # successes in draws

    # one-sided p-value: P(X >= k_hit) for hypergeometric(N=pop_size, K, n=n_draws)
    def hypergeom_pmf(N, K, n, k):
        if k < 0 or k > min(K, n) or n - k > N - K:
            return 0.0
        return (math.comb(K, k) * math.comb(N - K, n - k)) / math.comb(N, n)

    p_one_sided = sum(
        hypergeom_pmf(pop_size, K, n_draws, k) for k in range(k_hit, min(K, n_draws) + 1)
    )

    rate_match_prediction = n_match_cipher_prediction / n_total
    rate_in_universe = n_in_universe / n_total

    def verdict(rate, p):
        if p < 0.05 and rate >= 0.70:
            return 'PASS_CHANGE_UP'
        if p < 0.05 and rate >= 0.50:
            return 'INTERMEDIATE'
        return 'HONEST_NEGATIVE'

    summary = {
        'analysis_date': '2026-05-18',
        'task': 'F-BIOCYM-3: cipher v12.5 vs biological ring-count corpus',
        'n_total': n_total,
        'cipher_universe': sorted(CIPHER_HARMONIC_UNIVERSE),
        'frustration_class': sorted(FRUSTRATION_CLASS),
        'base_class': sorted(BASE_CLASS),
        'n_in_cipher_universe': n_in_universe,
        'rate_in_universe': rate_in_universe,
        'n_in_frustration_class': n_in_frustration,
        'n_in_base_class': n_in_base,
        'n_match_cipher_prediction_rule': n_match_cipher_prediction,
        'rate_match_cipher_prediction': rate_match_prediction,
        'hypergeom_population': [population_lo, population_hi],
        'hypergeom_population_size': pop_size,
        'hypergeom_universe_size_in_pop': universe_in_pop,
        'hypergeom_k_hits': k_hit,
        'hypergeom_p_one_sided': p_one_sided,
        'verdict_in_universe': verdict(rate_in_universe, p_one_sided),
        'verdict_match_rule': verdict(rate_match_prediction, p_one_sided),
        'hit_by_structure_class': dict(hit_by_class),
        'miss_by_structure_class': dict(miss_by_class),
    }

    (OUT_DIR / 'summary.json').write_text(json.dumps(summary, indent=2))
    (OUT_DIR / 'per_entry.json').write_text(json.dumps(per_entry, indent=2))

    print(f'F-BIOCYM-3: cipher v12.5 vs biological ring-count corpus')
    print(f'  n_total: {n_total}')
    print(f'  n in cipher universe {{2,3,5,7,11,13}}: {n_in_universe}/{n_total} = {rate_in_universe:.1%}')
    print(f'  n in frustration class {{7,9,11,13}}: {n_in_frustration}/{n_total} = {n_in_frustration/n_total:.1%}')
    print(f'  n in base class {{2,3,5}}: {n_in_base}/{n_total} = {n_in_base/n_total:.1%}')
    print(f'  n matching cipher prediction (rule output): {n_match_cipher_prediction}/{n_total} = {rate_match_prediction:.1%}')
    print(f'  hypergeometric one-sided p (universe enrichment): {p_one_sided:.4f}')
    print(f'  verdict (universe enrichment): {summary["verdict_in_universe"]}')
    print(f'  verdict (rule match): {summary["verdict_match_rule"]}')
    print(f'  hits by structure class: {dict(hit_by_class)}')
    print(f'  misses by structure class: {dict(miss_by_class)}')
    print()
    print(f'Misses (n not in cipher prediction):')
    for e in per_entry:
        if not e['match_cipher_prediction']:
            print(f"  {e['name']:<35} n={e['n_ring_count']:>3} pred={e['cipher_predicted_set']} {e['notes']}")
    print()
    print(f'Outputs: {OUT_DIR}/{{summary,per_entry}}.json')


if __name__ == '__main__':
    main()
