# Data Dictionary

| Field | Type in MongoDB | Meaning | Notes |
|---|---|---|---|
| InvoiceNo | String | Invoice identifier | Repeats across product lines; C prefix means cancellation |
| StockCode | String | Product identifier | Repeats across transactions |
| Description | String/null | Product description | Check blanks and variants |
| Quantity | Integer | Units on invoice line | Negative values retained and flagged |
| InvoiceDate | Date | Invoice timestamp | Parsed from source; invalid dates counted |
| UnitPrice | Decimal128 | Unit selling price | GBP; check zero, negative and outliers |
| CustomerID | String/null | Customer identifier | Missing IDs cannot be attributed |
| Country | String/null | Customer country | Trim whitespace; inspect category variants |
| SourceRowNumber | Integer | Source workbook row position | Traceability |
| IsCancellation | Boolean | InvoiceNo starts with C | Derived flag |
| IsReturnOrAdjustment | Boolean | Quantity is negative | Derived flag |
| IsPositiveSale | Boolean | Not cancellation, Quantity > 0 and UnitPrice > 0 | Analysis population flag |
| LineSalesGBP | Decimal128 | Quantity × UnitPrice | Signed line value |

Relationships: one invoice can have many line records; one product code can appear in many records; one customer can be associated with many invoices. The source does not provide separate invoice-header, product-master or customer-master tables, so referential integrity to those absent entities cannot be claimed. One collection is appropriate for this line-item analysis.