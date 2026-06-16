import pandas as pd

def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
        .str.replace("-", "_", regex=False)
    )

    return df

def clean_columns(df: pd.DataFrame) -> pd.DataFrame:
    return normalize_columns(df)
