"""Offline contextual research; never changes the production forecast bundle.

NOAA GHCN daily values are tenths of Celsius/mm. Import only quality-approved
TMAX/TMIN/PRCP. Without archived vintages, available_at is the download time,
not an invented historical release date. Such data is descriptive only until
an origin at which it was actually available; no backdated weather experiments.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import platform

import joblib
import numpy as np
import pandas as pd
import sklearn
from pandas.tseries.holiday import USFederalHolidayCalendar

from . import forecast as f

CALENDAR = ["month", "season", "iso_week", "holiday_count"]
WEATHER = ["temperature_c", "precipitation_mm"]
NOAA_URL = "https://www.ncei.noaa.gov/pub/data/ghcn/daily/by_station/USW00094846.csv.gz"
OPM_URL = "https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/"


def calendar_features(weeks):
    weeks = pd.DatetimeIndex(pd.to_datetime(weeks)).as_unit("ns").normalize()
    if weeks.empty or (weeks.dayofweek != 0).any():
        raise ValueError("Provide nonempty Monday-start weeks.")
    holidays = USFederalHolidayCalendar().holidays(weeks.min(), weeks.max() + pd.offsets.Day(6))
    return pd.DataFrame({"week_start": weeks, "month": weeks.month,
                         "season": (weeks.month % 12 // 3) + 1,
                         "iso_week": weeks.isocalendar().week.to_numpy(dtype=int),
                         "holiday_count": [int(((holidays >= w) & (holidays < w + pd.offsets.Day(7))).sum()) for w in weeks]})


def aggregate_weather(daily):
    """Require all seven daily measurements per variable; never fill gaps."""
    frame = daily.copy()
    frame["date"] = pd.to_datetime(frame.date).dt.normalize()
    frame["available_at"] = pd.to_datetime(frame.available_at, utc=True)
    if frame.date.duplicated().any() or frame[["date", "available_at"]].isna().any().any():
        raise ValueError("Weather dates must be unique and availability must be known.")
    observed_end = (frame.date + pd.offsets.Day(1)).dt.tz_localize(f.CHICAGO).dt.tz_convert("UTC")
    if (frame.available_at < observed_end).any():
        raise ValueError("Daily observations cannot be available before the day ends.")
    for col in WEATHER:
        frame[col] = pd.to_numeric(frame[col], errors="raise")
        if np.isinf(frame[col]).any():
            raise ValueError("Infinite weather measurements are invalid.")
    if (frame.precipitation_mm.dropna() < 0).any():
        raise ValueError("Precipitation cannot be negative.")
    frame["week_start"] = frame.date - pd.to_timedelta(frame.date.dt.dayofweek, unit="D")
    rows = []
    for week, part in frame.groupby("week_start", sort=True):
        rows.append({"week_start": week, "observed_through": part.date.max(),
                     "available_at": part.available_at.max(),
                     "temperature_c": part.temperature_c.mean() if part.temperature_c.count() == 7 else np.nan,
                     "precipitation_mm": part.precipitation_mm.sum() if part.precipitation_mm.count() == 7 else np.nan,
                     "temperature_missing_days": 7 - int(part.temperature_c.count()),
                     "precipitation_missing_days": 7 - int(part.precipitation_mm.count())})
    return pd.DataFrame(rows)


def import_noaa(path, downloaded_at):
    """Read NOAA's documented headerless by-station CSV, rejecting quality flags."""
    raw = pd.read_csv(path, header=None, names=["station", "date", "element", "value", "mflag", "qflag", "sflag", "time"],
                      dtype={"station": str, "date": str}, low_memory=False)
    raw = raw[raw.station.eq("USW00094846") & raw.element.isin(["TMAX", "TMIN", "PRCP"])].copy()
    if raw.empty:
        raise ValueError("No Chicago O'Hare TMAX/TMIN/PRCP records found.")
    raw.loc[raw.qflag.notna() | raw.value.eq(-9999), "value"] = np.nan
    if raw.duplicated(["date", "element"]).any():
        raise ValueError("Duplicate NOAA station/date/element records.")
    wide = raw.pivot(index="date", columns="element", values="value").reindex(columns=["TMAX", "TMIN", "PRCP"])
    dates = pd.to_datetime(wide.index, format="%Y%m%d")
    daily = pd.DataFrame({"date": dates, "temperature_c": ((wide.TMAX + wide.TMIN) / 20).to_numpy(),
                          "precipitation_mm": (wide.PRCP / 10).to_numpy(), "available_at": downloaded_at})
    # Keep the documented study interval; a partial latest day is never imported.
    cutoff = pd.Timestamp(downloaded_at).tz_convert(f.CHICAGO).tz_localize(None).normalize()
    return aggregate_weather(daily[(daily.date >= "2018-01-01") & (daily.date < cutoff)])


