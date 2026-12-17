"""Faint ultracool companions of nearby stars in Gaia DR4.

For each Gaia DR4 source in results/gaia_dr4/unmatched_ucs.csv (M_G > 16, d < 50 pc, not in the UltracoolSheet),
look for a brighter DR4 source within 60" whose parallax agrees within 3 sigma and whose proper motion differs by less
than max(10 mas/yr, the orbital-motion allowance) -- a common-parallax, common-proper-motion pair.

Orbital allowance: for separation s (au) and a 1 Msun total mass, v_orb = 29.8 km/s / sqrt(s), giving
dmu = v_orb / (4.74 d) with d in pc; the pair passes if |dmu| < 1.5 * that + 3 sigma.

Control: the same test against the primary's position offset by 90" in a random direction (a "displaced" search),
which counts chance pairings of unrelated sources with similar parallax and motion.

  .venv/bin/python src/gaia_dr4_companions.py run
"""
import csv
import io
import os
import sys
import time

import numpy as np
import requests

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'results', 'gaia_dr4')
GAIA = 'https://gea.esac.esa.int/tap-server/tap/sync'
R = 60.0


def cone(ra, de, r):
    q = ("SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,"
         "phot_rp_mean_mag,ruwe FROM gaiadr4.gaia_source WHERE "
         f"CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra:.7f},{de:.7f},{r / 3600:.6f}))=1 AND parallax IS NOT NULL")
    for k in range(5):
        try:
            t = requests.get(GAIA, params=dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', QUERY=q), timeout=300)
            if t.ok and not t.text.lstrip().startswith('<'):
                return list(csv.DictReader(io.StringIO(t.text)))
        except requests.RequestException:
            pass
        time.sleep(10 * (k + 1))
    return None


def pair(s, n):
    """Does neighbour n pass as a bound primary of s?  Returns (ok, sep", dplx_sigma, dmu, allowed)."""
    f = lambda r, k: float(r[k]) if r[k] else np.nan
    sep = np.hypot((f(n, 'ra') - f(s, 'ra')) * np.cos(np.radians(f(s, 'dec'))), f(n, 'dec') - f(s, 'dec')) * 3600
    dpl = (f(n, 'parallax') - f(s, 'parallax')) / np.hypot(f(n, 'parallax_error'), f(s, 'parallax_error'))
    dmu = np.hypot(f(n, 'pmra') - f(s, 'pmra'), f(n, 'pmdec') - f(s, 'pmdec'))
    smu = np.hypot(np.hypot(f(n, 'pmra_error'), f(s, 'pmra_error')), np.hypot(f(n, 'pmdec_error'), f(s, 'pmdec_error')))
    d = 1000 / f(n, 'parallax')
    s_au = max(sep * d, 1.0)
    allow = 1.5 * 29.8 / np.sqrt(s_au) / (4.74 * d) * 1000 + 3 * smu       # mas/yr
    allow = max(allow, 10.0)
    ok = abs(dpl) < 3 and dmu < allow and f(n, 'phot_g_mean_mag') < f(s, 'phot_g_mean_mag') - 0.5
    return ok, sep, dpl, dmu, allow


def run():
    U = list(csv.DictReader(open(os.path.join(OUT, 'unmatched_ucs.csv'))))
    rng = np.random.default_rng(1)
    out, ctl = [], []
    from concurrent.futures import ThreadPoolExecutor
    ths = rng.uniform(0, 2 * np.pi, len(U))

    def both(i):
        ra, de = float(U[i]['ra']), float(U[i]['dec'])
        th = ths[i]
        cra, cde = ra + 90 / 3600 * np.cos(th) / np.cos(np.radians(de)), de + 90 / 3600 * np.sin(th)
        return cone(ra, de, R), (cra, cde, cone(cra, cde, R))
    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(both, range(len(U))))
    for i, s in enumerate(U):
        ra, de = float(s['ra']), float(s['dec'])
        nb, (cra, cde, cn) = res[i]
        if nb is None:
            print('cone failed', s['source_id'], flush=True); continue
        me = [n for n in nb if n['source_id'] == s['source_id']]
        if not me:
            continue
        s = dict(s, **{k: me[0][k] for k in ('pmra_error', 'pmdec_error', 'parallax_error')})
        for n in nb:
            if n['source_id'] == s['source_id']:
                continue
            ok, sep, dpl, dmu, allow = pair(s, n)
            if ok:
                out.append(dict(source_id=s['source_id'], ra=ra, dec=de, parallax=s['parallax'], M_G=s['M_G'],
                                G_RP=s['G_RP'], G=s['phot_g_mean_mag'], ruwe=s['ruwe'],
                                primary_id=n['source_id'], primary_G=n['phot_g_mean_mag'],
                                primary_plx=n['parallax'], sep_arcsec=round(sep, 2),
                                sep_au=round(sep * 1000 / float(n['parallax']), 1), dplx_sigma=round(dpl, 2),
                                dmu=round(dmu, 1), dmu_allowed=round(allow, 1)))
                print('PAIR', out[-1], flush=True)
        # displaced control: same source, sky offset by 90" in a random direction
        if cn:
            for n in cn:
                n2 = dict(n); n2['ra'] = str(float(n['ra']) - (cra - ra)); n2['dec'] = str(float(n['dec']) - (cde - de))
                ok, sep, dpl, dmu, allow = pair(s, n2)
                if ok:
                    ctl.append(dict(source_id=s['source_id'], primary_id=n['source_id'], sep_arcsec=round(sep, 2),
                                    dplx_sigma=round(dpl, 2), dmu=round(dmu, 1)))
                    print('CONTROL', ctl[-1], flush=True)
        if i % 50 == 0:
            print(i, len(out), len(ctl), flush=True)
    for name, rows in (('companions.csv', out), ('companions_control.csv', ctl)):
        if rows:
            with open(os.path.join(OUT, name), 'w', newline='') as fh:
                w = csv.DictWriter(fh, list(rows[0])); w.writeheader(); w.writerows(rows)
    print('pairs', len(out), 'control', len(ctl))


if __name__ == '__main__':
    dict(run=run)[sys.argv[1]]()
