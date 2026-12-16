# Method

## Source

Dubai Land Department (DLD), "Rent Contracts" open data, as published on the Dubai open data portal (data.dubai) on
11 December 2026: one row per registered tenancy contract line (Ejari). Downloaded 14 December 2026.

## What is counted

A contract line is counted when all of these hold:

| Field in the register | Value |
|---|---|
| `contract_start_date` | 1 December 2025 to 30 November 2026, inclusive |
| `contract_reg_type_en` | `New` |
| `no_of_prop` | 1 (the contract is for one home) |
| `property_usage_en` | `Residential` |
| `ejari_property_type_en` | `Flat` |
| `ejari_property_sub_type_en` | `Studio`, `1bed room+Hall`, `2 bed rooms+hall`, `3 bed rooms+hall` |

The rent is `annual_amount`, the yearly amount the register gives for the contract. Nothing else is removed: no
outlier trimming, no de-duplication, no change of labels. Each counted line is one lease.

Percentiles use linear interpolation between closest ranks (the default of `numpy.percentile`). The "pay needed"
columns divide a yearly rent by 12 and by the share of pay.

## Why these choices

- **New contracts** show what a person moving in now pays. Renewals carry older rents and their increases are capped
  by Decree 43 of 2013. They are shown separately in `data/sensitivity.csv`.
- **One home per contract.** A contract for many homes is listed once per home, each line carrying the whole contract's
  amount, so its lines would count as many very expensive leases.
- **Flats only.** Villas are a different market. Labour camps and staff accommodation are separate property types in the
  register; they are employer housing, counted in `data/register_context.csv` but not in the rents.
- **Yearly amount.** For a contract shorter or longer than a year the register scales the amount to a year; the
  contract amount would mix lengths.

## How much the choices matter

`data/sensitivity.csv` recomputes the middle rent in eight reasonable ways (the published one included) and four other ways.
The README shows the range of the eight. The reasonable ones, beside the published one: leaving out contracts on "virtual units"; tenants who are persons only; contracts of
360 to 370 days only; flats whose floor area lies between the 5th and 95th percentile for their size label; each
contract number counted once; and each half of the period. The others answer a different question (renewals) or
show a trap (keeping contracts for many homes; reading the contract amount as a yearly rent).

## Reproduce

```bash
python tools/build.py /path/to/folder/with/rent_contracts_files
python tools/check_independent.py /path/to/folder/with/rent_contracts_files
python tools/charts.py
python -m unittest discover -s tests
```

`build.py` writes every table. `check_independent.py` was written separately from a plain description of the method
above, without reading `build.py`; on the files of 11 December 2026 it matched all 180 figures it checks (the city
table, the 76 percentiles, the three periods and four of the tests). Both use the Python standard library only and
take a few minutes on a laptop.

## Known limits

- Registered whole-flat leases only. Shared rooms, bed spaces, informal sublets and most employer housing are not in
  them.
- The register's size label is taken as given. A small share of contracts have floor areas that do not fit their
  label; the floor-area test shows they move the two-bedroom middle by up to 6%.
- The lowest few percent include amounts unlikely to be market rents for a whole flat. They do not move the middle,
  quarters or the 10th percentile much, but readers should not quote the 5th percentile as "the cheapest rent".
- Contracts are dated by their start. Contracts registered late for the last weeks of the period may still be added to
  the register; the next edition will show if the figures move.
- The DLD publishes the register without a field-by-field guarantee. Errors in it pass into these figures.
