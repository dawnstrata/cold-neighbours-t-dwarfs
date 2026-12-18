# SPHEREx on 59 two-epoch-confirmed movers outside the UltracoolSheet (2026-12-18)

**What:** 59 high-latitude CatWISE movers that passed the AllWISE two-epoch confirmation (`confirmed`, from `results/highlat/candidates.csv`). None has an UltracoolSheet object within max(20″, 17 yr × μ), and none had SPHEREx photometry yet. The same forced photometry and calibrated index→type relation as for the five were used. J045228.61−614041.3 is not measured; 58 are. It lies in the SPHEREx deep field near the south ecliptic pole, with 20,778 exposures against the usual 200–450, so a full run takes hours. It needs a capped exposure subset.

Inputs and outputs:
- Targets: `results/highlat/confirmed_unscreened_spherex_targets.txt`
- Photometry: `results/highlat/followup/spherex/conf_*.csv`
- Indices: `conf_indices.csv`

**What it is not:** a discovery list. The original pipeline had already classified all but one of these as known. Either SIMBAD lists them as UCD/low-mass objects, or they appear in brown-dwarf catalogues the UltracoolSheet does not yet include:
- the 2025 multi-epoch-WISE UCD candidates, A&A 695, A195 (`J/A+A/695/A195`);
- `J/AJ/168/211`;
- `J/MNRAS/522/1951`;
- the DES Y3 LT catalogue.

That gap in the UltracoolSheet is itself a lesson. CWISEP J1130+3139 (μ = 2.1″/yr, a T subdwarf candidate from Meisner et al. 2020a) is one of the missing objects. Novelty checks must use SIMBAD and the Backyard-Worlds/CatWISE catalogues as well as the sheet.

## Results

1. **56 of 58 show T-dwarf methane.** One (J234103.38−024309.7, next to a galaxy) has flat indices, and one (J014903.53+323326.7) is too faint. For a two-epoch-confirmed, W1−W2 > 1 mover, SPHEREx methane is the rule, as it should be.

2. **Second validation of the SPHEREx types, against spectroscopic literature types** (SIMBAD):

| object | literature | SPHEREx |
|---|---|---|
| WISE J013344.15+803152.7 | T4 | T4.5 (T3.5–T5) |
| WISE J111055.11−174735.6 | T8 | T8 (T7–T8.5) |
| WISE J171003.23+453756.1 | T6 | T8 (T7.5–T8.5) |
| WISEA J113010.66+313954.0 | d/sdT5.5 | T4.5 (T3.5–T8) |
| WISE J140118.37+432556.8 | d/sdT5.5 | T5 (T4.5–T6) |
| WISE J225109.33−074038.7 | d/sdT7 | T5 (T4–T6) |
| WISE J120444.38−235924.8 | d/sdT7 | T9.5 (T8.5–Y0.5) |

The two normal dwarfs with good S/N, T4 and T8, are recovered within half a subtype, and T6 comes out 2 subtypes late. The four (d/)sdT subdwarfs scatter by up to ±2.5 subtypes. This is expected: the relation is calibrated on field dwarfs, and subdwarf methane and collision-induced H₂ absorption differ. SPHEREx types for suspected subdwarfs should be treated as ±2 subtypes.

3. **SPHEREx types for photometric candidates.** 30 objects listed only in photometric/astrometric candidate catalogues (no SIMBAD entry), chiefly A&A 695, A195, now have a methane detection and a SPHEREx type (table below). These are not claimed as new discoveries. They confirm the T-dwarf nature of published candidates with a spectral feature. Before quoting any of them, check whether a spectrum has since been published.

4. **Upgrade: CWISE J234430.82−173143.8 is a blended T-dwarf candidate, not a 'doubtful blend'.** In the original note it was marked doubtful: a G = 19.6 background star (ϖ = 0.6 mas) sits 1″ from the CatWISE position. Now:
   - SPHEREx shows methane: CH4_3p3 = 0.16 ± 0.03, CH4_H = 0.66 ± 0.06, T4 (T3.5–T5). A normal star cannot produce this, and the star's light can only dilute it, so the true type is probably T4 or later.
   - Legacy Surveys DR10 resolves a separate PSF source 2.1″ from the star, at (−1.06″, −1.88″) from the CatWISE position. It has z = 21.2, i ≈ 25.7 (i−z ≈ 4.5) and no g, with forced unWISE W1 ≈ 17.4 and W2 ≈ 15.45 (Vega; W1−W2 ≈ 1.95). These are T-dwarf colours; the star's light pulls the CatWISE centroid north of it.
   - The NEOWISE refit gives (−161, −82) ± (25, 22) mas/yr, 5.4σ, agreeing with CatWISE (−165, −122).
   - It has no SIMBAD entry of its own and is in none of the 14 brown-dwarf/motion catalogues of `src/bd_catalog_check.py` (`results/novelty/bd_catalog_check.txt`). Pan-STARRS does not detect the faint red source in single epochs, and VHS returned no source.
   - **Status: T-dwarf candidate** (methane, red resolved counterpart, NEOWISE motion). A deblended position at a second epoch is still needed.

