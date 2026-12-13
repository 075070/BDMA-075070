#!/usr/bin/env python3
"""Run real MongoDB aggregation queries and save returned results."""
import json,os
from pathlib import Path
from datetime import datetime,timezone
from pymongo import MongoClient

ROOT=Path(__file__).resolve().parents[1]
URI=os.getenv("MONGODB_URI","mongodb://localhost:27017")

def norm(x):
    if isinstance(x,dict): return {k:norm(v) for k,v in x.items()}
    if isinstance(x,list): return [norm(v) for v in x]
    if hasattr(x,"to_decimal"): return str(x.to_decimal())
    if hasattr(x,"isoformat"): return x.isoformat()
    return x

def main():
    client=MongoClient(URI,serverSelectionTimeoutMS=10000)
    client.admin.command("ping")
    col=client["OnlineRetailDB"]["online_retail_clean"]
    if col.count_documents({})==0: raise SystemExit("Collection empty; import prepared data first.")
    reconcile=[{"$match":{"IsPositiveSale":True}},
      {"$group":{"_id":None,"salesLines":{"$sum":1},"unitsSold":{"$sum":"$Quantity"},"salesValueGBP":{"$sum":"$LineSalesGBP"}}}]
    products=[{"$match":{"IsPositiveSale":True}},
      {"$group":{"_id":"$StockCode","description":{"$first":"$Description"},"salesValueGBP":{"$sum":"$LineSalesGBP"},"unitsSold":{"$sum":"$Quantity"},"invoices":{"$addToSet":"$InvoiceNo"}}},
      {"$project":{"_id":0,"stockCode":"$_id","description":1,"salesValueGBP":1,"unitsSold":1,"invoiceCount":{"$size":"$invoices"}}},
      {"$sort":{"salesValueGBP":-1}},{"$limit":20}]
    concentration=[{"$match":{"IsPositiveSale":True}},
      {"$group":{"_id":"$StockCode","salesValueGBP":{"$sum":"$LineSalesGBP"}}},
      {"$setWindowFields":{"sortBy":{"salesValueGBP":-1,"_id":1},"output":{"cumulativeSalesGBP":{"$sum":"$salesValueGBP","window":{"documents":["unbounded","current"]}}}}},
      {"$group":{"_id":None,"totalSalesGBP":{"$sum":"$salesValueGBP"},"rows":{"$push":{"stockCode":"$_id","salesValueGBP":"$salesValueGBP","cumulativeSalesGBP":"$cumulativeSalesGBP"}}}},
      {"$unwind":"$rows"},
      {"$project":{"_id":0,"stockCode":"$rows.stockCode","salesValueGBP":"$rows.salesValueGBP",
        "contributionPct":{"$multiply":[{"$divide":["$rows.salesValueGBP","$totalSalesGBP"]},100]},
        "cumulativeContributionPct":{"$multiply":[{"$divide":["$rows.cumulativeSalesGBP","$totalSalesGBP"]},100]}}},
      {"$sort":{"salesValueGBP":-1}},{"$limit":20}]
    monthly=[{"$match":{"IsPositiveSale":True}},
      {"$group":{"_id":{"$dateToString":{"format":"%Y-%m","date":"$InvoiceDate"}},
        "salesValueGBP":{"$sum":"$LineSalesGBP"},"unitsSold":{"$sum":"$Quantity"},"salesLines":{"$sum":1}}},
      {"$sort":{"_id":1}}]
    coverage=[{"$match":{"IsPositiveSale":True}},
      {"$group":{"_id":{"$cond":[{"$and":[{"$eq":[{"$type":"$CustomerID"},"string"]},{"$ne":["$CustomerID",""]}]},"Identified customer","CustomerID missing"]},
      "salesLines":{"$sum":1},"salesValueGBP":{"$sum":"$LineSalesGBP"}}},{"$sort":{"_id":1}}]
    segments=[{"$match":{"IsPositiveSale":True,"CustomerID":{"$type":"string","$ne":""}}},
      {"$group":{"_id":"$CustomerID","salesValueGBP":{"$sum":"$LineSalesGBP"},"invoices":{"$addToSet":"$InvoiceNo"}}},
      {"$project":{"salesValueGBP":1,"invoiceCount":{"$size":"$invoices"}}},
      {"$set":{"customerType":{"$cond":[{"$gte":["$invoiceCount",2]},"Repeat","One-time"]}}},
      {"$group":{"_id":"$customerType","customerCount":{"$sum":1},"salesValueGBP":{"$sum":"$salesValueGBP"},
      "averageSalesPerCustomerGBP":{"$avg":"$salesValueGBP"}}},{"$sort":{"_id":1}}]
    top_customers=[{"$match":{"IsPositiveSale":True,"CustomerID":{"$nin":[None,""]}}},
      {"$group":{"_id":"$CustomerID","salesValueGBP":{"$sum":"$LineSalesGBP"},"unitsPurchased":{"$sum":"$Quantity"},"invoices":{"$addToSet":"$InvoiceNo"}}},
      {"$project":{"_id":0,"customerID":"$_id","salesValueGBP":1,"unitsPurchased":1,"invoiceCount":{"$size":"$invoices"}}},
      {"$sort":{"salesValueGBP":-1}},{"$limit":20}]
    # Fail fast if CustomerID contains non-finite numeric values; they must be represented as null.
    bad_customer_types=col.count_documents({"CustomerID":{"$type":["double","int","long"]}})
    if bad_customer_types:
        raise RuntimeError(f"CustomerID quality check failed: {bad_customer_types:,} records have numeric IDs; expected string or null.")
    result={"collection_count":col.count_documents({}),"positive_sales_reconciliation":list(col.aggregate(reconcile)),
      "top_20_products":list(col.aggregate(products)),"product_concentration":list(col.aggregate(concentration)),
      "monthly_sales":list(col.aggregate(monthly)),"customer_id_coverage":list(col.aggregate(coverage)),
      "one_time_vs_repeat":list(col.aggregate(segments)),"top_20_customers":list(col.aggregate(top_customers))}
    lines=["# Actual MongoDB Results","",f"Generated UTC: {datetime.now(timezone.utc).isoformat()}",
      "Database: OnlineRetailDB","Collection: online_retail_clean",
      "The values below are returned by MongoDB in this execution.",""]
    for key,value in result.items():
        lines += ["## "+key.replace("_"," ").title(),"",json.dumps(norm(value),indent=2,ensure_ascii=False),""]
    lines += ["## Interpretation guidance",
      "- Compare product sales value with units and invoice reach; do not call it profit.",
      "- Report sales without CustomerID before interpreting customer segments.",
      "- Repeat means two or more distinct invoices in the observed period; it is not a prediction.",
      "- The dataset is historical and observational; do not make causal claims."]
    out=ROOT/"outputs"/"mongodb_execution_outputs.md"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text("
".join(lines)+"
",encoding="utf-8")
    problem_outputs = {
      "problem_1_product_performance_results.md": ["positive_sales_reconciliation","top_20_products","product_concentration","monthly_sales"],
      "problem_2_customer_behaviour_results.md": ["customer_id_coverage","one_time_vs_repeat","top_20_customers"]
    }
    for filename, keys in problem_outputs.items():
        report = ["# MongoDB Execution Results", "", f"Generated UTC: {datetime.now(timezone.utc).isoformat()}", ""]
        for key in keys:
            report += ["## " + key.replace("_"," ").title(), "", json.dumps(norm(result[key]), indent=2, ensure_ascii=False), ""]
        (ROOT/"outputs"/filename).write_text("
".join(report)+"
", encoding="utf-8")
    print(f"MongoDB verification passed: {result[\"collection_count\"]:,} documents; customer ID type check passed.")
    print("Actual results written to",out)
    client.close()

if __name__=="__main__":
    main()
