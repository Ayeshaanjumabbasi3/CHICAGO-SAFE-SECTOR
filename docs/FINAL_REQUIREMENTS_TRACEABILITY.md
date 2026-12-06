# Final requirements traceability — Days 1–4

Date: 4 December 2026. Status is based on executed tests/artifacts; not file existence. Completion denominator includes only original applicable mandatory Day 1–4 clauses. Shared setup, eight integration scenarios and supplementary report content are traced separately. Earlier Day 1–3 source text is preserved; the latest evidence below supersedes earlier absence of browser checks. Optional procedural adaptations retain their justification. Real-outage evidence remains unverified. Historical training timing is reported unavailable under the explicit Day4 Section12 permission; this reporting requirement passes without unnecessary retraining.

| Phase | PASS | Mandatory | Percent |
| --- | --- | --- | --- |
| 1 | 63 | 63 | 100.00% |
| 2 | 61 | 62 | 98.39% |
| 3 | 47 | 47 | 100.00% |
| 4 | 61 | 61 | 100.00% |
| overall | 232 | 233 | 99.57% |
| Backend | 207 | 208 | 99.52% |
| UI | 25 | 25 | 100.00% |

Final status: **NOT READY FOR FINAL SUBMISSION** under the strict all-mandatory-evidence gate. See `FINAL_PROJECT_VERIFICATION.md`. Source/evidence details for every entry follow.

## D1-001 — NOT APPLICABLE

Concepts: ETL, schema validation, temporal availability, reproducibility.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / False |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | Explanatory concepts or illustrative example, not a prescribed runtime value. |

## D1-002 — PASS

Reuse fetch_data.py Socrata endpoint https://data.cityofchicago.org/resource/ijzp-q8t2.csv and its eight fields

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-003 — PASS

inspect clean_data.py for exact violent-type and coordinate rules.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-004 — PASS

Do not change target definition silently.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-005 — PASS

Implement src/upgrade/data_sync.py with --start, --end, --offline, --dry-run.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-006 — PASS

Fetch bounded date windows, stable ID ordering, pagination, retries/backoff for 429/5xx, timeout and staging.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-007 — PASS

Validate response headers, unique IDs, dates, coordinates and expected row counts

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-008 — PASS

never interpret failed downloads as zero crimes.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-009 — PASS

Re-fetch overlapping recent weeks to handle revisions, deduplicate by ID, preserve snapshot hashes and fetched_at.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-010 — PASS

Only publish complete eligible weeks after a configurable reporting delay (start with 14 days as a conservative assumption, not a guarantee).

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-011 — PASS

Existing panel contains fixed-grid counts

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-012 — PASS

aggregate historical panel to citywide counts using same coverage and report excluded cells.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-013 — PASS

For new data use the same fixed cell universe and cleaning rules

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-014 — PASS

track out-of-grid counts separately.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-015 — PASS

If raw history unavailable, bootstrap from panel and append only nonoverlapping eligible weeks

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-016 — PASS

do not claim incident-level dedup across old aggregate history.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-017 — PASS

Revisions require rebuilding affected weeks from raw snapshots.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-018 — PASS

Do not modify splits.py or old panel.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-019 — PASS

Save weekly_counts.parquet with week_start,count,coverage_version,snapshot_id,available_at and manifest JSON.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-020 — PASS

Missing weeks remain missing, never silently zero-filled.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-021 — PASS

Offline mode uses committed panel and clearly labels cutoff.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-022 — PASS

UI: Overview freshness card, sync status, last observed week, last fetch and warning.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py ; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-023 — PASS

Test duplicates, empty/partial response, retry, missing week, idempotency, rollback.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-024 — PASS

Output: validated weekly series and freshness metadata.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-025 — PASS

Gate: old artifacts unchanged, dates contiguous or explicitly blocked.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Incremental data synchronization (2 hours) |
| Source / function | src/upgrade/data_sync.py / fetch_range; _clean_to_cells; synchronize; read_snapshot |
| Data/model | data/upgrade/weekly_counts.parquet; data_manifest.json; incident_ledger.parquet |
| UI | Overview / Data freshness |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-026 — NOT APPLICABLE

Concepts: supervised learning, direct forecasting, lag features, temporal splits, baselines.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / False |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | Explanatory concepts or illustrative example, not a prescribed runtime value. |

## D1-027 — PASS

Implement src/upgrade/forecast.py.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-028 — PASS

Aggregate panel by week

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-029 — PASS

build features count at origin, lag 1/4/12, rolling means/std 4/12, trend mean4-minus-mean12, target week sin/cos (ISO week), horizon h.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-030 — PASS

Sort and assert unique consecutive weeks.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-031 — PASS

For h=1..8 set target_count = count.shift(-h) on the citywide series

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-032 — PASS

do not shift across gaps.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-033 — PASS

Train a pooled direct LightGBM regressor with horizon as feature (efficient for four days)

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-034 — NOT APPLICABLE

optionally compare separate horizon models if enough samples.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / False |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | Optional alternative/source; default pooled model and allowed calendar fallback retained. |

## D1-035 — PASS

No cell-level forecasts are added.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-036 — PASS

Use existing chronological boundaries as starting points, but require target week within the same split and purge crossing origins

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-037 — PASS

fit only train, tune on validation, freeze test.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-038 — PASS

Rolling-origin test uses observations available at each origin

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-039 — PASS

report retrospective availability assumptions when snapshots unavailable.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-040 — PASS

Compare last observed count and seasonal naive (target week minus 52 weeks, only if observed).

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-041 — PASS

Suggested grid: num_leaves 7/15, learning_rate .03/.05, n_estimators 100/300, min_child_samples 15/30

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-042 — PASS

choose validation MAE, limit to 8 combinations, seed 42, n_jobs=4.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-043 — PASS

Clamp negative outputs to zero

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-044 — PASS

preserve floats for evaluation.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-045 — PASS

Save bundle with feature order, training cutoff and horizon support.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-046 — PASS

