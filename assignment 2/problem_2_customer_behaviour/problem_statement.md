# BP2 — Customer Purchasing Behaviour

Stakeholder: CRM Manager / Commercial Manager.

Decision: how should the retailer distinguish one-time from repeat identified buyers and prioritise engagement based on observed frequency and sales contribution?

Problem: for positive, non-cancellation invoice lines with a valid, non-empty string CustomerID, measure customer purchase frequency and sales value. Quantify the sales share associated with repeat customers and identify the highest-value identified customers.

Population: IsPositiveSale=true and CustomerID stored as a non-empty string. Period: observed minimum and maximum InvoiceDate in the downloaded source. Repeat customer: at least two distinct qualifying InvoiceNo values in the period.

Metrics: customer sales value, distinct invoice count, units purchased, repeat/one-time customer count, repeat-customer sales value/share, and customer sales ranking.

Required fields: CustomerID, InvoiceNo, InvoiceDate, Quantity, IsPositiveSale, LineSalesGBP.

Interpretation: purchases without CustomerID cannot be attributed and must be quantified separately. The dataset lacks demographics, marketing exposure, acquisition costs, margins and future-period outcomes. Repeat purchasing in this historical period is not proof of loyalty or future retention.