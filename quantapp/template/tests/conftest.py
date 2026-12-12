"""Shared fixtures: settings never read a developer's .env, data lives in tmp_path."""

from datetime import UTC, datetime, timedelta

import pandas as pd
import pytest

START = datetime(2026, 3, 2, tzinfo=UTC)


def growing_prices(days: int, *, rate: float = 0.01) -> pd.Series:
    index = pd.DatetimeIndex([START + timedelta(days=i) for i in range(days)])
    return pd.Series([100 * (1 + rate) ** i for i in range(days)], index=index)


@pytest.fixture(autouse=True)
def _isolated_settings(monkeypatch: pytest.MonkeyPatch, tmp_path: object) -> None:
    for name in ("QUANTAPP_DATA_DIR", "QUANTAPP_SIGNAL_WINDOW", "QUANTAPP_LOG_LEVEL"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.chdir(str(tmp_path))