`python -m src.upgrade.forecast --train`

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-047 — PASS

`--evaluate`

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-048 — PASS

`--origin YYYY-MM-DD --horizon 4`.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-049 — PASS

UI in Overview expander: future date selector maps to Monday, shows issue date, origin, target range, horizon, count estimate, baseline and data age.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py ; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-050 — PASS

Reject dates beyond eight weeks or before origin

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-051 — PASS

never substitute stale forecast as current.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-052 — NOT APPLICABLE

Output example: origin Oct 26, h=7, target Dec 14, estimate 500 (illustrative only).

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / False |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | Explanatory concepts or illustrative example, not a prescribed runtime value. |

## D1-053 — PASS

Gate: changing future observations cannot alter features at origin

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-054 — PASS

no target leakage

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-055 — PASS

all horizons have independent test metrics.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Multi-horizon forecasting (3 hours) |
| Source / function | src/upgrade/forecast.py / _features; make_examples; train_and_evaluate; forecast_week; load_bundle |
| Data/model | weekly_direct_v3.joblib; weekly_direct_v3.manifest.json |
| UI | Overview / Citywide incident-volume forecast |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-056 — PASS

Reuse same regression model, not a redundant second point model.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Data/model | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI | Overview / Historical test performance by horizon |
| Automated | tests/test_upgrade_forecast.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-057 — PASS

Train quantile LightGBM models objective=quantile, alpha=.1 and .9, or use validation absolute residual quantiles per horizon as a simpler fallback.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Data/model | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI | Overview / Historical test performance by horizon |
| Automated | tests/test_upgrade_forecast.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-058 — PASS

For residual interval use finite-sample quantile, report empirical coverage and width

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Data/model | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI | Overview / Historical test performance by horizon |
| Automated | tests/test_upgrade_forecast.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-059 — PASS

do not promise nominal coverage under drift.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Data/model | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI | Overview / Historical test performance by horizon |
| Automated | tests/test_upgrade_forecast.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-060 — PASS

Sort crossing quantiles and clamp lower to zero.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Data/model | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI | Overview / Historical test performance by horizon |
| Automated | tests/test_upgrade_forecast.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-061 — PASS

Evaluate MAE=mean(abs(y-p)), RMSE=sqrt(mean((y-p)^2)), WAPE=sum(abs error)/sum(actual) if denominator positive, interval coverage and mean width.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Data/model | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI | Overview / Historical test performance by horizon |
| Automated | tests/test_upgrade_forecast.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-062 — PASS

Report per horizon n, date range, baseline skill=1-MAE_model/MAE_baseline if baseline MAE positive.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Data/model | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI | Overview / Historical test performance by horizon |
| Automated | tests/test_upgrade_forecast.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-063 — PASS

No percentage accuracy invented for regression.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Data/model | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI | Overview / Historical test performance by horizon |
| Automated | tests/test_upgrade_forecast.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-064 — PASS

Chart actual vs forecast with interval, separate historical and future series.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Data/model | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI | Overview / Historical test performance by horizon |
| Automated | tests/test_upgrade_forecast.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-065 — PASS

Save horizon_metrics.json and predictions_test.parquet with origin,target,horizon,actual,pred,lower,upper,model_version.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Data/model | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI | Overview / Historical test performance by horizon |
| Automated | tests/test_upgrade_forecast.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-066 — PASS

Gate: finite predictions, lower<=upper, no test tuning, metrics recomputable.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Data/model | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI | Overview / Historical test performance by horizon |
| Automated | tests/test_upgrade_forecast.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D1-067 — PASS

If time short ship point model + validation residual interval first.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 1 / True |
| Source specification | docs/CityMind_Implementation_Plan/01_Day1_Forecasting.md / Numerical forecasting and uncertainty (2 hours) |
| Source / function | src/upgrade/forecast.py; app.py / train_and_evaluate; _forecast_history_chart; _horizon_metrics_table |
| Data/model | horizon_metrics_v3.json; predictions_test_v3.parquet |
| UI | Overview / Historical test performance by horizon |
| Automated | tests/test_upgrade_forecast.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-001 — PASS

Implement src/upgrade/verification.py using sqlite3.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-002 — PASS

Table forecasts: id, issued_at_utc, origin_week, target_week, horizon, data_snapshot_id, model_version, point, lower, upper, mode (live/replay), UNIQUE(model_version,data_snapshot_id,origin_week,target_week,mode).

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-003 — PASS

Separate outcomes table keyed by target_week and snapshot_id with actual_count, available_at, completeness_status.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-004 — PASS

Separate evaluations table keyed by forecast_id and outcome snapshot, verified_at, absolute_error, squared_error, covered.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-005 — PASS

Use transactions and parameterized SQL

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-006 — PASS

no UPDATE of original predictions.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-007 — PASS

A forecast issued after target starts is replay, never live.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-008 — PASS

Verify only completed eligible weeks with matching coverage and target definition

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-009 — PASS

pending otherwise.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-010 — PASS

Revised data creates new outcome version

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-011 — PASS

retain previous evaluation.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-012 — PASS

Dashboard Model Evaluation tab: pending/verified/revised, filters by horizon/model/mode, MAE/RMSE/WAPE/coverage, sample size, export CSV.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py ; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-013 — PASS

Historical replay is separate from actual live performance.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-014 — PASS

Test duplicate save, restart persistence, future outcome rejected, revised outcome, exact known metric fixture.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-015 — PASS

Output: immutable prediction history and reproducible scores.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-016 — PASS

Gate: no live accuracy until real outcomes available.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Forecast ledger and verification (2.5 hours) |
| Source / function | src/upgrade/verification.py / save_forecast; verify_snapshot; records; latest_records; summarize; render |
| Data/model | data/upgrade/forecast_history.db |
| UI | Overview / Save forecast; Model Evaluation / Forecast history and verification |
| Automated | tests/test_upgrade_verification.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-017 — PASS

