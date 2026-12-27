import json
from pathlib import Path


def test_initial_manifest_preserves_evidence_boundaries():
    manifest_path = (
        Path(__file__).parents[1]
        / "data"
        / "manifests"
        / "wow-1977-6equj5.v1.json"
    )
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    assert manifest["evidence_class"] == "OBSERVED"
    assert manifest["recorded_sequence"] == "6EQUJ5"
    assert manifest["class_indices"] == [6, 14, 26, 30, 19, 5]
    assert manifest["sampling"]["bin_center_offsets_seconds"] == [
        6, 18, 30, 42, 54, 66
    ]
    assert manifest["provenance"]["raw_rf_iq_available"] is False
    assert manifest["provenance"]["primary_scan_verified"] is False
