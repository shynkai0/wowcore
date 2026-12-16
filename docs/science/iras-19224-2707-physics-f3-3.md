# WOW-001 — IRAS 19224-2707: propagation geometry and physical feasibility

**Phase:** F3.3 preliminary candidate physics  
**Branch:** `research/bootstrap-foundation`  
**Status:** calculations executed; source identity, distance, radial velocity and radio emission remain unverified.

## Executive result

IRAS 19224-2707 is the nearest historical candidate to the September 2026 PHL positive/east field center among the F3 shortlist: **5.356 arcmin**. The candidate is identified in Gontcharov (2011) with USNO-B1.0 0629-1065389 and NOMAD 0629-1139789. Gontcharov proposed an old supernova remnant / rotating radio transient, reported a roughly 10-arcsec nebular feature and inferred a proper motion near 0.2 ± 0.1 arcsec/year from comparisons between catalog positions.

These are historical claims, not a modern validated Gaia identification. Crucially, Gontcharov states that the source had **no radio observations**; the approximately 100 Jy value at 1.42 GHz was extrapolated from infrared photometry. The candidate therefore has no measured 1420-MHz flux, no confirmed distance/parallax, and no measured radial velocity in the evidence located for this analysis.

**Conclusion:** the candidate is geometrically interesting but not yet a physically demonstrated source of the Wow! event. No unique three-dimensional propagation route can be reconstructed until its distance and astrometry are validated.

## 1. Astrometric geometry

Candidate coordinates from Gontcharov (2011), Table 8.1:
- RA = 19h 25m 35s
- Dec = −27° 01′ 58″
- Frame = J2000

Two Wow! positive/east centers must remain in the analysis because the sources disagree:
- PHL data page (updated September 2026): RA 19h 25m 26s, Dec −26° 57′.
- Méndez et al. (2025), refined fit: RA 19h 25m 02s, Dec −26° 57′ 18″.

Using tangent-plane offsets (east = ΔRA cos(mean Dec), north = ΔDec):
- Against PHL September 2026 center: east +2.005′, north −4.967′, separation **5.356′**.
- Against Méndez et al. 2025 refined center: east +7.351′, north −4.667′, separation **8.707′**.

This 3.35-arcmin difference in separation is dominated by the 24-second RA difference between the published field centers. The discrepancy must be resolved against the underlying pointing calibration before the candidate's beam coupling is used as strong evidence.

### Approximate beam screen only

If one provisionally maps the Big Ear 8′ × 40′ HPBW to east/north axes and uses an elliptical Gaussian:
`G = exp[-4 ln(2) ((east/8′)^2 + (north/40′)^2)]`
the proxy scores are:
- PHL 2026 center: **0.8050**
- Méndez 2025 center: **0.09266**

These are not probabilities or measured antenna efficiencies. Big Ear's quoted axes are azimuth × zenith angle, not a fixed RA/Dec ellipse. A historical pointing transformation and dual-horn beam model are required. Do not use these scores to claim an 80.5% chance of association.

The 2025 paper constrains the apparent source size to ≤1.9 ± 0.1 arcmin. Gontcharov's roughly 10-arcsec nebular feature is smaller than that limit, but the feature's nature and association are unverified.

## 2. Radio-frequency and Doppler calculations

Inputs:
- Reconstructed Wow! peak frequency: `nu_obs = 1420.7256 MHz` (F1).
- Neutral hydrogen 21-cm rest frequency: `nu_0 = 1420.40575177 MHz`.
- Channel bandwidth: 10 kHz.
- Speed of light: 299,792.458 km/s.

Radio-convention geocentric velocity:
`v_radio = c (nu_0 - nu_obs) / nu_0 = −67.5075 km/s`

Approximate velocity width represented by one 10-kHz channel:
`Δv ≈ c × (0.010 MHz / 1420.7256 MHz) = 2.1101 km/s`
Half-channel uncertainty is approximately ±1.055 km/s.

Wavelength:
`λ = c / nu_obs = 0.211014 m` (21.10 cm).

The existing F2 frame corrections give:
- Heliocentric velocity: **−84.3972 km/s** (positive/east horn solution).
- LSR velocity: **−74.0962 km/s** (positive/east horn solution).

These are velocities inferred for the **Wow! event**, not measurements of IRAS 19224-2707. No direct radial velocity for the IRAS candidate was found in the sources reviewed. It is therefore invalid to say that the candidate kinematically matches the event until its own spectrum/velocity is measured.

