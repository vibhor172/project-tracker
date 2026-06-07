from app.core.base_schema import BaseSchema
from app.modules.projects.schemas import ProjectOut


class DashboardSummary(BaseSchema):
    total_projects: int
    active_projects: int
    archived_projects: int
    recent_projects: list[ProjectOut]
