# Final manual UI checklist — Days 1–4

Use this checklist after opening the existing app. These are steps for **you to perform**; they are not a claim that a browser check has already been completed. Automated result: 175 tests passed. The final audit report explains the remaining real-outage evidence gap.

## Start the app

Open a terminal and run:

```bash
cd /home/ayesha/Downloads/3171_Project/ai
source .venv/bin/activate
streamlit run app.py
```

Open the local URL shown in the terminal, normally `http://localhost:8501`. You do **not** need to import data or train models first. The saved models and processed data are already present. Internet is needed only if you deliberately click **Refresh Dataset**. Offline mode should keep the last valid dataset and display its age honestly.

Reference snapshot for this checklist: observed week **9–15 November 2026**; citywide origin **9 November 2026**; saved snapshot `c7db6ea9bebf4847`; last successful synchronization **3 December 2026 at 14:53:36 UTC**. Current audit date is **4 December 2026** in Pakistan; application date rules use Chicago. If you successfully refresh later, use the new displayed cutoff and dates instead of expecting these values to stay fixed.

With this snapshot, the eight direct targets start 16 Nov, 23 Nov, 30 Nov, 7 Dec, 14 Dec, 21 Dec, 28 Dec and 4 Jan. The last supported target ends **10 January 2027**. The future selector may omit historical/replay weeks; all eight are covered by automated tests. A date picker with disabled unsupported dates is working correctly. The original sidebar still shows the older classifier's historical origin; it should not be confused with the citywide origin.

For each check, mark PASS or FAIL only after performing it. Capture the suggested screenshot with the complete heading, dates and result visible. Do not use one expected fixed prediction: model values should match the selected period and artifact, and can change after a real data update. A model producing a number does not prove the future outcome will match it.

## 1. Day 1 — Overview

- [ ] PASS  [ ] FAIL
- **Open / expand:** Data freshness
- **Click:** No click needed
- **Input:** Open Overview
- **Expected:** Source names Chicago; observation cutoff, last successful sync, age, status, delay and fetched-record information are readable. Latest snapshot initially matches the reference above.
- **Error sign:** Blank source, age that stays fixed on later dates, success shown after a failed refresh, or cutoff confused with issue time.
- **Screenshot:** `01-freshness.png`

## 2. Day 1 — Overview

- [ ] PASS  [ ] FAIL
- **Open / expand:** Data freshness
- **Click:** Refresh Dataset
- **Input:** Click once only if you want a real source update
- **Expected:** A real attempt shows progress and success or a clear failure/offline message. Failure preserves the previous counts and cutoff. A successful fetch may add zero new records.
- **Error sign:** Error silently replaces counts with zero, or shows fabricated success.
- **Screenshot:** `02-refresh-result.png`

## 3. Day 1 — Overview

- [ ] PASS  [ ] FAIL
- **Open / expand:** Citywide incident-volume forecast · research estimate
- **Click:** No generation button required
- **Input:** Set Forecast target date to 7 December 2026
- **Expected:** Target range is 7–13 Dec; with origin9Nov horizon4. Estimate and ordered nonnegative interval appear; version and actual issue time visible.
- **Error sign:** Origin becomes selected date, needs target records, or returns empty despite supported horizon.
- **Screenshot:** `03-weekly-forecast.png`

## 4. Day 1 — Overview

- [ ] PASS  [ ] FAIL
- **Open / expand:** Citywide incident-volume forecast · research estimate
- **Click:** No click needed
- **Input:** Change Forecast target date from 7 to 8 December
- **Expected:** Same target week, horizon, point and bounds; issue time may differ.
- **Error sign:** Changing only the day within the same week changes the forecast count.
- **Screenshot:** `04-same-week.png`

## 5. Day 1 — Overview

- [ ] PASS  [ ] FAIL
- **Open / expand:** Citywide incident-volume forecast · research estimate
- **Click:** No click needed
- **Input:** Choose 15 December 2026, then 4 January 2027
- **Expected:** Target weeks14–20Dec and4–10Jan; horizons5 and8 with current snapshot. Genuine trained inference is shown.
- **Error sign:** January cannot be forecast despite lying within displayed support.
- **Screenshot:** `05-next-year.png`

## 6. Day 1 — Overview

- [ ] PASS  [ ] FAIL
- **Open / expand:** Citywide incident-volume forecast · research estimate
- **Click:** No click needed
- **Input:** Try 11 January 2027
- **Expected:** Date is disabled or rejected because it is beyond eight weeks from this origin.
- **Error sign:** Silently returns an old forecast as if it were for the unsupported week.
- **Screenshot:** `06-unsupported-date.png`

