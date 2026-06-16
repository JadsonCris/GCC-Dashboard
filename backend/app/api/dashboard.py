from fastapi import APIRouter

from app.analytics.executive import executive_summary
from app.analytics.monitoring import monitoring_summary
from app.analytics.operations import operations_summary
from app.core.cache import cache_get, cache_set
from app.ingestion.principal import load

router = APIRouter(tags=["dashboard"])

@router.get("/dashboard")
def dashboard(force_refresh: bool = False):
    cache_key = "dashboard:summary"

    if not force_refresh:
        cached = cache_get(cache_key)
        if cached is not None:
            return cached

    df = load(force_refresh=force_refresh)
    payload = {
        "executive": executive_summary(df),
        "operations": operations_summary(df),
        "monitoring": monitoring_summary(df),
    }

    cache_set(cache_key, payload)
    return payload
