# Original objective gap analysis — Safe Sector

Audit date: 5 December 2026. Scope: current working source and actual local datasets/models after Days 1–5. This audit preserves historical geographic analysis and classroom allocation. It does not train models, synchronize sources, invent geographic forecasts or connect citywide forecasts to police deployment.

## Finding: why December 16 and November 2 appear together

They belong to two independent prediction tasks. Selecting **16 December 2026** selects the citywide regression target **14–20 December**, horizon **5** from observed origin **9 November**. The geographic pages continue using the original classifier origin **26 October**, target **2–8 November**. That target has no outcomes in the original frozen export, although it is in the past relative to the audit date. “No outcome in this snapshot” does not mean that the real calendar week has not occurred.

This is a missing future geographic feature/inference capability, not evidence that the citywide model failed. It would be incorrect to relabel the historical map or allocation as December 16. The current correction makes both timelines explicit and keeps the geographic page's own top bar tied to its actual classifier context.

## Answers to the nine audit questions

### 1. Does the classifier predict next-week risk or just display saved predictions?

It genuinely computes next-week class probabilities with the saved trained LightGBM classifier. `app.py::load_assets` loads `models/lgbm.joblib`, `models/feature_list.json` and `data/processed/app_table.parquet`. `app.py::forecast` selects rows for the chosen historical origin and calls `src/simulate.py::predict_week`, which executes `model.predict_proba`. It then updates `CityGraph` probabilities and class labels. Predictions are reused in the session until the origin or deployed asset revision changes.

The interactive pages do **not** simply read `reports/predictions_test.parquet` to color their maps. Those files are saved evaluation evidence. The hard limit is the **saved input feature rows** in `app_table.parquet`. Genuine inference over historical features is still historical replay; it is not a newly supported future geographic forecast.

`src/grid.py::build_panel` shifts each cell's `level` and `count` by one week to create `next_level` and `next_count`. The class is a relative weekly count rank across the fixed grid, using average ranks for ties and cut points 1/3 and 2/3. “High” is neither a numerical incident count nor a probability that a crime occurs. It is a predicted relative class.

### 2. Is the original model restricted to a cutoff?

The fitted classifier has no date-expiration switch. It can technically evaluate any valid feature matrix with its trained feature order. Its **deployed input coverage**, training procedure and validation evidence are limited to particular dates. There is no validated geographic feature builder for unseen multi-step target weeks in the current app.

The original `fetch_data.py` declares `CLEAN_END = "2026-11-02"`; `splits.py` uses fixed historical split boundaries and validates origins only through October 26. Thus the older statement that there were no hardcoded dates needs qualification: the **sidebar choices are derived dynamically from an artifact**, but the **original dataset preparation/split pipeline does contain fixed historical dates**. These are reproducibility boundaries, not a LightGBM architectural horizon.

### 3. What causes the October limitation?

| Layer | Actual finding |
| --- | --- |
| Original source/cleaned snapshot | Complete original incident history ends November 1; final origin week starts October 26. Original clean/split code fixes this experiment's boundaries. |
| Feature availability | Frozen 817-cell weekly feature rows end October 26. No December cell histories, neighbor counts or rolling summaries are constructed by the app. |
| Saved deployment export | `app_table.parquet`: 85,785 rows, 105 origins from October 21, 2024 through October 26, 2026; 817 missing next counts at the last origin. |
| Sidebar date filtering | Original origin options are unique `week_start` values in that export. It correctly cannot offer rows that do not exist. |
| Saved predictions | Validation/test prediction files document evaluation; they are not the runtime map's source. |
| Model architecture | A one-step classifier, without recursive geographic rollout or trained direct multi-horizon geographic heads. |
| Cache | Not the underlying cutoff. Previously the asset cache revision watched only metadata/model timestamps, which could miss a changed feature export. This audit expands revision tracking to every loaded deployment asset and resets the graph together with the inputs. |

Adding a date option, clearing the cache, using the newest citywide total, or assigning that total proportionally to historical cells would not validate future geographic predictions.

### 4. Does synchronization update only the aggregate regression model?

It updates the **aggregate data ecosystem**, not the geographic classifier export. `src/upgrade/data_sync.py` publishes a validated citywide weekly snapshot, manifest/archive and incident ledger under `data/upgrade/`. It reads the original fixed cell universe, but does not rebuild `data/processed/panel.parquet`, `model_table.parquet`, `app_table.parquet` or the classifier.

