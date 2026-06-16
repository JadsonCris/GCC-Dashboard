from dash import html

def status_indicator(label: str, ok: bool):
    icon = "bi-check-circle" if ok else "bi-x-circle"
    tone = "success" if ok else "danger"

    return html.Span(
        [
            html.I(className=f"bi {icon}"),
            html.Span(label),
        ],
        className=f"status-pill tone-{tone}",
    )
