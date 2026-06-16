import dash_bootstrap_components as dbc
from dash import html

NAV_ITEMS = [
    ("Executive", "/", "bi-speedometer2"),
    ("Operations", "/operations", "bi-activity"),
    ("Incidents", "/incidents", "bi-exclamation-square"),
    ("P1", "/p1", "bi-lightning-charge"),
    ("Backlog", "/backlog", "bi-inboxes"),
    ("Calls", "/calls", "bi-telephone"),
    ("Operators", "/operators", "bi-people"),
    ("Monitoring", "/monitoring", "bi-heart-pulse"),
]

def sidebar():
    return html.Aside(
        [
            html.Div(
                [
                    html.Div("G", className="brand-mark"),
                    html.Div("GCC Command Center"),
                ],
                className="brand",
            ),
            dbc.Nav(
                [
                    dbc.NavLink(
                        [
                            html.I(className=icon),
                            html.Span(label),
                        ],
                        href=href,
                        active="exact",
                    )
                    for label, href, icon in NAV_ITEMS
                ],
                vertical=True,
                pills=True,
            ),
        ],
        className="sidebar",
    )
