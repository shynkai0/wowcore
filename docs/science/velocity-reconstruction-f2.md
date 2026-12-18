# WOW-001 — F2 Doppler and radial-velocity reconstruction

**Status:** complete; reproducible GitHub Actions run succeeded  
**Branch:** research/bootstrap-foundation  
**Workflow run:** https://github.com/shynkai0/wowcore/actions/runs/49467355178  
**Artifact:** wow-velocity-reconstruction-49467355178 (30-day retention)  
**Input frequency:** F1 corrected channel-2 peak, 1420.7256 MHz  
**Rest frequency:** neutral-hydrogen 21 cm hyperfine line, 1420.40575177 MHz

## 1. Reference-frame chain

F2 separates three operations that must not be collapsed into a single Doppler calculation:

1. Convert the corrected frequency to a radio-convention radial velocity:
   v_radio = c × (nu_rest - nu_observed) / nu_rest.
2. Add Earth's heliocentric radial-velocity correction at the event epoch to obtain the heliocentric velocity.
3. Convert heliocentric velocity to the Local Standard of Rest (LSR) using the Sun's peculiar motion projected along the target line of sight:
   V_LSR = V_helio + U cos(l) cos(b) + V sin(l) cos(b) + W sin(b).

Positive radial velocity denotes recession; a frequency above the H I rest frequency is a blueshift and therefore produces a negative velocity.

## 2. Inputs and assumptions

- Refined event epoch: 1977-08-16 03:16:06 UTC (Méndez et al. 2025).
- Frequency: 1420.7256 MHz, reconstructed from the SAV LO values with the corrected F1 channel mapping.
- H I rest frequency: 1420.40575177 MHz.
- Both 2025 candidate horn coordinates are retained:
  - Positive/east horn: RA 19h25m02s, Dec −26°57′18″ (J2000).
  - Negative/west horn: RA 19h27m55s, Dec −26°57′13″ (J2000).
- Earth's correction is evaluated at the geocentre. This excludes the observatory's rotational velocity and provides a geocentric-to-heliocentric correction.
- Solar peculiar motion: (U, V, W) = (11.69, 10.16, 7.67) km/s, following Méndez et al. (2026).
- Astropy built-in solar-system ephemeris is used for the Earth correction.

## 3. Numerical results

| Quantity | Positive/east horn | Negative/west horn |
|---|---:|---:|
| Geocentric radio velocity | −67.5075 km/s | −67.5075 km/s |
| Earth → heliocentric correction | −16.8897 km/s | −16.6194 km/s |
| **Heliocentric velocity** | **−84.3972 km/s** | **−84.1269 km/s** |
| Solar peculiar-motion projection | +10.3010 km/s | +10.2104 km/s |
| **LSR velocity** | **−74.0962 km/s** | **−73.9165 km/s** |

Both horn solutions are consistent with the 2025 published values:
- Published heliocentric: −84 ± 1 km/s.
- Published LSR: −74 ± 2 km/s.

The reconstructed values fall inside both published intervals without fitting or forcing the calculation to those values.

## 4. Historical calibration control

Méndez et al. (2026) give an earlier-frequency control: 1420.356 MHz corresponds to approximately +10.5 km/s geocentric and −6.39 km/s heliocentric.

Using the same event epoch and east-horn coordinate, F2 obtains:
- Geocentric: +10.5007 km/s.
- Heliocentric: −6.3890 km/s.
- Published heliocentric control: −6.39 km/s.

The difference is approximately 0.001 km/s. This is a strong independent sign and convention check for the geocentric-to-heliocentric correction. The west-horn control is −6.1187 km/s because its sky direction gives a different Earth radial-velocity projection.

## 5. Coordinate consistency issue

The 2025 Table 4 lists the revised positive/east horn as Galactic l = 11.62°, b = −17.85°. Transforming the same table's equatorial coordinate (RA 19h25m02s, Dec −26°57′18″, J2000) with Astropy gives:
- l = 11.6175°
- b = −18.8181°

The longitude agrees, but the latitude differs by approximately 0.97°. The 2026 paper's earlier east-horn Galactic latitude (−18.89°) is close to the transformed equatorial coordinate, suggesting the −17.85° value in the revised 2025 table may be a coordinate-table inconsistency. We do not silently substitute one value for another.

F2 computes the LSR projection from the equatorial coordinates, transformed consistently into Galactic coordinates. Repeating the east-horn LSR projection with the 2025 table's printed Galactic coordinates changes the result from −74.0962 to −73.9011 km/s, only about 0.20 km/s. This is smaller than the approximately 1.06 km/s half-channel velocity width. The discrepancy is retained as a data-quality note, not treated as a new physical effect.

For the west horn, the transformed and tabulated Galactic coordinates agree to within about 0.01°.

## 6. Precision, interpretation, and limitations

- The 10 kHz channel width corresponds to approximately ±1.06 km/s under the radio velocity convention.
- The relativistic Doppler result at the peak is −67.4999 km/s, differing from the radio convention by about 0.0076 km/s.
- The horn identity remains unresolved; both solutions are reported.
- The geocentric correction excludes Big Ear's surface rotational velocity.
- The 2025 paper describes the N50CH frequency reference as adjusted to a galactic-standard frame. F2 keeps the frequency-to-velocity, geocentric-to-heliocentric, and heliocentric-to-LSR operations explicit. The historical 1420.356 MHz control supports the sign and magnitude of the heliocentric correction, but the original N50CH frame terminology still deserves a separate instrument-level audit.
- Agreement with the published velocities constrains the Doppler interpretation; it does not identify the emitter or prove an extraterrestrial origin.

## 7. Reproducibility

- packages/science/src/wowcore_science/velocity.py: radio/relativistic Doppler and solar-vector functions.
- tests/test_velocity.py: numerical and input-validation tests.
- tools/reconstruct_wow_velocity.py: Astropy Earth correction, both horn solutions, and historical-frequency control.
- .github/workflows/wow-velocity-f2.yml: SAV hash verification, decode, F1 reconstruction, F2 calculation, tests, lint, and JSON artifact upload.
- Workflow 49467355178 passed all steps, including tests, Ruff, original SAV hash verification, SAV decode, F1 reconstruction, F2 calculation, and artifact upload.
- Artifact ID: 16845527045; file: wow-velocity-reconstruction-f2.zip.

## 8. References

- Méndez et al. (2025), Arecibo Wow! II: Revised Properties of the Wow! Signal from Archival Ohio SETI Data, Section 7 and Table 4: https://arxiv.org/abs/2508.10657
- Méndez et al. (2026), Arecibo Wow! I. An Astrophysical Explanation for the Wow! Signal, Eq. 3 and footnote 5, online publication 2026-12-14: https://doi.org/10.3847/1538-4357/ae8d24
- Astropy, radial-velocity corrections: https://docs.astropy.org/en/stable/coordinates/velocities.html
