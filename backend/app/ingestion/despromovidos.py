from app.datasets import DATASETS
from app.ingestion.common import load_dataset

def load(force_refresh: bool = False):
    return load_dataset(
        DATASETS["despromovidos"]["url"],
        "despromovidos",
        force_refresh=force_refresh,
        dataset_config=DATASETS["despromovidos"],
    )
