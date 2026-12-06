from pathlib import Path
import shutil,zipfile,hashlib,json
import tempfile,sys
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
stage=Path(tempfile.mkdtemp(prefix='citymind-submission-'))
from src.upgrade import verification as v
exclude={'__pycache__','.pytest_cache','.venv','venv','.git','archive_pre_audit'}
files=[]
for folder in ['src','scripts','tests','checks','docs','models','reports','assets','static','.streamlit']:
 for p in (root/folder).rglob('*'):
  if p.is_file() and not set(p.parts)&exclude and p.suffix not in ['.zip','.pyc']:
   if p.name in {'secrets.toml','day4_package.json','day4_extracted_verification.json','day4_package_build.log','day4_unzip_integrity.log','day4_archive_verification.log','day4_extracted_execution.log'}:continue
   if 'weekly_direct_v1' in p.name or 'weekly_direct_v2' in p.name:continue
   files.append(p)
for p in root.glob('*.py'):files.append(p)
for name in ['README.md', 'requirements.txt', 'requirements-dev.txt', 'packages.txt',
             'submission/Safe_Sector_Report.pdf', 'submission/Safe_Sector_Slides.pptx']:
 files.append(root/name)
for p in (root/'data/processed').glob('*'):
 if p.is_file() and p.name!='crimes_clean.parquet':files.append(p)
for p in (root/'data/upgrade').rglob('*'):
 if p.is_file() and p.name not in ['incident_ledger.parquet','forecast_history.db','sync.lock','sync_job.lock'] and not p.name.endswith(('-wal','-shm')):files.append(p)
for p in (root/'data/raw').glob('*'):
 if p.suffix=='.geojson' or p.name=='acs_community_areas.csv':files.append(p)
for p in sorted(set(files)):
 out=stage/p.relative_to(root);out.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,out)
# Empty immutable schema, not invented or personally identifiable demonstration outcomes.
db=stage/'data/upgrade/forecast_history.db'
if not db.exists():
 with v.connection(db):pass
manifest=[]
for p in stage.rglob('*'):
 if not p.is_file() or p.name=='artifact_manifest.json':continue
 rel=p.relative_to(stage);required=rel.parts[0] in ['src','models','data','assets','static','.streamlit'] or p.name in ['app.py','requirements.txt']
 row={'path':str(rel),'type':p.suffix.lstrip('.') or 'file','bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'required':required}
 if p.name.endswith('.manifest.json') or p.name=='data_manifest.json':
  m=json.loads(p.read_text());row['model_version']=m.get('model_version');row['dataset_snapshot_id']=m.get('snapshot_id')
 manifest.append(row)
(stage/'artifact_manifest.json').write_text(json.dumps({'scope':'Sanitized offline submission; individual incidents/raw downloads and obsolete v1/v2 models excluded; empty ledger schema included.','files':manifest},indent=2))
shutil.copy2(stage/'artifact_manifest.json',root/'artifact_manifest.json')
out=root.parent/'CityMind_SafeSector_Final_Submission.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(stage.rglob('*')):
  if p.is_file():z.write(p,arcname=str(Path('CityMind_SafeSector')/p.relative_to(stage)))
with zipfile.ZipFile(out) as z:assert z.testzip() is None
result={'archive':str(out),'bytes':out.stat().st_size,'mib':out.stat().st_size/1024**2,'files':len(manifest)+1,'zip_test':'PASS','stage':str(stage)}
result['sha256']=hashlib.sha256(out.read_bytes()).hexdigest()
(root/'reports/upgrade/day4_package.json').write_text(json.dumps(result,indent=2))
out.with_suffix('.receipt.json').write_text(json.dumps(result,indent=2))
assert result['bytes']<512*1024**2, 'Archive exceeds preferred512MiB; do not delete required artifacts.'
print(json.dumps(result))
