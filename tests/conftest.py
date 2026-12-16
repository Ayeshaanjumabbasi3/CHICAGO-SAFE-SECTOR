"""Use a reproducible clock for UI tests that need future choices in the bundled data."""
from datetime import datetime, timezone

import pytest

from src.upgrade import forecast


@pytest.fixture
def snapshot_clock(monkeypatch):
    moment = datetime(2026, 12, 6, 12, tzinfo=timezone.utc)
    clock = forecast._clock_values
    monkeypatch.setattr(forecast, "_clock_values", lambda now=None: clock(now or moment))
    return moment
