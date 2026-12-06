"""Read-only model/data audit; writes evidence only, never trains or synchronizes."""
import json
import hashlib
from datetime import datetime, timezone
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import joblib
import numpy as np
import pandas as pd
from src.train import metrics
from src.provenance import asset_revision, classification_identity
from src.upgrade import forecast as f


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    model = joblib.load(ROOT/'models/lgbm.joblib')
    features = json.loads((ROOT/'models/feature_list.json').read_text())
    table = pd.read_parquet(ROOT/'data/processed/model_table.parquet')
    app = pd.read_parquet(ROOT/'data/processed/app_table.parquet')
    output = {'audited_at_utc': datetime.now(timezone.utc).isoformat(),
              'classification_identity': classification_identity(asset_revision()),
              'feature_order': features, 'splits': {}, 'saved_evidence_checks': {}}
    for split in ('train', 'val', 'test', 'unlabeled'):
        rows = table[table.split.eq(split)]
        item = {'rows': len(rows), 'origin_start': str(rows.week_start.min().date()),
                'origin_end': str(rows.week_start.max().date()),
                'target_start': str((rows.week_start.min()+pd.Timedelta(days=7)).date()),
                'target_end': str((rows.week_start.max()+pd.Timedelta(days=7)).date())}
        if split != 'unlabeled':
            pred = model.predict(rows[features].astype('float32'))
            item['recomputed_metrics'] = metrics(rows.next_level, pred)
        if split in ('val', 'test'):
            saved = json.loads((ROOT/f'reports/{split}_metrics.json').read_text())
            saved_preds = pd.read_parquet(ROOT/f'reports/predictions_{split}.parquet')
            joined = rows[['cell','week_start']].assign(recomputed=pred).merge(saved_preds,on=['cell','week_start'],validate='one_to_one')
            output['saved_evidence_checks'][split] = {
                'metrics_match': saved['lightgbm'] == item['recomputed_metrics'],
                'predicted_classes_match': bool((joined.recomputed == joined.pred).all()),
                'model_hash_match': saved['provenance']['model_sha256'] == sha(ROOT/'models/lgbm.joblib'),
                'training_table_hash_match': saved['provenance']['table_sha256'] == sha(ROOT/'data/processed/model_table.parquet'),
                'features_hash_match': saved['provenance']['features_sha256'] == sha(ROOT/'models/feature_list.json')}
        output['splits'][split] = item
    output['app_export'] = {'rows': len(app), 'cells': int(app.cell.nunique()),
        'origin_min':str(app.week_start.min().date()), 'origin_max':str(app.week_start.max().date()),
        'missing_next_counts': int(app.next_count.isna().sum())}
    series=f.weekly_series(); bundle=f.load_bundle()
    output['aggregate_manifest']=series.attrs.get('manifest',{})
    output['aggregate_model_manifest']=json.loads(f.MODEL_MANIFEST_PATH.read_text())
    selected=f.forecast_for_date('2026-12-16',series=series,bundle=bundle,now=datetime(2026,12,5,12,tzinfo=timezone.utc))
    output['december16_controlled_clock_forecast']=selected
    held=pd.read_parquet(f.TEST_PREDICTIONS_PATH)
    saved=json.loads(f.METRICS_PATH.read_text())['metrics_by_horizon']
    checks={}
    for h,g in held.groupby('horizon'):
        calculated=f._score(g.actual,g.pred)
        checks[str(h)]={k:bool(np.isclose(v,saved[str(h)][k])) for k,v in calculated.items()}
        coverage=float(g.actual.between(g.lower,g.upper).mean())
        checks[str(h)]['interval_coverage']=bool(np.isclose(coverage,saved[str(h)]['interval_coverage']))
    output['aggregate_saved_metric_checks']=checks
    output['aggregate_metrics']=saved
    coverage=pd.read_csv(ROOT/'reports/test_year_coverage.csv')
    output['retrospective_coverage']={'weeks':len(coverage), 'means':coverage[[c for c in coverage if c.startswith('coverage_')]].mean().to_dict()}
    destination=ROOT/'reports/upgrade/original_objective_audit.json'
    destination.write_text(json.dumps(output,indent=2,allow_nan=False)+'\n')
    print(destination)
    print(json.dumps(output['saved_evidence_checks'],indent=2))


if __name__ == '__main__':
    main()
