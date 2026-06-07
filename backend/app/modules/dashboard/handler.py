from app.dependencies.constants import ProjectStatus
from app.modules.projects.repository import ProjectRepository
from app.modules.projects.schemas import ProjectOut

from .schemas import DashboardSummary


class DashboardHandler:
    """Aggregates read-only metrics via the project repository."""

    def __init__(self, project_repo: ProjectRepository):
        self._project_repo = project_repo

    async def summary(self, owner_id: int) -> DashboardSummary:
        projects = await self._project_repo.list_by_owner(owner_id, offset=0, limit=1000)
        active = sum(1 for p in projects if p.status == ProjectStatus.ACTIVE)
        archived = sum(1 for p in projects if p.status == ProjectStatus.ARCHIVED)
        recent = projects[:5]
        return DashboardSummary(
            total_projects=len(projects),
            active_projects=active,
            archived_projects=archived,
            recent_projects=[ProjectOut.model_validate(p) for p in recent],
        )
