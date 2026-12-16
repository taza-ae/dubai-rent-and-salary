#!/usr/bin/env python3
"""Independent re-derivation of the published city rent figures.

Written from the method description only (not from build.py). Reads the DLD
rent-contracts open data (rent_contracts_*.csv.gz) from the folder given as
argv[1], recomputes the figures and compares them with the tables in data/.

Usage: python3 -I tools/check_independent.py <folder with rent_contracts_*.csv.gz>
Exit code 0 when every published figure matches (|diff| <= 1 AED, counts exact).
"""
import csv
import gzip
import math
import os
import sys
from collections import defaultdict
from glob import glob

SIZES = {
    "Studio": "studio",
    "1bed room+Hall": "1br",
    "2 bed rooms+hall": "2br",
    "3 bed rooms+hall": "3br",
}
ORDER = ["studio", "1br", "2br", "3br"]
WINDOWS = [
    ("2023-12-01", "2024-11-30"),
    ("2024-12-01", "2025-11-30"),
    ("2025-12-01", "2026-11-30"),
]
BASE_WINDOW = WINDOWS[-1]
NEEDED = [
    "contract_start_date", "annual_amount", "contract_reg_type_en", "no_of_prop",
    "property_usage_en", "ejari_property_type_en", "ejari_property_sub_type_en",
    "tenant_type_en", "ejari_bus_property_type_en",
]


def quantile(sorted_vals, q):
    """Type 7 (numpy default): linear between closest ranks."""
    n = len(sorted_vals)
    if n == 0:
        return float("nan")
    h = (n - 1) * q
    lo = math.floor(h)
    if lo + 1 >= n:
        return float(sorted_vals[-1])
    return sorted_vals[lo] + (h - lo) * (sorted_vals[lo + 1] - sorted_vals[lo])


def window_of(date):
    for w in WINDOWS:
        if w[0] <= date <= w[1]:
            return w
    return None


def collect(folder):
    files = sorted(glob(os.path.join(folder, "rent_contracts_*.csv.gz")))
    if not files:
        sys.exit("no rent_contracts_*.csv.gz in %s" % folder)
    # buckets[(variant, window, size)] -> list of values
    buckets = defaultdict(list)
    rows_total = 0
    bad_amount = 0
    bad_nprop = 0
    for path in files:
        with gzip.open(path, "rt", encoding="utf-8", newline="") as fh:
            rd = csv.reader(fh)
            header = next(rd)
            ix = {name: header.index(name) for name in NEEDED}
            i_date = ix["contract_start_date"]
            i_amt = ix["annual_amount"]
            i_reg = ix["contract_reg_type_en"]
            i_np = ix["no_of_prop"]
            i_use = ix["property_usage_en"]
            i_typ = ix["ejari_property_type_en"]
            i_sub = ix["ejari_property_sub_type_en"]
            i_ten = ix["tenant_type_en"]
            i_bus = ix["ejari_bus_property_type_en"]
            width = len(header)
            for row in rd:
                rows_total += 1
                if len(row) < width:
                    continue
                if row[i_use] != "Residential" or row[i_typ] != "Flat":
                    continue
                size = SIZES.get(row[i_sub])
                if size is None:
                    continue
                w = window_of(row[i_date][:10])
                if w is None:
                    continue
                try:
                    if int(float(row[i_np])) != 1 or float(row[i_np]) != 1.0:
                        continue
                except ValueError:
                    bad_nprop += 1
                    continue
                try:
                    val = float(row[i_amt])
                except ValueError:
                    bad_amount += 1
                    continue
                reg = row[i_reg]
                # (d) new + renew together
                buckets[("with_renewals", w, size)].append(val)
                if reg != "New":
                    continue
                buckets[("base", w, size)].append(val)
                if w == BASE_WINDOW:
                    if row[i_ten] == "Person":
                        buckets[("person_tenants", w, size)].append(val)
                    if row[i_bus] == "Unit":
                        buckets[("not_virtual_units", w, size)].append(val)
        print("read %s" % os.path.basename(path), file=sys.stderr)
    for v in buckets.values():
        v.sort()
    print("rows read: %d; unparseable annual_amount in scope: %d; unparseable no_of_prop: %d"
          % (rows_total, bad_amount, bad_nprop))
    return buckets


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


