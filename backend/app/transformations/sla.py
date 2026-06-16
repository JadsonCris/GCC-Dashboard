import pandas as pd

def calculate_sla(df: pd.DataFrame) -> float:
    if df.empty or "sla_result" not in df.columns:
        return 0

    total = len(df)
    ok = len(df[df["sla_result"].astype(str).str.upper() == "OK"])

    if total == 0:
        return 0

    return round(ok / total * 100, 2)

def sla_breakdown(df: pd.DataFrame) -> dict:
    if df.empty or "sla_result" not in df.columns:
        return {}

    return (
        df["sla_result"]
        .fillna("unknown")
        .astype(str)
        .value_counts()
        .to_dict()
    )
