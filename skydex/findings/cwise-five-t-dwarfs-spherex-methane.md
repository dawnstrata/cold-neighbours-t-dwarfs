---
id: cwise-five-t-dwarfs-spherex-methane
name: CWISE J092328.77-195927.1
batch_count: 5
short_description: Five newly found methane brown dwarfs (T dwarfs) 90-170 light-years away
claim: Five previously uncatalogued T dwarfs at photometric distances of 27-53 pc, found as fast red CatWISE2020 movers and
  confirmed by 3.3 um and H-band methane absorption in public SPHEREx DR1 spectrophotometry (SPHEREx types T3.5-T4.5, +-1
  subtype). Spectroscopically unconfirmed from the ground; no parallaxes yet.
claim_type: new discovery
status: candidate
kind: brown-dwarf
uat:
- T dwarfs
- Brown dwarfs
- Proper motions
- Solar neighborhood
moving: false
discoverer: Craig R. Walton (@dawnstrata) with Claude Code (Anthropic)
discovered_date: '2026-12-18'
viewer: data-plot
coords:
  ra_deg: 140.869875
  dec_deg: -19.990861
  epoch_mjd: 57170.0
identifiers:
- CWISE J092328.77-195927.1
- CWISE J143327.65+092806.9
- CWISE J104731.52+820036.8
- CWISE J201201.07-062036.6
- CWISE J171615.68+340159.2
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: legacy
  blink_surveys:
  - ps1
  - legacy
  - unwise
  scale_label: 10" (~270 au at 27 pc)
summary_rows:
- label: 'lead: CWISE J092328.77-195927.1'
  value: W2 = 14.80, J = 17.05, SPHEREx T4.5 (T4-T5)
  dim: 'CH4(3.3um) index 0.086 +- 0.015 (L3.5 control: 0.970); about 27 pc'
- label: all five
  value: SPHEREx types T3.5-T4.5; photometric distances 27-53 pc
  dim: 215-319 SPHEREx exposures each; methane index 0.09-0.29
- label: search control
  value: 378 confirmed movers vs 14 time-reversed control hits
  dim: CatWISE2020, |b| > 10 deg, 34,089 deg2; 76% blind recovery of known T/Y dwarfs
- label: motion
  value: AllWISE + CatWISE + NEOWISE refit + WISE blinks 2010-2024
  dim: 4 of 5 also at an independent NIR epoch (UKIDSS, VHS, UHS)
viewer_data:
  export_pill: SPHEREx DR1 spectrum of CWISE J0923-1959 vs an L3.5 control
  plot:
    mode: spectrum
    x_label: Wavelength (um)
    y_label: F_nu / F_nu(4.0-4.6 um)
    highlight_x:
    - 3.2
    - 3.55
    series:
    - label: CWISE J0923-1959 (T dwarf, this work)
      style: points
      color: '#111827'
      points:
      - - 0.8
        - -0.037
        - 0.027
      - - 0.9
        - 0.08
        - 0.038
      - - 1.0
        - 0.184
        - 0.027
      - - 1.1
        - 0.209
        - 0.033
      - - 1.2
        - 0.465
        - 0.044
      - - 1.3
        - 0.809
        - 0.036
      - - 1.4
        - 0.01
        - 0.031
      - - 1.5
        - 0.255
        - 0.035
      - - 1.6
        - 0.591
        - 0.037
      - - 1.7
        - 0.382
        - 0.039
      - - 1.8
        - 0.093
        - 0.039
      - - 1.9
        - 0.045
        - 0.03
      - - 2.0
        - 0.212
        - 0.03
      - - 2.1
        - 0.395
        - 0.028
      - - 2.2
        - 0.165
        - 0.032
      - - 2.3
        - 0.076
        - 0.035
      - - 2.4
        - 0.091
        - 0.047
      - - 2.5
        - 0.098
        - 0.037
      - - 2.7
        - 0.122
        - 0.04
      - - 2.8
        - 0.135
        - 0.046
      - - 3.2
        - 0.1
        - 0.037
      - - 3.3
        - 0.108
        - 0.035
      - - 3.4
        - 0.148
        - 0.037
      - - 3.5
        - 0.11
        - 0.041
      - - 3.8
        - 1.101
        - 0.077
      - - 3.9
        - 1.16
        - 0.094
      - - 4.0
        - 1.351
        - 0.087
      - - 4.1
        - 1.354
        - 0.094
      - - 4.2
        - 1.13
        - 0.077
      - - 4.3
        - 0.783
        - 0.104
      - - 4.4
        - 0.603
        - 0.12
      - - 4.5
        - 0.435
        - 0.115
      - - 4.6
        - 0.439
        - 0.126
      - - 4.7
        - 0.364
        - 0.127
      - - 4.8
        - 0.452
        - 0.119
      - - 4.9
        - 0.447
        - 0.145
      - - 5.0
        - 0.76
        - 0.214
    - label: 2MASS J0036+1821 (L3.5, no methane; control)
      style: line
      color: '#94a3b8'
      points:
      - - 0.8
        - 0.051
        - 0.001
      - - 0.9
        - 0.167
        - 0.001
      - - 1.0
        - 0.404
        - 0.002
      - - 1.1
        - 0.71
        - 0.003
      - - 1.2
        - 0.857
        - 0.003
      - - 1.3
        - 1.162
        - 0.004
      - - 1.4
        - 0.676
        - 0.003
      - - 1.5
        - 0.97
        - 0.003
      - - 1.6
        - 1.47
        - 0.004
      - - 1.7
        - 1.562
        - 0.005
      - - 1.8
        - 1.015
        - 0.004
      - - 1.9
        - 1.008
        - 0.004
      - - 2.0
        - 1.102
        - 0.005
      - - 2.1
        - 1.432
        - 0.005
      - - 2.2
        - 1.721
        - 0.006
      - - 2.3
        - 1.411
        - 0.005
      - - 2.4
        - 1.215
        - 0.005
      - - 2.5
        - 0.919
        - 0.004
      - - 2.6
        - 0.861
        - 0.003
      - - 2.7
        - 0.809
        - 0.004
      - - 2.8
        - 0.819
        - 0.004
      - - 2.9
        - 0.84
        - 0.004
      - - 3.0
        - 0.935
        - 0.005
      - - 3.1
        - 1.004
        - 0.004
      - - 3.2
        - 1.132
        - 0.005
      - - 3.3
        - 1.255
        - 0.005
      - - 3.4
        - 1.326
        - 0.005
      - - 3.5
        - 1.399
        - 0.005
      - - 3.8
        - 1.539
        - 0.006
      - - 3.9
        - 1.531
        - 0.007
      - - 4.0
        - 1.43
        - 0.009
      - - 4.1
        - 1.291
        - 0.008
      - - 4.2
        - 1.179
        - 0.008
      - - 4.3
        - 1.062
        - 0.007
      - - 4.4
        - 0.846
        - 0.006
      - - 4.5
        - 0.747
        - 0.007
      - - 4.6
        - 0.735
        - 0.007
      - - 4.7
        - 0.784
        - 0.008
      - - 4.8
        - 0.755
        - 0.008
      - - 4.9
        - 0.731
        - 0.008
      - - 5.0
        - 0.739
        - 0.011
