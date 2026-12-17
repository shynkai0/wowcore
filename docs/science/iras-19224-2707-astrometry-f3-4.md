# WOW-001 — IRAS 19224-2707: modern identity and astrometry (F3.4)

**Phase:** F3.4 — Gaia DR3 cross-identification and historical-position validation  
**Branch:** `research/bootstrap-foundation`  
**Status:** query implementation committed; live Gaia result pending. No Gaia counterpart is accepted in this report.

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