def weather_at_origin(weather, origin):
    """Only the preceding complete week, known by origin Monday 00:00 Chicago.

    Exact lag prevents arbitrarily old weather being carried through long gaps.
    """
    origin = pd.Timestamp(origin).normalize()
    cutoff = origin.tz_localize(f.CHICAGO).tz_convert("UTC")
    eligible = weather[(pd.to_datetime(weather.week_start) == origin - pd.offsets.Day(7)) &
                       (pd.to_datetime(weather.available_at, utc=True) <= cutoff)]
    if eligible.empty:
        return {name: np.nan for name in WEATHER}
    return {name: float(eligible.iloc[-1][name]) for name in WEATHER}


def prepare(noaa_path=None, downloaded_at=None):
    series = f.weekly_series()
    now = datetime.now(timezone.utc).isoformat()
    weeks = pd.date_range(series.index.min(), pd.Timestamp(series.index.max()).as_unit("ns") + pd.offsets.Day(7 * f.MAX_HORIZON), freq="W-MON")
    frame = calendar_features(weeks)
    sources = {"prepared_at_utc": now, "calendar": {"source": OPM_URL, "status": "available",
               "rules": "Observed US federal holidays; Juneteenth from 2021. Season 1 winter, 2 spring, 3 summer, 4 autumn.",
               "start": str(weeks.min().date()), "end": str(weeks.max().date()), "missing_percent": float(frame[CALENDAR].isna().mean().mean() * 100)},
               "weather": {"source": NOAA_URL, "station": "USW00094846", "location": "Chicago O'Hare International Airport",
               "status": "unavailable", "reason": "No local NOAA observations supplied. Import a verified NOAA file to enable descriptive weather trends; no weather values substituted.",
               "units": "temperature Celsius; precipitation mm", "downloaded_at": None,
               "availability": "Actual download timestamp unless independently archived release timestamps are supplied. No historical release dates inferred."},
               "optional": [{"source": "https://data.cityofchicago.org/Service-Requests/311-Service-Requests/v6vf-nfxy",
                             "status": "not integrated", "reason": "311 contains service/location records; schema, license and historical completeness require review before aggregate use."},
                            {"source": "https://www.chipublicsafety.org/", "status": "not integrated",
                             "reason": "No validated machine-readable historical program exposure dataset; no individual or demographic fields imported."}]}
    if noaa_path:
        if not downloaded_at or pd.Timestamp(downloaded_at).tzinfo is None:
            raise ValueError("Provide the actual timezone-aware NOAA download timestamp.")
        weather = import_noaa(noaa_path, downloaded_at)
        if weather.empty:
            raise ValueError("No weather weeks in the study period.")
        weather.to_parquet(f.DATA_DIR / "weather_weekly.parquet", index=False)
        frame = frame.merge(weather, on="week_start", how="left", validate="one_to_one")
        sources["weather"].update(status="available for descriptive use", reason=None, downloaded_at=downloaded_at,
                                  start=str(weather.week_start.min().date()), end=str(weather.observed_through.max().date()),
                                  sha256=f._sha(Path(noaa_path)),
                                  missing_percent={c: float(weather[c].isna().mean() * 100) for c in WEATHER})
    frame.to_parquet(f.DATA_DIR / "context_weekly.parquet", index=False)
    (f.DATA_DIR / "sources.json").write_text(json.dumps(sources, indent=2))
    return sources


