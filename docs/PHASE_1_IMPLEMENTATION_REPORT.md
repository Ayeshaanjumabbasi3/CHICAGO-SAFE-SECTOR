> Superseded audit status (4 December 2026): see [Days 1–3 final audit](DAY_1_2_3_FINAL_AUDIT_REPORT.md) for corrected v3 origin-purged results, monitoring implementation, final tests and remaining limitations. Earlier recorded execution results below are retained as historical evidence.

# Phase 1 — Advanced Forecasting Implementation Report

**Project:** CityMind / Safe Sector  
**Verification date:** 3 December 2026  
**Scope:** Day 1 / Phase 1 only. This verification does not implement Phase 2.

## 1. Result

The project has two citywide volume forecast paths alongside the original cell-level classifier and historical replay. **Predict a Cell → Crime volume forecast** provides Daily, Weekly, Monthly and Custom range controls using a recursive LightGBM forecast trained on cleaned incident history. Monthly and custom totals sum daily recursive estimates. **Overview** also has a separate direct weekly LightGBM model for horizons 1–8, using the synced weekly snapshot. Neither path requires crime records from selected target periods. Both estimate reported violent incidents within the project's fixed H3 coverage.

The audit found that the first saved weekly model used incorrectly aligned lag columns: the feature named `lag_1` duplicated the origin count, and the longer lags were shifted. The feature code is corrected and the model was retrained as version **27716c47ea7cf221**. The earlier v1 model and results remain on disk as historical artifacts; current inference now requires the v2 feature contract and checks the model hash and manifest before loading.

The existing Predict a Cell date bounds used Pakistan local time and allowed an already-started week or partial month. Those bounds now use Chicago local time, start weekly selection at the next full week and monthly selection at the next full month, and stay within model support. Its recursive daily model is real but performs worse than its seasonal baseline and has poor interval coverage; these quality limits are retained below. A selected calendar date in the Overview weekly picker maps to that date's Monday–Sunday week.

## 2. Requirement-by-requirement audit

Statuses refer to the Day 1 forecasting requirements and their current project implementation.

