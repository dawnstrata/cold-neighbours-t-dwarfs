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
    S.indices(names)
    os.replace(os.path.join(S.OUT, 'indices.csv'), os.path.join(S.OUT, 'calib_indices.csv'))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'select':
        select()
    elif a[0] == 'run':
        run(*(int(x) for x in a[1:]))
    elif a[0] == 'index':
        index()
