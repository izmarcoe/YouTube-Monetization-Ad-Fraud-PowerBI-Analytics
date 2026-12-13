USE DATABASE YOUTUBE_LAKEHOUSE_DB;

-- Count null cells across all columns and duplicate business keys
SELECT 'silver.clean_youtube_metrics' AS source_table, COUNT(*) AS total_rows,
       SUM(11 - ARRAY_SIZE(OBJECT_KEYS(OBJECT_CONSTRUCT(*)))) AS null_cells,
       COUNT(*) - COUNT(DISTINCT video_id) AS repeated_or_missing_keys
FROM silver.clean_youtube_metrics
UNION ALL
SELECT 'silver.clean_ad_clicks' AS source_table, COUNT(*) AS total_rows,
       SUM(11 - ARRAY_SIZE(OBJECT_KEYS(OBJECT_CONSTRUCT(*)))) AS null_cells,
       COUNT(*) - COUNT(DISTINCT event_id) AS repeated_or_missing_keys
FROM silver.clean_ad_clicks
UNION ALL
SELECT 'silver.fraud_quarantine' AS source_table, COUNT(*) AS total_rows,
       SUM(11 - ARRAY_SIZE(OBJECT_KEYS(OBJECT_CONSTRUCT(*)))) AS null_cells,
       COUNT(*) - COUNT(DISTINCT event_id) AS repeated_or_missing_keys
FROM silver.fraud_quarantine
UNION ALL
SELECT 'gold.ad_campaign_performance' AS source_table, COUNT(*) AS total_rows,
       SUM(7 - ARRAY_SIZE(OBJECT_KEYS(OBJECT_CONSTRUCT(*)))) AS null_cells,
       COUNT(*) - COUNT(DISTINCT video_id) AS repeated_or_missing_keys
FROM gold.ad_campaign_performance
UNION ALL
SELECT 'gold.daily_creator_payouts' AS source_table, COUNT(*) AS total_rows,
       SUM(10 - ARRAY_SIZE(OBJECT_KEYS(OBJECT_CONSTRUCT(*)))) AS null_cells,
       COUNT(*) - COUNT(DISTINCT report_date, channel_id, category_id) AS repeated_or_missing_keys
FROM gold.daily_creator_payouts;

WITH events AS (
 SELECT event_id, video_id FROM silver.clean_ad_clicks
 UNION ALL
 SELECT event_id, video_id FROM silver.fraud_quarantine
), raw AS (
 SELECT raw_payload:event_id::string AS event_id FROM bronze.raw_clickstream
)
SELECT COUNT(*) AS joined_rows, COUNT(DISTINCT e.event_id) AS unique_events,
 SUM(IFF(r.event_id IS NULL OR e.event_id IS NULL,1,0)) AS unmatched_ids,
 SUM(IFF(v.video_id IS NULL,1,0)) AS missing_videos
FROM raw r FULL JOIN events e USING(event_id)
LEFT JOIN silver.clean_youtube_metrics v ON e.video_id=v.video_id;

SELECT event_type, COUNT(*) AS events, SUM(flagged) AS quarantined,
 ROUND(100*AVG(flagged),2) AS flagged_pct, ROUND(SUM(cost),4) AS spend
FROM (
 SELECT event_type, 0 AS flagged, ad_cost_usd AS cost FROM silver.clean_ad_clicks
 UNION ALL
 SELECT event_type, 1, ad_cost_usd FROM silver.fraud_quarantine
) GROUP BY ROLLUP(event_type);

SELECT COUNT(DISTINCT channel_id), COUNT(DISTINCT category_id),
 SUM(view_count), ROUND(100*SUM(like_count+comment_count)/SUM(view_count),2),
 SUM(IFF(view_count<=0 OR like_count NOT BETWEEN 0 AND view_count OR comment_count<0,1,0))
FROM silver.clean_youtube_metrics;

SELECT ROUND(SUM(ad_cost_usd),4) FROM silver.fraud_quarantine;
SELECT ROUND(SUM(ad_cost_usd),4) FROM silver.clean_ad_clicks;
