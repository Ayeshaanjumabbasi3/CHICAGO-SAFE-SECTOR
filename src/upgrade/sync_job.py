"""Explicit external sync job; never invoked on ordinary Streamlit reruns."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import shlex
import subprocess
import uuid
from . import data_sync,forecast as f,verification,anomaly,drift

MARKER='# CITYMIND_DAILY_SYNC'
JOB_STATUS=f.DATA_DIR/'sync_job_status.json'


def cron_line():
    python=f.ROOT/'.venv/bin/python'
    command=f'cd {shlex.quote(str(f.ROOT))} && {shlex.quote(str(python))} -m src.upgrade.sync_job >> {shlex.quote(str(f.REPORT_DIR / "scheduled_sync.log"))} 2>&1'
    # A cron percent must be escaped even within shell quotes.
    return '15 6 * * * '+command.replace('%',r'\%')+' '+MARKER


def scheduler_status():
    """Inspect this user's actual crontab, not a configuration flag or template."""
    try:
        result=subprocess.run(['crontab','-l'],capture_output=True,text=True,timeout=3)
    except (OSError,subprocess.TimeoutExpired) as exc:
        return {'configured':None,'status':'Not verified','detail':str(exc)}
    if result.returncode:
        if 'no crontab' in result.stderr.lower():
            return {'configured':False,'status':'Not configured','detail':'No user crontab installed.'}
        return {'configured':None,'status':'Not verified','detail':result.stderr.strip()}
    matching=[line for line in result.stdout.splitlines() if line.strip()==cron_line()]
    return {'configured':bool(matching),'status':'Configured in user crontab' if matching else 'Not configured',
            'detail':'Daily06:15 in cron host timezone. Installation is not proof the cron daemon is running.' if matching else 'No matching CityMind job in this user crontab.'}


def publish(path,data):
    temporary=path.with_name(path.name+'.'+uuid.uuid4().hex+'.tmp')
    try:
        temporary.write_text(json.dumps(data,indent=2));os.replace(temporary,path)
    finally:temporary.unlink(missing_ok=True)


def run(now=None,output=None,**sync_options):
    output=Path(output or f.DATA_DIR);output.mkdir(parents=True,exist_ok=True)
    with (output/'sync_job.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:raise ValueError('A synchronization/monitoring job is already running.')
        report={'started_at_utc':f._clock_values(now)[0].isoformat(),'status':'running','steps':{}}
        try:
            manifest=data_sync.synchronize(now=now,**sync_options)
            report.update(snapshot_id=manifest['snapshot_id'],sync=manifest)
            # Use the immutable published snapshot captured by the reader.
            series=f.weekly_series();manifest=series.attrs.get('manifest',manifest)
            report['snapshot_id']=manifest['snapshot_id']
            for name,action in [
                ('verification',lambda:verification.verify_snapshot(series,manifest,now=now)),
                ('anomaly',lambda:save_scores(anomaly.current_scores(series,now=now))),
                ('drift',lambda:drift.save_report(drift.calculate(series,now=now)))]:
                try:action();report['steps'][name]='successful'
                except Exception as exc:report['steps'][name]='failed: '+str(exc)
            report['status']='successful' if all(v=='successful' for v in report['steps'].values()) else 'partial'
        except Exception as exc:
            report.update(status='failed',error=str(exc));publish(output/'sync_job_status.json',report);raise
        report['finished_at_utc']=f._clock_values(now)[0].isoformat()
        publish(output/'sync_job_status.json',report)
        return report


def save_scores(frame):
    path=anomaly.SCORES;temporary=path.with_name(path.name+'.'+uuid.uuid4().hex+'.tmp')
    try:frame.to_parquet(temporary,index=False);os.replace(temporary,path)
    finally:temporary.unlink(missing_ok=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--print-cron',action='store_true')
    parser.add_argument('--scheduler-status',action='store_true')
    parser.add_argument('--start');parser.add_argument('--end')
    parser.add_argument('--reporting-delay-days',type=int,default=14)
    args=parser.parse_args()
    if args.print_cron:print(cron_line());return
    if args.scheduler_status:print(json.dumps(scheduler_status(),indent=2));return
    try:
        result=run(start=args.start,end=args.end,reporting_delay_days=args.reporting_delay_days)
        print(json.dumps(result,indent=2))
        if result['status']!='successful':parser.exit(1,'Data sync completed with post-sync failures; inspect sync_job_status.json.\n')
    except Exception as exc:parser.exit(1,f'Sync job failed: {exc}\n')


if __name__=='__main__':main()
