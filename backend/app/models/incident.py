from datetime import datetime

from pydantic import BaseModel

class Incident(BaseModel):
    id: str | None = None
    priority: str | None = None
    status: str | None = None
    opened_at: datetime | None = None
    closed_at: datetime | None = None
    operator: str | None = None
    sla_result: str | None = None
