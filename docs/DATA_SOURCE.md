# Data source

Everything the dashboard reports starts here. This page records where the data came from, what
period it covers, how much of it there is, and what the licence allows.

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

## What is in this repository

The raw CSV, the cleaned CSV, the cleaning notebook, the SQL view, the Excel dashboard and the static page.

## What is not in this repository

Nothing: the whole dataset is small enough to live in the repository.

## Known limits of the source

- `Revenue_EUR` and `Estimated_Profit_EUR` are derived, so they are arithmetic, not reported figures.
- The file is modelled, so it says nothing about BMW's actual sales.
- `BEV_Share` carries 9 negative values in the raw file, which is impossible for a share; they are left as supplied and are not used in any headline figure.

*Source page checked 30 December 2026. If a line above says the source is not recorded, that is the honest
state of the repository: it is not a gap to fill with a guess.*
