"""Domain values and the request and result models (Chapters 2 and 13)."""

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Self

from pydantic import AwareDatetime, BaseModel, Field, model_validator


class Side(Enum):
    BUY = "BUY"
    SELL = "SELL"


@dataclass(frozen=True, slots=True)
class Trade:
    symbol: str
    side: Side
    price: float
    quantity: int
    executed_at: datetime


class AnalysisRequest(BaseModel):
    """The validated inputs to one analysis."""

    symbol: str = Field(min_length=1, max_length=10, pattern=r"^[A-Z.]+$")
    window: int = Field(default=20, ge=2, le=252)
    start: AwareDatetime
    end: AwareDatetime

    @model_validator(mode="after")
    def check_range(self) -> Self:
        if self.start >= self.end:
            raise ValueError("start must be before end")
        return self


class AnalysisResult(BaseModel):
    """The typed outcome of one analysis."""

    symbol: str
    observations: int
    mean_return: float
    volatility: float
    fingerprint: str
