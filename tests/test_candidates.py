import pytest

from wowcore_science.candidates import (
    approximate_beam_response,
    angular_separation_arcmin,
    rank_candidates,
)


def test_zero_offset_has_unit_beam_screen_score():
    assert approximate_beam_response(0.0, 0.0) == pytest.approx(1.0)


def test_beam_screen_score_decreases_with_offset():
    assert approximate_beam_response(4.0, 0.0) < approximate_beam_response(2.0, 0.0)


def test_angular_separation_is_euclidean_small_angle():
    assert angular_separation_arcmin(3.0, 4.0) == pytest.approx(5.0)


def test_iras_candidate_is_closest_to_east_field():
    report = rank_candidates()
    iras = next(item for item in report["results"] if item["name"] == "IRAS 19224-2707")
    assert iras["field_offsets"]["positive_east"]["angular_separation_arcmin"] == pytest.approx(5.36, abs=0.02)
    assert iras["best_positional_field"] == "positive_east"


def test_nvss_candidate_is_near_west_field():
    report = rank_candidates()
    nvss = next(item for item in report["results"] if item["name"] == "NVSS B192505-265140")
    assert nvss["field_offsets"]["negative_west"]["angular_separation_arcmin"] == pytest.approx(11.62, abs=0.02)


def test_all_candidates_have_two_horn_solutions():
    report = rank_candidates()
    assert report["candidate_count"] == 7
    assert all(set(item["field_offsets"]) == {"positive_east", "negative_west"} for item in report["results"])
