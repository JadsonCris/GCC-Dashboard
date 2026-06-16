from dash import html

from services.api import health

def navbar():
    data = health()
    status = data.get("status", "OFFLINE")
    redis = "Redis online" if data.get("redis") else "Redis offline"
    last_refresh = data.get("last_refresh") or "Sem refresh"

    return html.Header(
        [
            html.Div(
                [
                    html.H1("Claranet GCC Service Dashboard"),
                    html.Div("ServiceNow, SharePoint, Parquet e FastAPI"),
                ]
            ),
            html.Div(
                [
                    html.Span(status, className="status-pill"),
                    html.Span(redis, className="status-pill"),
                    html.Span(last_refresh, className="status-pill"),
                ]
            ),
        ],
        className="topbar",
    )
