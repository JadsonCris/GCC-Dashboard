from fastapi import APIRouter

from app.analytics.backlog import summarize_backlog
from app.ingestion.backlog import load

router = APIRouter(prefix="/backlog", tags=["backlog"])

@router.get("/summary")
def summary(force_refresh: bool = False):
    df = load(force_refresh=force_refresh)
    return summarize_backlog(df)
