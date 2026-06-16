import pandas as pd

from app.transformations.incidents import incidents_by_month, incidents_by_priority
from app.transformations.operators import operators_summary

def operations_summary(df: pd.DataFrame) -> dict:
    return {
        "incidents_by_priority": incidents_by_priority(df),
        "incidents_by_month": incidents_by_month(df),
        "operators": operators_summary(df),
    }
