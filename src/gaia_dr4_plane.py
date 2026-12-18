"""Gaia DR4 first-parallax ultracool dwarfs in the Galactic plane (|b| <= 10 deg): the same selection as
src/gaia_dr4_ucd.py but M_G > 17 (about L0 and later), then
  1. UltracoolSheet match (5", proper-motion propagated);
  2. Gaia DR3 parallax and GCNS membership (same source_id);
  3. CatWISE2020 counterpart within 2" at 2015.4 and the G-W2 locus test, using the high-latitude UltracoolSheet
     locus (results/gaia_dr4/singles_catwise.csv) so the plane does not define its own locus.
Writes results/gaia_dr4/plane/{sample,candidates}.csv."""
import csv, io, os, sys, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gaia_dr4_ucd as G  # noqa: E402

ROOT = G.ROOT; OUT = os.path.join(ROOT, 'results', 'gaia_dr4', 'plane'); os.makedirs(OUT, exist_ok=True)
WHERE = ('parallax > 20 AND parallax_over_error > 10 AND ruwe < 1.4 AND visibility_periods_used >= 12 '
         'AND b BETWEEN -10 AND 10 AND ipd_frac_multi_peak < 5 AND parallax > 100*POWER(10, (17 - phot_g_mean_mag)/5.)')
# M_G > 17 written without LOG10: the archive fails ('Cannot execute query', or 408) when LOG10 meets parallax <= 0 rows
f = lambda x: float(x) if x not in ('', None, 'nan', 'null') else np.nan

