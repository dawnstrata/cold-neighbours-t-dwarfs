"""Figures for the arXiv draft (paper/tdwarfs_arxiv.tex).

  .venv/bin/python src/paper_figures.py cutouts   # paper/fig_cutouts.png : Legacy Surveys DR10 (PS1 y for J2012)
  .venv/bin/python src/paper_figures.py spherex   # paper/fig_spherex.png : SPHEREx spectra of controls and the five
  .venv/bin/python src/paper_figures.py calib     # paper/fig_calib.png   : methane indices vs spectral type
"""
import csv
import io
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import requests
from astropy.io import fits
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
PAPER = os.path.join(ROOT, 'paper')
SPX = os.path.join(ROOT, 'results', 'highlat', 'followup', 'spherex')
FIVE = [('J0923', 'J0923$-$1959', 140.8698892, -19.9909021), ('J1433', 'J1433$+$0928', 218.3652170, 9.4685971),
        ('J1047', 'J1047$+$8200', 161.8813881, 82.0102520), ('J2012', 'J2012$-$0620', 303.0044910, -6.3434820),
        ('J1716', 'J1716$+$3401', 259.0653681, 34.0331363)]


def cutouts():
    fig, ax = plt.subplots(1, 5, figsize=(10, 2.3), dpi=200)
    for a, (k, lab, ra, de) in zip(ax, FIVE):
        if k != 'J2012':
            r = requests.get('https://www.legacysurvey.org/viewer/cutout.jpg',
                             params=dict(ra=ra, dec=de, layer='ls-dr10', pixscale=0.262, size=150), timeout=120)
            a.imshow(Image.open(io.BytesIO(r.content))); n = 150; src = 'LS DR10 $grz$'
        else:
            t = requests.get('https://ps1images.stsci.edu/cgi-bin/ps1filenames.py',
                             params=dict(ra=ra, dec=de, filters='y'), timeout=120).text
            fn = t.splitlines()[1].split()[7]
            d = fits.open(io.BytesIO(requests.get('https://ps1images.stsci.edu/cgi-bin/fitscut.cgi',
                          params=dict(ra=ra, dec=de, size=157, format='fits', red=fn), timeout=180).content))[0].data
            lo, hi = np.nanpercentile(d, [20, 99.7])
            a.imshow(np.clip(d, lo, hi), origin='lower', cmap='gray', vmin=lo, vmax=hi); n = 157; src = 'PS1 $y$'
        a.add_patch(plt.Circle((n / 2, n / 2), n * 0.1, fill=False, ec='#5df07a', lw=1))
        a.set_xticks([]); a.set_yticks([]); a.set_title(lab, fontsize=9)
        a.text(0.03, 0.04, src, transform=a.transAxes, color='w', fontsize=6)
    fig.tight_layout(); fig.savefig(os.path.join(PAPER, 'fig_cutouts.png')); plt.close(fig)
    print('wrote paper/fig_cutouts.png')


def binned(name, dlam=0.06):
    r = [x for x in csv.DictReader(open(os.path.join(SPX, f'{name}.csv'))) if x['ok'] == '1']
    l, f, e = (np.array([float(x[k]) for x in r]) for k in ('lam_um', 'flux_uJy', 'eflux_uJy'))
    c, m, s = [], [], []
    for lo in np.arange(0.75, 5.0, dlam):
        k = (l >= lo) & (l < lo + dlam) & (e > 0)
        if k.sum() >= 2:
            w = 1 / e[k] ** 2; c.append(lo + dlam / 2); m.append((f[k] * w).sum() / w.sum()); s.append(w.sum() ** -0.5)
    c, m, s = map(np.array, (c, m, s))
    nrm = np.nanmedian(m[(c > 4.0) & (c < 4.6)])
    return c, m / nrm, s / nrm, len(r)


def spherex():
    panels = [('L3.5ctrl_2M0036', '2MASS J0036+1821 (L3.5)'), ('J1937_T2ctrl', 'J1937$-$5514 (T4, known)'),
              ('J2049_T7ctrl', 'J2049$-$4431 (T7.3, known)'), ('J0923', 'J0923$-$1959'), ('J1433', 'J1433$+$0928'),
              ('J1047', 'J1047$+$8200'), ('J2012', 'J2012$-$0620'), ('J1716', 'J1716$+$3401')]
    fig, ax = plt.subplots(4, 2, figsize=(10, 9), dpi=200, sharex=True)
    for a, (n, lab) in zip(ax.T.ravel(), panels):
        c, m, s, N = binned(n)
        for lo, hi in ((1.6, 1.8), (2.2, 2.4), (3.2, 3.6)):
            a.axvspan(lo, hi, color='tab:orange', alpha=0.15, lw=0)
        a.errorbar(c, m, s, fmt='o', ms=2.5, color='k' if 'ctrl' not in n else '0.35', lw=0.7)
        a.axhline(0, color='0.7', lw=0.5)
        a.text(0.02, 0.86, f'{lab}  ({N} exp.)', transform=a.transAxes, fontsize=8)
        a.set_ylim(-0.4, max(2.0, np.nanpercentile(m + s, 98) * 1.1))
    for a in ax[-1]:
        a.set_xlabel('wavelength ($\\mu$m)')
    for a in ax[:, 0]:
        a.set_ylabel('$F_\\nu$ / $F_\\nu$(4.0–4.6 $\\mu$m)', fontsize=8)
    fig.tight_layout(); fig.savefig(os.path.join(PAPER, 'fig_spherex.png')); plt.close(fig)
    print('wrote paper/fig_spherex.png')


def calib():
    raise SystemExit('calib figure: see spherex_calib.py once calibrators are done')


if __name__ == '__main__':
    dict(cutouts=cutouts, spherex=spherex, calib=calib)[sys.argv[1]]()
