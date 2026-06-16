from dash import Dash, html, page_container
import dash_bootstrap_components as dbc

from components.sidebar import sidebar
from components.navbar import navbar

external_stylesheets = [
    dbc.themes.BOOTSTRAP,
    "https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css",
]

app = Dash(
    __name__,
    use_pages=True,
    suppress_callback_exceptions=True,
    external_stylesheets=external_stylesheets,
    title="GCC Command Center",
)

server = app.server

app.layout = html.Div(
    [
        sidebar(),
        html.Main(
            [
                navbar(),
                html.Div(page_container, className="page-shell"),
            ],
            className="content-shell",
        ),
    ],
    className="app-shell",
)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8050, debug=False)
