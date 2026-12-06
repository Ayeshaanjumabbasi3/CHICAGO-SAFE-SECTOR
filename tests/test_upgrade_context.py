"""Controlled weather fixtures are never published as source observations."""
import json
import numpy as np
import pandas as pd
import pytest
from src.upgrade import context as c, forecast as f


def test_calendar_future_observed_holidays_and_juneteenth():
    weeks = ['2027-07-05', '2021-12-27', '2020-06-15', '2021-06-14', '2028-01-17']
    result = c.calendar_features(weeks)
    assert result.holiday_count.tolist() == [1, 1, 0, 1, 1]
    assert result.season.tolist() == [3, 1, 3, 3, 1]
    pd.testing.assert_frame_equal(result, c.calendar_features(weeks))
    with pytest.raises(ValueError):
        c.calendar_features(['2027-07-06'])


def daily():
    return pd.DataFrame({'date': pd.date_range('2026-01-05', periods=7), 'temperature_c': [2.0]*7,
                         'precipitation_mm': [1.0]*7, 'available_at': '2026-01-12T06:00:00Z'})


def test_weekly_weather_complete_missing_and_availability():
    rows = daily()
    result = c.aggregate_weather(rows)
    assert result.iloc[0].temperature_c == 2
    assert result.iloc[0].precipitation_mm == 7
    assert c.weather_at_origin(result, '2026-01-12')['precipitation_mm'] == 7
    result['available_at'] = '2026-01-12T06:00:01Z'
    assert np.isnan(c.weather_at_origin(result, '2026-01-12')['precipitation_mm'])
    rows.loc[0, 'temperature_c'] = np.nan
    result = c.aggregate_weather(rows)
    assert np.isnan(result.iloc[0].temperature_c)
    assert result.iloc[0].temperature_missing_days == 1
    assert np.isnan(c.weather_at_origin(result, '2026-01-26')['precipitation_mm'])
    assert c.aggregate_weather(rows.iloc[:6]).iloc[0].precipitation_missing_days == 1


def test_future_weather_cannot_change_origin_features():
    history = c.aggregate_weather(daily())
    expected = c.weather_at_origin(history, '2026-01-12')
    future = history.copy()
    future['week_start'] = pd.Timestamp('2026-01-12')
    future['available_at'] = '2026-01-19T06:00:00Z'
    future['temperature_c'] = 9999
    assert c.weather_at_origin(pd.concat([history, future]), '2026-01-12') == expected


@pytest.mark.parametrize('kind', ['duplicate', 'negative', 'infinite', 'early'])
def test_invalid_weather_rejected(kind):
    data = daily()
    if kind == 'duplicate':
        data = pd.concat([data, data.iloc[:1]])
    elif kind == 'negative':
        data.loc[0, 'precipitation_mm'] = -1
    elif kind == 'infinite':
        data.loc[0, 'temperature_c'] = np.inf
    else:
        data['available_at'] = '2026-01-01T00:00:00Z'
    with pytest.raises(ValueError):
        c.aggregate_weather(data)


def test_noaa_units_quality_and_source_validation(tmp_path):
    path = tmp_path/'station.csv'
    lines = []
    for day in pd.date_range('2026-01-05', periods=7):
        for element, value in [('TMAX', 100), ('TMIN', 0), ('PRCP', 20)]:
            lines.append(f'USW00094846,{day:%Y%m%d},{element},{value},,,S,')
    path.write_text('\n'.join(lines))
    rows = c.import_noaa(path, '2026-02-01T00:00:00Z')
    assert rows.iloc[0].temperature_c == 5
    assert rows.iloc[0].precipitation_mm == 14
    assert np.isnan(c.weather_at_origin(rows, '2026-01-12')['temperature_c'])
    path.write_text('\n'.join(lines).replace('TMAX,100,,,S', 'TMAX,100,,X,S', 1))
    assert np.isnan(c.import_noaa(path, '2026-02-01T00:00:00Z').iloc[0].temperature_c)


def test_calendar_only_fallback(tmp_path, monkeypatch):
    monkeypatch.setattr(f, 'DATA_DIR', tmp_path)
    monkeypatch.setattr(f, 'weekly_series', lambda: pd.Series([10, 11], index=pd.date_range('2026-01-05', periods=2, freq='W-MON')))
    sources = c.prepare()
    assert sources['weather']['status'] == 'unavailable'
    frame = pd.read_parquet(tmp_path/'context_weekly.parquet')
    assert not set(c.WEATHER).intersection(frame.columns)
    assert len(frame) == 10


def test_actual_ablation_recomputes_and_matches_existing_model():
    report = json.loads((f.REPORT_DIR/'context_ablation.json').read_text())
    original = json.loads(f.METRICS_PATH.read_text())
    predictions = pd.read_parquet(f.REPORT_DIR/'context_predictions.parquet')
    assert len(report['results']) >= 16
    for row in report['results']:
        part = predictions[(predictions.variant == row['variant']) & (predictions.horizon == row['horizon'])]
        score = f._score(part.actual, part.pred)
        assert row['mae'] == pytest.approx(score['mae'])
        assert row['rmse'] == pytest.approx(score['rmse'])
        assert row['wape'] == pytest.approx(score['wape'])
        assert (part.target > part.origin).all()
        baseline = original['metrics_by_horizon'][str(row['horizon'])]['mae']
        if row['variant'] == 'existing':
            assert row['mae'] == pytest.approx(baseline)
        assert row['improvement_percent'] == pytest.approx(100*(1-row['mae']/baseline))
    for artifact in report['artifacts'].values():
        assert f._sha(f.ROOT/artifact['path']) == artifact['sha256']
