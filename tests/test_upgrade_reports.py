from copy import deepcopy
from datetime import datetime,timezone
from io import BytesIO
import json
import numpy as np
import pandas as pd
import pytest
from pypdf import PdfReader
from src.upgrade import report_generator as r,forecast as f,verification as v

NOW=datetime(2026,12,4,12,tzinfo=timezone.utc)

@pytest.fixture(scope='module')
def captured(tmp_path_factory):
    return r.capture('2026-12-07',now=NOW,ledger_path=tmp_path_factory.mktemp('reports')/'empty.db')


def test_report_snapshot_sources_and_empty_ledger(captured):
    series=f.weekly_series();expected=f.forecast_for_date('2026-12-07',series=series,now=NOW)
    for k in ['estimate','lower','upper','origin','horizon','model_version']:
        assert captured['forecast'][k]==expected[k]
    assert captured['metadata']['dataset_snapshot_id']==series.attrs['manifest']['snapshot_id']
    assert captured['verification']['summaries']['live']['verified']==0
    assert captured['verification']['summaries']['live']['mae'] is None
    metrics=json.loads(f.METRICS_PATH.read_text())
    for row in captured['evaluation']['horizons']:
        source=metrics['metrics_by_horizon'][str(row['horizon_weeks'])]
        assert row['mae_incidents']==source['mae']
        assert row['interval_coverage_percent']==100*source['interval_coverage']


def test_exports_and_pdf_are_consistent(captured):
    decoded=json.loads(r.json_bytes(captured))
    csv=pd.read_csv(BytesIO(r.csv_exports(captured)['forecast']))
    assert csv.estimate.iloc[0]==pytest.approx(decoded['forecast']['estimate'])
    pdf=r.pdf_bytes(captured);reader=PdfReader(BytesIO(pdf))
    text='\n'.join(p.extract_text() for p in reader.pages)
    for key in ['estimate','lower','upper']:
        assert f"{decoded['forecast'][key]:,.3f}" in text
    for key in ['dataset_snapshot_id','model_version','report_id']:
        assert decoded['metadata'][key] in text
    assert 'No verified outcomes' in text and len(reader.pages)>2
    assert 'H. Observed anomaly review' in text and 'L. References' in text


def test_pdf_unicode_and_long_tables(captured):
    report=deepcopy(captured)
    report['metadata']['title']='CityMind – café Δ forecast'
    report['evaluation']['horizons']*=12
    reader=PdfReader(BytesIO(r.pdf_bytes(report)))
    text='\n'.join(p.extract_text() for p in reader.pages)
    assert 'café Δ' in text
    assert text.count('Horizon')>=3
    assert all('Page ' in p.extract_text() for p in reader.pages)


def test_strict_json_nonfinite():
    obj=json.loads(r.json_bytes({'nan':np.nan,'inf':float('inf'),'missing':pd.NA,'date':pd.Timestamp('2027-01-04')}))
    assert obj=={'nan':None,'inf':None,'missing':None,'date':'2027-01-04T00:00:00'}


def test_selected_week_changes_and_snapshot_advances(tmp_path):
    series=f.weekly_series();bundle=f.load_bundle()
    first=r.capture('2026-12-07',series=series,bundle=bundle,now=NOW,ledger_path=tmp_path/'empty.db')
    second=r.capture('2026-12-14',series=series,bundle=bundle,now=NOW,ledger_path=tmp_path/'empty.db')
    assert first['forecast']['horizon']+1==second['forecast']['horizon']
    series.loc[series.index[-1]+pd.Timedelta(days=7)]=1400
    series.attrs['manifest']=dict(series.attrs['manifest'],snapshot_id='isolated-test-update')
    third=r.capture('2026-12-14',series=series,bundle=bundle,now=datetime(2026,12,11,tzinfo=timezone.utc),ledger_path=tmp_path/'empty.db')
    assert third['metadata']['dataset_snapshot_id']=='isolated-test-update'
    assert third['forecast']['origin']=='2026-11-16'
    assert third['anomaly']['end'].startswith('2026-11-16')
    assert third['drift']['data_cutoff']=='2026-11-16'
    assert first['forecast']['origin']=='2026-11-09' # Previous snapshot not mutated.


def test_ui_forecast_mismatch_rejected(captured):
    bad=dict(captured['forecast'],estimate=-1)
    with pytest.raises(ValueError,match='does not match'):
        r.capture('2026-12-07',now=NOW,selected_forecast=bad)


def test_missing_evaluation_is_unavailable(tmp_path,monkeypatch):
    monkeypatch.setattr(f,'METRICS_PATH',f.REPORT_DIR/'does_not_exist.json')
    result=r.capture('2026-12-07',now=NOW,ledger_path=tmp_path/'empty.db')
    assert result['evaluation']['status']=='unavailable'
    assert not result['evaluation']['horizons']
    assert r.pdf_bytes(result).startswith(b'%PDF')


