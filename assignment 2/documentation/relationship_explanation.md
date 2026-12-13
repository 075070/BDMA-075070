# Relationships and Document Design

## What one document represents

One MongoDB document represents one product line on one invoice. It is not a whole invoice and it is not a customer master record.

## Logical relationships in the source

- **Invoice → invoice lines (one-to-many):** InvoiceNo repeats because a single invoice can contain several StockCodes. InvoiceNo is the common invoice identifier across those line documents.
- **Product → invoice lines (one-to-many):** StockCode repeats across invoices. StockCode identifies the item code; Description is a human-readable label and may vary or be missing.
- **Customer → invoices / invoice lines (one-to-many):** CustomerID associates identified invoice lines with a customer across invoices. It may be null, so some purchases cannot be attributed.
- **Country:** country is recorded on the invoice-line record; it is not a separate referenced entity in this source.

## Why a single collection is used

The source is already at invoice-line grain and both business questions aggregate line-level facts. A single collection avoids inventing invoice-header, product-master or customer-master records that are not supplied by the source. MongoDB aggregation groups records by StockCode, InvoiceNo or CustomerID when needed.

## Relationship and integrity limitations

The source does not include separate invoice, product or customer master tables, nor stable master-record metadata. Therefore we can describe repeated identifier relationships but cannot test foreign-key integrity against entities that are not present. CustomerID missingness is retained and quantified; no synthetic customer is created for a missing identifier.
