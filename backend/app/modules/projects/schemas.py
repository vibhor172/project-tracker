from datetime import datetime

from pydantic import Field

from app.core.base_schema import BaseSchema
from app.dependencies.constants import ProjectStatus


class ProjectCreate(BaseSchema):
    name: str = Field(min_length=1, max_length=120)
    description: str | None = None
    status: ProjectStatus = ProjectStatus.ACTIVE


class ProjectUpdate(BaseSchema):
    name: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = None
    status: ProjectStatus | None = None


class ProjectOut(BaseSchema):
    id: int
    owner_id: int
    name: str
    description: str | None = None
    status: ProjectStatus
    created_at: datetime
    updated_at: datetime


class ProjectList(BaseSchema):
    items: list[ProjectOut]
    total: int
