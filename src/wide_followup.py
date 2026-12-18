"""Optical / near-IR counterparts for the wide-net shortlist: Legacy Surveys DR10 (g r i z), VHS DR5 (Y J H Ks, south)
and UKIDSS LAS DR11 (Y J H K), each searched at the CatWISE position moved to the survey epoch.

A late-L / T dwarf at 20-60 pc is an i/z dropout (detected in z, faint or absent in g r i), with J-W2 > ~2.
A reddened background star or galaxy is usually detected in g/r or is extended.

  .venv/bin/python src/wide_followup.py results/wide/shortlist.csv results/wide/shortlist_followup.csv
  .venv/bin/python src/wide_followup.py arxiv results/wide/shortlist.csv results/wide/shortlist_arxiv2026.csv
(the second form parses every position in the source files of the 2026 arXiv discovery papers listed in followup.py
and reports any within 30" of a shortlist object, at its CatWISE or J2000 position)
"""
import csv, io, sys, time
import numpy as np, requests

T0 = 2015.40
DATALAB = 'https://datalab.noirlab.edu/tap/sync'
ESO = 'https://archive.eso.org/tap_cat/sync'


def tap(url, q):
    """Rows, or None if the service failed (an error VOTable or no answer), so failures are not read as 'no source'."""
    for i in range(5):
        try:
            t = requests.get(url, params=dict(QUERY=q, FORMAT='csv', REQUEST='doQuery', LANG='ADQL'), timeout=300).text
            if not t.lstrip().startswith('<'):
                return [x for x in csv.DictReader(io.StringIO(t)) if len(x) > 2]
        except requests.RequestException:
            pass
        time.sleep(20 * (i + 1))
    return None


def f(x):
    try:
        v = float(x)
        return v if -50 < v < 50 else np.nan
    except (TypeError, ValueError):
        return np.nan


def main(inp, outp):
    out = []
    for r in csv.DictReader(open(inp)):
        ra0, de0, pa, pd_ = (float(r[k]) for k in ('ra_pm', 'dec_pm', 'pmra', 'pmdec'))
        pos = lambda ep: (ra0 + pa * (ep - T0) / 3600 / np.cos(np.radians(de0)), de0 + pd_ * (ep - T0) / 3600)
        sep = lambda a, d, ep: float(np.hypot((a - pos(ep)[0]) * np.cos(np.radians(de0)), d - pos(ep)[1]) * 3600)
        o = dict(source_name=r['source_name'])
        d = 12 / 3600; dr = d / np.cos(np.radians(de0))
        # Legacy Surveys DR10 (2014-2021; mean epoch ~2017)
        rows = tap(DATALAB, "SELECT ra,dec,type,mag_g,mag_r,mag_i,mag_z,snr_g,snr_r,snr_i,snr_z FROM ls_dr10.tractor "
                            f"WHERE ra BETWEEN {ra0-dr} AND {ra0+dr} AND dec BETWEEN {de0-d} AND {de0+d}")
        if rows is None:
            o['ls_sep'] = 'query failed'
        rows = [x for x in rows or [] if 'ra' in x]
        if rows:
            s, x = min(((sep(float(x['ra']), float(x['dec']), 2017.0), x) for x in rows), key=lambda t: t[0])
            if s < 2.0:
                o.update(ls_sep=round(s, 2), ls_type=x['type'], **{f'ls_{b}': round(f(x[f'mag_{b}']), 2) for b in 'griz'},
                         **{f'ls_snr_{b}': round(f(x[f'snr_{b}']), 1) for b in 'griz'})
            else:
                o['ls_sep'] = f'none<2" (nearest {s:.1f}")'
        elif 'ls_sep' not in o:
            o['ls_sep'] = 'no DR10 source within 12" (or outside DR10)'
        # VHS (south) and UKIDSS LAS
        if de0 < 5:
            rows = tap(ESO, "SELECT RA2000,DEC2000,JMJD,YAPERMAG3,JAPERMAG3,HAPERMAG3,KSAPERMAG3,MERGEDCLASS FROM safcat.VHS_CAT_V3 "
                            f"WHERE CONTAINS(POINT('ICRS',RA2000,DEC2000),CIRCLE('ICRS',{ra0},{de0},{12/3600}))=1")
            best = None
            if rows is None:
                o['vhs_sep'] = 'query failed'
            for x in rows or []:
                if 'RA2000' not in x:
                    continue
                mjd = float(x['JMJD']) if x['JMJD'] else 57000.0
                ep = 2000 + (mjd - 51544.5) / 365.25
                s = sep(float(x['RA2000']), float(x['DEC2000']), ep)
                if best is None or s < best[0]:
                    best = (s, x)
            if best and best[0] < 2.0:
                s, x = best
                o.update(vhs_sep=round(s, 2), vhs_Y=round(f(x['YAPERMAG3']), 2), vhs_J=round(f(x['JAPERMAG3']), 2),
                         vhs_H=round(f(x['HAPERMAG3']), 2), vhs_Ks=round(f(x['KSAPERMAG3']), 2), vhs_cls=x['MERGEDCLASS'])
        rows = tap(DATALAB, "SELECT ra,dec,epoch,yapermag3,j_1apermag3,hapermag3,kapermag3,mergedclass FROM "
                            f"ukidss_dr11plus.lassource WHERE ra BETWEEN {ra0-dr} AND {ra0+dr} AND dec BETWEEN {de0-d} AND {de0+d}")
        if rows is None:
            o['ukidss_sep'] = 'query failed'
        rows = [x for x in rows or [] if 'ra' in x]
        if rows:
            s, x = min(((sep(float(x['ra']), float(x['dec']), f(x['epoch']) if x['epoch'] else 2008.0), x) for x in rows),
                       key=lambda t: t[0])
            if s < 2.0:
                o.update(ukidss_sep=round(s, 2), uk_Y=round(f(x['yapermag3']), 2), uk_J=round(f(x['j_1apermag3']), 2),
                         uk_H=round(f(x['hapermag3']), 2), uk_K=round(f(x['kapermag3']), 2), uk_cls=x['mergedclass'])
        w2 = float(r['w2mpro_pm'])
        J = o.get('vhs_J', o.get('uk_J', np.nan))
        o['J_minus_W2'] = round(J - w2, 2) if J == J else ''
        out.append(o); print(o, flush=True)
    keys = []
    for o in out:
        keys += [k for k in o if k not in keys]
    with open(outp, 'w', newline='') as fh:
        w = csv.DictWriter(fh, keys); w.writeheader(); w.writerows(out)


