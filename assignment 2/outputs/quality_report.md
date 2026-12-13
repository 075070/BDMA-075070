# Dataset Quality Report — Actual Uploaded Workbook

**Source file:** UCI ZIP → Online Retail.xlsx  
**Raw rows:** 541,909 | **Rows after exact-duplicate removal:** 536,641  
**Analysis period:** 2010-12-01 08:26:00 to 2011-12-09 12:50:00

## Quality checks

| Check | Observed result | Treatment |
|---|---:|---|
| Raw records | 541,909 | Profiled |
| Exact duplicate rows | 5,268 | Removed once; first occurrence retained |
| Cleaned usable records | 536,641 | Retained |
| Required-field unusable records excluded | 0 | None |
| Invalid/missing dates | 0 | None |
| Invalid/missing quantities | 0 | None |
| Invalid/missing unit prices | 0 | None |
| Missing CustomerID | 135,037 | Retained; excluded only from customer attribution |
| Missing Description | 1,454 | Retained as null |
| Missing Country | 0 | None |
| Cancellation invoices (InvoiceNo starts C) | 9,251 | Retained and flagged |
| Negative Quantity | 10,587 | Retained and flagged |
| Zero Quantity | 0 | None |
| Negative UnitPrice | 2 | Retained and excluded from positive-sales analysis |
| Zero UnitPrice | 2,510 | Retained and excluded from positive-sales analysis |
| Positive sales lines | 524,878 | Analysis population |
| Distinct positive-sales StockCodes | 3,812 | Product key = StockCode |

Cancellation and negative-quantity counts overlap; do not add them as separate records.

## Sales attribution

| Measure | Result |
|---|---:|
| Positive sales value | £10,642,110.80 |
| Positive sales lines with CustomerID | 392,692 |
| Positive sales lines without CustomerID | 132,186 |
| Positive sales value with CustomerID | £8,887,208.89 |
| Positive sales value without CustomerID | £1,754,901.91 |
| Share of positive sales value without CustomerID | 16.49% |
| Identified customers | 4,338 |

## Outlier / plausibility checks

| Measure | Median | P95 | P99 | P99.9 | Maximum |
|---|---:|---:|---:|---:|---:|
| Quantity | 3 | 30 | 100 | 480 | 80,995 |
| UnitPrice (£) | 2.08 | 9.95 | 18.00 | 207.91 | 38,970.00 |

Extreme values are retained pending investigation, not deleted automatically. StockCode 23843 records 80,995 units on one invoice and £168,469.60 in line value. The source also includes service/admin-style stock codes such as postage, manual and fees; analysis is at invoice-line level.

## Preparation notes

InvoiceNo and StockCode are trimmed and uppercased. CustomerID values are normalized from Excel numeric values to integer-like strings (e.g. 17850, not 17850.0). Dates and numeric fields are parsed. Exact duplicates are removed using the eight source columns after text normalization. Cancellation, return/adjustment, zero-price and missing-customer rows remain in the cleaned dataset with flags/nulls for traceability.