## Table (58 measured)

| CatWISE | W2 | W1−W2 | CH4_3p3 | CH4_H | SPHEREx type | SIMBAD (15″) / BD catalogues |
|---|---|---|---|---|---|---|
| J000604.71-190552.1 | 15.107 | 1.97 | -0.02±0.03 | 0.16±0.05 | T7 (T6.5–T7.5) | VizieR: J/A+A/695/A195 |
| J001812.93-473011.8 | 15.051 | 1.43 | 0.07±0.03 | — | Y1 (T5.5–Y0) | VizieR: J/MNRAS/489/5301;J/MNRAS/522/1951 |
| J003147.79-641123.1 | 15.305 | 2.02 | 0.06±0.03 | 0.44±0.08 | T5.5 (T5–T6.5) | L  122-88 B [BD?; 0.6"] |
| J003507.81-153233.5 | 15.340 | 2.82 | 0.21±0.05 | 0.74±0.28 | T3.5 (T2.5–T5) | CWISE J003507.81-153233.5 [LM*; 2.9"] |
| J010650.59+225158.7 | 15.087 | 2.41 | 0.02±0.04 | 0.28±0.09 | T6.5 (T6–T7) | CWISE J010650.59+225158.7 [LM*; 2.3"] |
| J011915.61-591121.3 | 15.191 | 1.78 | 0.17±0.07 | 0.25±0.06 | T6.5 (T5.5–T7) | VizieR: J/MNRAS/489/5301;J/MNRAS/522/1951 |
| J013343.58+803153.1 | 13.771 | 1.33 | 0.11±0.01 | 0.69±0.03 | T4.5 (T3.5–T5) | WISE J013344.15+803152.7 [BD* T4; 1.6"] |
| J014903.53+323326.7 | 15.451 | 1.13 | 1.12±0.62 | 0.69±0.29 | low S/N | IRAS 01461+3218 [FIR; 11.4"] |
| J022306.84+031832.6 | 15.235 | 1.05 | 0.09±0.04 | — | T5.5 (T5–Y0) | SDSS J022306.73+031832.8 [BD?; 1.9"] | DES J022307.45+031829 |
| J024049.29+300057.2 | 15.068 | 1.87 | -0.06±0.05 | 0.44±0.45 | T7 (T6–T8.5) | VizieR: J/AJ/144/148;J/AJ/168/211 |
| J024641.43-634329.2 | 15.214 | 1.59 | 0.07±0.02 | 0.37±0.04 | T6 (T5.5–T6.5) | VizieR: J/A+A/695/A195 |
| J030138.04-515117.8 | 15.038 | 1.22 | 0.21±0.04 | — | T3.5 (T2.5–T6) | VizieR: J/AJ/168/211;J/MNRAS/522/1951 |
| J030809.75-605121.5 | 14.424 | 1.00 | 0.19±0.01 | 1.00±0.03 | T2.5 (T2–T3) | VizieR: J/MNRAS/489/5301;J/MNRAS/522/1951 |
| J031050.72-014103.3 | 15.396 | 1.56 | 0.16±0.03 | 0.51±0.06 | T5 (T4.5–T5.5) | VizieR: J/A+A/695/A195 |
| J032117.03+091005.9 | 15.292 | 2.66 | -0.02±0.07 | -0.04±0.14 | T8 (T7–T9) | WISEA J032116.87+091007.5 [LM*; 0.2"] |
| J033554.79-443916.2 | 14.928 | 1.40 | 0.08±0.02 | — | Y1 (T5–Y0) | VizieR: J/MNRAS/522/1951 |
| J042404.64+665010.9 | 15.585 | 2.19 | -0.25±0.08 | 0.94±0.22 | T5.5 (T4.5–T6.5) | WISE J042404.24+665010.4 [BD?; 3.4"] |
| J045456.23-742522.6 | 15.477 | 2.42 | -0.07±0.06 | -0.53±0.34 | T9.5 (T8–Y0.5) | VizieR: J/A+A/695/A195 |
| J062426.29+733134.0 | 14.387 | 1.13 | 0.08±0.01 | 0.66±0.03 | T4.5 (T4–T5) | WISE J062426.17+733135.1 [LM*; 0.1"] |
| J064952.51+593801.5 | 14.774 | 1.68 | 0.04±0.01 | 0.32±0.03 | T6.5 (T5.5–T7) | VizieR: J/A+A/695/A195 |
| J071705.85-580823.3 | 15.238 | 1.96 | 0.01±0.04 | 0.79±0.57 | T6.5 (T5–T8.5) | VizieR: J/A+A/695/A195;J/AJ/144/148 |
| J093016.98+604631.2 | 14.918 | 1.94 | 0.07±0.02 | 0.24±0.03 | T6.5 (T6–T7) | VizieR: J/AJ/144/148;J/AJ/168/211 |
| J093158.87-043547.3 | 14.988 | 1.57 | 0.07±0.03 | 0.52±0.05 | T5 (T4.5–T6) | VizieR: J/AJ/168/211 |
| J095855.00+540305.4 | 15.269 | 1.72 | 0.04±0.03 | 0.21±0.05 | T7 (T6–T7.5) | VizieR: J/A+A/695/A195 |
| J102332.99+221527.6 | 15.225 | 1.47 | 0.12±0.04 | -0.18±1.89 | T5 (T4.5–Y0) | WISE J102333.13+221530.1 [LM*; 0.0"] |
| J104104.55+782854.1 | 14.966 | 1.60 | 0.11±0.02 | 0.56±0.04 | T5 (T4.5–T5.5) | VizieR: J/A+A/695/A195 |
| J111055.13-174738.8 | 14.945 | 2.17 | 0.03±0.03 | 0.01±0.07 | T8 (T7–T8.5) | WISE J111055.11-174735.6 [BD* T8; 3.1"] |
| J111748.85-181410.4 | 15.253 | 1.15 | 0.18±0.04 | 0.81±0.16 | T3.5 (T3–T4.5) | VizieR: J/A+A/695/A195 |
| J113010.07+313944.7 | 15.337 | 2.19 | 0.13±0.08 | 0.74±0.76 | T4.5 (T3.5–T8) | WISEA J113010.66+313954.0 [BD* d/sdT5.5; 5.6"] |
| J120444.32-235927.3 | 15.293 | 2.50 | -0.24±0.05 | -1.02±0.38 | T9.5 (T8.5–Y0.5) | WISE J120444.38-235924.8 [BD* d/sdT7; 0.8"] |
| J125247.68+522015.5 | 14.997 | 1.64 | 0.10±0.03 | 0.57±0.04 | T5 (T4.5–T5.5) | VizieR: J/AJ/168/211 |
| J125638.52-111248.3 | 15.470 | 1.30 | 0.10±0.04 | 0.67±0.18 | T4.5 (T4–T5.5) | UCAC2  27847867 [*; 11.5"] |
| J140118.30+432553.5 | 15.518 | 2.13 | 0.20±0.04 | 0.37±0.12 | T5 (T4.5–T6) | WISE J140118.37+432556.8 [BD* d/sdT5.5; 2.3"] | SDSS J140118 |
| J140808.52-491759.4 | 14.543 | 1.51 | -0.09±0.03 | 0.32±0.05 | T6.5 (T6–T7) | WISE J140808.79-491757.7 [LM*; 0.3"] |
| J141045.69-184500.8 | 14.706 | 1.72 | 0.12±0.02 | 0.57±0.05 | T5 (T4–T5.5) | VizieR: J/A+A/695/A195 |
| J145540.52+424812.0 | 15.513 | 2.16 | 0.06±0.04 | 0.38±0.09 | T6 (T5–T6.5) | VizieR: J/A+A/695/A195 |
| J153922.90+441204.1 | 15.324 | 1.51 | -0.09±0.03 | 0.38±0.05 | T6.5 (T5.5–T7) | VizieR: J/A+A/695/A195 |
| J154802.28+565802.2 | 15.070 | 1.96 | 0.13±0.02 | 0.52±0.05 | T5 (T4.5–T5.5) | VizieR: J/A+A/695/A195 |
| J160347.72-732054.3 | 14.513 | 1.07 | 0.08±0.01 | 0.79±0.03 | T4 (T3.5–T4.5) | VizieR: J/AJ/168/211 |
| J161542.13+105557.8 | 15.533 | 1.96 | -0.02±0.03 | 0.18±0.07 | T7 (T6.5–T7.5) | VizieR: J/A+A/695/A195 |
| J163336.14-325305.3 | 14.383 | 1.28 | -0.06±0.03 | -0.28±0.12 | T9 (T8.5–T9.5) | WISE J163336.19-325302.9 [LM*; 0.1"] |
| J171003.00+453756.4 | 15.596 | 2.45 | -0.14±0.04 | 0.02±0.10 | T8 (T7.5–T8.5) | WISE J171003.23+453756.1 [BD* T6; 0.2"] |
| J195150.85-134841.5 | 14.212 | 1.12 | 0.22±0.01 | 0.67±0.02 | T4 (T3–T4.5) | WISE J195150.89-134840.3 [LM*; 0.1"] |
| J201510.63-675005.6 | 14.570 | 2.18 | 0.10±0.01 | 0.41±0.04 | T5.5 (T5–T6) | WISE J201510.65-675004.5 [LM*; 0.7"] |
| J205019.97-253653.1 | 15.053 | 2.29 | 0.04±0.04 | 0.01±0.16 | T8 (T7–T8.5) | CWISEP J205019.99-253652.8 [BD?; 2.2"] |
| J205301.35-623104.0 | 14.916 | 1.86 | -0.00±0.02 | — | T8.5 (T6.5–Y0) | VizieR: J/AJ/168/211;J/MNRAS/489/5301;J/MNRAS/522/1951 |
| J205909.13+024105.0 | 15.513 | 2.09 | -0.15±0.08 | -0.21±0.34 | T8.5 (T7.5–T9.5) | CWISEP J205908.95+024105.6 [BD?; 0.7"] |
| J210733.23-622313.5 | 15.269 | 2.11 | 0.10±0.03 | 0.31±0.07 | T6 (T5.5–T7) | VizieR: J/A+A/695/A195;J/MNRAS/489/5301 |
| J214706.01-540407.6 | 15.214 | 2.54 | -0.01±0.04 | 0.28±0.43 | T7 (T6–T9) | VizieR: J/A+A/695/A195 |
| J220134.02-041609.5 | 15.207 | 1.89 | 0.04±0.03 | — | T6.5 (T5.5–Y0) | VizieR: J/AJ/168/211 |
| J221213.11-332147.9 | 15.282 | 1.34 | 0.33±0.02 | — | T2 (T1–T3) | VizieR: J/A+A/695/A195 |
| J225109.59-074037.2 | 15.199 | 2.66 | 0.18±0.05 | 0.38±0.17 | T5 (T4–T6) | WISE J225109.33-074038.7 [BD* d/sdT7; 3.6"] |
| J225138.58-220429.5 | 15.137 | 1.32 | 0.32±0.06 | -0.15±0.45 | T3 (T2–T5) | WISE J225138.68-220429.9 [LM*; 0.1"] |
| J231728.89-670001.1 | 15.235 | 1.80 | 0.04±0.03 | 0.44±0.04 | T5.5 (T5–T6) | WISE J231728.42-665959.3 [BD?; 0.1"] |
| J233228.09-301831.8 | 15.295 | 1.67 | 0.08±0.03 | 0.59±0.07 | T5 (T4–T5.5) | VizieR: J/A+A/695/A195 |
| J234103.38-024309.7 | 15.232 | 1.02 | 0.93±0.10 | 1.21±0.10 | L4 (L4.5–L6.5) | LEDA 1084534 [G; 8.1"] |
| J234430.82-173143.8 | 14.813 | 1.19 | 0.16±0.03 | 0.66±0.06 | T4 (T3.5–T5) | — |
| J235130.48-185800.5 | 15.459 | 2.19 | 0.18±0.07 | 0.67±0.47 | T4 (T3–T6) | CWISEP J235130.42-185800.2 [BD?; 1.5"] |

58 measured: 56 with T-type indices, 1 L-like, 1 low S/N.
