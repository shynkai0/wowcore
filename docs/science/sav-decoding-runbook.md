# WOW-001 — SAV decoding runbook

## Purpose

Decode the preserved IDL SAVE artifact using SciPy, without modifying the raw source file. The script inventories saved variables and compares `SNR_PRINT` with the original 82 × 50 CSV transcription where shapes permit.

## Script

`tools/analyze_wow_sav.py`

## Requirements

- Python 3.10+
- NumPy
- SciPy

Install in an isolated environment:

```powershell
py -3 -m venv .venv-wow-sav
.\.venv-wow-sav\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install numpy scipy
```

## Execute from the repository root

```powershell
python tools/analyze_wow_sav.py `
  --sav data/raw/ohio-seti-1977-08-15/oseti_19770815_220410.sav `
  --csv data/raw/ohio-seti-1977-08-15/oseti_19770815_220410.csv `
  --out reports/sav-audit
```

The script verifies the SAV SHA-256 against the raw manifest before parsing. If the hash differs, execution stops. Do not bypass that check unless the source provenance has been independently reviewed.

## Expected outputs

- `reports/sav-audit/sav-variable-inventory.json`: variable names, shapes, dtypes, numeric ranges, initial samples, software versions, and SNR-vs-CSV comparison.
- `reports/sav-audit/sav-numeric-arrays.npz`: numeric arrays exported for subsequent analysis.

## Interpretation safeguards

- The script reports array shapes exactly as SciPy loads them. It does not presume that the first axis is time or that the second axis is channel.
- It compares `SNR_PRINT` to the CSV only if the shapes are compatible with 82 × 50 or 50 × 82.
- CSV blanks are represented as NaN, not zero.
- Variable names such as `FLUX` do not by themselves establish units, calibration, or uncertainty. Those must be recovered from the dataset documentation and relevant paper.
- Do not treat the SAVE file's creator metadata as proof of scientific authorship or independent validation.

## Execution status (2026-12-14)

The parser script has been committed, but the SAV has **not yet been decoded with SciPy** in this session. The connected Windows Desktop Commander device was offline, and the analysis runtime could not retrieve the binary directly from GitHub. The prior binary-string inspection is preliminary and is not a substitute for `scipy.io.readsav`.

Once the script is run, preserve both generated outputs and record their SHA-256 hashes in the project audit. Do not mark the SAV decoding task complete until the JSON inventory has been inspected and the SNR comparison results have been reviewed.
