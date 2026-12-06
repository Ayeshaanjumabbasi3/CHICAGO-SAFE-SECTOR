# Dynamic temporal integration implementation plan

Goal: implement the user's Day5 specification without new ML algorithms or retraining.
Architecture: keep original classifier origin independent, share one sidebar aggregate target across Overview/report/assistant, and run synchronization/verification/monitoring through an explicit external job. No networking on ordinary reruns.
Tech stack: existing Streamlit, pandas, LightGBM artifacts, SQLite, Python CLI and optional cron.

The user supplied detailed modes, defaults, integration and tests and explicitly requested implementation. Proceed within that authorization; no extra design approval or unrelated rebuild. Existing extensive user working-tree changes must be preserved.

Approaches: extending original classifier rows would invent unavailable classification features/predictions and is rejected. Adding another model is unnecessary. Selected approach: separate historical and future modes with a shared existing eight-horizon regression selection.

- [x] Reproduce limits from original classifier table vs current aggregate series; baseline tests.
- [x] Write failing temporal/mode/shared-state/synchronization tests.
- [x] Add temporal context/selection helpers; sidebar owns aggregate date widget, Overview consumes it; historical selector in replay only; label original content.
- [x] Pass selected date to read-only assistant forecast retrieval, retain explicit query-date overrides.
- [x] Add post-sync verification/monitoring pipeline, lock execution, accurate scheduler inspection and cron setup instructions. Manual refresh uses same job. No automatic model promotion.
- [x] Verify stale/empty ranges, state persistence across pages, artifact revisions, offline behavior, existing historical outputs, reports and immutable history.
- [x] Run full tests, create Day5 report/checklist and update README/final verification. Do not silently replace Day4 submission ZIP with an unverified version.

Completed verification: 188 tests passed; original seven-page checks and browser selected-target/report flow passed. See Day 5 report for logs and limitations. Day 4 archive preserved.
