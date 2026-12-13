# Dataset Source and Scope

Source: UCI Machine Learning Repository, Online Retail, dataset ID 352. Creator: Daqing Chen. DOI https://doi.org/10.24432/C5BW33. Licence: Creative Commons Attribution 4.0 International (CC BY 4.0). Official source: https://archive.ics.uci.edu/dataset/352/online+retail

UCI describes transactions from 1 December 2010 to 9 December 2011 for a UK-based registered non-store online retailer. UCI catalogue reports 541,909 records. Many customers were wholesalers and the retailer mainly sold all-occasion gifts.

Record meaning: one row/document is one product line within an invoice, not a complete order. InvoiceNo may repeat across line documents. InvoiceNo beginning with C indicates a cancellation. Quantity can be negative for returns/adjustments. UnitPrice is in GBP (£).

The actual downloaded workbook is authoritative for this project's observed missingness, duplicates, date range and validity counts. The preparation script records these. Any difference from catalogue metadata must be documented, not silently reconciled.

Measure: LineSalesGBP = Quantity × UnitPrice. This is transaction-line sales value, not profit or audited accounting revenue.