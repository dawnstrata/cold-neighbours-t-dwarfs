"""Independent imaging of the best Gaia DR4 companions: VHS (ESO TAP) and Legacy Surveys DR10 Tractor (NOIRLab
Data Lab) sources within 3" of the companion's position at the survey epoch, with colours.
Writes results/gaia_dr4/companions_nir.csv."""
import csv, io, os, time
import numpy as np, requests
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'results', 'gaia_dr4')
# the seven not in DR3-with-parallax/GCNS, plus the GCNS ones with M_G > 18
PICK = ['3489874340630661248', '3758803305552601344', '4372709335096842624', '6659099681507716736',
        '828682333108939008', '1557363701402361344', '2359790173568843136', '2139666708740842880',
        '1222747334853673600']


def tap(url, q):
    for k in range(4):
        try:
            r = requests.get(url, params=dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', QUERY=q), timeout=300)
            if r.ok and not r.text.lstrip().startswith('<'):
                return list(csv.DictReader(io.StringIO(r.text)))
        except requests.RequestException:
            pass
        time.sleep(10 * (k + 1))
    return None


S = {r['source_id']: r for r in csv.DictReader(open(os.path.join(OUT, 'sample.csv')))}
out = []
for sid in PICK:
    s = S[sid]; ra, de = float(s['ra']), float(s['dec']); pa, pd = float(s['pmra']), float(s['pmdec'])
    at = lambda ep: (ra + pa * (ep - 2017.5) / 3.6e6 / np.cos(np.radians(de)), de + pd * (ep - 2017.5) / 3.6e6)
    row = dict(source_id=sid, M_G=s['M_G'], G=round(float(s['phot_g_mean_mag']), 2))
    v = tap('https://archive.eso.org/tap_cat/sync',
            "SELECT RA2000,DEC2000,JMJD,YAPERMAG3,JAPERMAG3,HAPERMAG3,KSAPERMAG3,MERGEDCLASS FROM safcat.VHS_CAT_V3 "
            f"WHERE CONTAINS(POINT('ICRS',RA2000,DEC2000),CIRCLE('ICRS',{ra},{de},{10/3600}))=1")
    if v:
        best = None
        for x in v:
            ep = 2000 + (float(x['JMJD'] or 57000) - 51544.5) / 365.25 if x['JMJD'] not in ('', None) else 2015.0
            r0, d0 = at(ep)
            sp = np.hypot((float(x['RA2000']) - r0) * np.cos(np.radians(de)), float(x['DEC2000']) - d0) * 3600
            if best is None or sp < best[0]:
                best = (sp, x)
        sp, x = best
        row.update(vhs_sep=round(sp, 2), Y=x['YAPERMAG3'], J=x['JAPERMAG3'], H=x['HAPERMAG3'], Ks=x['KSAPERMAG3'],
                   vhs_cls=x['MERGEDCLASS'], vhs_n10=len(v))
    else:
        row.update(vhs_sep='no VHS' if v == [] else 'query failed')
    d = 3 / 3600; r0, d0 = at(2016.0); dr = d / np.cos(np.radians(de))
    t = tap('https://datalab.noirlab.edu/tap/sync',
            "SELECT ra,dec,type,mag_g,mag_r,mag_i,mag_z,mag_w1,mag_w2 FROM ls_dr10.tractor "
            f"WHERE ra BETWEEN {r0-dr} AND {r0+dr} AND dec BETWEEN {d0-d} AND {d0+d}")
    if t:
        sp, x = min(((np.hypot((float(x['ra']) - r0) * np.cos(np.radians(de)), float(x['dec']) - d0) * 3600, x) for x in t),
                    key=lambda q: q[0])
        row.update(ls_sep=round(sp, 2), ls_type=x['type'], ls_r=x['mag_r'], ls_i=x['mag_i'], ls_z=x['mag_z'],
                   ls_w1=x['mag_w1'], ls_w2=x['mag_w2'])
    else:
        row.update(ls_sep='none within 3"' if t == [] else 'query failed')
    out.append(row); print(row, flush=True)
keys = sorted({k for r in out for k in r}, key=lambda k: list(out[0]).index(k) if k in out[0] else 99)
with open(os.path.join(OUT, 'companions_nir.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, keys); w.writeheader(); w.writerows(out)
