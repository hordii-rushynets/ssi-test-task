from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class TimeEntryBase(BaseModel):
    project_name: str
    description: Optional[str] = None
    hours: float = Field(gt=0, description="Hours must be a positive number")


class TimeEntryCreate(TimeEntryBase):
    pass


class TimeEntryUpdate(BaseModel):
    project_name: Optional[str] = None
    description: Optional[str] = None
    hours: Optional[float] = Field(default=None, gt=0)


class TimeEntryResponse(TimeEntryBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


