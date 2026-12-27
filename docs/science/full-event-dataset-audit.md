# WOW-001 — Full event-table audit and SAV structure check

**Date:** 2026-12-14  
**Branch:** `research/bootstrap-foundation`  
**Status:** CSV structural audit complete; SAV decoded with SciPy; cell-by-cell cross-check complete.

## 1. Scope and source

This audit examines the complete event-level CSV already preserved in `data/raw/ohio-seti-1977-08-15/` and performs a preliminary binary-structure inspection of the associated IDL SAVE file.

Source repository: https://github.com/planetaryhablab/Ohio-SETI  
Dataset README: https://github.com/planetaryhablab/Ohio-SETI/blob/main/README.md  
Upstream CSV blob: `7f340d309ebb6a9b5c52eea125c13fa8160465dd`  
Upstream SAV blob: `c52d25aba0f097c6bf604d044ed96a9abca7b1fa`

The upstream README identifies the CSV as the transcription of the original printout and the SAV as a reanalysis in IDL SAVE format. It recommends SciPy `readsav` for reading the latter. The dataset is published under CC BY 4.0.

## 2. Complete CSV structure

The CSV contains **82 observation rows × 50 channel columns**, plus six metadata columns (right ascension, declination, second-LO frequency, galactic latitude, galactic longitude, and printout time). The fetched file has 83 text lines including its header and 56 columns per data row.

The channel fields are sparse: blank cells are blank in the source transcription and must not silently be replaced with measured zeroes. The event table is not a continuous waveform and does not preserve raw receiver voltages or phase.

### 2.1 Channel 02 event profile

Channel 02 contains the six consecutive nonblank event tokens:

| Data row (1-based) | Printout time (labelled EST) | Token | Decoded N50CH value | 2nd LO (MHz) |
|---:|---:|:---:|---:|---:|
| 58 | 22:15:35 | 6 | 6 | 120.184 |
| 59 | 22:15:47 | E | 14 | 120.184 |
| 60 | 22:15:59 | Q | 26 | 120.184 |
| 61 | 22:16:10 | U | 30 | 120.185 |
| 62 | 22:16:22 | J | 19 | 120.185 |
| 63 | 22:16:34 | 5 | 5 | 120.185 |

The coding is 1–9 as literal integers and A–Z as 10–35 (A=10). The maximum value in the 82-row CSV is 30, in channel 02 at row 61. The next-highest channel maximum in this CSV is 7 in channel 16; that value is not part of the six-token sequence.

The CSV time intervals across all 81 row transitions are: 76 intervals of 12 seconds, four intervals of 11 seconds, and one interval of 15 seconds. This is consistent with a nominal 12-second print cadence, but the irregular intervals should be retained rather than normalized.

### 2.2 Channel context

In the six event rows, channel 02 carries the six-token sequence. Other channels contain sparse low-level values, including channel 16 reaching 7 at row 61. This audit does not interpret those values as an independently detected event. A later spectral/instrument analysis must map channel numbers to calibrated frequencies and account for the filter-bank ordering correction described in the 2025 paper.

## 3. Time-label correction

The printout metadata explicitly labels its time column as Eastern Standard Time (EST). The Arecibo Wow! II analysis notes that Ohio was observing daylight-saving time in August 1977: the printout's 22:16 time label corresponds to **23:16 local Eastern Daylight Time (EDT)**. The UTC conversion remains 03:16 on August 16 when interpreting the printed EST label as UTC−5.

For clarity, WOW-001 must preserve both values with explicit semantics:
- Archive/printout label: 1977-08-15 22:16:06 EST.
- Ohio civil clock time: 1977-08-15 23:16:06 EDT.
- UTC: 1977-08-16 03:16:06 UTC.

Do not relabel the source's printed field as EDT; retain the original label and add the civil-time conversion as a derived value.

## 4. Preliminary IDL SAVE inspection

The SAV artifact is 189,372 bytes (SHA-256 in the raw manifest: `122cca196f7bf89a056fe7f9ed0bf7292ee89edb4c8e0c551d0cc4295bcd4bed`). Its binary header identifies an IDL SAVE file. A preliminary scan of the embedded printable strings found creation metadata:

- Save timestamp: `Sun Oct 13 22:55:02 2024`
- Creator: `amendez`
- Host: `abels-imac.lan`
- Platform metadata: `x86_64`, `darwin`, IDL version string `9.0.0`

The preliminary printable-string scan was incomplete: it did not reveal every nested field in the structured IDL record. A cloud execution using SciPy `scipy.io.readsav` resolved the discrepancy. The SAV contains one top-level `OSETI` record with **37 fields**, including `SNR`, `MJD`, and `LST`. The parser now unwraps the record and inventories each field independently. See [sav-decoding-results.md](sav-decoding-results.md) for the complete inventory and run details.

