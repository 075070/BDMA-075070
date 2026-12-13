# Final Execution and Evidence Guide

This guide covers the remaining local verification. The repository already contains the source, cleaning scripts, MongoDB query files, result interpretation and dashboard code. The live database and browser run on the student's computer, so genuine screenshots must be captured there; no screenshot should be fabricated.

## 1. Prerequisites

- Python 3.10 or newer
- MongoDB Community Server running locally, or a MongoDB Atlas connection string
- MongoDB Compass (for visual verification)
- mongosh (optional; the Python analysis script executes the same aggregation logic)
- A terminal opened at the repository root

## 2. Install Python packages

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r "assignment 2/requirements.txt"
```

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r "assignment 2/requirements.txt"
```

## 3. Prepare the source data

From the repository root:

```bash
python "assignment 2/scripts/download_and_prepare.py"
```

This downloads the official UCI workbook if it is not already present, removes exact duplicates, preserves flagged returns/cancellations and writes:
- `assignment 2/data/processed/online_retail_clean.jsonl`
- `assignment 2/data/processed/quality_report.json`
- `assignment 2/data/processed/quality_report.md`

Compare the generated quality report with `outputs/quality_report.md`. If any counts differ, investigate and update the written report rather than hiding the discrepancy.

## 4. Connect and import into MongoDB

Local MongoDB default:

macOS / Linux:
```bash
export MONGODB_URI="mongodb://localhost:27017"
python "assignment 2/scripts/import_to_mongodb.py"
```

Windows PowerShell:
```powershell
$env:MONGODB_URI="mongodb://localhost:27017"
python "assignment 2/scripts/import_to_mongodb.py"
```

For Atlas, set MONGODB_URI to your Atlas connection string privately in your terminal. Do not paste credentials into GitHub or screenshots. The import script drops and recreates only `OnlineRetailDB.online_retail_clean`; do not point it at a collection containing unrelated data.

Expected import count from the documented cleaning rules: 536,641. If the generated count differs, stop and reconcile it before proceeding.

## 5. Execute MongoDB analysis

```bash
python "assignment 2/scripts/run_analysis.py"
```

The script pings MongoDB, executes the aggregation pipelines and writes:
`assignment 2/outputs/mongodb_execution_outputs.md`

This file is deliberately separate from `outputs/results.md`, which contains the written business interpretation. Check the returned total against the cleaned source and the positive-sales reconciliation. Compare the query results with the documented workbook-derived results and investigate any mismatch.

MongoDB 5.0+ is required for the product concentration pipeline using `$setWindowFields`.

## 6. Run and verify the integrated dashboard

```bash
streamlit run "assignment 2/dashboard/dashboard.py"
```

The dashboard should show:
- Product performance: top item codes, sales value, units and invoice reach
- Customer behaviour: one-time/repeat customer counts and sales value
- Customer attribution: share of sales with and without CustomerID
- Monthly positive sales trend

The dashboard is part of Assignment 2 and supports the two business problems; it is not a third assignment.

## 7. Capture genuine screenshots

Save screenshots under `assignment 2/evidence/` with these names:

1. `01_mongodb_collection.png` — Compass showing OnlineRetailDB, online_retail_clean and document count.
2. `02_business_problem_1_query.png` — Compass Aggregations tab or mongosh showing the product-performance pipeline and returned rows.
3. `03_business_problem_2_query.png` — customer segment pipeline and returned rows.
4. `04_dashboard_product_performance.png` — dashboard showing product analysis.
5. `05_dashboard_customer_behaviour.png` — dashboard showing customer analysis and attribution coverage.

Screenshots must show actual local execution. Do not edit numbers into screenshots. Hide connection strings, usernames, passwords and other secrets.

## 8. Final reconciliation checklist

- [ ] Generated cleaned record count agrees with the cleaning log.
- [ ] MongoDB collection count agrees with the JSONL line count.
- [ ] Positive sales line count and GBP total reconcile.
- [ ] Product contribution denominator is total positive sales value.
- [ ] Customer segment denominator includes only identified customers; missing-ID sales are reported separately.
- [ ] Dashboard loads the same prepared JSONL dataset and uses the same positive-sales definition.
- [ ] Actual screenshots are saved in evidence/.
- [ ] No credentials or raw secrets are committed.
