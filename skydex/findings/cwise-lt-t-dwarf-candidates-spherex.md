---
id: cwise-lt-t-dwarf-candidates-spherex
name: CWISE J064010.34-570748.9
batch_count: 5
short_description: Five candidate nearby brown dwarfs at the onset of methane, found in WISE motions and SPHEREx spectra
claim: Five uncatalogued T-dwarf or L/T-transition candidates (SPHEREx types T1-T4.5) at about 25-46 pc, each a confirmed
  CatWISE2020 mover with 3.3 um and/or H-band methane absorption in SPHEREx DR1; the lead, CWISE J064010.34-570748.9, is a
  T1 moving at 44 sigma in NEOWISE. Candidates pending spectra and parallaxes.
claim_type: new discovery
status: candidate
kind: brown-dwarf
uat:
- T dwarfs
- L dwarfs
- Brown dwarfs
- Proper motions
moving: false
discoverer: Craig R. Walton (@dawnstrata) with Claude Code (Anthropic)
discovered_date: '2026-12-18'
viewer: data-plot
coords:
  ra_deg: 100.043083
  dec_deg: -57.13025
  epoch_mjd: 57170.0
identifiers:
- CWISE J064010.34-570748.9
- CWISE J090730.05-055051.8
- CWISE J022721.69+134149.2
- CWISE J234430.82-173143.8
- CWISE J065640.37-140647.3
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: legacy
  blink_surveys:
  - ps1
  - legacy
  - unwise
  scale_label: 10" (~300 au at 30 pc)
summary_rows:
- label: 'lead: CWISE J064010.34-570748.9'
  value: W2 = 14.27, SPHEREx T1 (T0.5-T1.5)
  dim: CH4(3.3um) 0.378 +- 0.012; NEOWISE mu = (+15, +328) +- 5 mas/yr (44 sigma); LS DR10 i-dropout
- label: wider-net search
  value: W1-W2 > 0.7, mu > 0.1"/yr, whole sky
  dim: blind recovery of known L5-Y dwarfs 68% (vs 54% for the strict cuts); 0 of 74 control hits pass NEOWISE
- label: also checked
  value: CWISE J0840-0313 recovered blind, but published first (Cepeda-Arroita & Rebolo 2026, T6)
  dim: 12 other wider-net survivors are 2026 Backyard Worlds objects
viewer_data:
  export_pill: SPHEREx DR1 spectrum of the lead candidate CWISE J0640-5707
  plot:
    mode: spectrum
    x_label: Wavelength (um)
    y_label: F_nu / F_nu(4.0-4.6 um)
    highlight_x:
    - 3.2
    - 3.55
    series:
    - label: CWISE J0640-5707 (candidate T1)
      style: points
      color: '#111827'
      points:
      - - 0.8
        - -0.027
        - 0.01
      - - 0.9
        - 0.067
        - 0.012
      - - 1.0
        - 0.177
        - 0.015
      - - 1.1
        - 0.23
        - 0.014
      - - 1.2
        - 0.401
        - 0.015
      - - 1.3
        - 0.501
        - 0.014
      - - 1.4
        - 0.169
        - 0.013
      - - 1.5
        - 0.333
        - 0.014
      - - 1.6
        - 0.678
        - 0.013
      - - 1.7
        - 0.638
        - 0.017
      - - 1.8
        - 0.368
        - 0.016
      - - 1.9
        - 0.321
        - 0.019
      - - 2.0
        - 0.439
        - 0.021
      - - 2.1
        - 0.67
        - 0.021
      - - 2.2
        - 0.615
        - 0.023
      - - 2.3
        - 0.541
        - 0.022
      - - 2.4
        - 0.452
        - 0.025
      - - 2.5
        - 0.28
        - 0.017
      - - 2.6
        - 0.306
        - 0.024
      - - 2.7
        - 0.247
        - 0.016
      - - 2.8
        - 0.279
        - 0.018
      - - 2.9
        - 0.323
        - 0.022
      - - 3.0
        - 0.495
        - 0.018
      - - 3.2
        - 0.502
        - 0.023
      - - 3.3
        - 0.392
        - 0.03
      - - 3.4
        - 0.519
        - 0.027
      - - 3.5
        - 0.596
        - 0.028
      - - 3.6
        - 0.833
        - 0.034
      - - 3.7
        - 1.048
        - 0.027
      - - 3.8
        - 1.215
        - 0.024
      - - 3.9
        - 1.239
        - 0.043
      - - 4.0
        - 1.343
        - 0.04
      - - 4.1
        - 1.382
        - 0.036
      - - 4.2
        - 1.086
        - 0.036
      - - 4.3
        - 0.982
        - 0.038
      - - 4.4
        - 0.752
        - 0.041
      - - 4.5
        - 0.527
        - 0.049
      - - 4.6
        - 0.384
        - 0.066
      - - 4.7
        - 0.499
        - 0.08
      - - 4.8
        - 0.471
        - 0.079
      - - 4.9
        - 0.527
        - 0.095
      - - 5.0
        - 0.699
        - 0.124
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
  command: 'python3 findings/code/cwise-lt-t-dwarf-candidates-spherex/skydex_entries.py  # see repo for the full pipeline'
  files:
  - path: findings/code/cwise-lt-t-dwarf-candidates-spherex/catalog.csv
    label: The five candidates
  - path: findings/code/cwise-lt-t-dwarf-candidates-spherex/prior_reports.csv
    label: Objects recovered but published first (left out of the claim)
  - path: findings/code/cwise-lt-t-dwarf-candidates-spherex/skydex_entries.py
    label: Builds this entry from the repository results
  repo: https://github.com/dawnstrata/cold-neighbours-t-dwarfs
  data_inputs: IRSA CatWISE2020, AllWISE, NEOWISE-R L1b, SPHEREx DR1 spectral images; NOIRLab Legacy Surveys DR10; MAST PS1
    DR2; ESO VHS
