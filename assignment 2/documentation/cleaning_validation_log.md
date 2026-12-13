# Cleaning and Validation Log — Completed Against Uploaded Workbook

**Source inspected:** UCI Online Retail workbook supplied by the user.  
**Raw rows:** 541,909. **After exact duplicate removal:** 536,641.  
**Period:** 2010-12-01 08:26:00 to 2011-12-09 12:50:00.

| Checklist | Actual finding | Action / evidence |
|---|---|---|
| Source & scope | UCI Online Retail, one invoice-line per row; GBP; historical retail transactions | Source URL, CC BY 4.0 attribution and scope in dataset_source.md |
| Meaning & types | 8 source columns; Quantity integer; UnitPrice numeric; InvoiceDate datetime; IDs treated as strings | Documented in data_dictionary.md |
| Uniqueness | 5,268 exact duplicate rows after text normalization | Removed exact duplicate source rows, first occurrence retained |
| Relationships | InvoiceNo repeats across line items; StockCode repeats across invoices; CustomerID links multiple invoices | No artificial invoice-header/customer/product master records created |
| Missing CustomerID | 135,037 cleaned rows | Retained; excluded only from customer-level attribution |
| Missing Description | 1,454 cleaned rows | Retained as null |
| Missing Country | 0 | No action |
| Invalid date / quantity / UnitPrice parse | 0 / 0 / 0 | No rows excluded for these parse failures |
| Cancellation invoices | 9,251 | Retained and flagged when InvoiceNo begins C |
| Negative Quantity | 10,587 | Retained and flagged as return/adjustment |
| Zero Quantity | 0 | No action |
| Negative UnitPrice | 2 | Retained; excluded from positive-sale analysis |
| Zero UnitPrice | 2,510 | Retained; excluded from positive-sale analysis |
| Unusable required-field records | 0 | No records excluded for required-field failure |
| Positive-sales population | 524,878 lines; £10,642,110.80 | Used for both business problem calculations |
| Customer attribution | 392,692 positive lines with CustomerID; 132,186 without | £1,754,901.91 (16.49% of positive sales value) remains unattributed |
| Outliers | Quantity max 80,995; UnitPrice max £38,970 | Retained pending verification; no deletion based only on size |
| Fitness for BP1 | 3,812 StockCodes in positive sales; units, invoice reach and sales value available | Supports descriptive product/item performance, not profit analysis |
| Fitness for BP2 | 4,338 identified customers in positive sales | Supports one-time/repeat descriptive segmentation; missing IDs are a material limitation |

## Cleaning transformations

1. Trim whitespace from text fields.
2. Uppercase InvoiceNo and StockCode for consistent identifiers.
3. Normalize Excel numeric CustomerID values to integer-like strings (e.g. 17850 rather than 17850.0).
4. Parse InvoiceDate and numeric Quantity / UnitPrice.
5. Remove exact duplicate rows using the eight original fields after normalization.
6. Preserve cancellation, negative-quantity, zero/negative-price and missing-CustomerID records in the cleaned dataset.
7. Derive IsCancellation, IsReturnOrAdjustment, IsPositiveSale and LineSalesGBP.
8. Positive sale filter: not a cancellation, Quantity > 0 and UnitPrice > 0.

Cancellation and negative-quantity counts overlap and are not additive. The generated quality report in outputs/quality_report.md contains the reconciled counts and sales attribution totals.

**Execution note:** Dataset profiling and reported values were calculated from the uploaded workbook. The MongoDB pipelines are supplied separately; MongoDB execution must be performed against the user's local/Atlas instance to capture actual MongoDB terminal evidence.