`src/upgrade/forecast.py::weekly_series` reads the versioned aggregate snapshot. Verification, anomaly scoring, drift monitoring and report generation also consume this updated aggregate history. The legacy daily aggregate path can use reconciled daily totals/ledger data. Therefore “only the regression model uses updated data” is too narrow, but **none of these updates supplies fresh geographic classifier features**. Synchronization changes inference data, not fitted model parameters; no automatic retraining occurs.

Current saved source: **City of Chicago Socrata `ijzp-q8t2`**, fixed violent-incident category set, geocoded incidents within **817 H3 resolution-8 cells**. “Citywide” means this fixed included universe, not every crime or every location in Chicago. Current snapshot `8320c1f265ffe716` observes through **15 November**, last successful synchronization `2026-12-05T06:57:25.457118+00:00`. This is existing manifest evidence; this audit did not perform a new live source request.

### 5. What do the pages actually consume?

| Page | Inputs and actual temporal meaning |
| --- | --- |
| Overview | Original geographic summary/map uses frozen classification inputs; separate aggregate section/chart/reports use the selected future week and versioned regression snapshot. |
| Risk Map | `forecast` → `predict_week` → `CityGraph`; original historical origin and next-week target. No citywide-to-cell conversion. |
| Predict a Cell | Original selected cell/origin feature row, class probabilities and model attribution. No future geographic feature synthesis. |
| Patrol Allocation | Same original classifier/graph; greedy maximum weighted coverage plus local search, simulated units/radius. The selected future citywide date does not drive it. |
| Simulation | Replay of chronological test origins with actual next-week observations used only for scoring; separately, Community Resource Simulation uses fictional service categories and hypothetical constraints. |
| Model Evaluation | Frozen validation/test classification results and separately labeled upgrade evaluations; selecting a future week does not rescore unseen outcomes. |
| How It Works | Methodology and read-only assistant. Generic aggregate forecast retrieval uses the shared target; explicit query dates can override it. It does not generate geographic deployment recommendations. |

Every page now shows the original classifier's content-derived model ID, frozen dataset version and actual origin/target, plus the separate citywide model/snapshot/origin/target when available. Model Evaluation additionally shows its classification evaluation target ranges. A completed replay displays its own target range; the sidebar selection is not represented as the replay's whole evaluation period.

### 6. Was the classifier evaluated chronologically?

Yes. The original split is chronological, with intervening origin weeks excluded. Each row predicts the following week, so distinguish **origin dates** from **target week starts**:

| Split | Rows | Origin range | Target week-start range |
| --- | ---: | --- | --- |
| Training | 279,414 | 2018-03-26–2024-10-07 | 2018-04-02–2024-10-14 |
| Validation | 42,484 | 2024-10-21–2025-10-13 | 2024-10-28–2025-10-20 |
| Test | 42,484 | 2025-10-27–2026-10-19 | 2025-11-03–2026-10-26 |
| Final unlabeled origin | 817 | 2026-10-26 | 2026-11-02 |

`src/train.py::run_validation` fits on training rows, uses validation log loss for early stopping and validation macro-F1 for selection among six LightGBM configurations. The selected classifier has 63 leaves, learning rate 0.06 and best iteration 229. `run_final` loads the frozen model, checks input/model hashes, and scores the chronological test. It requires an explicit force flag to overwrite an existing test report. This is a guard, not independent proof that test data were never inspected during all historical development.

The held-out weeks reuse the same fixed cells; this tests temporal generalization, not performance on unseen geographic cells.

Dynamic count/neighbor/rolling features use the completed origin week and earlier weeks. `next_count` and `next_level` are excluded from model features. `cnt_1w` means the completed origin count, one week before the target, not a missing target observation. Fixed static geographic snapshots are reused across historical weeks, so historical as-of availability is imperfect; the evaluation is not a reconstruction of all information available in real time. Reporting revisions, spatial dependence and temporal dependence also limit interpretation of sample counts.

### 7. What predictive evidence exists?

This audit **recomputed** the frozen model's predictions on all train, validation and test rows without fitting anything. Validation/test class predictions and metrics exactly matched the saved files; model, feature-list and training-table SHA-256 values matched both saved evaluation provenance records.

| Split | Accuracy | Macro-F1 | Interpretation |
| --- | ---: | ---: | --- |
| Training | 68.93% | 0.6772 | Recomputed in-sample score of the saved model; not a newly discovered training-time log. |
| Validation | 65.53% | 0.6412 | Used for model selection; not an independent final test. |
| Chronological test | 65.28% | 0.6311 | Held-out historical performance on later weeks. |
| Test last-week-level baseline | 57.50% | 0.5619 | Persistence reference on the same test rows. |

