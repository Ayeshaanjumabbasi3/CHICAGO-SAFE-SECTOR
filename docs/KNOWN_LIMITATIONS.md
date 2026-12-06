# Known limitations

- Mandatory real-outage validation remains unverified: no independent labeled source-outage catalog is available. Synthetic outage/spike tests are not evidence of real-world detector accuracy. No labels were invented.
- Historical model training runtimes are unavailable in trustworthy logs. Current inference/startup/CSP/report timings were measured. Valid models were not unnecessarily retrained just for timing.
- The original classifier's test accuracy is 65.28%, macro-F1 63.11%; close validation/test accuracy alone does not establish underfitting or overfitting.
- Direct weekly regression beats seasonal naive at every tested horizon but not persistence at all horizons. Prediction interval coverage is historical, not guaranteed future accuracy.
- Legacy daily/weekly recursion has weak long-range interval coverage; monthly/custom aggregates lose to their seasonal baseline and have very poor empirical joint coverage. They remain labeled exploratory.
- Calibration uses one gap week (817 cells) and slightly worsens Brier/logloss/ECE. Raw classifier probabilities remain the production source.
- No live accuracy can be claimed before genuine eligible outcomes arrive. Current saved future forecast remains pending; the sanitized archive starts with an empty immutable ledger.
- Input drift is a statistical review flag, not confirmed performance degradation. No automatic replacement of models.
- Weather is unavailable; the original specification explicitly permits calendar-only fallback. No weather benefit or invented weather observations.
- The NLP benchmark is small and authored: accuracy75%, macroF1 74.90%, accepted5/28 held-out inputs at the validation-selected threshold. Low coverage limits usability.
- Historical availability reconstruction, reporting delays, fixed categories/geography and retrospective revisions constrain interpretation. Recorded incidents are not all crime.
- No new live API success is claimed in this final integration. Existing real source metadata is preserved; controlled source-failure/update tests run only in isolated paths.
- Screenshots and browser downloads are genuine. Browser automation and selected visual inspection do not prove every possible visual layout is perfect.
- The submission deliberately excludes individual incident records/raw downloads and includes sanitized daily totals for offline use. Full raw-data rebuilding needs the documented source downloads. Without a full incident ledger, revisions outside explicitly re-fetched complete windows cannot be reconciled at incident level. Daily aggregate history is preserved and new ledger weeks must reconcile against published weekly counts.
- Old v1/v2 direct models are retained in the working project for provenance but excluded from the submission as obsolete; v3 is active.

Historical training-time unavailability is an explicitly permitted reporting fallback, not a separate readiness blocker. Strict readiness remains **NOT READY FOR FINAL SUBMISSION** until mandatory real-outage evidence is resolved or the evaluator explicitly accepts those documented limitations. The implemented app and report downloads are usable; this status is not a claim that the passing code is nonfunctional.
