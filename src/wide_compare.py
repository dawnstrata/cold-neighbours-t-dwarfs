"""Wide-net run (W1-W2 > 0.7, motion > 0.1"/yr server-side; AllWISE colour gate W1-W2 > 0.5): what it adds over the
original search, how many known dwarfs it recovers blind, and how often the time-reversed control fires.

Inputs: results/wide/{plane,highlat}/ (candidates.py -> novelty.py -> bd_lists.py -> ucs_check.py -> neowise_track.py
run with CNS_TILES=data/tiles_wide CNS_W1W2=0.7 and CNS_RES=results/wide/<region>), the original results/ and
results/highlat/, and data/known_catwise.csv (known.py).

'Already examined' = any confirmed mover or control hit of the original runs (results/ and results/highlat/), which
includes the five T-dwarf candidates. A new wide-net candidate must be AllWISE-confirmed (two epochs), not in SIMBAD,
not in the 27 discovery tables nor the UltracoolSheet, NEOWISE-confirmed (third epoch), and not already examined.

Writes results/wide/wide_summary.json, results/wide/wide_new_candidates.csv, results/wide/wide_known_recovery.csv.

  .venv/bin/python src/wide_compare.py
"""
import csv
import glob
import json
import os

import numpy as np
from astropy_healpix import HEALPix
from astropy.coordinates import SkyCoord
import astropy.units as u

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIDE = os.path.join(ROOT, 'results', 'wide')
OLD = {'plane': os.path.join(ROOT, 'results'), 'highlat': os.path.join(ROOT, 'results', 'highlat')}
HP = HEALPix(nside=8, order='nested', frame='icrs')


def rd(path):
    """Read a CSV, falling back to <path>.gz or the slimmed results/wide/plane/candidates_all_slim.csv.gz that is
    committed in place of the 41 MB plane table."""
    import gzip
    for p in (path, path + '.gz', path.replace('candidates_all.csv', 'candidates_all_slim.csv.gz')):
        if os.path.exists(p):
            return list(csv.DictReader(gzip.open(p, 'rt') if p.endswith('.gz') else open(p)))
    return []


def f(r, k):
    try:
        return float(r[k])
    except (ValueError, TypeError, KeyError):
        return np.nan


