#!/usr/bin/env python3
"""Reconstruct heliocentric and LSR velocities for the Wow! signal.

The Earth-to-Sun correction is calculated at the geocentre (not the Big Ear
surface), matching a geocentric-to-heliocentric correction. Both possible
Big Ear horn positions are evaluated because the original feed is ambiguous.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import astropy.units as u
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time

from wowcore_science.velocity import (
    HI_21CM_REST_FREQUENCY_MHZ,
    lsr_velocity_from_heliocentric,
    radio_velocity_from_frequency,
    relativistic_velocity_from_frequency,
    solar_peculiar_projection_km_s,
)

EVENT_UTC = "1977-08-16T03:16:06"
GEOCENTRE = EarthLocation.from_geocentric(0 * u.m, 0 * u.m, 0 * u.m)
SOLAR_MOTION_KM_S = {"U": 11.69, "V": 10.16, "W": 7.67}
POSITIONS = {
    "positive_east_horn": {
        "ra": "19h25m02s",
        "dec": "-26d57m18s",
        "published_galactic_l_deg": 11.62,
        "published_galactic_b_deg": -17.85,
    },
    "negative_west_horn": {
        "ra": "19h27m55s",
        "dec": "-26d57m13s",
        "published_galactic_l_deg": 11.87,
        "published_galactic_b_deg": -19.42,
    },
}


def calculate_position(name: str, values: dict, frequency_mhz: float, event_time: Time) -> dict:
    target = SkyCoord(ra=values["ra"], dec=values["dec"], frame="icrs")
    galactic = target.galactic
    l_deg = float(galactic.l.deg)
    b_deg = float(galactic.b.deg)

    geocentric_radio = radio_velocity_from_frequency(frequency_mhz)
    geocentric_relativistic = relativistic_velocity_from_frequency(frequency_mhz)
    correction = target.radial_velocity_correction(
        kind="heliocentric",
        obstime=event_time,
        location=GEOCENTRE,
    ).to_value(u.km / u.s)
    heliocentric = geocentric_radio + correction
    lsr = lsr_velocity_from_heliocentric(heliocentric, l_deg, b_deg)
    solar_projection = solar_peculiar_projection_km_s(l_deg, b_deg)

    # Published 2026 control: the older 1420.356 MHz estimate was reported
    # as +10.5 km/s geocentric and -6.39 km/s heliocentric.
    historical_geocentric = radio_velocity_from_frequency(1420.356)
    historical_heliocentric = historical_geocentric + correction

    return {
        "position": name,
        "ra_j2000": values["ra"],
        "dec_j2000": values["dec"],
        "computed_galactic_longitude_deg": l_deg,
        "computed_galactic_latitude_deg": b_deg,
        "published_galactic_longitude_deg": values["published_galactic_l_deg"],
        "published_galactic_latitude_deg": values["published_galactic_b_deg"],
        "observed_frequency_mhz": frequency_mhz,
        "rest_frequency_mhz": HI_21CM_REST_FREQUENCY_MHZ,
        "geocentric_radio_velocity_km_s": geocentric_radio,
        "geocentric_relativistic_velocity_km_s": geocentric_relativistic,
        "earth_heliocentric_correction_km_s": correction,
        "heliocentric_radio_velocity_km_s": heliocentric,
        "solar_peculiar_projection_km_s": solar_projection,
        "lsr_radio_velocity_km_s": lsr,
        "historical_1420_356_control": {
            "geocentric_radio_velocity_km_s": historical_geocentric,
            "heliocentric_radio_velocity_km_s": historical_heliocentric,
            "published_heliocentric_velocity_km_s": -6.39,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frequency-json", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=Path("reports/velocity-reconstruction"))
    args = parser.parse_args()

    frequency_report = json.loads(args.frequency_json.read_text(encoding="utf-8"))
    frequency_mhz = float(frequency_report["peak"]["corrected_frequency_mhz"])
    published_time = Time(EVENT_UTC, format="isot", scale="utc")
    positions = [
        calculate_position(name, values, frequency_mhz, published_time)
        for name, values in POSITIONS.items()
    ]

    args.out.mkdir(parents=True, exist_ok=True)
    report = {
        "status": "success",
        "phase": "F2",
        "method": {
            "frequency_velocity": "radio convention: c * (nu_rest - nu_observed) / nu_rest",
            "earth_correction": "Astropy heliocentric radial-velocity correction at geocentre",
            "solar_to_lsr": "V_LSR = V_helio + U*cos(l)*cos(b) + V*sin(l)*cos(b) + W*sin(b)",
            "solar_motion_source": "Mendez et al. (2026), Arecibo Wow! I, Eq. 3 and footnote 5",
        },
        "event_utc": EVENT_UTC,
        "input_frequency_report": str(args.frequency_json),
        "observed_frequency_mhz": frequency_mhz,
        "rest_frequency_mhz": HI_21CM_REST_FREQUENCY_MHZ,
        "solar_motion_km_s": SOLAR_MOTION_KM_S,
        "ephemeris": "Astropy built-in solar-system ephemeris",
        "observer_reference": "geocentre; excludes Big Ear surface rotational velocity",
        "positions": positions,
        "interpretation": (
            "Two candidate horn positions are retained. Their heliocentric and LSR "
            "velocities should be compared with the published -84 +/- 1 and -74 +/- 2 km/s; "
            "the 10 kHz channel width implies approximately 1.06 km/s radio-velocity "
            "uncertainty before other systematic terms."
        ),
    }
    output = args.out / "wow-velocity-reconstruction-f2.json"
    output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
