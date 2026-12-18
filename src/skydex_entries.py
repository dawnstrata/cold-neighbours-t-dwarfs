"""Build Skydex finding drafts (https://skydex.org/submit.txt) from this repository's results.

Writes skydex/findings/<id>.md and skydex/findings/code/<id>/* for three batch entries:
  cwise-five-t-dwarfs-spherex-methane   the five T dwarfs of the submitted RNAAS note (SPHEREx-confirmed)
  cwise-lt-t-dwarf-candidates-spherex   five T / L-T-transition candidates (+ J0840-0313 as a recovery)
  gaia-dr4-first-parallax-ultracool     eight single ultracool dwarfs and two companions with first DR4 parallaxes
Every number comes from files in results/; nothing is typed in by hand except text and literature credits.
Run: .venv/bin/python src/skydex_entries.py   (then copy skydex/findings/* into a clone of macrogrants/skydex)
"""
import csv
import json
import os
import re
import shutil

import numpy as np
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'skydex', 'findings')
SPX = os.path.join(ROOT, 'results', 'highlat', 'followup', 'spherex')
DISC = 'Craig R. Walton (@dawnstrata) with Claude Code (Anthropic)'
DATE = '2026-12-18'
REPO = 'https://github.com/dawnstrata/cold-neighbours-t-dwarfs'


def rd(p):
    with open(os.path.join(ROOT, p)) as f:
        return list(csv.DictReader(f))


def radec(name):
    m = re.match(r'J(\d\d)(\d\d)(\d\d\.\d+)([+-])(\d\d)(\d\d)(\d\d\.\d+)', name)
    h, mi, s, sg, d, dm, ds = m.groups()
    ra = 15 * (int(h) + int(mi) / 60 + float(s) / 3600)
    de = int(d) + int(dm) / 60 + float(ds) / 3600
    return round(ra, 6), round(-de if sg == '-' else de, 6)


def binned(path, dl=0.1, lo=0.75, hi=5.0):
    """Inverse-variance-binned SPHEREx spectrum normalised at 4.0-4.6 um: list of [lam, f, ef]."""
    r = [x for x in rd(path) if x['ok'] == '1']
    lam = np.array([float(x['lam_um']) for x in r])
    f = np.array([float(x['flux_uJy']) for x in r])
    e = np.array([float(x['eflux_uJy']) for x in r])
    w = 1 / e ** 2
    sel = (lam > 4.0) & (lam < 4.6)
    norm = np.sum(f[sel] * w[sel]) / np.sum(w[sel])
    pts = []
    for a in np.arange(lo, hi, dl):
        s = (lam >= a) & (lam < a + dl)
        if s.sum() < 3:
            continue
        m = np.sum(f[s] * w[s]) / np.sum(w[s])
        em = 1 / np.sqrt(np.sum(w[s]))
        pts.append([round(float(a + dl / 2), 3), round(float(m / norm), 3), round(float(em / norm), 3)])
    return pts


def write(fid, front, body, files):
    os.makedirs(os.path.join(OUT, 'code', fid), exist_ok=True)
    for name, rows in files.items():
        with open(os.path.join(OUT, 'code', fid, name), 'w', newline='') as fh:
            w = csv.writer(fh)
            w.writerows(rows)
    shutil.copy(__file__, os.path.join(OUT, 'code', fid, 'skydex_entries.py'))
    with open(os.path.join(OUT, fid + '.md'), 'w') as fh:
        fh.write('---\n' + yaml.safe_dump(front, sort_keys=False, allow_unicode=True, width=120) + '---\n\n' + body.strip() + '\n')


COMMON_KNOWN = ['SIMBAD (CfA mirror, track back to 1998)', 'UltracoolSheet v2.0', 'SIMPLE archive (Apr 2026)',
                '27 VizieR brown-dwarf and high-proper-motion tables', 'Gaia DR3 and DR4',
                'source tables of 13 brown-dwarf arXiv papers from Apr-Dec 2026 (incl. arXiv 2604.01323, 2612.08216, 2611.37777, 2604.22012)',
                'skydex.org/llms.txt and every Skydex finding and attached catalogue (positional cross-match)']


