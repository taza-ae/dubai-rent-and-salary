# %% [markdown]
# # Dubai rents and pay: starter notebook
#
# Yearly rents of new flat leases in Dubai by home size, from Dubai Land Department records, and the monthly pay at
# which each equals a share of pay you choose. Made by [Taza](https://taza.ae/).
#
# GitHub: [taza-ae/dubai-rent-and-salary](https://github.com/taza-ae/dubai-rent-and-salary) ·
# Calculator: [taza-ae.github.io/dubai-rent-and-salary](https://taza-ae.github.io/dubai-rent-and-salary/)
#
# *Registered whole-flat leases only: shared rooms and employer housing are not in them. Not financial advice.*

# %%
import glob

import matplotlib.pyplot as plt
import pandas as pd

RAW = "https://raw.githubusercontent.com/taza-ae/dubai-rent-and-salary/v1.0.0/data/"


def find(name):
    hits = glob.glob(f"/kaggle/input/**/{name}", recursive=True)
    return hits[0] if hits else RAW + name


city = pd.read_csv(find("city_rents.csv"))
city

# %% [markdown]
# ## Pay needed at a share you choose

# %%
share = 0.30  # an example, not a rule
city.assign(pay_needed_month=(city.median_aed_year / 12 / share).round(-2))[["size", "median_aed_year", "pay_needed_month"]]

# %% [markdown]
# ## What part of last year's new leases a pay covers

# %%
pct = pd.read_csv(find("city_rent_percentiles.csv"))
fig, ax = plt.subplots(figsize=(8, 4))
for s, g in pct.groupby("size", sort=False):
    ax.plot(g.aed_year / 12 / share, g.percentile, label=s)
ax.set_xlabel(f"Monthly pay, AED (rent = {share:.0%} of pay)")
ax.set_ylabel("% of new leases at or below")
ax.legend()
ax.set_title("Source: Taza (https://taza.ae), dubai-rent-and-salary")
plt.show()
