# Model cards

Intended use: classroom research and aggregate analysis. No person scoring, causal prevention claim or automatic operational deployment. Common limits and actual metrics: `KNOWN_LIMITATIONS.md` and `DAY_1_2_3_FINAL_AUDIT_REPORT.md`.

## models/kmeans.joblib

- Load verification: PASS; SHA256 `3db4867b73d301a2fd659b4aa3ffa50510301dd3f048f39d0aeed21c2269a835`.
- Algorithm/bundle: `{'scaler': 'StandardScaler', 'kmeans': 'KMeans', 'features': 'list'}`.
- State: active.
- Training date/cutoff, features, target, package versions and parameters (only where recorded):

```json
{
  "input_feature_names": [
    "pop_density",
    "n_school",
    "n_hospital",
    "n_bar",
    "n_industrial",
    "road_km",
    "industrial_hops"
  ],
  "training_date_status": "Not recorded; do not infer from modification time"
}
```

Original six-cluster KMeans with fitted static-feature scaling; descriptive H3 group patterns. Silhouette0.32385, not forecasting accuracy. Source `src/cluster.py`; existing artifact reused.

## models/lgbm.joblib

- Load verification: PASS; SHA256 `9654362b6bc44cc94595c1c8d37b021dbbdea86b3e020dcf126e7641294d80cf`.
- Algorithm/bundle: `LGBMClassifier`.
- State: active.
- Training date/cutoff, features, target, package versions and parameters (only where recorded):

```json
{
  "baseline_last_week_level": {
    "macro_f1": 0.5612,
    "accuracy": 0.5721,
    "recall": {
      "Low": 0.66,
      "Medium": 0.3872,
      "High": 0.636
    },
    "precision": {
      "Low": 0.6609,
      "Medium": 0.385,
      "High": 0.6384
    },
    "support": {
      "Low": 16233,
      "Medium": 12475,
      "High": 13776
    },
    "ordinal_mae": 0.4942,
    "severe_error_rate": 0.0663,
    "confusion_matrix_rows_true_cols_pred": [
      [
        10714,
        4094,
        1425
      ],
      [
        4106,
        4830,
        3539
      ],
      [
        1391,
        3623,
        8762
      ]
    ]
  },
  "logistic_regression": {
    "macro_f1": 0.6246,
    "accuracy": 0.6473,
    "recall": {
      "Low": 0.8016,
      "Medium": 0.3738,
      "High": 0.7133
    },
    "precision": {
      "Low": 0.6878,
      "Medium": 0.4669,
      "High": 0.7236
    },
    "support": {
      "Low": 16233,
      "Medium": 12475,
      "High": 13776
    },
    "ordinal_mae": 0.3961,
    "severe_error_rate": 0.0435,
    "confusion_matrix_rows_true_cols_pred": [
      [
        13012,
        2464,
        757
      ],
      [
        4816,
        4663,
        2996
      ],
      [
        1089,
        2861,
        9826
      ]
    ]
  },
  "lightgbm": {
    "macro_f1": 0.6412,
    "accuracy": 0.6553,
    "recall": {
      "Low": 0.7455,
      "Medium": 0.4416,
      "High": 0.7426
    },
    "precision": {
      "Low": 0.7331,
      "Medium": 0.4763,
      "High": 0.71
    },
    "support": {
      "Low": 16233,
      "Medium": 12475,
      "High": 13776
    },
    "ordinal_mae": 0.3828,
    "severe_error_rate": 0.0381,
    "confusion_matrix_rows_true_cols_pred": [
      [
        12102,
        3216,
        915
      ],
      [
        3702,
        5509,
        3264
      ],
      [
        705,
        2841,
        10230
      ]
    ]
  },
  "lightgbm_tuning_log": [
    {
      "num_leaves": 15,
      "learning_rate": 0.03,
      "class_weight": null,
      "best_iteration": 999,
      "val_macro_f1": 0.6391280675123462
    },
    {
      "num_leaves": 15,
      "learning_rate": 0.06,
      "class_weight": null,
      "best_iteration": 337,
      "val_macro_f1": 0.6381694768960048
    },
    {
      "num_leaves": 31,
      "learning_rate": 0.03,
      "class_weight": null,
      "best_iteration": 733,
      "val_macro_f1": 0.6404094985180545
    },
    {
      "num_leaves": 31,
      "learning_rate": 0.06,
      "class_weight": null,
      "best_iteration": 321,
      "val_macro_f1": 0.638813779775986
    },
    {
      "num_leaves": 63,
      "learning_rate": 0.03,
      "class_weight": null,
      "best_iteration": 366,
      "val_macro_f1": 0.6400885863755718
    },
    {
      "num_leaves": 63,
      "learning_rate": 0.06,
      "class_weight": null,
      "best_iteration": 229,
      "val_macro_f1": 0.641150818783463
    }
  ],
  "selected_lightgbm": {
    "num_leaves": 63,
    "learning_rate": 0.06,
    "class_weight": null,
    "best_iteration": 229,
    "val_macro_f1": 0.641150818783463
  },
  "train_rows": 279414,
  "validation_rows": 42484,
  "provenance": {
    "table_sha256": "52fb29978ee122fe34670d4084296429e02f37ecfbcfdc26e64e7f523bb0b88e",
    "features_sha256": "dc1eee61c55a1453ea8c6590638245e3ad930c897332108d4f77c86999ee2801",
    "model_sha256": "9654362b6bc44cc94595c1c8d37b021dbbdea86b3e020dcf126e7641294d80cf"
  },
  "input_feature_names": [
    "cnt_1w",
    "cnt_prev",
    "sum_4w",
    "sum_12w",
    "trend",
    "level_1w",
    "nbr_cnt_1w",
    "nbr_sum_4w",
    "city_cnt_1w",
    "woy_sin",
    "woy_cos",
    "pop_density",
    "n_school",
    "n_hospital",
    "n_bar",
    "n_industrial",
    "road_km",
    "industrial_hops",
    "cl_0",
    "cl_1",
    "cl_2",
    "cl_3",
    "cl_4",
    "cl_5"
  ],
  "training_date_status": "Not recorded; do not infer from modification time"
}
```

