#!/usr/bin/env python3
"""Reconstruct the Wow! event's 50-channel frequency axis from the SAV arrays."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import numpy as np

from wowcore_science.frequency import reconstruct_channel_frequencies

EVENT_ROWS = (57, 58, 59, 60, 61, 62)  # zero-based rows 58–63 in the SAV
PEAK_ROW = 60  # zero-based row 61; maximum SNR in channel 2
EVENT_CHANNEL = 2
LO_REFERENCE_MHZ_PRE_1977_12_13 = 120.1


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--npz", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=Path("reports/frequency-reconstruction"))
    args = parser.parse_args()

    arrays = np.load(args.npz)
    required = {"freq_print", "snr", "freq_chan", "cfreq", "time"}
    missing = required.difference(arrays.files)
    if missing:
        raise SystemExit(f"Missing arrays in NPZ: {sorted(missing)}")

    second_lo = np.asarray(arrays["freq_print"], dtype=np.float64)
    snr = np.asarray(arrays["snr"], dtype=np.float64)
    legacy_freq = np.asarray(arrays["freq_chan"], dtype=np.float64)
    times = np.asarray(arrays["time"], dtype=np.float64)
    if second_lo.shape != (82,) or snr.shape != (82, 50) or legacy_freq.shape != (82, 50):
        raise SystemExit("Unexpected SAV array dimensions; expected 82 LO rows and 82x50 channel matrices.")

    channels = tuple(range(1, 51))
    reconstructed = np.vstack([
        reconstruct_channel_frequencies(
            float(lo),
            channels,
            lo_reference_mhz=LO_REFERENCE_MHZ_PRE_1977_12_13,
        )
        for lo in second_lo
    ])

    args.out.mkdir(parents=True, exist_ok=True)
    csv_path = args.out / "wow-frequency-axis.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["sav_row_1based", "channel", "second_lo_mhz", "snr", "legacy_freq_chan_mhz", "corrected_frequency_mhz"])
        for row in range(82):
            for col, channel in enumerate(channels):
                writer.writerow([
                    row + 1, channel, f"{second_lo[row]:.6f}",
                    f"{snr[row, col]:.6f}", f"{legacy_freq[row, col]:.7f}",
                    f"{reconstructed[row, col]:.7f}",
                ])

    event = []
    for row in EVENT_ROWS:
        event.append({
            "sav_row_1based": row + 1,
            "time_printout_hours": float(times[row]),
            "second_lo_mhz": float(second_lo[row]),
            "channel": EVENT_CHANNEL,
            "snr": float(snr[row, EVENT_CHANNEL - 1]),
            "legacy_frequency_mhz": float(legacy_freq[row, EVENT_CHANNEL - 1]),
            "corrected_frequency_mhz": float(reconstructed[row, EVENT_CHANNEL - 1]),
        })

    peak = {
        "sav_row_1based": PEAK_ROW + 1,
        "channel": EVENT_CHANNEL,
        "second_lo_mhz": float(second_lo[PEAK_ROW]),
        "snr": float(snr[PEAK_ROW, EVENT_CHANNEL - 1]),
        "legacy_frequency_mhz": float(legacy_freq[PEAK_ROW, EVENT_CHANNEL - 1]),
        "corrected_frequency_mhz": float(reconstructed[PEAK_ROW, EVENT_CHANNEL - 1]),
        "published_reference_mhz": 1420.726,
        "difference_from_published_khz": float(
            (reconstructed[PEAK_ROW, EVENT_CHANNEL - 1] - 1420.726) * 1000
        ),
        "channel_half_width_khz": 5.0,
    }

    report = {
        "status": "success",
        "method": "Mendez et al. 2025, Eq. 5",
        "source_npz": str(args.npz),
        "lo_reference_mhz": LO_REFERENCE_MHZ_PRE_1977_12_13,
        "lo_reference_reason": "Observation date 1977-08-15 is before the 1977-12-13 second-LO reference change.",
        "channel_order": "descending frequency as channel number increases",
        "center_frequency_formula": "f_c = (f_2LO - 120.1) + 1420.4056 MHz",
        "channel_formula": "f_n = f_c + (25.5 - n) * 0.010 MHz",
        "event_samples": event,
        "peak": peak,
        "legacy_mapping_note": "The archived FREQ_CHAN/CFREQ arrays encode the earlier increasing-channel assumption and a 119.9 MHz reference; they are retained for comparison, not treated as the corrected event axis.",
        "frequency_axis_csv": str(csv_path),
    }
    report_path = args.out / "wow-frequency-reconstruction.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
