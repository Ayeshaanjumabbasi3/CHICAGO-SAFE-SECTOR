# Phase 1 — Simple UI Check List

**Examples checked against the saved data on 3 December 2026.** Dates change when new data is synced. The app calculates its dates from the data and today's date.

## Before you start

1. Open a terminal in the `ai` folder.
2. Start the app:

   ```bash
   streamlit run app.py
   ```

3. Open the link shown in the terminal. There are two citywide forecasting tools: the original four-option filter on **Predict a Cell**, and the new direct weekly forecast on **Overview**. They use different data cutoffs and forecast origins.

## Check the data card

1. Open **Overview** in the left menu.
2. Find the **Data freshness** card above the citywide forecast.
3. Check that you can read:
   - City of Chicago Data Portal and dataset ID `ijzp-q8t2`.
   - Latest complete week: **9–15 November 2026**.
   - Dataset age: **18 days** on the example date.
   - Last saved synchronization: **3 December 2026, 05:37 UTC**.
   - Status and 14-day reporting delay.
   - 817 H3 map cells and the included incident types.
4. The number fetched should show **21,934** for this saved sync. Inserted, revised and duplicate counts may say **Unavailable** for this older saved record. That is expected; those counts were not stored at the time.
5. A past successful sync does not mean the portal is online right now.

**Error signs:** The data card is missing, its important text is cut off, the latest week is shown as a week that is only eligible but not actually present, or it says the source is online just because it synced in the past.

**Screenshot:** Capture the whole Data freshness card, including its warning/status and the Refresh Dataset button.

## Check a future weekly forecast

1. Stay on **Overview**.
2. Open **Citywide incident-volume forecast · research estimate**. It should already be expanded.
3. Open **Forecast target date** and select **15 December 2026**.
4. Check that the result shows:
   - Selected date: 15 December 2026.
   - Citywide forecast origin: 9 November 2026.
   - Target week: 14–20 December 2026.
   - Horizon: 5 weeks.
   - A count estimate, lower bound and upper bound.
   - Last-value and seasonal-naive comparisons.
   - A model version and separate issue/snapshot times.
5. The graph should show blue historical counts, gold model forecasts and a shaded uncertainty area. Move the mouse over the graph to see dates and values.

For this saved model version, an example estimate for that week is about **1,222** incidents, with an empirical interval of about **1,022–1,422**. Small differences can occur if the model or data snapshot changes. These are estimates, not actual future counts.

**Error signs:** It shows no forecast, a date before the origin, a prediction without a model version, a blank uncertainty range, or values described as guaranteed.

**Screenshot:** Capture the selected date, forecast summary and the history/forecast graph. A second screenshot of the baseline comparison table is useful.

## Check the supported dates

For the saved origin on 3 December 2026:

- The first selectable future date should be **7 December 2026**.
- The last selectable date should be **10 January 2027**.
- **1 January 2027** should be selectable and map to the week starting 28 December 2026.
- A date after **10 January 2027** should be unavailable in the date picker. It must not create a prediction.
- The current week (week starting 30 November) is already in progress, so the prospective weekly selector starts at the following week.

If a fresh dataset is synced, reload the app. The origin and supported dates should update from the new observed cutoff.

**Screenshot:** Capture the date picker while showing the first and last supported date, then capture an out-of-range date attempt if the UI permits it.

## Check the four forecast filters

1. Open **Predict a Cell** in the left menu.
2. Scroll to **Crime volume forecast**.
3. Choose **Daily**. Select **4 December 2026** (tomorrow on the example date), then click **Generate forecast**. A count, low/high historical error band, selected date, latest observation, forecast origin and issue time should appear.
4. Choose **Weekly**. Select the week containing **7 December 2026**, then click **Generate forecast**. The selected period should be **7–13 December**.
5. Choose **Monthly**. Select **January 2027**, then click **Generate forecast**. The period should be **1–31 January 2027**.
6. Choose **Custom range**. Set start to **15 December 2026** and end to **21 December 2026**, then click **Generate forecast**. The output should cover just those dates.
7. Try a future date in January 2027. It should be inside the saved daily model's supported range. Dates past the model horizon should be unavailable.

This older recursive model uses daily incident history through **1 November 2026**. It forecasts forward across the gap; it does not need actual records for the selected future dates. Its weekly origin is the Monday-start week **26 October 2026**. This is separate from the Overview model's 9 November origin.

**Error signs:** The form uses a past date, a weekly selection includes a partial current week, the monthly selection starts in a month already underway, a future target requires records to exist, or the issue time is missing for a newly generated result.

**Screenshot:** Capture each mode with its selected dates and forecast result. Keep the latest observation/origin labels visible.

## Check the older model's performance warning

1. On **Predict a Cell**, open **Chronological backtest** below the generated volume forecast.
2. Check the Daily and Weekly rows against their Seasonal baseline columns.
3. The saved result is weaker than the seasonal baseline on both MAE and RMSE. The error-band coverage is also below its nominal 90%: about **75% daily** and **28% weekly**.
4. The app should present this as a limitation, not claim the model is more accurate than the baseline.

**Screenshot:** Capture the backtest rows and the note describing the baseline result.

## Check two dates in the same week

1. In the forecast date picker, choose **7 December 2026** and note the week, horizon, estimate and bounds.
2. Choose **13 December 2026**.
3. Both dates should map to the same week, use the same horizon and show the same forecast values if the model and data have not changed.

**Error signs:** The selected dates map to different target weeks or produce different values for the same weekly target and model version.

**Screenshot:** Capture both selections. Keep the origin and model version visible for comparison.

## Check the model comparison

1. In the forecast section, open **Historical test performance by horizon**.
2. Check that there are eight rows, one for each weekly horizon.
3. Look for readable numbers in MAE, RMSE, WAPE, interval coverage, interval width and both baseline MAE columns. There should be no raw JSON text.
4. The model can be worse than a baseline. In the saved results it is worse than the last-value baseline at horizons 1–4. The page should show that honestly.

**Error signs:** Missing horizons, dictionaries printed in cells, all horizons marked better, or a claimed “accuracy” percentage for this count regression.

**Screenshot:** Capture the whole eight-horizon table and comparison chart.

## Check Refresh Dataset

This button contacts the Chicago public data portal and may update the active data snapshot.

1. On **Overview**, click **Refresh Dataset** once.
2. Wait for the spinner to finish.
3. Check for a success message, a no-new-data message, or a clear failure message.
4. If it succeeds, the observed cutoff, snapshot and forecast origin should match the newly saved data. If it fails, the previous data should remain available and the card should say that the latest attempt failed.
5. The app does not refresh itself in the background. An operator must click the button or configure an external scheduler.

**Error signs:** The app says success but the source failed, the data disappears after failure, a sync runs every time the page refreshes, or the timestamp changes without a real sync.

**Screenshot:** Capture the final message and the updated data card. Do not include private terminal credentials if any are configured.

## Important limits

- Overview's new direct model forecasts **weekly** totals for up to eight weeks. A date in its picker maps to its full Monday–Sunday week.
- Predict a Cell has Daily, Weekly, Monthly and Custom range modes. Monthly and custom totals sum daily model estimates.
- The older daily/weekly recursive model did worse than its seasonal baseline in the saved test and its uncertainty coverage was low. Treat its results cautiously.
- Forecast estimates are not actual observations, guaranteed results, or automatic patrol instructions.
- The original classifier's sidebar forecast origin is separate from the citywide model's origin.
