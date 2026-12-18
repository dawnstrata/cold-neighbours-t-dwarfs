---
id: gaia-dr4-first-parallax-ultracool
name: Gaia DR4 4018776469095056256
batch_count: 10
short_description: Ten cool dwarfs at the star/brown-dwarf boundary, 35-50 pc away, measured for the first time by Gaia DR4
claim: Eight single late-M/early-L dwarfs at 37-49 pc whose first trigonometric parallax is in Gaia DR4 and which lie on the
  ultracool G-W2 locus, plus two new common-parallax ultracool companions (39 and 80 au from their hosts); no prior report
  found. Photometric classifications only.
claim_type: new discovery
status: candidate
kind: ultracool-dwarf
uat:
- L dwarfs
- Late-type dwarf stars
- Trigonometric parallax
- Wide binary stars
moving: false
discoverer: Craig R. Walton (@dawnstrata) with Claude Code (Anthropic)
discovered_date: '2026-12-18'
viewer: data-plot
coords:
  ra_deg: 173.150358
  dec_deg: 27.757859
  epoch_mjd: 57936.0
identifiers:
- Gaia DR4 4018776469095056256
- Gaia DR4 2456646801399860736
- Gaia DR4 6351112524511523328
- Gaia DR4 133910380141726464
- Gaia DR4 802795736279101440
- Gaia DR4 969175008321443968
- Gaia DR4 6197952027939989632
- Gaia DR4 2385829907449050368
- Gaia DR4 2359790173568843136
- Gaia DR4 4372709335096842624
- CWISE J113236.10+274528.3
- CWISE J011725.96-124753.3
- CWISE J232649.79-802406.8
- CWISE J024440.25+334715.0
- CWISE J100211.41+374316.3
- CWISE J061714.94+480938.1
- CWISE J150613.77-381927.4
- CWISE J231156.87-223745.7
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: legacy
  blink_surveys:
  - ps1
  - legacy
  - unwise
  scale_label: 10" (~370 au at 37 pc)
summary_rows:
- label: 'lead: Gaia DR4 4018776469095056256'
  value: CWISE J113236.10+274528.3; parallax 26.84 mas (37.3 pc)
  dim: M_G = 18.0, G - W2 = 7.23, on the ultracool locus
- label: sample
  value: 990 DR4 sources, d < 50 pc, |b| > 10 deg, M_G > 16; 501 not in the UltracoolSheet
  dim: parallax/error > 10, RUWE < 1.4, >= 12 visibility periods
- label: companions
  value: 37 common-parallax pairs vs 1 in a 90" displaced-field control
  dim: blind recovery of SCR J1214-2345 B; 25/37 pairs already in El-Badry et al. 2021
- label: left out
  value: 7 objects recovered but reported first (Backyard Worlds, SPHEREx library, Skydex)
  dim: see left_out.csv
