import pandas as pd

def calls_summary(df: pd.DataFrame) -> dict:
    if df.empty:
        return {
            "total_calls": 0,
            "by_status": {},
        }

    by_status = {}
    if "status" in df.columns:
        by_status = (
            df["status"]
            .fillna("unknown")
            .astype(str)
            .value_counts()
            .to_dict()
        )

    return {
        "total_calls": len(df),
        "by_status": by_status,
    }
