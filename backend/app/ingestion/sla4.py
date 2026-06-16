from app.datasets import DATASETS
from app.ingestion.common import load_dataset

def load(force_refresh: bool = False):
    return load_dataset(
        DATASETS["sla4"]["url"],
        "sla4",
        force_refresh=force_refresh,
        dataset_config=DATASETS["sla4"],
    )