| Requirement | Status | Implementation and evidence | Values dynamic from backend? |
|---|---|---|---|
| Preserve the seven existing pages, classifier, maps, panel, and replay | Fully implemented and verified | `app.py`, existing `src/` modules and original artifacts remain; the full regression test suite passed. | Existing classifier dates remain its own historical configuration. |
| Use Chicago Socrata source `ijzp-q8t2` | Fully implemented and verified | `src/upgrade/data_sync.py`: `URL`, `fetch_range`, `synchronize`; the active manifest identifies the source. | Yes; source and snapshot metadata are read from files. |
| Incremental bounded sync, pagination, retry, schema/count checks | Fully implemented and verified | `fetch_range`, `_request`; mocked tests cover retry and incomplete pages. The recorded live snapshot reports 21,934 fetched source rows. | Yes; actual run metadata. |
| Clean violent incidents and preserve fixed geography | Implemented but not independently verified against a new live request | `_clean_to_cells` applies the incident allowlist, Chicago boundary, coordinates, H3 mapping and fixed cell set. Fixture tests cover cleaning. | Yes; source data and cell set are loaded from project files. |
| Handle overlap, duplicates, revisions and failures without false zeroes | Fully implemented and verified in fixtures | `_sync_once`, incident ledger and atomic publication; tests check idempotency, changed records and previous snapshot retention after a timeout. Successful complete queries alone create zero weeks. | Yes; actual fetched records and current ledger. |
| Record sync freshness, cutoff, snapshot and record statistics | Partially implemented | Active snapshot metadata exists. It contains 21,934 fetched source rows, cutoff, 817 cells and snapshot hash. The legacy manifest does **not** contain inserted/updated/duplicate counts or a separate successful-sync field; the UI therefore shows those as unavailable. New sync runs record those values. | Yes where saved; missing legacy fields remain unavailable. |
| Use contiguous weekly history and reject gaps | Fully implemented and verified | `weekly_series` rejects gaps and non-Monday dates; tests cover aggregation and gaps. | Yes; loaded from the active weekly snapshot. |
| Generate origin-only lags, rolling stats, trend, horizon and target seasonality | Fully implemented and verified after correction | `src/upgrade/forecast.py::_features`, feature contract `weekly-origin-count-plus-preceding-lags-1-4-12-v2`; tests assert each lag and prefix invariance. | Yes; derived from history available at the requested origin. |
| Align targets and purge split-crossing targets | Fully implemented and verified | `make_examples`, `_period_indices`, chronological train/validation/test construction. The v2 manifest records split ranges and `purged_cross_split_targets=true`. | Historical split boundaries are intentionally fixed; observed cutoff is dynamic. |
| Train a direct pooled weekly model for horizons 1–8 | Fully implemented and verified | Saved v2 LightGBM artifact; training command executed 3 Dec 2026. `forecast_week` rejects unsupported horizons and does not use future observations. | Yes; point estimate uses loaded model and latest active series. |
| Use only train data for fitting, validation for selection/intervals, and holdout for evaluation | Fully implemented and verified | `train_and_evaluate`; test target labels are not used for selection or interval radii. Test records have 52 observations at each horizon. | Training cutoffs are stored in actual model manifest. |
| Include last-value and seasonal-naive baselines | Fully implemented and verified | Saved test predictions and metrics include both; independently recomputed from held-out predictions. | Yes; computed from each test origin. |
| Estimate uncertainty without test-set tuning | Fully implemented and verified | Per-horizon finite-sample 90th percentile absolute validation residual; test coverage and mean width computed afterward. | Yes; validation residuals stored in actual model bundle. |
| Forecast dates beyond the 2 Nov 2026 legacy target | Fully implemented and verified | From origin 9 Nov 2026, horizon 8 is target week 4–10 Jan 2027. A generated v2 forecast is shown in §7. | Yes; date range is derived from latest observation, current Chicago date and max horizon. |
| Keep selected date, issue time, snapshot date and both model origins separate | Fully implemented and verified in code | Overview forecast caption displays selected period, issue time, snapshot/sync time, citywide origin and model training cutoff; the original sidebar origin is labeled classification/sidebar origin. | Yes; loaded from inference result, manifest and series. |
| Historical-versus-forecast chart, interval and selected target | Fully implemented and verified at specification level | `_forecast_history_chart` uses active history and model forecasts with a shaded interval, colors, tooltips, origin and target markers. Chart specification tests pass. | Yes; recomputed from active history and model on render. |
| Readable horizon metrics and model/baseline comparison | Fully implemented and verified | `_horizon_metrics_table` flattens metric dictionaries; `_horizon_mae_chart` compares all methods and the UI marks weaker horizons. | Yes; reads saved, model-version-matched evaluation results. |
| Functional manual Refresh Dataset control | Implemented but not independently verified with a new live click | Overview button calls `synchronize()` with a spinner, success/no-change/failure messages and no automatic rerun sync. Sync logic and failure handling are fixture-tested. No scheduler is configured. | Yes; requires explicit click or external scheduler. |
| Daily, weekly, monthly and custom-range aggregate filters | Fully implemented; date bounds corrected and tested | `app.py::cell_prediction`, `_volume_forecast_bounds`, `src/forecast.py::forecast_period`; daily/weekly forecast their cadence and monthly/custom sum daily recursive estimates. | Yes; current date uses Chicago time and origin comes from the applicable observed series. |
| Daily citywide model, if daily forecasts are claimed | Implemented with poor measured performance | `src/forecast.py::_daily_model`, `forecast_daily`, and `reports/forecast_backtest.json`. It trains on real cleaned history and caches once per process; it is not saved as a versioned standalone model artifact. | Yes for data and inference; model fitting is cached per process. |
| Monthly/custom evaluation | Partially implemented | The backend returns real summed daily estimates; saved backtests cover daily and weekly only, not monthly/custom aggregate periods. | Period values are dynamic; period-specific accuracy is unavailable. |
| Refresh daily inference history after successful synchronization | Fully implemented and unit-tested | `historical_series()` prefers `data/upgrade/incident_ledger.parquet`; the Refresh Dataset success path clears its history cache. Model weights remain cached and are not silently retrained. | Yes; new ledger records advance the daily observation origin. |
| Human review and no new automated patrol assignment from aggregate output | Fully implemented and verified in integration | Aggregate output is confined to Overview and is not connected to patrol allocation, risk cells or officer assignment. Existing classroom allocation remains separate. | N/A. |