Test improvement is **7.78 percentage points accuracy** and **0.0692 macro-F1** over the last-week-level baseline. Test Medium-class recall is only **39.71%**; Low/High recalls are **76.56% / 74.30%**. Severe ordinal error is **4.72%**. This is moderate predictive discrimination with a substantial weak class, not uniformly reliable classification.

The training–test accuracy gap is **3.65 percentage points**, validation–test **0.25 points**. This does not by itself establish severe overfitting, nor prove underfitting. Diagnosing those requires learning/capacity curves and further untouched temporal evaluation. A 65% score alone is not a diagnosis; baselines, class balance, error costs and intended use matter. The evidence does not validate December geographic predictions or operational policing.

### 8. Has allocation only been evaluated in simulation?

The evidence is **retrospective replay using actual recorded outcomes**, plus software tests, not a deployed field evaluation. `src/patrol.py` maximizes coverage of graph risk scores (probability-weighted ordinal weights 1/2/3), uses a greedy selection and improving swaps, and computes response costs on the project graph. Those scores are not expected incident counts. `src/simulate.py::replay` computes plans before using `next_count` to measure coverage.

`reports/test_year_coverage.csv`/`.txt` contain 52 held-out weeks with 10 simulated units and one-hop reach:

| Placement strategy | Mean recorded-incident coverage |
| --- | ---: |
| Classifier-based simulation | 25.61% |
| Random placement, 200 trials | 8.10% |
| Last-week hotspots | 19.09% |
| Training-average hotspots | 17.17% |

Coverage means the fraction of recorded incidents inside the simulated coverage sets. It is not incidents prevented, crimes detected, actual patrol attendance, response minutes or a causal intervention effect. The files report unreachable High-class cells in 36/52 weeks. No actual officer roster/dispatch logs, intervention treatment groups or causal outcome evaluation were found in this implementation. The classroom roster is algorithm-generated, not observed police coverage.

### 9. Are crime-prevention claims supported?

No evidence in the inspected project supports a claim that these allocations prevent actual crimes. Higher retrospective coverage than a random placement establishes a result for the defined simulation metric only. It does not account for behavioral response, displacement, unreported crime, observation bias, real travel/availability constraints or counterfactual outcomes. Historical analysis and future aggregate research must remain separate from operational deployment recommendations.

## Model comparison

| Property | Original geographic classifier | Upgraded direct weekly regression |
| --- | --- | --- |
| Artifact | `models/lgbm.joblib` | `models/upgrade/weekly_direct_v3.joblib` |
| Identity | Model SHA prefix `9654362b6bc44cc94` | Version `de1347cc73bbdc9d`; model SHA prefix `93c9ee8929f779888` |
| Data | Original cleaned incident → cell panel → model table → frozen app export; static OSM/ACS/geographic features | Aggregate fixed-grid observed weekly counts, versioned synchronized manifest/archive |
| Inputs | 11 dynamic features, 7 static features, 6 cluster indicators: cell recent/rolling counts, trend, last level, neighbor counts, city count, calendar, geography and cluster | 12 features: origin count, lags 1/4/12, mean/std 4/12, trend, target calendar sine/cosine and horizon |
| Output | Three class probabilities and Low/Medium/High per cell | Numerical aggregate weekly count and horizon-specific interval; no geographic distribution |
| Training | Origins March 26, 2018–October 7, 2024; validation-selected frozen training-only fit | Candidate training period March 26, 2018–October 7, 2024; selected final fit combines training and validation examples through October 13, 2025 |
| Evaluation | 52 unseen test origin weeks, 42,484 cell rows | Chronological purged target/origin examples; 44–51 test observations per horizon, targets ending October 19, 2026 |
| Runtime observed cutoff | Origin October 26, observed through November 1, 2026 | Origin November 9, observed through November 15, 2026 |
| Supported target periods | Export origin + 1 week only, latest target November 2–8, 2026 | Direct horizons 1–8 from the latest complete observed origin; at December 5, selectable future weeks December 7, 2026–January 10, 2027 |
| Missing-target handling | Latest origin can be predicted without next-week outcomes; missing future origin features are not synthesized | Target observations unnecessary; future target/horizon features constructed from observed origin history; no future observed lag values needed |
| Uncertainty | Class probabilities; separate calibration research does not turn them into count intervals | Validation-residual, horizon-specific nominal 90% intervals; historical coverage does not guarantee future coverage |
| Limits | Frozen feature coverage; one-step only; no validated unseen geographic multi-step pipeline; relative classes and weak Medium recall | Fixed-grid aggregate only; finite horizon; source staleness; persistence beats the model at some horizons; no spatial/patrol interpretation |

