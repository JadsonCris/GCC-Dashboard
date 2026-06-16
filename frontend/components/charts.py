import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import dcc

from components.cards import empty_state

TEMPLATE = "plotly_white"

def sla_gauge(value: float):
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value or 0,
            number={"suffix": "%"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#e30613"},
                "steps": [
                    {"range": [0, 95], "color": "#fee2e2"},
                    {"range": [95, 98.5], "color": "#fef3c7"},
                    {"range": [98.5, 100], "color": "#dcfce7"},
                ],
            },
        )
    )
    fig.update_layout(template=TEMPLATE, margin={"l": 20, "r": 20, "t": 20, "b": 20})
    return dcc.Graph(figure=fig, config={"displayModeBar": False})

def bar_chart(records, x: str, y: str, title: str | None = None):
    if not records:
        return empty_state()

    df = pd.DataFrame(records)
    if df.empty or x not in df.columns or y not in df.columns:
        return empty_state()

    fig = px.bar(df, x=x, y=y, title=title, template=TEMPLATE, color_discrete_sequence=["#e30613"])
    fig.update_layout(margin={"l": 20, "r": 20, "t": 36, "b": 20})
    return dcc.Graph(figure=fig, config={"displayModeBar": False})

def donut_chart(mapping: dict, title: str | None = None):
    if not mapping:
        return empty_state()

    df = pd.DataFrame(
        [{"label": key, "value": value} for key, value in mapping.items()]
    )
    fig = px.pie(
        df,
        names="label",
        values="value",
        hole=0.58,
        title=title,
        template=TEMPLATE,
        color_discrete_sequence=["#e30613", "#2563eb", "#16a34a", "#f59e0b", "#64748b"],
    )
    fig.update_layout(margin={"l": 20, "r": 20, "t": 36, "b": 20})
    return dcc.Graph(figure=fig, config={"displayModeBar": False})
