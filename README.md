<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&duration=2600&pause=900&color=E11D48&center=true&vCenter=true&width=760&height=44&lines=BMW+Global+Sales+2018-2025" alt="BMW Global Sales 2018-2025" />
</p>

<p align="center">
  BMW global sales from 2018 to 2025: 3,072 monthly records across four regions, eight models and three body types, cleaned and analysed for model and regional trends.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-121828?style=for-the-badge&logo=python&logoColor=e11d48" alt="Python" />
  <img src="https://img.shields.io/badge/SQL_Server-121828?style=for-the-badge&logo=microsoftsqlserver&logoColor=e11d48" alt="SQL Server" />
  <img src="https://img.shields.io/badge/Excel-121828?style=for-the-badge&logo=microsoftexcel&logoColor=e11d48" alt="Excel" />
  <a href="https://almdawyabrahym0-pixel.github.io/Data-analysis-for-the-BMW-brand/"><img src="https://img.shields.io/badge/Live_dashboard-e11d48?style=for-the-badge&logo=githubpages&logoColor=white" alt="Live dashboard" /></a>
</p>

## The business problem

- **Which models sell, and which earn.** The iX leads on volume with 3,136,912 units, then the i4 (3,125,687) and X7 (3,112,074), and the X7 brings in the most revenue of any model at 286.4 billion EUR.
- **How revenue has moved since 2018.** From 176.8 billion EUR in 2018 to 215.6 billion EUR in 2025, with 2019 the only down year at 176.6 billion.
- **Which segment is growing.** SUVs go from 102.8 to 126.3 billion EUR over the period, sedans from 60.7 to 72.3, hatchbacks from 13.4 to 17.0.
- **Where the volume sits.** Sales split across Europe, China, USA and the rest of the world, filterable by model and body type.

## Data source, date and licence

| | |
|---|---|
| Dataset | BMW global sales, monthly, 2018-2025 |
| Publisher | Modelled data built for this project, not BMW's published accounts |
| Link | None: the file is generated for the project |
| Licence | No licence file in the repository |
| Period | January 2018 to December 2025, 96 months |
| Size | 3,072 rows, 11 raw columns; the cleaned file adds Date, Category and Estimated_Profit_EUR |
| Grain | One row per month, region and model |
| Provenance status | Recorded in the README: the file is modelled, and the project demonstrates method, not BMW's results |

**Dimensions in the file:** 4 regions (China, Europe, USA, RestOfWorld), 8 models and 3 body categories (SUV, Sedan, Hatchback).

The full record, including what is and is not in the repository, is in [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md).

## Structure and how to run

<p align="center">
  <img src="docs/ARCHITECTURE.svg" alt="BMW sales architecture: modelled CSV, pandas cleaning notebook, clean data with derived fields, SQL Server view, Excel dashboard and static page" width="100%" />
</p>

The raw export is cleaned once into `Data/clean_Data.csv`, which adds the date, the body category and the profit estimate; the SQL view, the Excel dashboard and the web page all read that cleaned file, so the same row set produces every number on screen.
`Scripts/Code_BMW.ipynb` cleans `Data/bmw_global_sales_2018_2025.csv` in pandas and writes `Data/clean_Data.csv`; `Scripts/Query_BMW.sql` creates the `Global_Car_Sales_Analysis` view in SQL Server for the revenue and segment KPIs; `Dashboard/Dashboard_BMW.xlsx` is the interactive Excel dashboard with slicers for year, model and category; `index.html` renders the web version.

```bash
pip install pandas numpy openpyxl jupyter
jupyter notebook Scripts/Code_BMW.ipynb
```

The full walkthrough, including the data step and any SQL load, is in [`docs/RUNBOOK.md`](docs/RUNBOOK.md).

## Data quality tests

Run of record: a fresh run on 30 December 2026 against `Data/bmw_global_sales_2018_2025.csv` and `Data/clean_Data.csv`.

