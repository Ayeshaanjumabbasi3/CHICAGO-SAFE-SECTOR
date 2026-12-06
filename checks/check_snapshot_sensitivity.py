"""Evaluate the existing weekly task with all snapshot-derived predictors excluded."""

import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd

from checks.check_phase5 import check as verify_feature_cutoffs
from src.config import REPORTS
from src.features import DYNAMIC
from src.train import (BASELINE, TEST_FILE, VALIDATION_FILE, input_provenance, labels_of,
                       load_split, metrics, new_lgbm, read_json)


def main():
    verify_feature_cutoffs()
    original = read_json(REPORTS / TEST_FILE)
    validation = read_json(REPORTS / VALIDATION_FILE)
    for key, digest in input_provenance().items():
        if any(result["provenance"][key] != digest for result in (original, validation)):
            raise ValueError("The comparison requires the original evaluation inputs.")

    settings = validation["selected_lightgbm"]
    model = new_lgbm(settings["num_leaves"], settings["learning_rate"])
    model.set_params(n_estimators=settings["best_iteration"])
    train, x_train = load_split("train", DYNAMIC)
    model.fit(x_train, labels_of(train))
    test, x_test = load_split("test", DYNAMIC)
    scores = metrics(labels_of(test), model.predict(x_test, validate_features=True))
    val, _ = load_split("val", DYNAMIC)
    print("Weekly classifier sensitivity to geographic snapshots")
    print("Reproduce from the project root: python checks/check_snapshot_sensitivity.py")
    print(f"Comparison predictors ({len(DYNAMIC)}): {', '.join(DYNAMIC)}")
    print(f"Train: {len(train):,} rows. Test: {len(test):,} rows across "
          f"{test.week_start.nunique()} weeks.")
    for name, previous, following in (("train to validation", train, val),
                                      ("validation to test", val, test)):
        latest = previous.week_start.max() + pd.Timedelta(weeks=1)
        print(f"{name}: latest target week {latest.date()}, "
              f"first following origin {following.week_start.min().date()}.")
    print("Phase 5 cutoff replay passed: zero mismatches across all cells at the first train, "
          "validation, test and unlabeled origins and the last test origin.")
    print(f"Fixed original validation settings: {settings['num_leaves']} leaves, "
          f"learning rate {settings['learning_rate']}, {settings['best_iteration']} rounds.")
    print("Held-out evaluation                         Macro-F1  Accuracy")
    for label, result in (("Last-week baseline", original[BASELINE]),
                          ("Original classifier (24 inputs)", original["lightgbm"]),
                          ("Incident history and calendar only", scores)):
        print(f"{label:42} {result['macro_f1']:.4f}    {result['accuracy']:.2%}")
    print("The comparison excludes ACS, OSM and their derived clusters. It uses the same "
          "training-selected cells, geographic boundaries and retrospective incident panel. "
          "Historical reporting revisions and the original model's snapshot timing remain limitations.")


if __name__ == "__main__":
    main()
