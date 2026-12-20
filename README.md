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

## Power BI report

The Power BI Project is under [powerbi/](powerbi/). It contains the Snowflake-connected semantic model and report definition used to build the four-page report.

An independent [AI concept mockup](ai_concept/index.html) is included for visual comparison only. It is a static design reference and does not connect to Snowflake or replace the Power BI report.
