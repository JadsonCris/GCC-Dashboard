from pydantic import BaseModel

class SlaSummary(BaseModel):
    sla: float
    breakdown: dict[str, int | float]
