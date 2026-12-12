"""The analysis use case's domain: its inputs, its result, and the pure calculations.

This is QuantApp's analytics from the book (Chapters 10 and 13) in the layered form of Chapter 14.
Nothing here knows about HTTP, files, or settings.
"""

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime

import pandas as pd

from .errors import DomainError, InvalidValueError

TRADING_DAYS_PER_YEAR = 252


class MissingDataError(DomainError):
    """The prices needed for an analysis are not there."""

    code = "MISSING_DATA"


@dataclass(frozen=True)
class AnalysisQuery:
    """What to analyze: one symbol, a rolling window, and an aware time range."""

    symbol: str
    window: int
    start: datetime
    end: datetime

    def __post_init__(self) -> None:
        if self.start.tzinfo is None or self.end.tzinfo is None:
            raise InvalidValueError("start and end must include a UTC offset")
        if self.start >= self.end:
            raise InvalidValueError("start must be before end")


@dataclass(frozen=True)
class Analysis:
    """The typed outcome of one analysis."""

    symbol: str
    observations: int
    mean_return: float
    volatility: float
    fingerprint: str


def annualized_volatility(prices: pd.Series, *, window: int) -> float:
    """Annualized volatility of the last ``window`` daily returns."""
    returns = prices.pct_change().dropna()
    if len(returns) < window:
        raise MissingDataError(f"need {window} returns, got {len(returns)}")
    return float(returns.rolling(window).std().iloc[-1] * TRADING_DAYS_PER_YEAR**0.5)


def canonical_json(value: object) -> bytes:
    """One byte-for-byte form of a value, so equal results hash equally (Chapter 10)."""
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        default=str,
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def stable_fingerprint(value: object) -> str:
    """SHA-256 of the canonical JSON form of ``value``."""
    return hashlib.sha256(canonical_json(value)).hexdigest()
