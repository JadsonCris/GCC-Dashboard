from app.datasets import DATASETS
from app.ingestion.common import load_dataset

def load(force_refresh: bool = False):
    return load_dataset(
        DATASETS["calls_acomp"]["url"],
        "calls_acomp",
        force_refresh=force_refresh,
        dataset_config=DATASETS["calls_acomp"],
    )
