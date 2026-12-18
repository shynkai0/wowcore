from wowcore_science import (
    DEFAULT_SEQUENCE,
    decode_sequence,
    quantization_intervals,
    sample_center_times,
)


def test_decode_historical_sequence():
    assert DEFAULT_SEQUENCE == "6EQUJ5"
    assert decode_sequence() == (6, 14, 26, 30, 19, 5)


def test_decode_is_case_insensitive_and_rejects_invalid_symbols():
    assert decode_sequence("6equj5") == (6, 14, 26, 30, 19, 5)
    try:
        decode_sequence("6EQ?J5")
    except ValueError:
        pass
    else:
        raise AssertionError("invalid symbols must be rejected")


def test_bin_centers_use_half_interval_offsets():
    assert sample_center_times(6) == (6.0, 18.0, 30.0, 42.0, 54.0, 66.0)


def test_quantization_intervals_are_explicitly_class_based():
    assert quantization_intervals((6, 14, 26)) == (
        (6.0, 7.0),
        (14.0, 15.0),
        (26.0, 27.0),
    )
