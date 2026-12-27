# Evidence and data policy

## Mandatory evidence classes

| Class | Meaning | Examples |
|---|---|---|
| `OBSERVED` | Preserved historical record or faithful transcription | Scan of the original printout; manually transcribed recorded characters with source reference |
| `DERIVED` | Reproducible transformation of observations | Time coordinates inferred from a documented sampling cadence; interval likelihood |
| `SIMULATED` | Model-generated output | Synthetic receiver response; simulated spectrogram; Monte Carlo realization |
| `UNKNOWN` | Not preserved or not established | Original RF voltage samples, phase history, unrecorded channel details |

## Non-negotiable rules

- Never label simulated RF/IQ, spectrograms, or noise as historical measurements.
- Never infer phase, fine modulation, Doppler drift, or spectral morphology from the six intensity characters alone.
- Preserve the original source artifact unchanged. Work from a copy and record a cryptographic hash.
- A transcription must identify the transcriber, source page/region, date, and review status when available.
- Every derived result must list inputs, assumptions, units, algorithm version, and uncertainty treatment.
- Unknown values remain null/unknown; do not fill gaps with plausible values.
- Do not silently reinterpret historical notation. Record alternative interpretations as separate, reviewable hypotheses.

## 6EQUJ5 transcription conventions

The characters encode six quantized intensity/SNR classes. For computational convenience, the character mapping is digits 0–9 followed by letters A–Z = 10–35. The numeric code is the class index, not a recovered analog voltage.

An interval `[k, k+1)` may be used as a working quantization model, but must be explicitly marked as an assumption until confirmed against the primary instrument documentation. Midpoints are derived representatives, not observed values.

## Time convention

The common working cadence is approximately 12 seconds per character. If each character represents one 12-second integration, sample centers are at 6, 18, 30, 42, 54, and 66 seconds relative to the start of the six-bin sequence. This is a derived plotting convention, not an independently recovered absolute timestamp for each bin. Do not place points at 0, 12, ..., 60 and call them bin centers.

## Publication gate

No scientific claim is promoted to a finding unless its evidence chain is reviewable, alternative explanations have been considered, uncertainty is reported, and the result can be reproduced from repository artifacts.
