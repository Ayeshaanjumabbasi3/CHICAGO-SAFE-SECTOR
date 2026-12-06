# Day 5 — Dynamic forecasting and temporal integration

Audit date: 5 December 2026. This update integrates the existing models; no ML algorithm was added and no model was retrained. The seven pages, original maps/classifier/classroom patrol simulation, theme and daily/monthly/custom research controls remain.

## Exact cause of the October limit

`app.py::sidebar` originally constructed `weeks` from `assets.table['week_start'].unique()`. `assets.table` is the deployed original classification table `data/processed/app_table.parquet`. Its final origin is **2026-10-26**, representing a next-week classifier target starting **2026-11-02**. Those are saved classifier records, not the support limits of the separately trained citywide regression model. The sidebar did not call aggregate forecasting at all. Clearing the cache or adding dates to that original selector cannot supply missing original classifier predictions.

The aggregate pipeline reads validated complete observed counts from `data/upgrade/weekly_counts.parquet` and the versioned manifest/archive reader. Its current origin is **2026-11-09**, observed through **2026-11-15**. The frozen eight-horizon model is **de1347cc73bbdc9d**. It generates unseen target-week counts with observed origin/lag/rolling/trend features and target calendar/horizon features. No actual selected-target observations are required.

## Implemented behavior

- Sidebar **Forecasting mode** defaults to **Future Forecasting**. The original **Origin week** selectbox is visible only in **Historical Replay**. Its value is separately retained across mode switches. Original classifier output is never relabeled as newly generated aggregate prediction.
- Sidebar **Forecast target date** is the one aggregate date widget. `upgrade_target_date` persists the selection across navigation/widget cleanup; `upgrade_forecast_target` is the current widget value. Widget changes take precedence over old saved state.
- `src/upgrade/temporal.py` validates complete-week/reporting-delay eligibility and derives the supported future window. New snapshots move the origin only when complete observations actually advance. Advancing today's date alone changes the earliest future selectable week and age, not the observed origin.
- Sidebar shows Chicago date, complete observed period, origin, model, snapshot, selected date, Monday–Sunday target, horizon and availability. Expired windows produce an unavailable explanation, not artificial extra horizons.
- Overview, chart, save-to-history and Reports & Downloads consume the same selection/model/snapshot. Rendering detects a changed snapshot/model rather than mixing a stale sidebar result with newer data. Report generation still independently checks values/version consistency.
- The assistant's generic forecast requests use the selected sidebar week. Recognized explicit date requests override it. Generic words such as “weekly” or “selected week” do not override it. Trained intent classification and abstention remain unchanged.
- The contextual calendar also uses the persistent shared target. Original geographic/classification/patrol output stays tied to the separate original origin, with explicit historical/classroom labels.

## Explicit synchronization job and optional schedule

`src/upgrade/sync_job.py` wraps the existing bounded, retrying, validating, deduplicating, atomic synchronization pipeline. An outer job lock prevents overlapping wrapper executions; the existing publisher lock remains in force. After success, it reads one published complete snapshot, verifies matured forecasts against genuine outcomes, saves fresh anomaly scores and refreshes drift reports. Issued forecasts are never overwritten. Monitoring uses existing trained artifacts; no retraining or automatic promotion.

The manual **Refresh Dataset** button invokes this same job. A source failure preserves the old valid snapshot and skips postprocessing. A monitoring/verification failure after successful publication yields **partial**, not false overall success; the published data remains valid. Persistent `sync_job_status.json` makes partial failures visible after restart. Sidebar freshness reads actual latest-attempt status, so a failed attempt does not appear successful merely because an older valid snapshot exists.

Every ordinary Streamlit rerun is read-only with respect to sources/models. It reads the latest atomic snapshot and revision-keyed model cache. No background network thread or implicit scheduler is started.

### Commands

From the repository root containing `app.py`:

```bash
source .venv/bin/activate
python -m src.upgrade.sync_job --scheduler-status
python -m src.upgrade.sync_job --print-cron
# Explicit online synchronization + verification + monitoring:
python -m src.upgrade.sync_job
# Optional bounded complete-week window (end is exclusive; Mondays required):
python -m src.upgrade.sync_job --start YYYY-MM-DD --end YYYY-MM-DD
```

The bounded placeholders must be replaced with genuinely eligible Monday boundaries. The configured reporting delay defaults to 14 days; use `--reporting-delay-days` only deliberately. Existing low-level `data_sync` commands remain available, but use `sync_job` when post-sync monitoring/verification is desired.

### Optional daily cron setup

Automatic synchronization was **not installed** by this implementation. A read-only unsandboxed `crontab -l` check returned **no crontab for ayesha**. When crontab inspection is denied (for example inside a sandbox), the app says **Not verified**, not “Configured.” A template alone never counts as an installed schedule.

1. Run `python -m src.upgrade.sync_job --print-cron` from the project directory. It prints an exact quoted command using this project's virtual environment and path.
2. Run `crontab -e` on the machine that will keep running the app/data job.
3. Paste the printed line **once**, preserve any unrelated existing cron entries, save and exit. Do not install the same job multiple times.
4. Run `crontab -l` and `python -m src.upgrade.sync_job --scheduler-status` to verify installation. The marker is `# CITYMIND_DAILY_SYNC`.
5. Confirm the cron daemon is running using your Linux service manager, for example `systemctl status cron`. Installation is not proof the daemon runs.
6. Inspect `reports/upgrade/scheduled_sync.log` and `data/upgrade/sync_job_status.json` after the scheduled time.

