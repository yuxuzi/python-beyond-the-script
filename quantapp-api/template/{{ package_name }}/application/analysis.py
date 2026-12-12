"""The analysis use case: load prices, calculate, fingerprint (Chapter 13's AnalyticsService)."""

from dataclasses import dataclass

from ..domain.analysis import Analysis, AnalysisQuery, annualized_volatility, stable_fingerprint
from ..domain.ports import PriceRepository


@dataclass(frozen=True)
class AnalyticsService:
    """One stable use case that every adapter (HTTP, CLI, notebook) calls the same way."""

    repository: PriceRepository

    def analyze(self, query: AnalysisQuery) -> Analysis:
        """Analyze one symbol over the query's time range."""
        prices = self.repository.load_prices(query.symbol, query.start, query.end)
        returns = prices.pct_change().dropna()
        observations = len(returns)
        mean_return = float(returns.mean())
        volatility = annualized_volatility(prices, window=query.window)
        payload = {
            "symbol": query.symbol,
            "observations": observations,
            "mean_return": mean_return,
            "volatility": volatility,
        }
        return Analysis(
            symbol=query.symbol,
            observations=observations,
            mean_return=mean_return,
            volatility=volatility,
            fingerprint=stable_fingerprint(payload),
        )
