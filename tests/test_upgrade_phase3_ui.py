from streamlit.testing.v1 import AppTest
from src.upgrade import forecast as f


def test_new_panels_and_chat_session(monkeypatch, snapshot_clock):
    from src.upgrade import assistant, context
    def forbidden(*args, **kwargs):
        raise AssertionError('Training/experiment called on a UI rerun')
    monkeypatch.setattr(assistant, 'train', forbidden)
    monkeypatch.setattr(context, 'experiment', forbidden)
    app = AppTest.from_file(f.ROOT/'app.py', default_timeout=60).run()
    assert not app.exception
    assert any(e.label=='Contextual Data Analysis' for e in app.expander)
    assert any(e.label=='Observed incident anomalies' for e in app.expander)
    selected=app.date_input(key='upgrade_forecast_target').value
    calendar=next(d.value for d in app.dataframe if 'holiday_count' in d.value.columns)
    assert str(calendar.iloc[0].week_start.date())==str(f.week_start_for(selected).date())
    app.sidebar.radio(key='page').set_value('How It Works').run()
    assert not app.exception
    app.chat_input(key='upgrade_assistant_input').set_value('How accurate is the model?').run()
    assert not app.exception
    assert len(app.session_state['upgrade_assistant_history'])==2
    assert '65.28%' in app.session_state['upgrade_assistant_history'][-1]['result']['answer']
    app.button(key='upgrade_assistant_clear').click().run()
    assert not app.session_state['upgrade_assistant_history']
    app.sidebar.radio(key='page').set_value('Simulation').run()
    app.button(key='upgrade_csp_run').click().run()
    assert not app.exception
    saved = app.session_state['upgrade_csp_result'][1]
    assert len(saved) == 3
    assert all(result['feasible'] for _, result in saved)
    assert all(len(result['rows']) == 3 for _, result in saved)
    app.number_input(key='upgrade_csp_budget').set_value(0).run()
    assert any('Inputs changed' in i.value for i in app.info)
    app.button(key='upgrade_csp_run').click().run()
    assert app.session_state['upgrade_csp_result'][1][1][1]['total_allocated'] == 0
    app.sidebar.radio(key='page').set_value('Model Evaluation').run()
    assert not app.exception
    assert any(e.label=='NLP intent evaluation' for e in app.expander)
    assert any(e.label=='Contextual model comparison' for e in app.expander)
    assert any(e.label=='Classifier probability calibration' for e in app.expander)
    assert any(e.label=='Model health and drift' for e in app.expander)
    app.selectbox(key='upgrade_drift_horizon').set_value(8).run()
    assert not app.exception
    for page in ['Overview','Risk Map','Predict a Cell','Patrol Allocation','Simulation','Model Evaluation','How It Works']:
        app.sidebar.radio(key='page').set_value(page).run()
        assert not app.exception and not app.error


def test_optional_feature_flags(monkeypatch):
    monkeypatch.setenv('CITYMIND_PHASE3_CONTEXT','0')
    app=AppTest.from_string("from src.upgrade.context import render\nrender()").run()
    assert not app.exception and not app.expander


def test_context_missing_and_corrupt_reports(tmp_path,monkeypatch):
    monkeypatch.setattr(f,'REPORT_DIR',tmp_path)
    script='from src.upgrade.context import render_comparison\nrender_comparison()'
    app=AppTest.from_string(script).run()
    assert not app.exception and app.info
    (tmp_path/'context_ablation.json').write_text('{corrupt')
    app.run()
    assert not app.exception and app.warning


def test_verification_button_updates_persistent_ui(tmp_path,monkeypatch):
    import json
    import pandas as pd
    from src.upgrade import verification as v, data_sync
    monkeypatch.setattr(v,'DB',tmp_path/'history.db')
    result=f.forecast_for_date('2026-12-15',now=pd.Timestamp('2026-12-03T12:00:00Z').to_pydatetime())
    manifest={'snapshot_id':'controlled-initial','coverage_version':'fixed','target_definition':'count'}
    v.save_forecast(result,manifest)
    script='from src.upgrade.verification import render\nrender()'
    app=AppTest.from_string(script,default_timeout=30).run()
    assert not app.exception
    assert next(m.value for m in app.metric if m.label=='Pending forecasts')=='1'
    metadata=tmp_path/'manifest.json'
    metadata.write_text(json.dumps({**manifest,'snapshot_id':'controlled-outcome','fetched_at_utc':'2027-01-04T12:00:00Z'}))
    monkeypatch.setattr(data_sync,'MANIFEST',metadata)
    monkeypatch.setattr(f,'weekly_series',lambda:pd.Series([result['estimate']+3],index=pd.to_datetime(['2026-12-14'])))
    verify=v.verify_snapshot
    monkeypatch.setattr(v,'verify_snapshot',lambda series,manifest:verify(series,manifest,now=pd.Timestamp('2027-01-04T12:00:00Z')))
    app.button(key='verify_saved_forecasts').click().run()
    assert not app.exception and not app.error
    assert next(m.value for m in app.metric if m.label=='Verified forecasts')=='1'
    metrics=next(item.value for item in app.dataframe if 'mae' in item.value.columns)
    assert metrics.iloc[0].mae==3
    restarted=AppTest.from_string(script,default_timeout=30).run()
    assert not restarted.exception
    assert next(m.value for m in restarted.metric if m.label=='Verified forecasts')=='1'


def test_monitoring_missing_artifacts_is_honest(tmp_path,monkeypatch):
    from src.upgrade import calibration, anomaly
    monkeypatch.setattr(calibration,'META',tmp_path/'missing.json')
    monkeypatch.setattr(anomaly,'META',tmp_path/'missing.json')
    app=AppTest.from_string('from src.upgrade.calibration import render\nrender()\nfrom src.upgrade.anomaly import render as anomalies\nanomalies()',default_timeout=30).run()
    assert not app.exception
    assert any('Calibration unavailable' in i.value for i in app.info)
    assert any('Anomaly review unavailable' in i.value for i in app.info)


def test_monitoring_can_be_disabled(monkeypatch):
    for name in ['CALIBRATION','ANOMALY','DRIFT','VERIFICATION']:
        monkeypatch.setenv('CITYMIND_UPGRADE_'+name,'0')
    code='\n'.join(f'from src.upgrade.{name} import render as {name}\n{name}()' for name in ['calibration','anomaly','drift','verification'])
    app=AppTest.from_string(code).run()
    assert not app.exception and not app.expander