def arxiv(inp, outp):
    import gzip, os, tarfile
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import followup   # read-only use of its arXiv list and coordinate parser
    rows = list(csv.DictReader(open(inp)))
    pts = []
    for r in rows:
        ra, de, pa, pd_ = (float(r[k]) for k in ('ra_pm', 'dec_pm', 'pmra', 'pmdec'))
        pts.append((r['source_name'], ra, de))
        pts.append((r['source_name'], ra - pa * 15.4 / 3600 / np.cos(np.radians(de)), de - pd_ * 15.4 / 3600))
    out = []
    for aid in followup.ARXIV + ['2607.26332']:
        b = requests.get(f'https://arxiv.org/e-print/{aid}', timeout=300).content
        texts = []
        try:
            with tarfile.open(fileobj=io.BytesIO(b)) as t:
                for m in t.getmembers():
                    if m.isfile() and os.path.splitext(m.name)[1].lower() in ('.tex', '.txt', '.mrt', '.csv', '.dat', '.tsv', '') \
                            and m.size < 60e6:
                        texts.append(t.extractfile(m).read().decode('utf-8', 'ignore'))
        except tarfile.ReadError:
            try:
                b = gzip.decompress(b)
            except OSError:
                pass
            texts.append(b.decode('utf-8', 'ignore'))
        co = np.concatenate([followup.coords(t) for t in texts]) if texts else np.zeros((0, 2))
        hits = {}
        for n, ra, de in pts:
            if len(co):
                s_ = followup.sep(co[:, 0], co[:, 1], ra, de).min()
                if s_ < 30:
                    hits[n] = min(hits.get(n, 99), round(float(s_), 1))
        out.append(dict(arxiv_id=aid, n_positions_parsed=len(co), matches='; '.join(f'{k} @{v}"' for k, v in hits.items())))
        print(out[-1], flush=True)
        time.sleep(3)
    with open(outp, 'w', newline='') as fh:
        w = csv.DictWriter(fh, list(out[0])); w.writeheader(); w.writerows(out)


if __name__ == '__main__':
    arxiv(sys.argv[2], sys.argv[3]) if sys.argv[1] == 'arxiv' else main(sys.argv[1], sys.argv[2])
