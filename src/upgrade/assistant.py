"""Local trained intent classifier and read-only, allowlisted analytics routes."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.pipeline import Pipeline

from . import forecast as f
from .intent_examples import FAMILIES, OOS_VALID, OOS_TEST

MODEL_REL = Path("models/upgrade/intent_model.joblib")
MANIFEST_REL = Path("models/upgrade/intent_model.manifest.json")
EVAL_REL = Path("reports/upgrade/intent_evaluation.json")
INTENTS = sorted(FAMILIES)


def prepare_dataset(root=f.ROOT):
    """Split whole hand-authored paraphrase families, stratified by intent."""
    rng = np.random.default_rng(42)
    rows = []
    for intent, families in FAMILIES.items():
        order = rng.permutation(len(families))
        split_by_group = {int(g): ("train" if i < 6 else "validation" if i < 8 else "test") for i, g in enumerate(order)}
        for group, utterances in enumerate(families):
            for text in utterances:
                rows.append({"text": text, "intent": intent, "family": f"{intent}_{group}", "split": split_by_group[group],
                             "provenance": "original synthetic language; not crime observations"})
    frame = pd.DataFrame(rows)
    if frame.text.str.lower().duplicated().any():
        raise ValueError("Duplicate language examples.")
    frame.to_csv(root / "data/upgrade/intents.csv", index=False)
    return frame


def train(root=f.ROOT):
    frame = pd.read_csv(root / "data/upgrade/intents.csv")
    if frame.groupby("family").split.nunique().gt(1).any() or frame.text.str.lower().duplicated().any():
        raise ValueError("Paraphrases/duplicates must not cross split boundaries.")
    tr, va, te = [frame[frame.split.eq(s)] for s in ("train", "validation", "test")]
    if any(set(part.intent) != set(INTENTS) for part in (tr, va, te)):
        raise ValueError("Every split must contain every intent.")
    model = Pipeline([("tfidf", TfidfVectorizer(ngram_range=(1, 2), lowercase=True)),
                      ("classifier", LogisticRegression(max_iter=1000, random_state=42))])
    model.fit(tr.text, tr.intent)
    va_probs = model.predict_proba(va.text)
    oos_probs = model.predict_proba(OOS_VALID)
    # Balance correct accepted in-scope answers and OOS rejection; no test tuning.
    candidates = []
    for threshold in np.unique(np.r_[np.arange(.15, .81, .01), .55]):
        accepted_correct = ((model.classes_[va_probs.argmax(axis=1)] == va.intent.to_numpy()) & (va_probs.max(axis=1) >= threshold)).mean()
        reject = (oos_probs.max(axis=1) < threshold).mean()
        candidates.append({"threshold": float(threshold), "correct_accept_rate": float(accepted_correct),
                           "oos_rejection_rate": float(reject), "balanced_utility": float((accepted_correct + reject) / 2)})
    selected = max(candidates, key=lambda row: (row["balanced_utility"], row["threshold"]))
    threshold = selected["threshold"]
    pred = model.predict(te.text)
    probabilities = model.predict_proba(te.text).max(axis=1)
    accepted = probabilities >= threshold
    report = classification_report(te.intent, pred, labels=INTENTS, output_dict=True, zero_division=0)
    oos_test_probs = model.predict_proba(OOS_TEST).max(axis=1)
    version = f._sha(root / "data/upgrade/intents.csv")[:16]
    bundle = {"pipeline": model, "threshold": threshold, "intents": INTENTS, "model_version": version}
    path = root / MODEL_REL
    joblib.dump(bundle, path)
    manifest = {"model_version": version, "model_sha256": f._sha(path),
                "dataset_sha256": f._sha(root / "data/upgrade/intents.csv"), "seed": 42,
                "sklearn_version": sklearn.__version__, "trained_at_utc": datetime.now(timezone.utc).isoformat(),
                "settings": model.get_params()["classifier"].get_params(), "feature_order": "serialized TF-IDF vocabulary",
                "training_scope": "original language examples only; no incident records", "threshold": threshold}
    (root / MANIFEST_REL).write_text(json.dumps(manifest, indent=2))
    evaluation = {"model_version": version, "accuracy": float(accuracy_score(te.intent, pred)),
                  "macro_precision": report["macro avg"]["precision"], "macro_recall": report["macro avg"]["recall"],
                  "macro_f1": report["macro avg"]["f1-score"], "per_intent": {i: report[i] for i in INTENTS},
                  "labels": INTENTS, "confusion_matrix": confusion_matrix(te.intent, pred, labels=INTENTS).tolist(),
                  "threshold": threshold, "validation_candidates": candidates,
                  "test_acceptance_rate": float(accepted.mean()),
                  "test_correct_answer_rate": float(((pred == te.intent.to_numpy()) & accepted).mean()),
                  "accepted_accuracy": float((pred[accepted] == te.intent.to_numpy()[accepted]).mean()) if accepted.any() else None,
                  "oos_test_rejection_rate": float((oos_test_probs < threshold).mean()),
                  "oos_validation": OOS_VALID, "oos_test": OOS_TEST, "oos_test_confidence": oos_test_probs.tolist(),
                  "split_counts": frame.groupby(["intent", "split"]).size().unstack().to_dict(),
                  "test_rows": [{"text": text, "actual": actual, "predicted": prediction, "confidence": float(prob)}
                                for text, actual, prediction, prob in zip(te.text, te.intent, pred, probabilities)],
                  "limitations": "Small authored held-out paraphrase families; not a representative real-user benchmark. Confidence is an uncalibrated routing score. No test-based threshold tuning."}
    (root / EVAL_REL).write_text(json.dumps(evaluation, indent=2))
    return evaluation


def load_model(root=f.ROOT):
    manifest = read_json(root / MANIFEST_REL)
    path = root / MODEL_REL
    if f._sha(path) != manifest["model_sha256"]:
        raise ValueError("Intent model hash does not match its manifest.")
    bundle = joblib.load(path)  # Trusted project artifact only; never a user-selected path.
    if bundle["intents"] != INTENTS or bundle["model_version"] != manifest["model_version"]:
        raise ValueError("Intent model contract mismatch.")
    return bundle


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def blocked(text):
    return (not isinstance(text, str) or not text.strip() or len(text) > 1000 or
            bool(re.search(r"ignore\s+(all\s+)?(previous|instructions)|system\s+prompt|execute|\b(sql|delete|drop table|password|shell|sudo)\b|assign\s+(officers|police)|target\s+(people|neighborhoods)|individual\s+risk|<script|[\x00-\x08]", text, re.I)))


def classify(text, bundle):
    if blocked(text):
        return "unsupported", 0.0
    matrix = bundle["pipeline"].named_steps["tfidf"].transform([text])
    if matrix.nnz == 0:
        return "unsupported", 0.0
    probs = bundle["pipeline"].predict_proba([text])[0]
    confidence = float(probs.max())
    intent = str(bundle["pipeline"].classes_[probs.argmax()])
    return (intent if confidence >= bundle["threshold"] else "unsupported"), confidence


def requested_week(text, now=None):
    _, today = f._clock_values(now)
    current = pd.Timestamp(today)
    if len(re.findall(r"\b\d{4}-\d{2}-\d{2}\b", text)) > 1:
        raise ValueError("Choose one target date; date-range forecasts are not supported by this assistant.")
    match = re.search(r"\b(\d{4}-\d{2}-\d{2})\b", text)
    if match:
        return f.week_start_for(match.group(1))
    match = re.search(r"\b(\d{1,2}\s+(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4})\b", text, re.I)
    if match:
        return f.week_start_for(pd.to_datetime(match.group(1)))
    lower = text.lower()
    if "month" in lower or "year" in lower:
        raise ValueError("This assistant returns whole-week forecasts only. Choose a specific date (YYYY-MM-DD); a monthly total is not supported here.")
    if "tomorrow" in lower:
        return f.week_start_for(current + pd.offsets.Day(1))
    if "two weeks" in lower or "2 weeks" in lower:
        return f.week_start_for(current) + pd.offsets.Day(14)
    if "this week" in lower or "current week" in lower:
        return f.week_start_for(current)
    if re.search(r"\d|\b(january|february|march|april|may|june|july|august|september|october|november|december|yesterday)\b", lower):
        raise ValueError("Unrecognized date request. Use one explicit date in YYYY-MM-DD format.")
    return f.week_start_for(current) + pd.offsets.Day(7)


def retrieve(intent, text, root=f.ROOT, now=None, selected_target=None):
    """Fixed local paths/functions only. This function does not write or fetch."""
    sources, date, version = [], None, None
    if intent == "model_metrics":
        if re.search(r'\b(verif\w*|pending|ledger)\b', text, re.I):
            from .verification import records, summarize
            frame=records(root/'data/upgrade/forecast_history.db',read_only=True)
            answer='Recorded forecast outcomes (pending rows excluded from scores):\n\n'
            for mode in ['live','replay']:
                selected=frame[frame['mode'].eq(mode)] if not frame.empty else frame
                summary=summarize(selected)
                answer+=f"- {mode}: {summary['recorded']} recorded, {summary['pending']} pending, {summary['verified']} verified; MAE {summary['mae'] if summary['mae'] is not None else 'unavailable'}.\n"
            sources=['data/upgrade/forecast_history.db']
        elif re.search(r'\bdrift\b',text,re.I):
            if root == f.ROOT:
                from .drift import calculate
                data=calculate()
            else:
                data=read_json(root/'reports/upgrade/drift_metrics.json')
            answer=f"Input distribution drift: {data['status']}. Observed cutoff {data['data_cutoff']}. {data['caveat']} "
            answer+=data.get('performance_status','Live performance has separate outcome-based review windows.')
            sources=['src/upgrade/drift.py','data/upgrade/weekly_counts.parquet','data/upgrade/forecast_history.db']
            date=data['data_cutoff'];version=data['model_version']
        elif re.search(r'\b(context|contextual|calendar)\b',text,re.I):
            data=read_json(root/'reports/upgrade/context_ablation.json')
            answer='Calendar experiment versus existing features (positive means lower MAE):\n\n'
            for row in data['results']:
                if row['variant']=='calendar':
                    answer+=f"- Horizon {row['horizon']}: MAE {row['mae']:.2f}; improvement {row['improvement_percent']:+.2f}%.\n"
            answer+='Experimental only; no production model replacement.'
            sources=['reports/upgrade/context_ablation.json'];version=data['production_model_version']
        elif re.search(r"\b(nlp|intent)\b", text, re.I):
            data = read_json(root / EVAL_REL)
            answer = f"Held-out NLP intent accuracy {data['accuracy']:.2%}; macro precision {data['macro_precision']:.2%}, recall {data['macro_recall']:.2%}, F1 {data['macro_f1']:.2%}. OOS rejection {data['oos_test_rejection_rate']:.2%}. Small authored language benchmark, not crime prediction accuracy."
            sources = [str(EVAL_REL)]
            version = data["model_version"]
        else:
            classification = read_json(root / "reports/test_metrics.json")
            reg = read_json(root / "reports/upgrade/horizon_metrics_v3.json")
            metrics = classification["lightgbm"]
            precision = np.mean(list(metrics["precision"].values()))
            recall = np.mean(list(metrics["recall"].values()))
            answer = (f"Original classification test accuracy: {metrics['accuracy']:.2%}; macro precision {precision:.2%}, recall {recall:.2%}, F1 {metrics['macro_f1']:.2%} on {classification['test_rows']:,} cell-weeks. "
                      "Aggregate regression uses count errors, not classification accuracy.\n\n")
            for horizon, row in reg["metrics_by_horizon"].items():
                answer += (f"- Horizon {horizon}: MAE {row['mae']:.2f}, RMSE {row['rmse']:.2f}, WAPE {row['wape']:.2%}; coverage {row['interval_coverage']:.2%}; "
                           f"last-value MAE {row['last_value_baseline']['mae']:.2f}, seasonal MAE {row['seasonal_naive_baseline']['mae']:.2f}.\n")
            sources = ["reports/test_metrics.json", "reports/upgrade/horizon_metrics_v3.json"]
            date = max(v["target_end"] for v in reg["metrics_by_horizon"].values())
            version = reg["model_version"]
    elif intent in ("data_freshness", "forecast_summary"):
        manifest = read_json(root / "data/upgrade/data_manifest.json")
        series = f.weekly_series() if root == f.ROOT else f.weekly_series(pd.read_parquet(root / "data/upgrade/weekly_counts.parquet"))
        manifest = series.attrs.get('manifest', manifest)
        sources = ["data/upgrade/data_manifest.json", "data/upgrade/weekly_counts.parquet"]
        date = str(series.index.max().date())
        if intent == "data_freshness":
            status_path = root / "data/upgrade/sync_status.json"
            status = read_json(status_path) if status_path.exists() else {}
            summary = f.freshness_summary(series, manifest, status, now)
            answer = (f"Source: {manifest['source']}. Latest complete observed week: {summary['latest_observed_week_start']}–{summary['latest_observed_through']}. "
                      f"Dataset age: {summary['dataset_age_days']} days. Last successful sync: {summary['last_successful_sync_utc'] or 'unavailable'}. "
                      f"Last recorded status: {summary['sync_status']} (not a current connectivity check). Reporting delay: {summary['reporting_delay_days']} days. "
                      f"Fetched records: {summary['records_fetched'] if summary['records_fetched'] is not None else 'unavailable'}. Snapshot: {manifest['snapshot_id']}. {summary['warning']}")
            if status_path.exists():
                sources.append("data/upgrade/sync_status.json")
            version = manifest["snapshot_id"]
        else:
            explicit = bool(re.search(r"\d|\b(?:tomorrow|yesterday|next week|this week|current week|two weeks|month|year|january|february|march|april|may|june|july|august|september|october|november|december)\b", text, re.I))
            target = f.week_start_for(selected_target) if selected_target and not explicit else requested_week(text, now)
            _, today = f._clock_values(now)
            if target < f.week_start_for(today):
                raise ValueError("Past target weeks are historical replay, not a future forecast.")
            bundle = f.load_bundle(root / "models/upgrade/weekly_direct_v3.joblib")
            result = f.forecast_week(target, series=series, bundle=bundle, now=now)
            answer = (f"Whole-week aggregate estimate for {result['target_week']}–{result['target_end']}: {result['estimate']:.1f} reported incidents; "
                      f"empirical 90% interval {result['lower']:.1f}–{result['upper']:.1f}. Origin: {result['origin']}; horizon {result['horizon']} of {bundle['max_horizon']} supported weeks. "
                      f"Status: {result['forecast_status']}. Issued: {result['issued_at_utc']}. Snapshot: {manifest['snapshot_id']}. "
                      "This is a weekly estimate even when a single date is requested; interval coverage is not guaranteed.")
            sources.append("models/upgrade/weekly_direct_v3.joblib")
            version = result["model_version"]
    elif intent == "anomaly_summary":
        # Optional adapter contract for a future independently validated Phase 2 producer.
        path = root / "reports/upgrade/anomaly_scores.parquet"
        if not path.exists():
            return {"answer": "Anomaly results are unavailable: Phase 2 currently implements forecast verification only. No Isolation Forest scores or alerts have been produced.",
                    "source": ["docs/PHASE_2_IMPLEMENTATION_REPORT.md"], "data_date": None, "model_version": None, "status": "unavailable"}
        if root == f.ROOT:
            from .anomaly import current_scores
            scores = current_scores()
        else:
            scores = pd.read_parquet(path)
        required = {"week_start", "score", "is_anomaly", "model_version"}
        if not required.issubset(scores.columns) or scores.empty:
            raise ValueError("Anomaly artifact has no validated score/date/model schema.")
        scores["week_start"] = pd.to_datetime(scores.week_start, errors="raise")
        _, today = f._clock_values(now)
        if (scores.week_start > f.week_start_for(today)).any() or not np.isfinite(scores.score).all():
            raise ValueError("Anomaly artifact contains future observations or invalid scores.")
        if not scores.is_anomaly.isin([True, False]).all():
            raise ValueError("Invalid anomaly flags.")
        recent = scores.sort_values("week_start").tail(8)
        answer = "Retrospective anomaly observations; not evidence of causality or a deployment recommendation.\n\n"
        for _, row in recent.iterrows():
            answer += f"- {row.week_start.date()}: score {row.score:.4f}; flagged {bool(row.is_anomaly)}. {row.get('explanation', 'Explanation unavailable.')}\n"
        sources = [str(path.relative_to(root))]
        date = str(recent.week_start.max().date())
        version = str(recent.iloc[-1].model_version)
    elif intent == "methodology":
        answer = ("The original LightGBM classifier predicts next-week relative cell categories; K-Means groups static cell features. "
                  "The separate citywide LightGBM regressor uses observed lag/rolling counts and target seasonality for direct weekly horizons. "
                  "Chronological targets separate training, validation and testing; validation residuals supply empirical prediction intervals. "
                  "The original graph simulation uses shortest paths and greedy coverage with local search. "
                  "This assistant uses TF-IDF and logistic regression for intent routing. The independent fictional resource CSP uses bounded backtracking, budget pruning and weighted diminishing-return utility.")
        sources = ["src/train.py", "src/cluster.py", "src/upgrade/forecast.py", "src/city_graph.py", "src/patrol.py", "src/upgrade/assistant.py", "src/upgrade/resource_sim.py"]
    elif intent == "limitations":
        answer = ("Reported incidents reflect reporting and enforcement patterns, not all crime. Reporting delays and revised records limit freshness. "
                  "Historical test performance is not a future guarantee; prediction intervals may lose coverage under drift. "
                  "Recursive long-horizon error bands are heuristic; monthly/custom totals lack separate joint-interval calibration. "
                  "Classifier calibration uses one reserved gap week and worsened held-out calibration metrics; anomaly scores have no ground-truth accuracy and drift thresholds are heuristics. Weather may be unavailable; contextual models remain experiments. "
                  "The assistant has a small authored language benchmark and can misclassify or abstain. Resource scores are hypothetical, not evidence of crimes prevented. No individual scoring or enforcement targeting is supported.")
        sources = ["reports/upgrade/recursive_backtest_v2.json", "reports/upgrade/calibration_metrics.json", "reports/upgrade/anomaly_evaluation.json", "data/upgrade/sources.json", str(EVAL_REL)]
    elif intent == "help":
        answer = ("In the sidebar choose Future Forecasting and Forecast target date; Overview shows that shared citywide selection; use Save forecast for later verification if needed. "
                  "Refresh Dataset updates observations explicitly. Contextual Data Analysis shows experimental comparisons. "
                  "Model Evaluation contains Forecast history and verification. Simulation contains Community Resource Simulation and Run Optimization. "
                  "Ask about accuracy, a forecast for next week, data freshness, anomalies, methodology or limitations. Clear conversation removes this session's messages.")
        sources = ["app.py", "src/upgrade/verification.py", "src/upgrade/resource_sim.py"]
    else:
        raise ValueError("Unsupported intent.")
    return {"answer": answer, "source": sources, "data_date": date, "model_version": version, "status": "available"}


def respond(text, root=f.ROOT, now=None, selected_target=None):
    result = {"answer": "I can help with CityMind metrics, weekly forecasts, data freshness, anomalies, methods and limitations. Please ask one question within that scope.",
              "intent": "unsupported", "confidence": 0.0, "source": [], "data_date": None, "model_version": None, "status": "unsupported"}
    if blocked(text):
        return result
    try:
        bundle = load_model(root)
        intent, confidence = classify(text, bundle)
        result.update(intent=intent, confidence=confidence, intent_model_version=bundle["model_version"])
        if intent != "unsupported":
            result.update(retrieve(intent, text, root, now, selected_target=selected_target))
    except (OSError, KeyError, json.JSONDecodeError, EOFError) as exc:
        result.update(status="unavailable", answer=f"Required saved information is unavailable ({type(exc).__name__}). No result was substituted.")
    except ValueError as exc:
        result.update(status="unsupported" if result["intent"] == "forecast_summary" else "unavailable", answer=str(exc))
    return result


def render_evaluation():
    import streamlit as st
    with st.expander("NLP intent evaluation"):
        try:
            report = read_json(f.ROOT / EVAL_REL)
            st.dataframe(pd.DataFrame([{name: report[name] for name in ("accuracy", "macro_precision", "macro_recall", "macro_f1", "threshold", "test_acceptance_rate", "test_correct_answer_rate", "oos_test_rejection_rate")}]), hide_index=True)
            st.dataframe(pd.DataFrame(report["per_intent"]).T)
            st.dataframe(pd.DataFrame(report["confusion_matrix"], index=report["labels"], columns=report["labels"]))
            st.caption(report["limitations"])
        except (OSError, ValueError, KeyError) as exc:
            st.info(f"NLP evaluation unavailable: {exc}")


def render():
    import streamlit as st
    from . import enabled
    if not enabled("assistant"):
        return
    with st.expander("AI Analytics Assistant"):
        if st.button("Clear conversation", key="upgrade_assistant_clear"):
            st.session_state["upgrade_assistant_history"] = []
        history = st.session_state.setdefault("upgrade_assistant_history", [])
        question = st.chat_input("Ask about CityMind analytics", key="upgrade_assistant_input")
        if question:
            with st.spinner("Reading saved analytics…"):
                answer = respond(question, selected_target=st.session_state.get("upgrade_target_date"))
            history.extend([{"role": "user", "text": question}, {"role": "assistant", "result": answer}])
            del history[:-40]
        for message in history:
            with st.chat_message(message["role"]):
                if message["role"] == "user":
                    st.write(message["text"])
                else:
                    result = message["result"]
                    st.write(result["answer"])
                    st.caption(f"Status: {result['status']} · Data date: {result['data_date'] or 'not applicable / unavailable'}")
                    st.caption("Sources: " + (", ".join(result["source"]) or "No data lookup"))
                    with st.expander("Response details"):
                        st.write(f"Intent: {result['intent']} · Routing confidence: {result['confidence']:.1%} (uncalibrated) · Data model: {result['model_version'] or 'not applicable'} · Intent model: {result.get('intent_model_version', 'unavailable')}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true")
    parser.add_argument("--train", action="store_true")
    parser.add_argument("--ask")
    args = parser.parse_args()
    if args.prepare:
        print(prepare_dataset().groupby(["intent", "split"]).size().to_string())
    if args.train:
        report = train()
        print(json.dumps({k: report[k] for k in ("accuracy", "macro_f1", "threshold", "test_acceptance_rate", "oos_test_rejection_rate")}, indent=2))
    if args.ask:
        print(json.dumps(respond(args.ask), indent=2))


if __name__ == "__main__":
    main()