Existing classifier has predict_proba and saved validation/test predictions.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Data/model | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI | Model Evaluation / Classifier probability calibration |
| Automated | tests/test_upgrade_monitoring.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-018 — PASS

Inspect their columns before use

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Data/model | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI | Model Evaluation / Classifier probability calibration |
| Automated | tests/test_upgrade_monitoring.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-019 — PASS

obtain raw probabilities from existing model if necessary.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Data/model | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI | Model Evaluation / Classifier probability calibration |
| Automated | tests/test_upgrade_monitoring.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-020 — PASS

For historical research only, fit temperature scaling on validation logits log(clip(p,1e-12,1)), minimize multiclass log loss with scipy if available or bounded grid of T values .25..4

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Data/model | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI | Model Evaluation / Classifier probability calibration |
| Automated | tests/test_upgrade_monitoring.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-021 — PASS

softmax(logp/T).

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Data/model | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI | Model Evaluation / Classifier probability calibration |
| Automated | tests/test_upgrade_monitoring.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-022 — PASS

Never fit on test.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Data/model | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI | Model Evaluation / Classifier probability calibration |
| Automated | tests/test_upgrade_monitoring.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-023 — PASS

Compare raw vs calibrated on untouched test using multiclass Brier mean(sum((p-onehot)^2)), log loss, 10-bin top-label ECE and reliability chart with counts.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Data/model | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI | Model Evaluation / Classifier probability calibration |
| Automated | tests/test_upgrade_monitoring.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-024 — PASS

Calibration is not accuracy and does not guarantee future correctness.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Data/model | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI | Model Evaluation / Classifier probability calibration |
| Automated | tests/test_upgrade_monitoring.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-025 — PASS

Store calibrator separately

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Data/model | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI | Model Evaluation / Classifier probability calibration |
| Automated | tests/test_upgrade_monitoring.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-026 — PASS

do not feed calibrated outputs into patrol graph.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Data/model | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI | Model Evaluation / Classifier probability calibration |
| Automated | tests/test_upgrade_monitoring.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-027 — PASS

If existing model training provenance makes validation unsuitable for independent calibration, split validation chronologically into tuning/calibration subsets and disclose limitations.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Data/model | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI | Model Evaluation / Classifier probability calibration |
| Automated | tests/test_upgrade_monitoring.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | Original validation was reused for model selection. Corrected by calibrating on the excluded gap week after validation and before test; original classifier remains frozen. |

## D2-028 — PASS

UI Model Evaluation expander: before/after metrics, confidence bins, sample sizes.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Data/model | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI | Model Evaluation / Classifier probability calibration |
| Automated | tests/test_upgrade_monitoring.py ; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-029 — PASS

Test probabilities sum to 1, finite, class order Low/Medium/High, no mutation of original model.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Data/model | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI | Model Evaluation / Classifier probability calibration |
| Automated | tests/test_upgrade_monitoring.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-030 — PASS

Gate: report actual results even if calibration worsens.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Probability calibration (1.5 hours) |
| Source / function | src/upgrade/calibration.py / fit_temperature; transform; train; score; load; render |
| Data/model | temperature_scaler.joblib; calibration_metrics.json; calibrated_test_probabilities.parquet |
| UI | Model Evaluation / Classifier probability calibration |
| Automated | tests/test_upgrade_monitoring.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-031 — PASS

Implement src/upgrade/anomaly.py.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-032 — PASS

Use citywide weekly count, lagged rolling median, residual from expected count, rolling MAD, week-over-week change, optional category shares only if consistent historical data available.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-033 — PASS

Expected count uses prior weeks only

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-034 — PASS

current observation is allowed for retrospective detection, not forecasting.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-035 — PASS

Fit StandardScaler and IsolationForest(n_estimators=150, contamination=.03, random_state=42) on train only.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-036 — PASS

Tune alert threshold on validation with review capacity and sensitivity analysis

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-037 — PASS

contamination is an assumption, not known anomaly prevalence.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-038 — PASS

Compare robust z-score baseline

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-039 — PASS

handle MAD=0.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-040 — PASS

Score observed weeks, show unusual increases/decreases and data-quality review status.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-041 — PASS

No neighborhood/person alerts or deployment recommendations.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-042 — PASS

Save anomaly_detector.joblib, scores.parquet and metadata.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-043 — PASS

UI Overview expander: count chart, expected band, anomaly markers, review note.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py ; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-044 — UNVERIFIED

Evaluate alert rate, stability, known data outage checks and synthetic perturbation sensitivity separately from real performance

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | No labeled genuine outage catalog exists. Missing-week rejection and separate synthetic zero/spike tests executed. |

## D2-045 — PASS

no invented ground-truth accuracy.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-046 — PASS

Test constant series, missing data, injected spike, deterministic seed.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-047 — PASS

Gate: alerts explicitly not evidence of crime or causality.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Anomaly detection (2 hours) |
| Source / function | src/upgrade/anomaly.py / features; train; infer; current_scores; render |
| Data/model | anomaly_detector.joblib; anomaly_evaluation.json; anomaly_scores.parquet |
| UI | Overview / Observed incident anomalies |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-048 — PASS

Implement src/upgrade/drift.py.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-049 — PASS

Compare recent eligible observed feature windows (e.g. 12 weeks) to training reference, stratify by horizon where relevant.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-050 — PASS

PSI with training quantile bins, merge duplicate edges, epsilon smoothing

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-051 — PASS

KS statistic for continuous features (p-values exploratory due to temporal dependence).

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-052 — PASS

Show sample sizes and seasonality caveat.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-053 — PASS

Performance drift: rolling MAE and interval coverage from verified forecasts, compare baseline and validation reference.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-054 — PASS

Example review thresholds PSI .2 or MAE 25% above reference for two windows

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-055 — PASS

configurable heuristics, not validated thresholds.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-056 — PASS

Insufficient observations -> unavailable.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-057 — PASS

No automatic replacement

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-058 — PASS

train candidate offline, compare on later untouched evaluation, save champion/challenger manifest and human approval.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-059 — PASS

