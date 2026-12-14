# WOW-001 — Event-level transcription analysis and archival image recovery

**Date:** 2026-12-14  
**Branch:** `research/bootstrap-foundation`  
**Status:** Initial analysis complete; high-resolution image located, binary acquisition pending.

## 1. Scope

This note records two parallel activities:
1. Re-examination of the event-level Ohio SETI transcription already preserved in `data/raw/ohio-seti-1977-08-15/`.
2. Identification of the high-resolution institutional image record for the Wow! printout in the Ohio History Connection / Ohio Memory catalog.

This is a source-analysis note, not a claim that the full NAAPO N50CH archive has been recovered.

## 2. CSV inspection — direct transcription result

The upstream file `oseti_19770815_220410.csv` contains 82 observations and 50 channel columns, followed by printout metadata. The CSV was fetched from the upstream GitHub repository and parsed by column; no image OCR was used for this check.

Channel 02 contains the six-character sequence:

| CSV data row (1-based) | Printout time (EST) | Raw channel-02 token | Decoded N50CH value |
|---:|---:|---:|---:|
| 58 | 22:15:35 | 6 | 6 |
| 59 | 22:15:47 | E | 14 |
| 60 | 22:15:59 | Q | 26 |
| 61 | 22:16:10 | U | 30 |
| 62 | 22:16:22 | J | 19 |
| 63 | 22:16:34 | 5 | 5 |

The sequence is therefore **6EQUJ5**. N50CH encodes positive SNR values as 1–9 and A–Z for 10–35 (A=10, …, E=14, Q=26, U=30, J=19). The five timestamp gaps are approximately 11–12 seconds, consistent with the paper's description of approximately 12-second rows.

The six decoded values are a representation of the printout's SNR coding, **not** flux density in Jy and not a recovered continuous waveform. The chart generated from these six samples is a visualization of the transcription only.

### Reproducibility

- Upstream CSV: https://github.com/planetaryhablab/Ohio-SETI/blob/main/oseti_19770815_220410.csv
- Upstream Git blob SHA: `7f340d309ebb6a9b5c52eea125c13fa8160465dd`
- Local SHA-256 recorded in `data/raw/ohio-seti-1977-08-15/manifest.sha256.json`: `5abc2e54d4346b8d44fc1c680d75b3d46231d7394e42fbf7432b52e4c2c9f8e4`
- The dataset README documents 82 observations, 50 channels, and the channel-02 sequence. The present check independently extracts the six tokens from the CSV, but it does **not** independently re-transcribe the scan image cell by cell.

## 3. Comparison with the 2025 reanalysis

Méndez et al., *Arecibo Wow! II: Revised Properties of the Wow! Signal from Archival Ohio SETI Data* (arXiv:2508.10657v1, 2025), reports revised derived parameters:

| Parameter | 2025 reanalysis |
|---|---:|
| Refined event time | 1977-08-15 22:16:06 EST |
| Frequency | 1420.726 ± 0.005 MHz |
| Duration | 73.4 ± 0.5 s |
| Peak SNR | 30.1 ± 0.4 |
| Flux density | ≥256 ± 63 Jy |
| Heliocentric radial velocity | −84 ± 1 km/s |
| LSR radial velocity | −74 ± 2 km/s |

The CSV printout time sequence brackets the refined central time. The paper also explains that the filter-bank channel ordering was inverted relative to a prior assumption and recalculates the channel-02 frequency. These are published, derived measurements and must not be confused with the raw character tokens in the CSV.

The paper discusses compact, cold neutral-hydrogen clouds and related astrophysical emission mechanisms as plausible natural explanations. This is a hypothesis, not a demonstrated identification of the source. The signal remains unexplained; the available evidence does not establish an extraterrestrial transmission or a decodable message.

Paper: https://arxiv.org/abs/2508.10657  
Full text: https://www.researchgate.net/publication/394487843_Arecibo_Wow_II_Revised_Properties_of_the_Wow_Signal_from_Archival_Ohio_SETI_Data/fulltext/689ea796495bc343ed4b42b4

## 4. Ohio History Connection — correct high-resolution record

Two distinct Ohio Memory catalog records must not be conflated:

### 4.1 High-resolution record: item 12429

- Catalog title: **WOW! signal printout**
- Catalog item: https://www.ohiomemory.org/digital/collection/p267401coll32/id/12429
- Creator: North American AstroPhysical Observatory
- Submitting institution: Ohio History Connection
- Original date: 1977-08-15
- Original file name: `AL07146.tif`
- Original file size: **181,641,836 bytes**
- IIIF dimensions: **9048 × 6691 pixels**
- IIIF manifest: https://ohiomemory.org/iiif/info/p267401coll32/12429/manifest.json
- IIIF full-resolution JPEG rendition: https://cdm16007.contentdm.oclc.org/iiif/2/p267401coll32:12429/full/full/0/default.jpg
- IIIF image service: https://cdm16007.contentdm.oclc.org/iiif/2/p267401coll32:12429

