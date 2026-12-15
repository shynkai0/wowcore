"""Published Wow! field candidates and reproducible positional screening."""
from __future__ import annotations

import math

FIELD_CENTERS = {
    "positive_east": {"ra_hms": (19, 25, 26.0), "dec_dms": (-26, 57, 0.0)},
    "negative_west": {"ra_hms": (19, 28, 18.0), "dec_dms": (-26, 57, 0.0)},
}
BEAM_FWHM_RA_ARCMIN = 8.0
BEAM_FWHM_DEC_ARCMIN = 40.0

# Coordinates from Gontcharov (2011), Table 8.1, unless otherwise noted.
# The old proceedings chapter was not peer-reviewed; its physical scenarios
# are historical hypotheses, not confirmed source identifications.
WOW_CANDIDATES = [
    {
        "name": "IRAS 19224-2707",
        "aliases": ["USNO-B1 0629-1065389", "NOMAD 0629-1139789"],
        "ra_hms": (19, 25, 35.0),
        "dec_dms": (-27, 1, 58.0),
        "class": "infrared source; proposed old SNR / RRAT-like remnant",
        "hypothesis": "Gontcharov proposed a compact remnant with rare radio pulses and a possible H I maser in its shell.",
        "historical_evidence": "A roughly 10-arcsec nebular feature was reported; the ~100 Jy at 1.42 GHz estimate was an infrared-to-radio extrapolation, not a radio detection.",
        "catalog_epoch": "J2000",
        "source": "Gontcharov 2011, Table 8.1 and Section 8.7",
        "source_url": "https://fireras.su/126/docs/stpetersburg.pdf#page=152",
        "evidence_grade": "low; speculative interpretation and no confirmed 1.4-GHz transient",
    },
    {
        "name": "HD 182460",
        "aliases": ["2MASS J19254475-2712085", "TYC 6884-1944"],
        "ra_hms": (19, 25, 45.0),
        "dec_dms": (-27, 12, 8.0),
        "class": "star; proposed clump red giant / peculiar or unresolved binary",
        "hypothesis": "Gontcharov proposed that an unusual evolutionary state or composite system might produce rare radio pulses.",
        "historical_evidence": "The 2011 paper noted disagreement between a B9III-A0III spectral classification and red color indices; it estimated a distance near 700 pc.",
        "catalog_epoch": "J2000",
        "source": "Gontcharov 2011, Table 8.1 and Section 8.5",
        "source_url": "https://fireras.su/126/docs/stpetersburg.pdf#page=151",
        "evidence_grade": "low; speculative stellar-radio mechanism",
    },
    {
        "name": "NVSS B192505-265140",
        "aliases": [],
        "ra_hms": (19, 28, 10.4),
        "dec_dms": (-26, 45, 31.0),
        "class": "compact radio source",
        "hypothesis": "Gontcharov proposed amplification associated with close orbital motion around an unseen massive body.",
        "historical_evidence": "NVSS/SIMBAD lists a radio source at ICRS J2000 19:28:10.4, -26:45:31; the 2011 paper quoted about 20 mJy near 1.4 GHz.",
        "catalog_epoch": "J2000",
        "source": "SIMBAD; Gontcharov 2011, Table 8.1 and Section 8.4",
        "source_url": "https://simbad.u-strasbg.fr/simbad/sim-id?Ident=NVSS+B192505-265140",
        "evidence_grade": "low; source is real, proposed amplification mechanism unverified",
    },
    {
        "name": "V905 Sgr",
        "aliases": ["2MASS J19282166-2644467"],
        "ra_hms": (19, 28, 22.0),
        "dec_dms": (-26, 44, 47.0),
        "class": "RR Lyrae variable star",
        "hypothesis": "Gontcharov proposed that an unstable binary/evolutionary state might produce short radio pulses.",
        "historical_evidence": "The 2011 paper gives V=14.9-15.4, period 0.654762 d and distance of order 1 kpc; the suggested hidden companion is not established here.",
        "catalog_epoch": "J2000",
        "source": "Gontcharov 2011, Table 8.1 and Section 8.5",
        "source_url": "https://fireras.su/126/docs/stpetersburg.pdf#page=151",
        "evidence_grade": "low; variable-star classification does not establish radio bursting",
    },
    {
        "name": "TYC 6884-2359",
        "aliases": ["2MASS J19281971-2712118", "CD-27 13981"],
        "ra_hms": (19, 28, 20.0),
        "dec_dms": (-27, 12, 11.0),
        "class": "red star; proposed young stellar object",
        "hypothesis": "Gontcharov proposed a maser in a gas/dust envelope around a forming star.",
        "historical_evidence": "The 2011 paper inferred a possible young object from red colors and an estimated distance near 115 pc; this is not a confirmed H I maser identification.",
        "catalog_epoch": "J2000",
        "source": "Gontcharov 2011, Table 8.1 and Section 8.6",
        "source_url": "https://fireras.su/126/docs/stpetersburg.pdf#page=152",
        "evidence_grade": "low; YSO and maser interpretation require modern catalog/spectroscopic verification",
    },
    {
        "name": "HIP 95865",
        "aliases": ["HD 183275", "HR 7398", "ADS 12506"],
        "ra_hms": (19, 29, 52.0),
        "dec_dms": (-26, 59, 8.0),
        "class": "visual binary; K1-2III primary and probable G-type companion",
        "hypothesis": "Gontcharov proposed a possible radio star / hydrogen-maser shell.",
        "historical_evidence": "Hipparcos-era parallax places it around 70 pc; published stellar radial velocity near -31.6 km/s. No systematic 1420-MHz monitoring was reported in the 2011 paper.",
        "catalog_epoch": "J2000",
        "source": "Gontcharov 2011; IAA RAS catalogue note",
        "source_url": "https://iaaras.ru/en/library/paper/738/",
        "evidence_grade": "low; nearby star is real, radio mechanism unverified",
    },
    {
        "name": "2MASS 19281982-2640123",
        "aliases": ["Gaia DR3 6766185791864654720"],
        "ra_hms": (19, 28, 19.821),
        "dec_dms": (-26, 40, 12.33),
        "class": "solar-analogue star",
        "hypothesis": "Published as a SETI target because of its solar-like stellar parameters; not proposed as an H I cloud.",
        "historical_evidence": "Caballero (2022) estimated about 548 pc. Breakthrough Listen targeted the star in 2022 and reported no technosignature candidates.",
        "catalog_epoch": "J2000",
        "source": "Caballero 2022; Breakthrough Listen 2022",
        "source_url": "https://seti.berkeley.edu/wow/overview.html",
        "evidence_grade": "low for Wow! source; targeted technosignature search yielded no candidate",
    },
]


