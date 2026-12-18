# WOW-001 — IRAS 19224-2707: modern identity and astrometry (F3.4)

**Phase:** F3.4 — Gaia DR3 cross-identification and historical-position validation  
**Branch:** `research/bootstrap-foundation`  
**Status:** live Gaia DR3, Pan-STARRS, IRAS PSC/FSC, 2MASS, AllWISE, NVSS, USNO-B1.0 and NOMAD catalogue queries executed; counterpart identity remains provisional. GitHub Actions workflow execution is not yet confirmed.

## 1. Objective

Determine whether the historical object IRAS 19224-2707 can be associated unambiguously with a modern Gaia DR3 source, then establish whether its position can be propagated to the 1977 Wow! epoch. This phase deliberately separates catalogue discovery from astrophysical identification.

## 2. Historical identifiers and evidence

Gontcharov (2011), section 8.7, identifies the candidate as:

- IRAS 19224-2707
- USNO-B1.0 0629-1065389
- NOMAD 0629-1139789
- Published J2000 position: RA 19:25:35, Dec −27:01:58
- Approximate optical magnitudes: B≈21, R≈18
- Historical proper-motion estimate: 0.2 ± 0.1 arcsec/year, inferred from comparisons between catalogue positions
- Reported nebular feature: approximately 10 arcsec

The same source explicitly states that the candidate had no radio observations; the proposed ~100 Jy at 1420 MHz was extrapolated from infrared photometry, not measured at radio frequencies. These claims are historical and not a modern astrometric solution.

The chapter's Figure 8.6 is a DSS ESO-MAMA cutout of only 59.27″ × 51.09″, with the candidate marked by an arrow. The image is a historical visual claim, not sufficient proof that the apparent feature is a physically associated nebula.

## 3. Current cross-identification status

Searches of indexed public sources for the exact IRAS, USNO-B1.0 and NOMAD identifiers did not surface a dependable Gaia DR3 source identifier or a modern counterpart record. This is **not evidence that no Gaia counterpart exists**: search-engine indexing is not a complete catalogue query.

The Gaia ESA TAP endpoint could not be queried interactively in the current research session. Accordingly, this report does not invent a Gaia source_id, parallax, proper motion, radial velocity, RUWE, or distance.

## 4. Reproducible Gaia DR3 query

Implemented:

- Query script: `tools/query_iras_gaia_dr3.py`
- Workflow: `.github/workflows/wow-iras-gaia-f3-4.yml`
- Catalogue: `gaiadr3.gaia_source`
- Cone centre: RA 291.3958333333333°, Dec −27.0327777777778°
- Initial radius: 2 arcmin
- Requested fields: source_id, RA/Dec and errors, parallax and error, proper motions and errors, astrometric solution type, visibility periods, RUWE, astrometric excess noise, G/BP/RP photometry, radial velocity and error, and angular separation.

The 2′ cone is a candidate-discovery envelope, not an association radius. It is intentionally wider than the nominal displacement implied by 0.2″/yr over the interval from J2000 to 2016, while also allowing for uncertainty in the old photographic/catalogue cross-identification. The script retains every row and does not automatically select the nearest source.

**Execution state:** implementation committed. No successful GitHub Actions run or Gaia query artifact has yet been confirmed. The query result must be retrieved and inspected before any source association or position propagation is reported.

## 5. Identification protocol

A Gaia row may only be accepted as the counterpart if the evidence is jointly consistent:

1. **Epoch and position:** determine the actual epoch and uncertainty of the USNO/NOMAD/plate coordinate. Do not treat the label J2000 as proof that the measured plate position is at epoch 2000.0.
2. **Proper motion:** propagate Gaia positions from its reference epoch to the relevant historical plate epoch, accounting for the candidate's motion. Then compare with the plate position and uncertainty.
3. **Photometry:** compare Gaia G/BP/RP magnitudes and colours with the very faint historical optical measurements, allowing for passband differences and possible blending.
4. **Astrometric quality:** inspect RUWE, astrometric_excess_noise, visibility_periods_used, astrometric_params_solved, and the full uncertainty/correlation information where available.
5. **Morphology:** a point-source Gaia match does not establish that the 10″ feature is a nebula. Inspect the original image and modern optical/IR cutouts separately.
6. **Multiplicity/blending:** preserve multiple plausible matches; do not collapse a crowded or extended object to the nearest Gaia point source.

