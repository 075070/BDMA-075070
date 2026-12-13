#!/usr/bin/env python3
"""Import prepared JSONL to MongoDB; uses a dedicated assignment collection."""
import json,os
from pathlib import Path
from datetime import datetime
from decimal import Decimal
from pymongo import MongoClient,ASCENDING
from bson.decimal128 import Decimal128

ROOT=Path(__file__).resolve().parents[1]
FILE=ROOT/"data"/"processed"/"online_retail_clean.jsonl"
URI=os.getenv("MONGODB_URI","mongodb://localhost:27017")

def main():
    if not FILE.exists(): raise SystemExit("Run download_and_prepare.py first.")
    client=MongoClient(URI,serverSelectionTimeoutMS=10000)
    client.admin.command("ping")
    col=client["OnlineRetailDB"]["online_retail_clean"]
    # Clear documents without dropping the collection; this preserves Atlas Charts data-source bindings and indexes.\n    col.delete_many({})
    batch=[]; total=0
    with FILE.open(encoding="utf-8") as f:
        for line in f:
            if not line.strip(): continue
            d=json.loads(line)
            d["InvoiceDate"]=datetime.fromisoformat(d["InvoiceDate"])
            for k in ("UnitPrice","LineSalesGBP"):
                d[k]=Decimal128(Decimal(d[k]))
            batch.append(d)
            if len(batch)>=2000:
                col.insert_many(batch,ordered=False)
                total+=len(batch); batch=[]
    if batch:
        col.insert_many(batch,ordered=False)
        total+=len(batch)
    for field in ("InvoiceNo","StockCode","CustomerID","InvoiceDate","IsPositiveSale"):
        col.create_index([(field,ASCENDING)])
    actual=col.count_documents({})\n    if actual != total: raise RuntimeError(f"Import reconciliation failed: streamed {total:,}, collection has {actual:,}.")\n    print(f"Imported {total:,}; MongoDB count={actual:,}; database=OnlineRetailDB; collection=online_retail_clean")
    client.close()

if __name__=="__main__":
    main()
