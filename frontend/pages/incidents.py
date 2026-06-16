import dash
from dash import html

from components.cards import kpi_card, panel
from components.charts import bar_chart, donut_chart
from services.api import incidents_summary

dash.register_page(__name__, path="/incidents", name="Incidents")

def layout():
    data = incidents_summary()

    return html.Div(
        [
            html.Div(
                [
                    html.H1("Incidents", className="page-title"),
                    html.P("Acompanhamento de incidentes por prioridade e mês.", className="page-subtitle"),
                ],
                className="page-header",
            ),
            html.Div(
                [
                    kpi_card("Total", data.get("total", 0), "Incidentes carregados"),
                    kpi_card("Prioridades", len(data.get("by_priority", {})), "Distribuição"),
                    kpi_card("Meses", len(data.get("by_month", [])), "Série temporal"),
                    kpi_card("Fonte", "ServiceNow", "Curated Parquet"),
                ],
                className="kpi-grid",
            ),
            html.Div(
                [
                    panel("Por Prioridade", donut_chart(data.get("by_priority", {}))),
                    panel("Por Mês", bar_chart(data.get("by_month", []), "month", "total")),
                ],
                className="panel-grid",
            ),
        ]
    )
