"""Check published recursive evaluations against their saved holdout records."""
import json
import numpy as np
import pandas as pd
import pytest
from src.upgrade.forecast import ROOT


@pytest.mark.parametrize('cadence,maximum', [('daily',365), ('weekly',52)])
def test_recursive_metrics_recompute(cadence, maximum):
    folder=ROOT/'reports/upgrade'
    report=json.loads((folder/'recursive_backtest_v2.json').read_text())[cadence]
    frame=pd.read_parquet(folder/f'recursive_{cadence}_test.parquet')
    assert len(frame)==report['holdout_periods']<=maximum
    assert frame.target.min()>pd.Timestamp(report['origin'])
    error=frame.actual-frame.pred
    assert report['model_mae']==pytest.approx(error.abs().mean())
    assert report['model_rmse']==pytest.approx(np.sqrt((error**2).mean()))
    assert report['seasonal_baseline_mae']==pytest.approx((frame.actual-frame.baseline).abs().mean())
    assert report['calibrated_error_band_coverage']==pytest.approx(frame.actual.between(frame.lower,frame.upper).mean())


def test_aggregate_metrics_and_counts_recompute():
    folder=ROOT/'reports/upgrade'
    report=json.loads((folder/'recursive_aggregate_metrics.json').read_text())
    daily=pd.read_parquet(folder/'recursive_daily_test.parquet').set_index('target')
    groups=pd.read_parquet(folder/'recursive_aggregate_test.parquet')
    for row in groups.itertuples():
        part=daily.loc[row.start:row.end]
        assert row.actual==pytest.approx(part.actual.sum())
        assert row.pred==pytest.approx(part.pred.sum())
        assert row.baseline==pytest.approx(part.baseline.sum())
    for metric in report['results']:
        part=groups[groups['mode']==metric['mode']]
        error=part.actual-part.pred
        assert metric['n']==len(part)
        assert metric['mae']==pytest.approx(error.abs().mean())
        assert metric['rmse']==pytest.approx(np.sqrt((error**2).mean()))
        assert metric['coverage']==pytest.approx(part.actual.between(part.lower,part.upper).mean())
