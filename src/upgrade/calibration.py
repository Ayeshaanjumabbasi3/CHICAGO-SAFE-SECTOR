"""Research-only classifier temperature scaling; never modifies patrol inputs."""
import argparse
from datetime import datetime, timezone
import json

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import log_loss

from . import forecast as f

PROBABILITIES = ['p_low', 'p_med', 'p_high']
MODEL = f.MODEL_DIR / 'temperature_scaler.joblib'
META = f.MODEL_DIR / 'temperature_scaler.manifest.json'
REPORT = f.REPORT_DIR / 'calibration_metrics.json'


def transform(probabilities, temperature):
    p = np.asarray(probabilities, dtype=float)
    if p.ndim != 2 or p.shape[1] != 3 or not np.isfinite(p).all() or (p < 0).any() or not np.allclose(p.sum(1), 1):
        raise ValueError('Expected finite normalized probabilities in Low/Medium/High order.')
    if not np.isfinite(temperature) or temperature <= 0:
        raise ValueError('Temperature must be positive and finite.')
    logits = np.log(np.clip(p, 1e-12, 1)) / temperature
    logits -= logits.max(axis=1, keepdims=True)
    exp = np.exp(logits)
    return exp / exp.sum(axis=1, keepdims=True)


def score(y, p, bins=10):
    p = transform(p, 1)
    y = np.asarray(y, dtype=int)
    if len(y) != len(p) or not np.isin(y, [0, 1, 2]).all() or len(y) == 0:
        raise ValueError('Nonempty class labels 0, 1, 2 are required.')
    confidence = p.max(axis=1)
    correct = p.argmax(axis=1) == y
    groups = np.minimum((confidence*bins).astype(int), bins-1)
    reliability, ece = [], 0.0
    for i in range(bins):
        mask = groups == i
        n = int(mask.sum())
        acc, conf = (float(correct[mask].mean()), float(confidence[mask].mean())) if n else (None, None)
        if n:
            ece += n / len(y) * abs(acc - conf)
        reliability.append({'bin_lower': i/bins, 'bin_upper': (i+1)/bins, 'n': n, 'accuracy': acc, 'confidence': conf})
    return {'n': len(y), 'brier': float(np.mean(np.sum((p - np.eye(3)[y])**2, axis=1))),
            'log_loss': float(log_loss(y, p, labels=[0, 1, 2])), 'ece': ece,
            'accuracy': float(correct.mean()), 'reliability': reliability}


def fit_temperature(y, probabilities):
    # Fixed search specification; no test labels enter selection.
    grid = np.linspace(.25, 4, 151)
    losses = [float(log_loss(y, transform(probabilities, t), labels=[0, 1, 2])) for t in grid]
    return float(grid[np.argmin(losses)]), [{'temperature': float(t), 'log_loss': v} for t,v in zip(grid, losses)]


