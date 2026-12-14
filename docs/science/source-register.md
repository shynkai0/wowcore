# Source register — WOW-001

This register tracks sources discovered and assessed for WOW-001. Discovery does not imply that an underlying artifact has been acquired or verified. See `docs/science/f0-source-inventory.md` for the F0 provenance and access log.

| ID | Source | Role | Status / limitations |
|---|---|---|---|
| SRC-BE-001 | [Jerry R. Ehman, Big Ear Wow! 30th Anniversary Report](https://www.bigear.org/Wow30th/wow30th.htm) | First-person technical account of the Big Ear, N50CH processing, printout semantics, dual-horn geometry, and signal limitations | Inspected. Retrospective technical testimony; corroborate with surviving code and records. |
| SRC-BE-002 | Original Big Ear printout / archival scan associated with Jerry R. Ehman; held by Ohio History Connection | Primary historical artifact for the `6EQUJ5` record and handwritten annotation | Physical artifact custody is reported by Ehman. Online BigEar image is described as a scan of a later color copy. Exact archival accession and WOW-001's chosen scan/hash remain pending. |
| SRC-BE-003 | Big Ear instrument and observing documentation | Receiver, feed-horn geometry, beam response, channelization, and observing cadence | Ehman's report inspected; additional engineering documentation and primary drawings still required. |
| SRC-BE-004 | [NAAPO N50CH archive](https://argus.naapo.org/~rchilders/) | Scans of historical 50-channel Big Ear printouts, including the `wow` folder | Archive identified. Arecibo Wow! II reports 74 files named `wow-001` to `wow-074`; no files ingested or hashed by WOW-001 yet. |
| SRC-BE-005 | NAAPO N50CH ancillary assembler/FORTRAN material | Historical N50CH processing implementation and software-change investigation | Existence of extensive IBM 1030 assembler/FORTRAN IV printouts (circa 1984) reported in 2025 paper; exact files and hashes pending. |
| SRC-BE-006 | [NAAPO continuum strip-chart archive](http://naapo.org/~rchilders/lobes_data/misc/continuum_scans/Photos-1-001.zip) | Continuum receiver scans from approximately 1977-08-16 to 1977-08-17 | Contextual instrument record, not the narrowband Wow! data. Files not ingested; separate from N50CH. |
| SRC-BE-007 | NAAPO / Ohio SETI LOBES digital survey, 1993-1997 | Later 3,000-channel SETI and concurrent continuum survey data | Separate receiver/data regime; useful for later survey context and repeat searches, not a substitute for 1977 samples. Not ingested. |
| SRC-BE-008 | [Ohio Sky Survey source catalogue](https://argus.naapo.org/~rchilders/OSS.txt) | Contextual radio-source catalogue at 1415 MHz | Public text file located. Catalogue coordinates are J1950; not an event record. |
| SRC-BE-009 | [Ohio History Connection catalog representation](https://artsandculture.google.com/asset/wow-signal-printout/lAG6YQq2sCkAwQ) | Institutional catalog record for the printout | Catalog metadata located. Online access is stated for research purposes; reproduction rights require review. |
| SRC-BE-010 | [Méndez et al. (2025), Arecibo Wow! II](https://arxiv.org/abs/2508.10657) | Modern reanalysis and description of surviving Ohio SETI archives | arXiv:2508.10657v1 inspected. Revised values are derived results, not primary observations. OCR needs human validation; N50CH changes are incompletely documented. |
| SRC-BE-011 | [Ohio Historical Center display and archive history](https://bigear.org/odisplays/ohscol/ohscol.htm) | Ehman's first-person account of donation/storage and photographs of the 2002 display | Inspected. Photos are display-case images, not calibrated archival scans. |
| SRC-BE-012 | [NAAPO Argus Data Page](https://argus.naapo.org/~rchilders/) | Archive landing page and custodian notes for N50CH, continuum, LOBES, OSS, and checksums | Inspected. Index/landing page only; individual N50CH archive frames still require capture and verification. |
| SRC-BE-013 | [planetaryhablab/Ohio-SETI](https://github.com/planetaryhablab/Ohio-SETI) | Event-level Wow! printout scan, 82-observation transcription, extended PDF, and IDL reanalysis | Initial batch copied byte-for-byte into `data/raw/ohio-seti-1977-08-15/`; upstream CC BY 4.0. SHA-256 and upstream Git blob IDs recorded in the local manifest. Not raw RF/IQ. Independent transcription review pending. |
| SRC-LIT-001 | Kipping & Gray (2022), stochastic/intermittent technosignature scenarios | Context for evaluating intermittency and the dual-horn non-detection | Bibliographic metadata identified in Arecibo Wow! II references; exact paper text and claims still require separate review. |
| SRC-OAI-001 | [OpenAI math repository](https://github.com/openai/math), including result 362 and its Lean formalization | Candidate mathematical reference for kinetic plasma PDEs; formal-methods precedent | Not evidence about the Wow! event. Result assumptions and formalization require independent review. See `docs/research/openai-open-source-assessment.md`. |

## Source intake checklist

- [ ] Capture canonical URL or archive/catalog identifier.
- [ ] Record author/institution, title, publication date, access date, and version.
- [ ] Preserve original file unchanged where licensing and access permit.
- [ ] Compute SHA-256 for each preserved file.
- [ ] Record page, figure, table, or image region supporting each transcription.
- [ ] Separate direct source statements from our interpretation.
- [ ] Record contradictions and independent corroboration.
- [ ] Assign evidence class and review status.

## Known evidence gap

No raw receiver voltage samples, RF/IQ samples, phase history, or complete original high-resolution spectrogram for the Wow! event have been established as available to WOW-001. Treat these as `UNKNOWN` until a traceable source demonstrates otherwise.

## Current F0 state

Source discovery, first-pass inventory, and an initial event-level dataset ingestion are recorded in `docs/science/f0-source-inventory.md`. The full 74-frame N50CH archive and adjacent pages have not yet been downloaded. F0 remains in progress.
