#!/usr/bin/env python3
"""Query Gaia DR3 around the historical IRAS 19224-2707 position.

This is a candidate-discovery query, not an automatic cross-identification.
A Gaia row must be assessed using epoch, proper motion, photometry, morphology,
astrometric quality and the historical plate uncertainties before association.
Uses only the Python standard library.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

TAP_URL = "https://gea.esac.esa.int/tap-server/tap/sync"
RA_DEG = 291.3958333333333  # 19:25:35, J2000
DEC_DEG = -27.0327777777778  # -27:01:58, J2000
EPOCH_LABEL = "J2000 as published by Gontcharov (2011); actual plate epoch/PM correction unresolved"

ADQL_TEMPLATE = """
SELECT TOP 5000
  source_id, ra, dec, ra_error, dec_error,
  parallax, parallax_error, pmra, pmra_error, pmdec, pmdec_error,
  astrometric_params_solved, visibility_periods_used, ruwe,
  astrometric_excess_noise, phot_g_mean_mag, phot_bp_mean_mag,
  phot_rp_mean_mag, radial_velocity, radial_velocity_error,
  DISTANCE(POINT('ICRS', ra, dec),
           POINT('ICRS', {ra:.12f}, {dec:.12f})) * 3600 AS sep_arcsec
FROM gaiadr3.gaia_source
WHERE 1 = CONTAINS(
  POINT('ICRS', ra, dec),
  CIRCLE('ICRS', {ra:.12f}, {dec:.12f}, {radius_deg:.12f})
)
ORDER BY sep_arcsec ASC
"""


def query_gaia(radius_arcmin: float, timeout: int) -> list[dict[str, str]]:
    adql = ADQL_TEMPLATE.format(
        ra=RA_DEG, dec=DEC_DEG, radius_deg=radius_arcmin / 60.0
    )
    params = urllib.parse.urlencode({
        "REQUEST": "doQuery",
        "LANG": "ADQL",
        "FORMAT": "csv",
        "MAXREC": "5000",
        "QUERY": adql,
    })
    request = urllib.request.Request(
        f"{TAP_URL}?{params}",
        headers={"User-Agent": "WOW-001-research/1.0 (reproducible catalog query)"},
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            payload = response.read().decode("utf-8-sig")
    except (urllib.error.URLError, TimeoutError) as exc:
        raise RuntimeError(f"Gaia TAP request failed: {exc}") from exc
    if payload.lstrip().startswith("<?xml") or "QUERY_STATUS" in payload[:500]:
        raise RuntimeError(f"Gaia TAP returned a service error: {payload[:1200]}")
    return list(csv.DictReader(io.StringIO(payload)))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radius-arcmin", type=float, default=2.0)
    parser.add_argument("--timeout", type=int, default=180)
    args = parser.parse_args()
    if not 0 < args.radius_arcmin <= 30:
        parser.error("--radius-arcmin must be >0 and <=30")
    try:
        rows = query_gaia(args.radius_arcmin, args.timeout)
    except RuntimeError as exc:
        print(json.dumps({"status": "query_failed", "error": str(exc)}, indent=2))
        return 2

    result = {
        "status": "query_complete",
        "catalog": "Gaia DR3 gaiadr3.gaia_source",
        "query_center": {
            "ra_deg": RA_DEG,
            "dec_deg": DEC_DEG,
            "coordinate_epoch_note": EPOCH_LABEL,
            "radius_arcmin": args.radius_arcmin,
        },
        "candidate_count": len(rows),
        "association_policy": (
            "No nearest-neighbour is automatically accepted. Review epoch, "
            "proper motion, parallax, RUWE, excess noise, photometry and "
            "historical-image morphology; retain all plausible rows."
        ),
        "sources": rows,
    }
    json.dump(result, sys.stdout, indent=2)
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