viewer_data:
  export_pill: 'Gaia DR4 M_G vs G - W2: UltracoolSheet dwarfs (grey) and the eight new singles (black)'
  plot:
    mode: scatter
    x_label: G - W2 (mag)
    y_label: M_G (mag)
    invert_y: true
    series:
    - label: UltracoolSheet dwarfs in the same DR4 sample
      style: points
      color: '#94a3b8'
      points:
      - - 7.61
        - 17.87
      - - 7.39
        - 17.73
      - - 7.02
        - 17.49
      - - 8.14
        - 20.31
      - - 6.91
        - 17.29
      - - 8.28
        - 18.39
      - - 7.76
        - 18.78
      - - 6.79
        - 17.06
      - - 7.39
        - 17.89
      - - 7.36
        - 18.79
      - - 7.61
        - 17.8
      - - 6.99
        - 17.39
      - - 7.74
        - 18.44
      - - 7.44
        - 18.2
      - - 7.74
        - 18.25
      - - 7.25
        - 18.43
      - - 6.84
        - 18.51
      - - 6.79
        - 17.17
      - - 7.28
        - 17.6
      - - 7.09
        - 17.82
      - - 7.39
        - 18.47
      - - 8.21
        - 18.16
      - - 8.8
        - 18.74
      - - 7.37
        - 17.43
      - - 6.86
        - 17.24
      - - 6.88
        - 17.39
      - - 8.09
        - 18.79
      - - 7.04
        - 17.61
      - - 8.4
        - 20.16
      - - 6.9
        - 17.2
      - - 7.5
        - 17.99
      - - 7.01
        - 17.56
      - - 6.67
        - 17.17
      - - 7.14
        - 17.31
      - - 6.94
        - 17.54
      - - 6.77
        - 17.08
      - - 7.52
        - 17.84
      - - 7.4
        - 18.07
      - - 7.33
        - 17.06
      - - 8.38
        - 20.45
      - - 6.93
        - 17.08
      - - 6.87
        - 17.03
      - - 7.49
        - 18.59
      - - 7.43
        - 18.0
      - - 6.98
        - 17.33
      - - 7.54
        - 18.34
      - - 6.79
        - 17.22
      - - 6.78
        - 17.09
      - - 7.63
        - 17.16
      - - 7.41
        - 17.7
      - - 7.23
        - 17.73
      - - 7.51
        - 18.08
      - - 8.49
        - 21.17
      - - 7.48
        - 18.17
      - - 7.8
        - 17.27
      - - 7.5
        - 17.82
      - - 7.86
        - 17.64
      - - 7.15
        - 17.65
      - - 8.21
        - 19.93
      - - 7.13
        - 17.61
      - - 7.23
        - 17.34
      - - 7.55
        - 18.07
      - - 6.83
        - 17.17
      - - 7.0
        - 17.43
      - - 7.29
        - 17.88
      - - 7.99
        - 18.48
      - - 8.35
        - 19.98
      - - 7.02
        - 17.09
      - - 7.74
        - 17.45
      - - 7.61
        - 17.27
      - - 9.02
        - 19.29
      - - 7.8
        - 19.04
      - - 8.18
        - 18.55
      - - 6.9
        - 17.21
      - - 9.17
        - 18.74
      - - 8.04
        - 18.57
      - - 7.74
        - 17.11
      - - 6.85
        - 17.14
      - - 6.95
        - 17.36
      - - 6.86
        - 17.09
      - - 7.72
        - 17.36
      - - 7.16
        - 17.77
      - - 6.86
        - 17.13
      - - 6.86
        - 17.13
      - - 7.84
        - 18.43
      - - 7.08
        - 17.48
      - - 7.03
        - 17.09
      - - 9.45
        - 20.2
      - - 6.88
        - 17.45
      - - 7.87
        - 19.06
      - - 7.45
        - 17.73
      - - 7.43
        - 17.12
      - - 6.64
        - 17.11
      - - 7.63
        - 18.06
      - - 7.51
        - 17.91
      - - 7.18
        - 17.76
      - - 7.75
        - 18.31
      - - 7.71
        - 17.46
      - - 7.26
        - 17.16
      - - 6.77
        - 17.13
      - - 6.87
        - 17.15
      - - 8.27
        - 19.0
      - - 6.84
        - 17.37
      - - 7.26
        - 17.78
      - - 7.87
        - 18.99
      - - 7.01
        - 17.15
      - - 7.96
        - 18.7
      - - 6.79
        - 17.22
      - - 7.78
        - 17.65
      - - 7.54
        - 18.05
      - - 6.78
        - 17.26
      - - 8.17
        - 18.96
      - - 7.6
        - 18.44
      - - 7.19
        - 17.73
      - - 7.41
        - 17.93
      - - 7.68
        - 18.09
      - - 7.55
        - 17.95
      - - 6.76
        - 17.01
      - - 8.01
        - 17.86
      - - 6.75
        - 17.15
      - - 7.76
        - 19.28
      - - 6.98
        - 17.5
      - - 8.09
        - 17.82
      - - 6.82
        - 17.08
      - - 6.71
        - 17.16
      - - 7.64
        - 18.23
      - - 7.07
        - 17.35
      - - 7.62
        - 18.68
      - - 7.89
        - 20.15
      - - 6.8
        - 17.16
      - - 8.87
        - 19.67
      - - 8.15
        - 20.17
      - - 7.4
        - 17.95
      - - 7.63
        - 18.16
      - - 8.01
        - 19.61
      - - 7.16
        - 17.14
      - - 7.41
        - 17.86
      - - 6.76
        - 17.01
      - - 7.91
        - 18.38
      - - 7.45
        - 18.03
      - - 7.09
        - 17.48
      - - 7.46
        - 17.69
      - - 6.78
        - 17.24
      - - 7.07
        - 17.48
      - - 6.97
        - 17.4
      - - 7.74
        - 18.44
      - - 7.88
        - 18.17
      - - 7.69
        - 17.11
      - - 7.28
        - 17.86
      - - 6.75
        - 17.05
      - - 8.22
        - 19.19
      - - 7.67
        - 18.23
      - - 7.47
        - 17.97
      - - 7.4
        - 18.15
      - - 8.21
        - 19.05
      - - 6.67
        - 17.05
      - - 6.92
        - 17.33
      - - 8.69
        - 20.17
      - - 6.52
        - 17.13
      - - 7.55
        - 18.11
      - - 8.22
        - 18.95
      - - 8.27
        - 20.0
      - - 6.82
        - 17.07
      - - 6.87
        - 17.19
      - - 6.67
        - 17.03
      - - 8.51
        - 18.41
      - - 8.14
        - 18.75
      - - 6.85
        - 17.23
      - - 7.92
        - 18.49
      - - 7.97
        - 18.88
      - - 6.82
        - 17.13
      - - 8.18
        - 18.38
      - - 6.63
        - 17.05
      - - 7.45
        - 18.21
      - - 7.5
        - 18.21
      - - 7.34
        - 18.21
      - - 7.17
        - 17.28
      - - 7.12
        - 17.48
      - - 7.95
        - 18.9
      - - 7.7
        - 18.62
      - - 7.73
        - 19.08
      - - 7.47
        - 17.93
      - - 7.56
        - 18.58
      - - 6.75
        - 17.15
      - - 6.79
        - 17.06
      - - 7.25
        - 18.08
      - - 7.08
        - 18.02
      - - 7.57
        - 17.17
      - - 7.49
        - 18.03
      - - 7.73
        - 17.26
      - - 7.66
        - 17.41
      - - 7.69
        - 18.26
      - - 8.08
        - 19.97
      - - 7.67
        - 18.85
      - - 7.9
        - 18.69
      - - 7.26
        - 17.77
      - - 6.64
        - 17.01
      - - 7.41
        - 17.78
      - - 7.28
        - 17.76
      - - 7.91
        - 19.01
      - - 7.46
        - 18.28
      - - 8.0
        - 19.14
      - - 8.3
        - 19.35
      - - 8.33
        - 20.1
      - - 8.15
        - 19.0
      - - 8.51
        - 20.16
      - - 6.93
        - 17.24
      - - 6.88
        - 17.32
      - - 6.98
        - 17.29
      - - 8.27
        - 19.41
      - - 7.51
        - 18.74
      - - 7.91
        - 18.2
      - - 6.8
        - 17.19
      - - 7.84
        - 19.26
      - - 7.53
        - 18.25
      - - 7.7
        - 17.19
      - - 7.27
        - 17.79
      - - 6.75
        - 17.13
      - - 8.19
        - 17.92
      - - 8.42
        - 19.32
      - - 7.06
        - 17.62
      - - 7.71
        - 17.2
      - - 6.43
        - 18.18
      - - 8.04
        - 17.77
      - - 8.48
        - 20.14
      - - 6.89
        - 17.36
      - - 8.23
        - 18.09
      - - 8.03
        - 20.28
      - - 7.04
        - 17.6
      - - 6.83
        - 17.46
      - - 8.15
        - 17.98
      - - 7.13
        - 17.93
      - - 7.32
        - 18.15
      - - 6.95
        - 17.38
      - - 8.17
        - 19.11
      - - 9.48
        - 19.7
      - - 7.68
        - 18.23
      - - 7.28
        - 17.85
      - - 7.59
        - 18.09
      - - 7.7
        - 18.09
      - - 8.66
        - 21.36
      - - 7.99
        - 17.66
      - - 7.93
        - 17.76
      - - 8.41
        - 18.9
      - - 6.7
        - 17.07
      - - 7.77
        - 17.63
      - - 6.94
        - 17.36
      - - 7.5
        - 18.58
      - - 6.73
        - 17.12
      - - 7.01
        - 17.48
      - - 6.97
        - 17.51
      - - 7.22
        - 17.73
      - - 8.52
        - 18.96
      - - 8.15
        - 18.56
      - - 8.08
        - 18.75
      - - 6.84
        - 17.21
      - - 8.85
        - 21.61
      - - 7.68
        - 17.39
      - - 7.6
        - 18.24
      - - 7.93
        - 18.42
      - - 7.28
        - 17.74
    - label: first DR4 parallax, no prior report (this entry)
      style: points
      color: '#111827'
      points:
      - - 7.23
        - 18.0
      - - 7.3
        - 17.69
      - - 6.92
        - 17.65
      - - 7.44
        - 17.61
      - - 7.24
        - 17.56
      - - 6.77
        - 17.52
      - - 7.25
        - 17.24
      - - 6.82
        - 17.22
