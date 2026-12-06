> Superseded audit status (4 December 2026): see [Days 1–3 final audit](DAY_1_2_3_FINAL_AUDIT_REPORT.md) for corrected v3 origin-purged results, monitoring implementation, final tests and remaining limitations. Earlier recorded execution results below are retained as historical evidence.

# CityMind Phase 1 — Final Verification

**Verified:** 3 December 2026  
**Scope:** Original Day 1 forecasting requirements only. Phase 2 was not started.

## Overall finding

Phase 1 has two existing citywide forecast paths. Predict a Cell already provides Daily, Weekly, Monthly and Custom range filters backed by recursive LightGBM estimates; monthly/custom outputs sum daily estimates. Overview now also has a versioned direct weekly LightGBM model for horizons 1–8. The audit found a lag-feature alignment error in the earlier direct v1 model, corrected the feature contract, and trained v2 from the active historical series. The original classifier, reports, seven pages and maps were retained.

The Overview v2 model predicts **weekly aggregate reported violent-incident counts** for 1–8 weeks after the latest complete observed week. The existing recursive model supports daily forecasts up to 365 days and weekly forecasts up to 52 weeks. Its date controls now use Chicago local dates and only offer upcoming complete weeks/months. The existing recursive model's holdout is weak: the seasonal baseline wins on both MAE and RMSE, and its intervals miss their nominal coverage substantially. This quality limitation is surfaced rather than hidden.

## Requirement audit

| Phase 1 area | Result | Evidence |
|---|---|---|
| Original application, classifier and pages preserved | Fully implemented and verified | Full project tests passed; existing AppTest regression tests passed. |
| Chicago source and fixed geography | Fully implemented | `src/upgrade/data_sync.py` uses Socrata `ijzp-q8t2`, project cleaning rules and fixed 817-cell H3 resolution 8 universe. |
| Incremental sync and data quality | Fully implemented and fixture-tested | Bounded ranges, ID ordering, pagination/count validation, retries, overlap, duplicate/revision handling, missing-week rejection, offline/dry-run and rollback in `data_sync.py`. |
| Real dynamic freshness | Partially implemented | UI reads `data_manifest.json` and actual weekly observations. The legacy manifest lacks insert/update/duplicate totals, so these display as unavailable. |
| Manual refresh action | Implemented, live click not independently verified | Overview's Refresh Dataset button calls the sync pipeline, reports outcomes and does not sync on ordinary reruns. No scheduler is configured. |
| Dynamic cutoff, origin, eligible week, age and date bounds | Fully implemented and tested | `latest_eligible_week`, `freshness_summary`, `forecast_window`; test clock covers date progression. |
| Model feature contract and alignment | Fully implemented after correction | `weekly-origin-count-plus-preceding-lags-1-4-12-v2`; origin count and lags are distinct, rolling values end at origin. Prefix-invariance tests pass. |
| Chronological train/validation/test, no leakage | Fully implemented and tested | `train_and_evaluate`, split purge, feature prefix-invariance and target alignment tests. Historical availability caveat is documented. |
| Direct forecasts for all eight weekly horizons | Fully implemented and artifact-tested | `forecast_week`; loaded v2 artifact generated finite, nonnegative estimates and ordered intervals for horizons 1–8. |
| Uncertainty and baselines | Fully implemented and independently recomputed | Per-horizon validation-residual interval; last-value and seasonal-naive comparisons; saved test metrics reproduced from test predictions. |
| Historical-versus-forecast visualization | Implemented and verified at chart-spec level | Overview chart uses actual history, model-generated forecasts, shaded bounds, markers, colors and tooltips. |
| Readable historical performance table | Fully implemented | Flat metric columns, baseline MAE/skill, comparison chart and weaker-horizon warning. |
| Daily, weekly, monthly and custom filters | Implemented and functionally verified | `app.py::cell_prediction` and `src/forecast.py::forecast_period`; monthly/custom sum recursive daily forecasts. Dynamic date-bound and backend fixture tests pass. |
| Daily aggregate model | Implemented with performance limits | `src/forecast.py::forecast_daily`; trains on the actual cleaned crime history and caches once per process. It does not use a standalone serialized artifact. The saved chronological evaluation shows the seasonal baseline performs better. |
| Monthly/custom backtesting | Partially implemented | Production estimates aggregate daily recursive values; saved chronological evaluation reports daily and weekly only. No independent monthly/custom holdout metrics are saved. |
| Human decision review; no new automatic assignment | Fully implemented | Aggregate forecast is not connected to patrol allocation, cell-risk ranking or officer assignment. |

