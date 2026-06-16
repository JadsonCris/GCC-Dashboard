import dash
from dash import html

from components.cards import kpi_card, panel
from components.charts import donut_chart
from services.api import calls_summary

dash.register_page(__name__, path="/calls", name="Calls")

def layout():
    data = calls_summary()

    return html.Div(
        [
            html.Div(
                [
                    html.H1("Calls", className="page-title"),
                    html.P("Acompanhamento de calls e distribuição por estado.", className="page-subtitle"),
                ],
                className="page-header",
            ),
            html.Div(
                [
                    kpi_card("Total Calls", data.get("total_calls", 0), "Registos"),
                    kpi_card("Tempo Total", data.get("total_minutes", 0), "Minutos"),
                    kpi_card("Tempo Médio", data.get("average_minutes", 0), "Minutos"),
                    kpi_card("Estados", len(data.get("by_status", {})), "Distribuição"),
                ],
                className="kpi-grid",
            ),
            html.Div(
                [
                    panel("Calls por Estado", donut_chart(data.get("by_status", {}))),
                    panel("Distribuição", html.Div("Distribuição temporal será ativada com campos de data.", className="empty-state")),
                ],
                className="panel-grid",
            ),
        ]
    )
