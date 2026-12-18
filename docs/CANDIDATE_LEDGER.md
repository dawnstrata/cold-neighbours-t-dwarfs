# Candidate ledger: objects not yet in a submitted note

*Started 2026-12-18. Update this file whenever a candidate is found, checked again, dropped or written up.*

**Submitted so far:** one RNAAS note (frozen repo `cold_neighbours_search`). It covers only the five T dwarfs:
J0923−1959, J1433+0928, J1047+8200, J2012−0620 and J1716+3401. Two knowns are named in it as positive controls
(J1937−5514, J2049−4431). Everything below is **not in any submitted note**.

"arXiv draft" means `paper/tdwarfs_arxiv.tex`, which has not been posted or submitted.

**Status key:**
- **strong**: motion and methane both secure.
- **candidate**: one leg is weaker.
- **possible**: worth keeping, not worth claiming.

## A. T and L/T-transition dwarfs (CatWISE movers with SPHEREx methane)

| CatWISE name | W2 | SPHEREx type | d (pc) | motion evidence | status | in arXiv draft | next step | details |
|---|---|---|---|---|---|---|---|---|
| ~~J084029.97−031345.3~~ | 15.17 | T6 (T5.5–T6.5) | 25–35 | PS1 epochs + VHS + CatWISE, 13σ | **not new**: Cepeda-Arroita & Rebolo 2026 (arXiv:2611.37777), T6; our independent recovery | yes, as a recovery | NIR spectrum, parallax | `docs/NEOWISE_FAIL_SPHEREX.md` |
| J064010.34−570748.9 | 14.27 | T1 (T0.5–T1.5) | 25–34 | NEOWISE 44σ, blink | **strong** | yes | NIR spectrum (bright: W2 14.3) | `docs/WIDE_SEARCH.md` |
| J090730.05−055051.8 | 14.86 | T2 (T1–T2.5) | 35–46 | AllWISE, NEOWISE, blink | **strong** | yes | NIR spectrum (VHS J 17.4) | `docs/WIDE_SEARCH.md` |
| J022721.69+134149.2 | 15.08 | T2 (T1–T2.5) | 35–46 | AllWISE, NEOWISE, blink | **strong** | yes | NIR spectrum; no NIR survey photometry yet | `docs/WIDE_SEARCH.md` |
| J234430.82−173143.8 | 15.45 (resolved) | T4 (T3.5–T5) | ~34 (from blended photometry) | NEOWISE 5.4σ; 1″ from a background star | candidate | yes | resolved NIR imaging or a spectrum | `docs/CONFIRMED_MOVERS_SPHEREX.md` |
| J065640.37−140647.3 | 15.26 | ≈T4.5 (H band only) | ~35 | blinks, PS1–VHS ~4σ in RA; PS1 y-only fit 1.8σ | candidate (motion marginal) | yes | second NIR epoch for motion | `docs/PLANE_SPHEREX.md` |
| J065601.45−052205.9 | 13.3 | L9.5–T1 (weak) | — | NEOWISE pass | possible (likely reddened background, b = −1.4°) | no | NIR colours | `docs/WIDE_SEARCH.md` |

## B. Gaia DR4 ultracool dwarfs (first parallaxes; `docs/GAIA_DR4_COMPANIONS.md`)

**Companions with no DR3 parallax** (none is in WDS or El-Badry et al. 2021; checked 2026-12-18; that catalogue holds 25/37 of our pairs, including SCR J1214−2345 B):

| DR4 source_id | M_G | sep | primary | status | next step |
|---|---|---|---|---|---|
| 3758803305552601344 | 18.84 | 4.8″ / 121 au | LP 671-61 | **not new**: posted to Skydex 2026-12-11 by R. Atkinson (skydex.org/gaia-dr4-wide-ultracool-companions), L4; our independent recovery | — |
| 828682333108939008 | 17.48 | 4.0″ / 189 au | G = 17.1 star | **not new**: same Skydex entry (Atkinson); our independent recovery | — |
| 2359790173568843136 | 16.83 | 1.9″ / 80 au | G = 13.5 star | candidate, late M (LS DR10 resolves it) | spectrum |
| 4372709335096842624 | 18.26 | 1.4″ / 39 au | G = 14.3 star | possible, no independent detection | high-resolution imaging |
| 2139666708740842880, 1222747334853673600 | — | — | — | doubtful (probably spurious or parallax mismatch) | — |

1557363701402361344 is excluded: it is the known L2 2MASS J13033016+5127535.

**Singles with first parallaxes in DR4:** 15 late-M/early-L dwarfs at 34–49 pc that have no entry in SIMBAD or the Gaia-era UCD catalogues. **8 have no prior report**: 5 are in Backyard Worlds 2026 (arXiv 2604.01323; 4 also in arXiv 2604.22012), J1431+7429 leads skydex.org/catwise-ultracool-ml-candidates (Atkinson, 2026-12-10) and 828682333108939008 is in the Skydex companions entry above. See `results/novelty/arxiv2026_sweep_gaia_dr4.csv` and `results/novelty/skydex_xmatch_2026-12-18.txt`. The list is `results/gaia_dr4/new_dr4_parallax_ucds.csv`, minus 1557363701402361344 (known L2) and 2142538358236028160 (it already had a DR3 parallax). Status: candidate, as a group. Written up together with the companions as a short-note draft (not submitted): `paper/gaia_dr4_note/gaia_dr4_note.tex`.

## C. Pending searches, which may add entries

- Gaia DR4 Galactic-plane first-parallax search: 40 of 48 chunks are done, with 181 sources. The vetting has not started. The 8 dense chunks wait for the ESA archive. Rerun `src/gaia_dr4_plane.py`, which resumes from its cache.
- J0452−6140: its SPHEREx run needs a capped exposure subset, because it has 20,778 exposures.

## Not ours to claim (no entry here)

- The 12 wider-net survivors published in 2026 by Backyard Worlds (arXiv 2604.01323, 2612.08216).
- The 30 catalogue-only movers in `docs/CONFIRMED_MOVERS_SPHEREX.md`. Their SPHEREx types are new, but the objects are in other people's lists.

## Log

- 2026-12-18: ledger created. Section A rows 1–6 added to the arXiv draft (Table "T-dwarf and L/T-transition candidates").
- 2026-12-18: Section B written up as an RNAAS-style draft, `paper/gaia_dr4_note/` (4 companions, 15 singles); WDS and El-Badry checks done.
- 2026-12-18: before submitting to Skydex, ran the arXiv-table sweep and a Skydex cross-match on every entry. J0840 is published (Cepeda-Arroita & Rebolo 2026); 7 of the 19 DR4 objects have prior reports. Ledger, arXiv draft and DR4 note corrected.

**Rule from now on:** before an object is called new anywhere, run `src/wide_followup.py arxiv` on it and the Skydex cross-match, as well as SIMBAD/VizieR/UltracoolSheet.
- 2026-12-18: logged on Skydex via https://github.com/macrogrants/skydex/pull/2229. The entries are `cwise-five-t-dwarfs-spherex-methane` (the five), `cwise-lt-t-dwarf-candidates-spherex` (J0640, J0907, J0227, J2344, J0656) and `gaia-dr4-first-parallax-ultracool` (8 singles + 2 companions). Each will live at skydex.org/<id>. Drafts are in `skydex/findings/`, built by `src/skydex_entries.py`. To update an entry, open a PR from the dawnstrata account that edits it, with a dated `## Corrections` line.
