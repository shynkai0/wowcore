"""Doppler and reference-frame conversions for the Wow! signal."""
from __future__ import annotations

import math

SPEED_OF_LIGHT_KM_S = 299_792.458
HI_21CM_REST_FREQUENCY_MHZ = 1420.40575177

# Solar peculiar velocity relative to the LSR, from Méndez et al. (2026),
# using the Wang et al. (2021) kinematic convention.
SOLAR_U_KM_S = 11.69
SOLAR_V_KM_S = 10.16
SOLAR_W_KM_S = 7.67


def radio_velocity_from_frequency(
    observed_frequency_mhz: float,
    rest_frequency_mhz: float = HI_21CM_REST_FREQUENCY_MHZ,
) -> float:
    """Return radio-convention radial velocity in km/s for the input frame.

    Positive velocity is recession; a frequency above rest is a blueshift.
    This function does not change reference frame.
    """
    if not math.isfinite(observed_frequency_mhz) or observed_frequency_mhz <= 0:
        raise ValueError("observed_frequency_mhz must be finite and positive")
    if not math.isfinite(rest_frequency_mhz) or rest_frequency_mhz <= 0:
        raise ValueError("rest_frequency_mhz must be finite and positive")
    return SPEED_OF_LIGHT_KM_S * (rest_frequency_mhz - observed_frequency_mhz) / rest_frequency_mhz


def relativistic_velocity_from_frequency(
    observed_frequency_mhz: float,
    rest_frequency_mhz: float = HI_21CM_REST_FREQUENCY_MHZ,
) -> float:
    """Return the relativistic radial velocity in km/s for comparison."""
    if not math.isfinite(observed_frequency_mhz) or observed_frequency_mhz <= 0:
        raise ValueError("observed_frequency_mhz must be finite and positive")
    if not math.isfinite(rest_frequency_mhz) or rest_frequency_mhz <= 0:
        raise ValueError("rest_frequency_mhz must be finite and positive")
    ratio_squared = (observed_frequency_mhz / rest_frequency_mhz) ** 2
    return SPEED_OF_LIGHT_KM_S * (1.0 - ratio_squared) / (1.0 + ratio_squared)


def solar_peculiar_projection_km_s(
    galactic_longitude_deg: float,
    galactic_latitude_deg: float,
    *,
    solar_u_km_s: float = SOLAR_U_KM_S,
    solar_v_km_s: float = SOLAR_V_KM_S,
    solar_w_km_s: float = SOLAR_W_KM_S,
) -> float:
    """Project the Sun's peculiar velocity onto the target line of sight.

    U points toward the Galactic centre, V in the direction of Galactic
    rotation, and W toward the North Galactic Pole.
    """
    values = (
        galactic_longitude_deg,
        galactic_latitude_deg,
        solar_u_km_s,
        solar_v_km_s,
        solar_w_km_s,
    )
    if not all(math.isfinite(value) for value in values):
        raise ValueError("angles and solar-motion components must be finite")
    if not -90 <= galactic_latitude_deg <= 90:
        raise ValueError("galactic_latitude_deg must be between -90 and 90 degrees")

    longitude = math.radians(galactic_longitude_deg)
    latitude = math.radians(galactic_latitude_deg)
    return (
        solar_u_km_s * math.cos(longitude) * math.cos(latitude)
        + solar_v_km_s * math.sin(longitude) * math.cos(latitude)
        + solar_w_km_s * math.sin(latitude)
    )


def lsr_velocity_from_heliocentric(
    heliocentric_velocity_km_s: float,
    galactic_longitude_deg: float,
    galactic_latitude_deg: float,
) -> float:
    """Convert heliocentric radial velocity to LSR using the adopted solar vector."""
    if not math.isfinite(heliocentric_velocity_km_s):
        raise ValueError("heliocentric_velocity_km_s must be finite")
    return heliocentric_velocity_km_s + solar_peculiar_projection_km_s(
        galactic_longitude_deg, galactic_latitude_deg
    )
