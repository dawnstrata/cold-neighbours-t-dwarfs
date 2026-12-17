"""Vet the Gaia DR4 common-parallax companions (results/gaia_dr4/companions.csv).

1. Gaia DR3: is the companion in DR3, and with a parallax?  (Pairs with both members in DR3 are in the DR3
   wide-binary catalogues already; a companion new in DR4, or without a DR3 parallax, is a DR4 discovery.)
2. Pan-STARRS1 DR2 (MAST mean-object table): an independent detection within 1" of the DR4 position at the PS1
   epoch, with i-z and z-y colours.  A spurious Gaia detection beside a bright star would share the star's
   parallax and motion, so an independent red detection is the test that rules that out.
Writes results/gaia_dr4/companions_vet.csv.
"""
import csv
import io
import os
import time

import numpy as np
import requests

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'results', 'gaia_dr4')
GAIA = 'https://gea.esac.esa.int/tap-server/tap/sync'
PS1 = 'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv'


def get(url, params, tries=4):
    for k in range(tries):
        try:
            r = requests.get(url, params=params, timeout=300)
            if r.ok and not r.text.lstrip().startswith('<'):
                return list(csv.DictReader(io.StringIO(r.text)))
        except requests.RequestException:
            pass
        time.sleep(10 * (k + 1))
    return None


def main():
    C = list(csv.DictReader(open(os.path.join(OUT, 'companions.csv'))))
    S = {r['source_id']: r for r in csv.DictReader(open(os.path.join(OUT, 'sample.csv')))}
    seen, out = set(), []
    for c in C:
        if c['source_id'] in seen:
            continue
        seen.add(c['source_id'])
        s = S[c['source_id']]
        ra, de = float(s['ra']), float(s['dec'])
        pa, pd = float(s['pmra']), float(s['pmdec'])

        def at(ep):
            dt = ep - float(s['ref_epoch'])
            return ra + pa * dt / 3.6e6 / np.cos(np.radians(de)), de + pd * dt / 3.6e6
        r3, d3 = at(2016.0)
        q = ("SELECT source_id, parallax, parallax_error, phot_g_mean_mag, astrometric_params_solved, "
             f"DISTANCE(POINT('ICRS',ra,dec),POINT('ICRS',{r3:.7f},{d3:.7f}))*3600 AS sep FROM gaiadr3.gaia_source "
             f"WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r3:.7f},{d3:.7f},{1.0 / 3600:.6f}))=1")
        g3 = get(GAIA, dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', QUERY=q))
        if g3 is None:
            dr3 = 'query failed'
        elif not g3:
            dr3 = 'absent'
        else:
            g = min(g3, key=lambda x: float(x['sep']))
            dr3 = (f"{g['source_id']} G={float(g['phot_g_mean_mag']):.2f} " +
                   (f"plx={float(g['parallax']):.1f}+-{float(g['parallax_error']):.1f}" if g['parallax'] else 'no plx'))
        rp, dp = at(2012.0)
        cols = '[objName,raMean,decMean,nDetections,gMeanPSFMag,rMeanPSFMag,iMeanPSFMag,zMeanPSFMag,yMeanPSFMag]'
        p = get(PS1, dict(ra=rp, dec=dp, radius=1.5 / 3600, nDetections_gte=2, columns=cols))
        ps = ''
        if p is None:
            ps = 'query failed'
        elif p:
            f = lambda x: float(x) if x not in ('', '-999.0') and float(x) > -900 else np.nan
            b = min(p, key=lambda x: (f(x['raMean']) - rp) ** 2 + (f(x['decMean']) - dp) ** 2)
            sep = np.hypot((f(b['raMean']) - rp) * np.cos(np.radians(dp)), f(b['decMean']) - dp) * 3600
            i, z, y = f(b['iMeanPSFMag']), f(b['zMeanPSFMag']), f(b['yMeanPSFMag'])
            ps = f"sep={sep:.2f} i={i:.2f} z={z:.2f} y={y:.2f} i-z={i - z:.2f} z-y={z - y:.2f}"
        else:
            ps = 'none within 1.5"'
        row = dict(c, dr3=dr3, ps1=ps)
        out.append(row)
        print(c['source_id'], 'M_G', c['M_G'], 'sep', c['sep_arcsec'], 'pG', c['primary_G'], '|', dr3, '|', ps, flush=True)
    with open(os.path.join(OUT, 'companions_vet.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, list(out[0])); w.writeheader(); w.writerows(out)


if __name__ == '__main__':
    main()
