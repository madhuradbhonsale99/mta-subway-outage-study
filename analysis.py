"""
MTA Subway Elevator & Escalator Outage Study
Author: Madhura Bhonsale

Ranks subway stations by rider impact of elevator and escalator downtime,
using MTA open data (data.ny.gov):
  - Elevator and Escalator Availability (rc78-7x78), last 12 months
  - Elevator and Escalator Asset Inventory (94fv-bak7)
  - Subway Hourly Ridership, Beginning 2025 (5wq4-mkjj), last 12 months

Run from the repo root:  python analysis/analysis.py
"""
import pandas as pd, numpy as np

D = "data/"
machines = pd.read_csv(D + "machines.csv")      # one row per elevator/escalator, 12-month totals
stations = pd.read_csv(D + "stations.csv")      # station complex id, name, borough
riders   = pd.read_csv(D + "ridership.csv")     # 12-month entries per station complex
assets   = pd.read_csv(D + "asset_inventory.csv")

machines["type"] = machines["type"].map({"l": "Elevator", "s": "Escalator"})

# 1. Separate long-term shutdowns (out all year for rehab, zero breakdowns logged)
long_term = (machines.outages == 0) & (machines.hours_lost > 0)
print(f"Machines: {len(machines)} | long-term shutdowns: {long_term.sum()} "
      f"({machines[long_term].hours_lost.sum() / machines.hours_lost.sum():.0%} of downtime hours)")
active = machines[~long_term]

# 2. Station rider impact = hours down x riders per hour
s = (active.groupby("mrn")
     .agg(machines=("code", "count"), hours_lost=("hours_lost", "sum"),
          outages=("outages", "sum"), breakdowns=("unsched", "sum"),
          entrapments=("entrap", "sum"), total_hours=("total_hours", "sum"))
     .reset_index()
     .merge(stations, on="mrn").merge(riders, on="mrn"))
s["riders_per_hr"] = s.riders_12mo / 8760
s["rider_impact"] = s.hours_lost * s.riders_per_hr
s["uptime"] = 1 - s.hours_lost / s.total_hours
s = s.sort_values("rider_impact", ascending=False)
top10 = s.head(10)
print(f"Stations: {len(s)} | top 10 hold {top10.rider_impact.sum() / s.rider_impact.sum():.0%} "
      f"of rider impact but {top10.hours_lost.sum() / s.hours_lost.sum():.0%} of downtime hours")
print(top10[["station", "borough", "machines", "hours_lost", "uptime"]].to_string(index=False))

# 3. Breakdown concentration (breakdown = unscheduled outage)
b = machines.sort_values("unsched", ascending=False)
n10 = int(len(machines) * 0.10)
print(f"Breakdowns: {int(machines.unsched.sum()):,} | share of all outages that were unplanned: "
      f"{machines.unsched.sum() / machines.outages.sum():.0%} | "
      f"top {n10} machines (10%) cause {b.unsched.head(n10).sum() / b.unsched.sum():.0%}")

# 4. Machine age
x = active.merge(assets, on="code", how="left")
x["age"] = 2026 - x.install_year
x.loc[x.install_year < 1950, "age"] = np.nan          # placeholder install years
x["breakdowns_per_year"] = x.unsched / x.months * 12
x["age_band"] = pd.cut(x.age, [0, 10, 20, 100], labels=["<10 yrs", "10-20 yrs", "20+ yrs"], right=False)
age = (x.groupby(["type", "age_band"], observed=True)
       .agg(machines=("code", "count"), breakdowns_per_year=("breakdowns_per_year", "mean"),
            hours_lost=("hours_lost", "sum"), total_hours=("total_hours", "sum")))
age["breakdowns_per_year"] = age.breakdowns_per_year.round(0)
age["uptime"] = (1 - age.hours_lost / age.total_hours).round(3)
print(age[["machines", "breakdowns_per_year", "uptime"]])

s.to_csv("data/stations_ranked.csv", index=False)
