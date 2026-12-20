# Snowflake documentation

Run [the worksheet](../../sql/00_snowsight.sql) in your own Snowsight session with read access and warehouse usage. The final statement returns the event summary. The script reads current data. It does not restore the December 7 dataset.

## Original captures (local only)

Use capture 08 as the primary evidence of the Power BI connection. Navigator displays all three Silver and both Gold tables selected in YOUTUBE_LAKEHOUSE_DB and returns a preview of CLEAN_AD_CLICKS. A completed import or refresh needs separate evidence.

The originals folder is excluded from Git. Redact the Snowflake hostname and session identifiers before publication.

| File under originals/ | What it shows |
|---|---|
| 01-home.png | Snowflake home and recent pipeline files |
| 02-gold-preview.png | Top ten payouts and campaign preview SQL |
| 03-inventory.png | Seven tables across Bronze, Silver and Gold |
| 04-columns.png | Column discovery with 50 rows, partially visible |
| 05-query-history.png | Successful connector execution. Browser access to the results was denied |
| 06-power-bi-snowflake-connection.png | Server and warehouse setup |
| 07-power-bi-navigator.png | Database discovery after sign-in |
| 08-power-bi-table-preview.png | Primary connection evidence showing table selection and returned rows |

## December 7 snapshot verified December 14, 2026

These values came from the connector query. They are not visible in the query history screenshot.

| Simulated events | Total | Verified | Flagged | Flagged rate | Blocked USD |
|---|---:|---:|---:|---:|---:|
| Impressions | 1,109 | 1,077 | 32 | 2.89% | 4.71 |
| Skips | 497 | 455 | 42 | 8.45% | 5.52 |
| Clicks | 394 | 250 | 144 | 36.55% | 19.25 |
| All | 2,000 | 1,782 | 218 | 10.90% | 29.47 |

The total uses unrounded costs. Displayed subtotals differ by one cent. See [Phase 1](../validation.md) for model decisions.
