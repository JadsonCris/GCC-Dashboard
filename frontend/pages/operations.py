import dash
from dash import html

from components.cards import kpi_card, panel
from components.charts import bar_chart, donut_chart
from components.tables import simple_table
from services.api import dashboard

dash.register_page(__name__, path="/operations", name="Operations")

def layout():
    data = dashboard()
    operations = data.get("operations", {})
    operator_data = operations.get("operators", {})
    ranking = [
        {"operator": key, "total": value}
        for key, value in operator_data.get("by_operator", {}).items()
    ]

    return html.Div(
        [
            html.Div(
                [
                    html.H1("Operations", className="page-title"),
                    html.P("Operação por prioridade, calendário e operador.", className="page-subtitle"),
                ],
                className="page-header",
            ),
            html.Div(
                [
                    kpi_card("Registos", operator_data.get("total", 0), "Base operacional"),
                    kpi_card("Operadores", len(operator_data.get("by_operator", {})), "Operadores ativos"),
                    kpi_card("Prioridades", len(operations.get("incidents_by_priority", {})), "Classes ativas"),
                    kpi_card("Meses", len(operations.get("incidents_by_month", [])), "Histórico"),
                ],
                className="kpi-grid",
            ),
            html.Div(
                [
                    panel("Incidentes por Prioridade", donut_chart(operations.get("incidents_by_priority", {}))),
                    panel("Incidentes por Mês", bar_chart(operations.get("incidents_by_month", []), "month", "total")),
                    panel("Ranking de Operadores", simple_table(ranking, ["operator", "total"])),
                    panel("Operadores", donut_chart(operator_data.get("by_operator", {}))),
                ],
                className="panel-grid",
            ),
        ]
    )
