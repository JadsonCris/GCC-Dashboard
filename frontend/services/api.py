import os
from typing import Any

import requests

BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000/api")
TIMEOUT = int(os.getenv("API_TIMEOUT", "10"))

def get_json(path: str, default: Any) -> Any:
    url = f"{BASE_URL}{path}"

    try:
        response = requests.get(url, timeout=TIMEOUT)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        return default

def dashboard() -> dict:
    return get_json("/dashboard", {})

def health() -> dict:
    return get_json("/health", {})

def incidents_summary() -> dict:
    return get_json("/incidents/summary", {})

def sla_summary() -> dict:
    return get_json("/sla/summary", {})

def p1_summary() -> dict:
    return get_json("/p1/summary", {})

def backlog_summary() -> dict:
    return get_json("/backlog/summary", {})

def calls_summary() -> dict:
    return get_json("/calls/summary", {})
