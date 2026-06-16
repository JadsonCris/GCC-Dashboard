import pandas as pd

from app.transformations.sla import calculate_sla

def executive_summary(df: pd.DataFrame) -> dict:
    priority = (
        df["priority"].astype(str).str.upper()
        if "priority" in df.columns
        else None
    )

    return {
        "total_incidents": len(df),
        "sla": calculate_sla(df),
        "p1": int((priority == "P1").sum()) if priority is not None else 0,
        "p2": int((priority == "P2").sum()) if priority is not None else 0,
    }