Original relative weekly cell classifier: historical lag/static/cluster inputs → Low/Medium/High. Chronological held-out test accuracy65.28%, macroF163.11%; medium recall weaker. Training command `python -m src.train` is a rebuild, not required for demo.

## models/upgrade/anomaly_detector.joblib

- Load verification: PASS; SHA256 `25f00abada049b0523dd5c9d0e0ab76634458afcd859e30f043d6bbe1242e6cc`.
- Algorithm/bundle: `{'scaler': 'StandardScaler', 'detector': 'IsolationForest', 'threshold': 'float', 'model_version': 'str', 'feature_order': 'list', 'contract': 'str'}`.
- State: active.
- Training date/cutoff, features, target, package versions and parameters (only where recorded):

```json
{
  "model_version": "2f95faa238a2-if150-v1",
  "model_sha256": "25f00abada049b0523dd5c9d0e0ab76634458afcd859e30f043d6bbe1242e6cc",
  "feature_order": [
    "count",
    "expected",
    "residual",
    "mad",
    "change"
  ],
  "contract": "prior12-median-mad-count-v1",
  "dataset_sha256": "2f95faa238a2d640b86c70c36f6b5e67ec99cdb75e98d375f05275e388e7ef46",
  "created_at_utc": "2026-12-03T15:06:35.613701+00:00",
  "train_end": "2024-10-07",
  "validation_start": "2024-10-21",
  "validation_end": "2025-10-13",
  "threshold": 0.5478865276772883,
  "contamination_assumption": 0.03,
  "review_capacity_assumption": 0.03,
  "seed": 42,
  "n_estimators": 150,
  "train_n": 342,
  "validation_n": 52,
  "test_n": 52,
  "input_feature_names": [
    "count",
    "expected",
    "residual",
    "mad",
    "change"
  ],
  "training_date_status": "2026-12-03T15:06:35.613701+00:00"
}
```

Observed weekly count, prior median/MAD,residual/change → IsolationForest scores; train-only scaler, validation threshold. Test alert rate0%; no labeled real-outage accuracy. Reproduce `python -m src.upgrade.anomaly --train`.

## models/upgrade/context_experiment_calendar.joblib

