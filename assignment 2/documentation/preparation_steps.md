# Dataset Preparation Steps

1. Download the official UCI ZIP and preserve the original workbook under data/raw/.
2. Read the workbook and record raw row count, columns, types, missingness and date parse failures.
3. Preserve InvoiceNo and StockCode as strings; normalize Excel numeric CustomerID values to integer-like strings (e.g. 17850, not 17850.0).
4. Trim text; convert blank descriptions, customer IDs and countries to null.
5. Parse InvoiceDate; count parse failures without inventing replacement dates.
6. Convert Quantity and UnitPrice to numeric types.
7. Detect exact duplicate source rows; remove exact duplicates only and record the count. Do not assume repeated InvoiceNo/StockCode is a duplicate.
8. Derive cancellation, negative-quantity, positive-sale and line sales value flags/fields.
9. Retain cancellation and return/adjustment records in the cleaned collection; exclude them only from positive-sales analysis.
10. Retain missing CustomerID records; exclude only from customer-level attribution and report their sales value.
11. Investigate extreme quantities/prices using quantiles; do not delete solely because they are large.
12. Save JSON Lines and a generated quality report, import to MongoDB, then reconcile document counts and totals.

Product analysis population: IsPositiveSale=true. Customer analysis population: IsPositiveSale=true and CustomerID present. Repeat customer means at least two distinct qualifying InvoiceNo values in the observed period. This is a descriptive definition, not a prediction.