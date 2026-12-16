"""Regression checks for dashboard state, map data and the deployment split."""
from datetime import date

import numpy as np
import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

from src.config import ROOT
from src.planning_tools import geometry, training_reference
from src.upgrade.temporal import reconcile


def inspector():
    app = AppTest.from_file(ROOT / "app.py", default_timeout=70).run()
    app.sidebar.radio(key="page").set_value("Predict a Cell").run()
    assert not app.exception and not app.error
    return app


def test_switching_period_discards_previous_estimate(monkeypatch):
    from src import forecast
    sample = forecast.historical_series().copy()
    sample.index = pd.date_range(end=pd.Timestamp.now(tz="America/Chicago").date(),
                                 periods=len(sample), freq="D")
    monkeypatch.setattr(forecast, "historical_series", lambda: sample)
    app = inspector()
    app.button(key="generate_volume_forecast").click().run()
    assert not app.exception and "volume_forecast_result" in app.session_state
    app.radio(key="volume_forecast_cadence").set_value("Weekly").run()
    assert not app.exception and "volume_forecast_result" not in app.session_state
    assert not any(m.label == "Estimated incidents" for m in app.metric)


@pytest.mark.parametrize("missing", [False, True])
def test_cell_inspection_survives_expired_or_missing_citywide_data(monkeypatch, missing):
    from src import forecast
    def unavailable():
        if missing:
            raise FileNotFoundError("No daily aggregate")
        return pd.Series([1], index=pd.to_datetime(["2018-02-01"]))
    monkeypatch.setattr(forecast, "historical_series", unavailable)
    app = inspector()
    assert any(widget.label == "Community area" for widget in app.selectbox)
    assert any(m.label == "Low probability" for m in app.metric)


def test_expired_snapshot_clears_report_and_assistant_selection():
    state = dict(upgrade_forecast_target=date(2026, 12, 7), upgrade_target_date="2026-12-07",
                 upgrade_selected_forecast={}, upgrade_report_output=(1,), page="Overview")
    assert reconcile(state, {"available": False}) is None
    assert state == {"page": "Overview"}


def test_drift_reference_uses_only_training_rows(tmp_path):
    path = tmp_path / "features.parquet"
    pd.DataFrame({"split": ["train", "test", "train"], "a": [2, 900, 4], "b": [1, 3, 1]}).to_parquet(path)
    mean, std = training_reference(path, ("a", "b"), path.stat().st_mtime_ns)
    assert mean.a == 3 and np.isclose(std.a, np.sqrt(2)) and np.isnan(std.b)


def test_scenario_cannot_be_applied_after_constraints_change(snapshot_clock):
    app = inspector()
    app.toggle(key="planning_workspace_open").set_value(True).run()
    assert not app.exception
    def get(widgets, label):
        return next(w for w in widgets if w.label == label)
    get(app.button, "Compare constrained scenarios").click().run()
    assert not app.exception and not get(app.button, "Apply scenario").disabled
    get(app.slider, "Scenario coverage radius").set_value(2).run()
    assert not app.exception and get(app.button, "Apply scenario").disabled


def test_empty_sync_window_keeps_a_readable_ledger(tmp_path, monkeypatch):
    from src.upgrade import data_sync
    path = tmp_path / "ledger.parquet"
    monkeypatch.setattr(data_sync, "INCIDENT_LEDGER", path)
    empty = data_sync._clean_to_cells(pd.DataFrame(), set(), tmp_path / "unused")
    empty.to_parquet(path, index=False)
    assert data_sync._load_incident_ledger().empty
    assert pd.api.types.is_datetime64_any_dtype(empty.week_start)


def test_classifier_map_has_no_invented_incident_counts(monkeypatch):
    import app
    from types import SimpleNamespace
    monkeypatch.setattr(app, "map_static", lambda assets: ({"type": "Feature", "geometry": {"type": "Polygon", "coordinates": []}, "properties": {}}, []))
    monkeypatch.setattr(app, "cell_features", lambda *args: {})
    cg = SimpleNamespace(patrol_cells=lambda: [])
    def fields(**kwargs):
        spec = app.map_spec(cg, None, **kwargs)
        layer = next(layer for layer in spec["layer"] if layer["name"] == "cell-shading")
        return {item["field"] for item in layer["encoding"]["tooltip"]}
    assert "properties.expected_incidents" not in fields()
    illustrated = fields(shading="Forecast volume", forecast_volumes={"cell": 1})
    assert "properties.expected_incidents" in illustrated
    assert "properties.high_probability" not in illustrated


def test_planner_draws_cells_instead_of_their_complement():
    from shapely.geometry import shape
    shape_data = geometry(("8826641903fffff",))[0]["geometry"]
    polygon = shape(shape_data)
    assert polygon.is_valid and not polygon.exterior.is_ccw
