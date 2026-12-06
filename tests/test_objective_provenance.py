"""Verify compact controls preserve independent forecast and replay state."""
from datetime import datetime, timezone
import pandas as pd
from streamlit.testing.v1 import AppTest
from src.upgrade import forecast as f


def test_compact_controls_preserve_geographic_origin(monkeypatch):
    clock=f._clock_values
    monkeypatch.setattr(f,'_clock_values',lambda now=None:clock(now or datetime(2026,12,5,12,tzinfo=timezone.utc)))
    app=AppTest.from_file(f.ROOT/'app.py',default_timeout=90).run()
    app.sidebar.date_input(key='upgrade_forecast_target').set_value(pd.Timestamp('2026-12-16').date()).run()
    assert any(e.label == "Forecasting and historical" and not e.proto.expanded for e in app.sidebar.expander)
    for page in ('Overview','Risk Map','Predict a Cell','Patrol Allocation','Simulation','Model Evaluation','How It Works'):
        app.sidebar.radio(key='page').set_value(page).run()
        assert not app.exception
        captions='\n'.join(item.value for item in app.caption)
        assert 'Historical geographic model:' not in captions
        assert 'Separate citywide count model:' not in captions
        assert 'Classifier val evaluation target weeks:' not in captions
        assert 'Classifier test evaluation target weeks:' not in captions
        assert app.session_state['upgrade_selected_forecast']['target_week']=='2026-12-14'
        if page in ('Risk Map','Predict a Cell','Patrol Allocation'):
            assert app.session_state['cg'].G.graph['week_start']==pd.Timestamp('2026-10-26')
        if page in ('Patrol Allocation','Simulation'):
            assert not any('not measured crime prevention' in item.value for item in app.info)


def test_revision_detects_replaced_feature_export(tmp_path, monkeypatch):
    from src import provenance
    path = tmp_path / 'app_table.parquet'
    path.write_bytes(b'original')
    monkeypatch.setattr(provenance, 'ASSET_PATHS', (path,))
    before = provenance.asset_revision()
    replacement = tmp_path / 'staged.parquet'
    replacement.write_bytes(b'updated feature export')
    replacement.replace(path)
    assert provenance.asset_revision() != before
