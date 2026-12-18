"""Calibrate the SPHEREx methane indices (src/spherex_sed.py) against spectral type, using known L/T/Y dwarfs
from the UltracoolSheet (Best et al., v2.0; data/ucs/main_in_progress.csv).

Selection: near-infrared spectral type (spt_ir) L5-Y1; |b| > 15 deg; W2 13.0-16.0 (the candidates have 14.8-15.5);
a proper motion and a J2000-epoch (WISE-based) position in the sheet; no component suffix (A, B, AB) in the name. Up to
PER_BIN objects per integer subtype, preferring the brightest, chosen deterministically.

  .venv/bin/python src/spherex_calib.py select          # -> results/highlat/followup/spherex/calib_list.csv
  .venv/bin/python src/spherex_calib.py run [i0 i1]     # extract rows i0..i1-1 of the list (spherex_sed.run)
  .venv/bin/python src/spherex_calib.py index           # indices for all calibrators -> calib_indices.csv
"""
import csv
import os
import sys

import numpy as np
from astropy.coordinates import SkyCoord
import astropy.units as u

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spherex_sed as S  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
LIST = os.path.join(S.OUT, 'calib_list.csv')
PER_BIN = 2


def f(x):
    try:
        v = float(x); return v if np.isfinite(v) else np.nan
    except (TypeError, ValueError):
        return np.nan


def select():
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'data', 'ucs', 'main_in_progress.csv'))))
    cand = []
    for r in rows:
        spt = f(r['sptnum_ir_formula']); w2 = f(r['W2'])
        ra, de, ep = f(r['ra_j2000_WISE']), f(r['dec_j2000_WISE']), 2000.0   # sheet positions at epoch J2000
        pa, pd = f(r['pmra_formula']), f(r['pmdec_formula'])
        if not (15 <= spt <= 31 and 13.0 <= w2 <= 16.0) or np.isnan([ra, de, ep, pa, pd]).any():
            continue
        if r['name'].rstrip().endswith(('AB', 'A', 'B', 'AC', 'BC')):
            continue
        b = SkyCoord(ra * u.deg, de * u.deg).galactic.b.deg
        if abs(b) < 15:
            continue
        cand.append(dict(name=r['name'], spt_ir=r['spt_ir'], sptnum=spt, W2=w2, W1=f(r['W1']), J_MKO=f(r['J_MKO']),
                         ra=ra, dec=de, epoch=ep, pmra_arcsec=pa / 1000, pmdec_arcsec=pd / 1000))
    out = []
    for k in range(15, 32):
        grp = sorted([c for c in cand if int(c['sptnum']) == k], key=lambda c: c['W2'])[:PER_BIN]
        out += grp
    with open(LIST, 'w', newline='') as fh:
        w = csv.DictWriter(fh, list(out[0])); w.writeheader(); w.writerows(out)
    for c in out:
        print(c['name'], c['spt_ir'], c['W2'])
    print(len(out), 'calibrators ->', LIST)


def tag(c):
    return 'cal_' + ''.join(ch for ch in c['name'] if ch.isalnum())[:24] + '_' + c['spt_ir'].replace('.', 'p')


def run(i0=0, i1=None):
    L = list(csv.DictReader(open(LIST)))[i0:i1]
    for c in L:
        if os.path.exists(os.path.join(S.OUT, tag(c) + '.csv')):
            continue
        S.run(tag(c), float(c['ra']), float(c['dec']), float(c['pmra_arcsec']), float(c['pmdec_arcsec']),
              float(c['epoch']))


def index():
    L = list(csv.DictReader(open(LIST)))
    names = [tag(c) for c in L if os.path.exists(os.path.join(S.OUT, tag(c) + '.csv'))]
    S.indices(names, 'calib_indices.csv')




# ---------------------------------------------------------------------------------------------------------------
# Index-spectral type relation and types for the targets
# ---------------------------------------------------------------------------------------------------------------
GRID = np.arange(14.0, 31.01, 0.1)          # sptnum: 15 = L5, 20 = T0, 30 = Y0
DEG = 3