## 3. Actual dataset and freshness

- **Source:** City of Chicago Data Portal, Socrata dataset `ijzp-q8t2`.
- **Active snapshot:** `73b5e3b9d8b2595b` (`data/upgrade/data_manifest.json`).
- **Latest complete observed week:** Monday 9 November through Sunday 15 November 2026.
- **Latest eligible week on the verification date:** week starting 9 November 2026, using the configured 14-day delay. Eligibility does not itself create observations.
- **Forecast origin:** 9 November 2026, read from the active weekly series.
- **Last recorded successful synchronization:** 3 December 2026 at 05:37 UTC. This is the last recorded success, not proof the portal is online now.
- **Dataset age:** 18 days from the end of the latest complete observed week to 3 December 2026.
- **Coverage:** 817 fixed H3 resolution 8 cells; the project violent incident allowlist. This is not every crime category or all of Chicago's geography.
- **Fetched rows:** 21,934 source rows in the latest recorded overlap request. Inserted, updated and duplicate counts were not saved in this older manifest and are shown as unavailable rather than reconstructed.
- **Missing weeks:** the active weekly series is contiguous; gaps cause an error instead of being filled with zero.
- **Existing daily forecast series:** 3,227 contiguous daily observations from 1 January 2018 through 1 November 2026 in `data/processed/crimes_clean.parquet`. This cutoff is distinct from the synced weekly direct model's 9 November cutoff.

Data syncing uses local incident dates in `America/Chicago`; stored issue/sync instants use UTC. The active series' latest observed week and the newest eligible week are calculated separately. Runtime age, freshness and date bounds use the current clock; split boundaries are historical evaluation configuration.

## 4. Trained model and leakage checks

- **Artifact:** `models/upgrade/weekly_direct_v2.joblib`.
- **Manifest:** `models/upgrade/weekly_direct_v2.manifest.json`; model SHA-256 is `edad8ddce4d8cefb53cf800eef24db44dc87c68aeb671e6270273e598d0834c9`.
- **Model version:** `27716c47ea7cf221`.
- **Training source:** active `data/upgrade/weekly_counts.parquet`, SHA-256 `b3412a0f165bcf5b8b5ebae00d41bfd4170387fd5c8c8bfb7d6ff2ced2f22e80`.
- **History:** 463 weekly observations from 1 January 2018 through the week starting 9 November 2026.
- **Cadence/architecture:** pooled direct LightGBM regressor; horizon is an input. No recursive use of forecast values is required.
- **Feature order:** origin count; preceding lags 1, 4 and 12; 4- and 12-week mean and standard deviation; recent trend; horizon; target-week sine and cosine.
- **Training/selection/fit cutoffs:** training target weeks 26 March 2018–7 October 2024 (342 weeks); validation 21 October 2024–13 October 2025 (52 weeks); test 27 October 2025–19 October 2026 (52 weeks). Final fit uses train plus validation only.
- **Leakage evidence:** a prefix-invariance test changes future observations and verifies features at an earlier fixed origin do not change. Target alignment tests enforce `target = origin + horizon`; split-crossing targets are excluded. Hyperparameter selection and interval radii are based on validation, not test.
- **Artifact validation:** `load_bundle()` checks feature contract, feature order, horizon, manifest version and model hash. Saved prediction records contain origin, target week, horizon, actual, prediction, interval and model version.

