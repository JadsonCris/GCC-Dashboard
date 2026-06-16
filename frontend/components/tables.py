from dash import html

from components.cards import empty_state

def simple_table(records: list[dict], columns: list[str] | None = None):
    if not records:
        return empty_state()

    selected_columns = columns or list(records[0].keys())

    return html.Table(
        [
            html.Thead(
                html.Tr([html.Th(column.replace("_", " ").title()) for column in selected_columns])
            ),
            html.Tbody(
                [
                    html.Tr([html.Td(row.get(column, "")) for column in selected_columns])
                    for row in records[:20]
                ]
            ),
        ],
        className="data-table",
    )
