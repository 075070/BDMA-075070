# Problem 2 — Atlas execution output pending

The earlier output came from a temporary MongoDB service and contained an incorrect customer-ID attribution filter. The query and analysis scripts have been corrected to treat only non-empty BSON string CustomerID values as identified customers; null, missing and non-string IDs are grouped as unattributed.

Run the manual **Assignment 2 — MongoDB Atlas Verification** workflow after configuring the `MONGODB_URI` repository secret. The workflow artifact will contain fresh Atlas results and the positive-sales attribution reconciliation.
