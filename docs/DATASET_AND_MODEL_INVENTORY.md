# Dataset and model inventory

Machine-readable details: `reports/upgrade/final_inventory.json`; deployment sizes/hashes: root `artifact_manifest.json`. Source/raw records remain in the working project but individual incident records are excluded from the sanitized submission. All named model artifacts were loaded. Unknown timestamps remain unknown.

| Dataset | Source | Rows | Features | Coverage |
| --- | --- | --- | --- | --- |
| data/processed/app_roads.parquet | Derived project data/evaluation artifact; see producing module | 20193 | 1 | None → None |
| data/processed/app_table.parquet | Derived project data/evaluation artifact; see producing module | 85785 | 36 | 2024-10-21 00:00:00 → 2026-10-26 00:00:00 |
| data/processed/cell_static.parquet | OSM/ACS/boundary derived fixed-cell features | 817 | 11 | None → None |
| data/processed/cells.parquet | Derived project data/evaluation artifact; see producing module | 817 | 3 | None → None |
| data/processed/clusters.parquet | Derived project data/evaluation artifact; see producing module | 817 | 2 | None → None |
| data/processed/crimes_clean.parquet | Filtered City of Chicago records | 728577 | 12 | 2018-01-01 00:00:00 → 2026-11-01 23:57:00 |
| data/processed/model_table.parquet | Derived project data/evaluation artifact; see producing module | 365199 | 32 | 2018-03-26 00:00:00 → 2026-10-26 00:00:00 |
| data/processed/panel.parquet | Derived fixed-grid Chicago incident counts | 376637 | 8 | 2018-01-01 00:00:00 → 2026-10-26 00:00:00 |
| data/raw/acs_community_areas.csv | US Census ACS; project supplied aggregate community file | 77 | 3 | None → None |
| data/raw/crimes_raw.csv | City of Chicago Socrata ijzp-q8t2; supplied downloaded records | 2161612 | 8 | 2018-01-01 00:00:00 → 2026-11-15 23:55:00 |
| data/upgrade/context_weekly.parquet | Programmatic US federal holiday calendar (OPM rules) | 471 | 5 | 2018-01-01 00:00:00 → 2027-01-04 00:00:00 |
| data/upgrade/daily_counts.parquet | Derived project data/evaluation artifact; see producing module | 3241 | 2 | 2018-01-01 00:00:00 → 2026-11-15 00:00:00 |
| data/upgrade/incident_ledger.parquet | Chicago source; original cleaned incidents plus incremental sync | 731061 | 5 | 2018-01-01 00:00:00 → 2026-11-15 23:55:00 |
| data/upgrade/intents.csv | Original synthetic language examples, not crime data | 140 | 5 | None → None |
| data/upgrade/snapshots/weekly_counts_73b5e3b9d8b2595b.parquet | Derived fixed-grid Chicago incident counts | 463 | 5 | 2018-01-01 00:00:00 → 2026-11-09 00:00:00 |
| data/upgrade/snapshots/weekly_counts_c7db6ea9bebf4847.parquet | Derived fixed-grid Chicago incident counts | 463 | 5 | 2018-01-01 00:00:00 → 2026-11-09 00:00:00 |
| data/upgrade/snapshots/weekly_counts_ef83bf0a7f08d698.parquet | Derived fixed-grid Chicago incident counts | 461 | 5 | 2018-01-01 00:00:00 → 2026-10-26 00:00:00 |
| data/upgrade/weekly_counts.parquet | Derived fixed-grid Chicago incident counts | 463 | 5 | 2018-01-01 00:00:00 → 2026-11-09 00:00:00 |
| reports/predictions_test.parquet | Derived project data/evaluation artifact; see producing module | 42484 | 9 | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| reports/predictions_val.parquet | Derived project data/evaluation artifact; see producing module | 42484 | 10 | 2024-10-21 00:00:00 → 2025-10-13 00:00:00 |
| reports/upgrade/anomaly_scores.parquet | Derived fitted anomaly model scores of observed Chicago counts | 451 | 14 | 2018-03-26 00:00:00 → 2026-11-09 00:00:00 |
| reports/upgrade/archive_pre_audit/context_predictions.parquet | Derived project data/evaluation artifact; see producing module | 832 | 6 | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| reports/upgrade/calibrated_test_probabilities.parquet | Derived project data/evaluation artifact; see producing module | 42484 | 6 | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| reports/upgrade/calibration_gap_predictions.parquet | Derived project data/evaluation artifact; see producing module | 817 | 6 | 2025-10-20 00:00:00 → 2025-10-20 00:00:00 |
| reports/upgrade/context_predictions.parquet | Derived project data/evaluation artifact; see producing module | 760 | 6 | 2025-11-03 00:00:00 → 2026-10-19 00:00:00 |
| reports/upgrade/predictions_test.parquet | Derived project data/evaluation artifact; see producing module | 416 | 9 | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| reports/upgrade/predictions_test_v2.parquet | Derived project data/evaluation artifact; see producing module | 416 | 10 | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| reports/upgrade/predictions_test_v3.parquet | Derived project data/evaluation artifact; see producing module | 380 | 10 | 2025-11-03 00:00:00 → 2026-10-19 00:00:00 |
| reports/upgrade/recursive_aggregate_test.parquet | Derived project data/evaluation artifact; see producing module | 101 | 8 | None → None |
| reports/upgrade/recursive_daily_test.parquet | Derived project data/evaluation artifact; see producing module | 365 | 6 | 2025-02-05 00:00:00 → 2026-02-04 00:00:00 |
| reports/upgrade/recursive_weekly_test.parquet | Derived project data/evaluation artifact; see producing module | 52 | 6 | 2025-02-03 00:00:00 → 2026-01-26 00:00:00 |
| data/raw/chicago_city_boundary.geojson | City of Chicago city boundary | 1 | 4 | None → None |
| data/raw/community_areas.geojson | City of Chicago community area boundaries | 77 | 5 | None → None |

