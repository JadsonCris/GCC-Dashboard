from pathlib import Path

import pandas as pd

from app.core.config import settings

DATA_PATH = Path(settings.DATA_PATH)
RAW_DATA_PATH = Path(settings.RAW_DATA_PATH)
DATA_PATH.mkdir(parents=True, exist_ok=True)
RAW_DATA_PATH.mkdir(parents=True, exist_ok=True)

def _file_path(name: str, base_path: Path = DATA_PATH) -> Path:
    filename = name if name.endswith(".parquet") else f"{name}.parquet"
    return base_path / filename

def parquet_exists(name: str) -> bool:
    return _file_path(name).exists()

def read_parquet(name: str) -> pd.DataFrame:
    path = _file_path(name)
    if not path.exists():
        return pd.DataFrame()
    return pd.read_parquet(path)

def write_parquet(df: pd.DataFrame, name: str) -> Path:
    path = _file_path(name)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(path, index=False)
    return path

def save_raw(df: pd.DataFrame, name: str) -> Path:
    path = _file_path(name, RAW_DATA_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(path, index=False)
    return path

def save_curated(df: pd.DataFrame, name: str) -> Path:
    return write_parquet(df, name)

def list_curated_datasets() -> list[str]:
    return sorted(path.stem for path in DATA_PATH.glob("*.parquet"))