def experiment():
    series = f.weekly_series()
    p = f._period_indices(series)
    train = f.make_examples(series, *p["train"], *p["train"])
    valid = f.make_examples(series, *p["val"], *p["val"])
    test = f.make_examples(series, *p["test"], *p["test"])
    bundle = f.load_bundle()
    context = pd.read_parquet(f.DATA_DIR / "context_weekly.parquet")
    for part in (train, valid, test):
        cal = calendar_features(series.index[part.target.astype(int)])
        for name in CALENDAR:
            part[name] = cal[name].to_numpy()
        if set(WEATHER + ["available_at"]).issubset(context.columns):
            lagged = pd.DataFrame([weather_at_origin(context, series.index[int(i)]) for i in part.origin])
            for name in WEATHER:
                part[name] = lagged[name].to_numpy()
    variants = {"existing": f.FEATURES, "calendar": f.FEATURES + CALENDAR}
    weather_available = all(c in train and train[c].notna().any() for c in WEATHER)
    if weather_available:
        variants["calendar_weather"] = f.FEATURES + CALENDAR + WEATHER
    rows, predictions, artifacts = [], [], {}
    for name, features in variants.items():
        model = f._model(bundle["params"]).fit(pd.concat([train, valid])[features], pd.concat([train, valid]).target_count)
        pred = np.maximum(0, model.predict(test[features]))
        path = f.MODEL_DIR / f"context_experiment_{name}.joblib"
        joblib.dump({"model": model, "feature_order": features, "experimental": True}, path)
        artifacts[name] = {"path": str(path.relative_to(f.ROOT)), "sha256": f._sha(path), "features": features}
        for h in range(1, f.MAX_HORIZON + 1):
            mask = test.horizon.eq(h)
            row = {"variant": name, "horizon": h, **f._score(test.loc[mask, "target_count"], pred[mask])}
            baseline = next((r["mae"] for r in rows if r["variant"] == "existing" and r["horizon"] == h), row["mae"])
            row.update(mae_change=row["mae"] - baseline, improvement_percent=100 * (1 - row["mae"] / baseline),
                       missing_context_percent=float(test.loc[mask, features].isna().mean().mean() * 100))
            rows.append(row)
        for pos, (_, item) in enumerate(test.iterrows()):
            predictions.append({"variant": name, "horizon": int(item.horizon), "origin": series.index[int(item.origin)],
                                "target": series.index[int(item.target)], "actual": float(item.target_count), "pred": float(pred[pos])})
    report = {"status": "experimental; not approved for production", "generated_at_utc": datetime.now(timezone.utc).isoformat(),
              "production_model_version": bundle["model_version"], "params": bundle["params"], "seed": 42,
              "dataset_sha256": f._sha(f.DATA_DIR / "weekly_counts.parquet"),
              "context_sha256": f._sha(f.DATA_DIR / "context_weekly.parquet"), "artifacts": artifacts,
              "versions": {"python": platform.python_version(), "sklearn": sklearn.__version__},
              "splits": {k: {"start": str(series.index[a].date()), "end": str(series.index[b-1].date())} for k,(a,b) in p.items()},
              "method": "Production-selected parameters held fixed, fit train+validation; identical held-out rolling origins for every variant. Historical incident availability assumed as in Phase 1; no test tuning.",
              "weather_experiment": "executed" if weather_available else "unavailable: no weather with verified availability at training origins",
              "results": rows}
    pd.DataFrame(predictions).to_parquet(f.REPORT_DIR / "context_predictions.parquet", index=False)
    (f.REPORT_DIR / "context_ablation.json").write_text(json.dumps(report, indent=2))
    return report


