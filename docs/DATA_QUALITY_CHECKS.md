# Data quality checks

**Run of record:** a fresh run on 30 December 2026 against `Data/bmw_global_sales_2018_2025.csv` and `Data/clean_Data.csv`.

**Method:** pandas read of both files, then duplicate, missing, identity, range and coverage checks.

| # | Check | What it tests | Result |
|---:|---|---|---|
| 1 | Row count | rows in the raw file | 3,072 = 96 months x 4 regions x 8 models |
| 2 | Duplicate rows | exact duplicate rows | 0 |
| 3 | Missing cells | nulls anywhere in the file | 0 |
| 4 | Revenue identity | `Revenue_EUR` = `Units_Sold` x `Avg_Price_EUR` | holds in all rows, maximum difference 0.00 |
| 5 | Profit rule | `Estimated_Profit_EUR` / `Revenue_EUR` | exactly 0.15 in every row |
| 6 | Date coverage | months present | January 2018 to December 2025, no gaps |
| 7 | Impossible shares | `BEV_Share` below zero | 9 rows, left as supplied and excluded from headline figures |
| 8 | Category totals | revenue by body category, 2018 against 2025 | SUV 102.8 to 126.3 bn, Sedan 60.7 to 72.3, Hatchback 13.4 to 17.0 |

## What these checks mean

The two derived columns are checked as arithmetic rather than assumed, which is why the README can say plainly that profit is 15% of revenue by construction and not a finding.

## What is not checked

- No external source to reconcile against, because the data is modelled.
- The 9 negative `BEV_Share` values are documented but not corrected, since the correction would be a guess.
