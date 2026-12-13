# BP1 — Product Performance and Revenue Concentration

Stakeholder: Head of Merchandising / Product Category Manager.

Decision: which products warrant merchandising attention and sales-availability monitoring based on observed sales contribution?

Problem: using positive, non-cancellation invoice lines, identify products contributing the highest sales value and assess whether revenue is concentrated in a small number of products.

Population: IsPositiveSale=true. Period: observed minimum and maximum InvoiceDate in the downloaded source. Product key: StockCode; Description is the label.

Metrics: sales value (sum LineSalesGBP), units sold (sum Quantity), invoice reach (distinct InvoiceNo), sales contribution (product sales / total positive sales), and cumulative contribution of ranked products.

Required fields: StockCode, Description, Quantity, InvoiceNo, InvoiceDate, IsPositiveSale, LineSalesGBP.

Interpretation: the source has no product cost, margin, inventory, stockout, supplier lead-time or promotion-spend fields. Therefore this is sales performance analysis, not profitability or stock optimisation. Show invoice volume alongside ranks.