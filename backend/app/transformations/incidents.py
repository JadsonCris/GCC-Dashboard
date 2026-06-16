import pandas as pd

def prepare_incidents(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    df = df.copy()

    if "opened_at" in df.columns:
        df["opened_at"] = pd.to_datetime(
            df["opened_at"],
            errors="coerce",
        )
        df["month"] = (
            df["opened_at"]
            .dt.to_period("M")
            .astype(str)
        )

    return df

def incidents_by_priority(df: pd.DataFrame) -> dict:
    if df.empty or "priority" not in df.columns:
        return {}

    return (
        df["priority"]
        .fillna("unknown")
        .astype(str)
        .value_counts()
        .to_dict()
    )

def incidents_by_month(df: pd.DataFrame) -> list[dict]:
    df = prepare_incidents(df)

    if df.empty or "month" not in df.columns:
        return []

    result = (
        df.groupby("month")
        .size()
        .reset_index(name="total")
        .sort_values("month")
    )

    return result.to_dict(orient="records")
