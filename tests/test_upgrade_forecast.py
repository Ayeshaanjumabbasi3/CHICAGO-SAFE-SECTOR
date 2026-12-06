import json

import numpy as np
import pandas as pd
import pytest

from src.upgrade.forecast import (
    FEATURES, METRICS_PATH, TEST_PREDICTIONS_PATH, _features, forecast_for_date, forecast_week, freshness_summary,
    forecast_window, latest_eligible_week, load_bundle, make_examples, week_start_for, weekly_series,
)
from src.upgrade.data_sync import _clean_to_cells, _request, fetch_range, synchronize
from src.upgrade import data_sync
from app import _forecast_history_chart, _horizon_metrics_table, _volume_forecast_bounds
from src import forecast as legacy_volume_forecast


@pytest.fixture(autouse=True)
def isolate_sync_status_file(tmp_path, monkeypatch):
    """Never let synthetic sync fixtures mutate the application's live status."""
    monkeypatch.setattr(data_sync, "STATUS", tmp_path / "sync_status.json")


def series_fixture(n=110):
    index = pd.date_range("2024-01-01", periods=n, freq="W-MON")
    values = 100 + 10 * np.sin(np.arange(n) * 2 * np.pi / 52.18) + np.arange(n) * .2
    return pd.Series(values, index=index, name="count")


def test_weekly_series_aggregates_fixed_grid_and_rejects_gaps():
    panel = pd.DataFrame({
        "cell": ["a", "b", "a", "b"],
        "week_start": pd.to_datetime(["2024-01-01", "2024-01-01", "2024-01-08", "2024-01-08"]),
        "count": [2, 4, 3, 5],
    })
    assert weekly_series(panel).tolist() == [6.0, 8.0]
    three_weeks = pd.concat([panel, pd.DataFrame({
        "cell": ["a", "b"], "week_start": pd.to_datetime(["2024-01-22", "2024-01-22"]),
        "count": [1, 1],
    })], ignore_index=True)
    gap = three_weeks[three_weeks.week_start.ne(pd.Timestamp("2024-01-08"))]
    with pytest.raises(ValueError, match="gaps"):
        weekly_series(gap)


def test_origin_features_ignore_all_future_values():
    original = series_fixture(80)
    extended = pd.concat([original, pd.Series([99999, 1], index=pd.date_range(
        original.index[-1] + pd.offsets.Week(1), periods=2, freq="W-MON"))])
    before = _features(original, 70, 4)
    after = _features(extended, 70, 4)
    assert before == after
    assert list(before) == FEATURES
    history = original.iloc[:71].to_numpy()
    assert before["origin_count"] == history[-1]
    assert before["lag_1"] == history[-2]
    assert before["lag_4"] == history[-5]
    assert before["lag_12"] == history[-13]


def test_direct_target_alignment_and_no_split_crossing():
    series = series_fixture()
    start, stop = 65, 75
    frame = make_examples(series, 0, len(series), start, stop)
    assert not frame.empty
    for row in frame.itertuples():
        assert row.target == row.origin + row.horizon
        assert start <= row.target < stop
        assert row.target_count == series.iloc[row.target]


def test_selected_date_maps_to_monday_of_same_week():
    assert week_start_for("2026-12-07").date().isoformat() == "2026-12-07"
    assert week_start_for("2026-12-13").date().isoformat() == "2026-12-07"


def test_existing_forecast_filter_bounds_use_chicago_date_and_full_periods():
    bounds = _volume_forecast_bounds("2026-11-01", "2026-12-03")
    assert bounds["daily_start"].date().isoformat() == "2026-12-04"
    assert bounds["daily_end"].date().isoformat() == "2027-11-01"
    assert bounds["weekly_start"].date().isoformat() == "2026-12-07"
    assert bounds["weekly_end"].date().isoformat() == "2027-10-31"
    assert bounds["monthly_start"].date().isoformat() == "2027-01-01"
    assert bounds["monthly_end"].date().isoformat() == "2027-10-01"
    assert bounds["custom_start"] == bounds["daily_start"]
    assert bounds["custom_end"] == bounds["daily_end"]


