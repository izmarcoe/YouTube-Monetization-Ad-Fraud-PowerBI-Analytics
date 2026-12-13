USE WAREHOUSE COMPUTE_WH;
USE DATABASE YOUTUBE_LAKEHOUSE_DB;

-- Inspect table sizes
SELECT table_schema, table_name, row_count
FROM information_schema.tables
WHERE table_schema IN ('BRONZE','SILVER','GOLD') ORDER BY 1,2;

SELECT COUNT(DISTINCT raw_payload:id::string) AS videos, COUNT(*) AS snapshots FROM bronze.raw_youtube_api;
SELECT COUNT(DISTINCT raw_payload:event_id::string) AS events, COUNT(*) AS records FROM bronze.raw_clickstream;

-- Fetch report inputs without viewer, device or network identifiers
SELECT * FROM gold.daily_creator_payouts ORDER BY estimated_payout_usd DESC;
SELECT * FROM gold.ad_campaign_performance ORDER BY blocked_fraud_spend_usd DESC;
SELECT * FROM silver.clean_youtube_metrics ORDER BY view_count DESC;
SELECT event_id, video_id, event_type, event_timestamp, ad_cost_usd, watch_time_seconds, video_duration_seconds, 'Verified' AS status, NULL AS fraud_reason
FROM silver.clean_ad_clicks
UNION ALL
SELECT event_id, video_id, event_type, event_timestamp, ad_cost_usd, watch_time_seconds, video_duration_seconds, 'Quarantined', fraud_reason
FROM silver.fraud_quarantine;

-- Check event uniqueness, coverage and dates
WITH events AS (
 SELECT event_id, video_id, event_timestamp, event_type, 'Verified' AS status FROM silver.clean_ad_clicks
 UNION ALL
 SELECT event_id, video_id, event_timestamp, event_type, 'Quarantined' FROM silver.fraud_quarantine
)
SELECT status, event_type, COUNT(*) AS events, COUNT(DISTINCT event_id) AS distinct_ids,
 COUNT_IF(v.video_id IS NULL) AS unmatched, MIN(event_timestamp) AS first_event, MAX(event_timestamp) AS last_event
FROM events e LEFT JOIN silver.clean_youtube_metrics v ON e.video_id=v.video_id
GROUP BY GROUPING SETS ((status,event_type),());

SELECT report_date, SUM(verified_views) AS views, SUM(estimated_payout_usd) AS estimated_usd
FROM gold.daily_creator_payouts GROUP BY report_date;
SELECT SUM(total_events) AS events, SUM(quarantined_bot_events) AS flagged,
 ROUND(100 * SUM(quarantined_bot_events)/NULLIF(SUM(total_events),0),2) AS fraud_pct,
 SUM(blocked_fraud_spend_usd) AS blocked_usd FROM gold.ad_campaign_performance;
