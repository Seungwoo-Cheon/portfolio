import unittest

from audit import audit
from building_use import Counts, aggregate, classify_building_use, load_example, ratios


class RoadChecks(unittest.TestCase):
    def test_keyword_priority_and_fallback(self):
        self.assertEqual(classify_building_use("아파트 상가"), 0)
        self.assertEqual(classify_building_use("기타"), 1)
        self.assertIsNone(classify_building_use(""))

    def test_missing_labels_do_not_enter_denominator(self):
        rows = [{"시군구": "A", "도로명": "X", "건축물용도": label}
                for label in ("주택", "학교", "", "   ", None)]
        self.assertEqual(aggregate(rows), [Counts("A", "X", 1, 2)])

    def test_anonymized_case(self):
        groups = load_example()
        self.assertEqual(ratios(groups, by_district=False), {"Shared": 0.5})
        self.assertEqual(ratios(groups, by_district=True),
                         {("A", "Shared"): 0.037, ("B", "Shared"): 0.963})

    def test_pooled_ratio_weights_records_equally(self):
        groups = [Counts("A", "X", 1, 1), Counts("B", "X", 0, 3)]
        self.assertEqual(ratios(groups, by_district=False)["X"], 0.25)

    def test_audit_counts_every_road_and_checks_the_archive_separately(self):
        records = [
            {"시군구": "A", "도로명": "X", "건축물용도": "주택"},
            {"시군구": "B", "도로명": "X", "건축물용도": "학교"},
            {"시군구": "A", "도로명": "Y", "건축물용도": "아파트"},
        ]
        roads = [
            {"시군구명": "A", "도로명": "X", "건물용도비": "0.5"},
            {"시군구명": "A", "도로명": "Y", "건물용도비": "0"},
            {"시군구명": "B", "도로명": "Y", "건물용도비": "0"},
            {"시군구명": "B", "도로명": "Z", "건물용도비": ""},
        ]
        expected = {
            "Road rows": 4, "Archive mismatches": 0, "Matched by name": 3,
            "Matched by district and name": 2, "Unchanged": 1,
            "Changed among matches": 1, "Newly unmatched": 1, "Missing in both": 1,
        }
        self.assertEqual(audit(records, roads), expected)
        roads[0]["건물용도비"] = "0"
        self.assertEqual(audit(records, roads), {**expected, "Archive mismatches": 1})

    def test_missing_district_cannot_serve_as_a_district_key(self):
        records = [{"시군구": " ", "도로명": "X", "건축물용도": "학교"}]
        roads = [{"시군구명": " ", "도로명": "X", "건물용도비": "1"}]
        counts = audit(records, roads)
        self.assertEqual(counts["Matched by name"], 1)
        self.assertEqual(counts["Matched by district and name"], 0)
        self.assertEqual(counts["Newly unmatched"], 1)

    def test_blank_road_names_cannot_match(self):
        records = [{"시군구": "A", "도로명": " ", "건축물용도": "학교"}]
        roads = [{"시군구명": "A", "도로명": " ", "건물용도비": ""}]
        self.assertEqual(audit(records, roads)["Missing in both"], 1)

    def test_study_area_keeps_citywide_address_pool(self):
        records = [
            {"시군구": "동구", "도로명": "X", "건축물용도": "주택"},
            {"시군구": "북구", "도로명": "X", "건축물용도": "학교"},
        ]
        roads = [{"시군구명": d, "도로명": "X", "건물용도비": "0.5"}
                 for d in ("부산진구", "동구", "서구", "북구")]
        counts = audit(records, roads, study_area=True)
        self.assertEqual(counts["Road rows"], 3)
        self.assertEqual(counts["Archive mismatches"], 0)
        self.assertEqual(counts["Changed among matches"], 1)
        self.assertEqual(counts["Newly unmatched"], 2)


if __name__ == "__main__":
    unittest.main()
