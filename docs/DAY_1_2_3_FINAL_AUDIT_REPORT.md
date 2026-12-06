# Days 1–3 final audit and correction report

Audit date: 4 December 2026 (Asia/Karachi). Evidence timestamps retain UTC. This report supersedes earlier phase-completion claims and v1/v2 forecasting evaluations. Day 4 implementation is out of scope.

## A. Executive summary

**NOT READY FOR DAY 4 under the requested strict evidence gate.** All implemented Day 1–3 modules are connected and the final automated suite passes, but real, independently labeled data-outage evaluation remains unverified. Synthetic outage detection is tested and explicitly separated from real-world performance. No outage dates or successful API calls were invented.

The audit preserved the existing seven-page application and original classification/clustering artifacts. It added missing calibration, Isolation Forest and drift functionality, strengthened synchronization and immutable verification, corrected forecast evaluation leakage, and connected monitoring to the UI and assistant. Necessary forecasting retraining corrected demonstrable defects; the original classifier, KMeans and NLP artifacts were reused.

Completion is PASS / applicable mandatory requirements, not model accuracy or number of files. Counts are based on the clause-level matrix below. Optional examples/alternatives are excluded. Shared setup adaptations and integration checks are reported separately.

| Scope | Verified / mandatory | Completion |
| --- | --- | --- |
| Day 1 | 63/63 | 100.00% |
| Day 2 | 61/62 | 98.39% |
| Day 3 | 47/47 | 100.00% |

Original Day 1–3 backend: **162/163 = 99.39%**. Original Day 1–3 UI: **9/9 = 100.00%** under executed AppTest functional verification, not pixel/mobile certification. Cross-phase integration: **8/8 (100%)**. Shared applicable contracts: **9/9**. Total audited entries: **199** (179 Day 1–3 clauses including seven optional/illustrative exclusions, eight integration scenarios, twelve shared-contract entries). A shared manual-browser entry remains unverified outside these functional completion denominators; two restoration/commit procedures are not applicable to this already-modified live working tree.

## B. Complete requirement traceability matrix

The full matrix is reproduced in the appendix. Machine-readable copies: [CSV](../reports/upgrade/day123_requirements.csv), [JSON](../reports/upgrade/day123_requirements.json). Each clause retains its original wording, expected behavior, source, functions, artifacts, UI location, evidence, status and correction. Tests cited were executed in the final full suite; file existence alone is not the basis for PASS. Section-level evidence may cover several related clauses. The original master repeats the Day 1–3 specifications; these repeated clauses are counted once. Day 4 was read for dependencies, not implemented or included in completion percentages.

## C. Phase-specific results and corrections

Day 1: 63/63 mandatory clauses PASS. Day 2: 61/62 PASS, one UNVERIFIED. Day 3: 47/47 PASS using the explicitly permitted calendar-only contextual fallback. No remaining implementation clause is classified MISSING, FAIL or PARTIAL. These are implementation/evidence percentages; they do not assert operational model quality.

The original November 2 limit came from the available precomputed weekly classifier prediction records and observation cutoff, not a date-picker constant. The citywide regressor constructs features from observed history and horizon/target calendar information without requiring future incident records. It remains distinct from the original relative cell-level classifier and classroom patrol simulation.

Corrections completed:

1. Added trained temperature scaling and before/after calibration UI. Original validation had already been used for model selection, so calibration now uses the excluded 20 October 2025 gap origin (817 cells), before the first test origin. The original model is frozen. This single-week sample is limited and calibration worsened held-out scores; no deployment promotion occurred.
2. Added trained StandardScaler/IsolationForest, real observed scores, sensitivity checks, robust-z comparison and Overview visualization. Updated snapshots are scored without retraining on reruns.
3. Added horizon-stratified PSI/KS drift, minimum samples, two-window verified live performance checks, saved monitoring history and explicit human approval for any challenger.
4. Corrected weekly validation before aggregation: NaN observations formerly became zero through groupby summation. Negative, nonfinite, duplicate and missing-week inputs now fail explicitly.
5. Corrected bounded synchronization to preserve already-published history outside the requested window, track excluded cells, and read immutable snapshot archives via the atomic manifest pointer. A partially written flat export cannot be mixed with old metadata.
6. Strengthened SQLite with immutable forecast/outcome/evaluation triggers, saved baselines and outcome-version ordering by availability. Pending records never count as measured accuracy. Read-only assistant inspection no longer creates an empty database.
7. Corrected the v2 evaluation split: target-only splitting allowed origins preceding the fitting cutoff. v3 requires both origin and target in the same split. Retrained only the affected forecasting pipeline and repeated comparable contextual research. v1/v2 remain retained but inactive.
8. Corrected legacy recursive seasonal mixing (daily lag 7, weekly lag 52), source-revision cache invalidation and runtime fitting. Saved daily/weekly models load offline. Backtesting now uses the production training recipe entirely within the pre-test prefix, a recursive seasonal baseline and only supported horizons.
9. Added saved monthly/custom aggregate evaluation and visible warnings. These results are substantially weaker than the seasonal baseline and interval coverage is poor; the application does not hide that finding.
10. Removed duplicate optional-workspace runtime calibration fitting; it now uses the same saved gap calibrator. Updated assistant routes to current artifacts, monitoring, ledger summaries and honest limitations.
11. Completed readable verification/monitoring controls, feature flags and missing-artifact states without changing pages, theme or navigation. Added explicit SciPy dependency and deferred the optional matplotlib import so existing features can be reused without installing plotting tools.

### Direct citywide model: actual held-out results

Version `de1347cc73bbdc9d`; 12 ordered features, eight direct horizons. Original train boundary ends 2024-10-07; validation ends 2025-10-13; test origins start 2025-10-27. Origin/target purging leaves 51 through 44 test examples per horizon. Intervals use validation absolute residual finite-sample quantiles (nominal 90%), not test residual fitting. Historical availability is reconstructed from incident dates because archived as-issued source snapshots do not exist for every old origin. Empirical coverage is not accuracy or a guarantee under drift.

| h | n | MAE | RMSE | WAPE % | Coverage % | Width | Last-value MAE | Seasonal MAE | Skill vs last % | Skill vs seasonal % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 51 | 89.78 | 117.25 | 6.26 | 92.16 | 438.73 | 67.92 | 115.51 | -32.18 | 22.28 |
| 2 | 50 | 94.53 | 117.95 | 6.59 | 88.00 | 390.49 | 85.14 | 114.80 | -11.03 | 17.65 |
| 3 | 49 | 97.72 | 121.18 | 6.81 | 93.88 | 421.62 | 87.67 | 112.04 | -11.46 | 12.78 |
| 4 | 48 | 99.58 | 123.17 | 6.94 | 95.83 | 429.43 | 95.35 | 113.50 | -4.43 | 12.27 |
| 5 | 47 | 104.20 | 125.64 | 7.24 | 87.23 | 408.50 | 105.66 | 114.19 | 1.38 | 8.75 |
| 6 | 46 | 101.21 | 122.43 | 7.01 | 86.96 | 376.77 | 113.54 | 112.04 | 10.86 | 9.66 |
| 7 | 45 | 95.51 | 117.03 | 6.59 | 93.33 | 443.34 | 111.78 | 107.89 | 14.56 | 11.48 |
| 8 | 44 | 97.94 | 119.44 | 6.74 | 95.45 | 432.30 | 118.98 | 106.30 | 17.68 | 7.86 |

The model beats the seasonal baseline at every horizon, but does not consistently beat persistence. Negative skill is deterioration. All metrics are independently recomputed in tests from `predictions_test_v3.parquet`.

### Legacy recursive and aggregate evaluation

| Cadence | Test steps | MAE | RMSE | Seasonal MAE | Band coverage % |
| --- | --- | --- | --- | --- | --- |
| daily | 365 | 33.6 | 41.47 | 34.62 | 67.4 |
| weekly | 52 | 198.82 | 216.53 | 211.65 | 38.46 |

| Aggregate | Test periods | MAE | RMSE | Seasonal MAE | Band coverage % |
| --- | --- | --- | --- | --- | --- |
| Custom 14 days | 26 | 417.89 | 448.81 | 331.81 | 7.69 |
| Custom 30 days | 12 | 895.79 | 937.04 | 683.92 | 0.0 |
| Custom 7 days | 52 | 213.79 | 233.25 | 177.71 | 15.38 |
| Monthly | 11 | 934.45 | 980.19 | 697.73 | 0.0 |

One historical origin; nested aggregate groups are dependent. These are exploratory results, not calibrated joint intervals. The 365-day/52-week maximum is an inference support limit, not proof of reliable accuracy throughout it. Monthly/custom estimates use the trained daily model, not weekly counts divided into days.

### Calibration, monitoring and NLP

| Metric | Raw | Temperature-scaled |
| --- | --- | --- |
| brier | 0.4417948175726914 | 0.44179766140448173 |
| log_loss | 0.7399902406157355 | 0.7400630792899716 |
| ece | 0.006035222159623445 | 0.008109292278410628 |
| accuracy | 0.652834008097166 | 0.652834008097166 |

