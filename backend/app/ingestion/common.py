import pandas as pd

from app.connectors.downloader import process_dataset
from app.storage.parquet import parquet_exists, read_parquet

def load_dataset(
    source: str,
    dataset_name: str,
    force_refresh: bool = False,
    dataset_config: dict | None = None,
) -> pd.DataFrame:
    if not force_refresh and parquet_exists(dataset_name):
        return read_parquet(dataset_name)

    config = dataset_config or {
        "source": "servicenow",
        "url": source,
        "incremental_key": "number",
    }

    return process_dataset(dataset_name, config)