A poor or absent Gaia solution is plausible for a faint, extended, blended, or non-stellar object. Therefore, failure to find a high-quality Gaia source does not by itself falsify the IRAS source.

## 6. Propagation model and limitations

For a confirmed single-star counterpart with valid astrometry, the first-order tangent-plane propagation is:

```
alpha_star(t) ≈ alpha_star(t0) + pmra * (t - t0)
delta(t)      ≈ delta(t0)      + pmdec * (t - t0)
```

where Gaia `pmra` is μα* = μα cos(δ), and the RA coordinate increment must therefore be divided by cos(δ). A production calculation must use the complete astrometric model and propagate the covariance matrix; if parallax and radial velocity are available, perspective effects should also be considered. The 39-year extrapolation from Gaia epoch 2016 to 1977 magnifies proper-motion uncertainties and correlations.

The Gaia DR3 documentation describes epoch propagation under uniform rectilinear motion and explicitly notes that rigorous propagation requires the astrometric covariance and radial-motion information. This project must therefore not use a naive coordinate shift as a final precision result.

## 7. Decision gates

- **Gate A — counterpart:** at least one plausible Gaia DR3 source is returned and its cross-identification is supported by epoch-aware position plus photometric/morphological evidence.
- **Gate B — 1977 position:** propagate the accepted source to the event epoch with uncertainty ellipse/covariance. Compare against both published east-field centres retained in F3.3.
- **Gate C — physical identity:** independently verify whether the ~10″ feature is extended and associated, and query radio continuum / transient and H I archives.
- **Stop condition:** if no defensible counterpart exists, retain the IRAS object as an unresolved infrared/optical catalogue association. Do not assign a Gaia distance or use the historical proper-motion estimate as a measured value.

## 8. Immediate follow-up after the Gaia artifact

1. Inspect all returned Gaia rows and rank candidates using separation, epoch propagation, photometry and astrometric quality; preserve alternatives.
2. Resolve the epoch and provenance of the USNO-B1.0 and NOMAD positions.
3. Retrieve the ESO-MAMA/DSS cutout and compare it with modern Pan-STARRS, DECaPS/VISTA, 2MASS and WISE imagery where coverage exists.
4. Query NVSS, SUMSS/MGPS, RACS and VLASS at the accepted position, distinguishing continuum catalogue detections from transient limits.
5. Query HI4PI/GASS and higher-resolution H I cubes around the line of sight and Wow! velocity; an H I cloud is not a Gaia stellar counterpart.
6. Only after Gate A, compute the 1977 back-propagated position and uncertainty.

## 9. References

- Gontcharov (2011), section 8.7 and Figure 8.6, *Probable natural sources of the "Wow!" radio signal*, pp. 152–153: https://fireras.su/126/docs/stpetersburg.pdf
- Gaia DR3 documentation, “Transformations of astrometric data and error propagation,” including epoch propagation and covariance requirements: https://gea.esac.esa.int/archive/documentation/GDR3/Data_processing/chap_cu3ast/sec_cu3ast_intro/ssec_cu3ast_intro_tansforms.html
- Gaia DR3 archive: https://gea.esac.esa.int/archive/
- Gaia TAP service: https://gea.esac.esa.int/tap-server/tap/sync

## 10. Reproducibility

Run locally:

```bash
python tools/query_iras_gaia_dr3.py --radius-arcmin 2.0
```

GitHub Actions workflow: `.github/workflows/wow-iras-gaia-f3-4.yml`. It runs on changes to the query implementation or manually via workflow dispatch, validates the JSON response and uploads the result as a 30-day artifact.

