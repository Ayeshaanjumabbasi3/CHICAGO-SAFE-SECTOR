"""One aggregate selection contract, independent of historical classifier dates."""
import pandas as pd
from . import forecast as f


def context(series,bundle,now=None):
    manifest=series.attrs.get('manifest',{})
    delay=int(manifest.get('reporting_delay_days_assumption',14))
    origin=pd.Timestamp(series.index.max())
    if origin>f.latest_eligible_week(now,delay):
        raise ValueError('Observed origin is not a complete reporting-delay-eligible week.')
    return {**f.forecast_window(origin,now,bundle['max_horizon']),
            'origin':str(origin.date()),'observed_through':str((origin+pd.Timedelta(days=6)).date()),
            'snapshot_id':manifest.get('snapshot_id'),'model_version':bundle['model_version']}


def reconcile(state,ctx):
    """Only repair absent/expired selections; never change an observed origin."""
    if not ctx['available']:
        for key in ("upgrade_selected_forecast", "upgrade_report_output", "upgrade_target_date", "upgrade_forecast_target"):
            state.pop(key, None)
        return None
    value=state.get('upgrade_forecast_target',state.get('upgrade_target_date'))
    try:chosen=pd.Timestamp(value).date().isoformat() if value is not None else None
    except (ValueError,TypeError):chosen=None
    if chosen is None or not ctx['earliest_supported_date']<=chosen<=ctx['latest_supported_date']:
        chosen=ctx['earliest_supported_date']
        state.pop('upgrade_report_output',None)
    state['upgrade_target_date']=chosen
    state['upgrade_forecast_target']=pd.Timestamp(chosen).date()
    return chosen
