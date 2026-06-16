import dash
from dash import html

from components.cards import kpi_card, panel
from components.tables import simple_table
from services.api import p1_summary

dash.register_page(__name__, path="/p1", name="P1")

def layout():
    data = p1_summary()

    return html.Div(
        [
            html.Div(
                [
                    html.H1("P1", className="page-title"),
                    html.P("Visão dos incidentes críticos e despromovidos.", className="page-subtitle"),
                ],
                className="page-header",
            ),
            html.Div(
                [
                    kpi_card("P1 Total", data.get("total", 0), "Prioridade crítica", "danger"),
                    kpi_card("Ativos", data.get("active", 0), "Em tratamento"),
                    kpi_card("Encerrados", data.get("closed", 0), "Resolvidos"),
                    kpi_card("Despromovidos", data.get("demoted", 0), "Controle P1"),
                ],
                className="kpi-grid",
            ),
            html.Div(
                [
                    panel("Timeline", html.Div("Timeline será populada com dados P1 detalhados.", className="empty-state")),
                    panel("Registos", simple_table(data.get("records", []))),
                ],
                className="panel-grid",
            ),
        ]
    )
