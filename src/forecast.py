"""Recursive citywide incident-volume forecasts from observed daily and weekly counts."""

from functools import lru_cache
import argparse
import json
from pathlib import Path
from datetime import datetime, timezone
import joblib

import lightgbm as lgb
import numpy as np
import pandas as pd

from src.config import PROC


MAX_DAILY_HORIZON = 365
MAX_WEEKLY_HORIZON = 52
INCIDENT_LEDGER = PROC.parent / "upgrade" / "incident_ledger.parquet"


def _feature_row(history, target, cadence):
    values = np.asarray(history, dtype="float64")
    if cadence == "daily":
        lags, windows = (1, 7, 14, 28, 364), (7, 28, 91, 364)
        day = target.dayofyear
        calendar = [target.dayofweek, np.sin(2*np.pi*day/365.25), np.cos(2*np.pi*day/365.25)]
    else:
        lags, windows = (1, 4, 12, 52), (4, 12, 26, 52)
        week = int(target.isocalendar().week)
        calendar = [target.dayofweek, np.sin(2*np.pi*week/52.18), np.cos(2*np.pi*week/52.18)]
    out = [values[-lag] if len(values) >= lag else 0.0 for lag in lags]
    out.extend(float(np.mean(values[-window:])) if len(values) >= window else float(np.mean(values))
               for window in windows)
    out.extend(calendar)
    return out


def _train(series, cadence):
    minimum = 400 if cadence == "daily" else 104
    if len(series) < minimum:
        raise ValueError(f"Need at least {minimum} observed {cadence} periods to forecast.")
    lags = (1, 7, 14, 28, 364) if cadence == "daily" else (1, 4, 12, 52)
    first = max(lags)
    split = max(first + 1, int(len(series) * 0.8))
    x, y = [], []
    for idx in range(first, len(series)):
        x.append(_feature_row(series[:idx], series.index[idx], cadence))
        y.append(float(series.iloc[idx]))
    x, y = np.asarray(x), np.asarray(y)
    cut = split - first
    if cut < 20:
        cut = max(1, len(y) - 52)
    calibration = lgb.LGBMRegressor(objective="poisson", n_estimators=300, learning_rate=.03,
                                    num_leaves=15, min_child_samples=20, verbosity=-1,
                                    random_state=42, n_jobs=2)
    calibration.fit(x[:cut], y[:cut])
    validation_prediction = calibration.predict(x[cut:])
    target_positions = np.arange(first + cut, first + len(y))
    seasonal_lag = 7 if cadence == 'daily' else 52
    seasonal = np.asarray([series.iloc[max(0, position-seasonal_lag)] for position in target_positions])
    weights = (0.0, .25, .5, .75, 1.0)
    weight = min(weights, key=lambda w: np.mean(np.abs(y[cut:] - (w*validation_prediction+(1-w)*seasonal))))
    residual = np.abs(y[cut:] - (weight*validation_prediction+(1-weight)*seasonal))
    interval_error = float(np.quantile(residual, .9))
    model = lgb.LGBMRegressor(objective="poisson", n_estimators=300, learning_rate=.03,
                              num_leaves=15, min_child_samples=20, verbosity=-1,
                              random_state=42, n_jobs=2)
    model.fit(x, y)
    return model, interval_error, weight


