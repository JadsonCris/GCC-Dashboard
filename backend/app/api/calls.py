from fastapi import APIRouter

from app.analytics.calls import calls_summary
from app.ingestion.calls import load

router = APIRouter(prefix="/calls", tags=["calls"])

@router.get("/summary")
def summary(force_refresh: bool = False):
    df = load(force_refresh=force_refresh)
    return calls_summary(df)