There are no as-issued historical data snapshots. The backtest uses rolling origins over the recorded data and assumes observations were available at each historical origin. That assumption can make retrospective results more optimistic than a replay with publication delays.

The existing recursive forecast's saved evaluation is `reports/forecast_backtest.json`: 646 daily and 93 weekly final holdout periods. Daily MAE **32.34**, RMSE **38.81**, seasonal baseline MAE **25.87**, RMSE **35.51**, and interval coverage **75.39%**. Weekly MAE **237.85**, RMSE **254.67**, seasonal baseline MAE **164.80**, RMSE **200.17**, and interval coverage **27.96%**. The seasonal baseline outperforms the recursive model on both cadences; neither measured interval attains nominal 90% coverage. Monthly/custom period totals are not independently backtested.

## 5. Chronological test results

Metrics are from the saved v2 holdout predictions and were independently recomputed. Counts are incidents; WAPE, coverage and skill are percentages. Each horizon has **52** test observations. Positive skill means lower MAE than the baseline. The interval is nominally 90%; empirical coverage is not a guarantee of future coverage.

| Horizon (weeks) | MAE | RMSE | WAPE | Coverage | Mean width | Last-value MAE | Seasonal-naive MAE | Skill vs last | Skill vs seasonal |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 91.76 | 118.78 | 6.39% | 92.31% | 438.7 | 68.31 | 118.23 | -34.34% | 22.39% |
| 2 | 93.56 | 117.52 | 6.52% | 86.54% | 390.5 | 84.81 | 118.23 | -10.32% | 20.87% |
| 3 | 93.86 | 117.21 | 6.54% | 94.23% | 421.6 | 86.46 | 118.23 | -8.56% | 20.61% |
| 4 | 94.64 | 118.15 | 6.59% | 92.31% | 408.8 | 92.83 | 118.23 | -1.96% | 19.95% |
| 5 | 101.79 | 122.22 | 7.09% | 90.38% | 399.5 | 111.60 | 118.23 | 8.79% | 13.91% |
| 6 | 99.87 | 120.06 | 6.96% | 88.46% | 373.2 | 119.17 | 118.23 | 16.20% | 15.53% |
| 7 | 96.02 | 116.64 | 6.69% | 92.31% | 414.0 | 118.17 | 118.23 | 18.75% | 18.79% |
| 8 | 98.10 | 118.90 | 6.83% | 98.08% | 432.3 | 134.50 | 118.23 | 27.06% | 17.03% |

The model beats seasonal-naive MAE at all horizons and loses to the last-value baseline at horizons 1–4. The Overview shows these comparisons and highlights weaker horizons. There is no regression “accuracy” percentage. The intervals are wide, about 373–439 incidents, and the holdout is one year; forecasts should be treated cautiously.

## 6. Dynamic window and supported examples

As calculated on **3 December 2026** from the active 9 November origin, Chicago local date and eight-week model limit:

- Earliest selectable future date: **7 December 2026**.
- Latest selectable future date: **10 January 2027** (target week starts 4 January; horizon 8).
- December 15, 2026 maps to target week **14–20 December** (horizon 5).
- Dates earlier in the current calendar week are not selectable in the prospective weekly UI. Same-week selected dates map to the same weekly prediction when they are within the supported selector bounds.
- A target after 10 January 2027 is rejected; the app does not extend the picker beyond model support.

Generated v2 example for 15 December: point **1,221.8**, empirical interval **1,022.1–1,421.6**, last-value baseline **1,269**, seasonal-naive baseline **1,232**, model `27716c47ea7cf221`, origin 9 November 2026. This is a real model inference, not a future outcome. A separate horizon-8 inference produced **1,355.4** for 4–10 January 2027, interval **1,139.3–1,571.6**.