def train():
    val_path, test_path = f.ROOT/'reports/predictions_val.parquet', f.ROOT/'reports/predictions_test.parquet'
    validation, test = pd.read_parquet(val_path), pd.read_parquet(test_path)
    provenance = json.loads((f.ROOT/'reports/val_metrics.json').read_text())['provenance']
    classifier_hash = f._sha(f.ROOT/'models/lgbm.joblib')
    if provenance['model_sha256'] != classifier_hash:
        raise ValueError('Classifier differs from saved validation predictions.')
    if json.loads((f.ROOT/'reports/test_metrics.json').read_text())['provenance']['model_sha256'] != classifier_hash:
        raise ValueError('Classifier differs from saved test predictions.')
    # Original classifier selection used all validation rows; splitting them now
    # would not undo that reuse. Reuse the original feature builder on the
    # reserved post-validation/pre-test gap, without fitting the classifier.
    from src.features import build_table
    gap, features = build_table(origin_splits=('gap',))
    gap = gap[(gap.week_start > validation.week_start.max()) & (gap.week_start < test.week_start.min())]
    if gap.empty:
        raise ValueError('Independent calibration gap is absent; do not reuse selection/test labels.')
    classifier = joblib.load(f.ROOT/'models/lgbm.joblib')
    if list(classifier.classes_) != [0,1,2] or list(classifier.feature_name_) != features:
        raise ValueError('Classifier class or feature order mismatch.')
    calibration=gap[['cell','week_start','next_level']].copy()
    calibration[PROBABILITIES]=classifier.predict_proba(gap[features].astype('float32'))
    gap_path=f.REPORT_DIR/'calibration_gap_predictions.parquet'
    calibration.to_parquet(gap_path,index=False)
    if validation.week_start.max() >= test.week_start.min():
        raise ValueError('Calibration and test periods overlap.')
    temperature, grid = fit_temperature(calibration.next_level, calibration[PROBABILITIES])
    calibrated = transform(test[PROBABILITIES], temperature)
    version = f._sha(gap_path)[:10] + f'-T{temperature:.3f}'
    bundle = {'temperature': temperature, 'classes': ['Low', 'Medium', 'High'], 'model_version': version,
              'classifier_sha256': classifier_hash, 'feature_order': PROBABILITIES}
    joblib.dump(bundle, MODEL)
    metadata = {**bundle, 'model_sha256': f._sha(MODEL), 'created_at_utc': datetime.now(timezone.utc).isoformat(),
                'calibration_start': str(calibration.week_start.min().date()), 'calibration_end': str(calibration.week_start.max().date()),
                'calibration_n': len(calibration), 'calibration_weeks': calibration.week_start.nunique(),
                'validation_predictions_sha256': f._sha(val_path), 'test_predictions_sha256': f._sha(test_path),
                'calibration_predictions_sha256': f._sha(gap_path), 'calibration_source':'reserved gap origins after validation and before test',
                'caveat': 'Classifier selection used the original full validation period. To avoid reusing it, temperature fits only the previously excluded post-validation/pre-test gap week. This is 817 spatially correlated cells from one week, so effective sample size and temporal representativeness are limited. No test labels select temperature; research only.'}
    META.write_text(json.dumps(metadata, indent=2))
    report = {'model_version': version, 'temperature': temperature, 'raw': score(test.next_level, test[PROBABILITIES]),
              'calibrated': score(test.next_level, calibrated), 'validation_grid': grid,
              'test_start': str(test.week_start.min().date()), 'test_end': str(test.week_start.max().date()), **metadata}
    REPORT.write_text(json.dumps(report, indent=2))
    out = test[['cell', 'week_start', 'next_level']].copy()
    out[PROBABILITIES] = calibrated
    out.to_parquet(f.REPORT_DIR/'calibrated_test_probabilities.parquet', index=False)
    return report


def load():
    meta = json.loads(META.read_text())
    if f._sha(MODEL) != meta['model_sha256'] or f._sha(f.ROOT/'models/lgbm.joblib') != meta['classifier_sha256']:
        raise ValueError('Calibration artifact/model mismatch. Run the offline calibration command.')
    bundle = joblib.load(MODEL)
    if bundle['classes'] != ['Low', 'Medium', 'High'] or bundle['feature_order'] != PROBABILITIES:
        raise ValueError('Calibration class order mismatch.')
    return bundle


def render():
    from . import enabled
    if not enabled("calibration"):
        return
    import altair as alt
    import streamlit as st
    with st.expander('Classifier probability calibration'):
        try:
            bundle = load()
            report = json.loads(REPORT.read_text())
            if report['model_version'] != bundle['model_version']:
                raise ValueError('Calibration report version mismatch.')
            st.write(f"Temperature: {bundle['temperature']:.3f} · calibration: {report['calibration_start']}–{report['calibration_end']} ({report['calibration_n']:,} rows) · test: {report['test_start']}–{report['test_end']}")
            st.dataframe(pd.DataFrame([{'Probabilities': name, **{k:v for k,v in report[name].items() if k != 'reliability'}} for name in ['raw','calibrated']]), hide_index=True)
            bins = pd.DataFrame([{**row, 'Probabilities': name} for name in ['raw','calibrated'] for row in report[name]['reliability']])
            chart = alt.Chart(bins.dropna()).mark_line(point=True).encode(x=alt.X('confidence:Q',scale=alt.Scale(domain=[0,1])), y=alt.Y('accuracy:Q',scale=alt.Scale(domain=[0,1])), color='Probabilities:N', tooltip=['confidence','accuracy','n'])
            diagonal = alt.Chart(pd.DataFrame({'x':[0,1],'y':[0,1]})).mark_line(strokeDash=[4,4],color='gray').encode(x='x:Q',y='y:Q')
            st.altair_chart(chart + diagonal)
            st.dataframe(bins, hide_index=True)
            st.caption(report['caveat'])
        except (OSError, ValueError, KeyError) as exc:
            st.info(f'Calibration unavailable: {exc}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--train', action='store_true')
    args = parser.parse_args()
    if args.train:
        report = train()
        print(json.dumps({k:report[k] for k in ['temperature','raw','calibrated']}, indent=2))