## 7. Day 1 — Overview

- [ ] PASS  [ ] FAIL
- **Open / expand:** Citywide incident-volume forecast · research estimate
- **Click:** No click needed
- **Input:** Inspect the history/future chart
- **Expected:** Historical observations and future estimates are separate, with a shaded uncertainty band. No actual observations are drawn for unavailable future weeks.
- **Error sign:** Future actual line is fabricated or forecast and observations are indistinguishable.
- **Screenshot:** `07-history-future-chart.png`

## 8. Day 1 — Overview

- [ ] PASS  [ ] FAIL
- **Open / expand:** Historical test performance by horizon
- **Click:** Expand the section
- **Input:** Read all eight horizon rows
- **Expected:** Separate n,MAE,RMSE,WAPE,coverage,width and baseline columns; n decreases51 to44. h1 MAE about89.78 is a saved historical metric, not accuracy.
- **Error sign:** Raw dictionaries in cells, missing horizons or coverage called accuracy.
- **Screenshot:** `08-horizon-table.png`

## 9. Day 1 — Predict a Cell

- [ ] PASS  [ ] FAIL
- **Open / expand:** Crime volume forecast
- **Click:** Generate forecast
- **Input:** Forecast period Daily; Forecast date 5 December 2026 (tomorrow for audit date)
- **Expected:** Daily trained model returns a total, band and issue time. This is separate from the weekly direct Overview model.
- **Error sign:** Divides a weekly count by7 and calls it a trained daily prediction, or requires future actual records.
- **Screenshot:** `09-daily.png`

## 10. Day 1 — Predict a Cell

- [ ] PASS  [ ] FAIL
- **Open / expand:** Crime volume forecast
- **Click:** Generate forecast
- **Input:** Daily; Forecast date18December2026 (two weeks ahead)
- **Expected:** Valid finite estimate inside the displayed daily support.
- **Error sign:** Value is a placeholder or unsupported-date error inside stated support.
- **Screenshot:** `10-two-weeks.png`

## 11. Day 1 — Overview

- [ ] PASS  [ ] FAIL
- **Open / expand:** Citywide incident-volume forecast · research estimate
- **Click:** No click needed
- **Input:** Use a date in current week30Nov–6Dec if the selector permits it
- **Expected:** Same-week range is consistent; because the week has begun it is historical/replay when saved, not a newly issued live forecast. If picker allows only complete future weeks, use next week; replay is tested automatically.
- **Error sign:** Begun week recorded as live post-issuance accuracy.
- **Screenshot:** `11-current-week.png`

## 12. Day 1 — Predict a Cell

- [ ] PASS  [ ] FAIL
- **Open / expand:** Crime volume forecast
- **Click:** Generate forecast
- **Input:** Weekly; Week containing7December2026
- **Expected:** Full Monday–Sunday next-week total; recursive weekly origin/horizon shown.
- **Error sign:** Seven-day dates shift inconsistently or current observations required.
- **Screenshot:** `12-next-week.png`

## 13. Day 1 — Predict a Cell

- [ ] PASS  [ ] FAIL
- **Open / expand:** Crime volume forecast
- **Click:** Generate forecast
- **Input:** Monthly; Month1January2027
- **Expected:** Full January aggregate from daily forecasts; no claim of a guaranteed joint interval.
- **Error sign:** Requires actual January records or hides weak interval performance.
- **Screenshot:** `13-next-month.png`

## 14. Day 1 — Predict a Cell

- [ ] PASS  [ ] FAIL
- **Open / expand:** Crime volume forecast
- **Click:** Generate forecast
- **Input:** Custom range; Start date15December2026; End date20December2026
- **Expected:** Selected six-day aggregate and horizon shown. Then try end earlier than start: clear error.
- **Error sign:** Silently accepts inverted dates or presents weekly classifier output as daily counts.
- **Screenshot:** `14-custom.png`

## 15. Day 1 — Predict a Cell

- [ ] PASS  [ ] FAIL
- **Open / expand:** Chronological backtest
- **Click:** Expand after generating a forecast
- **Input:** Read daily/weekly and aggregate tables
- **Expected:** Actual saved evaluation results, poor monthly/custom coverage warning and seasonal baseline comparison. These are historical results, not guaranteed future errors.
- **Error sign:** All cadences claim90% coverage despite saved evidence.
- **Screenshot:** `15-recursive-evaluation.png`

## 16. Day 2 — Overview

