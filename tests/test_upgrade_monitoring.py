import json
import numpy as np
import pandas as pd
import pytest
from src.upgrade import calibration as c, anomaly as a, drift as d, forecast as f


def test_temperature_probabilities_and_saved_metrics():
    bundle=c.load()
    raw=pd.read_parquet(f.ROOT/'reports/predictions_test.parquet')
    saved=pd.read_parquet(f.REPORT_DIR/'calibrated_test_probabilities.parquet')
    calibrated=c.transform(raw[c.PROBABILITIES],bundle['temperature'])
    assert np.isfinite(calibrated).all() and np.allclose(calibrated.sum(1),1)
    assert np.allclose(saved[c.PROBABILITIES],calibrated)
    assert np.array_equal(calibrated.argmax(1),raw[c.PROBABILITIES].to_numpy().argmax(1))
    report=json.loads(c.REPORT.read_text())
    for name,probs in [('raw',raw[c.PROBABILITIES]),('calibrated',calibrated)]:
        actual=c.score(raw.next_level,probs)
        for metric in ['brier','log_loss','ece','accuracy']:
            assert actual[metric]==pytest.approx(report[name][metric])
        assert sum(row['n'] for row in actual['reliability'])==len(raw)
    val=pd.read_parquet(f.ROOT/'reports/predictions_val.parquet')
    subset=pd.read_parquet(f.REPORT_DIR/'calibration_gap_predictions.parquet')
    assert subset.week_start.min()>val.week_start.max()
    temperature,_=c.fit_temperature(subset.next_level,subset[c.PROBABILITIES])
    assert temperature==bundle['temperature']
    assert subset.week_start.max()<raw.week_start.min()
    assert len(subset)==817 and subset.week_start.nunique()==1


@pytest.mark.parametrize('p,t', [([[.1,.2,.3]],1),([[1,np.nan,0]],1),([[.2,.3,.5]],0),([[-1,1,1]],1)])
def test_calibration_rejects_invalid(p,t):
    with pytest.raises(ValueError):c.transform(p,t)


def test_anomaly_prefix_no_leakage_and_constant_missing():
    series=f.weekly_series()
    actual=a.features(series.iloc[:100])
    changed=series.copy();changed.iloc[100:]=99999
    pd.testing.assert_frame_equal(actual,a.features(changed).iloc[:len(actual)].reset_index(drop=True))
    constant=pd.Series(5.0,index=pd.date_range('2020-01-06',periods=30,freq='W-MON'))
    features=a.features(constant)
    assert np.isfinite(features[a.FEATURES+['robust_z']]).all().all()
    assert features.robust_z.eq(0).all()
    with pytest.raises(ValueError):a.features(constant.drop(constant.index[15]))
    bad=constant.copy();bad.iloc[10]=np.nan
    with pytest.raises(ValueError):a.features(bad)


def test_anomaly_real_model_threshold_and_dynamic_scores():
    bundle=a.load();series=f.weekly_series()
    first=a.current_scores(series)
    second=a.current_scores(series)
    pd.testing.assert_frame_equal(first,second)
    assert bundle['detector'].n_estimators==150 and bundle['detector'].random_state==42
    report=json.loads(a.REPORT.read_text())
    frame=a.features(series)
    valid=frame[frame.week_start.between(report['validation_start'],report['validation_end'])]
    scores=a.infer(valid,bundle).score
    assert np.quantile(scores,.97,method='higher')==bundle['threshold']
    train=frame[frame.week_start<=pd.Timestamp(report['train_end'])]
    # Training starts at the explicitly documented train interval.
    train=train[train.week_start>=series.index[f._period_indices(series)['train'][0]]]
    assert np.allclose(bundle['scaler'].mean_,train[a.FEATURES].mean())
    spike=series.copy();spike.iloc[-1]*=10
    flagged=a.current_scores(spike)
    assert flagged.iloc[-1].is_anomaly
    assert flagged.iloc[-1].score>first.iloc[-1].score
    assert len(first)==len(series)-12


def test_drift_identical_shifted_constant_and_insufficient():
    x=np.arange(100,dtype=float)
    assert d.distribution(x,x)['psi']==pytest.approx(0)
    assert d.distribution(x,x)['ks_statistic']==0
    assert d.distribution(x,x+1000)['psi']>.2
    assert d.distribution(np.ones(20),np.ones(20))['psi']==pytest.approx(0)
    assert d.distribution(np.ones(20),np.full(20,2))['psi']>.2
    assert d.distribution(x,[1,2])['status']=='unavailable'
    with pytest.raises(ValueError):d.distribution([1,np.nan],[1,2])


def test_actual_drift_horizons_reference_and_empty_live(tmp_path):
    report=d.calculate(path=tmp_path/'absent.db')
    assert len(report['features'])==8*(len(f.FEATURES)-1)
    assert set(row['horizon'] for row in report['features'])==set(range(1,9))
    assert not report['performance'] and 'unavailable' in report['performance_status']
    assert not (tmp_path/'absent.db').exists()
    assert d.calculate(f.weekly_series().iloc[:20],path=tmp_path/'absent.db')['status']=='unavailable'


def test_performance_requires_two_matured_live_windows():
    rows=[]
    for i,week in enumerate(pd.date_range('2025-01-06',periods=24,freq='W-MON')):
        rows.append(dict(id=i,target_week=str(week.date()),horizon=1,mode='live',actual_count=10,point=30,
                         absolute_error=20,squared_error=400,covered=0,last_value_baseline=12,
                         verified_at='2026-01-01',outcome_available_at='2026-01-01'))
    frame=pd.DataFrame(rows)
    assert d.performance(frame.iloc[:23],10)[0]['status']=='unavailable'
    out=d.performance(frame,10)[0]
    assert out['status']=='review' and out['two_windows_high_error']
    assert out['windows'][0]['baseline_mae']==2
    frame['mode']='replay'
    assert d.performance(frame,10)==[]
