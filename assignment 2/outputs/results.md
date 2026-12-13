# Assignment 2 — Verified Dataset Results, Inferences and Limitations

**Dataset:** UCI Online Retail, uploaded workbook inspected and analysed.  
**Period:** 2010-12-01 08:26:00 to 2011-12-09 12:50:00.

**Evidence note:** Numerical results below were independently calculated from the uploaded workbook using the documented cleaning rules. They are expected results for the matching MongoDB pipelines. MongoDB itself was not available in this execution environment, so these are not represented as MongoDB terminal output. Run the supplied pipelines in MongoDB to verify them.

## Preparation reconciliation

- Raw rows: **541,909**
- Exact duplicates removed: **5,268**
- Cleaned rows: **536,641**
- Unusable required-field rows excluded: **0**
- Positive sales lines: **524,878**
- Positive sales value: **£10,642,110.80**
- Distinct product codes in positive sales: **3,812**

Positive sale = InvoiceNo does not start with C, Quantity > 0 and UnitPrice > 0. Cancellations, negative quantities, zero prices and missing customer IDs remain in the cleaned collection but are excluded from the relevant positive-sales analysis.

## Business Problem 1 — Product performance and sales contribution

**Decision:** Which invoice-line items contribute most to sales value, and is sales value concentrated in a small set of item codes?

- Top 10 item codes contribute **10.84%** of positive sales value.
- Top 20 contribute **15.41%**.
- Top 50 contribute **23.95%**.
- Highest-ranked item code: **DOT — DOTCOM POSTAGE**, £206,248.77 across 706 invoices.

### Top 20 item codes

| StockCode | Description | Sales value | Units | Invoice reach | Share of total |
|---|---|---:|---:|---:|---:|
| DOT | DOTCOM POSTAGE | £206,248.77 | 706 | 706 | 1.94% |
| 22423 | REGENCY CAKESTAND 3 TIER | £174,156.54 | 13,851 | 1,988 | 1.64% |
| 23843 | PAPER CRAFT , LITTLE BIRDIE | £168,469.60 | 80,995 | 1 | 1.58% |
| 85123A | WHITE HANGING HEART T-LIGHT HOLDER | £106,415.23 | 37,933 | 2,265 | 1.00% |
| 47566 | PARTY BUNTING | £99,445.23 | 18,283 | 1,685 | 0.93% |
| 85099B | JUMBO BAG RED RETROSPOT | £94,159.81 | 48,371 | 2,089 | 0.88% |
| 23166 | MEDIUM CERAMIC TOP STORAGE JAR | £81,700.92 | 78,033 | 247 | 0.77% |
| POST | POSTAGE | £78,101.88 | 3,150 | 1,126 | 0.73% |
| M | Manual | £77,752.82 | 6,985 | 290 | 0.73% |
| 23084 | RABBIT NIGHT LIGHT | £66,870.03 | 30,739 | 994 | 0.63% |
| 22086 | PAPER CHAIN KIT 50'S CHRISTMAS | £64,875.59 | 19,329 | 1,160 | 0.61% |
| 84879 | ASSORTED COLOUR BIRD ORNAMENT | £58,927.62 | 36,362 | 1,455 | 0.55% |
| 79321 | CHILLI LIGHTS | £54,096.36 | 10,302 | 661 | 0.51% |
| 22502 | PICNIC BASKET WICKER SMALL | £51,408.77 | 1,937 | 463 | 0.48% |
| 22197 | SMALL POPCORN HOLDER | £51,334.47 | 56,898 | 1,392 | 0.48% |
| 23298 | SPOTTY BUNTING | £43,148.18 | 8,466 | 1,146 | 0.41% |
| 22386 | JUMBO BAG PINK POLKADOT | £42,401.01 | 21,448 | 1,218 | 0.40% |
| 23203 | JUMBO BAG DOILEY PATTERNS | £42,030.34 | 20,485 | 1,231 | 0.39% |
| 21137 | BLACK RECORD COVER FRAME | £40,633.38 | 11,651 | 375 | 0.38% |
| 23284 | DOORMAT KEEP CALM AND COME IN | £38,133.64 | 5,487 | 728 | 0.36% |

### Inference and recommendation

