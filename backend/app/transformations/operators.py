import pandas as pd

def operators_summary(df: pd.DataFrame) -> dict:
    if df.empty:
        return {
            "total": 0,
            "by_operator": {},
        }

    operator_column = next(
        (
            column
            for column in ["operator", "assigned_to", "owner"]
            if column in df.columns
        ),
        None,
    )

    if operator_column is None:
        return {
            "total": len(df),
            "by_operator": {},
        }

    return {
        "total": len(df),
        "by_operator": (
            df[operator_column]
            .fillna("unknown")
            .astype(str)
            .value_counts()
            .to_dict()
        ),
    }