def historical_series():
    """Load daily history, preferring the incident ledger maintained by sync."""
    aggregate = PROC.parent / "upgrade" / "daily_counts.parquet"
    source = INCIDENT_LEDGER if INCIDENT_LEDGER.exists() else (aggregate if aggregate.exists() else PROC / "crimes_clean.parquet")
    observed = _historical_series(str(source), source.stat().st_mtime_ns, source.stat().st_size).copy()
    if source == INCIDENT_LEDGER and aggregate.exists() and source.parent == aggregate.parent:
        base = _historical_series(str(aggregate), aggregate.stat().st_mtime_ns, aggregate.stat().st_size).copy()
        if observed.empty or observed.index.min() > base.index.min():
            # A sanitized installation can acquire only recent incident records.
            # Keep its older aggregate history, and reconstruct a week only when
            # its ledger count reconciles with the published complete snapshot.
            from src.upgrade.data_sync import read_snapshot
            weekly, _ = read_snapshot(aggregate.parent / "weekly_counts.parquet",
                                      aggregate.parent / "data_manifest.json")
            weekly = weekly.set_index(pd.to_datetime(weekly.week_start))["count"]
            ledger_totals = observed.resample("W-MON", closed="left", label="left").sum()
            first = (base.index.max() + pd.Timedelta(days=1) if observed.empty else
                     observed.index.min() - pd.Timedelta(days=observed.index.min().dayofweek))
            for week, total in weekly.loc[first:].items():
                if float(ledger_totals.get(week, 0)) != float(total):
                    if week > base.index.max():
                        raise ValueError("New daily observations do not reconcile with the published weekly snapshot.")
                    continue
                dates = pd.date_range(week, periods=7, freq="D")
                base = base.reindex(base.index.union(dates))
                base.loc[dates] = observed.reindex(dates, fill_value=0).values
            base = base.sort_index()
            if base.isna().any() or len(base) != len(pd.date_range(base.index.min(), base.index.max(), freq="D")):
                raise ValueError("Merged daily history contains unavailable dates.")
            base.index.name = "date"
            return base
    if observed.empty:
        raise ValueError("No observed daily data available.")
    return observed


@lru_cache(maxsize=2)
def _historical_series(source, modified, size):
    if Path(source).name == "daily_counts.parquet":
        frame = pd.read_parquet(source)
        values = frame.set_index(pd.to_datetime(frame["date"]))["count"].sort_index()
        if values.index.has_duplicates or not np.isfinite(values).all() or values.lt(0).any():
            raise ValueError("Invalid offline daily aggregate.")
        if len(values) != len(pd.date_range(values.index.min(), values.index.max(), freq="D")):
            raise ValueError("Offline daily aggregate has missing dates.")
        values.index.name = "date"
        return values.astype("float64")
    frame = pd.read_parquet(source, columns=["date"])
    if frame.empty:
        return pd.Series(index=pd.DatetimeIndex([], name="date"), dtype="float64")
    frame["date"] = pd.to_datetime(frame["date"]).dt.normalize()
    daily = frame.groupby("date").size()
    daily = daily.reindex(pd.date_range(daily.index.min(), daily.index.max(), freq="D"), fill_value=0)
    daily.index.name = "date"
    return daily.astype("float64")


historical_series.cache_clear = _historical_series.cache_clear


def _saved_model(cadence):
    from src.upgrade.forecast import _sha
    path = PROC.parent.parent/'models/upgrade'/f'recursive_{cadence}.joblib'
    manifest = path.with_suffix('.manifest.json')
    if not path.exists() or not manifest.exists():
        raise ValueError('Saved recursive model unavailable. Run python -m src.forecast --train offline.')
    metadata = json.loads(manifest.read_text())
    if _sha(path) != metadata['model_sha256'] or metadata['contract'] != 'recursive-seasonal-consistent-v2':
        raise ValueError('Recursive model artifact/contract mismatch.')
    return _load_saved(str(path),metadata['model_sha256'])


@lru_cache(maxsize=4)
def _load_saved(path, digest):
    return joblib.load(path)


def _daily_model():
    return _saved_model('daily')['model_tuple']


def _weekly_model():
    daily = historical_series()
    weekly = daily.resample("W-MON", closed="left", label="left").sum()
    return weekly, _saved_model('weekly')['model_tuple']


def forecast_daily(start, end):
    start, end = pd.Timestamp(start).normalize(), pd.Timestamp(end).normalize()
    observed = historical_series()
    origin = observed.index[-1]
    if start <= origin:
        raise ValueError(f"Forecast dates must be after the latest observation ({origin:%d %b %Y}).")
    horizon = (end - origin).days
    if end < start or horizon > MAX_DAILY_HORIZON:
        raise ValueError(f"Choose a future date within {MAX_DAILY_HORIZON} days of the latest observation.")
    model, error, weight = _daily_model()
    history = observed.tolist()
    dates = pd.date_range(origin + pd.Timedelta(days=1), end, freq="D")
    result = []
    for day in dates:
        learned = float(model.predict([_feature_row(history, day, "daily")])[0])
        seasonal = history[-7]
        estimate = max(0.0, weight*learned+(1-weight)*seasonal)
        result.append(estimate)
        history.append(estimate)
    generated = pd.Series(result, index=dates)
    selected = generated.loc[start:end]
    if selected.empty:
        raise ValueError("The selected forecast period does not contain any future dates.")
    scale = np.sqrt(len(selected))
    return {"origin": origin, "target_start": start, "target_end": end,
            "volume": float(selected.sum()), "lower": max(0.0, float(selected.sum()-error*scale)),
            "upper": float(selected.sum()+error*scale), "horizon": horizon,
            "cadence": "daily", "daily": selected}


