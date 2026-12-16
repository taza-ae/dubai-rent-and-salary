#!/usr/bin/env python3
"""Build the city tables of dubai-rent-and-salary from the DLD rent-contracts open data.

Input: the folder holding the Dubai Land Department "Rent Contracts" files as downloaded
from the Dubai open data portal (rent_contracts_*.csv.gz, or .csv). Standard library only.

    python tools/build.py /path/to/dld-folder

Writes data/*.csv and docs/data.json. Every figure is a city-level aggregate.
"""
import csv
import gzip
import json
import os
import sys
from collections import defaultdict
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

PERIOD = ("2025-12-01", "2026-11-30")          # start date of the contract, inclusive
YEARS = [("2023-12-01", "2024-11-30"), ("2024-12-01", "2025-11-30"), PERIOD]
FIRST_HALF, SECOND_HALF = ("2025-12-01", "2026-05-31"), ("2026-06-01", "2026-11-30")
SIZES = {"Studio": "studio", "1bed room+Hall": "1br", "2 bed rooms+hall": "2br", "3 bed rooms+hall": "3br"}
ORDER = ["studio", "1br", "2br", "3br"]
LABEL = {"studio": "Studio", "1br": "1 bedroom", "2br": "2 bedrooms", "3br": "3 bedrooms"}
SHARES = [0.20, 0.25, 0.30, 0.333, 0.35, 0.40, 0.50]
PCTS = list(range(5, 100, 5))


def quantile(sorted_vals, q):
    """Linear interpolation between closest ranks (the common 'type 7' definition)."""
    n = len(sorted_vals)
    if n == 0:
        return None
    h = (n - 1) * q
    lo = int(h)
    hi = min(lo + 1, n - 1)
    return sorted_vals[lo] + (h - lo) * (sorted_vals[hi] - sorted_vals[lo])


