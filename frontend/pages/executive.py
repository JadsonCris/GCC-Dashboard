import dash
from dash import html

from components.cards import kpi_card, panel
from components.charts import bar_chart, donut_chart, sla_gauge
from components.filters import global_filters
from services.api import dashboard

dash.register_page(__name__, path="/", name="Executive")

def layout():
    data = dashboard()
    executive = data.get("executive", {})
    operations = data.get("operations", {})
    monitoring = data.get("monitoring", {})

    return html.Div(
        [
            html.Div(
                [
                    html.Div(
                        [
                            html.H1("Executive", className="page-title"),
                            html.P("Visão consolidada de SLA, incidentes, P1 e operação.", className="page-subtitle"),
                        ]
                    ),
                ],
                className="page-header",
            ),
            global_filters(),
            html.Div(
                [
                    kpi_card("Total Incidents", executive.get("total_incidents", 0), "Volume total"),
                    kpi_card("SLA", f"{executive.get('sla', 0)}%", "Target 98.5%", "success"),
                    kpi_card("P1", executive.get("p1", 0), "Prioridade crítica", "danger"),
                    kpi_card("P2", executive.get("p2", 0), "Prioridade alta", "warning"),
                ],
                className="kpi-grid",
            ),
            html.Div(
                [
                    panel("SLA Global", sla_gauge(monitoring.get("sla", executive.get("sla", 0)))),
                    panel("Incidentes por Prioridade", donut_chart(operations.get("incidents_by_priority", {}))),
                    panel("Tendência Mensal", bar_chart(operations.get("incidents_by_month", []), "month", "total")),
                    panel("Distribuição SLA", donut_chart(monitoring.get("sla_breakdown", {}))),
                ],
                className="panel-grid",
            ),
        ]
    )