class Checker:
    def __init__(self):
        self.ok = 0
        self.bad = []

    def num(self, label, mine, published):
        pub = float(published)
        if abs(mine - pub) <= 1.0:
            self.ok += 1
            print("  MATCH    %-55s mine=%.2f published=%s" % (label, mine, published))
        else:
            self.bad.append(label)
            print("  MISMATCH %-55s mine=%.2f published=%s diff=%.2f"
                  % (label, mine, published, mine - pub))

    def count(self, label, mine, published):
        if mine == int(published):
            self.ok += 1
            print("  MATCH    %-55s mine=%d published=%s" % (label, mine, published))
        else:
            self.bad.append(label)
            print("  MISMATCH %-55s mine=%d published=%s diff=%d"
                  % (label, mine, published, mine - int(published)))


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    folder = sys.argv[1]
    data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
    b = collect(folder)

    def vals(variant, w, size):
        return b.get((variant, w, size), [])

    # ---- print own figures ----
    print("\nBase %s..%s (new, one home, residential flats)" % BASE_WINDOW)
    print("%-7s %8s %9s %9s %9s %9s %9s" % ("size", "count", "p10", "p25", "median", "p75", "p90"))
    for s in ORDER:
        x = vals("base", BASE_WINDOW, s)
        print("%-7s %8d %9.1f %9.1f %9.1f %9.1f %9.1f" % (
            s, len(x), quantile(x, .10), quantile(x, .25), quantile(x, .5),
            quantile(x, .75), quantile(x, .90)))
    print("\nPercentiles p5..p95 (base)")
    print("pct   " + " ".join("%10s" % s for s in ORDER))
    for p in range(5, 100, 5):
        print("p%-4d " % p + " ".join("%10.1f" % quantile(vals("base", BASE_WINDOW, s), p / 100)
                                   for s in ORDER))
    print("\nBy 12-month window (base filters): count / p25 / median / p75")
    for w in WINDOWS:
        for s in ORDER:
            x = vals("base", w, s)
            print("%s..%s %-7s %7d %9.1f %9.1f %9.1f" % (
                w[0], w[1], s, len(x), quantile(x, .25), quantile(x, .5), quantile(x, .75)))
    print("\nVariants (%s..%s): count / median" % BASE_WINDOW)
    for var in ("person_tenants", "not_virtual_units", "with_renewals"):
        for s in ORDER:
            x = vals(var, BASE_WINDOW, s)
            print("%-18s %-7s %7d %9.1f" % (var, s, len(x), quantile(x, .5)))

    # ---- compare ----
    ck = Checker()
    print("\nCompare data/city_rents.csv")
    rows = read_csv(os.path.join(data_dir, "city_rents.csv"))
    seen = set()
    for r in rows:
        s = r["size"]
        seen.add(s)
        x = vals("base", BASE_WINDOW, s)
        ck.count("city_rents %s contracts" % s, len(x), r["contracts"])
        for col, q in (("p10_aed_year", .10), ("p25_aed_year", .25), ("median_aed_year", .5),
                       ("p75_aed_year", .75), ("p90_aed_year", .90)):
            ck.num("city_rents %s %s" % (s, col), quantile(x, q), r[col])
        if (r.get("period_start"), r.get("period_end")) != BASE_WINDOW:
            ck.bad.append("city_rents %s period" % s)
            print("  MISMATCH city_rents %s period %s..%s" % (s, r.get("period_start"), r.get("period_end")))
    for s in ORDER:
        if s not in seen:
            ck.bad.append("city_rents missing %s" % s)
            print("  MISSING  city_rents row for %s" % s)

    print("\nCompare data/city_rent_percentiles.csv")
    rows = read_csv(os.path.join(data_dir, "city_rent_percentiles.csv"))
    pairs = set()
    for r in rows:
        s, p = r["size"], int(float(r["percentile"]))
        pairs.add((s, p))
        ck.num("percentiles %s p%d" % (s, p), quantile(vals("base", BASE_WINDOW, s), p / 100), r["aed_year"])
    for s in ORDER:
        for p in range(5, 100, 5):
            if (s, p) not in pairs:
                ck.bad.append("percentiles missing %s p%d" % (s, p))
                print("  MISSING  percentiles %s p%d" % (s, p))

    print("\nCompare data/by_year.csv")
    rows = read_csv(os.path.join(data_dir, "by_year.csv"))
    for r in rows:
        w = (r["period_start"], r["period_end"])
        if w not in WINDOWS:
            ck.bad.append("by_year unknown window %s..%s" % w)
            print("  UNKNOWN  by_year window %s..%s" % w)
            continue
        s = r["size"]
        x = vals("base", w, s)
        tag = "by_year %s %s" % (w[0][:7], s)
        ck.count(tag + " contracts", len(x), r["contracts"])
        ck.num(tag + " median", quantile(x, .5), r["median_aed_year"])
        for col, q in (("p25_aed_year", .25), ("p75_aed_year", .75)):
            if r.get(col):
                ck.num("%s %s" % (tag, col[:3]), quantile(x, q), r[col])

    print("\nCompare data/sensitivity.csv (base, person_tenants, not_virtual_units, with_renewals)")
    rows = read_csv(os.path.join(data_dir, "sensitivity.csv"))
    want = {"base", "person_tenants", "not_virtual_units", "with_renewals"}
    found = set()
    for r in rows:
        if r["variant"] not in want:
            continue
        found.add((r["variant"], r["size"]))
        x = vals(r["variant"], BASE_WINDOW, r["size"])
        tag = "sensitivity %s %s" % (r["variant"], r["size"])
        ck.count(tag + " contracts", len(x), r["contracts"])
        ck.num(tag + " median", quantile(x, .5), r["median_aed_year"])
    for v in want:
        for s in ORDER:
            if (v, s) not in found:
                ck.bad.append("sensitivity missing %s %s" % (v, s))
                print("  MISSING  sensitivity %s %s" % (v, s))

    print("\n%d checks matched, %d mismatched" % (ck.ok, len(ck.bad)))
    for label in ck.bad:
        print("  mismatch: " + label)
    sys.exit(1 if ck.bad else 0)


if __name__ == "__main__":
    main()
