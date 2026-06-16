import pandas as pd

from app.transformations.sla import calculate_sla, sla_breakdown

def monitoring_summary(df: pd.DataFrame) -> dict:
    return {
        "sla": calculate_sla(df),
        "sla_breakdown": sla_breakdown(df),
        "total_records": len(df),
    }
