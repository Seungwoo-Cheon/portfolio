import unittest

from audit import audit
from building_use import Counts, aggregate, classify_building_use, ratios


class RoadChecks(unittest.TestCase):
    def test_keyword_priority_and_fallback(self):
        self.assertEqual(classify_building_use("아파트 상가"), 0)
        self.assertEqual(classify_building_use("기타"), 1)
        self.assertIsNone(classify_building_use(""))

    def test_missing_labels_do_not_enter_denominator(self):
        rows = [{"시군구": "A", "도로명": "X", "건축물용도": label}
                for label in ("주택", "학교", "", None)]
        self.assertEqual(aggregate(rows), [Counts("A", "X", 1, 2)])

    def test_anonymized_case(self):
        groups = [Counts("A", "Shared", 1, 27), Counts("B", "Shared", 26, 27)]
        self.assertEqual(ratios(groups, by_district=False), {"Shared": 0.5})
        self.assertEqual(ratios(groups, by_district=True),
                         {("A", "Shared"): 0.037, ("B", "Shared"): 0.963})

    def test_pooled_ratio_weights_records_equally(self):
        groups = [Counts("A", "X", 1, 1), Counts("B", "X", 0, 3)]
        self.assertEqual(ratios(groups, by_district=False)["X"], 0.25)

    def test_left_join_preserves_zero_and_unmatched_roads(self):
        records = [{"시군구": "A", "도로명": "X", "건축물용도": "주택"}]
        roads = [{"시군구명": place, "도로명": road, "건물용도비": value}
                 for place, road, value in [("A", "X", "0"), ("B", "X", "0"), ("B", "Y", "")]]
        counts = audit(records, roads)
        self.assertEqual(counts["Road rows"], 3)
        self.assertEqual(counts["Archive mismatches"], 0)
        self.assertEqual(counts["Newly unmatched"], 1)
        self.assertEqual(counts["Matched by district and name"], 1)


if __name__ == "__main__":
    unittest.main()
