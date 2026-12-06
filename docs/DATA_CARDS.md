# Data cards

All crime counts are recorded incidents under fixed categories and817 H3r8 cells, not all crime in Chicago. Source reporting is delayed and can be revised. Calendar data are deterministic; NLP utterances are authored language; CSP inputs are fictional. Software test fixtures stay isolated from production.

## data/processed/app_roads.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 20193 / 1 |
| Coverage | None → None |
| Schema | path |
| Missing counts | {'path': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/processed/app_table.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 85785 / 36 |
| Coverage | 2024-10-21 00:00:00 → 2026-10-26 00:00:00 |
| Schema | cell, week_start, split, cluster, count, level, next_level, next_count, cnt_1w, cnt_prev, sum_4w, sum_12w, trend, level_1w, nbr_cnt_1w, nbr_sum_4w, city_cnt_1w, woy_sin, woy_cos, pop_density, n_school, n_hospital, n_bar, n_industrial, road_km, industrial_hops, cl_0, cl_1, cl_2, cl_3, cl_4, cl_5, lag_1w, lag_4w, lag_12w, mean_4w |
| Missing counts | {'cell': 0, 'week_start': 0, 'split': 0, 'cluster': 0, 'count': 0, 'level': 0, 'next_level': 817, 'next_count': 817, 'cnt_1w': 0, 'cnt_prev': 0, 'sum_4w': 0, 'sum_12w': 0, 'trend': 0, 'level_1w': 0, 'nbr_cnt_1w': 0, 'nbr_sum_4w': 0, 'city_cnt_1w': 0, 'woy_sin': 0, 'woy_cos': 0, 'pop_density': 0, 'n_school': 0, 'n_hospital': 0, 'n_bar': 0, 'n_industrial': 0, 'road_km': 0, 'industrial_hops': 0, 'cl_0': 0, 'cl_1': 0, 'cl_2': 0, 'cl_3': 0, 'cl_4': 0, 'cl_5': 0, 'lag_1w': 0, 'lag_4w': 0, 'lag_12w': 0, 'mean_4w': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/processed/cell_static.parquet

| Field | Evidence |
| --- | --- |
| Source | OSM/ACS/boundary derived fixed-cell features |
| Type | derived from real observations |
| Rows / columns | 817 / 11 |
| Coverage | None → None |
| Schema | cell, lat, lng, community_area, pop_density, n_school, n_hospital, n_bar, n_industrial, road_km, industrial_hops |
| Missing counts | {'cell': 0, 'lat': 0, 'lng': 0, 'community_area': 0, 'pop_density': 0, 'n_school': 0, 'n_hospital': 0, 'n_bar': 0, 'n_industrial': 0, 'road_km': 0, 'industrial_hops': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/processed/cells.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 817 / 3 |
| Coverage | None → None |
| Schema | cell, lat, lng |
| Missing counts | {'cell': 0, 'lat': 0, 'lng': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/processed/clusters.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 817 / 2 |
| Coverage | None → None |
| Schema | cell, cluster |
| Missing counts | {'cell': 0, 'cluster': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/processed/crimes_clean.parquet

| Field | Evidence |
| --- | --- |
| Source | Filtered City of Chicago records |
| Type | derived from real observations |
| Rows / columns | 728577 / 12 |
| Coverage | 2018-01-01 00:00:00 → 2026-11-01 23:57:00 |
| Schema | id, date, primary_type, arrest, domestic, community_area, latitude, longitude, week_start, month, day, hour |
| Missing counts | {'id': 0, 'date': 0, 'primary_type': 0, 'arrest': 0, 'domestic': 0, 'community_area': 47, 'latitude': 0, 'longitude': 0, 'week_start': 0, 'month': 0, 'day': 0, 'hour': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/processed/model_table.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 365199 / 32 |
| Coverage | 2018-03-26 00:00:00 → 2026-10-26 00:00:00 |
| Schema | cell, week_start, split, cluster, count, level, next_level, next_count, cnt_1w, cnt_prev, sum_4w, sum_12w, trend, level_1w, nbr_cnt_1w, nbr_sum_4w, city_cnt_1w, woy_sin, woy_cos, pop_density, n_school, n_hospital, n_bar, n_industrial, road_km, industrial_hops, cl_0, cl_1, cl_2, cl_3, cl_4, cl_5 |
| Missing counts | {'cell': 0, 'week_start': 0, 'split': 0, 'cluster': 0, 'count': 0, 'level': 0, 'next_level': 817, 'next_count': 817, 'cnt_1w': 0, 'cnt_prev': 0, 'sum_4w': 0, 'sum_12w': 0, 'trend': 0, 'level_1w': 0, 'nbr_cnt_1w': 0, 'nbr_sum_4w': 0, 'city_cnt_1w': 0, 'woy_sin': 0, 'woy_cos': 0, 'pop_density': 0, 'n_school': 0, 'n_hospital': 0, 'n_bar': 0, 'n_industrial': 0, 'road_km': 0, 'industrial_hops': 0, 'cl_0': 0, 'cl_1': 0, 'cl_2': 0, 'cl_3': 0, 'cl_4': 0, 'cl_5': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/processed/panel.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived fixed-grid Chicago incident counts |
| Type | derived from real observations |
| Rows / columns | 376637 / 8 |
| Coverage | 2018-01-01 00:00:00 → 2026-10-26 00:00:00 |
| Schema | cell, week_start, count, pct, level, next_level, next_count, split |
| Missing counts | {'cell': 0, 'week_start': 0, 'count': 0, 'pct': 0, 'level': 0, 'next_level': 817, 'next_count': 817, 'split': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/raw/acs_community_areas.csv

| Field | Evidence |
| --- | --- |
| Source | US Census ACS; project supplied aggregate community file |
| Type | real source |
| Rows / columns | 77 / 3 |
| Coverage | None → None |
| Schema | acs_year, community_area, total_population |
| Missing counts | {'acs_year': 0, 'community_area': 0, 'total_population': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/raw/crimes_raw.csv

| Field | Evidence |
| --- | --- |
| Source | City of Chicago Socrata ijzp-q8t2; supplied downloaded records |
| Type | real source |
| Rows / columns | 2161612 / 8 |
| Coverage | 2018-01-01 00:00:00 → 2026-11-15 23:55:00 |
| Schema | id, date, primary_type, arrest, domestic, community_area, latitude, longitude |
| Missing counts | {'id': 0, 'date': 0, 'primary_type': 0, 'arrest': 0, 'domestic': 0, 'community_area': 175, 'latitude': 34437, 'longitude': 34437} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/upgrade/context_weekly.parquet

| Field | Evidence |
| --- | --- |
| Source | Programmatic US federal holiday calendar (OPM rules) |
| Type | deterministic calendar |
| Rows / columns | 471 / 5 |
| Coverage | 2018-01-01 00:00:00 → 2027-01-04 00:00:00 |
| Schema | week_start, month, season, iso_week, holiday_count |
| Missing counts | {'week_start': 0, 'month': 0, 'season': 0, 'iso_week': 0, 'holiday_count': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/upgrade/daily_counts.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 3241 / 2 |
| Coverage | 2018-01-01 00:00:00 → 2026-11-15 00:00:00 |
| Schema | date, count |
| Missing counts | {'date': 0, 'count': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/upgrade/incident_ledger.parquet

| Field | Evidence |
| --- | --- |
| Source | Chicago source; original cleaned incidents plus incremental sync |
| Type | derived from real observations |
| Rows / columns | 731061 / 5 |
| Coverage | 2018-01-01 00:00:00 → 2026-11-15 23:55:00 |
| Schema | id, date, cell, primary_type, week_start |
| Missing counts | {'id': 0, 'date': 0, 'cell': 0, 'primary_type': 0, 'week_start': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/upgrade/intents.csv

| Field | Evidence |
| --- | --- |
| Source | Original synthetic language examples, not crime data |
| Type | synthetic language |
| Rows / columns | 140 / 5 |
| Coverage | None → None |
| Schema | text, intent, family, split, provenance |
| Missing counts | {'text': 0, 'intent': 0, 'family': 0, 'split': 0, 'provenance': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/upgrade/snapshots/weekly_counts_73b5e3b9d8b2595b.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived fixed-grid Chicago incident counts |
| Type | derived from real observations |
| Rows / columns | 463 / 5 |
| Coverage | 2018-01-01 00:00:00 → 2026-11-09 00:00:00 |
| Schema | week_start, count, coverage_version, snapshot_id, available_at |
| Missing counts | {'week_start': 0, 'count': 0, 'coverage_version': 0, 'snapshot_id': 0, 'available_at': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/upgrade/snapshots/weekly_counts_c7db6ea9bebf4847.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived fixed-grid Chicago incident counts |
| Type | derived from real observations |
| Rows / columns | 463 / 5 |
| Coverage | 2018-01-01 00:00:00 → 2026-11-09 00:00:00 |
| Schema | week_start, count, coverage_version, snapshot_id, available_at |
| Missing counts | {'week_start': 0, 'count': 0, 'coverage_version': 0, 'snapshot_id': 0, 'available_at': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/upgrade/snapshots/weekly_counts_ef83bf0a7f08d698.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived fixed-grid Chicago incident counts |
| Type | derived from real observations |
| Rows / columns | 461 / 5 |
| Coverage | 2018-01-01 00:00:00 → 2026-10-26 00:00:00 |
| Schema | week_start, count, coverage_version, snapshot_id, available_at |
| Missing counts | {'week_start': 0, 'count': 0, 'coverage_version': 0, 'snapshot_id': 0, 'available_at': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/upgrade/weekly_counts.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived fixed-grid Chicago incident counts |
| Type | derived from real observations |
| Rows / columns | 463 / 5 |
| Coverage | 2018-01-01 00:00:00 → 2026-11-09 00:00:00 |
| Schema | week_start, count, coverage_version, snapshot_id, available_at |
| Missing counts | {'week_start': 0, 'count': 0, 'coverage_version': 0, 'snapshot_id': 0, 'available_at': 0} |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## reports/predictions_test.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 42484 / 9 |
| Coverage | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| Schema | cell, week_start, cluster, level_1w, next_level, pred, p_low, p_med, p_high |
| Missing counts | {'cell': 0, 'week_start': 0, 'cluster': 0, 'level_1w': 0, 'next_level': 0, 'pred': 0, 'p_low': 0, 'p_med': 0, 'p_high': 0} |

Use: read-only historical evaluation; not future actual observations. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## reports/predictions_val.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 42484 / 10 |
| Coverage | 2024-10-21 00:00:00 → 2025-10-13 00:00:00 |
| Schema | cell, week_start, cluster, level_1w, next_level, pred, p_low, p_med, p_high, logistic_pred |
| Missing counts | {'cell': 0, 'week_start': 0, 'cluster': 0, 'level_1w': 0, 'next_level': 0, 'pred': 0, 'p_low': 0, 'p_med': 0, 'p_high': 0, 'logistic_pred': 0} |

Use: read-only historical evaluation; not future actual observations. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## reports/upgrade/anomaly_scores.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived fitted anomaly model scores of observed Chicago counts |
| Type | derived from real observations |
| Rows / columns | 451 / 14 |
| Coverage | 2018-03-26 00:00:00 → 2026-11-09 00:00:00 |
| Schema | week_start, count, expected, residual, mad, change, robust_z, expected_lower, expected_upper, score, is_anomaly, robust_z_flag, explanation, model_version |
| Missing counts | {'week_start': 0, 'count': 0, 'expected': 0, 'residual': 0, 'mad': 0, 'change': 0, 'robust_z': 0, 'expected_lower': 0, 'expected_upper': 0, 'score': 0, 'is_anomaly': 0, 'robust_z_flag': 0, 'explanation': 0, 'model_version': 0} |

Use: read-only historical evaluation; not future actual observations. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## reports/upgrade/archive_pre_audit/context_predictions.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 832 / 6 |
| Coverage | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| Schema | variant, horizon, origin, target, actual, pred |
| Missing counts | {'variant': 0, 'horizon': 0, 'origin': 0, 'target': 0, 'actual': 0, 'pred': 0} |

Use: read-only historical evaluation; not future actual observations. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## reports/upgrade/calibrated_test_probabilities.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 42484 / 6 |
| Coverage | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| Schema | cell, week_start, next_level, p_low, p_med, p_high |
| Missing counts | {'cell': 0, 'week_start': 0, 'next_level': 0, 'p_low': 0, 'p_med': 0, 'p_high': 0} |

Use: read-only historical evaluation; not future actual observations. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## reports/upgrade/calibration_gap_predictions.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 817 / 6 |
| Coverage | 2025-10-20 00:00:00 → 2025-10-20 00:00:00 |
| Schema | cell, week_start, next_level, p_low, p_med, p_high |
| Missing counts | {'cell': 0, 'week_start': 0, 'next_level': 0, 'p_low': 0, 'p_med': 0, 'p_high': 0} |

Use: read-only historical evaluation; not future actual observations. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## reports/upgrade/context_predictions.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 760 / 6 |
| Coverage | 2025-11-03 00:00:00 → 2026-10-19 00:00:00 |
| Schema | variant, horizon, origin, target, actual, pred |
| Missing counts | {'variant': 0, 'horizon': 0, 'origin': 0, 'target': 0, 'actual': 0, 'pred': 0} |

Use: read-only historical evaluation; not future actual observations. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## reports/upgrade/predictions_test.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 416 / 9 |
| Coverage | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| Schema | origin, target, horizon, actual, pred, lower, upper, last_value, seasonal_naive |
| Missing counts | {'origin': 0, 'target': 0, 'horizon': 0, 'actual': 0, 'pred': 0, 'lower': 0, 'upper': 0, 'last_value': 0, 'seasonal_naive': 0} |

Use: read-only historical evaluation; not future actual observations. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## reports/upgrade/predictions_test_v2.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 416 / 10 |
| Coverage | 2025-10-27 00:00:00 → 2026-10-19 00:00:00 |
| Schema | origin, target_week, horizon, actual, pred, lower, upper, last_value, seasonal_naive, model_version |
| Missing counts | {'origin': 0, 'target_week': 0, 'horizon': 0, 'actual': 0, 'pred': 0, 'lower': 0, 'upper': 0, 'last_value': 0, 'seasonal_naive': 0, 'model_version': 0} |

Use: read-only historical evaluation; not future actual observations. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## reports/upgrade/predictions_test_v3.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 380 / 10 |
| Coverage | 2025-11-03 00:00:00 → 2026-10-19 00:00:00 |
| Schema | origin, target_week, horizon, actual, pred, lower, upper, last_value, seasonal_naive, model_version |
| Missing counts | {'origin': 0, 'target_week': 0, 'horizon': 0, 'actual': 0, 'pred': 0, 'lower': 0, 'upper': 0, 'last_value': 0, 'seasonal_naive': 0, 'model_version': 0} |

Use: read-only historical evaluation; not future actual observations. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## reports/upgrade/recursive_aggregate_test.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 101 / 8 |
| Coverage | None → None |
| Schema | mode, start, end, actual, pred, baseline, lower, upper |
| Missing counts | {'mode': 0, 'start': 0, 'end': 0, 'actual': 0, 'pred': 0, 'baseline': 0, 'lower': 0, 'upper': 0} |

Use: read-only historical evaluation; not future actual observations. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## reports/upgrade/recursive_daily_test.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 365 / 6 |
| Coverage | 2025-02-05 00:00:00 → 2026-02-04 00:00:00 |
| Schema | target, actual, pred, baseline, lower, upper |
| Missing counts | {'target': 0, 'actual': 0, 'pred': 0, 'baseline': 0, 'lower': 0, 'upper': 0} |

Use: read-only historical evaluation; not future actual observations. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## reports/upgrade/recursive_weekly_test.parquet

| Field | Evidence |
| --- | --- |
| Source | Derived project data/evaluation artifact; see producing module |
| Type | derived from real observations |
| Rows / columns | 52 / 6 |
| Coverage | 2025-02-03 00:00:00 → 2026-01-26 00:00:00 |
| Schema | target, actual, pred, baseline, lower, upper |
| Missing counts | {'target': 0, 'actual': 0, 'pred': 0, 'baseline': 0, 'lower': 0, 'upper': 0} |

Use: read-only historical evaluation; not future actual observations. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/raw/chicago_city_boundary.geojson

| Field | Evidence |
| --- | --- |
| Source | City of Chicago city boundary |
| Type | real source geometry |
| Rows / columns | 1 / 4 |
| Coverage | None → None |
| Schema | name, objectid, shape_area, shape_len |
| Missing counts | Geometry/properties; dates not supplied |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## data/raw/community_areas.geojson

| Field | Evidence |
| --- | --- |
| Source | City of Chicago community area boundaries |
| Type | real source geometry |
| Rows / columns | 77 / 5 |
| Coverage | None → None |
| Schema | area_num_1, area_numbe, community, shape_area, shape_len |
| Missing counts | Geometry/properties; dates not supplied |

Use: documented training/inference/descriptive pipeline. Preprocessing and consumer mapping are in the inventory and original phase documentation. No claim that absence of missing values removes reporting/selection bias.

## Primary provenance and appropriate use

Chicago source: https://data.cityofchicago.org/resource/ijzp-q8t2.csv; filtered incident types ASSAULT,BATTERY,CRIM SEXUAL ASSAULT,CRIMINAL SEXUAL ASSAULT,HOMICIDE,ROBBERY,WEAPONS VIOLATION with valid coordinates in fixed cells. Aggregation is Chicago Monday–Sunday; configurable14-day completeness delay is an assumption, not a guarantee. Snapshot timestamps represent availability, not incident occurrence.

OSM source: https://www.openstreetmap.org/; Census ACS source: https://www.census.gov/programs-surveys/acs/; geographic/static attributes are contextual descriptions, not demographic individual risk scores. Calendar source rules: https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/. NOAA absent: no actual future weather or invented coverage.

Sanitized offline daily_counts.parquet contains date/count totals only, derived from the current real incident ledger. Its manifest records source hash and date coverage. The working copy prefers the synchronized ledger; the archive fallback uses these totals without fitting a model on rerun. NLP intents.csv uses original authored utterances, with paraphrase-family split protection. CSP parameters are hypothetical user inputs and are not a real-world resource dataset.
