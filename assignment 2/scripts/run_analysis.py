#!/usr/bin/env python3
"""Run the Assignment 2 analysis against MongoDB Atlas and save real query results."""
import json
import math
import os
from pathlib import Path
from datetime import datetime, timezone
from pymongo import MongoClient

ROOT = Path(__file__).resolve().parents[1]
URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")

def norm(value):
    if isinstance(value, dict):
        return {k: norm(v) for k, v in value.items()}
    if isinstance(value, list):
        return [norm(v) for v in value]
    if hasattr(value, "to_decimal"):
        return str(value.to_decimal())
    if hasattr(value, "isoformat"):
        return value.isoformat()
    if isinstance(value, float) and math.isnan(value):
        return None
    return value

def main():
    client = MongoClient(URI, serverSelectionTimeoutMS=20000)
    client.admin.command("ping")
    col = client["OnlineRetailDB"]["online_retail_clean"]
    total_documents = col.count_documents({})
    if total_documents == 0:
        raise SystemExit("Collection empty; run scripts/import_to_mongodb.py first.")

    # CustomerID is valid only when it is a non-empty BSON string.
    invalid_numeric_ids = col.count_documents({"CustomerID": {"$type": ["double", "int", "long"]}})
    if invalid_numeric_ids:
        raise RuntimeError(
            f"CustomerID quality check failed: {invalid_numeric_ids:,} numeric IDs found; "
            "expected string or null. Re-run the preparation and import scripts."
        )

    reconcile = [
        {"$match": {"IsPositiveSale": True}},
        {"$group": {"_id": None, "salesLines": {"$sum": 1},
                    "unitsSold": {"$sum": "$Quantity"},
                    "salesValueGBP": {"$sum": "$LineSalesGBP"}}}
    ]

    products = [
        {"$match": {"IsPositiveSale": True}},
        {"$group": {"_id": "$StockCode", "description": {"$first": "$Description"},
                    "salesValueGBP": {"$sum": "$LineSalesGBP"},
                    "unitsSold": {"$sum": "$Quantity"},
                    "invoices": {"$addToSet": "$InvoiceNo"}}},
        {"$project": {"_id": 0, "stockCode": "$_id", "description": 1,
                      "salesValueGBP": 1, "unitsSold": 1,
                      "invoiceCount": {"$size": "$invoices"}}},
        {"$sort": {"salesValueGBP": -1}}, {"$limit": 20}
    ]

    concentration = [
        {"$match": {"IsPositiveSale": True}},
        {"$group": {"_id": "$StockCode", "salesValueGBP": {"$sum": "$LineSalesGBP"}}},
        {"$setWindowFields": {
            "sortBy": {"salesValueGBP": -1, "_id": 1},
            "output": {"cumulativeSalesGBP": {
                "$sum": "$salesValueGBP",
                "window": {"documents": ["unbounded", "current"]}
            }}
        }},
        {"$group": {"_id": None, "totalSalesGBP": {"$sum": "$salesValueGBP"},
                    "rows": {"$push": {"stockCode": "$_id",
                                       "salesValueGBP": "$salesValueGBP",
                                       "cumulativeSalesGBP": "$cumulativeSalesGBP"}}}},
        {"$unwind": "$rows"},
        {"$project": {"_id": 0, "stockCode": "$rows.stockCode",
                      "salesValueGBP": "$rows.salesValueGBP",
                      "contributionPct": {"$multiply": [
                          {"$divide": ["$rows.salesValueGBP", "$totalSalesGBP"]}, 100]},
                      "cumulativeContributionPct": {"$multiply": [
                          {"$divide": ["$rows.cumulativeSalesGBP", "$totalSalesGBP"]}, 100]}}},
        {"$sort": {"salesValueGBP": -1}}, {"$limit": 20}
    ]

    monthly = [
        {"$match": {"IsPositiveSale": True}},
        {"$group": {"_id": {"$dateToString": {"format": "%Y-%m", "date": "$InvoiceDate"}},
                    "salesValueGBP": {"$sum": "$LineSalesGBP"},
                    "unitsSold": {"$sum": "$Quantity"}, "salesLines": {"$sum": 1}}},
        {"$sort": {"_id": 1}}
    ]

    coverage = [
        {"$match": {"IsPositiveSale": True}},
        {"$group": {
            "_id": {"$cond": [
                {"$and": [
                    {"$eq": [{"$type": "$CustomerID"}, "string"]},
                    {"$ne": ["$CustomerID", ""]}
                ]},
                "Identified customer", "CustomerID missing"
            ]},
            "salesLines": {"$sum": 1},
            "salesValueGBP": {"$sum": "$LineSalesGBP"}
        }},
        {"$sort": {"_id": 1}}
    ]

    valid_customer_filter = {"$type": "string", "$ne": ""}
    segments = [
        {"$match": {"IsPositiveSale": True, "CustomerID": valid_customer_filter}},
        {"$group": {"_id": "$CustomerID",
                    "salesValueGBP": {"$sum": "$LineSalesGBP"},
                    "invoices": {"$addToSet": "$InvoiceNo"}}},
        {"$project": {"salesValueGBP": 1, "invoiceCount": {"$size": "$invoices"}}},
        {"$set": {"customerType": {"$cond": [
            {"$gte": ["$invoiceCount", 2]}, "Repeat", "One-time"]}}},
        {"$group": {"_id": "$customerType", "customerCount": {"$sum": 1},
                    "salesValueGBP": {"$sum": "$salesValueGBP"},
                    "averageSalesPerCustomerGBP": {"$avg": "$salesValueGBP"}}},
        {"$sort": {"_id": 1}}
    ]

    top_customers = [
        {"$match": {"IsPositiveSale": True, "CustomerID": valid_customer_filter}},
        {"$group": {"_id": "$CustomerID",
                    "salesValueGBP": {"$sum": "$LineSalesGBP"},
                    "unitsPurchased": {"$sum": "$Quantity"},
                    "invoices": {"$addToSet": "$InvoiceNo"}}},
        {"$project": {"_id": 0, "customerID": "$_id",
                      "salesValueGBP": 1, "unitsPurchased": 1,
                      "invoiceCount": {"$size": "$invoices"}}},
        {"$sort": {"salesValueGBP": -1}}, {"$limit": 20}
    ]

    result = {
        "collection_count": total_documents,
        "positive_sales_reconciliation": list(col.aggregate(reconcile)),
        "top_20_products": list(col.aggregate(products)),
        "product_concentration": list(col.aggregate(concentration)),
        "monthly_sales": list(col.aggregate(monthly)),
        "customer_id_coverage": list(col.aggregate(coverage)),
        "one_time_vs_repeat": list(col.aggregate(segments)),
        "top_20_customers": list(col.aggregate(top_customers))
    }

    generated = datetime.now(timezone.utc).isoformat()
    lines = [
        "# Actual MongoDB Atlas Results", "",
        f"Generated UTC: {generated}",
        "Database: OnlineRetailDB",
        "Collection: online_retail_clean",
        "Execution target: MongoDB Atlas (connection supplied through MONGODB_URI).",
        "All values below were returned by MongoDB aggregation pipelines.", ""
    ]
    for key, value in result.items():
        lines.extend(["## " + key.replace("_", " ").title(), "",
                      json.dumps(norm(value), indent=2, ensure_ascii=False), ""])

    lines.extend([
        "## Interpretation guidance",
        "- Compare product sales value with units and invoice reach; do not call it profit.",
        "- Customer attribution includes only non-empty BSON string CustomerID values.",
        "- Null, missing and non-string CustomerID values are reported as unattributed.",
        "- Repeat means two or more distinct invoices in the observed period; it is not a prediction.",
        "- The dataset is historical and observational; do not make causal claims."
    ])

    output_dir = ROOT / "outputs"
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "mongodb_execution_outputs.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )

    problem_outputs = {
        "problem_1_product_performance_results.md": [
            "positive_sales_reconciliation", "top_20_products",
            "product_concentration", "monthly_sales"
        ],
        "problem_2_customer_behaviour_results.md": [
            "customer_id_coverage", "one_time_vs_repeat", "top_20_customers"
        ]
    }
    for filename, keys in problem_outputs.items():
        report = ["# MongoDB Atlas Execution Results", "",
                  f"Generated UTC: {generated}", ""]
        for key in keys:
            report.extend(["## " + key.replace("_", " ").title(), "",
                           json.dumps(norm(result[key]), indent=2, ensure_ascii=False), ""])
        (output_dir / filename).write_text("\n".join(report) + "\n", encoding="utf-8")

    # Reconciliation: every positive sale line must be part of one attribution group.
    coverage_total = sum(row["salesLines"] for row in result["customer_id_coverage"])
    if result["positive_sales_reconciliation"]:
        expected = result["positive_sales_reconciliation"][0]["salesLines"]
        if coverage_total != expected:
            raise RuntimeError(
                f"Customer attribution reconciliation failed: {coverage_total:,} != {expected:,}."
            )

    print(f"Atlas verification passed: {total_documents:,} documents in OnlineRetailDB.online_retail_clean.")
    print(f"Positive-sale attribution reconciled across {coverage_total:,} lines.")
    print("Actual Atlas outputs written to", output_dir)
    client.close()

if __name__ == "__main__":
    main()
