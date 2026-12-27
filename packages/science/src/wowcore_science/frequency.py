"""Frequency reconstruction for the 1977 Ohio SETI N50CH filter bank.

Implements the channel mapping documented by Méndez et al. (2025), Eq. 5.
The second-LO reference is date-dependent and must be supplied explicitly:
120.1 MHz before 1977-12-13; 119.9 MHz thereafter.
"""
from __future__ import annotations

from collections.abc import Sequence

HYDROGEN_REST_FREQUENCY_MHZ = 1420.4056
CHANNEL_BANDWIDTH_MHZ = 0.010
CHANNEL_COUNT = 50


def reconstruct_channel_frequencies(
    second_lo_mhz: float,
    channel_numbers: Sequence[int] = tuple(range(1, CHANNEL_COUNT + 1)),
    *,
    lo_reference_mhz: float,
    rest_frequency_mhz: float = HYDROGEN_REST_FREQUENCY_MHZ,
    channel_bandwidth_mhz: float = CHANNEL_BANDWIDTH_MHZ,
) -> tuple[float, ...]:
    """Map N50CH channel numbers to observed MHz using the corrected ordering.

    The corrected filter-bank order is descending with channel number:
    f_n = f_c + (25.5 - n) * 0.010 MHz.
    """
    if not 0 < second_lo_mhz < 1000:
        raise ValueError("second_lo_mhz must be a positive MHz value")
    if not 0 < lo_reference_mhz < 1000:
        raise ValueError("lo_reference_mhz must be a positive MHz value")
    if rest_frequency_mhz <= 0 or channel_bandwidth_mhz <= 0:
        raise ValueError("rest frequency and channel bandwidth must be positive")
    if not channel_numbers:
        raise ValueError("channel_numbers must not be empty")
    if any(isinstance(n, bool) or not isinstance(n, int) or not 1 <= n <= 50 for n in channel_numbers):
        raise ValueError("channel numbers must be integers from 1 through 50")

    center_frequency = (second_lo_mhz - lo_reference_mhz) + rest_frequency_mhz
    return tuple(
        center_frequency + (25.5 - channel) * channel_bandwidth_mhz
        for channel in channel_numbers
    )
