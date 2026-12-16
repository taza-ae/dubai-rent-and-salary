"""Checks that the published tables agree with each other. Runs without the DLD files."""
import csv
import json
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIZES = ["studio", "1br", "2br", "3br"]


def rows(name):
    with open(os.path.join(ROOT, "data", name), newline="") as f:
        return list(csv.DictReader(f))


class Tables(unittest.TestCase):
    def setUp(self):
        self.city = {r["size"]: r for r in rows("city_rents.csv")}
        self.pct = {}
        for r in rows("city_rent_percentiles.csv"):
            self.pct.setdefault(r["size"], {})[int(r["percentile"])] = int(r["aed_year"])
        with open(os.path.join(ROOT, "docs", "data.json")) as f:
            self.js = json.load(f)

    def test_sizes(self):
        self.assertEqual(list(self.city), SIZES)

    def test_quantiles_ordered(self):
        for s, r in self.city.items():
            v = [int(r[c]) for c in ("p10_aed_year", "p25_aed_year", "median_aed_year", "p75_aed_year", "p90_aed_year")]
            self.assertEqual(v, sorted(v), s)
            p = [self.pct[s][k] for k in sorted(self.pct[s])]
            self.assertEqual(p, sorted(p), s)

    def test_percentiles_match_city(self):
        for s, r in self.city.items():
            self.assertEqual(self.pct[s][25], int(r["p25_aed_year"]))
            self.assertEqual(self.pct[s][50], int(r["median_aed_year"]))
            self.assertEqual(self.pct[s][75], int(r["p75_aed_year"]))
            self.assertEqual(self.pct[s][10], int(r["p10_aed_year"]))
            self.assertEqual(self.pct[s][90], int(r["p90_aed_year"]))

    def test_cells_are_large(self):
        for s, r in self.city.items():
            self.assertGreaterEqual(int(r["contracts"]), 1000, s)

    def test_pay_needed(self):
        for r in rows("pay_needed.csv"):
            med = int(self.city[r["size"]]["median_aed_year"])
            self.assertAlmostEqual(int(r["monthly_pay_for_median_aed"]), med / 12 / float(r["share_of_pay"]), delta=1)

    def test_pay_examples_monotone(self):
        by = {}
        for r in rows("pay_examples.csv"):
            by.setdefault(r["size"], []).append((int(r["monthly_pay_aed"]), float(r["pct_new_leases_at_or_below"])))
        for s, v in by.items():
            self.assertEqual([b for _, b in sorted(v)], sorted(b for _, b in v), s)

    def test_sensitivity_base_equals_city(self):
        for r in rows("sensitivity.csv"):
            if r["variant"] == "base":
                self.assertEqual(int(r["median_aed_year"]), int(self.city[r["size"]]["median_aed_year"]))
                self.assertEqual(int(r["contracts"]), int(self.city[r["size"]]["contracts"]))

    def test_range_in_json(self):
        sens = {}
        for r in rows("sensitivity.csv"):
            if r["kind"] in ("reasonable", "period"):
                sens.setdefault(r["size"], []).append(int(r["median_aed_year"]))
        for s in self.js["sizes"]:
            lo, hi = s["median_range"]
            self.assertAlmostEqual(lo, min(sens[s["key"]]), delta=1)
            self.assertAlmostEqual(hi, max(sens[s["key"]]), delta=1)
            self.assertEqual(s["median"], int(self.city[s["key"]]["median_aed_year"]))
            self.assertEqual({int(k): v for k, v in s["percentiles"].items()}, self.pct[s["key"]])

    def test_latest_by_year_is_city(self):
        last = max(r["period_end"] for r in rows("by_year.csv"))
        for r in rows("by_year.csv"):
            if r["period_end"] == last:
                self.assertEqual(int(r["median_aed_year"]), int(self.city[r["size"]]["median_aed_year"]))

    def test_no_area_columns(self):
        for name in os.listdir(os.path.join(ROOT, "data")):
            header = rows(name)[0].keys()
            for col in header:
                self.assertNotIn("area", col.lower().replace("_aed", ""), name)


if __name__ == "__main__":
    unittest.main()