reproduce:
  command: 'python3 findings/code/cwise-five-t-dwarfs-spherex-methane/skydex_entries.py  # see repo for the full pipeline'
  files:
  - path: findings/code/cwise-five-t-dwarfs-spherex-methane/catalog.csv
    label: 'The five T dwarfs: photometry, motions, SPHEREx indices and types'
  - path: findings/code/cwise-five-t-dwarfs-spherex-methane/skydex_entries.py
    label: Builds this entry from the repository results
  repo: https://github.com/dawnstrata/cold-neighbours-t-dwarfs
  data_inputs: IRSA CatWISE2020, AllWISE, NEOWISE-R L1b, SPHEREx DR1 spectral images (streamed cutouts); MAST PS1 DR2; ESO
    VHS; WFAU UHS; NOIRLab Data Lab
credit:
  observed_by: WISE/NEOWISE (NASA/JPL/Caltech), SPHEREx (NASA/JPL/Caltech), VISTA/VHS, UKIRT/UKIDSS/UHS, Pan-STARRS1, Legacy
    Surveys
  measured_by: Craig R. Walton with Claude Code
  found_by: Craig R. Walton with Claude Code
data:
  survey: CatWISE2020; SPHEREx DR1
  release: CatWISE2020 (Marocco et al. 2021); SPHEREx DR1 (IRSA, 2026)
  usage_rules: Public archive data
known_check:
  date: '2026-12-18'
  sources:
  - SIMBAD (CfA mirror, track back to 1998)
  - UltracoolSheet v2.0
  - SIMPLE archive (Apr 2026)
  - 27 VizieR brown-dwarf and high-proper-motion tables
  - Gaia DR3 and DR4
  - source tables of 13 brown-dwarf arXiv papers from Apr-Dec 2026 (incl. arXiv 2604.01323, 2612.08216, 2611.37777, 2604.22012)
  - skydex.org/llms.txt and every Skydex finding and attached catalogue (positional cross-match)
  result: 'None of the five found. Positive controls recovered: WISEA J2049-4431 (T7.3) and CWISE J1937-5514 (Backyard Worlds).'
reported_to: RNAAS (submitted, under review); arXiv draft in preparation
---

## Plain-language summary
Brown dwarfs are failed stars too cool to burn hydrogen, and the coolest ones, T dwarfs, have methane in their atmospheres like Jupiter. Five previously unknown T dwarfs within about 170 light-years were found by their motion across the sky and confirmed by methane absorption in public spectra from NASA's SPHEREx mission.

## Introduction
The census of nearby brown dwarfs is incomplete beyond about 20 pc, and confirming a T dwarf has usually needed a near-infrared spectrograph. SPHEREx's 0.75-5 um all-sky spectrophotometry now offers a motion-independent public test.

## Methods
CatWISE2020 was streamed for red ($W1-W2>1$), fast ($\mu>0.2''$/yr) movers at $|b|>10^\circ$; each was required to reappear at its AllWISE position, and the same test at the time-reversed position gave the false-alarm rate (378 confirmed vs 14 control hits; 76% blind recovery of known T/Y dwarfs). Survivors were refitted with NEOWISE single exposures, blinked in WISE images 2010-2024, and recovered at independent UKIDSS/VHS/UHS epochs for four of five. PSF-fitted forced photometry in 215-319 SPHEREx DR1 exposures each gives methane indices calibrated on 29 known L5-T9 dwarfs (leave-one-out rms 1.0 subtype).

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
