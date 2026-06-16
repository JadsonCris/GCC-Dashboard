from app.connectors.downloader import process_dataset
from app.datasets import DATASETS, enabled_datasets

def refresh_all(include_disabled: bool = False) -> dict:
    datasets = DATASETS if include_disabled else enabled_datasets()
    results = {}

    for name, data in datasets.items():
        df = process_dataset(name, data)
        results[name] = {
            "rows": len(df),
            "columns": len(df.columns),
            "status": "ok" if not df.empty else "empty",
        }

    return results
