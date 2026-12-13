# Snowflake data dictionary

Import identifiers and category codes as text. Keep costs to four decimal places before display rounding. TIMESTAMP_NTZ fields have no embedded time zone. Use the source types below when loading local CSVs.

## SILVER.CLEAN_AD_CLICKS

1782 rows · One row per verified event.

| Column | Snowflake type | Meaning |
|---|---|---|
| EVENT_ID | TEXT | Event identifier |
| VIDEO_ID | TEXT | Video identifier linking to Videos |
| SESSION_ID | TEXT | Simulated session identifier, omit |
| VIEWER_ID | TEXT | Simulated viewer identifier, omit |
| IP_ADDRESS | TEXT | Network address, omit |
| USER_AGENT | TEXT | Client signature, omit |
| EVENT_TYPE | TEXT | Impression, skip or ad click |
| WATCH_TIME_SECONDS | FLOAT | Observed watch time in seconds |
| VIDEO_DURATION_SECONDS | FLOAT | Simulated duration in seconds |
| AD_COST_USD | FLOAT | Simulated event cost in USD |
| EVENT_TIMESTAMP | TIMESTAMP_TZ | Time of event with offset |

## SILVER.FRAUD_QUARANTINE

218 rows · One row per flagged event.

| Column | Snowflake type | Meaning |
|---|---|---|
| EVENT_ID | TEXT | Event identifier |
| VIDEO_ID | TEXT | Video identifier linking to Videos |
| IP_ADDRESS | TEXT | Network address, omit |
| USER_AGENT | TEXT | Client signature, omit |
| EVENT_TYPE | TEXT | Impression, skip or ad click |
| WATCH_TIME_SECONDS | FLOAT | Observed watch time in seconds |
| VIDEO_DURATION_SECONDS | FLOAT | Simulated duration in seconds |
| AD_COST_USD | FLOAT | Simulated event cost in USD |
| EVENT_TIMESTAMP | TIMESTAMP_TZ | Time of event with offset |
| FRAUD_REASON | TEXT | First matching flag rule |
| QUARANTINED_AT | TIMESTAMP_NTZ | Quarantine processing time |

## SILVER.CLEAN_YOUTUBE_METRICS

48 rows · One row per video.

| Column | Snowflake type | Meaning |
|---|---|---|
| VIDEO_ID | TEXT | Video identifier |
| TITLE | TEXT | Video title |
| CHANNEL_ID | TEXT | Creator identifier |
| CHANNEL_TITLE | TEXT | Channel display name |
| CATEGORY_ID | TEXT | YouTube category code |
| PUBLISHED_AT | TIMESTAMP_TZ | Publication timestamp with offset |
| VIEW_COUNT | NUMBER | Cumulative views |
| LIKE_COUNT | NUMBER | Cumulative likes |
| COMMENT_COUNT | NUMBER | Cumulative comments |
| DURATION_ISO | TEXT | ISO 8601 duration |
| UPDATED_AT | TIMESTAMP_NTZ | Silver update time |

## GOLD.AD_CAMPAIGN_PERFORMANCE

48 rows · One row per video.

| Column | Snowflake type | Meaning |
|---|---|---|
| VIDEO_ID | TEXT | Video identifier |
| VERIFIED_EVENTS | NUMBER | Accepted events |
| QUARANTINED_BOT_EVENTS | NUMBER | Flagged events |
| TOTAL_EVENTS | NUMBER | All events |
| FRAUD_RATE_PCT | NUMBER | Flagged percentage, recalculate for totals |
| VERIFIED_AD_SPEND_USD | FLOAT | Accepted cost rounded per video |
| BLOCKED_FRAUD_SPEND_USD | FLOAT | Flagged cost rounded per video |

## GOLD.DAILY_CREATOR_PAYOUTS

47 rows · One row per report date, channel and category.

| Column | Snowflake type | Meaning |
|---|---|---|
| REPORT_DATE | DATE | Build date |
| CHANNEL_ID | TEXT | Creator identifier |
| CHANNEL_TITLE | TEXT | Channel display name |
| CATEGORY_ID | TEXT | YouTube category code |
| TOTAL_VIDEOS | NUMBER | Distinct videos |
| VERIFIED_VIEWS | NUMBER | Cumulative views from Silver |
| TOTAL_LIKES | NUMBER | Cumulative likes |
| TOTAL_COMMENTS | NUMBER | Cumulative comments |
| ENGAGEMENT_RATE_PCT | NUMBER | Likes plus comments as percentage of views |
| ESTIMATED_PAYOUT_USD | NUMBER | Estimated cumulative USD at fixed RPM |
