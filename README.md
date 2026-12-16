# Safe Sector

Safe Sector is a Streamlit dashboard for weekly H3 risk forecasts and patrol coverage comparisons on the Chicago grid.

The app has seven pages: **Overview**, **Risk Map**, **Predict a Cell**, **Patrol Allocation**, **Simulation**, **Model Evaluation** and **How It Works** (a visual walk through every algorithm: labels, time split, features, K-Means, LightGBM, the shared graph, patrol allocation, TreeSHAP, and limitations).

The [Chicago city boundary](data/raw/chicago_city_boundary.geojson) used for sync validation is bundled from the [City of Chicago Data Portal](https://data.cityofchicago.org/resource/qqq8-j68g.geojson). To update only this file, run `python fetch_data.py --boundary-only`. Incident-level source records remain excluded.

## Run locally

From the extracted project directory containing `app.py`, use Linux with Python 3.12. On a Windows demo laptop, use a WSL2 Linux terminal because the dataset synchronization modules depend on POSIX file locks.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit. The bundled models and processed data support an offline demonstration after dependencies are installed.

To rebuild the app exports from the Phase 5 table and the OpenStreetMap extract, install `requirements-dev.txt`, then run `python -m src.make_app_data`. Run `python checks/check_phase9.py` to verify all seven pages and the exported inputs.

## Streamlit Community Cloud

Use `app.py` as the entrypoint and select Python 3.12 when creating the app from your GitHub repository. `requirements.txt` pins the Python dependencies and `packages.txt` supplies LightGBM's OpenMP runtime. [Community Cloud deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)

Deploy the extracted project directory with its bundled assets, trained models, reports, source modules and sanitized data. Keep `requirements.txt`, `packages.txt` and `.streamlit/` beside the entrypoint. The app needs the citywide artifacts under `models/upgrade/` and `data/upgrade/` as well as the historical classifier files.

The table includes validation, test and final forecast inputs. The historical comparison uses the training means in `hist_rank.csv`. The map uses a bundled municipal outline and simplified major roads from the local OpenStreetMap snapshot. [OpenStreetMap attribution](https://www.openstreetmap.org/copyright)

The cell detail shows exact one-, four-, and twelve-week lags relative to the target week, a four-week mean, and road length per square kilometer. The saved feature manifest continues to govern inference. Run `python -m src.simulate --test-year` to regenerate the 52-week coverage comparison.

## Verify the application

Follow the [manual acceptance tests](reports/manual_test_cases.txt) to compare exact H3 patrol locations, coverage, probabilities, and validation messages. For the October example, expand **Forecasting and historical** in the sidebar, select **Historical Replay**, then the **19 Oct 2026** origin to forecast the week of **26 Oct 2026**. Use 10 patrol units and a one-hop radius, then expand **Patrol locations**.

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

See the [automated tests](tests/), [project report](submission/Safe_Sector_Report.pdf), [slides](submission/Safe_Sector_Slides.pptx), and [demo and viva guide](docs/FINAL_DEMO_AND_VIVA_GUIDE.md).

See [the phase guide](docs/README_Phases.md) for source data, preprocessing and evaluation.

## Final integrated offline demo (Days 1–4)

The existing seven-page Streamlit application combines historical cell classification/classroom graph simulation with separate citywide count research, verification, monitoring, a read-only NLP assistant and fictional community-resource CSP. Day4 adds snapshot-consistent PDF/CSV/JSON downloads in **Overview → Citywide incident-volume forecast · research estimate → Reports & Downloads**. No eighth page or theme redesign.

Use Linux Python **3.12** (verified3.12.3). From the extracted `CityMind_SafeSector` directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

No manual dataset import, network request or model training is needed for the offline demo. Saved models, aggregate datasets, Unicode report fonts and evaluation records are included. The archive's empty forecast ledger is initialized with immutable schema; save a supported forecast yourself. Daily totals are derived from real observations and contain no individual incident records.

Actual CLI commands (run from project root with the environment activated):

```bash
# Explicit online refresh; not needed to start the app.
python -m src.upgrade.data_sync --dry-run
python -m src.upgrade.data_sync
# Read saved weekly evaluation and run inference.
python -m src.upgrade.forecast --evaluate
python -m src.upgrade.forecast --horizon 4
# Explicit verification; summary is read-only.
python -m src.upgrade.verification --summary
python -m src.upgrade.verification --verify
# Actual report generation: default next supported target, no training/network.
python -m src.upgrade.report_generator
python -m src.upgrade.report_generator --target 2026-12-07 --output reports/upgrade/weekly_report.pdf
# Optional offline research/training commands; NOT prerequisites for demo.
python -m src.upgrade.forecast --train
python -m src.upgrade.calibration --train
python -m src.upgrade.anomaly --train
python -m src.upgrade.drift --evaluate
python -m src.upgrade.context --prepare
python -m src.upgrade.context --experiment
python -m src.upgrade.assistant --train
python -m src.upgrade.assistant --ask "How accurate is the model?"
python -m src.forecast --evaluate
# Development validation (larger optional geospatial dependencies).
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

The explicit report date above is a snapshot-era example, not a hardcoded runtime default. CLI default target moves with Chicago time and the supported observed origin; once no future week remains, refresh eligible observations. Never merely extend the date picker or invent observations.

Report outputs: PDF, strict JSON and separate forecast/evaluation/history/verification/anomaly/drift/context CSVs share one report ID and captured data. Generate Report performs the work explicitly; ordinary reruns do not fit models or call APIs. Download values retain the capture timestamp; changing target/snapshot/model disables stale downloads until regeneration.

Troubleshooting: run from project root; use matching dependency versions; absent/corrupt models produce unavailable errors; restore required artifacts from `artifact_manifest.json`. Missing external source leaves the last valid snapshot. A future forecast remains pending even after its date passes until genuine complete outcomes exist. For historical rebuilds, obtain source records separately; they are intentionally omitted from the sanitized submission.

See [final verification](docs/FINAL_PROJECT_VERIFICATION.md), [manual UI checklist](docs/FINAL_MANUAL_UI_CHECKLIST.md), [navigation](docs/COMPLETE_FEATURE_NAVIGATION_GUIDE.md), [model cards](docs/MODEL_CARDS.md), [data cards](docs/DATA_CARDS.md), [limitations](docs/KNOWN_LIMITATIONS.md) and [demo/viva](docs/FINAL_DEMO_AND_VIVA_GUIDE.md). Strict readiness and any unresolved evidence are stated there, not hidden behind a passing test count.


Rebuild the sanitized submission with `python scripts/package_submission.py`. It writes the ZIP and external receipt in the parent directory; the original working data and Git repository remain untouched. The receipt contains exact archive bytes,SHA256,file count and staging location.

Archive verification: `python scripts/verify_submission.py` checks ZIP integrity, every manifest hash, absence of raw individual records/environments, all seven extracted pages and offline PDF generation. It writes an external verification receipt next to the ZIP.

## Day5: dynamic forecasting modes and synchronization

The sidebar defaults to **Future Forecasting**. Its single **Forecast target date** drives Overview, chart, saved forecast and reports; generic assistant forecast requests use that target. **Historical Replay** reveals the original classifier's **Origin week**, independently retained. October26 was the last origin in the saved classifier table, not a hardcoded future limit of the aggregate model.

Use the saved eight-horizon model without retraining. The observed origin comes from validated complete Chicago weeks. With current origin9Nov2026 and audit date5Dec2026, future selection spans7Dec2026–10Jan2027; bounds update from real observations/current date. Expired horizons are rejected.

```bash
# Explicit online refresh plus verification and monitoring (manual UI does the same):
python -m src.upgrade.sync_job
# Optional external scheduler — inspection/templates only, not installation:
python -m src.upgrade.sync_job --scheduler-status
python -m src.upgrade.sync_job --print-cron
```

To enable a daily06:15 job in the cron host timezone, paste the printed line once into `crontab -e`, preserving other jobs; verify with `crontab -l`, scheduler status and your cron service. No schedule is installed automatically. Ordinary Streamlit reruns never fetch or retrain. Full setup, failure handling and limitations: [Day5 report](docs/DAY_5_DYNAMIC_FORECASTING_REPORT.md). Simple checks: [Day5 UI checklist](docs/DAY_5_MANUAL_UI_CHECKLIST.md).

The existing Day4 submission ZIP remains a Day4 archive. Day5 changes are in the current working project; rebuild and verify packaging deliberately if submitting this newer version.

### Original geographic objective audit

Selecting a future citywide week does not generate future cell risks or a patrol recommendation. The geographic pages retain their frozen historical classifier target; every page identifies both models and dataset versions separately. See [Original objective gap analysis](docs/ORIGINAL_OBJECTIVE_GAP_ANALYSIS.md) for reproduced train/validation/test scores, source-code evidence and the independent hypothetical resource simulation demo. Run the working tests with `.venv/bin/python -m pytest -q tests` to avoid collecting the archived submission copy.
