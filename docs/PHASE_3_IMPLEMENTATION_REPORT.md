> Superseded audit status (4 December 2026): see [Days 1–3 final audit](DAY_1_2_3_FINAL_AUDIT_REPORT.md) for corrected v3 origin-purged results, monitoring implementation, final tests and remaining limitations. Earlier recorded execution results below are retained as historical evidence.

# Phase 3 — Day 3 implementation report

Scope: `CityMind_Implementation_Plan/03_Day3_Advanced_Features.md`. This is the upgrade Day 3, not the older OSM/ACS Phase 03. Phase 4 is not implemented.

## Audit and preservation

Reviewed the Master and Day 1–4 upgrade plans, existing Phase 1 implementation/final-verification reports, Phase 2 report, app navigation and controls, classifier/feature/clustering interfaces, graph simulation, direct forecasting, sync, ledger and tests. The working tree already contained extensive user changes; these were retained. The original seven pages, theme/CSS, maps, classifier, K-Means, graph/patrol solver, production regression models and prior reports were not replaced. Only additive calls were made to `app.py` for Phase 3. No production model retraining occurred.

The pre-change baseline rerun was **83 passed, 17 warnings in 59.94 seconds**. No baseline failures. The prior interrupted attempt also passed 83 tests. Existing NumPy/pandas timedelta deprecations remain.

**Earlier-phase dependency gap:** Phase 2 has an append-only forecast ledger and verification, but no probability calibration, Isolation Forest or drift implementation/artifacts. The assistant explicitly reports anomaly results unavailable. A read-only optional anomaly-artifact adapter is provided; no fake detector or alerts were created. Phase 1's weak recursive daily/weekly forecasts and missing monthly/custom backtests remain documented in its original report.

## Requirements and status

| Request | Status and evidence |
|---|---|
| 1–2: documentation, dependencies, existing code, baseline | Reviewed; baseline passed; missing Day 2 features disclosed above |
| 3–6: real context, calendar, safe joins, ablation | Implemented and executed for calendar; NOAA import/validation implemented, external weather fallback active |
| 4C: optional 311/community sources | Investigated public sources; not integrated because historical availability, licensing and completeness are not validated |
| 7: contextual Overview UI | Contextual Data Analysis expander, selected-week calendar, source coverage/missingness, readable comparison chart/table |
| 8–10: NLP dataset and training | 140 original language examples, 7 intents, family-separated splits, trained/serialized pipeline, validation-selected abstention |
| 11–14: grounded responses, dates, chat, dynamic tests | Read-only allowlisted routes; artifact/clock/snapshot tests; session-only chat; absent anomaly results explicitly unavailable |
| 15–18: independent CSP and outputs | Integer domains, hard constraints, pruning, deterministic optimum, equal baseline, measured runtime/nodes |
| 19–20: simulator UI and tests | Existing Simulation page extended; controls, run/reset, charts, constraints and brute-force optimality checks |
| 21–23: no fabricated outputs, preserve project/UI | Model-derived experiments and responses; deterministic calendar; computed solver results; no crime/patrol coupling |
| 24: execute training/artifacts | Calendar preparation and both ablations run; NLP trained and evaluated; CSP examples saved |
| 25: testing | See executed checks below and `reports/upgrade/phase3_pytest.log` |
| 26–27: report and manual checklist | This report and `PHASE_3_SIMPLE_UI_CHECKLIST.md` |
| 28: priorities/fallback | Mandatory local modules completed; calendar-only weather fallback; no Phase 4 scope expansion |

## Contextual data and availability