def test_daily_forecast_history_refreshes_from_synced_incident_ledger(tmp_path, monkeypatch):
    ledger = tmp_path / "incident_ledger.parquet"
    pd.DataFrame({"id": [1, 2, 3],
                  "date": pd.to_datetime(["2026-11-01", "2026-11-01", "2026-11-03"])}).to_parquet(ledger)
    monkeypatch.setattr(legacy_volume_forecast, "INCIDENT_LEDGER", ledger)
    legacy_volume_forecast.historical_series.cache_clear()
    try:
        daily = legacy_volume_forecast.historical_series()
        assert daily.index[-1] == pd.Timestamp("2026-11-03")
        assert daily.tolist() == [2.0, 0.0, 1.0]
    finally:
        legacy_volume_forecast.historical_series.cache_clear()


def test_existing_daily_weekly_monthly_and_custom_backends_forecast_without_future_actuals(monkeypatch):
    index = pd.date_range(end="2026-11-01", periods=500, freq="D")
    history = pd.Series(20 + 3 * np.sin(np.arange(500) * 2 * np.pi / 7) + np.arange(500) * .01, index=index)

    class Model:
        def predict(self, rows):
            return np.full(len(rows), 25.0)

    model = Model()
    observed_weekly = history.resample("W-MON", closed="left", label="left").sum()
    monkeypatch.setattr(legacy_volume_forecast, "historical_series", lambda: history)
    monkeypatch.setattr(legacy_volume_forecast, "_daily_model", lambda: (model, 12.0, .5))
    monkeypatch.setattr(legacy_volume_forecast, "_weekly_model", lambda: (observed_weekly, (model, 20.0, .5)))

    daily = legacy_volume_forecast.forecast_period("2026-11-02", "2026-11-02", "daily")
    weekly = legacy_volume_forecast.forecast_period("2026-12-07", "2026-12-13", "weekly")
    monthly = legacy_volume_forecast.forecast_period("2027-01-01", "2027-01-31", "monthly")
    custom = legacy_volume_forecast.forecast_period("2026-12-15", "2026-12-21", "custom")
    for result in (daily, weekly, monthly, custom):
        assert result["origin"] <= history.index[-1]
        assert np.isfinite([result["volume"], result["lower"], result["upper"]]).all()
        assert 0 <= result["lower"] <= result["volume"] <= result["upper"]
    assert daily["cadence"] == "daily" and len(daily["daily"]) == 1
    assert weekly["cadence"] == "weekly" and len(weekly["weekly"]) == 1
    assert monthly["cadence"] == "monthly" and monthly["model_cadence"] == "daily" and len(monthly["daily"]) == 31
    assert custom["cadence"] == "custom" and custom["model_cadence"] == "daily" and len(custom["daily"]) == 7


def test_same_week_calendar_dates_return_same_forecast_values():
    from datetime import datetime, timezone
    series = series_fixture()
    class Model:
        def predict(self, x):
            return [float(x.iloc[0].mean_4 + 100)]
    bundle = {"model": Model(), "feature_order": FEATURES, "max_horizon": 8,
              "residual_radii": {h: 5.0 for h in range(1, 9)}, "model_version": "fixture",
              "feature_contract": "weekly-origin-count-plus-preceding-lags-1-4-12-v2"}
    now = datetime(2026, 1, 1, tzinfo=timezone.utc)
    monday = forecast_for_date("2026-03-02", series=series, bundle=bundle, now=now)
    sunday = forecast_for_date("2026-03-08", series=series, bundle=bundle, now=now)
    assert monday["target_week"] == sunday["target_week"]
    assert monday["horizon"] == sunday["horizon"]
    assert (monday["estimate"], monday["lower"], monday["upper"]) == (sunday["estimate"], sunday["lower"], sunday["upper"])


