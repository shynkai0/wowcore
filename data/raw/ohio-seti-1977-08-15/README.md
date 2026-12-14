# Ohio SETI — Wow! event dataset (1977-08-15)

This directory preserves source files from the public `planetaryhablab/Ohio-SETI` repository.

## Provenance and attribution

- Upstream: https://github.com/planetaryhablab/Ohio-SETI
- Upstream ref: `main`; source Git blob IDs and URLs are recorded in `manifest.sha256.json`.
- Dataset attribution: PHL @ UPR Arecibo.
- Upstream license: Creative Commons Attribution 4.0 International (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
- Preserve attribution and license when redistributing.

## Files and evidence classes

| File | Description | Class |
|---|---|---|
| `oseti_19770815_220410.jpg` | Scan of the original Wow! printout page provided by upstream. | `OBSERVED` (archival scan derivative) |
| `oseti_19770815_220410.txt` | Text transcription without header. | `DERIVED` |
| `oseti_19770815_220410.csv` | Structured transcription with header. | `DERIVED` |
| `oseti_19770815_220410.extended.pdf` | Extended tabular transcription with CNT/OBJECT fields. | `DERIVED` |
| `oseti_19770815_220410.sav` | IDL Save-format reanalysis product. | `DERIVED` |

The upstream project describes the dataset as 82 observations and 50 channels. Its README states that `6EQUJ5` appears in row 59 (zero-indexed), channel 02.

## Scientific cautions

These files are not raw receiver voltage, RF/IQ, phase, or full-resolution spectral recordings. The tabular products are transcriptions/reanalysis and must be checked against the scan. Do not overwrite these copies; place corrected or transformed versions in a separate derived-data directory and retain parent-file provenance.

The separate NAAPO N50CH archive of 74 frames (`wow-001`–`wow-074`) is **not** included here. The full archive links are in the F0 inventory. This ingestion is an event-level starter dataset, not completion of archival recovery.