| Model | Load | Structure | State |
| --- | --- | --- | --- |
| models/kmeans.joblib | PASS | {'scaler': 'StandardScaler', 'kmeans': 'KMeans', 'features': 'list'} | active |
| models/lgbm.joblib | PASS | LGBMClassifier | active |
| models/upgrade/anomaly_detector.joblib | PASS | {'scaler': 'StandardScaler', 'detector': 'IsolationForest', 'threshold': 'float', 'model_version': 'str', 'feature_order': 'list', 'contract': 'str'} | active |
| models/upgrade/context_experiment_calendar.joblib | PASS | {'model': 'LGBMRegressor', 'feature_order': 'list', 'experimental': 'bool'} | experimental |
| models/upgrade/context_experiment_existing.joblib | PASS | {'model': 'LGBMRegressor', 'feature_order': 'list', 'experimental': 'bool'} | experimental |
| models/upgrade/intent_model.joblib | PASS | {'pipeline': 'Pipeline', 'threshold': 'float', 'intents': 'list', 'model_version': 'str'} | active |
| models/upgrade/recursive_daily.joblib | PASS | {'model_tuple': 'tuple', 'contract': 'str', 'cadence': 'str', 'trained_through': 'str'} | active |
| models/upgrade/recursive_weekly.joblib | PASS | {'model_tuple': 'tuple', 'contract': 'str', 'cadence': 'str', 'trained_through': 'str'} | active |
| models/upgrade/temperature_scaler.joblib | PASS | {'temperature': 'float', 'classes': 'list', 'model_version': 'str', 'classifier_sha256': 'str', 'feature_order': 'list'} | active |
| models/upgrade/weekly_direct_v1.joblib | PASS | {'model': 'LGBMRegressor', 'feature_order': 'list', 'max_horizon': 'int', 'residual_radii': 'dict', 'params': 'dict', 'model_selection_train_cutoff': 'str', 'trained_through': 'str', 'training_method': 'str', 'seed': 'int', 'model_version': 'str'} | obsolete; excluded from submission |
| models/upgrade/weekly_direct_v2.joblib | PASS | {'model': 'LGBMRegressor', 'feature_order': 'list', 'max_horizon': 'int', 'residual_radii': 'dict', 'params': 'dict', 'model_selection_train_cutoff': 'str', 'trained_through': 'str', 'training_method': 'str', 'seed': 'int', 'model_version': 'str', 'feature_contract': 'str', 'target_definition': 'str'} | obsolete; excluded from submission |
| models/upgrade/weekly_direct_v3.joblib | PASS | {'model': 'LGBMRegressor', 'feature_order': 'list', 'max_horizon': 'int', 'residual_radii': 'dict', 'params': 'dict', 'model_selection_train_cutoff': 'str', 'trained_through': 'str', 'training_method': 'str', 'seed': 'int', 'model_version': 'str', 'feature_contract': 'str', 'target_definition': 'str'} | active |


Per-column missing counts/percentages and feature names are in the JSON inventory. Model manifests preserve source hashes, feature order and split cutoffs where recorded. Original model timestamps not present in metadata are not reconstructed from file modification times.

Actual raw OSM element count (osmium4.3.2):11,336,099 nodes,2,098,967 ways,17,835 relations; total13,452,901 elements. Raw PBF remains excluded from offline submission; derived geographic features are included.