The existing **Predict a Cell** filters were also exercised against the actual recursive model on 3 December 2026. Its daily history ends 1 November; its weekly origin is Monday 26 October. These outputs bridge the gap from those historical cutoffs and require no target-period records:

| Mode / selected period | Origin | Horizon | Estimate | Empirical bounds |
|---|---|---:|---:|---:|
| Daily, 4 Dec 2026 (tomorrow) | 1 Nov 2026 | 33 days | 200.0 | 161.4–238.7 |
| Daily, 17 Dec 2026 (two weeks ahead) | 1 Nov 2026 | 46 days | 187.7 | 149.1–226.4 |
| Weekly, 7–13 Dec 2026 (next full week) | 26 Oct 2026 | 6 weeks | 1,286.9 | 1,112.1–1,461.6 |
| Monthly, 1–31 Jan 2027 (next full month) | 1 Nov 2026 | 91 days | 6,172.5 | 5,957.3–6,387.6 |
| Custom, 15–21 Dec 2026 | 1 Nov 2026 | 50 days | 1,382.0 | 1,279.7–1,484.2 |
| Daily, 1 Jan 2027 | 1 Nov 2026 | 61 days | 266.5 | 227.9–305.2 |

These point outputs are run results from the legacy recursive model and its saved weights are not versioned. They are evidence that the modes generated estimates in this run, not values the UI should hardcode or forecasts guaranteed to reproduce after model/data changes.

## 7. UI and synchronization corrections

- Data Freshness now uses readable two-column text rather than narrow, ellipsis-prone metrics. It shows an official source link, dataset ID, complete week and year, age, last sync time in UTC, status, delay, record counts when present, coverage/categories and a warning. It does not infer current online connectivity from a past success.
- Refresh Dataset invokes the real synchronization function only on click. It has a spinner and success/no-change/failure messages. The previous valid snapshot is preserved on failed sync. No application scheduler is configured; refresh is manual unless an external scheduler is added.
- The existing sidebar origin is labeled as the classification/sidebar origin. The citywide regression's origin is independently derived from its data series.
- Predict a Cell retains all four forecast-period options. Its date bounds now use Chicago time, restrict weekly periods to full future weeks, choose full upcoming months, and stay within the daily model horizon. Successful outputs record and display their actual UTC issue time.
- After a successful sync, the daily forecast series reloads from the incident ledger produced by that sync. The daily model is not retrained automatically; its cached weights use refreshed history for inference features.
- Forecast issue time, active snapshot/sync time, model training cutoff and target period are separately displayed.
- The weekly forecast section is expanded by default. The historical/forecast chart distinguishes actuals from forecasts, shows interval shading, hover details and origin/selected-week markers. Test metrics are only shown when the model version matches the saved report.
- No aggregate forecast is passed to cell-risk scoring, patrol allocation or automatic officer assignment.

## 8. Tests and validation actually run

- `.venv/bin/python -m src.upgrade.forecast --train` — trained and saved v2 model, manifest, eight-horizon holdout metrics and prediction records on the active dataset.
- `.venv/bin/python -m src.upgrade.forecast --evaluate` — loaded and printed the saved evaluation report.
- `.venv/bin/python -m src.upgrade.forecast --origin 2026-11-09 --horizon 8` — loaded the hash-checked artifact and forecast 4–10 January 2027.
- `.venv/bin/python -m pytest -q tests/test_upgrade_forecast.py` — **26 passed**. Includes feature alignment/prefix invariance, target alignment, time progression, filter bounds, same-week consistency, all 8 v2 artifact horizons, evaluation recomputation, unsupported dates, synchronized daily history, all four backend modes, sync retry/partial response/cleaning/rollback/idempotency/revision, and chart/table tests.
- `.venv/bin/python -m pytest -q` — **81 passed, 17 deprecation warnings** in the final run. It includes existing classifier and Streamlit regression coverage; no failures.
- `.venv/bin/python -m compileall -q src app.py` — passed.
- Separate Overview AppTest smoke run — **0 Streamlit exceptions and 0 errors**; found Refresh Dataset and Forecast target date controls. The chart's generated specification is separately covered by the forecast tests. No browser screenshot or clicked live sync was performed.
- Predict a Cell AppTest interaction — generated actual model outputs for Daily (4 Dec), Weekly (7–13 Dec), Monthly (January 2027) and Custom (15–21 Dec), with no Streamlit errors. Two-week and next-calendar-year Daily backend cases also generated finite intervals.
- No new live portal synchronization was run during this audit. The report uses the latest successful live sync metadata already stored in the project. API and failure behavior tests use controlled fixtures.