## 3. Propagation path and light-travel time

The only defensible path at present is a straight line of sight from the candidate's apparent sky position toward Earth. The source's distance is unknown; therefore path length and light-travel time are unknown.

Gontcharov described the source as being at least hundreds of parsecs away. To show how distance controls the answer, the following are **scenarios**, not measured distances:

| Assumed distance | Light travel time | Approximate emission epoch for arrival in 1977 |
|---:|---:|---:|
| 300 pc | 978.5 light-years | circa 999 CE |
| 500 pc | 1,630.8 light-years | circa 346 CE |
| 1,000 pc | 3,261.6 light-years | circa 1285 BCE |

The propagation sequence is:
1. Hypothetical emission near IRAS 19224-2707.
2. Propagation through the interstellar medium at approximately light speed.
3. Arrival at Earth on 1977-08-16 03:16 UTC.
4. Reception by the Big Ear telescope in Ohio.

No relay, intermediate object, or encoded message can be inferred from the current data. The signal's six printed tokens are receiver intensity codes, not a decoded communication payload.

## 4. Proper motion consistency test

Gontcharov's historical estimate is `μ ≈ 0.2 ± 0.1 arcsec/year`. If that estimate is real, the transverse velocity is:
`v_t = 4.74047 × μ(arcsec/year) × d(pc) km/s`

| Assumed distance | (v_t) at μ = 0.2″/yr | Range for μ = 0.1–0.3″/yr |
|---:|---:|---:|
| 300 pc | 284.4 km/s | 142.2–426.6 km/s |
| 500 pc | 474.0 km/s | 237.0–711.1 km/s |
| 1,000 pc | 948.1 km/s | 474.0–1,422.1 km/s |

These are high transverse speeds, potentially compatible with a runaway compact remnant at some distances, but they do not prove a supernova origin. The proper-motion estimate came from old cross-catalogue coordinate comparisons, not a validated Gaia solution. The object must first be cross-identified with modern astrometry, and its motion propagated back to epoch 1977.

If the reported 10″ nebular feature is real and associated with the object, its projected linear diameter would be:
- 0.0145 pc at 300 pc;
- 0.0242 pc at 500 pc;
- 0.0485 pc at 1,000 pc.

Again, these are distance-scaled illustrations, not a measured physical size.

## 5. Isotropic-equivalent radio power

The 2025 Wow! reanalysis estimates peak flux density `Sν ≥ 256 ± 63 Jy`. For a deliberately simplified isotropic emitter with a flat spectrum across 10 kHz:
`P_band = 4π d² Sν Δν`

Using 256 Jy as the nominal input gives:
`P_band = 3.0630 × 10^14 × d(pc)² W`

| Assumed distance | Nominal isotropic-equivalent power | Nominal energy over 72 s |
|---:|---:|---:|
| 300 pc | 2.757 × 10^19 W | 1.985 × 10^21 J |
| 500 pc | 7.658 × 10^19 W | 5.513 × 10^21 J |
| 1,000 pc | 3.063 × 10^20 W | 2.205 × 10^22 J |

For the 256 ± 63 Jy flux interval (193–319 Jy), the corresponding power intervals are:
- 300 pc: 2.078–3.435 × 10^19 W.
- 500 pc: 5.773–9.542 × 10^19 W.
- 1,000 pc: 2.309–3.817 × 10^20 W.

**Interpretation limits:** this is not a measured luminosity of IRAS 19224-2707. It is the isotropic-equivalent power that a hypothetical source at each assumed distance would need to produce the observed Wow! flux across 10 kHz. If the emission is beamed, true emitted power can be lower. The 72 seconds are the telescope's observed event window/beam transit, not a proven intrinsic emission duration; the energy values are illustrative only.

## 6. The historical 100-Jy claim

Gontcharov estimated approximately 100 Jy at 1.42 GHz by extrapolating the source's infrared spectral trend. He explicitly stated that no radio observations of IRAS 19224-2707 were available.

The ratio between the revised Wow! flux estimate and this extrapolation is:
`256 Jy / 100 Jy = 2.56`.

This ratio does not establish a match. The 100-Jy value is not a radio measurement, and it is not known whether the source can produce a transient enhancement, a narrow spectral line, or a burst with the required temporal profile.

## 7. Comparison with physical hypotheses