def read_file(path):
    """Return the slim records this study needs from one file."""
    opener = gzip.open if path.endswith(".gz") else open
    flats, context = [], defaultdict(lambda: [0, 0])
    with opener(path, "rt", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            start = row["contract_start_date"]
            if not (YEARS[0][0] <= start <= PERIOD[1]):
                continue
            if row["property_usage_en"] != "Residential":
                continue
            ptype = row["ejari_property_type_en"]
            try:
                nprop = int(row["no_of_prop"] or 0)
            except ValueError:
                nprop = 0
            if PERIOD[0] <= start and ptype != "Flat":
                # context: what else residential the register holds in the same 12 months
                key = (ptype or "(blank)", row["contract_reg_type_en"])
                if row["line_number"] in ("1", ""):
                    context[key][0] += 1          # contracts
                    context[key][1] += nprop      # homes or rooms they cover
                continue
            if ptype != "Flat":
                continue
            size = SIZES.get(row["ejari_property_sub_type_en"])
            if size is None:
                continue
            try:
                annual = float(row["annual_amount"])
                amount = float(row["contract_amount"])
                area = float(row["actual_area"]) if row["actual_area"] else None
            except ValueError:
                continue
            flats.append((start, row["contract_end_date"], size, row["contract_reg_type_en"], nprop,
                          row["ejari_bus_property_type_en"], row["tenant_type_en"], annual, amount, area,
                          row["contract_id"]))
    return flats, dict(context)


def days(a, b):
    from datetime import date
    try:
        y1, m1, d1 = map(int, a.split("-"))
        y2, m2, d2 = map(int, b.split("-"))
        return (date(y2, m2, d2) - date(y1, m1, d1)).days + 1
    except (ValueError, AttributeError):
        return None


def stats(vals):
    v = sorted(vals)
    return {"contracts": len(v), "p10": quantile(v, .10), "p25": quantile(v, .25), "median": quantile(v, .5),
            "p75": quantile(v, .75), "p90": quantile(v, .90), "mean": sum(v) / len(v) if v else None}


def r0(x):
    return None if x is None else int(round(x))


def write_csv(name, header, rows):
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main(folder):
    files = sorted(os.path.join(folder, f) for f in os.listdir(folder)
                   if f.startswith("rent_contracts") and (f.endswith(".csv.gz") or f.endswith(".csv")))
    if not files:
        sys.exit("no rent_contracts_*.csv(.gz) files in " + folder)
    with Pool(min(len(files), os.cpu_count() or 2)) as pool:
        parts = pool.map(read_file, files)
    flats = [r for p in parts for r in p[0]]
    context = defaultdict(lambda: [0, 0])
    for p in parts:
        for k, (c, n) in p[1].items():
            context[k][0] += c
            context[k][1] += n

    def in_period(r, per=PERIOD):
        return per[0] <= r[0] <= per[1]

    def base(r):  # new contract, one home, in the period
        return in_period(r) and r[3] == "New" and r[4] == 1

    # floor-area band per size for one sensitivity test (5th to 95th percentile of the base set)
    band = {}
    for s in ORDER:
        a = sorted(r[9] for r in flats if base(r) and r[2] == s and r[9])
        band[s] = (quantile(a, .05), quantile(a, .95))

    def by_size(pred, value=lambda r: r[7]):
        out = {s: [] for s in ORDER}
        for r in flats:
            if pred(r):
                out[r[2]].append(value(r))
        return out

    main_vals = by_size(base)
    city = {s: stats(main_vals[s]) for s in ORDER}

    # 1. city table
    write_csv("city_rents.csv",
              ["size", "contracts", "p10_aed_year", "p25_aed_year", "median_aed_year", "p75_aed_year",
               "p90_aed_year", "median_aed_month", "period_start", "period_end"],
              [[s, city[s]["contracts"], r0(city[s]["p10"]), r0(city[s]["p25"]), r0(city[s]["median"]),
                r0(city[s]["p75"]), r0(city[s]["p90"]), r0(city[s]["median"] / 12), PERIOD[0], PERIOD[1]]
               for s in ORDER])

    # 2. percentiles for the calculator
    pct_rows = []
    for s in ORDER:
        v = sorted(main_vals[s])
        for p in PCTS:
            pct_rows.append([s, p, r0(quantile(v, p / 100))])
    write_csv("city_rent_percentiles.csv", ["size", "percentile", "aed_year"], pct_rows)

    # 3. pay needed
    rows = []
    for s in ORDER:
        for sh in SHARES:
            rows.append([s, f"{sh:.3f}".rstrip("0").rstrip("."),
                         r0(city[s]["p25"] / 12 / sh), r0(city[s]["median"] / 12 / sh), r0(city[s]["p75"] / 12 / sh)])
    write_csv("pay_needed.csv", ["size", "share_of_pay", "monthly_pay_for_p25_aed", "monthly_pay_for_median_aed",
                                 "monthly_pay_for_p75_aed"], rows)

    # 4. sensitivity of the middle figure
    seen = set()

    def once(r):
        if r[10] in seen:
            return False
        seen.add(r[10])
        return True

    variants = [
        ("base", "reasonable", "New contracts, one home, residential flats (the published figure)", base, None),
        ("not_virtual_units", "reasonable", "Leave out contracts on 'virtual units'", lambda r: base(r) and r[5] == "Unit", None),
        ("person_tenants", "reasonable", "Only contracts whose tenant is a person, not a company or other body",
         lambda r: base(r) and r[6] == "Person", None),
        ("yearly_length", "reasonable", "Only contracts that run about one year (360 to 370 days)",
         lambda r: base(r) and (days(r[0], r[1]) or 0) in range(360, 371), None),
        ("typical_floor_area", "reasonable", "Only flats whose floor area is between the 5th and 95th percentile for their size label",
         lambda r: base(r) and r[9] and band[r[2]][0] <= r[9] <= band[r[2]][1], None),
        ("contract_id_once", "reasonable", "Each contract number counted once", None, "once"),
        ("contract_amount", "trap", "Contract amount read as if it were the yearly rent (short and long contracts included)",
         base, "amount"),
        ("first_half", "period", "Contracts starting December 2025 to May 2026",
         lambda r: base(r) and in_period(r, FIRST_HALF), None),
        ("second_half", "period", "Contracts starting June to November 2026",
         lambda r: base(r) and in_period(r, SECOND_HALF), None),
        ("with_renewals", "other question", "New contracts and renewals together: what tenants paid, not what a newcomer pays",
         lambda r: in_period(r) and r[4] == 1, None),
        ("renewals_only", "other question", "Renewals only", lambda r: in_period(r) and r[3] == "Renew" and r[4] == 1, None),
        ("any_number_of_homes", "trap", "Contracts covering many homes kept, each line with the whole contract's amount",
         lambda r: in_period(r) and r[3] == "New", None),
    ]
    sens_rows, sens = [], {}
    for key, kind, desc, pred, mode in variants:
        if mode == "once":
            seen.clear()
            vals = by_size(lambda r: base(r) and once(r))
        elif mode == "amount":
            vals = by_size(pred, value=lambda r: r[8])
        else:
            vals = by_size(pred)
        sens[key] = {}
        for s in ORDER:
            v = sorted(vals[s])
            m = quantile(v, .5)
            sens[key][s] = m
            sens_rows.append([key, kind, desc, s, len(v), r0(m),
                              round(100 * (m / city[s]["median"] - 1), 1)])
    write_csv("sensitivity.csv", ["variant", "kind", "description", "size", "contracts", "median_aed_year",
                                  "change_vs_base_pct"], sens_rows)

    rng = {}
    for s in ORDER:
        ms = [sens[k][s] for k, kind, *_ in variants if kind in ("reasonable", "period")]
        rng[s] = (min(ms), max(ms))

    # 5. three 12-month windows
    yr_rows = []
    for a, b in YEARS:
        vals = by_size(lambda r, a=a, b=b: a <= r[0] <= b and r[3] == "New" and r[4] == 1)
        for s in ORDER:
            st = stats(vals[s])
            yr_rows.append([a, b, s, st["contracts"], r0(st["p25"]), r0(st["median"]), r0(st["p75"])])
    write_csv("by_year.csv", ["period_start", "period_end", "size", "contracts", "p25_aed_year", "median_aed_year",
                              "p75_aed_year"], yr_rows)

    # 6. what else the register holds in the same 12 months
    ctx_rows = []
    for s in ORDER:
        for reg in ("New", "Renew"):
            n = sum(1 for r in flats if in_period(r) and r[2] == s and r[3] == reg and r[4] == 1)
            ctx_rows.append(["Flat", LABEL[s], reg, n, n])
    for (ptype, reg), (c, n) in sorted(context.items(), key=lambda kv: -kv[1][0]):
        if c >= 20:
            ctx_rows.append([ptype, "all", reg, c, n])
    write_csv("register_context.csv", ["property_type", "size", "registration", "contracts", "homes_or_rooms"],
              ctx_rows)

    # 7. share of new leases at or below the rent a pay buys, at 30% (an example share, not a rule)
    ex_rows = []
    for pay in (5000, 7500, 10000, 15000, 20000, 25000, 30000):
        budget = pay * 0.30 * 12
        for s in ORDER:
            v = main_vals[s]
            ex_rows.append([pay, "0.3", r0(budget), s, round(100 * sum(1 for x in v if x <= budget) / len(v), 1)])
    write_csv("pay_examples.csv", ["monthly_pay_aed", "share_of_pay", "rent_budget_aed_year", "size",
                                   "pct_new_leases_at_or_below"], ex_rows)

    # 8. calculator data
    data = {
        "period": {"start": PERIOD[0], "end": PERIOD[1]},
        "filters": "New contracts, one home per contract, residential flats, Dubai Land Department register",
        "sizes": [{"key": s, "label": LABEL[s], "contracts": city[s]["contracts"],
                   "p25": r0(city[s]["p25"]), "median": r0(city[s]["median"]), "p75": r0(city[s]["p75"]),
                   "median_range": [r0(rng[s][0]), r0(rng[s][1])],
                   "percentiles": {str(p): r0(quantile(sorted(main_vals[s]), p / 100)) for p in PCTS}}
                  for s in ORDER],
        "context": {"camp_contracts": sum(c for (pt, _), (c, n) in context.items() if pt == "Labor Camps"),
                    "camp_rooms": sum(n for (pt, _), (c, n) in context.items() if pt == "Labor Camps")},
        "rules": {
            "housing_fee": {"value": 0.05, "source": "https://github.com/taza-ae/dubai-home-running-costs"},
            "ejari_online_aed": {"value": 177.75, "source": "https://github.com/taza-ae/dubai-property-rules"},
        },
    }
    os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)
    with open(os.path.join(ROOT, "docs", "data.json"), "w") as f:
        json.dump(data, f, indent=1)
        f.write("\n")

    for s in ORDER:
        print(f"{s:7s} n={city[s]['contracts']:>7,}  median {city[s]['median']:>9,.0f}  "
              f"range {rng[s][0]:,.0f}-{rng[s][1]:,.0f}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