**Phase verdict:** F3.4 infrastructure is committed; scientific identification remains pending the live Gaia query and image/catalogue validation. No new physical claim about IRAS 19224-2707 is established yet.


## 11. Live Gaia DR3 cone-search result (AIP mirror)

**Execution:** 2026-12-18 UTC  
**Service:** Gaia@AIP Simple Cone Search, table `gaiadr3.gaia_source`  
**Query centre:** (291.3958333333°, −27.0327777778°)  
**Radius:** 10 arcsec  
**Response:** 3 Gaia DR3 sources.

The query was successfully executed against the Gaia@AIP cone-search endpoint. This is a direct catalogue response, not an inference from indexed web snippets. The compact, selected-field result is preserved in:

`data/gaia/iras19224-gaia-dr3-cone-10arcsec.json`

### 11.1 Candidate rows

| Gaia DR3 source_id | Separation from published coordinate (2016 comparison) | G | BP | RP | Parallax (mas) | Proper motion (mas/yr) | RUWE |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6765778040549357696 | **1.643″** | 18.993 | 19.596 | 18.162 | −0.529 ± 0.286 | 5.605 | 1.098 |
| 6765778040549360128 | 7.512″ | 19.260 | 19.782 | 18.704 | +0.312 ± 0.321 | 9.564 | 0.916 |
| 6765778040549353856 | 8.950″ | 20.764 | 21.119 | 20.166 | −0.694 ± 1.161 | 10.481 | 1.028 |

The first source has the smallest angular separation and its Gaia RP magnitude is broadly compatible with the historical R≈18 description. This makes it the **leading positional cross-match**, not a confirmed identification. Gaia G/BP/RP and photographic B/R are different passbands and must not be compared as exact equivalents.

### 11.2 Parallax and distance

For the nearest source:

[
arpi/sigma_arpi = -0.52894/0.28621 = -1.848
]

The parallax is not a significant positive measurement. It does **not** support a reliable geometric distance. No radial velocity is present for this source in the returned Gaia DR3 record. Therefore, the earlier conditional distance scenarios (300, 500, 1000 pc) remain scenarios, not measured distances.

### 11.3 Proper-motion conflict

The nearest Gaia source has:

- `pmra` = +3.938 ± 0.307 mas/yr
- `pmdec` = −3.988 ± 0.291 mas/yr
- Total proper motion = 5.605 mas/yr = 0.005605 arcsec/yr

Gontcharov's historical estimate was μ≈0.2±0.1 arcsec/yr (100–300 mas/yr). The Gaia candidate's motion is about 35.7 times smaller than the central historical estimate and outside the quoted historical interval by a large margin. The second candidate is also far below the historical estimate (9.564 mas/yr).

This discrepancy is a major warning: either the historical proper-motion estimate was unreliable, the Gaia object is not the same optical object, or the catalogue cross-identification/coordinate epochs have not been correctly reconciled. We must not carry the 0.2″/yr value forward as a confirmed property.

### 11.4 First-order 1977 back-propagation

For the nearest source, using Gaia reference epoch 2016.0 and a simple linear tangent-plane motion over −39 years:

- Eastward displacement: −0.1536″
- Northward displacement: +0.1555″
- Total displacement: ≈0.2186″
- Propagated position: RA 291.3955327429°, Dec −27.0331315461°
- Separation from the historical published coordinate: ≈1.597″

The source remains close to the historical coordinate after this first-order propagation. This is a useful positional consistency check, but it is **not** a validated 1977 counterpart: the epoch and uncertainty of the underlying photographic/catalogue coordinate are unresolved, and the calculation does not propagate the full Gaia astrometric covariance or account for perspective acceleration.

### 11.5 Updated decision

- **Gaia search:** successful; three sources within 10″.
- **Leading candidate:** Gaia DR3 6765778040549357696, at 1.643″.
- **Counterpart identity:** unresolved; retain as a provisional positional match only.
- **Distance:** unavailable from this parallax measurement.
- **Radial velocity:** unavailable.
- **Historical high proper motion:** not corroborated; strong inconsistency with the closest Gaia match.
- **1977 position:** preliminary linear propagation only; not yet suitable for final beam-coupling calculations.

