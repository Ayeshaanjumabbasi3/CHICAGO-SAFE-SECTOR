from datetime import datetime,timezone
import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest
from src.upgrade import forecast as f

# After the bundled snapshot was published, before the first target week.
NOW=datetime(2026,12,6,12,tzinfo=timezone.utc)

@pytest.fixture(autouse=True)
def controlled_clock(monkeypatch):
    original=f._clock_values
    monkeypatch.setattr(f,'_clock_values',lambda now=None:original(now or NOW))



def test_future_default_shared_sidebar_and_replay():
    app=AppTest.from_file(f.ROOT/'app.py',default_timeout=90).run()
    assert not app.exception
    assert app.sidebar.radio(key='upgrade_forecast_mode').value=='Future Forecasting'
    assert not any(w.key=='origin_week' for w in app.selectbox)
    assert len([w for w in app.date_input if w.key=='upgrade_forecast_target'])==1
    widget=app.sidebar.date_input(key='upgrade_forecast_target')
    widget.set_value(pd.Timestamp('2026-12-15').date()).run()
    result=app.session_state['upgrade_selected_forecast']
    assert result['target_week']=='2026-12-14'
    app.button(key='upgrade_report_generate').click().run()
    assert app.session_state['upgrade_report_output'][1]['forecast']['target_week']=='2026-12-14'
    app.sidebar.radio(key='page').set_value('How It Works').run()
    assert app.sidebar.date_input(key='upgrade_forecast_target').value==pd.Timestamp('2026-12-15').date()
    app.sidebar.radio(key='upgrade_forecast_mode').set_value('Historical Replay').run()
    app.sidebar.selectbox(key='origin_week').set_value(pd.Timestamp('2026-10-19')).run()
    app.sidebar.radio(key='upgrade_forecast_mode').set_value('Future Forecasting').run()
    app.sidebar.radio(key='upgrade_forecast_mode').set_value('Historical Replay').run()
    assert app.sidebar.selectbox(key='origin_week').value==pd.Timestamp('2026-10-19')
    assert not app.exception


def test_temporal_reconcile_new_snapshot_and_expiration():
    from src.upgrade.temporal import context, reconcile
    s=f.weekly_series();b=f.load_bundle();state={}
    c=context(s,b,NOW)
    assert c['origin']=='2026-11-09'
    assert reconcile(state,c)=='2026-12-07'
    state['upgrade_forecast_target']=pd.Timestamp('2026-12-15').date()
    assert reconcile(state,c)=='2026-12-15'
    new=s.copy();new.loc[pd.Timestamp('2026-11-16')]=1400
    new.attrs['manifest']=dict(s.attrs['manifest'],snapshot_id='isolated-new')
    c2=context(new,b,datetime(2026,12,12,12,tzinfo=timezone.utc))
    assert c2['origin']=='2026-11-16' and c2['latest_supported_date']=='2027-01-17'
    assert reconcile(state,c2)=='2026-12-15'
    c3=context(s,b,datetime(2027,2,1,tzinfo=timezone.utc))
    assert reconcile(state,c3) is None and not c3['available']


def test_assistant_uses_selected_week_but_explicit_query_wins():
    from src.upgrade import assistant
    result=assistant.retrieve('forecast_summary','Summarize the latest incident volume prediction',now=NOW,selected_target='2026-12-21')
    assert '2026-12-21' in result['answer']
    explicit=assistant.retrieve('forecast_summary','Forecast 2026-12-14',now=NOW,selected_target='2026-12-21')
    assert '2026-12-14' in explicit['answer']


