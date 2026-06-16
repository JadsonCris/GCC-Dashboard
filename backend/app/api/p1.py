from fastapi import APIRouter

from app.ingestion.principal import load
from app.transformations.p1 import p1_summary

router = APIRouter(prefix="/p1", tags=["p1"])

@router.get("/summary")
def summary(force_refresh: bool = False):
    df = load(force_refresh=force_refresh)
    return p1_summary(df)
