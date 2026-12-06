"""Retrospective citywide anomaly review on observed counts, never forecasting."""
import argparse
from datetime import datetime, timezone
import json

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

from . import forecast as f

FEATURES = ['count', 'expected', 'residual', 'mad', 'change']
MODEL = f.MODEL_DIR/'anomaly_detector.joblib'
META = f.MODEL_DIR/'anomaly_detector.manifest.json'
SCORES = f.REPORT_DIR/'anomaly_scores.parquet'
REPORT = f.REPORT_DIR/'anomaly_evaluation.json'


def features(series):
    series = f.weekly_series(pd.DataFrame({'week_start': series.index, 'count': series.values}))
    rows = []
    for i in range(12, len(series)):
        history = series.iloc[i-12:i].to_numpy()
        median = float(np.median(history))
        mad = float(np.median(np.abs(history - median)))
        count = float(series.iloc[i])
        rows.append({'week_start': series.index[i], 'count': count, 'expected': median,
                     'residual': count - median, 'mad': mad, 'change': count - float(series.iloc[i-1]),
                     'robust_z': (count-median)/(1.4826*max(mad, 1.0)),
                     'expected_lower': max(0, median-3*1.4826*max(mad,1.0)),
                     'expected_upper': median+3*1.4826*max(mad,1.0)})
    return pd.DataFrame(rows, columns=['week_start', *FEATURES, 'robust_z','expected_lower','expected_upper'])


def infer(frame, bundle):
    result = frame.copy()
    if result.empty:
        raise ValueError('At least 13 consecutive observed weeks are needed for anomaly review.')
    transformed = bundle['scaler'].transform(frame[FEATURES])
    result['score'] = -bundle['detector'].score_samples(transformed)
    result['is_anomaly'] = result.score > bundle['threshold']
    result['robust_z_flag'] = result.robust_z.abs() > 3.5
    result['explanation'] = np.where(result.is_anomaly,
        np.where(result.residual >= 0, 'Unusual increase versus prior median; review reporting and data quality.',
                 'Unusual decrease versus prior median; review missing reports or data quality.'), 'No threshold exceedance; not proof of normality.')
    result['model_version'] = bundle['model_version']
    return result


def train(series=None):
    series = f.weekly_series() if series is None else series
    frame = features(series)
    p = f._period_indices(series)
    def part(name):
        lo,hi = p[name]
        return frame[frame.week_start.between(series.index[lo], series.index[hi-1])]
    train_rows, valid, test = part('train'), part('val'), part('test')
    scaler = StandardScaler().fit(train_rows[FEATURES])
    detector = IsolationForest(n_estimators=150, contamination=.03, random_state=42, n_jobs=2).fit(scaler.transform(train_rows[FEATURES]))
    valid_scores = -detector.score_samples(scaler.transform(valid[FEATURES]))
    # Review capacity is a configuration assumption, not an anomaly prevalence label.
    threshold = float(np.quantile(valid_scores, .97, method='higher'))
    dataset_hash = f._sha(f.DATA_DIR/'weekly_counts.parquet')
    version = dataset_hash[:12] + '-if150-v1'
    bundle = {'scaler': scaler, 'detector': detector, 'threshold': threshold, 'model_version': version,
              'feature_order': FEATURES, 'contract': 'prior12-median-mad-count-v1'}
    joblib.dump(bundle, MODEL)
    metadata = {'model_version': version, 'model_sha256': f._sha(MODEL), 'feature_order': FEATURES,
                'contract': bundle['contract'], 'dataset_sha256': dataset_hash,
                'created_at_utc': datetime.now(timezone.utc).isoformat(), 'train_end': str(train_rows.week_start.max().date()),
                'validation_start': str(valid.week_start.min().date()), 'validation_end': str(valid.week_start.max().date()),
                'threshold': threshold, 'contamination_assumption': .03, 'review_capacity_assumption': .03,
                'seed': 42, 'n_estimators': 150, 'train_n': len(train_rows), 'validation_n': len(valid), 'test_n': len(test)}
    META.write_text(json.dumps(metadata, indent=2))
    scores = infer(frame, bundle)
    scores.to_parquet(SCORES, index=False)
    test_scores = infer(test,bundle)
    sensitivity = []
    for rate in [.01,.03,.05]:
        cut = float(np.quantile(valid_scores, 1-rate, method='higher'))
        sensitivity.append({'assumed_review_rate': rate, 'threshold': cut,
                            'validation_alert_rate': float((valid_scores > cut).mean()),
                            'test_alert_rate': float((test_scores.score > cut).mean())})
    # Explicit synthetic sensitivity experiment on copies; never saved as observations.
    perturbed = valid.copy()
    perturbed['count'] = perturbed['expected'] + 10 * 1.4826 * perturbed.mad.clip(lower=1)
    perturbed['residual'] = perturbed['count'] - perturbed['expected']
    perturbed['change'] = perturbed['change'] + perturbed['count'].to_numpy() - valid['count'].to_numpy()
    spike_rate = float(infer(perturbed,bundle).is_anomaly.mean())
    outage = valid.copy()
    outage['count'], outage['residual'], outage['change'] = 0.0, -outage.expected, outage.change - outage['count']
    report = {**metadata, 'test_alert_rate': float(test_scores.is_anomaly.mean()),
              'test_robust_z_alert_rate': float(test_scores.robust_z_flag.mean()),
              'test_baseline_agreement': float((test_scores.is_anomaly == test_scores.robust_z_flag).mean()),
              'threshold_sensitivity': sensitivity, 'synthetic_spike_alert_rate': spike_rate,
              'synthetic_zero_count_alert_rate': float(infer(outage,bundle).is_anomaly.mean()),
              'observed_zero_weeks': int(series.eq(0).sum()), 'known_labeled_outages': None,
              'limitations': 'No ground-truth anomaly labels or labeled outages. Alert rates and robust-z agreement are not accuracy. Synthetic stress tests are separate from real observations. Prior-median band is descriptive, not a forecast interval. No causal or enforcement conclusions.'}
    REPORT.write_text(json.dumps(report, indent=2))
    return report


