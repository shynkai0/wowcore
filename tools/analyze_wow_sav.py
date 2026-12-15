#!/usr/bin/env python3
"""Reproducible inspection of the Ohio SETI Wow! IDL SAVE artifact.

Requires: Python 3.10+, numpy, scipy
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


def unwrap_object_scalar(value: Any) -> Any:
    """Unbox IDL record object wrappers without flattening real data arrays."""
    while isinstance(value, np.ndarray) and value.dtype == object and value.size == 1:
        inner = value.reshape(-1)[0]
        if inner is value:
            break
        value = inner
    return value


def extract_idl_fields(saved: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    """Return normalized fields and metadata about top-level IDL structures."""
    fields: dict[str, Any] = {}
    structures: dict[str, Any] = {}
    for key, value in saved.items():
        arr = np.asanyarray(value)
        if arr.dtype.names:
            structures[str(key).lower()] = {
                "shape": list(arr.shape),
                "dtype": str(arr.dtype),
                "record_fields": list(arr.dtype.names),
            }
            for record_index, record in enumerate(arr.reshape(-1)):
                for field_name in arr.dtype.names:
                    normalized_name = str(field_name).lower()
                    field_value = unwrap_object_scalar(record[field_name])
                    if record_index == 0:
                        fields[normalized_name] = field_value
                    else:
                        fields[f"{normalized_name}__record_{record_index}"] = field_value
        else:
            fields[str(key).lower()] = unwrap_object_scalar(value)
    return fields, structures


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
    value = unwrap_object_scalar(value)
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
    samples = []
    for item in flat[:20]:
        item = unwrap_object_scalar(item)
        if isinstance(item, np.ndarray):
            samples.append({
                "nested_shape": list(item.shape),
                "nested_dtype": str(item.dtype),
                "nested_sample": [json_scalar(x) for x in item.ravel()[:5]],
            })
        else:
            samples.append(json_scalar(item))
    result["sample_first_20"] = samples
    return result


def compare_numeric_field(fields: dict[str, Any], field_name: str, csv_matrix: np.ndarray) -> dict[str, Any]:
    if field_name not in fields:
        return {"status": "missing_field", "field": field_name}
    value = unwrap_object_scalar(fields[field_name])
    arr = np.asarray(value)
    if arr.dtype.names:
        return {"status": "structured_array", "shape": list(arr.shape), "dtype": str(arr.dtype)}
    candidates = []
    if arr.shape == csv_matrix.shape:
        candidates.append(("same_orientation", arr))
    if arr.ndim == 2 and arr.T.shape == csv_matrix.shape:
        candidates.append(("transposed", arr.T))
    if not candidates:
        return {
            "status": "shape_mismatch_or_non_matrix",
            "sav_shape": list(arr.shape),
            "sav_dtype": str(arr.dtype),
            "csv_shape": list(csv_matrix.shape),
        }
    orientation, aligned = candidates[0]
    try:
        aligned = aligned.astype(np.float64)
    except (TypeError, ValueError):
        return {"status": "non_numeric", "shape": list(arr.shape), "dtype": str(arr.dtype)}
    csv_valid = np.isfinite(csv_matrix)
    sav_valid = np.isfinite(aligned)
    overlap = csv_valid & sav_valid
    if not overlap.any():
        return {"status": "no_finite_overlap", "orientation": orientation}
    delta = aligned[overlap] - csv_matrix[overlap]
    exact = np.isclose(delta, 0.0, rtol=0, atol=0)
    return {
        "status": "compared",
        "orientation": orientation,
        "sav_shape": list(arr.shape),
        "csv_shape": list(csv_matrix.shape),
        "csv_nonblank_cells": int(csv_valid.sum()),
        "sav_finite_cells": int(sav_valid.sum()),
        "same_missingness_mask": bool(np.array_equal(csv_valid, sav_valid)),
        "overlap_cells": int(overlap.sum()),
        "exact_equal_cells": int(exact.sum()),
        "mismatched_overlap_cells": int((~exact).sum()),
        "csv_only_cells": int((csv_valid & ~sav_valid).sum()),
        "sav_only_cells": int((sav_valid & ~csv_valid).sum()),
        "mean_signed_difference_sav_minus_csv": float(np.mean(delta)),
        "median_absolute_difference": float(np.median(np.abs(delta))),
        "rmse": float(np.sqrt(np.mean(delta ** 2))),
        "csv_plus_0_5_exact_matches": int(np.isclose(aligned[overlap], csv_matrix[overlap] + 0.5, rtol=0, atol=0).sum()),
        "csv_minus_0_5_exact_matches": int(np.isclose(aligned[overlap], csv_matrix[overlap] - 0.5, rtol=0, atol=0).sum()),
        "first_mismatch_indices_row_col": np.argwhere(overlap & ~np.isclose(aligned, csv_matrix, rtol=0, atol=0))[:20].tolist(),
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

    saved = readsav(str(args.sav), python_dict=True, verbose=True)
    fields, structures = extract_idl_fields(saved)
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
        "top_level_variable_count": len(saved),
        "top_level_structures": structures,
        "field_count": len(fields),
        "fields": {k: summarize_array(v) for k, v in sorted(fields.items())},
        "csv": {
            "path": str(args.csv),
            "shape": list(csv_matrix.shape),
            "nonblank_cells": int(np.isfinite(csv_matrix).sum()),
        },
        "comparisons": {
            "SNR_vs_decoded_CSV": compare_numeric_field(fields, "snr", csv_matrix),
            "SNR_PRINT_vs_decoded_CSV": compare_numeric_field(fields, "snr_print", csv_matrix),
        },
        "notes": [
            "IDL SAVE top-level structures are unwrapped field by field; nested arrays retain their original shapes.",
            "No axis meaning is inferred beyond the observed array dimensions.",
            "CSV channel tokens are decoded as N50CH numeric codes; blank cells remain NaN.",
            "SNR and SNR_PRINT are compared independently; equality or offset matches are descriptive, not calibration claims.",
            "FLUX units and calibration are not inferred from the variable name; inspect source metadata and the paper before interpretation.",
        ],
    }

    args.out.mkdir(parents=True, exist_ok=True)
    report_path = args.out / "sav-variable-inventory.json"
    report_path.write_text(json.dumps(inventory, indent=2, ensure_ascii=False), encoding="utf-8")

    numeric: dict[str, np.ndarray] = {}
    for key, value in fields.items():
        arr = np.asarray(unwrap_object_scalar(value))
        if not arr.dtype.names and np.issubdtype(arr.dtype, np.number):
            numeric[key] = arr
    np.savez_compressed(args.out / "sav-numeric-arrays.npz", **numeric)

    print(json.dumps({
        "status": "success",
        "top_level_variable_count": len(saved),
        "top_level_structures": structures,
        "field_count": len(fields),
        "fields": {k: {"shape": v["shape"], "dtype": v["dtype"]} for k, v in inventory["fields"].items()},
        "comparisons": inventory["comparisons"],
        "numeric_arrays_exported": sorted(numeric),
        "report": str(report_path),
        "numeric_archive": str(args.out / "sav-numeric-arrays.npz"),
        "sav_sha256": actual_hash,
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