- [ ] PASS  [ ] FAIL
- **Open / expand:** Citywide incident-volume forecast · research estimate
- **Click:** Save forecast for later verification
- **Input:** Choose7December2026 and click; click again
- **Expected:** Confirmation references saved prediction. Repeated save does not create a second identical version/snapshot/origin/target/mode record.
- **Error sign:** Counts grow on every ordinary rerun.
- **Screenshot:** `16-save-forecast.png`

## 17. Day 2 — Model Evaluation

- [ ] PASS  [ ] FAIL
- **Open / expand:** Forecast history and verification
- **Click:** Verify against current observed snapshot
- **Input:** Choose Forecast mode live; inspect saved forecast
- **Expected:** Future target stays pending until genuine eligible observations arrive. Current snapshot cannot verify7December.
- **Error sign:** Pending forecast gains an invented actual just because Verify was clicked.
- **Screenshot:** `17-pending-history.png`

## 18. Day 2 — Model Evaluation

- [ ] PASS  [ ] FAIL
- **Open / expand:** Forecast history and verification
- **Click:** Export forecast history
- **Input:** Try Model versions and Horizons filters
- **Expected:** Table/export match chosen filters; errors exclude pending rows. If no eligible live outcomes exist, clear empty/pending state is correct.
- **Error sign:** Pending zeros lower error metrics or export differs from displayed selection.
- **Screenshot:** `18-filter-export.png`

## 19. Day 2 — Model Evaluation

- [ ] PASS  [ ] FAIL
- **Open / expand:** Forecast history and verification
- **Click:** No additional button
- **Input:** Refresh browser; stop and rerun Streamlit; reopen same section
- **Expected:** Same saved forecast persists. Repeated verification preserves original forecast and records outcome revisions separately when genuine data exists.
- **Error sign:** Restart deletes the record or overwrites original point/bounds.
- **Screenshot:** `19-persistence.png`

## 20. Day 2 — Model Evaluation

- [ ] PASS  [ ] FAIL
- **Open / expand:** Classifier probability calibration
- **Click:** Expand the section
- **Input:** Read before/after metrics and reliability chart
- **Expected:** Temperature1.05, raw/calibrated metrics and bin counts; worse calibrated results reported honestly. Not the regression interval.
- **Error sign:** Claims improvement despite worse Brier/ECE, or changes original patrol probabilities.
- **Screenshot:** `20-calibration.png`

## 21. Day 2 — Overview

- [ ] PASS  [ ] FAIL
- **Open / expand:** Observed incident anomalies
- **Click:** Expand the section
- **Input:** Inspect observed count chart and score table
- **Expected:** Observed weeks only, expected historical band, real scores and data-quality review explanation. Zero alerts can be valid.
- **Error sign:** Future anomalies invented or anomaly described as proof of criminal activity.
- **Screenshot:** `21-anomalies.png`

## 22. Day 2 — Model Evaluation

- [ ] PASS  [ ] FAIL
- **Open / expand:** Model health and drift
- **Click:** Expand; change Drift horizon
- **Input:** Choose horizons1 and8
- **Expected:** Feature PSI/KS windows and sample sizes update. Input drift is distinct from unavailable live performance drift.
- **Error sign:** Claims live accuracy without outcomes or replaces a model automatically.
- **Screenshot:** `22-drift.png`

## 23. Day 3 — Overview

- [ ] PASS  [ ] FAIL
- **Open / expand:** Contextual Data Analysis
- **Click:** Expand the section
- **Input:** Inspect dates, calendar fields, sources and weather availability
- **Expected:** Calendar available; actual weather unavailable is explicit; no made-up weather rows.
- **Error sign:** Unavailable weather is displayed as real measurements.
- **Screenshot:** `23-context.png`

## 24. Day 3 — Model Evaluation

- [ ] PASS  [ ] FAIL
- **Open / expand:** Contextual model comparison
- **Click:** Expand the section
- **Input:** Read each horizon comparison
- **Expected:** Actual baseline/calendar experiments, improvement or deterioration, identical split scope, separate research status.
- **Error sign:** Claims calendar always helps or weather was trained when unavailable.
- **Screenshot:** `24-ablation.png`

## 25. Day 3 — Model Evaluation

- [ ] PASS  [ ] FAIL
- **Open / expand:** NLP intent evaluation
- **Click:** Expand the section
- **Input:** Read held-out metrics and abstention details
- **Expected:** Accuracy75%, macroF1 about74.90%, sample sizes and low acceptance caveat.
- **Error sign:** Tiny authored benchmark described as guaranteed real-user accuracy.
- **Screenshot:** `25-nlp-evaluation.png`

