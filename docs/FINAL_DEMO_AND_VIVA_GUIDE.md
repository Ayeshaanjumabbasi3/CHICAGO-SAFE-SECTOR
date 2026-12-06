# Final demo and viva guide

## 8–10 minute live demonstration

Start offline using README commands; no training/import needed. Open the existing seven-page interface first. If API access fails, use the last valid snapshot and explain its age; never pretend the refresh succeeded.

| Time | Action | Explain |
| --- | --- | --- |
| 0:00–1:00 | Overview and sidebar | Existing seven pages; official filtered Chicago observations; citywide research is separate from original cell classification/classroom patrol simulation. |
| 1:00–2:00 | Data freshness, Model Evaluation original metrics | Observation cutoff is not sync date. Saved classifier accuracy65.28%, macro-F163.11%, baseline57.50%; these are historical, not future guarantees. |
| 2:00–3:30 | Overview future date7Dec2026, then14Dec2026 within current support | Origin9Nov; horizons4/5; actual trained point and empirical interval; same-week dates return same result. Read displayed values, do not memorize an invented count. |
| 3:30–4:20 | Historical test performance by horizon; save forecast; history | Explain MAE/RMSE/WAPE, persistence/seasonal baselines, pending status. Replay is separate; if no genuine recorded replay exists show isolated-test evidence instead of inserting fake actuals. |
| 4:20–5:30 | Calibration, observed anomalies, drift | Calibration worsened slightly; no anomaly accuracy without labels; input drift does not prove degraded prediction. |
| 5:30–6:20 | Contextual comparison and assistant | Calendar fallback; no weather claim. Ask “How accurate is the model?” and show artifact source/confidence; unsupported queries abstain. |
| 6:20–7:30 | Simulation → Community Resource Simulation | Default budget60 gives20/20/20; priority4/1/1 gives22/19/19; budget5 with minima10 each is infeasible. Show constraints and actual explored/pruned/runtime. |
| 7:30–9:00 | Overview → Reports & Downloads | Generate then download/open PDF; compare target,point,bounds,snapshot with CSV/JSON. One captured report, no training/network needed. |
| 9:00–10:00 | Limitations and teacher questions | Reported crime bias, delayed data, uncertain forecasts, weak legacy aggregate intervals, limited NLP benchmark, real-outage/training-runtime evidence gaps. |

Dates above match current snapshot; later demos should use the dynamically supported dates shown by the app. The original sidebar origin remains26Oct2026; citywide regression origin9Nov2026. Do not claim they are the same model.

## Live coding rehearsal

Use a disposable extraction on each laptop. On **Model Evaluation**, find the “Test macro-F1” metric in `app.py` and trace its value back to `reports/test_metrics.json`. Change the display format from `.4f` to `.2%`, save and rerun the page. The card should change from **0.6311** to **63.11%**. Explain why the confusion matrix stays the same. Restore the format before the next rehearsal. At the viva each member should also be ready to make the evaluator’s own requested edit independently.

## Three-minute offline fallback

Show Overview freshness → one supported forecast and its historical error table → pending history → independent feasible/infeasible CSP → generated PDF. Use genuine screenshots in docs/evidence if the browser or portal fails. Explain screenshot capture dates and that these are recorded states, not a newly successful online refresh.

## Simple viva definitions

### Artificial intelligence

Software methods for tasks involving prediction, search, reasoning or decision support.

### Machine learning

Learn a mapping or pattern from examples instead of typing every output.

### Supervised learning

Fit examples with known targets: next-week count, relative class or language intent.

### Unsupervised learning

Find structure without outcome labels: KMeans groups and Isolation Forest unusual observations.

### Classification

Predict a category. The original model predicts Low/Medium/High relative weekly cell levels.

### Regression

Predict a number. The direct regressor predicts a citywide weekly incident count.

### LightGBM

A boosted tree model; each added tree improves the fitted prediction. Used for classes and separate count models.

### K-Means

Group similar static cell features into six clusters after scaling; clusters are descriptive.

### Feature engineering

Turn observed records into usable model inputs such as lags, rolling summaries and calendar signals.

### Lag features

Earlier observed counts. The direct model uses origin count plus preceding1/4/12-week counts.

### Rolling statistics

Summaries over preceding windows, such as4/12-week mean and standard deviation.

### Chronological splitting