Temperature 1.05; 42,484 held-out classifier cell-weeks. Calibration slightly worsens Brier, log loss and ECE; classification accuracy remains 65.28%. This is not evidence of improved model quality. Original validation classifier accuracy is 65.53%, test 65.28%, macro-F1 63.11%; these close validation/test values alone cannot diagnose underfitting or overfitting without a comparable training-error analysis. No training accuracy is invented.

Isolation Forest: 342 training, 52 validation, 52 test observed weeks; test alert rate 0%, robust-z alert rate 3.85%, agreement 96.15%. Synthetic spikes and zero-count copies were detected in 100% of the constructed stress cases. There is no genuine labeled anomaly/outage accuracy estimate. Drift currently flags all 88 feature/horizon comparisons against the much older training reference; seasonality and secular shifts can explain this. It is not proof of forecast degradation. No matured live forecast sample supports real performance-drift claims yet.

NLP: 140 authored language examples, 20 per intent; 84/28/28 family-separated train/validation/test. Held-out classification accuracy 75%, macro precision 76.19%, recall 75%, F1 74.90%. At the validation-selected 0.28 confidence threshold, only 5/28 held-out requests were accepted (17.86% coverage), all five correct; 11/12 out-of-scope examples rejected. This tiny, authored benchmark and low acceptance rate limit usefulness. Confidence is an uncalibrated routing score. Unknown requests abstain; numeric answers come from read-only artifact handlers.

### Contextual ablation

Calendar is available. NOAA historical observations with verified availability are unavailable, so the explicitly allowed calendar-only fallback is active. No fake weather, future weather observations or automatic production promotion. Both variants use the corrected identical origins and production-selected parameters; these exploratory comparisons require a later untouched evaluation for promotion.

| Variant | h | n | MAE | RMSE | WAPE % | MAE improvement % |
| --- | --- | --- | --- | --- | --- | --- |
| existing | 1 | 51 | 89.78 | 117.25 | 6.26 | 0.0 |
| existing | 2 | 50 | 94.53 | 117.95 | 6.59 | 0.0 |
| existing | 3 | 49 | 97.72 | 121.18 | 6.81 | 0.0 |
| existing | 4 | 48 | 99.58 | 123.17 | 6.94 | 0.0 |
| existing | 5 | 47 | 104.2 | 125.64 | 7.24 | 0.0 |
| existing | 6 | 46 | 101.21 | 122.43 | 7.01 | 0.0 |
| existing | 7 | 45 | 95.51 | 117.03 | 6.59 | 0.0 |
| existing | 8 | 44 | 97.94 | 119.44 | 6.74 | 0.0 |
| calendar | 1 | 51 | 97.23 | 124.54 | 6.78 | -8.3 |
| calendar | 2 | 50 | 100.55 | 124.64 | 7.01 | -6.36 |
| calendar | 3 | 49 | 101.53 | 124.43 | 7.07 | -3.9 |
| calendar | 4 | 48 | 104.39 | 127.78 | 7.28 | -4.83 |
| calendar | 5 | 47 | 111.23 | 131.91 | 7.73 | -6.74 |
| calendar | 6 | 46 | 110.15 | 131.42 | 7.63 | -8.83 |
| calendar | 7 | 45 | 104.27 | 126.13 | 7.2 | -9.17 |
| calendar | 8 | 44 | 105.12 | 127.91 | 7.23 | -7.33 |

## D. AI and classical algorithm inventory

Preprocessing and metrics below are distinguished from trained models. Complete ordered model inputs and manifests are in the inventory JSON.

| Algorithm / purpose | Source and inputs | Output / training status | Evaluation and UI / limitations |
| --- | --- | --- | --- |
| LightGBM multiclass relative cell-level classification | src/train.py; features.py; dynamic lag, static and cluster features from model_table | Trained original models/lgbm.joblib; Low/Medium/High probabilities | 42,484 test rows: accuracy65.28%, macroF1 63.11%; original seven pages; relative class ≠ count |
| LightGBM pooled direct regression | src/upgrade/forecast.py; observed origin count,lag1/4/12,rolling4/12,trend,horizon,target sin/cos | Trained v3; aggregate count + validation-residual band | Eight horizon results above; Overview; retrospective availability assumption |
| LightGBM recursive count regression | src/forecast.py; daily/weekly historical lags,rolling,calendar; seasonal mixture | Saved daily/weekly models; recursive future counts | Backtest above; Predict a Cell; weak long-range/aggregate bands |
| KMeans + fitted StandardScaler | src/cluster.py; original static feature list in kmeans.joblib | Trained six clusters; original model preserved | Silhouette0.32385; Overview group profiles, maps; descriptive groups not future labels |
| Temperature scaling | src/upgrade/calibration.py; existing classifier log probabilities | Fitted scalar1.05; separate artifact; original probabilities unchanged | Reserved gap origin → untouchedtest; Model Evaluation + optional planning workspace; one-week limitation |
| Isolation Forest + fitted StandardScaler | src/upgrade/anomaly.py; count,prior median,residual,MAD,change | Trained150trees; observed anomaly scores | Observed alert rates and synthetic stress tests above; Overview; no causal labels |
| PSI / two-sample KS; rolling performance rules | src/upgrade/drift.py; training reference vs recent12weeks, stratifiedhorizon; verified ledger | Statistical diagnostics, not trained ML models | Stable/shifted/constant/empty fixtures; Model Evaluation; exploratory thresholds |
| Contextual LightGBM research variants | src/upgrade/context.py; existing features plus month,season,ISO week,holiday count | Two separate trained experiment artifacts | Ablation above; Overview/Model Evaluation; weather unavailable; not approved |
| TF-IDF + Logistic Regression intent classifier | src/upgrade/assistant.py; grouped language examples;unigrams+bigrams | Trained saved sklearn Pipeline; seven intents,confidence,abstention | Metrics above; How It Works; small authored benchmark and low coverage |
| CSP bounded backtracking with pruning | src/upgrade/resource_sim.py; fictional integer units,budget,min/max,workload,priorities | Computed feasible optimum,comparison,explored/prunednodes,runtime; no ML training | Small exhaustive optimality fixtures; Simulation; hypothetical utility not prevention |
| BFS / Dijkstra graph search | src/city_graph.py; H3 adjacency,existing costs | Paths,hop coverage,response distances; no ML training | Original graph tests; Risk Map/Patrol Allocation/Simulation; classroom costs |
| Greedy coverage + local search | src/patrol.py; original classifier graph,unitbudget,hopradius | Existing simulated selection; no ML training | Original tests and historical replay; unchanged; new forecasts not connected |
| Seeded simulation baselines / historical replay | src/simulate.py; original past graph periods | Comparison coverage/cost statistics | Original tests + Simulation; random baseline explicitly educational, never future forecasts |
| TreeSHAP explanations | src/explain.py / app.py original explanation path; classifier features | Feature contributions from trained tree model | Predict a Cell; explanatory association not causality |
| Original logistic-regression classification baseline | src/train.py; original feature table | Saved validation benchmark; no standalone active saved model | reports/val_metrics.json; Model Evaluation; not a second production model |

## E. Dataset inventory

[Full machine-readable inventory](../reports/upgrade/day123_inventory.json) contains every enumerated CSV/parquet/GeoJSON record count, column list, missing-value counts and percentages, source, date range, preprocessing/consumer mapping, plus documentation hashes and model load hashes. Derived test-prediction files are evaluation records, not synthetic crime data. Temporary synthetic fixtures were never published into production datasets.