def main():
    reg = ('plane', 'highlat')
    old_examined, old_conf, old_all = set(), {}, {}
    for g in reg:
        for t in ('candidates.csv', 'control_hits.csv'):
            old_examined |= {r['source_name'] for r in rd(os.path.join(OLD[g], t))}
        for r in rd(os.path.join(OLD[g], 'candidates_all.csv')):
            old_all[r['source_name']] = r
    summ, new = {}, []
    wide_all = {}
    for g in reg:
        d = os.path.join(WIDE, g)
        allc = rd(os.path.join(d, 'candidates_all.csv'))
        wide_all.update({r['source_name']: r for r in allc})
        conf = rd(os.path.join(d, 'candidates.csv')); ctrl = rd(os.path.join(d, 'control_hits.csv'))
        pub = {b['source_name']: b['bd_lists'] for b in rd(os.path.join(d, 'bd_lists.csv'))}
        ucs = {b['source_name']: b['ucs_name'] for b in rd(os.path.join(d, 'ucs_check.csv'))}
        nw = {(b['source_name'], b['kind']): b['verdict'] for b in rd(os.path.join(d, 'neowise_track.csv'))}
        old_space = lambda r: f(r, 'w1w2') > 1.0 and f(r, 'mu') > 0.2
        s = dict(n_quality=len(allc), n_quality_old_space=sum(old_space(r) for r in allc),
                 n_confirmed=len(conf), n_control=len(ctrl),
                 n_confirmed_new_space=sum(not old_space(r) for r in conf),
                 n_control_new_space=sum(not old_space(r) for r in ctrl),
                 n_confirmed_not_old=sum(r['source_name'] not in old_examined for r in conf),
                 n_control_not_old=sum(r['source_name'] not in old_examined for r in ctrl),
                 n_not_in_simbad=sum(r['status'] == 'not in SIMBAD' for r in conf),
                 n_ctrl_not_in_simbad=sum(r['status'] == 'not in SIMBAD' for r in ctrl))
        s['control_rate_per_confirmed'] = round(s['n_control'] / max(s['n_confirmed'], 1), 3)
        s['control_rate_per_confirmed_new_space'] = round(s['n_control_new_space'] / max(s['n_confirmed_new_space'], 1), 3)
        v = [b for (n_, k), b in nw.items() if k == 'control']
        s['neowise_control'] = {k: v.count(k) for k in sorted(set(v))}
        v = [b for (n_, k), b in nw.items() if k == 'forward']
        s['neowise_forward'] = {k: v.count(k) for k in sorted(set(v))}
        funnel = dict(not_in_simbad=0, not_in_tables=0, not_in_ucs=0, neowise_pass=0, not_already_examined=0)
        for r in conf:
            if r['status'] != 'not in SIMBAD':
                continue
            funnel['not_in_simbad'] += 1
            if pub.get(r['source_name']) and pub[r['source_name']] != 'query failed':
                continue
            funnel['not_in_tables'] += 1
            if ucs.get(r['source_name']):
                continue
            funnel['not_in_ucs'] += 1
            if nw.get((r['source_name'], 'forward')) != 'moves, agrees':
                continue
            funnel['neowise_pass'] += 1
            if r['source_name'] in old_examined:
                continue
            funnel['not_already_examined'] += 1
            o = r['source_name']
            new.append(dict(source_name=o, region=g, ra=r['ra_pm'], dec=r['dec_pm'], glat=round(f(r, 'glat'), 2),
                            w2=r['w2mpro_pm'], w1w2=r['w1w2'], aw_w1w2=r['aw_w1w2'], mu=r['mu'], pmra=r['pmra'],
                            pmdec=r['pmdec'], d_phot_pc=r['d_phot_pc'], vtan_kms=r['vtan_kms'],
                            new_space='yes' if not old_space(r) else 'no',
                            in_old_quality_cuts='yes' if o in old_all else 'no',
                            why_missed_before=('outside old cuts (W1-W2 <= 1 or mu <= 0.2)' if not old_space(r) else
                                               'AllWISE colour 0.5-0.8 (old gate 0.8)' if o in old_all and
                                               0.5 < f(r, 'aw_w1w2') <= 0.8 else
                                               'passed old cuts, not confirmed before' if o in old_all else
                                               'not in old quality cuts')))
        s['novelty_funnel'] = funnel
        summ[g] = s

    # blind recovery of known L5-Y dwarfs (known.py matches; never used for selection)
    tiles = os.path.join(ROOT, os.environ.get('CNS_TILES', os.path.join('data', 'tiles_wide')))
    done = {int(os.path.basename(p)[:-4]) for p in glob.glob(os.path.join(tiles, '*.csv'))} or set(range(HP.npix))
    # (no local tiles: the wide fetch covered all 768 nside-8 pixels, as logged in docs/WIDE_SEARCH.md)
    rec = []
    for r in rd(os.path.join(ROOT, 'data', 'known_catwise.csv')):
        sp = f(r, 'sptn')
        if not sp >= 15 or not r['cw_source_name']:
            continue
        c = SkyCoord(f(r, 'ra') * u.deg, f(r, 'dec') * u.deg)
        if int(HP.skycoord_to_healpix(c)) not in done:
            continue
        cw = r['cw_source_name']; w2 = f(r, 'cw_w2mpro_pm')
        st = lambda by: 'confirmed' if cw in by and by[cw]['confirmed'] == 'True' else (
            'passed cuts, no AllWISE confirmation' if cw in by else 'failed cuts')
        rec.append(dict(name=r['name'], spt=r['spt'], sptn=sp, w2=w2, w1w2=f(r, 'cw_w1mpro_pm') - w2,
                        mu=np.hypot(f(r, 'cw_pmra'), f(r, 'cw_pmdec')), stage_wide=st(wide_all), stage_old=st(old_all)))
    import gzip
    with gzip.open(os.path.join(WIDE, 'wide_known_recovery.csv.gz'), 'wt', newline='') as fh:
        w = csv.DictWriter(fh, list(rec[0])); w.writeheader(); w.writerows(rec)

    def frac(sel):
        n = len(sel)
        return dict(n=n, wide=sum(r['stage_wide'] == 'confirmed' for r in sel),
                    old=sum(r['stage_old'] == 'confirmed' for r in sel))
    base = [r for r in rec if r['w2'] < 15.6]
    summ['recovery'] = {
        'old target (T/Y, W1-W2>1, mu>0.3)': frac([r for r in base if r['sptn'] >= 20 and r['w1w2'] > 1.0 and r['mu'] > 0.3]),
        'wide target, all (L5-Y, W1-W2>0.7, mu>0.15)': frac([r for r in base if r['w1w2'] > 0.7 and r['mu'] > 0.15]),
        'wide target L5-L9.5': frac([r for r in base if r['sptn'] < 20 and r['w1w2'] > 0.7 and r['mu'] > 0.15]),
        'wide target T0-T4.5': frac([r for r in base if 20 <= r['sptn'] < 25 and r['w1w2'] > 0.7 and r['mu'] > 0.15]),
        'wide target T5-Y': frac([r for r in base if r['sptn'] >= 25 and r['w1w2'] > 0.7 and r['mu'] > 0.15]),
        'wide target, new space only (W1-W2 0.7-1 or mu 0.15-0.2)': frac(
            [r for r in base if r['w1w2'] > 0.7 and r['mu'] > 0.15 and not (r['w1w2'] > 1.0 and r['mu'] > 0.2)]),
    }
    json.dump(summ, open(os.path.join(WIDE, 'wide_summary.json'), 'w'), indent=1)
    print(json.dumps(summ, indent=1))
    new.sort(key=lambda r: float(r['d_phot_pc']))
    with open(os.path.join(WIDE, 'wide_new_candidates.csv'), 'w', newline='') as fh:
        if new:
            w = csv.DictWriter(fh, list(new[0])); w.writeheader(); w.writerows(new)
    print(f'{len(new)} new wide-net candidates (two+three epochs, not in SIMBAD/tables/UCS, not examined before):')
    for r in new:
        print(f"  {r['source_name']} {r['region']} b={r['glat']} W2={r['w2']} W1-W2={r['w1w2']} mu={r['mu']} "
              f"d~{r['d_phot_pc']} :: {r['why_missed_before']}")


if __name__ == '__main__':
    main()
