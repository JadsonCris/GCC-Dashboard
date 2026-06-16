import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from app.core.config import settings

LOAD_LOG_PATH = Path(settings.LOAD_LOG_PATH)
LOAD_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

def append_load_metadata(metadata: dict[str, Any]) -> None:
    payload = {
        **metadata,
        "logged_at": datetime.now(timezone.utc).isoformat(),
    }

    with LOAD_LOG_PATH.open("a", encoding="utf-8") as file:
        file.write(json.dumps(payload, default=str))
        file.write("\n")

def load_history(limit: int | None = None) -> list[dict[str, Any]]:
    if not LOAD_LOG_PATH.exists():
        return []

    rows = []
    with LOAD_LOG_PATH.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line:
                rows.append(json.loads(line))

    if limit is None:
        return rows

    return rows[-limit:]

def last_refresh() -> str | None:
    history = load_history(limit=1)
    if not history:
        return None
    return history[0].get("loaded_at") or history[0].get("logged_at")
