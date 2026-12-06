"""Isolated CityMind upgrade modules. Original model artifacts remain read-only."""

import os


def enabled(name):
    """Optional UI switches; disabling a panel never changes existing pages."""
    return os.environ.get(f"CITYMIND_UPGRADE_{name.upper()}", os.environ.get(f"CITYMIND_PHASE3_{name.upper()}", "1")).lower() not in {"0", "false", "off"}
