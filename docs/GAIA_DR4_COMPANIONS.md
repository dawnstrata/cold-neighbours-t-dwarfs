# Gaia DR4: nearby ultracool dwarfs missing from the UltracoolSheet, and their bright companions

*Search run 2026-12-17/18. Status: work in progress. CDS (SIMBAD, VizieR) was down all night; SIMBAD was checked through the CfA mirror at 06:50 GMT on 2026-12-18 (`src/simbad_pending.py` → `results/simbad_pending.csv`). The wide-binary catalogue and WDS checks were done on 2026-12-18. Short-note draft: `paper/gaia_dr4_note/`.*

> **Correction 2026-12-18 (prior reports found before a Skydex submission).**
> - The companions **3758803305552601344** (the "best new candidate" below, 4.8″ from LP 671-61) and **828682333108939008** were posted to Skydex on 2026-12-11 by R. Atkinson (skydex.org/gaia-dr4-wide-ultracool-companions; the ID appears there float-rounded as …601088). Our search recovered them independently. New pairs: **4372709335096842624** and **2359790173568843136** only.
> - Of the 15 singles, 5 are in Backyard Worlds 2026 (arXiv 2604.01323): 5766914646323530112, 3173635451950231680, 4344349867898744576, 1210349138660047360 and 1635366526607567232. The first four are also in the SPHEREx UCD library (arXiv 2604.22012). 1700007536760882432 (CWISE J143102.58+742901.5) leads skydex.org/catwise-ultracool-ml-candidates (Atkinson, 2026-12-10). **8 singles have no prior report.**
> - Files: `results/novelty/arxiv2026_sweep_gaia_dr4.csv` and `results/novelty/skydex_xmatch_2026-12-18.txt`. arXiv 2607.26332 (CatWISE–2MASS–Gaia DR3) cannot contain these objects, because it needs a DR3 parallax. Its source has no machine-readable table in any case (0 positions parsed).

## Selection (`src/gaia_dr4_ucd.py`)

From `gaiadr4.gaia_source` (ESA archive):

- parallax > 20 mas (d < 50 pc), parallax_over_error > 10;
- ruwe < 1.4, visibility_periods_used ≥ 12;
- |b| > 10°, ipd_frac_multi_peak < 5;
- M_G > 16 (about M8 and later).

**990 sources.** 489 match an UltracoolSheet (v2.0) entry within 5″ after proper-motion propagation; **501 do not**. Most of the 501 have M_G = 16–17 (late M), a range the UltracoolSheet covers only in part. Without stricter cuts the same query returns 786,000 rows, almost all of them spurious parallaxes in crowded fields.

## Common-parallax companions (`src/gaia_dr4_companions.py`)

For each of the 501, I looked for a brighter DR4 source within 60″ that passes three tests:

- the parallaxes agree within 3σ;
- the proper motions differ by less than the orbital-motion allowance (1 M☉ at the projected separation, plus 3σ, and at least 10 mas/yr);
- it is at least 0.5 mag brighter.

As a control, I repeated the test with every neighbour field displaced by 90″ in a random direction.

**Result: 37 pairs (36 distinct companions) against 1 in the control.** The pairs are physical.

The control cannot rule out a spurious Gaia detection beside a bright star, because such a detection would inherit the star's astrometry. `src/gaia_dr4_companion_vet.py` and `src/gaia_dr4_companion_nir.py` therefore look for independent detections in Pan-STARRS1 DR2, Legacy Surveys DR10 and VHS.

### Novelty