- Load verification: PASS; SHA256 `f1e2e033dd48dabef785fb28e4426e662801434d462f90cd711c45f74e5f8dbc`.
- Algorithm/bundle: `{'model': 'LGBMRegressor', 'feature_order': 'list', 'experimental': 'bool'}`.
- State: experimental.
- Training date/cutoff, features, target, package versions and parameters (only where recorded):

```json
{
  "input_feature_names": [
    "origin_count",
    "lag_1",
    "lag_4",
    "lag_12",
    "mean_4",
    "std_4",
    "mean_12",
    "std_12",
    "trend_4_minus_12",
    "horizon",
    "target_week_sin",
    "target_week_cos",
    "month",
    "season",
    "iso_week",
    "holiday_count"
  ],
  "training_date_status": "Not recorded; do not infer from modification time",
  "training_dataset": "weekly_counts.parquet + context_weekly.parquet",
  "training_timestamp": "2026-12-04T03:51:29.348262+00:00",
  "splits": {
    "train": {
      "start": "2018-03-26",
      "end": "2024-10-07"
    },
    "val": {
      "start": "2024-10-21",
      "end": "2025-10-13"
    },
    "test": {
      "start": "2025-10-27",
      "end": "2026-10-19"
    }
  },
  "evaluation_artifact": "reports/upgrade/context_ablation.json"
}
```

Separate baseline/calendar research regressors; identical corrected temporal examples and frozen settings. Genuine horizon comparison in context_ablation.json; weather unavailable. Reproduce `python -m src.upgrade.context --experiment`. No automatic promotion.

## models/upgrade/context_experiment_existing.joblib

- Load verification: PASS; SHA256 `4993650939ba555c90a8f5ef191ceb8dd2b9ae01563c48e468f1a938be6bed3a`.
- Algorithm/bundle: `{'model': 'LGBMRegressor', 'feature_order': 'list', 'experimental': 'bool'}`.
- State: experimental.
- Training date/cutoff, features, target, package versions and parameters (only where recorded):

```json
{
  "input_feature_names": [
    "origin_count",
    "lag_1",
    "lag_4",
    "lag_12",
    "mean_4",
    "std_4",
    "mean_12",
    "std_12",
    "trend_4_minus_12",
    "horizon",
    "target_week_sin",
    "target_week_cos"
  ],
  "training_date_status": "Not recorded; do not infer from modification time",
  "training_dataset": "weekly_counts.parquet + context_weekly.parquet",
  "training_timestamp": "2026-12-04T03:51:29.348262+00:00",
  "splits": {
    "train": {
      "start": "2018-03-26",
      "end": "2024-10-07"
    },
    "val": {
      "start": "2024-10-21",
      "end": "2025-10-13"
    },
    "test": {
      "start": "2025-10-27",
      "end": "2026-10-19"
    }
  },
  "evaluation_artifact": "reports/upgrade/context_ablation.json"
}
```

Separate baseline/calendar research regressors; identical corrected temporal examples and frozen settings. Genuine horizon comparison in context_ablation.json; weather unavailable. Reproduce `python -m src.upgrade.context --experiment`. No automatic promotion.

## models/upgrade/intent_model.joblib

- Load verification: PASS; SHA256 `236fc064c63205a9087c5883c36a42145eb155029977e2006254dd8e07e4d225`.
- Algorithm/bundle: `{'pipeline': 'Pipeline', 'threshold': 'float', 'intents': 'list', 'model_version': 'str'}`.
- State: active.
- Training date/cutoff, features, target, package versions and parameters (only where recorded):

```json
{
  "model_version": "431277e5f80af819",
  "model_sha256": "236fc064c63205a9087c5883c36a42145eb155029977e2006254dd8e07e4d225",
  "dataset_sha256": "431277e5f80af81974b8e1746da3736bfcf77ed6f1421f2a9aa76a162834b84b",
  "seed": 42,
  "sklearn_version": "1.9.1",
  "trained_at_utc": "2026-12-03T14:29:52.495400+00:00",
  "settings": {
    "C": 1.0,
    "class_weight": null,
    "dual": false,
    "fit_intercept": true,
    "intercept_scaling": 1,
    "l1_ratio": 0.0,
    "max_iter": 1000,
    "n_jobs": null,
    "penalty": "deprecated",
    "random_state": 42,
    "solver": "lbfgs",
    "tol": 0.0001,
    "verbose": 0,
    "warm_start": false
  },
  "feature_order": "serialized TF-IDF vocabulary",
  "training_scope": "original language examples only; no incident records",
  "threshold": 0.28000000000000014,
  "input_feature_names": [
    "TF-IDF unigram/bigram vocabulary in pipeline"
  ],
  "training_date_status": "Not recorded; do not infer from modification time",
  "training_dataset": "data/upgrade/intents.csv",
  "split_sizes": {
    "train": 84,
    "validation": 28,
    "test": 28
  },
  "evaluation_artifact": "reports/upgrade/intent_evaluation.json"
}
```