Sales value is not highly concentrated in a handful of item codes: the top 20 contribute only 15.41% of the total. The business should monitor a wider product portfolio rather than depend on a very small “hero product” list. Use sales value, units and invoice reach together. Some leading codes are service/admin lines (DOTCOM POSTAGE, POSTAGE and Manual); separate these from physical merchandise before assortment decisions.

StockCode 23843 has 80,995 units on a single invoice, worth £168,469.60. Retain it pending verification; it is a plausibility flag, not proof of an error.

### Limitations

- Quantity × UnitPrice is sales line value, not profit or gross margin.
- No product cost, inventory, stockout, supplier lead-time or promotion data exists.
- Some StockCodes are non-merchandise/admin lines.
- High-value single invoices can affect rankings; invoice reach provides context.
- The dataset ends in December 2011 and is not current performance.

## Business Problem 2 — Customer purchase behaviour

**Decision:** Among identified buyers, how do one-time and repeat customers differ in count and sales contribution?

**Repeat definition:** at least two distinct positive-sale InvoiceNo values for one CustomerID during the observed period.

### Customer ID coverage

| Group | Positive sales lines | Sales value |
|---|---:|---:|
| Identified customer | 392,692 | £8,887,208.89 |
| CustomerID missing | 132,186 | £1,754,901.91 |

**16.49%** of positive sales value cannot be attributed to a CustomerID. This must be disclosed when interpreting customer segments.

### One-time vs repeat identified customers

| Group | Customer count | Sales value | Average sales per customer |
|---|---:|---:|---:|
| One-time | 1,493 | £613,989.56 | £411.25 |
| Repeat | 2,845 | £8,273,219.33 | £2,907.99 |

- Repeat buyers are **2,845 of 4,338 identified customers (65.58%)**.
- Repeat buyers contribute **93.09%** of identified-customer sales value.

### Top 10 identified customers by positive sales value

| CustomerID | Sales value | Units | Distinct invoices |
|---|---:|---:|---:|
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

### Inference and recommendation

Repeat buyers make up about two-thirds of identified customers and contribute more than nine-tenths of identified-customer sales value. This supports prioritising repeat-customer experience and service quality, alongside a separate re-engagement approach for one-time buyers. However, 16.49% of positive sales value has no CustomerID, so customer analysis is incomplete and may be biased if unidentified purchases differ from identified purchases.

### Limitations

- Missing CustomerID prevents full customer attribution.
- “Repeat” is a descriptive historical definition, not proof of emotional loyalty or future retention.
- No demographics, campaign exposure, acquisition costs, customer profit or marketing spend is available.
- A few high-spending customers may influence totals.
- Historical observational data cannot establish that a marketing action caused repeat purchasing.

## Monthly positive sales trend (dashboard supporting view)

| Month | Sales value | Units | Positive invoice lines |
|---|---:|---:|---:|
| 2010-12 | £821,452.73 | 358,019 | 40,991 |
| 2011-01 | £689,811.61 | 387,099 | 34,060 |
| 2011-02 | £522,545.56 | 282,934 | 26,882 |
| 2011-03 | £716,215.26 | 376,599 | 35,497 |
| 2011-04 | £536,968.49 | 307,953 | 28,882 |
| 2011-05 | £769,296.61 | 395,001 | 35,917 |
| 2011-06 | £760,547.01 | 388,511 | 35,716 |
| 2011-07 | £718,076.12 | 399,693 | 38,395 |
| 2011-08 | £757,841.38 | 421,020 | 34,264 |
| 2011-09 | £1,056,435.19 | 569,573 | 48,900 |
| 2011-10 | £1,151,263.73 | 621,029 | 58,537 |
| 2011-11 | £1,503,866.78 | 751,377 | 82,004 |
| 2011-12 | £637,790.33 | 313,612 | 24,833 |

December 2010 and December 2011 are partial-period months in this dataset; compare cautiously.

## Final recommendations

1. Monitor item performance using sales value, units and invoice reach; separate administrative/service codes from merchandise.
2. Prioritise repeat-customer experience and targeted re-engagement for one-time buyers.
3. Improve CustomerID capture at checkout to reduce unattributed sales.
4. Avoid profit, causal or current-market claims because the required cost, marketing and recent-period data are absent.
