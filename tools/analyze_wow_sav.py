#!/usr/bin/env python3
"""Reproducible inspection of the Ohio SETI Wow! IDL SAVE artifact.

Requires: Python 3.10+, numpy, scipy
Example:
  python tools/analyze_wow_sav.py \
    --sav data/raw/ohio-seti-1977-08-15/oseti_19770815_220410.sav \
    --csv data/raw/ohio-seti-1977-08-15/oseti_19770815_220410.csv \
    --out reports/sav-audit
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
from typing import Any

import numpy as np
from scipy.io import readsav

EXPECTED_SAV_SHA256 = "122cca196f7bf89a056fe7f9ed0bf7292ee89edb4c8e0c551d0cc4295bcd4bed"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def token_value(token: str) -> float:
    token = token.strip().upper()
    if not token:
        return math.nan
    if token.isdigit():
        return float(token)
    if len(token) == 1 and "A" <= token <= "Z":
        return float(ord(token) - 55)
    raise ValueError(f"Unexpected channel token: {token!r}")


def load_csv_matrix(path: Path) -> np.ndarray:
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    if len(rows) != 83:
        raise ValueError(f"Expected 1 header + 82 data rows; got {len(rows)} lines")
    matrix = np.full((82, 50), np.nan, dtype=np.float64)
    for ri, row in enumerate(rows[1:]):
        if len(row) != 56:
            raise ValueError(f"CSV data row {ri + 1} has {len(row)} columns, expected 56")
        for ci in range(50):
            matrix[ri, ci] = token_value(row[ci])
    return matrix


def json_scalar(value: Any) -> Any:
    if isinstance(value, np.generic):
        value = value.item()
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    if isinstance(value, (str, int, float, bool)) or value is None:
        if isinstance(value, float) and not math.isfinite(value):
            return None
        return value
    return repr(value)


def summarize_array(value: Any) -> dict[str, Any]:
    arr = np.asanyarray(value)
    result: dict[str, Any] = {
        "shape": list(arr.shape),
        "dtype": str(arr.dtype),
        "ndim": int(arr.ndim),
        "size": int(arr.size),
    }
    if arr.size == 0:
        return result
    if arr.dtype.names:
        result["fields"] = list(arr.dtype.names)
        result["field_summaries"] = {
            name: summarize_array(arr[name]) for name in arr.dtype.names
        }
        return result
    if np.issubdtype(arr.dtype, np.number):
        finite = np.asarray(arr)[np.isfinite(arr)] if np.issubdtype(arr.dtype, np.inexact) else np.asarray(arr).ravel()
        if finite.size:
            result["finite_count"] = int(finite.size)
            result["min"] = json_scalar(np.min(finite))
            result["max"] = json_scalar(np.max(finite))
            result["mean"] = json_scalar(np.mean(finite, dtype=np.float64))
            result["nan_count"] = int(np.isnan(arr).sum()) if np.issubdtype(arr.dtype, np.inexact) else 0
    flat = arr.ravel()
    result["sample_first_20"] = [json_scalar(x) for x in flat[:20]]
    return result


def find_key(data: dict[str, Any], wanted: str) -> str | None:
    wanted = wanted.lower()
    for key in data:
        if str(key).lower() == wanted:
            return key
    return None


def compare_snr(data: dict[str, Any], csv_matrix: np.ndarray) -> dict[str, Any]:
    key = find_key(data, "SNR_PRINT")
    if key is None:
        return {"status": "missing_variable", "variable": "SNR_PRINT"}
    arr = np.asarray(data[key])
    if arr.dtype.names:
        return {"status": "structured_array_requires_field_selection", "shape": list(arr.shape)}
    candidates = []
    if arr.shape == csv_matrix.shape:
        candidates.append(("same_orientation", arr))
    if arr.ndim == 2 and arr.T.shape == csv_matrix.shape:
        candidates.append(("transposed", arr.T))
    if not candidates:
        return {
            "status": "shape_mismatch",
            "sav_shape": list(arr.shape),
            "csv_shape": list(csv_matrix.shape),
        }
    orientation, aligned = candidates[0]
    try:
        aligned = aligned.astype(np.float64)
    except (TypeError, ValueError):
        return {"status": "non_numeric", "shape": list(arr.shape), "dtype": str(arr.dtype)}
    valid = np.isfinite(csv_matrix)
    sav_valid = np.isfinite(aligned)
    same_mask = valid == sav_valid
    overlap = valid & sav_valid
    exact = overlap & np.isclose(csv_matrix, aligned, rtol=0, atol=0)
    return {
        "status": "compared",
        "orientation": orientation,
        "sav_shape": list(arr.shape),
        "csv_shape": list(csv_matrix.shape),
        "csv_nonblank_cells": int(valid.sum()),
        "sav_finite_cells": int(sav_valid.sum()),
        "same_missingness_mask": bool(same_mask.all()),
        "overlap_cells": int(overlap.sum()),
        "exact_equal_cells": int(exact.sum()),
        "mismatched_overlap_cells": int((overlap & ~exact).sum()),
        "csv_only_cells": int((valid & ~sav_valid).sum()),
        "sav_only_cells": int((sav_valid & ~valid).sum()),
        "first_mismatch_indices_row_col": np.argwhere(overlap & ~exact)[:20].tolist(),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sav", type=Path, required=True)
    ap.add_argument("--csv", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=Path("reports/sav-audit"))
    ap.add_argument("--allow-hash-mismatch", action="store_true")
    args = ap.parse_args()

    actual_hash = sha256(args.sav)
    if actual_hash != EXPECTED_SAV_SHA256 and not args.allow_hash_mismatch:
        raise SystemExit(
            f"SAV SHA-256 mismatch: expected {EXPECTED_SAV_SHA256}, got {actual_hash}. "
            "Use --allow-hash-mismatch only after checking provenance."
        )

    # python_dict=True gives a plain mapping suitable for deterministic inventory.
    saved = readsav(str(args.sav), python_dict=True, verbose=True)
    data = {str(k).lower(): v for k, v in saved.items()}
    csv_matrix = load_csv_matrix(args.csv)

    inventory = {
        "sav_path": str(args.sav),
        "sav_bytes": args.sav.stat().st_size,
        "sav_sha256": actual_hash,
        "expected_sha256": EXPECTED_SAV_SHA256,
        "hash_verified": actual_hash == EXPECTED_SAV_SHA256,
        "reader": "scipy.io.readsav",
        "scipy_version": __import__("scipy").__version__,
        "numpy_version": np.__version__,
        "variable_count": len(data),
        "variables": {k: summarize_array(v) for k, v in sorted(data.items())},
        "csv": {
            "path": str(args.csv),
            "shape": list(csv_matrix.shape),
            "nonblank_cells": int(np.isfinite(csv_matrix).sum()),
        },
        "snr_print_vs_csv": compare_snr(data, csv_matrix),
        "notes": [
            "IDL SAVE arrays are reported exactly as loaded; no axis meaning is assumed.",
            "SNR_PRINT is compared only if it has a compatible 82x50 or 50x82 numeric shape.",
            "Blank CSV cells are represented as NaN, not zero.",
            "FLUX units and calibration are not inferred from the variable name; inspect source metadata and paper before interpretation.",
        ],
    }

    args.out.mkdir(parents=True, exist_ok=True)
    report_path = args.out / "sav-variable-inventory.json"
    report_path.write_text(json.dumps(inventory, indent=2, ensure_ascii=False), encoding="utf-8")

    # Export numeric arrays individually for downstream scientific analysis.
    numeric = {}
    for key, value in data.items():
        arr = np.asarray(value)
        if not arr.dtype.names and np.issubdtype(arr.dtype, np.number):
            numeric[key] = arr
    np.savez_compressed(args.out / "sav-numeric-arrays.npz", **numeric)

    print(json.dumps({
        "status": "success",
        "variable_count": len(data),
        "variables": {k: {"shape": v["shape"], "dtype": v["dtype"]} for k, v in inventory["variables"].items()},
        "snr_print_vs_csv": inventory["snr_print_vs_csv"],
        "report": str(report_path),
        "numeric_archive": str(args.out / "sav-numeric-arrays.npz"),
        "sav_sha256": actual_hash,
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
