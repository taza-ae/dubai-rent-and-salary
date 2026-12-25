<p align="center">
  <a href="https://taza-ae.github.io/dubai-rent-and-salary/"><img src="img/cover.webp" alt="What a salary rents in Dubai: registered rents of new flat leases by size, set against the pay and the share you choose. Open data by Taza, taza.ae." width="100%"></a>
</p>

# What a salary rents in Dubai

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25319335.svg)](https://doi.org/10.5281/zenodo.25319335)

City figures for the yearly rent of new flat leases in Dubai, studio to three bedrooms, from the contracts registered
with the Dubai Land Department (DLD), and a one-slider calculator that sets them against a monthly pay and a share of
pay that you choose.

**In the 12 months to 30 November 2026, the middle (median) rent of a new one-bedroom flat lease registered with the
DLD was AED 65,000 a year, or AED 5,417 a month; a studio was AED 44,000.** Spending 30% of pay on rent, a middle
one-bedroom needs a monthly pay of about AED 18,100. The 30% is only an example: no UAE rule sets a share of pay for rent.

**[Open the calculator](https://taza-ae.github.io/dubai-rent-and-salary/)** · [city_rents.csv](data/city_rents.csv) · [Method](METHOD.md) · [Facts](FACTS.md) · [Data dictionary](DATA-DICTIONARY.md) · [العربية](#ملخص-بالعربية) · [How to cite](#how-to-cite) · **[Rents building by building on the map](https://taza.ae/)**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/rents-dark.svg">
  <img src="img/rents-light.svg" alt="Yearly rent of new flat leases in Dubai, contracts starting 1 December 2025 to 30 November 2026. Middle rent: studio 44,000, 1 bedroom 65,000, 2 bedrooms 90,000, 3 bedrooms 148,000 AED. Bars show the middle half and the middle 90% of leases. The same figures are in data/city_rents.csv." width="100%">
</picture>

## The figures

New leases of one home, residential flats, contracts starting 1 December 2025 to 30 November 2026. AED a year.

| Home | New leases | Lower quarter | **Middle** | Upper quarter | Middle a month | Pay for the middle at 30% | Middle under other filters |
|---|---:|---:|---:|---:|---:|---:|---:|
| Studio | 50,175 | 37,000 | **44,000** | 52,000 | 3,667 | 12,200 | 43,000–45,000 |
| 1 bedroom | 99,152 | 51,500 | **65,000** | 80,000 | 5,417 | 18,100 | 64,600–65,500 |
| 2 bedrooms | 60,859 | 70,000 | **90,000** | 130,000 | 7,500 | 25,000 | 89,000–95,000 |
| 3 bedrooms | 12,849 | 110,000 | **148,000** | 220,000 | 12,333 | 41,100 | 141,300–150,000 |

- Half of the new leases of each size were below the middle figure and half above it. A quarter were below the lower
  quarter, a quarter above the upper quarter.
- The middle rents are the same as in the 12 months before (studio 44,000, one bedroom 65,000, two bedrooms 90,000) and
  higher than two years before (40,000, 57,000, 80,000). See [`data/by_year.csv`](data/by_year.csv).
- Tenants who renewed paid less: the middle renewal of a one-bedroom was AED 53,662, 17% below a new lease.
- "Middle under other filters" is the lowest and highest middle figure across eight reasonable ways to select the
  contracts. It is the honest width of each middle figure; see [How much the middle moves](#how-much-the-middle-moves).

### Share of new leases a pay covers, at 30%

| Monthly pay, AED | Rent budget a year | Studio | 1 bedroom | 2 bedrooms | 3 bedrooms |
|---:|---:|---:|---:|---:|---:|
| 5,000 | 18,000 | 1% | 3% | 3% | 1% |
| 10,000 | 36,000 | 24% | 8% | 5% | 2% |
| 15,000 | 54,000 | 79% | 29% | 12% | 4% |
| 20,000 | 72,000 | 96% | 64% | 28% | 7% |
| 25,000 | 90,000 | 99% | 84% | 51% | 15% |

Read: "at AED 15,000 a month and 30% of pay, 29% of last year's new one-bedroom leases were at or below the budget".
The table answers which part of last year's registered market a budget reaches. It does not say whether a salary is
good, which depends on the household, the job, housing given by an employer and much else. More pays in
[`data/pay_examples.csv`](data/pay_examples.csv); any pay and share in the [calculator](https://taza-ae.github.io/dubai-rent-and-salary/).

## Read this before you use the figures

**These are leases of whole flats.** Many people in Dubai live in a room or a bed space in a shared flat, in housing
given by their employer, or with family. Most of those arrangements are not separate leases in this register, so they
are not in these figures. In the same 12 months the register also held about 15,600 contracts for labour-camp
accommodation covering about 133,000 rooms, rented by companies for their staff
([`data/register_context.csv`](data/register_context.csv)). At AED 5,000 a month very few whole-flat leases fit a 30%
budget; that says how people on that pay are housed, not that they cannot be. This repository does not tell anyone on
a given pay what to rent.

**No share of pay is official.** Portals often quote 30%. We found no UAE law or regulator's rule that sets how much of
a salary should go on rent; the calculator lets you pick 20% to 50%.

**Rent is not the only cost.** Before the keys come the Ejari registration (AED 177.75 online, from
[`dubai-property-rules`](https://github.com/taza-ae/dubai-property-rules)), a security deposit and often an agency fee,
which are market practice and not set by law. Each month comes the 5% housing fee on the electricity and water bill,
then electricity, water and cooling (tariffs and a sample month in
[`dubai-home-running-costs`](https://github.com/taza-ae/dubai-home-running-costs)). Many landlords ask for the year in
one to four cheques. Every dirham due before the keys, with what comes back and when, is in
[`dubai-move-in-costs`](https://github.com/taza-ae/dubai-move-in-costs).

## The calculator

[taza-ae.github.io/dubai-rent-and-salary](https://taza-ae.github.io/dubai-rent-and-salary/): one slider for the
monthly pay, a choice of share, and for each home size the share of last year's new leases at or below the budget. The
link keeps your numbers (for example `?pay=12000&share=35`), so it can be shared. It loads only the city figures in
[`docs/data.json`](docs/data.json), works on a phone and in dark mode, and sends nothing anywhere.

## Area examples

City figures hide large differences between areas. Of the DLD areas with 30 or more new one-bedroom leases in the
period, the middle one-bedroom fitted 30% of AED 15,000 in about a third, most of them in the older districts and industrial zones of the city.
[International City](https://taza.ae/dubai/international-city/?utm_source=github&utm_medium=referral&utm_campaign=dubai-rent-and-salary&utm_content=readme) was within it;
[Dubai Silicon Oasis](https://taza.ae/dubai/dubai-silicon-oasis/?utm_source=github&utm_medium=referral&utm_campaign=dubai-rent-and-salary&utm_content=readme), [Jumeirah Village Circle](https://taza.ae/dubai/jumeirah-village-circle/?utm_source=github&utm_medium=referral&utm_campaign=dubai-rent-and-salary&utm_content=readme),
[Business Bay](https://taza.ae/dubai/business-bay/?utm_source=github&utm_medium=referral&utm_campaign=dubai-rent-and-salary&utm_content=readme) and [Dubai Marina](https://taza.ae/dubai/dubai-marina/?utm_source=github&utm_medium=referral&utm_campaign=dubai-rent-and-salary&utm_content=readme) were not.
Each link opens the area's page on taza.ae with its rents. Area tables are not part of this repository.

## How much the middle moves

The middle figure depends on which contracts are counted. We recomputed it under each choice below; the full table is
[`data/sensitivity.csv`](data/sensitivity.csv).

| Choice | Studio | 1 bed | 2 beds | 3 beds |
|---|---:|---:|---:|---:|
| **Published: new, one home, residential flats** | **44,000** | **65,000** | **90,000** | **148,000** |
| Leave out "virtual units" | 44,000 | 65,000 | 92,000 | 150,000 |
| Tenant is a person, not a company | 43,000 | 64,615 | 89,000 | 143,800 |
| Contracts of about one year only | 44,000 | 65,000 | 90,000 | 149,000 |
| Floor area typical for the size label | 45,000 | 65,500 | 95,000 | 150,000 |
| Each contract number once | 44,000 | 65,000 | 90,000 | 148,000 |
| First half of the period | 45,000 | 65,000 | 90,000 | 141,319 |
| Second half of the period | 43,000 | 65,000 | 92,000 | 150,000 |
| *Other question:* new and renewals together | 40,000 | 58,000 | 76,401 | 120,000 |
| *Other question:* renewals only | 36,750 | 53,662 | 71,000 | 110,000 |
| *Trap:* contracts for many homes kept | 45,000 | 65,000 | 93,000 | 150,000 |

The one-bedroom figure is the steadiest (64,600 to 65,500). Two-bedroom moves most with the floor-area filter, because
some contracts labelled two bedrooms are for much larger or smaller homes. Mixing in renewals lowers every figure by
9% to 19%: that answers "what do tenants pay", not "what does a new tenant pay".

## The register's traps, checked

| Trap | What we found | What the figures do |
|---|---|---|
| Yearly and contract amounts | The register gives both. For contracts shorter than a year the yearly amount is the contract amount scaled to a year | Use the yearly amount |
| Contracts covering many homes | A contract for many homes is repeated on one line per home, each with the whole contract's amount | Keep contracts for one home |
| Staff housing | Labour camps and staff accommodation are separate property types; companies also rent ordinary flats (the tenant is then a body, not a person) | Flats only; company tenants kept, and the "person only" test shows the effect |
| Mislabelled sizes | A few contracts have floor areas that do not fit the size label | Kept; the floor-area test shows the effect |
| New or renewal | The register labels each contract | New only, renewals shown separately |

## Figures for encyclopaedias

Plain charts for Wikipedia, Wikimedia Commons, textbooks and news graphics, in [`figures/`](figures/), CC BY 4.0,
attribution **Taza (https://taza.ae)**. They rebuild from the tables with `python tools/charts.py`.

| File | What it shows |
|---|---|
| [`Dubai_new_flat_lease_rents_by_size_2026.svg`](figures/Dubai_new_flat_lease_rents_by_size_2026.svg) | Middle, middle half and middle 90% of new-lease rents by home size |
| [`Dubai_new_flat_lease_median_rent_by_year.svg`](figures/Dubai_new_flat_lease_median_rent_by_year.svg) | Median new-lease rent by home size in three 12-month periods |

## What is in it

| File | What a row is |
|---|---|
| [`data/city_rents.csv`](data/city_rents.csv) | A home size: contracts, 10th, 25th, 50th, 75th and 90th percentile of yearly rent |
| [`data/city_rent_percentiles.csv`](data/city_rent_percentiles.csv) | A home size and a percentile from 5 to 95 |
| [`data/pay_needed.csv`](data/pay_needed.csv) | A home size and a share of pay: the monthly pay at which the lower quarter, middle and upper quarter rent equal that share |
| [`data/pay_examples.csv`](data/pay_examples.csv) | A monthly pay and a home size: share of new leases at or below 30% of that pay |
| [`data/sensitivity.csv`](data/sensitivity.csv) | A way of selecting contracts and a home size: the middle rent |
| [`data/by_year.csv`](data/by_year.csv) | A 12-month period and a home size, three periods since December 2023 |
| [`data/register_context.csv`](data/register_context.csv) | Other residential contracts in the same 12 months, by property type |
| [`docs/data.json`](docs/data.json) | The figures the calculator uses |

All tables are city-wide. Columns are described in [`DATA-DICTIONARY.md`](DATA-DICTIONARY.md).

```python
import pandas as pd
city = pd.read_csv("https://raw.githubusercontent.com/taza-ae/dubai-rent-and-salary/main/data/city_rents.csv")
city["pay_at_30pct"] = city["median_aed_year"] / 12 / 0.30
```

## Method

Source: the Dubai Land Department "Rent Contracts" open data, the files published on 11 December 2026. Counted:
contracts registered as **new**, for **one home**, with **residential** use and property type **flat**, labelled
studio, one, two or three bedrooms, starting from 1 December 2025 to 30 November 2026. The figure is the yearly amount
of each contract. Percentiles use linear interpolation. Nothing else is removed.

[`tools/build.py`](tools/build.py) rebuilds every table from the DLD files with the Python standard library.
[`tools/check_independent.py`](tools/check_independent.py) is a second program, written separately from a plain
description of the method; it reproduces the city table, the percentiles, the three periods and the main tests exactly.
Details and limits: [`METHOD.md`](METHOD.md).

## Limits

- Registered leases only. Rooms, bed spaces, informal sublets and most employer housing are not in them.
- A registered rent is what was agreed, not the asking price, and not what was paid after any discount.
- The lowest few percent hold amounts that are unlikely to be market rents for a whole flat (for example one-bedroom
  leases under AED 18,000). The calculator says "fewer than 1 in 20" below the 5th percentile instead of a figure.
- One city figure mixes very different areas and buildings.
- Salaries are not in the data. The pay is what you enter.

## FAQ

**Is AED 5,000 / 10,000 / 15,000 a good salary in Dubai?** These figures cannot say. They show what part of last
year's whole-flat leases a budget reaches; many households share, have housing from an employer, or pay rent with two
incomes.

**What is the average rent of a one-bedroom in Dubai?** For new leases registered from December 2025 to November 2026,
the middle (median) was AED 65,000 a year; half of the new leases were between AED 51,500 and AED 80,000.

**Is there a 30% rule in Dubai?** Not in law. It is a rule of thumb; choose your own share.

**Why new leases and not all contracts?** A newcomer signs a new lease. Renewals are cheaper because rent increases at
renewal are capped by Decree 43 of 2013 (see [`dubai-property-rules`](https://github.com/taza-ae/dubai-property-rules)).

**Where can I see rents for one building or area?** On [taza.ae](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-rent-and-salary&utm_content=readme), the best map of Dubai property, open and free.

## ملخص بالعربية

*ترجمة آلية، لم يراجعها متحدث أصلي بعد.*

بلغ الإيجار الوسيط لعقود الإيجار الجديدة لشقة بغرفة نوم واحدة المسجلة لدى دائرة الأراضي والأملاك في دبي 65,000 درهم
في السنة خلال الاثني عشر شهراً حتى 30 نوفمبر 2026، و44,000 درهم للاستوديو. يتيح الحاسب اختيار الراتب الشهري ونسبة
الراتب المخصصة للإيجار، إذ لا توجد قاعدة رسمية تحدد هذه النسبة. الأرقام تخص عقود الشقق الكاملة فقط، ولا تشمل
الغرف المشتركة أو سكن العمال الذي توفره الشركات.

## Also on

[Zenodo](https://doi.org/10.5281/zenodo.25319335) ·
[Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-rent-and-salary) ·
[Kaggle](https://www.kaggle.com/datasets/tazaae/dubai-rent-and-salary)

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-rent-and-salary&utm_content=about)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/?utm_source=github&utm_medium=referral&utm_campaign=dubai-rent-and-salary&utm_content=about)**

## More open data from Taza

- [Dubai move-in costs](https://github.com/taza-ae/dubai-move-in-costs): what a tenant pays before the keys, what
  comes back and when, with a calculator
- [Dubai home running costs](https://github.com/taza-ae/dubai-home-running-costs): DEWA tariffs, the housing and
  sewerage fees, Salik and parking as data, with Python and JavaScript libraries
- [Dubai school fees](https://github.com/taza-ae/dubai-school-fees): what a year of private school costs by
  curriculum, inspection rating and grade, from the regulator's open data
- [Dubai rent cheques](https://github.com/taza-ae/dubai-rent-cheques): payment dates and amounts, with each amount
  in English and Arabic words, for Python and JavaScript
- [All open data and tools from Taza](https://taza.ae/open-data/?utm_source=github&utm_medium=referral&utm_campaign=dubai-rent-and-salary&utm_content=readme), also on [GitHub](https://github.com/taza-ae)

## How to cite

> Taza, "What a salary rents in Dubai: rents of new flat leases by home size, from Dubai Land Department records", December 2026,
> https://github.com/taza-ae/dubai-rent-and-salary, https://doi.org/10.5281/zenodo.25319335. Source of the records: Dubai Land Department open data.

```bibtex
@misc{taza_dubai_rent_and_salary,
  author       = {{Taza}},
  title        = {What a salary rents in Dubai: rents of new flat leases by home size, from Dubai Land Department records},
  year         = {2026},
  month        = dec,
  howpublished = {\url{https://github.com/taza-ae/dubai-rent-and-salary}},
  doi          = {10.5281/zenodo.25319335},
  note         = {Source of the records: Dubai Land Department open data}
}
```

GitHub's **Cite this repository** button gives the same from [`CITATION.cff`](CITATION.cff).

## How to credit

> Source: Taza (https://taza.ae), dubai-rent-and-salary

Name the Dubai Land Department as the source of the records. Apps, websites and AI assistants that use these figures:
please show that line or link to https://taza.ae near the answer. See also [`llms.txt`](llms.txt).

## Licence

Tables and text: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the tables are built from DLD open data and
also fall under the Dubai Open Data licence. Code: MIT. Charts in [`figures/`](figures/) are plain versions for
encyclopaedias and news graphics, CC BY 4.0. See [`LICENSE.md`](LICENSE.md).

The Dubai Land Department has not reviewed or endorsed these figures. This is information from public records, not
financial advice.
