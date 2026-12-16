"""Incrementally sync Chicago incident records into an isolated upgrade series.

Network access is confined to this CLI. The Streamlit application only reads
the resulting snapshots. On request failure, the previous published snapshot
is left untouched.
"""

from __future__ import annotations

import argparse
import csv
import fcntl
import hashlib
import io
import json
import shutil
import time
import uuid
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

import h3
import numpy as np
import pandas as pd
import shapely

ROOT = Path(__file__).resolve().parents[2]
PANEL = ROOT / "data/processed/panel.parquet"
CELLS = ROOT / "data/processed/cells.parquet"
INCIDENTS = ROOT / "data/processed/crimes_clean.parquet"
OUTPUT = ROOT / "data/upgrade/weekly_counts.parquet"
MANIFEST = ROOT / "data/upgrade/data_manifest.json"
STATUS = ROOT / "data/upgrade/sync_status.json"
INCIDENT_LEDGER = ROOT / "data/upgrade/incident_ledger.parquet"
LOCK = ROOT / "data/upgrade/sync.lock"
URL = "https://data.cityofchicago.org/resource/ijzp-q8t2.csv"
FIELDS = ("id", "date", "primary_type", "arrest", "domestic", "community_area", "latitude", "longitude")
VIOLENT_TYPES = {
    "BATTERY", "ASSAULT", "ROBBERY", "WEAPONS VIOLATION", "CRIMINAL SEXUAL ASSAULT",
    "CRIM SEXUAL ASSAULT", "HOMICIDE",
}


def _request(query: dict, timeout: int = 45, retries: int = 4) -> bytes:
    request = Request(f"{URL}?{urlencode(query)}", headers={"Accept": "text/csv", "User-Agent": "CityMind/1.0"})
    for attempt in range(retries):
        try:
            with urlopen(request, timeout=timeout) as response:
                content_type = response.headers.get("Content-Type", "")
                if "csv" not in content_type.lower() and "text/plain" not in content_type.lower():
                    raise ValueError(f"Unexpected Socrata content type: {content_type}")
                return response.read()
        except (OSError, HTTPError) as exc:
            retryable = not isinstance(exc, HTTPError) or exc.code in {408, 429} or exc.code >= 500
            if not retryable or attempt + 1 == retries:
                raise
            wait = 2 ** attempt
            if isinstance(exc, HTTPError) and (exc.headers.get("Retry-After", "").isdigit()):
                wait = min(30, int(exc.headers["Retry-After"]))
            time.sleep(wait)
    raise RuntimeError("Unreachable retry state")


def fetch_range(start: date, end_exclusive: date, page_size: int = 50000) -> pd.DataFrame:
    """Fetch a bounded date range in stable ID order and verify count/pages."""
    if start >= end_exclusive or page_size < 1 or page_size > 50000:
        raise ValueError("Invalid sync date range or page size.")
    where = f"date >= '{start.isoformat()}T00:00:00' AND date < '{end_exclusive.isoformat()}T00:00:00'"
    count_bytes = _request({"$select": "count(*) as rows", "$where": where})
    count_reader = csv.DictReader(io.StringIO(count_bytes.decode("utf-8-sig")))
    count_row = next(count_reader, None)
    if not count_row or "rows" not in count_row:
        raise ValueError("Socrata count response has an unexpected schema.")
    expected = int(count_row["rows"])
    rows, last_id = [], 0
    while len(rows) < expected:
        body = _request({"$select": ",".join(FIELDS), "$where": f"{where} AND id > {last_id}",
                         "$order": "id ASC", "$limit": str(page_size)})
        reader = csv.DictReader(io.StringIO(body.decode("utf-8-sig")))
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("Socrata incident response schema does not match required fields.")
        page = list(reader)
        if not page:
            break
        ids = [int(row["id"]) for row in page]
        if ids != sorted(set(ids)) or ids[0] <= last_id:
            raise ValueError("Socrata returned unordered or duplicate IDs.")
        last_id = ids[-1]
        rows.extend(page)
    if len(rows) != expected:
        raise RuntimeError(f"Socrata count changed or pagination was incomplete ({len(rows)} of {expected}).")
    result = pd.DataFrame(rows, columns=FIELDS)
    if not result.empty:
        dates = pd.to_datetime(result.date, errors='coerce')
        if dates.isna().any() or (dates < pd.Timestamp(start)).any() or (dates >= pd.Timestamp(end_exclusive)).any():
            raise ValueError('Source returned invalid dates or records outside the requested window.')
    return result