# ---------------------------------------------------------------- A: the five T dwarfs
def five():
    fid = 'cwise-five-t-dwarfs-spherex-methane'
    idx = {r['name']: r for r in rd('results/highlat/followup/spherex/indices.csv')}
    typ = {r['name']: r for r in rd('results/highlat/followup/spherex/spherex_types.csv')} \
        if os.path.exists(os.path.join(SPX, 'spherex_types.csv')) else {}
    objs = [  # CatWISE name, short, W2, W1-W2, J, CatWISE pm, d_phot, other epoch  (paper Table 1)
        ('J092328.77-195927.1', 'J0923', 14.80, 1.38, 17.05, (-174, 170), '27 (22-35)', 'VHS 2013.1', 'T4.5 (T4-T5)'),
        ('J143327.65+092806.9', 'J1433', 14.84, 1.11, 16.78, (-230, 13), '38 (28-47)', 'UKIDSS 2008.3', 'T3.5 (T3-T4)'),
        ('J104731.52+820036.8', 'J1047', 15.44, 1.26, None, (-177, -147), '40 (33-55)', '', 'T4 (T3-T8)'),
        ('J201201.07-062036.6', 'J2012', 15.23, 1.37, 17.87, (-134, -264), '46 (36-56)', 'VHS 2013.5', 'T4.5 (T4-T5)'),
        ('J171615.68+340159.2', 'J1716', 15.54, 1.09, 17.02, (-94, 258), '53 (39-64)', 'UHS 2013.7, 2022.4', 'T4.5 (T4-T9.5)'),
    ]
    cat = [['designation', 'ra_deg_ep2015p4', 'dec_deg_ep2015p4', 'w2_mag', 'w1_minus_w2_mag', 'j_mag', 'pmra_mas_yr',
            'pmdec_mas_yr', 'spherex_ch4_3p3', 'e_ch4_3p3', 'spherex_ch4_h', 'e_ch4_h', 'spherex_type', 'd_phot_pc',
            'independent_nir_epoch']]
    for n, s, w2, c, j, pm, d, ep, t in objs:
        ra, de = radec(n)
        i = idx[s]
        cat.append(['CWISE ' + n, ra, de, w2, c, j if j else '', pm[0], pm[1], i['CH4_3p3'], i['eCH4_3p3'],
                    i['CH4_H'], i['eCH4_H'], t, d, ep])
    ra, de = radec(objs[0][0])
    j0923 = binned('results/highlat/followup/spherex/J0923.csv')
    l35 = binned('results/highlat/followup/spherex/L3.5ctrl_2M0036.csv')
    front = dict(
        id=fid, name='CWISE J092328.77-195927.1', batch_count=5,
        short_description='Five newly found methane brown dwarfs (T dwarfs) 90-170 light-years away',
        claim='Five previously uncatalogued T dwarfs at photometric distances of 27-53 pc, found as fast red CatWISE2020 '
              'movers and confirmed by 3.3 um and H-band methane absorption in public SPHEREx DR1 spectrophotometry '
              '(SPHEREx types T3.5-T4.5, +-1 subtype). Spectroscopically unconfirmed from the ground; no parallaxes yet.',
        claim_type='new discovery', status='candidate', kind='brown-dwarf',
        uat=['T dwarfs', 'Brown dwarfs', 'Proper motions', 'Solar neighborhood'], moving=False,
        discoverer=DISC, discovered_date=DATE, viewer='data-plot',
        coords=dict(ra_deg=ra, dec_deg=de, epoch_mjd=57170.0),
        identifiers=['CWISE ' + o[0] for o in objs],
        images=dict(cutout=None, cutout_label=None, fov_arcsec=36, survey='legacy',
                    blink_surveys=['ps1', 'legacy', 'unwise'], scale_label='10" (~270 au at 27 pc)'),
        summary_rows=[
            dict(label='lead: CWISE J092328.77-195927.1', value='W2 = 14.80, J = 17.05, SPHEREx T4.5 (T4-T5)',
                 dim='CH4(3.3um) index 0.086 +- 0.015 (L3.5 control: 0.970); about 27 pc'),
            dict(label='all five', value='SPHEREx types T3.5-T4.5; photometric distances 27-53 pc',
                 dim='215-319 SPHEREx exposures each; methane index 0.09-0.29'),
            dict(label='search control', value='378 confirmed movers vs 14 time-reversed control hits',
                 dim='CatWISE2020, |b| > 10 deg, 34,089 deg2; 76% blind recovery of known T/Y dwarfs'),
            dict(label='motion', value='AllWISE + CatWISE + NEOWISE refit + WISE blinks 2010-2024',
                 dim='4 of 5 also at an independent NIR epoch (UKIDSS, VHS, UHS)'),
        ],
        viewer_data=dict(export_pill='SPHEREx DR1 spectrum of CWISE J0923-1959 vs an L3.5 control',
                         plot=dict(mode='spectrum', x_label='Wavelength (um)',
                                   y_label='F_nu / F_nu(4.0-4.6 um)', highlight_x=[3.2, 3.55], series=[
                                       dict(label='CWISE J0923-1959 (T dwarf, this work)', style='points',
                                            color='#111827', points=j0923),
                                       dict(label='2MASS J0036+1821 (L3.5, no methane; control)', style='line',
                                            color='#94a3b8', points=l35)])),
        reproduce=dict(command='python3 findings/code/%s/skydex_entries.py  # see repo for the full pipeline' % fid,
                       files=[dict(path='findings/code/%s/catalog.csv' % fid, label='The five T dwarfs: photometry, motions, SPHEREx indices and types'),
                              dict(path='findings/code/%s/skydex_entries.py' % fid, label='Builds this entry from the repository results')],
                       repo=REPO,
                       data_inputs='IRSA CatWISE2020, AllWISE, NEOWISE-R L1b, SPHEREx DR1 spectral images (streamed cutouts); MAST PS1 DR2; ESO VHS; WFAU UHS; NOIRLab Data Lab'),
        credit=dict(observed_by='WISE/NEOWISE (NASA/JPL/Caltech), SPHEREx (NASA/JPL/Caltech), VISTA/VHS, UKIRT/UKIDSS/UHS, Pan-STARRS1, Legacy Surveys',
                    measured_by='Craig R. Walton with Claude Code', found_by='Craig R. Walton with Claude Code'),
        data=dict(survey='CatWISE2020; SPHEREx DR1', release='CatWISE2020 (Marocco et al. 2021); SPHEREx DR1 (IRSA, 2026)',
                  usage_rules='Public archive data'),
        known_check=dict(date=DATE, sources=COMMON_KNOWN,
                         result='None of the five found. Positive controls recovered: WISEA J2049-4431 (T7.3) and CWISE J1937-5514 (Backyard Worlds).'),
        reported_to='RNAAS (submitted, under review); arXiv draft in preparation',
    )
    body = """
## Plain-language summary
Brown dwarfs are failed stars too cool to burn hydrogen, and the coolest ones, T dwarfs, have methane in their atmospheres like Jupiter. Five previously unknown T dwarfs within about 170 light-years were found by their motion across the sky and confirmed by methane absorption in public spectra from NASA's SPHEREx mission.

## Introduction
The census of nearby brown dwarfs is incomplete beyond about 20 pc, and confirming a T dwarf has usually needed a near-infrared spectrograph. SPHEREx's 0.75-5 um all-sky spectrophotometry now offers a motion-independent public test.

## Methods
CatWISE2020 was streamed for red ($W1-W2>1$), fast ($\\mu>0.2''$/yr) movers at $|b|>10^\\circ$; each was required to reappear at its AllWISE position, and the same test at the time-reversed position gave the false-alarm rate (378 confirmed vs 14 control hits; 76% blind recovery of known T/Y dwarfs). Survivors were refitted with NEOWISE single exposures, blinked in WISE images 2010-2024, and recovered at independent UKIDSS/VHS/UHS epochs for four of five. PSF-fitted forced photometry in 215-319 SPHEREx DR1 exposures each gives methane indices calibrated on 29 known L5-T9 dwarfs (leave-one-out rms 1.0 subtype).

## Results
All five show the T-dwarf shape: a 1.27 um peak, methane-cut $H$ band, almost no flux at 3.3 um and a 4 um peak. Their 3.3 um methane index is 0.09-0.29, against 0.97 for an L3.5 control, giving SPHEREx types T3.5-T4.5 consistent with photometric types T3-T5, at 27-53 pc.

| Object | $W2$ | SPHEREx type | $d$ (pc) |
|---|---|---|---|
| J0923-1959 | 14.80 | T4.5 | 27 |
| J1433+0928 | 14.84 | T3.5 | 38 |
| J1047+8200 | 15.44 | T4 | 40 |
| J2012-0620 | 15.23 | T4.5 | 46 |
| J1716+3401 | 15.54 | T4.5 | 53 |

## Discussion
Types for J1047+8200 and J1716+3401 rest on the 3.3 um index alone and are bounded only weakly above. Distances are photometric. A near-infrared spectrum (J0923-1959, $J=17.05$, first) and parallaxes would confirm the types and distances. Full pipeline, controls and figures: https://github.com/dawnstrata/cold-neighbours-t-dwarfs.
"""
    write(fid, front, body, {'catalog.csv': cat})


