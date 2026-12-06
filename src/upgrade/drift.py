"""Read-only input/performance monitoring; never replaces a trained model."""
import argparse
from datetime import datetime, timezone
import json

import numpy as np
import pandas as pd
from scipy.stats import ks_2samp

from . import forecast as f
from . import verification as ledger

REPORT = f.REPORT_DIR/'drift_metrics.json'


def distribution(reference, current, bins=10, minimum=12):
    reference, current = np.asarray(reference,dtype=float), np.asarray(current,dtype=float)
    if not np.isfinite(reference).all() or not np.isfinite(current).all():
        raise ValueError('Drift inputs must be finite observations.')
    if len(reference)<minimum or len(current)<minimum:
        return {'status':'unavailable','reference_n':len(reference),'current_n':len(current),'psi':None,'ks_statistic':None,'ks_pvalue':None}
    unique = np.unique(np.quantile(reference,np.linspace(0,1,bins+1)))
    if len(unique)==1:
        epsilon=max(abs(unique[0])*1e-6,1e-6)
        edges=np.array([-np.inf,unique[0]-epsilon,unique[0]+epsilon,np.inf])
    else:
        edges=np.r_[-np.inf,unique[1:-1],np.inf]
    a=np.histogram(reference,bins=edges)[0].astype(float)+1e-6
    b=np.histogram(current,bins=edges)[0].astype(float)+1e-6
    a/=a.sum(); b/=b.sum()
    ks=ks_2samp(reference,current)
    return {'status':'available','reference_n':len(reference),'current_n':len(current),
            'psi':float(np.sum((b-a)*np.log(b/a))), 'ks_statistic':float(ks.statistic),
            'ks_pvalue':float(ks.pvalue), 'bins':len(edges)-1}


def performance(frame, validation_mae, window=12, degradation=1.25, nominal=.90, coverage_tolerance=.10):
    latest = ledger.latest_records(frame)
    live = latest[latest['mode'].eq('live') & latest.verified_at.notna()] if not latest.empty else latest
    result=[]
    for horizon, part in live.groupby('horizon') if not live.empty else []:
        # Multiple model versions must be separated before calling this function.
        part=part.sort_values('target_week').drop_duplicates('target_week',keep='last')
        if len(part)<2*window:
            result.append({'horizon':int(horizon),'status':'unavailable','n':len(part),'reason':f'Need {2*window} distinct matured live target weeks for two windows.'})
            continue
        windows=[part.iloc[-2*window:-window],part.iloc[-window:]]
        scores=[]
        for block in windows:
            row=ledger.summarize(block)
            row['baseline_mae']=float((block.actual_count-block.last_value_baseline).abs().mean()) if 'last_value_baseline' in block and block.last_value_baseline.notna().all() else None
            row['start']=str(block.target_week.min());row['end']=str(block.target_week.max())
            scores.append(row)
        high_error=all(s['mae']>validation_mae*degradation for s in scores)
        low_coverage=all(s['coverage']<nominal-coverage_tolerance for s in scores)
        result.append({'horizon':int(horizon),'status':'review' if high_error or low_coverage else 'within heuristic thresholds',
                       'n':len(part),'windows':scores,'validation_mae_reference':validation_mae,
                       'two_windows_high_error':high_error,'two_windows_low_coverage':low_coverage})
    return result


