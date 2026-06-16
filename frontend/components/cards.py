from dash import html

def kpi_card(title: str, value, delta: str | None = None, tone: str = "neutral"):
    return html.Div(
        [
            html.Div(title, className="kpi-label"),
            html.Div(value, className=f"kpi-value tone-{tone}"),
            html.Div(delta or "Target operacional", className="kpi-delta"),
        ],
        className="kpi-card",
    )

def panel(title: str, content):
    return html.Section(
        [
            html.H2(title, className="panel-title"),
            content,
        ],
        className="panel",
    )

def empty_state(message: str = "Sem dados disponíveis"):
    return html.Div(message, className="empty-state")
