# Which NYC subway stations should get elevator and escalator repairs first?

An independent analysis of public MTA data that ranks subway stations by how many **riders** are affected when elevators and escalators break down, not just by how many hours machines are out of service.

**[View the interactive dashboard](https://madhuradbhonsale99.github.io/mta-subway-outage-study/)** · [PDF report](MTA_Subway_Repair_Priorities_Report.pdf)

![Dashboard overview](images/overview.png)

## Key findings

| | Finding |
|---|---|
| **64%** | of rider impact sits in just 10 stations, which hold only 34% of downtime hours |
| **35%** | of all 21,870 breakdowns came from the worst 10% of machines (about 70 of 698) |
| **1.8x** | escalators over 20 years old break down about 1.8 times as often as those under 10 (uptime 93.8% vs 97.3%) |
| **59%** | of all outages in the last 12 months were unplanned |

Elevator age showed no clear effect on breakdowns. Systemwide uptime has recovered since 2019, when escalators fell to 88.8%.

![Findings](images/findings.png)

## Approach

1. **Data.** Three public MTA datasets from [data.ny.gov](https://data.ny.gov), November 2025 to October 2026:
   - [Elevator and Escalator Availability](https://data.ny.gov/d/rc78-7x78) (monthly uptime and outages per machine)
   - [Elevator and Escalator Asset Inventory](https://data.ny.gov/d/94fv-bak7) (install year, ADA, location)
   - [Subway Hourly Ridership, Beginning 2025](https://data.ny.gov/d/5wq4-mkjj) (entries per station complex)
2. **Join.** Machines matched to stations on station complex ID. All 152 station complexes matched.
3. **Rider impact.** `hours down × (12-month station entries ÷ 8,760)`, an estimate of how many riders entered a station while a machine was out.
4. **Clean-up.** 73 machines that were out all year with no recorded breakdowns (long-term rehab, about 31% of downtime hours) are excluded from the ranking so they do not drown out repair priorities.
5. **Analysis.** Station ranking, breakdown concentration (Pareto), machine age bands, and monthly uptime trends from 2015 to 2026.

## Recommendations

1. Send repair crews and overtime by rider impact, starting with the top 10 stations.
2. Review the 70 or so machines behind 35% of breakdowns for root causes of repeat failures.
3. Plan overhauls for escalators over 20 years old.

## Repository contents

```
index.html                         Interactive dashboard (single file, no install needed)
MTA_Subway_Repair_Priorities_Report.pdf
analysis/analysis.py               Reproduces the headline numbers
data/machines.csv                  12-month outage totals per machine
data/stations.csv                  Station complex names and boroughs
data/ridership.csv                 12-month entries per station complex
data/asset_inventory.csv           Install year and attributes per machine
data/monthly_availability.csv      Systemwide monthly uptime, 2015 to 2026
```

Run the analysis:

```bash
pip install pandas numpy
python analysis/analysis.py
```

## Limits

Rider impact assumes riders are spread evenly across the day and counts everyone entering a station, not only riders who need a specific elevator or escalator. This is an independent analysis using public data and is not an MTA product.

## Tools

Python (pandas, NumPy), Socrata Open Data API, HTML/CSS/JavaScript (interactive dashboard)

---

**Madhura Bhonsale** · MS Business Analytics, UMass Amherst · [Portfolio](https://madhurab.us) · [LinkedIn](https://www.linkedin.com/in/madhura-bhonsale-4899171b3/)