def load():
    meta = json.loads(META.read_text())
    if f._sha(MODEL) != meta['model_sha256'] or meta['feature_order'] != FEATURES:
        raise ValueError('Anomaly model artifact/feature mismatch.')
    bundle = joblib.load(MODEL)
    if bundle['contract'] != 'prior12-median-mad-count-v1' or bundle['feature_order'] != FEATURES:
        raise ValueError('Anomaly feature contract mismatch.')
    return bundle


def current_scores(series=None, now=None):
    series = f.weekly_series() if series is None else series
    if series.index.max() > f.latest_eligible_week(now):
        raise ValueError('Anomaly review requires complete reporting-delay-eligible observed weeks.')
    return infer(features(series), load())


def render():
    from . import enabled
    if not enabled("anomaly"):
        return
    import altair as alt
    import streamlit as st
    with st.expander('Observed incident anomalies'):
        try:
            scores = current_scores()
            st.caption('Observed data anomalies · Historical reference band')
            recent = scores.tail(53)
            base = alt.Chart(recent).encode(x=alt.X('week_start:T',title='Observed week'))
            band = base.mark_area(opacity=.15,color='#82A6DC').encode(y='expected_lower:Q',y2='expected_upper:Q')
            observed = base.mark_line(color='#FFDB91').encode(y=alt.Y('count:Q',title='Observed incident count'),tooltip=['week_start','count','expected','score'])
            expected = base.mark_line(strokeDash=[4,4],color='#82A6DC').encode(y='expected:Q')
            alerts = base.transform_filter(alt.datum.is_anomaly).mark_point(color='#EE7388',size=85).encode(y='count:Q',tooltip=['week_start','count','score','explanation'])
            st.altair_chart(band+observed+expected+alerts)
            st.write(f"Observed through {scores.week_start.max().date()} · recent alerts {int(recent.is_anomaly.sum())} / {len(recent)} weeks · model {scores.iloc[-1].model_version}")
            st.dataframe(recent[['week_start','count','expected','score','is_anomaly','robust_z_flag','explanation']],hide_index=True)
            if not recent.is_anomaly.any():
                st.info('No threshold exceedances in this observed window.')
            evaluation = json.loads(REPORT.read_text())
            st.write(f"Held-out alert rate {evaluation['test_alert_rate']:.2%}; robust-z alert rate {evaluation['test_robust_z_alert_rate']:.2%}. These are not detection accuracy.")
            st.dataframe(pd.DataFrame(evaluation['threshold_sensitivity']),hide_index=True)
            st.caption(evaluation['limitations'])
        except (OSError, ValueError, KeyError) as exc:
            st.info(f'Anomaly review unavailable: {exc}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--train',action='store_true')
    parser.add_argument('--score',action='store_true')
    args = parser.parse_args()
    if args.train:
        print(json.dumps(train(),indent=2))
    if args.score:
        scores = current_scores()
        scores.to_parquet(SCORES,index=False)
        print(f'Scored {len(scores)} observed weeks through {scores.week_start.max().date()}')
