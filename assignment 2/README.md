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
    export MONGODB_URI='mongodb+srv://<db_user>:<password>@<cluster-host>/'
    python scripts/import_to_mongodb.py
    python scripts/run_analysis.py
    streamlit run dashboard/dashboard.py

Windows PowerShell: use $env:MONGODB_URI instead of export. Use your Atlas connection string; do not use a local MongoDB URI for the submitted Atlas run.

Database: OnlineRetailDB. Collection: online_retail_clean. The importer clears and reloads documents in this dedicated collection but preserves the collection itself for Atlas Charts. Do not use it for unrelated data. Never commit database credentials.

## MongoDB Atlas execution and dashboard

The submitted database target is **MongoDB Atlas**, not a temporary local or GitHub-hosted MongoDB server. Add your Atlas connection string as a GitHub repository Actions secret named `MONGODB_URI` (Settings → Secrets and variables → Actions → New repository secret). Do not place credentials in this repository or in chat.

The workflow `.github/workflows/assignment2-verify.yml` is manual-only. After configuring the secret and Atlas Network Access, run **Actions → Assignment 2 — MongoDB Atlas Verification → Run workflow**. It downloads and prepares the UCI source, imports into Atlas, reconciles the imported count, checks customer ID types, executes both MongoDB analysis pipelines and uploads the actual result files.

The official dashboard is one **MongoDB Atlas Charts** dashboard backed by `OnlineRetailDB.online_retail_clean`. Follow `dashboard/atlas_charts_setup.md` to connect the collection and create the six visualizations. The Streamlit script is only an optional local preview, not the Atlas dashboard. Capture screenshots from Atlas Charts for the final submission.

A successful GitHub run requires a valid `MONGODB_URI`, an accessible Atlas cluster, a database user with write permission on `OnlineRetailDB`, and network access for the GitHub runner. The workflow is intentionally not triggered by ordinary pushes, so code edits do not repeatedly fail before the Atlas secret is configured.

## Quality and analysis rules
Cancellation and negative-quantity rows are retained and flagged, but excluded from positive-sales analysis. Missing CustomerID is retained but excluded from customer attribution; its sales value must be reported. Exact duplicate source rows are removed and counted. Extreme values are investigated and retained unless a source error is established. Product costs, margin, stock levels and promotion spend are unavailable. All outputs must be generated from the downloaded workbook and MongoDB; no illustrative values should be presented as actual.

See documentation/ for source, data dictionary, preparation and quality checklist; problem_1_product_performance/ and problem_2_customer_behaviour/ for statements and queries; scripts/ for reproducibility; dashboard/ for the integrated dashboard supporting both business problems. The dashboard is part of this assignment, not a separate third assignment. Verified workbook-derived results and the quality report are in outputs/.

AI-use disclosure: Generative AI assisted with project planning, documentation and query drafting. Dataset preparation, validation and MongoDB outputs must be reproduced and checked using the supplied scripts.