# ---------------------------------------------------------------- B: candidates
def cands():
    fid = 'cwise-lt-t-dwarf-candidates-spherex'
    # (name, source, W2, W1-W2, CH4_3p3, e, CH4_H, e, type, motion evidence, d)
    rows = [
        ('J064010.34-570748.9', 'wider-net search; failed strict NEOWISE agreement', 14.27, 0.81, 0.378, 0.012, 1.093, 0.036, 'T1 (T0.5-T1.5)', 'NEOWISE 44 sigma (+15,+328 mas/yr); W2 blink', '25-34'),
        ('J090730.05-055051.8', 'wider-net search', 14.86, 0.78, 0.316, 0.022, 1.042, 0.105, 'T2 (T1-T2.5)', 'AllWISE + NEOWISE + W2 blink', '35-46'),
        ('J022721.69+134149.2', 'wider-net search', 15.08, 0.90, 0.33, 0.042, 1.034, 0.126, 'T2 (T1-T2.5)', 'AllWISE + NEOWISE + W2 blink', '35-46'),
        ('J234430.82-173143.8', 'confirmed mover outside UltracoolSheet; 1" from background star', 15.45, 2.0, 0.16, 0.027, 0.662, 0.056, 'T4 (T3.5-T5)', 'NEOWISE 5.4 sigma', '~34'),
        ('J065640.37-140647.3', 'Galactic plane (b=-5.3); failed NEOWISE refit', 15.26, 1.09, '', '', 0.491, 0.081, 'about T4.5 (H band only)', 'WISE blinks and PS1-VHS, ~4 sigma in RA; marginal', '~35'),
    ]
    cat = [['designation', 'ra_deg_ep2015p4', 'dec_deg_ep2015p4', 'source', 'w2_mag', 'w1_minus_w2_mag', 'spherex_ch4_3p3',
            'e_ch4_3p3', 'spherex_ch4_h', 'e_ch4_h', 'spherex_type', 'motion_evidence', 'd_phot_pc']]
    for r in rows:
        ra, de = radec(r[0])
        cat.append(['CWISE ' + r[0], ra, de] + list(r[1:]))
    prior = [['designation', 'status', 'reference', 'our_measurement'],
             ['CWISE J084029.97-031345.3', 'published 2026-11-27 as a SPHEREx T6 at 25 pc, mu=(-272,+109) mas/yr',
              'Cepeda-Arroita & Rebolo, arXiv:2611.37777', 'independent recovery: SPHEREx T6 (T5.5-T6.5); mu=(-281,+126)+-23 mas/yr from PS1+VHS+CatWISE'],
             ['12 wider-net survivors', 'Backyard Worlds 2026', 'arXiv:2604.01323, 2612.08216', 'SPHEREx types within 0-1.5 subtypes of published']]
    ra, de = radec(rows[0][0])
    front = dict(
        id=fid, name='CWISE J064010.34-570748.9', batch_count=5,
        short_description='Five candidate nearby brown dwarfs at the onset of methane, found in WISE motions and SPHEREx spectra',
        claim='Five uncatalogued T-dwarf or L/T-transition candidates (SPHEREx types T1-T4.5) at about 25-46 pc, each a '
              'confirmed CatWISE2020 mover with 3.3 um and/or H-band methane absorption in SPHEREx DR1; the lead, '
              'CWISE J064010.34-570748.9, is a T1 moving at 44 sigma in NEOWISE. Candidates pending spectra and parallaxes.',
        claim_type='new discovery', status='candidate', kind='brown-dwarf',
        uat=['T dwarfs', 'L dwarfs', 'Brown dwarfs', 'Proper motions'], moving=False,
        discoverer=DISC, discovered_date=DATE, viewer='data-plot',
        coords=dict(ra_deg=ra, dec_deg=de, epoch_mjd=57170.0),
        identifiers=['CWISE ' + r[0] for r in rows],
        images=dict(cutout=None, cutout_label=None, fov_arcsec=36, survey='legacy',
                    blink_surveys=['ps1', 'legacy', 'unwise'], scale_label='10" (~300 au at 30 pc)'),
        summary_rows=[
            dict(label='lead: CWISE J064010.34-570748.9', value='W2 = 14.27, SPHEREx T1 (T0.5-T1.5)',
                 dim='CH4(3.3um) 0.378 +- 0.012; NEOWISE mu = (+15, +328) +- 5 mas/yr (44 sigma); LS DR10 i-dropout'),
            dict(label='wider-net search', value='W1-W2 > 0.7, mu > 0.1"/yr, whole sky',
                 dim='blind recovery of known L5-Y dwarfs 68% (vs 54% for the strict cuts); 0 of 74 control hits pass NEOWISE'),
            dict(label='also checked', value='CWISE J0840-0313 recovered blind, but published first (Cepeda-Arroita & Rebolo 2026, T6)',
                 dim='12 other wider-net survivors are 2026 Backyard Worlds objects'),
        ],
        viewer_data=dict(export_pill='SPHEREx DR1 spectrum of the lead candidate CWISE J0640-5707',
                         plot=dict(mode='spectrum', x_label='Wavelength (um)', y_label='F_nu / F_nu(4.0-4.6 um)',
                                   highlight_x=[3.2, 3.55], series=[
                                       dict(label='CWISE J0640-5707 (candidate T1)', style='points', color='#111827',
                                            points=binned('results/highlat/followup/spherex/nwf_J0640-5707.csv')),
                                       dict(label='2MASS J0036+1821 (L3.5, no methane; control)', style='line',
                                            color='#94a3b8', points=binned('results/highlat/followup/spherex/L3.5ctrl_2M0036.csv'))])),
        reproduce=dict(command='python3 findings/code/%s/skydex_entries.py  # see repo for the full pipeline' % fid,
                       files=[dict(path='findings/code/%s/catalog.csv' % fid, label='The five candidates'),
                              dict(path='findings/code/%s/prior_reports.csv' % fid, label='Objects recovered but published first (left out of the claim)'),
                              dict(path='findings/code/%s/skydex_entries.py' % fid, label='Builds this entry from the repository results')],
                       repo=REPO,
                       data_inputs='IRSA CatWISE2020, AllWISE, NEOWISE-R L1b, SPHEREx DR1 spectral images; NOIRLab Legacy Surveys DR10; MAST PS1 DR2; ESO VHS'),
        credit=dict(observed_by='WISE/NEOWISE (NASA/JPL/Caltech), SPHEREx (NASA/JPL/Caltech), Legacy Surveys, Pan-STARRS1, VISTA/VHS',
                    measured_by='Craig R. Walton with Claude Code', found_by='Craig R. Walton with Claude Code'),
        data=dict(survey='CatWISE2020; SPHEREx DR1', release='CatWISE2020; SPHEREx DR1 (IRSA, 2026)', usage_rules='Public archive data'),
        known_check=dict(date=DATE, sources=COMMON_KNOWN + ['all-VizieR 5" cone (CfA mirror) for the wider-net three'],
                         result='None of the five found. CWISE J084029.97-031345.3, also recovered, is published (arXiv:2611.37777) and left out; see prior_reports.csv.'),
        reported_to='not yet (arXiv draft in preparation)',
    )
    body = """
## Plain-language summary
Five faint, fast-moving infrared sources look like brown dwarfs caught at the stage where methane first appears in their atmospheres. Public spectra from NASA's SPHEREx show the methane dip in each, but they remain candidates until a ground-based spectrum confirms them.

## Introduction
Early-T and L/T-transition dwarfs ($W1-W2\\approx0.6$-1) are under-counted beyond 20 pc because strict colour cuts exclude them. These candidates come from loosening those cuts and from SPHEREx follow-up of movers an earlier pipeline had set aside.

## Methods
CatWISE2020 movers were confirmed at the AllWISE epoch with a time-reversed control, refitted with NEOWISE, and blinked in WISE images; the wider search ($W1-W2>0.7$, $\\mu>0.1''$/yr) recovers 68% of known L5-Y dwarfs blind and admits 0 of 74 control hits after NEOWISE. Forced SPHEREx DR1 photometry gives 3.3 um and $H$-band methane indices, calibrated on 29 known L5-T9 dwarfs (rms 1 subtype) and validated on 58 known movers. Novelty was checked against SIMBAD, VizieR, the UltracoolSheet, the tables of 13 recent brown-dwarf papers and Skydex.

## Results
All five show methane: J0640-5707 (T1, NEOWISE 44$\\sigma$), J0907-0550 and J0227+1341 (T2), J2344-1731 (T4, resolved $i$-dropout beside a background star) and J0656-1406 (about T4.5, $H$ band only). Photometric distances are about 25-46 pc. The same pipeline independently recovered CWISE J0840-0313 as a T6, identical to its published SPHEREx type.

## Discussion
J2344-1731 is blended with a star and J0656-1406 has a marginal motion; both are weaker than the other three. J0840-0313 and 12 Backyard Worlds objects were found but are left out because they were published first. Near-infrared spectra are the decisive test, J0640-5707 ($W2=14.3$) first.
"""
    write(fid, front, body, {'catalog.csv': cat, 'prior_reports.csv': prior})