The direct regression refits after deriving residual radii from the validation-only model; validation also selects parameters. These intervals should be described using their measured held-out coverage, without claiming a universal conformal guarantee under refitting, selection and dependent time-series data. Legacy daily/weekly recursive models are separate exploratory features; monthly/custom results and weak long-horizon intervals retain their documented caveats.

### Saved aggregate test results

MAE/RMSE in incidents; percentages rounded. All eight saved MAE/RMSE/WAPE/count/coverage results were recalculated from `reports/upgrade/predictions_test_v3.parquet` and matched `horizon_metrics_v3.json`.

| Horizon | N | MAE | RMSE | WAPE % | Coverage % | Last-value MAE | Seasonal MAE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 51 | 89.78 | 117.25 | 6.26 | 92.16 | 67.92 | 115.51 |
| 2 | 50 | 94.53 | 117.95 | 6.59 | 88.00 | 85.14 | 114.80 |
| 3 | 49 | 97.72 | 121.18 | 6.81 | 93.88 | 87.67 | 112.04 |
| 4 | 48 | 99.58 | 123.17 | 6.94 | 95.83 | 95.35 | 113.50 |
| 5 | 47 | 104.20 | 125.64 | 7.24 | 87.23 | 105.66 | 114.19 |
| 6 | 46 | 101.21 | 122.43 | 7.01 | 86.96 | 113.54 | 112.04 |
| 7 | 45 | 95.51 | 117.03 | 6.59 | 93.33 | 111.78 | 107.89 |
| 8 | 44 | 97.94 | 119.44 | 6.74 | 95.45 | 118.98 | 106.30 |

The model beats seasonal naive at all eight horizons, but loses to last-value persistence at horizons 1–4. No single “accuracy percentage” describes this count-regression task.

## Missing capabilities and recommendations

1. **No validated future geographic classification pipeline.** Rebuilding dated per-cell histories would require complete reconciled cell/week observations, neighbor/rolling features, fixed geography/schema checks, reporting-delay treatment, and chronological assessment on an untouched later period. A future multi-step model would additionally need validated handling of unknown intermediate cell observations. This audit does not implement it and does not recommend extrapolating neighborhood risk for deployment.
2. **No deployment or crime-prevention evidence.** Preserve the original algorithms as a historical classroom experiment. Do not interpret the simulated roster as real patrol coverage or use coverage uplift as a prevention estimate.
3. **Finite aggregate forecasting horizon.** Eight horizons are measured from the last complete observed week, not from today's date. A stale dataset consumes available lead time. Unsupported targets must remain rejected, including January 11 with the audited snapshot.
4. **Dataset/model version distinction.** The geographic dataset previously lacked its own deployment-version display. The new version is a SHA-256 digest of the content hashes of the app feature table, cell static table, clusters, metadata and training-average history, in that order. It is a content identity, not a fabricated synchronization date. The original model ID is its own file hash. Source freshness still belongs to the independent aggregate manifest.
5. **Evaluation limitations remain visible.** No retraining was necessary to diagnose this gap. Existing calibration, daily/monthly recursion, source revision and real-outage-label limitations remain unchanged. The successful audit does not resolve the separate project's mandatory real-outage validation gap.

## Academically valid demonstration

1. Open **Historical Replay** and choose a test origin with observed following-week counts. Explain the origin, target, frozen dataset version and model ID before showing Risk Map / Predict a Cell.
2. Show model probabilities and feature explanations as statistical associations. Present chronological test accuracy, macro-F1, class recalls and baseline comparisons. Explain that relative rank labels differ from predicting incident counts.
3. Run the original **Patrol Allocation** or held-out **Simulation** as a classroom graph optimization demonstration. Show retrospective coverage and unreachable cells; explicitly state that no real crime reduction was measured.
4. Switch to **Future Forecasting**, choose **16 December 2026**, and show the separate **14–20 December** citywide estimate and interval. The audited snapshot/model produces **1,219.193 incidents**, bounds **1,014.943–1,423.442**. This is a model estimate, not future ground truth. The audit's fixed-clock example uses December 5 at 12:00 UTC; its issue time is a reproducibility fixture, not a new live forecast ledger entry.
5. Visit **Simulation → Community Resource Simulation** for hypothetical future resource optimization. Use the existing independent categories Community outreach, Emergency readiness and Infrastructure support. Change budget, minima/maxima, hypothetical priority and workload limits; compare feasible solutions and the equal-allocation reference. Explain exhaustive constrained search and its illustrative log-utility/imbalance objective. It has no crime, neighborhood or patrol inputs, and its utility is not a crime-prevention effect.
6. Show the two target labels together. Explain precisely why changing an aggregate week cannot change the geographic replay. This is an honest scope boundary, not a demonstration failure.