Earlier periods train, later periods validate and the final held-out period tests. Origins and targets must both stay in their split.

### Data leakage

Information unavailable at forecast time wrongly enters fitting or evaluation. v3 corrected cross-boundary origins.

### Direct multi-horizon forecasting

Predict each future horizon from the same observed origin; the pooled model receives horizon1–8 as an input.

### Direct versus recursive

Direct uses observed-origin features for each horizon. Recursive feeds its predicted counts into later lag features, accumulating error.

### MAE

Average absolute incident-count error; lower is better.

### RMSE

Square root of average squared error; large errors contribute more.

### WAPE

Total absolute error divided by total actual count; undefined when actual total is zero. It is not classification accuracy.

### Baseline forecasting

A simple comparison: last observed count or count52weeks before the target. A complex model must justify its benefit.

### Prediction intervals

A plausible range calibrated from historical validation errors; future coverage is not guaranteed.

### Probability calibration

Adjust class probabilities so confidence better matches observed frequency; separate from regression intervals.

### Brier score

Mean sum of squared differences between class probabilities and one-hot actual classes; lower is better.

### Isolation Forest

Random partitions isolate unusual observed feature vectors more easily; this yields a score, not criminal intent.

### Model drift

Input distributions or verified errors change. PSI/KS detect distribution shifts; only genuine outcomes establish performance changes.

### Ablation testing

Compare identical training/evaluation settings with and without added features to measure their contribution.

### TF-IDF

Represent language using term frequency weighted by how distinctive each word/ngram is across examples.

### Logistic Regression

A learned linear classifier producing intent probabilities from TF-IDF features.

### Intent classification

Route a question to one of seven permitted read-only analytics handlers; low-confidence requests abstain.

### CSP

Constraint satisfaction: integer fictional service units must obey budget,min/max and workload limits.

### Backtracking

Explore feasible partial assignments and undo choices when they cannot produce a valid solution.

### Search pruning

Skip branches whose remaining budget or bounds cannot satisfy constraints.

### Graph algorithms

BFS measures hops; Dijkstra finds least-cost paths; existing greedy coverage/local search chooses classroom simulated coverage sets.

### Calibration versus confidence

A high raw routing/model probability need not be reliable. Calibration measures reliability; the assistant confidence is explicitly uncalibrated.

### Updating versus retraining

Sync changes observations and snapshot. Inference can use the same frozen trained model; retraining changes learned parameters and needs separate evaluation.

## Likely teacher questions

**Why can you forecast without future records?** The model learned relationships from earlier observed counts/calendar inputs; inference constructs features from information available at the origin. Future actuals are needed later to evaluate, not to generate the forecast.

**Why only eight horizons in Overview?** That is the trained direct model's evaluated contract. Increasing the date picker alone cannot establish longer-range capability. Separate recursive daily/weekly models support longer inference, with clear weak-coverage limitations.

**Is65% accuracy a red flag?** Compare the task, class balance and baseline: classifier test65.28% vs last-level57.50%, macro-F163.11%. Medium-class recall is weaker. This does not mean a65% accurate count forecast or operational readiness.

**Is it overfitting?** Saved validation accuracy65.53% and test65.28% are close, but a comparable training-error/learning-curve analysis is required for a proper diagnosis. Do not invent training accuracy.

**Did calibration improve it?** No. The reserved-gap temperature1.05 slightly worsened Brier/logloss/ECE on untouched test. That finding is reported; original production probabilities remain unchanged.

**How do you prevent leakage?** The last training target week starts 14 October 2024 and the first validation origin starts 21 October. The validation-to-test boundary has the same one-week separation. Five cutoff replays reproduced the incident-history and calendar inputs. Removing the fixed geographic variables and their cluster indicators gave test macro-F1 0.6247, compared with 0.6311 for all 24 inputs. The incident panel still reflects retrospective reporting revisions.

**Can you confirm future accuracy now?** No. Pending forecasts need actual complete outcomes. Backtests estimate historical generalization, not future truth.

**Do anomalies or simulations prove crime prevention?** No. Anomalies flag unusual observations; CSP utilities and service units are fictional classroom parameters. Neither establishes causality or real prevention.

**What is still not verified?** Real independent data-outage labels and trustworthy historical training-duration logs are absent. The final checklist reports these honestly rather than claiming100% readiness.
