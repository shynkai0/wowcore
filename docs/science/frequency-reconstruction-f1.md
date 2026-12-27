# WOW-001 — F1 frequency-axis reconstruction

**Status:** implemented and locally validated against the decoded SAV artifact  
**Branch:** `research/bootstrap-foundation`  
**Reference method:** Méndez et al. (2025), Section 7, Equation 5  
**Input:** decoded `sav-numeric-arrays.npz` from Actions run 49451411052

## 1. Scientific result

The maximum event sample is SAV row 61, channel 2, with `SNR = 30.5` and printed second-LO frequency `f_2LO = 120.185 MHz`.

The observation occurred on 1977-08-15, before the documented 1977-12-13 second-LO reference change. Therefore this reconstruction uses `f_2LOc = 120.1 MHz`, not 119.9 MHz.

The corrected mapping is:

```
f_c = (f_2LO - f_2LOc) + 1420.4056 MHz
f_n = f_c + (25.5 - n) * 0.010 MHz
```

At the peak:
- `f_c = 1420.4906 MHz`
- Channel 2: `1420.7256 MHz`
- Published value: `1420.726 MHz`
- Difference: `-0.4 kHz`
- Channel half-width: `5 kHz`

The reconstructed value is therefore consistent with the published value and lies well within the stated half-channel uncertainty.

## 2. Six event samples

| SAV row | Printout time (EST label) | 2nd LO (MHz) | Channel 2 SNR | Reconstructed MHz |
|---:|---:|---:|---:|---:|
| 58 | 22:15:35 | 120.184 | 6.5 | 1420.7246 |
| 59 | 22:15:47 | 120.184 | 14.5 | 1420.7246 |
| 60 | 22:15:59 | 120.184 | 26.5 | 1420.7246 |
| 61 | 22:16:10 | 120.185 | 30.5 | 1420.7256 |
| 62 | 22:16:22 | 120.185 | 19.5 | 1420.7256 |
| 63 | 22:16:34 | 120.185 | 5.5 | 1420.7256 |

The slight 1 kHz step is due to the recorded second-LO setting changing from 120.184 to 120.185 MHz during the event. This is a quantized instrument setting, not evidence of a resolved astrophysical frequency drift.

## 3. Why the archived FREQ_CHAN values cannot be used directly

At row 61, channel 2, the archived `FREQ_CHAN` value is 1420.4556 MHz. The corrected result is 1420.7256 MHz, a 270 kHz difference.

The 2025 analysis identifies two relevant issues:
1. The N50CH filter-bank order is inverted relative to the earlier assumption: frequency decreases as channel number increases.
2. The second-LO reference was 120.1 MHz before 1977-12-13 and 119.9 MHz afterward.

The legacy `CFREQ`/`FREQ_CHAN` arrays encode the earlier reference/order convention. They are retained as provenance and comparison data, not treated as the corrected event frequency. The two corrections partially offset each other numerically; this is why the discrepancy must be decomposed rather than described as a simple channel reversal.

## 4. Implementation and reproducibility

- `packages/science/src/wowcore_science/frequency.py`: pure frequency mapping function; requires the date-appropriate LO reference explicitly.
- `tests/test_frequency.py`: known-value, ordering, and input-validation tests.
- `tools/reconstruct_wow_frequency.py`: consumes the decoded NPZ and exports a full 82 × 50 frequency table plus event JSON.
- `reports/frequency-reconstruction/wow-frequency-axis.csv`: 4,100 reconstructed channel frequencies.
- `reports/frequency-reconstruction/wow-frequency-reconstruction.json`: event and peak result.

## 5. Scope and caveats

This reconstructs the instrument's calibrated channel-frequency axis from the recorded LO values and the published hardware/software mapping. It does not recreate a raw RF spectrum, phase, or voltage waveform. The 10 kHz channel width limits the frequency precision; reporting additional decimal places is useful for reproducibility, not a claim of sub-channel resolution.

The 1420.726 MHz result is an observed frequency reported by the archival reanalysis. Its conversion to heliocentric and LSR velocities is a separate frame-correction step and is not performed here.

## 6. Reference

Méndez et al. (2025), *Arecibo Wow! II: Revised Properties of the Wow! Signal from Archival Ohio SETI Data*, Section 7, Equation 5: https://arxiv.org/abs/2508.10657
