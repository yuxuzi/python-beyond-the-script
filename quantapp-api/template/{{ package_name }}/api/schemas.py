"""Request and response bodies; they are separate from the domain model on purpose."""

from datetime import datetime
from typing import Self

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, model_validator

from ..domain.analysis import Analysis, AnalysisQuery
from ..domain.examples import Example


class ExampleCreate(BaseModel):
    """Request body for creating an example."""

    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=500)
    tags: list[str] = Field(default_factory=list, max_length=20)


class ExampleUpdate(BaseModel):
    """Request body for a partial update; omitted fields stay unchanged."""

    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, min_length=1, max_length=500)
    is_active: bool | None = None
    tags: list[str] | None = Field(default=None, max_length=20)


class ExampleRead(BaseModel):
    """Response body for an example."""

    id: int
    name: str
    description: str
    is_active: bool
    tags: list[str]
    created_at: datetime
    updated_at: datetime | None

    @classmethod
    def from_domain(cls, example: Example) -> Self:
        """Convert a domain entity into its public representation."""
        return cls(
            id=example.id,
            name=example.name,
            description=example.description,
            is_active=example.is_active,
            tags=list(example.tags),
            created_at=example.created_at,
            updated_at=example.updated_at,
        )


class AnalysisRequest(BaseModel):
    """Request body for one analysis; `AwareDatetime` refuses times without an offset."""

    model_config = ConfigDict(extra="forbid")

    symbol: str = Field(min_length=1, max_length=10, pattern=r"^[A-Z.]+$")
    window: int = Field(default=20, ge=2, le=252)
    start: AwareDatetime
    end: AwareDatetime

    @model_validator(mode="after")
    def check_range(self) -> Self:
        """Refuse an empty or reversed range."""
        if self.start >= self.end:
            raise ValueError("start must be before end")
        return self

    def to_domain(self) -> AnalysisQuery:
        """Convert the validated body into the use case's input."""
        return AnalysisQuery(symbol=self.symbol, window=self.window, start=self.start, end=self.end)


class AnalysisResult(BaseModel):
    """Response body for one analysis."""

    symbol: str
    observations: int
    mean_return: float
    volatility: float
    fingerprint: str

    @classmethod
    def from_domain(cls, analysis: Analysis) -> Self:
        """Convert the use case's result into its public representation."""
        return cls(
            symbol=analysis.symbol,
            observations=analysis.observations,
            mean_return=analysis.mean_return,
            volatility=analysis.volatility,
            fingerprint=analysis.fingerprint,
        )
