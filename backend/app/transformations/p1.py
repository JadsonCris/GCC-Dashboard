import pandas as pd

def filter_p1(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty or "priority" not in df.columns:
        return pd.DataFrame()

    return df[df["priority"].astype(str).str.upper() == "P1"].copy()

def p1_summary(df: pd.DataFrame) -> dict:
    p1_df = filter_p1(df)

    return {
        "total": len(p1_df),
    }
