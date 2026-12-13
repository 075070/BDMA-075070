# Assignment 2 — Two Business Problems, Analysed With Queries

Course: BDMA | Individual | 15 marks

Dataset: UCI Online Retail (ID 352), different from Assignment 1 Hospital Appointments.

Business problems:
1. Product performance and revenue concentration: identify products contributing most to positive sales value, with units and invoice reach.
2. Customer purchasing behaviour: compare one-time and repeat identified customers and their sales contribution.

The dashboard is part of the overall project and is not a separate third individual assignment.

## Source and attribution
UCI Machine Learning Repository, Online Retail, creator Daqing Chen. Period 1 Dec 2010–9 Dec 2011; UCI reports 541,909 invoice-line records. CC BY 4.0. DOI: https://doi.org/10.24432/C5BW33. Source: https://archive.ics.uci.edu/dataset/352/online+retail

One record represents one product line on an invoice. InvoiceNo beginning with C denotes a cancellation. Currency is GBP. Sales value is Quantity multiplied by UnitPrice; it is not profit.

## Reproduce
Python 3.10+:

    pip install -r requirements.txt
    python scripts/download_and_prepare.py
    export MONGODB_URI='mongodb://localhost:27017'
    python scripts/import_to_mongodb.py
    python scripts/run_analysis.py
    streamlit run dashboard/dashboard.py

Windows PowerShell: use $env:MONGODB_URI instead of export.

Database: OnlineRetailDB. Collection: online_retail_clean. Import replaces this collection; do not use it if it contains unrelated data. Never commit database credentials.

## Automated execution verification

The repository includes a GitHub Actions workflow at `.github/workflows/assignment2-verify.yml`. It starts a temporary MongoDB 7 service, downloads and prepares the official UCI workbook, imports the cleaned invoice-line documents, executes the MongoDB aggregation pipelines, starts the Streamlit dashboard and captures a browser screenshot. The workflow saves its generated evidence in `outputs/` and uploads a downloadable run artifact.

Open the repository's **Actions** tab and select **Assignment 2 — MongoDB and Dashboard Verification** to inspect the run status and logs. A passing run is required before treating the automated MongoDB and dashboard execution evidence as verified. The temporary CI database is not the user's personal MongoDB instance.

## Quality and analysis rules
Cancellation and negative-quantity rows are retained and flagged, but excluded from positive-sales analysis. Missing CustomerID is retained but excluded from customer attribution; its sales value must be reported. Exact duplicate source rows are removed and counted. Extreme values are investigated and retained unless a source error is established. Product costs, margin, stock levels and promotion spend are unavailable. All outputs must be generated from the downloaded workbook and MongoDB; no illustrative values should be presented as actual.

See documentation/ for source, data dictionary, preparation and quality checklist; problem_1_product_performance/ and problem_2_customer_behaviour/ for statements and queries; scripts/ for reproducibility; dashboard/ for the integrated dashboard supporting both business problems. The dashboard is part of this assignment, not a separate third assignment. Verified workbook-derived results and the quality report are in outputs/.

AI-use disclosure: Generative AI assisted with project planning, documentation and query drafting. Dataset preparation, validation and MongoDB outputs must be reproduced and checked using the supplied scripts.