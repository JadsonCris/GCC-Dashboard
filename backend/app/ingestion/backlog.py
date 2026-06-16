from app.datasets import DATASETS
from app.ingestion.common import load_dataset

def load(force_refresh: bool = False, dataset_name: str = "backlog_inc"):
    return load_dataset(
        DATASETS[dataset_name]["url"],
        dataset_name,
        force_refresh=force_refresh,
        dataset_config=DATASETS[dataset_name],
    )
