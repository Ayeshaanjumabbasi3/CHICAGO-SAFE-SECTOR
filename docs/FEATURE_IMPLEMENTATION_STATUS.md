# Feature implementation status

Open **Open planning workspace** below the current page. Its four tabs provide comparison, scenarios, confidence evaluation, and history/release tools. Buttons use the Midnight Gold gradient.

| Roadmap | Delivered | Remaining limitation |
|---|---|---|
| 01 Week comparison | Two origin weeks, change map, transition counts | Comparison is in the workspace map |
| 02 Confidence | Top probability, margin, threshold, uncertainty map and table | No patterned cell outlines |
| 03 Cell to patrol | Selected H3 transfers to Patrol Allocation workspace | Selection is not centered on the existing deployment map |
| 04 Map export | PNG with current workspace mode and dates | Does not capture browser pan/zoom or the original page map |
| 05 Freshness | Dataset latest stored week, model file timestamp, origin/target | Source ingestion timestamp is not available in bundled metadata |
| 06 Mode summary | Dates, mode, grid count and uncertain count | — |
| 07 New High list | Ranked table and keyboard searchable cell control | Row clicks do not select the map |
| 08 Cell card | Confidence, margin, probabilities table, copied H3, coverage | Comparison map selection uses a search control |
| 09 Loading/error | Spinner, cached prediction and retry | — |
| 10 Acceptance tests | Existing app tests plus temperature/export tests and targeted app checks | Browser mouse/keyboard end-to-end tests still needed |
| 11 Presets | Save and restore session preset | Session only |
| 12 Share | URL includes baseline, origin, threshold and mode | Uses host URL; no hosting deployment performed |
| 13 Search | Keyboard searchable H3/community selector | No viewport centering |
| 14 Communities | Aggregated risk, uncertainty and coverage table | — |
| 15 Gaps | High/uncovered map mode | — |
| 16 Plans | Constrained model, historical and deterministic random comparison | Expected coverage, not observed incident coverage |
| 17 Constraints | Locked/excluded cells, relocation cap, apply plan | Greedy heuristic may fail even when a feasible plan exists |
| 18 Changes | Full transition count table | — |
| 19 Brief | Two-page PDF map and planning summary | Raster PDF; plan is summarized by count/radius |
| 20 Manifest | SHA256 model/data/app and settings | Does not pin entire runtime environment |
| 21 Calibration | Validation-only temperature search; held-out log loss/Brier comparison | Evaluation only; live probabilities retain original model output |
| 22 Audit | Confidence bins, week/cluster/class confidence and accuracy | Tables, no reliability plot |
| 23 Drift | Mean shifts in training standard deviations | No automated retraining |
| 24 History | Immutable timestamped forecast snapshots and joined observed outcomes | Local file storage |
| 25 Scenarios | Unit/radius controls and constrained plan comparison | — |
| 26 Accessibility | Text labels, searchable keyboard control, accessible table alternative | Full keyboard cell map navigation and grayscale patterns remain |
| 27 Performance | Cached weekly predictions/static geometry and timing | Full payload/first-load profiling remains |
| 28 Sources | Source and limitations drawer and export credits | — |
| 29 Release checks | Model/grid/probability/export checks | Advisory checks; not a deployment gate |
| 30 Decision log | Rationale, settings and patrols saved with manifest | Local snapshots, no multi-user audit database |

This is functional initial coverage of the roadmap, not completion of every original acceptance criterion. Remaining work is explicit above.

Runtime: Pillow is used for image/PDF exports and is already supplied by the current Streamlit environment. No external services or credentials are required.