TF-IDF unigram/bigram + LogisticRegression; 140 authored language examples, family-separated84/28/28. Seven intents;75% accuracy/74.90% macroF1,17.86% held-out acceptance. Read-only artifacts/abstention, not an open-ended language model. Reproduce with `python -m src.upgrade.assistant --train`.

## models/upgrade/recursive_daily.joblib

- Load verification: PASS; SHA256 `7349595e6cb5a22deefe7719bbda3e63fda37bb301275da957d3894c84a3baa3`.
- Algorithm/bundle: `{'model_tuple': 'tuple', 'contract': 'str', 'cadence': 'str', 'trained_through': 'str'}`.
- State: active.
- Training date/cutoff, features, target, package versions and parameters (only where recorded):

```json
{
  "contract": "recursive-seasonal-consistent-v2",
  "cadence": "daily",
  "trained_through": "2026-11-15",
  "model_sha256": "7349595e6cb5a22deefe7719bbda3e63fda37bb301275da957d3894c84a3baa3",
  "dataset_sha256": "1a9786854f7065ab2ee09adcf90734def360bf679176c733fb4c3eca3704a24c",
  "created_at_utc": "2026-12-03T15:15:35.540487+00:00",
  "model_version": "7349595e6cb5a22d",
  "feature_count": 12,
  "target": "next aggregate observed period count",
  "n_observations": 3241,
  "note": "Legacy recursive research model; aggregate interval sqrt scaling is heuristic, not calibrated joint coverage.",
  "input_feature_names": [],
  "training_date_status": "2026-12-03T15:15:35.540487+00:00"
}
```

Daily/weekly count recursion with seasonal mixture. Full daily or weekly lags feed model predictions recursively across unseen periods. Earlier-origin backtest in recursive_backtest_v2.json; aggregate joint bands poorly calibrated. `python -m src.forecast --train` rebuilds; `--evaluate` runs historical evaluation only.

## models/upgrade/recursive_weekly.joblib

- Load verification: PASS; SHA256 `066ab222328d8186ccd8d89c2c1f28ecf4b2ed94ef1047e60a1ccd8271254c71`.
- Algorithm/bundle: `{'model_tuple': 'tuple', 'contract': 'str', 'cadence': 'str', 'trained_through': 'str'}`.
- State: active.
- Training date/cutoff, features, target, package versions and parameters (only where recorded):

```json
{
  "contract": "recursive-seasonal-consistent-v2",
  "cadence": "weekly",
  "trained_through": "2026-11-09",
  "model_sha256": "066ab222328d8186ccd8d89c2c1f28ecf4b2ed94ef1047e60a1ccd8271254c71",
  "dataset_sha256": "1a9786854f7065ab2ee09adcf90734def360bf679176c733fb4c3eca3704a24c",
  "created_at_utc": "2026-12-03T15:15:41.242414+00:00",
  "model_version": "066ab222328d8186",
  "feature_count": 11,
  "target": "next aggregate observed period count",
  "n_observations": 463,
  "note": "Legacy recursive research model; aggregate interval sqrt scaling is heuristic, not calibrated joint coverage.",
  "input_feature_names": [],
  "training_date_status": "2026-12-03T15:15:41.242414+00:00"
}
```

Daily/weekly count recursion with seasonal mixture. Full daily or weekly lags feed model predictions recursively across unseen periods. Earlier-origin backtest in recursive_backtest_v2.json; aggregate joint bands poorly calibrated. `python -m src.forecast --train` rebuilds; `--evaluate` runs historical evaluation only.

## models/upgrade/temperature_scaler.joblib

