"""Wait for CDS SIMBAD, then cone-search (10") every object still awaiting a SIMBAD check:
the 17 DR4 first-parallax ultracool dwarfs, the 7 DR4 companions without DR3 parallax (and their primaries),
the T candidates J0656-1406 and J0840-0313, and the five. Positions are propagated to J2000.
Writes results/simbad_pending.csv. Polls every 15 min until --until (HH:MM, local) if SIMBAD is down."""
import csv, io, os, sys, time, datetime
import numpy as np, requests
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
TAP = os.environ.get('SIMBAD_TAP', 'https://simbad.cfa.harvard.edu/simbad/sim-tap/sync')  # CfA mirror (CDS was down 2026-12-17/18)


def tap(q):
    r = requests.get(TAP, params=dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', QUERY=q), timeout=120)
    if not r.ok or r.text.lstrip().startswith('<'):
        raise RuntimeError(r.status_code)
    return list(csv.DictReader(io.StringIO(r.text)))


def targets():
    T = []
    S = {r['source_id']: r for r in csv.DictReader(open(os.path.join(ROOT, 'results/gaia_dr4/sample.csv')))}
    def g(sid, lab):
        s = S[sid]; dt = 2000.0 - float(s['ref_epoch']); de = float(s['dec'])
        T.append((lab, float(s['ra']) + float(s['pmra']) * dt / 3.6e6 / np.cos(np.radians(de)), de + float(s['pmdec']) * dt / 3.6e6))
    for r in csv.DictReader(open(os.path.join(ROOT, 'results/gaia_dr4/new_dr4_parallax_ucds.csv'))):
        g(r['source_id'], 'dr4_single ' + r['source_id'])
    for sid in ['3758803305552601344', '4372709335096842624', '1557363701402361344', '828682333108939008',
                '2359790173568843136', '2139666708740842880', '1222747334853673600']:
        if sid in S:
            g(sid, 'dr4_companion ' + sid)
    for name, ra, de, pa, pd in [('J0656-1406 plane T cand', 104.1682108, -14.1131647, -0.24723, 0.0206),
                                 ('J0923', 140.8698892, -19.9909021, -0.17354, 0.17),
                                 ('J1433', 218.3652170, 9.4685971, -0.22956, 0.01328),
                                 ('J1047', 161.8813881, 82.0102520, -0.17730, -0.14666), ('J2012', 303.0044910, -6.3434820, -0.13398, -0.26400),
                                 ('J0840-0313 high-lat T cand', 130.1249078, -3.2292637, -0.33448, 0.14000),
                                 ('J1716', 259.0653681, 34.0331363, -0.09352, 0.25810)]:
        T.append((name, ra - pa * 15.4 / 3600 / np.cos(np.radians(de)), de - pd * 15.4 / 3600))
    return T


def main(until):
    while True:
        try:
            tap('SELECT TOP 1 main_id FROM basic'); break
        except Exception as e:  # noqa: BLE001
            now = datetime.datetime.now()
            print(now.strftime('%H:%M'), 'SIMBAD down', e, flush=True)
            if now.strftime('%H:%M') >= until:
                return
            time.sleep(900)
    out = []
    for lab, ra, de in targets():
        q = ("SELECT main_id, otype, sp_type, DISTANCE(POINT('ICRS',ra,dec),POINT('ICRS',%f,%f))*3600 AS sep FROM basic "
             "WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',%f,%f,%f))=1" % (ra, de, ra, de, 10 / 3600))
        try:
            rows = tap(q)
        except Exception as e:  # noqa: BLE001
            rows = [dict(main_id='QUERY FAILED', otype='', sp_type='', sep='')]
        txt = '; '.join(f"{x['main_id']} [{x['otype']} {x['sp_type']}] {float(x['sep']):.1f}\"" if x['sep'] else x['main_id'] for x in rows) or 'none'
        out.append(dict(target=lab, ra2000=round(ra, 6), dec2000=round(de, 6), simbad_10arcsec=txt))
        print(lab, '|', txt, flush=True)
        time.sleep(1)
    with open(os.path.join(ROOT, 'results/simbad_pending.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, list(out[0])); w.writeheader(); w.writerows(out)


if __name__ == '__main__':
    main(sys.argv[sys.argv.index('--until') + 1] if '--until' in sys.argv else '09:30')