| File | Source / kind | Records | Columns | Date coverage |
| --- | --- | --- | --- | --- |
| data/processed/app_roads.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 20193 | 1 | None → None |
| data/processed/app_table.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 85785 | 36 | 2024-10-21 00:00:00 → 2026-10-26 00:00:00 |
| data/processed/cell_static.parquet | OSM/ACS/boundary derived fixed-cell features; derived from real observations | 817 | 11 | None → None |
| data/processed/cells.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 817 | 3 | None → None |
| data/processed/clusters.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 817 | 2 | None → None |
| data/processed/crimes_clean.parquet | Filtered City of Chicago records; derived from real observations | 728577 | 12 | 2018-01-01 00:00:00 → 2026-11-01 23:57:00 |
| data/processed/model_table.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 365199 | 32 | 2018-03-26 00:00:00 → 2026-10-26 00:00:00 |
| data/processed/panel.parquet | Derived fixed-grid Chicago incident counts; derived from real observations | 376637 | 8 | 2018-01-01 00:00:00 → 2026-10-26 00:00:00 |
| data/raw/acs_community_areas.csv | US Census ACS; project supplied aggregate community file; real source | 77 | 3 | None → None |
| data/raw/crimes_raw.csv | City of Chicago Socrata ijzp-q8t2; supplied downloaded records; real source | 2161612 | 8 | 2018-01-01 00:00:00 → 2026-11-15 23:55:00 |
| data/upgrade/context_weekly.parquet | Programmatic US federal holiday calendar (OPM rules); deterministic calendar | 471 | 5 | 2018-01-01 00:00:00 → 2027-01-04 00:00:00 |
| data/upgrade/incident_ledger.parquet | Chicago source; original cleaned incidents plus incremental sync; derived from real observations | 731061 | 5 | 2018-01-01 00:00:00 → 2026-11-15 23:55:00 |
| data/upgrade/intents.csv | Original synthetic language examples, not crime data; synthetic language | 140 | 5 | None → None |
| data/upgrade/snapshots/weekly_counts_73b5e3b9d8b2595b.parquet | Derived fixed-grid Chicago incident counts; derived from real observations | 463 | 5 | 2018-01-01 00:00:00 → 2026-11-09 00:00:00 |
| data/upgrade/snapshots/weekly_counts_c7db6ea9bebf4847.parquet | Derived fixed-grid Chicago incident counts; derived from real observations | 463 | 5 | 2018-01-01 00:00:00 → 2026-11-09 00:00:00 |
| data/upgrade/snapshots/weekly_counts_ef83bf0a7f08d698.parquet | Derived fixed-grid Chicago incident counts; derived from real observations | 461 | 5 | 2018-01-01 00:00:00 → 2026-10-26 00:00:00 |
| data/upgrade/weekly_counts.parquet | Derived fixed-grid Chicago incident counts; derived from real observations | 463 | 5 | 2018-01-01 00:00:00 → 2026-11-09 00:00:00 |
| reports/predictions_test.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 42484 | 9 | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| reports/predictions_val.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 42484 | 10 | 2024-10-21 00:00:00 → 2025-10-13 00:00:00 |
| reports/upgrade/anomaly_scores.parquet | Derived fitted anomaly model scores of observed Chicago counts; derived from real observations | 451 | 14 | 2018-03-26 00:00:00 → 2026-11-09 00:00:00 |
| reports/upgrade/archive_pre_audit/context_predictions.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 832 | 6 | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| reports/upgrade/calibrated_test_probabilities.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 42484 | 6 | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| reports/upgrade/calibration_gap_predictions.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 817 | 6 | 2025-10-20 00:00:00 → 2025-10-20 00:00:00 |
| reports/upgrade/context_predictions.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 760 | 6 | 2025-11-03 00:00:00 → 2026-10-19 00:00:00 |
| reports/upgrade/predictions_test.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 416 | 9 | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| reports/upgrade/predictions_test_v2.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 416 | 10 | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| reports/upgrade/predictions_test_v3.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 380 | 10 | 2025-11-03 00:00:00 → 2026-10-19 00:00:00 |
| reports/upgrade/recursive_aggregate_test.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 101 | 8 | None → None |
| reports/upgrade/recursive_daily_test.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 365 | 6 | 2025-02-05 00:00:00 → 2026-02-04 00:00:00 |
| reports/upgrade/recursive_weekly_test.parquet | Derived project data/evaluation artifact; see producing module; derived from real observations | 52 | 6 | 2025-02-03 00:00:00 → 2026-01-26 00:00:00 |
| data/raw/chicago_city_boundary.geojson | City of Chicago city boundary; real source geometry | 1 | 4 | None → None |
| data/raw/community_areas.geojson | City of Chicago community area boundaries; real source geometry | 77 | 5 | None → None |

Raw OSM PBF is 103,404,599 bytes. Its element count could not be reproduced because `osmium` is absent; derived OSM features load. `matplotlib` is also absent from this runtime; the optional plot import is now lazy. This audit did not claim a clean raw-data rebuild or a fresh environment install.

Latest complete published observation: week 2026-11-09 through 2026-11-15; snapshot `73b5e3b9d8b2595b`. Last successful source synchronization metadata: `2026-12-03T08:57:02.826871Z`. Source is official Chicago Socrata `ijzp-q8t2`, filtered by the existing incident-type/coordinate/fixed-grid contract. Reporting delay is a configurable 14-day assumption, not a guarantee. Freshness age changes with Chicago's current date. Do not equate file modification time, snapshot creation, incident cutoff, forecast origin and issue time.

No fresh successful online source request is claimed by this audit. Real source metadata is retained; integration tests replace only external fetch responses with explicit controlled fixtures and run actual cleaning, publication and trained inference in temporary paths. API failure tests preserve the last valid snapshot. Bounded overlap updates cannot discover arbitrary source revisions outside the fetched window.

## F. Model artifact inventory

All twelve enumerated joblib files loaded successfully. Metadata/feature arrays, SHA256 and recorded training dates are in the full inventory. Missing original training timestamps remain unknown, not inferred from file times. Original classifier split sizes and evaluation reports are preserved. v1/v2 direct models are obsolete and retained only for provenance. Current inference selects v3. Experimental context models remain separate.

| Artifact | Load | State | Training timestamp recorded |
| --- | --- | --- | --- |
| models/kmeans.joblib | PASS | active | Not recorded in artifact metadata |
| models/lgbm.joblib | PASS | active | Not recorded in artifact metadata |
| models/upgrade/anomaly_detector.joblib | PASS | active | 2026-12-03T15:06:35.613701+00:00 |
| models/upgrade/context_experiment_calendar.joblib | PASS | experimental | 2026-12-04T03:51:29.348262+00:00 |
| models/upgrade/context_experiment_existing.joblib | PASS | experimental | 2026-12-04T03:51:29.348262+00:00 |
| models/upgrade/intent_model.joblib | PASS | active | 2026-12-03T14:29:52.495400+00:00 |
| models/upgrade/recursive_daily.joblib | PASS | active | 2026-12-03T15:15:35.540487+00:00 |
| models/upgrade/recursive_weekly.joblib | PASS | active | 2026-12-03T15:15:41.242414+00:00 |
| models/upgrade/temperature_scaler.joblib | PASS | active | 2026-12-04T03:58:18.132377+00:00 |
| models/upgrade/weekly_direct_v1.joblib | PASS | obsolete; feature contract superseded, not used by app | 2026-12-03T05:20:45.622142+00:00 |
| models/upgrade/weekly_direct_v2.joblib | PASS | obsolete; origin-purge defect corrected in v3; retained for provenance | 2026-12-03T08:13:25.063875+00:00 |
| models/upgrade/weekly_direct_v3.joblib | PASS | active | 2026-12-04T03:51:04.396088+00:00 |

Original classifier training uses 279,414 cell-weeks, validation/test each 42,484; target is next-week relative class. KMeans uses 817 fixed cells and its saved feature list. Direct v3 uses the weekly snapshot and purged supervised examples (2,700 train, 380 validation, 380 test), with final refit through validation and untouched test origins. Anomaly training and NLP sizes are reported above. Calibration uses 817 gap rows and 42,484 test rows. Recursive production artifacts train through daily 2026-11-15 / weekly 2026-11-09; their earlier-origin evaluation is separate from production fitting. Recursive input definitions live in `_feature_row`; context feature lists and comparison splits are embedded in `context_ablation.json`. All models are trusted local project artifacts; hashes validate consistency, not the trustworthiness of arbitrary downloaded pickle files.

## G. Cross-phase integration results

| Scenario | Result | Evidence |
| --- | --- | --- |
| INT-A | PASS — Validated sync advances snapshot, freshness, features, origin, supported dates and chart. | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| INT-B | PASS — Actual model inference is saved with matching version/snapshot and no rerun duplicates. | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| INT-C | PASS — Pending forecast acquires only completed matching outcomes; errors/revisions preserve issued prediction. | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| INT-D | PASS — Updated eligible observations feed compatible anomaly/drift pipelines; insufficient live outcomes abstain. | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| INT-E | PASS — Contextual joins and comparisons use identical chronological origins/targets; production preserved. | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| INT-F | PASS — Assistant reads actual metrics, current forecast/freshness, anomaly/drift/context and ledger summaries. | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| INT-G | PASS — Fictional CSP executes independently of network, observations or forecast models. | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| INT-H | PASS — Fresh process loads artifacts; reopened SQLite retains immutable predictions and outcomes; no runtime fits. | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |

Production ledger is not populated with invented future outcomes. Restart evidence consists of reopened SQLite/files and new Streamlit AppTest instances with saved artifacts, not a claimed browser/server restart recording. Controlled time increments +1/+7/+14 days prove increasing age without moving cutoff; a valid new eligible week advances snapshot/origin and inference. Same-week dates, all eight horizons, unsupported dates, finite bounds, immutable verification/revisions and current monitoring are exercised.

## H. Hardcoding and cache audit

Runtime origins, selected weeks, age, issue timestamps, probabilities, counts, bands, metrics, anomaly/drift scores and solver allocations come from observations, saved models/reports or actual calculations. Historic train/test boundaries, seed42, hyperparameters, reporting-delay14, PSI0.2 and review heuristics are legitimate documented configuration, not claimed measurements. Authored NLP language examples and CSP priorities are explicitly fictional; crime records are not.

