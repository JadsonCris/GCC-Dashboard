from app.core.config import settings

DATASETS = {
    "principal": {
        "source": "servicenow",
        "url": settings.PRINCIPAL_URL,
        "incremental_key": "number",
    },
    "sla3_incs": {
        "source": "servicenow",
        "url": settings.SLA3_URL,
        "incremental_key": "number",
    },
    "sla4": {
        "source": "servicenow",
        "url": settings.SLA4_URL,
        "incremental_key": "number",
    },
    "users": {
        "source": "servicenow",
        "url": settings.USERS_URL,
        "incremental_key": None,
    },
    "ok": {
        "source": "servicenow",
        "url": settings.OK_URL,
        "incremental_key": "number",
    },
    "sla3_groups": {
        "source": "servicenow",
        "url": settings.SLA3_GROUPS_URL,
        "incremental_key": None,
    },
    "auditkeys": {
        "source": "servicenow",
        "url": settings.AUDITKEYS_URL,
        "incremental_key": "number",
    },
    "despromovidos": {
        "source": "servicenow",
        "url": settings.DESPROMOVIDOS_URL,
        "incremental_key": "number",
    },
    "backlog_inc": {
        "source": "servicenow",
        "url": settings.BACKLOG_INC_URL or settings.BACKLOG_URL,
        "incremental_key": "number",
    },
    "backlog_ritm": {
        "source": "servicenow",
        "url": settings.BACKLOG_RITM_URL,
        "incremental_key": "number",
    },
    "calls_acomp": {
        "source": "sharepoint",
        "url": settings.CALLS_URL,
        "incremental_key": None,
    },
}

def enabled_datasets() -> dict:
    return {
        name: data
        for name, data in DATASETS.items()
        if data.get("url")
    }