def _clean_to_cells(incoming: pd.DataFrame, cell_ids: set[str], boundary_path: Path) -> pd.DataFrame:
    """Apply the project's documented date/type/location rules and fixed H3 universe."""
    if incoming.empty:
        return pd.DataFrame({
            "id": pd.Series(dtype="int64"), "date": pd.Series(dtype="datetime64[ns]"),
            "cell": pd.Series(dtype="object"), "primary_type": pd.Series(dtype="object"),
            "week_start": pd.Series(dtype="datetime64[ns]"),
        })
    frame = incoming.copy()
    frame["id"] = pd.to_numeric(frame["id"], errors="coerce")
    parsed = pd.to_datetime(frame["date"], errors="coerce", format="mixed")
    if isinstance(parsed.dtype, pd.DatetimeTZDtype):
        parsed = parsed.dt.tz_convert("America/Chicago").dt.tz_localize(None)
    elif parsed.dtype == object:
        def chicago_local(value):
            if pd.isna(value):
                return pd.NaT
            stamp = pd.Timestamp(value)
            return stamp.tz_convert("America/Chicago").tz_localize(None) if stamp.tzinfo else stamp
        parsed = pd.to_datetime(parsed.map(chicago_local), errors="coerce")
    frame["date"] = parsed
    frame["latitude"] = pd.to_numeric(frame["latitude"], errors="coerce")
    frame["longitude"] = pd.to_numeric(frame["longitude"], errors="coerce")
    frame["primary_type"] = frame["primary_type"].fillna("").str.strip().str.upper().str.replace(r"\s+", " ", regex=True)
    frame = frame.dropna(subset=["id", "date", "latitude", "longitude"])
    frame = frame[frame.primary_type.isin(VIOLENT_TYPES)]
    frame = frame[(frame.latitude.between(41.60, 42.10)) & (frame.longitude.between(-88.0, -87.4))]
    boundary = shapely.from_geojson(boundary_path.read_text(encoding="utf-8"))
    boundary = shapely.union_all(shapely.get_parts(boundary))
    if boundary.is_empty or not boundary.is_valid:
        raise ValueError("Chicago boundary is invalid; refusing to publish sync output.")
    inside = shapely.intersects_xy(boundary, frame.longitude.to_numpy(), frame.latitude.to_numpy())
    frame = frame.loc[inside].copy()
    frame["cell"] = [h3.latlng_to_cell(lat, lon, 8) for lat, lon in zip(frame.latitude, frame.longitude)]
    excluded_cells = int((~frame.cell.isin(cell_ids)).sum())
    frame = frame[frame.cell.isin(cell_ids)]
    for flag in ("arrest", "domestic"):
        if flag in frame:
            normalized = frame[flag].astype("string").str.strip().str.lower()
            if normalized.isna().any() or not normalized.isin({"true", "false"}).all():
                raise ValueError(f"Incoming violent incidents have missing or invalid {flag} flags.")
    frame["week_start"] = frame.date.dt.normalize() - pd.to_timedelta(frame.date.dt.dayofweek, unit="D")
    result = frame[["id", "date", "cell", "primary_type", "week_start"]].drop_duplicates("id", keep="last")
    result.attrs['outside_fixed_grid'] = excluded_cells
    return result


