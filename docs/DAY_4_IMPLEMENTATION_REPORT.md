# Day 4 implementation report

Date: 4 December 2026. Existing working tree preserved; pre-Day4 checkpoint was created at `/tmp/citymind_before_day4.tar.gz` (12,487,363 bytes). That temporary checkpoint was removed by an execution-environment reset; the completed submission ZIP is the retained recovery copy. Original classifier/KMeans/NLP and valid forecasting artifacts were reused; no Day4 retraining. The source working tree was inspected before packaging; `.git` remains intact locally and is excluded only from submission.

Initial tests: **161 passed, 0 failed, 0 skipped**,27 warnings,101.77seconds. Final tests: **175 passed, 0 failed, 0 skipped in 153.38 seconds**,32 warnings. Full evidence: `reports/upgrade/day4_baseline_pytest.log`, `day4_final_pytest.log`, `day4_original_checks.json` and associated logs. Earlier report-specific run:11 passed; final suite adds sanitized daily fallback and verification CLI checks. Initial CLI smoke exposed a missing json import, corrected and regression-tested. Browser direct radio-input clicks initially hit styled labels; automation was corrected to click visible labels. Neither issue is concealed as a successful first run.

## Implementation

Implemented `src/upgrade/report_generator.py` with immutable capture → PDF/CSV/JSON rendering. Report generation is explicit and read-only. Uses a captured validated weekly series, model bundle, ledger read and actual historical evaluation/calibration/context artifacts; anomaly/drift use the same observed series. Hashes before/after capture detect concurrent artifact changes. Version-incompatible evaluation/context is unavailable, not silently mixed. The report keeps training/evaluation provenance distinct from current observation and issue timestamps.

ReportLab5.1.3 produces PDF bytes in memory, with embedded DejaVu Unicode fonts/license, navy/gold headings, repeated table headers, automatic pagination/page numbers, vector historical/forecast and reliability charts. PDF includes identification, executive summary, dataset, selected forecast/interval/baselines, all8 horizon errors/coverage/width/skills, live vs replay verification, calibration, anomalies, drift, context, limitations and references. No raw individual incident records or automatic enforcement decisions.

CSV exports flatten forecast, horizon metrics, forecast history, verification summaries, recent anomaly observations, drift and context; empty files retain explicit schema. JSON serializes strict standard primitives, missing/nonfinite values null. Every export carries one captured report ID/snapshot. PDF rounds display values to3 decimals; CSV/JSON retain numeric precision. No misleading regression accuracy percentage is created.

UI: **Overview → Citywide incident-volume forecast · research estimate → Reports & Downloads**. Generate Report creates one bundle, then Download PDF/JSON and separately named CSV buttons serve it. Target/model/snapshot changes disable old downloads. Capture timestamp distinguishes later ledger changes; regenerate to include them. Generation failure clears old downloads and shows an error. Ordinary reruns neither regenerate PDF nor train/contact a source. `CITYMIND_UPGRADE_REPORTS=0` disables the addition. Seven PAGES/NAV_ICONS, CSS/assets/theme retained.

New verification CLI supports explicit `--verify` and read-only `--summary`/`--db`. Drift accepts captured bundle/ledger/metrics inputs so export results cannot reread incompatible state mid-report. Sanitized real daily totals provide an offline daily-model fallback when incident-level records are deliberately absent from the submission. The working project still prefers its synchronized incident ledger.

## Files

Created: report_generator.py; test_upgrade_reports.py; assets/report_fonts and license; data/upgrade/daily_counts.parquet + manifest; requested final documentation, actual screenshot evidence, generated PDF/JSON/CSVs, artifact manifest and submission ZIP. Modified: app.py (additive report panel), requirements.txt (ReportLab), requirements-dev.txt (PDF/browser verification tools), src/upgrade/drift.py (snapshot injection), verification.py (CLI), src/forecast.py (sanitized daily fallback), README and navigation guide. No unrelated user changes were reverted.

## Commands and actual artifacts

```bash
python -m src.upgrade.report_generator
python -m src.upgrade.report_generator --target 2026-12-07 --output reports/upgrade/weekly_report.pdf
python -m src.upgrade.verification --summary
python -m pytest -q
```

Actual sample files: reports/upgrade/weekly_report.pdf, weekly_report.json, weekly_report_forecast.csv, weekly_report_horizon_evaluation.csv, weekly_report_forecast_history.csv, weekly_report_verification_summary.csv, weekly_report_anomalies.csv, weekly_report_drift.csv, weekly_report_context.csv. Browser-downloaded versions are separately preserved in docs/evidence with their own report IDs/timestamps. They are separate captures, not required to have identical issue timestamps.

## Verification and blockers

PDF opened with pypdf, actual first page rendered with pdftoppm; Unicode and long repeated tables tested. Real Playwright browser downloaded PDF,CSV,JSON and visited all seven pages without Streamlit exceptions. Desktop1440px and mobile390px captures exist; all seven mobile document widths equal390px (no page-level horizontal overflow). Selected report/mobile/PDF screenshots were visually inspected; this is not a blanket claim of exhaustive human UI testing. Test log text is authentic evidence; no fake terminal screenshot was created.

Fresh Python3.12 environment installed pinned runtime dependencies successfully; sanitized staged project loaded offline and generated a real PDF, with 3,241 daily observed aggregate rows and no app exceptions. External network access was denied during offline smoke; a live API request is not required to launch. Raw rebuild dependencies were separately installed to attempt original phase checks. Exact original-check outcomes are in day4_original_checks.json.

Unresolved evidence: independently labeled genuine source outages; trustworthy historical training-duration logs. Synthetic stress tests and current runtime measurements cannot replace them. Weather's explicitly permitted calendar fallback is valid. Historical training-time disclosure satisfies the explicit Section12 fallback; only real-outage validation remains a mandatory evidence blocker. Do not silently count that unresolved evidence as complete. Full details: KNOWN_LIMITATIONS.md.

Final packaging regression: a sanitized installation preserves its historical daily totals after a partial new incident-ledger sync. New daily weeks are accepted only when ledger totals reconcile with the published complete weekly snapshot, including genuine published zero weeks; missing/unreconciled weeks are rejected. This is covered by the final175-test run.

Original checks2–9: **8 passed, 0 remaining failures**. Initial check-copy root-module omissions and missing geospatial development packages were corrected before rerunning. All original gate outputs were generated in an isolated copy, preserving working historical reports.