The 181 MB figure belongs to this record. The manifest identifies the source TIFF and exposes a full-resolution IIIF JPEG rendition. The IIIF rendition URL is the most practical direct image endpoint for browser download. The original TIFF itself has **not** been downloaded into this repository in this step.

### 4.2 Separate lower-resolution record: item 5816

- Catalog item: https://ohiomemory.org/digital/collection/p267401coll32/id/5816
- File name: `Om1496_1160821_001.tif`
- File size: 760.133 KB
- Dimensions: 2646 × 2000 pixels
- IIIF manifest: https://ohiomemory.org/iiif/info/p267401coll32/5816/manifest.json

This is a different catalog object. It is not the 181 MB master record.

### 4.3 BigEar.org high-resolution reproduction

BigEar.org's Wow! page identifies its displayed image as a scan of a **color copy** of the original computer printout and links a much larger PNG:

- Page: https://bigear.org/wowmenu.htm
- Direct image: https://bigear.org/wow-034_hires.png

The page describes this rendition as approximately 100 MB. It is a useful comparison image, but its stated lineage is a later color copy, not the Ohio History Connection TIFF master.

## 5. Acquisition status and limitations

The catalog records and IIIF endpoints have been inspected and their metadata extracted. The current execution environment could not transfer the large image binaries: direct outbound download attempts failed at network/proxy resolution. Therefore:

- The 181 MB TIFF has been **located and identified**, not downloaded or hash-verified here.
- The full-resolution IIIF JPEG endpoint is documented for retrieval.
- The BigEar.org 100 MB PNG is a secondary comparison source and remains unacquired.
- No SHA-256 is assigned to either image until the actual bytes are downloaded.
- Ohio History Connection's catalog states that online access is for research purposes; redistribution/republication rights must be checked before committing the high-resolution image to a public repository.

## 6. Next validation steps

1. Download the IIIF full-resolution JPEG rendition and, if available through the catalog's download function, the original TIFF.
2. Record exact byte count, dimensions, format, SHA-256, source URL, and retrieval timestamp.
3. Compare the Ohio Memory high-resolution image, BigEar.org color-copy scan, and the event-level GitHub JPG without modifying the preserved originals.
4. Independently transcribe channel 02 and adjacent channels from the highest-resolution image; record disagreements against the CSV.
5. Only after rights and provenance review, decide whether the image binary belongs in Git LFS, an archival object store, or only as a documented external source.
6. Keep the 74-frame NAAPO `wow-001`–`wow-074` archive and adjacent frames `013-411` / `013-412` as a separate unresolved acquisition target.

## 7. Evidence classification

- CSV character sequence: `DERIVED` transcription, programmatically extracted from the preserved upstream CSV.
- GitHub JPG: `OBSERVED` archival scan derivative, per upstream dataset description.
- Ohio Memory item 12429: institutional catalog record for a high-resolution archival image; metadata verified, binary not yet acquired.
- BigEar.org high-resolution PNG: reproduction scan of a later color copy, per the hosting page.
- Revised frequency, duration, flux, velocity, and coordinates: `DERIVED` values from the 2025 paper.


## 8. Subsequent full-table audit and current project update

A later audit read all 82 CSV observations and all 50 channel columns. The channel-02 sequence remains confirmed at data rows 58–63, with a peak token `U` (=30) at row 61. Across the full table, 76 row intervals are 12 seconds, four are 11 seconds, and one is 15 seconds. The full audit and the preliminary IDL SAVE structure check are documented in `docs/science/full-event-dataset-audit.md`.

**Time-zone clarification:** the source printout labels its time field EST. In August 1977, Ohio civil time was EDT, so 22:16:06 EST on the printout corresponds to 23:16:06 EDT locally and 03:16:06 UTC on 1977-08-16. Preserve the printout's original EST label; store the EDT conversion as a separate derived field.

**Flux-calibration update:** the 256 ± 63 Jy value above is the 2025 paper's estimate. The Arecibo Wow! project's data page, updated September 2026, now summarizes the peak flux density as exceeding 300 Jy. These values are successive project-derived interpretations, not values encoded directly by `6EQUJ5`. The event-level SAV README's `FLUX` field is described as assuming a 54 Jy maximum and must not be treated as the latest calibration without reconstructing its calibration model.
