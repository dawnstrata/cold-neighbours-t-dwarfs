# Gaia DR4: nearby ultracool dwarfs missing from the UltracoolSheet, and their bright companions

*Search run 2026-12-17/18. Status: work in progress; the literature check is incomplete because CDS (SIMBAD, VizieR) was down all night.*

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

None of these is yet checked against SIMBAD, WDS or the El-Badry et al. (2021) wide-binary catalogue, because CDS was unreachable. A web search found nothing for the best candidate's primary (2000 position about 11:03:25.4 −09:51:10). The re-check is one command: `.venv/bin/python src/gaia_dr4_ucd.py external`.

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

Being new in Gaia does not make an object a new ultracool dwarf: many may already be known from 2MASS/SDSS photometric searches. SIMBAD is the next check (CDS was down).
