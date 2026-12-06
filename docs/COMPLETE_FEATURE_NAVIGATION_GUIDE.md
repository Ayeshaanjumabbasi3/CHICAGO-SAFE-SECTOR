# Complete feature navigation guide

Open the existing app with `cd /home/ayesha/Downloads/3171_Project/ai`, `source .venv/bin/activate`, then `streamlit run app.py`. Saved processed data and trained models are already available; no training/import is required for the offline demo. Dates are computed from actual snapshots and Chicago time. The original classifier and new citywide count models answer different questions.

| Feature / phase | Purpose and AI concept | Page / section | User input → output | Backend | Data / artifact |
| --- | --- | --- | --- | --- | --- |
| Original summary and neighborhood groups / original | Historic overview; KMeans descriptive clusters | Overview / Neighborhood group profiles | Historical Origin week → summary and group profiles | app.py; src/cluster.py | app_table; cell_static; kmeans.joblib |
| Data and split explanation / original | Inspect source filtering and chronological partitions | Overview / Show cleaning table; Show split table | Expand → saved source and split tables | app.py | original metadata/reports |
| Historical risk map / original | Explore original relative classifier classes on fixed H3 cells | Risk Map | Origin week, shading/cell selection → map and historical class information | app.py; src/city_graph.py; src/ui.py | 817 cells; app_table; original classifier outputs |
| Cell prediction and explanation / original | Inspect classifier probabilities and TreeSHAP contributions | Predict a Cell / Feature values and contributions; Observed incident history | Select historical cell/week → probabilities, explanations,history | app.py; original prediction helpers | lgbm.joblib; ordered features; historical app table |
| Classroom patrol allocation / original | Greedy coverage with local search and graph response costs | Patrol Allocation / Plan this week’s deployment | Patrol units,coverage radius → Run allocation; simulated map/roster | src/patrol.py; city_graph.py | Original classifier graph; not new count forecasts |
| Historical replay / original | Compare classroom strategies over past periods | Simulation / original replay; Weekly coverage and response-cost table | Past period and simulation controls → coverage/cost comparisons; Clear results | src/simulate.py | Historical observed labels and graph |
| Original evaluation / original | Read relative-class accuracy,F1,confusion,featureimportance | Model Evaluation / Show matrix table; Feature importance; Errors by cluster | Expand/read → saved genuine historical results | app.py | reports/test_metrics.json; val_metrics.json |
| Methodology / original | Understand original graph,models,data and limitations | How It Works | Read sections → method explanation | src/methodology.py | Static documented methodology, not runtime metrics |
| Optional planning comparisons / existing | Compare views, inspect cells and export | Planning workspace · compare, export and review / Compare & inspect | Enable Open planning workspace; select comparison/preset/cell → maps/tables,exports | src/planning_tools.py | Existing classifier assets and snapshots |
| Optional constrained scenarios / existing | Compare classroom patrol scenarios | Planning workspace / Patrol scenarios | Locked/excluded cells,scenario controls → Compare constrained scenarios; Apply scenario | src/planning_tools.py; patrol.py | Original graph only |
| Optional model confidence / corrected | Read saved calibration and diagnostic uncertainty | Planning workspace / Model confidence | Evaluate calibration and uncertainty → loaded scalar/calibrated diagnostics | src/planning_tools.py; upgrade/calibration.py | Saved temperature_scaler; original predictions |
| Optional release/history tools / existing | Save comparison records and run release checks | Planning workspace / History & release checks | Save forecast and decision record; Saved release; Run deployment checks | src/planning_tools.py | Existing local records; distinct from new immutable forecast ledger |
| Data Freshness / Day1 | Trace source,cutoff,age,status and delay | Overview / Data freshness | No input → dynamic metadata; Refresh Dataset → explicit sync attempt | src/upgrade/data_sync.py; forecast.py | weekly_counts; immutable snapshot; data_manifest; sync_status |
| Direct citywide forecast / Day1 | Estimate unseen weekly incident counts; pooled LightGBM regression | Overview / Citywide incident-volume forecast · research estimate | Forecast target date → point,bounds,origin,horizon,issue time,version | src/upgrade/forecast.py | weekly_direct_v3.joblib; weekly_counts |
| Historical and future chart / Day1 | Separate observations from model estimates and residual intervals | Overview / citywide section | Selected date → history/future plot with uncertainty | app.py; upgrade/forecast.py | Actual weekly series plus trained inference |
| Horizon evaluation / Day1 | Compare count errors and baselines, not percentage accuracy | Overview / Historical test performance by horizon | Expand → eight readable horizon rows and comparisons | app.py | horizon_metrics_v3.json; predictions_test_v3.parquet |
| Daily/weekly/monthly/custom totals / prior forecast feature corrected | Recursive LightGBM; monthly/custom sum trained daily forecasts | Predict a Cell / Crime volume forecast | Forecast period and date(s); Generate forecast → total and historical band | src/forecast.py | recursive_daily/weekly.joblib; real incident history |
| Recursive and aggregate validation / corrected | Show real errors,baseline and weak interval coverage | Predict a Cell / Chronological backtest | Generate then expand → daily/weekly/monthly/custom evaluation | app.py; src/forecast.py | recursive_backtest_v2; aggregate metrics/test records |
| Save immutable forecast / Day2 | Record generated value/version for later verification | Overview / citywide section | Save forecast for later verification → idempotent record | src/upgrade/verification.py | forecast_history.db |
| History and verification / Day2 | Attach genuine eligible actuals without replacing issued predictions | Model Evaluation / Forecast history and verification | Verify against current observed snapshot; mode/model/horizon filters; Export forecast history | src/upgrade/verification.py | Immutable forecasts,outcomes,evaluations; snapshot metadata |
| Probability calibration / Day2 | Temperature scaling and reliability before/after | Model Evaluation / Classifier probability calibration | Expand → Brier,logloss,ECE,bin counts/chart | src/upgrade/calibration.py | Original classifier; gap probabilities; temperature_scaler; test report |
| Observed anomalies / Day2 | Isolation Forest and robust-z descriptive comparison | Overview / Observed incident anomalies | Expand → observed chart,scores,labels,review explanation | src/upgrade/anomaly.py | anomaly_detector.joblib; actual weekly series |
| Drift monitoring / Day2 | PSI/KS shift and verified live outcome trends | Model Evaluation / Model health and drift | Drift horizon → feature chart/windows,status; insufficient outcomes honest | src/upgrade/drift.py | Weekly features; reference model; ledger; drift reports |
| Contextual data / Day3 | Calendar/holiday features; as-of weather only if available | Overview / Contextual Data Analysis | Expand → sources,date range,missingness,calendar and weatherstatus | src/upgrade/context.py | context_weekly.parquet; sources.json; calendar-only fallback |
| Contextual ablation / Day3 | Controlled experimental LightGBM comparison | Model Evaluation / Contextual model comparison | Expand → horizon errors and actual improvements/deterioration | src/upgrade/context.py | context_experiment_* models; context_ablation.json |
| Analytics assistant / Day3 | TF-IDF + Logistic Regression; read-only grounded retrieval | How It Works / AI Analytics Assistant | Ask about CityMind analytics; Clear conversation; Response details → answer/source/intent/confidence or abstention | src/upgrade/assistant.py | intent_model.joblib; current metrics,snapshot,forecast,monitoring,ledger |
| NLP evaluation / Day3 | Inspect small authored held-out intent benchmark | Model Evaluation / NLP intent evaluation | Expand → accuracy,F1,confusion,per-intent and rejection/coverage | src/upgrade/assistant.py | intent_evaluation.json; intents.csv |
| Community Resource Simulation / Day3 | Independent CSP backtracking/pruning on fictional citywide services | Simulation / Community Resource Simulation | Budget,min/max,workload,priority; Run Optimization; Reset resource controls → feasible allocation,baseline,constraints,nodes,runtime | src/upgrade/resource_sim.py | User-supplied fictional parameters; no crime dataset/model required |

