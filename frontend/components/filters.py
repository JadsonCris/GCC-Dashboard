from dash import dcc, html

def global_filters():
    return html.Div(
        [
            dcc.Dropdown(
                id="filter-geo",
                placeholder="Geografia",
                options=[],
            ),
            dcc.Dropdown(
                id="filter-priority",
                placeholder="Prioridade",
                options=[
                    {"label": "P1", "value": "P1"},
                    {"label": "P2", "value": "P2"},
                    {"label": "P3", "value": "P3"},
                    {"label": "P4", "value": "P4"},
                ],
            ),
            dcc.Dropdown(
                id="filter-source",
                placeholder="Ferramenta",
                options=[],
            ),
            dcc.DatePickerRange(id="filter-date"),
        ],
        className="filter-bar",
    )
