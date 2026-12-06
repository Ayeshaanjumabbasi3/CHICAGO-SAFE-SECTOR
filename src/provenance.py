"""Content identity of the frozen geographic deployment, independent of aggregate data."""
from functools import lru_cache
from hashlib import sha256
from .config import MODELS, PROC, REPORTS

ASSET_PATHS = (
    MODELS / 'lgbm.joblib', MODELS / 'feature_list.json',
    PROC / 'app_table.parquet', PROC / 'cell_static.parquet', PROC / 'clusters.parquet',
    PROC / 'app_metadata.json', PROC / 'app_roads.parquet',
    REPORTS / 'hist_rank.csv', REPORTS / 'cluster_profiles.csv',
    REPORTS / 'val_metrics.json', REPORTS / 'test_metrics.json',
)


def asset_revision():
    """Invalidate loaded inputs and graph together when any deployed asset changes."""
    return tuple((str(p), p.stat().st_mtime_ns, p.stat().st_size) for p in ASSET_PATHS)


@lru_cache(maxsize=4)
def classification_identity(revision):
    hashes = {}
    for path, _, _ in revision:
        digest = sha256()
        with open(path, 'rb') as source:
            for block in iter(lambda: source.read(1024 * 1024), b''):
                digest.update(block)
        hashes[path] = digest.hexdigest()
    data_paths = (PROC / 'app_table.parquet', PROC / 'cell_static.parquet',
                  PROC / 'clusters.parquet', PROC / 'app_metadata.json', REPORTS / 'hist_rank.csv')
    data_hash = sha256(''.join(hashes[str(p)] for p in data_paths).encode()).hexdigest()
    return {'model_sha256': hashes[str(MODELS / 'lgbm.joblib')],
            'dataset_sha256': data_hash,
            'app_table_sha256': hashes[str(PROC / 'app_table.parquet')]}
