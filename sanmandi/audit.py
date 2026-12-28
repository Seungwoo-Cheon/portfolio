"""Read two local CSVs and print aggregate checks without exporting addresses."""

import argparse
import csv

from building_use import aggregate, location, ratios

STUDY_AREA = {"부산진구", "동구", "서구"}


def rows(path):
    with open(path, newline="", encoding="utf-8-sig") as stream:
        yield from csv.DictReader(stream)


def audit(addresses, roads, *, study_area=False):
    groups = aggregate(addresses)
    pooled = ratios(groups, by_district=False)
    local = ratios(groups, by_district=True)
    result = {
        "Road rows": 0,
        "Archive mismatches": 0,
        "Matched by name": 0,
        "Matched by district and name": 0,
        "Unchanged": 0,
        "Changed among matches": 0,
        "Newly unmatched": 0,
        "Missing in both": 0,
    }
    for row in roads:
        key = location(row["시군구명"], row["도로명"])
        # Filter the roads only. The historical baseline pooled addresses citywide.
        if study_area and key[0] not in STUDY_AREA:
            continue
        value = (row["건물용도비"] or "").strip()
        archived = float(value) if value else None
        old = pooled.get(key[1])
        new = local.get(key)

        result["Road rows"] += 1
        result["Archive mismatches"] += old != archived
        result["Matched by name"] += old is not None
        result["Matched by district and name"] += new is not None
        if old is None:
            result["Missing in both"] += 1
        elif new is None:
            result["Newly unmatched"] += 1
        elif old == new:
            result["Unchanged"] += 1
        else:
            result["Changed among matches"] += 1
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("addresses")
    parser.add_argument("roads")
    parser.add_argument("--study-area", action="store_true",
                        help="Report only roads in Busanjin-gu, Dong-gu and Seo-gu")
    args = parser.parse_args()
    counts = audit(rows(args.addresses), rows(args.roads), study_area=args.study_area)
    for label, count in counts.items():
        print(f"{label:<30} {count:>6,}")