def test_time_progression_changes_freshness_and_selectable_range_without_moving_origin():
    from datetime import datetime, timezone
    series = pd.Series([100.0] * 12, index=pd.date_range("2026-08-24", periods=12, freq="W-MON"))
    manifest = {"source_mode": "socrata_incremental", "fetched_at_utc": "2026-12-01T12:00:00+00:00",
                "reporting_delay_days_assumption": 14, "snapshot_id": "fixed"}
    day0 = datetime(2026, 12, 3, 12, tzinfo=timezone.utc)
    day1 = datetime(2026, 12, 4, 12, tzinfo=timezone.utc)
    day8 = datetime(2026, 12, 11, 12, tzinfo=timezone.utc)
    f0, f1, f8 = (freshness_summary(series, manifest, now=clock) for clock in (day0, day1, day8))
    assert [f0["dataset_age_days"], f1["dataset_age_days"], f8["dataset_age_days"]] == [18, 19, 26]
    assert f0["latest_observed_week_start"] == f8["latest_observed_week_start"] == "2026-11-09"
    assert latest_eligible_week(day0) == pd.Timestamp("2026-11-09")
    assert f0["stale"] is False and f8["stale"] is True
    assert f0["last_successful_sync_utc"] == f8["last_successful_sync_utc"] == manifest["fetched_at_utc"]
    w0, w8 = forecast_window(series.index[-1], day0), forecast_window(series.index[-1], day8)
    assert w8["forecast_origin"] == w0["forecast_origin"] == "2026-11-09"
    assert w0["earliest_supported_date"] == "2026-12-07"
    assert w0["latest_supported_date"] == "2027-01-10"
    assert "2026-12-04" < w0["earliest_supported_date"]  # tomorrow/current week is not a future full week
    assert w0["earliest_supported_date"] <= "2026-12-07" <= w0["latest_supported_date"]
    assert w0["earliest_supported_date"] <= "2026-12-14" <= w0["latest_supported_date"]
    assert w0["earliest_supported_date"] <= "2027-01-01" <= w0["latest_supported_date"]
    assert "2027-01-11" > w0["latest_supported_date"]


def test_failed_sync_status_keeps_last_success_and_warns_without_advancing_data():
    from datetime import datetime, timezone
    series = pd.Series([100.0] * 12, index=pd.date_range("2026-08-24", periods=12, freq="W-MON"))
    manifest = {"source_mode": "socrata_incremental", "fetched_at_utc": "2026-12-01T12:00:00+00:00",
                "reporting_delay_days_assumption": 14, "snapshot_id": "previous"}
    status = {"status": "failed", "attempted_at_utc": "2026-12-03T12:00:00+00:00",
              "last_successful_sync_utc": manifest["fetched_at_utc"]}
    result = freshness_summary(series, manifest, status,
                               now=datetime(2026, 12, 3, 12, tzinfo=timezone.utc))
    assert result["sync_status"] == "Failed"
    assert result["last_successful_sync_utc"] == manifest["fetched_at_utc"]
    assert result["latest_observed_week_start"] == "2026-11-09"
    assert "latest synchronization failed" in result["warning"]


def test_new_complete_observation_advances_origin_and_features():
    from datetime import datetime, timezone
    series = pd.Series([100.0] * 14, index=pd.date_range("2026-08-17", periods=14, freq="W-MON"))
    updated = pd.concat([series, pd.Series([230.0], index=[series.index[-1] + pd.offsets.Week(1)])])
    class Model:
        def __init__(self): self.rows = []
        def predict(self, x):
            self.rows.append(x.copy())
            return [float(x.iloc[0].origin_count)]
    model = Model()
    bundle = {"model": model, "feature_order": FEATURES, "max_horizon": 8,
              "residual_radii": {h: 10.0 for h in range(1, 9)}, "model_version": "clock-fixture",
              "feature_contract": "weekly-origin-count-plus-preceding-lags-1-4-12-v2"}
    now = datetime(2026, 12, 11, tzinfo=timezone.utc)
    before = forecast_week("2026-12-07", series=series, bundle=bundle, now=now)
    after = forecast_week("2026-12-14", series=updated, bundle=bundle, now=now)
    assert before["origin"] == "2026-11-16"
    assert after["origin"] == "2026-11-23"
    assert model.rows[0].iloc[0].origin_count == 100
    assert model.rows[1].iloc[0].origin_count == 230
    assert before["estimate"] != after["estimate"]


def test_forecast_issue_timestamp_uses_injected_utc_clock():
    from datetime import datetime, timezone
    series = series_fixture()
    class Model:
        def predict(self, x): return [10]
    bundle = {"model": Model(), "feature_order": FEATURES, "max_horizon": 8,
              "residual_radii": {h: 1.0 for h in range(1, 9)}, "model_version": "clock"}
    issued = datetime(2026, 2, 1, 5, 30, tzinfo=timezone.utc)
    result = forecast_week(series.index[-1] + pd.offsets.Week(1), series=series, bundle=bundle, now=issued)
    assert result["issued_at_utc"] == issued.isoformat()


