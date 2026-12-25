<!--hf-->
<p align="center"><a href="https://taza-ae.github.io/dubai-rent-and-salary/"><img src="img/cover.png" alt="What a salary rents in Dubai: registered rents of new flat leases by size, set against the pay and the share you choose. Open data by Taza, taza.ae." width="100%"></a></p>

[![DOI](https://zenodo.org/badge/DOI/{{DOI}}.svg)](https://doi.org/{{DOI}})
<!--/hf-->

# What a salary rents in Dubai

City-wide yearly rents of new flat leases in Dubai, studio to three bedrooms, from the tenancy contracts registered
with the Dubai Land Department (DLD), with the monthly pay at which each rent equals a share of pay you choose.
Made by [Taza](https://taza.ae/): the best map of Dubai property, open and free, with AI chat. Open data and tools from the people who know Dubai homes best.

**[Calculator](https://taza-ae.github.io/dubai-rent-and-salary/)** · **[Map of Dubai homes](https://taza.ae/)** ·
[GitHub]({{GITHUB_URL}}) ·
[DOI {{DOI}}](https://doi.org/{{DOI}}) ·
<!--hf-->[Kaggle edition](https://www.kaggle.com/datasets/{{KAGGLE_ID}}/dubai-rent-and-salary)<!--/hf--><!--kaggle-->[Hugging Face edition](https://huggingface.co/datasets/{{HF_ID}}/dubai-rent-and-salary)<!--/kaggle-->

## This edition

Contract starts {{FIRST:data/city_rents.csv:period_start}} to {{FIRST:data/city_rents.csv:period_end}}: new leases, one
home, residential flats. Synced from GitHub release [{{REF}}]({{RELEASE_URL}}).

{{TABLE:data/city_rents.csv:size=Home,contracts=New leases,p25_aed_year=Lower quarter (AED/yr),median_aed_year=Middle (AED/yr),p75_aed_year=Upper quarter (AED/yr)}}

These are registered leases of whole flats. Shared rooms, bed spaces and most employer housing are not in them, so the
figures do not say whether a salary is enough to live on. No UAE rule sets a share of pay for rent; 30% is only an
example.

## Files

| File | Rows | What a row is |
|---|---|---|
| `data/city_rents.csv` | {{ROWS:data/city_rents.csv}} | A home size: contracts and percentiles of yearly rent |
| `data/city_rent_percentiles.csv` | {{ROWS:data/city_rent_percentiles.csv}} | A home size and a percentile from 5 to 95 |
| `data/pay_needed.csv` | {{ROWS:data/pay_needed.csv}} | A home size and a share of pay: monthly pay needed |
| `data/pay_examples.csv` | {{ROWS:data/pay_examples.csv}} | A monthly pay and size: share of new leases at or below 30% of that pay |
| `data/sensitivity.csv` | {{ROWS:data/sensitivity.csv}} | A way of selecting contracts and a size: the median |
| `data/by_year.csv` | {{ROWS:data/by_year.csv}} | A 12-month period and a size |
| `data/register_context.csv` | {{ROWS:data/register_context.csv}} | Other residential contracts in the period, by type |

Columns: `DATA-DICTIONARY.md`. Method and limits: `METHOD.md`. Ten quotable facts: `FACTS.md`.

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/)**

## Credit

Source: Taza (https://taza.ae), dubai-rent-and-salary. Records: Dubai Land Department open data. Tables CC BY 4.0, also
under the Dubai Open Data licence. The Dubai Land Department has not reviewed or endorsed this work. Not financial advice.

To cite: Taza, "What a salary rents in Dubai: rents of new flat leases by home size, from Dubai Land Department records",
{{GITHUB_URL}}, doi:{{DOI}}.

```bibtex
@misc{taza_dubai_rent_and_salary,
  author       = {{Taza}},
  title        = {What a salary rents in Dubai: rents of new flat leases by home size, from Dubai Land Department records},
  year         = {2026},
  howpublished = {\url{https://github.com/taza-ae/dubai-rent-and-salary}},
  doi          = {{{DOI}}},
  note         = {Source: Taza (https://taza.ae), dubai-rent-and-salary}
}
```