Test status files are isolated from project runtime status paths. Synthetic fixture results are not presented as production data or forecast performance.

## 9. Limitations and unresolved Phase 1 requirements

1. The existing recursive daily/weekly model loses to its seasonal baseline in the saved holdout; interval coverage is 75.39% daily and 27.96% weekly against nominal 90%. Treat those outputs cautiously.
2. Monthly/custom results sum daily estimates but do not have separate historical aggregate-period backtests.
3. The existing recursive model fits in memory on first use and caches per process; it is not loaded from a standalone versioned artifact. The new direct weekly v2 model is saved and hash-checked.
4. The active legacy manifest lacks inserted/updated/duplicate counts and a distinct `last_successful_sync_utc` field. The UI truthfully shows those record comparisons as unavailable for this snapshot. New sync runs record those values.
5. The Data Freshness button's live click was not exercised in this audit. Automated tests cover synchronization and failure preservation; use the manual checklist to verify a real refresh when network access is available.
6. A revised incident whose new date falls completely outside the requested overlap window cannot be discovered by a bounded date-filtered fetch.
7. Historical data availability snapshots are absent; retrospective backtest origins assume historical observations were available on their incident dates.
8. Future realized accuracy remains unknown until target periods finish and later actual records are synchronized. The measured backtests are historical, not guarantees.
9. The 14-day reporting delay is a configurable assumption, not a portal service guarantee.

## 10. Commands

Run from `ai/`:

```bash
# Refresh the latest complete eligible weeks from the Chicago portal
python -m src.upgrade.data_sync

# Validate a live sync without publishing
python -m src.upgrade.data_sync --dry-run

# Use the local fixed-grid panel and mark it offline
python -m src.upgrade.data_sync --offline

# Train, chronologically evaluate, and save the weekly model
python -m src.upgrade.forecast --train
python -m src.upgrade.forecast --evaluate

# Generate the eighth-week forecast from the active latest data origin
python -m src.upgrade.forecast --horizon 8

# Run all project tests and launch the app
python -m pytest -q
streamlit run app.py
```

## 11. Acceptance checklist

- [x] Original pages, classifier, panel, maps and historical replay retained.
- [x] Real source and current complete observed cutoff read dynamically from the active snapshot.
- [x] Sync retries, schema/pagination checks, fixed coverage, no false zeroes, overlap, idempotency and failure preservation implemented and fixture-tested.
- [x] Corrected lag alignment and retrained versioned model; artifact load checks the saved hash and feature contract.
- [x] Direct horizons 1–8 produce future estimates without target-period observations.
- [x] Chronological holdout metrics and both baselines independently recomputed for all horizons.
- [x] Data Freshness UI, manual refresh control, separate origins/issue/snapshot labels and readable weekly evaluation integrated.
- [x] Full suite: 81 passed; compile check and Overview/Predict a Cell AppTest smoke checks passed.
- [x] Daily/weekly/monthly/custom controls dynamically bound to real recursive forecasts in Predict a Cell.
- [ ] Improve daily/weekly recursive forecast performance and coverage; add separate monthly/custom backtesting.
- [ ] Click and verify a new live Refresh Dataset request in the running app.
- [ ] Prospective accuracy verification after future targets become observed data.
