import pytest

from wowcore_science import reconstruct_channel_frequencies


def test_published_wow_peak_frequency_reconstruction():
    # 1977-08-15 predates the 1977-12-13 LO reference change.
    result = reconstruct_channel_frequencies(
        120.185,
        (1, 2, 25, 26, 50),
        lo_reference_mhz=120.1,
    )
    assert result == pytest.approx(
        (1420.7356, 1420.7256, 1420.4956, 1420.4856, 1420.2456),
        abs=1e-10,
    )


def test_frequency_decreases_with_channel_number():
    result = reconstruct_channel_frequencies(
        120.185,
        (1, 2, 3),
        lo_reference_mhz=120.1,
    )
    assert result[0] > result[1] > result[2]
    assert result[0] - result[1] == pytest.approx(0.010)


def test_channel_numbers_outside_filter_bank_are_rejected():
    with pytest.raises(ValueError):
        reconstruct_channel_frequencies(120.185, (0,), lo_reference_mhz=120.1)


def test_reference_frequency_must_be_explicit():
    with pytest.raises(TypeError):
        reconstruct_channel_frequencies(120.185)
