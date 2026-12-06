"""Persistent, append-only weekly forecast verification (Phase 2)."""
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
import sqlite3
import numpy as np
import pandas as pd
from src.upgrade.forecast import latest_eligible_week

DB = Path(__file__).resolve().parents[2] / 'data/upgrade/forecast_history.db'

@contextmanager
def connection(path=None):
    path = Path(path or DB)
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript('''
    CREATE TABLE IF NOT EXISTS forecasts (
      id INTEGER PRIMARY KEY, issued_at_utc TEXT NOT NULL, origin_week TEXT NOT NULL,
      target_week TEXT NOT NULL, horizon INTEGER NOT NULL, data_snapshot_id TEXT NOT NULL,
      model_version TEXT NOT NULL, point REAL NOT NULL, lower REAL NOT NULL, upper REAL NOT NULL,
      mode TEXT NOT NULL, coverage TEXT NOT NULL, target_definition TEXT NOT NULL,
      UNIQUE(model_version,data_snapshot_id,origin_week,target_week,mode));
    CREATE TABLE IF NOT EXISTS outcomes (
      target_week TEXT NOT NULL, snapshot_id TEXT NOT NULL, actual_count REAL NOT NULL,
      available_at TEXT NOT NULL, completeness_status TEXT NOT NULL, coverage TEXT NOT NULL,
      target_definition TEXT NOT NULL, PRIMARY KEY(target_week,snapshot_id));
    CREATE TABLE IF NOT EXISTS evaluations (
      forecast_id INTEGER NOT NULL REFERENCES forecasts(id), outcome_snapshot TEXT NOT NULL,
      verified_at TEXT NOT NULL, absolute_error REAL NOT NULL, squared_error REAL NOT NULL,
      covered INTEGER NOT NULL, PRIMARY KEY(forecast_id,outcome_snapshot));
    ''')
    columns = {row[1] for row in db.execute('PRAGMA table_info(forecasts)')}
    for name in ('last_value_baseline', 'seasonal_naive'):
        if name not in columns:
            db.execute(f'ALTER TABLE forecasts ADD COLUMN {name} REAL')
    for table in ('forecasts', 'outcomes', 'evaluations'):
        for action in ('UPDATE', 'DELETE'):
            db.execute(f"CREATE TRIGGER IF NOT EXISTS immutable_{table}_{action.lower()} BEFORE {action} ON {table} BEGIN SELECT RAISE(ABORT, 'Forecast history is append-only'); END")
    try:
        with db:
            yield db
    finally:
        db.close()