credit:
  observed_by: WISE/NEOWISE (NASA/JPL/Caltech), SPHEREx (NASA/JPL/Caltech), Legacy Surveys, Pan-STARRS1, VISTA/VHS
  measured_by: Craig R. Walton with Claude Code
  found_by: Craig R. Walton with Claude Code
data:
  survey: CatWISE2020; SPHEREx DR1
  release: CatWISE2020; SPHEREx DR1 (IRSA, 2026)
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
  - all-VizieR 5" cone (CfA mirror) for the wider-net three
  result: None of the five found. CWISE J084029.97-031345.3, also recovered, is published (arXiv:2611.37777) and left out;
    see prior_reports.csv.
reported_to: not yet (arXiv draft in preparation)
---

## Plain-language summary
Five faint, fast-moving infrared sources look like brown dwarfs caught at the stage where methane first appears in their atmospheres. Public spectra from NASA's SPHEREx show the methane dip in each, but they remain candidates until a ground-based spectrum confirms them.

## Introduction
Early-T and L/T-transition dwarfs ($W1-W2\approx0.6$-1) are under-counted beyond 20 pc because strict colour cuts exclude them. These candidates come from loosening those cuts and from SPHEREx follow-up of movers an earlier pipeline had set aside.

## Methods
CatWISE2020 movers were confirmed at the AllWISE epoch with a time-reversed control, refitted with NEOWISE, and blinked in WISE images; the wider search ($W1-W2>0.7$, $\mu>0.1''$/yr) recovers 68% of known L5-Y dwarfs blind and admits 0 of 74 control hits after NEOWISE. Forced SPHEREx DR1 photometry gives 3.3 um and $H$-band methane indices, calibrated on 29 known L5-T9 dwarfs (rms 1 subtype) and validated on 58 known movers. Novelty was checked against SIMBAD, VizieR, the UltracoolSheet, the tables of 13 recent brown-dwarf papers and Skydex.

## Results
All five show methane: J0640-5707 (T1, NEOWISE 44$\sigma$), J0907-0550 and J0227+1341 (T2), J2344-1731 (T4, resolved $i$-dropout beside a background star) and J0656-1406 (about T4.5, $H$ band only). Photometric distances are about 25-46 pc. The same pipeline independently recovered CWISE J0840-0313 as a T6, identical to its published SPHEREx type.

## Discussion
J2344-1731 is blended with a star and J0656-1406 has a marginal motion; both are weaker than the other three. J0840-0313 and 12 Backyard Worlds objects were found but are left out because they were published first. Near-infrared spectra are the decisive test, J0640-5707 ($W2=14.3$) first.
