import pandas as pd

def validate(df: pd.DataFrame) -> dict:
    return {
        "rows": int(len(df)),
        "columns": int(len(df.columns)),
        "nulls": int(df.isnull().sum().sum()) if not df.empty else 0,
        "empty": bool(df.empty),
    }
