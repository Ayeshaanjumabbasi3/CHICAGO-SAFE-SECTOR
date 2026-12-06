import pandas as pd
import pytest
from src.upgrade.verification import save_forecast, verify_snapshot, records


def test_persistence_duplicates_revision_and_known_error(tmp_path):
    db = tmp_path/'history.db'
    result = dict(issued_at_utc='2026-01-04T12:00:00+00:00', origin='2025-12-29',
                  target_week='2026-01-05', horizon=1, estimate=10, lower=8, upper=12, model_version='fixture')
    manifest = dict(snapshot_id='initial',coverage_version='fixed',target_definition='count',
                    fetched_at_utc='2026-02-01T12:00:00+00:00',reporting_delay_days_assumption=14)
    first = save_forecast(result,manifest,db)
    assert save_forecast(result,manifest,db) == first
    assert len(records(db)) == 1
    series = pd.Series([11.0],index=pd.to_datetime(['2026-01-05']))
    verify_snapshot(series,manifest,db,now=pd.Timestamp('2026-02-02',tz='UTC'))
    row = records(db).iloc[0]
    assert row['mode'] == 'live' and row.absolute_error == 1 and row.squared_error == 1 and row.covered == 1
    verify_snapshot(series+2,{**manifest,'snapshot_id':'revised'},db,now=pd.Timestamp('2026-02-02',tz='UTC'))
    assert len(records(db)) == 2
    assert records(db).point.eq(10).all()
    with pytest.raises(ValueError):
        verify_snapshot(series,manifest,db,now=pd.Timestamp('2026-01-06',tz='UTC'))


def test_late_issue_is_replay(tmp_path):
    result = dict(issued_at_utc='2026-01-06T12:00:00+00:00',origin='2025-12-29',target_week='2026-01-05',
                  horizon=1,estimate=10,lower=8,upper=12,model_version='fixture')
    save_forecast(result,dict(snapshot_id='a',coverage_version='fixed',target_definition='count'),tmp_path/'history.db')
    assert records(tmp_path/'history.db').iloc[0]['mode'] == 'replay'