def save_forecast(result, manifest, path=None):
    """Use the actual generation timestamp; never backdate a live forecast."""
    issued = pd.Timestamp(result['issued_at_utc'])
    if issued.tzinfo is None:
        raise ValueError('Issue timestamp must include a timezone.')
    target, origin = pd.Timestamp(result['target_week']), pd.Timestamp(result['origin'])
    h = int((target-origin).days // 7)
    if target.dayofweek or origin.dayofweek or h not in range(1, 9) or h != result['horizon']:
        raise ValueError('Invalid weekly origin, target or horizon.')
    values = [float(result[k]) for k in ('estimate', 'lower', 'upper')]
    if not np.isfinite(values).all() or not 0 <= values[1] <= values[0] <= values[2]:
        raise ValueError('Invalid forecast interval.')
    mode = 'live' if issued < target.tz_localize('America/Chicago') else 'replay'
    key = (result['model_version'], manifest['snapshot_id'], str(origin.date()), str(target.date()), mode)
    with connection(path) as db:
        db.execute('''INSERT OR IGNORE INTO forecasts
          (issued_at_utc,origin_week,target_week,horizon,data_snapshot_id,model_version,
           point,lower,upper,mode,coverage,target_definition,last_value_baseline,seasonal_naive) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)''',
          (issued.tz_convert('UTC').isoformat(), key[2], key[3], h, key[1], key[0], *values,
           mode, manifest['coverage_version'], manifest['target_definition'], result.get('last_value_baseline'), result.get('seasonal_naive')))
        return db.execute('''SELECT id FROM forecasts WHERE model_version=? AND data_snapshot_id=?
          AND origin_week=? AND target_week=? AND mode=?''', key).fetchone()[0]


def verify_snapshot(series, manifest, path=None, now=None):
    """Append outcomes and evaluations; retain each source revision separately."""
    now = pd.Timestamp(now or datetime.now(timezone.utc))
    available = pd.Timestamp(manifest['fetched_at_utc'])
    if now.tzinfo is None or available.tzinfo is None or available > now:
        raise ValueError('Invalid or future snapshot availability timestamp.')
    limit = latest_eligible_week(now.to_pydatetime(), int(manifest.get('reporting_delay_days_assumption', 14)))
    if series.empty or not series.index.is_unique or (series.index.dayofweek != 0).any():
        raise ValueError('Observed outcomes require unique Monday-start weeks.')
    if series.index.max() > limit:
        raise ValueError('Snapshot contains incomplete or not yet eligible weeks.')
    if not np.isfinite(series).all() or (series < 0).any():
        raise ValueError('Invalid observed counts.')
    with connection(path) as db:
        rows = db.execute('SELECT id,target_week,point,lower,upper,coverage,target_definition,issued_at_utc FROM forecasts').fetchall()
        for fid, target, point, low, high, coverage, definition, issued in rows:
            week = pd.Timestamp(target)
            if week not in series.index or coverage != manifest['coverage_version'] or definition != manifest['target_definition']:
                continue
            if available < pd.Timestamp(issued):
                continue
            actual = float(series.loc[week])
            old = db.execute('SELECT actual_count FROM outcomes WHERE target_week=? AND snapshot_id=?',
                             (target, manifest['snapshot_id'])).fetchone()
            if old and old[0] != actual:
                raise ValueError('An immutable snapshot cannot change its outcome.')
            db.execute('INSERT OR IGNORE INTO outcomes VALUES (?,?,?,?,?,?,?)',
                       (target,manifest['snapshot_id'],actual,available.isoformat(),'complete',coverage,definition))
            db.execute('INSERT OR IGNORE INTO evaluations VALUES (?,?,?,?,?,?)',
                       (fid,manifest['snapshot_id'],now.isoformat(),abs(actual-point),(actual-point)**2,int(low <= actual <= high)))


def records(path=None, read_only=False):
    path = Path(path or DB)
    query = '''SELECT f.*,e.outcome_snapshot,e.verified_at,e.absolute_error,
          e.squared_error,e.covered,o.actual_count,o.available_at AS outcome_available_at FROM forecasts f LEFT JOIN evaluations e ON f.id=e.forecast_id
          LEFT JOIN outcomes o ON o.target_week=f.target_week AND o.snapshot_id=e.outcome_snapshot'''
    if read_only:
        if not path.exists():
            return pd.DataFrame()
        with sqlite3.connect(path.resolve().as_uri()+'?mode=ro', uri=True) as db:
            return pd.read_sql_query(query,db)
    with connection(path) as db:
        return pd.read_sql_query(query, db)


def latest_records(frame):
    if frame.empty:
        return frame.copy()
    # Outcome availability, not the order in which old snapshots were verified.
    columns = [c for c in ['outcome_available_at', 'verified_at'] if c in frame]
    return frame.sort_values(columns, na_position='first').drop_duplicates('id', keep='last').copy()


def summarize(frame):
    latest = latest_records(frame)
    if latest.empty:
        return {'recorded':0,'pending':0,'verified':0,'mae':None,'rmse':None,'wape':None,'coverage':None,'mape':None}
    scored=latest.dropna(subset=['verified_at'])
    total=float(scored.actual_count.sum())
    nonzero=scored[scored.actual_count.ne(0)]
    return {'recorded':len(latest),'pending':int(latest.verified_at.isna().sum()),'verified':len(scored),
            'mae':float(scored.absolute_error.mean()) if len(scored) else None,
            'rmse':float(np.sqrt(scored.squared_error.mean())) if len(scored) else None,
            'wape':float(scored.absolute_error.sum()/total) if total else None,
            'coverage':float(scored.covered.mean()) if len(scored) else None,
            'mape':float((nonzero.absolute_error/nonzero.actual_count).mean()) if len(nonzero) else None}


def render():
    from . import enabled
    if not enabled("verification"):
        return
    import streamlit as st
    with st.expander('Forecast history and verification'):
        if st.button('Verify against current observed snapshot', key='verify_saved_forecasts'):
            import json
            from src.upgrade.forecast import weekly_series
            from src.upgrade.data_sync import MANIFEST
            try:
                verify_snapshot(weekly_series(), json.loads(MANIFEST.read_text()))
                st.success('Eligible outcomes checked; unavailable outcomes remain pending.')
            except (ValueError, OSError) as exc:
                st.error(str(exc))
        try:
            frame = records()
        except (OSError, sqlite3.DatabaseError, pd.errors.DatabaseError) as exc:
            st.info(f'Forecast history unavailable: {exc}')
            return
        if frame.empty:
            st.info('No saved forecasts yet. Save a weekly forecast from Overview to start tracking outcomes.')
            return
        mode = st.selectbox('Forecast mode', ['live', 'replay'], key='ledger_mode')
        frame = frame[frame['mode'].eq(mode)]
        models = st.multiselect('Model versions', sorted(frame.model_version.unique()), key='ledger_models')
        horizons = st.multiselect('Horizons', sorted(frame.horizon.unique()), key='ledger_horizons')
        if models:
            frame = frame[frame.model_version.isin(models)]
        if horizons:
            frame = frame[frame.horizon.isin(horizons)]
        frame['Status'] = np.where(frame.verified_at.isna(), 'Pending', 'Verified')
        revisions = frame.groupby('id').outcome_snapshot.transform('count') > 1
        frame.loc[revisions, 'Status'] = 'Revised'
        summary = summarize(frame)
        cols=st.columns(3)
        for col,key in zip(cols,['recorded','pending','verified']):
            col.metric(key.title()+' forecasts',summary[key])
        scored = latest_records(frame).dropna(subset=['verified_at'])
        if scored.empty:
            st.info('No verified outcomes for this selection; performance is unavailable.')
        else:
            st.dataframe(pd.DataFrame([{'Horizon':h,**summarize(part)} for h,part in scored.groupby('horizon')]),hide_index=True)
            st.caption('WAPE, MAPE and coverage are fractions (0.90 = 90%); MAPE omits zero actual counts.')
            import altair as alt
            comparison=scored[['target_week','point','actual_count']].melt('target_week',var_name='Series',value_name='Incidents')
            st.altair_chart(alt.Chart(comparison).mark_line(point=True).encode(x='target_week:T',y='Incidents:Q',color='Series:N',tooltip=['target_week','Series','Incidents']))
        frame['error'] = frame.actual_count-frame.point
        frame['absolute_percentage_error'] = np.where(frame.actual_count.gt(0),100*frame.absolute_error/frame.actual_count,np.nan)
        st.dataframe(frame, hide_index=True)
        st.download_button('Export forecast history', frame.to_csv(index=False), 'forecast_history.csv', 'text/csv')


def main():
    """Explicit CLI verification; never infers actuals from calendar passage."""
    import argparse
    import json
    from . import forecast as f
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true',help='Verify saved forecasts against current eligible observations.')
    parser.add_argument('--summary',action='store_true',help='Read-only summary; does not create an absent database.')
    parser.add_argument('--db',type=Path,default=DB)
    args=parser.parse_args()
    if not (args.verify or args.summary):parser.error('Choose --verify or --summary.')
    if args.verify:
        series=f.weekly_series()
        verify_snapshot(series,series.attrs.get('manifest',{}),path=args.db)
    frame=records(args.db,read_only=True)
    print(json.dumps({mode:summarize(frame[frame['mode'].eq(mode)] if not frame.empty else frame) for mode in ['live','replay']},indent=2))


if __name__=='__main__':main()