def test_saved_model_generates_all_eight_future_horizons():
    series = weekly_series()
    bundle = load_bundle()
    for horizon in range(1, 9):
        target = series.index[-1] + pd.offsets.Week(horizon)
        result = forecast_week(target, series=series, bundle=bundle)
        assert result["horizon"] == horizon
        assert result["target_week"] == target.date().isoformat()
        assert np.isfinite([result["estimate"], result["lower"], result["upper"]]).all()
        assert 0 <= result["lower"] <= result["estimate"] <= result["upper"]


def test_saved_test_metrics_recompute_and_baselines_are_independent():
    predictions = pd.read_parquet(TEST_PREDICTIONS_PATH)
    report = json.loads(METRICS_PATH.read_text())
    assert set(report["metrics_by_horizon"]) == {str(h) for h in range(1, 9)}
    for horizon in range(1, 9):
        data = predictions[predictions.horizon.eq(horizon)]
        metrics = report["metrics_by_horizon"][str(horizon)]
        assert data.model_version.eq(report["model_version"]).all()
        assert {"origin", "target_week", "horizon", "actual", "pred", "lower", "upper", "model_version"}.issubset(data.columns)
        errors = data.actual - data.pred
        assert len(data) == metrics["n"] == 52 - horizon
        assert pd.to_datetime(data.origin).min() >= pd.Timestamp("2025-10-27")
        assert pd.to_datetime(data.origin).min() > pd.Timestamp(load_bundle()["trained_through"])
        assert np.isclose(abs(errors).mean(), metrics["mae"])
        assert np.isclose(np.sqrt((errors ** 2).mean()), metrics["rmse"])
        coverage = ((data.actual >= data.lower) & (data.actual <= data.upper)).mean()
        assert np.isclose(coverage, metrics["interval_coverage"])
        assert np.isclose((data.upper-data.lower).mean(), metrics["mean_interval_width"])
        seasonal_mae = abs(data.actual - data.seasonal_naive).mean()
        assert np.isclose(seasonal_mae, metrics["seasonal_naive_baseline"]["mae"])
        assert metrics["mae"] < seasonal_mae
        last_mae = abs(data.actual - data.last_value).mean()
        assert np.isclose(last_mae, metrics["last_value_baseline"]["mae"])
    assert report["model_version"] == load_bundle()["model_version"]


def test_overview_chart_layers_actuals_forecasts_and_intervals():
    series, bundle = weekly_series(), load_bundle()
    spec = _forecast_history_chart(series, bundle, 3).to_dict()
    assert len(spec["layer"]) == 5
    marks = [layer.get("mark", {}).get("type") for layer in spec["layer"]]
    assert "area" in marks and "line" in marks
    assert all("data" in layer or "data" in spec for layer in spec["layer"])


def test_overview_metrics_table_has_flat_readable_columns():
    report = json.loads(METRICS_PATH.read_text())
    table = _horizon_metrics_table(report["metrics_by_horizon"])
    assert table.shape == (8, 14)
    assert "Last-value skill (%)" in table
    assert "Seasonal-naive skill (%)" in table
    assert not any(isinstance(value, dict) for value in table.to_numpy().ravel())


def test_forecast_requires_future_monday_and_supported_horizon():
    series = series_fixture()
    class Model:
        def predict(self, x):
            assert list(x.columns) == FEATURES
            return [125.5]
    bundle = {"model": Model(), "feature_order": FEATURES, "max_horizon": 8,
              "residual_radii": {h: 20.0 for h in range(1, 9)}, "model_version": "fixture"}
    result = forecast_week(series.index[-1] + pd.offsets.Week(2), series=series, bundle=bundle)
    assert result["estimate"] == 125.5
    assert result["lower"] == 105.5 and result["upper"] == 145.5
    with pytest.raises(ValueError, match="Monday"):
        forecast_week(series.index[-1] + pd.offsets.Day(8), series=series, bundle=bundle)
    with pytest.raises(ValueError, match="1–8"):
        forecast_week(series.index[-1] + pd.offsets.Week(9), series=series, bundle=bundle)
    with pytest.raises(ValueError, match="Latest available complete week starts"):
        forecast_week(pd.Timestamp("2026-11-09"), origin_week="2026-11-09", series=series, bundle=bundle)


