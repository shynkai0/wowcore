# WOW-001 — F3 candidate screening

**Status:** positional screening complete; candidate identity unresolved
**Workflow run:** [49469288818](https://github.com/shynkai0/wowcore/actions/runs/49469288818) — success
**Artifact:** `wow-candidate-screening-49469288818` (ID `16846745611`, expires 2027-01-14)  
**Branch:** research/bootstrap-foundation  
**Workflow:** WOW candidate screening F3  
**Field-center source:** Arecibo Wow! Project data page, September 2026  
**Candidate source:** Gontcharov (2011), Table 8.1, plus the Caballero (2022) solar analogue

## 1. Objective

F3 screens published candidate objects against both possible Big Ear fields. It is not a source identification. The dual-horn ambiguity is retained, and positional fit is kept separate from physical plausibility.

The 2026 Arecibo Wow! paper proposes that the event could be a transient brightening of a compact cold H I cloud, possibly involving Dicke superradiance (HISS) triggered by a magnetar/soft-gamma-repeater flare. It cites the six Gontcharov candidates as historical possibilities, not as confirmed associations.

## 2. Coordinate and beam model

The September 2026 Arecibo Wow! data page gives the two J2000 field centers:
- Positive/east: RA 19h25m26s, Dec −26°57′, with RA uncertainty ±5s and Dec uncertainty ±20′.
- Negative/west: RA 19h28m18s, Dec −26°57′, with the same quoted uncertainties.

Gontcharov (2011), Table 8.1, supplies J2000 positions for six historical candidates. A seventh record, 2MASS 19281982-2640123, is included as a separate SETI-target comparison from Caballero (2022); it is not an H I cloud candidate.

For an initial geometric screen, the code calculates local tangent-plane offsets:
- east offset = ΔRA × cos(mean declination),
- north offset = ΔDec,
- angular separation = hypot(east, north).

It also computes an explicitly approximate elliptical Gaussian screen score using 8 arcmin and 40 arcmin FWHM axes. The published Big Ear beam is specified in azimuth and zenith angle; mapping those axes onto RA and Dec without the full historical pointing/beam model is an approximation. Scores are therefore not probabilities, not measured beam efficiencies, and not used as physical likelihoods.

## 3. Positional results

Approximate angular separations from the updated 2026 field centers:

| Candidate | East field | West field | Best field |
|---|---:|---:|---|
| IRAS 19224-2707 | 5.36′ | 36.65′ | East |
| HD 182460 | 15.71′ | 37.27′ | East |
| NVSS B192505-265140 | 38.34′ | 11.62′ | West |
| V905 Sgr | 41.11′ | 12.25′ | West |
| TYC 6884-2359 | 41.60′ | 15.19′ | West |
| 2MASS 19281982-2640123 | 42.26′ | 16.80′ | West |
| HIP 95865 | 59.31′ | 21.05′ | West |

The nearest historical positional match is IRAS 19224-2707 to the positive/east field center (5.36 arcmin; approximate Gaussian screen score 0.805). The next strongest west-field geometric matches are V905 Sgr (12.25 arcmin; score 0.7459), NVSS B192505-265140 (11.61 arcmin; score 0.7026), and TYC 6884-2359 (15.19 arcmin; score 0.6649). Scores are model-specific screening values, not probabilities. Its candidate status remains weak: Gontcharov's estimate of approximately 100 Jy at 1.42 GHz was extrapolated from infrared measurements, and the paper itself noted that no radio observations of the source were available. This is not a measured 1.4-GHz transient.

NVSS B192505-265140 is a real catalogued radio source; SIMBAD lists ICRS J2000 19:28:10.4, −26:45:31. The 2011 paper quoted about 20 mJy near 1.4 GHz, far below the Wow! peak, and proposed an unverified amplification mechanism.

V905 Sgr, TYC 6884-2359, and the solar-analogue 2MASS 19281982-2640123 lie near the negative/west field. Their positional proximity does not establish that they emitted the 1977 event. Breakthrough Listen's targeted 2022 observations of the solar analogue reported no technosignature candidates.

HD 182460 lies within the broad positive/east field but has a larger offset than IRAS 19224-2707. HIP 95865 is the least favorable of these seven by the simplified narrow-axis beam screen, although its historical stellar radial velocity was noted as similar to one earlier Wow! velocity estimate. The F1/F2 revised frequency and velocity solution changes the interpretation of that older coincidence; it should not be treated as confirmation.

## 4. Physical constraints and candidate classes

Any H I-cloud interpretation must satisfy the observed line width (≤10 kHz, corresponding to a cold-gas temperature limit near 97 K under the thermal-width calculation in Méndez et al. 2026), compactness, large transient intensity, and short duration. A normal star or radio continuum source at the same coordinates is not automatically a source of narrow 21-cm emission.

The 2011 Gontcharov chapter is in a conference proceedings volume whose editors explicitly state that the papers were not peer-reviewed. Its six candidates should be treated as hypotheses to re-check against modern catalogs, not a validated shortlist.

The 2026 trigger hypotheses are physically distinct from the H I cloud:
- magnetar flare,
- soft gamma repeater flare,
- another transient radiation source capable of exciting a compact cold H I cloud.

The paper mentions SGR 1806-20, SGR 1900+14, and SGR J1745-2900 as examples of magnetars, but says the available information cannot establish whether any triggered the event. They are not positional identifications of the Wow! emitter.

## 5. Priority order for follow-up

1. **IRAS 19224-2707** — strongest geometric match to the east field; first task is modern cross-identification and checking whether the proposed nebula/remnant classification survives current optical/IR/radio catalogs. Do not reuse the old 100-Jy extrapolation as a measured flux.
2. **NVSS B192505-265140** — real radio source near the west field; query modern VLASS/RACS/NVSS/LoTSS and spectral-index/variability data; test whether any compact counterpart and proper motion are real.
3. **V905 Sgr** — verify modern Gaia/SIMBAD variability classification, parallax, radial velocity, binarity and any radio/X-ray counterpart.
4. **TYC 6884-2359** — verify young-stellar-object classification, infrared excess, maser-line observations and Gaia astrometry.
5. **HD 182460** — resolve spectral-type discrepancy and modern astrometry/spectroscopy.
6. **2MASS 19281982-2640123** — retain as a SETI-target control only; the 2022 targeted search found no technosignature candidate.
7. **HIP 95865** — preserve as a historical hypothesis, but lower geometric priority under the updated field centers.

## 6. Limitations and next phase

- Candidate coordinates come from a 2011 table and have not all been re-queried in Gaia DR3/SIMBAD/VizieR with proper-motion propagation to the 1977 epoch.
- The field centers are updated 2026 values; this is a deliberate improvement over the older centers used in the F2 velocity work. The F2 radial-velocity solution should be revisited with these updated positions if sub-km/s precision is required.
- The beam score is an approximate screen, not a true telescope response model.
- The positive/east field has higher and more complex H I column density and more VLA source candidates according to the 2026 paper; this motivates prioritizing the east field but does not prove it hosted the event.
- No candidate currently satisfies all physical constraints with direct observational evidence.

Next phase F3.2 should query modern catalogs and archival surveys for every positional candidate, propagate astrometry to 1977, inspect HI/maser line evidence, and compare measured radial velocities with the revised Wow! velocity solution. F3.3 should model the Big Ear dual-beam response at the exact event epoch and test whether each candidate could reproduce the six-sample rise/fall profile.

## 7. Reproducibility

- `packages/science/src/wowcore_science/candidates.py`: candidate metadata and positional screening functions.
- `tests/test_candidates.py`: positional math and candidate-ranking tests.
- `tools/rank_wow_candidates.py`: writes JSON and CSV.
- `.github/workflows/wow-candidate-f3.yml`: tests, Ruff, screening, and artifact upload.
- GitHub Actions run [49469288818](https://github.com/shynkai0/wowcore/actions/runs/49469288818) passed all steps: dependency installation, 24 tests, Ruff, positional screening, and artifact upload.
- Artifact ID `16846745611`, name `wow-candidate-screening-49469288818`, 30-day retention.
- Output files: `wow-candidate-screening-f3.json` and `wow-candidate-screening-f3.csv`.

## 8. References

- Méndez et al. (2026), *Arecibo Wow! I. An Astrophysical Explanation for the Wow! Signal*, https://doi.org/10.3847/1538-4357/ae8d24
- Arecibo Wow! Project, properties and updated field centers (September 2026), https://phl.upr.edu/wow/data
- Gontcharov (2011), *Probable natural sources of the "Wow!" radio signal*, Proceedings of the Third IAA Symposium on Searching for Life Signature, Chapter 8, https://fireras.su/126/docs/stpetersburg.pdf
- IAA RAS, Gontcharov (2011), *The WOW Signal Star*, https://iaaras.ru/en/library/paper/738/
- SIMBAD, NVSS B192505-265140, https://simbad.u-strasbg.fr/simbad/sim-id?Ident=NVSS+B192505-265140
- Caballero (2022), *An approximation to the WOW! signal source: a Sun-like star in the 1977 signal region*, https://doi.org/10.1017/S1473550422000015
- Breakthrough Listen, search for the WOW! signal, https://seti.berkeley.edu/wow/overview.html


## 9. F3.3 — IRAS 19224-2707 propagation and physics follow-up

The first-pass candidate geometry has now been expanded in [iras-19224-2707-physics-f3-3.md](iras-19224-2707-physics-f3-3.md), with a deterministic calculation script at `tools/analyze_iras_candidate.py`.

A coordinate-center discrepancy must be preserved: IRAS 19224-2707 is 5.356 arcmin from the PHL September 2026 east-field center (19h25m26s), but 8.707 arcmin from the refined Méndez et al. 2025 center (19h25m02s). A provisional Gaussian ellipse score changes from 0.8050 to 0.09266 under the same approximate RA/Dec-axis assumption. These are screening proxies only; Big Ear's quoted beam axes are azimuth/zenith-angle and the actual historical response is not yet reconstructed. The candidate's positional rank is therefore sensitive to which published center is adopted.

Gontcharov (2011) associated IRAS 19224-2707 with USNO-B1.0 0629-1065389 and NOMAD 0629-1139789, proposed an old supernova remnant / rotating radio transient, and reported a ~10 arcsec nebular feature plus an estimated proper motion of 0.2 ± 0.1 arcsec/year from catalogue comparisons. These are not validated Gaia measurements. The same chapter explicitly says the object had no radio observations; its ~100 Jy at 1.42 GHz was extrapolated from infrared data.

The Wow! event's F2 velocities (east horn: VHEL −84.3972 km/s; VLSR −74.0962 km/s) must not be assigned to the IRAS candidate. No direct candidate radial velocity or distance has been established. Conditional light-travel, proper-motion, physical-size and isotropic-equivalent energy calculations are in the F3.3 report. Current status: positional candidate only, physical identity unresolved.
