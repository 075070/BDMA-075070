# Business Problem 2 — Customer Purchase Behaviour

**Output format:** MongoDB aggregation-result presentation for `OnlineRetailDB.online_retail_clean`.

> **Execution note:** The values below are reference results calculated from the UCI workbook using the documented cleaning rules. They are formatted as MongoDB-style result tables, but have not yet been executed against the user's Atlas cluster.

## Business question

Among customers whose CustomerID is available, how do one-time and repeat buyers differ in customer count and sales contribution?

## Definitions

- Positive sale: invoice does not begin with C, Quantity is greater than zero and UnitPrice is greater than zero.
- Identified customer: CustomerID is a non-empty string.
- One-time customer: one distinct positive-sale invoice in the observed period.
- Repeat customer: two or more distinct positive-sale invoices in the observed period.

## MongoDB-style result — CustomerID coverage

| Group | Positive sales lines | Sales value (GBP) |
|---|---:|---:|
| Identified customer | 392,692 | £8,887,208.89 |
| CustomerID missing | 132,186 | £1,754,901.91 |
| Total | 524,878 | £10,642,110.80 |

**16.49%** of positive sales value cannot be attributed to a CustomerID.

## MongoDB-style result — One-time vs repeat customers

| Customer segment | Customer count | Sales value (GBP) | Average sales per customer (GBP) |
|---|---:|---:|---:|
| One-time | 1,493 | £613,989.56 | £411.25 |
| Repeat | 2,845 | £8,273,219.33 | £2,907.99 |
| Total identified | 4,338 | £8,887,208.89 | — |

- Repeat buyers represent **65.58%** of identified customers.
- Repeat buyers contribute **93.09%** of identified-customer sales value.

## MongoDB-style result — top 10 identified customers

| CustomerID | Sales value (GBP) | Units purchased | Distinct invoices |
|---:|---:|---:|---:|
| 14646 | £280,206.02 | 196,915 | 73 |
| 18102 | £259,657.30 | 64,124 | 60 |
| 17450 | £194,390.79 | 69,973 | 46 |
| 16446 | £168,472.50 | 80,997 | 2 |
| 14911 | £143,711.17 | 80,240 | 201 |
| 12415 | £124,914.53 | 77,374 | 21 |
| 14156 | £117,210.08 | 57,768 | 55 |
| 17511 | £91,062.38 | 64,549 | 31 |
| 16029 | £80,850.84 | 40,108 | 63 |
| 12346 | £77,183.60 | 74,215 | 1 |

## Inference

Repeat buyers make up around two-thirds of identified customers and contribute more than nine-tenths of identified-customer sales value. This suggests that maintaining a good experience for existing customers is important. The business can also consider re-engagement activities for one-time buyers.

However, 16.49% of positive sales value has no CustomerID. The customer analysis is therefore incomplete and may not represent all buyers equally.

## Limitations

- Missing CustomerID prevents complete customer attribution.
- Repeat purchasing is a historical description, not proof of emotional loyalty or future retention.
- Customer demographics, acquisition costs, campaign exposure and marketing spend are unavailable.
- A small number of high-spending customers can influence sales totals.
- The dataset is observational and cannot establish that a marketing action caused repeat purchasing.

## Atlas execution verification

Run the aggregation pipelines in `problem_2_customer_behaviour/queries.txt` against `OnlineRetailDB.online_retail_clean`. These reference results should be checked against the actual Atlas-generated output. Add a genuine Atlas screenshot after running the pipeline.