- Load verification: PASS; SHA256 `48ea896333edddbcbbdf2e3794d2859f740e4ce80c0ca76881f7433c86d6d8ca`.
- Algorithm/bundle: `{'temperature': 'float', 'classes': 'list', 'model_version': 'str', 'classifier_sha256': 'str', 'feature_order': 'list'}`.
- State: active.
- Training date/cutoff, features, target, package versions and parameters (only where recorded):

```json
{
  "temperature": 1.05,
  "classes": [
    "Low",
    "Medium",
    "High"
  ],
  "model_version": "e90ac58cee-T1.050",
  "classifier_sha256": "9654362b6bc44cc94595c1c8d37b021dbbdea86b3e020dcf126e7641294d80cf",
  "feature_order": [
    "p_low",
    "p_med",
    "p_high"
  ],
  "model_sha256": "48ea896333edddbcbbdf2e3794d2859f740e4ce80c0ca76881f7433c86d6d8ca",
  "created_at_utc": "2026-12-04T03:58:18.132377+00:00",
  "calibration_start": "2025-10-20",
  "calibration_end": "2025-10-20",
  "calibration_n": 817,
  "calibration_weeks": 1,
  "validation_predictions_sha256": "23d888e9c9ea6e18f6378832e5164af55bbfc7d93b85ab6effeb3a9d929e71b9",
  "test_predictions_sha256": "aa8c16ff9274b1efc2c693da7a344388d9f2661059fb4eaca95a451b39512660",
  "calibration_predictions_sha256": "e90ac58ceed87aafbcc44957b8440f46997ecfc765ce63aab3211129b0c2bddb",
  "calibration_source": "reserved gap origins after validation and before test",
  "caveat": "Classifier selection used the original full validation period. To avoid reusing it, temperature fits only the previously excluded post-validation/pre-test gap week. This is 817 spatially correlated cells from one week, so effective sample size and temporal representativeness are limited. No test labels select temperature; research only.",
  "input_feature_names": [
    "p_low",
    "p_med",
    "p_high"
  ],
  "training_date_status": "2026-12-04T03:58:18.132377+00:00"
}
```

Log probabilities → softmax(logp/T), T1.05 fitted on817 cells in reserved gap week; evaluated on42,484 untouched classifier test rows. Probability metrics slightly worsen; production patrol remains raw. Reproduce `python -m src.upgrade.calibration --train`.

## models/upgrade/weekly_direct_v1.joblib

- Load verification: PASS; SHA256 `1761d17fbcd1bf64951b83ab5e0ef6dcc468e3cd07fff360ca245df57b4fc23b`.
- Algorithm/bundle: `{'model': 'LGBMRegressor', 'feature_order': 'list', 'max_horizon': 'int', 'residual_radii': 'dict', 'params': 'dict', 'model_selection_train_cutoff': 'str', 'trained_through': 'str', 'training_method': 'str', 'seed': 'int', 'model_version': 'str'}`.
- State: obsolete; retained locally, excluded from submission.
- Training date/cutoff, features, target, package versions and parameters (only where recorded):

```json
{
  "feature_order": [
    "origin_count",
    "lag_1",
    "lag_4",
    "lag_12",
    "mean_4",
    "std_4",
    "mean_12",
    "std_12",
    "trend_4_minus_12",
    "horizon",
    "target_week_sin",
    "target_week_cos"
  ],
  "max_horizon": 8,
  "residual_radii": {
    "1": 213.6686004074138,
    "2": 204.92670619601267,
    "3": 218.73735167751715,
    "4": 202.20215200835173,
    "5": 203.63982172300007,
    "6": 187.14226754097058,
    "7": 215.93439776570312,
    "8": 215.24630586266562
  },
  "params": {
    "num_leaves": 7,
    "learning_rate": 0.03,
    "n_estimators": 300,
    "min_child_samples": 15
  },
  "model_selection_train_cutoff": "2024-10-07",
  "trained_through": "2025-10-13",
  "training_method": "pooled_direct_multi_horizon_lightgbm",
  "seed": 42,
  "model_version": "51d6c79ff1c062bb",
  "model_sha256": "1761d17fbcd1bf64951b83ab5e0ef6dcc468e3cd07fff360ca245df57b4fc23b",
  "created_at_utc": "2026-12-03T05:20:45.622142+00:00",
  "dataset": "data/upgrade/weekly_counts.parquet",
  "dataset_sha256": "70a435fe7a646eab045bfb369d18d60a690de92af3d560bf3719f9485c250af0",
  "series_start": "2018-01-01",
  "data_cutoff_week": "2026-11-09",
  "train_weeks": 342,
  "validation_weeks": 52,
  "test_weeks": 52,
  "purged_cross_split_targets": true,
  "input_feature_names": [
    "origin_count",
    "lag_1",
    "lag_4",
    "lag_12",
    "mean_4",
    "std_4",
    "mean_12",
    "std_12",
    "trend_4_minus_12",
    "horizon",
    "target_week_sin",
    "target_week_cos"
  ],
  "training_date_status": "2026-12-03T05:20:45.622142+00:00"
}
```

