"""The analysis endpoint (Chapter 14). HTTP lives here; returns and volatility do not."""

from fastapi import APIRouter

from ..dependencies import AnalyticsServiceDep
from ..schemas import AnalysisRequest, AnalysisResult

router = APIRouter(prefix="/analysis", tags=["analysis"])


@router.post("")
def analyze(body: AnalysisRequest, service: AnalyticsServiceDep) -> AnalysisResult:
    """Analyze one symbol over a time range.

    A plain `def`: the work is CPU-bound pandas code, so FastAPI runs it in a worker thread
    instead of blocking the event loop. Missing prices become a 404 through the error handlers.
    """
    return AnalysisResult.from_domain(service.analyze(body.to_domain()))
