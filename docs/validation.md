# YouTube monetization and ad fraud | Phase 1

Audited December 14, 2026. The December 7 snapshot supports a cross-sectional report. Ad events are simulated and cover 07:44–09:23 UTC. YouTube views are cumulative. There is only one payout report date.

## What passed

- The 188 Bronze video observations represent 48 unique videos. Silver contains 48 videos from 47 creators across six categories. No video failed the positive views, likes range or nonnegative comments checks.
- All 2,000 Bronze event IDs matched Silver exactly once. All events matched a video. Silver contains 1,782 verified and 218 quarantined events.
- All 50 columns across five processed tables had zero SQL nulls. No repeated business keys appeared. Keys are event ID, video ID or report date plus channel ID and category ID for payouts.
- Gold campaign counts and rounded costs matched Silver for all 48 videos. Views, likes and comments matched all 47 payout groups.

## Which events were flagged?

| Event | Total | Flagged | Flagged share |
|---|---:|---:|---:|
| Click | 394 | 144 | 36.55% |
| Skip | 497 | 42 | 8.45% |
| Impression | 1,109 | 32 | 2.89% |
| All | 2,000 | 218 | 10.90% |

Clicks account for 144 of 218 flags. Show the event count alongside each rate. The simulation includes a click-specific rule for watch times under one second, so these rates cannot establish real-world fraud prevalence.

## Power BI model and KPI decisions

1. Use SILVER.CLEAN_YOUTUBE_METRICS as Videos, one row per VIDEO_ID. Keep title, channel, category, publication date and engagement counts. Which creators attract engagement? Divide summed likes plus comments by summed views (116,386,856) for 2.01%.
2. Append the two Silver event tables as Events using the projection in [01_fetch_and_validate.sql](../sql/01_fetch_and_validate.sql). Exclude IP, user agent, session and viewer identifiers. Filter Videos → Events one-to-many by VIDEO_ID. Calculate flagged rows divided by all rows in the selected context. Preserve four decimal places for costs and round only for display.
3. How much simulated spend was flagged? Use Events for all spend visuals. Verified spend is $230.1097 and flagged spend is $29.4720 out of $259.5817. GOLD.AD_CAMPAIGN_PERFORMANCE rounds per video before summing ($230.10 and $29.51). Keep it for reconciliation only.
4. Which creators have the largest estimated payouts? Use GOLD.DAILY_CREATOR_PAYOUTS on a creator summary page. Sum ESTIMATED_PAYOUT_USD ($407,354.04 at $3.50 per thousand views). Label this a cumulative snapshot estimate. Use distinct shared channel and category dimensions to filter Videos and payouts. Keep video filters off the payout visual because payouts have no video key. Never subtract simulated spend from estimated payouts.

## Repeat the audit

Run [the fetch script](../sql/01_fetch_and_validate.sql) then [the quality checks](../sql/02_quality.sql) in Snowflake. The null checks assume the current column counts. Update those counts if the schema changes. The [processed snapshot](../backup/2026-12-14/) supports offline analysis. Keep raw inputs and credentials outside source control.
