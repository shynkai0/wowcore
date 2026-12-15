# WOW-001 — F2 Doppler and radial-velocity reconstruction

**Status:** automated reconstruction implemented; numerical result pending the GitHub Actions run  
**Branch:** `research/bootstrap-foundation`  
**Input frequency:** F1 corrected channel-2 peak, 1420.7256 MHz  
**Rest frequency:** neutral-hydrogen 21 cm hyperfine line, 1420.40575177 MHz

## 1. Reference-frame chain

F2 separates three operations that must not be collapsed into a single Doppler calculation:

1. Convert the measured frequency to a radio-convention radial velocity in the frequency's input frame:
   `v_radio = c × (nu_rest - nu_observed) / nu_rest`.
2. Add the Earth's heliocentric radial-velocity correction at the event epoch to obtain the heliocentric velocity.
3. Convert heliocentric velocity to the Local Standard of Rest (LSR) using the Sun's peculiar motion projected along the target line of sight:
   `V_LSR = V_helio + U cos(l) cos(b) + V sin(l) cos(b) + W sin(b)`.

Positive radial velocity denotes recession; a frequency above the H I rest frequency is a blueshift and therefore produces a negative velocity.

## 2. Adopted event metadata

- Refined event epoch: 1977-08-16 03:16:06 UTC, as tabulated in Méndez et al. (2025).
- Two possible Big Ear horn positions are retained; the original feed identity is unresolved:
  - Positive/east horn: RA 19h25m02s, Dec −26°57′18″ (J2000).
  - Negative/west horn: RA 19h27m55s, Dec −26°57′13″ (J2000).
- Earth correction is evaluated at the geocentre. This deliberately excludes the observatory's rotational velocity and matches a geocentric-to-heliocentric conversion.
- Adopted solar peculiar motion: (U, V, W) = (11.69, 10.16, 7.67) km/s, as used in Méndez et al. (2026).

## 3. Independent cross-check

Méndez et al. (2026), Eq. 3 and footnote 5, state the heliocentric-to-LSR correction explicitly. The article also gives a historical calibration point for the earlier 1420.356 MHz frequency: approximately +10.5 km/s in the geocentric frame and −6.39 km/s heliocentric. The F2 script calculates this 1420.356 MHz control with the same epoch and coordinate correction. Agreement is used as a sign/convention check, not as a fit parameter.

## 4. Precision and limitations

- The 10 kHz channel width corresponds to approximately ±1.06 km/s under the radio velocity convention.
- The relativistic Doppler velocity is also reported as a convention cross-check; it differs from the radio convention by less than 0.01 km/s at this offset.
- The two candidate coordinates are evaluated separately.
- The Earth correction is based on Astropy's built-in solar-system ephemeris and geocentric location.
- The 2025 paper reports VHEL = −84 ± 1 km/s and VLSR = −74 ± 2 km/s. F2 must compare the independently calculated values with these intervals and retain any mismatch; it must not force the result to the published numbers.
- The 2025 paper describes the N50CH frequency reference as galactic-standard-of-rest adjusted. The velocity reconstruction follows the explicit geocentric-to-heliocentric plus heliocentric-to-LSR method independently documented in the 2026 Arecibo paper; the terminology of the old instrument reference is retained as an interpretive caveat pending source-level instrument documentation.

## 5. Reproducibility

- `packages/science/src/wowcore_science/velocity.py`: pure radio/relativistic Doppler and solar-vector conversions.
- `tests/test_velocity.py`: numerical and validation tests.
- `tools/reconstruct_wow_velocity.py`: Astropy orbital correction, both horn solutions, and historical-frequency control.
- `.github/workflows/wow-velocity-f2.yml`: hash verification, SAV decode, F1 reconstruction, F2 calculation, tests, lint, and artifact upload.
- Output artifact: `wow-velocity-reconstruction-<run-id>`, containing `wow-velocity-reconstruction-f2.json`.

## 6. References

- Méndez et al. (2025), *Arecibo Wow! II*, Section 7 and Table 4: https://arxiv.org/abs/2508.10657
- Méndez et al. (2026), *Arecibo Wow! I. An Astrophysical Explanation for the Wow! Signal*, Eq. 3 and footnote 5, published 2026-12-14: https://doi.org/10.3847/1538-4357/ae8d24
- Astropy coordinates and radial-velocity correction: https://docs.astropy.org/en/stable/coordinates/velocities.html
