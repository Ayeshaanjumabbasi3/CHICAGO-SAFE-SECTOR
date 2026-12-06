> Superseded audit status (4 December 2026): see [Days 1–3 final audit](DAY_1_2_3_FINAL_AUDIT_REPORT.md) for corrected v3 origin-purged results, monitoring implementation, final tests and remaining limitations. Earlier recorded execution results below are retained as historical evidence.

# Phase 2 implementation status

Phase 1 was audited before starting Phase 2. The focused Phase 1 suite passed: 26 tests, 13 deprecation warnings. This rerun checks model loading, recomputable horizon metrics, date handling, feature leakage safeguards, sync and period controls. The current manifest contains 21,934 fetched rows, 2,621 inserted incidents, 2 updated incidents and 4,471 unchanged overlaps. The older report's claim that these statistics are unavailable is superseded. The observed weekly cutoff remains 9–15 November 2026.

Known Phase 1 limitations remain: the older recursive daily/weekly model underperforms seasonal baselines; monthly/custom aggregate interval performance is not independently evaluated. These do not prevent recording the separate direct weekly model's issued forecasts. No model was retrained during this audit.

## First implemented Phase 2 feature

`src/upgrade/verification.py` adds SQLite forecast history at `data/upgrade/forecast_history.db`. Predictions are inserted with actual issue time, origin, target, horizon, model/snapshot identity, coverage and target definition. Repeated saves preserve the original prediction. Issue time relative to Chicago target-week start determines live versus replay.

Eligible observations and their revisions are stored separately. Verification requires matching coverage/target definition and a completed reporting-delay window. Future snapshots are rejected. Revisions append evaluations without changing issued predictions. Performance uses the latest outcome revision per forecast; live and replay remain separately selectable.

Overview has an explicit Save forecast action. Model Evaluation includes an expander with explicit verification, horizon/model/mode filters, pending/verified/revised status, MAE/RMSE/WAPE/coverage and CSV export. No real forecasts were automatically inserted during development. No performance is displayed until outcomes exist.

Executed checks: 2 ledger tests passed (persistence, duplicate save, replay classification, future snapshot rejection, revisions and known metric values); compile check passed for the module and app. This is the first Phase 2 implementation increment, not completion of the full Day 2 plan.

## Pending Day 2 requirements

- Classifier probability calibration and reliability plots.
- Retrospective citywide anomaly detection and evaluation.
- Feature/performance drift monitoring and human review recommendations.
- Broader integration testing of the new ledger UI.

The original seven pages and model artifacts remain in place. The ledger has no connection to patrol assignment.