Function-by-function status, data provenance, complete metric table, known limits and commands are documented in [PHASE_1_IMPLEMENTATION_REPORT.md](PHASE_1_IMPLEMENTATION_REPORT.md). Simple manual browser steps are in [PHASE_1_SIMPLE_UI_CHECKLIST.md](PHASE_1_SIMPLE_UI_CHECKLIST.md).

The original `Day1_Forecasting_Manual_Checklist.md` was not present in `docs/`; the new simple UI checklist was created for this verification.

## Actual data and model

- **Source:** City of Chicago Data Portal, Socrata `ijzp-q8t2`.
- **Active snapshot:** `73b5e3b9d8b2595b`.
- **Historical series:** 463 contiguous Monday-start weeks, 1 January 2018–9 November 2026.
- **Latest complete observed week:** 9–15 November 2026. **Forecast origin:** 9 November 2026.
- **Last recorded successful sync:** 3 December 2026, 05:37 UTC. This indicates a past success, not current source connectivity.
- **Latest recorded request:** 21,934 source rows. Older manifest lacks insert/revise/duplicate counts; the UI does not invent them.
- **Daily series for the original date controls:** 3,227 contiguous observations through 1 November 2026 in `data/processed/crimes_clean.parquet`; this daily cutoff is distinct from the new weekly model's 9 November 2026 origin.
- **Model:** `models/upgrade/weekly_direct_v2.joblib`; version `27716c47ea7cf221`; manifest and SHA-256 validation enabled.
- **Training:** train 342 weeks; validation 52; test 52. Test targets run 27 October 2025–19 October 2026. Model selection and interval construction do not use test targets.
- **Dynamic forecast range on 3 December 2026:** 7 December 2026 through 10 January 2027. The latest date is the end of target week 4–10 January, horizon 8.
- **Generated example:** selected date 15 December maps to 14–20 December (horizon 5); estimate 1,221.8; empirical interval 1,022.1–1,421.6. This is model output, not an observed outcome.

## Held-out results

Each horizon has 52 held-out predictions. Count metrics are incident counts; percentages are WAPE, coverage and MAE skill. Positive skill is better than baseline. The nominal interval level is 90%; coverage is empirical, not guaranteed.

| Horizon | MAE | RMSE | WAPE | Coverage | Mean width | Last-value MAE | Seasonal-naive MAE | Skill vs last | Skill vs seasonal |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 91.76 | 118.78 | 6.39% | 92.31% | 438.7 | 68.31 | 118.23 | -34.34% | 22.39% |
| 2 | 93.56 | 117.52 | 6.52% | 86.54% | 390.5 | 84.81 | 118.23 | -10.32% | 20.87% |
| 3 | 93.86 | 117.21 | 6.54% | 94.23% | 421.6 | 86.46 | 118.23 | -8.56% | 20.61% |
| 4 | 94.64 | 118.15 | 6.59% | 92.31% | 408.8 | 92.83 | 118.23 | -1.96% | 19.95% |
| 5 | 101.79 | 122.22 | 7.09% | 90.38% | 399.5 | 111.60 | 118.23 | 8.79% | 13.91% |
| 6 | 99.87 | 120.06 | 6.96% | 88.46% | 373.2 | 119.17 | 118.23 | 16.20% | 15.53% |
| 7 | 96.02 | 116.64 | 6.69% | 92.31% | 414.0 | 118.17 | 118.23 | 18.75% | 18.79% |
| 8 | 98.10 | 118.90 | 6.83% | 98.08% | 432.3 | 134.50 | 118.23 | 27.06% | 17.03% |