Citywide pooled direct count regression; ordered observed lag/rolling/trend/calendar/horizon features. v3 purges both origins and targets across split boundaries; active metrics in horizon_metrics_v3.json, 51..44 test observations/horizon. `python -m src.upgrade.forecast --train` rebuilds; `--evaluate` reads actual saved evaluation. No target-period observations needed.

## models/upgrade/weekly_direct_v2.joblib

- Load verification: PASS; SHA256 `edad8ddce4d8cefb53cf800eef24db44dc87c68aeb671e6270273e598d0834c9`.
- Algorithm/bundle: `{'model': 'LGBMRegressor', 'feature_order': 'list', 'max_horizon': 'int', 'residual_radii': 'dict', 'params': 'dict', 'model_selection_train_cutoff': 'str', 'trained_through': 'str', 'training_method': 'str', 'seed': 'int', 'model_version': 'str', 'feature_contract': 'str', 'target_definition': 'str'}`.
- State: obsolete; retained locally, excluded from submission.
- Training date/cutoff, features, target, package versions and parameters (only where recorded):

```json
{
  "feature_order": [
    "origin_count",
    "lag_1",
    "lag_4",
    "lag_12",
    "mean_4",
    "std_4",
    "mean_12",
    "std_12",
    "trend_4_minus_12",
    "horizon",
    "target_week_sin",
    "target_week_cos"
  ],
  "max_horizon": 8,
  "residual_radii": {
    "1": 219.36489665366503,
    "2": 195.24684450721816,
    "3": 210.8081799994111,
    "4": 204.4114790673459,
    "5": 199.75534606383508,
    "6": 186.59903677457487,
    "7": 206.98648467322073,
    "8": 216.15139966982952
  },
  "params": {
    "num_leaves": 7,
    "learning_rate": 0.05,
    "n_estimators": 300,
    "min_child_samples": 15
  },
  "model_selection_train_cutoff": "2024-10-07",
  "trained_through": "2025-10-13",
  "training_method": "pooled_direct_multi_horizon_lightgbm",
  "seed": 42,
  "model_version": "27716c47ea7cf221",
  "feature_contract": "weekly-origin-count-plus-preceding-lags-1-4-12-v2",
  "target_definition": "citywide fixed-grid weekly incident count at origin+h",
  "model_sha256": "edad8ddce4d8cefb53cf800eef24db44dc87c68aeb671e6270273e598d0834c9",
  "created_at_utc": "2026-12-03T08:13:25.063875+00:00",
  "dataset": "data/upgrade/weekly_counts.parquet",
  "dataset_sha256": "b3412a0f165bcf5b8b5ebae00d41bfd4170387fd5c8c8bfb7d6ff2ced2f22e80",
  "series_start": "2018-01-01",
  "data_cutoff_week": "2026-11-09",
  "train_weeks": 342,
  "validation_weeks": 52,
  "test_weeks": 52,
  "purged_cross_split_targets": true,
  "split_target_ranges": {
    "train": {
      "start": "2018-03-26",
      "end": "2024-10-07"
    },
    "val": {
      "start": "2024-10-21",
      "end": "2025-10-13"
    },
    "test": {
      "start": "2025-10-27",
      "end": "2026-10-19"
    }
  },
  "input_feature_names": [
    "origin_count",
    "lag_1",
    "lag_4",
    "lag_12",
    "mean_4",
    "std_4",
    "mean_12",
    "std_12",
    "trend_4_minus_12",
    "horizon",
    "target_week_sin",
    "target_week_cos"
  ],
  "training_date_status": "2026-12-03T08:13:25.063875+00:00"
}
```

