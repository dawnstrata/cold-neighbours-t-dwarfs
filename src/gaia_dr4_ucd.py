"""Nearby ultracool dwarfs in Gaia DR4 that no ultracool-dwarf list contains.

Selection (ESA Gaia archive, gaiadr4.gaia_source):
    parallax > 20 mas (d < 50 pc), parallax_over_error > 10, ruwe < 1.4, visibility_periods_used >= 12,
    |b| > 10 deg, ipd_frac_multi_peak < 5 (not a resolved double), M_G = G + 5 log10(plx/100) > 16 (~L0 and later).
Each source is matched, after propagating positions with proper motion, against:
    * the UltracoolSheet v2.0 (data/ucs/main_in_progress.csv; J2000 positions and motions), within 5";
    * then, for the unmatched, SIMBAD (any object within 5" at the Gaia epoch) and the Gaia DR3 ultracool-dwarf
      candidate catalogue of Sarro et al. (2023, VizieR J/A+A/669/A139), within 3".
Outputs results/gaia_dr4/{sample,unmatched}.csv. A source counts as new only if no list has it.

  .venv/bin/python src/gaia_dr4_ucd.py fetch | ucs | external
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
COLS = ('source_id,ra,dec,ref_epoch,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,phot_rp_mean_mag,'
        'phot_bp_mean_mag,ruwe,l,b')
WHERE = ('parallax > 20 AND parallax_over_error > 10 AND ruwe < 1.4 AND visibility_periods_used >= 12 '
         'AND ABS(b) > 10 AND ipd_frac_multi_peak < 5 AND phot_g_mean_mag + 5*LOG10(parallax/100.) > 16')


def tap(url, q, **kw):
    for k in range(5):
        try:
            r = requests.get(url, params=dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', QUERY=q, **kw), timeout=900)
            if r.ok and not r.text.lstrip().startswith('<'):
                return list(csv.DictReader(io.StringIO(r.text)))
        except requests.RequestException:
            pass
        time.sleep(20 * (k + 1))
    raise RuntimeError('TAP failed: ' + q[:80])


def tap_async(base, q, poll=20, maxwait=3600):
    """Async TAP job (for full-sky scans that exceed the sync time limit)."""
    r = requests.post(base.replace('/sync', '/async'), data=dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv',
                                                                  QUERY=q, PHASE='RUN'), timeout=300, allow_redirects=False)
    job = r.headers.get('Location') or r.url
    t0 = time.time()
    while time.time() - t0 < maxwait:
        ph = requests.get(job + '/phase', timeout=120).text.strip()
        if ph == 'COMPLETED':
            t = requests.get(job + '/results/result', timeout=900).text
            return list(csv.DictReader(io.StringIO(t)))
        if ph in ('ERROR', 'ABORTED'):
            raise RuntimeError('async job ' + ph + ': ' + requests.get(job + '/error', timeout=60).text[:300])
        time.sleep(poll)
    raise RuntimeError('async job timed out')


def write(name, rows):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), 'w', newline='') as fh:
        w = csv.DictWriter(fh, list(rows[0])); w.writeheader(); w.writerows(rows)
    print('wrote', name, len(rows))


def fetch():
    rows = tap(GAIA, f'SELECT {COLS} FROM gaiadr4.gaia_source WHERE {WHERE}')
    for r in rows:
        p = float(r['parallax']); g = float(r['phot_g_mean_mag'])
        r['M_G'] = round(g + 5 * np.log10(p / 100), 2)
        rp = r['phot_rp_mean_mag']; r['G_RP'] = round(g - float(rp), 2) if rp else ''
    write('sample.csv', rows)


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return np.nan


def ucs():
    S = list(csv.DictReader(open(os.path.join(OUT, 'sample.csv'))))
    U = list(csv.DictReader(open(os.path.join(ROOT, 'data', 'ucs', 'main_in_progress.csv'))))
    ura = np.array([f(r['ra_j2000_formula']) for r in U]); ude = np.array([f(r['dec_j2000_formula']) for r in U])
    upa = np.nan_to_num(np.array([f(r['pmra_formula']) for r in U])); upd = np.nan_to_num(np.array([f(r['pmdec_formula']) for r in U]))
    out = []
    for r in S:
        ep = float(r['ref_epoch']); dt = ep - 2000.0
        ra_u = ura + upa * dt / 3.6e6 / np.cos(np.radians(ude)); de_u = ude + upd * dt / 3.6e6
        s = np.hypot((ra_u - float(r['ra'])) * np.cos(np.radians(float(r['dec']))), de_u - float(r['dec'])) * 3600
        k = int(np.nanargmin(s))
        r['ucs_sep'] = round(float(s[k]), 2); r['ucs_name'] = U[k]['name'] if s[k] < 5 else ''
        r['ucs_spt'] = (U[k]['spt_opt'] if U[k]['spt_opt'] != 'null' else U[k]['spt_ir']) if s[k] < 5 else ''
        out.append(r)
    write('sample_ucs.csv', out)
    un = [r for r in out if not r['ucs_name']]
    print(len(out) - len(un), 'in the UltracoolSheet;', len(un), 'not')
    write('unmatched_ucs.csv', un)


def external():
    """SIMBAD and Sarro+2023 for the UltracoolSheet-unmatched sources (both at CDS)."""
    un = list(csv.DictReader(open(os.path.join(OUT, 'unmatched_ucs.csv'))))
    simbad = 'https://simbad.cds.unistra.fr/simbad/sim-tap/sync'
    viz = 'https://tapvizier.cds.unistra.fr/TAPVizieR/tap/sync'
    for r in un:
        ra, de, ep = float(r['ra']), float(r['dec']), float(r['ref_epoch'])
        # SIMBAD positions are J2000 at their own epoch; propagate Gaia back to 2000 for the cone
        dt = 2000.0 - ep
        ra0 = ra + float(r['pmra']) * dt / 3.6e6 / np.cos(np.radians(de)); de0 = de + float(r['pmdec']) * dt / 3.6e6
        q = ("SELECT main_id, otype, sp_type FROM basic WHERE "
             f"CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra0},{de0},{5 / 3600}))=1")
        try:
            s = tap(simbad, q)
        except RuntimeError:
            s = None
        r['simbad'] = 'SIMBAD DOWN' if s is None else '; '.join(f"{x['main_id']} [{x['otype']} {x['sp_type']}]" for x in s)
        q = ('SELECT TOP 3 * FROM "J/A+A/669/A139/table1" WHERE '
             f"CONTAINS(POINT('ICRS',RA_ICRS,DE_ICRS),CIRCLE('ICRS',{ra},{de},{3 / 3600}))=1")
        try:
            v = tap(viz, q)
        except RuntimeError:
            v = None
        r['sarro2023'] = 'VIZIER DOWN' if v is None else str(len(v))
        print(r['source_id'], r['M_G'], r['simbad'][:70], r['sarro2023'], flush=True)
    write('unmatched_external.csv', un)


if __name__ == '__main__':
    dict(fetch=fetch, ucs=ucs, external=external)[sys.argv[1]]()
