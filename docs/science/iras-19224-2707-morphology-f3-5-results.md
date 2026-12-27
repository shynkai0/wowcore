# WOW-001 — IRAS 19224-2707: F3.5 astrometric and morphology results

**Branch:** `research/bootstrap-foundation`  
**Analysis date:** 2026-12-27  
**Status:** astrometric overlay calculated; morphology of the original MAMA plate remains unresolved because the raw image could not be retrieved in this run.

## Executive result

The catalogue geometry confirms a crowded field with at least two distinct USNO objects. Gaia DR3 source `6765778040549357696` is only **0.547″** from USNO-B1.0 `0629-1065399` / NOMAD `0629-1139799`, while the USNO object cited in Gontcharov (2011), `0629-1065389` / `0629-1139789`, is **5.104″** from that Gaia source. The IRAS PSC centroid is **5.150″** from the Gaia primary.

The positions all fall well inside the IRAS PSC 95% positional ellipse (semi-axes 27″ × 18″, PA 83°). Therefore, IRAS astrometry alone cannot distinguish which optical object contributes to the infrared source.

The 2011 paper's Figure 8.6 identifies a `MAMA.R.ESO` image, 59.27″ × 51.09″, with a 5″ scale bar and an arrow marking the candidate. A claimed 10″ feature would span two scale bars and about 16.9% of the image width / 19.6% of its height. This is a scale conversion, **not a measurement that the feature is real**.

The live attempt to retrieve the original MAMA image failed at the archive proxy/tunnel layer. No pixel-level PSF fit, surface-brightness profile, or independent morphology confirmation can honestly be reported yet. The visualizations attached to this phase are astrometric plots from catalogue coordinates, not astronomical photographs.

## 1. Astrometric coordinate frame

Reference coordinate (Gontcharov rounded position):
- RA = 291.3958333333°
- Dec = −27.0327777778°

Offsets use the local tangent-plane approximation:
`x_E = (RA - RA_0) cos(Dec_0) × 3600` arcsec  
`y_N = (Dec - Dec_0) × 3600` arcsec

Positive x is east; positive y is north. The approximation is adequate at these few-arcsecond separations.

## 2. Catalogue positions and separations

| Object | East offset | North offset | Separation from published position |
|---|---:|---:|---:|
| IRAS PSC 19224-2707 | −5.645″ | +0.345″ | 5.655″ |
| Gaia DR3 6765778040549357696 | −0.810″ | −1.429″ | 1.643″ |
| Gaia DR3 6765778040549360128 | −7.329″ | +1.651″ | 7.512″ |
| USNO-B1.0 0629-1065399 | −0.989″ | −0.912″ | 1.345″ |
| USNO-B1.0 0629-1065389 | −4.558″ | +2.037″ | 4.992″ |
| AllWISE J192534.81-270157.6 | −2.535″ | +0.311″ | 2.554″ |

Pairwise separations relevant to source identity:

| Pair | Separation |
|---|---:|
| Gaia primary ↔ USNO 1065399 | **0.547″** |
| Gaia primary ↔ USNO 1065389 | **5.104″** |
| USNO 1065399 ↔ USNO 1065389 | **4.629″** |
| Gaia primary ↔ AllWISE | 2.450″ |
| Gaia primary ↔ IRAS PSC centroid | 5.150″ |
| Gaia primary ↔ Gaia secondary | 7.209″ |

Interpretation: the optical object nearest the rounded Gontcharov coordinate is Gaia/PS1 and the USNO 1065399 identity, not the distinct USNO 1065389 object explicitly cited in the paper. The original arrow in Figure 8.6 still must be registered against the original image before the paper's intended source can be assigned conclusively.

## 3. IRAS positional ellipse test

IRAS PSC 95% error ellipse:
- semi-major axis (a = 27″)
- semi-minor axis (b = 18″)
- position angle (PA = 83°), measured east of north
- ellipse center: IRAS PSC centroid

For a source offset ((Delta E,Delta N)) from the IRAS centroid:
- major-axis coordinate (u = Delta E sin(PA) + Delta N cos(PA))
- minor-axis coordinate (v = Delta E cos(PA) - Delta N sin(PA))
- normalized elliptical radius (q = sqrt((u/a)^2 + (v/b)^2))