UI Model Evaluation health tab with freshness, drift status, chart, review recommendation.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py ; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-060 — PASS

Tests identical distributions, shifted fixture, empty windows, no live metrics.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-061 — PASS

Output drift_metrics.json.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D2-062 — PASS

Gate: no retraining on test labels then claiming original test performance.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 2 / True |
| Source specification | docs/CityMind_Implementation_Plan/02_Day2_Verification.md / Model drift (2 hours) |
| Source / function | src/upgrade/drift.py / distribution; performance; calculate; save_report; render |
| Data/model | drift_metrics.json; drift_history/; champion_challenger.json |
| UI | Model Evaluation / Model health and drift |
| Automated | tests/test_upgrade_monitoring.py; tests/test_upgrade_integration.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-001 — PASS

Implement src/upgrade/context.py.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-002 — PASS

Calendar: deterministic target-week month, season, federal holiday count using documented US holiday rules (https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/).

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-003 — PASS

Weather: NOAA https://www.ncei.noaa.gov/ historical Chicago station daily temperature/precipitation

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | NOAA unavailable; explicitly permitted calendar-only fallback executed. No weather performance claimed. |

## D3-004 — PASS

record station, units, missingness and download date.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-005 — PASS

Use only lagged observed weather unless archived as-issued forecasts available

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-006 — PASS

never use actual future weather in backtests.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-007 — NOT APPLICABLE

Chicago 311 https://data.cityofchicago.org/ and community program data https://www.chipublicsafety.org/ are optional descriptive citywide indicators

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / False |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | Optional alternative/source; default pooled model and allowed calendar fallback retained. |

## D3-008 — PASS

inspect schema, license and coverage first, avoid personal addresses and demographic proxies.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-009 — PASS

Aggregate weekly, retain available_at, join as-of origin, no forward fill across long gaps.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-010 — PASS

Save context_weekly.parquet, sources.json.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-011 — PASS

Compare identical splits and model settings with/without calendar and lagged weather, report MAE change per horizon and missing coverage.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | NOAA unavailable; explicitly permitted calendar-only fallback executed. No weather performance claimed. |

## D3-012 — PASS

Do not add unverified context to production model.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-013 — PASS

UI Overview context expander with source, time range, missingness and comparison.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py ; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-014 — PASS

Test date alignment, units, missing values, future availability.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-015 — PASS

Fallback: calendar only, mark other sources unavailable, do not fabricate records.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Contextual data (3 hours) |
| Source / function | src/upgrade/context.py / calendar_features; import_noaa; aggregate_weather; weather_at_origin; prepare; experiment; render |
| Data/model | context_weekly.parquet; sources.json; context_ablation.json; context_predictions.parquet |
| UI | Overview / Contextual Data Analysis; Model Evaluation / Contextual model comparison |
| Automated | tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-016 — PASS

Implement src/upgrade/assistant.py, no external API needed.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-017 — PASS

Intents: model_metrics, forecast_summary, data_freshness, anomaly_summary, methodology, limitations, help.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-018 — PASS

Create 15–25 varied original utterances per intent in data/upgrade/intents.csv (synthetic language examples, not crime training data).

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-019 — PASS

Group paraphrase families before train/test split to avoid duplicates

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-020 — PASS

use Pipeline(TfidfVectorizer(ngram_range=(1,2), lowercase=True), LogisticRegression(max_iter=1000, random_state=42)).

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-021 — PASS

Evaluate held-out macro F1, confusion matrix and out-of-scope rejection

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-022 — PASS

tune confidence threshold on validation, e.g. .55 initially.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-023 — NOT APPLICABLE

Alternative TF-IDF cosine retrieval fallback.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / False |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | Optional alternative; required TF-IDF + Logistic Regression implemented. |

## D3-024 — PASS

Intent routes to read-only allowlisted functions that retrieve actual saved metrics, latest snapshot and aggregate forecasts

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-025 — PASS

no generated SQL, no fabricated answers, no person/location targeting.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-026 — PASS

Return answer, source artifact, data date, confidence, intent

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-027 — PASS

unknown requests abstain.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-028 — PASS

UI existing How It Works expander or Overview chat panel using st.chat_input/chat_message, preserve theme

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py ; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-029 — PASS

session history only.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-030 — PASS

Example: “How accurate is the model?” -> saved 65.28% historical classifier accuracy with scope

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-031 — PASS

“What about next month?” -> available aggregate forecast or unavailable.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-032 — PASS

Test unsupported queries, prompt injection strings, missing artifacts, correct metric lookup.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-033 — PASS

Save intent model and evaluation report.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-034 — PASS

Gate: every numeric response traceable to artifact.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / NLP analytics assistant (2.5 hours) |
| Source / function | src/upgrade/assistant.py; src/upgrade/intent_examples.py / prepare_dataset; train; classify; retrieve; respond; render |
| Data/model | intents.csv; intent_model.joblib; intent_evaluation.json |
| UI | How It Works / AI Analytics Assistant; Model Evaluation / NLP intent evaluation |
| Automated | tests/test_upgrade_assistant.py; tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-035 — PASS

Implement src/upgrade/resource_sim.py as independent classroom CSP

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-036 — PASS

do not alter src/patrol.py or route police using forecasts.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-037 — PASS

Use fictional citywide service categories outreach, emergency readiness, infrastructure support.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-038 — PASS

Variables integer units per category

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-039 — PASS

constraints sum <= budget, min/max coverage, workload limits

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-040 — PASS

optional user-selected hypothetical priorities.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-041 — PASS

Objective maximize sum of diminishing-return utility weights minus imbalance penalty

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-042 — PASS

weights are illustrative, not estimated crime prevention effects.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-043 — PASS

Implement exhaustive bounded enumeration for 3 categories or backtracking with pruning (remaining budget and minimum feasibility)

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-044 — PASS

compare against equal allocation.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-045 — PASS

Return feasible, allocation, objective, constraint violations, explored/pruned nodes, runtime.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-046 — PASS

