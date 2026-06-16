from pydantic import BaseModel

class Operator(BaseModel):
    id: str | None = None
    name: str
    team: str | None = None
    active: bool = True