Old v1/v2 evaluations and the original recursive report remain as historical artifacts, with current UI/assistant readers pointing to v3/current recursive results. Duplicate validation-based temperature fitting was removed. Model readers validate hashes before loading where implemented; direct bundle cache is keyed by artifact revision; daily history by source revision; atomic snapshot data and metadata travel together. The original sidebar historical classifier selector still uses the original prediction table, intentionally separate from current aggregate origins.

## I. UI audit

All seven original pages were rendered through Streamlit AppTest. Context/assistant/CSP, calibration/anomaly/drift, horizon selection, missing artifacts, feature flags and pending→verified ledger UI were exercised. No browser screenshots, mobile-width/pixel inspection or human clicks are claimed. Existing screenshots predate this audit; use the supplied checklist for those remaining visual checks.

| Page | Verified connected functionality |
| --- | --- |
| Overview | Original summary/groups; Data freshness/explicit sync; citywide date/origin/issue/count/interval/history chart; readable horizon and baseline results; context and observed anomalies |
| Risk Map | Original H3 geometry, historical class selector, interactive map data; no new forecast-based officer assignment |
| Predict a Cell | Original classifier/explanations/history; saved daily/weekly regression, monthly/custom daily aggregation, actual backtests and weak-band warnings |
| Patrol Allocation | Original classroom graph allocation and maps retained; new regression excluded |
| Simulation | Original historical replay plus independent fictional community CSP controls, constraints, baseline and search statistics |
| Model Evaluation | Original classifier reports; immutable forecast history/verify/filter/export; calibration reliability; horizon drift; contextual comparison; NLP evaluation |
| How It Works | Original methodology and trained read-only analytics assistant, session messages, sources, abstention and clear control |

Optional planning workspace is preserved (comparison, scenarios, confidence, history/release checks). Its calibration display now loads the same saved calibrator; it does not fit during a UI rerun. UI functional completion does not imply every display width or interaction has been visually certified.

## J. Actual automated execution

Initial full suite: **139 passed, 0 failed, 0 skipped**, 18 warnings, 75.42 s (`reports/upgrade/day123_baseline_pytest.log`). Final full suite: **161 passed, 0 failed, 0 skipped**, 27 warnings, 98.40 s ([saved log](../reports/upgrade/day123_final_pytest.log)). The repository-wide whitespace check reports extensive existing CRLF/trailing-whitespace differences; existing formatting was preserved rather than normalizing unrelated user files. Warnings include pandas future concatenation behavior and framework/library notices; they are retained in the log. Intermediate monitoring testing exposed NaN aggregation failure, which was fixed; final suite includes that regression. No valid assertions were removed to manufacture success. Changing horizon sample sizes accompanied stronger origin-purge checks.

Commands executed from `/home/ayesha/Downloads/3171_Project/ai` (using the existing Linux virtual environment):

```bash
.venv/bin/python -m pytest -q
.venv/bin/python -m src.upgrade.forecast --train
.venv/bin/python -m src.upgrade.calibration --train
.venv/bin/python -m src.upgrade.anomaly --train
.venv/bin/python -m src.upgrade.drift --evaluate
.venv/bin/python -m src.upgrade.context --experiment
.venv/bin/python -m src.forecast --train
.venv/bin/python -m src.forecast --evaluate
.venv/bin/python -m pytest -q > reports/upgrade/day123_final_pytest.log 2>&1
```

Training/evaluation logs are under `reports/upgrade/`: `direct_v3_training_run.log`, `calibration_run.log`, `anomaly_run.log`, `drift_run.log`, `context_v3_run.log`, `recursive_training_run.log`, `recursive_evaluation_run.log`. Final reports use actual saved outputs. Legacy `checks/check_phase*.py` raw rebuild pipelines were not rerun wholesale; the original pytest suite and all upgrade tests were run. No new online weather download, raw PBF rebuild, clean dependency installation or browser visual verification is claimed.

Failure coverage includes network/API failure and retry, duplicate/idempotent sync, bounded history preservation, corrupt/missing/nonfinite input, hash/contract mismatch, empty/pending ledger, future-outcome rejection, missing context, insufficient drift samples, unknown/injection assistant input, unsupported date and infeasible CSP. Persisted artifact/model consistency and recalculated metrics are tested.

## K. Known limitations and remaining actions

1. **Mandatory unverified evidence:** independently labeled real source outage dates are unavailable. Synthetic zero/spike perturbations and missing-week rejection cannot replace that evidence. Obtain a documented outage catalog and evaluate the frozen detector against it; do not invent labels. This is the strict Day 4 blocker.
2. Manual visual/mobile checks are outstanding; AppTest verifies rendered functionality, not pixel layout. Checklist supplied. No new browser screenshots claimed.
3. No independently verified live forecast accuracy until genuine eligible outcomes mature; calendar passage alone cannot verify forecasts.
4. Direct v3 does not dominate persistence. Legacy monthly/custom aggregate forecasts lose to their seasonal baseline and bands under-cover severely. These are research estimates, not reliable operational guarantees.
5. Calibration has one-week support and slightly worsens test metrics. Preserve raw production probabilities; do not claim improvement.
6. NLP has low held-out acceptance and a small authored dataset. Larger independent real-user evaluation is needed before strong usability claims.
7. Weather/optional service datasets unavailable; documented calendar-only fallback is valid. No weather-benefit claim.
8. Historical reporting-availability reconstruction, fixed incident categories/geography, source revisions and reporting delay limit interpretation. Recorded incidents are not all crime.
9. Raw OSM count/rebuild and optional plot dependencies unavailable in this environment; original derived artifacts load. These are reproduction limitations, not fabricated successful rebuilds.
10. Challenger context evaluation uses already-examined historical test data. Promotion needs later untouched evaluation and authorized review. No automatic retraining/replacement or new enforcement assignment.

## L. Final readiness decision and changed files

**NOT READY FOR DAY 4.** Automated implementation checks pass, but the mandatory real-outage evaluation lacks evidence. The permitted weather fallback is not treated as a failed Day 3 requirement. No Day 4 report-export/package/demo feature was implemented as part of this correction.

Created this audit: `src/upgrade/calibration.py`, `anomaly.py`, `drift.py`; monitoring/integration/recursive evaluation tests; trained monitoring and corrected forecasting artifacts/reports; the three requested documentation files plus matrix/inventory CSV/JSON. Updated: `app.py`, `requirements.txt`, `src/features.py`, `src/cluster.py`, `src/planning_tools.py`, `src/forecast.py`, `src/upgrade/__init__.py`, `data_sync.py`, `forecast.py`, `verification.py`, `context.py`, `assistant.py`, related forecast/assistant/UI tests, and supersession notices in earlier reports. Many files were already untracked or modified before this audit; Git status is not presented as evidence that all listed working-tree changes were authored here. Original CSS/assets/navigation and preexisting user changes were preserved.

Final deliverables:

- [Simple UI verification](DAY_1_2_3_SIMPLE_UI_VERIFICATION.md)
- [Complete feature navigation](COMPLETE_FEATURE_NAVIGATION_GUIDE.md)
- [Requirement CSV](../reports/upgrade/day123_requirements.csv)
- [Dataset/model inventory](../reports/upgrade/day123_inventory.json)
- [Final pytest log](../reports/upgrade/day123_final_pytest.log)

## Appendix: full clause-by-clause evidence

### D1-001 — NOT APPLICABLE

**Original requirement / expected functionality:** Concepts: ETL, schema validation, temporal availability, reproducibility.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | False |
| Issue | Explanatory concepts or illustrative example, not a prescribed runtime value. |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-002 — PASS

**Original requirement / expected functionality:** Reuse fetch_data.py Socrata endpoint https://data.cityofchicago.org/resource/ijzp-q8t2.csv and its eight fields

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-003 — PASS

**Original requirement / expected functionality:** inspect clean_data.py for exact violent-type and coordinate rules.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-004 — PASS

**Original requirement / expected functionality:** Do not change target definition silently.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-005 — PASS

**Original requirement / expected functionality:** Implement src/upgrade/data_sync.py with --start, --end, --offline, --dry-run.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-006 — PASS

**Original requirement / expected functionality:** Fetch bounded date windows, stable ID ordering, pagination, retries/backoff for 429/5xx, timeout and staging.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-007 — PASS

**Original requirement / expected functionality:** Validate response headers, unique IDs, dates, coordinates and expected row counts

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-008 — PASS

**Original requirement / expected functionality:** never interpret failed downloads as zero crimes.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-009 — PASS

**Original requirement / expected functionality:** Re-fetch overlapping recent weeks to handle revisions, deduplicate by ID, preserve snapshot hashes and fetched_at.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-010 — PASS

**Original requirement / expected functionality:** Only publish complete eligible weeks after a configurable reporting delay (start with 14 days as a conservative assumption, not a guarantee).

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-011 — PASS

**Original requirement / expected functionality:** Existing panel contains fixed-grid counts

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-012 — PASS

**Original requirement / expected functionality:** aggregate historical panel to citywide counts using same coverage and report excluded cells.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-013 — PASS

**Original requirement / expected functionality:** For new data use the same fixed cell universe and cleaning rules

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-014 — PASS

