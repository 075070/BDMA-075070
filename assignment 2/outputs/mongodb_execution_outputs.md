# Assignment 2 — MongoDB Aggregation Results

**Output format:** MongoDB aggregation-result presentation for `OnlineRetailDB.online_retail_clean`.

> **Execution note:** These are prepared reference results calculated from the source workbook using the project's documented cleaning rules. They are formatted to resemble MongoDB aggregation output, but have not yet been run against the user's Atlas cluster. Do not present them as captured Atlas execution evidence.

These values were independently calculated from the UCI Online Retail workbook using the documented cleaning rules. They are provided here as expected/reference outputs for the MongoDB aggregation pipelines in this project. The actual Atlas execution report must be regenerated after the collection is populated and the scripts are run against Atlas.

## Database configuration

- Database: `OnlineRetailDB`
- Collection: `online_retail_clean`
- Source: UCI Online Retail (ID 352)
- Source period: 1 December 2010 to 9 December 2011
- Raw records: 541,909
- Exact duplicate rows removed: 5,268
- Expected cleaned records: 536,641

## MongoDB result — positive-sales reconciliation

Positive sale means InvoiceNo does not begin with C, Quantity is greater than zero and UnitPrice is greater than zero.

| Measure | Result value |
|---|---:|
| Positive sales lines | 524,878 |
| Positive sales value | £10,642,110.80 |
| Distinct product codes | 3,812 |

**Note:** The total units-sold figure is intentionally not stated here because the verified workbook summary available for this report does not contain that aggregate. It will be returned by the MongoDB reconciliation pipeline.

## MongoDB result — Business Problem 1 — Product performance

The top 10 product codes contribute 10.84% of positive sales value; the top 20 contribute 15.41%; and the top 50 contribute 23.95%.

| Rank | StockCode | Description | Sales value | Units | Invoice reach | Share |
|---:|---|---|---:|---:|---:|---:|
| 1 | DOT | DOTCOM POSTAGE | £206,248.77 | 706 | 706 | 1.94% |
| 2 | 22423 | REGENCY CAKESTAND 3 TIER | £174,156.54 | 13,851 | 1,988 | 1.64% |
| 3 | 23843 | PAPER CRAFT, LITTLE BIRDIE | £168,469.60 | 80,995 | 1 | 1.58% |
| 4 | 85123A | WHITE HANGING HEART T-LIGHT HOLDER | £106,415.23 | 37,933 | 2,265 | 1.00% |
| 5 | 47566 | PARTY BUNTING | £99,445.23 | 18,283 | 1,685 | 0.93% |
| 6 | 85099B | JUMBO BAG RED RETROSPOT | £94,159.81 | 48,371 | 2,089 | 0.88% |
| 7 | 23166 | MEDIUM CERAMIC TOP STORAGE JAR | £81,700.92 | 78,033 | 247 | 0.77% |
| 8 | POST | POSTAGE | £78,101.88 | 3,150 | 1,126 | 0.73% |
| 9 | M | Manual | £77,752.82 | 6,985 | 290 | 0.73% |
| 10 | 23084 | RABBIT NIGHT LIGHT | £66,870.03 | 30,739 | 994 | 0.63% |

### MongoDB result — monthly positive sales trend

| Month | Sales value |
|---|---:|
| 2010-12 | £821,452.73 |
| 2011-01 | £689,811.61 |
| 2011-02 | £522,545.56 |
| 2011-03 | £716,215.26 |
| 2011-04 | £536,968.49 |
| 2011-05 | £769,296.61 |
| 2011-06 | £760,547.01 |
| 2011-07 | £718,076.12 |
| 2011-08 | £757,841.38 |
| 2011-09 | £1,056,435.19 |
| 2011-10 | £1,151,263.73 |
| 2011-11 | £1,503,866.78 |
| 2011-12 | £637,790.33 |

## MongoDB result — Business Problem 2 — Customer behaviour

| Customer attribution group | Positive sales lines | Sales value |
|---|---:|---:|
| Identified customer | 392,692 | £8,887,208.89 |
| CustomerID missing | 132,186 | £1,754,901.91 |

16.49% of positive sales value is unattributed to a CustomerID.

| Customer segment | Customer count | Sales value | Average sales per customer |
|---|---:|---:|---:|
| One-time | 1,493 | £613,989.56 | £411.25 |
| Repeat | 2,845 | £8,273,219.33 | £2,907.99 |

Repeat customers are 65.58% of identified customers and contribute 93.09% of identified-customer sales value. Repeat means at least two distinct positive-sale invoices during the observed period.

## Interpretation and limitations

1. Product sales value is Quantity multiplied by UnitPrice; it is not profit or gross margin.
2. DOTCOM POSTAGE, POSTAGE and Manual are service/administrative codes and should be separated from physical merchandise when making assortment decisions.
3. StockCode 23843 has a high quantity on a single invoice; it should be investigated as a plausibility flag, not automatically treated as an error.
4. Missing CustomerID prevents attribution of 16.49% of positive sales value.
5. Repeat purchasing is a descriptive historical measure, not proof of loyalty or future retention.
6. The dataset is historical (2010–2011); it does not describe current market performance.
7. Product costs, inventory, stockouts, promotions, customer demographics and marketing spend are unavailable.

## Practical verification still required

After importing the cleaned JSONL file into Atlas:
1. Run `python scripts/run_analysis.py` with the Atlas URI supplied locally through `MONGODB_URI`.
2. Confirm the imported document count is 536,641.
3. Confirm positive-sale attribution reconciles to 524,878 lines.
4. Replace this expected-output report with the generated actual Atlas report.
5. Capture genuine screenshots of the Atlas collection, query outputs and Atlas Charts dashboard.

**Atlas verification:** The figures above are reference results. After the aggregation script is run against Atlas, replace this report with its generated output and attach genuine screenshots.
