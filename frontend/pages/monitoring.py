import dash
from dash import html

from components.cards import kpi_card, panel
from components.charts import donut_chart, sla_gauge
from components.indicators import status_indicator
from services.api import dashboard, health

dash.register_page(__name__, path="/monitoring", name="Monitoring")

def layout():
    health_data = health()
    data = dashboard()
    monitoring = data.get("monitoring", {})

    return html.Div(
        [
            html.Div(
                [
                    html.H1("Monitoring", className="page-title"),
                    html.P("Estado da API, Redis, datasets e qualidade da carga.", className="page-subtitle"),
                ],
                className="page-header",
            ),
            html.Div(
                [
                    kpi_card("Datasets", health_data.get("datasets", 0), "Registry"),
                    kpi_card("Ativos", health_data.get("enabled_datasets", 0), "Com URL"),
                    kpi_card("Curated", health_data.get("curated_datasets", 0), "Parquet"),
                    kpi_card("Registos", monitoring.get("total_records", 0), "Principal"),
                ],
                className="kpi-grid",
            ),
            html.Div(
                [
                    panel(
                        "Saúde",
                        html.Div(
                            [
                                status_indicator("API", health_data.get("status") == "UP"),
                                status_indicator("Redis", bool(health_data.get("redis"))),
                            ]
                        ),
                    ),
                    panel("SLA", sla_gauge(monitoring.get("sla", 0))),
                    panel("SLA Breakdown", donut_chart(monitoring.get("sla_breakdown", {}))),
                    panel("Último Refresh", html.Div(health_data.get("last_refresh") or "Sem histórico", className="empty-state")),
                ],
                className="panel-grid",
            ),
        ]
    )
