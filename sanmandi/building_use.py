"""Compare two ways of linking Busan address records to roads."""

import csv
from collections import defaultdict
from pathlib import Path
from typing import NamedTuple

RESIDENTIAL = (
    "주택", "아파트", "빌라", "연립", "다세대", "다가구", "기숙사",
    "노인복지", "공동주택", "원룸", "오피스텔", "주거", "주상복합", "고시원",
)


def classify_building_use(label):
    if not label:
        return None
    return 0 if any(word in label for word in RESIDENTIAL) else 1


class Counts(NamedTuple):
    district: str
    road: str
    flagged: int
    total: int


def aggregate(addresses):
    counts = defaultdict(lambda: [0, 0])
    for row in addresses:
        flag = classify_building_use(row["건축물용도"])
        if flag is None or not row["도로명"]:
            continue
        group = counts[row["시군구"], row["도로명"]]
        group[0] += flag
        group[1] += 1
    return [Counts(*key, *values) for key, values in counts.items()]


def ratios(groups, *, by_district):
    totals = defaultdict(lambda: [0, 0])
    for district, road, flagged, total in groups:
        key = (district, road) if by_district else road
        totals[key][0] += flagged
        totals[key][1] += total

    # Match the archived table's four decimal places before comparing joins.
    return {key: round(n / total * 10_000) / 10_000
            for key, (n, total) in totals.items() if total}


def example():
    with Path(__file__).with_name("example.csv").open(encoding="utf-8") as stream:
        groups = [Counts(r["district"], r["road"], int(r["flagged"]), int(r["total"]))
                  for r in csv.DictReader(stream)]
    pooled = ratios(groups, by_district=False)
    local = ratios(groups, by_district=True)
    print("District   Road name only   District + road name")
    for group in groups:
        key = group.district, group.road
        print(f"{group.district:^8}   {pooled[group.road]:>14.2%}   {local[key]:>20.2%}")


if __name__ == "__main__":
    example()
