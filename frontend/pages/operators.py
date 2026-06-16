import dash
from dash import html

from components.cards import kpi_card, panel
from components.charts import donut_chart
from components.tables import simple_table
from services.api import dashboard

dash.register_page(__name__, path="/operators", name="Operators")

def layout():
    data = dashboard()
    operators = data.get("operations", {}).get("operators", {})
    ranking = [
        {"operator": key, "total": value}
        for key, value in operators.get("by_operator", {}).items()
    ]

    return html.Div(
        [
            html.Div(
                [
                    html.H1("Operators", className="page-title"),
                    html.P("Distribuição de incidentes por operador.", className="page-subtitle"),
                ],
                className="page-header",
            ),
            html.Div(
                [
                    kpi_card("Registos", operators.get("total", 0), "Base total"),
                    kpi_card("Operadores", len(operators.get("by_operator", {})), "Com atividade"),
                    kpi_card("Top", ranking[0]["operator"] if ranking else "-", "Maior volume"),
                    kpi_card("Fonte", "Curated", "Parquet"),
                ],
                className="kpi-grid",
            ),
            html.Div(
                [
                    panel("Distribuição", donut_chart(operators.get("by_operator", {}))),
                    panel("Ranking", simple_table(ranking, ["operator", "total"])),
                ],
                className="panel-grid",
            ),
        ]
    )