No feasible solution -> explain conflicting bounds, do not silently relax.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-047 — PASS

UI Simulation tab: budget, minimums, priorities, comparison bar chart and constraints table.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py ; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-048 — NOT APPLICABLE

Example budget 100, minima 20/20/20, result 40/30/30 illustrative.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / False |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | Explanatory concepts or illustrative example, not a prescribed runtime value. |

## D3-049 — PASS

Test zero budget, impossible minima, deterministic ties, optimality against brute force small fixture, no coupling to real crime predictions.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## D3-050 — PASS

Gate: clearly labeled simulation, no claims of crimes prevented.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 3 / True |
| Source specification | docs/CityMind_Implementation_Plan/03_Day3_Advanced_Features.md / Community resource simulation (2.5 hours) |
| Source / function | src/upgrade/resource_sim.py / solve; objective; render |
| Data/model | Fictional user parameters; no crime/model dependency |
| UI | Simulation / Community Resource Simulation |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser/manual screenshot claim. AppTest and saved-artifact checks used. |
| Integration | connected; executed offline artifacts / runtime functions |
| Remaining limitation | None in this clause |

## INT-A — PASS

Validated sync advances snapshot, freshness, features, origin, supported dates and chart.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Integration / True |
| Source specification | User audit request / Integration Test A |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Data/model | Temporary isolated snapshots/DB; real trained model artifacts |
| UI | Overview / Model Evaluation / How It Works / Simulation |
| Automated | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser claim; AppTest and process/database reopen checks. |
| Integration | connected |
| Remaining limitation | None in this clause |

## INT-B — PASS

Actual model inference is saved with matching version/snapshot and no rerun duplicates.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Integration / True |
| Source specification | User audit request / Integration Test B |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Data/model | Temporary isolated snapshots/DB; real trained model artifacts |
| UI | Overview / Model Evaluation / How It Works / Simulation |
| Automated | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser claim; AppTest and process/database reopen checks. |
| Integration | connected |
| Remaining limitation | None in this clause |

## INT-C — PASS

Pending forecast acquires only completed matching outcomes; errors/revisions preserve issued prediction.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Integration / True |
| Source specification | User audit request / Integration Test C |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Data/model | Temporary isolated snapshots/DB; real trained model artifacts |
| UI | Overview / Model Evaluation / How It Works / Simulation |
| Automated | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser claim; AppTest and process/database reopen checks. |
| Integration | connected |
| Remaining limitation | None in this clause |

## INT-D — PASS

Updated eligible observations feed compatible anomaly/drift pipelines; insufficient live outcomes abstain.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Integration / True |
| Source specification | User audit request / Integration Test D |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Data/model | Temporary isolated snapshots/DB; real trained model artifacts |
| UI | Overview / Model Evaluation / How It Works / Simulation |
| Automated | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser claim; AppTest and process/database reopen checks. |
| Integration | connected |
| Remaining limitation | None in this clause |

## INT-E — PASS

Contextual joins and comparisons use identical chronological origins/targets; production preserved.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Integration / True |
| Source specification | User audit request / Integration Test E |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Data/model | Temporary isolated snapshots/DB; real trained model artifacts |
| UI | Overview / Model Evaluation / How It Works / Simulation |
| Automated | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser claim; AppTest and process/database reopen checks. |
| Integration | connected |
| Remaining limitation | None in this clause |

## INT-F — PASS

Assistant reads actual metrics, current forecast/freshness, anomaly/drift/context and ledger summaries.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Integration / True |
| Source specification | User audit request / Integration Test F |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Data/model | Temporary isolated snapshots/DB; real trained model artifacts |
| UI | Overview / Model Evaluation / How It Works / Simulation |
| Automated | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser claim; AppTest and process/database reopen checks. |
| Integration | connected |
| Remaining limitation | None in this clause |

## INT-G — PASS

Fictional CSP executes independently of network, observations or forecast models.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Integration / True |
| Source specification | User audit request / Integration Test G |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Data/model | Temporary isolated snapshots/DB; real trained model artifacts |
| UI | Overview / Model Evaluation / How It Works / Simulation |
| Automated | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser claim; AppTest and process/database reopen checks. |
| Integration | connected |
| Remaining limitation | None in this clause |

## INT-H — PASS

Fresh process loads artifacts; reopened SQLite retains immutable predictions and outcomes; no runtime fits.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Integration / True |
| Source specification | User audit request / Integration Test H |
| Source / function | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py / test_sync_forecast_ledger_verification_monitoring_restart; related tests |
| Data/model | Temporary isolated snapshots/DB; real trained model artifacts |
| UI | Overview / Model Evaluation / How It Works / Simulation |
| Automated | tests/test_upgrade_integration.py; tests/test_upgrade_monitoring.py; tests/test_upgrade_context.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | No browser claim; AppTest and process/database reopen checks. |
| Integration | connected |
| Remaining limitation | None in this clause |

## SH-01 — PASS

Seven pages, theme, original historical graph/classifier artifacts preserved.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Shared / True |
| Source specification | docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | app.py; src/ui.py; models/lgbm.joblib / Shared contracts |
| Data/model | See source/model inventory |
| UI | Existing seven pages |
| Automated | tests/test_upgrade_phase3_ui.py; original pytest tests |
| Manual/browser | Browser not performed |
| Integration | Verified where PASS |
| Remaining limitation | None in this clause |

## SH-02 — PASS

New aggregate research forecasts do not drive original patrol risk or fictional CSP.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Shared / True |
| Source specification | docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | app.py; src/upgrade/resource_sim.py / Shared contracts |
| Data/model | See source/model inventory |
| UI | Existing seven pages |
| Automated | tests/test_upgrade_resource_sim.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | Browser not performed |
| Integration | Verified where PASS |
| Remaining limitation | None in this clause |

## SH-03 — PASS

