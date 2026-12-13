# Business Problem 1 — Product Performance and Sales Contribution

**Output format:** MongoDB aggregation-result presentation for `OnlineRetailDB.online_retail_clean`.

> **Execution note:** The values below are reference results calculated from the UCI workbook using the documented cleaning rules. They are formatted as MongoDB-style result tables, but have not yet been executed against the user's Atlas cluster.

## Business question

Which products contribute the most to positive sales value, and how concentrated is sales value across product codes?

## MongoDB-style result — top 10 product codes

| Rank | StockCode | Product description | Sales value (GBP) | Units sold | Invoice reach | Share of total |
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

## MongoDB result — sales concentration

| Product group | Share of positive sales value |
|---|---:|
| Top 10 product codes | 10.84% |
| Top 20 product codes | 15.41% |
| Top 50 product codes | 23.95% |

Expected positive sales value across the dataset: **£10,642,110.80** from **524,878** positive invoice lines.

## Inference

Sales value is spread across a relatively broad product portfolio rather than being dependent on only a few product codes. The top 20 codes contribute 15.41% of positive sales value. Management should therefore monitor a wider range of products using sales value, units sold and invoice reach together.

Postage and manual/service codes appear among the leading codes. These should be separated from physical merchandise before making product assortment decisions.

StockCode 23843 shows a high quantity on one invoice. This is a reason to investigate the record, not sufficient evidence to delete it.

## Limitations

- Sales value is not profit; product cost and gross margin are not available.
- Inventory, stockouts, supplier lead times and promotional data are unavailable.
- Some product codes represent postage or administrative entries.
- A single high-value invoice can influence rankings.
- The dataset covers 2010–2011 and should not be treated as current market performance.

## Atlas execution verification

Run the aggregation pipelines in `problem_1_product_performance/queries.txt` against `OnlineRetailDB.online_retail_clean`. These reference results should be checked against the actual Atlas-generated output. Add a genuine Atlas screenshot after running the pipeline.