The README explicitly describes `FLUX` as estimated flux density in Jy **assuming the maximum signal was 54 Jy**. The decoded arrays confirm that the stored field follows `FLUX = SNR × (54 / 30.5)` across all 4,100 cells, with only floating-point residual. This verifies the archive's internal 54 Jy scaling convention; it does not validate that calibration as the current physical flux estimate. The 2025 paper reported a revised lower-bound estimate of 256 ± 63 Jy; the Arecibo Wow! project's data page, updated September 2026, summarizes the peak flux density as exceeding 300 Jy. Those later estimates are derived project results, not direct readings of the character sequence.

### 4.1 SciPy decode and cell-by-cell validation

The SAV hash was verified before parsing. SciPy decoded one `OSETI` structured record with 37 fields. The `SNR_PRINT` matrix has shape 82 × 50 and exactly reproduces the CSV's 1,112 nonblank tokens: 1,112 matches, zero mismatches, and no printout-only or CSV-only cells.

The separate numeric `SNR` matrix also has shape 82 × 50 and 4,100 finite values. For every nonblank CSV cell, `SNR = decoded_N50CH_value + 0.5` exactly (1,112/1,112). The blank CSV cells are blank printout tokens; they are not missing cells in the numeric `SNR` matrix. The maximum numeric SNR is 30.5 at row 61, channel 2, with stored `FLUX` 54.0.

For the six channel-02 event samples, the numeric SNR sequence is 6.5, 14.5, 26.5, 30.5, 19.5, 5.5. The corresponding stored FLUX values are 11.5082, 25.6721, 46.9180, 54.0000, 34.5246, and 9.7377. Preserve the archive's original EST printout labels; civil-time conversion is separately documented.

Full details, exact software versions, artifact hashes, and scientific cautions: [sav-decoding-results.md](sav-decoding-results.md).

## 5. Scientific interpretation and limits

1. The CSV independently confirms the six channel-02 tokens within the preserved transcription.
2. The peak token `U` decodes to N50CH code 30; the SAV numeric `SNR` value is 30.5. Neither value is a flux density in Jy.
3. The event profile's six consecutive samples do not encode a textual payload. No message-decoding claim is supported by this table.
4. The CSV and SAV are transcription/reanalysis products. They are not raw RF/IQ, voltage, phase, or full-resolution spectral samples.
5. Frequency, flux, velocity, and sky position must be taken from a versioned, documented calibration and coordinate solution, not inferred from the character tokens alone.
6. The unresolved dual-feed-horn ambiguity remains relevant to the sky position.

## 6. Reproducibility and next actions

- [x] Read all 82 CSV data rows and 50 channel columns.
- [x] Verify the six channel-02 tokens and their row times.
- [x] Compute all row-to-row printout time intervals without regularizing them.
- [x] Identify the maximum token in each channel.
- [x] Inspect the SAV header and embedded variable-name strings.
- [x] Parse the SAV with SciPy `readsav` in GitHub Actions and export a machine-readable variable inventory.
- [x] Compare `SNR_PRINT` and numeric `SNR` against the CSV cell by cell.
- [x] Recover and document the archive's internal `FLUX/SNR = 54/30.5` scaling relation.
- [ ] Compare `FREQ_CHAN` and `FREQ_CHAN_VEL` against the 2025 paper's corrected channel ordering.
- [ ] Reconcile the archive's legacy flux scaling with the 2025 paper's revised calibration and the September 2026 PHL summary before using flux values downstream.
- [ ] Re-transcribe the high-resolution printout image independently when the binary image is acquired.

## 7. References

- Ohio SETI event dataset and IDL variable schema: https://github.com/planetaryhablab/Ohio-SETI
- Méndez et al., *Arecibo Wow! II* (2025): https://arxiv.org/abs/2508.10657
- Arecibo Wow! Project, *Properties of the Wow Signal* (last update September 2026): https://phl.upr.edu/wow/data
- SciPy IDL SAVE reader: https://docs.scipy.org/doc/scipy/reference/generated/scipy.io.readsav.html


### 6.1 F1 frequency reconstruction

