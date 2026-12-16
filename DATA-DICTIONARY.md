# Data dictionary

All money is in UAE dirhams (AED). "Size" is one of `studio`, `1br`, `2br`, `3br`. Rents are yearly unless a column
says month. Percentiles: linear interpolation. All tables are city-wide.

## data/city_rents.csv
| Column | Meaning |
|---|---|
| size | Home size from the register's label |
| contracts | Number of new one-home flat leases counted |
| p10_aed_year | 10th percentile of the yearly rent |
| p25_aed_year | Lower quarter (25th percentile) |
| median_aed_year | Middle (50th percentile) |
| p75_aed_year | Upper quarter (75th percentile) |
| p90_aed_year | 90th percentile |
| median_aed_month | Middle yearly rent ÷ 12 |
| period_start, period_end | Contract start dates counted, inclusive |

## data/city_rent_percentiles.csv
| Column | Meaning |
|---|---|
| size | Home size |
| percentile | 5 to 95 in steps of 5 |
| aed_year | Yearly rent at that percentile |

## data/pay_needed.csv
| Column | Meaning |
|---|---|
| size | Home size |
| share_of_pay | Share of monthly pay spent on rent (0.333 is one third) |
| monthly_pay_for_p25_aed | Monthly pay at which the lower-quarter rent equals that share |
| monthly_pay_for_median_aed | Same for the middle rent |
| monthly_pay_for_p75_aed | Same for the upper-quarter rent |

## data/pay_examples.csv
| Column | Meaning |
|---|---|
| monthly_pay_aed | A monthly pay |
| share_of_pay | 0.3, an example share, not a rule |
| rent_budget_aed_year | Pay × share × 12 |
| size | Home size |
| pct_new_leases_at_or_below | Percent of the counted leases with a yearly rent at or below the budget |

## data/sensitivity.csv
| Column | Meaning |
|---|---|
| variant | Short name of a way of selecting contracts |
| kind | `reasonable` (a fair alternative), `period` (half of the period), `other question` (renewals), `trap` (a known mistake) |
| description | The selection in words |
| size | Home size |
| contracts | Contracts counted |
| median_aed_year | Middle yearly rent |
| change_vs_base_pct | Difference from the published middle, in percent |

## data/by_year.csv
| Column | Meaning |
|---|---|
| period_start, period_end | A 12-month window of contract start dates |
| size | Home size |
| contracts | New one-home flat leases counted |
| p25_aed_year, median_aed_year, p75_aed_year | Lower quarter, middle, upper quarter |

## data/register_context.csv
| Column | Meaning |
|---|---|
| property_type | The register's residential property type |
| size | Size label for flats; `all` for other types |
| registration | `New` or `Renew` |
| contracts | Contracts starting in the period (other types: counted on their first line; types with fewer than 20 contracts left out) |
| homes_or_rooms | For flats, equal to contracts (one home each); for other types, the sum of the register's `no_of_prop`, the number of units or rooms the contracts cover |

## docs/data.json
The calculator's input: period, filters in words, for each size the count, quarters, middle, the range of the middle
under the reasonable tests, the percentiles 5 to 95, the labour-camp context, and two rules with their source repos
(housing fee 5%, online Ejari fee AED 177.75).