reproduce:
  command: 'python3 findings/code/gaia-dr4-first-parallax-ultracool/skydex_entries.py  # see repo for the full pipeline'
  files:
  - path: findings/code/gaia-dr4-first-parallax-ultracool/catalog.csv
    label: The eight singles and two companions
  - path: findings/code/gaia-dr4-first-parallax-ultracool/left_out.csv
    label: Recovered objects left out, with the prior report
  - path: findings/code/gaia-dr4-first-parallax-ultracool/skydex_entries.py
    label: Builds this entry from the repository results
  repo: https://github.com/dawnstrata/cold-neighbours-t-dwarfs
  data_inputs: ESA Gaia archive gaiadr4.gaia_source (TAP); IRSA CatWISE2020; MAST PS1 DR2; NOIRLab LS DR10; ESO VHS
credit:
  observed_by: ESA Gaia (DPAC); WISE/NEOWISE; Pan-STARRS1; Legacy Surveys; VISTA/VHS
  measured_by: Gaia DPAC (astrometry); Craig R. Walton with Claude Code (selection and vetting)
  found_by: Craig R. Walton with Claude Code
data:
  survey: Gaia DR4
  release: Gaia DR4 (ESA, 2026)
  usage_rules: Public archive data
known_check:
  date: '2026-12-18'
  sources:
  - SIMBAD (CfA mirror, 10")
  - UltracoolSheet v2.0
  - Gaia DR3 and GCNS
  - Smart et al. 2017; Reyle 2018; Sarro et al. 2023 (VizieR)
  - WDS and El-Badry et al. 2021 (companions)
  - source tables of 13 brown-dwarf arXiv papers from 2026
  - every Skydex finding and attached catalogue (positional cross-match)
  result: No prior report for the ten listed. Seven recovered objects with prior reports are in left_out.csv. arXiv:2607.26332
    (CatWISE-2MASS-Gaia DR3) requires a DR3 parallax and so cannot contain these. The SIMBAD object 9Y-MST J1132+2745, 27"
    from the lead, is a Fermi-LAT gamma-ray cluster with a coarse position (Campana et al. 2018, A&A 619, A23), not this dwarf.
reported_to: not yet (RNAAS draft in preparation)
---

## Plain-language summary
Gaia's fourth data release measures distances to many faint, cool objects for the first time. Eight of them are nearby dwarfs right at the boundary between the smallest stars and brown dwarfs that no one had listed before, and two more are faint companions orbiting brighter stars.

## Introduction
Late-M and early-L dwarfs within 50 pc are a cornerstone of the low-mass census, but the faintest lacked parallaxes before DR4. Comparing DR4 against the UltracoolSheet shows which nearby ultracool dwarfs are still unlisted.

## Methods
I selected DR4 sources with parallax > 20 mas at > 10 sigma, RUWE < 1.4 and $M_G>16$ at $|b|>10^\circ$, removed UltracoolSheet objects and those with DR3 parallaxes, and kept those within 2.5 sigma of the $G-W2$ locus defined by UltracoolSheet dwarfs in the same sample (rms 0.33 mag). Companions had to share the parallax (3 sigma) and an orbit-allowed motion with a brighter star within 60"; a displaced-field control gives 1 false pair against 37 real ones, and SCR J1214-2345 B is recovered blind.

## Results
Eight singles at 37-49 pc ($M_G=17.2$-18.0, late M to early L) and two companions (Gaia DR4 2359790173568843136 at 80 au, resolved by LS DR10; 4372709335096842624 at 39 au, unconfirmed) have no prior report. Seven further objects were recovered independently but are left out because Backyard Worlds, the SPHEREx UCD library or Skydex reported them first.

## Discussion
Types are photometric; some singles may have been flagged in older 2MASS/SDSS colour searches without catalogue entries. The 1.4" companion needs high-resolution imaging. Spectra would fix the types; the Galactic-plane extension is incomplete.
