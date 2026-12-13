# Integrated Assignment 2 Dashboard

The dashboard supports the two business problems in this assignment; it is not a separate third assignment.

## Run locally

1. Complete the dataset preparation steps in the main README.
2. Install requirements: `pip install -r requirements.txt`
3. Run: `streamlit run dashboard/dashboard.py`

The dashboard displays product sales value, units and invoice reach; one-time/repeat customer counts and sales value; missing CustomerID sales share; and monthly positive sales trend.

The dashboard uses the same prepared JSONL dataset and positive-sale definition as the MongoDB analysis. Sales value is not profit. Missing CustomerID is shown explicitly.
