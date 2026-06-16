import pandas as pd

def duplicated_records(df: pd.DataFrame, subset: list[str] | None = None) -> int:
    if df.empty:
        return 0

    available_subset = [
        column
        for column in (subset or ["number"])
        if column in df.columns
    ]

    if not available_subset:
        return 0

    return int(df[df.duplicated(subset=available_subset)].shape[0])

def anomalies_report(df: pd.DataFrame, key: str | None = "number") -> dict:
    subset = [key] if key else None

    return {
        "duplicates": duplicated_records(df, subset=subset),
    }
