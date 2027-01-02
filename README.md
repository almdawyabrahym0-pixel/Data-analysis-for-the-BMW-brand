<div align="center">
  <img src="assets/hero.svg" alt="BMW global sales analysis: 3,072 monthly rows from 2018 to 2025, 24.5 million units, 1,571 billion euros of revenue, and the electric share rising from 2.1 to 19.4 percent" width="100%" />
</div>

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.0%2B-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL_Server-T--SQL-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-dashboard-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)

![Rows](https://img.shields.io/badge/rows-3%2C072-3b82f6?style=for-the-badge)
![Units](https://img.shields.io/badge/units-24.5_m-3b82f6?style=for-the-badge)
![Revenue](https://img.shields.io/badge/revenue-EUR_1%2C571_bn-3b82f6?style=for-the-badge)
![BEV](https://img.shields.io/badge/BEV_share-2.1%25_to_19.4%25-3b82f6?style=for-the-badge)

</div>

<p align="center">
  Eight years of monthly sales for eight BMW models across four regions: 3,072 rows, 24.5 million units and
  EUR 1,571 billion of revenue. The file is <b>modelled</b>, built for this project rather than taken from BMW's
  accounts, so what follows is a demonstration of the analysis, not a statement about the company. Every number is
  computed from <code>Data/clean_Data.csv</code>.
</p>

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/Data-analysis-for-the-BMW-brand/"><b>Live dashboard</b></a>
  &nbsp;·&nbsp;
  <a href="docs/DATA_SOURCE.md">Data source</a>
  &nbsp;·&nbsp;
  <a href="docs/DATA_QUALITY_CHECKS.md">Data quality checks</a>
  &nbsp;·&nbsp;
  <a href="docs/RUNBOOK.md">Runbook</a>
  &nbsp;·&nbsp;
  <a href="docs/ARCHITECTURE.svg">Architecture</a>
</p>

## Contents

| | |
|---|---|
| [The numbers at a glance](#the-numbers-at-a-glance) | Eight years in one table |
| [What the data says](#what-the-data-says) | Eight findings, each with a chart |
| [The dashboard](#the-dashboard) | The live page and the Excel workbook |
| [How it works](#how-it-works) | Pipeline, files, quickstart |
| [Data quality](#data-quality) | What the checks found |
| [What this does not claim](#what-this-does-not-claim) | The modelled file and its limits |

## The numbers at a glance

| Metric | Value |
|---|---|
| Rows | **3,072** raw (11 fields), **3,072** cleaned (14 fields, with `Date`, `Category`, `Estimated_Profit_EUR`) |
| Period | January 2018 to December 2025, 96 months |
| Dimensions | 4 regions, 8 models, 3 body categories |
| Units | **24,515,445** |
| Revenue | **EUR 1,571.0 bn** (units x price, exactly) |
| Estimated profit | EUR 235.7 bn, which is **15.0% of revenue in every single row** |
| Average price per unit | EUR 64,083, and it moves by EUR 260 across the whole eight years |
| Units, 2018 to 2025 | 2.77 m to 3.36 m, **+21.6%** |
| Revenue, 2018 to 2025 | EUR 176.8 bn to EUR 215.6 bn, **+22.0%** |
| Mean BEV share | 2.1% in 2018 to **19.4%** in 2025 |
| Largest model by revenue | X7, EUR 286.4 bn, 18.2% of the total, at EUR 92k a unit |
| Largest category by revenue | SUV, **57.9%**, on 12.4 m of the 24.5 m units |
| Region spread | 25.57% China to 24.75% Europe, a spread of 0.8 points |

## What the data says

### 1. Eight years up, and almost all of it volume

<img src="assets/units-revenue-trend.png" alt="Units and revenue by year 2018 to 2025: units 2.77 to 3.36 million, revenue 177 to 216 billion euros" width="100%" />

Units go from 2.77 m in 2018 to 3.36 m in 2025, up 21.6%, and revenue from EUR 176.8 bn to EUR 215.6 bn, up 22.0%. The two lines move almost in lockstep because revenue in this file is units multiplied by price, exactly, with no residual. The whole growth story is more cars sold, not more money per car.

### 2. The average price never moves

<img src="assets/price-flat.png" alt="Mean price per unit by year: 63.8k to 64.0k euros, a range of 260 euros" width="100%" />

Mean price per unit sits between EUR 63,773 and EUR 64,003 across eight years: a range of EUR 260, or 0.4% of the price. In a real eight-year window that would be remarkable, and it is the clearest sign that the file was generated rather than collected. It also means every revenue movement in this repository is a volume movement.

### 3. The X7 earns a fifth of the money

<img src="assets/model-mix.png" alt="Revenue by model: X7 286 billion, iX 235, X5 213, i4 203, 5 Series 189, X3 176, 3 Series 144, MINI 125" width="100%" />

Volume is almost identical across the eight models: 2.97 m units for the MINI up to 3.14 m for the iX, a spread of 5%. Revenue is not: the X7 at EUR 92k a unit brings in EUR 286.4 bn, 18.2% of the total, while the MINI at EUR 42k brings in EUR 124.9 bn, 8.0%. In this file the model mix matters for revenue only through price.

### 4. SUVs are 58% of the revenue

<img src="assets/category-split.png" alt="Revenue share by body category: SUV 57.9 percent, Sedan 34.1 percent, Hatchback 8.0 percent" width="100%" />

The SUV group (X3, X5, X7, iX) carries 12.4 m of the 24.5 m units and 57.9% of the revenue. Sedans (3 Series, 5 Series, i4) are 34.1% and the hatchback (MINI) 8.0%. That is the ordinary shape of a premium car maker's mix, and it is the one place where unit share and revenue share diverge sharply.

### 5. Four regions, one market

<img src="assets/region-split.png" alt="Revenue share by region: China 25.57 percent, RestOfWorld 24.89, USA 24.78, Europe 24.75" width="100%" />

China 25.57%, rest of world 24.89%, USA 24.78%, Europe 24.75%. The spread between the best and worst region is 0.8 points of revenue, and the average price is within EUR 75 in every region. The region column carries almost no signal: it divides the same business four ways.

### 6. The electric share climbs, and so does the fuel index

<img src="assets/bev-share.png" alt="Mean BEV share by year rising from 2.1 to 19.4 percent, against the fuel price index rising from 1.00 to 1.36" width="100%" />

Mean BEV share rises every year, from 2.1% to 19.4%, without a single reversal. The fuel price index rises too, from 1.00 to 1.36, and the two correlate at 0.952 across the 3,072 rows. That is not a finding about fuel prices: two series that each rise every year will correlate at almost anything. It is the clearest trap in this dataset, so the page shows both lines and says so.

### 7. March, June and December carry the year

<img src="assets/seasonality.png" alt="Units by calendar month: March and June at 2.30 million, December 2.24, against January at 1.90 million" width="100%" />

Adding all eight years together, March and June are the peaks at 2.30 m units each, September is 2.20 m and December 2.24 m. January, August and October are the quiet months at 1.90 to 1.92 m. The peaks are 15 to 21% above the troughs, and the pattern repeats every year, which is what a month column with a seasonal term in the generator would produce.

### 8. Only one of the six moves with anything

<img src="assets/correlations.png" alt="Correlations: BEV share vs fuel index 0.952, units vs fuel 0.158, the rest between -0.03 and 0" width="100%" />

Against the two macro fields in the file, the correlations are: BEV share vs fuel index 0.952, units vs fuel index 0.158, price vs fuel index -0.001, price vs GDP growth -0.001, units vs GDP growth -0.015 and BEV share vs GDP growth -0.030. Five of the six are flat. The one that is not is the two-trending-lines artefact in finding 6.

### Also worth knowing

- **Profit is a fixed markup.** `Estimated_Profit_EUR` is 15.0% of revenue in every one of the 3,072 rows, to the last decimal. Any profit chart here would be the revenue chart with a different axis, so the dashboard shows revenue and says what the profit column is.
- **Revenue is units times price, exactly.** The maximum difference between `Units_Sold x Avg_Price_EUR` and `Revenue_EUR` across the file is zero. Nothing is reported independently.
- **`Premium_Share` is flat too.** 14.47% to 14.82% by year, a range of 0.35 points, so it explains nothing.
- **Nine rows carry a negative BEV share.** The minimum is -0.015, which is impossible for a share. They are left exactly as supplied, they are not used in any headline figure, and they are listed in the quality checks.
- **The monthly rows are per region and model.** 96 months x 4 regions x 8 models = 3,072, which is the whole file: no gaps, no duplicate keys.

## The dashboard

The static page at **[almdawyabrahym0-pixel.github.io/Data-analysis-for-the-BMW-brand](https://almdawyabrahym0-pixel.github.io/Data-analysis-for-the-BMW-brand/)** shows the year, region, model and category cuts with filters.

<p align="center">
  <img src="Dashboard/Screens/web_overview.png" alt="BMW dashboard, live page: units and revenue by year, revenue by region" width="49%" />
  <img src="Dashboard/Screens/web_detail.png" alt="BMW dashboard, live page: revenue by model and the electric share by year" width="49%" />
</p>

`Dashboard/Dashboard_BMW.xlsx` is the Excel workbook behind it, with the same views and slicers for region, model and year.

## How it works

<img src="docs/ARCHITECTURE.svg" alt="BMW analysis architecture: raw CSV, pandas cleaning notebook, cleaned CSV, SQL Server views, Excel dashboard and static page" width="100%" />

`Scripts/Code_BMW.ipynb` reads `Data/bmw_global_sales_2018_2025.csv`, adds `Date`, `Category` and `Estimated_Profit_EUR`, and writes `Data/clean_Data.csv`; `Scripts/Query_BMW.sql` builds the SQL Server views with the year, region, model and category aggregates; `Dashboard/Dashboard_BMW.xlsx` is the Excel dashboard; `index.html` is the static page.

```
.
├── Data/bmw_global_sales_2018_2025.csv   The raw file, 3,072 rows, 11 fields
├── Data/clean_Data.csv                   The cleaned file, 14 fields
├── Scripts/Code_BMW.ipynb                Cleaning and derived fields
├── Scripts/Query_BMW.sql                 SQL Server views and aggregates
├── Dashboard/Dashboard_BMW.xlsx          Excel dashboard with slicers
├── Dashboard/Screens/                    Screenshots of the workbook and the live page
├── index.html                            Static page for GitHub Pages
├── docs/                                 Source, quality checks, runbook, architecture
├── assets/                               The eight charts in this README
└── scripts/check_repo.py                 Re-checks the data and the documentation contract
```

### Quickstart

```bash
git clone https://github.com/almdawyabrahym0-pixel/Data-analysis-for-the-BMW-brand.git
cd Data-analysis-for-the-BMW-brand

pip install pandas jupyter sqlalchemy pyodbc
jupyter notebook Scripts/Code_BMW.ipynb    # writes Data/clean_Data.csv
```

Then open `index.html` in a browser, or run `python scripts/check_repo.py` to re-check the row counts, the nulls and the documentation contract in one command. The SQL Server load and the Excel rebuild are in [`docs/RUNBOOK.md`](docs/RUNBOOK.md).

### Stack

| Piece | Role |
|---|---|
| Python 3.11 + pandas | Cleaning, derived fields, the comparisons |
| Jupyter | The notebook that does it |
| SQL Server (T-SQL) | Views for the year, region, model and category aggregates |
| Excel | Dashboard with slicers |
| Plotly (in `index.html`) | The static page on GitHub Pages |
| matplotlib | The charts in this README |

## Data quality

Run of record: a fresh run on 30 December 2026 against both CSVs in `Data/`.

- **Row count**: 3,072 rows in each file, 96 months x 4 regions x 8 models.
- **Duplicate rows**: 0, and no duplicate month-region-model key.
- **Missing cells**: 0 in the raw file.
- **Arithmetic**: `Units_Sold x Avg_Price_EUR` equals `Revenue_EUR` in every row; `Estimated_Profit_EUR` equals 15% of revenue in every row.
- **Ranges**: units per row 2,379 to 15,914; price per row EUR 40,011 to EUR 93,994, and EUR 42k (MINI) to EUR 92k (X7) on model averages; BEV share -0.015 to 0.223.
- **Known bad values**: 9 rows with a negative BEV share, left as supplied and excluded from the headline figures.
- **Macro fields**: `GDP_Growth` and `Fuel_Price_Index` are set per region and month, the same for all eight models in that cell, so they carry 384 distinct values rather than 3,072, and they are used only in the correlation chart.

Every check, with its method and what it does not cover, is in [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md).

## What this does not claim

- **This is not BMW's business.** The file is modelled for the project: no publisher, no accounts, no market data behind it. Every number describes the file, and none of it should be read as BMW's sales, revenue or profit.
- **The smooth parts are the generator showing.** A price that moves 0.4% in eight years, four regions within 0.8 points of each other, eight models within 5% of each other on volume and a profit margin fixed at exactly 15% are not what a real sales file looks like. They are named here rather than dressed up as findings.
- **No causal claim.** The 0.952 correlation between BEV share and the fuel index is two rising series, not evidence that fuel prices drove electric sales.
- **No forecast.** The file stops at December 2025 and nothing here projects 2026.
- **The profit column is arithmetic.** 15% of revenue, by construction, so no claim about profitability, cost or margin quality.
- **No licence.** The repository ships no LICENSE file, so the data and the code carry no stated terms of reuse.

## Documentation

| File | What it holds |
|---|---|
| [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md) | The two files, their grain, and the provenance note |
| [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md) | Every check and its result |
| [`docs/RUNBOOK.md`](docs/RUNBOOK.md) | Setup, data, pipeline, SQL load and Excel rebuild |
| [`docs/ARCHITECTURE.svg`](docs/ARCHITECTURE.svg) | The pipeline, end to end |

## Credits

Built by **Ibrahim Al-Maadawi** (D.A. HEMA). Data: modelled for this project, 2018 to 2025. No licence file is included in this repository.