- **All 36 companions are in Gaia DR3.** 29 had a DR3 parallax and are in the Gaia Catalogue of Nearby Stars (GCNS), so they are catalogued nearby objects, even where no one has flagged them as companions. One of the 29 is also in the DR3 ultracool-dwarf gold sample.
- **Blind recovery of a known brown-dwarf companion.** The faintest companion (DR4 3489874340630661248, M_G = 20.5) sits 3.5″ (37 au) from an M4.5 dwarf at 10.7 pc.
  - It is SCR J1214−2345 B, found in Gaia EDR3 by [Scholz (2021, RNAAS)](https://arxiv.org/abs/2103.00144).
  - The search recovered it without being told about it.
  - LS DR10 detects it as a point source (i−z = 1.87) and VHS gives Ks = 12.83. Both are consistent with a late-L/early-T type.
  - It is **not in the UltracoolSheet**, so that list alone is an incomplete novelty check for companions (lesson noted).
- **7 companions have no DR3 parallax**, so their DR4 parallaxes are new. These are the candidate new pairs:

| DR4 companion | M_G | sep (″ / au) | primary G | independent detection | note |
|---|---|---|---|---|---|
| 3758803305552601344 | 18.84 | 4.8 / 121 | 12.57 | LS DR10 PSF; VHS J = 15.25, J−Ks = 1.46 | M_J ≈ 13.2: about L4–L6 at 25 pc; **best new candidate** |
| 4372709335096842624 | 18.26 | 1.4 / 39 | 14.30 | none (outside VHS; not resolved by LS DR10) | needs high-resolution imaging |
| 1557363701402361344 | 17.91 | 5.2 / 245 | 18.30 | PS1 i−z = 1.53, z−y = 0.90 | about M9–L1; the primary is itself a late M |
| 828682333108939008 | 17.48 | 4.0 / 189 | 17.07 | PS1 i−z = 1.39, z−y = 1.03 | about M9–L0 |
| 2359790173568843136 | 16.83 | 1.9 / 80 | 13.53 | LS DR10 resolves a PSF source at the Gaia position, i−z = 1.32 | late M; real |
| 2139666708740842880 | 16.66 | 4.8 / 257 | 9.90 | PS1 source at 1.4″ is blue (i−z = 0.6); nothing in LS DR10 within 3″ | probably spurious |
| 1222747334853673600 | 16.36 | 2.0 / 89 | 12.52 | LS DR10 photometry contaminated by the primary | parallaxes differ by 2.9σ; doubtful |

**SIMBAD (CfA mirror, 10″ at J2000):** for each of the 7 companions without DR3 parallax, the only SIMBAD object within 10″ is the primary (LP 671-61 at 4.7″, UCAC4 459-069590, GR* 29, G 229-29 (K3), PM J15447+2455 (M3), and an Em* star) at the companion separation. None of these companions has its own SIMBAD entry, **except 1557363701402361344, which is the known L2 dwarf 2MASS J13033016+5127535**. Its 'primary' is the LM* 2MASS J13032992+5127582, 5.2″ away; this is a recovery, not a new companion. So the best candidate, 3758803305552601344 (4.8″ from LP 671-61), is not in SIMBAD. **WDS and El-Badry et al. (2021), CfA VizieR mirror, 2026-12-18:** none of the 7 is in either (60″ cones; `results/gaia_dr4/companions_elbadry.csv`). Positive controls: El-Badry contains 25 of our 37 pairs, including SCR J1214−2345 B, and the WDS query returns α Cen. A web search found nothing for the best candidate's primary (2000 position about 11:03:25.4 −09:51:10). The re-check is one command: `.venv/bin/python src/gaia_dr4_ucd.py external`.

Files are in `results/gaia_dr4/`:

- `sample.csv` (990), `sample_ucs.csv`, `unmatched_ucs.csv` (501);
- `companions.csv`, `companions_control.csv`;
- `companions_vet.csv` (DR3, PS1), `companions_nir.csv` (VHS, LS DR10).

## Single objects: first parallaxes in DR4 (`src/gaia_dr4_singles.py`)

I cross-matched the 463 sample objects with M_G > 17 to CatWISE2020 (within 2″ at 2015.4). The 261 that are in the UltracoolSheet define the ultracool locus in G−W2 against M_G (quadratic fit, rms 0.33 mag).

Of the 191 not in the UltracoolSheet:

- **131 had a DR3 parallax**, and 129 of those are in GCNS, so they are catalogued.
- **60 have no DR3 parallax.** Most of these are clearly spurious: no CatWISE counterpart, or G−W2 ≈ 3–4 mag, far off the locus.
- **17 lie on the locus** (within 2.5σ, with 0 < W1−W2 < 0.7). These are late-M/early-L dwarfs at 34–49 pc whose first parallax is in DR4. Two of them are companions from the table above (1557363701402361344 and 828682333108939008).

The list is [`results/gaia_dr4/new_dr4_parallax_ucds.csv`](../results/gaia_dr4/new_dr4_parallax_ucds.csv); DR3 and GCNS status for all 191 is in `singles_status.csv`.

Being new in Gaia does not make an object a new ultracool dwarf: many may already be known from 2MASS/SDSS photometric searches. **SIMBAD (CfA mirror, 10″ at J2000):** 14 of the 17 have no SIMBAD object within 10″. Of the other three:
- 1557363701402361344 is the known L2 dwarf 2MASS J13033016+5127535.
- 2456646801399860736 is the unclassified 2MASS J01172601−1247532 [*].
- 2142538358236028160 is a bare Gaia DR3 PM* entry.

So about 16 of the 17 have no previous ultracool classification in SIMBAD. A check against the Gaia-era UCD catalogues on the CfA VizieR mirror (Smart 2017, Reylé 2018, Sarro 2023, GCNS; results in `results/novelty/dr4_singles_ucd_catalogs.txt`) gives:
- 1557363701402361344: in Reylé 2018 and GCNS (the known L2).
- 2142538358236028160: in GCNS through DR3 2142538358231933184 at the same position. It **already had a DR3 parallax** under another source ID, so the "first DR4 parallax" label is wrong for it; it is dropped.
- 828682333108939008: its GCNS match is its 4″ emission-line neighbour, not itself.

**Net: 15 of the 17 have no previous entry in SIMBAD or in the UCD catalogues checked.** These are late-M/early-L dwarfs at 34–49 pc whose first parallaxes come from Gaia DR4.

## Galactic plane (|b| ≤ 10°) first-parallax search: in progress (`src/gaia_dr4_plane.py`)

This uses the same selection as the singles search, restricted to |b| ≤ 10° and M_G > 17; the COUNT query gives 501 sources. It then runs the UCS match, the DR3/GCNS status check, CatWISE, and the G−W2 locus test.

Two archive problems came up:
- **LOG10 failure.** With `phot_g_mean_mag + 5*LOG10(parallax/100.) > 17`, the ESA archive returns "Cannot execute query" or a 408 job timeout for every slice. This is presumably because LOG10 meets non-positive parallaxes when the planner evaluates the cut first. The equivalent `parallax > 100*POWER(10, (17 - phot_g_mean_mag)/5.)` runs in about 9 s per chunk.
- **Dense chunks and an outage.** The sky is queried in 48 HEALPix level-1 chunks through the indexed `source_id`, cached in `results/gaia_dr4/plane/chunks/`. Up to 09:15 GMT on 2026-12-18, 40/48 chunks (181 sources) were fetched. Chunks 28 and 41–47 are the dense plane regions; they timed out even when split into 4 and 16 sub-chunks, and then the archive went down entirely (HTTP 503).

To resume: `.venv/bin/python src/gaia_dr4_plane.py` (cached chunks are skipped). `CNS_ALLOW_MISSING=1` proceeds without the missing chunks.