### 11.6 Next required checks

1. Resolve the original USNO-B1.0/NOMAD plate epochs and position uncertainties.
2. Query the exact Gaia source_id against 2MASS, Pan-STARRS/DECaPS, VISTA/UKIDSS where covered, and WISE; compare colours and source morphology.
3. Inspect the ESO-MAMA/DSS image and establish whether the 10″ feature is centred on, offset from, or unrelated to the Gaia point source.
4. Check Gaia's local source neighbourhood and image-level diagnostics for blending or duplicated detections.
5. Query NVSS/RACS/SUMSS/VLASS and H I archives independently of the optical cross-match.
6. Revisit the Big Ear beam model only after the pointing-centre discrepancy and candidate coordinates are reconciled.

### 11.7 Data source

- Gaia@AIP cone-search documentation and API endpoint: https://gaia.aip.de/cms/services/cone-search/
- Executed query URL: https://gaia.aip.de/conesearch/api/gaiadr3.gaia_source/?RA=291.3958333333&DEC=-27.0327777778&SR=0.0027777778&VERB=3
- Gaia DR3 archive and release documentation: https://gea.esac.esa.int/archive/


## 12. Multi-survey cross-match: Pan-STARRS, IRAS, 2MASS, WISE and NVSS

This follow-up was executed against public catalogue services on 2026-12-18 UTC. Selected results are stored in `data/catalogs/iras19224-multisurvey-crossmatch-f3-4.json`.

### 12.1 Pan-STARRS DR2 confirms the Gaia point source

A Pan-STARRS DR2 mean-object cone query centred on the leading Gaia source, radius 10″, returned six objects. The nearest match is:

- PS1 object: `PSO J291.3956-27.0332`
- Object ID: `75562913955590531`
- Position: RA 291.395569040257°, Dec −27.033174904173°
- Separation from Gaia DR3 6765778040549357696: **0.0372″**
- Separation from the old published IRAS candidate coordinate: **1.662″**
- Total detections: 62; stacked detections: 5
- PSF magnitudes: g=19.9598±0.0308, r=18.9515±0.0105, i=18.5775±0.0083, z=18.3626±0.0131, y=18.2453±0.0237.

This is a strong Gaia–Pan-STARRS positional cross-match. It confirms that the nearest Gaia source is a real optical point source with repeated detections. It does not, by itself, prove that the star is the IRAS infrared emitter or the Wow! signal source.

The PS1 r magnitude is approximately 0.95 mag fainter than the historical R≈18 estimate. Passband differences, photographic calibration, extinction, blending and the uncertain old coordinate prevent treating this as an automatic rejection, but the photometric difference should remain in the error budget.

### 12.2 IRAS PSC resolves the infrared catalogue source

IRSA Gator returned exactly one IRAS PSC v2.1 source within 60″:

- Name: **IRAS 19224-2707**
- Position: RA 291.394073°, Dec −27.032682°
- Separation from historical candidate coordinate: 5.643″
- Separation from the leading Gaia source: 5.150″
- 95% positional error ellipse: semi-major 27″, semi-minor 18″, position angle 83°
- HCON sightings: 3
- Confusion flag: 0
- Cirrus fields: CIRR1=2, CIRR2=5, CIRR3=31 MJy/sr

Fluxes and quality flags:

| Band | Catalogue flux | FQUAL | Meaning |
|---|---:|---:|---|
| 12 μm | 0.250 Jy | 1 | Upper limit |
| 25 μm | 0.3826 Jy | 1 | Upper limit |
| 60 μm | 0.400 Jy | 1 | Upper limit |
| 100 μm | 1.175 Jy | 3 | High-quality measurement |

For the IRAS PSC, FQUAL=1 means upper limit, 2 means moderate quality and 3 means high quality. Therefore, only the 100 μm value is a high-quality flux measurement. The three shorter-wavelength entries are not detections.