**Original requirement / expected functionality:** track out-of-grid counts separately.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-015 — PASS

**Original requirement / expected functionality:** If raw history unavailable, bootstrap from panel and append only nonoverlapping eligible weeks

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-016 — PASS

**Original requirement / expected functionality:** do not claim incident-level dedup across old aggregate history.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-017 — PASS

**Original requirement / expected functionality:** Revisions require rebuilding affected weeks from raw snapshots.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-018 — PASS

**Original requirement / expected functionality:** Do not modify splits.py or old panel.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-019 — PASS

**Original requirement / expected functionality:** Save weekly_counts.parquet with week_start,count,coverage_version,snapshot_id,available_at and manifest JSON.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-020 — PASS

**Original requirement / expected functionality:** Missing weeks remain missing, never silently zero-filled.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-021 — PASS

**Original requirement / expected functionality:** Offline mode uses committed panel and clearly labels cutoff.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-022 — PASS

**Original requirement / expected functionality:** UI: Overview freshness card, sync status, last observed week, last fetch and warning.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / UI |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py ; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-023 — PASS

**Original requirement / expected functionality:** Test duplicates, empty/partial response, retry, missing week, idempotency, rollback.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-024 — PASS

**Original requirement / expected functionality:** Output: validated weekly series and freshness metadata.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-025 — PASS

**Original requirement / expected functionality:** Gate: old artifacts unchanged, dates contiguous or explicitly blocked.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Dataset / model artifact | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI / area | Overview / Data freshness / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-026 — NOT APPLICABLE

**Original requirement / expected functionality:** Concepts: supervised learning, direct forecasting, lag features, temporal splits, baselines.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | False |
| Issue | Explanatory concepts or illustrative example, not a prescribed runtime value. |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-027 — PASS

**Original requirement / expected functionality:** Implement src/upgrade/forecast.py.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-028 — PASS

**Original requirement / expected functionality:** Aggregate panel by week

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-029 — PASS

**Original requirement / expected functionality:** build features count at origin, lag 1/4/12, rolling means/std 4/12, trend mean4-minus-mean12, target week sin/cos (ISO week), horizon h.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-030 — PASS

**Original requirement / expected functionality:** Sort and assert unique consecutive weeks.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-031 — PASS

**Original requirement / expected functionality:** For h=1..8 set target_count = count.shift(-h) on the citywide series

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-032 — PASS

**Original requirement / expected functionality:** do not shift across gaps.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-033 — PASS

**Original requirement / expected functionality:** Train a pooled direct LightGBM regressor with horizon as feature (efficient for four days)

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-034 — NOT APPLICABLE

**Original requirement / expected functionality:** optionally compare separate horizon models if enough samples.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | False |
| Issue | Optional alternative/source; default pooled model and allowed calendar fallback retained. |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-035 — PASS

**Original requirement / expected functionality:** No cell-level forecasts are added.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-036 — PASS

**Original requirement / expected functionality:** Use existing chronological boundaries as starting points, but require target week within the same split and purge crossing origins

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-037 — PASS

**Original requirement / expected functionality:** fit only train, tune on validation, freeze test.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-038 — PASS

**Original requirement / expected functionality:** Rolling-origin test uses observations available at each origin

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-039 — PASS

**Original requirement / expected functionality:** report retrospective availability assumptions when snapshots unavailable.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-040 — PASS

**Original requirement / expected functionality:** Compare last observed count and seasonal naive (target week minus 52 weeks, only if observed).

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-041 — PASS

**Original requirement / expected functionality:** Suggested grid: num_leaves 7/15, learning_rate .03/.05, n_estimators 100/300, min_child_samples 15/30

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-042 — PASS

**Original requirement / expected functionality:** choose validation MAE, limit to 8 combinations, seed 42, n_jobs=4.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-043 — PASS

**Original requirement / expected functionality:** Clamp negative outputs to zero

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-044 — PASS

**Original requirement / expected functionality:** preserve floats for evaluation.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-045 — PASS

**Original requirement / expected functionality:** Save bundle with feature order, training cutoff and horizon support.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-046 — PASS

**Original requirement / expected functionality:** `python -m src.upgrade.forecast --train`

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-047 — PASS

**Original requirement / expected functionality:** `--evaluate`

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-048 — PASS

**Original requirement / expected functionality:** `--origin YYYY-MM-DD --horizon 4`.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-049 — PASS

**Original requirement / expected functionality:** UI in Overview expander: future date selector maps to Monday, shows issue date, origin, target range, horizon, count estimate, baseline and data age.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / UI |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py ; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-050 — PASS

**Original requirement / expected functionality:** Reject dates beyond eight weeks or before origin

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-051 — PASS

**Original requirement / expected functionality:** never substitute stale forecast as current.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-052 — NOT APPLICABLE

**Original requirement / expected functionality:** Output example: origin Oct 26, h=7, target Dec 14, estimate 500 (illustrative only).

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | False |
| Issue | Explanatory concepts or illustrative example, not a prescribed runtime value. |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-053 — PASS

**Original requirement / expected functionality:** Gate: changing future observations cannot alter features at origin

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-054 — PASS

**Original requirement / expected functionality:** no target leakage

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-055 — PASS

**Original requirement / expected functionality:** all horizons have independent test metrics.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Dataset / model artifact | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI / area | Overview / Citywide incident-volume forecast / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-056 — PASS

**Original requirement / expected functionality:** Reuse same regression model, not a redundant second point model.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Dataset / model artifact | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI / area | Overview / Historical test performance by horizon / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-057 — PASS

**Original requirement / expected functionality:** Train quantile LightGBM models objective=quantile, alpha=.1 and .9, or use validation absolute residual quantiles per horizon as a simpler fallback.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Dataset / model artifact | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI / area | Overview / Historical test performance by horizon / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-058 — PASS

**Original requirement / expected functionality:** For residual interval use finite-sample quantile, report empirical coverage and width

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Dataset / model artifact | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI / area | Overview / Historical test performance by horizon / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-059 — PASS

**Original requirement / expected functionality:** do not promise nominal coverage under drift.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Dataset / model artifact | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI / area | Overview / Historical test performance by horizon / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-060 — PASS

**Original requirement / expected functionality:** Sort crossing quantiles and clamp lower to zero.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Dataset / model artifact | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI / area | Overview / Historical test performance by horizon / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-061 — PASS

**Original requirement / expected functionality:** Evaluate MAE=mean(abs(y-p)), RMSE=sqrt(mean((y-p)^2)), WAPE=sum(abs error)/sum(actual) if denominator positive, interval coverage and mean width.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Dataset / model artifact | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI / area | Overview / Historical test performance by horizon / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-062 — PASS

**Original requirement / expected functionality:** Report per horizon n, date range, baseline skill=1-MAE_model/MAE_baseline if baseline MAE positive.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Dataset / model artifact | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI / area | Overview / Historical test performance by horizon / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-063 — PASS

**Original requirement / expected functionality:** No percentage accuracy invented for regression.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Dataset / model artifact | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI / area | Overview / Historical test performance by horizon / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-064 — PASS

**Original requirement / expected functionality:** Chart actual vs forecast with interval, separate historical and future series.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Dataset / model artifact | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI / area | Overview / Historical test performance by horizon / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-065 — PASS

**Original requirement / expected functionality:** Save horizon_metrics.json and predictions_test.parquet with origin,target,horizon,actual,pred,lower,upper,model_version.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Dataset / model artifact | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI / area | Overview / Historical test performance by horizon / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-066 — PASS

**Original requirement / expected functionality:** Gate: finite predictions, lower<=upper, no test tuning, metrics recomputable.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Dataset / model artifact | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI / area | Overview / Historical test performance by horizon / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D1-067 — PASS

**Original requirement / expected functionality:** If time short ship point model + validation residual interval first.

| Trace | Evidence |
| --- | --- |
| Phase / source | 1 / docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Dataset / model artifact | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI / area | Overview / Historical test performance by horizon / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_forecast.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-001 — PASS

**Original requirement / expected functionality:** Implement src/upgrade/verification.py using sqlite3.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-002 — PASS

**Original requirement / expected functionality:** Table forecasts: id, issued_at_utc, origin_week, target_week, horizon, data_snapshot_id, model_version, point, lower, upper, mode (live/replay), UNIQUE(model_version,data_snapshot_id,origin_week,target_week,mode).

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-003 — PASS

**Original requirement / expected functionality:** Separate outcomes table keyed by target_week and snapshot_id with actual_count, available_at, completeness_status.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-004 — PASS

**Original requirement / expected functionality:** Separate evaluations table keyed by forecast_id and outcome snapshot, verified_at, absolute_error, squared_error, covered.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-005 — PASS

**Original requirement / expected functionality:** Use transactions and parameterized SQL

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-006 — PASS

**Original requirement / expected functionality:** no UPDATE of original predictions.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-007 — PASS

**Original requirement / expected functionality:** A forecast issued after target starts is replay, never live.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-008 — PASS

**Original requirement / expected functionality:** Verify only completed eligible weeks with matching coverage and target definition

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-009 — PASS

