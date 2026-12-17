"""Quick-look SPHEREx spectra from the DR1 HiPS all-sky cube (doi:10.26131/IRSA679), for screening many sources.

The cube is served as HEALPix order-5 tiles (512x512 pixels x 102 spectral channels, ~320 MB each). Only the pixel
rows around the source are read, with HTTP range requests, so each source costs ~3 MB of transfer and nothing is
stored. Photometry: a 2-pixel-radius aperture minus the median of a 5-9 pixel annulus in each channel.
IRSA describes the cube as for visualisation; hits must be confirmed with the per-exposure forced photometry of
src/spherex_sed.py.

    from spherex_cube import spectrum, indices
    lam, flux = spectrum(ra, dec)          # flux in the cube's units (MJy/sr summed over the aperture)
    indices(lam, flux)                     # dict(CH4_3p3=..., CH4_H=...)
"""
import io
import re
import time
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache

import astropy.units as u
import numpy as np
import requests
from astropy.io import fits
from astropy.wcs import WCS
from astropy_healpix import HEALPix

BASE = 'https://irsa.ipac.caltech.edu/ibe/data/spherex/dr1/hips5_cube/hips_20261026'
PROPS = 'https://irsa.ipac.caltech.edu/data/hips/SPHEREx/spherex_allsky_cube/properties'
HP = HEALPix(nside=32, order='nested')
N = 512
NL = 102
R_AP, R_IN, R_OUT = 2.0, 5.0, 9.0
S = requests.Session()


@lru_cache(1)
def wavelengths():
    t = S.get(PROPS, timeout=60).text
    v = re.search(r'data_cube_crval3_arr\s*=\s*(.*)', t).group(1)
    return np.array(v.split(), float)


def get(url, rng, tries=4):
    for k in range(tries):
        try:
            r = S.get(url, headers={'Range': 'bytes=%d-%d' % rng}, timeout=120)
            if r.status_code == 206:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(3 * (k + 1))
    raise RuntimeError(f'range read failed {url} {rng}')


@lru_cache(64)
def header(url):
    """IMAGE header and the byte offset of its data (primary + IMAGE headers are within the first 28,800 bytes)."""
    b = get(url, (0, 28799))
    # primary header
    i = 0
    hdrs = []
    for _ in range(2):
        j = b.index(b'END' + b' ' * 77, i)          # END card
        end = (j // 2880 + 1) * 2880
        hdrs.append(fits.Header.fromstring(b[i:end].decode('ascii')))
        i = end
    return hdrs[1], i


def celestial(hdr):
    """2-D copy of the cube header: drop the tabular spectral axis, which astropy cannot read without the HDUList."""
    h = fits.Header()
    for k in hdr:
        if k in ('NAXIS3', 'WCSAXES') or re.match(r'^(CTYPE|CRVAL|CRPIX|CDELT|CUNIT|CNAME|PS|PV)3', k) or \
                re.match(r'^(PC|CD)(3_|[12]_3)', k):
            continue
        if k in ('COMMENT', 'HISTORY', ''):
            continue
        h[k] = hdr[k]
    h['NAXIS'] = 2; h['WCSAXES'] = 2
    return h


def tile_url(ra, de):
    ip = int(HP.lonlat_to_healpix(ra * u.deg, de * u.deg))
    return f'{BASE}/Norder5/Dir{ip // 10000 * 10000}/Npix{ip}_cube.fits'


def spectrum(ra, de):
    url = tile_url(ra, de)
    hdr, off = header(url)
    w = WCS(celestial(hdr))
    x, y = (float(v) for v in w.all_world2pix(ra, de, 0))
    y0, y1 = int(np.floor(y - R_OUT - 1)), int(np.ceil(y + R_OUT + 1))
    if y0 < 0 or y1 >= N or x - R_OUT - 1 < 0 or x + R_OUT + 1 >= N:
        return None, None                      # too close to the tile edge (rare); skip
    nr = y1 - y0 + 1

    def layer(k):
        a = off + 4 * (k * N * N + y0 * N)
        d = np.frombuffer(get(url, (a, a + 4 * nr * N - 1)), dtype='>f4').reshape(nr, N)
        return d
    with ThreadPoolExecutor(12) as ex:
        cube = list(ex.map(layer, range(NL)))
    yy, xx = np.mgrid[y0:y1 + 1, 0:N]
    rr = np.hypot(xx - x, yy - y)
    ap, an = rr < R_AP, (rr > R_IN) & (rr < R_OUT)
    flux = np.array([np.nansum(c[ap] - np.nanmedian(c[an])) if np.isfinite(c[ap]).sum() >= ap.sum() - 2 else np.nan
                     for c in cube])
    return wavelengths(), flux


def wmean(lam, f, lo, hi):
    k = (lam >= lo) & (lam < hi) & np.isfinite(f)
    return np.mean(f[k]) if k.sum() else np.nan


def indices(lam, f):
    return dict(CH4_3p3=wmean(lam, f, 3.20, 3.55) / wmean(lam, f, 3.90, 4.20),
                CH4_H=wmean(lam, f, 1.62, 1.75) / wmean(lam, f, 1.52, 1.60),
                F4=wmean(lam, f, 3.90, 4.20), FJ=wmean(lam, f, 1.20, 1.32))
