# Query Methodology, Units and Denominators

## Common analysis population

All sales analyses first filter to IsPositiveSale=true. This means InvoiceNo does not begin with C, Quantity is greater than zero and UnitPrice is greater than zero. The prepared LineSalesGBP field is Quantity × UnitPrice. Values are in GBP; quantities are units; counts are invoice lines, distinct invoices, item codes or customer IDs as labelled.

## Business Problem 1 — Product performance

1. **Reconciliation pipeline:** $match limits the population to positive sales; $group sums invoice-line count, Quantity (units) and LineSalesGBP (GBP). This creates the denominator totals used to reconcile the product analysis.
2. **Top-20 pipeline:** $match selects positive sales; $group aggregates by StockCode and accumulates distinct InvoiceNo values; $project calculates invoice reach from the distinct invoice set; $sort ranks sales value descending; $limit returns 20 item codes.
3. **Contribution pipeline:** $match and $group calculate positive sales by StockCode; $setWindowFields calculates cumulative sales after ranking by value; later stages calculate each code's share and cumulative share. The percentage formula is:
   - Product contribution (%) = product positive sales value ÷ total positive sales value × 100.
   - Cumulative contribution (%) = cumulative ranked product sales value ÷ total positive sales value × 100.
4. **Monthly trend:** $match selects positive sales; $group buckets by calendar month and sums sales value, units and line count; $sort orders months chronologically.

**Why top 20?** Twenty is a readable shortlist for a managerial review and dashboard table, not a statistical cutoff or an assertion that only 20 products matter. The full concentration calculation should be interpreted using cumulative contribution, not the top-20 truncation alone.

## Business Problem 2 — Customer behaviour

1. **Attribution coverage:** $match selects positive sales; $group splits line records into identified CustomerID and missing CustomerID groups; it sums line count and sales value for each group. Missing-ID sales remain in the overall denominator and are explicitly reported.
2. **Customer frequency:** $match selects positive sales with a CustomerID; $group creates one record per CustomerID, sums sales and units, and collects distinct InvoiceNo values; $project calculates invoice count and assigns Repeat or One-time.
3. **Segment comparison:** the same customer-level aggregation is followed by a segment assignment and a second $group that counts customers and sums customer sales by segment.
4. **Top customers:** customer-level totals are sorted by sales value descending and limited to 20 for a readable shortlist.

**Repeat threshold:** Repeat means at least two distinct positive-sale invoices within the available observation period. This is a transparent descriptive frequency rule: one qualifying invoice is one-time; two or more are repeat. It is not a predictive or loyalty-scoring threshold.

**Segment sales share (%)** = sales value for the segment ÷ total positive sales value for identified customers × 100. It is not divided by all positive sales because purchases without CustomerID cannot be assigned to either customer segment.

## Important cautions

- Sales value is not profit, margin or cash collected.
- Invoice reach counts distinct InvoiceNo values, not units.
- A customer with several invoice lines on one invoice is still one invoice for repeat classification.
- The top-20 limits are display limits only; they do not remove records from total calculations.
- The source period is historical and partial at both December endpoints.
