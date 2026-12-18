"""Single Gaia DR4 objects with M_G > 17 within 50 pc, not in the UltracoolSheet: CatWISE2020 counterparts
(within 2" of the DR4 position propagated to 2015.4) and a check against the UltracoolSheet sequence in
M_W2 vs W1-W2 and M_G vs G-W2 (UCS objects from the same DR4 sample define the locus).
Writes results/gaia_dr4/singles_catwise.csv (both UCS-matched and unmatched rows, flag in_ucs)."""
import csv, io, os, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np, requests
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'results', 'gaia_dr4')
IRSA = 'https://irsa.ipac.caltech.edu/TAP/sync'


def cw(r):
    ra, de = float(r['ra']), float(r['dec']); dt = 2015.4 - float(r['ref_epoch'])
    ra += float(r['pmra']) * dt / 3.6e6 / np.cos(np.radians(de)); de += float(r['pmdec']) * dt / 3.6e6
    q = ("SELECT source_name,ra_pm,dec_pm,w1mpro_pm,w2mpro_pm,w1sigmpro_pm,w2sigmpro_pm,pmra,pmdec,ab_flags FROM catwise_2020 "
         f"WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra:.6f},{de:.6f},{2/3600:.6f}))=1")
    for k in range(4):
        try:
            t = requests.get(IRSA, params=dict(QUERY=q, FORMAT='csv'), timeout=120)
            if t.ok and not t.text.lstrip().startswith('<'):
                rows = list(csv.DictReader(io.StringIO(t.text)))
                if not rows:
                    return dict(cw='none')
                b = min(rows, key=lambda x: (float(x['ra_pm']) - ra) ** 2 + (float(x['dec_pm']) - de) ** 2)
                return dict(cw=b['source_name'], W1=b['w1mpro_pm'], W2=b['w2mpro_pm'], cw_pmra=b['pmra'],
                            cw_pmdec=b['pmdec'], ab=b['ab_flags'])
        except requests.RequestException:
            pass
        time.sleep(15 * (k + 1))
    return dict(cw='query failed')


S = [r for r in csv.DictReader(open(os.path.join(OUT, 'sample_ucs.csv'))) if float(r['M_G']) > 17]
with ThreadPoolExecutor(6) as ex:
    res = list(ex.map(cw, S))
out = []
for r, c in zip(S, res):
    row = dict(source_id=r['source_id'], ra=r['ra'], dec=r['dec'], parallax=r['parallax'], M_G=r['M_G'],
               G=r['phot_g_mean_mag'], G_RP=r['G_RP'], in_ucs=bool(r['ucs_name']), ucs_name=r['ucs_name'],
               ucs_spt=r['ucs_spt'], **c)
    try:
        dm = 5 * np.log10(100 / float(r['parallax']))
        row['M_W2'] = round(float(c['W2']) - dm, 2); row['W1W2'] = round(float(c['W1']) - float(c['W2']), 2)
        row['G_W2'] = round(float(r['phot_g_mean_mag']) - float(c['W2']), 2)
    except (KeyError, ValueError, TypeError):
        pass
    out.append(row)
keys = list(dict.fromkeys(k for r in out for k in r))
with open(os.path.join(OUT, 'singles_catwise.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, keys); w.writeheader(); w.writerows(out)
print('rows', len(out), 'unmatched', sum(1 for r in out if not r['in_ucs']))
