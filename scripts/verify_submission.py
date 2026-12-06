"""Check the delivered ZIP, hashes and extracted offline application."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import zipfile


def main():
    root=Path(__file__).resolve().parents[1]
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive',type=Path,default=root.parent/'CityMind_SafeSector_Final_Submission.zip')
    args=parser.parse_args()
    destination=Path(tempfile.mkdtemp(prefix='citymind-extracted-'))
    with zipfile.ZipFile(args.archive) as z:
        assert z.testzip() is None
        for required in ('packages.txt', 'submission/Safe_Sector_Report.pdf',
                         'submission/Safe_Sector_Slides.pptx'):
            assert z.getinfo('CityMind_SafeSector/' + required).file_size > 0, required
        for member in z.namelist():
            assert not Path(member).is_absolute() and '..' not in Path(member).parts
            assert not set(Path(member).parts)&{'.venv','venv','.git','__pycache__','.pytest_cache'}
            assert not member.endswith(('.zip','secrets.toml','crimes_raw.csv','crimes_clean.parquet','incident_ledger.parquet'))
        z.extractall(destination)
        count=len(z.namelist())
    project=destination/'CityMind_SafeSector'
    manifest=json.loads((project/'artifact_manifest.json').read_text())
    for item in manifest['files']:
        path=project/item['path'];assert path.exists(),item['path']
        assert path.stat().st_size==item['bytes'],item['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==item['sha256'],item['path']
    code='''
import json,socket,time
from pathlib import Path
from streamlit.testing.v1 import AppTest
from src.upgrade import report_generator as r, verification as v
from src import forecast as legacy

def forbidden(*a,**kw):raise AssertionError('Unexpected network in offline extracted demo')
socket.create_connection=forbidden
start=time.perf_counter()
app=AppTest.from_file('app.py',default_timeout=120).run()
assert not app.exception,app.exception
pages={}
for name in ['Overview','Risk Map','Predict a Cell','Patrol Allocation','Simulation','Model Evaluation','How It Works']:
    app.sidebar.radio(key='page').set_value(name).run()
    pages[name]=len(app.exception)
    assert not app.exception,(name,app.exception)
report=r.capture();pdf=r.pdf_bytes(report)
assert pdf.startswith(b'%PDF') and len(pdf)>1000
assert v.records(read_only=True).empty
print('EXTRACTED_RESULT='+json.dumps({'pages':pages,'pdf_bytes':len(pdf),'target':report['forecast']['target_week'],'snapshot':report['metadata']['dataset_snapshot_id'],'daily_rows':len(legacy.historical_series()),'seconds':time.perf_counter()-start,'runtime_python':__import__('sys').executable}))
'''
    result=subprocess.run([sys.executable,'-c',code],cwd=project,env={**os.environ,'PYTHONPATH':str(project)},capture_output=True,text=True,timeout=240)
    log=root/'reports/upgrade/day4_extracted_execution.log';log.write_text(result.stdout+result.stderr)
    assert result.returncode==0,f'Extracted startup failed: see {log}'
    line=next(x for x in result.stdout.splitlines() if x.startswith('EXTRACTED_RESULT='))
    evidence={'archive':str(args.archive),'archive_bytes':args.archive.stat().st_size,'archive_sha256':hashlib.sha256(args.archive.read_bytes()).hexdigest(),
              'file_count':count,'zip_integrity':'PASS','all_manifest_hashes':'PASS','extracted_root':str(project),
              'extracted_execution':json.loads(line.split('=',1)[1]),'environment':'Existing validated project environment; earlier separate fresh dependency installation documented independently.'}
    (root/'reports/upgrade/day4_extracted_verification.json').write_text(json.dumps(evidence,indent=2))
    args.archive.with_suffix('.verification.json').write_text(json.dumps(evidence,indent=2))
    print(json.dumps(evidence))


if __name__=='__main__':main()
