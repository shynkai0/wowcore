# WOW-001 — SAV decoding runbook

## Purpose

Decode the preserved IDL SAVE artifact using SciPy, preserve the original binary, unwrap the nested `OSETI` record, inventory its fields, and cross-check `SNR_PRINT` and numeric `SNR` against the original 82 × 50 CSV transcription.

## Script and cloud workflow

- Parser: `tools/analyze_wow_sav.py`
- GitHub Actions workflow: `.github/workflows/decode-wow-sav.yml`
- Workflow supports manual dispatch and push-triggered runs on `research/**` when the parser, workflow, SAV, or CSV changes.
- The runner is ephemeral, read-only with respect to repository contents, and has no secrets or write permissions.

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

The script verifies the SAV SHA-256 against the raw manifest before parsing. If the hash differs, execution stops. Do not bypass that check unless source provenance has been independently reviewed.

## Outputs

- `reports/sav-audit/sav-variable-inventory.json`: top-level structures, all unwrapped fields, shapes, dtypes, ranges, samples, versions, comparisons, and derived relationships.
- `reports/sav-audit/sav-numeric-arrays.npz`: numeric fields exported individually for downstream analysis.

The cloud workflow uploads both files as a GitHub Actions artifact (14-day retention at the time of the first successful decode).

## Interpretation safeguards

- The top-level IDL object is a structured record. Always unwrap its fields before summarizing or comparing them.
- `SNR_PRINT` is an 82 × 50 text matrix; `SNR` is a separate 82 × 50 numeric matrix. Never treat these as interchangeable.
- CSV channel tokens are decoded using N50CH notation. Blank CSV cells are blank printout tokens, not missing values in the numeric `SNR` matrix.
- The parser reports array shapes exactly as loaded. It does not infer axis meaning beyond dimensions.
- Variable names such as `FLUX` do not by themselves establish units, calibration, or uncertainty. Cite the dataset documentation and relevant paper.
- Do not infer corrected event frequency from an uncorrected channel cell; account for the filter-bank ordering correction discussed in the archival reanalysis.
- Do not treat the SAVE file's creator metadata as proof of scientific authorship or independent validation.

## Execution status — decoded

The cloud execution succeeded on 2026-12-15.

- GitHub Actions run: [49451411052](https://github.com/shynkai0/wowcore/actions/runs/49451411052)
- Source SAV: 189,372 bytes; SHA-256 verified as `122cca196f7bf89a056fe7f9ed0bf7292ee89edb4c8e0c551d0cc4295bcd4bed`.
- SciPy decoded one top-level `OSETI` record containing 37 fields.
- `SNR_PRINT` matched the CSV exactly in all 1,112 nonblank cells.
- Numeric `SNR` equaled the decoded CSV token value + 0.5 in all 1,112 printed cells.
- The `FLUX/SNR` ratio was constant at 54/30.5 across all 4,100 matrix cells.

Full results and scientific caveats: [sav-decoding-results.md](sav-decoding-results.md).

Do not treat the successful parser run as a complete scientific interpretation. Frequency-axis reconstruction, historical flux calibration, and sky-position analysis remain open tasks.
