import pandas as pd

from app.transformations.backlog import backlog_summary

def summarize_backlog(df: pd.DataFrame) -> dict:
    return backlog_summary(df)
