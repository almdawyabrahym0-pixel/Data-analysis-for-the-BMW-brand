#!/usr/bin/env python3
"""Repository checks: fail loudly when the data or the documentation drifts."""
import csv, hashlib, json, os, re, sys

FAILS = []
def check(name, condition, detail=""):
    if condition:
        print(f"ok   {name}")
    else:
        FAILS.append(f"{name}: {detail}")
        print(f"FAIL {name}: {detail}")

def rows(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        return list(csv.DictReader(f))

def header(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        return next(csv.reader(f))


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def p(*a): return os.path.join(ROOT, *a)

raw = rows(p("Data", "bmw_global_sales_2018_2025.csv"))
check("3,072 raw rows", len(raw) == 3072, str(len(raw)))
check("11 raw columns", len(raw[0]) == 11, str(len(raw[0])))
check("no missing cells", all(v != "" for r in raw for v in r.values()))
bad = [r for r in raw if abs(float(r["Revenue_EUR"]) - float(r["Units_Sold"]) * float(r["Avg_Price_EUR"])) > 0.01]
check("revenue = units x price", not bad, f"{len(bad)} rows differ")
clean = rows(p("Data", "clean_Data.csv"))
check("clean file has 14 columns", len(clean[0]) == 14, str(len(clean[0])))
ratios = {round(float(r["Estimated_Profit_EUR"]) / float(r["Revenue_EUR"]), 6) for r in clean if float(r["Revenue_EUR"])}
check("profit is 15% of revenue", ratios == {0.15}, str(sorted(ratios)[:3]))
years = sorted({r["Year"] for r in raw})
check("eight years", years == [str(y) for y in range(2018, 2026)], str(years))
for doc in ("docs/DATA_SOURCE.md", "docs/DATA_QUALITY_CHECKS.md", "docs/RUNBOOK.md", "docs/ARCHITECTURE.svg"):
    check(f"doc {doc}", os.path.exists(p(doc)))
sys.exit(1 if FAILS else 0)
