"""Cross-phase fixtures stay entirely in temporary directories/databases."""
from datetime import datetime, timezone, timedelta
import json
import sqlite3
import numpy as np
import pandas as pd
import pytest
from src.upgrade import data_sync as sync, forecast as f, verification as v, anomaly as a, drift as d, assistant


def test_sync_forecast_ledger_verification_monitoring_restart(tmp_path,monkeypatch):
    directory=tmp_path/'upgrade';directory.mkdir()
    for key,name in [('OUTPUT','weekly_counts.parquet'),('MANIFEST','data_manifest.json'),('STATUS','sync_status.json'),('INCIDENT_LEDGER','incident_ledger.parquet')]:
        monkeypatch.setattr(sync,key,directory/name)
    import shutil
    shutil.copy2(f.DATA_DIR/'weekly_counts.parquet',sync.OUTPUT)
    shutil.copy2(f.DATA_DIR/'data_manifest.json',sync.MANIFEST)
    pd.DataFrame(columns=['id','date','cell','primary_type','week_start']).to_parquet(sync.INCIDENT_LEDGER,index=False)
    original=f.weekly_series(pd.read_parquet(sync.OUTPUT))
    cell=pd.read_parquet(sync.CELLS).iloc[0]
    raw=pd.DataFrame([dict(id='999999999',date='2026-11-18T12:00:00',primary_type='ROBBERY',
                          arrest='false',domestic='false',community_area='1',latitude=str(cell.lat),longitude=str(cell.lng))])
    monkeypatch.setattr(sync,'fetch_range',lambda *_:raw.copy())
    now=datetime(2026,12,10,12,tzinfo=timezone.utc)
    manifest=sync.synchronize(start='2026-11-16',end='2026-11-23',now=now)
    updated=f.weekly_series(pd.read_parquet(sync.OUTPUT))
    pd.testing.assert_series_equal(original,updated.iloc[:-1],check_freq=False)
    assert updated.index[-1]==pd.Timestamp('2026-11-16') and updated.iloc[-1]==1
    assert manifest['snapshot_id']!=json.loads((f.DATA_DIR/'data_manifest.json').read_text())['snapshot_id']
    age=f.freshness_summary(updated,manifest,now=now)
    for days in [1,7,14]:
        later=f.freshness_summary(updated,manifest,now=now+timedelta(days=days))
        assert later['dataset_age_days']==age['dataset_age_days']+days
        assert later['latest_observed_week_start']==age['latest_observed_week_start']
    assert f.forecast_window(updated.index[-1],now)['forecast_origin']=='2026-11-16'
    result=f.forecast_for_date('2026-12-15',series=updated,now=now)
    assert result['origin']=='2026-11-16' and result['horizon']==4
    assert result['forecast_status']=='future' and result['lower']<=result['estimate']<=result['upper']
    from app import _forecast_history_chart
    spec=_forecast_history_chart(updated,f.load_bundle(),8,pd.Timestamp('2026-12-14'),now).to_dict()
    assert '2026-11-16' in json.dumps(spec)
    db=tmp_path/'ledger.db'
    fid=v.save_forecast(result,manifest,db)
    assert v.save_forecast({**result,'estimate':result['estimate']+1},manifest,db)==fid
    assert v.summarize(v.records(db))['pending']==1
    v.verify_snapshot(updated,manifest,db,now)
    assert v.summarize(v.records(db))['pending']==1
    actual=result['estimate']+7
    outcome=pd.concat([updated,pd.Series([100.,101.,102.,actual],index=pd.date_range('2026-11-23',periods=4,freq='W-MON'))])
    matured={**manifest,'snapshot_id':'controlled-matured','fetched_at_utc':'2027-01-04T12:00:00+00:00'}
    mature_clock=datetime(2027,1,4,12,tzinfo=timezone.utc)
    v.verify_snapshot(outcome,matured,db,mature_clock)
    saved=v.records(db,read_only=True)
    assert len(saved)==1 and saved.iloc[0].point==result['estimate']
    summary=v.summarize(saved)
    assert summary['verified']==1 and summary['mae']==pytest.approx(7)
    assert summary['rmse']==pytest.approx(7)
    assert summary['wape']==pytest.approx(7/actual)
    with v.connection(db) as connection:
        with pytest.raises(sqlite3.IntegrityError):connection.execute('UPDATE forecasts SET point=0')
    assert a.current_scores(outcome,now=mature_clock).iloc[-1].week_start==pd.Timestamp('2026-12-14')
    health=d.calculate(outcome,path=db,now=mature_clock)
    assert health['data_cutoff']=='2026-12-14'
    assert health['performance'][0]['status']=='unavailable'  # One outcome is not drift evidence.
    # Reopening the database does not change history or manufacture new records.
    pd.testing.assert_frame_equal(saved,v.records(db,read_only=True))
    # Idempotent sync and an older bounded re-fetch retain newer published weeks.
    second=sync.synchronize(start='2026-11-16',end='2026-11-23',now=now)
    assert second['snapshot_id']==manifest['snapshot_id'] and second['duplicate_records']==1
    monkeypatch.setattr(sync,'fetch_range',lambda *_:pd.DataFrame(columns=sync.FIELDS))
    sync.synchronize(start='2026-11-02',end='2026-11-09',now=now)
    assert pd.read_parquet(sync.OUTPUT).week_start.max()==pd.Timestamp('2026-11-16')
    before=sync.OUTPUT.read_bytes()
    monkeypatch.setattr(sync,'fetch_range',lambda *_:(_ for _ in ()).throw(TimeoutError('controlled unavailable API')))
    with pytest.raises(TimeoutError):sync.synchronize(start='2026-11-16',end='2026-11-23',now=now)
    assert sync.OUTPUT.read_bytes()==before