The model beats seasonal-naive MAE at every horizon; it loses to the last-value baseline at horizons 1–4. There is no single regression accuracy score. The Overview UI displays this weakness.

The existing recursive forecast's saved backtest (`reports/forecast_backtest.json`) has 646 daily and 93 weekly final holdout periods. Daily: model MAE **32.34**, RMSE **38.81**, seasonal MAE **25.87**, RMSE **35.51**, interval coverage **75.39%**. Weekly: model MAE **237.85**, RMSE **254.67**, seasonal MAE **164.80**, RMSE **200.17**, interval coverage **27.96%**. The model underperforms that baseline at both cadences and the observed coverage is below nominal 90%.

The original Daily/Weekly/Monthly/Custom controls were exercised with the actual recursive model on 3 December. The outputs were: Daily 4 December **200.0** (161.4–238.7); Daily 17 December **187.7** (149.1–226.4); Weekly 7–13 December **1,286.9** (1,112.1–1,461.6); Monthly January **6,172.5** (5,957.3–6,387.6); Custom 15–21 December **1,382.0** (1,279.7–1,484.2); and Daily 1 January 2027 **266.5** (227.9–305.2). They are run outputs, not hardcoded expected values.

## Executed checks

- `.venv/bin/python -m src.upgrade.forecast --train` — trained and saved v2 artifact and evaluation outputs.
- `.venv/bin/python -m src.upgrade.forecast --evaluate` — read saved horizon report.
- `.venv/bin/python -m src.upgrade.forecast --origin 2026-11-09 --horizon 8` — generated the week of 4–10 January 2027 from the trained artifact.
- `.venv/bin/python -m pytest -q tests/test_upgrade_forecast.py` — **26 passed**.
- `.venv/bin/python -m pytest -q` — **81 passed, 17 deprecation warnings** in the final run; no failures.
- `.venv/bin/python -m compileall -q src app.py` — passed.
- Separate Streamlit Overview AppTest — zero app exceptions and errors; Refresh Dataset and Forecast target date controls found.
- Predict a Cell AppTest exercised Daily, Weekly, Monthly and Custom range. All four generated results without app errors.
- Chart data/spec tests and independent recomputation of all eight horizon metric sets passed.
- Live sync was not invoked during this audit. Sync retries and failure handling were tested with controlled fixtures; the stored live snapshot is the prior successful source sync.

## Remaining work / blockers

1. Improve the existing recursive daily/weekly model: the saved seasonal baseline performs better and interval coverage is weak.
2. Add separate chronological monthly/custom aggregate-period evaluation.
3. Click Refresh Dataset in a network-enabled run and verify the UI's actual live success/no-new-data/failure message. Sync implementation failure handling passed tests.
4. If record-level summary counts are needed for the current legacy snapshot, run a fresh successful sync; historical missing counts cannot be recovered from its aggregate manifest alone.
5. Keep future forecast accuracy pending until target periods have completed and actual eligible observations are synced.

## Commands

From the `ai/` folder:

```bash
python -m src.upgrade.data_sync --dry-run
python -m src.upgrade.data_sync
python -m src.upgrade.forecast --train
python -m src.upgrade.forecast --evaluate
python -m pytest -q
streamlit run app.py
```

## Phase 1 gate

- [x] Existing app and classifier preserved.
- [x] Real weekly data and freshness values are backend-derived.
- [x] Corrected model features; saved artifact hash/version checked.
- [x] Future weekly forecast works beyond November 2026, through the eight-week horizon.
- [x] Daily/weekly/monthly/custom controls remain available; Chicago-local bounds prevent partial future periods.
- [x] Leakage, split handling, interval, baseline and saved metrics verified.
- [x] Sync failure, duplicate, overlap and no-missing-week behavior tested.
- [x] Full test suite and Overview smoke check passed.
- [ ] Improve recursive model performance/interval calibration and backtest monthly/custom aggregation.
- [ ] Live refresh button click verified in a browser.
- [ ] Prospective forecast outcomes observed and evaluated.