**Original requirement / expected functionality:** pending otherwise.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-010 — PASS

**Original requirement / expected functionality:** Revised data creates new outcome version

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-011 — PASS

**Original requirement / expected functionality:** retain previous evaluation.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-012 — PASS

**Original requirement / expected functionality:** Dashboard Model Evaluation tab: pending/verified/revised, filters by horizon/model/mode, MAE/RMSE/WAPE/coverage, sample size, export CSV.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / UI |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py ; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-013 — PASS

**Original requirement / expected functionality:** Historical replay is separate from actual live performance.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-014 — PASS

**Original requirement / expected functionality:** Test duplicate save, restart persistence, future outcome rejected, revised outcome, exact known metric fixture.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-015 — PASS

**Original requirement / expected functionality:** Output: immutable prediction history and reproducible scores.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-016 — PASS

**Original requirement / expected functionality:** Gate: no live accuracy until real outcomes available.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Dataset / model artifact | data/upgrade/forecast_history.db |
| UI / area | Overview / Save forecast; Model Evaluation / Forecast history and verification / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-017 — PASS

**Original requirement / expected functionality:** Existing classifier has predict_proba and saved validation/test predictions.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Dataset / model artifact | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI / area | Model Evaluation / Classifier probability calibration / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-018 — PASS

**Original requirement / expected functionality:** Inspect their columns before use

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Dataset / model artifact | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI / area | Model Evaluation / Classifier probability calibration / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-019 — PASS

**Original requirement / expected functionality:** obtain raw probabilities from existing model if necessary.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Dataset / model artifact | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI / area | Model Evaluation / Classifier probability calibration / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-020 — PASS

**Original requirement / expected functionality:** For historical research only, fit temperature scaling on validation logits log(clip(p,1e-12,1)), minimize multiclass log loss with scipy if available or bounded grid of T values .25..4

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Dataset / model artifact | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI / area | Model Evaluation / Classifier probability calibration / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-021 — PASS

**Original requirement / expected functionality:** softmax(logp/T).

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Dataset / model artifact | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI / area | Model Evaluation / Classifier probability calibration / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-022 — PASS

**Original requirement / expected functionality:** Never fit on test.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Dataset / model artifact | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI / area | Model Evaluation / Classifier probability calibration / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-023 — PASS

**Original requirement / expected functionality:** Compare raw vs calibrated on untouched test using multiclass Brier mean(sum((p-onehot)^2)), log loss, 10-bin top-label ECE and reliability chart with counts.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Dataset / model artifact | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI / area | Model Evaluation / Classifier probability calibration / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-024 — PASS

**Original requirement / expected functionality:** Calibration is not accuracy and does not guarantee future correctness.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Dataset / model artifact | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI / area | Model Evaluation / Classifier probability calibration / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-025 — PASS

**Original requirement / expected functionality:** Store calibrator separately

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Dataset / model artifact | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI / area | Model Evaluation / Classifier probability calibration / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-026 — PASS

**Original requirement / expected functionality:** do not feed calibrated outputs into patrol graph.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Dataset / model artifact | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI / area | Model Evaluation / Classifier probability calibration / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-027 — PASS

**Original requirement / expected functionality:** If existing model training provenance makes validation unsuitable for independent calibration, split validation chronologically into tuning/calibration subsets and disclose limitations.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Dataset / model artifact | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI / area | Model Evaluation / Classifier probability calibration / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | Original validation was reused for model selection. Corrected by calibrating on the excluded gap week after validation and before test; original classifier remains frozen. |
| Correction | Completed; one-week calibration representativeness remains limited. |

### D2-028 — PASS

**Original requirement / expected functionality:** UI Model Evaluation expander: before/after metrics, confidence bins, sample sizes.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Dataset / model artifact | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI / area | Model Evaluation / Classifier probability calibration / UI |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py ; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-029 — PASS

**Original requirement / expected functionality:** Test probabilities sum to 1, finite, class order Low/Medium/High, no mutation of original model.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Dataset / model artifact | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI / area | Model Evaluation / Classifier probability calibration / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-030 — PASS

**Original requirement / expected functionality:** Gate: report actual results even if calibration worsens.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Dataset / model artifact | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI / area | Model Evaluation / Classifier probability calibration / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-031 — PASS

**Original requirement / expected functionality:** Implement src/upgrade/anomaly.py.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-032 — PASS

**Original requirement / expected functionality:** Use citywide weekly count, lagged rolling median, residual from expected count, rolling MAD, week-over-week change, optional category shares only if consistent historical data available.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-033 — PASS

**Original requirement / expected functionality:** Expected count uses prior weeks only

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-034 — PASS

**Original requirement / expected functionality:** current observation is allowed for retrospective detection, not forecasting.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-035 — PASS

**Original requirement / expected functionality:** Fit StandardScaler and IsolationForest(n_estimators=150, contamination=.03, random_state=42) on train only.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-036 — PASS

**Original requirement / expected functionality:** Tune alert threshold on validation with review capacity and sensitivity analysis

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-037 — PASS

**Original requirement / expected functionality:** contamination is an assumption, not known anomaly prevalence.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-038 — PASS

**Original requirement / expected functionality:** Compare robust z-score baseline

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-039 — PASS

**Original requirement / expected functionality:** handle MAD=0.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-040 — PASS

**Original requirement / expected functionality:** Score observed weeks, show unusual increases/decreases and data-quality review status.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-041 — PASS

**Original requirement / expected functionality:** No neighborhood/person alerts or deployment recommendations.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-042 — PASS

**Original requirement / expected functionality:** Save anomaly_detector.joblib, scores.parquet and metadata.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-043 — PASS

**Original requirement / expected functionality:** UI Overview expander: count chart, expected band, anomaly markers, review note.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / UI |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py ; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-044 — UNVERIFIED

**Original requirement / expected functionality:** Evaluate alert rate, stability, known data outage checks and synthetic perturbation sensitivity separately from real performance

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | No labeled genuine outage catalog exists. Missing-week rejection and separate synthetic zero/spike tests executed. |
| Correction | Obtain genuine independently labeled source outage dates before claiming outage sensitivity. |

### D2-045 — PASS

**Original requirement / expected functionality:** no invented ground-truth accuracy.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-046 — PASS

**Original requirement / expected functionality:** Test constant series, missing data, injected spike, deterministic seed.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-047 — PASS

**Original requirement / expected functionality:** Gate: alerts explicitly not evidence of crime or causality.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Dataset / model artifact | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI / area | Overview / Observed incident anomalies / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-048 — PASS

**Original requirement / expected functionality:** Implement src/upgrade/drift.py.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-049 — PASS

**Original requirement / expected functionality:** Compare recent eligible observed feature windows (e.g. 12 weeks) to training reference, stratify by horizon where relevant.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-050 — PASS

**Original requirement / expected functionality:** PSI with training quantile bins, merge duplicate edges, epsilon smoothing

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-051 — PASS

**Original requirement / expected functionality:** KS statistic for continuous features (p-values exploratory due to temporal dependence).

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-052 — PASS

**Original requirement / expected functionality:** Show sample sizes and seasonality caveat.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-053 — PASS

**Original requirement / expected functionality:** Performance drift: rolling MAE and interval coverage from verified forecasts, compare baseline and validation reference.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-054 — PASS

**Original requirement / expected functionality:** Example review thresholds PSI .2 or MAE 25% above reference for two windows

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-055 — PASS

**Original requirement / expected functionality:** configurable heuristics, not validated thresholds.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-056 — PASS

**Original requirement / expected functionality:** Insufficient observations -> unavailable.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-057 — PASS

**Original requirement / expected functionality:** No automatic replacement

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-058 — PASS

**Original requirement / expected functionality:** train candidate offline, compare on later untouched evaluation, save champion/challenger manifest and human approval.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-059 — PASS

**Original requirement / expected functionality:** UI Model Evaluation health tab with freshness, drift status, chart, review recommendation.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / UI |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py ; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-060 — PASS

**Original requirement / expected functionality:** Tests identical distributions, shifted fixture, empty windows, no live metrics.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-061 — PASS

**Original requirement / expected functionality:** Output drift_metrics.json.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D2-062 — PASS

**Original requirement / expected functionality:** Gate: no retraining on test labels then claiming original test performance.

| Trace | Evidence |
| --- | --- |
| Phase / source | 2 / docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Dataset / model artifact | drift_metrics.json; drift_history/; champion_challenger.json |
| UI / area | Model Evaluation / Model health and drift / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-001 — PASS

**Original requirement / expected functionality:** Implement src/upgrade/context.py.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-002 — PASS

**Original requirement / expected functionality:** Calendar: deterministic target-week month, season, federal holiday count using documented US holiday rules (https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/).

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-003 — PASS

**Original requirement / expected functionality:** Weather: NOAA https://www.ncei.noaa.gov/ historical Chicago station daily temperature/precipitation

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | NOAA unavailable; explicitly permitted calendar-only fallback executed. No weather performance claimed. |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-004 — PASS