def calib_table():
    """Calibrator sptnum, indices and errors, from calib_list.csv and calib_indices.csv."""
    L = {tag(c): float(c['sptnum']) for c in csv.DictReader(open(LIST))}
    J = {tag(c): float(c['J_MKO']) if c['J_MKO'] not in ('', 'nan') else np.nan for c in csv.DictReader(open(LIST))}
    T = []
    for r in csv.DictReader(open(os.path.join(S.OUT, 'calib_indices.csv'))):
        # blend cut: SPHEREx J flux must agree with the catalogue MKO J (zero point 1560 Jy) within a factor 1.6
        fj = float(r['F_J_uJy']) if r['F_J_uJy'] not in ('', 'nan') else np.nan
        ratio = fj / (1560e6 * 10 ** (-0.4 * J.get(r['name'], np.nan)))
        if np.isfinite(ratio) and not (1 / 1.6 < ratio < 1.6):
            print('blend cut:', r['name'], 'SPHEREx/catalogue J flux =', round(ratio, 2))
            continue
        if r['name'] in L and r['CH4_3p3'] not in ('', 'nan'):
            T.append(dict(name=r['name'], spt=L[r['name']], **{k: float(r[k]) for k in
                                                                ('CH4_3p3', 'eCH4_3p3', 'CH4_H', 'eCH4_H')}))
    return T


def relation(T, key):
    """Cubic fit of index vs sptnum, weighted, and the rms scatter about it (in index units)."""
    x = np.array([t['spt'] for t in T]); y = np.array([t[key] for t in T]); e = np.array([t['e' + key] for t in T])
    ok = np.isfinite(y) & np.isfinite(e)
    c = np.polyfit(x[ok], y[ok], DEG)
    res = y[ok] - np.polyval(c, x[ok])
    scat = np.sqrt(max(np.mean(res ** 2) - np.mean(e[ok] ** 2), 0.0))
    return c, scat


def spt_of(obs, T=None, leave_out=None):
    """Posterior over GRID from both indices; obs has CH4_3p3, eCH4_3p3, CH4_H, eCH4_H (NaN allowed)."""
    T = T or calib_table()
    if leave_out:
        T = [t for t in T if t['name'] != leave_out]
    lnp = np.zeros_like(GRID)
    for key in ('CH4_3p3', 'CH4_H'):
        v, e = obs.get(key, np.nan), obs.get('e' + key, np.nan)
        if not (np.isfinite(v) and np.isfinite(e)):
            continue
        c, scat = relation(T, key)
        lnp += -0.5 * (v - np.polyval(c, GRID)) ** 2 / (e ** 2 + scat ** 2)
    p = np.exp(lnp - lnp.max()); p /= p.sum()
    cdf = np.cumsum(p)
    return GRID[np.argmax(p)], GRID[np.searchsorted(cdf, 0.16)], GRID[np.searchsorted(cdf, 0.84)]


def sptname(x):
    x = round(x * 2) / 2
    letter, base = ('L', 10) if x < 20 else (('T', 20) if x < 30 else ('Y', 30))
    v = x - base
    return f"{letter}{v:.1f}".replace('.0', '')


def types():
    """Leave-one-out check on the calibrators, then types for the targets; writes spherex_types.csv."""
    T = calib_table()
    loo = []
    for t in T:
        best, lo, hi = spt_of(t, T, leave_out=t['name'])
        loo.append(best - t['spt'])
    loo = np.array(loo)
    print(f'{len(T)} calibrators; leave-one-out offset {np.mean(loo):+.2f}, rms {np.sqrt(np.mean(loo ** 2)):.2f} subtypes')
    for key in ('CH4_3p3', 'CH4_H'):
        c, scat = relation(T, key)
        print(key, 'cubic', np.round(c, 5), 'intrinsic scatter', round(scat, 3))
    rows = []
    for r in csv.DictReader(open(os.path.join(S.OUT, 'indices.csv'))):
        obs = {k: float(r[k]) if r[k] not in ('', 'nan') else np.nan for k in ('CH4_3p3', 'eCH4_3p3', 'CH4_H', 'eCH4_H')}
        best, lo, hi = spt_of(obs, T)
        rows.append(dict(name=r['name'], sptnum=round(best, 1), lo=round(lo, 1), hi=round(hi, 1),
                         spt=sptname(best), range=f'{sptname(lo)}-{sptname(hi)}'))
        print(rows[-1])
    with open(os.path.join(S.OUT, 'spherex_types.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, list(rows[0])); w.writeheader(); w.writerows(rows)
    with open(os.path.join(S.OUT, 'calib_loo.csv'), 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['name', 'spt', 'loo_offset'])
        for t, d in zip(T, loo):
            w.writerow([t['name'], t['spt'], round(d, 2)])


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'select':
        select()
    elif a[0] == 'run':
        run(*(int(x) for x in a[1:]))
    elif a[0] == 'index':
        index()
    elif a[0] == 'types':
        types()