def calculate(series=None, path=None, now=None, window=12, psi_threshold=.2, degradation=1.25,
              bundle=None, ledger_frame=None, metrics=None):
    if window<12 or psi_threshold<=0 or degradation<=1:
        raise ValueError('Use at least 12 weeks, positive PSI threshold and degradation ratio > 1.')
    series=f.weekly_series() if series is None else series
    if series.index.max()>f.latest_eligible_week(now):
        raise ValueError('Drift monitoring requires complete eligible observations.')
    bundle=f.load_bundle() if bundle is None else bundle
    rows=[]
    reference_end=pd.Timestamp(bundle['model_selection_train_cutoff'])
    train_positions=np.flatnonzero(series.index<=reference_end)
    report={'generated_at_utc':f._clock_values(now)[0].isoformat(), 'model_version':bundle['model_version'],
            'data_cutoff':str(series.index.max().date()), 'window_weeks':window,'psi_threshold':psi_threshold,
            'performance_degradation_ratio':degradation, 'minimum_current_n':12, 'features':[], 'performance':[],
            'caveat':'PSI thresholds are review heuristics; seasonal windows and temporal dependence can cause shifts. KS p-values are exploratory. Input drift is not proof of predictive degradation. No automatic retraining or promotion.'}
    if len(series)<12+window or len(train_positions)<24:
        report.update(status='unavailable',reason='Insufficient historical/current observations.')
        return report
    # Group each horizon separately; constant horizon column need not be monitored.
    for h in range(1,f.MAX_HORIZON+1):
        reference=pd.DataFrame([f._features(series,i,h) for i in train_positions if i>=12 and i+h<len(series) and series.index[i+h]<=reference_end])
        current=pd.DataFrame([f._features(series,i,h) for i in range(len(series)-window,len(series))])
        for feature in [c for c in f.FEATURES if c!='horizon']:
            comparison=distribution(reference[feature],current[feature])
            rows.append({'horizon':h,'feature':feature,**comparison,'review':comparison['psi'] is not None and comparison['psi']>=psi_threshold})
    frame=ledger.records(path or ledger.DB,read_only=True) if ledger_frame is None else ledger_frame.copy()
    if not frame.empty:
        frame=frame[frame.model_version.eq(bundle['model_version'])]
    metrics=json.loads(f.METRICS_PATH.read_text()) if metrics is None else metrics
    reference_mae=min(row['mae'] for row in metrics['validation_grid_mae'])
    report.update(features=rows,status='review' if any(r['review'] for r in rows) else 'within heuristic thresholds',
                  reference_end=str(reference_end.date()), current_start=str(series.index[-window].date()),
                  performance=performance(frame,reference_mae,window,degradation),
                  performance_reference='Pooled validation MAE of selected production configuration; not held-out test MAE.')
    if not report['performance']:
        report['performance_status']='unavailable: no matured live forecasts for this model'
    return report


def save_report(report):
    REPORT.write_text(json.dumps(report,indent=2))
    history=f.REPORT_DIR/'drift_history'
    history.mkdir(exist_ok=True)
    filename=f"{report['data_cutoff']}_{report['model_version']}.json"
    (history/filename).write_text(json.dumps(report,indent=2))
    # Registry records candidates; it does not grant approval or alter inference.
    candidate_report=f.REPORT_DIR/'context_ablation.json'
    candidates=[]
    if candidate_report.exists():
        comparison=json.loads(candidate_report.read_text())
        for name, artifact in comparison['artifacts'].items():
            if name!='existing':
                candidates.append({'name':name, **artifact, 'approved':False,
                                   'evaluation':'Existing historical holdout reused for exploratory comparison; new untouched later evaluation required.',
                                   'human_approval':None})
    registry={'champion':{'model_version':report['model_version'],'path':str(f.MODEL_PATH.relative_to(f.ROOT)),
                          'sha256':f._sha(f.MODEL_PATH)},'challengers':candidates,
              'policy':'No automated replacement. Offline training, later untouched evaluation and recorded human approval required.'}
    (f.MODEL_DIR/'champion_challenger.json').write_text(json.dumps(registry,indent=2))


def render():
    from . import enabled
    if not enabled("drift"):
        return
    import streamlit as st
    with st.expander('Model health and drift'):
        try:
            series=f.weekly_series()
            manifest=json.loads((f.DATA_DIR/'data_manifest.json').read_text())
            freshness=f.freshness_summary(series,manifest)
            st.write(f"Data age: {freshness['dataset_age_days']} days · observed through {freshness['latest_observed_through']} · {freshness['warning']}")
            report=calculate(series)
            st.write(f"Input distribution status: {report['status']} · model {report['model_version']}")
            st.caption(report['caveat'])
            if report['features']:
                table=pd.DataFrame(report['features'])
                h=st.selectbox('Drift horizon',range(1,9),key='upgrade_drift_horizon')
                selected=table[table.horizon.eq(h)]
                st.caption(f"Reference through {report['reference_end']}; current window {report['current_start']}–{report['data_cutoff']}")
                st.dataframe(selected,hide_index=True)
                st.bar_chart(selected.set_index('feature')[['psi']])
            else:
                st.info(report.get('reason','Insufficient observations.'))
            st.markdown('**Live performance monitoring**')
            if not report['performance']:
                st.info(report.get('performance_status','Insufficient matured live outcomes.'))
            for row in report['performance']:
                st.write(f"Horizon {row['horizon']}: {row['status']} · {row['n']} distinct matured targets")
                if 'windows' in row:
                    st.dataframe(pd.DataFrame(row['windows']),hide_index=True)
                else:
                    st.caption(row['reason'])
        except (OSError, ValueError, KeyError) as exc:
            st.info(f'Drift monitoring unavailable: {exc}')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--evaluate',action='store_true')
    args=parser.parse_args()
    if args.evaluate:
        result=calculate()
        save_report(result)
        print(json.dumps(result,indent=2))