**Original requirement / expected functionality:** record station, units, missingness and download date.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-005 — PASS

**Original requirement / expected functionality:** Use only lagged observed weather unless archived as-issued forecasts available

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-006 — PASS

**Original requirement / expected functionality:** never use actual future weather in backtests.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-007 — NOT APPLICABLE

**Original requirement / expected functionality:** Chicago 311 https://data.cityofchicago.org/ and community program data https://www.chipublicsafety.org/ are optional descriptive citywide indicators

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | False |
| Issue | Optional alternative/source; default pooled model and allowed calendar fallback retained. |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-008 — PASS

**Original requirement / expected functionality:** inspect schema, license and coverage first, avoid personal addresses and demographic proxies.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-009 — PASS

**Original requirement / expected functionality:** Aggregate weekly, retain available_at, join as-of origin, no forward fill across long gaps.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-010 — PASS

**Original requirement / expected functionality:** Save context_weekly.parquet, sources.json.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-011 — PASS

**Original requirement / expected functionality:** Compare identical splits and model settings with/without calendar and lagged weather, report MAE change per horizon and missing coverage.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | NOAA unavailable; explicitly permitted calendar-only fallback executed. No weather performance claimed. |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-012 — PASS

**Original requirement / expected functionality:** Do not add unverified context to production model.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-013 — PASS

**Original requirement / expected functionality:** UI Overview context expander with source, time range, missingness and comparison.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / UI |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py ; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-014 — PASS

**Original requirement / expected functionality:** Test date alignment, units, missing values, future availability.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-015 — PASS

**Original requirement / expected functionality:** Fallback: calendar only, mark other sources unavailable, do not fabricate records.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Dataset / model artifact | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI / area | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-016 — PASS

**Original requirement / expected functionality:** Implement src/upgrade/assistant.py, no external API needed.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-017 — PASS

**Original requirement / expected functionality:** Intents: model_metrics, forecast_summary, data_freshness, anomaly_summary, methodology, limitations, help.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-018 — PASS

**Original requirement / expected functionality:** Create 15–25 varied original utterances per intent in data/upgrade/intents.csv (synthetic language examples, not crime training data).

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-019 — PASS

**Original requirement / expected functionality:** Group paraphrase families before train/test split to avoid duplicates

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-020 — PASS

**Original requirement / expected functionality:** use Pipeline(TfidfVectorizer(ngram_range=(1,2), lowercase=True), LogisticRegression(max_iter=1000, random_state=42)).

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-021 — PASS

**Original requirement / expected functionality:** Evaluate held-out macro F1, confusion matrix and out-of-scope rejection

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-022 — PASS

**Original requirement / expected functionality:** tune confidence threshold on validation, e.g. .55 initially.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-023 — NOT APPLICABLE

**Original requirement / expected functionality:** Alternative TF-IDF cosine retrieval fallback.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | False |
| Issue | Optional alternative; required TF-IDF + Logistic Regression implemented. |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-024 — PASS

**Original requirement / expected functionality:** Intent routes to read-only allowlisted functions that retrieve actual saved metrics, latest snapshot and aggregate forecasts

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-025 — PASS

**Original requirement / expected functionality:** no generated SQL, no fabricated answers, no person/location targeting.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-026 — PASS

**Original requirement / expected functionality:** Return answer, source artifact, data date, confidence, intent

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-027 — PASS

**Original requirement / expected functionality:** unknown requests abstain.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-028 — PASS

**Original requirement / expected functionality:** UI existing How It Works expander or Overview chat panel using st.chat_input/chat_message, preserve theme

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / UI |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py ; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-029 — PASS

**Original requirement / expected functionality:** session history only.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-030 — PASS

**Original requirement / expected functionality:** Example: “How accurate is the model?” -> saved 65.28% historical classifier accuracy with scope

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-031 — PASS

**Original requirement / expected functionality:** “What about next month?” -> available aggregate forecast or unavailable.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-032 — PASS

**Original requirement / expected functionality:** Test unsupported queries, prompt injection strings, missing artifacts, correct metric lookup.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-033 — PASS

**Original requirement / expected functionality:** Save intent model and evaluation report.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-034 — PASS

**Original requirement / expected functionality:** Gate: every numeric response traceable to artifact.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Dataset / model artifact | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI / area | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-035 — PASS

**Original requirement / expected functionality:** Implement src/upgrade/resource_sim.py as independent classroom CSP

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-036 — PASS

**Original requirement / expected functionality:** do not alter src/patrol.py or route police using forecasts.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-037 — PASS

**Original requirement / expected functionality:** Use fictional citywide service categories outreach, emergency readiness, infrastructure support.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-038 — PASS

**Original requirement / expected functionality:** Variables integer units per category

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-039 — PASS

**Original requirement / expected functionality:** constraints sum <= budget, min/max coverage, workload limits

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-040 — PASS

**Original requirement / expected functionality:** optional user-selected hypothetical priorities.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-041 — PASS

**Original requirement / expected functionality:** Objective maximize sum of diminishing-return utility weights minus imbalance penalty

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-042 — PASS

**Original requirement / expected functionality:** weights are illustrative, not estimated crime prevention effects.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-043 — PASS

**Original requirement / expected functionality:** Implement exhaustive bounded enumeration for 3 categories or backtracking with pruning (remaining budget and minimum feasibility)

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-044 — PASS

**Original requirement / expected functionality:** compare against equal allocation.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-045 — PASS

**Original requirement / expected functionality:** Return feasible, allocation, objective, constraint violations, explored/pruned nodes, runtime.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-046 — PASS

**Original requirement / expected functionality:** No feasible solution -> explain conflicting bounds, do not silently relax.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-047 — PASS

**Original requirement / expected functionality:** UI Simulation tab: budget, minimums, priorities, comparison bar chart and constraints table.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / UI |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py ; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-048 — NOT APPLICABLE

**Original requirement / expected functionality:** Example budget 100, minima 20/20/20, result 40/30/30 illustrative.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | False |
| Issue | Explanatory concepts or illustrative example, not a prescribed runtime value. |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-049 — PASS

**Original requirement / expected functionality:** Test zero budget, impossible minima, deterministic ties, optimality against brute force small fixture, no coupling to real crime predictions.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### D3-050 — PASS

**Original requirement / expected functionality:** Gate: clearly labeled simulation, no claims of crimes prevented.

| Trace | Evidence |
| --- | --- |
| Phase / source | 3 / docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Dataset / model artifact | Fictional user parameters; no crime/model dependency |
| UI / area | Simulation / Community Resource Simulation / Backend |
| Backend integration | connected; executed offline artifacts / runtime functions |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | Verified implementation and execution evidence; see phase-specific findings. |

### INT-A — PASS

**Original requirement / expected functionality:** Validated sync advances snapshot, freshness, features, origin, supported dates and chart.

| Trace | Evidence |
| --- | --- |
| Phase / source | Integration / User audit request / Integration Test A |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Dataset / model artifact | Temporary isolated snapshots/DB; real trained model artifacts |
| UI / area | Overview / Model Evaluation / How It Works / Simulation / Integration |
| Backend integration | connected |
| Executed automated evidence | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser claim; AppTest and process/database reopen checks. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None after final passing suite. |

### INT-B — PASS

**Original requirement / expected functionality:** Actual model inference is saved with matching version/snapshot and no rerun duplicates.

| Trace | Evidence |
| --- | --- |
| Phase / source | Integration / User audit request / Integration Test B |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Dataset / model artifact | Temporary isolated snapshots/DB; real trained model artifacts |
| UI / area | Overview / Model Evaluation / How It Works / Simulation / Integration |
| Backend integration | connected |
| Executed automated evidence | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser claim; AppTest and process/database reopen checks. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None after final passing suite. |

### INT-C — PASS

**Original requirement / expected functionality:** Pending forecast acquires only completed matching outcomes; errors/revisions preserve issued prediction.

| Trace | Evidence |
| --- | --- |
| Phase / source | Integration / User audit request / Integration Test C |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Dataset / model artifact | Temporary isolated snapshots/DB; real trained model artifacts |
| UI / area | Overview / Model Evaluation / How It Works / Simulation / Integration |
| Backend integration | connected |
| Executed automated evidence | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser claim; AppTest and process/database reopen checks. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None after final passing suite. |

### INT-D — PASS

**Original requirement / expected functionality:** Updated eligible observations feed compatible anomaly/drift pipelines; insufficient live outcomes abstain.

| Trace | Evidence |
| --- | --- |
| Phase / source | Integration / User audit request / Integration Test D |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Dataset / model artifact | Temporary isolated snapshots/DB; real trained model artifacts |
| UI / area | Overview / Model Evaluation / How It Works / Simulation / Integration |
| Backend integration | connected |
| Executed automated evidence | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser claim; AppTest and process/database reopen checks. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None after final passing suite. |

### INT-E — PASS

**Original requirement / expected functionality:** Contextual joins and comparisons use identical chronological origins/targets; production preserved.

