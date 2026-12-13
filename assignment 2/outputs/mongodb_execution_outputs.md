# MongoDB Atlas execution evidence — pending

The earlier GitHub Actions run executed against a temporary MongoDB service, not the user's Atlas cluster. It is therefore not accepted as MongoDB Atlas evidence.

The previous customer analysis also used an incomplete missing-ID filter. The Atlas analysis runner and customer queries have now been corrected to include only non-empty BSON string CustomerID values and to reconcile attributed plus unattributed positive-sale lines.

**Regenerate this file only after the manual workflow succeeds against Atlas.**

Steps:
1. Add the Atlas connection string as GitHub Actions secret `MONGODB_URI`.
2. Configure Atlas Network Access for the GitHub-hosted runner.
3. Run **Actions → Assignment 2 — MongoDB Atlas Verification**.
4. Download the workflow artifact; it contains the fresh Atlas-generated output files.