def render_comparison():
    import streamlit as st
    import altair as alt
    path = f.REPORT_DIR / "context_ablation.json"
    if not path.exists():
        st.info("Contextual model comparison unavailable. Run the offline context experiment.")
        return
    try:
        report = json.loads(path.read_text())
        table = pd.DataFrame(report["results"])
        required = {"variant", "horizon", "wape", "mae", "improvement_percent"}
        if not required.issubset(table.columns):
            raise ValueError("Missing comparison columns")
    except (OSError, ValueError, KeyError) as exc:
        st.warning(f"Contextual model comparison unavailable: {exc}")
        return
    table["WAPE (%)"] = table.wape * 100
    st.caption(report["status"])
    st.dataframe(table.drop(columns="wape").rename(columns={"variant": "Features", "horizon": "Horizon", "n": "Test observations", "mae": "MAE", "rmse": "RMSE", "mae_change": "MAE change", "improvement_percent": "Improvement (%)", "missing_context_percent": "Missing features (%)"}), hide_index=True)
    st.altair_chart(alt.Chart(table).mark_line(point=True).encode(x="horizon:O", y=alt.Y("mae:Q", title="Held-out MAE (incidents)"), color="variant:N", tooltip=["variant", "horizon", "mae", "improvement_percent"]))
    st.caption(report["weather_experiment"])


def render():
    import streamlit as st
    from . import enabled
    if not enabled("context"):
        return
    with st.expander("Contextual Data Analysis"):
        try:
            sources = json.loads((f.DATA_DIR / "sources.json").read_text())
            for name in ("calendar", "weather"):
                meta = sources[name]
                st.write(f"**{name.title()}: {meta['status']}**")
                st.caption(meta["source"])
                st.write(f"Coverage: {meta.get('start', 'unavailable')} to {meta.get('end', 'unavailable')}. Last update: {meta.get('downloaded_at', sources['prepared_at_utc']) or 'unavailable'}")
                missing = meta.get("missing_percent")
                if isinstance(missing, dict):
                    st.dataframe(pd.DataFrame([{"Variable": k, "Missing (%)": v} for k,v in missing.items()]), hide_index=True)
                else:
                    st.write(f"Missing observations (%): {missing if missing is not None else 'unavailable'}")
                if meta.get("reason"):
                    st.info(meta["reason"])
            selected = st.session_state.get("upgrade_target_date", st.session_state.get("upgrade_forecast_target"))
            if selected is None:
                selected = f.forecast_window(f.weekly_series().index.max())["earliest_supported_date"]
            week = f.week_start_for(selected)
            st.caption(f"Calendar for selected forecast week: {week.date()}; seasons: 1 winter, 2 spring, 3 summer, 4 autumn.")
            st.dataframe(calendar_features([week]), hide_index=True)
            data = pd.read_parquet(f.DATA_DIR / "context_weekly.parquet")
            if set(WEATHER).issubset(data.columns):
                for col in WEATHER:
                    st.line_chart(data.set_index("week_start")[[col]])
            st.dataframe(pd.DataFrame(sources["optional"]), hide_index=True)
            render_comparison()
        except (OSError, ValueError, KeyError) as exc:
            st.warning(f"Contextual data unavailable: {exc}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true")
    parser.add_argument("--noaa-file", type=Path)
    parser.add_argument("--downloaded-at", help="Actual aware UTC download timestamp; never backdate")
    parser.add_argument("--experiment", action="store_true")
    args = parser.parse_args()
    if args.prepare:
        print(json.dumps(prepare(args.noaa_file, args.downloaded_at), indent=2))
    if args.experiment:
        print(json.dumps(experiment(), indent=2))


if __name__ == "__main__":
    main()
