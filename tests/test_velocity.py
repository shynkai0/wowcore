
import pytest
from wowcore_science.velocity import (
    lsr_velocity_from_heliocentric,
    radio_velocity_from_frequency,
    relativistic_velocity_from_frequency,
    solar_peculiar_projection_km_s,
)


def test_radio_velocity_at_reconstructed_wow_frequency():
    assert radio_velocity_from_frequency(1420.7256) == pytest.approx(-67.5075322239, abs=1e-9)


def test_relativistic_velocity_is_close_to_radio_convention():
    radio = radio_velocity_from_frequency(1420.7256)
    relativistic = relativistic_velocity_from_frequency(1420.7256)
    assert relativistic == pytest.approx(-67.4999315210, abs=1e-9)
    assert abs(radio - relativistic) < 0.01


def test_solar_peculiar_projection_at_eastern_horn():
    projection = solar_peculiar_projection_km_s(11.62, -17.85)
    assert projection == pytest.approx(10.4960767430, abs=1e-9)


def test_lsr_conversion_adds_solar_projection():
    assert lsr_velocity_from_heliocentric(-84.0, 11.62, -17.85) == pytest.approx(-73.503923257)


@pytest.mark.parametrize("frequency", [0.0, -1.0, float("nan"), float("inf")])
def test_invalid_frequency_is_rejected(frequency):
    with pytest.raises(ValueError):
        radio_velocity_from_frequency(frequency)


def test_lsr_is_less_blueshifted_than_heliocentric_for_wow_direction():
    heliocentric = -84.0
    lsr = lsr_velocity_from_heliocentric(heliocentric, 11.62, -17.85)
    assert lsr > heliocentric
    assert lsr == pytest.approx(-73.503923257)
