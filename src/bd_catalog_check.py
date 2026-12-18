"""Novelty check against named brown-dwarf / motion catalogues on the CfA VizieR mirror, one catalogue at a time
(the all-catalogue query times out). Cones of R arcsec at the CatWISE (2015.4) position and at the J2000
back-propagated position. Usage: .venv/bin/python src/bd_catalog_check.py NAME RA DEC PMRA PMDEC [...]"""
import sys, time, requests
import numpy as np
URL = 'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv'
CATS = {'J/A+A/695/A195': 'new UCD candidates from multi-epoch WISE (2025)', 'J/AJ/168/211': 'AJ 168, 211 (2024)',
        'J/MNRAS/522/1951': 'MNRAS 522, 1951 (2023)', 'J/MNRAS/489/5301': 'DES Y3 LT catalogue (Carnero Rosell 2019)',
        'J/ApJ/889/74': 'Meisner 2020a CatWISE BDs', 'J/ApJ/899/123': 'Meisner 2020b', 'J/ApJS/253/7': 'Kirkpatrick 2021',
        'J/ApJ/867/109': 'Kirkpatrick 2019', 'J/ApJS/240/19': 'Kirkpatrick 2019 parallaxes', 'J/AJ/161/42': 'Best 2021 20pc L/T',
        'J/ApJ/918/11': 'Meisner 2021 Backyard Worlds', 'J/AJ/159/257': 'Best 2020', 'J/ApJ/935/15': 'Schapera/ Backyard 2022',
        'J/AJ/167/253': 'Rothermich 2024'}   # positive controls: J1130+3139 -> Meisner 2020a; J0006-1905 -> J/A+A/695/A195 (T6--T8)

import os
if os.environ.get('CNS_CATS'):   # e.g. Gaia-era UCD catalogues for M/L dwarfs
    CATS = {c: c for c in os.environ['CNS_CATS'].split(',')}


def cone(cat, ra, de, r):
    for k in range(3):
        try:
            t = requests.get(URL, params={'-source': cat, '-c': f'{ra:.6f} {de:+.6f}', '-c.rs': r, '-out.max': 5}, timeout=200).text
            rows = [l for l in t.splitlines() if l and not l.startswith('#') and not l.startswith('-')]
            return max(0, len(rows) - 2)    # header + units lines
        except requests.RequestException:
            time.sleep(10)
    return -1


a = sys.argv[1:]
for i in range(0, len(a), 5):
    n, ra, de, pa, pd = a[i], *map(float, a[i + 1:i + 5])
    r2000 = (ra - pa * 15.4 / 3600 / np.cos(np.radians(de)), de - pd * 15.4 / 3600)
    hits = []
    for c, lab in CATS.items():
        h = max(cone(c, ra, de, 10), cone(c, *r2000, 10))
        if h != 0: hits.append(f'{c} ({lab}): {h if h > 0 else "query failed"}')
    print(n, '|', '; '.join(hits) or 'none', flush=True)