S = []
import json, tempfile
CACHE = os.environ.get('CNS_CHUNKS', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results', 'gaia_dr4', 'plane', 'chunks'))
os.makedirs(CACHE, exist_ok=True)
for attempt in range(4):              # HEALPix level-1 chunks via the indexed source_id; cached, so a rerun resumes
    todo = [p for p in range(48) if not os.path.exists(os.path.join(CACHE, f'{p}.json'))]
    for p in todo:
        lo, hi = p * 4 ** 11 * 2 ** 35, (p + 1) * 4 ** 11 * 2 ** 35
        try:
            part = G.tap(G.GAIA, f'SELECT {G.COLS} FROM gaiadr4.gaia_source WHERE source_id >= {lo} AND source_id < {hi} AND {WHERE}')
        except RuntimeError:
            part = []                  # dense chunk: split into its four HEALPix level-2 children
            try:
                for k in range(4):
                    l2, h2 = lo + k * (hi - lo) // 4, lo + (k + 1) * (hi - lo) // 4
                    part += G.tap(G.GAIA, f'SELECT {G.COLS} FROM gaiadr4.gaia_source WHERE source_id >= {l2} AND source_id < {h2} AND {WHERE}')
            except RuntimeError:
                print('hpx1', p, 'failed, will retry', flush=True); continue
        json.dump(part, open(os.path.join(CACHE, f'{p}.json'), 'w'))
        print('hpx1', p, len(part), flush=True)
    if not todo:
        break
missing = [p for p in range(48) if not os.path.exists(os.path.join(CACHE, f'{p}.json'))]
if missing and not os.environ.get('CNS_ALLOW_MISSING'):
    sys.exit(f'chunks still missing: {missing}')
print('HEALPix level-1 chunks missing (archive timeouts):', missing, flush=True)
for p in range(48):
    if p in missing:
        continue
    S += json.load(open(os.path.join(CACHE, f'{p}.json')))
for r in S:
    p, g = float(r['parallax']), float(r['phot_g_mean_mag'])
    r['M_G'] = round(g + 5 * np.log10(p / 100), 2); rp = r['phot_rp_mean_mag']
    r['G_RP'] = round(g - float(rp), 2) if rp else ''
print('sample', len(S))
# 1. UltracoolSheet
U = list(csv.DictReader(open(os.path.join(ROOT, 'data', 'ucs', 'main_in_progress.csv'))))
ura = np.array([f(r['ra_j2000_formula']) for r in U]); ude = np.array([f(r['dec_j2000_formula']) for r in U])
upa = np.nan_to_num(np.array([f(r['pmra_formula']) for r in U])); upd = np.nan_to_num(np.array([f(r['pmdec_formula']) for r in U]))
for r in S:
    dt = float(r['ref_epoch']) - 2000
    s = np.hypot((ura + upa * dt / 3.6e6 / np.cos(np.radians(ude)) - float(r['ra'])) * np.cos(np.radians(float(r['dec']))),
                 ude + upd * dt / 3.6e6 - float(r['dec'])) * 3600
    k = int(np.nanargmin(s)); r['ucs_name'] = U[k]['name'] if s[k] < 5 else ''
# 2. DR3 / GCNS
ids = ','.join(r['source_id'] for r in S)
d3 = {x['source_id']: x['parallax'] for x in G.tap(G.GAIA, f'SELECT source_id, parallax FROM gaiadr3.gaia_source WHERE source_id IN ({ids})')}
gc = {x['source_id'] for x in G.tap(G.GAIA, f'SELECT source_id FROM external.gaiaedr3_gcns_main_1 WHERE source_id IN ({ids})')}
for r in S:
    r['dr3_parallax'] = d3.get(r['source_id'], 'absent'); r['in_gcns'] = r['source_id'] in gc


# 3. CatWISE
def cw(r):
    ra, de = float(r['ra']), float(r['dec']); dt = 2015.4 - float(r['ref_epoch'])
    ra += float(r['pmra']) * dt / 3.6e6 / np.cos(np.radians(de)); de += float(r['pmdec']) * dt / 3.6e6
    q = ("SELECT source_name,ra_pm,dec_pm,w1mpro_pm,w2mpro_pm FROM catwise_2020 WHERE "
         f"CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra:.6f},{de:.6f},{2/3600:.6f}))=1")
    for k in range(4):
        try:
            t = requests.get('https://irsa.ipac.caltech.edu/TAP/sync', params=dict(QUERY=q, FORMAT='csv'), timeout=120)
            if t.ok and not t.text.lstrip().startswith('<'):
                rows = list(csv.DictReader(io.StringIO(t.text)))
                if not rows:
                    return {}
                b = min(rows, key=lambda x: (float(x['ra_pm']) - ra) ** 2 + (float(x['dec_pm']) - de) ** 2)
                return dict(cw=b['source_name'], W1=b['w1mpro_pm'], W2=b['w2mpro_pm'])
        except requests.RequestException:
            pass
        time.sleep(15 * (k + 1))
    return dict(cw='query failed')


todo = [r for r in S if not r['ucs_name']]
with ThreadPoolExecutor(6) as ex:
    for r, c in zip(todo, ex.map(cw, todo)):
        r.update(c)
H = [r for r in csv.DictReader(open(os.path.join(ROOT, 'results/gaia_dr4/singles_catwise.csv'))) if r['in_ucs'] == 'True' and r.get('G_W2')]
mg = np.array([f(r['M_G']) for r in H]); gw = np.array([f(r['G_W2']) for r in H]); ok = np.isfinite(gw)
c = np.polyfit(mg[ok], gw[ok], 2); sc = np.nanstd(gw[ok] - np.polyval(c, mg[ok]))
cand = []
for r in todo:
    if r.get('W2'):
        gw2 = float(r['phot_g_mean_mag']) - f(r['W2']); r['G_W2'] = round(gw2, 2)
        r['W1W2'] = round(f(r['W1']) - f(r['W2']), 2); r['locus_dev'] = round((gw2 - np.polyval(c, float(r['M_G']))) / sc, 1)
        if abs(r['locus_dev']) < 2.5 and 0 < r['W1W2'] < 1.0:
            cand.append(r)
keys = list(dict.fromkeys(k for r in S for k in r))
for name, rows in (('sample.csv', S), ('candidates.csv', cand)):
    with open(os.path.join(OUT, name), 'w', newline='') as fh:
        w = csv.DictWriter(fh, keys); w.writeheader(); w.writerows(rows)
print('in UCS', sum(1 for r in S if r['ucs_name']), '| not in UCS', len(todo), '| on locus', len(cand),
      '| of which without DR3 parallax', sum(1 for r in cand if r['dr3_parallax'] in ('', 'absent')))
for r in sorted(cand, key=lambda r: -float(r['M_G'])):
    print(r['source_id'], r['M_G'], r['G_RP'], r['G_W2'], r['W1W2'], r['W2'], round(float(r['parallax']), 1), round(float(r['l']), 2), round(float(r['b']), 2), 'DR3plx', str(r['dr3_parallax'])[:5], 'GCNS', r['in_gcns'])
