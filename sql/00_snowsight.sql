USE WAREHOUSE COMPUTE_WH;
USE DATABASE YOUTUBE_LAKEHOUSE_DB;

SELECT table_schema, table_name, row_count, last_altered
FROM information_schema.tables
WHERE table_schema IN ('BRONZE','SILVER','GOLD')
ORDER BY 1,2;

SELECT table_schema, table_name, ordinal_position, column_name, data_type, is_nullable
FROM information_schema.columns
WHERE table_schema IN ('SILVER','GOLD')
ORDER BY 1,2;

SELECT * FROM gold.daily_creator_payouts ORDER BY estimated_payout_usd DESC LIMIT 10;
SELECT * FROM gold.ad_campaign_performance ORDER BY fraud_rate_pct DESC LIMIT 10;

SELECT fraud_reason, COUNT(*) AS flagged_events, ROUND(SUM(ad_cost_usd),2) AS blocked_usd
FROM silver.fraud_quarantine GROUP BY fraud_reason ORDER BY flagged_events DESC;

/* Power BI Phase 1 audit summary */
WITH events AS (
 SELECT event_type, event_id, video_id, 0 AS flagged, ad_cost_usd FROM silver.clean_ad_clicks
 UNION ALL
 SELECT event_type, event_id, video_id, 1, ad_cost_usd FROM silver.fraud_quarantine
)
SELECT COALESCE(event_type,'ALL EVENTS') AS event_group,
 COUNT(*) AS events, COUNT(DISTINCT event_id) AS unique_ids,
 COUNT(*)-COUNT(v.video_id) AS missing_videos,
 SUM(1-flagged) AS verified, SUM(flagged) AS quarantined,
 ROUND(100*AVG(flagged),2) AS flagged_pct,
 ROUND(SUM(flagged*ad_cost_usd),2) AS blocked_usd
FROM events e LEFT JOIN silver.clean_youtube_metrics v ON e.video_id=v.video_id
GROUP BY ROLLUP(event_type) ORDER BY events DESC;
