# Future crime volume forecasting

## Why the existing forecast ended in November

The Chicago snapshot contains incident timestamps through **November 1, 2026**. Cleaning excludes incomplete final weeks, and the weekly panel therefore ends at the Monday origin **October 26, 2026**. Its shifted target is the week starting **November 2, 2026**, for which no label is present. The app's sidebar selects origins from `app_table.parquet`, so it could not select any later origin.

This date cutoff is a data/export limitation. The existing saved LightGBM is a classifier for next-week ordinal cell risk; it is not a count forecaster and its feature rows are generated only for panel weeks. Extending the date picker would not make it forecast future incident volume.

## New inference path

`src.forecast` trains cached daily and weekly citywide count regressors from the incident-level snapshot, constructs lag and rolling-window features using observations available at each origin, and recursively feeds each estimate into the next step. Daily forecasts support up to 365 days from the latest observation; weekly forecasts support up to 52 weeks. Monthly and custom intervals sum daily estimates. The target interval is never read from crime records.

The “Predict a Cell” page adds compact daily, weekly, monthly, and custom-range controls. It distinguishes the last observed date from the forecast origin and selected dates, shows an empirical error band, prior-year incident demand, and a historical-share spatial map and table. That spatial summary distributes citywide volume by training-period cell averages; it is not a validated cell-level risk forecast. Existing risk-class maps, cell inspection, and human-controlled patrol planning remain intact.

## Chronological evaluation

The backtest fits on the first 70% of the daily/weekly series, uses the next 10% to choose the LightGBM/seasonal-naive blend and calibrate an absolute-error band, and recursively evaluates the final 20%. The seasonal baseline uses the count from one week earlier for daily predictions and 52 weeks earlier for weekly predictions.

Results are saved in `reports/forecast_backtest.json`. On this snapshot the LightGBM blend did not beat the seasonal baseline on final-holdout MAE or RMSE. The empirical band covered 75% of daily and 28% of weekly holdout observations; the weekly band is under-calibrated and should be treated cautiously. These scores are not a claim of operational effectiveness.