Isolate upgrades and SQLite from original data and artifacts.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Shared / True |
| Source specification | docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | src/upgrade/; data/upgrade/; models/upgrade/; reports/upgrade/ / Shared contracts |
| Data/model | See source/model inventory |
| UI | Existing seven pages |
| Automated | tests/test_upgrade_integration.py |
| Manual/browser | Browser not performed |
| Integration | Verified where PASS |
| Remaining limitation | None in this clause |

## SH-04 — PASS

Seed 42, ordered features and versioned manifests with source dates/hashes/parameters.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Shared / True |
| Source specification | docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | models/upgrade/*.manifest.json / Shared contracts |
| Data/model | See source/model inventory |
| UI | Existing seven pages |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_monitoring.py |
| Manual/browser | Browser not performed |
| Integration | Verified where PASS |
| Remaining limitation | None in this clause |

## SH-05 — PASS

Chicago local dates, Monday origins/targets and actual UTC issue time remain separate.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Shared / True |
| Source specification | docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | src/upgrade/forecast.py; src/upgrade/verification.py / Shared contracts |
| Data/model | See source/model inventory |
| UI | Existing seven pages |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_verification.py |
| Manual/browser | Browser not performed |
| Integration | Verified where PASS |
| Remaining limitation | None in this clause |

## SH-06 — PASS

Availability cutoff separate from event date; no future observations in training inputs.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Shared / True |
| Source specification | docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | src/upgrade/data_sync.py; forecast.py; context.py / Shared contracts |
| Data/model | See source/model inventory |
| UI | Existing seven pages |
| Automated | tests/test_upgrade_forecast.py; tests/test_upgrade_context.py |
| Manual/browser | Browser not performed |
| Integration | Verified where PASS |
| Remaining limitation | None in this clause |

## SH-07 — PASS

No network or model training on Streamlit reruns; saved artifacts cached by revision.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Shared / True |
| Source specification | docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | app.py; src/forecast.py; src/planning_tools.py / Shared contracts |
| Data/model | See source/model inventory |
| UI | Existing seven pages |
| Automated | tests/test_upgrade_integration.py; tests/test_upgrade_phase3_ui.py |
| Manual/browser | Browser not performed |
| Integration | Verified where PASS |
| Remaining limitation | None in this clause |

## SH-08 — PASS

Optional feature flags and graceful unavailable states for additions.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Shared / True |
| Source specification | docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | src/upgrade/__init__.py; module render functions / Shared contracts |
| Data/model | See source/model inventory |
| UI | Existing seven pages |
| Automated | tests/test_upgrade_phase3_ui.py; tests/test_upgrade_assistant.py |
| Manual/browser | Browser not performed |
| Integration | Verified where PASS |
| Remaining limitation | None in this clause |

## SH-09 — PASS

Linux environment and baseline tests recorded; CLI entrypoints available.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Shared / True |
| Source specification | docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | .venv; requirements.txt; src/upgrade/* / Shared contracts |
| Data/model | See source/model inventory |
| UI | Existing seven pages |
| Automated | Baseline139 tests; final suite; executed module training commands |
| Manual/browser | Browser not performed |
| Integration | Verified where PASS |
| Remaining limitation | None in this clause |

## SH-10 — NOT APPLICABLE

Restore backup into separate directory before new development.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Shared / False |
| Source specification | docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | Existing user working tree / Shared contracts |
| Data/model | See source/model inventory |
| UI | Existing seven pages |
| Automated | Not run |
| Manual/browser | Browser not performed |
| Integration | Verified where PASS |
| Remaining limitation | Already operating on the user’s live project with working Linux environment; restore would discard current implementations. |

## SH-11 — NOT APPLICABLE

Create feature branch and commit after every gate.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Shared / False |
| Source specification | docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | Git working tree / Shared contracts |
| Data/model | See source/model inventory |
| UI | Existing seven pages |
| Automated | Working tree inspected; no broad commit created |
| Manual/browser | Browser not performed |
| Integration | Verified where PASS |
| Remaining limitation | Current audit preserves extensive uncommitted user work; no automatic commit of unrelated changes. |

## SH-12 — PASS

Baseline browser screenshots and manual layout inspection.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Shared / False |
| Source specification | docs/CityMind_Implementation_Plan/00_Master_Implementation.md / Setup and shared contracts |
| Source / function | reports/screenshots/ / Shared contracts |
| Data/model | See source/model inventory |
| UI | Existing seven pages |
| Automated | Existing screenshots are pre-audit; AppTest substituted |
| Manual/browser | Browser not performed |
| Integration | Verified where PASS |
| Remaining limitation | Day4 now supplies actual Chromium desktop/mobile screenshots and selected visual inspection; see docs/evidence/. |

## D4-001 — PASS

Implement src/upgrade/report_generator.py.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Automated reports (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-002 — PASS

Use ReportLab (add compatible dependency) or HTML/Markdown export fallback.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Automated reports (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-003 — PASS

Generate report from saved artifacts only: scope, issue date, data cutoff, target horizon, aggregate count and interval, baseline comparison, historical metrics, live verification status, anomalies, drift, contextual data availability, limitations and model version.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Automated reports (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-004 — PASS

Include sample sizes, units and source links.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Automated reports (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-005 — PASS

No personal data or operational targeting.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Automated reports (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-006 — PASS

PDF bytes via BytesIO and st.download_button

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Automated reports (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-007 — PASS

also CSV/JSON exports.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Automated reports (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-008 — PASS

Missing fields display unavailable

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Automated reports (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-009 — PASS

never invent numbers.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Automated reports (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-010 — PASS

Test empty ledger, unicode, long tables, PDF opens, values match JSON.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Automated reports (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-011 — PASS

Output reports/upgrade/weekly_report.pdf on CLI or in-memory download.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Automated reports (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-012 — PASS

Keep app.py PAGES and NAV_ICONS unchanged.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-013 — PASS

Add expanders/tabs inside Overview (freshness, future aggregate forecasts, anomaly/context), Model Evaluation (horizon metrics, calibration, verification, drift), Simulation (community CSP), How It Works (assistant, methodology).

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-014 — PASS

Existing Risk Map, Predict a Cell, Patrol Allocation and original historical selector unchanged.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-015 — PASS

Reuse src/ui.py components and CSS

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-016 — PASS

do not feed new forecast into cg.set_risk or recompute existing graph costs.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-017 — PASS

Separate new state keys upgrade_*

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-018 — PASS

cache immutable artifact reads with revision hash, invalidate after successful sync

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-019 — PASS

no model training or API calls on rerun.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-020 — PASS

Use explicit CLI refresh or user-triggered controlled job with status

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-021 — PASS

no silent failures.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-022 — PASS

Add availability checks and clear messages when model/data missing.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-023 — PASS

Verify original pages still work.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-024 — PASS

Add feature flags for unfinished modules

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-025 — PASS

hide or label unavailable, never simulate real results.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-026 — PASS

Use same visual theme and existing fonts

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-027 — PASS

chart labels and legends accessible, mobile width tested.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Integrate without redesign (2 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-028 — PASS

Run original pytest suite and checks/check_phase*.py where prerequisites available

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-029 — PASS

record baseline failures separately.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-030 — PASS

New tests: data schema/duplicates/retry

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-031 — PASS

temporal leakage via prefix invariance

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-032 — PASS

horizon alignment and split purge

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-033 — PASS

deterministic predictions

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-034 — PASS

baseline metrics

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-035 — PASS

interval coverage

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-036 — PASS

SQLite immutable records and revision

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-037 — PASS

calibration class order

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-038 — PASS

anomaly and drift fixtures

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-039 — PASS

context as-of join

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-040 — PASS

NLP abstention

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-041 — PASS

CSP feasibility

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-042 — PASS

report consistency

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-043 — PASS

Streamlit AppTest navigation and no-network offline smoke.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-044 — PASS

Run `python -m pytest -q` and save output

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-045 — PASS

`streamlit run app.py`.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-046 — PASS

Test clean install, offline demo, corrupt/missing artifact, stale data, unsupported dates, empty ledger, invalid inputs.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-047 — PASS

Measure training runtime and inference latency on actual machine

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | Inference/startup/report timings measured; historical training timing logs are unavailable. Valid models were not retrained solely for timing. |

## D4-048 — PASS

do not invent targets achieved.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-049 — PASS

Produce README upgrade commands, artifact manifest, screenshots, metrics table, known issues, model card and data card.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-050 — PASS

Keep secrets and raw personal data out of ZIP

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-051 — PASS

include source, dependencies, processed artifacts needed for offline demo, models and reports

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-052 — PASS

exclude .venv, caches and nested ZIPs

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-053 — PASS

verify archive listing and unzip -t.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-054 — PASS

Do not exclude .git until working tree verified.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Testing and delivery (3 hours) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-055 — PASS

Show original UI first

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Demo and viva (1 hour) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-056 — PASS

explain one-week classifier and saved 65.28% accuracy

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Demo and viva (1 hour) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-057 — PASS

show new citywide date selector, horizon-specific MAE and interval, ledger pending status, historical replay verification, anomaly review, drift, NLP grounded response, CSP constraints and PDF export.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Demo and viva (1 hour) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-058 — PASS

Explain classification vs regression, supervised vs unsupervised, direct horizons vs recursive, leakage, calibration vs confidence, why future accuracy is unknown until observed, why recorded crime is not all crime and why simulation is not evidence of prevention.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Demo and viva (1 hour) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-059 — PASS

Prepare offline screenshots if portal fails.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Demo and viva (1 hour) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-060 — PASS

Final gate: every feature has a working demo or explicit unavailable status, no unsupported accuracy claims, no UI regression, all artifacts versioned.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Demo and viva (1 hour) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-061 — NOT APPLICABLE

If time runs out prioritize forecasting, verification, anomaly and report

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / False |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Demo and viva (1 hour) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | Optional priority guidance; no invented replacement for required features. |

## D4-062 — PASS

defer external data, calibration refinement and NLP polish rather than fake results.

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | 4 / True |
| Source specification | docs/CityMind_Implementation_Plan/04_Day4_Integration.md / Demo and viva (1 hour) |
| Source / function | src/upgrade/report_generator.py; app.py; docs/; tests/test_upgrade_reports.py / capture; pdf_bytes; csv_exports; json_bytes; render; main |
| Data/model | weekly_report.pdf/.json/*csv; artifact_manifest.json; docs/evidence/; submission ZIP |
| UI | Overview / Reports & Downloads; existing seven pages |
| Automated | tests/test_upgrade_reports.py; full pytest log; clean verification; browser_results.json; original phase check logs |
| Manual/browser | Real Playwright screenshots and downloads; selected report/mobile/PDF screenshots visually inspected. Not a claim of exhaustive human interaction. |
| Integration | Captured snapshot to exports and UI; offline clean installation |
| Remaining limitation | None in this clause |

## D4-REPORT-A — PASS

Identification

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Supplemental / True |
| Source specification | User Day4 request / Section4.2 |
| Source / function | src/upgrade/report_generator.py / capture; pdf_bytes |
| Data/model | weekly_report.pdf/.json |
| UI | Overview / Reports & Downloads |
| Automated | tests/test_upgrade_reports.py; browser downloads; PDF parser |
| Manual/browser | Generated PDF first-page image; remaining pages structurally parsed |
| Integration | Same captured data for all formats |
| Remaining limitation | None in this clause |

## D4-REPORT-B — PASS

Executive summary

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Supplemental / True |
| Source specification | User Day4 request / Section4.2 |
| Source / function | src/upgrade/report_generator.py / capture; pdf_bytes |
| Data/model | weekly_report.pdf/.json |
| UI | Overview / Reports & Downloads |
| Automated | tests/test_upgrade_reports.py; browser downloads; PDF parser |
| Manual/browser | Generated PDF first-page image; remaining pages structurally parsed |
| Integration | Same captured data for all formats |
| Remaining limitation | None in this clause |

## D4-REPORT-C — PASS

Dataset provenance

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Supplemental / True |
| Source specification | User Day4 request / Section4.2 |
| Source / function | src/upgrade/report_generator.py / capture; pdf_bytes |
| Data/model | weekly_report.pdf/.json |
| UI | Overview / Reports & Downloads |
| Automated | tests/test_upgrade_reports.py; browser downloads; PDF parser |
| Manual/browser | Generated PDF first-page image; remaining pages structurally parsed |
| Integration | Same captured data for all formats |
| Remaining limitation | None in this clause |

## D4-REPORT-D — PASS

Future forecasting

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Supplemental / True |
| Source specification | User Day4 request / Section4.2 |
| Source / function | src/upgrade/report_generator.py / capture; pdf_bytes |
| Data/model | weekly_report.pdf/.json |
| UI | Overview / Reports & Downloads |
| Automated | tests/test_upgrade_reports.py; browser downloads; PDF parser |
| Manual/browser | Generated PDF first-page image; remaining pages structurally parsed |
| Integration | Same captured data for all formats |
| Remaining limitation | None in this clause |

## D4-REPORT-E — PASS

Historical evaluation

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Supplemental / True |
| Source specification | User Day4 request / Section4.2 |
| Source / function | src/upgrade/report_generator.py / capture; pdf_bytes |
| Data/model | weekly_report.pdf/.json |
| UI | Overview / Reports & Downloads |
| Automated | tests/test_upgrade_reports.py; browser downloads; PDF parser |
| Manual/browser | Generated PDF first-page image; remaining pages structurally parsed |
| Integration | Same captured data for all formats |
| Remaining limitation | None in this clause |

## D4-REPORT-F — PASS

Live/replay verification

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Supplemental / True |
| Source specification | User Day4 request / Section4.2 |
| Source / function | src/upgrade/report_generator.py / capture; pdf_bytes |
| Data/model | weekly_report.pdf/.json |
| UI | Overview / Reports & Downloads |
| Automated | tests/test_upgrade_reports.py; browser downloads; PDF parser |
| Manual/browser | Generated PDF first-page image; remaining pages structurally parsed |
| Integration | Same captured data for all formats |
| Remaining limitation | None in this clause |

## D4-REPORT-G — PASS

Classification calibration

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Supplemental / True |
| Source specification | User Day4 request / Section4.2 |
| Source / function | src/upgrade/report_generator.py / capture; pdf_bytes |
| Data/model | weekly_report.pdf/.json |
| UI | Overview / Reports & Downloads |
| Automated | tests/test_upgrade_reports.py; browser downloads; PDF parser |
| Manual/browser | Generated PDF first-page image; remaining pages structurally parsed |
| Integration | Same captured data for all formats |
| Remaining limitation | None in this clause |

## D4-REPORT-H — PASS

Observed anomalies

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Supplemental / True |
| Source specification | User Day4 request / Section4.2 |
| Source / function | src/upgrade/report_generator.py / capture; pdf_bytes |
| Data/model | weekly_report.pdf/.json |
| UI | Overview / Reports & Downloads |
| Automated | tests/test_upgrade_reports.py; browser downloads; PDF parser |
| Manual/browser | Generated PDF first-page image; remaining pages structurally parsed |
| Integration | Same captured data for all formats |
| Remaining limitation | None in this clause |

## D4-REPORT-I — PASS

Drift

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Supplemental / True |
| Source specification | User Day4 request / Section4.2 |
| Source / function | src/upgrade/report_generator.py / capture; pdf_bytes |
| Data/model | weekly_report.pdf/.json |
| UI | Overview / Reports & Downloads |
| Automated | tests/test_upgrade_reports.py; browser downloads; PDF parser |
| Manual/browser | Generated PDF first-page image; remaining pages structurally parsed |
| Integration | Same captured data for all formats |
| Remaining limitation | None in this clause |

## D4-REPORT-J — PASS

Context/ablation

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Supplemental / True |
| Source specification | User Day4 request / Section4.2 |
| Source / function | src/upgrade/report_generator.py / capture; pdf_bytes |
| Data/model | weekly_report.pdf/.json |
| UI | Overview / Reports & Downloads |
| Automated | tests/test_upgrade_reports.py; browser downloads; PDF parser |
| Manual/browser | Generated PDF first-page image; remaining pages structurally parsed |
| Integration | Same captured data for all formats |
| Remaining limitation | None in this clause |

## D4-REPORT-K — PASS

Limitations

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Supplemental / True |
| Source specification | User Day4 request / Section4.2 |
| Source / function | src/upgrade/report_generator.py / capture; pdf_bytes |
| Data/model | weekly_report.pdf/.json |
| UI | Overview / Reports & Downloads |
| Automated | tests/test_upgrade_reports.py; browser downloads; PDF parser |
| Manual/browser | Generated PDF first-page image; remaining pages structurally parsed |
| Integration | Same captured data for all formats |
| Remaining limitation | None in this clause |

## D4-REPORT-L — PASS

References

| Attribute | Evidence |
| --- | --- |
| Phase / mandatory | Supplemental / True |
| Source specification | User Day4 request / Section4.2 |
| Source / function | src/upgrade/report_generator.py / capture; pdf_bytes |
| Data/model | weekly_report.pdf/.json |
| UI | Overview / Reports & Downloads |
| Automated | tests/test_upgrade_reports.py; browser downloads; PDF parser |
| Manual/browser | Generated PDF first-page image; remaining pages structurally parsed |
| Integration | Same captured data for all formats |
| Remaining limitation | None in this clause |


## Timing requirement interpretation

User Day4 Section12 says to use trustworthy existing training logs **or report runtime as unavailable**, and not retrain valid models merely to obtain a runtime. Therefore D4-047 passes through this explicitly permitted reporting route. It does not claim training duration was measured. Current inference/startup/CSP/report durations are genuine measurements.
