# Cleaning and Validation Log

Run scripts/download_and_prepare.py. It generates data/processed/quality_report.json and quality_report.md with observed counts. Do not replace these with assumptions.

| Checklist | Required evidence |
|---|---|
| Source & scope | Source URL, licence, attribution, period, coverage and line-level record meaning |
| Meaning & types | Required columns, data types, currency, units and null meaning |
| Uniqueness & relationships | Exact duplicate rows; expected repeated invoice IDs; invoice/product/customer cardinalities |
| Validity & plausibility | Missing fields, invalid dates/numbers, cancellations, negative/zero quantities and prices |
| Outliers | Quantity and price quantiles; retain pending verification |
| Cleaning trail | Raw count, duplicate count, unusable rows, cleaned count and treatment |
| Fitness for question | Positive sales counts/value; customer-ID coverage and unattributed sales value |

Treatment: exact duplicates removed and counted; cancellations and negative quantities retained/flagged; missing CustomerID retained but excluded from customer attribution; blank descriptions/country retained as null; invalid date/quantity/price rows excluded from analytical output and counted; outliers retained pending verification.

After import, reconcile MongoDB document count to JSONL line count, IsPositiveSale count and total LineSalesGBP to the generated preparation report. Any mismatch must be investigated.