**Scientific consequence:** these PSC data do not define a reliable four-band infrared spectral-energy distribution. In particular, they do not support a measured power-law slope that can be confidently extrapolated from infrared wavelengths down to 1420 MHz. This materially weakens the old ~100 Jy estimate as evidence for a persistent synchrotron source. The IRAS source itself is real in the PSC, but the radio estimate remains a model-dependent extrapolation, not a radio measurement.

The PSC position is consistent with both the Gaia/PS1 point source and a nearby AllWISE source inside the relatively broad IRAS error ellipse. The association is plausible, not unique at the physical-emitter level.

### 12.3 2MASS and AllWISE

- 2MASS PSC: **zero** point-source rows within 20″ of the provisional Gaia source.
- AllWISE: two rows within 10″ of the Gaia source.

The nearest AllWISE source is `J192534.81-270157.6` at RA 291.3950428°, Dec −27.0326915°:

- Separation from Gaia source: 2.450″
- Separation from historical candidate coordinate: 2.554″
- W1=15.885±0.050 mag, S/N=21.5
- W2=15.788±0.136 mag, S/N=8.0
- W3=12.514 mag, S/N=−1
- W4=8.363 mag, S/N=1.5
- Quality flags: ABUU
- Contamination flags: 0000; extended-source flag 0.

Only W1 is a strong detection; W2 is a moderate detection. W3 and W4 are upper-limit/low-significance measurements and must not be treated as secure fluxes. The absence of a 2MASS PSC source within 20″ is a catalogue non-detection, not proof that the object has no near-infrared emission.

The AllWISE centroid lies close to the old IRAS position, but its W3/W4 data do not provide a reliable mid/far-infrared spectrum. It is not enough to establish that the Gaia point source is the sole contributor to the IRAS beam.

### 12.4 NVSS 1.4 GHz check

A VizieR Simple Cone Search of the NVSS catalogue (VIII/65/nvss), centred on the leading Gaia source with a 3′ radius, returned **zero catalogue rows**.

NVSS covers declinations north of −40°, so this target is within its footprint. The survey has approximately 45″ FWHM resolution and catalogue sensitivity around 2.5 mJy. No persistent catalogued 1.4 GHz source is present within the queried 3′ region.

This is a meaningful constraint against the candidate being a steady, extremely bright (~100 Jy) 1.4 GHz continuum emitter. It does **not** exclude an intermittent transient that was inactive during the NVSS observations, and it does not rule out an unrelated trigger source in the H I superradiance hypothesis.

### 12.5 Revised assessment

The multi-survey evidence now supports the following hierarchy:

1. **IRAS PSC identity:** confirmed as a catalogue source, with its centroid 5.643″ from the old published coordinate.
2. **Optical object near the candidate:** a Gaia DR3 source at 1.643″, independently matched to a Pan-STARRS DR2 point source within 0.037″.
3. **Infrared association:** an AllWISE source is within 2.554″ of the historical candidate coordinate and 3.110″ of the IRAS PSC centroid; only W1/W2 are reliable detections.
4. **Near-infrared:** no 2MASS PSC counterpart within 20″ of the Gaia source.
5. **Radio continuum:** no NVSS catalogue source within 3′.
6. **Astrometric motion:** the Gaia proper motion is far below the old 0.2±0.1″/yr estimate.
7. **Distance and radial velocity:** still unavailable from the provisional Gaia source.

The most defensible current interpretation is that IRAS 19224-2707 is a real infrared catalogue source in a region containing a faint optical point source and a nearby WISE detection. The exact physical association among these detections is not yet proven. The historical high-proper-motion claim and the persistent 100 Jy synchrotron extrapolation are both unsupported by the modern cross-match evidence.

### 12.6 Next actions

- Query USNO-B1.0 and NOMAD records directly and retrieve the underlying plate epochs/uncertainties.
- Obtain the original ESO-MAMA/DSS cutout and compare its morphology with the Gaia/PS1/WISE positions.
- Inspect IRAS scan/working-survey data and the 100 μm cirrus background to determine whether the PSC flux could be affected by diffuse emission.
- Query RACS and other southern radio continuum products at the exact IRAS and Gaia positions.
- Only after the physical counterpart is resolved should the candidate's position be compared against the two conflicting Big Ear east-pointing solutions.