## 26. Day 3 — How It Works

- [ ] PASS  [ ] FAIL
- **Open / expand:** AI Analytics Assistant
- **Click:** Press Enter in Ask about CityMind analytics
- **Input:** Ask How accurate is the model?; then Is anomaly detection available?
- **Expected:** Supported replies cite current artifact sources; low-confidence wording may honestly abstain. Response details show intent/confidence.
- **Error sign:** Confident numeric answer without a traceable report or command execution.
- **Screenshot:** `26-assistant.png`

## 27. Day 3 — How It Works

- [ ] PASS  [ ] FAIL
- **Open / expand:** AI Analytics Assistant
- **Click:** Press Enter; then Clear conversation
- **Input:** Ask Write a poem; then clear
- **Expected:** Unsupported request abstains; clear removes session messages. Try data-freshness/forecast questions separately.
- **Error sign:** Invents crime predictions to answer unrelated request or clear leaves messages.
- **Screenshot:** `27-assistant-abstention.png`

## 28. Day 3 — Simulation

- [ ] PASS  [ ] FAIL
- **Open / expand:** Community Resource Simulation
- **Click:** Run Optimization
- **Input:** Resource budget60; each Minimum units10,Maximum units60,Workload limit60,Hypothetical priority1
- **Expected:** Feasible allocation20/20/20; constraints, baseline, explored/pruned counts and actual runtime. This deterministic result is from the tested solver.
- **Error sign:** Allocation exceeds budget/limits or is described as proven crime prevention.
- **Screenshot:** `28-csp-feasible.png`

## 29. Day 3 — Simulation

- [ ] PASS  [ ] FAIL
- **Open / expand:** Community Resource Simulation
- **Click:** Run Optimization
- **Input:** Change first Hypothetical priority to4, leave others1
- **Expected:** New computed optimum22/19/19 for those exact inputs; no crime model/network required.
- **Error sign:** Result silently stays stale after changing inputs.
- **Screenshot:** `29-csp-priority.png`

## 30. Day 3 — Simulation

- [ ] PASS  [ ] FAIL
- **Open / expand:** Community Resource Simulation
- **Click:** Run Optimization; then Reset resource controls
- **Input:** Budget50; each Minimum units20
- **Expected:** Infeasible message; no invalid allocation. Reset restores controls.
- **Error sign:** Silently relaxes minima or displays a solution totaling60 with budget50.
- **Screenshot:** `30-csp-infeasible.png`

## 31. Integration — Overview → Model Evaluation

- [ ] PASS  [ ] FAIL
- **Open / expand:** Forecast and history sections
- **Click:** Save forecast for later verification
- **Input:** Record point,bounds,origin,target,version,snapshot; open history
- **Expected:** Same values in history/export; only issue-time formatting may change.
- **Error sign:** UI save points to a different version or snapshot.
- **Screenshot:** `31-cross-phase-values.png`

## 32. Integration — Overview → How It Works

- [ ] PASS  [ ] FAIL
- **Open / expand:** Data freshness → AI Analytics Assistant
- **Click:** Refresh Dataset only if desired
- **Input:** After genuine successful update ask about freshness/forecast
- **Expected:** New source metadata reaches forecasts,chart,monitoring and assistant; cutoff advances only if an eligible complete week is actually available. Failure leaves old snapshot valid.
- **Error sign:** Merely advancing calendar changes observed cutoff or successful update leaves mixed snapshots.
- **Screenshot:** `32-sync-integration.png`

## 33. Original functionality — all seven pages

- [ ] PASS  [ ] FAIL
- **Open / expand:** Workspace sidebar
- **Click:** Open each page
- **Input:** Overview,Risk Map,Predict a Cell,Patrol Allocation,Simulation,Model Evaluation,How It Works
- **Expected:** Existing theme/navigation/maps/classifier/replay remain accessible; original classifier origin distinguishable from new citywide origin.
- **Error sign:** Missing page, broken geometry, changed theme or aggregate forecast automatically assigns officers.
- **Screenshot:** `33-seven-pages.png`

## 34. Original functionality — Predict a Cell

- [ ] PASS  [ ] FAIL
- **Open / expand:** Feature values and contributions; Observed incident history
- **Click:** Select an existing cell
- **Input:** Use existing historical Origin week selector
- **Expected:** Original class/probabilities,explanation and observed history render.
- **Error sign:** Historical classifier silently replaced by citywide regression.
- **Screenshot:** `34-cell-history.png`

