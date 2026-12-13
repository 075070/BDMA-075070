#!/usr/bin/env python3
"""Download UCI Online Retail, profile quality and create cleaned JSONL."""
import json, urllib.request, zipfile
from pathlib import Path
from decimal import Decimal, InvalidOperation
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data"/"raw"
OUT=ROOT/"data"/"processed"
ZIP=RAW/"online_retail.zip"
XLSX=RAW/"Online Retail.xlsx"
URL="https://archive.ics.uci.edu/static/public/352/online+retail.zip"
COLS=["InvoiceNo","StockCode","Description","Quantity","InvoiceDate","UnitPrice","CustomerID","Country"]

def txt(v):
    if pd.isna(v): return None
    s=str(v).strip()
    return s if s else None

def customer_id(v):
    if pd.isna(v): return None
    try:
        n=float(v)
        if n.is_integer(): return str(int(n))
    except (ValueError,TypeError):
        pass
    s=str(v).strip()
    return s if s else None

def dec(v):
    try:
        d=Decimal(str(v))
        return format(d,"f") if d.is_finite() else None
    except (InvalidOperation,ValueError,TypeError):
        return None

def main():
    RAW.mkdir(parents=True,exist_ok=True)
    OUT.mkdir(parents=True,exist_ok=True)
    if not XLSX.exists():
        if not ZIP.exists():
            print("Downloading official UCI workbook...")
            urllib.request.urlretrieve(URL,ZIP)
        with zipfile.ZipFile(ZIP) as z:
            names=[n for n in z.namelist() if n.lower().endswith(".xlsx")]
            if not names: raise RuntimeError("No Excel workbook found in UCI ZIP.")
            name=next((n for n in names if "online retail.xlsx" in n.lower()),names[0])
            XLSX.write_bytes(z.read(name))
    df=pd.read_excel(XLSX,engine="openpyxl")
    absent=[c for c in COLS if c not in df.columns]
    if absent: raise ValueError("Missing source columns: "+str(absent))
    raw_n=len(df)
    exact_dup=None
    df=df[COLS].copy()
    df["SourceRowNumber"]=range(2,raw_n+2)
    for c in ["InvoiceNo","StockCode","Description","Country"]:
        df[c]=df[c].map(txt)
    df["CustomerID"]=df["CustomerID"].map(customer_id)
    df["InvoiceNo"]=df["InvoiceNo"].str.upper()
    df["StockCode"]=df["StockCode"].str.upper()
    exact_dup=int(df.duplicated(subset=COLS).sum())
    df["InvoiceDate"]=pd.to_datetime(df["InvoiceDate"],errors="coerce")
    df["Quantity"]=pd.to_numeric(df["Quantity"],errors="coerce")
    df["UnitPrice"]=pd.to_numeric(df["UnitPrice"],errors="coerce")
    bad_date=int(df.InvoiceDate.isna().sum())
    bad_qty=int(df.Quantity.isna().sum())
    bad_price=int(df.UnitPrice.isna().sum())
    df=df.drop_duplicates(subset=COLS,keep="first")
    usable=df.InvoiceDate.notna() & df.Quantity.notna() & df.UnitPrice.notna() & df.InvoiceNo.notna() & df.StockCode.notna()
    excluded=int((~usable).sum())
    c=df.loc[usable].copy()
    c["Quantity"]=c.Quantity.astype("int64")
    c["IsCancellation"]=c.InvoiceNo.str.startswith("C",na=False)
    c["IsReturnOrAdjustment"]=c.Quantity<0
    c["IsPositiveSale"]=(~c.IsCancellation) & (c.Quantity>0) & (c.UnitPrice>0)
    c["LineSalesGBP"]=c.Quantity*c.UnitPrice
    target=OUT/"online_retail_clean.jsonl"
    with target.open("w",encoding="utf-8") as f:
        for r in c.to_dict("records"):
            dt=r["InvoiceDate"].to_pydatetime()
            obj={"InvoiceNo":r["InvoiceNo"],"StockCode":r["StockCode"],"Description":r["Description"],
                 "Quantity":int(r["Quantity"]),"InvoiceDate":dt.isoformat(timespec="seconds"),
                 "UnitPrice":dec(r["UnitPrice"]),"CustomerID":r["CustomerID"],"Country":r["Country"],
                 "SourceRowNumber":int(r["SourceRowNumber"]),"IsCancellation":bool(r["IsCancellation"]),
                 "IsReturnOrAdjustment":bool(r["IsReturnOrAdjustment"]),"IsPositiveSale":bool(r["IsPositiveSale"]),
                 "LineSalesGBP":dec(r["LineSalesGBP"])}
            f.write(json.dumps(obj,ensure_ascii=False)+"\n")
    pos=c[c.IsPositiveSale]
    known=pos[pos.CustomerID.notna() & (pos.CustomerID!="")]
    report={"raw_rows":raw_n,"raw_exact_duplicates":exact_dup,"cleaned_rows":len(c),"unusable_rows_excluded":excluded,
      "invalid_dates_before_cleaning":bad_date,"invalid_quantities_before_cleaning":bad_qty,"invalid_prices_before_cleaning":bad_price,
      "missing_customer_id":int(c.CustomerID.isna().sum()),"missing_description":int(c.Description.isna().sum()),
      "missing_country":int(c.Country.isna().sum()),"cancellation_rows":int(c.IsCancellation.sum()),
      "negative_quantity_rows":int(c.IsReturnOrAdjustment.sum()),"zero_quantity_rows":int((c.Quantity==0).sum()),
      "negative_price_rows":int((c.UnitPrice<0).sum()),"zero_price_rows":int((c.UnitPrice==0).sum()),
      "positive_sales_rows":len(pos),"positive_sales_value_gbp":str(pos.LineSalesGBP.sum()),
      "positive_sales_with_customer_id":len(known),"positive_sales_value_with_customer_id_gbp":str(known.LineSalesGBP.sum()),
      "positive_sales_value_without_customer_id_gbp":str(pos.loc[pos.CustomerID.isna() | (pos.CustomerID==""),"LineSalesGBP"].sum()),
      "date_min":c.InvoiceDate.min().isoformat(),"date_max":c.InvoiceDate.max().isoformat(),
      "quantity_quantiles":{str(k):float(v) for k,v in c.Quantity.quantile([.5,.95,.99,.999]).items()},
      "unit_price_quantiles_gbp":{str(k):float(v) for k,v in c.UnitPrice.quantile([.5,.95,.99,.999]).items()},
      "cleaned_jsonl":str(target.relative_to(ROOT))}
    (OUT/"quality_report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    lines=["# Generated Dataset Quality Report",""]+[f"- **{k}:** {v}" for k,v in report.items()]
    (OUT/"quality_report.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(f"Raw rows: {raw_n}; cleaned rows: {len(c)}")
    print("Prepared:",target)
    print("Quality report:",OUT/"quality_report.md")

if __name__=="__main__":
    main()