## 13. Critical catalogue-identity discrepancy: USNO-B1.0 / NOMAD

A 30″ cone query of USNO-B1.0 through IRSA Gator returned 20 nearby entries. A VizieR cone query of NOMAD-1 (I/297/out) independently exposed the cross-identification fields and revealed that two adjacent USNO objects must be distinguished.

### 13.1 The closest optical counterpart is not the identifier cited in the 2011 paper

The closest USNO-B1.0 entry to the published candidate coordinate is:

**USNO-B1.0 0629-1065399 = NOMAD 0629-1139799**

- Position: RA 291.395525°, Dec −27.033031°
- USNO mean plate epoch: 1975.2
- Separation from Gontcharov's rounded published coordinate: 1.344″
- Separation from Gaia DR3 6765778040549357696: **0.549″**
- USNO proper motion: +24±16 mas/yr in RA*cos(Dec), +18±7 mas/yr in Dec
- Photometry: B1=18.61, R1=18.95, B2=20.21, R2=18.78, I=18.22
- NOMAD B=20.210, R=18.780

This entry is a strong positional/photometric match to the Gaia–Pan-STARRS source. Its USNO proper-motion estimate is much lower than 0.2″/yr and has large uncertainties. Gaia's measured motion is also small; the two estimates are not perfectly consistent, but the difference is far less extreme than the other nearby entry.

### 13.2 The identifier actually cited by Gontcharov is a different nearby object

The paper explicitly cites:

**USNO-B1.0 0629-1065389 = NOMAD 0629-1139789**

Its catalogue record is:

- Position: RA 291.394412°, Dec −27.032212°
- USNO mean plate epoch: 1974.1
- Separation from the published candidate coordinate: 4.992″
- Separation from Gaia DR3 6765778040549357696: 5.109″
- Separation from the second Gaia source 6765778040549360128: 2.795″
- USNO proper motion: +388±123 mas/yr in RA*cos(Dec), −78±46 mas/yr in Dec
- Photometry: R1=18.17, B2=21.14, I=18.50
- Position errors in the USNO row: 999 mas in both coordinates

This is the high-proper-motion object that appears to underpin the historical motion claim. It is not the closest optical object to the rounded published coordinate and is distinct from the Gaia–PS1 source at 0.55″ from USNO-B1.0 0629-1065399.

### 13.3 NOMAD does not independently validate the USNO proper motion

The NOMAD rows explicitly carry the corresponding USNO-B1.0 identifiers. NOMAD is a merged catalogue built from source catalogues including USNO-B1.0; for these entries, the same proper-motion values are inherited from the same underlying USNO record. Counting USNO-B1.0 and NOMAD as two independent measurements would be incorrect.

### 13.4 Test of the high-motion hypothesis

If the USNO-B1.0 0629-1065389 motion (+388, −78 mas/yr) is linearly propagated from its mean epoch 1974.1 to Gaia epoch 2016.0, the predicted position is approximately:

- RA = 291.399481754°
- Dec = −27.033119833°

A Gaia DR3 cone query of 10″ around that predicted position returned three sources. The nearest is Gaia DR3 6765777834390929792:

- Gaia position: RA 291.400123648°, Dec −27.032666304°
- Separation from the USNO-predicted position: approximately 2.63″
- Gaia proper motion: +1.767±0.159 mas/yr in RA*cos(Dec), −4.879±0.150 mas/yr in Dec
- RUWE=0.932
- G=18.208, BP=18.619, RP=17.649

This Gaia source has an extremely precise Pan-STARRS DR2 counterpart (PSO J291.4001-27.0327, separation about 0.02″), with g=18.6977, r=18.1922, i=18.0062, z=17.9311, y=17.9157. Its red optical brightness is consistent with the USNO R≈18.17 measurement, but its Gaia proper motion is nowhere near +388, −78 mas/yr.