Citywide pooled direct count regression; ordered observed lag/rolling/trend/calendar/horizon features. v3 purges both origins and targets across split boundaries; active metrics in horizon_metrics_v3.json, 51..44 test observations/horizon. `python -m src.upgrade.forecast --train` rebuilds; `--evaluate` reads actual saved evaluation. No target-period observations needed.

## models/upgrade/weekly_direct_v3.joblib

- Load verification: PASS; SHA256 `93c9ee8929f779888810d6f551569453aff04ef7e00876c396aece545a09df2c`.
- Algorithm/bundle: `{'model': 'LGBMRegressor', 'feature_order': 'list', 'max_horizon': 'int', 'residual_radii': 'dict', 'params': 'dict', 'model_selection_train_cutoff': 'str', 'trained_through': 'str', 'training_method': 'str', 'seed': 'int', 'model_version': 'str', 'feature_contract': 'str', 'target_definition': 'str'}`.
- State: active.
- Training date/cutoff, features, target, package versions and parameters (only where recorded):

```json
{
  "feature_order": [
    "origin_count",
    "lag_1",
    "lag_4",
    "lag_12",
    "mean_4",
    "std_4",
    "mean_12",
    "std_12",
    "trend_4_minus_12",
    "horizon",
    "target_week_sin",
    "target_week_cos"
  ],
  "max_horizon": 8,
  "residual_radii": {
    "1": 219.36489665366503,
    "2": 195.24684450721816,
    "3": 210.8081799994111,
    "4": 214.7127786669423,
    "5": 204.24980204297958,
    "6": 188.38476986684168,
    "7": 221.67053418385194,
    "8": 216.15139966982952
  },
  "params": {
    "num_leaves": 7,
    "learning_rate": 0.05,
    "n_estimators": 300,
    "min_child_samples": 15
  },
  "model_selection_train_cutoff": "2024-10-07",
  "trained_through": "2025-10-13",
  "training_method": "pooled_direct_multi_horizon_lightgbm",
  "seed": 42,
  "model_version": "de1347cc73bbdc9d",
  "feature_contract": "weekly-origin-count-plus-preceding-lags-1-4-12-purged-origins-v3",
  "target_definition": "citywide fixed-grid weekly incident count at origin+h",
  "model_sha256": "93c9ee8929f779888810d6f551569453aff04ef7e00876c396aece545a09df2c",
  "created_at_utc": "2026-12-04T03:51:04.396088+00:00",
  "dataset": "data/upgrade/weekly_counts.parquet",
  "dataset_sha256": "2f95faa238a2d640b86c70c36f6b5e67ec99cdb75e98d375f05275e388e7ef46",
  "series_start": "2018-01-01",
  "data_cutoff_week": "2026-11-09",
  "train_weeks": 342,
  "validation_weeks": 52,
  "test_weeks": 52,
  "purged_cross_split_targets": true,
  "split_target_ranges": {
    "train": {
      "start": "2018-03-26",
      "end": "2024-10-07"
    },
    "val": {
      "start": "2024-10-21",
      "end": "2025-10-13"
    },
    "test": {
      "start": "2025-10-27",
      "end": "2026-10-19"
    }
  },
  "input_feature_names": [
    "origin_count",
    "lag_1",
    "lag_4",
    "lag_12",
    "mean_4",
    "std_4",
    "mean_12",
    "std_12",
    "trend_4_minus_12",
    "horizon",
    "target_week_sin",
    "target_week_cos"
  ],
  "training_date_status": "2026-12-04T03:51:04.396088+00:00"
}
```

Citywide pooled direct count regression; ordered observed lag/rolling/trend/calendar/horizon features. v3 purges both origins and targets across split boundaries; active metrics in horizon_metrics_v3.json, 51..44 test observations/horizon. `python -m src.upgrade.forecast --train` rebuilds; `--evaluate` reads actual saved evaluation. No target-period observations needed.


## Explicit recursive feature order

Daily: lag1,lag7,lag14,lag28,lag364; mean7,mean28,mean91,mean364; target day-of-week,annual sin/cos. Weekly: lag1,lag4,lag12,lag52; mean4,mean12,mean26,mean52; target day-of-week,ISO-week sin/cos. These positional feature names derive directly from src/forecast.py::_feature_row, not inferred model importances.
