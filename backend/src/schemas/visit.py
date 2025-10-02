from pydantic import BaseModel, ConfigDict
from datetime import date


class VisitAdd(BaseModel):
    counter: int
    date: date


class Visit(VisitAdd):
    id: int

    model_config = ConfigDict(from_attributes=True)
