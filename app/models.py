from typing import List, Optional

from pydantic import BaseModel


class ClassItem(BaseModel):
    time: str
    course: str
    room: str


class RoutineResponse(BaseModel):
    day: str
    message: Optional[str] = None  # only set on no-class days
    classes: List[ClassItem]


class HealthResponse(BaseModel):
    status: str