## Implementation evidence and changes made during this audit

| Source/artifact | Evidence or correction |
| --- | --- |
| `src/grid.py::{weekly_levels,build_panel}` | Relative weekly risk labels and next-week targets |
| `splits.py`, `fetch_data.py` | Fixed original experiment boundaries and clean cutoff |
| `src/features.py::{dynamic_features,build_table}` | Origin-only count history, neighboring counts, static features and ordered classifier features |
| `src/train.py::{run_validation,run_final}` | Chronological fitting/selection/scoring and saved provenance hashes |
| `src/make_app_data.py::main` | Export of validation/test/unlabeled feature rows; training-mean history |
| `app.py::{load_assets,forecast,sidebar}` | Runtime inference over the frozen feature export and original origin selector |
| `src/provenance.py` (new) | Geographic model/content identities and revision tracking for all loaded deployment inputs |
| `app.py::{topbar,render_model_provenance,main}` | Every page identifies the actual geographic context separately from citywide forecast context; fixes aggregate target replacing geographic top-bar target |
| `app.py::{PAGE_INTRO,allocation,simulation}` | Historical/classroom language, no prevention inference, independent resource simulation navigation and actual replay target range |
| `src/patrol.py`, `src/city_graph.py`, `src/simulate.py` | Ordinal risk-weighted graph coverage, simulated placement and retrospective scoring |
| `src/upgrade/{forecast,data_sync,sync_job}.py` | Direct multi-horizon aggregate inference, snapshot publication and post-sync processing; no geographic feature rebuild |
| `src/upgrade/resource_sim.py` | Independent fictional constrained resource optimization; unchanged |
| `scripts/audit_original_objective.py` (new) | Reproducible read-only model scoring/hash checks and numerical audit evidence |
| `tests/test_objective_provenance.py` (new) | All seven pages identify both contexts, December selection leaves geographic origin unchanged, replaced feature export invalidates revision |

No trained model, saved prediction, observed count, geographic boundary, allocation algorithm or CSS/theme was changed. All seven pages and historical functions remain. The old submission ZIP is unchanged; this audit concerns the current working source.

## Executed verification

Run from the `ai` directory:

```bash
.venv/bin/python scripts/audit_original_objective.py
.venv/bin/python -m pytest -q tests
```

Numerical audit output: `reports/upgrade/original_objective_audit.json`; execution log: `original_objective_audit.log`. Validation/test metrics and saved predicted classes matched exactly; all six recorded provenance hash checks passed; all eight aggregate metric groups matched saved prediction-derived values. Training accuracy was recomputed without fitting. Existing saved coverage CSV means were read rather than rerunning a purported field trial.

The first unscoped `pytest -q` attempt encountered four collection errors because the separate archived `submission/Safe_Sector_Submission/tests` copy has the same module names as working tests. It ran no tests. That log is preserved as `original_objective_collection_attempt.log`. The working project's full suite is run explicitly with `pytest -q tests`, preserving the archived submission.

Original feature and classifier checks also passed, called through their read-only `check()` functions without overwriting historical gate reports:

- **Phase 5 passed:** 365,199 origin rows, 24 finite ordered features, next-week outcomes reconcile with the original panel, and dynamic features recomputed from truncated history match all 817 cells at five boundary origins. This directly tests that future observations are unnecessary for those origin features.
- **Phase 6 passed:** selected model/configuration, class probabilities, saved predictions, metrics, feature importance and provenance reconcile.
- Evidence: `reports/upgrade/original_objective_feature_model_checks.log`.

Full working-project suite: **190 passed, 277 warnings in 192.97 seconds**, recorded in `reports/upgrade/original_objective_pytest.log`. This includes the new seven-page provenance/December-16 separation check, existing model/graph/allocation checks, future forecast alignment/horizon/leakage/baseline tests, synchronization failure handling and independent resource optimization tests. Warnings are retained in the log; they do not constitute failed tests.

A final copy correction replaces “no outcome yet” with “outcome absent in snapshot” for the original final export, avoiding a claim that November is still in the future. Focused UI verification after this wording change is recorded separately below.

Final focused UI verification after the wording correction: **2 passed, 19 warnings in 15.97 seconds** (`reports/upgrade/original_objective_final_ui.log`). The test navigated all seven pages with December 16 selected, checked actual model/dataset identities and both target periods, confirmed the original geographic origin stayed October 26, and checked the simulation caveat. No browser screenshot or live field evaluation is claimed by this audit.
