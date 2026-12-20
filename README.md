# YouTube-Monetization-Ad-Fraud-PowerBI-Analytics
Interactive Power BI dashboards analyzing YouTube creator monetization, engagement, ad fraud, and advertising spend using Snowflake-transformed data, DAX measures, and dimensional modeling.

## Phase 1 complete · Power BI development pending

This project uses a December 7, 2026 snapshot of YouTube metrics and simulated ad activity. Silver retains the latest video counts and Gold replaces its summaries on each run. The resulting payout estimate uses cumulative views. Daily growth and earnings cannot be inferred.

- [Business questions, scope and acceptance criteria](docs/business_requirements.md)
- [Dictionary of all 50 source fields](docs/data_dictionary.md)
- [Validation results and proposed model](docs/validation.md)
- [Snowflake evidence](docs/snowflake/README.md) and [worksheet](sql/00_snowsight.sql)

### Local backup

The [backup folder](backup/2026-12-14/) contains five UTF-8 CSV files and manifest.json with column order, row counts and SHA-256 hashes. December 14 is the export date. The CSVs include simulated viewer, session and network identifiers. Original screenshots remain local.

For offline work, import each CSV via Power Query Text/CSV, apply the dictionary types and remove simulation identifiers before loading. Append verified and quarantined events with a status column. Preserve the original files for reconciliation. This is a snapshot of processed rows only, without database objects or history.

## Power BI report and portfolio comparison

The Power BI Project is under [powerbi/](powerbi/). The exported [PDF report](reports/YouTube%20Monetization%20%26%20Ad%20Fraud%20Analytics.pdf) is the primary portfolio reference for the four-page implementation.

The separate [AI concept dashboard](ai_concept/four-page.html) is my portfolio-ready four-page visual reference. Open it in a browser to compare the same four sections. It is static, does not connect to Snowflake, and does not replace the Power BI report. See the [report comparison](reports/README.md) for the distinction.

### Repository safety

Credentials, `.env` files, private keys, Power BI cache files, temporary renders, and local Snowflake screenshots are excluded by `.gitignore`. Never commit passwords or connection secrets. The committed backup contains simulated identifiers from the source dataset and should be reviewed before public redistribution.
