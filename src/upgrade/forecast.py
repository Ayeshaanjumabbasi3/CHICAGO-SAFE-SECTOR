"""Direct citywide weekly crime-count forecasts for horizons 1 through 8.

This module is independent of the existing cell-level risk classifier and its
historical replay. Training is an explicit CLI action; application inference
only loads the saved bundle.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import joblib
import lightgbm as lgb
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error

ROOT = Path(__file__).resolve().parents[2]
PANEL = ROOT / "data/processed/panel.parquet"
DATA_DIR = ROOT / "data/upgrade"
MODEL_DIR = ROOT / "models/upgrade"
REPORT_DIR = ROOT / "reports/upgrade"
MAX_HORIZON = 8
REPORTING_DELAY_DAYS = 14
CHICAGO = ZoneInfo("America/Chicago")
FEATURE_CONTRACT = "weekly-origin-count-plus-preceding-lags-1-4-12-purged-origins-v3"
MODEL_PATH = MODEL_DIR / "weekly_direct_v3.joblib"
MODEL_MANIFEST_PATH = MODEL_DIR / "weekly_direct_v3.manifest.json"
METRICS_PATH = REPORT_DIR / "horizon_metrics_v3.json"
TEST_PREDICTIONS_PATH = REPORT_DIR / "predictions_test_v3.parquet"
FEATURES = [
    "origin_count", "lag_1", "lag_4", "lag_12", "mean_4", "std_4",
    "mean_12", "std_12", "trend_4_minus_12", "horizon",
    "target_week_sin", "target_week_cos",
]


def weekly_series(panel: pd.DataFrame | None = None) -> pd.Series:
    """Aggregate fixed-grid cell counts without changing the original panel."""
    metadata = None
    if panel is None:
        synced = DATA_DIR / "weekly_counts.parquet"
        source = synced if synced.exists() else PANEL
        if source == synced:
            from .data_sync import read_snapshot
            panel, metadata = read_snapshot(source, DATA_DIR/'data_manifest.json')
        else:
            panel = pd.read_parquet(source, columns=["week_start", "count", "cell"])
    required = {"week_start", "count"}
    if not required.issubset(panel.columns):
        raise ValueError(f"Panel must contain {sorted(required)}")
    frame = panel[["week_start", "count"]].copy()
    frame['count'] = pd.to_numeric(frame['count'], errors='raise')
    if frame.empty or not np.isfinite(frame['count']).all() or frame['count'].lt(0).any():
        raise ValueError('Observed counts must be nonempty, finite and nonnegative before aggregation.')
    if 'cell' in panel and panel.duplicated(['week_start','cell']).any():
        raise ValueError('Duplicate cell/week observations are invalid.')
    frame["week_start"] = pd.to_datetime(frame["week_start"]).dt.normalize()
    if frame["week_start"].dt.dayofweek.ne(0).any():
        raise ValueError("Panel week_start values must be Mondays.")
    if frame.duplicated(["week_start"]).any() and "cell" not in panel.columns:
        raise ValueError("Citywide series contains duplicate week rows.")
    series = frame.groupby("week_start", sort=True)["count"].sum().astype(float)
    expected = pd.date_range(series.index.min(), series.index.max(), freq="W-MON")
    if not series.index.equals(expected):
        raise ValueError("Weekly history contains gaps; missing weeks are not assumed to be zero.")
    if not np.isfinite(series.to_numpy()).all() or (series < 0).any():
        raise ValueError("Weekly counts must be finite and nonnegative.")
    series.name = "count"
    if metadata is not None:
        series.attrs['manifest'] = metadata
    return series


def week_start_for(value: str | date | pd.Timestamp) -> pd.Timestamp:
    """Map any calendar date to the Monday-start week containing it."""
    day = pd.Timestamp(value).normalize()
    return day - pd.offsets.Day(day.dayofweek)


def _clock_values(now: datetime | None = None) -> tuple[datetime, date]:
    """Return an aware UTC instant and the corresponding Chicago calendar date."""
    instant = now or datetime.now(timezone.utc)
    if instant.tzinfo is None:
        raise ValueError("Injected clock values must be timezone-aware.")
    utc_now = instant.astimezone(timezone.utc)
    return utc_now, utc_now.astimezone(CHICAGO).date()


def latest_eligible_week(now: datetime | None = None, delay_days: int = REPORTING_DELAY_DAYS) -> pd.Timestamp:
    """Latest Monday whose Sunday is at least delay_days behind Chicago today."""
    if delay_days < 0:
        raise ValueError("Reporting delay cannot be negative.")
    _, local_today = _clock_values(now)
    eligible_through = local_today - timedelta(days=delay_days)
    days_back_to_sunday = (eligible_through.weekday() + 1) % 7
    last_complete_sunday = eligible_through - timedelta(days=days_back_to_sunday)
    return pd.Timestamp(last_complete_sunday - timedelta(days=6))


def freshness_summary(series: pd.Series, manifest: dict | None = None,
                      attempt_status: dict | None = None, now: datetime | None = None) -> dict:
    """Compute freshness from the active observations and successful sync metadata."""
    manifest, attempt_status = series.attrs.get('manifest', manifest or {}), attempt_status or {}
    utc_now, local_today = _clock_values(now)
    delay = int(manifest.get("reporting_delay_days_assumption", REPORTING_DELAY_DAYS))
    latest = pd.Timestamp(series.index.max()).normalize()
    through = latest + pd.offsets.Day(6)
    eligible = latest_eligible_week(utc_now, delay)
    age = max(0, (local_today - through.date()).days)
    previous_status = attempt_status.get("status")
    if previous_status == "failed":
        status = "Failed"
    elif manifest.get("source_mode") == "offline_panel":
        status = "Offline"
    elif manifest.get("source_mode") == "socrata_incremental":
        status = "Successful"
    else:
        status = "Not Yet Synchronized"
    stale = latest < eligible
    if stale:
        warning = f"Latest observed week starts {latest.date()}; the latest eligible complete week starts {eligible.date()} and is not present in this dataset."
    elif age > delay + 7:
        warning = f"Latest observed data is {age} days old, beyond the configured reporting delay and one-week allowance."
        stale = True
    elif status == "Offline":
        warning = "Offline data selected; online freshness has not been checked."
    elif status == "Failed":
        warning = "The latest synchronization failed. The last valid snapshot is still active."
    else:
        warning = "Latest observed week is current with the configured reporting-delay assumption."
    if status == "Failed" and "synchronization failed" not in warning:
        warning += " The latest synchronization failed; the last valid snapshot remains active."
    return {
        "current_chicago_date": local_today.isoformat(), "latest_observed_week_start": latest.date().isoformat(),
        "latest_observed_through": through.date().isoformat(), "latest_eligible_week_start": eligible.date().isoformat(),
        "dataset_age_days": age, "reporting_delay_days": delay, "stale": stale, "warning": warning,
        "sync_status": status, "last_successful_sync_utc": manifest.get("last_successful_sync_utc", manifest.get("fetched_at_utc")),
        "last_attempt_utc": attempt_status.get("attempted_at_utc"),
        "records_fetched": manifest.get("incoming_rows"), "records_inserted": manifest.get("inserted_records"),
        "records_updated": manifest.get("updated_records"), "duplicate_records": manifest.get("duplicate_records"),
        "snapshot_id": manifest.get("snapshot_id"), "now_utc": utc_now.isoformat(),
    }


def forecast_window(origin: str | date | pd.Timestamp, now: datetime | None = None,
                    max_horizon: int = MAX_HORIZON) -> dict:
    """Return future selectable date bounds without advancing a stale data origin."""
    _, local_today = _clock_values(now)
    origin_week = week_start_for(origin)
    current_week = week_start_for(local_today)
    next_future_week = current_week + pd.offsets.Week(1)
    earliest = max(origin_week + pd.offsets.Week(1), next_future_week)
    latest_week = origin_week + pd.offsets.Week(max_horizon)
    latest = latest_week + pd.offsets.Day(6)
    return {"earliest_supported_date": earliest.date().isoformat(), "latest_supported_date": latest.date().isoformat(),
            "latest_supported_week_start": latest_week.date().isoformat(),
            "available": earliest <= latest, "forecast_origin": origin_week.date().isoformat(),
            "current_chicago_date": local_today.isoformat()}


def _features(series: pd.Series, origin_pos: int, horizon: int) -> dict:
    if horizon < 1 or horizon > MAX_HORIZON:
        raise ValueError(f"Horizon must be between 1 and {MAX_HORIZON} weeks.")
    if origin_pos < 12 or origin_pos >= len(series):
        raise ValueError("Insufficient history at forecast origin (12 prior weeks plus the origin week required).")
    hist = series.iloc[:origin_pos + 1].to_numpy(dtype=float)
    target = pd.Timestamp(series.index[origin_pos]) + pd.offsets.Week(horizon)
    iso_week = int(target.isocalendar().week)
    m4, m12 = float(np.mean(hist[-4:])), float(np.mean(hist[-12:]))
    return {
        "origin_count": float(hist[-1]), "lag_1": float(hist[-2]),
        "lag_4": float(hist[-5]), "lag_12": float(hist[-13]),
        "mean_4": m4, "std_4": float(np.std(hist[-4:], ddof=1)),
        "mean_12": m12, "std_12": float(np.std(hist[-12:], ddof=1)),
        "trend_4_minus_12": m4 - m12, "horizon": int(horizon),
        "target_week_sin": float(np.sin(2 * np.pi * iso_week / 52.18)),
        "target_week_cos": float(np.cos(2 * np.pi * iso_week / 52.18)),
    }


def make_examples(series: pd.Series, start: int, stop: int,
                  target_start: int, target_stop: int) -> pd.DataFrame:
    """Rows have origin in [start, stop) and target in [target_start,target_stop)."""
    rows = []
    for origin in range(max(start, 12), min(stop, len(series))):
        for horizon in range(1, MAX_HORIZON + 1):
            target = origin + horizon
            if target >= len(series):
                continue
            if target_start <= target < target_stop:
                row = _features(series, origin, horizon)
                row.update(origin=origin, target=target, target_count=float(series.iloc[target]))
                rows.append(row)
    return pd.DataFrame(rows)


def _period_indices(series: pd.Series) -> dict[str, tuple[int, int]]:
    """Use existing CityMind calendar boundaries; unlabeled final week is excluded."""
    dates = series.index
    boundaries = {
        "train": (pd.Timestamp("2018-03-26"), pd.Timestamp("2024-10-14")),
        "val": (pd.Timestamp("2024-10-21"), pd.Timestamp("2025-10-20")),
        "test": (pd.Timestamp("2025-10-27"), pd.Timestamp("2026-10-26")),
    }
    result = {}
    for key, (lo, hi) in boundaries.items():
        positions = np.flatnonzero((dates >= lo) & (dates < hi))
        if not len(positions):
            raise ValueError(f"No {key} weeks in the input series.")
        result[key] = (int(positions[0]), int(positions[-1]) + 1)
    return result


def _model(params: dict) -> lgb.LGBMRegressor:
    return lgb.LGBMRegressor(objective="regression", random_state=42, n_jobs=4,
                             verbosity=-1, **params)


def _score(actual, predicted) -> dict:
    actual, predicted = np.asarray(actual, dtype=float), np.asarray(predicted, dtype=float)
    errors = np.abs(actual - predicted)
    return {"n": int(len(actual)), "mae": float(mean_absolute_error(actual, predicted)),
            "rmse": float(math.sqrt(mean_squared_error(actual, predicted))),
            "wape": float(errors.sum() / actual.sum()) if actual.sum() else None}


def _sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def train_and_evaluate(series: pd.Series | None = None) -> dict:
    series = weekly_series() if series is None else series
    periods = _period_indices(series)
    tr0, tr1 = periods["train"]
    va0, va1 = periods["val"]
    te0, te1 = periods["test"]
    train = make_examples(series, tr0, tr1, tr0, tr1)
    valid = make_examples(series, va0, va1, va0, va1)
    test = make_examples(series, te0, te1, te0, te1)
    if min(len(train), len(valid), len(test)) == 0:
        raise ValueError("Chronological split produced an empty feature set.")

    # Eight documented validation candidates; test observations are not used here.
    grid = [
        {"num_leaves": leaves, "learning_rate": rate, "n_estimators": estimators,
         "min_child_samples": 15}
        for leaves, rate, estimators in [
            (7, .03, 100), (7, .03, 300), (7, .05, 100), (7, .05, 300),
            (15, .03, 100), (15, .03, 300), (15, .05, 100), (15, .05, 300),
        ]
    ]
    choices = []
    for params in grid:
        candidate = _model(params).fit(train[FEATURES], train.target_count)
        pred = np.maximum(0.0, candidate.predict(valid[FEATURES]))
        choices.append((_score(valid.target_count, pred)["mae"], params))
    _, best_params = min(choices, key=lambda item: item[0])
    validation_model = _model(best_params).fit(train[FEATURES], train.target_count)
    valid["pred"] = np.maximum(0.0, validation_model.predict(valid[FEATURES]))
    valid["residual"] = np.abs(valid.target_count - valid.pred)

    # Horizon-specific finite-sample conformal residual radius from validation only.
    radii = {}
    for h in range(1, MAX_HORIZON + 1):
        residuals = valid.loc[valid.horizon.eq(h), "residual"].to_numpy()
        if not len(residuals):
            raise ValueError(f"No validation residuals for horizon {h}.")
        rank = min(len(residuals), int(math.ceil((len(residuals) + 1) * .90)))
        radii[h] = float(np.sort(residuals)[rank - 1])

    trainval = pd.concat([train, valid.drop(columns=["pred", "residual"])], ignore_index=True)
    final_model = _model(best_params).fit(trainval[FEATURES], trainval.target_count)
    test["pred"] = np.maximum(0.0, final_model.predict(test[FEATURES]))
    test["last_value"] = test.origin_count
    test["seasonal_naive"] = [
        float(series.iloc[int(target) - 52]) if int(target) >= 52 else np.nan
        for target in test.target
    ]
    test["lower"] = [max(0.0, p - radii[int(h)]) for p, h in zip(test.pred, test.horizon)]
    test["upper"] = [p + radii[int(h)] for p, h in zip(test.pred, test.horizon)]

    metrics, prediction_rows = {}, []
    for h in range(1, MAX_HORIZON + 1):
        subset = test[test.horizon.eq(h)].copy()
        if subset.empty:
            raise ValueError(f"No held-out test predictions for horizon {h}.")
        record = _score(subset.target_count, subset.pred)
        record["last_value_baseline"] = _score(subset.target_count, subset.last_value)
        seasonal = subset.dropna(subset=["seasonal_naive"])
        record["seasonal_naive_baseline"] = (_score(seasonal.target_count, seasonal.seasonal_naive)
                                               if not seasonal.empty else None)
        record["baseline_skill_vs_seasonal"] = (
            1 - record["mae"] / record["seasonal_naive_baseline"]["mae"]
            if record["seasonal_naive_baseline"] and record["seasonal_naive_baseline"]["mae"] > 0
            else None)
        record["interval_coverage"] = float(((subset.target_count >= subset.lower) &
                                             (subset.target_count <= subset.upper)).mean())
        record["mean_interval_width"] = float((subset.upper - subset.lower).mean())
        record["target_start"] = pd.Timestamp(series.index[int(subset.target.min())]).date().isoformat()
        record["target_end"] = pd.Timestamp(series.index[int(subset.target.max())]).date().isoformat()
        metrics[str(h)] = record
        for _, row in subset.iterrows():
            prediction_rows.append({
                "origin": pd.Timestamp(series.index[int(row.origin)]).date().isoformat(),
                "target_week": pd.Timestamp(series.index[int(row.target)]).date().isoformat(),
                "horizon": int(row.horizon), "actual": float(row.target_count),
                "pred": float(row.pred), "lower": float(row.lower), "upper": float(row.upper),
                "last_value": float(row.last_value), "seasonal_naive": float(row.seasonal_naive)
                if pd.notna(row.seasonal_naive) else None,
            })

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    bundle_path = MODEL_PATH
    source_path = DATA_DIR / "weekly_counts.parquet" if (DATA_DIR / "weekly_counts.parquet").exists() else PANEL
    source_hash = _sha(source_path)
    version_payload = json.dumps({"dataset_sha256": source_hash, "params": best_params,
                                  "features": FEATURES, "feature_contract": FEATURE_CONTRACT,
                                  "target_definition": "citywide fixed-grid weekly incident count at origin+h",
                                  "horizons": MAX_HORIZON}, sort_keys=True)
    model_version = hashlib.sha256(version_payload.encode()).hexdigest()[:16]
    bundle = {"model": final_model, "feature_order": FEATURES, "max_horizon": MAX_HORIZON,
              "residual_radii": radii, "params": best_params,
              "model_selection_train_cutoff": str(series.index[tr1-1].date()),
              "trained_through": str(series.index[va1-1].date()),
              "training_method": "pooled_direct_multi_horizon_lightgbm", "seed": 42,
              "model_version": model_version, "feature_contract": FEATURE_CONTRACT,
              "target_definition": "citywide fixed-grid weekly incident count at origin+h"}
    joblib.dump(bundle, bundle_path)
    manifest = {
        **{k: v for k, v in bundle.items() if k != "model"},
        "model_sha256": _sha(bundle_path), "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "dataset": str(source_path.relative_to(ROOT)), "dataset_sha256": source_hash,
        "series_start": series.index.min().date().isoformat(),
        "data_cutoff_week": series.index.max().date().isoformat(),
        "train_weeks": int(tr1 - tr0), "validation_weeks": int(va1 - va0),
        "test_weeks": int(te1 - te0), "purged_cross_split_targets": True,
        "split_target_ranges": {
            name: {"start": series.index[start].date().isoformat(),
                   "end": series.index[stop - 1].date().isoformat()}
            for name, (start, stop) in periods.items()
        },
    }
    MODEL_MANIFEST_PATH.write_text(json.dumps(manifest, indent=2))
    metrics_doc = {"model_version": model_version, "cadence": "weekly citywide count",
                   "metrics_by_horizon": metrics, "selected_params": best_params,
                   "validation_grid_mae": [{"mae": float(score), "params": params}
                                            for score, params in sorted(choices, key=lambda x: x[0])],
                   "interval_method": "horizon-specific finite-sample 90th percentile absolute validation residual",
                   "interval_nominal_level": 0.90,
                   "interpretation": "Empirical uncertainty interval; coverage can shift under drift.",
                   "split_note": "Chronological split boundaries; origins whose targets cross a boundary are excluded."}
    METRICS_PATH.write_text(json.dumps(metrics_doc, indent=2))
    prediction_frame = pd.DataFrame(prediction_rows)
    prediction_frame["model_version"] = model_version
    prediction_frame.to_parquet(TEST_PREDICTIONS_PATH, index=False)
    return metrics_doc


def load_bundle(path: Path | None = None) -> dict:
    path = path or MODEL_PATH
    if not path.exists():
        raise FileNotFoundError("Weekly forecast model is unavailable. Run python -m src.upgrade.forecast --train.")
    manifest_path = MODEL_MANIFEST_PATH if path == MODEL_PATH else path.with_name(path.stem + ".manifest.json")
    if not manifest_path.exists():
        raise ValueError("Forecast artifact manifest is unavailable; retrain and save the versioned bundle.")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if _sha(path) != manifest.get('model_sha256'):
        raise ValueError('Forecast artifact hash mismatch; refusing to deserialize.')
    bundle = joblib.load(path)
    if (bundle.get("feature_order") != FEATURES or bundle.get("max_horizon") != MAX_HORIZON
            or bundle.get("feature_contract") != FEATURE_CONTRACT):
        raise ValueError("Forecast artifact contract mismatch.")
    if (_sha(path) != manifest.get("model_sha256")
            or manifest.get("model_version") != bundle.get("model_version")
            or manifest.get("feature_contract") != FEATURE_CONTRACT
            or manifest.get("feature_order") != FEATURES
            or int(manifest.get("max_horizon", 0)) != MAX_HORIZON):
        raise ValueError("Forecast artifact does not match its saved manifest or model hash.")
    return bundle


def forecast_week(target_week: str | date, origin_week: str | date | None = None,
                  series: pd.Series | None = None, bundle: dict | None = None,
                  now: datetime | None = None) -> dict:
    series = weekly_series() if series is None else series
    bundle = load_bundle() if bundle is None else bundle
    target = pd.Timestamp(target_week).normalize()
    if target.dayofweek != 0:
        raise ValueError("Target week must start on Monday.")
    origin = pd.Timestamp(origin_week).normalize() if origin_week else pd.Timestamp(series.index.max())
    latest_origin = pd.Timestamp(series.index.max())
    if origin.dayofweek != 0:
        raise ValueError("Forecast origin must be a Monday.")
    if origin not in series.index:
        raise ValueError(
            f"Origin {origin.date()} is not in the currently selected data. "
            f"Latest available complete week starts {latest_origin.date()}. "
            "Use the latest origin, or sync the newer data snapshot first."
        )
    if origin != latest_origin:
        raise ValueError("Current forecasts must use the latest available observed week as origin.")
    horizon = int((target - origin).days // 7)
    if target <= origin or horizon < 1 or horizon > bundle["max_horizon"]:
        raise ValueError(f"Choose a target week 1–{bundle['max_horizon']} weeks after origin {origin.date()}.")
    x = pd.DataFrame([_features(series, len(series) - 1, horizon)], columns=bundle["feature_order"])
    point = max(0.0, float(bundle["model"].predict(x)[0]))
    radius = float(bundle["residual_radii"][horizon])
    seasonal = float(series.iloc[-53 + horizon]) if len(series) >= 53 - horizon else None
    utc_now, local_today = _clock_values(now)
    current_week = week_start_for(local_today)
    forecast_status = "future" if target > current_week else ("current_week_started" if target == current_week else "historical_replay")
    return {"origin": origin.date().isoformat(), "target_week": target.date().isoformat(),
            "target_end": (target + pd.offsets.Day(6)).date().isoformat(), "horizon": horizon,
            "estimate": point, "lower": max(0.0, point - radius), "upper": point + radius,
            "seasonal_naive": seasonal, "last_value_baseline": float(series.iloc[-1]),
            "model_version": bundle.get("model_version", "unversioned"),
            "forecast_status": forecast_status, "issued_at_utc": utc_now.isoformat()}


def forecast_for_date(selected_date: str | date | pd.Timestamp, series: pd.Series | None = None,
                      bundle: dict | None = None, now: datetime | None = None) -> dict:
    """Forecast the Monday–Sunday week containing a selected calendar date."""
    result = forecast_week(week_start_for(selected_date), series=series, bundle=bundle, now=now)
    result["selected_date"] = pd.Timestamp(selected_date).date().isoformat()
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--train", action="store_true", help="Train, backtest and save artifacts.")
    group.add_argument("--evaluate", action="store_true", help="Print saved chronological test metrics.")
    parser.add_argument("--origin", help="Forecast origin Monday YYYY-MM-DD; defaults to the latest available week.")
    parser.add_argument("--horizon", type=int, help="Forecast horizon, 1–8 weeks.")
    args = parser.parse_args()
    if args.train and args.evaluate:
        parser.error("Choose either --train or --evaluate.")
    if args.train:
        print(json.dumps(train_and_evaluate(), indent=2))
    elif args.evaluate:
        path = METRICS_PATH
        print(path.read_text() if path.exists() else "No evaluation artifact; train first.")
    else:
        if not args.horizon:
            parser.error("Forecasting requires --horizon (1–8); --origin is optional.")
        series = weekly_series()
        origin = pd.Timestamp(args.origin) if args.origin else pd.Timestamp(series.index.max())
        target = origin + pd.offsets.Week(args.horizon)
        try:
            print(json.dumps(forecast_week(target.date(), origin.date(), series=series), indent=2))
        except ValueError as exc:
            parser.error(str(exc))


if __name__ == "__main__":
    main()
