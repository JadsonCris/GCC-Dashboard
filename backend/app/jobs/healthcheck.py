from app.core.cache import cache_health
from app.datasets import DATASETS, enabled_datasets
from app.storage.metadata import last_refresh, load_history
from app.storage.parquet import list_curated_datasets

def health_report() -> dict:
    history = load_history(limit=1)
    last_status = history[0].get("status") if history else None

    return {
        "status": "UP",
        "redis": cache_health(),
        "datasets": len(DATASETS),
        "enabled_datasets": len(enabled_datasets()),
        "curated_datasets": len(list_curated_datasets()),
        "last_refresh": last_refresh(),
        "last_status": last_status,
    }