Feature switches: `CITYMIND_UPGRADE_<NAME>=0` disables an optional section; names include calibration, anomaly, drift, verification, context, assistant and resources. Existing Phase3-prefixed flags remain compatible. Defaults enable available sections. Missing required artifacts produce unavailable states, not fake output.

The original patrol pages remain classroom simulations. New aggregate forecasts, anomalies and fictional resource allocations do not automatically assign officers or identify locations for increased enforcement. Model quality limitations, test evidence and unresolved real-outage verification are detailed in [the final audit report](DAY_1_2_3_FINAL_AUDIT_REPORT.md).


## Day 4 report exports

| Feature | Phase / AI concept | Exact location | Input → output | Backend / artifact |
| --- | --- | --- | --- | --- |
| Analytical report | Day4 / grounded aggregation of existing model outputs, not a new trained model | Overview → Citywide incident-volume forecast · research estimate → Reports & Downloads | Selected forecast date; Generate Report → captured preview and downloadable report | report_generator.capture/pdf_bytes; current weekly model/snapshot, ledger, monitoring/evaluations |
| PDF download | Day4 / reproducible presentation | Same section / Download PDF | Click → Unicode paginated PDF with actual charts/tables | report_generator.pdf_bytes; captured snapshot only |
| CSV downloads | Day4 / scalar tabular export | Same section / Download CSV · forecast, horizon evaluation, forecast history, verification summary, anomalies, drift, context | Click a dataset → matching report-ID CSV | report_generator.csv_exports |
| JSON download | Day4 / strict machine-readable snapshot | Same section / Download JSON | Click → structured values; missing data null | report_generator.json_bytes |
| Verification CLI | Day4 integration / immutable outcome matching | Terminal, no extra sidebar page | --summary or --verify → genuine ledger summary | upgrade.verification.main; SQLite and eligible weekly observations |

## Day5 navigation update

| Feature | Location | Input and behavior | Backend |
| --- | --- | --- | --- |
| Forecast mode | Sidebar / Forecasting mode | Future Forecasting default; Historical Replay reveals original classifier selector | app.sidebar |
| Shared aggregate target | Sidebar / Forecast target date | Date maps to Monday–Sunday; Overview/chart/report/history use same target; only supported future weeks | temporal.context/reconcile; forecast.forecast_for_date |
| Historical classifier origin | Sidebar / Historical Replay / Origin week | Original available historical rows and classroom graph functionality retained | app.sidebar; app_table.parquet |
| Selected forecast question | How It Works / AI Analytics Assistant | Generic supported forecast questions use sidebar target; explicit dates override | assistant.retrieve/respond |
| Explicit data refresh | Overview / Data freshness / Refresh Dataset | Sync then verify real eligible outcomes and refresh monitoring; failures visible | sync_job.run |
| Optional scheduled refresh | External cron, not a new page | Daily06:15 host time; --print-cron creates template, --scheduler-status inspects actual installed job | sync_job.main |

Earlier references to choosing the aggregate date inside Overview are superseded by the single sidebar control. No date is added to the original classifier table and no aggregate forecast drives enforcement allocation.
