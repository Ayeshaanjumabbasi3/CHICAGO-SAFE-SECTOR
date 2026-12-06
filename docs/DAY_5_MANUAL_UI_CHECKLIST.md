# Day 5 — Simple manual UI checklist

Start the updated working project:

```bash
cd /home/ayesha/Downloads/3171_Project/ai
source .venv/bin/activate
streamlit run app.py
```

No dataset import or model training is needed. Dates below describe the saved complete observation week9–15November2026 and audit date5December2026. After a real sync, use the actual displayed dates. Never expect a fixed invented prediction.

| Check | What to do | Expected result | Error sign | Screenshot / result |
| --- | --- | --- | --- | --- |
| Default | Open the app in a new session | Sidebar mode is Future Forecasting; current Chicago date, observed week, model/snapshot shown | Original October selector looks like a new future forecast | day5-default.png · [ ] PASS [ ] FAIL |
| One selector | In sidebar set Forecast target date to15December2026 | Overview says selected15Dec; target14–20Dec, origin9Nov,horizon5 | Overview has a separate conflicting date picker | day5-selected.png · [ ] PASS [ ] FAIL |
| Same week | Change15Dec to14Dec | Same target week,point,lower/upper for same model/snapshot | Daily change incorrectly changes weekly forecast | day5-same-week.png · [ ] PASS [ ] FAIL |
| Next calendar year | Select4January2027 | Target4–10Jan,horizon8 | January rejected despite lying inside displayed support | day5-january.png · [ ] PASS [ ] FAIL |
| Unsupported | Try11January2027 with this snapshot | Disabled/rejected; eight-week limit explained | Date accepted by silently using stale result | day5-rejected.png · [ ] PASS [ ] FAIL |
| Shared report | Select15Dec; Overview → Reports & Downloads → Generate Report → Download JSON/PDF | Report target14Dec; point/bounds/model/snapshot match Overview | Report keeps old week or version | day5-report.png · [ ] PASS [ ] FAIL |
| Navigate | Change to How It Works and return to Overview | Sidebar selected date retained | Date resets simply because page changed | day5-navigation.png · [ ] PASS [ ] FAIL |
| Assistant | How It Works → AI Analytics Assistant; ask “Summarize the latest incident volume prediction” | If learned intent accepted, response uses sidebar target and reports source; low confidence may honestly abstain | Confident answer silently uses different default week | day5-assistant.png · [ ] PASS [ ] FAIL |
| Historical mode | Sidebar → Historical Replay | Original Origin week selector appears; choose19October2026 | New future date injected into original classifier records | day5-replay.png · [ ] PASS [ ] FAIL |
| Mode roundtrip | Switch Future Forecasting then Historical Replay | Future target and historical origin each retained independently | One mode overwrites the other | day5-modes.png · [ ] PASS [ ] FAIL |
| Original pages | Open Risk Map,Predict a Cell,Patrol Allocation,Simulation | Original historical/classroom functionality retained and labeled; aggregate is not used to assign officers | Future aggregate relabeled as cell risk or deployment | day5-original.png · [ ] PASS [ ] FAIL |
| History | Overview → Save forecast for later verification; Model Evaluation → Forecast history and verification | Same target/model/snapshot saved once; remains pending without eligible actuals | Rerun creates duplicates or invents actual outcomes | day5-history.png · [ ] PASS [ ] FAIL |
| Manual sync | Overview → Data freshness → Refresh Dataset | Actual success/failure shown; valid published new weeks advance origin; partial monitoring failures explicit | Date moves just because today advanced, or failure replaces counts with zero | day5-sync.png · [ ] PASS [ ] FAIL |
| Schedule | Read Automatic synchronization label | Not configured unless actual matching cron entry installed; Not verified if inspection denied | Merely having a template claims active schedule | day5-schedule.png · [ ] PASS [ ] FAIL |
| Offline | Open app without internet; do not click Refresh | Saved forecasts/reports work, age/status honest | Startup contacts API or trains models | day5-offline.png · [ ] PASS [ ] FAIL |
| Expired horizon | Use controlled automated tests, not OS date changes | When no future supported week remains, clear unavailable state | Artificially extended date picker | Test log · [ ] PASS [ ] FAIL |

Optional automatic synchronization setup and daily06:15 host-time schedule are in DAY_5_DYNAMIC_FORECASTING_REPORT.md. The software does not install cron automatically. Run `python -m src.upgrade.sync_job --scheduler-status` to inspect configuration and `--print-cron` for the exact install line. Run `python -m src.upgrade.sync_job` only when you intend a real refresh.

Run all tests with `.venv/bin/python -m pytest -q`. The new temporal tests inject controlled dates and source responses; no synthetic records are inserted into production and the system clock is not changed.
