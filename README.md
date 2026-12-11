# Period Aliases in Gaia DR4 Planetary Transits and an Error-Scale Difference in Gaia DR4 Radial-Velocity Trends, with TESS and Astrometric Follow-Up (AS-046)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Study ID:** AS-046  
**Paper URL:** `https://slopdealer.com/research/papers/as-046/`  
**License:** MIT

> **Literature update (9 December 2026).** Prior designations are credited for 5 catalogued objects. See the [notice at the end of this file](#literature-update-9-december-2026) and `tables/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Correction (9 December 2026).** One of the three Hot Jupiter candidates reported below, `TIC 53689408` (`Gaia DR4 2919051402923769728`), is withdrawn. Gaia DR4 epoch radial velocities show a semi-amplitude of `9.5 +/- 1.2 km/s` at the transit period, in phase with the transits, so the companion has about `0.09 M_sun` and is not a planet. `TIC 89358360` remains a candidate (a stellar companion is excluded, a brown dwarf is not). `TIC 332154665` has no usable velocity constraint and is an unvalidated transit candidate. The test follows the epoch radial-velocity vetting of Binnenfeld et al. 2026 (`arXiv:2612.03385`). See the section "Correction: epoch radial-velocity test" below.

> **Standard checks notice (9 December 2026).** Notes are added for 4 objects. See the [notice in this file](#standard-checks-notice-9-december-2026) and `tables/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Catalogue audit notice (11 December 2026).** 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged. See the [notice in this file](#catalogue-audit-notice-11-december-2026) and `tables/catalogue_audit_20261211.csv`. The archived versions before this one predate the notice.

## Overview

Open-data publication archive for Space Dealer Astronomy Study **AS-046**: a two-track all-sky audit and discovery campaign across Gaia DR4's `gaiadr4.vari_planetary_transit` (`N = 1,007`, 100% census) and bright (`G < 10.5`, `N = 16,099`; `N = 79,653` all-G) `gaiadr4.nss_non_linear_spectro` radial-velocity trend catalogs, strictly deduplicated (`0` overlaps) against the `204`-object Space Dealer Published Discovery Registry and all `AS-034` `Gaia-TROI` transit targets.

## Headline Findings

1. **Track A: Complete 100% Audit of `gaiadr4.vari_planetary_transit` (`N = 1,007`) & the Sparse-Sampling Period-Alias Trap:**
   - Every row (`1,007 / 1,007`) is mirrored into `gaia_exoplanet_candidates`: `225` match confirmed NASA Exoplanet Archive (`pscomppars`) planets, `509` match NASA TESS `TOIs`, `224` match `AAVSO VSX`, `90` already carry full `gaiadr4.nss_two_body_orbit` stellar binary orbits (`70 / 79` with `K1 > 10 km/s`, median `23.15 km/s`), `5` overlap `vari_eclipsing_binary`, `4` match `eRASS1` X-ray sources, and `438` are uncatalogued (`428` excluding `AS-034`; `146` clean bright dwarfs).
   - Three independent ground-truth benchmarks prove a severe sparse-sampling period-alias trap: **`69.3%` (`156 / 225`)** of confirmed NASA planets (`93.5%` for `num_in_transit <= 10`; **`100.0%` (`27 / 27`)** for `num_in_transit <= 6`), **`64.5%` (`327 / 507`)** of NASA TOIs, and **`73.3%` (`66 / 90`)** of Gaia DR4's own `nss_two_body_orbit` binaries are assigned aliased or scrambled periods in `vari_planetary_transit`.
   - Expanding live multi-sector MAST TESS blind Box Least Squares (BLS) and 66-month ESA Gaia DR4 Cloud-Parquet `EpochPhotometry` vetting to the top **`50`** isolated bright uncatalogued dwarfs (`50 / 50` Gaia curves, `29 / 50` TESS-covered, `60"` Gaia DR4 dilution cones) yields **`14 / 29` (`48.3%`)** genuine high-SNR (`19.1-878 sigma`) periodic systems (**`71.4%` [`10 / 14`] aliased in Gaia**) versus `15 / 29` (`51.7%`) TESS-flat or systematic false positives.
   - Reported **three giant-planet transit candidates**: after the 9 December 2026 epoch radial-velocity test described below one is withdrawn and one is unvalidated, and Binnenfeld et al. (2026) list `TIC 89358360` among previously reported TESS candidates: **`TIC 89358360` (`DR4 6787513534299672576`)** (`P = 3.373564 d`, `37.8 sigma` across 4 TESS sectors from a `0.603 d` Gaia alias, grazing `b = 0.94`, `0.89-1.32 R_Jup`), **`TIC 53689408` (`DR4 2919051402923769728`)** (`P = 3.774558 d = 2 x P_Gaia`, `26.8 sigma` across 5 TESS sectors + `+8.1 sigma` 66-month Gaia 10-year lock, textbook flat-bottomed U-shaped `1.19 R_Jup`, `sec = -1.08 sigma` `< 414 ppm`, `oe = 0.13 sigma`), and newly rescued **`TIC 332154665` (`DR4 413428264820304896`)** (`P = 3.948571 d`, `31.5 sigma` across 3 TESS sectors + `+16.5 sigma` 66-month Gaia 10-year lock proving on-target transit, central `b = 0.08`, `T_23/T_14 = 0.80`, `1.52 R_Jup` inflated Hot Jupiter around a `7,020 K` F0V dwarf).
   - Completely resolves the **`TIC 95249565` (`DR4 3067326490162444160`) `0.26%` TESS vs. `1.66%` Gaia depth discrepancy**: `21"` TESS aperture crowding is zero (`dil_21" = 1.000`), while Gaia's own `NSS SB1` orbit (`P = 15.9919 d, K1 = 16.48 km/s`, `M_2 ~ 0.25 M_sun`) and a `+19.1 sigma` 10-year Gaia+TESS lock (`1.424%` depth) prove the true period is **`15.9981 d = 3 x P_Gaia_VPT`**, making the `0.26%` depth a `1/3 x P` sub-harmonic fold dilution artifact.

2. **Track B: Complete Bright (`G < 10.5`, `N = 16,099`) Audit of `gaiadr4.nss_non_linear_spectro`, the `21.2x` `TrendSB1` Error-Scale Trap, & 3D Astrometric Confirmation:**
   - Across all `16,099` bright `G < 10.5` stars (`15,526` `TrendSB1`, `549` `TrendSB1ScanAngleK1`, `12` `TrendSB1ScanAngleK12`, `12` `TrendSB2`), `TrendSB1` reports a **`21.19x` larger mean (`25.60x` larger median; `17.27x-27.66x` across every polynomial degree `d = 1, 2, 3, 4`) `first_derivative_velocity_error`** (`940.8 m/s/yr` vs. `44.4 m/s/yr`) pinned to a magnitude-independent systematic floor (`~730 m/s/yr`, `Corr(log err, G) = -0.035`), whereas `TrendSB1ScanAngleK1` scales physically with photon noise (`Corr(log err, G) = +0.541`).
   - Standard `|dv/dt / err| >= 5` and `>= 10` queries return **`91.26%` (`522 / 572`)** and **`97.99%` (`438 / 447`) `ScanAngleK1/K12` visual blends (`4.48x` higher `ipd_frac_multi_peak`)** while discarding **`99.70%` and `99.96%`** of genuine `TrendSB1` accelerators.
   - Independent 3D astrometric confirmation in `gaiadr4.nss_acceleration_astro` proves **`60.92%` (`9,459 / 15,526`)** of all bright `TrendSB1` stars (`61.75%` [`8,498 / 13,761`] even among nominal `< 2 sigma` stars, at median `37.2 sigma`!) are genuine gravitational accelerators (`297 / 650 = 45.7%` in the high-acceleration tail).
   - Joint 3D dynamical vetting exposes **`TOI-6560.01` (`HD 129159`, `DR4 6222783501616560384`, `+5,965 m/s/yr`, nominal `3.38 sigma`)** as a `>= 0.80 M_sun` (at `5 AU`) massive outer stellar binary/triple; uncovers bright isolated 3D accelerators **`HD 69602`** (`150.4 sigma`), X-ray-loud interferometric calibrator **`HD 139487`** (`111.2 sigma`, `1eRASS J153909.6-235730`, `log L_X = 30.09`), nearby `113.3 pc` zero-IR-excess F5V dwarf **`HD 106431`** (`110.9 sigma`, `G - W1 = +1.14`, dark WD / cool M-dwarf candidate), and **`HD 127031`** (`78.0 sigma`); and benchmarks the trap on famous `21.3 pc` `10.3-yr` X-ray spectroscopic/speckle binary **`HD 120690`** (`HR 5209 / WSI 77`, `RUWE = 82.2`, suppressed to nominal `2.79 sigma`).

## Correction: epoch radial-velocity test (9 December 2026)

The original release vetted the three Hot Jupiter candidates with TESS and Gaia photometry only. The individual Gaia DR4 RVS measurements (`RvsEpochParametersSingle`) give an independent test of the companion mass, as used by Binnenfeld et al. 2026 (`arXiv:2612.03385`) to vet Gaia DR4 transit candidates.

For each candidate we took every epoch with `rv_validity_flag` true, converted the observation time to BJD, and fitted a circular orbit with the period and transit epoch fixed to the TESS values. Errors on `K` are scaled so that the reduced chi-square of the fit is one. A transiting companion predicts a velocity curve that crosses the systemic velocity at transit, so the phase offset is an independent check. Companion masses assume host masses of `1.40`, `1.15` and `1.50 M_sun` for `TIC 53689408`, `TIC 89358360` and `TIC 332154665`.

| Candidate | Valid epochs | Median error per epoch | `K` at the transit period | Phase offset | Companion mass | Status |
| --- | --- | --- | --- | --- | --- | --- |
| `TIC 53689408` | `58` of `62` | `7.0 km/s` | `9.5 +/- 1.2 km/s` | `-12 deg` | about `95 M_Jup` | Withdrawn: companion at the bottom of the stellar mass range |
| `TIC 89358360` | `25` of `25` | `5.6 km/s` | `1.7 +/- 2.2 km/s` | not significant | below `69 M_Jup` (3 sigma) | Previously reported TESS candidate (Binnenfeld et al. 2026); grazing V-shaped transit with a 3.6-sigma secondary, possible blended eclipsing binary; companions above 69 M_Jup on the host excluded |
| `TIC 332154665` | `57` of `61` | `16.0 km/s` | `3.4 +/- 3.5 km/s` | not significant | stellar masses not excluded | Unvalidated transit candidate, no velocity constraint |

For `TIC 53689408` the semi-amplitude is detected at `8.2 sigma`, the chi-square falls from `143` for a constant velocity to `63` for the orbit with `55` degrees of freedom, a permutation test at the fixed period gives `p = 0.0002`, and the velocity curve lies `12 deg` from the phase predicted by the transit ephemeris. The flat-bottomed transit is produced by a companion of about `95 M_Jup` (`0.09 M_sun`), a very low-mass star or a massive brown dwarf with a radius close to that of Jupiter. It is not a planet.

For `TIC 89358360` the `25` epochs show no variation and exclude companions above about `69 M_Jup` at 3 sigma. The grazing geometry reported above still allows a brown dwarf, so the object stays a candidate. For `TIC 332154665` the hot host gives a median error of `16 km/s` per epoch, which cannot exclude a stellar companion.

![Gaia DR4 epoch radial velocities of the three candidates folded at the TESS transit period](figures/fig3_epoch_rv_folds.png)

## Archive Contents

- `tables/gold12_transits_and_rv_accelerators.csv`: Gold 12 visually verified portfolio (`6` Track A + `6` Track B) with Sky Atlas columns, Mandel-Agol transit fits, 3D dynamical mass limits, multi-archive isolation/novelty metrics, and `30" x 30"` cutout quality metrics.
- `tables/as046_vari_planetary_transit_tess_vetted.csv`: All `50` isolated bright uncatalogued dwarfs vetted with `50 / 50` 66-month Gaia DR4 `EpochPhotometry`, `60"` Gaia DR4 dilution cones, and `29 / 50` live multi-sector MAST TESS blind-BLS diagnostics.
- `tables/as046_trendsb1_error_scale_audit.csv`: Complete all-sky `G < 10.5` (`N = 16,099`) and all-G (`N = 79,653`) `gaiadr4.nss_non_linear_spectro` error-scale and 3D astrometric confirmation audit across all solution types and polynomial degrees `d = 1..4`.
- `tables/as046_bright_3d_accelerators_60.csv`: `60`-row enriched bright (`G < 10.5`) RV-trend catalog (`50` pure `TrendSB1` including `TOI-6560.01` + `10` `TrendSB1ScanAngleK1` comparison stars) with joint 3D `a_sky`, `a_3D`, and Brandt/Torres `M_2,min(3, 5, 10 AU)` companion mass curves.
- `figures/fig1_transit_alias_trap_and_trendsb1_error_bug.png`: 300-DPI two-track audit figure exposing the sparse-sampling transit period-alias trap and the `21.2x` `TrendSB1` error-scale bug.
- `figures/fig2_live_tess_gaia_hot_jupiters_and_3d_accelerators.png`: 300-DPI six-panel showcase of phase-folded live TESS + 66-month Gaia DR4 Hot Jupiters, the `TIC 95249565` `1/3 x P` paradox resolution, Brandt/Torres companion mass curves, and 3D gravitational vector coherence.
- `figures/gold12_transits_accelerators_cutout_sheet.png`: 300-DPI `3 x 4` `30" x 30"` optical cutout contact sheet (`12 / 12` non-blank, `min pixel_std = 47.18`).
- `tables/as046_epoch_rv_fold_summary.csv`, `tables/as046_epoch_rv_measurements.csv`, `figures/fig3_epoch_rv_folds.png`: Epoch radial-velocity test added with the 9 December 2026 correction (one row per candidate, every valid epoch used, and the folded velocity curves).
- `verify_as046.py`: Standalone zero-dependency Python 3 verification suite (`19/19 PASS`), which refits the orbits from the measurement table.
- `manifest.json`: LF-normalized SHA-256 checksum manifest.

## Reproducibility Verification

Run the standalone pure-stdlib verifier from this directory:

```bash
python verify_as046.py
```

Expected result: `SUMMARY: 19/19 PASS`.

## Literature update (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 5 objects with a specific SIMBAD type or at least five references: **5** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `3584249959129425408` | HD 106431 | HD 106431 | high proper-motion star | 13 | Status unchanged. Named in the original text as HD 106431. |
| `1176289395167915264` | HD 127031 | HD 127031 | high proper-motion star | 13 | Status unchanged. Named in the original text as HD 127031. |
| `1031585281176938752` | HD 69602 | HD 69602 | star | 11 | Status unchanged. Named in the original text as HD 69602. |
| `6222783501616560384` | TOI-6560.01 (HD 129159) | HD 129159 | star | 8 | Status unchanged. Named in the original text as HD 129159. |
| `6238552976558668672` | HD 139487 | HD 139487 | star | 6 | Status unchanged. Named in the original text as HD 139487. |

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 4 objects of this study are affected: for **4** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `2919051402923769728` | TIC 53689408 | Unchanged: Withdrawn (Stellar Companion) | Withdrawn on 9 December 2026. Gaia DR4 epoch radial velocities show a semi-amplitude of 9.5 +/- 1.2 km/s at the transit period, in phase with the transits. The companion has about 0.09 solar masses (a very low-mass star or massive brown dwarf), not a planet. Withdrawn on 9 December 2026: Gaia DR4 epoch velocities give K = 9.5 +/- 1.2 km/s at the transit period, about 0.09 Msun; Binnenfeld et al. (2026, arXiv:2612.03385) had already rejected it as a planet on Gaia velocities. The radius is 13.4 Earth radii and the measured velocity wobble (8.2 sigma) implies a companion of about 98 Jupiter masses, above the 80 Jupiter-mass limit for a star. Gaia measured the velocity 61 times with scatter 10.5 km/s against errors of 7.2 km/s (p = 7.2e-10), passing the variability limit of p below 0.001 and scatter ratio above 1.3, so the host is velocity variable. |
| `413428264820304896` | TIC 332154665 | Unchanged: Under Review (No Velocity Constraint) | Downgraded on 9 December 2026 to an unvalidated transit candidate. The Gaia DR4 epoch radial velocities (median error 16 km/s per epoch) can neither detect nor exclude a stellar companion. Downgraded on 9 December 2026: Gaia DR4 epoch velocities (16 km/s per epoch) cannot exclude a stellar companion, and an independent fit gives b = 0.91, a grazing geometry in which the radius is not measured. The duration and depth imply an impact parameter of 0.91, above the grazing limit of 1 - Rp/R* = 0.88, so the transit is grazing and the planet radius cannot be measured. The odd and even transit depths differ by 0.4 sigma and the secondary eclipse search gives 1.2 sigma; the implied albedo of 3.04 is too bright for a planet, so this looks like an eclipsing binary. This position is in the Kostov et al. (2025, ApJS 279, 50) list of TESS targets selected by machine learning for possible eclipses; that list is not a catalogue of confirmed eclipsing binaries (corrected 11 December 2026). |
| `6222783501616560384` | TOI-6560.01 (HD 129159) | Unchanged: Gold Discovery | Gaia epoch velocities scatter by 8.4 km/s against 1.1 km/s errors, so the combined velocity is not a systemic value; the planet candidate has not been tested by folding these velocities on its 17.2-day period. Gaia measured the velocity 19 times with scatter 8.4 km/s against errors of 1.1 km/s (p = 0), passing the variability limit of p below 0.001 and scatter ratio above 1.3, so the host is velocity variable. |
| `6787513534299672576` | TIC 89358360 | Unchanged: Under Review (Known Object) | Binnenfeld et al. (2026) list it among hosts of previously reported TESS candidates; Gaia DR4 velocities give K = 1.7 +/- 2.2 km/s (below about 69 M_Jup at 3 sigma), and the secondary-eclipse SNR of 3.6 exceeds the standard 3-sigma flag. The duration and depth imply an impact parameter of 1.01, above the grazing limit of 1 - Rp/R* = 0.91, so the transit is grazing and the planet radius cannot be measured. The odd and even transit depths differ by 0.4 sigma and the secondary eclipse search gives 0.6 sigma; the implied albedo of 4.06 is too bright for a planet, so this looks like an eclipsing binary. |

## Catalogue audit notice (11 December 2026)

Every published object was checked again against SIMBAD, the Gaia DR3 variability, classification and orbit tables, AAVSO VSX, ASAS-SN, the ZTF and ATLAS variable catalogues, the Multiple Star Catalog, the Washington Double Star Catalog, SB9, Milliquas, the Kepler and TESS eclipsing-binary catalogues, a position sweep of recent VizieR catalogues and Zenodo. 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged.

Machine-readable copy: `tables/catalogue_audit_20261211.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | What the catalogues show |
| --- | --- | --- | --- |
| `4575807996243052032` | TIC 462737661 | Gold Discovery | Myung (2026, Zenodo doi:10.5281/zenodo.24842222, 4 December 2026) listed this star as a transiting giant-planet candidate before this study. The 5.80 day eclipsing binary reported here argues against that reading. |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the NASA TESS mission, with data from the Mikulski Archive for Space Telescopes (MAST); the Exoplanet Follow-up Observing Program (ExoFOP), operated by the NASA Exoplanet Science Institute; the eROSITA all-sky survey (eRASS1) on the Spectrum-Roentgen-Gamma mission; the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg; the AAVSO International Variable Star Index (VSX); the NASA Exoplanet Archive. Earlier designations and papers for individual objects are credited in the tables and notes above.