def test_socrata_fetch_validates_pages_without_network(monkeypatch):
    responses = iter([
        b"rows\n2\n",
        b"id,date,primary_type,arrest,domestic,community_area,latitude,longitude\n"
        b"10,2026-11-01T12:00:00,ROBBERY,false,false,1,41.8,-87.6\n"
        b"11,2026-11-01T13:00:00,BATTERY,true,false,2,41.9,-87.7\n",
    ])
    monkeypatch.setattr("src.upgrade.data_sync._request", lambda query: next(responses))
    result = fetch_range(pd.Timestamp("2026-11-01").date(), pd.Timestamp("2026-11-02").date())
    assert result.id.tolist() == ["10", "11"]


def test_socrata_duplicate_or_short_page_is_rejected(monkeypatch):
    responses = iter([
        b"rows\n2\n",
        b"id,date,primary_type,arrest,domestic,community_area,latitude,longitude\n"
        b"10,2026-11-01T12:00:00,ROBBERY,false,false,1,41.8,-87.6\n",
        b"id,date,primary_type,arrest,domestic,community_area,latitude,longitude\n",
    ])
    monkeypatch.setattr("src.upgrade.data_sync._request", lambda query: next(responses))
    with pytest.raises(RuntimeError, match="incomplete"):
        fetch_range(pd.Timestamp("2026-11-01").date(), pd.Timestamp("2026-11-02").date())


def test_socrata_retries_temporary_server_errors(monkeypatch):
    import urllib.error

    attempts = []
    class Response:
        headers = {"Content-Type": "text/csv"}
        def __enter__(self):
            return self
        def __exit__(self, *_):
            return False
        def read(self):
            return b"ok"

    def open_once(*args, **kwargs):
        attempts.append(1)
        if len(attempts) == 1:
            raise urllib.error.HTTPError("url", 503, "busy", {}, None)
        return Response()

    monkeypatch.setattr("src.upgrade.data_sync.urlopen", open_once)
    monkeypatch.setattr("src.upgrade.data_sync.time.sleep", lambda *_: None)
    assert _request({"$limit": "1"}) == b"ok"
    assert len(attempts) == 2


def test_cleaning_deduplicates_ids_and_drops_missing_coordinates(tmp_path):
    cells = pd.read_parquet("data/processed/cells.parquet")
    cell = cells.iloc[0]
    frame = pd.DataFrame([
        {"id": "10", "date": "2026-11-03T12:00:00", "primary_type": " robbery ",
         "arrest": "false", "domestic": "false", "latitude": cell.lat, "longitude": cell.lng},
        {"id": "10", "date": "2026-11-03T12:00:00", "primary_type": "ROBBERY",
         "arrest": "false", "domestic": "false", "latitude": cell.lat, "longitude": cell.lng},
        {"id": "11", "date": "2026-11-03T12:00:00", "primary_type": "BATTERY",
         "arrest": "false", "domestic": "false", "latitude": None, "longitude": cell.lng},
    ])
    boundary = data_sync.ROOT / "data/raw/chicago_city_boundary.geojson"
    cleaned = _clean_to_cells(frame, set(cells.cell.astype(str)), boundary)
    assert cleaned.id.astype(int).tolist() == [10]


def test_offline_sync_publishes_complete_observation_metadata(tmp_path, monkeypatch):
    panel_path = tmp_path / "panel.parquet"
    pd.DataFrame({"cell": ["a", "b", "a", "b"],
                  "week_start": pd.to_datetime(["2026-10-26", "2026-10-26", "2026-11-02", "2026-11-02"]),
                  "count": [2, 4, 3, 5]}).to_parquet(panel_path)
    monkeypatch.setattr(data_sync, "OUTPUT", tmp_path / "upgrade/weekly_counts.parquet")
    monkeypatch.setattr(data_sync, "MANIFEST", tmp_path / "upgrade/data_manifest.json")
    metadata = synchronize(offline=True, panel_path=panel_path)
    published = pd.read_parquet(data_sync.OUTPUT)
    assert published["count"].tolist() == [6, 8]
    assert metadata["latest_observation_date"] == "2026-11-08"
    assert (data_sync.OUTPUT.parent / "snapshots" / f"weekly_counts_{metadata['snapshot_id']}.parquet").exists()


