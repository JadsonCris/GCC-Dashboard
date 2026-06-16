from fastapi import APIRouter

from app.ingestion.principal import load
from app.transformations.incidents import incidents_by_month, incidents_by_priority

router = APIRouter(prefix="/incidents", tags=["incidents"])

@router.get("/summary")
def summary(force_refresh: bool = False):
    df = load(force_refresh=force_refresh)

    return {
        "total": len(df),
        "by_priority": incidents_by_priority(df),
        "by_month": incidents_by_month(df),
    }