def test_revision_order_uses_observation_availability(tmp_path):
    db=tmp_path/'history.db'
    result=dict(issued_at_utc='2026-01-04T12:00:00Z',origin='2025-12-29',target_week='2026-01-05',horizon=1,estimate=10,lower=8,upper=12,model_version='fixture')
    manifest=dict(snapshot_id='issued',coverage_version='fixed',target_definition='count')
    v.save_forecast(result,manifest,db)
    series=pd.Series([11.],index=pd.to_datetime(['2026-01-05']))
    for snapshot,available,actual,verified in [('new','2026-02-03T12:00:00Z',13.,'2026-02-04'),('old','2026-02-01T12:00:00Z',11.,'2026-02-05')]:
        v.verify_snapshot(series*0+actual,{**manifest,'snapshot_id':snapshot,'fetched_at_utc':available},db,pd.Timestamp(verified,tz='UTC'))
    assert v.latest_records(v.records(db)).iloc[0].actual_count==13
    assert v.summarize(v.records(db))['mae']==3


def test_missing_observations_not_silent_zero_and_daily_cache_refresh(tmp_path,monkeypatch):
    with pytest.raises(ValueError):f.weekly_series(pd.DataFrame({'week_start':['2026-01-05'],'count':[np.nan]}))
    from src import forecast as recursive
    path=tmp_path/'incidents.parquet'
    pd.DataFrame({'date':['2026-01-01','2026-01-02']}).to_parquet(path)
    monkeypatch.setattr(recursive,'INCIDENT_LEDGER',path)
    assert recursive.historical_series().iloc[-1]==1
    pd.DataFrame({'date':['2026-01-01','2026-01-02','2026-01-02']}).to_parquet(path)
    assert recursive.historical_series().iloc[-1]==2
    monkeypatch.setattr(recursive,'_train',lambda *_:(_ for _ in ()).throw(AssertionError('No runtime training')))
    assert recursive._saved_model('daily')['contract']=='recursive-seasonal-consistent-v2'


def test_assistant_actual_monitoring_context_and_readonly(tmp_path):
    result=assistant.retrieve('anomaly_summary','anomaly scores')
    assert result['status']=='available'
    scores=a.current_scores()
    assert f"{scores.iloc[-1].score:.4f}" in result['answer']
    health=assistant.retrieve('model_metrics','model drift results')
    assert d.calculate()['status'] in health['answer']
    context=assistant.retrieve('model_metrics','contextual model metrics')
    report=json.loads((f.REPORT_DIR/'context_ablation.json').read_text())
    for row in report['results']:
        if row['variant']=='calendar':assert f"{row['mae']:.2f}" in context['answer']
    reply=assistant.retrieve('model_metrics','verified forecasts',root=tmp_path)
    assert '0 recorded' in reply['answer']
    assert not (tmp_path/'data/upgrade/forecast_history.db').exists()


def test_atomic_reader_ignores_uncommitted_compatibility_export(tmp_path):
    output=tmp_path/'weekly_counts.parquet'; manifest=tmp_path/'data_manifest.json'
    archive=tmp_path/'snapshots';archive.mkdir()
    committed=pd.DataFrame({'week_start':pd.to_datetime(['2026-01-05']),'count':[12],'snapshot_id':['a']})
    committed.to_parquet(archive/'weekly_counts_a.parquet',index=False)
    manifest.write_text(json.dumps({'snapshot_id':'a'}))
    committed.assign(count=999,snapshot_id='b').to_parquet(output,index=False)
    frame,metadata=sync.read_snapshot(output,manifest)
    assert frame.iloc[0]['count']==12 and metadata['snapshot_id']=='a'


def test_corrupt_weekly_model_rejected_before_deserialization(tmp_path,monkeypatch):
    path=tmp_path/'model.joblib';path.write_bytes(b'invalid pickle')
    path.with_suffix('.manifest.json').write_text(json.dumps({'model_sha256':'not-the-hash'}))
    monkeypatch.setattr(f.joblib,'load',lambda *_:(_ for _ in ()).throw(AssertionError('Should reject before loading')))
    with pytest.raises(ValueError,match='hash mismatch'):f.load_bundle(path)
