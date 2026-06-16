import pandas as pd

from app.datasets import DATASETS
from app.ingestion.common import load_dataset

def load(force_refresh: bool = False) -> pd.DataFrame:
    return load_dataset(
        DATASETS["principal"]["url"],
        "principal",
        force_refresh=force_refresh,
        dataset_config=DATASETS["principal"],
    )