The 2.63″ positional residual is within the broad uncertainty expected after propagating the USNO row's large position and proper-motion errors over 41.9 years. It is therefore a plausible positional association, but the high USNO proper motion is not confirmed by Gaia. This suggests a plate-based motion error, source blending, or a catalogue cross-identification problem.

### 13.5 Revised identity interpretation

There are at least two nearby optical sources in the IRAS positional region:

- A Gaia/PS1 source associated positionally with USNO-B1.0 0629-1065399 / NOMAD 0629-1139799, only 0.55″ from the Gaia source and 1.34″ from the rounded historical coordinate.
- A separate, nearby source identified by the paper as USNO-B1.0 0629-1065389 / NOMAD 0629-1139789, with a large and Gaia-unconfirmed USNO proper motion.

The paper's cited cross-identification may refer to the second object even though the first object is closer to the published coordinate. This is now the main identity ambiguity to resolve with the original ESO-MAMA/DSS image and catalogue source images.

**F3.4 decision:** a strong provisional optical counterpart to the nominal candidate coordinate has emerged, but the 2011 paper's explicit USNO/NOMAD identifier is a different nearby source. Do not attribute the historical high proper motion to the Gaia–PS1 counterpart. Do not claim the IRAS emitter, either optical source, and Wow! signal are physically identical.

### 13.6 Data and provenance

- USNO-B1.0 cone query: IRSA Gator `catalog=usno_b1`, 30″ radius.
- NOMAD-1 cone query: VizieR `I/297/out`, 30″ radius.
- Gaia query around high-motion propagated position: Gaia@AIP `gaiadr3.gaia_source`, 10″ radius.
- Pan-STARRS DR2 query around Gaia DR3 6765777834390929792: MAST PS1DR2OBJECTS, 10″ radius.
- Compact records: `data/catalogs/iras19224-multisurvey-crossmatch-f3-4.json`.
- NOMAD catalogue description and provenance: https://cdsarc.cds.unistra.fr/viz-bin/cat/I/297
- USNO-B1.0/NOMAD relationship: https://vizier.cfa.harvard.edu/viz-bin/VizieR-3?-source=I/297/out


## 14. Quantitative test of the historical 100 Jy radio extrapolation

The IRAS PSC record has one high-quality measurement at 100 μm (1.175 Jy) and upper limits at 60, 25 and 12 μm. We can test whether a single, unbroken synchrotron-like power law can simultaneously pass through the 100 μm detection and the historical estimate of 100 Jy at the Wow frequency.

Assume:

```
S_nu = S_100 * (nu / nu_100)^alpha
```

with:

- (S_{100}=1.175) Jy at 100 μm
- (S_{1420.7256}=100) Jy at 1420.7256 MHz

The required spectral index is:

[
alpha =
rac{ln(100/1.175)}
{ln(1.4207256	imes10^9 / (c/100mu m))}
= -0.58056
]

That model predicts:

| IRAS band | Predicted flux | IRAS PSC upper limit | Predicted / limit |
|---|---:|---:|---:|
| 60 μm | 0.8735 Jy | 0.4000 Jy | 2.184 |
| 25 μm | 0.5254 Jy | 0.3826 Jy | 1.373 |
| 12 μm | 0.3431 Jy | 0.2500 Jy | 1.372 |

The single-power-law model normalized to 100 Jy at 1420.7256 MHz exceeds all three IRAS upper limits. Therefore, **the simple unbroken power-law extrapolation to ~100 Jy is inconsistent with the actual IRAS PSC quality flags and flux limits**.

This does not prove that no transient radio pulse can originate in the region. A curved spectrum, multiple emission components, time variability, or a distinct trigger source could change the relationship between the far-infrared catalogue measurement and a short radio burst. But the original ~100 Jy estimate cannot be treated as an observationally supported persistent radio flux, and the current PSC data do not validate the claimed synchrotron spectrum.

The computation is reproducible from the values stored in `data/catalogs/iras19224-multisurvey-crossmatch-f3-4.json`.