def test_report_is_offline_read_only(tmp_path,monkeypatch):
    from sklearn.base import BaseEstimator
    import socket
    def no(*a,**kw):raise AssertionError('Network or training during export')
    monkeypatch.setattr(socket,'create_connection',no)
    monkeypatch.setattr(f,'train_and_evaluate',no)
    db=tmp_path/'not-created.db'
    r.capture('2026-12-07',now=NOW,ledger_path=db)
    assert not db.exists()


def test_unsupported_target_rejected():
    with pytest.raises(ValueError):r.capture('2030-01-01',now=NOW)


def test_report_ui_generate_and_invalidation(snapshot_clock):
    from streamlit.testing.v1 import AppTest
    app=AppTest.from_file(f.ROOT/'app.py',default_timeout=90).run()
    assert not app.exception
    app.button(key='upgrade_report_generate').click().run()
    assert not app.exception
    saved=app.session_state['upgrade_report_output']
    assert saved[2].startswith(b'%PDF')
    assert saved[1]['forecast']['target_week']==str(f.week_start_for(app.date_input(key='upgrade_forecast_target').value).date())
    assert app.get('download_button')
    date=app.date_input(key='upgrade_forecast_target').value
    app.date_input(key='upgrade_forecast_target').set_value(date+pd.Timedelta(days=7)).run()
    assert any('Generate a new report' in info.value for info in app.info)


def test_report_ui_failure_does_not_keep_stale_download(monkeypatch, snapshot_clock):
    from streamlit.testing.v1 import AppTest
    def fail(*a,**kw):raise ValueError('controlled PDF failure')
    monkeypatch.setattr(r,'pdf_bytes',fail)
    app=AppTest.from_file(f.ROOT/'app.py',default_timeout=90).run()
    app.button(key='upgrade_report_generate').click().run()
    assert not app.exception
    assert any('controlled PDF failure' in error.value for error in app.error)
    assert 'upgrade_report_output' not in app.session_state


def test_sanitized_daily_fallback(tmp_path,monkeypatch):
    from src import forecast as legacy
    source=legacy.historical_series()
    root=tmp_path/'data';(root/'upgrade').mkdir(parents=True);(root/'processed').mkdir()
    pd.DataFrame({'date':source.index,'count':source.values}).to_parquet(root/'upgrade/daily_counts.parquet',index=False)
    monkeypatch.setattr(legacy,'PROC',root/'processed')
    monkeypatch.setattr(legacy,'INCIDENT_LEDGER',root/'upgrade/missing.parquet')
    loaded=legacy.historical_series()
    np.testing.assert_array_equal(loaded.values,source.values)
    assert loaded.index.equals(source.index)
    invalid=pd.read_parquet(root/'upgrade/daily_counts.parquet').iloc[1::2]
    invalid.to_parquet(root/'upgrade/daily_counts.parquet',index=False)
    with pytest.raises(ValueError,match='missing dates'):legacy.historical_series()


def test_verification_cli_read_only(tmp_path,monkeypatch,capsys):
    import sys
    db=tmp_path/'absent.db'
    monkeypatch.setattr(sys,'argv',['verification','--summary','--db',str(db)])
    v.main()
    result=json.loads(capsys.readouterr().out)
    assert result['live']['recorded']==0 and result['live']['mae'] is None
    assert not db.exists()


def test_sanitized_history_survives_partial_ledger_sync(tmp_path,monkeypatch):
    from src import forecast as legacy
    from src.upgrade import data_sync
    folder=tmp_path/'data/upgrade';folder.mkdir(parents=True)
    proc=tmp_path/'data/processed';proc.mkdir()
    base=pd.DataFrame({'date':pd.date_range('2026-01-05',periods=14),'count':2.0})
    base.to_parquet(folder/'daily_counts.parquet',index=False)
    # Explicit test data: one newly published complete week with one incident.
    pd.DataFrame({'date':pd.to_datetime(['2026-01-21'])}).to_parquet(folder/'incident_ledger.parquet',index=False)
    weekly=pd.DataFrame({'week_start':pd.to_datetime(['2026-01-05','2026-01-12','2026-01-19']),'count':[14,14,1]})
    monkeypatch.setattr(data_sync,'read_snapshot',lambda *a:(weekly,{}))
    monkeypatch.setattr(legacy,'PROC',proc);monkeypatch.setattr(legacy,'INCIDENT_LEDGER',folder/'incident_ledger.parquet')
    actual=legacy.historical_series()
    assert len(actual)==21 and actual.iloc[:14].sum()==28 and actual.iloc[14:].sum()==1
    weekly.loc[2,'count']=2
    with pytest.raises(ValueError,match='do not reconcile'):legacy.historical_series()

    # A successfully published zero-count week can extend daily zero observations.
    pd.DataFrame({'date':pd.to_datetime([])}).to_parquet(folder/'incident_ledger.parquet',index=False)
    weekly.loc[2,'count']=0
    actual=legacy.historical_series()
    assert len(actual)==21 and actual.iloc[14:].sum()==0