def forecast_weekly(start, end):
    start, end = pd.Timestamp(start).normalize(), pd.Timestamp(end).normalize()
    observed, (model, error, weight) = _weekly_model()
    origin = observed.index[-1]
    first_monday = start - pd.Timedelta(days=start.dayofweek)
    last_monday = end - pd.Timedelta(days=end.dayofweek)
    horizon = int((last_monday-origin).days // 7)
    if first_monday <= origin or last_monday < first_monday or horizon > MAX_WEEKLY_HORIZON:
        raise ValueError(f"Choose future weeks within {MAX_WEEKLY_HORIZON} weeks of the latest observation ({origin:%d %b %Y}).")
    history = observed.tolist()
    weeks = pd.date_range(origin + pd.Timedelta(days=7), last_monday, freq="W-MON")
    result = []
    for week in weeks:
        learned = float(model.predict([_feature_row(history, week, "weekly")])[0])
        seasonal = history[-52]
        estimate = max(0.0, weight*learned+(1-weight)*seasonal)
        result.append(estimate)
        history.append(estimate)
    generated = pd.Series(result, index=weeks)
    selected = generated.loc[first_monday:last_monday]
    total = float(selected.sum())
    return {"origin": origin, "target_start": start, "target_end": end, "volume": total,
            "lower": max(0.0, total-error*np.sqrt(len(selected))),
            "upper": total+error*np.sqrt(len(selected)), "horizon": horizon,
            "cadence": "weekly", "weekly": selected}


def forecast_period(start, end, cadence):
    if cadence == "daily":
        return forecast_daily(start, end)
    if cadence == "weekly":
        return forecast_weekly(start, end)
    if cadence == "monthly":
        result = forecast_daily(start, end)
        result["cadence"] = "monthly"
        result["model_cadence"] = "daily"
        return result
    if cadence == "custom":
        result = forecast_daily(start, end)
        result["cadence"] = "custom"
        result["model_cadence"] = "daily"
        return result
    raise ValueError("Choose Daily, Weekly, Monthly, or Custom range.")


def chronological_backtest(cadence="daily"):
    """Use the production fit recipe on an earlier prefix; test within UI horizon."""
    series=historical_series()
    if cadence=='weekly':
        series=series.resample('W-MON',closed='left',label='left').sum()
        lag, maximum=52,MAX_WEEKLY_HORIZON
    elif cadence=='daily':
        lag,maximum=7,MAX_DAILY_HORIZON
    else:
        raise ValueError('Backtest cadence must be daily or weekly.')
    cut=int(len(series)*.8)
    # _train performs its own chronological validation only inside this prefix.
    model,error,weight=_train(series.iloc[:cut],cadence)
    stop=min(len(series),cut+maximum)
    history=series.iloc[:cut].tolist(); baseline_history=history.copy()
    rows=[]
    for idx in range(cut,stop):
        learned=float(model.predict([_feature_row(history,series.index[idx],cadence)])[0])
        point=max(0.,weight*learned+(1-weight)*history[-lag])
        baseline=float(baseline_history[-lag])
        rows.append(dict(target=series.index[idx],actual=float(series.iloc[idx]),pred=point,baseline=baseline,
                         lower=max(0.,point-error),upper=point+error))
        history.append(point);baseline_history.append(baseline)
    frame=pd.DataFrame(rows)
    errors=frame.actual-frame.pred;baseline_errors=frame.actual-frame.baseline
    frame.to_parquet(PROC.parent.parent/'reports/upgrade'/f'recursive_{cadence}_test.parquet',index=False)
    return dict(cadence=cadence,origin=str(series.index[cut-1].date()),holdout_periods=len(frame),
                model_mae=float(errors.abs().mean()),model_rmse=float(np.sqrt((errors**2).mean())),
                seasonal_baseline_mae=float(baseline_errors.abs().mean()),seasonal_baseline_rmse=float(np.sqrt((baseline_errors**2).mean())),
                calibrated_error_band_coverage=float(frame.actual.between(frame.lower,frame.upper).mean()),
                mean_interval_width=float((frame.upper-frame.lower).mean()),wape=float(errors.abs().sum()/frame.actual.sum()),
                mixture_weight=weight,method='Production fit recipe on pre-test prefix; internal chronological validation only; recursive baseline and model; evaluated only within supported horizon')


def evaluate_saved_recipe():
    reports={cadence:chronological_backtest(cadence) for cadence in ['daily','weekly']}
    folder=PROC.parent.parent/'reports/upgrade'
    (folder/'recursive_backtest_v2.json').write_text(json.dumps(reports,indent=2))
    daily=pd.read_parquet(folder/'recursive_daily_test.parquet')
    error=float((daily.upper-daily.pred).iloc[0])
    groups=[]
    for period,part in daily.groupby(daily.target.dt.to_period('M')):
        if len(part)==period.days_in_month:groups.append(('Monthly',part))
    for length in [7,14,30]:
        for start in range(0,len(daily)-length+1,length):groups.append((f'Custom {length} days',daily.iloc[start:start+length]))
    rows=[]
    for mode,part in groups:
        point=float(part.pred.sum()); radius=error*np.sqrt(len(part))
        rows.append(dict(mode=mode,start=str(part.target.min().date()),end=str(part.target.max().date()),
                         actual=float(part.actual.sum()),pred=point,baseline=float(part.baseline.sum()),lower=max(0.,point-radius),upper=point+radius))
    aggregates=pd.DataFrame(rows)
    aggregates.to_parquet(folder/'recursive_aggregate_test.parquet',index=False)
    metrics=[]
    for mode,part in aggregates.groupby('mode'):
        errors=part.actual-part.pred
        metrics.append(dict(mode=mode,n=len(part),mae=float(errors.abs().mean()),rmse=float(np.sqrt((errors**2).mean())),
                            wape=float(errors.abs().sum()/part.actual.sum()),coverage=float(part.actual.between(part.lower,part.upper).mean()),
                            baseline_mae=float((part.actual-part.baseline).abs().mean()),mean_interval_width=float((part.upper-part.lower).mean())))
    (folder/'recursive_aggregate_metrics.json').write_text(json.dumps({'results':metrics,'limitation':'One historical forecast origin; nested period groups are dependent. Aggregate bands use heuristic square-root scaling; no guaranteed joint coverage.'},indent=2))
    return reports


def train_saved_models():
    """Explicit offline correction of legacy runtime training and lag mismatch."""
    from src.upgrade.forecast import _sha
    daily=historical_series()
    source=INCIDENT_LEDGER if INCIDENT_LEDGER.exists() else PROC/'crimes_clean.parquet'
    output=PROC.parent.parent/'models/upgrade'
    reports={}
    for cadence in ['daily','weekly']:
        series=daily if cadence=='daily' else daily.resample('W-MON',closed='left',label='left').sum()
        model_tuple=_train(series,cadence)
        path=output/f'recursive_{cadence}.joblib'
        contract='recursive-seasonal-consistent-v2'
        bundle={'model_tuple':model_tuple,'contract':contract,'cadence':cadence,'trained_through':str(series.index[-1].date())}
        joblib.dump(bundle,path)
        manifest={k:v for k,v in bundle.items() if k!='model_tuple'}
        manifest.update(model_sha256=_sha(path),dataset_sha256=_sha(source),created_at_utc=datetime.now(timezone.utc).isoformat(),
                        model_version=_sha(path)[:16],feature_count=len(_feature_row(series,series.index[-1],cadence)),
                        target='next aggregate observed period count',n_observations=len(series),
                        note='Legacy recursive research model; aggregate interval sqrt scaling is heuristic, not calibrated joint coverage.')
        path.with_suffix('.manifest.json').write_text(json.dumps(manifest,indent=2))
        reports[cadence]=chronological_backtest(cadence)
    (PROC.parent.parent/'reports/upgrade/recursive_backtest_v2.json').write_text(json.dumps(reports,indent=2))
    _load_saved.cache_clear()
    return reports


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--train',action='store_true')
    parser.add_argument('--evaluate',action='store_true')
    args=parser.parse_args()
    if args.train:
        print(json.dumps(train_saved_models(),indent=2))
    if args.evaluate:
        print(json.dumps(evaluate_saved_recipe(),indent=2))