def _ra_deg(hms: tuple[float, float, float]) -> float:
    hours = hms[0] + hms[1] / 60.0 + hms[2] / 3600.0
    return hours * 15.0


def _dec_deg(dms: tuple[float, float, float]) -> float:
    sign = -1.0 if dms[0] < 0 else 1.0
    return sign * (abs(dms[0]) + dms[1] / 60.0 + dms[2] / 3600.0)


def _offsets_arcmin(
    candidate_ra_deg: float,
    candidate_dec_deg: float,
    center_ra_deg: float,
    center_dec_deg: float,
) -> tuple[float, float]:
    mean_dec = math.radians((candidate_dec_deg + center_dec_deg) / 2.0)
    east = (candidate_ra_deg - center_ra_deg) * 60.0 * math.cos(mean_dec)
    north = (candidate_dec_deg - center_dec_deg) * 60.0
    return east, north


def angular_separation_arcmin(east_arcmin: float, north_arcmin: float) -> float:
    """Small-angle separation, suitable for these sub-degree field offsets."""
    return math.hypot(east_arcmin, north_arcmin)


def approximate_beam_response(east_arcmin: float, north_arcmin: float) -> float:
    """Gaussian screening proxy, not a measured Big Ear beam model."""
    exponent = -4.0 * math.log(2.0) * (
        (east_arcmin / BEAM_FWHM_RA_ARCMIN) ** 2
        + (north_arcmin / BEAM_FWHM_DEC_ARCMIN) ** 2
    )
    return math.exp(exponent)


def rank_candidates() -> dict:
    results = []
    for candidate in WOW_CANDIDATES:
        ra = _ra_deg(candidate["ra_hms"])
        dec = _dec_deg(candidate["dec_dms"])
        horns = {}
        for horn, center in FIELD_CENTERS.items():
            center_ra = _ra_deg(center["ra_hms"])
            center_dec = _dec_deg(center["dec_dms"])
            east, north = _offsets_arcmin(ra, dec, center_ra, center_dec)
            horns[horn] = {
                "east_offset_arcmin": east,
                "north_offset_arcmin": north,
                "angular_separation_arcmin": angular_separation_arcmin(east, north),
                "gaussian_beam_screen_score": approximate_beam_response(east, north),
            }
        best_horn = max(horns, key=lambda key: horns[key]["gaussian_beam_screen_score"])
        results.append(
            {
                **candidate,
                "ra_deg": ra,
                "dec_deg": dec,
                "field_offsets": horns,
                "best_positional_field": best_horn,
                "best_beam_screen_score": horns[best_horn]["gaussian_beam_screen_score"],
            }
        )
    results.sort(key=lambda item: item["best_beam_screen_score"], reverse=True)
    return {
        "status": "success",
        "phase": "F3",
        "coordinate_reference": {
            "field_centers_source": "Arecibo Wow! Project data page, September 2026",
            "field_centers_url": "https://phl.upr.edu/wow/data",
            "positive_east_center_j2000": "19h25m26s, -26d57m00s",
            "negative_west_center_j2000": "19h28m18s, -26d57m00s",
            "center_declination_uncertainty_arcmin": 20.0,
            "right_ascension_uncertainty_seconds": 5.0,
            "candidate_positions_source": "Gontcharov 2011, Table 8.1; 2MASS solar analogue from Caballero 2022",
        },
        "beam_screening_model": {
            "shape": "elliptical Gaussian approximation",
            "fwhm_ra_arcmin": BEAM_FWHM_RA_ARCMIN,
            "fwhm_dec_arcmin": BEAM_FWHM_DEC_ARCMIN,
            "formula": "exp(-4 ln(2) * ((east/8 arcmin)^2 + (north/40 arcmin)^2))",
            "warning": "Screening proxy only. Big Ear's published beam axes are azimuth/zenith-angle, not a fully reconstructed RA/Dec beam; do not interpret scores as probabilities or detection efficiencies.",
        },
        "candidate_count": len(results),
        "ranking_basis": "positional screening score only; physical plausibility is separately graded in each record",
        "trigger_hypotheses_from_2026_paper": [
            "magnetar flare",
            "soft gamma repeater flare",
            "H I Dicke superradiance (HISS) in a compact cold neutral hydrogen cloud",
        ],
        "results": results,
        "conclusion": (
            "IRAS 19224-2707 is the closest of the historical candidates to the positive/east field center. "
            "NVSS B192505-265140, V905 Sgr, TYC 6884-2359 and 2MASS 19281982-2640123 lie near the "
            "negative/west field center. HD 182460 is offset within the broader positive/east beam. "
            "None is confirmed as the Wow! emitter. The 2011 candidates are hypotheses, not detections."
        ),
    }