def test_post_sync_uses_published_series_and_does_not_retrain(tmp_path,monkeypatch):
    from src.upgrade import sync_job as job
    series=f.weekly_series();calls=[]
    monkeypatch.setattr(job.data_sync,'synchronize',lambda **kw:dict(series.attrs['manifest']))
    monkeypatch.setattr(job.f,'weekly_series',lambda:series)
    monkeypatch.setattr(job.verification,'verify_snapshot',lambda s,m,**kw:calls.append(('verify',m['snapshot_id'])))
    monkeypatch.setattr(job.anomaly,'current_scores',lambda s,**kw:pd.DataFrame({'week_start':s.index,'score':0.1}))
    monkeypatch.setattr(job.drift,'calculate',lambda s,**kw:{'data_cutoff':str(s.index.max().date()),'model_version':'fixed'})
    monkeypatch.setattr(job.drift,'save_report',lambda r:calls.append(('drift',r['data_cutoff'])))
    monkeypatch.setattr(job.anomaly,'SCORES',tmp_path/'scores.parquet')
    result=job.run(now=NOW,output=tmp_path)
    assert result['status']=='successful' and calls[0][0]=='verify' and calls[1][0]=='drift'
    assert (tmp_path/'scores.parquet').exists()


def test_scheduler_status_never_infers_installed_from_template(monkeypatch):
    from src.upgrade.sync_job import scheduler_status
    import subprocess
    monkeypatch.setattr(subprocess,'run',lambda *a,**kw:subprocess.CompletedProcess(a,1,'','no crontab'))
    assert scheduler_status()['configured'] is False


def test_sync_failure_skips_postprocessing_and_preserves_records(tmp_path,monkeypatch):
    from src.upgrade import sync_job as job
    import json
    def fail(**kw):raise TimeoutError('controlled source unavailable')
    def forbidden(*a,**kw):raise AssertionError('Postprocessing after failed sync')
    monkeypatch.setattr(job.data_sync,'synchronize',fail)
    monkeypatch.setattr(job.verification,'verify_snapshot',forbidden)
    with pytest.raises(TimeoutError):job.run(now=NOW,output=tmp_path)
    assert json.loads((tmp_path/'sync_job_status.json').read_text())['status']=='failed'


