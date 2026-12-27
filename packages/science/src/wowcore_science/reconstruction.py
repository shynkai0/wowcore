"""Conservative utilities for the recorded 6EQUJ5 intensity sequence.

These functions operate on the recorded quantized character classes. They do not
reconstruct raw receiver voltage, RF/IQ samples, phase, or a historical spectrogram.
"""

from __future__ import annotations

DEFAULT_SEQUENCE = "6EQUJ5"
DEFAULT_CADENCE_SECONDS = 12.0


def decode_sequence(sequence: str = DEFAULT_SEQUENCE) -> tuple[int, ...]:
    """Decode base-36-like intensity class symbols (0-9, A-Z) into class indices."""
    normalized = sequence.strip().upper()
    if not normalized:
        raise ValueError("sequence must not be empty")

    values: list[int] = []
    for symbol in normalized:
        if "0" <= symbol <= "9":
            values.append(ord(symbol) - ord("0"))
        elif "A" <= symbol <= "Z":
            values.append(ord(symbol) - ord("A") + 10)
        else:
            raise ValueError(f"unsupported intensity symbol: {symbol!r}")
    return tuple(values)


def sample_center_times(
    count: int,
    cadence_seconds: float = DEFAULT_CADENCE_SECONDS,
) -> tuple[float, ...]:
    """Return bin-center offsets, assuming each character spans one cadence interval."""
    if count <= 0:
        raise ValueError("count must be positive")
    if cadence_seconds <= 0:
        raise ValueError("cadence_seconds must be positive")
    return tuple((index + 0.5) * cadence_seconds for index in range(count))


def quantization_intervals(
    class_indices: tuple[int, ...],
) -> tuple[tuple[float, float], ...]:
    """Return provisional [k, k+1) intervals; this is a model assumption."""
    if not class_indices:
        raise ValueError("class_indices must not be empty")
    if any(index < 0 for index in class_indices):
        raise ValueError("class indices must be non-negative")
    return tuple((float(index), float(index + 1)) for index in class_indices)
