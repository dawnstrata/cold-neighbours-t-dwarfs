# A wider net: L/T-transition and more distant T dwarfs (CatWISE, W1−W2 > 0.7, μ > 0.1″/yr)

*Run 2026-12-17/18. Code: `src/fetch.py`, `src/candidates.py`, `src/analyze.py` (env-parametrised), `src/wide_compare.py`,
`src/wide_followup.py`, `src/wide_blink.py`. Results: `results/wide/`.*

The original search kept CatWISE2020 sources with W1−W2 > 1.0 and total motion > 0.2″/yr. That misses most
L/T-transition dwarfs (W1−W2 ≈ 0.6–1.0) and slower, more distant T dwarfs. This run loosens the server-side cuts to
**W1−W2 > 0.7 and μ > 0.1″/yr** (motion S/N > 4 and W2 S/N > 8, as before) over the whole sky. It keeps every other
rule, and the same validation: the AllWISE time-reversed control and blind recovery of known dwarfs.

## Headline

- **Three new L/T-transition candidates.** J090730.05−055051.8 and J022721.69+134149.2 are ≈T2 from SPHEREx, at
  ≈35–46 pc. J064010.34−570748.9 is ≈T1, at ≈25–34 pc; it was recovered from the NEOWISE-failed movers (see below).
  Each is confirmed as a mover by AllWISE and in the WISE blinks, and by NEOWISE (J0640's NEOWISE motion is 8 %
  slower than CatWISE's). Each shows 3.3 µm methane in SPHEREx and has the optical/near-IR colours of an L/T dwarf.
  None is in SIMBAD, the 27 brown-dwarf/high-PM VizieR tables, the UltracoolSheet, or the 2026 discovery papers' own tables.
- **12 of the 23 final survivors turned out to be 2026 Backyard Worlds discoveries that are not yet in VizieR.**
  They are in arXiv 2604.01323 (3,000 motion-confirmed L/T candidates) and 2612.08216 (spectroscopic follow-up). This
  is an independent check of the method: an automated pipeline, with no human vetting, recovers what citizen
  scientists found by eye. It is also a warning (again) that SIMBAD and VizieR lag recent discoveries by months.
- **SPHEREx methane typing agrees with the published spectral types:** T3 → T3.5, T2 → T2.5, L9.5 → T0.5.
- **The extra parameter space costs a lot of false alarms in the Galactic plane, and much less elsewhere.** The
  NEOWISE third epoch removes them: **0 of 74** time-reversed control hits pass it.
- **Blind recovery of known L5–Y dwarfs** in the wide target population rises from **54 % to 68 %**. T0–T4.5
  recovery doubles, from 35 % to 72 %. Recovery of the original target population is unchanged (179/236 in both runs).

## What changed in the code

All changes are opt-in through environment variables. The defaults reproduce the original search exactly; this was
checked by re-running the swarm veto on the original `results/` and `results/highlat/` (30/3 and 378/14
confirmed/control, unchanged).

| | original | wide net | how |
|---|---|---|---|
| server-side W1−W2 floor | 1.0 | 0.7 | `CNS_W1W2` (`fetch.py`) |
| server-side motion floor | 0.2″/yr | 0.1″/yr | `CNS_MUMIN` (`fetch.py`) |
| tile directory | `data/tiles` | `data/tiles_wide` (git-ignored, 308 MB) | `CNS_TILES` (`fetch.py`, `candidates.py`, `analyze.py`) |
| AllWISE colour gate at the earlier epoch | W1−W2 > 0.8 | W1−W2 > 0.5 | `CNS_AW_W1W2`; default = `CNS_W1W2` − 0.2 |
| known-dwarf target population (`analyze.py`) | W1−W2 > 1.0 | W1−W2 > 0.7 | `CNS_W1W2` |
| swarm veto: movers counted | all quality movers > 0.5″/yr | only those with W1−W2 > 1 | `SWARM_W1W2 = 1.0` in `candidates.py` |

The **swarm-veto change** was needed because the wide net puts more fast movers in every field. With the original
rule this pushed three genuine movers over the "> 5 within 15′" threshold, among them the known T7.5 companion
**Gl 570D**. Counting only W1−W2 > 1 movers makes the veto independent of the colour cut. For the original search it
changes nothing. `candidates.py --reswarm` re-applies the veto to an existing `candidates_all.csv` without new queries.

Two small robustness fixes: `bd_lists.py` now skips a malformed `#Name:` line in a truncated VizieR response (it had
crashed). `wide_followup.py` reports a Data Lab/ESO query failure as *query failed* rather than *no source*.

## Numbers

| | plane (\|b\| < 10°) | high latitude (\|b\| > 10°) |
|---|---|---|
| streamed rows (whole sky, 768 tiles) | 1,568,970 | (same fetch) |
| quality-cut movers | 148,725 (original: 71,470) | 16,670 (original: 9,193) |
| AllWISE-confirmed / time-reversed control | **82 / 25** | **582 / 49** |
| … in the original cut space (W1−W2 > 1 and μ > 0.2) | 32 / 3 (original: 30 / 3) | 380 / 14 (original: 378 / 14) |
| … in the new space only | 50 / 22 (**44 %** chance rate) | 202 / 35 (**17 %**) |
| confirmed, not in SIMBAD | 46 | 171 |
| … not in 27 BD/high-PM tables or the UltracoolSheet | 45 | 124 |
| NEOWISE third epoch: forward pass | 6 | 25 |
| NEOWISE third epoch: **control pass** | **0 / 25** | **0 / 49** |
| survivors not examined in the original runs | 6 | 17 |

In the old cut space the wide run reproduces the original results almost exactly. The small excess (32 and 380, not
30 and 378) comes from the swarm-veto change. The chance rate in the new plane space is high, as expected: there,
W1−W2 = 0.7–1 is the colour of millions of reddened giants and YSOs.

**Blind recovery** (known dwarfs from SIMBAD matched to CatWISE by `known.py`, used only after selection; W2 < 15.6):

| known-dwarf population | n | wide net | original search |
|---|---|---|---|
| original target: T/Y, W1−W2 > 1, μ > 0.3″/yr | 236 | 179 (76 %) | 179 (76 %) |
| wide target: L5–Y, W1−W2 > 0.7, μ > 0.15″/yr | 389 | **264 (68 %)** | 211 (54 %) |
| … L5–L9.5 | 9 | 8 | 0 |
| … T0–T4.5 | 102 | **73 (72 %)** | 36 (35 %) |
| … T5–Y | 278 | 183 (66 %) | 175 (63 %) |
| … new space only (W1−W2 0.7–1 or μ 0.15–0.2) | 99 | 53 (54 %) | 0 |

(Few known L dwarfs pass W1−W2 > 0.7, so the L5–L9.5 row is small.)

## The 23 survivors (`results/wide/shortlist/final.csv`)

The 23 passed two epochs and NEOWISE, are not in SIMBAD, the 27 tables or the UltracoolSheet, and were not examined
in the original runs. Each was then checked against:
- Gaia DR3, 2MASS and Pan-STARRS1 on the forward and reversed tracks (`track_check.py`, `ps1_track.py`)
- Legacy Surveys DR10, VHS and UKIDSS LAS counterparts (`wide_followup.py`)
- the source tables of the 2026 arXiv discovery papers (`wide_followup.py arxiv`)
- SPHEREx DR1 forced photometry (`spherex_sed.py`; type from the calibration in `spherex_calib.py`)
- for the unpublished ones, W2 blinks with the unbiased centroid (`wide_blink.py`, which wraps `blink.py`)

None has a Gaia DR3 counterpart, as expected for brown dwarfs at these distances.

**New candidates (2 from this list; a third, J0640−5707, is in the next section):**

| CatWISE | W2 | W1−W2 | μ (″/yr) | SPHEREx CH₄(3.3) | SPHEREx type | optical / near-IR | WISE W2 blink motion (μα*, μδ; mas/yr): measured vs CatWISE |
|---|---|---|---|---|---|---|---|
| J090730.05−055051.8 | 14.86 | 0.78 | 0.19 | 0.32 ± 0.02 | T2 (T1–T2.5) | LS DR10 point source, i 23.2, z 20.2 (i−z ≈ 3); PS1 z 20.6, y 19.5; VHS J 17.38 (J−W2 = 2.5) | (+153, +76) ± (37, 50) vs (+185, +24) |
| J022721.69+134149.2 | 15.08 | 0.90 | 0.28 | 0.33 ± 0.04 | T2 (T1–T2.5) | LS DR10 point source, z 20.5 only (r 25.4); PS1 z 21.3, y 19.9 | (+191, +46) ± (37, 38) vs (+276, −1) |

Photometric distances are ≈ 45 pc from the W1−W2 relation, and ≈ 34–38 pc for a T2 absolute magnitude. Each needs a
near-IR spectrum. **All-VizieR cone (5″, at the CatWISE and J2000 positions; CfA mirror, 2026-12-18; `results/wide/shortlist/new3_vizier_any.log`):**
all three new candidates appear only in generic surveys (AllWISE, PS1, Legacy Surveys photo-z, VISTA) and in two
WISE-colour-selected lists: the R90 AGN candidates (J/ApJS/234/23) and the high-z quasar candidates (J/ApJS/275/19).
Brown dwarfs land in both because of their red W1−W2; J2049−4431, a known T7, is also in R90. No brown-dwarf,
ultracool or proper-motion catalogue lists any of them. The cone is not exhaustive (it once missed a published T7), so
the other checks matter too: SIMBAD along the 1998–2016 track, the 27 discovery tables, the UltracoolSheet, the 2026
Backyard Worlds lists (≈ 3,000 L/T candidates and 200 spectra) and the 2026 SPHEREx library of ≈ 6,000 UCDs and candidates. **Gaia DR4:** no source within 5″ of any of the
three, at the DR4 epoch (2017.5). This is expected for T dwarfs at these distances.

**Possible (1).** J065601.45−052205.9, in the plane (b = −1.4°). It has weak methane (L9.5–T1) but no PS1, Gaia or
2MASS counterpart, although its W2 is 13.3. It is more likely embedded or heavily reddened than a nearby dwarf.

**Rejected or unverified (8):**
- J1648−1413 and J1306−0659: galaxies (extended in LS DR10).
- J0455+5314: no source on the track in the W2 blinks, only nebulosity. Its 1.7″/yr CatWISE motion has fit χ² of
  500–1,800.
- J1446+1935: no motion in the blinks.
- J0942+1053: no DR10 counterpart and no SPHEREx flux.
- J0315+5832: no methane and no optical counterpart.
- J0214+6011: blend (its SPHEREx 4 µm flux is 4× what its W2 implies).
- J0534−6609: LMC field, unverified. SPHEREx was stopped: it is in the south-ecliptic-pole deep field, with thousands
  of exposures.

**Published in 2026 but not yet in VizieR (12).** All are Backyard Worlds objects:
- spectroscopic types (arXiv 2612.08216): J0749−6938 T3, J1400−1439 T2, J0716+5030 L9.5
- photometric types (arXiv 2604.01323): J0412+5924 T2, J0738−2350 T1.5, J1718+5630 T1.5, J2141+1836 T1,
  J2151+2755 T3.5, J2042+7335 T2.5, J0619−2127 T1.5, J0129−7107 T1.5, J0158−3613 T3.5

SPHEREx gives methane for every one with a clean spectrum. Its types sit 0–1.5 subtypes later than the photometric
ones. J0738−2350 (crowded plane field) gives an unphysical index.

Three white dwarfs and one known BD candidate (in SIMBAD) dropped out earlier, at the SIMBAD step: EGGR 160,
L 77-173, LSPM J0207+3331 and ULAS J0050+1443. WDs with infrared excess reach W1−W2 > 0.7, a new impostor class in
the wider colour window.

## Movers that failed the NEOWISE test (`results/wide/shortlist/nwfail_*`)

The NEOWISE test is about 80 % efficient for faint known dwarfs, so some real ones fail it. The SPHEREx methane test
does not depend on motion, so it was run on every unpublished high-latitude wide-net mover that failed NEOWISE and is
bright enough (W2 < 15.3). There were 23; 1 is in the 2026 papers. Compare 12 of 23 among the NEOWISE *passes*: the
failures are mostly not real. 21 were measured (SPHEREx; the deep-field one was skipped):

- **one shows methane: J064010.34−570748.9**
- 6 have no 4 µm flux at the predicted position (spurious motions)
- the rest have L-like or no methane

**J064010.34−570748.9** (b = −24°):
- CatWISE: W2 14.27, W1−W2 0.81, μ = (+0.019, +0.356)″/yr. AllWISE confirms it.
- **NEOWISE sees it moving at 44σ**, with (+0.015, +0.328) ± 0.005″/yr from 595 detections. It "failed" only
  because the 28 mas/yr difference from CatWISE is 3.8σ against such small errors.
- The W2 blink shows a clear northward mover (μδ = +252 ± 29 mas/yr from visit centroids).
- SPHEREx CH₄(3.3) = 0.378 ± 0.012 (CH₄_H = 1.09 ± 0.04): **≈T1** (T0.5–T1.5; calibration rms ≈ 1 subtype).
- Legacy Surveys DR10 point source 0.4″ from the predicted position: i = 22.2, z = 20.8, r > 27. No Gaia DR3; no VHS
  source in the field.
- Not in SIMBAD, the 27 tables, the UltracoolSheet or the 2026 papers.
- About 25–34 pc (T1 absolute magnitude / W1−W2 relation); v_tan ≈ 45–55 km/s.

**Lesson:** NEOWISE's "agrees with CatWISE within 3σ" rule is too strict for bright, well-measured movers. A rule
on the fractional difference (< 20 % of μ) would admit J0640 and **no** time-reversed control hit. Every other
"moves, disagrees" case, forward or control, differs by ≥ 35 % of μ.

## Null and negative results

- In the Galactic plane, loosening the cuts adds ~50 two-epoch-confirmed movers. The control predicts about 22 of
  them are chance. After NEOWISE, blinks, SPHEREx and optical checks, none survives as a credible new brown dwarf
  except one weak possibility. The one plane T dwarf found (J0412+5924) was already in Backyard Worlds.
- The NEOWISE third epoch has a blind spot. J0455+5314 "passed" because the NEOWISE fit is seeded on the CatWISE
  track and clipped at 4″, so it can follow noise and nebulosity along a spurious track. The blink centroid (fixed
  start) showed it does not move. **A NEOWISE pass alone is not enough for fast, poorly fitted movers; blink them.**

## Reproduce

```bash
export CNS_W1W2=0.7 CNS_MUMIN=0.1 CNS_TILES=data/tiles_wide
.venv/bin/python src/fetch.py --all                          # 768 tiles, ~2 h with 3 parallel workers (--pix subsets), 308 MB
for g in plane highlat; do
  [ $g = plane ] && export CNS_MINB=0 CNS_MAXB=10 || export CNS_MINB=10 CNS_MAXB=91
  export CNS_RES=results/wide/$g
  .venv/bin/python src/candidates.py && .venv/bin/python src/novelty.py && .venv/bin/python src/analyze.py
  .venv/bin/python src/bd_lists.py && .venv/bin/python src/ucs_check.py && .venv/bin/python src/neowise_track.py
done
.venv/bin/python src/wide_compare.py      # results/wide/wide_summary.json, wide_new_candidates.csv, wide_known_recovery.csv.gz
```

`wide_compare.py` also runs from the committed files alone. It reads `results/wide/plane/candidates_all_slim.csv.gz`
(a column subset; the full plane table is 41 MB and is not committed) and `results/wide/highlat/candidates_all.csv.gz`.
The shortlist checks:

```bash
.venv/bin/python src/wide_followup.py results/wide/shortlist/shortlist.csv results/wide/shortlist/optical_nir.csv
.venv/bin/python src/wide_followup.py arxiv results/wide/shortlist/shortlist.csv results/wide/shortlist/arxiv2026_sweep.csv
.venv/bin/python src/spherex_sed.py wide_J0907-0550 136.8752153 -5.8477448 0.18466 0.02430   # one per object, ~5-10 min
.venv/bin/python src/wide_blink.py J090730.05-055051.8 J022721.69+134149.2 && .venv/bin/python src/wide_blink.py --fit
```

(`blink.py` reports x motions in its east-left image frame, so the sign of its μx is flipped relative to μα*; the
table above uses μα*.) SPHEREx outputs are in `results/highlat/followup/spherex/wide_*.csv`. Indices are in `wide_only_indices.csv`, and
calibrated types in `results/wide/shortlist/spherex_types.csv`. Figure: `docs/wide_spherex.png` (the three new
candidates, with the spectroscopic T2 J1400−1439 and L9.5 J0716+5030 for comparison). Blinks: `docs/blinks_wide/`.

![SPHEREx spectra](wide_spherex.png)