### Gontcharov's old-supernova-remnant / rotating-radio-transient idea
Supporting clues are the historical claim of a small nebular feature and a possibly high proper motion. Missing evidence includes modern object identification, parallax, reliable proper motion, expansion measurement, a confirmed remnant classification, pulsations, radio continuum spectrum, and any detected transient at 1.4 GHz.

### 2026 compact cold H I / HISS proposal
The 2026 HISS paper proposes a compact cold neutral-hydrogen cloud and a transient brightening mechanism, potentially triggered by a separate high-energy transient. IRAS 19224-2707 could at most be a possible trigger/remnant candidate in such a scenario; no evidence currently links it to a compact H I cloud, magnetar flare, or the 1977 event.

A decisive H I test requires a cloud at the Wow! line-of-sight velocity (approximately −74 km/s LSR under F2), with line width no greater than about 10 kHz, compact angular structure, and suitable transient behavior. The IRAS candidate's own velocity is unknown.

## 8. Verdict

- **Angular proximity:** interesting, 5.356′ from the PHL September 2026 east-field center; 8.707′ from the 2025 refined center.
- **Beam compatibility:** unresolved because the pointing centers differ and the current Gaussian proxy is not a true Big Ear beam model.
- **Distance / travel time:** unknown; only conditional scenarios are possible.
- **Proper motion:** a historical, unverified estimate; if true, implies high transverse speed at hundreds of parsecs.
- **Radio emission at 1420 MHz:** no direct measurement located.
- **Radial velocity:** unknown for the candidate; cannot compare to the Wow! event's −74.10 km/s LSR value.
- **Energy requirement:** can only be parameterized by assumed distance and isotropic emission.
- **Communication/technosignature:** no decoded message, carrier modulation, or technological evidence has been demonstrated.

**Current classification: positional candidate with a speculative natural-remnant hypothesis; not an identified Wow! source.**

## 9. Required next observations / queries

1. Resolve the IRAS–USNO–NOMAD cross-identification with Gaia DR3 using a proper-motion-aware search around the historical coordinates.
2. Query Gaia DR3 for parallax, proper motion, RUWE, astrometric excess noise, and epoch-2016 position; propagate to 1977 with covariance.
3. Retrieve the original ESO/DSS image and modern optical/IR images to verify the reported 10″ nebula and determine whether it is extended, blended, or a plate artifact.
4. Search NVSS, RACS, VLASS, SUMSS/MGPS, and other radio archives at the exact counterpart position; distinguish catalogue continuum detections from transient upper limits.
5. Search HI4PI/GASS and higher-resolution Galactic H I surveys at the line of sight; inspect velocity channels near −74 km/s LSR and measure angular compactness and line width.
6. Search pulsar, RRAT, SNR, X-ray transient, and maser catalogues for an independently identified counterpart.
7. Reconstruct Big Ear's historical azimuth/zenith-angle beam response using the event epoch and both candidate horn positions.

## 10. Reproducibility

- Script: `tools/analyze_iras_candidate.py` (standard library only).
- It prints a JSON object containing the astrometric offsets, approximate beam proxy, frequency/velocity/wavelength, conditional distance/light-time scenarios, proper-motion velocities, angular-to-linear nebula sizes, and isotropic-equivalent radio power/energy.
- The script intentionally leaves candidate distance, radial velocity, and 1.42-GHz flux as null because no validated measurement was found.
- The script is deterministic and uses explicit constants from the references below.

## References

- Gontcharov (2011), Chapter 8, *Probable natural sources of the "Wow!" radio signal*, pp. 151–152. Editors state the proceedings papers were not peer-reviewed: https://fireras.su/126/docs/stpetersburg.pdf
- Méndez et al. (2025), *Arecibo Wow! II: Revised Properties of the Wow! Signal from Archival Ohio SETI Data*, frequency/flux/position/velocity: https://arxiv.org/abs/2508.10657
- Arecibo Wow! Project, updated field centers (September 2026): https://phl.upr.edu/wow/data
- Méndez et al. (2026), *Arecibo Wow! I. An Astrophysical Explanation for the Wow! Signal*, cold H I / HISS model: https://doi.org/10.3847/1538-4357/ae8d24
- IRAS Point Source Catalog v2.0, positional uncertainty model: https://heasarc.gsfc.nasa.gov/W3Browse/iras/iraspsc.html
- SIMBAD description and cross-identification caveats: https://simbad.harvard.edu/simbad/
- NVSS survey specifications: https://www.cv.nrao.edu/NVSS/NVSS.html
