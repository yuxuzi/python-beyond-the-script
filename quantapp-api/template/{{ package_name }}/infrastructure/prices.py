"""Price repositories: one CSV file per symbol, or fixed prices in memory (Chapters 3 and 8)."""

from datetime import datetime
from pathlib import Path

import pandas as pd

from ..domain.analysis import MissingDataError


def _between(prices: pd.Series, start: datetime, end: datetime) -> pd.Series:
    index = pd.DatetimeIndex(prices.index)
    mask = (index >= pd.Timestamp(start)) & (index < pd.Timestamp(end))
    return prices[mask].sort_index()


class FilePriceRepository:
    """Reads ``<data_dir>/<SYMBOL>.csv`` with ``timestamp`` and ``price`` columns."""

    def __init__(self, data_dir: Path) -> None:
        self._data_dir = data_dir

    def load_prices(self, symbol: str, start: datetime, end: datetime) -> pd.Series:
        """Return the symbol's prices in the range."""
        path = self._data_dir / f"{symbol}.csv"
        if not path.is_file():
            raise MissingDataError(f"no prices for {symbol}")
        frame = pd.read_csv(path)
        timestamps = pd.to_datetime(frame["timestamp"], utc=True)
        prices = pd.Series(frame["price"].astype(float).to_numpy(), index=timestamps)
        return _between(prices, start, end)


class InMemoryPriceRepository:
    """Fixed prices for tests."""

    def __init__(self, prices: dict[str, pd.Series]) -> None:
        self._prices = prices

    def load_prices(self, symbol: str, start: datetime, end: datetime) -> pd.Series:
        """Return the symbol's prices in the range."""
        if symbol not in self._prices:
            raise MissingDataError(f"no prices for {symbol}")
        return _between(self._prices[symbol], start, end)