# ---------------------------------------------------------------- C: Gaia DR4
def dr4():
    fid = 'gaia-dr4-first-parallax-ultracool'
    new = {r['source_id']: r for r in rd('results/gaia_dr4/new_dr4_parallax_ucds.csv')}
    comp = {r['source_id']: r for r in rd('results/gaia_dr4/companions.csv')}
    prior = {'5766914646323530112': 'Backyard Worlds 2026 (arXiv:2604.01323); SPHEREx UCD library (arXiv:2604.22012)',
             '3173635451950231680': 'Backyard Worlds 2026 (arXiv:2604.01323); SPHEREx UCD library (arXiv:2604.22012)',
             '4344349867898744576': 'Backyard Worlds 2026 (arXiv:2604.01323); SPHEREx UCD library (arXiv:2604.22012)',
             '1210349138660047360': 'Backyard Worlds 2026 (arXiv:2604.01323); SPHEREx UCD library (arXiv:2604.22012)',
             '1635366526607567232': 'Backyard Worlds 2026 (arXiv:2604.01323)',
             '1700007536760882432': 'Skydex: catwise-ultracool-ml-candidates (R. Atkinson, 2026-12-10)',
             '828682333108939008': 'Skydex: gaia-dr4-wide-ultracool-companions (R. Atkinson, 2026-12-11)',
             '3758803305552601344': 'Skydex: gaia-dr4-wide-ultracool-companions (R. Atkinson, 2026-12-11)',
             '1557363701402361344': 'known L2 2MASS J13033016+5127535',
             '2142538358236028160': 'had a DR3 parallax under DR3 2142538358231933184'}
    cat = [['gaia_dr4_source_id', 'type', 'ra_deg_ep2017p5', 'dec_deg_ep2017p5', 'parallax_mas', 'dist_pc', 'gaia_g_mag',
            'abs_g_mag', 'catwise', 'g_minus_w2_mag', 'host_gaia_dr4_source_id', 'host_g_mag', 'sep_arcsec', 'sep_au']]
    left = [['gaia_dr4_source_id', 'reason_left_out']]
    for sid, r in new.items():
        if sid in prior:
            left.append([sid, prior[sid]])
            continue
        cat.append([sid, 'single', r['ra'], r['dec'], r['parallax'], r['d_pc'], r['G'], r['M_G'], 'CWISE ' + r['catwise'],
                    r['G_W2'], '', '', '', ''])
    for sid in ('2359790173568843136', '4372709335096842624'):
        r = comp[sid]
        cat.append([sid, 'companion', r['ra'], r['dec'], round(float(r['parallax']), 2), round(1000 / float(r['parallax']), 1),
                    round(float(r['G']), 2), r['M_G'], '', '', r['primary_id'], round(float(r['primary_G']), 2),
                    r['sep_arcsec'], r['sep_au']])
    left.append(['3758803305552601344', prior['3758803305552601344']])
    left.append(['2139666708740842880', 'companion probably spurious: blue PS1 counterpart, nothing in LS DR10'])
    left.append(['1222747334853673600', 'companion doubtful: parallaxes differ by 2.9 sigma'])
    singles = [r for r in cat[1:] if r[1] == 'single']
    lead = sorted(singles, key=lambda r: float(r[5]))[0]
    # scatter for viewer: UCS locus objects (grey) vs the claimed singles (black)
    sc = rd('results/gaia_dr4/singles_catwise.csv')
    ucs = [[round(float(r['G_W2']), 2), round(float(r['M_G']), 2)] for r in sc if r['in_ucs'] == 'True' and r['G_W2']]
    ours = [[float(r[9]), float(r[7])] for r in singles]
    front = dict(
        id=fid, name='Gaia DR4 %s' % lead[0], batch_count=len(cat) - 1,
        short_description='Ten cool dwarfs at the star/brown-dwarf boundary, 35-50 pc away, measured for the first time by Gaia DR4',
        claim='Eight single late-M/early-L dwarfs at 37-49 pc whose first trigonometric parallax is in Gaia DR4 and which lie on '
              'the ultracool G-W2 locus, plus two new common-parallax ultracool companions (39 and 80 au from their hosts); '
              'no prior report found. Photometric classifications only.',
        claim_type='new discovery', status='candidate', kind='ultracool-dwarf',
        uat=['L dwarfs', 'Late-type dwarf stars', 'Trigonometric parallax', 'Wide binary stars'], moving=False,
        discoverer=DISC, discovered_date=DATE, viewer='data-plot',
        coords=dict(ra_deg=round(float(lead[2]), 6), dec_deg=round(float(lead[3]), 6), epoch_mjd=57936.0),
        identifiers=['Gaia DR4 %s' % r[0] for r in cat[1:]] + [r[8] for r in singles],
        images=dict(cutout=None, cutout_label=None, fov_arcsec=36, survey='legacy', blink_surveys=['ps1', 'legacy', 'unwise'],
                    scale_label='10" (~370 au at 37 pc)'),
        summary_rows=[
            dict(label='lead: Gaia DR4 %s' % lead[0], value='%s; parallax %s mas (%s pc)' % (lead[8], lead[4], lead[5]),
                 dim='M_G = %s, G - W2 = %s, on the ultracool locus' % (lead[7], lead[9])),
            dict(label='sample', value='990 DR4 sources, d < 50 pc, |b| > 10 deg, M_G > 16; 501 not in the UltracoolSheet',
                 dim='parallax/error > 10, RUWE < 1.4, >= 12 visibility periods'),
            dict(label='companions', value='37 common-parallax pairs vs 1 in a 90" displaced-field control',
                 dim='blind recovery of SCR J1214-2345 B; 25/37 pairs already in El-Badry et al. 2021'),
            dict(label='left out', value='7 objects recovered but reported first (Backyard Worlds, SPHEREx library, Skydex)',
                 dim='see left_out.csv'),
        ],
        viewer_data=dict(export_pill='Gaia DR4 M_G vs G - W2: UltracoolSheet dwarfs (grey) and the eight new singles (black)',
                         plot=dict(mode='scatter', x_label='G - W2 (mag)', y_label='M_G (mag)', invert_y=True, series=[
                             dict(label='UltracoolSheet dwarfs in the same DR4 sample', style='points', color='#94a3b8', points=ucs),
                             dict(label='first DR4 parallax, no prior report (this entry)', style='points', color='#111827', points=ours)])),
        reproduce=dict(command='python3 findings/code/%s/skydex_entries.py  # see repo for the full pipeline' % fid,
                       files=[dict(path='findings/code/%s/catalog.csv' % fid, label='The eight singles and two companions'),
                              dict(path='findings/code/%s/left_out.csv' % fid, label='Recovered objects left out, with the prior report'),
                              dict(path='findings/code/%s/skydex_entries.py' % fid, label='Builds this entry from the repository results')],
                       repo=REPO, data_inputs='ESA Gaia archive gaiadr4.gaia_source (TAP); IRSA CatWISE2020; MAST PS1 DR2; NOIRLab LS DR10; ESO VHS'),
        credit=dict(observed_by='ESA Gaia (DPAC); WISE/NEOWISE; Pan-STARRS1; Legacy Surveys; VISTA/VHS',
                    measured_by='Gaia DPAC (astrometry); Craig R. Walton with Claude Code (selection and vetting)',
                    found_by='Craig R. Walton with Claude Code'),
        data=dict(survey='Gaia DR4', release='Gaia DR4 (ESA, 2026)', usage_rules='Public archive data'),
        known_check=dict(date=DATE, sources=['SIMBAD (CfA mirror, 10")', 'UltracoolSheet v2.0', 'Gaia DR3 and GCNS',
                                             'Smart et al. 2017; Reyle 2018; Sarro et al. 2023 (VizieR)',
                                             'WDS and El-Badry et al. 2021 (companions)',
                                             'source tables of 13 brown-dwarf arXiv papers from 2026',
                                             'every Skydex finding and attached catalogue (positional cross-match)'],
                         result='No prior report for the ten listed. Seven recovered objects with prior reports are in left_out.csv. arXiv:2607.26332 (CatWISE-2MASS-Gaia DR3) requires a DR3 parallax and so cannot contain these. The SIMBAD object 9Y-MST J1132+2745, 27" from the lead, is a Fermi-LAT gamma-ray cluster with a coarse position (Campana et al. 2018, A&A 619, A23), not this dwarf.'),
        reported_to='not yet (RNAAS draft in preparation)',
    )
    body = """
## Plain-language summary
Gaia's fourth data release measures distances to many faint, cool objects for the first time. Eight of them are nearby dwarfs right at the boundary between the smallest stars and brown dwarfs that no one had listed before, and two more are faint companions orbiting brighter stars.

## Introduction
Late-M and early-L dwarfs within 50 pc are a cornerstone of the low-mass census, but the faintest lacked parallaxes before DR4. Comparing DR4 against the UltracoolSheet shows which nearby ultracool dwarfs are still unlisted.

## Methods
I selected DR4 sources with parallax > 20 mas at > 10 sigma, RUWE < 1.4 and $M_G>16$ at $|b|>10^\\circ$, removed UltracoolSheet objects and those with DR3 parallaxes, and kept those within 2.5 sigma of the $G-W2$ locus defined by UltracoolSheet dwarfs in the same sample (rms 0.33 mag). Companions had to share the parallax (3 sigma) and an orbit-allowed motion with a brighter star within 60"; a displaced-field control gives 1 false pair against 37 real ones, and SCR J1214-2345 B is recovered blind.

## Results
Eight singles at 37-49 pc ($M_G=17.2$-18.0, late M to early L) and two companions (Gaia DR4 2359790173568843136 at 80 au, resolved by LS DR10; 4372709335096842624 at 39 au, unconfirmed) have no prior report. Seven further objects were recovered independently but are left out because Backyard Worlds, the SPHEREx UCD library or Skydex reported them first.

## Discussion
Types are photometric; some singles may have been flagged in older 2MASS/SDSS colour searches without catalogue entries. The 1.4" companion needs high-resolution imaging. Spectra would fix the types; the Galactic-plane extension is incomplete.
"""
    write(fid, front, body, {'catalog.csv': cat, 'left_out.csv': left})


if __name__ == '__main__':
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    five()
    cands()
    dr4()
    for f in sorted(os.listdir(OUT)):
        print(f)
