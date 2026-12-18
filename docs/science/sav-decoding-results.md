# WOW-001 — SAV decoding results

**Status:** decoded and structurally audited  
**Execution:** GitHub Actions run [49451411052](https://github.com/shynkai0/wowcore/actions/runs/49451411052)  
**Branch:** `research/bootstrap-foundation`  
**Parser revision:** `f60539446f03575fe163bb6e9087beca862eee24`  
**SAV SHA-256:** `122cca196f7bf89a056fe7f9ed0bf7292ee89edb4c8e0c551d0cc4295bcd4bed`  
**SAV size:** 189,372 bytes — hash verified before parsing  
**Runtime:** Python 3.11 / SciPy 1.17.1 / NumPy 2.4.6

## 1. Structure decoded

SciPy `scipy.io.readsav` successfully decoded the IDL SAVE file.

- One top-level variable: `OSETI`.
- `OSETI` is a one-record structured IDL object containing **37 fields**.
- The earlier parser treated these fields as independent top-level variables. That was incorrect; the parser was fixed to unwrap the record and preserve nested array shapes.

Fields include observatory/telescope metadata, date/time, RA/Dec, `TIME`, `MJD`, `LST`, `CHAN`, `SNR`, `SNR_PRINT`, `FLUX`, `FREQ_CHAN`, and `FREQ_CHAN_VEL`.

Key array dimensions:

| Field | Shape | Observed range / value |
|---|---:|---:|
| `SNR` | 82 × 50 | 0.5–30.5 |
| `SNR_PRINT` | 82 × 50 | 1,112 nonblank text cells |
| `FLUX` | 82 × 50 | 0.8852459–54.0 |
| `FREQ_CHAN` | 82 × 50 | 1420.4226–1420.9426 MHz |
| `FREQ_CHAN_VEL` | 82 × 50 | -113.3455 to -3.5896 |
| `TIME` / `MJD` / `LST` | 82 each | 82 time samples |
| `CHAN` | 50 | channel indices 1–50 |

## 2. Independent comparison with the CSV transcription

The comparison was performed after unwrapping the nested IDL record.

- The decoded `SNR_PRINT` text matrix and the original CSV contain **1,112 nonblank cells each**.
- All **1,112 of 1,112** nonblank cells match exactly.
- There are zero mismatches, zero CSV-only cells, and zero SAV-only printed tokens.
- The numeric `SNR` matrix has 4,100 finite cells (82 × 50); it is not the same field as `SNR_PRINT`.

For every one of the 1,112 printed cells, the numeric relation is exact:

```
SNR = decoded_N50CH_CSV_value + 0.5
```

- Exact matches after adding 0.5: **1,112 / 1,112**.
- Mean signed difference `SNR - CSV_code`: **+0.5**.
- The CSV's blank cells are blank in `SNR_PRINT`; they are not absent values in the numeric `SNR` matrix.

This resolves the transcription relationship: the CSV is a faithful text transcription of `SNR_PRINT`, while `SNR` stores the underlying numeric values with a half-unit offset relative to the N50CH code.

## 3. The 6EQUJ5 event in the numeric matrix

For channel 2, the six printed samples map to the following values:

| Printout time (EST label) | N50CH token | SAV `SNR` | SAV `FLUX` |
|---|---:|---:|---:|
| 22:15:35 | 6 | 6.5 | 11.5082 |
| 22:15:47 | E | 14.5 | 25.6721 |
| 22:15:59 | Q | 26.5 | 46.9180 |
| 22:16:10 | U | 30.5 | 54.0000 |
| 22:16:22 | J | 19.5 | 34.5246 |
| 22:16:34 | 5 | 5.5 | 9.7377 |

The maximum in the entire `SNR` matrix is **30.5**, at zero-based array index `[60, 1]` (row 61, channel 2). The corresponding `FLUX` value is **54.0**.

The time labels above preserve the original printout's EST label. Civil-time conversion for Ohio in August 1977 is documented separately in the event dataset analysis.

## 4. FLUX relationship — important calibration boundary

Across all 4,100 matrix cells, the stored arrays satisfy:

```
FLUX / SNR = 1.770491803278688... = 54 / 30.5
```

The maximum absolute floating-point residual from `FLUX = SNR × (54 / 30.5)` is approximately `7.1e-15`.

This is a property of the saved dataset's internal scaling. It is consistent with the source README's statement that the `FLUX` field assumes a 54 Jy peak. It is **not** an independent measurement of the signal's absolute flux and must not be substituted for later recalibration estimates (including the 2025 archival reanalysis). The stored value 54.0 and the later estimates refer to different calibration treatments.

## 5. Scientific cautions

- The SAV is a structured data product, not raw RF/IQ waveform data.
- The 82 × 50 matrices preserve time/channel samples but do not supply phase-coherent raw receiver voltages.
- Channel ordering and frequency interpretation must account for the filter-bank ordering issue discussed in the 2025 reanalysis. Do not infer the corrected event frequency from a single uncorrected `FREQ_CHAN` cell.
- `SNR_PRINT` is the printable token matrix; `SNR` is the numeric matrix. Keep these separate in future analyses.
- `FLUX` is a derived/scaled field in this archive; its units and historical calibration convention must be cited when used.

## 6. Generated outputs

GitHub Actions artifact: `wow-sav-decode-49451411052` (ZIP containing both files; retention 14 days from 2026-12-15).

- `sav-variable-inventory.json` — SHA-256: `e1e39f0c8a8a862af24956e559d2299dc5805f5ca8c54362476089926ac03420`
- `sav-numeric-arrays.npz` — SHA-256: `5f0c91d4ac81f26eff90f87195779723f108357d0696da3b4e270fda9d891fba`

The workflow is reproducible from `.github/workflows/decode-wow-sav.yml`. It checks the source SAV hash before running the parser and uploads the JSON inventory and NPZ archive as a workflow artifact.

## 7. Next research steps

1. [x] Audit `FREQ_CHAN`/`CFREQ` against the corrected channel ordering and date-specific second-LO reference in the archival reanalysis.
2. [x] Reconstruct the 82 × 50 frequency axis and the six-sample event track. See [frequency-reconstruction-f1.md](frequency-reconstruction-f1.md).
3. Trace the `FLUX` scaling convention to the dataset's source code/documentation and compare it explicitly with the revised flux estimate.
4. Investigate the `OBJECT` field and coordinate/time arrays for catalog and pointing context, retaining the two-horn positional ambiguity.