def test_sync_failure_keeps_last_published_snapshot_intact(tmp_path, monkeypatch):
    panel_path = tmp_path / "panel.parquet"
    pd.DataFrame({"cell": ["a", "b", "a", "b"],
                  "week_start": pd.to_datetime(["2026-10-19", "2026-10-19", "2026-10-26", "2026-10-26"]),
                  "count": [2, 4, 3, 5]}).to_parquet(panel_path)
    output = tmp_path / "upgrade/weekly_counts.parquet"
    manifest = tmp_path / "upgrade/data_manifest.json"
    output.parent.mkdir(parents=True)
    pd.DataFrame({"week_start": pd.to_datetime(["2026-10-19"]), "count": [999]}).to_parquet(output)
    manifest.write_text('{"snapshot_id":"previous"}')
    before_output, before_manifest = output.read_bytes(), manifest.read_bytes()
    monkeypatch.setattr(data_sync, "OUTPUT", output)
    monkeypatch.setattr(data_sync, "MANIFEST", manifest)
    monkeypatch.setattr(data_sync, "fetch_range", lambda *args, **kwargs: (_ for _ in ()).throw(TimeoutError("network down")))
    with pytest.raises(TimeoutError, match="network down"):
        synchronize(offline=False, start="2026-10-26", end="2026-11-02", panel_path=panel_path)
    assert output.read_bytes() == before_output
    assert manifest.read_bytes() == before_manifest


def test_dry_run_failure_preserves_original_error_without_status_mutation(tmp_path, monkeypatch):
    panel_path = tmp_path / "panel.parquet"
    pd.DataFrame({"cell": ["a"], "week_start": pd.to_datetime(["2026-10-26"]),
                  "count": [5]}).to_parquet(panel_path)
    monkeypatch.setattr(data_sync, "OUTPUT", tmp_path / "upgrade/weekly_counts.parquet")
    monkeypatch.setattr(data_sync, "MANIFEST", tmp_path / "upgrade/data_manifest.json")
    status = tmp_path / "upgrade/sync_status.json"
    status.parent.mkdir(parents=True)
    status.write_text('{"status":"success","last_successful_sync_utc":"old"}')
    monkeypatch.setattr(data_sync, "STATUS", status)
    monkeypatch.setattr(data_sync, "fetch_range", lambda *args, **kwargs: (_ for _ in ()).throw(TimeoutError("fixture timeout")))
    with pytest.raises(TimeoutError, match="fixture timeout"):
        synchronize(dry_run=True, start="2026-10-26", end="2026-11-02", panel_path=panel_path,
                    lock_path=tmp_path / "sync.lock")
    assert not data_sync.OUTPUT.exists()
    assert status.read_text() == '{"status":"success","last_successful_sync_utc":"old"}'


def test_publication_failure_rolls_back_data_manifest_and_status(tmp_path, monkeypatch):
    panel_path = tmp_path / "panel.parquet"
    pd.DataFrame({"cell": ["a", "b"],
                  "week_start": pd.to_datetime(["2026-10-26", "2026-10-26"]),
                  "count": [2, 4]}).to_parquet(panel_path)
    output = tmp_path / "upgrade/weekly_counts.parquet"
    manifest = tmp_path / "upgrade/data_manifest.json"
    status = tmp_path / "upgrade/sync_status.json"
    output.parent.mkdir(parents=True)
    pd.DataFrame({"week_start": pd.to_datetime(["2026-10-19"]), "count": [99]}).to_parquet(output)
    manifest.write_text('{"snapshot_id":"old-manifest"}')
    status.write_text('{"status":"success","snapshot_id":"old-status"}')
    before = {path: path.read_bytes() for path in (output, manifest)}
    monkeypatch.setattr(data_sync, "OUTPUT", output)
    monkeypatch.setattr(data_sync, "MANIFEST", manifest)
    monkeypatch.setattr(data_sync, "STATUS", status)
    original_writer = data_sync._write_json_atomic

    def fail_status_write(path, record):
        if path == status and record.get("status") == "success":
            raise OSError("fixture metadata publication failure")
        return original_writer(path, record)

    monkeypatch.setattr(data_sync, "_write_json_atomic", fail_status_write)
    with pytest.raises(OSError, match="fixture metadata publication failure"):
        synchronize(offline=True, panel_path=panel_path, lock_path=tmp_path / "sync.lock")
    assert {path: path.read_bytes() for path in (output, manifest)} == before
    assert json.loads(status.read_text()) ["status"] == "failed"