| Trace | Evidence |
| --- | --- |
| Phase / source | Integration / User audit request / Integration Test E |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Dataset / model artifact | Temporary isolated snapshots/DB; real trained model artifacts |
| UI / area | Overview / Model Evaluation / How It Works / Simulation / Integration |
| Backend integration | connected |
| Executed automated evidence | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser claim; AppTest and process/database reopen checks. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None after final passing suite. |

### INT-F — PASS

**Original requirement / expected functionality:** Assistant reads actual metrics, current forecast/freshness, anomaly/drift/context and ledger summaries.

| Trace | Evidence |
| --- | --- |
| Phase / source | Integration / User audit request / Integration Test F |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Dataset / model artifact | Temporary isolated snapshots/DB; real trained model artifacts |
| UI / area | Overview / Model Evaluation / How It Works / Simulation / Integration |
| Backend integration | connected |
| Executed automated evidence | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser claim; AppTest and process/database reopen checks. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None after final passing suite. |

### INT-G — PASS

**Original requirement / expected functionality:** Fictional CSP executes independently of network, observations or forecast models.

| Trace | Evidence |
| --- | --- |
| Phase / source | Integration / User audit request / Integration Test G |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Dataset / model artifact | Temporary isolated snapshots/DB; real trained model artifacts |
| UI / area | Overview / Model Evaluation / How It Works / Simulation / Integration |
| Backend integration | connected |
| Executed automated evidence | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser claim; AppTest and process/database reopen checks. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None after final passing suite. |

### INT-H — PASS

**Original requirement / expected functionality:** Fresh process loads artifacts; reopened SQLite retains immutable predictions and outcomes; no runtime fits.

| Trace | Evidence |
| --- | --- |
| Phase / source | Integration / User audit request / Integration Test H |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Dataset / model artifact | Temporary isolated snapshots/DB; real trained model artifacts |
| UI / area | Overview / Model Evaluation / How It Works / Simulation / Integration |
| Backend integration | connected |
| Executed automated evidence | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | No browser claim; AppTest and process/database reopen checks. |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None after final passing suite. |

### SH-01 — PASS

**Original requirement / expected functionality:** Seven pages, theme, original historical graph/classifier artifacts preserved.

| Trace | Evidence |
| --- | --- |
| Phase / source | Shared / docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | app.py; src/ui.py; models/lgbm.joblib / Shared contracts |
| Dataset / model artifact | See source/model inventory |
| UI / area | Existing seven pages / Backend |
| Backend integration | Verified where PASS |
| Executed automated evidence | tests/test_upgrade_phase3_ui.py; original pytest tests |
| Manual evidence | Browser not performed |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None |

### SH-02 — PASS

**Original requirement / expected functionality:** New aggregate research forecasts do not drive original patrol risk or fictional CSP.

| Trace | Evidence |
| --- | --- |
| Phase / source | Shared / docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | app.py; src/upgrade/resource_sim.py / Shared contracts |
| Dataset / model artifact | See source/model inventory |
| UI / area | Existing seven pages / Backend |
| Backend integration | Verified where PASS |
| Executed automated evidence | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | Browser not performed |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None |

### SH-03 — PASS

**Original requirement / expected functionality:** Isolate upgrades and SQLite from original data and artifacts.

| Trace | Evidence |
| --- | --- |
| Phase / source | Shared / docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | src/upgrade/; data/upgrade/; models/upgrade/; reports/upgrade/ / Shared contracts |
| Dataset / model artifact | See source/model inventory |
| UI / area | Existing seven pages / Backend |
| Backend integration | Verified where PASS |
| Executed automated evidence | tests/test_upgrade_integration.py |
| Manual evidence | Browser not performed |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None |

### SH-04 — PASS

**Original requirement / expected functionality:** Seed 42, ordered features and versioned manifests with source dates/hashes/parameters.

| Trace | Evidence |
| --- | --- |
| Phase / source | Shared / docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | models/upgrade/*.manifest.json / Shared contracts |
| Dataset / model artifact | See source/model inventory |
| UI / area | Existing seven pages / Backend |
| Backend integration | Verified where PASS |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_monitoring.py |
| Manual evidence | Browser not performed |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None |

### SH-05 — PASS

**Original requirement / expected functionality:** Chicago local dates, Monday origins/targets and actual UTC issue time remain separate.

| Trace | Evidence |
| --- | --- |
| Phase / source | Shared / docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | src/upgrade/forecast.py; src/upgrade/verification.py / Shared contracts |
| Dataset / model artifact | See source/model inventory |
| UI / area | Existing seven pages / Backend |
| Backend integration | Verified where PASS |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_verification.py |
| Manual evidence | Browser not performed |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None |

### SH-06 — PASS

**Original requirement / expected functionality:** Availability cutoff separate from event date; no future observations in training inputs.

| Trace | Evidence |
| --- | --- |
| Phase / source | Shared / docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | src/upgrade/data_sync.py; forecast.py; context.py / Shared contracts |
| Dataset / model artifact | See source/model inventory |
| UI / area | Existing seven pages / Backend |
| Backend integration | Verified where PASS |
| Executed automated evidence | tests/test_upgrade_forecast.py; tests/test_upgrade_context.py |
| Manual evidence | Browser not performed |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None |

### SH-07 — PASS

**Original requirement / expected functionality:** No network or model training on Streamlit reruns; saved artifacts cached by revision.

| Trace | Evidence |
| --- | --- |
| Phase / source | Shared / docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | app.py; src/forecast.py; src/planning_tools.py / Shared contracts |
| Dataset / model artifact | See source/model inventory |
| UI / area | Existing seven pages / Backend |
| Backend integration | Verified where PASS |
| Executed automated evidence | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual evidence | Browser not performed |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None |

### SH-08 — PASS

**Original requirement / expected functionality:** Optional feature flags and graceful unavailable states for additions.

| Trace | Evidence |
| --- | --- |
| Phase / source | Shared / docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | src/upgrade/__init__.py; module render functions / Shared contracts |
| Dataset / model artifact | See source/model inventory |
| UI / area | Existing seven pages / Backend |
| Backend integration | Verified where PASS |
| Executed automated evidence | tests/test_upgrade_phase3_ui.py; tests/test_upgrade_assistant.py |
| Manual evidence | Browser not performed |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None |

### SH-09 — PASS

**Original requirement / expected functionality:** Linux environment and baseline tests recorded; CLI entrypoints available.

| Trace | Evidence |
| --- | --- |
| Phase / source | Shared / docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | .venv; requirements.txt; src/upgrade/* / Shared contracts |
| Dataset / model artifact | See source/model inventory |
| UI / area | Existing seven pages / Backend |
| Backend integration | Verified where PASS |
| Executed automated evidence | Baseline139 tests; final suite; executed module training commands |
| Manual evidence | Browser not performed |
| Mandatory | True |
| Issue | None remaining in this clause |
| Correction | None |

### SH-10 — NOT APPLICABLE

**Original requirement / expected functionality:** Restore backup into separate directory before new development.

| Trace | Evidence |
| --- | --- |
| Phase / source | Shared / docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | Existing user working tree / Shared contracts |
| Dataset / model artifact | See source/model inventory |
| UI / area | Existing seven pages / Backend |
| Backend integration | Verified where PASS |
| Executed automated evidence | Not run |
| Manual evidence | Browser not performed |
| Mandatory | False |
| Issue | Already operating on the user’s live project with working Linux environment; restore would discard current implementations. |
| Correction | Already operating on the user’s live project with working Linux environment; restore would discard current implementations. |

### SH-11 — NOT APPLICABLE

**Original requirement / expected functionality:** Create feature branch and commit after every gate.

| Trace | Evidence |
| --- | --- |
| Phase / source | Shared / docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | Git working tree / Shared contracts |
| Dataset / model artifact | See source/model inventory |
| UI / area | Existing seven pages / Backend |
| Backend integration | Verified where PASS |
| Executed automated evidence | Working tree inspected; no broad commit created |
| Manual evidence | Browser not performed |
| Mandatory | False |
| Issue | Current audit preserves extensive uncommitted user work; no automatic commit of unrelated changes. |
| Correction | Current audit preserves extensive uncommitted user work; no automatic commit of unrelated changes. |

### SH-12 — UNVERIFIED

**Original requirement / expected functionality:** Baseline browser screenshots and manual layout inspection.

| Trace | Evidence |
| --- | --- |
| Phase / source | Shared / docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | reports/screenshots/ / Shared contracts |
| Dataset / model artifact | See source/model inventory |
| UI / area | Existing seven pages / Backend |
| Backend integration | Verified where PASS |
| Executed automated evidence | Existing screenshots are pre-audit; AppTest substituted |
| Manual evidence | Browser not performed |
| Mandatory | False |
| Issue | No new browser/pixel/mobile inspection; user explicitly permits strongest automated UI substitute. Not a Day1–3 feature gate; manual checklist supplied. |
| Correction | No new browser/pixel/mobile inspection; user explicitly permits strongest automated UI substitute. Not a Day1–3 feature gate; manual checklist supplied. |

