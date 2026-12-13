"""Integrated Assignment 2 dashboard. Run: streamlit run dashboard/dashboard.py"""
from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data"/"processed"/"online_retail_clean.jsonl"

st.set_page_config(page_title="Online Retail — Assignment 2",layout="wide")
st.title("Online Retail — Assignment 2 Dashboard (Local Preview)")
st.caption("Optional local preview only. The official submitted dashboard is built in MongoDB Atlas Charts; see atlas_charts_setup.md.")

if not DATA.exists():
    st.error("Prepared JSONL not found. Run: python scripts/download_and_prepare.py")
    st.stop()

df=pd.read_json(DATA,lines=True)
sales=df[df["IsPositiveSale"]].copy()
sales["LineSalesGBP"]=pd.to_numeric(sales["LineSalesGBP"])
sales["CustomerID"]=sales["CustomerID"].astype("string")
identified=sales[sales.CustomerID.notna() & (sales.CustomerID!="")]

c1,c2,c3,c4=st.columns(4)
c1.metric("Cleaned records",f"{len(df):,}")
c2.metric("Positive sales lines",f"{len(sales):,}")
c3.metric("Positive sales value",f"£{sales.LineSalesGBP.sum():,.2f}")
c4.metric("Identified customers",f"{identified.CustomerID.nunique():,}")

st.header("Business Problem 1 — Product performance")
products=(sales.groupby("StockCode",dropna=False)
          .agg(Description=("Description","first"),SalesValueGBP=("LineSalesGBP","sum"),
               Units=("Quantity","sum"),InvoiceReach=("InvoiceNo","nunique"))
          .reset_index().sort_values("SalesValueGBP",ascending=False))
products["ContributionPct"]=products.SalesValueGBP/sales.LineSalesGBP.sum()*100
left,right=st.columns([1.4,1])
with left:
    st.plotly_chart(px.bar(products.head(15).sort_values("SalesValueGBP"),
        x="SalesValueGBP",y="StockCode",orientation="h",hover_data=["Description","Units","InvoiceReach"],
        title="Top 15 item codes by positive sales value"),use_container_width=True)
with right:
    st.dataframe(products.head(15),use_container_width=True,hide_index=True)
top20=products.head(20).SalesValueGBP.sum()/sales.LineSalesGBP.sum()*100
st.info(f"Top 20 item codes contribute {top20:.2f}% of positive sales value. Sales value is not profit.")

st.header("Business Problem 2 — Customer purchase behaviour")
cust=(identified.groupby("CustomerID")
      .agg(SalesValueGBP=("LineSalesGBP","sum"),Units=("Quantity","sum"),
           InvoiceCount=("InvoiceNo","nunique")).reset_index())
cust["Segment"]=cust.InvoiceCount.ge(2).map({True:"Repeat",False:"One-time"})
segments=(cust.groupby("Segment").agg(Customers=("CustomerID","nunique"),
          SalesValueGBP=("SalesValueGBP","sum")).reset_index())
segments["AverageSalesPerCustomerGBP"]=segments.SalesValueGBP/segments.Customers
a,b=st.columns(2)
with a:
    st.plotly_chart(px.bar(segments,x="Segment",y="Customers",color="Segment",title="One-time vs repeat customer count"),use_container_width=True)
with b:
    st.plotly_chart(px.bar(segments,x="Segment",y="SalesValueGBP",color="Segment",title="Sales value by customer segment"),use_container_width=True)
st.dataframe(segments,use_container_width=True,hide_index=True)

missing=sales[sales.CustomerID.isna() | (sales.CustomerID=="")]
known_value=identified.LineSalesGBP.sum()
missing_value=missing.LineSalesGBP.sum()
st.metric("Share of positive sales value without CustomerID",f"{missing_value/sales.LineSalesGBP.sum()*100:.2f}%")
st.plotly_chart(px.pie(values=[known_value,missing_value],names=["Identified CustomerID","CustomerID missing"],
                       title="Customer attribution coverage"),use_container_width=True)

st.header("Supporting view — Monthly sales trend")
sales["InvoiceDate"]=pd.to_datetime(sales["InvoiceDate"])
monthly=(sales.set_index("InvoiceDate").resample("MS").agg(SalesValueGBP=("LineSalesGBP","sum"),
         Units=("Quantity","sum")).reset_index())
st.plotly_chart(px.line(monthly,x="InvoiceDate",y="SalesValueGBP",markers=True,
                        title="Monthly positive sales value (£)"),use_container_width=True)

st.caption("Cancellations, negative quantities and zero/negative unit-price rows are retained in the cleaned dataset but excluded from positive-sale charts. Missing CustomerID rows are excluded only from customer-level grouping. Historical data: Dec 2010–Dec 2011.")