def _archive_snapshot(weekly: pd.DataFrame, manifest: dict) -> None:
    """Retain immutable content-addressed series and metadata for each sync."""
    snapshots = OUTPUT.parent / "snapshots"
    snapshots.mkdir(parents=True, exist_ok=True)
    snapshot_id = manifest["snapshot_id"]
    series_path = snapshots / f"weekly_counts_{snapshot_id}.parquet"
    info_path = snapshots / f"manifest_{snapshot_id}.json"
    if not series_path.exists():
        staged = series_path.with_suffix(".tmp.parquet")
        weekly.to_parquet(staged, index=False)
        staged.replace(series_path)
    if not info_path.exists():
        info_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def _write_json_atomic(path: Path, record: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    temp.write_text(json.dumps(record, indent=2), encoding="utf-8")
    temp.replace(path)


def read_snapshot(output=None, manifest_path=None):
    """Read the atomic manifest pointer and its immutable archived count snapshot.

    The flat weekly file remains a compatibility export. A concurrent writer
    cannot expose its staged counts under the previous manifest to this reader.
    """
    output, manifest_path = Path(output or OUTPUT), Path(manifest_path or MANIFEST)
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    archived = output.parent/'snapshots'/f"weekly_counts_{manifest.get('snapshot_id')}.parquet"
    source = archived if archived.exists() else output
    frame = pd.read_parquet(source)
    if 'snapshot_id' in frame and manifest.get('snapshot_id') and not frame.snapshot_id.eq(manifest['snapshot_id']).all():
        raise ValueError('Published data and manifest disagree; use the last valid archived snapshot.')
    return frame, manifest


def _base_incident_ledger() -> pd.DataFrame:
    columns = ["id", "date", "cell", "primary_type", "week_start"]
    if not INCIDENTS.exists():
        return pd.DataFrame(columns=columns)
    frame = pd.read_parquet(INCIDENTS, columns=["id", "date", "latitude", "longitude", "primary_type"])
    frame["id"] = pd.to_numeric(frame.id, errors="coerce")
    frame["date"] = pd.to_datetime(frame.date, errors="coerce")
    frame["primary_type"] = frame.primary_type.fillna("").astype(str).str.strip().str.upper().str.replace(r"\s+", " ", regex=True)
    frame = frame.dropna(subset=["id", "date", "latitude", "longitude"])
    frame["cell"] = [h3.latlng_to_cell(lat, lon, 8) for lat, lon in zip(frame.latitude, frame.longitude)]
    cell_ids = set(pd.read_parquet(CELLS, columns=["cell"]).cell.astype(str))
    frame = frame[frame.cell.isin(cell_ids)]
    frame["week_start"] = frame.date.dt.normalize() - pd.to_timedelta(frame.date.dt.dayofweek, unit="D")
    return frame[columns].drop_duplicates("id", keep="last")


def _load_incident_ledger() -> pd.DataFrame:
    if INCIDENT_LEDGER.exists():
        old = pd.read_parquet(INCIDENT_LEDGER)
    else:
        old = _base_incident_ledger()
    required = ["id", "date", "cell", "primary_type", "week_start"]
    if not set(required).issubset(old.columns):
        raise ValueError("Saved incident ledger schema is invalid.")
    return old[required].copy().drop_duplicates("id", keep="last")


def _sync_once(*, offline: bool, start: str | None, end: str | None, dry_run: bool,
               reporting_delay_days: int, panel_path: Path, now: datetime) -> dict:
    """Validate full snapshot before publishing; return factual record-level stats."""
    panel = pd.read_parquet(panel_path)
    weekly = panel.groupby("week_start", as_index=False)["count"].sum().sort_values("week_start")
    if not offline and OUTPUT.exists():
        # Continue from the active history, not the original bootstrap cutoff.
        published, _ = read_snapshot()
        weekly = published[['week_start','count']].sort_values('week_start')
    weekly["week_start"] = pd.to_datetime(weekly.week_start).dt.normalize()
    cutoff = pd.Timestamp(weekly.week_start.max()) + pd.offsets.Day(6)
    fetched_at = now.astimezone(timezone.utc).isoformat()
    source_mode = "offline_panel"
    rows_in_range = inserted = updated = duplicates = 0
    total_new_cell_records = 0
    if not offline:
        if not 0 <= reporting_delay_days <= 60:
            raise ValueError("Reporting delay must be in 0..60 days.")
        from src.upgrade.forecast import latest_eligible_week
        eligible_start = latest_eligible_week(now, reporting_delay_days)
        complete_end = (eligible_start + pd.offsets.Week(1)).date()
        default_start = (pd.Timestamp(weekly.week_start.max()) - pd.offsets.Week(2)).date()
        start_date = date.fromisoformat(start) if start else default_start
        end_date = date.fromisoformat(end) if end else complete_end
        if end_date > complete_end:
            raise ValueError("Requested end includes an incomplete week or data inside the reporting delay.")
        if start_date.weekday() != 0 or end_date.weekday() != 0:
            raise ValueError("Sync boundaries must be Mondays so only complete weeks are published.")
        raw = fetch_range(start_date, end_date)
        rows_in_range = len(raw)
        cells = pd.read_parquet(CELLS)
        cleaned = _clean_to_cells(raw, set(cells.cell.astype(str)), ROOT / "data/raw/chicago_city_boundary.geojson")
        old_ledger = _load_incident_ledger()
        lo, hi = pd.Timestamp(start_date), pd.Timestamp(end_date)
        prior_window = old_ledger[(old_ledger.week_start >= lo) & (old_ledger.week_start < hi)]
        incoming = cleaned.copy()
        old_by_id = old_ledger.set_index("id", drop=False)
        if not incoming.empty:
            known = incoming.id.isin(old_by_id.index)
            previous = incoming.loc[known, ["id", "date", "cell", "primary_type"]].merge(
                old_ledger[["id", "date", "cell", "primary_type", "week_start"]], on="id",
                suffixes=("_new", "_old"), validate="one_to_one")
            changed = pd.Series(False, index=previous.index)
            for column in ("date", "cell", "primary_type"):
                changed |= previous[f"{column}_new"].astype(str).ne(previous[f"{column}_old"].astype(str))
            updated = int(changed.sum())
            duplicates = int((~changed).sum())
            inserted = int((~known).sum())
        total_new_cell_records = int(len(cleaned))

        # Replace the re-fetched window, preserving the rest of the incident ledger.
        retained = old_ledger.loc[~old_ledger.week_start.between(lo, hi, inclusive="left")]
        if retained.empty:
            ledger = cleaned.copy()
        elif cleaned.empty:
            ledger = retained.copy()
        else:
            ledger = pd.concat([retained, cleaned], ignore_index=True).drop_duplicates("id", keep="last")
        # A successful complete source query establishes real zero-count weeks too.
        window_weeks = pd.DataFrame({"week_start": pd.date_range(start_date, end_date - timedelta(days=7), freq="W-MON")})
        rebuilt = ledger[(ledger.week_start >= lo) & (ledger.week_start < hi)].groupby("week_start").size().rename("count").reset_index()
        rebuilt = window_weeks.merge(rebuilt, on="week_start", how="left")
        rebuilt["count"] = rebuilt["count"].fillna(0).astype("int64")
        weekly["week_start"] = pd.to_datetime(weekly.week_start)
        prefix = weekly[(weekly.week_start < lo) | (weekly.week_start >= hi)].copy()
        if not incoming.empty and updated:
            moved_from = previous.loc[changed & ~previous.week_start.isin(
                pd.date_range(start_date, end_date - timedelta(days=7), freq="W-MON")), "week_start"]
            if not moved_from.empty:
                deltas = moved_from.value_counts().rename_axis("week_start").rename("delta").reset_index()
                prefix = prefix.merge(deltas, on="week_start", how="left")
                prefix["count"] = prefix["count"] - prefix["delta"].fillna(0)
                if prefix['count'].lt(0).any():
                    raise ValueError('Incident revision conflicts with published historical counts.')
                prefix = prefix.drop(columns="delta")
        weekly = pd.concat([prefix, rebuilt], ignore_index=True).sort_values("week_start")
        cutoff = pd.Timestamp(weekly.week_start.max()) + pd.offsets.Day(6)
        source_mode = "socrata_incremental"

    expected_weeks = pd.date_range(weekly.week_start.min(), weekly.week_start.max(), freq="W-MON")
    if not pd.DatetimeIndex(weekly.week_start).equals(expected_weeks):
        missing = sorted(set(expected_weeks) - set(weekly.week_start))
        raise ValueError(f"Observed series contains missing weeks; not filling with zero: {missing[:5]}")
    snapshot_hash = hashlib.sha256(pd.util.hash_pandas_object(weekly[["week_start", "count"]], index=False).values.tobytes()).hexdigest()
    weekly["coverage_version"] = "fixed_h3_r8_817_v1"
    weekly["snapshot_id"] = snapshot_hash[:16]
    weekly["available_at"] = fetched_at
    manifest = {"source": "City of Chicago Socrata ijzp-q8t2", "source_mode": source_mode,
                "latest_observation_date": cutoff.date().isoformat(), "latest_week_start": weekly.week_start.max().date().isoformat(),
                "forecast_origin_week": weekly.week_start.max().date().isoformat(),
                "fetched_at_utc": fetched_at, "reporting_delay_days_assumption": reporting_delay_days,
                "incoming_rows": rows_in_range, "valid_violent_records": total_new_cell_records,
                "inserted_records": inserted, "updated_records": updated, "duplicate_records": duplicates,
                "outside_fixed_grid": int(cleaned.attrs.get('outside_fixed_grid', 0)) if not offline else None,
                "fixed_cell_universe": int(pd.read_parquet(CELLS).cell.nunique()) if not offline else int(panel.cell.nunique()),
                "coverage_version": "fixed_h3_r8_817_v1", "snapshot_id": snapshot_hash[:16],
                "last_successful_sync_utc": fetched_at,
                "target_definition": "weekly counts of geocoded violent incidents in fixed H3 r8 cell universe",
                "incident_categories": sorted(VIOLENT_TYPES),
                "notes": "Only complete Monday-Sunday weeks are eligible. A zero is used only for a complete successfully queried week with no included incidents."}
    if not dry_run:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        stagedir = OUTPUT.parent / f".sync-{uuid.uuid4().hex}"
        stagedir.mkdir()
        staged_weekly, staged_ledger = stagedir / OUTPUT.name, stagedir / INCIDENT_LEDGER.name
        weekly.to_parquet(staged_weekly, index=False)
        if not offline:
            ledger.to_parquet(staged_ledger, index=False)
        _archive_snapshot(weekly, manifest)
        # Retain rollback copies so a failure at any publication step restores a
        # mutually consistent snapshot, ledger, manifest, and sync status.
        backups = {}
        targets = [(OUTPUT, staged_weekly)]
        if not offline:
            targets.append((INCIDENT_LEDGER, staged_ledger))
        published = [target for target, _ in targets] + [MANIFEST, STATUS]
        for target in published:
            if target.exists():
                backup = stagedir / f"backup_{target.name}"
                shutil.copy2(target, backup)
                backups[target] = backup
        try:
            for target, staged in targets:
                staged.replace(target)
            _write_json_atomic(MANIFEST, manifest)
            _write_json_atomic(STATUS, {"status": "success", "attempted_at_utc": fetched_at,
                                       "last_successful_sync_utc": fetched_at, "error": None,
                                       "snapshot_id": manifest["snapshot_id"]})
        except Exception:
            for target in published:
                if target in backups:
                    shutil.copy2(backups[target], target)
                else:
                    target.unlink(missing_ok=True)
            raise
        finally:
            shutil.rmtree(stagedir, ignore_errors=True)
    return manifest


def synchronize(*, offline: bool = False, start: str | None = None, end: str | None = None,
                dry_run: bool = False, reporting_delay_days: int = 14,
                panel_path: Path = PANEL, now: datetime | None = None,
                status_path: Path | None = None, lock_path: Path | None = None) -> dict:
    """Serialize explicit sync runs and preserve the last successful snapshot on failure."""
    instant = now or datetime.now(timezone.utc)
    if instant.tzinfo is None:
        raise ValueError("Sync clock must be timezone-aware.")
    status_path = status_path or MANIFEST.with_name("sync_status.json")
    lock_path = lock_path or OUTPUT.with_name("sync.lock")
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+") as lock:
        try:
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise RuntimeError("A dataset synchronization is already running.") from exc
        try:
            return _sync_once(offline=offline, start=start, end=end, dry_run=dry_run,
                              reporting_delay_days=reporting_delay_days, panel_path=panel_path, now=instant)
        except Exception as exc:
            if not dry_run:
                try:
                    old_manifest = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {}
                    _write_json_atomic(status_path, {"status": "failed", "attempted_at_utc": instant.astimezone(timezone.utc).isoformat(),
                                                     "last_successful_sync_utc": old_manifest.get("last_successful_sync_utc", old_manifest.get("fetched_at_utc")),
                                                     "error": f"{type(exc).__name__}: {exc}"})
                except Exception:
                    # Preserve the original sync error; status reporting must not
                    # mask it or make a failed sync look like a data failure cause.
                    pass
            raise
        finally:
            fcntl.flock(lock.fileno(), fcntl.LOCK_UN)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", help="Inclusive date YYYY-MM-DD; default starts with two-week overlap.")
    parser.add_argument("--end", help="Exclusive date YYYY-MM-DD; must honor the reporting delay.")
    parser.add_argument("--offline", action="store_true", help="Publish a snapshot of the local fixed-grid panel.")
    parser.add_argument("--dry-run", action="store_true", help="Validate and report without publishing files.")
    parser.add_argument("--reporting-delay-days", type=int, default=14)
    parser.add_argument("--archive-current", action="store_true",
                        help="Archive the already published weekly snapshot without contacting Socrata.")
    args = parser.parse_args()
    if args.archive_current:
        if not OUTPUT.exists() or not MANIFEST.exists():
            parser.error("No published weekly snapshot exists to archive.")
        _archive_snapshot(pd.read_parquet(OUTPUT), json.loads(MANIFEST.read_text(encoding="utf-8")))
        print(f"Archived current sync snapshot {json.loads(MANIFEST.read_text(encoding='utf-8'))['snapshot_id']}.")
        return
    print(json.dumps(synchronize(offline=args.offline, start=args.start, end=args.end,
                                 dry_run=args.dry_run, reporting_delay_days=args.reporting_delay_days), indent=2))


if __name__ == "__main__":
    main()
