# YouTube Monetization & Ad-Fraud Power BI Analytics

![Power BI](https://img.shields.io/badge/Power_BI-Desktop-F2C811?style=flat&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-Measures-4B9CD3?style=flat)
![Snowflake](https://img.shields.io/badge/Snowflake-Data_Warehouse-29B5E8?style=flat&logo=snowflake&logoColor=white)
![Power Query](https://img.shields.io/badge/Power_Query-ETL-5B2D90?style=flat)
![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)

An end-to-end business intelligence project that turns Snowflake-transformed YouTube metrics and simulated advertising telemetry into an interactive Power BI report.

This repository is the analytics companion to the [YouTube Monetization & Ad-Fraud ELT Pipeline](https://github.com/izmarcoe/YouTube-Monetization-Ad-Fraud-ELT-Pipeline).

---

## 1. What This Project Does (In Plain English)

The ELT pipeline prepares the data. This project turns the processed data into business reporting for creator monetization, video engagement, advertising activity, and suspected ad fraud.

1. Which creators have the highest modeled payouts?
2. Which videos and categories attract the most views and engagement?
3. How many advertising events were quarantined as suspicious?
4. Which fraud rules and event types contribute most to the problem?

## 2. How the Analytics Model Works

~~~text
[Snowflake Silver + Gold] -> [Power Query] -> [Dimensional Model]
                                      -> [DAX Measures]
                                      -> [Four-Page Power BI Report]
~~~

### Four report pages

* **Executive Overview**
* **Creator Monetization**
* **Ad Fraud Analytics**
* **Video Performance**

This project uses a December 7, 2026 snapshot of YouTube metrics and simulated ad activity. Silver retains the latest video counts and Gold replaces its summaries on each run. The resulting payout estimate uses cumulative views. Daily growth and earnings cannot be inferred.

- [Business questions, scope and acceptance criteria](docs/business_requirements.md)
- [Dictionary of all 50 source fields](docs/data_dictionary.md)
- [Validation results and proposed model](docs/validation.md)
- [Snowflake evidence](docs/snowflake/README.md) and [worksheet](sql/00_snowsight.sql)

### Local backup

The [backup folder](backup/2026-12-14/) contains five UTF-8 CSV files and manifest.json with column order, row counts and SHA-256 hashes. December 14 is the export date. The CSVs include simulated viewer, session and network identifiers. Original screenshots remain local.

For offline work, import each CSV via Power Query Text/CSV, apply the dictionary types and remove simulation identifiers before loading. Append verified and quarantined events with a status column. Preserve the original files for reconciliation. This is a snapshot of processed rows only, without database objects or history.

## Power BI report

The Power BI Project is under [powerbi/](powerbi/). The exported [PDF report](reports/YouTube%20Monetization%20%26%20Ad%20Fraud%20Analytics.pdf) is included for documentation of the four-page implementation.

See [reports/README.md](reports/README.md) for the report structure and portfolio guidance.

### Repository safety

Credentials, `.env` files, private keys, Power BI cache files, temporary renders, and local Snowflake screenshots are excluded by `.gitignore`. Never commit passwords or connection secrets. The committed backup contains simulated identifiers from the source dataset and should be reviewed before public redistribution.
