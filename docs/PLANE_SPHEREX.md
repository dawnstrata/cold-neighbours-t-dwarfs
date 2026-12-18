# SPHEREx and corrected blinks for the 10 plane candidates (2026-12-18)

The ten two-epoch-confirmed plane movers (README, *Plane candidates*) went through two tests:

- **Corrected blinks:** WISE/NEOWISE 2010–2024, sky-subtracted, centroid unbiased (`src/blink.py`).
- **SPHEREx DR1 forced photometry:** the same method as for the five (`src/spherex_sed.py`). Static-position runs act as controls for the three fastest movers.

Results are in [`results/followup_plane_blink_centroids_motion.csv`](../results/followup_plane_blink_centroids_motion.csv) and [`results/highlat/followup/spherex/plane_indices.csv`](../results/highlat/followup/spherex/plane_indices.csv). The types come from the provisional calibrator relation in `src/spherex_calib.py`.

| candidate | blink motion vs CatWISE | CH4_3.3 | CH4_H | SPHEREx 4 µm vs W2 | verdict |
|---|---|---|---|---|---|
| **J065640.37−140647.3** | 194±41, 34±48 mas/yr vs 247, 20 (agrees; 4.7σ in RA) | 0.18±0.03 | **0.49±0.08** | 268 µJy vs 135 (blended) | **T-dwarf candidate, ≈T4.5** |
| J073557.42−240443.9 | no motion | 0.31 | 1.28±0.14 | 2815 vs 780 | not a T dwarf: deep 3.0 µm water-ice and 4.27 µm CO₂-ice absorption on a rising red continuum (an embedded YSO, or a star behind a dark cloud; b = −1.7°) |
| J195901.12+290127.4 | moves, disagrees | ≈0 | 0.87 | 2695 vs ≈1000 | YSO: 3 µm absorption (ice), beside a submm clump |
| J204655.63+301322.5, J045552.61+514024.0 | no motion | 0.9–1.1 (static runs noisy) | ≈1.0 | negative or noisy | no methane; artefacts |
| other five | no motion | noisy or ≈1 | ≈1 | low S/N | nothing |

![J0656 SPHEREx](plane_J0656_spherex.png)

*SPHEREx DR1 spectra, binned at 0.06 µm and normalised at 4.0–4.6 µm. Top: J0656−1406, with a J peak, 1.4 µm water, an H peak cut by methane, a suppressed 3.3 µm region and a 4 µm peak. Middle: the T4.5 J0923−1959 for comparison. Bottom: J0735−2404, an ice-absorbed red source.*

## CWISE J065640.37−140647.3: a sixth T-dwarf candidate (Galactic latitude −5.3°)

- **CatWISE:** W2 = 15.26, W1−W2 = 1.09, μ = 0.25″/yr at 8σ. AllWISE confirms the motion; the time-reversed control is clean.
- **VHS:** a counterpart 0.45″ from the CatWISE position at epoch 2014.64, J = 17.65, Ks = 17.30. J−Ks = 0.35 is a T-dwarf colour and J−W2 = 2.39. A second, red source (J = 18.76, J−Ks = 1.0, classed as a galaxy) lies 1.6″ away.
- **Pan-STARRS1:** y-only (y = 19.9; z not detected), the usual signature of a T dwarf. The README earlier listed this as "y-only object on track" without making the connection.
- **SPHEREx:**
  - The J flux, 131 ± 12 µJy, matches VHS J = 17.65 (about 140 µJy).
  - H-band methane gives CH4_H = 0.49 ± 0.08, about T4.5 (T4–T5). A galaxy blend cannot produce H-band methane absorption.
  - The 3.2–4.2 µm fluxes are about twice what W2 implies, so the 1.6″ neighbour contaminates them. CH4_3.3 = 0.18 ± 0.03 may therefore be biased low; the CH4_H index is the robust one.
- **Distance:** at T4.5, W2 gives about 32 pc and J about 41 pc, so roughly 35 pc. That makes v_tan ≈ 40 km/s.
- **Motion: the weakest link.** The NEOWISE single-exposure refit finds no significant motion. The corrected blinks give 4.7σ in RA, consistent with CatWISE, and the PS1 → VHS positions agree in RA. Overall the motion is probable but not secure.
- **Independent ground-based motion (PS1 → VHS).**
  - Positions relative to the CatWISE 2015.40 position (″, east/north):
    - PS1 y-only object PSO J104.1684−14.1131 (epoch 2012.29, 5 detections, ±0.04″): (+0.52, +0.17);
    - VHS J (2014.64): (−0.15, +0.43).
  - That gives μ = (−282, +109) mas/yr over 2.35 yr.
  - The neighbouring galaxy, measured the same way, gives a frame offset that changes this to (−186, +124) mas/yr.
  - CatWISE predicts (−247, +20). The RA motion is confirmed in direction and size at about 4σ; Dec agrees less well (about 2σ, since a y-band versus J-band centroid on a faint source is rough).
- **Novelty:** not in the UltracoolSheet within 2′, and not in the 27 discovery tables `src/bd_lists.py` searched earlier. SIMBAD is not yet re-checked (CDS was down).
- **Next:** a second VHS or UKIDSS epoch, or a deeper image, to measure the motion; then a near-infrared spectrum.

### J0656−1406: Pan-STARRS single-epoch motion (2026-12-18)

The PS1 DR2 detections within 3″ fall into two groups:
- **The static galaxy, 1.6″ south:** r, i, z (and some y) detections at about (+0.4″, −1.5″) from the CatWISE position.
- **A y-only northern component:** five detections from 2010.9 to 2013.8, which is the T-dwarf candidate.

The northern component's motion is:
- **y only:** μ = (−174 ± 99, +51 ± 99) mas/yr. The RA component points the CatWISE way (−247), but at only 1.8σ.
- **Adding the CatWISE 2015.4 position:** (−173 ± 42, −26 ± 42) mas/yr. This is partly circular, because the CatWISE position defines the frame.

So the motion is still marginal. Unlike J0840−0313, whose eight PS1 detections give a 13σ motion, J0656 needs a new deep epoch.