The corrected frequency-axis reconstruction is complete and automated in [frequency-reconstruction-f1.md](frequency-reconstruction-f1.md). GitHub Actions run [49460365148](https://github.com/shynkai0/wowcore/actions/runs/49460365148) passed the unit tests, Ruff lint, SAV hash verification, parser, frequency reconstruction, and artifact upload. The companion Science core checks run [49460365077](https://github.com/shynkai0/wowcore/actions/runs/49460365077) also passed.

The corrected channel-2 peak is 1420.7256 MHz, only 0.4 kHz below the paper's 1420.726 MHz estimate. The full 82 × 50 frequency table and JSON summary are retained in artifact `wow-frequency-reconstruction-49460365148` (30-day retention from 2026-12-15).


### 6.2 F2 Doppler and radial-velocity reconstruction

F2 is complete and documented in [velocity-reconstruction-f2.md](velocity-reconstruction-f2.md). GitHub Actions run [49467355178](https://github.com/shynkai0/wowcore/actions/runs/49467355178) passed the tests, Ruff, original SAV hash verification, SAV decode, F1 frequency reconstruction, F2 velocity calculation, and artifact upload.

At 1420.7256 MHz, the positive/east horn solution gives VHEL = −84.3972 km/s and VLSR = −74.0962 km/s. The negative/west horn gives VHEL = −84.1269 km/s and VLSR = −73.9165 km/s. Both agree with the 2025 published values (−84 ± 1 and −74 ± 2 km/s). The earlier-frequency control at 1420.356 MHz reproduces the published −6.39 km/s heliocentric value to approximately 0.001 km/s for the east-horn direction.

A coordinate discrepancy is preserved: the revised 2025 table's positive-horn Galactic latitude (−17.85°) does not match the transformation of its equatorial coordinate (−18.8181°). This affects the east-horn LSR result by only about 0.20 km/s and does not change the comparison with the published uncertainty interval. Full details are in the F2 report. Artifact wow-velocity-reconstruction-49467355178 (ID 16845527045) contains the reproducible JSON result.


### 6.3 F3 candidate positional screening

F3 is complete and documented in [candidate-screening-f3.md](candidate-screening-f3.md). GitHub Actions run [49469288818](https://github.com/shynkai0/wowcore/actions/runs/49469288818) passed all steps (24 tests, Ruff, positional screening, and artifact upload; artifact ID `16846745611`). It screens the six historical candidates in Gontcharov (2011), plus the separate 2MASS solar-analogue SETI target, against both updated September 2026 Arecibo Wow! field centers. The first-pass geometric screen finds IRAS 19224-2707 closest to the positive/east field (5.36 arcmin); NVSS B192505-265140 (11.62 arcmin), V905 Sgr (12.25 arcmin), TYC 6884-2359 (15.19 arcmin), and 2MASS 19281982-2640123 (16.80 arcmin) are nearest the negative/west field. HD 182460 is 15.71 arcmin from the east field; HIP 95865 is 21.05 arcmin from the west field.

The beam score is explicitly a Gaussian screening proxy, not a probability or reconstructed Big Ear beam efficiency. The six Gontcharov candidates originate in a 2011 conference proceedings volume that its editors identify as not peer-reviewed. None has been confirmed as the Wow! emitter. The next research step is modern catalog cross-identification, proper-motion propagation to 1977, and checks for actual H I/maser/radio transient evidence. See the F3 report for candidate-by-candidate caveats and source links.


### 6.4 F3.2 Roman / MAST commissioning-footprint screening

Roman's commissioning archive became public in MAST on 2026-12-08. The Roman WFI archive documentation recommends the mission-specific `roman_wfi` collection through `MastMissions`. A screening of the official published commissioning field inventory found no Roman commissioning footprint near either Wow! field or any of the seven F3 candidate coordinates. The closest published commissioning field center is CAR-920 (HLWAS test field, RA 312.26°, Dec −19.94°); the nearest F3 coordinate to that center is HIP 95865 at approximately 19.446°. This is not an image association: the separation is far larger than the WFI field footprint.

The current Roman Galactic Plane Survey design also does not include the Wow! field: its main disk coverage is typically |b| <= 2° and bulge extensions reach about |b| = 6°, while the Wow! field is near b = −18.9°. The Roman screening therefore does not produce a new counterpart. The strongest positional candidate in the Wow! screen remains IRAS 19224-2707 at approximately 5.36 arcmin from the positive/east beam center; its physical evidence remains weak.

**Caveat:** the public commissioning inventory/footprint screening is complete, but a direct live MAST WFI API cone-search response has not yet been captured. Do not interpret this result as proof that every Roman archive product has zero overlap until that API query is run. Full methodology and the distinction between candidate-to-Wow and candidate-to-Roman distances are in [roman-crossmatch-f3-2.md](roman-crossmatch-f3-2.md).


### 6.5 F3.3 — IRAS 19224-2707 propagation and physical feasibility

The candidate-specific calculations are documented in [iras-19224-2707-physics-f3-3.md](iras-19224-2707-physics-f3-3.md), with reproducible standard-library calculations in `tools/analyze_iras_candidate.py`. The candidate is 5.356 arcmin from the September 2026 PHL east-field center, but 8.707 arcmin from the refined 2025 paper center; this unresolved pointing-center difference materially changes the provisional Gaussian screening score. The actual Big Ear Az/ZA beam response has not yet been reconstructed.

The candidate has no verified distance/parallax, radial velocity, or measured 1420-MHz flux in the evidence reviewed. Gontcharov's 2011 chapter proposes an old supernova remnant / rotating radio transient, gives a historical proper-motion estimate (~0.2 ± 0.1 arcsec/year) and ~10-arcsec nebular feature, but explicitly notes the lack of radio observations. The ~100 Jy at 1.42 GHz is an infrared-to-radio extrapolation, not a measured radio flux.

For the Wow! event, F1/F2 retain the reconstructed 1420.7256 MHz peak and east-horn VHEL −84.3972 km/s / VLSR −74.0962 km/s. These event velocities are not measurements of IRAS 19224-2707. Conditional distance scenarios (300/500/1000 pc) show light-travel times of ~978.5/1630.8/3261.6 years and isotropic-equivalent radio powers of ~2.76e19/7.66e19/3.06e20 W at 256 Jy across 10 kHz. These are scenario calculations, not source measurements; see F3.3 for assumptions and limitations.
