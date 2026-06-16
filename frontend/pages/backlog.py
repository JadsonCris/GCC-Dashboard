import dash
from dash import html

from components.cards import kpi_card, panel
from components.charts import donut_chart
from services.api import backlog_summary

dash.register_page(__name__, path="/backlog", name="Backlog")

def layout():
    data = backlog_summary()

    return html.Div(
        [
            html.Div(
                [
                    html.H1("Backlog", className="page-title"),
                    html.P("Volume de backlog, estado e envelhecimento.", className="page-subtitle"),
                ],
                className="page-header",
            ),
            html.Div(
                [
                    kpi_card("Total", data.get("total", 0), "INC e RITM"),
                    kpi_card("Estados", len(data.get("by_status", {})), "Distribuição"),
                    kpi_card("Aging Médio", data.get("average_aging", 0), "Dias"),
                    kpi_card("Aging Máximo", data.get("max_aging", 0), "Dias"),
                ],
                className="kpi-grid",
            ),
            html.Div(
                [
                    panel("Backlog por Estado", donut_chart(data.get("by_status", {}))),
                    panel("Aging", html.Div("Aging será calculado quando opened_at estiver disponível.", className="empty-state")),
                ],
                className="panel-grid",
            ),
        ]
    )