Default schedule: **06:15 every day in the cron host's timezone** (`15 6 * * *`). Event aggregation and reporting-delay calculations remain Chicago-local, while saved issue/sync timestamps remain UTC. Verify the host timezone with `timedatectl`; the job does not alter the OS clock or global timezone. If deploying elsewhere, regenerate the cron line there. To disable, remove only the matching CityMind line with `crontab -e`. No environment flag can truthfully prove a cron installation exists.

## Supported dates at audit time

With current Chicago date 5 December 2026 and observed origin 9 November 2026, selectable complete future weeks run from **7 December 2026 through 10 January 2027**, inclusive. Selected 7–13 Dec maps to horizon 4; 14–20 Dec → 5; 21–27 Dec → 6; 28 Dec–3 Jan → 7; 4–10 Jan → 8. Earlier trained horizons 1–3 correspond to already-started/past weeks and are not newly future targets. January 11 is rejected. Dates 14 and 15 December map to the same Monday and produce identical point/bounds for one model/snapshot.

A valid new complete week moves the eight-week endpoint; without a new week the endpoint does not move. If all eight target weeks have elapsed, the app correctly says no future period is available until eligible source data is updated. No longer-horizon claim is added to this direct weekly model.

## Files changed

Created: `src/upgrade/temporal.py`, `src/upgrade/sync_job.py`, `tests/test_upgrade_temporal.py`, this report, the Day5 manual checklist and the implementation plan. Modified: `app.py`, `src/upgrade/assistant.py`, `src/upgrade/context.py`, `tests/test_app.py`, `checks/check_phase9.py`, README and final verification/navigation documentation. Historical test assertions remain intact; tests/checks now explicitly select Historical Replay before accessing its selector. No CSS/font/model/data artifact was intentionally modified by Day5 integration. Temporary fixtures never publish fake production outcomes.

## Validation and limitations

Baseline: 175 tests passed. Initial new tests failed for the missing modes/shared context/job, proving the reproduction. Subsequent tests caught stale widget precedence and a fixture wrapper that incorrectly intercepted a nested series validation call; both were corrected. Independent review reproduced generic “weekly” overriding the selected date and stale successful sync display; new failing regressions drove those fixes.

Final verification completed on 5 December 2026:

| Check | Actual result | Evidence |
| --- | --- | --- |
| Full pytest suite | **188 passed**, 147 warnings, 323.66 seconds | `reports/upgrade/day5_final_pytest.log` |
| Original input/export/seven-page UI assertions | **Passed**; historical selector explicitly accessed in Historical Replay | `reports/upgrade/day5_original_ui_check.log` |
| Chrome browser flow | Future default, December 15 selection → December 14 target week, downloaded JSON, mode-switch retention; **0 app exceptions** | `docs/evidence/day5/browser_results.json`, `selected_report.json` |
| Artifact integrity | **8 model files match their saved manifest hashes** | `reports/upgrade/day5_model_integrity.json` |
| Source/window diagnosis | Original classifier ends October 26; aggregate supports December/January targets | `reports/upgrade/day5_root_cause_evidence.json` |

The suite includes all existing forecast, chronological evaluation/baseline, leakage, report and synchronization tests plus 13 new temporal/job/UI regressions. New checks cover same-week consistency, unsupported/expired windows, reporting delay, state persistence, explicit versus selected assistant dates, job locking, failed synchronization, partial postprocessing, persistent warnings and truthful scheduler inspection. Network failures and synchronization responses were controlled in tests; these do not constitute a new live API synchronization. The saved existing manifest reports the latest successful sync at `2026-12-05T06:57:25.457118+00:00` and zero inserted records for that attempt.

The downloaded browser report uses snapshot `8320c1f265ffe716` and model `de1347cc73bbdc9d`. Its December 14–20 estimate is **1,219.193 incidents**, with saved interval bounds **1,014.943–1,423.442**. These are model outputs, not an accuracy claim. The browser evidence includes desktop and 390-pixel mobile screenshots; desktop sidebar and report screenshots were also visually inspected. The earlier sidebar screenshot captured an uncommitted calendar edit; the generated-report screenshot and downloaded JSON show the committed December 15 selection consistently mapped to December 14.

Independent review findings about generic weekly prompts and failed-sync display were corrected and covered by regression tests. A clean full run after those corrections passed. An intermediate run during ongoing edits failed and remains recorded separately in `day5_intermediate_pytest.log`; it is not the final result. Warnings in the final suite are retained in the log (including dependency/deprecation warnings), not hidden.

The preexisting independently labeled real-outage evaluation gap remains. Existing calibrated/recursive/NLP quality caveats remain unchanged. Scheduling requires a real cron installation and a running host/network; no schedule or new API success is fabricated. The earlier Day4 ZIP is an archived Day4 delivery and is not silently presented as containing these newer Day5 edits.