- **Row count** - rows in the raw file: 3,072 = 96 months x 4 regions x 8 models
- **Duplicate rows** - exact duplicate rows: 0
- **Missing cells** - nulls anywhere in the file: 0
- **Revenue identity** - `Revenue_EUR` = `Units_Sold` x `Avg_Price_EUR`: holds in all rows, maximum difference 0.00
- **Profit rule** - `Estimated_Profit_EUR` / `Revenue_EUR`: exactly 0.15 in every row
- **Date coverage** - months present: January 2018 to December 2025, no gaps
- **Impossible shares** - `BEV_Share` below zero: 9 rows, left as supplied and excluded from headline figures
- **Category totals** - revenue by body category, 2018 against 2025: SUV 102.8 to 126.3 bn, Sedan 60.7 to 72.3, Hatchback 13.4 to 17.0

Every check, with the method and what it does not cover, is in [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md).

## Results and limits

`Data/bmw_global_sales_2018_2025.csv` is a modelled sales dataset, not BMW's published accounts: 3,072 rows covering 96 months from January 2018 to December 2025 across four regions and eight models, with no missing values. `Revenue_EUR` equals `Units_Sold` × `Avg_Price_EUR` in every row, and `Estimated_Profit_EUR` is exactly 15% of revenue, so both are derived columns rather than reported figures. The project demonstrates the method end to end - the cleaning, the SQL model, the dashboard and the decision it supports - and should not be read as a statement about BMW's actual results.



## Dashboard

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/Data-analysis-for-the-BMW-brand/"><img src="Dashboard/Screens/web_overview.png" alt="BMW dashboard, live page: revenue and units by year, average selling price, revenue by region" width="100%" /></a>
</p>
<p align="center">
  <img src="Dashboard/Screens/web_detail.png" alt="BMW dashboard, live page: body type mix over time and revenue by model" width="100%" />
</p>
<p align="center"><sub>Screenshots captured from the live page on 30 December 2026, 2400 px wide.</sub></p>

## Reproducing the results

```bash
pip install pandas numpy openpyxl jupyter
jupyter notebook Scripts/Code_BMW.ipynb
```

The full walkthrough, including the data step and the SQL Server load, is in
[`docs/RUNBOOK.md`](docs/RUNBOOK.md).

## Documentation

- [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md) - where the data comes from, its period, size and licence.
- [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md) - every check run against the files, with its result.
- [`docs/RUNBOOK.md`](docs/RUNBOOK.md) - setup, data, pipeline, SQL load and dashboard rebuild.

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/Data-analysis-for-the-BMW-brand/"><img src="Dashboard/Screens/Dashboard_overview.png" alt="BMW global sales dashboard: revenue and units by year" width="100%" /></a>
</p>

- [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md) - where the data comes from, its period, size and licence.
- [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md) - every check run against the files, with its result.
- [`docs/RUNBOOK.md`](docs/RUNBOOK.md) - setup, data, pipeline, SQL load and dashboard rebuild.
- [`docs/ARCHITECTURE.svg`](docs/ARCHITECTURE.svg) - the pipeline diagram used above.

Run `python scripts/check_repo.py` to re-check the data and the documentation contract; the same script is
ready as a GitHub Actions job in `scripts/ci/checks.yml`.

<p align="center">
  <a href="https://github.com/almdawyabrahym0-pixel/Data-analysis-for-the-BMW-brand"><img src="https://img.shields.io/badge/Repository-121828?style=for-the-badge&logo=github&logoColor=white" alt="Repository" /></a>
  <a href="https://almdawyabrahym0-pixel.github.io/Data-analysis-for-the-BMW-brand/"><img src="https://img.shields.io/badge/Live_dashboard-e11d48?style=for-the-badge&logo=githubpages&logoColor=white" alt="Live dashboard" /></a>
  <a href="https://almdawyabrahym0-pixel.github.io/Portfolio/"><img src="https://img.shields.io/badge/Portfolio-0a0d14?style=for-the-badge&logo=googlechrome&logoColor=e11d48" alt="Portfolio" /></a>
</p>
