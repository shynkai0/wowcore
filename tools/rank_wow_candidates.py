#!/usr/bin/env python3
"""Rank published Wow! candidate objects against both Big Ear fields."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from wowcore_science.candidates import rank_candidates


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("reports/candidate-screening"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    report = rank_candidates()
    json_path = args.out / "wow-candidate-screening-f3.json"
    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    csv_path = args.out / "wow-candidate-screening-f3.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "rank",
                "name",
                "class",
                "best_positional_field",
                "best_beam_screen_score",
                "east_separation_arcmin",
                "west_separation_arcmin",
                "evidence_grade",
                "source_url",
            ],
        )
        writer.writeheader()
        for rank, candidate in enumerate(report["results"], start=1):
            writer.writerow(
                {
                    "rank": rank,
                    "name": candidate["name"],
                    "class": candidate["class"],
                    "best_positional_field": candidate["best_positional_field"],
                    "best_beam_screen_score": candidate["best_beam_screen_score"],
                    "east_separation_arcmin": candidate["field_offsets"]["positive_east"]["angular_separation_arcmin"],
                    "west_separation_arcmin": candidate["field_offsets"]["negative_west"]["angular_separation_arcmin"],
                    "evidence_grade": candidate["evidence_grade"],
                    "source_url": candidate["source_url"],
                }
            )
    print(json.dumps({"json": str(json_path), "csv": str(csv_path), "candidate_count": report["candidate_count"]}, indent=2))


if __name__ == "__main__":
    main()
