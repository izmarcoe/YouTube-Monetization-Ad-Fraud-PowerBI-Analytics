# Dashboard export

[Open the four-page dashboard PDF](YouTube%20Monetization%20%26%20Ad%20Fraud%20Analytics.pdf)

The export contains Executive Overview, Creator Monetization, Ad Fraud Analytics, and Video Performance pages. It uses the processed snapshot under `backup/2026-12-14/` and labels the snapshot date as December 7, 2026.

Rebuild it from the project root with:

```powershell
python reports/build_dashboard_export.py
```

The PDF is a static portfolio export. The checked-in Power BI report definition under `powerbi/YouTube Analytics.Report/report.json` has no visual containers, so this PDF is not an interactive Power BI source file.
