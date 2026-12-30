# Runbook: from nothing to the dashboard

Every command below is written to run from a fresh clone on Windows, macOS or Linux. Where a step
needs the full dataset, it says so.

## 1. Prerequisites

- Python 3.10 or newer with pandas, numpy, openpyxl and jupyter.
- Microsoft SQL Server only for the view.

## 2. Get the code

```bash
git clone https://github.com/almdawyabrahym0-pixel/Data-analysis-for-the-BMW-brand.git
cd Data-analysis-for-the-BMW-brand
```

## 3. Python environment

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

## 4. Install dependencies

```bash
pip install pandas numpy openpyxl jupyter
```

## 5. Get the data

Nothing to download: `Data/bmw_global_sales_2018_2025.csv` ships with the repository.

## 6. Run the pipeline

```bash
jupyter notebook Scripts/Code_BMW.ipynb      # rewrites Data/clean_Data.csv
# then open the dashboard or rebuild the page from the cleaned file
```

## 7. Load the model (SQL Server, optional)

Create a database, import `Data/clean_Data.csv`, then run `Scripts/Query_BMW.sql` to create the `Global_Car_Sales_Analysis` view.

## 8. Rebuild the dashboard page

```bash
No build step: `index.html` is a static page with its aggregates embedded.
```

## 9. Open it

- Static page: open `index.html`, or the [published version](https://almdawyabrahym0-pixel.github.io/Data-analysis-for-the-BMW-brand/).
- Excel: open `Dashboard/Dashboard_BMW.xlsx` and use the slicers for year, model and category.

## Troubleshooting

- **The notebook cannot write `clean_Data.csv`.** Run it from the repository root so the relative path resolves.
- **Excel slicers show stale numbers.** Refresh the workbook's data connections after re-running the notebook.
