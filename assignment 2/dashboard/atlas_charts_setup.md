# MongoDB Atlas Charts Dashboard — Assignment 2

This is the required dashboard for Assignment 2. It is a single **MongoDB Atlas Charts dashboard** backed directly by:

- Database: `OnlineRetailDB`
- Collection: `online_retail_clean`
- Data grain: one invoice product-line document
- Currency: GBP (£)
- Sales metric: `LineSalesGBP = Quantity × UnitPrice`
- Positive-sale population: `IsPositiveSale = true`

The optional Streamlit page in this repository is only a local preview. It is not the submitted Atlas dashboard.

## 1. Load the data into Atlas

1. Create or open your MongoDB Atlas project and an available cluster.
2. Create a database user with read/write access to `OnlineRetailDB`.
3. Add your current IP address to Network Access for local Compass use.
4. To run the GitHub Actions verification, add a temporary Network Access entry that permits the GitHub-hosted runner to connect. Use a strong database-user password and remove the broad entry after verification.
5. In GitHub, open **Settings → Secrets and variables → Actions → New repository secret**.
6. Set the secret name to `MONGODB_URI` and paste the Atlas connection string. Replace the password placeholder in the connection string locally; never commit it or paste it into project files.
7. Run **Actions → Assignment 2 — MongoDB Atlas Verification → Run workflow**.

The workflow downloads the official UCI workbook, prepares it, imports it into Atlas, checks the document count, runs the two problem analyses against Atlas and uploads the actual outputs as a workflow artifact.

The import clears documents from only the dedicated `OnlineRetailDB.online_retail_clean` collection before inserting the refreshed dataset. It does not drop the collection, so the Charts data-source binding is preserved. Do not use this collection for unrelated data.

## 2. Connect Atlas Charts to the collection

1. Open your Atlas project.
2. Select **Visualization** from the project sidebar.
3. Launch Atlas Charts if prompted.
4. Choose **Connect Your Data**, select your cluster, then select database `OnlineRetailDB` and collection `online_retail_clean`.
5. Open **Dashboards**, create one dashboard and name it **Online Retail — Product & Customer Analysis**.
6. Add all charts below to this one dashboard. The dashboard is part of the two-problem assignment, not a third assignment.

## 3. Charts to add

For every chart, use data source `OnlineRetailDB.online_retail_clean`. Apply the chart-level filter `IsPositiveSale = true` unless a chart says otherwise.

### Chart 1 — KPI: Positive sales value
- Chart type: Number
- Aggregation: Sum
- Field: `LineSalesGBP`
- Title: **Positive Sales Value (£)**

### Chart 2 — Top 15 products by sales value
- Chart type: Horizontal Bar
- X / Value: Sum of `LineSalesGBP`
- Y / Category: `StockCode`
- Sort: Sum of `LineSalesGBP`, descending
- Limit: 15
- Tooltip: `Description`, Sum of `Quantity`
- Title: **Top 15 Products by Positive Sales Value**

### Chart 3 — Monthly sales trend
- Chart type: Line
- X / Category: `InvoiceDate`, grouped by Month
- Y / Value: Sum of `LineSalesGBP`
- Sort chronologically
- Title: **Monthly Positive Sales Value (£)**

### Chart 4 — Customer attribution coverage
- Chart type: Donut
- Category: customer ID availability (identified vs missing)
- Value: Sum of `LineSalesGBP`
- In the chart's **Customize → General → Aggregation Pipeline** editor, use:
  ```javascript
  [
    {$match: {IsPositiveSale: true}},
    {$set: {CustomerAttribution: {$cond: [
      {$and: [{$eq: [{$type: "$CustomerID"}, "string"]}, {$ne: ["$CustomerID", ""]}]},
      "Identified customer", "CustomerID missing"
    ]}}},
    {$group: {_id: "$CustomerAttribution", SalesValueGBP: {$sum: "$LineSalesGBP"}}},
    {$project: {_id: 0, CustomerAttribution: "$_id", SalesValueGBP: 1}}
  ]
  ```
- Category: `CustomerAttribution`; Value: `SalesValueGBP` (sum).
- Title: **Sales Value: Identified vs Unattributed Customers**

### Chart 5 — One-time vs repeat customers
Use this exact aggregation pipeline in the chart's **Customize → General → Aggregation Pipeline** editor:
```javascript
[
  {$match: {IsPositiveSale: true, CustomerID: {$type: "string", $ne: ""}}},
  {$group: {_id: "$CustomerID", CustomerSalesGBP: {$sum: "$LineSalesGBP"}, Invoices: {$addToSet: "$InvoiceNo"}}},
  {$set: {InvoiceCount: {$size: "$Invoices"}}},
  {$set: {CustomerType: {$cond: [{$gte: ["$InvoiceCount", 2]}, "Repeat", "One-time"]}}},
  {$group: {_id: "$CustomerType", CustomerCount: {$sum: 1}, SalesValueGBP: {$sum: "$CustomerSalesGBP"}}},
  {$project: {_id: 0, CustomerType: "$_id", CustomerCount: 1, SalesValueGBP: 1}}
]
```
For Chart 5, use `CustomerType` as category and `CustomerCount` as value. For Chart 6, use `CustomerType` as category and `SalesValueGBP` as value. This excludes null, missing and non-string customer IDs.
- Chart type: Column
- Category: customer type
- Value: customer count
- Title: **One-time vs Repeat Identified Customers**

### Chart 6 — Sales value by customer segment
Use the same pipeline as Chart 5.
- Chart type: Column
- Category: customer type
- Value: Sum of customer sales value
- Title: **Sales Value by Customer Segment (£)**

## 4. Dashboard layout

Arrange the dashboard in this order:
1. Positive Sales Value KPI.
2. Top 15 Products and Monthly Sales Trend.
3. Customer Attribution Coverage.
4. One-time vs Repeat Customers and Sales Value by Segment.

Use a single consistent GBP currency format. Add a dashboard description noting that sales value is not profit and the customer segments cover only customers with valid IDs.

## 5. Evidence to submit

Capture genuine screenshots from Atlas:
- Atlas Data Explorer showing `OnlineRetailDB.online_retail_clean` and documents.
- Atlas Charts dashboard showing all charts.
- GitHub Actions run showing successful Atlas import and query verification.

Do not use a screenshot of the local Streamlit preview as evidence of an Atlas Charts dashboard.
