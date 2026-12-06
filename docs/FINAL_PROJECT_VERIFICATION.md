# Final project verification

Date: 4 December 2026. Existing working tree preserved; pre-Day4 checkpoint was created at `/tmp/citymind_before_day4.tar.gz` (12,487,363 bytes). That temporary checkpoint was removed by an execution-environment reset; the completed submission ZIP is the retained recovery copy. Original classifier/KMeans/NLP and valid forecasting artifacts were reused; no Day4 retraining. The source working tree was inspected before packaging; `.git` remains intact locally and is excluded only from submission.

Initial tests: **161 passed, 0 failed, 0 skipped**,27 warnings,101.77seconds. Final tests: **175 passed, 0 failed, 0 skipped in 153.38 seconds**,32 warnings. Full evidence: `reports/upgrade/day4_baseline_pytest.log`, `day4_final_pytest.log`, `day4_original_checks.json` and associated logs. Earlier report-specific run:11 passed; final suite adds sanitized daily fallback and verification CLI checks. Initial CLI smoke exposed a missing json import, corrected and regression-tested. Browser direct radio-input clicks initially hit styled labels; automation was corrected to click visible labels. Neither issue is concealed as a successful first run.

## Completion from original mandatory clauses

| Scope | PASS / mandatory | Verified completion |
| --- | --- | --- |
| 1 | 63/63 | 100.00% |
| 2 | 61/62 | 98.39% |
| 3 | 47/47 | 100.00% |
| 4 | 61/61 | 100.00% |
| overall | 232/233 | 99.57% |
| Backend | 207/208 | 99.52% |
| UI | 25/25 | 100.00% |

Full matrix: FINAL_REQUIREMENTS_TRACEABILITY.md and reports/upgrade/final_requirements.json. Total traced entries include shared/procedural, optional and supplemental requirements; percentages count only applicable original mandatory phase clauses, not those extras.

## Cross-phase and dynamic data verification

Day1→Day2: actual trained forecast and residual interval saved with snapshot/model/origin/target; immutable SQL and idempotency; eligible outcomes only, no time-based invented verification; latest revision preserved. Day1→monitoring/context: captured eligible history, matching horizon features, no future actual weather. Day1–3→assistant: trained intent classifier and read-only artifact handlers, abstention/missing states. Fictional CSP remains independent. Day1–3→Day4: selected UI count and bounds match exported JSON/CSV and rounded PDF; snapshot updates change origin/monitoring; changed target invalidates downloads. Restart/empty-ledger/offline and failure paths tested.

Controlled time tests cover+1/+7/+14days without moving observations, all eight horizons, same-week consistency and unsupported dates. Chicago observation weeks vs UTC issue/sync time are separate. Runtime dates, estimates, metrics, anomaly/drift, solver values and report fields are backend-derived. Historical split boundaries, seed42, model hyperparameters and declared heuristics remain legitimate constants. No automatic scheduler or live source-success claim is invented.

## Data and models

Current published snapshot: c7db6ea9bebf4847, observation week9–15Nov2026, last successful source synchronization metadata3Dec2026 14:53:36UTC. Current direct model de1347cc73bbdc9d, target support through week4–10Jan2027 for this origin. Actual issue time differs from those dates. Twelve locally inventoried models loaded; v1/v2 obsolete direct models are excluded from sanitized submission. Required active artifacts have paths,sizes,hashes in artifact_manifest.json. Individual incident records/raw downloads are excluded; derived real daily totals support offline forecasting. Context uses documented calendar fallback; no fabricated weather.

## UI and browser

Seven pages preserved and exercised in AppTest and real Chromium. Reports visible in Overview; existing maps/classification/classroom allocation/replay remain separate from new citywide estimates. Genuine screenshots and downloads: docs/evidence/. Desktop and all seven390px layouts captured; no page-level horizontal overflow or Streamlit exceptions in recorded browser run. Values and dates wrap in report controls. Screenshots document specific observed states, not every possible interaction.

## Actual performance measurements

Single wall-clock samples, with other audit processes active; not a capacity benchmark:

```json
{
  "forecast_warm_seconds": 0.017212430997460615,
  "nlp_load_and_inference_seconds": 0.04533975500089582,
  "csp_seconds": 0.09793502699903911,
  "report_capture_seconds": 4.414046928999596,
  "pdf_render_seconds": 2.8878495740027574,
  "apptest_cold_start_seconds": 13.664853144000517,
  "app_exceptions": 0,
  "training_runtime": "Unavailable in trustworthy timing logs; valid models were not retrained just to measure time.",
  "method": "Single wall-clock observations on current machine with other audit processes active; not a throughput benchmark."
}
```

