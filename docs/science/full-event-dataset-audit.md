# WOW-001 — Full event-table audit and SAV structure check

**Date:** 2026-12-14  
**Branch:** `research/bootstrap-foundation`  
**Status:** CSV structural audit complete; SAV semantic decoding pending.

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

The visible variable-name strings include `SNR_PRINT`, `CFREQ`, `CFREQ_VEL`, `TIME`, `CHAN`, `FLUX`, `FREQ_CHAN`, `FREQ_CHAN_VEL`, and the B1950/J2000 coordinate fields. The README's variable table additionally documents `SNR`, `MJD`, and `LST`, but those three names were not found in the preliminary printable-string scan of the actual SAV binary.

**This is a discrepancy to resolve, not proof that the arrays are absent.** A full parse with SciPy `scipy.io.readsav` is required to enumerate the actual saved variables, dimensions, data types, and values. The README may describe an intended or later schema rather than the exact contents of this saved artifact.

The README explicitly describes `FLUX` as estimated flux density in Jy **assuming the maximum signal was 54 Jy**. That legacy scaling assumption must not be treated as the latest flux calibration. The 2025 paper reported a revised lower-bound estimate of 256 ± 63 Jy; the Arecibo Wow! project's data page, updated September 2026, now summarizes the peak flux density as exceeding 300 Jy. These are derived project estimates, not direct readings of the character sequence.

## 5. Scientific interpretation and limits

1. The CSV independently confirms the six channel-02 tokens within the preserved transcription.
2. The peak token `U` decodes to 30, but this is a quantized N50CH SNR class, not 30 Jy.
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
- [ ] Parse the SAV with SciPy `readsav` in a Python environment and export a machine-readable variable inventory.
- [ ] Compare `SNR_PRINT` and any decoded `SNR` array against the CSV cell by cell.
- [ ] Compare `FLUX`, `FREQ_CHAN`, and `FREQ_CHAN_VEL` against the 2025 paper's revised calibration and the September 2026 PHL summary.
- [ ] Record the exact calibration equations and assumptions before using any flux value downstream.
- [ ] Re-transcribe the high-resolution printout image independently when the binary image is acquired.

## 7. References

- Ohio SETI event dataset and IDL variable schema: https://github.com/planetaryhablab/Ohio-SETI
- Méndez et al., *Arecibo Wow! II* (2025): https://arxiv.org/abs/2508.10657
- Arecibo Wow! Project, *Properties of the Wow Signal* (last update September 2026): https://phl.upr.edu/wow/data
- SciPy IDL SAVE reader: https://docs.scipy.org/doc/scipy/reference/generated/scipy.io.readsav.html