def test_repeated_overlap_sync_is_idempotent_and_tracks_updates(tmp_path, monkeypatch):
    cells = pd.read_parquet("data/processed/cells.parquet")
    cell = cells.iloc[0]
    panel_path = tmp_path / "panel.parquet"
    pd.DataFrame({"cell": [cell.cell], "week_start": pd.to_datetime(["2026-10-26"]),
                  "count": [5]}).to_parquet(panel_path)
    cells_path = tmp_path / "cells.parquet"
    pd.DataFrame({"cell": [cell.cell], "lat": [cell.lat], "lng": [cell.lng]}).to_parquet(cells_path)
    ledger_path = tmp_path / "incident_ledger.parquet"
    pd.DataFrame([{"id": 10, "date": pd.Timestamp("2026-11-04 12:00"), "cell": cell.cell,
                   "primary_type": "ROBBERY", "week_start": pd.Timestamp("2026-11-02")}]).to_parquet(ledger_path)
    raw = pd.DataFrame([
        {"id": "10", "date": "2026-11-04T12:00:00", "primary_type": "ROBBERY", "arrest": "false",
         "domestic": "false", "community_area": "1", "latitude": str(cell.lat), "longitude": str(cell.lng)},
        {"id": "11", "date": "2026-11-05T12:00:00", "primary_type": "BATTERY", "arrest": "false",
         "domestic": "false", "community_area": "1", "latitude": str(cell.lat), "longitude": str(cell.lng)},
    ])
    monkeypatch.setattr(data_sync, "CELLS", cells_path)
    monkeypatch.setattr(data_sync, "INCIDENT_LEDGER", ledger_path)
    monkeypatch.setattr(data_sync, "OUTPUT", tmp_path / "upgrade/weekly_counts.parquet")
    monkeypatch.setattr(data_sync, "MANIFEST", tmp_path / "upgrade/data_manifest.json")
    monkeypatch.setattr(data_sync, "STATUS", tmp_path / "upgrade/sync_status.json")
    monkeypatch.setattr(data_sync, "fetch_range", lambda *_args, **_kwargs: raw.copy())
    from datetime import datetime, timezone
    now = datetime(2026, 12, 3, 12, tzinfo=timezone.utc)
    first = synchronize(start="2026-11-02", end="2026-11-09", panel_path=panel_path,
                        now=now, lock_path=tmp_path / "lock")
    first_counts = pd.read_parquet(data_sync.OUTPUT).set_index("week_start")["count"]
    second = synchronize(start="2026-11-02", end="2026-11-09", panel_path=panel_path,
                         now=now, lock_path=tmp_path / "lock")
    second_counts = pd.read_parquet(data_sync.OUTPUT).set_index("week_start")["count"]
    assert first["inserted_records"] == 1 and first["duplicate_records"] == 1
    assert second["inserted_records"] == 0 and second["updated_records"] == 0
    assert second["duplicate_records"] == 2
    pd.testing.assert_series_equal(first_counts, second_counts)
    assert first["snapshot_id"] == second["snapshot_id"]

    revised = raw.copy()
    revised.loc[revised.id.eq("10"), "date"] = "2026-11-05T12:00:00"
    monkeypatch.setattr(data_sync, "fetch_range", lambda *_args, **_kwargs: revised.copy())
    third = synchronize(start="2026-11-02", end="2026-11-09", panel_path=panel_path,
                        now=now, lock_path=tmp_path / "lock")
    third_counts = pd.read_parquet(data_sync.OUTPUT).set_index("week_start")["count"]
    assert third["updated_records"] == 1
    assert third["inserted_records"] == 0
    assert third_counts.loc[pd.Timestamp("2026-11-02")] == first_counts.loc[pd.Timestamp("2026-11-02")]
