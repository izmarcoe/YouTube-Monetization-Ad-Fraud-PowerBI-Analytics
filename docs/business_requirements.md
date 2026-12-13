# Report scope and acceptance criteria

The proposed Power BI report helps a creator analytics team compare reach and engagement and an ad operations team investigate flagged simulated traffic. Show **December 7, 2026 snapshot** on every page.

| Page | Decision | Required measures and filters |
|---|---|---|
| Overview | Assess reach and traffic quality | Views, engagement, estimated payout, event count, flagged share and blocked cost by category and channel |
| Creator monetization | Identify creators with high modeled payouts | Rank channels by estimated USD and show views and share of selected payouts |
| Ad fraud | Prioritize event types and flag reasons for review | Show flagged counts, rates and costs by event type. Break down flagged counts and costs by reason |
| Video performance | Find high-reach videos and inspect their traffic | Filter by channel, category and video. Show views, engagement and verified versus flagged events |

## Why historical trends are out of scope

The four raw batches repeat video observations on the same date. Silver updates each video in place. Gold rebuilds the payout table with the run date and applies $3.50 per 1,000 cumulative views. The campaign summary has no date. The simulated events cover about 99 minutes on December 7. Publication dates describe when videos appeared, not when views accrued.

There is no previous daily baseline for measuring new views, earnings or growth. Adding up repeated observations would double-count views. Compare creators and videos within this snapshot. Keep the pipeline unchanged. A future daily analysis would require retained dated observations and changes between comparable snapshots.

## Acceptance checks

- With filters cleared, reconcile to [the audit](validation.md). Expect 116,386,856 views, 2.01% engagement, $407,354.04 modeled payout, 218 of 2,000 events flagged and $29.47 blocked.
- Calculate ratios from summed counts. Return blank for a zero denominator. A click-only selection must give 144 of 394 flagged (36.55%). A reason selection must not reduce the denominator to only flagged rows.
- A video selection filters events. Only channel and category selections apply to creator payouts. Never add simulated ad costs to payouts or describe the estimates as actual income.
- Exclude viewer, session, IP and user-agent fields from report imports. Review embedded data before distribution.