- Calendar rules: [US OPM federal holidays](https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/), implemented with pandas USFederalHolidayCalendar (observed dates, Juneteenth effective 2021). Month/season use target Monday; ISO week and federal holidays cover Monday–Sunday. Week crossing New Year and 2027/2028 are tested. No year-limited date list.
- NOAA investigated source: [GHCN daily station CSV](https://www.ncei.noaa.gov/pub/data/ghcn/daily/by_station/USW00094846.csv.gz), station USW00094846, Chicago O'Hare International Airport. [Official format](https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme-by_station.txt), [units/flags](https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt). Importer accepts TMAX, TMIN, PRCP; rejects quality flags/sentinel values; converts tenths Celsius/mm; derives daily temperature as (TMAX + TMIN)/2. This is not NOAA's independently measured TAVG.
- The download failed DNS in restricted execution during the preceding attempt; the approval request was interrupted. No downloaded observations exist. Weather date coverage, missingness and download time are **unavailable**, not zero. No substitute weather data was generated. The current experiment is calendar-only.
- Weather aggregation requires seven observations for each variable; otherwise that variable remains missing. Precipitation sums; temperature averages. No long forward fill. An exact previous-week join requires `available_at <= origin Monday 00:00 America/Chicago`. A downloaded historical file defaults to its **actual download timestamp**, so it cannot be backdated into historical training. Without archived release vintages it is descriptive only; the weather ablation is skipped when no training-origin data is available. This is intentionally more conservative than assuming a publication lag.
- Optional [Chicago 311](https://data.cityofchicago.org/Service-Requests/311-Service-Requests/v6vf-nfxy) public page exposed no usable schema to this retrieval. [Chicago Public Safety DataHub](https://www.chipublicsafety.org/) provides public trend/program/map descriptions; a validated historical machine-readable program dataset was not obtained. Neither license nor historical completeness was established for integration; no address, person or demographic features were imported.

Generated calendar artifact: **471 weeks**, **2018-01-01–2027-01-04**, **0.0% missing calendar features**. Prepared at `2026-12-03T14:32:55.076289+00:00`. This is a preparation timestamp, not a NOAA synchronization time. Calendar can also be calculated dynamically beyond this stored range.

## Actual ablation results

Both experimental models use production-selected LightGBM parameters, the same features except added calendar columns, identical chronological targets and the same train+validation fitting rows. No context-specific test tuning. The production bundle remains unchanged. Train targets end 7 October 2024, validation targets 21 October 2024–13 October 2025, test targets 27 October 2025–19 October 2026. See structured split/parameter/hash metadata for exact boundaries. Historical incident availability has the same retrospective assumption as Phase 1; archived incident vintages are absent.

The existing-feature experimental predictions reproduce production test MAE for all eight horizons. Positive improvement is better. WAPE is a percentage; MAE/RMSE are incident counts.

| Horizon | Test n | Existing MAE | Calendar MAE | Calendar RMSE | Calendar WAPE % | MAE change | Improvement |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 52 | 91.76 | 95.53 | 122.10 | 6.65 | +3.77 | -4.11% |
| 2 | 52 | 93.56 | 95.37 | 119.28 | 6.64 | +1.82 | -1.94% |
| 3 | 52 | 93.86 | 93.84 | 118.46 | 6.54 | -0.02 | +0.02% |
| 4 | 52 | 94.64 | 95.65 | 119.69 | 6.66 | +1.01 | -1.07% |
| 5 | 52 | 101.79 | 98.42 | 121.49 | 6.85 | -3.37 | +3.31% |
| 6 | 52 | 99.87 | 97.88 | 123.14 | 6.82 | -1.99 | +1.99% |
| 7 | 52 | 96.02 | 94.66 | 119.79 | 6.59 | -1.36 | +1.42% |
| 8 | 52 | 98.10 | 96.59 | 121.03 | 6.73 | -1.50 | +1.53% |

Calendar improves horizons 3 and 5–8, but worsens 1, 2 and 4. The improvement at horizon 3 is negligible. These are exploratory comparisons on a reused historical test set, not statistical evidence that calendar is superior. **Neither experimental variant is approved for production.** Weather experiment: unavailable. All actual predictions are retained in `context_predictions.parquet`; metrics are independently recomputed by tests. Original observations are unchanged.

## NLP training and measured results

`intents.csv` contains **140 original synthetic language utterances**, **20 per intent**, ten paired paraphrase families per intent. These are not synthetic crime records. Per intent: 12 training, 4 validation and 4 test utterances; total 84/28/28. Seeded family-level split prevents each closely related pair crossing splits. TF-IDF lowercasing/unigrams+bigrams and LogisticRegression(max_iter=1000, random_state=42), default regularization. Pipeline fits training only; validation selects a confidence threshold maximizing the mean of correct in-scope acceptance and OOS rejection. Ties prefer the more conservative threshold. Twelve separate OOS examples each for validation and testing; no test-based threshold tuning. Model hash is checked before loading. No runtime training or external LLM.

| Metric | Actual result |
| --- | --- |
| accuracy | 75.00% |
| macro_precision | 76.19% |
| macro_recall | 75.00% |
| macro_f1 | 74.90% |
| threshold | 0.2800 |
| test_acceptance_rate | 17.86% |
| test_correct_answer_rate | 17.86% |
| accepted_accuracy | 100.00% |
| oos_test_rejection_rate | 91.67% |

**Interpretation:** 21/28 correct classifications before abstention. Only 5/28 valid held-out questions were accepted; those five were correct. The apparent 100% accepted accuracy has a sample of five and is not evidence of general reliability. OOS rejection was 11/12. Confidence is an uncalibrated intent-routing score, not correctness probability. This conservative small-data assistant frequently abstains on unfamiliar valid wording; it is a classroom prototype, not a broadly reliable chatbot. Some exact user example questions abstain. The displayed suggestions were exercised successfully and are not a substitute for held-out performance.

Confusion matrix before abstention, rows actual and columns predicted:

| Actual / predicted | anomaly_summary | data_freshness | forecast_summary | help | limitations | methodology | model_metrics |
| --- | --- | --- | --- | --- | --- | --- | --- |
| anomaly_summary | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| data_freshness | 0 | 2 | 2 | 0 | 0 | 0 | 0 |
| forecast_summary | 0 | 0 | 3 | 0 | 1 | 0 | 0 |
| help | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| limitations | 0 | 1 | 0 | 0 | 2 | 0 | 1 |
| methodology | 0 | 0 | 0 | 0 | 0 | 4 | 0 |
| model_metrics | 0 | 1 | 1 | 0 | 0 | 0 | 2 |

Read-only routes retrieve current classifier metrics, regression horizon metrics/baselines, NLP evaluation, sync metadata, and model-generated weekly forecasts. Metadata includes source/data date/model version/status/confidence. Classification accuracy is explicitly distinguished from count errors. Relative dates use the injected/current Chicago clock. A single date maps to its whole Monday–Sunday week; unsupported horizons fail closed. Monthly totals and date ranges are not silently approximated by a weekly number: users are asked for a single supported date. Historical target weeks are not presented as future forecasts.

Anomaly adapter contract, for a future Phase 2 producer: `reports/upgrade/anomaly_scores.parquet` with week_start, score, is_anomaly, model_version, optional explanation. No such production artifact currently exists. It rejects invalid/future observations; controlled test-only data verifies dynamic reading. There is no SQL generation, command execution, network retrieval or user-controlled artifact path. Messages are session-only and capped at 40 entries. Prompt-injection/malformed strings fail closed; unknown language abstains.

## CSP specification and actual example

Three fictional categories: Community outreach, Emergency readiness, Infrastructure support. Each nonnegative integer lies between minimum and min(maximum, workload); sum <= budget. Solver budgets are bounded to 200 for tractable exhaustive classroom search. Nonfinite/negative priorities and invalid integer bounds are rejected. Infeasible minima are explained before search; constraints are never relaxed.

Objective: `sum(priority[i] * log(1 + allocation[i])) - 0.02 * sum((allocation[i] - mean(allocation))**2)`. These are hypothetical utilities, not empirical prevention effects. Backtracking traverses bounded integer domains and prunes values that cannot leave the remaining minima within budget. Node/branch counts and elapsed monotonic runtime are measured. Ties within 1e-12 use lexicographically smallest allocation. Equal baseline distributes the full budget equally with remainders in category order; if that violates a bound, it is clearly infeasible rather than silently repaired.

- `equal`: feasible=True, allocation=[20, 20, 20], objective=9.13356731317027, explored=5984, pruned=20945, runtime=0.051716s.
- `priority`: feasible=True, allocation=[22, 19, 19], objective=18.41344141082458, explored=5984, pruned=20945, runtime=0.054534s.
- `infeasible`: feasible=False, allocation=None, objective=None, explored=0, pruned=0, runtime=0.000123s.

Equal/priority examples use budget 60, minima 10 each, maximum/workload 60 each; weights are 1/1/1 and 4/1/1. Infeasible example: budget 50, minima 20 each (sum 60). Exact execution output is `reports/upgrade/resource_examples.json`; runtime varies per execution. Brute-force tests independently verify optimality across small budgets/priorities, zero budgets, max/workload caps, deterministic ties, infeasibility and baseline validity. The module has no forecast, crime, geography or patrol inputs.

## UI additions and graceful states

- Overview → **Contextual Data Analysis** below the existing citywide forecast, linked to its actual selected date.
- How It Works → **AI Analytics Assistant**, chat, sources, response details, clear conversation and loading spinner.
- Simulation → **Community Resource Simulation**, inputs, Run Optimization, Reset resource controls, allocation metrics, comparison chart and constraint table. Existing replay stays in place. Changed inputs hide stale solver output until rerun.
- Model Evaluation → **Contextual model comparison** and **NLP intent evaluation**, including confusion matrix and accepted-answer coverage.
- Optional panel switches: `CITYMIND_PHASE3_CONTEXT=0`, `CITYMIND_PHASE3_ASSISTANT=0`, `CITYMIND_PHASE3_RESOURCES=0`. They disable the respective Overview/chat/simulation panels; saved evaluation summaries remain available.
- Missing/invalid artifacts produce unavailable messages; no training or network calls on new UI reruns. Existing styles/fonts/navigation were retained. Streamlit interaction checks are not a pixel-level desktop/mobile browser review; manual screenshots remain a delivery check.

## Files and reused components

New source: `src/upgrade/context.py`, `assistant.py`, `intent_examples.py`, `resource_sim.py`. Modified this turn: `app.py` (additive panel calls), `src/upgrade/__init__.py` (optional flags). Existing production source and model artifacts were not retrained/replaced.

New data: `data/upgrade/context_weekly.parquet`, `sources.json`, `intents.csv`. New models: `models/upgrade/context_experiment_existing.joblib`, `context_experiment_calendar.joblib`, `intent_model.joblib`, `intent_model.manifest.json`. Experimental model hashes/feature order/parameters/splits/versions live in `reports/upgrade/context_ablation.json`.

New reports: `context_ablation.json`, `context_predictions.parquet`, `context_run.log`, `intent_evaluation.json`, `resource_examples.json`, `phase3_pytest.log`. New tests: `test_upgrade_context.py`, `test_upgrade_assistant.py`, `test_upgrade_resource_sim.py`, `test_upgrade_phase3_ui.py`. New documents: this report and the simple UI checklist.

Reused `forecast.weekly_series`, feature construction, chronological splits, model factory, production settings, scoring, clock/date helpers, freshness summary, hash-checked model loader and real forecast inference. Existing Phase 2 ledger is preserved; the assistant does not create or alter ledger entries.

## Executed checks

- Baseline: 83 passed, 17 warnings in 59.94 seconds.
- Context preparation and both actual ablation fits executed successfully; output logged.
- NLP preparation, training, evaluation and serialization executed successfully; loaded artifact used in route tests.
- Initial new backend tests: **52 passed**. Dynamic metrics changed to a controlled 12.34% fixture; advancing the clock increased age; replacing a test snapshot changed model output; missing/corrupt artifacts failed closed. These fixtures were never written into production data.
- Initial interactive test: main UI flow passed; feature-flag harness failed because AppTest.from_function lost relative-import package context. Changed the harness to import the module normally with AppTest.from_string.
- Compile check: `.venv/bin/python -m compileall -q src/upgrade app.py` passed.
- Final complete suite: **139 passed, 0 failed, 18 deprecation warnings in 72.33 seconds**; full output in `reports/upgrade/phase3_pytest.log`. This includes original model/graph/app tests, all Phase 1 and Phase 2 tests, and 56 new Phase 3 tests.
- Separate seven-page AppTest smoke: Overview, Risk Map, Predict a Cell, Patrol Allocation, Simulation, Model Evaluation and How It Works each returned **0 exceptions and 0 errors**.
- Active weekly data SHA and context SHA match the saved ablation report; the production weekly bundle still passes its hash/contract check with model version `27716c47ea7cf221`.

## Commands (from ai/)

```bash
.venv/bin/python -m src.upgrade.context --prepare --experiment
.venv/bin/python -m src.upgrade.assistant --prepare --train
.venv/bin/python -m src.upgrade.assistant --ask "How accurate is the model?"
.venv/bin/python -m src.upgrade.resource_sim --budget 60 --minimum 10 10 10 --priorities 4 1 1
.venv/bin/python -m pytest -q
.venv/bin/streamlit run app.py
```

Optional real NOAA import (after an authorized successful download):

```bash
python -m src.upgrade.context --prepare --noaa-file /path/to/USW00094846.csv.gz --downloaded-at ACTUAL_AWARE_DOWNLOAD_TIMESTAMP --experiment
```

Never backdate the download timestamp to enable historical weather features. With no verified historical availability, only descriptive weather views are enabled. Run `--help` on each module for supported arguments. UI refreshes never invoke these training commands.

## Acceptance and Phase 4 dependencies

- [x] Three Day 3 modules implemented and integrated into existing pages.
- [x] Calendar-only fallback prepared; real historical crime ablation executed across all eight horizons.
- [x] Trained and serialized NLP pipeline, family-separated tests and measured OOS/abstention results.
- [x] Numerical answers retrieved dynamically; no fabricated forecasts, weather, anomalies or solver results.
- [x] Independent CSP, actual optimality/constraint tests and measured search statistics.
- [x] Original models/pages/ledger retained; no operational deployment targeting added.
- [x] Final 139-test suite and seven-page smoke checks passed.
- [ ] NOAA observations and a genuine weather ablation with historical availability vintages: unavailable. The explicitly allowed calendar-only fallback is delivered.
- [ ] Optional 311/program dataset schema/license/completeness verification: not integrated.
- [ ] Broader NLP answer coverage and representative external-user validation: conservative prototype abstains on 23/28 valid held-out examples.
- [ ] Missing earlier Phase 2 calibration/anomaly/drift prerequisites: remain absent, disclosed instead of fabricated.
- [ ] Browser screenshots/mobile readability verification: manual checklist supplied; no browser screenshot claim.

**Gate:** local Day 3 implementation is delivered with the documented weather fallback. All unrestricted original requirements cannot be claimed satisfied: live weather, earlier missing anomaly results and broad NLP reliability remain unresolved. Phase 4 may consume saved context/NLP/CSP metadata but must keep these unavailable/experimental statuses, complete missing Day 2 dependencies separately, and use new untouched data before promoting any context experiment. No automatic model promotion and no Phase 4 report generator were implemented.