## Clean installation / offline evidence

```json
{
  "python": "3.12.3 (main, Aug 31 2026, 10:18:26) [GCC 13.3.0]",
  "app_exceptions": [],
  "app_start_seconds": 11.077369175000058,
  "pdf_bytes": 75482,
  "target": "2026-12-07",
  "snapshot": "c7db6ea9bebf4847",
  "offline_daily_observations": 3241
}
```

Installation used `python3 -m venv /tmp/citymind-clean-venv`, then that environment's Python `-m pip install -r requirements.txt`. The initial sandbox attempt could not resolve PyPI; authorized network installation succeeded. The original environment was preserved. Copied logs are in reports/upgrade/day4_clean_install.log. Staged relative paths and sanitized data load independently of the original working directory. Extracted ZIP verification is recorded in the external ZIP verification receipt (and the working-copy reports/upgrade/day4_extracted_verification.json) after packaging; archive integrity and exact byte size are in the delivery receipt. Do not equate a staged startup with a separately recorded extraction result.

## Submission archive

The ZIP is `CityMind_SafeSector_Final_Submission.zip` in the parent project directory. It includes source/config/assets/fonts, required processed and contextual artifacts, active models, evaluations, empty immutable ledger schema, tests, reports, docs and artifact manifest. It excludes environments,caches,secrets,individual incident files,raw PBF/downloads,nested ZIPs and obsolete direct models. Git remains intact locally. Final build receipt is outside the archive to avoid a self-referential archive-size/hash claim; exact bytes/file count/integrity/extracted checks are reported in the final response and delivery receipt. The preferred512MB limit is checked by packaging.

## Final readiness

**NOT READY FOR FINAL SUBMISSION** under the strict all-mandatory-evidence rule: real independently labeled outage validation is unavailable. Historical training timing is disclosed as unavailable under the explicitly permitted user instruction, not counted as a separate blocker. Implemented runtime functions and exports are usable and tested. No passing tests or synthetic fixtures are used to claim real-outage validation passed. Model quality caveats (persistence baseline, weak legacy aggregate intervals, calibration deterioration, limited NLP acceptance) remain visible. See KNOWN_LIMITATIONS.md and MODEL_CARDS.md.

Final packaging regression: a sanitized installation preserves its historical daily totals after a partial new incident-ledger sync. New daily weeks are accepted only when ledger totals reconcile with the published complete weekly snapshot, including genuine published zero weeks; missing/unreconciled weeks are rejected. This is covered by the final175-test run.

Original checks2–9: **8 passed, 0 remaining failures**. Initial check-copy root-module omissions and missing geospatial development packages were corrected before rerunning. All original gate outputs were generated in an isolated copy, preserving working historical reports.

Final ZIP checks succeeded: unzip integrity, every manifest hash and all seven extracted pages, plus offline PDF generation and3,241 daily aggregate rows. Exact final archive bytes/hash and execution timings are in the external `.receipt.json` and `.verification.json` delivered beside the ZIP; these are regenerated after the final documentation build.

## Day5 follow-up — 5 December2026

The current working project adds default Future Forecasting / Historical Replay modes, one shared sidebar aggregate target, selected-target assistant integration and explicit sync→verification→monitoring job with optional external cron. The earlier Day4 archive/receipt remains unchanged. See DAY_5_DYNAMIC_FORECASTING_REPORT.md for current execution evidence and supported dates. No model retraining or new ML algorithm. Existing real-outage evaluation limitation is not changed by this temporal integration.

Day 5 final verification: **188 tests passed, 147 warnings in 323.66 seconds** (`reports/upgrade/day5_final_pytest.log`). Original input/export/seven-page UI assertions passed (`day5_original_ui_check.log`). Chrome verified the December 15 sidebar selection → December 14 report target, downloaded JSON and mode-switch retention, with zero app exceptions. Eight model files match their saved manifest hashes; no retraining. With the observed week November 9–15 and Chicago date December 5, the future selector supports December 7, 2026–January 10, 2027. Automatic cron remains uninstalled; instructions and truthful status handling are provided. This result updates working-source verification, not the unchanged Day 4 archive or the unresolved real-outage evaluation requirement.