A source is inside the quoted ellipse when (q ≤ 1).

| Object | Major-axis offset | Minor-axis offset | q | Inside 95% ellipse? |
|---|---:|---:|---:|---|
| Gaia primary | +4.582″ | +2.350″ | 0.214 | Yes |
| Gaia secondary | −1.512″ | −1.502″ | 0.100 | Yes |
| USNO 1065399 | +4.468″ | +1.814″ | 0.194 | Yes |
| USNO 1065389 | +1.285″ | −1.547″ | 0.098 | Yes |
| AllWISE | +3.082″ | +0.413″ | 0.116 | Yes |

All candidate objects are comfortably inside the IRAS positional uncertainty. This is why nearest-neighbour matching cannot establish the physical counterpart.

## 4. Angular scale and image sampling

Gontcharov Figure 8.6 gives a 59.27″ × 51.09″ frame and a 5″ scale bar.

- 10″ claimed feature / 5″ scale bar = **2.0 scale-bar lengths**.
- 10″ / 59.27″ = **16.87%** of frame width.
- 10″ / 51.09″ = **19.57%** of frame height.
- The 0.547″ Gaia–USNO 1065399 separation is much smaller than one DSS pixel.
- At 1.0″/pixel (DSS second-generation sampling), 10″ spans about 10 pixels and 0.547″ spans 0.55 pixel.
- At 1.7″/pixel (DSS first-generation sampling), 10″ spans about 5.88 pixels and 0.547″ spans 0.32 pixel.
- The 4.629″ separation between the two USNO sources spans about 4.63 pixels at 1.0″/pixel or 2.72 pixels at 1.7″/pixel.

These are sampling ratios, not guaranteed resolving power. The effective PSF, plate quality, scan sampling, crowding, and centroid errors determine whether sources can actually be separated.

## 5. Visual deliverables

Two reproducible astrometric plots were generated for this phase:
- Wide field: catalogue positions and IRAS 95% error ellipse.
- Central zoom: relative source geometry and a 10″ diameter reference circle.

They are **not** DSS, PS1, or MAMA pixel data. The 10″ circle only visualizes the scale of the claim.

## 6. Morphology status

**Verdict: UNRESOLVED — not confirmed and not disproved.**

The original MAMA plate remains the decisive image. Until its pixels are obtained and calibrated:
- do not label the 10″ feature a confirmed nebula;
- do not assign the high proper motion of USNO 1065389 to the Gaia/PS1 primary;
- do not identify the candidate as a supernova remnant;
- do not use the morphology as evidence for a radio emitter or for the Wow! signal.

The 2011 proceedings explicitly state that the papers were not peer-reviewed. The candidate paper also says there were no radio observations of IRAS 19224-2707 and that the ~100 Jy value at 1420 MHz was extrapolated from infrared data.

## 7. Next required operation

1. Retrieve the original POSSE / ESO-MAMA scan, preserving FITS headers and checksums.
2. Retrieve independent DSS2-red and Pan-STARRS DR2 FITS cutouts.
3. Register all images to Gaia DR3, using several local reference stars rather than one object.
4. Reproduce the 59.27″ × 51.09″ field and locate the exact arrow-marked source.
5. Fit local PSFs and compare point-source, blended-source, and extended-emission models.
6. Report the measured FWHM, ellipticity, position angle, integrated flux, local background, and uncertainties.

## References

- Gontcharov (2011), Figure 8.6 and section 8.7: https://fireras.su/126/docs/stpetersburg.pdf
- MAST DSS sampling and retrieval documentation: https://stdatu.stsci.edu/dss/retrieval.html
- Pan-STARRS image cutout documentation: https://outerspace.stsci.edu/spaces/PANSTARRS/pages/298812251/PS1%2BImage%2BCutout%2BService
- POSSE / ESO-MAMA service record: https://vao.stsci.edu/directory/getRecord.aspx?id=ivo://padc.obspm.astro/esor/q/i

**F3.5 conclusion:** astrometry is reproducibly quantified; morphology remains unresolved because the original image data were not retrieved. No artificial or simulated morphology is presented as an observation.
