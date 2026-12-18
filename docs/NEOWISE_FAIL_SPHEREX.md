# SPHEREx on the 23 NEOWISE-failed high-latitude movers (2026-12-18)

These 23 forward-selected CatWISE movers at |b| > 10° were set aside because the NEOWISE single-exposure refit did not confirm their motion. Of them, 22 had "no significant motion" or too few detections, and 1 "moves, disagrees". The corrected blink centroids also confirmed none. Here SPHEREx DR1 forced photometry tests them for methane, independently of WISE. The method is the same as for the five (`src/spherex_sed.py`, cutouts centred on the 2025.5 position) and uses the calibrated index→type relation (`src/spherex_calib.py`).

Inputs and outputs:
- Targets: `results/highlat/neowise_fail_spherex_targets.txt`
- Photometry: `results/highlat/followup/spherex/nwfail_*.csv`
- Indices: `results/highlat/followup/spherex/nwfail_indices.csv`

## Result: one T dwarf, CWISE J084029.97−031345.3 — an independent recovery, not new

> **Correction 2026-12-18.** J0840−0313 was published on 2026-11-27 by Cepeda-Arroita & Rebolo (arXiv:2611.37777, Table `full_new`): SPHEREx type T6, 25 pc, μ = (−272, +109) mas/yr, J = 17.06. Our checks (UltracoolSheet, SIMBAD, 14 VizieR catalogues, web search) missed it; the arXiv-table sweep that would have caught it was not run on J0840 until the Skydex submission check (`results/novelty/arxiv2026_sweep_J0840_J2344_J0656.csv`). The measurements below stand as an independent recovery: two SPHEREx pipelines agree on T6, and our motion agrees with theirs. The novelty statements further down are superseded.

![J0840 SPHEREx](J0840_spherex.png)

*SPHEREx DR1 spectra (258, 273 and 246 exposures), normalised at 4.0–4.6 µm. Top: J0840−0313. Middle: the T4.5 J0923−1959. Bottom: the T7.3 control J2049−4431. J0840 shows sharp J, H and K peaks, methane troughs at 1.6–1.8, 2.2–2.4 and 3.2–3.6 µm, and the 4 µm peak.*

| quantity | value |
|---|---|
| CatWISE | W1 = 16.83, W2 = 15.17, W1−W2 = 1.65; μ = (−334, +140) mas/yr; l, b = 229.2°, +22.4° |
| SPHEREx | CH4_3p3 = 0.108 ± 0.028; CH4_H = 0.320 ± 0.052 → **T6 (T5.5–T6.5)**; F_J = 293 µJy |
| VHS (2011.92) | J = 17.07, Ks = 17.29–17.47 (J−Ks ≈ −0.2, methane-blue) |
| Pan-STARRS1 (mean 2013.02) | z = 21.35, y = 19.83 only (z−y = 1.5); no g, r, i |
| Legacy Surveys DR10 | PSF, z = 20.5, i ≈ 24.3 (faint), no g; offset (−0.36″, +0.17″) from CatWISE, consistent with the motion for a 2016–17 epoch |
| NEOWISE refit | (−189, +160) ± (61, 58) mas/yr, 2.9σ: the reason it was set aside |
| blinks (corrected centroids) | (186, 51) ± (49, 64) in the blink sign convention, against predicted (335, 140) |
| ground-based fit (8 PS1 single-epoch detections 2010.9–2013.9, mostly y; VHS J, Ks; CatWISE at 2015.4) | **(−281, +126) ± 23 mas/yr**, χ²/dof ≈ 0.15. The total motion is detected at ≈13σ without NEOWISE, consistent with CatWISE (−334, +140) at 2.3σ and 0.6σ |
| UltracoolSheet | nothing within 5′; also not in our known-BD lists |
| literature | not in 14 brown-dwarf/motion catalogues on the CfA VizieR mirror (`src/bd_catalog_check.py`, `results/novelty/bd_catalog_check.txt`): 2025 multi-epoch-WISE UCD candidates (J/A+A/695/A195), Meisner 2020a/b, Kirkpatrick 2019/2021, Best 2020/2021, Meisner 2021, Rothermich 2024, DES Y3 LT, and others. Positive controls recovered: CWISEP J1130+3139 → Meisner 2020a; J0006−1905 → J/A+A/695/A195. J0656−1406 is likewise in none. A web search finds nothing. SIMBAD (CDS and the CfA mirror) is still unavailable |

Sanity checks against the 29 calibrators:
- The SPHEREx 4.0–4.6 µm flux is about twice a naive W2 conversion. This is normal for T dwarfs: the calibrators have a median ratio of 1.8, and T4–T7 dwarfs 1.6–2.5. It is not a blend sign. The same holds for J0656−1406.
- J−W2 = 1.9 and W1−W2 = 1.65 fall within the calibrated T4–T6 range: T4–T6 calibrators have J−W2 = 1.7–2.1 and W1−W2 = 1.2–2.0.

At T6, M_W2 ≈ 12.5–13 gives d ≈ 25–35 pc and v_tan ≈ 35–60 km/s. **Status: candidate** (strong methane; ground-based motion ≈13σ). A near-infrared spectrum and a parallax are needed. Gaia cannot help (i ≈ 24).

## The other 22

None shows clear methane:
- **Not detected (15):** F_4µm < 3σ. They are consistent with faint, low-S/N WISE sources, which also failed NEOWISE: J0230, J0844, J1115, J1143, J1258, J1305, J1313, J1411, J1442, J1449, J1512, J1620, J1626, J1944, J2229.
- **J021322.97+383204:** bright (F_J 1.1 mJy, F_4µm 520 µJy) with flat indices (0.84, 0.94). Not a T dwarf; W1−W2 = 2.2 comes from a blend or a reddened background source.
- **Detected at 4 µm but no methane:** CH4_3p3 ≥ 0.4 and no J detection, so not methane dwarfs at this S/N: J003812.39 (0.62 ± 0.13), J010019.57 (0.65 ± 0.28), J113915.31 (0.57 ± 0.20), J120951.20 (0.50 ± 0.09), J133754.75 (0.42 ± 0.12).
- **Inconclusive:** J152610.63 (F_4µm 74 ± 12, CH4_3p3 0.28 ± 0.16, CH4_H unconstrained). Too faint to call.

This is the third SPHEREx screen, after the five and the plane movers. Across 23 + 10 rejected or unconfirmed movers, SPHEREx finds two T-like spectra: J0840 here, and J0656 in the plane.

## False-alarm control: the 14 time-reversed control sources

As a check, the same SPHEREx screen ran on the 14 control sources from the NEOWISE test. These are the time-reversed selections: sources whose CatWISE motion is noise by construction, and which match the forward movers in W2 and W1−W2. Targets: `results/highlat/control_spherex_targets.txt`. Indices: `results/highlat/followup/spherex/ctrl_indices.csv`.

| result | number |
|---|---|
| not detected at 4 µm (< 3σ) | 6 |
| detected, flat indices (CH4_3p3 = 0.54–1.16; CH4_H ≥ 0.7 where measured) | 8 |
| **methane-like (CH4_3p3 ≲ 0.35 at ≥ 3σ from 0.6, with a J detection)** | **0** |

So the T-like spectrum of J0840 is not something the selection or the photometry produces by chance. With 0/14 in the controls and 1/23 in the forward set, the rate is too small for a statistical comparison, but no control spectrum comes close. For reference, J0840 has CH4_3p3 = 0.11 ± 0.03 and CH4_H = 0.32 ± 0.05 at F_J = 293 µJy.