def test_job_lock_and_partial_failure(tmp_path,monkeypatch):
    from src.upgrade import sync_job as job
    import fcntl,json
    with (tmp_path/'sync_job.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        with pytest.raises(ValueError,match='already running'):job.run(output=tmp_path)
    series=f.weekly_series()
    monkeypatch.setattr(job.data_sync,'synchronize',lambda **kw:series.attrs['manifest'])
    monkeypatch.setattr(job.f,'weekly_series',lambda:series)
    monkeypatch.setattr(job.verification,'verify_snapshot',lambda *a,**kw:None)
    monkeypatch.setattr(job.anomaly,'current_scores',lambda *a,**kw:(_ for _ in ()).throw(ValueError('unavailable model')))
    monkeypatch.setattr(job.drift,'calculate',lambda *a,**kw:{})
    monkeypatch.setattr(job.drift,'save_report',lambda *a:None)
    result=job.run(now=NOW,output=tmp_path)
    assert result['status']=='partial' and result['steps']['verification']=='successful'
    assert 'unavailable model' in result['steps']['anomaly']


def test_actual_post_sync_snapshot_verification_and_monitoring(tmp_path,monkeypatch):
    from src.upgrade import sync_job as job, verification as v, anomaly, drift
    import json
    series=f.weekly_series()
    series.attrs['manifest']=dict(series.attrs['manifest'])
    db=tmp_path/'ledger.db'
    monkeypatch.setattr(v,'DB',db)
    result=f.forecast_for_date('2026-12-07',series=series,now=NOW)
    original_id=v.save_forecast(result,series.attrs['manifest'],path=db)
    monkeypatch.setattr(job.data_sync,'synchronize',lambda **kw:series.attrs['manifest'])
    original_series_reader=job.f.weekly_series
    monkeypatch.setattr(job.f,'weekly_series',lambda frame=None:series if frame is None else original_series_reader(frame))
    monkeypatch.setattr(anomaly,'SCORES',tmp_path/'anomaly.parquet')
    saved=[]
    monkeypatch.setattr(drift,'save_report',lambda report:saved.append(report))
    report=job.run(now=NOW,output=tmp_path)
    assert report['status']=='successful'
    records=v.records(db)
    assert len(records)==1 and records.iloc[0].id==original_id and pd.isna(records.iloc[0].actual_count)
    assert records.iloc[0].point==result['estimate']
    assert pd.read_parquet(anomaly.SCORES).week_start.max()==series.index.max()
    assert saved[0]['data_cutoff']==str(series.index.max().date())
    assert saved[0]['model_version']==result['model_version']


def test_temporal_same_week_and_reporting_delay():
    from src.upgrade.temporal import context
    series=f.weekly_series();bundle=f.load_bundle()
    a=f.forecast_for_date('2026-12-14',series=series,bundle=bundle,now=NOW)
    b=f.forecast_for_date('2026-12-15',series=series,bundle=bundle,now=NOW)
    assert (a['estimate'],a['lower'],a['upper'])==(b['estimate'],b['lower'],b['upper'])
    with pytest.raises(ValueError):f.forecast_for_date('2027-01-11',series=series,bundle=bundle,now=NOW)
    invalid=series.copy();invalid.loc[pd.Timestamp('2026-12-07')]=100
    with pytest.raises(ValueError,match='reporting-delay'):context(invalid,bundle,NOW)
    later=context(series,bundle,datetime(2026,12,12,12,tzinfo=timezone.utc))
    assert later['origin']=='2026-11-09' and later['earliest_supported_date']=='2026-12-14'


def test_generic_weekly_question_honors_sidebar():
    from src.upgrade import assistant
    answer=assistant.retrieve('forecast_summary','Summarize the weekly forecast',now=NOW,selected_target='2026-12-21')
    assert '2026-12-21' in answer['answer']
    assert '2026-12-21' in assistant.retrieve('forecast_summary','Show the selected week forecast',now=NOW,selected_target='2026-12-21')['answer']


def test_sidebar_displays_failed_sync_status(tmp_path,monkeypatch):
    from src.upgrade import data_sync
    import json
    status=tmp_path/'sync_status.json'
    status.write_text(json.dumps({'status':'failed','attempted_at_utc':NOW.isoformat(),'error':'source unavailable'}))
    monkeypatch.setattr(data_sync,'STATUS',status)
    app=AppTest.from_file(f.ROOT/'app.py',default_timeout=90).run()
    assert not app.exception
    assert any('Status: Failed' in c.value for c in app.sidebar.caption)


def test_scheduler_recognizes_only_real_matching_entry(monkeypatch):
    from src.upgrade.sync_job import scheduler_status,cron_line
    import subprocess
    monkeypatch.setattr(subprocess,'run',lambda *a,**kw:subprocess.CompletedProcess(a,0,cron_line()+'\n',''))
    assert scheduler_status()['configured'] is True
    monkeypatch.setattr(subprocess,'run',lambda *a,**kw:subprocess.CompletedProcess(a,0,'# '+cron_line()+'\n',''))
    assert scheduler_status()['configured'] is False
    monkeypatch.setattr(subprocess,'run',lambda *a,**kw:subprocess.CompletedProcess(a,1,'','Permission denied'))
    assert scheduler_status()['configured'] is None


def test_persistent_post_sync_failure_visible(tmp_path,monkeypatch):
    from src.upgrade import sync_job
    import json
    path=tmp_path/'job.json';path.write_text(json.dumps({'status':'partial','steps':{'anomaly':'failed: missing model'}}))
    monkeypatch.setattr(sync_job,'JOB_STATUS',path)
    app=AppTest.from_file(f.ROOT/'app.py',default_timeout=90).run()
    assert not app.exception
    assert any('Latest synchronization job: partial' in w.value for w in app.sidebar.warning)
