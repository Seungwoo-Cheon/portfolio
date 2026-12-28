"""Read two local CSVs and print aggregate checks without exporting addresses."""

import argparse
import csv
from collections import Counter

from building_use import aggregate, ratios


def rows(path):
    with open(path, newline="", encoding="utf-8-sig") as stream:
        yield from csv.DictReader(stream)


def audit(addresses, roads):
    groups = aggregate(addresses)
    pooled = ratios(groups, by_district=False)
    local = ratios(groups, by_district=True)
    result = Counter()
    for row in roads:
        key = row["시군구명"], row["도로명"]
        archived = float(row["건물용도비"]) if row["건물용도비"] else None
        old = pooled.get(key[1])
        new = local.get(key)

        result["Road rows"] += 1
        result["Archive mismatches"] += old != archived
        result["Matched by name"] += old is not None
        result["Matched by district and name"] += new is not None
        if old is not None and new is not None:
            result["Changed among matches"] += old != new
        elif old is not None:
            result["Newly unmatched"] += 1
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("addresses")
    parser.add_argument("roads")
    args = parser.parse_args()
    for label, count in audit(rows(args.addresses), rows(args.roads)).items():
        print(f"{label:<30} {count:>6,}")
