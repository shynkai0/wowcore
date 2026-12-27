#!/usr/bin/env python3
"""Reproducible first-order calculations for WOW-001 candidate IRAS 19224-2707.

All coordinates are J2000. The beam score is only a geometric proxy, not a
reconstruction of the Big Ear beam response. Distance-dependent quantities are
scenarios, because no validated parallax/distance is currently assigned to the
candidate.
"""
from __future__ import annotations

import json
import math

C_KM_S = 299_792.458
C_M_S = 299_792_458.0
PC_M = 3.085677581491367e16
LY_PER_PC = 3.26156
HI_REST_MHZ = 1420.40575177
WOW_PEAK_MHZ = 1420.7256
WOW_BANDWIDTH_HZ = 10_000.0
WOW_FLUX_JY = 256.0
WOW_FLUX_UNCERTAINTY_JY = 63.0
WOW_DURATION_S = 72.0


def ra_hours(h: int, m: int, s: float) -> float:
    return h + m / 60.0 + s / 3600.0


def dec_degrees(sign: int, d: int, m: int, s: float = 0.0) -> float:
    return sign * (d + m / 60.0 + s / 3600.0)


def angular_offset_arcmin(source: tuple[float, float], center: tuple[float, float]) -> dict:
    ra_s, dec_s = source
    ra_c, dec_c = center
    mean_dec = math.radians((dec_s + dec_c) / 2.0)
    east = (ra_s - ra_c) * 15.0 * 60.0 * math.cos(mean_dec)
    north = (dec_s - dec_c) * 60.0
    return {
        "east_arcmin": east,
        "north_arcmin": north,
        "separation_arcmin": math.hypot(east, north),
    }


def gaussian_proxy(offset: dict, fwhm_east_arcmin: float = 8.0,
                   fwhm_north_arcmin: float = 40.0) -> float:
    """Illustrative elliptical Gaussian; not a Big Ear response model."""
    x = offset["east_arcmin"] / fwhm_east_arcmin
    y = offset["north_arcmin"] / fwhm_north_arcmin
    return math.exp(-4.0 * math.log(2.0) * (x * x + y * y))


def isotropic_band_power_w(distance_pc: float, flux_jy: float) -> float:
    flux_w_m2_hz = flux_jy * 1e-26
    distance_m = distance_pc * PC_M
    return 4.0 * math.pi * distance_m**2 * flux_w_m2_hz * WOW_BANDWIDTH_HZ


def main() -> None:
    source = (
        ra_hours(19, 25, 35),
        dec_degrees(-1, 27, 1, 58),
    )
    phl_2026_center = (
        ra_hours(19, 25, 26),
        dec_degrees(-1, 26, 57, 0),
    )
    paper_2025_center = (
        ra_hours(19, 25, 2),
        dec_degrees(-1, 26, 57, 18),
    )

    offset_2026 = angular_offset_arcmin(source, phl_2026_center)
    offset_2025 = angular_offset_arcmin(source, paper_2025_center)

    v_radio = C_KM_S * (HI_REST_MHZ - WOW_PEAK_MHZ) / HI_REST_MHZ
    wavelength_m = C_M_S / (WOW_PEAK_MHZ * 1e6)
    velocity_width_km_s = C_KM_S * (WOW_BANDWIDTH_HZ / 1e6) / WOW_PEAK_MHZ

    distance_scenarios = []
    for distance_pc in (300.0, 500.0, 1000.0):
        p_low = isotropic_band_power_w(distance_pc, WOW_FLUX_JY - WOW_FLUX_UNCERTAINTY_JY)
        p_nominal = isotropic_band_power_w(distance_pc, WOW_FLUX_JY)
        p_high = isotropic_band_power_w(distance_pc, WOW_FLUX_JY + WOW_FLUX_UNCERTAINTY_JY)
        distance_scenarios.append({
            "distance_pc": distance_pc,
            "light_travel_years": distance_pc * LY_PER_PC,
            "emission_epoch_approx_ce": 1977.0 - distance_pc * LY_PER_PC,
            "transverse_velocity_km_s_at_mu_0_2_arcsec_yr": 4.74047 * 0.2 * distance_pc,
            "transverse_velocity_range_km_s_at_mu_0_1_to_0_3": [
                4.74047 * 0.1 * distance_pc,
                4.74047 * 0.3 * distance_pc,
            ],
            "10_arcsec_nebula_size_pc": distance_pc * 10.0 / 206265.0,
            "isotropic_band_power_w_for_193_256_319_jy": [p_low, p_nominal, p_high],
            "isotropic_energy_j_over_72s_for_193_256_319_jy": [
                p_low * WOW_DURATION_S,
                p_nominal * WOW_DURATION_S,
                p_high * WOW_DURATION_S,
            ],
        })

    result = {
        "candidate": "IRAS 19224-2707",
        "candidate_position_j2000": {
            "ra": "19:25:35",
            "dec": "-27:01:58",
            "source": "Gontcharov 2011, Table 8.1",
        },
        "wow_field_offsets": {
            "phl_september_2026": {
                **offset_2026,
                "gaussian_screen_proxy": gaussian_proxy(offset_2026),
            },
            "mendez_et_al_2025": {
                **offset_2025,
                "gaussian_screen_proxy": gaussian_proxy(offset_2025),
            },
            "proxy_warning": "not a true Big Ear beam efficiency; axes are not rigorously transformed from Az/ZA",
        },
        "signal_propagation": {
            "observed_peak_frequency_mhz": WOW_PEAK_MHZ,
            "hi_rest_frequency_mhz": HI_REST_MHZ,
            "radio_convention_geocentric_velocity_km_s": v_radio,
            "bandwidth_hz": WOW_BANDWIDTH_HZ,
            "velocity_width_km_s": velocity_width_km_s,
            "wavelength_m": wavelength_m,
            "published_f2_heliocentric_velocity_km_s": -84.3972,
            "published_f2_lsr_velocity_km_s": -74.0962,
            "warning": "These are Wow-event velocities, not measured radial velocity of IRAS 19224-2707.",
        },
        "historical_candidate_claims_not_independently_verified": {
            "proper_motion_arcsec_per_year": 0.2,
            "proper_motion_uncertainty_arcsec_per_year": 0.1,
            "nebular_angular_size_arcsec": 10.0,
            "radio_flux_at_1420_mhz_jy": None,
            "distance_pc": None,
            "radial_velocity_km_s": None,
            "classification": "proposed old supernova remnant / rotating radio transient; unconfirmed",
        },
        "conditional_distance_scenarios": distance_scenarios,
        "comparison": {
            "historical_infrared_extrapolation_jy": 100.0,
            "wow_revised_flux_jy": WOW_FLUX_JY,
            "wow_flux_uncertainty_jy": WOW_FLUX_UNCERTAINTY_JY,
            "wow_to_historical_extrapolation_ratio": WOW_FLUX_JY / 100.0,
            "warning": "100 Jy is not a measured radio flux; it was extrapolated from infrared data.",
        },
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
