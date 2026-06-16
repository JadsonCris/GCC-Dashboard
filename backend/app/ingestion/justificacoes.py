from app.ingestion.common import load_dataset

def load(force_refresh: bool = False):
    return load_dataset(
        "",
        "justificacoes",
        force_refresh=force_refresh,
    )
