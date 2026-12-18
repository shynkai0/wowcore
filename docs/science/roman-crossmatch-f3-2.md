# WOW-001 — Roman / MAST cross-match F3.2

**Status:** archive-footprint screening complete; no Roman commissioning footprint overlaps either Wow! field or the seven F3 candidates. A direct live MAST cone-search API response is still required before describing the entire Roman archive as empty at these coordinates.
**Branch:** `research/bootstrap-foundation`
**Date:** 2026-12-15

## 1. Objective

Determine whether public Nancy Grace Roman Space Telescope commissioning images can be cross-matched against the two updated Big Ear fields and the seven F3 candidate coordinates.

The correct MAST collection is `roman_wfi`; Roman WFI-specific products should be searched through the mission-specific MAST interface (`MastMissions` / WFI Search), not only the generic multi-mission portal.

## 2. Data availability and search method

Roman commissioning products became public in MAST on 2026-12-08. The currently available WFI products include Prompt Detector and Skycell images and catalogs; products are mutable as calibration and processing are updated. Roman science operations are scheduled to begin 2027-01-01.

Official MAST documentation recommends `astroquery.mast.MastMissions(mission='roman_wfi')` (Astroquery >=0.4.12) for programmatic searches. The WFI Search UI is the alternative for small queries. A reproducible live query should use both Wow! field centers and each candidate coordinate, request a small cone radius (e.g. 5 arcmin for candidate-level checks and 1 degree for field-level checks), retrieve the observation footprints, and then retrieve image/catalog products only for true overlaps.

This report screens the official published Roman commissioning dataset inventory and survey footprints. It does **not** claim to have executed a live POST query against the MAST API; the direct API query remains a follow-up validation step.

## 3. Roman commissioning coverage result

The official commissioning inventory publishes WFI field centers and describes the footprints. The closest published commissioning pointing to the Wow! candidate region is the High-Latitude Wide-Area Survey (HLWAS) tiling test:

- CAR-920, PID 1086
- WFI center: RA 312.26°, Dec −19.94° (J2000)
- 32 visits, 96 exposures, F106, 2.9 hours
- Observations obtained 2026-10-09
- Some PSFs were streaked because of degraded attitude control.

For each F3 candidate, the nearest published commissioning field center is CAR-920. Approximate great-circle center-to-center separations:

| F3 candidate | Separation from CAR-920 center |
|---|---:|
| HIP 95865 | 19.446° |
| 2MASS 19281982-2640123 | 19.686° |
| V905 Sgr | 19.699° |
| NVSS B192505-265140 | 19.743° |
| TYC 6884-2359 | 19.836° |
| IRAS 19224-2707 | 20.374° |
| HD 182460 | 20.385° |

These are distances to the **field center**, not distances to individual detector footprints. The gap is many degrees, whereas a Roman WFI pointing covers a sub-degree-scale field. Therefore none of these candidates can be examined in the published commissioning images, and the Roman images cannot provide a new positional counterpart in the Wow! field at this time.

Other documented commissioning fields (Galactic Center/Bulge, Orion, Kepler, COSMOS, EDFS, Carina, Fornax A, Abell 3128, NGC 1433, NGC 300, LMC, standard-star fields, and PFAC deep fields) are also far from the Wow! coordinates.

## 4. Future Roman survey coverage

The Roman Galactic Plane Survey is not a solution for this field under its current recommended footprint:

- The main disk element is typically limited to Galactic latitude |b| <= 2°.
- The bulge extensions reach approximately |b| = 6°.
- The Wow! field is around Galactic l ≈ 11.6°, b ≈ −18.9°.

Thus the Wow! field lies well outside the published GPS footprint. Roman could still observe it through a future General Astrophysics proposal or a changed survey plan, but current GPS documentation does not promise coverage there.

## 5. Candidate conclusion

There are two different rankings that must not be conflated:

1. **Closest candidate to the Wow! signal field:** IRAS 19224-2707 remains the best positional match to the positive/east Big Ear field, at approximately 5.36 arcmin from its updated center. Its physical case remains weak because the historical ~100 Jy radio estimate was extrapolated from infrared measurements; it is not a measured 1.4-GHz radio flux.
2. **Closest candidate to a published Roman commissioning field center:** HIP 95865 is nearest to CAR-920, at approximately 19.446°. This does not indicate an association with Roman data; it is simply the smallest separation among the seven candidate coordinates to that unrelated commissioning field.

**No Roman-derived candidate can currently be named.** The most defensible candidate in the existing Wow! positional screen remains IRAS 19224-2707, but it is a positional candidate, not an identified emitter.

## 6. Next executable steps

1. Run direct live cone searches against MAST WFI Search / `MastMissions(mission='roman_wfi')` for both Wow! centers and all seven candidate coordinates.
2. Save raw MAST query responses, observation IDs, footprint polygons, product lists, and query timestamps in the WOW-001 repository.
3. If a future Roman pointing overlaps the field, download calibrated L2 images and L4 catalogs; cross-match detections against Gaia DR3, 2MASS, WISE, and radio catalogs.
4. For immediate candidate work, prioritize non-Roman archival data (Gaia DR3, VISTA/VVV where covered, WISE/IRAS, NVSS, RACS, VLASS, HI4PI/GASS and maser catalogs).

## 7. References

- MAST Roman Archive Manual — WFI Science Data Products: https://outerspace.stsci.edu/spaces/Roman/pages/473858406/WFI+Science+Data+Products+in+MAST
- MAST Roman Archive Manual — Quick Start Guide: https://outerspace.stsci.edu/spaces/Roman/pages/473858394/Quick+Start+Guide
- Roman Commissioning — Image Mosaics Datasets: https://roman-docs.stsci.edu/roman-news-hub/roman-commissioning-datasets/image-mosaics-datasets
- Roman Commissioning — Deep Imaging and Spectroscopy: https://roman-docs.stsci.edu/roman-news-hub/roman-commissioning-datasets/deep-imaging-and-spectroscopy-datasets
- Roman Commissioning — High-Cadence Time Series: https://roman-docs.stsci.edu/roman-news-hub/roman-commissioning-datasets/high-cadence-time-series-datasets
- Roman Commissioning — Photometric and Astrometric Performance: https://roman-docs.stsci.edu/roman-news-hub/roman-commissioning-datasets/photometric-and-astrometric-performance-datasets
- Roman Galactic Plane Survey: https://roman-docs.stsci.edu/roman-community-defined-surveys/galactic-plane-survey
- F3 candidate screening: https://github.com/shynkai0/wowcore/blob/research/bootstrap-foundation/docs/science/candidate-screening-f3.md
