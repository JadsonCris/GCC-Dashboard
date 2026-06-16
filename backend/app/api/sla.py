from fastapi import APIRouter

from app.ingestion.principal import load
from app.transformations.sla import calculate_sla, sla_breakdown

router = APIRouter(prefix="/sla", tags=["sla"])

@router.get("/summary")
def summary(force_refresh: bool = False):
    df = load(force_refresh=force_refresh)

    return {
        "sla": calculate_sla(df),
        "breakdown": sla_breakdown(df),
    }