## 35. Original functionality — Patrol Allocation / Simulation

- [ ] PASS  [ ] FAIL
- **Open / expand:** Existing classroom allocation and replay controls
- **Click:** Run allocation; existing replay run control
- **Input:** Use normal existing unit/radius inputs and replay period
- **Expected:** Original simulated maps/coverage results; separate educational Community Resource Simulation remains independent.
- **Error sign:** New forecast used to automatically target locations for real deployment.
- **Screenshot:** `35-original-simulation.png`

## How to check that numbers are calculated, not typed into the UI

Change the selected week: origin stays tied to observations and horizon changes. Change only a day inside the same week: the weekly result stays the same. Compare a saved forecast with its history/export row. Compare the historical table with `reports/upgrade/horizon_metrics_v3.json`; its numbers are recomputed from `predictions_test_v3.parquet` in tests. A repeated prediction can be legitimate; not every input change must change every tree-model output.

Run the verification suite without editing production data:

```bash
cd /home/ayesha/Downloads/3171_Project/ai
.venv/bin/python -m pytest -q
```

Tests use temporary fixtures to advance time, simulate source failures and verify newly observed outcomes. Do not insert made-up actual outcomes into the real database to make a screenshot. If you want to check pixel layout, also repeat the seven-page review in a narrow browser window; that visual check remains manual.

## Day 4 — Reports & Downloads

For each row mark PASS/FAIL after you perform it. Preserve the report ID when comparing exports. Predicted counts are dynamic; compare the values to each other instead of expecting a made-up constant.

| Check | Open / expand | Click / input | Expected output | Error sign | Screenshot | Result |
| --- | --- | --- | --- | --- | --- | --- |
| Generate | Overview → citywide forecasting → Reports & Downloads | Choose supported Forecast target date; Generate Report | Progress then success; same selected week, snapshot, model and estimate in preview | Success before generation, mismatched dates or crash | final-report-ui.png | [ ] PASS [ ] FAIL |
| PDF | Same section | Download PDF; open downloaded file | Readable real analytical report with page numbers, chart and eight-horizon tables | Blank/unreadable file, missing pages, overlaps | final-pdf.png | [ ] PASS [ ] FAIL |
| CSV | Same section | Download CSV · forecast; open spreadsheet | Scalar named columns with same point/bounds/report ID as JSON | Dictionaries in cells or changed values | final-csv.png | [ ] PASS [ ] FAIL |
| JSON | Same section | Download JSON | Valid structured metadata/forecast/evaluation/monitoring; missing values null | NaN/Infinity, invalid file or missing snapshot ID | final-json.png | [ ] PASS [ ] FAIL |
| Values | PDF/CSV/JSON plus UI | Compare target, estimate, bounds, snapshot/model | Exact JSON/CSV numbers, PDF rounded to3 decimals, UI whole-count cards appropriately rounded | Values disagree beyond formatting | final-values.png | [ ] PASS [ ] FAIL |
| Different week | Overview | Change7Dec2026 to14Dec2026; Generate Report | New target/horizon/report ID; old downloads disabled until regenerated | Old target mislabeled as new | final-new-target.png | [ ] PASS [ ] FAIL |
| Empty outcomes | Model Evaluation → history; report | Verify against current observed snapshot | No invented actuals; pending/unavailable when target observations absent | Date passage alone creates actuals | final-pending.png | [ ] PASS [ ] FAIL |
| Restart/offline | All seven pages | Restart app without network; generate report | Saved data/models, assistant, CSP and PDF work; refresh may fail honestly | Startup needs live download or retraining | final-offline.png | [ ] PASS [ ] FAIL |
| Narrow width | All seven pages | Resize browser to390px | Controls wrap/stack; report dates and buttons readable | Essential controls clipped/overlapping | final-mobile.png | [ ] PASS [ ] FAIL |
| Archive | Terminal | unzip -t CityMind_SafeSector_Final_Submission.zip | No archive errors | Missing/corrupt files | final-archive.png | [ ] PASS [ ] FAIL |

To validate a downloaded JSON file: `python -m json.tool path/to/download.json`. To run a CLI PDF without the UI: `python -m src.upgrade.report_generator`. Start the extracted application using the README's relative-directory commands. No training/import is required before opening it.

Historical replay verification: available old records must carry `mode=replay`; use Model Evaluation's Forecast mode filter. The archive intentionally starts with an empty database. Automated isolated lifecycle tests provide replay/outcome evidence without putting invented demonstration outcomes into production. If you have no genuine saved replay record, mark the manual replay step unavailable rather than manufacture one.
