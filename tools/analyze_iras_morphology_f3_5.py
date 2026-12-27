#!/usr/bin/env python3
"""Reproduce F3.5 astrometric offsets, pair separations and IRAS ellipse tests."""
import json
import math

REF_RA = 291.3958333333
REF_DEC = -27.0327777778
PA_DEG = 83.0
A_ARCSEC = 27.0
B_ARCSEC = 18.0

SOURCES = {
    "IRAS_PSC": (291.394073, -27.032682),
    "Gaia_primary": (291.39558064018246, -27.033174746062993),
    "Gaia_secondary": (291.3935479352, -27.0323191388),
    "USNO_1065399": (291.395525, -27.033031),
    "USNO_1065389": (291.394412, -27.032212),
    "AllWISE": (291.3950428, -27.0326915),
}

def tangent_offsets(ra, dec):
    east = (ra - REF_RA) * 3600.0 * math.cos(math.radians(REF_DEC))
    north = (dec - REF_DEC) * 3600.0
    return east, north

def angular_separation(a, b):
    ra1, dec1 = map(math.radians, SOURCES[a])
    ra2, dec2 = map(math.radians, SOURCES[b])
    h = (math.sin((dec2-dec1)/2)**2
         + math.cos(dec1)*math.cos(dec2)*math.sin((ra2-ra1)/2)**2)
    return 2.0 * math.asin(math.sqrt(h)) * 206264.806247

def ellipse_test(name):
    e, n = tangent_offsets(*SOURCES[name])
    ce, cn = tangent_offsets(*SOURCES["IRAS_PSC"])
    de, dn = e-ce, n-cn
    pa = math.radians(PA_DEG)
    major = de*math.sin(pa) + dn*math.cos(pa)
    minor = de*math.cos(pa) - dn*math.sin(pa)
    q = math.sqrt((major/A_ARCSEC)**2 + (minor/B_ARCSEC)**2)
    return {"major_arcsec": major, "minor_arcsec": minor, "q": q, "inside_95pct": q <= 1.0}

def main():
    result = {"reference_deg": {"ra": REF_RA, "dec": REF_DEC}, "sources": {}, "pairwise_arcsec": {}, "ellipse": {}}
    for name, (ra, dec) in SOURCES.items():
        east, north = tangent_offsets(ra, dec)
        result["sources"][name] = {
            "ra_deg": ra, "dec_deg": dec, "east_arcsec": east,
            "north_arcsec": north,
            "separation_from_reference_arcsec": math.hypot(east, north)
        }
        if name != "IRAS_PSC":
            result["ellipse"][name] = ellipse_test(name)
    pairs = [
        ("Gaia_primary","USNO_1065399"),
        ("Gaia_primary","USNO_1065389"),
        ("USNO_1065399","USNO_1065389"),
        ("Gaia_primary","AllWISE"),
        ("Gaia_primary","IRAS_PSC"),
        ("Gaia_primary","Gaia_secondary"),
    ]
    for a,b in pairs:
        result["pairwise_arcsec"][a+"__"+b] = angular_separation(a,b)
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
