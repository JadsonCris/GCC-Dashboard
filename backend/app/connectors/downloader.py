from datetime import datetime, timezone
from time import perf_counter

import pandas as pd

from app.connectors.servicenow import ServiceNowConnector
from app.connectors.sharepoint import SharePointConnector
from app.core.logger import get_logger
from app.quality.anomalies import anomalies_report
from app.quality.validation import validate
from app.storage.metadata import append_load_metadata
from app.storage.parquet import read_parquet, save_curated, save_raw
from app.transformations.normalize import normalize_columns

logger = get_logger()

CONNECTORS = {
    "servicenow": ServiceNowConnector,
    "sharepoint": SharePointConnector,
}

def merge_incremental(
    existing: pd.DataFrame,
    incoming: pd.DataFrame,
    key: str | None,
) -> pd.DataFrame:
    if existing.empty or incoming.empty or not key:
        return incoming

    if key not in existing.columns or key not in incoming.columns:
        return incoming

    return (
        pd.concat([existing, incoming], ignore_index=True)
        .drop_duplicates(subset=[key], keep="last")
        .reset_index(drop=True)
    )

def process_dataset(name: str, data: dict) -> pd.DataFrame:
    started = perf_counter()
    source = data.get("source", "servicenow")
    url = data.get("url", "")
    incremental_key = data.get("incremental_key")
    connector_class = CONNECTORS.get(source, ServiceNowConnector)

    try:
        connector = connector_class(url)
        raw_df = connector.fetch()
        save_raw(raw_df, name)

        curated_df = normalize_columns(raw_df.copy())
        existing_df = read_parquet(name)
        curated_df = merge_incremental(existing_df, curated_df, incremental_key)
        save_curated(curated_df, name)

        quality = validate(curated_df)
        anomalies = anomalies_report(curated_df, key=incremental_key)
        duration = round(perf_counter() - started, 3)

        append_load_metadata(
            {
                "dataset": name,
                "source": source,
                "rows": len(curated_df),
                "columns": len(curated_df.columns),
                "loaded_at": datetime.now(timezone.utc).isoformat(),
                "duration": duration,
                "status": "success",
                "quality": quality,
                "anomalies": anomalies,
            }
        )

        return curated_df

    except Exception as exc:
        duration = round(perf_counter() - started, 3)
        logger.warning(f"Failed to process dataset {name}: {exc}")
        append_load_metadata(
            {
                "dataset": name,
                "source": source,
                "rows": 0,
                "columns": 0,
                "loaded_at": datetime.now(timezone.utc).isoformat(),
                "duration": duration,
                "status": "error",
                "error": str(exc),
            }
        )
        return read_parquet(name)
