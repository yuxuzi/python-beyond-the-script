"""The service container: every adapter is built here, from settings, once per application."""

from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from functools import partial

from ..domain.ports import PriceRepository, UnitOfWork
from ..infrastructure.memory import InMemoryExampleStore, InMemoryUnitOfWork
from ..infrastructure.prices import FilePriceRepository, InMemoryPriceRepository
from .settings import Settings

ReadinessCheck = Callable[[], Awaitable[None]]
Shutdown = Callable[[], Awaitable[None]]


@dataclass
class Container:
    """Adapters behind the application's ports; tests build one with fakes instead."""

    settings: Settings
    unit_of_work: Callable[[], UnitOfWork]
    prices: PriceRepository = field(default_factory=lambda: InMemoryPriceRepository({}))
    readiness_checks: dict[str, ReadinessCheck] = field(default_factory=dict)
    shutdown: list[Shutdown] = field(default_factory=list)


def build_container(settings: Settings) -> Container:
    """Create the production adapters; nothing here connects to a service yet."""
    store = InMemoryExampleStore()
    readiness_checks: dict[str, ReadinessCheck] = {}
    shutdown: list[Shutdown] = []
    return Container(
        settings=settings,
        unit_of_work=partial(InMemoryUnitOfWork, store),
        prices=FilePriceRepository(settings.DATA_DIR),
        readiness_checks=readiness_checks,
        shutdown=shutdown,
    )
